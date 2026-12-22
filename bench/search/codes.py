"""Which small code loses the least: of the exact 10 and 30 closest, how many are among the `keep` picked by the code.

    python codes.py VECTORS.npz N [dims ...]      # numpy

plain: the signs, compared bit by bit. centered: the signs after taking away the mean of all vectors (they share a
direction). asked: the question keeps its full values, only the stored side is signs. two: two bits a number (four
levels, at the mean and 1 spread either side); no constants: at 0 and 1/sqrt(dims) for every number."""
import sys

import numpy as np

import bench_scan

path, n, *dims = sys.argv[1:]
for d in map(int, dims or ['256']):
    v, asks = bench_scan.grow(path, int(n), d)
    exact = asks @ v.T
    want = np.argsort(-exact, axis=1)[:, :30]
    mean, spread = v[::7].mean(0), (v[::7] - v[::7].mean(0)).std(0)
    centered = v - mean
    signs = np.where(v >= 0, 1, -1).astype(np.int8); csigns = np.where(centered >= 0, 1, -1).astype(np.int8)
    levels = np.clip(np.floor(centered / spread) + 0.5, -1.5, 1.5).astype(np.float32)  # -1.5, -0.5, 0.5, 1.5
    c_asks = asks - mean
    size = np.linalg.norm(centered, axis=1)
    ways = {
        'plain': np.where(asks >= 0, 1, -1) @ signs.T.astype(np.float32),
        'centered': np.where(c_asks >= 0, 1, -1) @ csigns.T.astype(np.float32),
        'asked, centered': asks @ csigns.T.astype(np.float32),
        'asked, centered, spread': (asks * spread) @ csigns.T.astype(np.float32),
        'asked, two bits': (asks * spread) @ levels.T,
        'asked, two bits, own size': (asks * spread) @ (levels * (size / np.linalg.norm(levels * spread, axis=1))[:, None]).T,
        'asked, one bit, own size': (asks * spread) @ (csigns * (size / np.linalg.norm(csigns * spread, axis=1))[:, None].astype(np.float32)).T,
    }
    fixed = np.clip(np.floor(v * d ** 0.5) + 0.5, -1.5, 1.5).astype(np.float32)
    ways['asked, two bits, no constants'] = asks @ fixed.T
    print(f'{n} vectors, {d} numbers; share of the exact 10 (30) kept at 100, 200, 400, 800')
    for name, s in ways.items():
        order = np.argsort(-s, axis=1)[:, :800]
        out = []
        for keep in (100, 200, 400, 800):
            got = [set(o[:keep]) for o in order]
            out.append(f"{np.mean([len(g & set(w[:10])) / 10 for g, w in zip(got, want)]):.3f} ({np.mean([len(g & set(w)) / 30 for g, w in zip(got, want)]):.3f})")
        print(f'  {name:30}', '  '.join(out))
