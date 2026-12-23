"""How long the lists take to make and how much room they take: python3 bench/graph/lists_fill.py COPY_OF_A_STORE"""
import datetime as dt
import collections
import gc
import json
import resource
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stores  # noqa: E402

folder = Path(sys.argv[1]).resolve()
harness = stores.ready(folder)
from machine.graph import fill, apart, core as graph, identities, lists  # noqa: E402
import message_seal  # noqa: E402

path = stores.database(folder)
db = apart._connect(str(path), message_seal.load_key(path), True)
fill.ensure(db)
fill.empty(db)
start = time.process_time()
owner = graph.Owner(harness.CONFIG, db)
signals = graph._signals(db, (harness.NOW - dt.timedelta(days=graph.HORIZON_DAYS)).isoformat())
owner.learn(signals)
del signals
gc.collect()
print('read', round(time.process_time() - start, 1), flush=True)
rules, last, longest, again = identities.Rules(db, owner), 0, 0, 0
size = db.execute('PRAGMA page_count').fetchone()[0]
start = time.process_time()
while True:
    ids = [r[0] for r in db.execute('SELECT id FROM events WHERE id>? ORDER BY id LIMIT 2000', (last,))]
    if not ids:
        break
    begin = time.perf_counter()
    db.execute('BEGIN IMMEDIATE')
    it = lists.Lists(db, owner, rules, harness.CONFIG, harness.NOW)
    _, done = it.apply(ids)
    change = collections.Counter()
    again += len(done) - len(ids)
    it.pairs(ids, lambda n: n, 1, change)  # messages read again are left as they were: only the size matters here
    it.add_pairs(change)
    db.execute('COMMIT')
    longest, last = max(longest, time.perf_counter() - begin), ids[-1]
pages = db.execute('PRAGMA page_size').fetchone()[0]
out = {'cpu_s': round(time.process_time() - start, 1), 'longest_write_s': round(longest, 2), 'read_again': again,
       'mb': round((db.execute('PRAGMA page_count').fetchone()[0] - size) * pages / 1e6), 'peak_mb': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024}
for t in (*lists.OF_MESSAGES, 'graph_who'):
    out[t] = db.execute(f'SELECT count(*) FROM {t}').fetchone()[0]
try:
    out['sizes_mb'] = {r[0]: round(r[1] / 1e6, 1) for r in db.execute("SELECT name,sum(pgsize) FROM dbstat WHERE name LIKE 'graph%' GROUP BY 1 HAVING sum(pgsize)>5e5 ORDER BY 2 DESC")}
except Exception as error:
    out['sizes_mb'] = str(error)
print(json.dumps(out))
