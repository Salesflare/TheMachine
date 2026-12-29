"""What of a review's claim really reached the model. A message counts as read only when an answer brought it: one on a
page the review never asked for stays unreviewed (missing), and one in an answer that OpenClaw cut after all is
unreviewed again (Store.answers_cut), once per version, so a message that can't come through doesn't come back forever.

The app's one-shot reviews and reviews from before this have nothing noted here and end as they did."""
import json

from timeutil import now


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS review_given(analysis_id TEXT NOT NULL, event_id INTEGER NOT NULL, length INTEGER NOT NULL, '
               'PRIMARY KEY(analysis_id,event_id))')
    db.execute('CREATE INDEX IF NOT EXISTS review_given_event ON review_given(event_id)')  # a deletion goes by the message
    db.execute('CREATE TABLE IF NOT EXISTS review_cut(event_id INTEGER NOT NULL, version INTEGER NOT NULL, at TEXT NOT NULL, PRIMARY KEY(event_id,version))')


def note(db, analysis_id, event_ids, length):
    """These came in an answer of this length (the longest one counts). analysis_id None: the review that runs."""
    ensure(db)
    row = None if analysis_id else db.execute("SELECT id FROM analyses WHERE status='running' ORDER BY started_at LIMIT 1").fetchone()
    analysis_id = analysis_id or (row and row[0])
    if analysis_id:
        db.executemany('INSERT INTO review_given VALUES(?,?,?) ON CONFLICT(analysis_id,event_id) DO UPDATE SET length=max(length,excluded.length)',
                       [(analysis_id, int(i), int(length)) for i in event_ids])


def missing(db, analysis_id, items, reviewed):
    """The reviewed items no answer brought, as {event id: page}."""
    ensure(db)
    given = {r[0] for r in db.execute('SELECT event_id FROM review_given WHERE analysis_id=?', (analysis_id,))}
    return {i['id']: i.get('page', 0) for i in items if i['id'] in reviewed and not i.get('excluded') and i['id'] not in given} if given else {}


def question(analysis_id, left):
    pages = sorted(set(left.values()))
    return (f"Not finished yet. These messages of this claim were never read: {sorted(left)}. Read page{'s' if len(pages) > 1 else ''} "
            f"{', '.join(map(str, pages))} with analysis_page (analysis_id \"{analysis_id}\", page, and row_offset as next_row_offset says), judge "
            'them, then finish again.')


def cut(db, owner_session, owner_run, kept):
    """The messages of this run's review that came in an answer about as long as what was kept of a cut one, or longer,
    and weren't given back for it before: [(event id, version)], noted as given back now."""
    ensure(db)
    row = db.execute("SELECT id,items FROM analyses WHERE owner_session=? AND owner_run=? AND status='complete' ORDER BY finished_at DESC LIMIT 1",
                     (owner_session, owner_run)).fetchone()
    if not row:
        return []
    long = {r[0] for r in db.execute('SELECT event_id FROM review_given WHERE analysis_id=? AND length>=?', (row[0], int(kept * 0.9)))}
    found = [(i['id'], i['version']) for i in json.loads(row[1]) if i['id'] in long and not i.get('excluded') and not i.get('deferred')]
    return [f for f in found if db.execute('INSERT OR IGNORE INTO review_cut VALUES(?,?,?)', (*f, now())).rowcount]


def forget(db):
    """What ended more than a week ago needs no note any more."""
    ensure(db)
    db.execute("DELETE FROM review_given WHERE analysis_id NOT IN (SELECT id FROM analyses WHERE status IN ('running','retryable') "
               "OR finished_at>=datetime('now','-7 days'))")
