"""
HTML cleaning and Markdown indentation preprocessing for ReportLab compatibility.
"""

import logging
import re

logger = logging.getLogger(__name__)

# ReportLab treats these hrefs as named destinations and aborts the whole build
# when one is undefined. Headings define none, so the link is dropped and its
# text kept. Nothing is lost: the letterhead merge does not carry links over.
_INTERNAL_LINK = re.compile(r'<a\s[^>]*?href="(?:#|document:)[^"]*"[^>]*>(.*?)</a>',
                            re.DOTALL | re.IGNORECASE)


def clean_html_for_reportlab(html_content: str) -> str:
    """Strip WeasyPrint/Pygments markup and translate tags to ReportLab equivalents."""
    html_content = re.sub(
        r'<div class="codehilite"><pre><span></span>(.*?)</pre></div>',
        r'<pre>\1</pre>', html_content, flags=re.DOTALL)
    html_content = re.sub(r'<span[^>]*class="[^"]*"[^>]*>(.*?)</span>', r'\1', html_content, flags=re.DOTALL)
    html_content = re.sub(r'<span[^>]*>(.*?)</span>', r'\1', html_content, flags=re.DOTALL)
    html_content = re.sub(r'<div[^>]*class="[^"]*"[^>]*>(.*?)</div>', r'\1', html_content, flags=re.DOTALL)
    html_content = re.sub(r'<div[^>]*>(.*?)</div>', r'\1', html_content, flags=re.DOTALL)

    html_content = _INTERNAL_LINK.sub(r'\1', html_content)

    def clean_link(match):
        href = re.search(r'href="([^"]+)"', match.group(1))
        return f'<a href="{href.group(1)}">' if href else '<a>'

    html_content = re.compile(r'<a\s+([^>]+)>').sub(clean_link, html_content)

    html_content = html_content.replace('<strong>', '<b>').replace('</strong>', '</b>')
    html_content = html_content.replace('<em>', '<i>').replace('</em>', '</i>')
    html_content = html_content.replace('<del>', '<strike>').replace('</del>', '</strike>')
    html_content = re.sub(r'<code[^>]*>(.*?)</code>', r'<font face="Courier">\1</font>', html_content)

    html_content = re.sub(r'<input type="checkbox" checked[^>]*\s*/?\s*>\s*', '☑ ', html_content)
    html_content = re.sub(r'<input type="checkbox"[^>]*\s*/?\s*>\s*', '☐ ', html_content)
    html_content = re.sub(r'\[x\]', '☑', html_content)
    html_content = re.sub(r'\[\s\]', '☐', html_content)

    html_content = re.sub(r'\s+data-gfm-task="[^"]*"', '', html_content)
    html_content = re.sub(r'\s+disabled=""', '', html_content)
    html_content = re.sub(r'(\s+class="[^"]*")', '', html_content)

    return html_content


def _calculate_normalized_indent(current_indent: int, indent_stack: list) -> int:
    """Return the 4-space-normalised indent for current_indent given the running stack."""
    if current_indent == 0:
        indent_stack.clear()
        return 0

    while indent_stack and indent_stack[-1][0] >= current_indent:
        indent_stack.pop()

    for original, normalized in indent_stack:
        if original == current_indent:
            return normalized

    normalized = 4 if not indent_stack else indent_stack[-1][1] + 4
    indent_stack.append((current_indent, normalized))
    return normalized


def preprocess_markdown_indentation(md_content: str) -> str:
    """Normalise list indentation to 4-space and insert blank lines after colons.

    This ensures the Python markdown library correctly recognises nested lists
    regardless of whether the source used 2-space or 4-space indentation.
    """
    lines = md_content.split('\n')
    processed = []
    list_item_pattern = re.compile(r'^(\s*)([-*+]|\d+\.)\s+(.*)$')
    colon_line_pattern = re.compile(r'^.*:\s*$')
    indent_stack: list = []

    for line in lines:
        match = list_item_pattern.match(line)
        if match:
            indent_str, marker, content = match.groups()
            current_indent = len(indent_str)

            if (processed and colon_line_pattern.match(processed[-1]) and current_indent == 0):
                processed.append('')
                logger.debug(f"Inserted blank line before top-level list: {line.strip()}")

            normalized = _calculate_normalized_indent(current_indent, indent_stack)
            processed_line = f"{' ' * normalized}{marker} {content}"
            processed.append(processed_line)

            if current_indent != normalized:
                logger.debug(f"Indent normalised {current_indent}->{normalized}: {line.strip()}")
        else:
            if line.strip() == '':
                pass
            elif not line.startswith(' '):
                indent_stack = []
            processed.append(line)

    return '\n'.join(processed)
