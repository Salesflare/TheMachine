"""What a to-do's session holds, item by item in the engine's own shapes (engine/src/model.rs: message, call, result), so it can go on with another model, in The Machine's own database: the next run in the
same session (the owner's note in its chat, a continued task) continues from here. Not machine/runs/run_record.py, which keeps what
a person reads of a run and stays for good: this is the working copy, sealed at rest (message_seal.DERIVED), and goes
KEEP_DAYS after its last turn once its to-do is closed (retention.py). No model reasoning is kept. Items folded into a
summary stay, marked.

What is taken out of it: `cleaned`, always, whatever `journal_scrub` says for the record.

The owner's deletes reach it with the rest of a run's detail (machine/runs/experience.py). A session goes whole as soon as one item
in it must go: the ones after it can repeat what it said, and a half conversation is none the model can go on with. The
next run in that to-do is told that its earlier work is not there (machine/engine/runner.py)."""
from __future__ import annotations

import datetime as dt
import json
import re

from machine import journal_scrub
from machine.config import LOG
from machine.store import model_use

SCHEMA = '''CREATE TABLE IF NOT EXISTS runtime_items(
  id INTEGER PRIMARY KEY,session TEXT NOT NULL,run_id TEXT NOT NULL,item TEXT NOT NULL,folded INTEGER NOT NULL DEFAULT 0,at TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS runtime_items_session ON runtime_items(session,folded);
CREATE INDEX IF NOT EXISTS runtime_items_run ON runtime_items(run_id);
CREATE TABLE IF NOT EXISTS runtime_runs(
  id TEXT PRIMARY KEY,session TEXT NOT NULL,kind TEXT NOT NULL,provider TEXT,model TEXT,at TEXT NOT NULL,resumed INTEGER NOT NULL DEFAULT 0,
  status TEXT,error TEXT,gone INTEGER NOT NULL DEFAULT 0,background INTEGER NOT NULL DEFAULT 1,thinking TEXT);
CREATE INDEX IF NOT EXISTS runtime_runs_session ON runtime_runs(session);'''
KEEP_DAYS = 30
VERSION = 'engine_version'  # in milestones: the version that ran last, as only a release with our engine writes it
FOLD = 2  # `folded` of what a fold wrote: in view; 1: replaced by it, out of view
LOST = 'Interrupted before its result was known. Check what is there now before doing it again.'
CODE_GONE = '[one-time code not kept: read the message again for the newest]'
# A link as text or as JSON writes it (\\u0026 is its &)
LINK = re.compile(r'https?://(?:[^\s"\'<>\\]|\\u0026)+')
# What never stays in a link either: the names OpenClaw's transcripts lose too (openclaw-plugin/keep/secret-redaction.ts)
LINK_SECRET = re.compile(r'(?i)\b(password|passwd|passphrase|client[_-]?secret|api[_-]?key|(?:access|refresh|session|auth|id)[_-]?token)=(?!\[redacted)[^&#;\\]+')


def cleaned(item):
    """An item as it is kept for the next turn: no keys, tokens or passwords, as in OpenClaw's own transcripts, and no
    one-time code. A link stays whole (journal_scrub takes its token out of the record kept for good): "open that link"
    in the next turn needs it."""
    links = []

    def aside(match):
        links.append(LINK_SECRET.sub(lambda m: f'{m[1]}={journal_scrub.mark(journal_scrub.SECRET)}', without_shapes(match[0])))
        return f'https://link{len(links) - 1}.invalid'

    def back(text):
        return re.sub(r'https://link(\d+)\.invalid', lambda m: links[int(m[1])], text).replace(journal_scrub.mark(journal_scrub.CODE), CODE_GONE)

    def clean(key, value):
        if key in ('id', 'call', 'type', 'name'):
            return value
        return back(journal_scrub.scrub(LINK.sub(aside, value), key, 1)) if isinstance(value, str) else journal_scrub.scrub(value, key, 1)

    return {key: clean(key, value) for key, value in item.items()}


def without_shapes(link):
    """A link without a password for its site or a provider's own key in it."""
    return journal_scrub._URL_PASSWORD.sub(lambda m: m[1] + journal_scrub.mark(journal_scrub.SECRET) + m[3], journal_scrub._shapes(link))


def ensure(db):
    for statement in SCHEMA.split(';')[:-1]:
        db.execute(statement)
    model_use.ensure(db)


