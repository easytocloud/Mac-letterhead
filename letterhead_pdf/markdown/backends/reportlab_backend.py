"""
ReportLab PDF backend — fallback renderer when WeasyPrint is unavailable.
"""

import logging

from reportlab.platypus import SimpleDocTemplate

from letterhead_pdf.markdown.flowable_builder import build_styles, markdown_to_flowables

logger = logging.getLogger(__name__)


def render(html_content: str, output_path: str, margins: dict, page_size) -> None:
    """Render html_content to output_path as PDF using ReportLab."""
    logger.info("Using ReportLab for PDF generation")

    styles = build_styles()

    fp = margins['first_page']
    doc = SimpleDocTemplate(
        output_path,
        pagesize=page_size,
        leftMargin=fp['left'],
        rightMargin=fp['right'],
        topMargin=fp['top'],
        bottomMargin=fp['bottom'],
        allowSplitting=True,
        displayDocTitle=True,
        pageCompression=0,
    )

    frame_padding = 12  # SimpleDocTemplate's frame insets content by 6pt per side
    flowables = markdown_to_flowables(html_content, styles, available_width=doc.width - frame_padding)
    doc.build(flowables)
    logger.info(f"ReportLab wrote PDF: {output_path}")
