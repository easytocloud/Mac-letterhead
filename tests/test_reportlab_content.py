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


def test_empty_cells_and_unclosed_html(render):
    assert words(render("|a|b|\n|-|-|\n||x|\n")) == "a b x"
    assert words(render("|a|b|\n|-|-|\n|<b>oops|x|\n", use_gfm=False)) == "a b oops x"


@pytest.mark.parametrize("markdown, expected", [
    ("- one\n  - two\n    - deep\n- three\n- four\n", "• one • two • deep • three • four"),
    ("1. a\n   - b\n2. c\n   1. d\n   2. e\n3. f\n", "1. a • b 2. c 1. d 2. e 3. f"),
    ("3. three\n4. four\n", "3. three 4. four"),
    ("- a\n  lazy\n- b\n", "• a lazy • b"),
    ("- a\n\n  para\n\n  ```\n  x < 1\n  y\n  ```\n\n- b\n", "• a para x < 1 y • b"),
    ("- a\n\n  |h|\n  |-|\n  |c|\n\n- b\n", "• a h c • b"),
    ("- a\n\n  > q\n\n- b\n", "• a q • b"),
    ("- **b** `c` [l](#x)\n  - ~~s~~\n", "• b c l • s"),
])
def test_lists_keep_every_item_in_order(render, markdown, expected):
    assert words(render(markdown)) == expected


def test_nested_items_are_indented(render):
    page = render("- one\n  - two\n    - deep\n- three\n")[0]
    x = {w[4]: w[0] for w in page.get_text("words")}
    assert x["one"] == x["three"] < x["two"] < x["deep"]


def test_checked_and_unchecked_tasks_differ(render):
    page = render("- [x] done\n- [ ] open\n")[0]
    marks = [span["text"].strip() for block in page.get_text("dict")["blocks"]
             for line in block.get("lines", []) for span in line["spans"]
             if span["font"] == "ZapfDingbats"]
    assert len(marks) == len(set(marks)) == 2


@pytest.mark.parametrize("markdown, expected", [
    ("```python\nfirst = 1 < 2\nsecond\n```\n", "first = 1 < 2 second"),
    ("```\nonly\n```\n", "only"),
    ("> one\n> two\n>\n> - q1\n> - q2\n>\n> > inner\n", "one two • q1 • q2 inner"),
    ("one\ntwo\n===\n", "one two"),
])
def test_code_quotes_and_headings_keep_every_line(render, markdown, expected):
    assert words(render(markdown)) == expected


@pytest.mark.parametrize("markdown", [
    "- top\n" + "  - word\n" * 200,
    "- top\n\n  ```\n" + "  word\n" * 200 + "  ```\n",
    "> " + "word " * 4000,
    "- " + "word " * 4000,
])
def test_long_nested_content_flows_over_pages(render, markdown):
    doc = render(markdown)
    assert len(doc) > 1
    assert words(doc).split().count("word") == markdown.count("word")
