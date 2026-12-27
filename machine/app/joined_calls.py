"""Calls kept more than once, from before one call was one event whatever phone it came with (machine/sources/phone_calls.py
same_call), become one: what points at the readings that go points at the one that stays, then they go.

Where something can point at a message is the registry's word (machine/export/inventory.py LINKS), the one a deletion
follows, so a table added later is moved too. What is made again from the messages (search, vectors, passages) is not
moved: the kept call has its own."""
import collections
import json

import deletion_reach
from machine import table_names
from machine.export import inventory
from machine.sources import phone_calls
from machine.store import inbox_state, list_refs, proposals
from machine.store.events import todos_follow

AT_ROWS = ("SELECT id,account_id,source_id,title,body,metadata,ingested_at,version,analyzed_version FROM events "
           "WHERE kind='android.call' AND occurred_at=? AND deleted=0 ORDER BY id")
DOUBLED = ("SELECT occurred_at FROM events WHERE kind='android.call' AND occurred_at>? AND deleted=0 "
           'GROUP BY occurred_at HAVING count(*)>1 ORDER BY occurred_at LIMIT ?')


JOINED = 'calls-once'  # its one-time fix (store_fixes)
JOIN_MOMENTS = 25  # moments in one write, a fraction of a second


def join_doubled(store, moments=JOIN_MOMENTS):
    """Once, in the background: calls kept more than once, from before a call was one event whatever phone it came with,
    become the first one kept. What pointed at another reading points at that one (follow), a reading that was
    reviewed is not reviewed again, and each reading that goes stays whole on the kept call (its metadata's `joined`):
    the record of what was joined, and what it could be made again from. A few moments a write, each complete by itself,
    so a restart goes on with what is left. Returns how many went, by direction."""
    if store.fix_done(JOINED):
        return {}
    went, after = collections.Counter(), ''
    while True:
        with store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            found = [r[0] for r in db.execute(DOUBLED, (after, moments))]
            calls = [call for at in found for call in _calls(db.execute(AT_ROWS, (at,)).fetchall())]
            doubled = [c for c in calls if c[2]]
            if doubled:  # else nothing points anywhere new: no look at every table that can name a message
                went.update(_join(store, db, doubled))
        if len(found) < moments:
            break
        after = found[-1]
    store.mark_fix_done(JOINED)
    return dict(went)


def _calls(rows):
    """[(the first reading's row, its metadata, [(row, metadata) of the ones that go])] for the calls of one moment."""
    kept = []
    for row in rows:
        meta = json.loads(row['metadata'])
        same = next((k for k in kept if phone_calls.same_call(k[1], meta)), None)
        if same:
            same[2].append((row, meta))
        else:
            kept.append((row, meta, []))
    return kept


def _join(store, db, calls):
    follow(db, {r['id']: row['id'] for row, _, doubles in calls for r, _ in doubles})
    for row, meta, doubles in calls:
        store.update_event_details(db, row['id'], {**meta, 'joined': [*meta.get('joined', []), *(
            {**{k: r[k] for k in ('id', 'account_id', 'source_id', 'title', 'body', 'ingested_at')}, 'metadata': m} for r, m in doubles)]})
        store.readings_joined(db, row['id'], [r['id'] for r, _ in doubles], any(r['analyzed_version'] >= r['version'] for r in (row, *(r for r, _ in doubles))))
    return [m['direction'] for _, _, doubles in calls for _, m in doubles]


def follow(db, twins):
    """twins: {the id of a message that goes: the id of the one it is}. In the caller's transaction."""
    todos_follow(db, twins)
    tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    links = [link for link in inventory.links('message') if link.table in tables and link.table not in inventory.OWN
             and inventory.RETENTION[link.table] != 'regenerable' and (link.json or link.table not in inventory.LEDGER)]
    for old, new in twins.items():
        inbox_state.became(db, old, new)
        proposals.evidence_became(db, old, new)
    ids = json.dumps([*twins, *map(str, twins)])  # some tables keep an id as text
    for link in links:
        if link.json:
            _list(db, link, twins)
            continue
        # which are pointed at, in one look: most of these tables name none of them
        held = db.execute(table_names.sql(db, 'SELECT DISTINCT {columns} FROM {table} WHERE {columns} IN (SELECT value FROM json_each(?))', link.table, link.column), (ids,))
        for old in [r[0] for r in held.fetchall()]:
            new = twins[int(old)]
            if link.where:
                db.execute(table_names.sql(db, 'UPDATE OR IGNORE {table} SET ({columns})=(?,?) WHERE ({columns})=(?,?)', link.table,
                                           (link.column, link.where[0])), (new, link.where[1], old, link.where[1]))
            else:
                db.execute(table_names.sql(db, 'UPDATE OR IGNORE {table} SET {columns}=? WHERE {columns}=?', link.table, link.column), (new, old))
    deletion_reach.gone(db, 'message', list(twins))  # what the kept message had too, and what is made again


def _list(db, link, twins):
    """A list of messages (ids, or objects with an id), in the rows its side table names (list_refs.py), each message once."""
    for held in list_refs.holding(db, link.table, link.column, list(twins)) or ():
        items = json.loads(db.execute(table_names.sql(db, 'SELECT {columns} FROM {table} WHERE rowid=?', link.table, link.column), (held[0],)).fetchone()[0])
        kept = {}
        for item in items:
            whole = isinstance(item, dict)
            ref = item.get('id') if whole else item
            if ref in twins:
                ref = twins[ref]
                item = {**item, 'id': ref} if whole else ref
            kept.setdefault(json.dumps(ref), item)
        db.execute(table_names.sql(db, 'UPDATE {table} SET {columns}=? WHERE rowid=?', link.table, link.column), (json.dumps(list(kept.values())), held[0]))
