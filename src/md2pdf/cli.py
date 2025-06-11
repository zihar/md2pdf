"""Antarmuka baris perintah (CLI) berbasis click + rich."""

from __future__ import annotations

from pathlib import Path

import click
from rich.console import Console

from md2pdf import __version__
from md2pdf.converter import build_document, extract_title, markdown_to_html
from md2pdf.renderer import RenderError, render_pdf
from md2pdf.themes import get_css, list_themes

console = Console()


@click.group(help="Konversi Markdown ke PDF rapi (HTML + CSS) berbasis WeasyPrint.")
@click.version_option(__version__)
def main() -> None:
    pass


@main.command(help="Konversi satu file Markdown menjadi PDF.")
@click.argument("source", type=click.Path(exists=True, dir_okay=False, path_type=Path))
@click.option("--out", "-o", type=click.Path(path_type=Path), default=None,
              help="Path PDF keluaran (default: nama sama, ekstensi .pdf).")
@click.option("--theme", "-t", default="default", show_default=True,
              help=f"Tema tampilan. Pilihan: {', '.join(list_themes())}.")
@click.option("--title", default=None, help="Judul dokumen (default: dari heading H1).")
def convert(source: Path, out: Path | None, theme: str, title: str | None) -> None:
    try:
        css = get_css(theme)
    except ValueError as exc:
        raise click.ClickException(str(exc)) from exc

    text = source.read_text(encoding="utf-8")
    html_body = markdown_to_html(text)
    doc_title = title or extract_title(html_body, fallback=source.stem)
    document = build_document(html_body, css, title=doc_title)

    output = out or source.with_suffix(".pdf")
    try:
        with console.status(f"Merender '{source.name}' → PDF..."):
            result = render_pdf(document, output, base_url=source.parent)
    except RenderError as exc:
        raise click.ClickException(str(exc)) from exc

    size_kb = result.stat().st_size / 1024
    console.print(
        f"[green]✓[/] {source.name} → [bold]{result}[/] "
        f"(tema: {theme}, {size_kb:.0f} KB)"
    )


@main.command(name="themes", help="Tampilkan daftar tema yang tersedia.")
def themes_cmd() -> None:
    console.print("[bold]Tema tersedia:[/]")
    for name in list_themes():
        console.print(f"  • {name}")


if __name__ == "__main__":
    main()
