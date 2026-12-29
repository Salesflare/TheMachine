"""Work or Personal per Inbox conversation (docs/help/inbox.md), judged by what it is about, not only the account it
came in on: a work chat on WhatsApp shows under Work, a family chat under Personal.

No model call: it reads what the Machine already decided, in order.
1. The owner's own move in the Inbox (inbox_areas, one row per thread) always wins, and stays.
2. A conversation on a Work account is Work: the company owns work mail.
3. The review's word on the conversation: its newest to-do the review placed in Work or Personal (or the owner moved
   there), else its newest promise's area (todo_areas.said).
4. The Graph's people in it (graph_events, direct): Work when everyone whose side is known is Work, Personal when they
   are all Personal. A mix says nothing.
5. Otherwise the account's own side, as before.
Steps 3 to 5 are kept in memory per thread with the newest message they read (Seen), and judged again once a newer
message is there, or once what they read changed: a new or moved to-do, a promise, a Graph build (stamp). A list
load only reads, never waits for the write lock.

Only the Inbox's list reads it. Sharing never does: what a Work Fleet gets still follows the accounts and the
sharing review (machine/shared_graph/core.py), so a Work chat on a Personal account is not shared for showing under Work."""
import json
import sqlite3

from machine.store import list_refs
from machine.store.facts import suggestion_scope

AREAS = ('work', 'personal')
SEEN = 20_000  # threads kept in memory before it starts over


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS inbox_areas(thread TEXT PRIMARY KEY, account_id TEXT NOT NULL, area TEXT NOT NULL, '
               'event_id INTEGER NOT NULL, at TEXT NOT NULL)')
    db.execute('CREATE INDEX IF NOT EXISTS inbox_areas_event ON inbox_areas(event_id)')  # a deletion goes by the message


def moved(db, thread):
    """The owner's own Work or Personal for a conversation, None when they never moved it."""
    row = db.execute('SELECT area FROM inbox_areas WHERE thread=?', (thread,)).fetchone()
    return row[0] if row else None


def move(db, thread, row, area, at):
    """The owner moves a conversation to Work or Personal (row: its newest message); it stays there."""
    if area not in AREAS:
        raise ValueError('area is work or personal')
    db.execute('INSERT OR REPLACE INTO inbox_areas(thread,account_id,area,event_id,at) VALUES(?,?,?,?,?)',
               (thread, row['account_id'], area, row['id'], at))


class Seen:
    """What steps 3 to 5 found per thread, for as long as what they read stays the same (stamp)."""

    def __init__(self):
        self.stamp, self.found = None, {}

    def fresh(self, db):
        """Called once per list load: starts over when a to-do, promise or Graph build came since."""
        stamp = _stamp(db)
        if stamp != self.stamp or len(self.found) > SEEN:
            self.stamp, self.found = stamp, {}
        return self


def _stamp(db):
    found = []
    for sql in ('SELECT max(rowid) FROM suggestions', 'SELECT max(rowid) FROM card_moves', 'SELECT max(id),max(updated_at) FROM promises',
                'SELECT built_at FROM graph_state'):
        try:
            found.append(tuple(db.execute(sql).fetchone() or ()))
        except sqlite3.Error:  # not made yet
            found.append(None)
    return tuple(found)


def area(db, thread, row, accounts, thread_ids, seen=None):
    """'work' or 'personal' for the conversation whose newest message is row. thread_ids(): its newest messages' ids;
    seen: a Seen made fresh for this list load."""
    if owner := moved(db, thread):
        return owner
    side = suggestion_scope([row['account_id']], accounts)
    if side == 'work':
        return side
    kept = seen.found.get(thread) if seen else None
    if kept and kept[0] == row['id']:
        return kept[1]
    found = judged(db, thread_ids(), accounts) or side
    if seen:
        seen.found[thread] = (row['id'], found)
    return found


def judged(db, ids, accounts):
    """The area the review (to-dos, then promises) or the Graph's people on these messages say, None for neither."""
    return _review(db, ids, accounts) or _people(db, ids)


def _review(db, ids, accounts):
    keys = list_refs.keys(db, 'suggestions', 'event_ids', ids)
    if keys is None:  # a database without the side tables: the lists themselves
        keys = [r[0] for r in db.execute('SELECT DISTINCT s.id FROM suggestions s, json_each(s.event_ids) j '
                                        'WHERE j.value IN (SELECT value FROM json_each(?))', (json.dumps(ids),))]
    if keys:
        for todo in db.execute('SELECT account_ids,area FROM suggestions WHERE id IN (SELECT value FROM json_each(?)) '
                               'ORDER BY created_at DESC', (json.dumps(sorted(keys)),)):
            # a to-do only on the account it came in on says nothing new; one placed or moved does
            if todo['area'] == 'personal':
                return 'personal'
            if suggestion_scope(todo['account_ids'], accounts, todo['area']) == 'work':
                return 'work'
    for (said,) in db.execute('SELECT area FROM promises WHERE area IS NOT NULL AND event_id IN (SELECT value FROM json_each(?)) '
                              'ORDER BY id DESC LIMIT 1', (json.dumps(ids),)):
        return 'personal' if said == 'personal' else 'work'
    return None


def _people(db, ids):
    try:
        sides = {r[0] for r in db.execute(
            "SELECT DISTINCT json_extract(n.info,'$.side') FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id "
            "WHERE g.direct=1 AND n.kind='person' AND g.event_id IN (SELECT value FROM json_each(?))", (json.dumps(ids),))}
    except sqlite3.Error:  # no Graph built yet
        return None
    sides &= set(AREAS)
    return sides.pop() if len(sides) == 1 else None
