"""The words a learning keeps from a message, cleared when the message is deleted or revoked at the source.

Text deleted at the source stays deleted (docs/sources.md, "Deleted at the source"). What the Machine learned from
that message stays, content-free: a person's role and organization, a trip. Only the line it quoted goes, and a
booking mail's text waiting for the model is not read any more.

QUOTES: table -> (column naming the message, columns holding its words). Add a table here when a learning starts
keeping a quote of the message it came from."""
QUOTES = {
    'person_roles': ('event_id', ('quote',)),  # the line a role was read from (graph.py)
    'person_orgs': ('event_id', ('quote',)),  # the line an organization was read from (graph.py)
    'trip_pending': ('event_id', ('text',)),  # a booking mail's text waiting for the model (trip_notes.py)
}
DONE = {'trip_pending': 'done_at'}  # waiting work on that message stops


def _columns(db, table):
    return {r[1] for r in db.execute(f'PRAGMA table_info("{table}")')}


def clear(db, event_ids, at):
    """Clear the quoted words of messages gone at the source. Returns how many rows changed."""
    ids = sorted({int(i) for i in event_ids or () if str(i).lstrip('-').isdigit()})
    changed = 0
    for table, (key, words) in QUOTES.items():
        have = _columns(db, table)
        if key not in have:
            continue
        sets = [f'{c}=NULL' for c in words if c in have]
        done = DONE.get(table)
        if done in have:
            sets.append(f'{done}=coalesce({done},?)')
        for i in range(0, len(ids), 500):
            part = ids[i:i + 500]
            args = ([at] if done in have else []) + part
            changed += db.execute(f"UPDATE {table} SET {','.join(sets)} WHERE {key} IN ({','.join('?' * len(part))})", args).rowcount
    return changed
