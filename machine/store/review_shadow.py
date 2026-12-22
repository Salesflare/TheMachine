"""What OpenClaw would have done with the messages our own engine reviewed (machine/app/review_shadow.py), one row per message: ids
and one word, never a text. A to-do of the shadow is met when one of ours rests on any of its messages. Gone after KEEP_DAYS."""
import datetime as dt
import logging

LOG = logging.getLogger('personal-assistant')
KEEP_DAYS = 30
BEFORE_DAYS = 14  # what a day is compared with


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS review_shadow(run_id TEXT NOT NULL,event_id INTEGER NOT NULL,outcome TEXT NOT NULL,item INTEGER,at TEXT NOT NULL,'
               'PRIMARY KEY(run_id,event_id))')


def _there(db):
    return db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='review_shadow'").fetchone() is not None


def outcomes(answer, ids):
    """{message id: (outcome, which to-do of the answer)} of a batched review's answer, for these messages only."""
    found = dict.fromkeys(ids, ('none', None))
    for key, outcome in (('handled', 'handled'), ('todos', 'todo')):
        entries = answer.get(key) if isinstance(answer, dict) else None
        for n, entry in enumerate(entries if isinstance(entries, list) else []):
            named = entry.get('event_ids') if isinstance(entry, dict) else None
            for one in named if isinstance(named, list) else []:
                if str(one).isdigit() and int(one) in found:
                    found[int(one)] = (outcome, n)
    return found


def keep(db, run_id, found, at, first=0):
    """first: how many to-dos this run's earlier calls had, so an item is one to-do."""
    ensure(db)
    db.executemany('INSERT OR REPLACE INTO review_shadow(run_id,event_id,outcome,item,at) SELECT ?,?,?,?,? WHERE EXISTS(SELECT 1 FROM events WHERE id=?)',
                   [(run_id, event_id, outcome, None if item is None else item + first, at, event_id) for event_id, (outcome, item) in found.items()])


def day(db, date):
    """Counts of one day: messages reviewed, to-dos made from messages, and of the shadow its to-dos and those with none of ours."""
    count = lambda sql: db.execute(sql, (date,)).fetchone()[0]
    out = {'messages': count("SELECT count(DISTINCT e.ref) FROM analyses a JOIN ref_analysis_events e ON e.analysis_id=a.id WHERE a.status='complete' AND date(a.finished_at)=?"),
           'todos': count('SELECT count(DISTINCT s.id) FROM suggestions s JOIN ref_suggestion_events e ON e.suggestion_id=s.id WHERE date(s.created_at)=?')}
    if _there(db):
        rows = db.execute("""SELECT max(EXISTS(SELECT 1 FROM ref_suggestion_events e JOIN suggestions s ON s.id=e.suggestion_id WHERE e.ref=r.event_id))
            FROM review_shadow r WHERE r.outcome='todo' AND date(r.at)=? GROUP BY r.run_id,r.item""", (date,)).fetchall()
        out.update(shadowed=count('SELECT count(*) FROM review_shadow WHERE date(at)=?'), shadow_todos=len(rows), unmet=sum(not row[0] for row in rows))
    return out


def nightly(db, now):
    """The day before in the service log beside the days before it, and the old rows go. Counts only."""
    today = now.astimezone(dt.timezone.utc).date()
    last = day(db, (today - dt.timedelta(days=1)).isoformat())
    before = [day(db, (today - dt.timedelta(days=n)).isoformat()) for n in range(2, BEFORE_DAYS + 2)]
    usual = {key: round(sum(d[key] for d in before) / BEFORE_DAYS, 1) for key in ('messages', 'todos')}
    LOG.info('reviews day=%s messages=%s todos=%s usual_messages=%s usual_todos=%s shadowed=%s shadow_todos=%s unmet=%s', today - dt.timedelta(days=1), last['messages'],
             last['todos'], usual['messages'], usual['todos'], *(last.get(key, '-') for key in ('shadowed', 'shadow_todos', 'unmet')))
    if _there(db):
        db.execute('DELETE FROM review_shadow WHERE datetime(at)<datetime(?)', ((now - dt.timedelta(days=KEEP_DAYS)).isoformat(),))
