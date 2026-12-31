"""The days past what the calendars are read in (30 days ahead, machine/sources/calendar.py), read live when someone looks at them: the
Calendar tab, or a model asked about such a day. Kept in memory only, a few minutes fresh, never stored as messages: a year of every
calendar's repeating events would reach the reviews, the Graph, the embeddings and the token bill for days nobody asked about.

Read in blocks of four weeks, one read at a time per calendar, so a slow or failing one holds up no other. Someone paging through the
weeks asks for the page they are on: what an earlier page still waited for is dropped (Ahead.ask, page). What was read stays on show
while it is read again, and when that fails.

What a source leaves out (the owner's exclusions, titles) is left out here too. An event has its stored id when it is stored, else one
from FIRST_ID on: no message ever has one that high, and JavaScript still counts it exactly."""
from __future__ import annotations

import contextlib
import datetime as dt
import hashlib
import json
import logging
import threading
import time

from machine.meetings import calendar_busy
from machine.sources import exclusions, ms_graph
from machine.sources.calendar import Calendar, calendar_event
from machine.sources.reading import OTHER_CALENDAR_READERS
import timeutil

LOG = logging.getLogger('personal-assistant')
BLOCK = dt.timedelta(days=28)
START = dt.datetime(2024, 1, 1, tzinfo=dt.timezone.utc)
RUN, PAGES = 4, 5            # blocks in one read; pages of one block, a hundred events each
FRESH, RETRY = 300, 60       # seconds a block is shown without reading it again; before one that failed is tried again by itself
SLOW = 20                    # seconds after which a calendar still being read counts as not read, for now
KEPT, AT_ONCE = 400, 6       # blocks in memory; calendars read at the same time
FIRST_ID = 2 ** 52


def event_id(account_id, source_id):
    return FIRST_ID + int(hashlib.sha256(f'{account_id}\0{source_id}'.encode()).hexdigest()[:12], 16)


def is_ahead(value):
    return isinstance(value, int) and value >= FIRST_ID


def blocks(start, end):
    first, last = (start - START) // BLOCK, (end - START - dt.timedelta(microseconds=1)) // BLOCK
    return list(range(first, last + 1))


def span(block):
    return START + block * BLOCK, START + (block + 1) * BLOCK


def window(config, account, start, end, pages=PAGES, rules=()):
    """(events, cut) of one calendar between two moments, read from its source now; cut: there were more pages than that."""
    source, found, token = Calendar(config, account), [], None
    # no change marker: this read starts no sync (caldav_calendar.page_of)
    live = {'ahead': True} if account.get('transport') in OTHER_CALENDAR_READERS else {}
    with ms_graph.budget(SLOW) if account.get('service') == 'outlook_calendar' else contextlib.nullcontext():
        zone = source.profile().get('timeZone') or str(timeutil.local_tz())  # and that the sign-in is still of this address
        for _ in range(pages):
            page = source.get('events.list', {'singleEvents': True, 'maxResults': 100, 'timeMin': start.isoformat(), 'timeMax': end.isoformat(), **live,
                                              **({'pageToken': token} if token else {})})
            for raw in page.get('items') or []:
                if not isinstance(raw, dict) or raw.get('status') == 'cancelled' or not raw.get('start') or not raw.get('end'):
                    continue
                event = calendar_event(account, raw, zone)
                if not exclusions.excluded_by_rules(rules, event) and not exclusions.calendar_title_excluded(account, event['title']):
                    found.append(event)
            token = page.get('nextPageToken')
            if not token:
                break
    return found, bool(token)


def _slim(event):
    return {'id': event_id(event['account_id'], event['source_id']), 'account_id': event['account_id'], 'source_id': event['source_id'],
            'kind': event['kind'], 'title': event['title'], 'occurred_at': event['occurred_at'], 'metadata': event['metadata']}


