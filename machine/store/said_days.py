"""Which days a message names: "on 2026-12-25", "25/12", "12月25日". So "what clashes with those days" finds the messages about them by
an index, whenever they were sent.

Only a date written in digits is read here, by code, the same in every language. A day in words ("the 12th of March", "next Friday") is
never guessed: the ones the review read are on its promises and to-dos (`due`), and a question looks for the others by their words, as
its model writes them (machine/search/looks.py). A list of month names would hold for the languages somebody thought of.

- event_days: a day and a message's id, nothing else. Not the day it was sent, which the message has itself.
- Written with the message (machine/store/events.py commit_page), over what an earlier reading of it named. It goes with the message:
  triggers on events, whoever deletes.
- The messages from before the table are read newest first, a few seconds each ten minutes (walk). The newest id still to
  read is in data_stamps (LEFT), 0 once all are."""
import datetime as dt
import json
import re
import time

from machine import kinds, stamps

KINDS = frozenset(kinds.of(family=kinds.MAIL) + kinds.of(family=kinds.CHAT) + kinds.of(family=kinds.MEETING, flag='markdown'))  # of a meeting its notes, not what was said word for word
MOST = 12         # days of one message: one that names more is a list, about none of them
CHARS = 20_000    # of its text
FAR = 180         # days: a date without a year further off than this from when it was sent may be another year's
PART = 500        # older messages read at a time, without the write lock
SECONDS = 3       # of a step
DAY_READ = 400    # a day's newest messages looked through for those of some accounts
LEFT = 'event_days_left'
SCHEMA = (
    'CREATE TABLE IF NOT EXISTS event_days(day TEXT NOT NULL,event_id INTEGER NOT NULL,PRIMARY KEY(day,event_id)) WITHOUT ROWID',
    'CREATE INDEX IF NOT EXISTS event_days_event ON event_days(event_id)',
)
TRIGGERS = {
    'event_days_deleted': 'CREATE TRIGGER event_days_deleted AFTER UPDATE OF deleted ON events WHEN new.deleted=1 BEGIN '
                          'DELETE FROM event_days WHERE event_id=new.id; END',
    'event_days_gone': 'CREATE TRIGGER event_days_gone AFTER DELETE ON events BEGIN DELETE FROM event_days WHERE event_id=old.id; END',
}

ON = ('SELECT d.event_id FROM (SELECT event_id FROM event_days WHERE day=:day ORDER BY event_id DESC LIMIT :read) d '
      'CROSS JOIN events e ON e.id=d.event_id WHERE e.deleted=0 AND e.account_id IN (SELECT value FROM json_each(:accounts)) ORDER BY d.event_id DESC LIMIT :limit')

_ISO = re.compile(r'(?<![\d/.-])(20\d\d)([-/.])(\d{1,2})\2(\d{1,2})(?![\d/-])')
_YEAR_LAST = re.compile(r'(?<![\d/.-])(\d{1,2})([-/.])(\d{1,2})\2(20\d\d|\d\d)(?![\d/-])')
_CJK = re.compile(r'(?:(20\d\d)\s*[年년]\s*)?(?<!\d)(\d{1,2})\s*[月월]\s*(\d{1,2})\s*[日号일]')
_SHORT = re.compile(r'(?<![\d/.,:-])(\d{1,2})(?:/(\d{1,2})(?![\d/%])|\.\s?(\d{1,2})\.(?!\d))')
_NO_DAY = {(24, 7), (1, 2), (1, 3), (2, 3), (1, 4), (3, 4)}  # "24/7" and parts of a whole


def _day(year, month, day):
    try:
        return dt.date(year, month, day)
    except ValueError:
        return None


def _near(month, day, sent):
    found = [d for y in (sent.year - 1, sent.year, sent.year + 1) if (d := _day(y, month, day)) and abs((d - sent).days) <= FAR]
    return min(found, key=lambda d: abs((d - sent).days), default=None)


