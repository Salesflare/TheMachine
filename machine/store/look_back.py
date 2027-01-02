"""The look back: once per new person, when the first look read the whole week and found fewer than FEW to-dos.

People with little mail opened an empty page and nothing more came of it: a question someone asked them two weeks ago, or a
bill that is due next week, came in later as history (machine/store/history.py), which no review reads. So up to MOST of the
mails of the last DAYS days are read once as signals, by the usual review and its usual rules: it may well find nothing.

Which ones is told without a model (pick):
- what still lies ahead: a bill, a booking or other mail (never a mailing) with a date that hasn't passed;
- a person who asked the owner something and got no answer in that thread.

It is the last part of the first look itself (App.first_dig): the month's mail is read right then, ahead of the ordinary
history (App.history_month), and its review follows at once. When that read was cut short (a rate limit, its time or its
number of messages) and there is still no to-do, it chooses once more, when the ordinary history reaches that far back or
after WAIT_HOURS."""
import datetime as dt
import json
import re

from machine import said_dates
from machine.meetings import bookings
from machine.store import review_wait, todo_likely
from machine.store.events import SET_ASIDE_AFTER

DAYS, MOST = 30, 40
FEW = 3          # with this many to-dos there is something to do: no look back
AHEAD = 15       # at most this many of them for what still lies ahead, so newsletters with a date never crowd out people
READ_AHEAD = 60  # and it chooses them from the newest so many: bills and bookings first
WAIT_HOURS = 24  # for the history to reach DAYS back; then what is there
NEW_DAYS = 7     # a first look that ended longer ago than this gets none
READ = 3000      # the newest mails it chooses from
MARK = 'look_back'  # the milestone: when it ran, and {'ids': what it chose, 'again': its read was cut short}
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


def whole(db, account_id, begin):
    """Whether the look back read all of this mailbox since `begin`: the month it reads ahead of the ordinary history is here, though that has not come so far."""
    mark = db.execute('SELECT at,detail FROM milestones WHERE name=?', (MARK,)).fetchone()
    page = mark and db.execute('SELECT at FROM milestones WHERE name=?', ('first_page:' + account_id,)).fetchone()
    if not page or page[0] > mark[0] or json.loads(mark[1] or '{}').get('again'):
        return False
    return begin >= (dt.datetime.fromisoformat(mark[0]) - dt.timedelta(days=DAYS)).isoformat()


def due(db, accounts, current, looking):
    """'now': the first look is at it (looking(): App.first_dig read the week), or ended within NEW_DAYS with fewer than FEW
    to-dos and never looked back. 'again': its read was cut short, there is no to-do yet and the history is there. Else None."""
    marks = dict(db.execute("SELECT name,at FROM milestones WHERE name IN ('first_dig_done','look_back')").fetchall())
    again, ended = MARK in marks, marks.get('first_dig_done')
    if not accounts or again and looked(db):
        return None
    since = ended or marks.get(MARK)
    if since and since < (current - dt.timedelta(days=NEW_DAYS)).isoformat():
        return None
    if db.execute("SELECT 1 FROM analyses WHERE status IN ('running','retryable') LIMIT 1").fetchone():
        return None
    if not again and not ended:
        return 'now' if looking() else None
    if db.execute('SELECT count(*) FROM (SELECT 1 FROM suggestions LIMIT ?)', (FEW,)).fetchone()[0] >= (1 if again else FEW):
        return None
    if not again:
        return 'now'
    return 'again' if reached(db, accounts, current) or since < (current - dt.timedelta(hours=WAIT_HOURS)).isoformat() else None


def kept(db):
    """What the milestone keeps ({'ids', 'again'}); None before it ran."""
    row = db.execute('SELECT detail FROM milestones WHERE name=?', (MARK,)).fetchone()
    try:
        return json.loads(row[0] or '{}') if row else None
    except ValueError:
        return {}


def chosen(db):
    """The ids it chose, as a set; None before it ran."""
    found = kept(db)
    return None if found is None else set(found.get('ids') or ())


def looked(db):
    """Whether it ran and the month was all there to choose from."""
    found = kept(db)
    return found is not None and not found.get('again')


def unread(db, accounts=None):
    """The ids it chose that no review read yet (of these accounts); None before it ran."""
    ids = chosen(db)
    return {r[0] for r in db.execute('SELECT id FROM events WHERE analyzed_version<version AND deferrals<? AND id IN (SELECT value FROM json_each(?)) '
                                     'AND (? IS NULL OR account_id IN (SELECT value FROM json_each(?)))',
                                     (SET_ASIDE_AFTER, json.dumps(sorted(ids)), *[None if accounts is None else json.dumps(list(accounts))] * 2))} if ids else ids
