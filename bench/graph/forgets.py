"""What the day summaries keep after a delete, before any build: python3 bench/graph/forgets.py EMPTY_FOLDER
Builds a store with version "live", then deletes, edits and forgets as the app does, and looks right after each commit."""
import contextlib
import json
import sqlite3
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stores  # noqa: E402

folder = Path(sys.argv[1]).resolve()
folder.mkdir(parents=True, exist_ok=True)
h = stores.ready(folder)
store, _ = h.make(folder / 'store', 'h', 400, live=200)


def built():
    subprocess.run([sys.executable, str(HERE / 'build_once.py'), str(store.path), 'live'], check=True, capture_output=True)


def one(sql, *args):
    with store.connect() as db:
        return db.execute(sql, args).fetchone()[0]


TABLES = ('graph_day_parts', 'graph_day_own')
BLOBS = {'graph_day_parts': ('scan', 'sums', 'events'), 'graph_day_own': ('own',)}
built()
with contextlib.closing(sqlite3.connect(store.path)) as db:  # as on disk: the app's own connection opens what it reads
    raw = [bytes(v) if not isinstance(v, str) else v.encode() for t in TABLES for r in db.execute(f"SELECT {','.join(BLOBS[t])} FROM {t}") for v in r]
    print('summaries:', {t: db.execute(f'SELECT count(*) FROM {t}').fetchone()[0] for t in TABLES}, '| readable address or name in them:', sum(b'example' in v or b'{"' in v[:3] for v in raw), 'of', len(raw))
for what, sql in (('marked deleted', 'UPDATE events SET deleted=1 WHERE id=?'), ('removed outright', 'DELETE FROM events WHERE id=?')):
    for history in (0, 1):
        event, day = one(f"SELECT id FROM events WHERE history={history} AND deleted=0 LIMIT 1"), None
        key = one("SELECT substr(occurred_at,1,10)||CASE history WHEN 1 THEN '' ELSE 'L' END FROM events WHERE id=?", event)
        before = [one(f'SELECT count(*) FROM {t} WHERE day=?', key) for t in TABLES]
        with store.connect() as db:
            db.execute(sql, (event,))
        print(what, 'history' if history else 'live', '| its day kept before:', before, 'after the commit:', [one(f'SELECT count(*) FROM {t} WHERE day=?', key) for t in TABLES])
    built()
import graph  # noqa: E402
with store.connect() as db:
    top = db.execute("SELECT id FROM graph_nodes WHERE kind='person' ORDER BY strength DESC LIMIT 1").fetchone()[0]
    graph.delete_person(db, top, h.CONFIG, h.NOW.isoformat())
print('a person forgotten | summaries left:', [one(f'SELECT count(*) FROM {t}') for t in TABLES])
built()
print('after the next build | the person is in the graph:', one('SELECT count(*) FROM graph_nodes WHERE id=?', top))
with store.connect() as db:
    found = [json.loads(r[0]) for r in db.execute('SELECT sums FROM graph_day_parts')]
print('... or counted in a summary made after:', sum(top in s['ids'] for s in found), 'of', len(found))
print('... or named there as somebody a rule left out:', sum(top in s['extra'] for s in found))
