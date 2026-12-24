"""A list of messages in the order the dashboard shows them (the next meetings, soonest first, then everything else, newest
first), read only as far as it is looked at. What it costs goes by the messages shown, not by all there are: the messages
are walked by their (account_id, occurred_at) index, and a full row is read only for one that can be shown.

With words, two ways that find the same. Up to FEW matches: all of them, put in order. More (a common word): the newest
messages first, a stretch at a time, asking the word index about that stretch only."""
from __future__ import annotations

import heapq
import itertools
import json
import os
import time

from machine import stamps
from machine.config import LOG
from machine.openclaw_cli import memory_bytes
from machine.sources import browser_history
from machine.store import kinds_held

FEW = 5000  # matches put in order at once; a word that more messages have is common enough to walk from the newest
READ = 50  # full rows per read
STRETCH, STRETCH_MOST = 500, 8000  # messages the word index is asked about at a time, doubling
WALKED = 15000  # looked at without filling the page (a rare kind, a word of long ago): one query finds the rest
LOOKED, LOOKED_SHARE = 3500, 20  # the same for first_ids, which then starts over: this many, or one in 20 of all there are
GAP = 256  # ids this far apart are asked about in one go: a stretch's ids lie together, as messages came in
UPCOMING = "kind='calendar.event' AND occurred_at>=?"
MATCHES = 'SELECT rowid FROM event_search WHERE event_search MATCH ?'
# first_ids. A bound that isn't asked is one every time lies in: that keeps both a search of the time index, where
# "it is NULL or" would read an account from its end
WALK_NEWEST = ("SELECT occurred_at,id FROM events WHERE account_id=:account AND occurred_at>=coalesce(:after,'') "
               "AND occurred_at<coalesce(:before,'~') ORDER BY occurred_at DESC,id DESC")
WALK_OLDEST = ("SELECT occurred_at,id FROM events WHERE account_id=:account AND occurred_at>=coalesce(:after,'') "
               "AND occurred_at<coalesce(:before,'~') ORDER BY occurred_at,id")
OF_KINDS = ("SELECT id FROM events WHERE id IN (SELECT value FROM json_each(:ids)) AND deleted=0 "
            "AND kind IN (SELECT value FROM json_each(:kinds)) "
            "AND (:who IS NULL OR instr(lower(json_extract(metadata,'$.from')),:who) OR instr(lower(json_extract(metadata,'$.to')),:who))")
# Past the walk: without days as one read of the table, which an index only makes a jump for every message
SORT_NEWEST = ("SELECT id FROM events WHERE account_id IN (SELECT value FROM json_each(:accounts)) AND deleted=0 "
               "AND kind IN (SELECT value FROM json_each(:kinds)) "
               "AND (:who IS NULL OR instr(lower(json_extract(metadata,'$.from')),:who) OR instr(lower(json_extract(metadata,'$.to')),:who)) "
               "ORDER BY occurred_at DESC,id DESC LIMIT :limit")
SORT_OLDEST = ("SELECT id FROM events WHERE account_id IN (SELECT value FROM json_each(:accounts)) AND deleted=0 "
               "AND kind IN (SELECT value FROM json_each(:kinds)) "
               "AND (:who IS NULL OR instr(lower(json_extract(metadata,'$.from')),:who) OR instr(lower(json_extract(metadata,'$.to')),:who)) "
               "ORDER BY occurred_at,id LIMIT :limit")
SORT_DAYS_NEWEST = ("SELECT id FROM events WHERE account_id IN (SELECT value FROM json_each(:accounts)) AND deleted=0 "
                    "AND kind IN (SELECT value FROM json_each(:kinds)) AND occurred_at>=coalesce(:after,'') AND occurred_at<coalesce(:before,'~') "
                    "AND (:who IS NULL OR instr(lower(json_extract(metadata,'$.from')),:who) OR instr(lower(json_extract(metadata,'$.to')),:who)) "
                    "ORDER BY occurred_at DESC,id DESC LIMIT :limit")
