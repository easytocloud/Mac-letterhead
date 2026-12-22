"""Links in the ReportLab fallback backend."""

import pymupdf
import pytest
from reportlab.pdfgen import canvas

from letterhead_pdf.markdown_processor import MarkdownProcessor


@pytest.fixture
def render(tmp_path):
    letterhead = tmp_path / "letterhead.pdf"
    c = canvas.Canvas(str(letterhead))
    c.drawString(72, 800, "LETTERHEAD")
    c.save()

    def _render(markdown):
        source, output = tmp_path / "doc.md", tmp_path / "doc.pdf"
        source.write_text(markdown, encoding="utf-8")
        MarkdownProcessor().md_to_pdf(
            str(source), str(output), str(letterhead), pdf_backend="reportlab")
        with pymupdf.open(output) as doc:
            text = " ".join(" ".join(page.get_text() for page in doc).split())
            uris = [link.get("uri") for page in doc for link in page.get_links()]
        return text, uris

    return _render


@pytest.mark.parametrize("markdown, expected", [
    ("[go](#a-b) on\n\n# A b\n", "go on A b"),
    ("[go](#missing) on\n", "go on"),
    ("- [**bold** `code`](#a)\n", "bold code"),
    ("## [go](#a)\n", "go"),
    ("> [go](#a)\n", "go"),
    ("[two\nlines](#a) end\n", "two lines end"),
    ('[go](#a "title")\n', "go"),
    ("[go](document:a)\n", "go"),
])
def test_internal_links_render_as_text(render, markdown, expected):
    text, uris = render(markdown)
    assert expected in text
    assert uris == []


def test_external_links_are_kept(render):
    text, uris = render("[in](#a) [web](https://example.com/#frag) [mail](mailto:a@b.com)\n")
    assert "in web mail" in text
    assert uris == ["https://example.com/#frag", "mailto:a@b.com"]
