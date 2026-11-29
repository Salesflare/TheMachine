"""Deletion reach (docs/intelligence.md, "Deletion reach"): one rule for every row the registry
(machine/export/inventory.py LINKS) ties to what a deletion removes.

Each deletion path runs its own code first (what it keeps, scrubs or marks, by its own rules), then calls gone() for
each kind it removes, so a table its code never names is reached too, and a new table only needs its line in LINKS.
- A row whose link holds a removed value goes; a link marked '-' is cleared, with the words the row quoted from that
  message (inventory.CLEARED_WITH), and the row stays; a link marked '=' keeps the bare id (no words) and the row.
- A list loses the removed values; the row goes only when its list is left empty.
- Ledger lines (LEDGER) and the tables a path's own code decides on (OWN) are left to that code.
- A name in text ('~') is the path's own code's: it reads the text.
- words=True (deleted or revoked at the source, D4): only the links marked '*', the copies of the message's words.
"""
from machine.export import inventory

CHUNK = 400


def _columns(db, table):
    return {r[1] for r in db.execute(f'PRAGMA table_info("{table}")')}


def _forms(values):
    """Each value as text and, when it is a number, as an integer: ids are stored either way."""
    out = set()
    for value in values:
        out.add(str(value))
        if str(value).lstrip('-').isdigit():
            out.add(int(value))
    return sorted(out, key=str)


def addresses(values):
    """The plain, lowercase addresses among a person's identifiers ('email:...')."""
    return sorted({str(v).split(':', 1)[1].strip().lower() for v in values if str(v).startswith('email:')})


def _children_first(db, tables):
    """These tables, each after every one that refers to it by a foreign key (a decision after its preparation)."""
    rank = dict.fromkeys(tables, 0)
    refs = {t: {r[2] for r in db.execute(f'PRAGMA foreign_key_list("{t}")')} & set(tables) for t in tables}
    for _ in tables:
        for table, parents in refs.items():
            for parent in parents - {table}:
                rank[parent] = max(rank[parent], rank[table] + 1)
    return sorted(tables, key=lambda t: (rank[t], t))


def gone(db, kind, values, words=False):
    """Removes what the registry ties to these values of one kind (inventory.DELETION_KINDS), in the caller's
    transaction. For a person, values are their identifiers and graph ids; their addresses come from those. Rows go
    children first; a caller removing decisions and their to-dos passes the decisions first. Returns how many rows
    went or lost their link."""
    values = [v for v in (values or ()) if v is not None and str(v) != '']
    if not values:
        return 0
    plain = addresses(values) if kind == 'person' else []
    tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    done, found = 0, []
    for link in inventory.links(kind):
        if link.keep or link.form == '~' or link.table in inventory.LEDGER or link.table in inventory.OWN or (words and not link.words):
            continue
        if link.table in tables and link.column in _columns(db, link.table):
            found.append(link)
    order = _children_first(db, sorted({link.table for link in found}))
    for link in sorted(found, key=lambda link: order.index(link.table)):
        keys = plain if link.form == '@' else _forms(values)
        for start in range(0, len(keys), CHUNK):
            part = keys[start:start + CHUNK]
            marks = ','.join('?' * len(part))
            # table and column: names from the registry, checked against the schema above
            where, extra = '', []
            if link.where:
                where, extra = f' AND {link.where[0]}=?', [link.where[1]]
            if link.json:  # the values leave the list; a row whose list is left empty goes
                c = link.column
                test = f"EXISTS (SELECT 1 FROM json_each(CASE WHEN json_valid({c}) THEN {c} ELSE '[]' END) WHERE value IN ({marks})){where}"
                done += db.execute(f'DELETE FROM "{link.table}" WHERE {test} AND NOT EXISTS '
                                   f"(SELECT 1 FROM json_each(CASE WHEN json_valid({c}) THEN {c} ELSE '[]' END) WHERE value NOT IN ({marks}))",
                                   part + extra + part).rowcount
                done += db.execute(f'UPDATE "{link.table}" SET {c}='
                                   f"(SELECT json_group_array(value) FROM json_each(CASE WHEN json_valid({c}) THEN {c} ELSE '[]' END) WHERE value NOT IN ({marks})) "
                                   f'WHERE {test}', part + part + extra).rowcount
                continue
            test = (f'lower({link.column}) IN ({marks})' if link.form == '@' else f'{link.column} IN ({marks})') + where
            if link.unlink:
                cleared = ''.join(f',{c}=NULL' for c in link.cleared if c in _columns(db, link.table))
                sql = f'UPDATE "{link.table}" SET {link.column}=NULL{cleared} WHERE {test}'
            else:
                sql = f'DELETE FROM "{link.table}" WHERE {test}'
            done += db.execute(sql, part + extra).rowcount
    return done
