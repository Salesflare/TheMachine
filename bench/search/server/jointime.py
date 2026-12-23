"""Search time with closeness_ranking off and on, same vectors and questions, turn by turn. python jointime.py REPO DATA VECTORS MODEL_URL?"""
import json, shutil, sys, time
from pathlib import Path
repo, data = sys.argv[1:3]
sys.path.insert(0, repo)
from machine.main import Store
from machine.search import embeddings as e
assert e.__file__.startswith(repo)
sys.path.append('/root/tree/bench/search')
from bench_scan import pieces, real
import numpy as np
work = Path('/root/w/join-data'); shutil.rmtree(work, ignore_errors=True); shutil.copytree(data, work)
store = Store(work / 'events.sqlite')
OFF = {'url': 'http://127.0.0.1:9', 'model': 'g', 'dims': 256}; ON = {**OFF, 'closeness_ranking': True}
docs, _ = real('/root/set/vec-gemmaprog.npz', 256)
with store.connect() as db:
    e.ensure(db); rows = db.execute('SELECT id,version FROM events WHERE deleted=0 ORDER BY id').fetchall()
    accounts = [r[0] for r in db.execute('SELECT DISTINCT account_id FROM events')]
for at, v in pieces(docs, len(rows), 256, 50000):
    part = rows[at:at + len(v)]
    for k in range(0, len(part), 5000):
        with store.connect() as db:
            e.save(db, OFF, [{'id': r[0], 'version': r[1]} for r in part[k:k + 5000]], v[k:k + 5000].tolist())
with store.connect() as db: db.execute('PRAGMA wal_checkpoint(TRUNCATE)')
qs = [json.loads(l) for l in open('/root/set/questions.jsonl')]; vec = np.load('/root/set/vec-gemmaprog.npz')['asks'][:, :256]
# half the set's own questions, half made of words this mailbox is full of (the worst case for counting words)
with store.connect() as db:
    titles = [r[0] for r in db.execute("SELECT title FROM events WHERE length(title)>25 ORDER BY id DESC LIMIT 4000")][::140][:30]
pick = [n for n, q in enumerate(qs) if q['kind'] == 'ask' and q['split'] == 'dev'][:30]
asks = [(qs[n]['text'], vec[n]) for n in pick] + [(t, vec[n]) for t, n in zip(titles, pick)]
asks = [(t, (v / np.linalg.norm(v)).tolist()) for t, v in asks]
e.related(store.connect, OFF, accounts, query=asks[0][0], query_vector=asks[0][1])
while e.BUILDING: time.sleep(.5)
t = {'off': [], 'on': []}
for turn in range(5):
    for n, (q, v) in enumerate(asks):
        for name in (('off', 'on') if (n + turn) % 2 else ('on', 'off')):
            s = time.perf_counter(); e.related(store.connect, ON if name == 'on' else OFF, accounts, query=q, query_vector=v); t[name].append(time.perf_counter() - s)
q = lambda xs, p: round(1000 * sorted(xs)[int(p * (len(xs) - 1))], 1)
print(json.dumps({'messages': len(rows), 'searches_each': len(t['on']), **{k: {'p50': q(x, .5), 'p95': q(x, .95), 'max': q(x, 1)} for k, x in t.items()}}), flush=True)