SORT_DAYS_OLDEST = ("SELECT id FROM events WHERE account_id IN (SELECT value FROM json_each(:accounts)) AND deleted=0 "
                    "AND kind IN (SELECT value FROM json_each(:kinds)) AND occurred_at>=coalesce(:after,'') AND occurred_at<coalesce(:before,'~') "
                    "AND (:who IS NULL OR instr(lower(json_extract(metadata,'$.from')),:who) OR instr(lower(json_extract(metadata,'$.to')),:who)) "
                    "ORDER BY occurred_at,id LIMIT :limit")
# A name in From or To: from an index that has both, small letters, so no message is read to look. The words as the index has them
INDEXES = {
    'events_from_to': "CREATE INDEX IF NOT EXISTS events_from_to ON events(account_id,kind,occurred_at,lower(json_extract(metadata,'$.from')),lower(json_extract(metadata,'$.to'))) "
                      "WHERE deleted=0 AND (lower(json_extract(metadata,'$.from')) IS NOT NULL OR lower(json_extract(metadata,'$.to')) IS NOT NULL)",
    # A channel's or a chat's messages by its id (plain with message protection on): sharing asks, for the threads on a page,
    # whether someone kept private is in the conversation (shared_graph_private.Kept._unit_rows), without a pass over every
    # message. With the time in it, a busy channel's newest messages are read without sorting all it ever had (inbox_threads)
    'events_channel': "CREATE INDEX IF NOT EXISTS events_channel ON events(json_extract(metadata,'$.channel_id'),occurred_at) "
                      "WHERE json_extract(metadata,'$.channel_id') IS NOT NULL",
    'events_chat': "CREATE INDEX IF NOT EXISTS events_chat ON events(json_extract(metadata,'$.chat_id'),occurred_at) "
                   "WHERE json_extract(metadata,'$.chat_id') IS NOT NULL"}
REPLACED = {'events_from_to': 'DROP INDEX IF EXISTS events_from_to', 'events_channel': 'DROP INDEX IF EXISTS events_channel',
            'events_chat': 'DROP INDEX IF EXISTS events_chat'}
NAMED_NEWEST = ("SELECT id FROM events INDEXED BY events_from_to WHERE account_id IN (SELECT value FROM json_each(:accounts)) AND deleted=0 "
                "AND kind IN (SELECT value FROM json_each(:kinds)) AND occurred_at>=coalesce(:after,'') AND occurred_at<coalesce(:before,'~') "
                "AND (lower(json_extract(metadata,'$.from')) IS NOT NULL OR lower(json_extract(metadata,'$.to')) IS NOT NULL) "
                "AND (instr(lower(json_extract(metadata,'$.from')),:who) OR instr(lower(json_extract(metadata,'$.to')),:who)) "
                "ORDER BY occurred_at DESC,id DESC LIMIT :limit")
NAMED_OLDEST = ("SELECT id FROM events INDEXED BY events_from_to WHERE account_id IN (SELECT value FROM json_each(:accounts)) AND deleted=0 "
                "AND kind IN (SELECT value FROM json_each(:kinds)) AND occurred_at>=coalesce(:after,'') AND occurred_at<coalesce(:before,'~') "
                "AND (lower(json_extract(metadata,'$.from')) IS NOT NULL OR lower(json_extract(metadata,'$.to')) IS NOT NULL) "
                "AND (instr(lower(json_extract(metadata,'$.from')),:who) OR instr(lower(json_extract(metadata,'$.to')),:who)) "
                "ORDER BY occurred_at,id LIMIT :limit")
# Some messages only, by their ids or by their words: + keeps SQLite from going through the accounts for them
AMONG_NEWEST = ("SELECT id FROM events WHERE id IN (SELECT value FROM json_each(:among)) AND +account_id IN (SELECT value FROM json_each(:accounts)) AND deleted=0 "
                "AND kind IN (SELECT value FROM json_each(:kinds)) AND +occurred_at>=coalesce(:after,'') AND +occurred_at<coalesce(:before,'~') "
                "AND (:who IS NULL OR instr(lower(json_extract(metadata,'$.from')),:who) OR instr(lower(json_extract(metadata,'$.to')),:who)) "
                "AND (:match IS NULL OR id IN (SELECT rowid FROM event_search WHERE event_search MATCH :match)) "
                "ORDER BY occurred_at DESC,id DESC LIMIT :limit")