def open_run(db, run_id, session, kind, provider, model, at, background=True, thinking=None):
    """A run our engine takes. Its row says so for good (known), what became of it (status), and that it went on once."""
    db.execute('INSERT OR REPLACE INTO runtime_runs(id,session,kind,provider,model,at,background,thinking) VALUES(?,?,?,?,?,?,?,?)',
               (run_id, session, kind, provider, model, at, background, thinking))


def run(db, run_id):
    row = db.execute('SELECT session,kind,provider,model,resumed,status,error,background,thinking FROM runtime_runs WHERE id=?', (run_id,)).fetchone()
    return {**dict(zip(('session', 'kind', 'provider', 'model', 'resumed', 'status', 'error'), row)), 'background': bool(row[7]), 'thinking': row[8]} if row else None


def last_error(db, session):
    row = db.execute("SELECT error FROM runtime_runs WHERE session=? AND status IS NOT NULL ORDER BY at DESC,rowid DESC LIMIT 1", (session,)).fetchone()
    return row and row[0]


def mark(db, run_id, **values):
    for name in values:
        if name not in ('resumed', 'status', 'error'):
            raise ValueError('not a column of a run that changes')
        db.execute(f'UPDATE runtime_runs SET {name}=? WHERE id=?', (values[name], run_id))


class Record:
    def __init__(self, connect, session, run_id, now):
        self.connect, self.session, self.run_id, self.now = connect, session, run_id, now

    def items(self):
        """The session so far. A call whose result never came (the app stopped in the middle) gets one that says so:
        the API refuses a call without."""
        return [item for _, item in self.by_run()]

    def by_run(self):
        """The same, each with the id of its run."""
        with self.connect() as db:
            rows = [(row[0], json.loads(row[1])) for row in db.execute('SELECT run_id,item FROM runtime_items WHERE session=? AND folded<>1 ORDER BY id', (self.session,))]
        answered = {i['call'] for _, i in rows if i.get('type') == 'result'}
        out = []
        for run, item in rows:
            out.append((run, item))
            if item.get('type') == 'call' and item['id'] not in answered:
                out.append((run, {'type': 'result', 'call': item['id'], 'output': json.dumps({'error': LOST})}))
        return out

    def left(self):
        """Of this run, still in view: (its items, the calls among them without a result, when the last was kept, and the items
        since its last fold: what a fold kept can be an earlier run's, its finished save too, so it never says how this one ended)."""
        with self.connect() as db:
            rows = db.execute('SELECT item,at,folded FROM runtime_items WHERE run_id=? AND folded<>1 ORDER BY id', (self.run_id,)).fetchall()
        items = [json.loads(row[0]) for row in rows]
        answered = {i['call'] for i in items if i.get('type') == 'result'}
        return items, [i for i in items if i.get('type') == 'call' and i['id'] not in answered], rows[-1][1] if rows else None, [i for i, row in zip(items, rows) if not row[2]]

    def add(self, items):
        with self.connect() as db:
            self._write(db, items)

    def fold(self, items):
        """These items in the place of everything so far (engine/src/run.rs fold)."""
        with self.connect() as db:
            db.execute('UPDATE runtime_items SET folded=1 WHERE session=?', (self.session,))
            self._write(db, items, FOLD)

    def _write(self, db, items, folded=0):
        rows = [(self.session, self.run_id, folded, json.dumps(cleaned(item), ensure_ascii=False), self.now(), self.run_id)
                for item in items if item.get('type') != 'thought']
        # Not once its session was deleted while it ran: what this run still says may repeat it. Looked at and written in one
        # statement: a delete can't come in between.
        db.executemany('INSERT INTO runtime_items(session,run_id,folded,item,at) SELECT ?,?,?,?,? WHERE NOT EXISTS(SELECT 1 FROM runtime_runs WHERE id=? AND gone)', rows)


def known(db, run_id):
    """Whether our engine had this run."""
    return db.execute('SELECT 1 FROM runtime_runs WHERE id=?', (run_id,)).fetchone() is not None


def had(db, session):
    """Whether our engine had a run of this session."""
    return db.execute('SELECT 1 FROM runtime_runs WHERE session=? LIMIT 1', (session,)).fetchone() is not None


def forget_run(db, run_id):
    """Our engine never began this run."""
    db.execute('DELETE FROM runtime_runs WHERE id=?', (run_id,))


