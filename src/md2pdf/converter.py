"""Konversi Markdown menjadi HTML, lalu membungkusnya jadi dokumen lengkap.

Bagian ini murni Python (python-markdown) dan tidak butuh library native,
sehingga mudah diuji secara deterministik.
"""

from __future__ import annotations

import html as html_lib
import re

import markdown

# Ekstensi markdown yang dipakai: blok kode berpagar, highlight, tabel,
# daftar isi, list yang rapi, dan atribut.
_EXTENSIONS = [
    "fenced_code",
    "codehilite",
    "tables",
    "toc",
    "sane_lists",
    "attr_list",
]

_EXTENSION_CONFIGS = {
    "codehilite": {"guess_lang": False, "css_class": "codehilite"},
}

_H1_RE = re.compile(r"<h1[^>]*>(.*?)</h1>", re.IGNORECASE | re.DOTALL)
_TAG_RE = re.compile(r"<[^>]+>")


def markdown_to_html(text: str) -> str:
    """Ubah teks Markdown menjadi potongan HTML (body)."""
    md = markdown.Markdown(extensions=_EXTENSIONS, extension_configs=_EXTENSION_CONFIGS)
    return md.convert(text)


def extract_title(html_body: str, fallback: str = "Document") -> str:
    """Ambil judul dari heading <h1> pertama; jika tidak ada, pakai fallback."""
    match = _H1_RE.search(html_body)
    if match:
        title = _TAG_RE.sub("", match.group(1)).strip()
        if title:
            return title
    return fallback


def build_document(html_body: str, css: str, title: str = "Document") -> str:
    """Bungkus body HTML menjadi dokumen HTML lengkap siap dirender ke PDF."""
    return (
        "<!DOCTYPE html>\n"
        '<html lang="id">\n<head>\n'
        '<meta charset="utf-8">\n'
        f"<title>{html_lib.escape(title)}</title>\n"
        f"<style>\n{css}\n</style>\n"
        "</head>\n<body>\n"
        f"{html_body}\n"
        "</body>\n</html>\n"
    )