AMONG_OLDEST = ("SELECT id FROM events WHERE id IN (SELECT value FROM json_each(:among)) AND +account_id IN (SELECT value FROM json_each(:accounts)) AND deleted=0 "
                "AND kind IN (SELECT value FROM json_each(:kinds)) AND +occurred_at>=coalesce(:after,'') AND +occurred_at<coalesce(:before,'~') "
                "AND (:who IS NULL OR instr(lower(json_extract(metadata,'$.from')),:who) OR instr(lower(json_extract(metadata,'$.to')),:who)) "
                "AND (:match IS NULL OR id IN (SELECT rowid FROM event_search WHERE event_search MATCH :match)) "
                "ORDER BY occurred_at,id LIMIT :limit")
WORDS_NEWEST = ("SELECT id FROM events WHERE id IN (SELECT rowid FROM event_search WHERE event_search MATCH :match) AND +account_id IN (SELECT value FROM json_each(:accounts)) "
                "AND deleted=0 AND kind IN (SELECT value FROM json_each(:kinds)) AND +occurred_at>=coalesce(:after,'') AND +occurred_at<coalesce(:before,'~') "
                "AND (:who IS NULL OR instr(lower(json_extract(metadata,'$.from')),:who) OR instr(lower(json_extract(metadata,'$.to')),:who)) "
                "ORDER BY occurred_at DESC,id DESC LIMIT :limit")
WORDS_OLDEST = ("SELECT id FROM events WHERE id IN (SELECT rowid FROM event_search WHERE event_search MATCH :match) AND +account_id IN (SELECT value FROM json_each(:accounts)) "
                "AND deleted=0 AND kind IN (SELECT value FROM json_each(:kinds)) AND +occurred_at>=coalesce(:after,'') AND +occurred_at<coalesce(:before,'~') "
                "AND (:who IS NULL OR instr(lower(json_extract(metadata,'$.from')),:who) OR instr(lower(json_extract(metadata,'$.to')),:who)) "
                "ORDER BY occurred_at,id LIMIT :limit")