def unanswered(db, run_id):
    """A run that is queued again and never got a word back: its question goes from the session, for the next one asks it anew.
    Each try at a plan's limit left one, until the session was too long for the model (a week at a limit) or cost that much more."""
    kept = [json.loads(row[0]) for row in db.execute('SELECT item FROM runtime_items WHERE run_id=?', (run_id,))] if _there(db) else []
    if kept and all(item.get('type') == 'message' and item.get('role') == 'user' for item in kept):
        db.execute('DELETE FROM runtime_items WHERE run_id=?', (run_id,))


def _there(db):
    return db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='runtime_items'").fetchone() is not None


def any_kept(db):
    return _there(db) and db.execute('SELECT 1 FROM runtime_items LIMIT 1').fetchone() is not None


def _go(db, picked):
    """The sessions in these rows go: how many rows of theirs."""
    sessions = (json.dumps([row[0] for row in picked]),)
    db.execute('UPDATE runtime_runs SET gone=1 WHERE session IN (SELECT value FROM json_each(?))', sessions)
    return db.execute('DELETE FROM runtime_items WHERE session IN (SELECT value FROM json_each(?))', sessions).rowcount


def came_back(db):
    """Once at each start: all sessions go when a release that doesn't know them ran since they were kept (somebody went back
    to an older one, and updated again). What the owner deleted there never reached them. Every release writes which version
    ran last (preparation_version, machine/app/preparation.py retry_after_update); one with our engine writes VERSION beside it,
    in the same statement. So the two only differ after a release that wrote the first alone. Returns whether they did: then the store makes them
    the same again (machine/store/core.py)."""
    # In one statement: a backup opens the database too, maybe right while an update writes both
    if not db.execute("SELECT 1 FROM milestones r LEFT JOIN milestones o ON o.name=? WHERE r.name='preparation_version' AND o.detail IS NOT r.detail", (VERSION,)).fetchone():
        return False
    if gone := _go(db, db.execute('SELECT DISTINCT session FROM runtime_items').fetchall()):
        LOG.info('engine sessions emptied after an older release rows=%s', gone)
    return True


def forget(db, ids):
    """The sessions these jobs ran in (a run's id or its session's) go. Returns how many rows."""
    ids = json.dumps(sorted({str(i) for i in ids or () if i}))
    if ids == '[]' or not _there(db):
        return 0
    return _go(db, db.execute('''SELECT session FROM runtime_items WHERE run_id IN (SELECT value FROM json_each(?1))
        UNION SELECT session FROM runtime_runs WHERE id IN (SELECT value FROM json_each(?1)) UNION SELECT value FROM json_each(?1)''', (ids,)))


def forget_rows(db, rowids):
    """The sessions that hold these rows go."""
    if not rowids or not _there(db):
        return 0
    return _go(db, db.execute('SELECT DISTINCT session FROM runtime_items WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(rowids)),)))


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
    texts = [value.get('text'), value.get('output'), value.get('arguments')]
    for text in [t for t in texts if isinstance(t, str) and t[:1] in '[{']:
        try:
            texts.append(json.dumps(json.loads(text), ensure_ascii=False))
        except ValueError:
            pass
    return [item, *(t for t in texts if isinstance(t, str))]


def prune(connect, now, closed, days=KEEP_DAYS):
    """The nightly pass (retention.run): sessions with nothing new for `days` go once their to-do is closed (closed: those
    statuses) or gone. An open to-do keeps its session, however old. A session no to-do goes on in (a review) goes after a day: it is
    kept only for a run cut off halfway."""
    cutoff = (now.astimezone(dt.timezone.utc) - dt.timedelta(days=days)).isoformat()
    with connect() as db:
        if not _there(db):
            return 0
        gone = _go(db, db.execute("""SELECT i.session FROM runtime_items i GROUP BY i.session HAVING max(datetime(i.at))<datetime(?)
            AND NOT EXISTS(SELECT 1 FROM preparation_runs r JOIN suggestions s ON s.id=r.suggestion_id
                           WHERE coalesce(r.session_job_id,r.job_id)=i.session AND s.status NOT IN (SELECT value FROM json_each(?)))""", (cutoff, json.dumps(list(closed)))))
        gone += _go(db, db.execute("SELECT i.session FROM runtime_items i JOIN runtime_runs r ON r.id=i.run_id WHERE r.kind!='preparation' GROUP BY i.session HAVING max(datetime(i.at))<datetime(?)",
                    ((now.astimezone(dt.timezone.utc) - dt.timedelta(days=1)).isoformat(),)))
        db.execute('DELETE FROM runtime_runs WHERE datetime(at)<datetime(?) AND session NOT IN (SELECT session FROM runtime_items)', (cutoff,))
        model_use.nightly(db, now)
        return gone
