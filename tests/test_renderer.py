"""Test render PDF.

Render PDF butuh library native WeasyPrint (pango/cairo). Bila tidak tersedia
di mesin/CI, test ini dilewati (skip) alih-alih gagal — sehingga suite tetap
hijau di lingkungan tanpa lib native, dan tetap menguji render sungguhan di CI
yang sudah memasang lib tersebut.
"""

import pytest

from md2pdf.converter import build_document, markdown_to_html
from md2pdf.renderer import render_pdf, weasyprint_available
from md2pdf.themes import get_css

requires_weasyprint = pytest.mark.skipif(
    not weasyprint_available(),
    reason="Library native WeasyPrint (pango/cairo) tidak tersedia",
)


@requires_weasyprint
def test_render_menghasilkan_pdf(sample_md, tmp_path):
    doc = build_document(markdown_to_html(sample_md), get_css("default"), title="Tes")
    out = render_pdf(doc, tmp_path / "hasil.pdf")
    assert out.exists()
    # File PDF valid diawali tanda %PDF
    assert out.read_bytes()[:4] == b"%PDF"


@requires_weasyprint
def test_render_tema_dark(sample_md, tmp_path):
    doc = build_document(markdown_to_html(sample_md), get_css("dark"), title="Tes")
    out = render_pdf(doc, tmp_path / "dark.pdf")
    assert out.stat().st_size > 0


def test_weasyprint_available_boolean():
    # apa pun lingkungannya, fungsi ini harus mengembalikan bool tanpa error
    assert isinstance(weasyprint_available(), bool)