def _overlaps(event, start, end):
    begins = calendar_busy.moment(event['occurred_at'])
    until = calendar_busy.moment(event['metadata'].get('end_at')) or begins
    return begins < end and (until > start or begins >= start)


class Found:
    """What one ask found: the events (rows), from when on each calendar's days were all read just now (whole), the calendars that
    couldn't be read (missed), whether some still are (reading), and with ask's look whether any isn't in memory (unread)."""

    def __init__(self, needed=False):
        self.needed, self.rows, self.whole, self.missed, self.reading, self.unread = needed, [], {}, [], False, False

    def join(self, stored):
        """Stored rows (dicts with id, account_id, source_id, occurred_at) with these: an event that is stored keeps its id and says what
        its calendar says now, and one its calendar no longer has on days it was read whole is left out."""
        live = {(r['account_id'], r['source_id']): r for r in self.rows}
        out = []
        for r in stored:
            now = live.pop((r['account_id'], r['source_id']), None)
            if now:
                now['id'] = r['id']
                out.append(now)
            elif not (r['account_id'] in self.whole and calendar_busy.moment(r['occurred_at']) >= self.whole[r['account_id']]):
                out.append(r)
        return sorted([*out, *live.values()], key=lambda r: (r['occurred_at'], r['id']))

    @property
    def done(self):
        return self.needed and not self.missed and not self.reading and not self.unread

    def unstored(self):
        return [r for r in self.rows if is_ahead(r['id'])]


