"""
Convert parsed HTML to ReportLab flowables.
"""

import html
import logging
import math
import re
from typing import List, Optional

import html5lib
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    Image, ListFlowable, ListItem,
    Paragraph, Preformatted, Spacer, Table, TableStyle,
)

from letterhead_pdf.markdown.html_cleaner import clean_html_for_reportlab

logger = logging.getLogger(__name__)


def build_styles():
    """Return a StyleSheet with the custom styles used for letterhead documents."""
    styles = getSampleStyleSheet()

    styles['Normal'].fontSize = 9
    styles['Normal'].leading = 11
    styles['Normal'].spaceBefore = 4
    styles['Normal'].spaceAfter = 4

    styles['Code'].fontName = 'Courier'
    styles['Code'].fontSize = 8
    styles['Code'].leading = 10
    styles['Code'].backColor = colors.lightgrey
    styles['Code'].borderWidth = 1
    styles['Code'].borderColor = colors.grey
    styles['Code'].borderPadding = 6
    styles['Code'].spaceBefore = 6
    styles['Code'].spaceAfter = 6

    styles.add(ParagraphStyle('CustomHeading1', fontName='Helvetica-Bold', fontSize=14,
                               leading=18, alignment=TA_LEFT, spaceBefore=10, spaceAfter=5, keepWithNext=True))
    styles.add(ParagraphStyle('CustomHeading2', fontName='Helvetica-Bold', fontSize=12,
                               leading=16, alignment=TA_LEFT, spaceBefore=8, spaceAfter=4, keepWithNext=True))
    styles.add(ParagraphStyle('CustomHeading3', fontName='Helvetica-Bold', fontSize=10,
                               leading=14, alignment=TA_LEFT, spaceBefore=6, spaceAfter=3, keepWithNext=True))
    # Levels 4-6 share one style, as in defaults.css.
    styles.add(ParagraphStyle('CustomHeading4', fontName='Helvetica-Bold', fontSize=9,
                               leading=12, alignment=TA_LEFT, spaceBefore=6, spaceAfter=3, keepWithNext=True))
    styles.add(ParagraphStyle('TableCell', fontName='Helvetica', fontSize=9, leading=11))
    return styles


def extract_images(html_content: str):
    """Remove <img> tags from HTML and return (cleaned_html, [src, ...])."""
    images = []
    for img_tag in re.compile(r'<img[^>]+>').findall(html_content):
        m = re.search(r'src="([^"]+)"', img_tag)
        if m:
            src = m.group(1)
            if not src.startswith(('http://', 'https://')):
                images.append(src)
        html_content = html_content.replace(img_tag, '')
    return html_content, images


_CELL_ALIGN = re.compile(r'text-align:\s*(left|center|right)')
_ALIGNMENTS = {'left': TA_LEFT, 'center': TA_CENTER, 'right': TA_RIGHT}
_CELL_PADDING = 6
_LIST_INDENT = 18
_QUOTE_INDENT = 30

# HTML tag -> (paragraph style, space after in points)
_TEXT_BLOCKS = {
    'p': ('Normal', 6),
    'h1': ('CustomHeading1', 6),
    'h2': ('CustomHeading2', 4),
    'h3': ('CustomHeading3', 4),
    'h4': ('CustomHeading4', 3),
    'h5': ('CustomHeading4', 3),
    'h6': ('CustomHeading4', 3),
}
_CONTAINERS = {'div', 'section', 'article', 'header', 'footer', 'main', 'aside', 'nav', 'figure',
               'figcaption', 'details', 'summary', 'center', 'address', 'dl', 'dt', 'dd', 'li'}
_BLOCKS = _CONTAINERS | set(_TEXT_BLOCKS) | {'ul', 'ol', 'pre', 'blockquote', 'table', 'hr'}
_INVISIBLE = {'script', 'style', 'title', 'template'}
# HTML inline tag -> ReportLab paragraph tag
_INLINE_TAGS = {'b': 'b', 'strong': 'b', 'i': 'i', 'em': 'i', 'u': 'u', 'ins': 'u',
                'strike': 'strike', 'del': 'strike', 's': 'strike', 'sub': 'sub', 'sup': 'super'}
# Helvetica has no checkbox glyphs and would draw the same black box for both.
_CHECKBOXES = {'☑': '<font face="ZapfDingbats">✔</font>', '☐': '<font face="ZapfDingbats">❏</font>'}


def _escape(text: Optional[str]) -> str:
    text = html.escape(text or '', quote=False)
    for symbol, markup in _CHECKBOXES.items():
        text = text.replace(symbol, markup)
    return text


def _inline(element) -> str:
    """Return the content of element as ReportLab paragraph markup."""
    return _escape(element.text) + ''.join(
        _inline_element(child) + _escape(child.tail) for child in element)


def _inline_element(element) -> str:
    if not isinstance(element.tag, str) or element.tag in _INVISIBLE:  # comments have no str tag
        return ''
    if element.tag == 'br':
        return '<br/>'
    content = _inline(element)
    if element.tag in _INLINE_TAGS:
        tag = _INLINE_TAGS[element.tag]
        return f'<{tag}>{content}</{tag}>'
    if element.tag == 'code' or (element.tag == 'font' and element.get('face') == 'Courier'):
        return f'<font face="Courier">{content}</font>'
    if element.tag == 'a' and element.get('href') and content.strip():
        return f'<a href="{html.escape(element.get("href"))}">{content}</a>'
    return content


