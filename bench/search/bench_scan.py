"""Finding the 30 closest of N stored vectors: how long, how much memory, and how many of the exact 30 are found.

    python bench_scan.py VECTORS.npz N [--dims 256] [--ways exact,today,small-python,small-rust,ivf,hnsw] [--program FILE]

VECTORS.npz has real vectors of made-up messages (evals/meaning-search/embed_set.py). More are made from them: one plus
half the difference of two others and a little noise, so they lie as real ones do (their spread over the numbers stays).
Each way runs in its own process, so its memory is its own. numpy; faiss-cpu for ivf and hnsw."""
import argparse
import heapq
import json
import os
import re
import sqlite3
import statistics
import struct
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parents[1]))
TOP, QUERIES = 30, 60


def real(path, dims):
    """(the set's own vectors, its questions'), cut to `dims`."""
    import numpy as np
    data = np.load(path)
    asks = data['asks'][np.abs(data['asks']).sum(1) > 0]
    docs, asks = (x[:, :dims] / np.linalg.norm(x[:, :dims], axis=1, keepdims=True) for x in (data['docs'], asks))
    return docs, asks[np.random.default_rng(5).choice(len(asks), min(QUERIES, len(asks)), False)]


def pieces(docs, n, dims, size=100000):
    """n vectors, a piece at a time: the real ones first."""
    import numpy as np
    rng = np.random.default_rng(6)
    for at in range(0, n, size):
        k = min(size, n - at)
        a, b, c = (docs[rng.integers(0, len(docs), k)] for _ in range(3))
        v = a + 0.5 * (b - c) + rng.normal(0, 0.2 / dims ** 0.5, (k, dims)).astype(np.float32)
        if not at:
            v[:min(k, len(docs))] = docs[:k]
        yield at, (v / np.linalg.norm(v, axis=1, keepdims=True)).astype(np.float32)


def grow(path, n, dims):
    """All at once, for codes.py."""
    import numpy as np
    docs, asks = real(path, dims)
    return np.concatenate([v for _, v in pieces(docs, n, dims)]), asks


def rss():
    text = open('/proc/self/status').read()
    return {k: round(int(re.search(k + r':\s+(\d+)', text)[1]) / 1024) for k in ('RssAnon', 'RssFile', 'VmHWM')}