class Ahead:
    def __init__(self, read, current=lambda account: True, clock=time.monotonic):
        """read(account, start, end) -> (events, cut). current(account): whether it is still connected, as this very object."""
        self.read, self.current, self.clock = read, current, clock
        self.lock, self.slots = threading.Condition(), threading.Semaphore(AT_ONCE)
        self.blocks = {}   # (account id, block) -> {'account', 'rules', 'events', 'at', 'cut'}
        self.failed = {}   # (account id, block) -> when
        self.since = {}    # (account id, block) -> when it was first waited for
        self.page = {}     # account id -> the blocks the page on show waits for
        self.asked = {}    # account id -> the blocks a model waits for
        self.going = set()
        self.changes = {}  # account id -> how often an event of it was changed here (put)

    def _have(self, account, rules, block):
        have = self.blocks.get((account['id'], block))
        return have if have and have['account'] is account and have['rules'] == rules else None

    def _state(self, account, rules, block):
        """'read', 'missed' or None (to be read)."""
        key, have, at = (account['id'], block), self._have(account, rules, block), self.clock()
        if have and at - have['at'] < FRESH:
            return 'missed' if have['cut'] else 'read'
        return 'missed' if at - self.failed.get(key, -RETRY) < RETRY else None

    def ask(self, wanted, start, end, wait=0, page=False, again=False, look=False):
        """wanted: [(account, its rules, from when on it isn't read)]. Reads what isn't in memory, for at most `wait` seconds here; the rest
        goes on. page: this is all the Calendar shows now. again: also what failed a moment ago. look: only what is there."""
        needs = [(account, rules, max(start, until), blocks(max(start, until), end)) for account, rules, until in wanted if until < end]
        found = Found(bool(needs))
        with self.lock:
            if page:
                self.page = {}
            if not look:
                for account, rules, _, its in needs:
                    if again:
                        for b in its:
                            self.failed.pop((account['id'], b), None)
                    missing = {b for b in its if self._state(account, rules, b) is None}
                    if missing:
                        into = self.page if page else self.asked
                        into[account['id']] = into.get(account['id'], set()) | missing
                        for b in missing:
                            self.since.setdefault((account['id'], b), self.clock())
                        if account['id'] not in self.going:
                            self.going.add(account['id'])
                            threading.Thread(target=self._work, args=(account, rules), name='calendar-ahead', daemon=True).start()
            until = self.clock() + wait
            while (left := until - self.clock()) > 0 and any(self._open(*need) for need in needs):
                self.lock.wait(left)
            for account, rules, since, its in needs:
                states, seen = [self._state(account, rules, b) for b in its], set()
                for b in its:
                    for event in (self._have(account, rules, b) or {'events': ()})['events']:
                        if event['source_id'] not in seen and calendar_busy.moment(event['occurred_at']) >= since and _overlaps(event, start, end):
                            seen.add(event['source_id'])
                            found.rows.append(dict(event))
                if all(s == 'read' for s in states):
                    found.whole[account['id']] = since
                elif look:
                    found.unread = True
                elif self._open(account, rules, since, its):
                    found.reading = True
                else:
                    found.missed.append(account)
        return found

    def _open(self, account, rules, _since, its):
        """Whether this calendar is still being read for these blocks, and not for too long already."""
        return any(self._state(account, rules, b) is None and self.clock() - self.since.get((account['id'], b), self.clock()) < SLOW for b in its)

    def _work(self, account, rules):
        """One calendar's reads, one after the other, until nobody waits for more."""
        name = account['id']
        while True:
            with self.lock:
                want = sorted(b for b in self.page.get(name, set()) | self.asked.get(name, set()) if self._state(account, rules, b) is None)
                if not want:
                    self.page.pop(name, None)
                    self.asked.pop(name, None)
                    self.going.discard(name)
                    self.since = {k: at for k, at in self.since.items() if k[0] != name}
                    self.lock.notify_all()
                    return
                run = [b for i, b in enumerate(want[:RUN]) if b == want[0] + i]
                change = self.changes.get(name, 0)
            start, end = span(run[0])[0], span(run[-1])[1]
            made = None
            try:
                with self.slots:
                    events, cut = self.read(account, start, end)
                made = {b: [_slim(e) for e in events if _overlaps(e, *span(b))] for b in run}
            except Exception as error:  # noqa: BLE001 - its days say so; the others go on
                LOG.warning('calendar ahead not read account=%s error=%s', name, type(error).__name__)
            with self.lock:
                if made is not None and change != self.changes.get(name, 0):
                    continue  # changed here while it was read: read again
                for b in run:
                    key = (name, b)
                    self.since.pop(key, None)
                    if made is None or not self.current(account):
                        self.failed[key] = self.clock()
                        continue
                    self.failed.pop(key, None)
                    self.blocks[key] = {'account': account, 'rules': rules, 'at': self.clock(), 'cut': cut, 'events': made[b]}
                for key in sorted(self.blocks, key=lambda k: self.blocks[k]['at'])[:-KEPT]:
                    del self.blocks[key]
                self.lock.notify_all()

    def put(self, account_id, source_id, event=None):
        """An event The Machine itself added or changed (None: took off), in what is in memory as well."""
        with self.lock:
            self.changes[account_id] = self.changes.get(account_id, 0) + 1
            for (name, block), have in self.blocks.items():
                if name == account_id:
                    have['events'] = [e for e in have['events'] if e['source_id'] != source_id]
                    if event and _overlaps(event, *span(block)):
                        have['events'].append(_slim(event))

    def event(self, number):
        """(account, event) of one shown before by its id, or None."""
        with self.lock:
            return next(((have['account'], dict(e)) for have in self.blocks.values() for e in have['events']
                         if e['id'] == number and self.current(have['account'])), None)


def boundary(db, account_id, current):
    """From when on a calendar's days aren't read (its checkpoint's read_until)."""
    row = db.execute('SELECT state FROM checkpoints WHERE account_id=?', (account_id,)).fetchone()
    try:
        state = json.loads(row['state'] or '{}') if row else {}
    except ValueError:
        state = {}
    return calendar_busy.moment(state.get('read_until') or (state.get('time_max') if state.get('mode') == 'incremental' else None)) \
        or current + dt.timedelta(days=calendar_busy.OLD_DAYS)
