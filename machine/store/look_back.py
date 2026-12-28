"""The look back: once per new person, when the first look read the whole week and nothing in it needed them.

People with little mail opened an empty page and nothing more came of it: a question someone asked them two weeks ago, or a
bill that is due next week, came in later as history (machine/store/history.py), which no review reads. So up to MOST of the
mails of the last DAYS days are read once as signals, by the usual review and its usual rules: it may well find nothing.

Which ones is told without a model (pick):
- what still lies ahead: a bill, a booking or other mail (never a mailing) with a date that hasn't passed;
- a person who asked the owner something and got no answer in that thread.

It waits until the mailboxes' history reaches that far back, at most WAIT_HOURS, so it never holds up the first look or setup."""
import datetime as dt
import json
import re

from machine import said_dates
from machine.meetings import bookings
from machine.store import review_wait, todo_likely

DAYS, MOST = 30, 40
AHEAD = 15       # at most this many of them for what still lies ahead, so newsletters with a date never crowd out people
READ_AHEAD = 60  # and it chooses them from the newest so many: bills and bookings first
WAIT_HOURS = 24  # for the history to reach DAYS back; then what is there
NEW_DAYS = 7     # a first look that ended longer ago than this gets none
READ = 3000      # the newest mails it chooses from
MARK = 'look_back'  # the milestone: when it ran, and {'ids': what it chose}
ASIDE = {'SENT', 'DRAFT', 'SPAM', 'TRASH', 'CATEGORY_PROMOTIONS', 'CATEGORY_SOCIAL', 'CATEGORY_FORUMS'}
NUMBERED = re.compile(r'(?<!\d)(?<!\d[./-])(\d{1,2})[./-](\d{1,2})[./-](20\d\d)(?!\d|[./-]\d)')


def ahead(text, today):
    """Whether a text names a day from today on, at most said_dates.FAR days away. Day and month in numbers count either way
    round: it only chooses what a review reads."""
    days = [found[1] for found in said_dates.dates(text, today)]
    for a, b, year in NUMBERED.findall(text):
        for day, month in ((a, b), (b, a)):
            try:
                days.append(dt.date(int(year), int(month), int(day)))
            except ValueError:
                continue
    return any(0 <= (day - today).days <= said_dates.FAR for day in days)


def due_ahead(row, meta, today):
    """2: a bill or a booking whose day is still to come; 1: anything else with such a day that isn't a mailing's, in any
    language; 0: neither."""
    from machine.admin import sieve  # it reads the Graph's modules, which read this Store's
    title, body = str(row['title'] or ''), str(row['body'] or '')[:8000]
    if not ahead(title + '\n' + body, today):
        return 0
    return 2 if len(sieve.signs(title, body, meta)) > 1 or bookings.looks_booked(title, meta.get('from'), body) else 0 if meta.get('list_unsubscribe') else 1


def asked(store, db, row, own):
    """A person asked the owner something, and the owner never answered in that thread."""
    words = todo_likely.words(row)
    return bool((words['question'] or words['ask']) and not words['courtesy'] and store.need_rank(row, own) == 0
                and not review_wait.mail_wait(todo_likely.metadata(row), row['title'] or '', None) and not store.answered(db, row))


def pick(store, db, accounts, current, today):
    """The ids it reads, at most MOST, newest first within each kind: one mail per thread, its newest."""
    since = (current - dt.timedelta(days=DAYS)).isoformat()
    rows = [dict(r) for r in db.execute("SELECT * FROM events WHERE account_id IN (SELECT value FROM json_each(?)) AND kind='gmail.message' AND deleted=0 "
                                        'AND occurred_at>=? AND occurred_at<=? ORDER BY occurred_at DESC,id DESC LIMIT ?',
                                        (json.dumps(list(accounts)), since, current.isoformat(), READ))]
    own, threads, coming, people = store.review_own_addresses(db), set(), [], []
    for row in rows:
        meta = todo_likely.metadata(row)
        thread = (row['account_id'], meta.get('thread_id') or row['source_id'])
        if thread in threads:
            continue
        threads.add(thread)
        if not row['history'] or meta.get('from_me') or ASIDE & set(meta.get('labels') or ()):
            continue  # a mail of the past week was read already
        if len(people) < MOST and asked(store, db, row, own):
            people.append(row['id'])
        elif len(coming) < READ_AHEAD and (kind := due_ahead(row, meta, today)):
            coming.append((-kind, len(coming), row['id']))
    return ([i for *_, i in sorted(coming)[:AHEAD]] + people)[:MOST]


def reached(db, accounts, current):
    """Whether these mailboxes' history goes DAYS back, or is all there."""
    since = (current - dt.timedelta(days=DAYS)).isoformat()
    found = {r[0]: r[1] or (r[2] or '9999') <= since for r in db.execute(
        "SELECT account_id,done_at,oldest FROM history_backfill WHERE updated_at<>'' AND account_id IN (SELECT value FROM json_each(?))", (json.dumps(list(accounts)),))}
    return all(found.get(a) for a in accounts)


def due(db, accounts, current):
    """Whether it goes now: the first look ended within NEW_DAYS without a to-do, none came since, nothing waits for a
    review, and the history is there."""
    marks = dict(db.execute("SELECT name,at FROM milestones WHERE name IN ('first_dig_done','look_back')").fetchall())
    ended = marks.get('first_dig_done')
    if not accounts or not ended or MARK in marks or ended < (current - dt.timedelta(days=NEW_DAYS)).isoformat():
        return False
    if db.execute('SELECT 1 FROM suggestions LIMIT 1').fetchone() or db.execute("SELECT 1 FROM analyses WHERE status IN ('running','retryable') LIMIT 1").fetchone():
        return False
    return reached(db, accounts, current) or ended < (current - dt.timedelta(hours=WAIT_HOURS)).isoformat()


def choose(store, accounts, current, today):
    """The ids it hands to the next review, maybe none; None while it isn't due. App.look_back_step keeps that it ran."""
    with store.connect() as db:
        return pick(store, db, accounts, current, today) if due(db, accounts, current) else None


def chosen(db):
    """The ids it chose, as a set; None before it ran."""
    row = db.execute('SELECT detail FROM milestones WHERE name=?', (MARK,)).fetchone()
    try:
        return set(json.loads(row[0] or '{}').get('ids') or ()) if row else None
    except ValueError:
        return set()