def make(folder, path, n, dims, whole):
    """The database, the codes by column and the exact answers. whole: also every vector as f32 (ways that need it)."""
    import numpy as np
    import small
    docs, asks = real(path, dims)
    np.save(folder / 'asks.npy', asks.astype(np.float32))
    db = sqlite3.connect(folder / 'v.sqlite')
    db.executescript('PRAGMA journal_mode=WAL; CREATE TABLE v4(id INTEGER PRIMARY KEY,vector BLOB NOT NULL); CREATE TABLE v1(id INTEGER PRIMARY KEY,vector BLOB NOT NULL);')
    columns = np.lib.format.open_memmap(folder / 'codes.npy', 'w+', np.uint8, (dims // 4, n))
    kept = np.lib.format.open_memmap(folder / 'v.npy', 'w+', np.float32, (n, dims)) if whole else None
    top = [[] for _ in asks]
    for at, v in pieces(docs, n, dims):
        step = (np.abs(v).max(1) / 127).astype(np.float32)
        eight = np.rint(v / step[:, None]).astype(np.int8)
        edge = np.clip(np.rint(dims ** -0.5 / step), 1, 127).astype(np.int16)[:, None]  # small.code, all at once
        levels = np.where(eight < -edge, 0, np.where(eight < 0, 1, np.where(eight < edge, 2, 3))).astype(np.uint8)
        codes = levels[:, 0::4] | levels[:, 1::4] << 2 | levels[:, 2::4] << 4 | levels[:, 3::4] << 6
        rows = [struct.pack('<f', s) + e.tobytes() for s, e in zip(step, eight)]
        assert small.code(rows[7]) == codes[7].tobytes()
        columns[:, at:at + len(v)] = codes.T
        db.executemany('INSERT INTO v1 VALUES(?,?)', ((at + i, row) for i, row in enumerate(rows)))
        if whole:
            db.executemany('INSERT INTO v4 VALUES(?,?)', ((at + i, x.tobytes()) for i, x in enumerate(v)))
            kept[at:at + len(v)] = v
        db.commit()
        for best, scores in zip(top, asks @ v.T):
            near = np.argpartition(-scores, TOP)[:TOP]
            best[:] = heapq.nlargest(TOP, best + [(float(scores[i]), at + int(i)) for i in near])
    (folder / 'exact.json').write_text(json.dumps([[i for _, i in t] for t in top]))
    with open(folder / 'columns.bin', 'wb') as f:
        for column in columns:
            f.write(column.tobytes())
    db.close()


def second(db, asked, slots):
    """Exactly scored from the 8-bit values in the database."""
    import small
    rows = db.execute('SELECT id,vector FROM v1 WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(slots),))
    return [i for _, i in heapq.nlargest(TOP, ((small.dot8(asked, blob), i) for i, blob in rows))]


def way(name, folder, dims, program, keep):
    """One way in this process: prints its numbers."""
    import array
    db = sqlite3.connect(f'file:{folder}/v.sqlite?mode=ro', uri=True)
    raw = (folder / 'asks.npy').read_bytes()
    raw = raw[raw.index(b'\n') + 1:]  # after npy's header
    asks = [array.array('f', raw[i:i + 4 * dims]) for i in range(0, len(raw), 4 * dims)]
    exact = json.loads((folder / 'exact.json').read_text())
    n = db.execute('SELECT count(*) FROM v1').fetchone()[0]
    before, begin = rss(), time.perf_counter()
    if name == 'sqlite':  # every vector read and compared (embeddings.related without its index)
        import math
        def find(q):
            return [i for _, i in heapq.nlargest(TOP, ((math.sumprod(q, array.array('f', blob)), i) for i, blob in db.execute('SELECT id,vector FROM v4')))]
    elif name == 'today':  # embeddings.Index, then the close ones exactly
        import math
        try:
            from machine.search import embeddings as emb
        except ImportError:
            import embeddings as emb
        index = emb.Index(None, dims)
        for i, blob in db.execute('SELECT id,vector FROM v4'):
            index.put(i << emb.SHIFT, blob)
        index.settle()
        def find(q):
            bounds = index.bounds([(list(q), 0.0)], set())
            low = heapq.nlargest(TOP, (b[0] for b in bounds.values()))
            bar = max(0, low[-1]) if len(low) == TOP else 0
            ids = [k >> emb.SHIFT for k, b in bounds.items() if b[1] >= bar]
            rows = db.execute('SELECT id,vector FROM v4 WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))
            return [i for _, i in heapq.nlargest(TOP, ((math.sumprod(q, array.array('f', blob)), i) for i, blob in rows))]
    elif name == 'small-python':
        import small
        index = small.Small(dims // 4)
        with open(folder / 'columns.bin', 'rb') as f:
            index.columns = [bytearray(f.read(n)) for _ in range(dims // 4)]
        def find(q):
            return second(db, q, [slot for _, slot in index.best(q, keep)])
    elif name == 'small-rust':
        import small
        child = subprocess.Popen([program, 'scan', str(folder / 'columns.bin'), str(dims // 4)], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        def find(q):
            child.stdin.write(json.dumps([keep, list(q)]).encode() + b'\n'); child.stdin.flush()
            return second(db, q, json.loads(child.stdout.readline()))
        find(asks[0])
    else:
        import faiss
        import numpy as np
        v = np.load(folder / 'v.npy', mmap_mode='r')
        faiss.omp_set_num_threads(2)
        if name == 'hnsw':
            index = faiss.IndexHNSWSQ(dims, faiss.ScalarQuantizer.QT_8bit, 16, faiss.METRIC_INNER_PRODUCT); index.hnsw.efConstruction = 80
        else:
            cells = int(4 * n ** 0.5)
            index = faiss.IndexIVFScalarQuantizer(faiss.IndexFlatIP(dims), dims, cells, faiss.ScalarQuantizer.QT_8bit, faiss.METRIC_INNER_PRODUCT)
        index.train(np.array(v[:: max(1, n // 100000)]))
        for at in range(0, n, 50000):
            index.add(np.array(v[at:at + 50000]))
        if name == 'hnsw':
            index.hnsw.efSearch = 100
        else:
            index.nprobe = max(8, cells // 40)
        faiss.omp_set_num_threads(1)
        def find(q):
            return [int(i) for i in index.search(np.array(q, np.float32)[None], TOP)[1][0]]
    built = time.perf_counter() - begin
    for q in asks[:3]:
        find(q)
    times, found = [], []
    for _ in range(5 if n <= 100000 or name not in ('sqlite', 'today') else 2):
        for q, want in zip(asks, exact):
            at = time.perf_counter(); got = find(q); times.append((time.perf_counter() - at) * 1000)
            found.append((len(set(got) & set(want)) / TOP, len(set(got[:10]) & set(want[:10])) / 10))
    times.sort()
    after = rss()
    if name == 'small-rust':
        after['program'] = round(int(re.search(r'VmRSS:\s+(\d+)', open(f'/proc/{child.pid}/status').read())[1]) / 1024)
        child.terminate()
    print(json.dumps({'way': name, 'n': n, 'dims': dims, 'keep': keep if 'small' in name else None, 'ready_s': round(built, 2), 'ms_p50': round(statistics.median(times), 1), 'ms_p95': round(times[int(.95 * len(times))], 1),
                      'ms_max': round(times[-1], 1), 'same_of_30': round(statistics.mean(f[0] for f in found), 4), 'same_of_10': round(statistics.mean(f[1] for f in found), 4),
                      'memory_added_mb': after['RssAnon'] - before['RssAnon'] + after.get('program', 0), 'peak_mb': after['VmHWM']}), flush=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('vectors'); p.add_argument('n', type=int); p.add_argument('--dims', type=int, default=256); p.add_argument('--program', default='')
    p.add_argument('--ways', default='sqlite,today,small-python,small-rust'); p.add_argument('--keep', default='400'); p.add_argument('--folder'); p.add_argument('--way')
    a = p.parse_args()
    if a.way:
        return way(a.way, Path(a.folder), a.dims, a.program, int(a.keep))
    with tempfile.TemporaryDirectory(dir=os.environ.get('BENCH_TMP')) as folder:
        make(Path(folder), a.vectors, a.n, a.dims, any('small' not in w for w in a.ways.split(',')))
        for name in a.ways.split(','):
            for keep in a.keep.split(',') if 'small' in name else ['400']:
                subprocess.run([sys.executable, __file__, a.vectors, str(a.n), '--dims', str(a.dims), '--program', a.program, '--folder', folder, '--way', name, '--keep', keep])


if __name__ == '__main__':
    main()