def named(text, sent):
    """The days a text written on `sent` names in digits. "4/12" is the 4th of December to some and April 12 to others: both, since who
    reads them reads the message too."""
    text, out = str(text or '')[:CHARS], set()
    for m in _ISO.finditer(text):
        out.add(_day(int(m[1]), int(m[3]), int(m[4])))
    for m in _YEAR_LAST.finditer(text):
        year = int(m[4]) if len(m[4]) == 4 else 2000 + int(m[4])
        if len(m[4]) == 2 and abs(year - sent.year) > 2:  # a number, not a year
            continue
        out |= {_day(year, int(m[3]), int(m[1]))} | ({_day(year, int(m[1]), int(m[3]))} if m[2] == '/' else set())
    for m in _CJK.finditer(text):
        out.add(_day(int(m[1]), int(m[2]), int(m[3])) if m[1] else _near(int(m[2]), int(m[3]), sent))
    for m in _SHORT.finditer(text):
        a, b = int(m[1]), int(m[2] or m[3])
        if m[2] and (a, b) in _NO_DAY:
            continue
        out |= {_near(b, a, sent)} | ({_near(a, b, sent)} if m[2] else set())
    days = sorted(d.isoformat() for d in out - {None, sent})
    return days if len(days) <= MOST else []


def _sent(occurred_at):
    try:
        return dt.date.fromisoformat(str(occurred_at)[:10])
    except ValueError:
        return None


def ensure(db):
    """The table, at a start. Without it or one of its triggers before, everything is still to be read."""
    have = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE name LIKE 'event_days%'")}
    for sql in SCHEMA:
        db.execute(sql)
    for name, sql in TRIGGERS.items():
        if name not in have:
            db.execute(sql)
    if {'event_days', *TRIGGERS} - have:
        db.execute('DELETE FROM event_days')
        _mark(db, db.execute('SELECT coalesce(max(id),0) FROM events').fetchone()[0])


def _mark(db, left):
    stamps.put(db, LEFT, left)


def left(db):
    """The newest message still to read, 0 when all are."""
    row = db.execute('SELECT n FROM data_stamps WHERE name=?', (LEFT,)).fetchone()
    return row[0] if row else 0


def write(db, event_id, event):
    """The days a message just stored names, over those its earlier reading did. In its own transaction."""
    db.execute('DELETE FROM event_days WHERE event_id=?', (event_id,))
    sent = _sent(event['occurred_at'])
    if event['kind'] in KINDS and not event['deleted'] and sent:
        db.executemany('INSERT OR IGNORE INTO event_days(day,event_id) VALUES(?,?)', [(d, event_id) for d in named(f"{event['title']}\n{event['body']}", sent)])


def walk(connect, seconds=SECONDS):
    """One step over the messages from before the table, newest first: read a part, then written in a moment. One that changed in between
    has its days from its new reading. Returns whether more are left."""
    until = time.monotonic() + seconds
    while True:
        with connect() as db:
            top = left(db)
            if not top:
                return False
            rows = db.execute('SELECT id,kind,occurred_at,title,body,version,deleted FROM events WHERE id<=? ORDER BY id DESC LIMIT ?', (top, PART)).fetchall()
        found = [(d, r['id'], r['version']) for r in rows if r['kind'] in KINDS and not r['deleted'] and (sent := _sent(r['occurred_at']))
                 for d in named(f"{r['title']}\n{r['body']}", sent)]
        with connect() as db:
            db.execute('BEGIN IMMEDIATE')
            db.executemany('INSERT OR IGNORE INTO event_days(day,event_id) SELECT ?,id FROM events WHERE id=? AND version=? AND deleted=0', found)
            _mark(db, rows[-1]['id'] - 1 if len(rows) == PART else 0)
        if time.monotonic() >= until:
            return len(rows) == PART


def on(db, day, accounts, limit):
    """The newest messages of these accounts that name this day, at most `limit`, among the DAY_READ newest that do."""
    return [r[0] for r in db.execute(ON, {'day': day, 'read': DAY_READ, 'accounts': json.dumps(list(accounts)), 'limit': limit})]
