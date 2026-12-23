"""The whole search of the app over a made-up Machine of 99,122 messages with a vector each: embeddings.related with the
question's words, account, privacy and all. python whole.py REPO DATA VECTORS.npz URL-or-PROGRAM..."""
import json, os, resource, shutil, statistics, sys, time
from pathlib import Path
repo, data, vectors, mode, *rest = sys.argv[1:]
sys.path.insert(0, repo)
import numpy as np
from machine.main import Store
from machine.search import embeddings as e
assert e.__file__.startswith(repo)
sys.path.append('/root/tree/bench/search')
from bench_scan import pieces, real
work = Path('/root/w/whole-' + mode); shutil.rmtree(work, ignore_errors=True); shutil.copytree(data, work)
store = Store(work / 'events.sqlite')
rss = lambda k='VmRSS': int(next(l for l in open('/proc/self/status') if l.startswith(k)).split()[1]) // 1024
settings = {'program': rest[0], 'file': rest[1], 'model': 'g', 'dims': 256} if mode == 'mine' else {'url': rest[0], 'model': 'g', 'dims': 256}
docs, _ = real(vectors, 256)
with store.connect() as db:
    e.ensure(db)
    ids = [r[0] for r in db.execute('SELECT id FROM events WHERE deleted=0 ORDER BY id')]
    versions = dict(db.execute('SELECT id,version FROM events').fetchall())
    accounts = [r[0] for r in db.execute('SELECT DISTINCT account_id FROM events')]
for at, v in pieces(docs, len(ids), 256):
    part = ids[at:at + len(v)]
    for k in range(0, len(part), 5000):
        with store.connect() as db:
            e.save(db, settings, [{'id': i, 'version': versions[i]} for i in part[k:k + 5000]], v[k:k + 5000].tolist())
del docs, v
with store.connect() as db:
    size = db.execute('SELECT sum(length(vector)) FROM event_vectors').fetchone()[0]
    db.execute('PRAGMA wal_checkpoint(TRUNCATE)')
asks = [json.loads(l) for l in open('/root/set/questions.jsonl')]
asks = [q['text'] for q in asks if q['kind'] == 'ask' and q['split'] == 'dev'][:60]
before = rss(); t = time.perf_counter()
e.related(store.connect, settings, accounts, query=asks[0], timeout=60)
first = time.perf_counter() - t
while e.BUILDING: time.sleep(.2)
built = time.perf_counter() - t
out, near = [], []
for n in range(5):
    for q in asks[n % 2::2]:
        t = time.perf_counter(); v = e.embed(settings, [e.QUERY_PREFIX + q], 60)[0]; m = time.perf_counter()
        found = e.related(store.connect, settings, accounts, query=q, query_vector=v, timeout=60); z = time.perf_counter()
        out.append((m - t, z - m, z - t))
words = []
with store.connect() as db:
    for q in asks:
        t = time.perf_counter(); e.fts_ids(db, accounts, q, 30); words.append(time.perf_counter() - t)
q = lambda xs, p: round(1000 * sorted(xs)[int(p * (len(xs) - 1))], 1)
row = lambda xs: {'p50': q(xs, .5), 'p95': q(xs, .95), 'max': q(xs, 1)}
cold = {}
if mode == 'mine':  # the program ended after its quiet minute; then also with nothing of the model left in the file cache
    for name in ('started_again', 'and_model_read_from_disk'):
        t3 = []
        for q1 in asks[:20 if name == 'started_again' else 8]:
            e.SEARCHES.end()
            if name != 'started_again':
                fd = os.open(rest[1], os.O_RDONLY); os.posix_fadvise(fd, 0, 0, os.POSIX_FADV_DONTNEED); os.close(fd)
            t = time.perf_counter(); e.related(store.connect, settings, accounts, query=q1, timeout=60); t3.append(time.perf_counter() - t)
        cold[name] = t3
helper = {}
if mode == 'mine' and e.SEARCHES.child:
    helper = {l.split(':')[0]: int(l.split()[1]) // 1024 for l in open(f'/proc/{e.SEARCHES.child.pid}/status') if l.startswith(('VmHWM', 'RssAnon', 'RssFile'))}
print(json.dumps({'cold_ms': {k: row(v) for k, v in cold.items()}, 'mode': mode, 'messages': len(ids), 'vectors_mb': size // 10**6, 'first_s': round(first, 2), 'index_ready_s': round(built, 2),
                  'question_ms': row([o[0] for o in out]), 'search_ms': row([o[1] for o in out]), 'whole_ms': row([o[2] for o in out]), 'words_only_ms': row(words),
                  'index_mb': rss() - before, 'app_peak_mb': rss('VmHWM'), 'program_mb': helper, 'searches': len(out)}))
