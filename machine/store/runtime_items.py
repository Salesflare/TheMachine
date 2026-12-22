"""What a to-do's session holds, item by item as the model gets it, in The Machine's own database: the next run in the
same session (the owner's note in its chat, a continued task) continues from here. Not run_record.py, which keeps what
a person reads of a run and stays for good: this is the working copy, sealed at rest (message_seal.DERIVED), and goes
KEEP_DAYS after its last turn once its to-do is closed (retention.py). No model reasoning is kept. Items folded into a
summary stay, marked.

The owner's deletes reach it with the rest of a run's detail (experience.py). A session goes whole as soon as one item
in it must go: the ones after it can repeat what it said, and a half conversation is none the model can go on with. The
next run in that to-do is told that its earlier work is not there (machine/engine/runner.py)."""
from __future__ import annotations

import datetime as dt
import json

import journal_scrub

SCHEMA = '''CREATE TABLE IF NOT EXISTS runtime_items(
  id INTEGER PRIMARY KEY,session TEXT NOT NULL,run_id TEXT NOT NULL,item TEXT NOT NULL,folded INTEGER NOT NULL DEFAULT 0,at TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS runtime_items_session ON runtime_items(session,folded);
CREATE INDEX IF NOT EXISTS runtime_items_run ON runtime_items(run_id);'''
KEEP_DAYS = 30
LOST = 'Interrupted before its result was known. Check what is there now before doing it again.'


def ensure(db):
    for statement in SCHEMA.split(';')[:-1]:
        db.execute(statement)


class Record:
    def __init__(self, connect, session, run_id, now):
        self.connect, self.session, self.run_id, self.now = connect, session, run_id, now
        self.began = False  # whether this run has a row: if it then has none, the session was deleted while it ran

    def items(self):
        """The session so far. A call whose result never came (the app stopped in the middle) gets one that says so:
        the API refuses a call without."""
        with self.connect() as db:
            items = [json.loads(row[0]) for row in db.execute('SELECT item FROM runtime_items WHERE session=? AND folded=0 ORDER BY id', (self.session,))]
        answered = {i['call_id'] for i in items if i.get('type') == 'function_call_output'}
        out = []
        for item in items:
            out.append(item)
            if item.get('type') == 'function_call' and item['call_id'] not in answered:
                out.append({'type': 'function_call_output', 'call_id': item['call_id'], 'output': json.dumps({'error': LOST})})
        return out

    def add(self, items):
        with self.connect() as db:
            self._write(db, items)

    def fold(self, items):
        """These items in the place of everything so far (engine/src/run.rs fold)."""
        with self.connect() as db:
            db.execute('UPDATE runtime_items SET folded=1 WHERE session=?', (self.session,))
            self._write(db, items)

    def _write(self, db, items):
        if self.began and not known(db, self.run_id):
            return  # deleted while it ran: what this run still says may repeat it
        self.began = True
        db.executemany('INSERT INTO runtime_items(session,run_id,item,at) VALUES(?,?,?,?)',
                       [(self.session, self.run_id, journal_scrub.dumps(db, item, keep=('call_id', 'type', 'name'), ensure_ascii=False), self.now())
                        for item in items if item.get('type') != 'reasoning'])


def known(db, run_id):
    """Whether this loop ever ran this run: after a restart, one that is no longer running is lost."""
    return db.execute('SELECT 1 FROM runtime_items WHERE run_id=? LIMIT 1', (run_id,)).fetchone() is not None


def _there(db):
    return db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='runtime_items'").fetchone() is not None


def _go(db, picked, args):
    return db.execute(f'DELETE FROM runtime_items WHERE session IN ({picked})', args).rowcount


def forget(db, ids):
    """The sessions these jobs ran in (a run's id or its session's) go. Returns how many rows."""
    ids = json.dumps(sorted({str(i) for i in ids or () if i}))
    if ids == '[]' or not _there(db):
        return 0
    return _go(db, 'SELECT session FROM runtime_items WHERE run_id IN (SELECT value FROM json_each(?1)) UNION SELECT value FROM json_each(?1)', (ids,))


def forget_rows(db, rowids):
    """The sessions that hold these rows go."""
    return _go(db, 'SELECT session FROM runtime_items WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(rowids)),)) if rowids and _there(db) else 0


def forget_mentions(db, about, loose=None):
    """The sessions with an item that names what was deleted go. about(text) -> True when a text names it; loose:
    {job id: a looser test} for the to-dos about it."""
    if not _there(db):
        return 0
    loose, found = loose or {}, []
    for rowid, session, run_id, item in db.execute('SELECT id,session,run_id,item FROM runtime_items').fetchall():
        tests = [about, *(loose[job] for job in {session, run_id} if job in loose)]
        if any(test(text) for test in tests for text in _texts(item)):
            found.append(rowid)
    return forget_rows(db, found)


def _texts(item):
    """An item as kept, and its texts as the model read them: a name can sit behind a JSON escape."""
    try:
        value = json.loads(item)
    except (TypeError, ValueError):
        return [str(item or '')]
    content = value.get('content')
    parts = content if isinstance(content, list) else [{'text': content}]
    texts = [value.get('output'), value.get('arguments'), *(p.get('text') for p in parts if isinstance(p, dict))]
    for text in [t for t in texts if isinstance(t, str) and t[:1] in '[{']:
        try:
            texts.append(json.dumps(json.loads(text), ensure_ascii=False))
        except ValueError:
            pass
    return [item, *(t for t in texts if isinstance(t, str))]


def prune(connect, now, closed, days=KEEP_DAYS):
    """The nightly pass (retention.run): sessions with nothing new for `days` go once their to-do is closed (closed: those
    statuses) or gone. An open to-do keeps its session, however old."""
    cutoff = (now.astimezone(dt.timezone.utc) - dt.timedelta(days=days)).isoformat()
    marks = ','.join('?' * len(closed))
    with connect() as db:
        return _go(db, f"""SELECT i.session FROM runtime_items i GROUP BY i.session HAVING max(datetime(i.at))<datetime(?)
            AND NOT EXISTS(SELECT 1 FROM preparation_runs r JOIN suggestions s ON s.id=r.suggestion_id
                           WHERE coalesce(r.session_job_id,r.job_id)=i.session AND s.status NOT IN ({marks}))""", (cutoff, *closed)) if _there(db) else 0
