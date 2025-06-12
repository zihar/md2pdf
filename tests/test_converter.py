"""Test konversi Markdown → HTML & tema (murni Python, tanpa lib native)."""

import pytest

from md2pdf.converter import build_document, extract_title, markdown_to_html
from md2pdf.themes import get_css, list_themes


def test_heading_jadi_h1(sample_md):
    html = markdown_to_html(sample_md)
    assert "<h1" in html
    assert "Laporan Contoh" in html


def test_bold_italic_inline_code(sample_md):
    html = markdown_to_html(sample_md)
    assert "<strong>tebal</strong>" in html
    assert "<em>miring</em>" in html
    assert "<code>kode inline</code>" in html


def test_tabel_dirender():
    html = markdown_to_html("| A | B |\n|---|---|\n| 1 | 2 |")
    assert "<table>" in html
    assert "<th>A</th>" in html


def test_blok_kode_dengan_highlight(sample_md):
    html = markdown_to_html(sample_md)
    # codehilite membungkus blok kode dengan class .codehilite
    assert "codehilite" in html


def test_extract_title_dari_h1(sample_md):
    html = markdown_to_html(sample_md)
    assert extract_title(html) == "Laporan Contoh"


def test_extract_title_fallback():
    html = markdown_to_html("Tanpa heading apa pun.")
    assert extract_title(html, fallback="cadangan") == "cadangan"


def test_build_document_lengkap(sample_md):
    html_body = markdown_to_html(sample_md)
    doc = build_document(html_body, css="body{}", title="Judul")
    assert doc.startswith("<!DOCTYPE html>")
    assert "<title>Judul</title>" in doc
    assert "<style>" in doc
    assert html_body in doc


def test_build_document_escape_title():
    doc = build_document("<p>x</p>", css="", title="<script>")
    assert "<title>&lt;script&gt;</title>" in doc


# ---- tema ----

def test_list_themes():
    themes = list_themes()
    assert "default" in themes
    assert "dark" in themes


def test_get_css_berisi_page_dan_highlight():
    css = get_css("default")
    assert "@page" in css
    assert ".codehilite" in css  # CSS highlight Pygments ikut tergabung


def test_get_css_tema_tak_dikenal():
    with pytest.raises(ValueError):
        get_css("neon")
