#!/usr/bin/env python3
"""What the phone tests must find, computed by the app's own Python: prints the folded names and one number for a thousand
scores. Vectors.kt and main.swift make the same made-up bytes and compare."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from machine import folding  # noqa: E402


def made_up(count, seed=7):
    out = bytearray()
    for _ in range(count):
        seed = (seed * 1103515245 + 12345) % 2 ** 31
        out.append(seed >> 16 & 255)
    return bytes(out)


data = made_up(256 * 1001)
rows, probe = data[:256000], [max(b, 1) - 128 for b in data[256000:]]
total = 0
for at in range(0, len(rows), 256):
    score = sum((s - 128) * q for s, q in zip(rows[at:at + 256], probe))
    total = (total * 31 + score) % 2 ** 32
print([folding.fold(t) for t in ('Café', 'РОМАШКА', 'さくら商事', 'Ørsted', 'Straße', 'Nguyễn Ánh')])
print(total)
