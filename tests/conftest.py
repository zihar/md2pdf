"""Fixture bersama untuk test."""

from __future__ import annotations

import pytest

SAMPLE_MD = """\
# Laporan Contoh

Paragraf dengan **tebal** dan *miring* serta `kode inline`.

## Daftar
- Item satu
- Item dua

## Kode
```python
def halo():
    return "dunia"
```

## Tabel
| Kolom A | Kolom B |
|---------|---------|
| 1       | 2       |

> Kutipan singkat.
"""


@pytest.fixture
def sample_md() -> str:
    return SAMPLE_MD


@pytest.fixture
def sample_md_file(tmp_path, sample_md):
    path = tmp_path / "laporan.md"
    path.write_text(sample_md, encoding="utf-8")
    return path
