"""How long a Graph build holds the write lock: python3 graph_lock.py <code folder> <events.sqlite, a copy> [cold] [days]
Builds in one process as the app's child does: a first build, one with nothing new, and one for each day after (every
strength and date moves). `cold`: the database file leaves the page cache before each build. Prints the longest holds as the app's
log counts them (until COMMIT returns, so with SQLite's own checkpoint after it) and as another writer meets them."""
import datetime as dt
import json
import multiprocessing
import os
import re
import sys
import time

sys.path.insert(0, sys.argv[1])
import graph  # noqa: E402
import graph_apart  # noqa: E402
import message_seal  # noqa: E402
from machine import timing  # noqa: E402
import sqlite3  # noqa: E402

PATH, COLD = sys.argv[2], 'cold' in sys.argv
timing.SLOW_WRITE_SECONDS, timing.SLOW_WRITE_WINDOW = -1, -1
with sqlite3.connect('file:' + PATH + '?mode=ro', uri=True) as db:
    last = dt.datetime.fromisoformat(db.execute('SELECT max(occurred_at) FROM events').fetchone()[0])
CONFIG = {'accounts': [{'id': r, 'service': 'gmail', 'email': 'owner@example.com', 'boundary': 'work:Example'} for r in ('work',)], 'timezone': 'UTC'}


def probe(path, out):
    """Asks for the write lock every 3 ms and says when it could not have it."""
    db = sqlite3.connect(path, timeout=0, isolation_level=None)
    since = None
    while True:
        try:
            db.execute('BEGIN IMMEDIATE')
            db.execute('ROLLBACK')
            if since is not None:
                out.put((since, time.monotonic() - since))
            since = None
        except sqlite3.OperationalError:
            since = since or time.monotonic()
        time.sleep(.003)


def forget():
    handle = os.open(PATH, os.O_RDONLY)
    os.fsync(handle)
    os.posix_fadvise(handle, 0, 0, os.POSIX_FADV_DONTNEED)
    os.close(handle)


from machine.store import graph_history  # noqa: E402
graph_history.KEEP = False
blocked = multiprocessing.Queue()
multiprocessing.Process(target=probe, args=(PATH, blocked), daemon=True).start()
DAYS = next((int(a) for a in sys.argv[3:] if a.isdigit()), 3)
for name, days in (('first', 0), ('nothing new', 0), *((f'day {d}', d) for d in range(1, DAYS + 1))):
    if COLD:
        forget()
    now = (last + dt.timedelta(days=days, minutes=1)).isoformat()
    began = time.perf_counter()
    found = graph_apart.work({'path': PATH, 'key': message_seal.load_key(PATH), 'protected': True, 'config': CONFIG, 'now': now, 'team': set(),
                              'kin': {}, 'history': True, 'lock_last': True})
    held = sorted(((float(re.search(r'held=([\d.]+)', x)[1]), re.search(r'holder=(\w+)', x)[1]) for x in found['slow_writes']), reverse=True)
    built = found['built']
    time.sleep(.05)
    waits = []
    while not blocked.empty():
        waits.append(round(blocked.get()[1] * 1000))
    print(json.dumps({'build': name, 'all_s': round(time.perf_counter() - began, 2), 'held_ms': [(h, round(s * 1000)) for s, h in held[:3]], 'blocked_ms': sorted(waits, reverse=True)[:3],
                      'people': built['people'], 'links': built['links'], 'history': built['history'], 'compare_ms': built['passes_ms'].get('compare')}), flush=True)