def rows(db, accounts, current, *, match=None, kinds=None, since='', days=None):
    """The messages of these accounts, in order, one at a time: stop reading and the rest is never looked at. match: an
    FTS expression (message_seal.match), None for no words. current: from when a meeting is still to come."""
    accounts, bounds, args = list(dict.fromkeys(accounts)), '', []
    if kinds:
        accounts = kinds_held.accounts(db, accounts, kinds)
    if since:
        bounds, args = bounds + ' AND occurred_at>=?', [*args, since]
    if days:
        bounds, args = bounds + ' AND occurred_at>=? AND occurred_at<?', [*args, *days]
    narrow = [json.dumps(accounts), *([json.dumps(list(kinds))] if kinds else [])]
    few = None
    if match is not None:
        # in one row: each row read waits for the other work in the process
        few = json.loads(db.execute('SELECT json_group_array(rowid) FROM (' + MATCHES + ' LIMIT ?)', (match, FEW + 1)).fetchone()[0])
        if len(few) > FEW:
            few = None
    if few is not None:
        heads = db.execute('SELECT id,occurred_at,' + UPCOMING + ' AS upcoming FROM events WHERE id IN (SELECT value FROM json_each(?)) '
                           'AND account_id IN (SELECT value FROM json_each(?))' + (' AND kind IN (SELECT value FROM json_each(?))' if kinds else '')
                           + bounds, (current, json.dumps(few), *narrow, *args)).fetchall()
        heads.sort(key=lambda r: r[0], reverse=True)
        ids = [r[0] for r in sorted((r for r in heads if r[2]), key=lambda r: r[1])]
        ids += [r[0] for r in sorted((r for r in heads if not r[2]), key=lambda r: r[1], reverse=True)]
        yield from _read(db, ids, narrow, kinds)
        return
    if not kinds or 'calendar.event' in kinds:
        # +account_id: by the meetings' own index, not each account's messages
        asked = f' AND EXISTS({MATCHES} AND rowid=events.id)' if match is not None else ''
        ids = (r[0] for r in db.execute(f'SELECT id FROM events WHERE {UPCOMING} AND +account_id IN (SELECT value FROM json_each(?)){bounds}{asked} '
                                        'ORDER BY occurred_at,id DESC', (current, narrow[0], *args, *([match] if match is not None else []))))
        yield from _read(db, ids, narrow, kinds)
    walks = [db.execute(f'SELECT occurred_at,id FROM events WHERE account_id=?{bounds} ORDER BY occurred_at DESC,id DESC', (a, *args))
             for a in accounts]
    walk = heapq.merge(*(map(tuple, w) for w in walks), reverse=True)
    size, walked = STRETCH, 0
    while stretch := list(itertools.islice(walk, size)):
        ahead = [i for at, i in stretch if at >= current]
        meetings = {r[0] for r in db.execute("SELECT id FROM events WHERE id IN (SELECT value FROM json_each(?)) AND kind='calendar.event'",
                                             (json.dumps(ahead),))} if ahead else set()  # shown above
        ids = [i for _, i in stretch if i not in meetings]
        if match is not None and walked >= 0:
            found = _matching(db, match, ids)
            ids = [i for i in ids if i in found]
        yield from _read(db, ids, narrow, kinds)
        size, walked = min(size * 2, STRETCH_MOST), walked + len(stretch)
        if (kinds or match is not None) and walked >= WALKED:
            within, asked = (f'+account_id IN (SELECT value FROM json_each(?)) AND id IN ({MATCHES})', [match]) if match is not None else (
                'account_id IN (SELECT value FROM json_each(?))', [])
            walk = map(tuple, db.execute(f'SELECT occurred_at,id FROM events WHERE {within} {bounds} ' + ('AND kind IN (SELECT value FROM json_each(?)) ' if kinds else '')
                                         + 'AND occurred_at<=? AND (occurred_at,id)<(?,?) ORDER BY occurred_at DESC,id DESC',
                                         (narrow[0], *asked, *args, *narrow[1:], stretch[-1][0], *stretch[-1])))
            walked = float('-inf')  # and these match already


READ_ALL = "SELECT count(json_extract(metadata,'$.from')) FROM events NOT INDEXED"
READ_AGAIN = 3  # seconds


def ensure(db):
    """At a start: a new database's indexes. One with messages keeps those it has, and late makes the rest."""
    empty = not db.execute('SELECT 1 FROM events LIMIT 1').fetchone()
    for name, sql in INDEXES.items():
        if empty or name != 'events_from_to':
            db.execute(sql)


def late(connect):
    """The indexes a database with messages lacks, or has from before the time was in them: once, while pages are answered
    (serve.late_indexes); what asks does without until then. The messages are read through first, which holds up nobody:
    making an index holds the write lock, and most of its time is reading from the disk. A second read says how long that
    will be, some three times as long at most: a database too large for this computer's memory would keep every write
    waiting for minutes, so it goes on without. That is kept, with the database's size and the memory: those reads are minutes
    of disk on just such a computer, so a later start does them again only once either is clearly better."""
    with connect() as db:
        have = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='index' AND instr(sql,'occurred_at')")}
        missing = [name for name in INDEXES if name not in have]
        path = next(r[2] for r in db.execute('PRAGMA database_list') if r[1] == 'main')
        size, memory = os.path.getsize(path), memory_bytes() or 8 * 2 ** 30  # not told (Windows): an ordinary computer's
        if missing:
            was_size, was_memory = stamps.counter(db, 'indexes_left_size'), stamps.counter(db, 'indexes_left_memory')
            if was_size and size > was_size * .75 and memory < was_memory * 1.25:
                return
            db.execute(READ_ALL).fetchone()
            began = time.monotonic()
            db.execute(READ_ALL).fetchone()
            left_out = time.monotonic() - began > READ_AGAIN
    if missing and left_out:
        LOG.info('message indexes left out: the database is too large for the memory here')
        if size > memory / 2:  # one that fits was slow for another reason (a busy start), and is soon read again
            with connect() as db:
                stamps.note(db, 'indexes_left_size', size)
                stamps.note(db, 'indexes_left_memory', memory)
        return
    for name in missing:
        with connect() as db:  # both or neither: until the new one is there, the old one answers
            db.execute('BEGIN IMMEDIATE')
            db.execute(REPLACED[name])
            db.execute(INDEXES[name])


