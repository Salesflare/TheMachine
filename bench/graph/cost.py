"""What one build costs, in a process of its own: python3 bench/graph/cost.py STORE_FOLDER fill|mails N|full|lists
(fill: the lists made from every message; mails: N new ones come in; full, lists: a build from the messages, from the lists)."""
import json
import os
import resource
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
os.chdir(ROOT)
folder, what = Path(sys.argv[1]).resolve(), sys.argv[2]
os.environ['HOME'] = str(folder)
import graph_equality as g  # noqa: E402
import timeutil  # noqa: E402
timeutil.pin(g.NOW)
import machine.main as machine_main  # noqa: E402
from machine.graph import core, fill, gather, setup  # noqa: E402

path = next(p for p in (folder / 'events.sqlite', folder / 'store' / 'events.sqlite') if p.exists())
store = machine_main.Store(path)
now, out = g.NOW.isoformat(), {}


def peak():
    return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)


def clock():
    return time.perf_counter(), time.process_time()


def since(start):
    return [round(b - a, 2) for a, b in zip(start, clock())]  # [on the clock, of the processor]


start, before = clock(), peak()
if what == 'mails':
    kind = (folder / 'kind').read_text().strip() if (folder / 'kind').exists() else 'h'
    rows = g.Rows(kind, seed=int(time.time()))
    rows.n = 10 ** 9 + int(time.time()) % 10 ** 6 * 1000
    g.put(store, {}, [rows.row(rows.when(0, 1)) if kind != 'h' else rows.mail(rows.when(0, 1), g.fmt(int(rows.rnd.paretovariate(1.1)) % 3000), g.OWNER)
                      for _ in range(int(sys.argv[3]))])
    sys.exit()
if what == 'fill':
    while True:
        begun = time.perf_counter()
        with store.connect() as db:
            more = fill.step(db, g.CONFIG, now)
        out['longest piece'], out['pieces'] = max(out.get('longest piece', 0), round(time.perf_counter() - begun, 3)), out.get('pieces', 0) + 1
        if not more:
            break
elif what == 'lists':
    out['ready'] = fill.catch_up(store.connect, g.CONFIG, now)
    out['catch up'], out['peak then'] = since(start), peak()
with store.connect() as db:
    if what != 'fill':
        begun = clock()
        try:
            it = gather.Gathered(db) if what == 'lists' else None
            done = core._build_in(db, g.CONFIG, now, (), None, False, True, gathered=it)
            out['only changed rows'] = bool(it and it.some_rows)
        finally:
            setup.end(db, ())
        out.update(build=since(begun), passes=done['passes_ms'], people=done['people'])
print(what, json.dumps({'all': since(start), 'peak': peak(), 'before': before, **out}))
