"""Render HTML menjadi PDF via WeasyPrint.

WeasyPrint memuat library native (pango/cairo) saat di-import. Import dibuat
malas (lazy) agar modul lain tetap bisa dipakai/diuji walau library native
belum terpasang di sistem.
"""

from __future__ import annotations

from pathlib import Path


class RenderError(RuntimeError):
    """Gagal merender PDF (mis. library native WeasyPrint tidak tersedia)."""


def _load_weasyprint():
    try:
        import weasyprint  # noqa: PLC0415 - sengaja lazy import
    except (ImportError, OSError) as exc:  # OSError: lib native pango/cairo tak ada
        raise RenderError(
            "WeasyPrint tidak siap. Pastikan library native terpasang:\n"
            "  • macOS : brew install pango\n"
            "  • Ubuntu: sudo apt-get install libpango-1.0-0 libpangocairo-1.0-0\n"
            f"Detail: {exc}"
        ) from exc
    return weasyprint


def render_pdf(html: str, output: str | Path, base_url: str | Path | None = None) -> Path:
    """Render dokumen HTML lengkap menjadi file PDF.

    ``base_url`` dipakai agar gambar/aset relatif di Markdown ikut termuat.
    """
    weasyprint = _load_weasyprint()
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    document = weasyprint.HTML(
        string=html, base_url=str(base_url) if base_url else None
    )
    document.write_pdf(str(output))
    return output


def weasyprint_available() -> bool:
    """True bila WeasyPrint + library native-nya siap dipakai."""
    try:
        _load_weasyprint()
    except RenderError:
        return False
    return True
