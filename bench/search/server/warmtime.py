"""First search after a start, without and with the quiet warm-up, and the app's pages meanwhile. python warmtime.py REPO FOLDER VECTORS.npz MODE"""
import functools, json, os, sys, threading, time
print = functools.partial(print, flush=True)
from pathlib import Path
repo, folder, vectors, mode = sys.argv[1:]
sys.path[:0] = [repo + '/bench/core', repo]
import app_profile as ap
from machine.search import embeddings as e
assert e.__file__.startswith(repo)
S = {'url': 'http://127.0.0.1:9', 'model': 'g', 'dims': 256}
app = ap.app_of(folder)
mb = lambda: ap.memory()
with app.store.connect() as db:
    e.ensure(db); accounts = [r[0] for r in db.execute('SELECT DISTINCT account_id FROM events')]
    have = db.execute('SELECT count(*) FROM event_vectors').fetchone()[0]
if not have:
    import numpy as np
    sys.path.append('/root/tree/bench/search')
    from bench_scan import pieces, real
    docs, _ = real(vectors, 256)
    with app.store.connect() as db: rows = db.execute('SELECT id,version FROM events WHERE deleted=0 ORDER BY id').fetchall()
    for at, v in pieces(docs, len(rows), 256):
        for k in range(0, len(v), 5000):
            with app.store.connect() as db: e.save(db, S, [{'id': r[0], 'version': r[1]} for r in rows[at + k:at + k + 5000]][:len(v[k:k + 5000])], v[k:k + 5000].tolist())
    print('made'); os._exit(0)
import array, math, random
rnd = random.Random(int(time.time())); probe = [rnd.gauss(0, 1) for _ in range(256)]; n = math.sqrt(sum(x * x for x in probe)); probe = [x / n for x in probe]
def search():
    t = time.monotonic(); e.related(app.store.connect, S, accounts, query='meeting notes', query_vector=probe); return round(1000 * (time.monotonic() - t))
with ap.serving(app) as ask:
    for p in ap.PAGES: ask(p)
    before, took, began = mb(), [], time.monotonic()
    def pages(until):
        while until():
            t = time.monotonic(); ask('/api/status'); took.append(time.monotonic() - t); time.sleep(.05)
    if mode == 'quiet': pages(lambda: time.monotonic() - began < 15); print(json.dumps({'mode': mode, 'status': ap.spread(took)})); os._exit(0)
    if mode == 'warm':
        e.warm(app.store.connect, S); pages(lambda: e.BUILDING); ready = time.monotonic() - began
        first = search()
    else:
        first = search(); pages(lambda: e.BUILDING); ready = time.monotonic() - began
    print(json.dumps({'mode': mode, 'first_search_ms': first, 'next_ms': [search() for _ in range(3)], 'ready_s': round(ready, 1), 'status_meanwhile': ap.spread(took) if took else None, 'mb_before': before, 'mb_after': mb()})); os._exit(0)
