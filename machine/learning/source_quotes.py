"""The words a learning keeps from a message, cleared when the message is deleted or revoked at the source.

Text deleted at the source stays deleted (docs/sources.md, "Deleted at the source"). What the Machine learned from
that message stays, content-free: a person's role and organization, a trip, a note from the owner's older mail. Only
the line it quoted goes, also from the kept old value of a role or organization it replaced (change_log.drop_quotes),
and a booking mail's text waiting for the model is not read any more.

QUOTES: table -> (column naming the message, columns holding its words). Add a table here when a learning starts
keeping a quote of the message it came from. KEYS: a table whose message id is part of another column."""
QUOTES = {
    'person_roles': ('event_id', ('quote',)),  # the line a role was read from (machine/graph/core.py)
    'person_orgs': ('event_id', ('quote',)),  # the line an organization was read from (machine/graph/core.py)
    'trip_pending': ('event_id', ('text',)),  # a booking mail's text waiting for the model (machine/knowledge/trip_notes.py)
    'school_mail': ('event_id', ('rows',)),  # the days a school's mail named, in its words (machine/knowledge/school_days.py)
    'facts': ('decision_id', ('quote',)),  # the owner's words a note from their older mail was read from (facts.history_fact)
}
# facts.decision_id 'history:<day>:<event id>' (day YYYY-MM-DD: 19 characters with both colons)
KEYS = {'facts': "CASE WHEN decision_id GLOB 'history:[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]:[0-9]*' "
                 "THEN CAST(substr(decision_id,20) AS INTEGER) END"}
DONE = {'trip_pending': 'done_at'}  # waiting work on that message stops


def _columns(db, table):
    return {r[0] for r in db.execute('SELECT name FROM pragma_table_info(?)', (table,))}


def clear(db, event_ids, at):
    """Clear the quoted words of messages gone at the source. Returns how many rows changed."""
    from machine import change_log
    ids = sorted({int(i) for i in event_ids or () if str(i).lstrip('-').isdigit()})
    changed, nodes = 0, []
    if ids and 'decision_id' in _columns(db, 'facts'):  # a note's own old words, kept when the owner edited it, quote it too
        for i in range(0, len(ids), 500):
            part = ids[i:i + 500]
            nodes += [f'fact:{r[0]}' for r in db.execute(f"SELECT id FROM facts WHERE {KEYS['facts']} IN ({','.join('?' * len(part))})", part)]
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
            changed += db.execute(f"UPDATE {table} SET {','.join(sets)} WHERE {KEYS.get(table, key)} IN ({','.join('?' * len(part))})", args).rowcount
    kept = {t: w for t, (_k, w) in QUOTES.items() if t in change_log.TABLES or t in change_log.COLUMNS}
    return changed + change_log.drop_quotes(db, ids, kept, nodes)
