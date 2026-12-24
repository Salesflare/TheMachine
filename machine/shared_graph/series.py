"""Which meetings repeat one another and who is on each, for whether someone kept private is on any of a series (private.py:
Kept.private_among). Both are sealed, so a person's page with one repeating meeting on it opened every meeting in the
calendars, each time: seconds, for whoever the owner meets most.

Kept in memory: per meeting its series and its people, never who is private. That, and which meetings are there and in
which accounts, is looked up at each question, so a choice of the owner counts at the next one. When a meeting came, went or
changed (stamps.CALENDAR_TOLD), each one's stored text is compared, and only the changed ones are opened."""
import array
import json
import os
import threading
import time

from machine import stamps

MOST = 200_000  # more meetings than this aren't kept: read as before
SLICE = 1000


class _Kept:
    """What was read at one mark. ids, texts (a hash of each one's stored metadata) and which are in step; which is the
    place in entries of (series, the addresses it is from and to, everyone on it), 0 for a meeting of no series."""

    def __init__(self, at, ids, texts, which, entries):
        self.at, self.ids, self.texts, self.which, self.entries = at, ids, texts, which, entries


_NOW, _LOCK = {'kept': None}, threading.Lock()


def _at(db):
    """(database, counter), or None when the counter isn't kept here or this connection has changes of its own open."""
    if db.in_transaction:
        return None
    mark = stamps.calendar_told(db)
    if mark is None:
        return None
    try:
        file = os.stat(mark[0])
    except OSError:
        return None
    return (mark[0], file.st_dev, file.st_ino), mark[1]


def _read(db, at, before, pause):
    from machine.shared_graph import private  # noqa: PLC0415 - it asks this module
    cursor = db.cursor()
    cursor.row_factory = None  # as stored: nothing is opened to see what changed
    now = {}  # {meeting: a hash of its stored text}
    for event, text in cursor.execute("SELECT id,metadata FROM events WHERE kind='calendar.event'"):
        now[event] = hash(text)
        if len(now) > MOST:
            return None
    entries, places, had, people = [None], {None: 0}, {}, {}
    if before is not None and before.at[0] == at[0]:
        had = {event: (text, before.entries[k]) for event, text, k in zip(before.ids, before.texts, before.which)}
    said = {event: had[event][1] for event, text in now.items() if event in had and had[event][0] == text}
    new = [event for event in now if event not in said]
    for start in range(0, len(new), SLICE):
        if start and pause:
            time.sleep(pause)  # a page that needs none of this goes first
        cursor, opened, rows = stamps._raw(db, 'SELECT id,kind,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(new[start:start + SLICE]),))
        for row in rows:
            now[row[0]] = hash(row[2])  # of the very text opened here: it may have changed since the read above
            event, kind, text = opened(cursor, row) if opened else row
            metadata = json.loads(text or '{}')
            unit = private.unit_of(kind, metadata, event)
            said[event] = (unit, tuple(sorted({people.setdefault(a, a) for a in private.addresses(metadata)})),
                             tuple(sorted({people.setdefault(a, a) for a in private.item_people(metadata)}))) if unit.startswith('cal:') else None
    ids, texts, which = array.array('q'), array.array('q'), array.array('l')
    for event, entry in said.items():  # one that went meanwhile isn't kept
        if entry not in places:
            places[entry] = len(entries)
            entries.append(entry)
        ids.append(event)
        texts.append(now[event])
        which.append(places[entry])
    return _Kept(at, ids, texts, which, entries)


def _kept(db, pause=0):
    at = _at(db)
    if at is None:
        return None
    with _LOCK:  # who asks meanwhile waits for the one read, in place of a second
        kept = _NOW['kept']
        if kept is None or kept.at != at:
            kept = _NOW['kept'] = _read(db, at, kept, pause)
        return kept


def ahead(db):
    """Read ahead of the first page that asks (SharedGraph.graph_ready)."""
    _kept(db, 0.02)


def private_on(scope, db, units):
    """(by address, by an item's people, by link) as Kept.private_among has it, for these series ('cal:...'), or None
    when they can't be kept here: every meeting is read then."""
    for _ in range(3):
        kept = _kept(db)
        found = None if kept is None else _found(kept, scope, db, units)
        if found is None or _at(db) == kept.at:
            return found
    return None  # the calendars keep changing between what is kept and which meetings are there


def _found(kept, scope, db, units):
    found, asked = (set(), set(), set()), {}

    def private(address):
        if address not in asked:
            asked[address] = bool(scope.private_address(address))
        return asked[address]
    series = {k: entry for k, entry in enumerate(kept.entries) if entry and entry[0] in units}
    mine = {event: k for event, k in zip(kept.ids, kept.which) if k in series}
    if not mine:
        return found
    plain, items = ({k for k, entry in series.items() if any(map(private, entry[part]))} for part in (1, 2))
    linked = scope.private_events
    for (event,) in db.execute('SELECT id FROM events WHERE +deleted=0 AND +account_id IN (SELECT value FROM json_each(?)) AND id IN (SELECT value FROM json_each(?))',
                               (json.dumps(sorted(scope.accounts)), json.dumps(list(mine)))).fetchall():
        k = mine[event]
        for part, there in zip(found, (k in plain, k in plain or k in items, event in linked)):
            if there:
                part.add(series[k][0])
    return found
