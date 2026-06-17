# 📄 md2pdf

> CLI to turn **Markdown into clean PDFs** — through an HTML + CSS pipeline with [WeasyPrint](https://weasyprint.org/).

![CI](https://github.com/zihar/md2pdf/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

Write your document in Markdown, run a single command, and get a professional PDF complete with clean headings, tables, *highlighted* code blocks, quotes, and page numbers. Supports multiple themes, and comes with **tests** and **CI**.

> ⚠️ Replace `zihar` in the badges & URLs if your GitHub username is different.

## ✨ Features

- **Full Markdown** — headings, **bold**/*italic*, lists, tables, fenced code blocks, quotes, table of contents.
- **Code highlighting** automatically via Pygments.
- **Themes** — `default`, `github`, `dark` (easy to add in `themes.py`).
- **Clean PDFs** — A4 size, margins, and automatic page numbers (`@page` CSS).
- **Relative images** are loaded too (`base_url` resolved from the source folder).
- **Clear messages** when native libraries are not yet installed (no mysterious crashes).

## 🚀 Installation

WeasyPrint requires several native libraries:

```bash
# macOS
brew install pango

# Ubuntu / Debian
sudo apt-get install libpango-1.0-0 libpangocairo-1.0-0 libgdk-pixbuf-2.0-0 libcairo2
```

Then:

```bash
git clone https://github.com/zihar/md2pdf.git
cd md2pdf

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -e ".[dev]"
```

## 🧑‍💻 Usage

```bash
# Basic conversion (PDF with the same name)
md2pdf convert dokumen.md

# Specify output & theme
md2pdf convert dokumen.md -o hasil.pdf --theme dark

# Set the document title manually
md2pdf convert catatan.md --title "Catatan Rapat"

# See available themes
md2pdf themes
```

## 🏗️ Project Structure

```
src/md2pdf/
├── converter.py   # Markdown → HTML + wrap into a full document (python-markdown)
├── themes.py      # CSS themes + Pygments code highlighting
├── renderer.py    # HTML → PDF via WeasyPrint (lazy import, clear errors)
└── cli.py         # CLI (click + rich): convert / themes
tests/             # pytest — conversion tested deterministically; PDF rendering skipped when native libs absent
```

## 🧪 Running Tests

```bash
pytest             # Markdown→HTML conversion is always tested; PDF rendering skipped when native libs are missing
ruff check .       # linting
```

> PDF rendering tests are skipped automatically on machines without pango/cairo, and run fully in CI (native libs installed via apt). So the suite is always green.

## ➕ Adding a Theme

Add a new entry to `_THEMES` in `src/md2pdf/themes.py`:

```python
_THEMES["sepia"] = (_SEPIA_CSS, "friendly")  # (body css, Pygments style name)
```

## 📄 License

[MIT](LICENSE)
