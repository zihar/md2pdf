# 📄 md2pdf

> CLI untuk mengubah **Markdown menjadi PDF rapi** — lewat pipeline HTML + CSS dengan [WeasyPrint](https://weasyprint.org/).

![CI](https://github.com/zihar/md2pdf/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

Tulis dokumen dalam Markdown, jalankan satu perintah, dapatkan PDF profesional lengkap dengan heading rapi, tabel, blok kode ter-*highlight*, kutipan, dan nomor halaman. Mendukung beberapa tema, serta dilengkapi **test** dan **CI**.

> ⚠️ Ganti `zihar` pada badge & URL bila username GitHub-mu berbeda.

## ✨ Fitur

- **Markdown lengkap** — heading, **bold**/*italic*, daftar, tabel, blok kode berpagar, kutipan, daftar isi.
- **Highlight kode** otomatis via Pygments.
- **Tema** — `default`, `github`, `dark` (mudah ditambah di `themes.py`).
- **PDF rapi** — ukuran A4, margin, dan nomor halaman otomatis (`@page` CSS).
- **Gambar relatif** ikut termuat (resolusi `base_url` dari folder sumber).
- **Pesan jelas** bila library native belum terpasang (tidak crash misterius).

## 🚀 Instalasi

WeasyPrint butuh beberapa library native:

```bash
# macOS
brew install pango

# Ubuntu / Debian
sudo apt-get install libpango-1.0-0 libpangocairo-1.0-0 libgdk-pixbuf-2.0-0 libcairo2
```

Lalu:

```bash
git clone https://github.com/zihar/md2pdf.git
cd md2pdf

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -e ".[dev]"
```

## 🧑‍💻 Penggunaan

```bash
# Konversi dasar (PDF dengan nama sama)
md2pdf convert dokumen.md

# Tentukan output & tema
md2pdf convert dokumen.md -o hasil.pdf --theme dark

# Atur judul dokumen secara manual
md2pdf convert catatan.md --title "Catatan Rapat"

# Lihat tema yang tersedia
md2pdf themes
```

## 🏗️ Struktur Proyek

```
src/md2pdf/
├── converter.py   # Markdown → HTML + bungkus jadi dokumen lengkap (python-markdown)
├── themes.py      # tema CSS + highlight kode Pygments
├── renderer.py    # HTML → PDF via WeasyPrint (import lazy, error jelas)
└── cli.py         # CLI (click + rich): convert / themes
tests/             # pytest — konversi diuji deterministik; render PDF di-skip bila lib native absen
```

## 🧪 Menjalankan Test

```bash
pytest             # konversi Markdown→HTML selalu diuji; render PDF di-skip bila lib native tak ada
ruff check .       # linting
```

> Test render PDF otomatis dilewati di mesin tanpa pango/cairo, dan dijalankan penuh di CI (lib native dipasang via apt). Jadi suite selalu hijau.

## ➕ Menambah Tema

Tambahkan entri baru di `_THEMES` pada `src/md2pdf/themes.py`:

```python
_THEMES["sepia"] = (_SEPIA_CSS, "friendly")  # (css badan, nama gaya Pygments)
```

## 📄 Lisensi

[MIT](LICENSE)
