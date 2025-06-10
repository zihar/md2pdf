"""Tema CSS untuk dokumen PDF, plus CSS highlight kode dari Pygments."""

from __future__ import annotations

from pygments.formatters import HtmlFormatter

# Aturan halaman bersama semua tema (ukuran A4 + margin + nomor halaman).
_PAGE_CSS = """
@page {
    size: A4;
    margin: 2.2cm 2cm;
    @bottom-center {
        content: counter(page) " / " counter(pages);
        font-size: 9pt;
        color: #999;
    }
}
"""

_DEFAULT = """
body {
    font-family: -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    font-size: 11pt;
    line-height: 1.6;
    color: #24292e;
}
h1, h2, h3, h4 { line-height: 1.25; margin-top: 1.4em; }
h1 { font-size: 1.9em; border-bottom: 2px solid #eaecef; padding-bottom: .3em; }
h2 { font-size: 1.5em; border-bottom: 1px solid #eaecef; padding-bottom: .25em; }
a { color: #0366d6; text-decoration: none; }
code {
    font-family: "SF Mono", Menlo, Consolas, monospace;
    background: #f3f4f6; padding: .15em .35em; border-radius: 4px; font-size: .9em;
}
pre { background: #f6f8fa; padding: 12px 14px; border-radius: 6px; overflow-x: auto; }
pre code { background: none; padding: 0; }
blockquote {
    margin: 0; padding: 0 1em; color: #6a737d; border-left: 4px solid #dfe2e5;
}
table { border-collapse: collapse; width: 100%; margin: 1em 0; }
th, td { border: 1px solid #dfe2e5; padding: 6px 12px; }
th { background: #f6f8fa; }
img { max-width: 100%; }
"""

_DARK = """
body {
    font-family: -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    font-size: 11pt; line-height: 1.6; color: #c9d1d9; background: #0d1117;
}
h1, h2, h3, h4 { color: #e6edf3; line-height: 1.25; margin-top: 1.4em; }
h1 { font-size: 1.9em; border-bottom: 2px solid #30363d; padding-bottom: .3em; }
h2 { font-size: 1.5em; border-bottom: 1px solid #30363d; padding-bottom: .25em; }
a { color: #58a6ff; text-decoration: none; }
code {
    font-family: "SF Mono", Menlo, Consolas, monospace;
    background: #161b22; padding: .15em .35em; border-radius: 4px; font-size: .9em;
}
pre { background: #161b22; padding: 12px 14px; border-radius: 6px; }
pre code { background: none; padding: 0; }
blockquote { margin: 0; padding: 0 1em; color: #8b949e; border-left: 4px solid #30363d; }
table { border-collapse: collapse; width: 100%; margin: 1em 0; }
th, td { border: 1px solid #30363d; padding: 6px 12px; }
th { background: #161b22; }
img { max-width: 100%; }
"""

# tema -> (css badan, nama gaya Pygments)
_THEMES: dict[str, tuple[str, str]] = {
    "default": (_DEFAULT, "default"),
    "github": (_DEFAULT, "default"),
    "dark": (_DARK, "monokai"),
}


def list_themes() -> list[str]:
    """Daftar nama tema yang tersedia."""
    return sorted(_THEMES)


def get_css(theme: str = "default") -> str:
    """Gabungkan CSS halaman + tema + highlight kode Pygments untuk tema terkait."""
    if theme not in _THEMES:
        raise ValueError(
            f"Tema tidak dikenal: {theme}. Pilihan: {', '.join(list_themes())}"
        )
    body_css, pygments_style = _THEMES[theme]
    code_css = HtmlFormatter(style=pygments_style).get_style_defs(".codehilite")
    return f"{_PAGE_CSS}\n{body_css}\n{code_css}\n"