def _blocks(element, styles, width: Optional[float]) -> List:
    """Convert the content of a block element to flowables, in document order.

    Handles any nesting of blocks. Text and inline elements that sit directly
    in a block, as in tight list items, are gathered into paragraphs.
    """
    flowables = []
    pending = _escape(element.text)

    def flush():
        nonlocal pending
        if pending.strip():
            flowables.append(Paragraph(pending, styles['Normal']))
        pending = ''

    for child in element:
        if child.tag in _BLOCKS:
            flush()
            flowables.extend(_block(child, styles, width))
        else:
            pending += _inline_element(child)
        pending += _escape(child.tail)
    flush()
    return flowables


def _block(element, styles, width: Optional[float]) -> List:
    """Convert one block element to flowables."""
    tag = element.tag
    if tag in _TEXT_BLOCKS:
        style, space_after = _TEXT_BLOCKS[tag]
        text = _inline(element)
        return [Paragraph(text, styles[style]), Spacer(1, space_after)] if text.strip() else []
    if tag in ('ul', 'ol'):
        return _list(element, styles, width)
    if tag == 'pre':
        return [Preformatted(''.join(element.itertext()).rstrip('\n'), styles['Code']), Spacer(1, 8)]
    if tag == 'blockquote':
        inner = _blocks(element, styles, width and width - 2 * _QUOTE_INDENT)
        # A one-item list without a bullet: indents any content, nests, and splits over pages.
        return [ListFlowable([ListItem(inner)], bulletType='bullet', start='',
                             leftIndent=_QUOTE_INDENT, rightIndent=_QUOTE_INDENT,
                             spaceBefore=6, spaceAfter=6)] if inner else []
    if tag == 'table':
        return _table(element, styles, width)
    if tag == 'hr':
        return []
    return _blocks(element, styles, width)


def _list(element, styles, width: Optional[float]) -> List:
    items = []
    for li in element.findall('li'):
        content = _blocks(li, styles, width and width - _LIST_INDENT)
        if content and isinstance(content[-1], Spacer):
            content.pop()
        items.append(ListItem(content or [Paragraph('', styles['Normal'])]))
    if not items:
        return []

    if element.tag == 'ol':
        start = element.get('start', '1')
        numbering = {'bulletType': '1', 'start': int(start) if start.isdecimal() else 1, 'bulletFormat': '%s.'}
    else:
        numbering = {'bulletType': 'bullet', 'start': '•'}
    return [ListFlowable(items, bulletFontName='Helvetica', bulletFontSize=9, leftIndent=_LIST_INDENT,
                         spaceBefore=6, spaceAfter=6, **numbering)]


def _table_cell(element, styles) -> Paragraph:
    css = _CELL_ALIGN.search(element.get('style', ''))
    align = css.group(1) if css else element.get('align', 'left')
    return Paragraph(_inline(element), ParagraphStyle(
        'AlignedTableCell', parent=styles['TableCell'], alignment=_ALIGNMENTS.get(align, TA_LEFT)))


def _table(element, styles, width: Optional[float]) -> List:
    data = [[_table_cell(cell, styles) for cell in row if cell.tag in ('td', 'th')]
            for row in element.iter('tr')]
    data = [row for row in data if row]
    if not data:
        return []
    t = Table(data, colWidths=_column_widths(data, width), splitInRow=1)
    t.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('GRID', (0, 0), (-1, -1), 0.25, colors.black),
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
        ('TOPPADDING', (0, 0), (-1, -1), _CELL_PADDING),
        ('BOTTOMPADDING', (0, 0), (-1, -1), _CELL_PADDING),
        ('LEFTPADDING', (0, 0), (-1, -1), _CELL_PADDING),
        ('RIGHTPADDING', (0, 0), (-1, -1), _CELL_PADDING),
    ]))
    return [t, Spacer(1, 12)]


def _column_widths(rows: list, available_width: Optional[float]) -> list:
    """Fit columns to their content, narrowing the widest if the table is too wide."""
    widths = [0] * max(len(row) for row in rows)
    for row in rows:
        for col, cell in enumerate(row):
            cell.wrap(100000, 100000)
            widths[col] = max(widths[col], math.ceil(max(cell.getActualLineWidths0(), default=0)) + 1)
    widths = [width + 2 * _CELL_PADDING for width in widths]

    if available_width is None or sum(widths) <= available_width:
        return widths

    # Columns narrower than an equal share keep their width; the rest split what is left.
    remaining, columns = available_width, len(widths)
    fitted = list(widths)
    for col in sorted(range(len(widths)), key=widths.__getitem__):
        fitted[col] = min(widths[col], remaining / columns)
        remaining -= fitted[col]
        columns -= 1
    return fitted


def markdown_to_flowables(html_content: str, styles, available_width: Optional[float] = None) -> List:
    """Convert HTML (from a Markdown conversion) to a list of ReportLab flowables.

    Tables wider than available_width (points) are narrowed to fit it.
    """
    flowables = []

    html_content, images = extract_images(html_content)
    html_content = clean_html_for_reportlab(html_content)

    for src in images:
        try:
            img = Image(src)
            img.drawHeight = 0.5 * inch
            img.drawWidth = 0.5 * inch * (img.imageWidth / img.imageHeight)
            flowables.append(img)
            flowables.append(Spacer(1, 6))
        except Exception as e:
            logger.warning(f"Failed to load image {src}: {e}")

    root = html5lib.parseFragment(html_content, treebuilder='etree', namespaceHTMLElements=False)
    flowables.extend(_blocks(root, styles, available_width))

    if not flowables:
        flowables.append(Paragraph("", styles['Normal']))

    logger.info(f"Generated {len(flowables)} flowables")
    return flowables
