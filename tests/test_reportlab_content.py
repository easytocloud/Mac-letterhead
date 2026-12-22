"""The ReportLab fallback backend must not lose or garble headings and tables."""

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

    def _render(markdown, use_gfm=None):
        source, output = tmp_path / "doc.md", tmp_path / "doc.pdf"
        source.write_text(markdown, encoding="utf-8")
        MarkdownProcessor(use_gfm=use_gfm).md_to_pdf(
            str(source), str(output), str(letterhead), pdf_backend="reportlab")
        return pymupdf.open(output)

    return _render


def words(doc):
    return " ".join(" ".join(page.get_text() for page in doc).split())


def test_all_heading_levels_are_rendered(render):
    doc = render("\n\n".join(f"{'#' * n} Level{n} **bold{n}**" for n in range(1, 7)))
    assert words(doc) == " ".join(f"Level{n} bold{n}" for n in range(1, 7))


def test_table_cells_render_inline_formatting(render):
    doc = render("|a|b|\n|-|-|\n|**b** & *i*|[w](https://e.com) `<x>` ~~s~~ [in](#a)|\n")
    assert words(doc) == "a b b & i w <x> s in"


@pytest.mark.parametrize("use_gfm", [True, False])
def test_aligned_columns_are_rendered_and_aligned(render, use_gfm):
    wide = "wide wide wide"
    doc = render(f"|{wide}|{wide}|{wide}|\n|:-|:-:|-:|\n|L|C|R|\n", use_gfm)
    pos = {w[4]: w for w in doc[0].get_text("words")}
    heads = [r for r in doc[0].search_for(wide)]
    assert pos["L"][0] == pytest.approx(heads[0].x0, abs=2)
    assert (pos["C"][0] + pos["C"][2]) / 2 == pytest.approx((heads[1].x0 + heads[1].x1) / 2, abs=2)
    assert pos["R"][2] == pytest.approx(heads[2].x1, abs=2)


@pytest.mark.parametrize("table", [
    "|a|b|\n|-|-|\n|" + "word " * 80 + "|end|\n",
    "|a|b|\n|-|-|\n|" + "x" * 300 + "|end|\n",
    "|" + "head|" * 15 + "\n|" + "-|" * 15 + "\n|" + "cell|" * 15 + "\n",
])
def test_wide_tables_stay_inside_the_margins(render, table):
    doc = render(table)
    page = doc[0]
    right = page.rect.width - 72
    assert max(w[2] for w in page.get_text("words")) <= right + 1
    text = "".join(words(doc).split())
    assert text == "".join(c for c in table if c not in "|- \n")


def test_row_taller_than_a_page_is_split(render):
    doc = render("|a|b|\n|-|-|\n|" + "word " * 3000 + "|end|\n")
    assert len(doc) > 1
    assert words(doc).split().count("word") == 3000


def test_empty_cells_and_unparseable_html(render):
    assert words(render("|a|b|\n|-|-|\n||x|\n")) == "a b x"
    assert "<b>oops" in words(render("|a|\n|-|\n|<b>oops|\n", use_gfm=False))