def by_name(db):
    """Whether a name can be looked for in the index of From and To."""
    return db.execute("SELECT 1 FROM sqlite_master WHERE type='index' AND name='events_from_to'").fetchone() is not None


def first_ids(db, accounts, kinds, limit, *, after=None, before=None, oldest=False, who=None, among=None, match=None):
    """The ids of the first `limit` messages of these kinds, newest first or oldest first (after: from then on, before:
    until then). who: small letters that are in From or To. among: only these ids. match: only with these words (an FTS
    expression). Without ids or words the same walk, from either end. What these accounts hardly have: past
    LOOKED messages (more on a large store, unless a name is asked for: that has its index) one query sorts all there is
    of it, which reads every message of the accounts."""
    accounts, after, before = kinds_held.accounts(db, dict.fromkeys(accounts), kinds), after or None, before or None
    asked = {'after': after, 'before': before, 'limit': limit, 'who': who, 'match': match,
             'kinds': json.dumps(list(kinds)), 'accounts': json.dumps(list(accounts)), 'among': json.dumps(list(among or ()))}
    if among is not None:
        return [r[0] for r in db.execute(AMONG_OLDEST if oldest else AMONG_NEWEST, asked)]
    if match is not None:
        return [r[0] for r in db.execute(WORDS_OLDEST if oldest else WORDS_NEWEST, asked)]
    walks = [db.execute(WALK_OLDEST if oldest else WALK_NEWEST, {'account': a, 'after': after, 'before': before}) for a in accounts]
    walk = heapq.merge(*(map(tuple, w) for w in walks), reverse=not oldest)
    named = who is not None and by_name(db)
    most = LOOKED if named else max(LOOKED, (db.execute('SELECT max(id) FROM events').fetchone()[0] or 0) // LOOKED_SHARE)
    found, walked, size = [], 0, STRETCH
    while len(found) < limit and (stretch := [i for _, i in itertools.islice(walk, size)]):
        if walked >= most:
            last, first = ((NAMED_NEWEST, NAMED_OLDEST) if named else (SORT_DAYS_NEWEST, SORT_DAYS_OLDEST) if after or before
                           else (SORT_NEWEST, SORT_OLDEST))
            return [r[0] for r in db.execute(first if oldest else last, asked)]
        keep = {r[0] for r in db.execute(OF_KINDS, {**asked, 'ids': json.dumps(stretch)})}
        found += [i for i in stretch if i in keep]
        size, walked = min(size * 2, STRETCH_MOST), walked + len(stretch)
    return found[:limit]


def _matching(db, match, ids):
    """Which of these messages match, by asking the word index about the stretches of ids they lie in."""
    found, start, last = set(), None, None
    for i in [*sorted(ids), None]:
        if last is not None and (i is None or i - last > GAP):
            found.update(r[0] for r in db.execute(MATCHES + ' AND rowid BETWEEN ? AND ?', (match, start, last)))
            start = i
        elif start is None:
            start = i
        last = i
    return found


def _read(db, ids, narrow, kinds):
    """The full rows of these messages, in their order, leaving out deleted ones and hidden browser history."""
    ids = iter(ids)
    sql = ('SELECT e.* FROM events e WHERE e.id IN (SELECT value FROM json_each(?)) AND e.account_id IN (SELECT value FROM json_each(?))'
           + (' AND e.kind IN (SELECT value FROM json_each(?))' if kinds else '') + ' AND e.deleted=0 AND ' + browser_history.SHOWN.format(e='e'))
    while batch := list(itertools.islice(ids, READ)):
        found = {r['id']: r for r in db.execute(sql, (json.dumps(batch), *narrow))}
        yield from (found[i] for i in batch if i in found)
