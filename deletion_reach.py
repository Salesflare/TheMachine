"""Deletion reach (docs/intelligence.md, "Deletion reach"): one rule for every row the registry
(machine/export/inventory.py LINKS) ties to what a deletion removes.

Each deletion path runs its own code first (what it keeps, scrubs or marks, by its own rules), then calls gone() for
each kind it removes, so a table its code never names is reached too, and a new table only needs its line in LINKS.
- A row whose link holds a removed value goes; a link marked '-' is cleared, with the words the row quoted from that
  message (inventory.CLEARED_WITH), and the row stays; a link marked '=' keeps the bare id (no words) and the row.
- A list loses the removed values; the row goes only when its list is left empty. Which rows hold one comes from the
  list's side table (machine/store/list_refs.py) when there is one; each row is still checked against its own list.
- Ledger lines (LEDGER) and the tables a path's own code decides on (OWN) are left to that code.
- A name in text ('~') is the path's own code's: it reads the text.
- words=True (deleted or revoked at the source, D4): only the links marked '*', the copies of the message's words.
"""
import json

from machine.export import inventory
from machine.store import list_refs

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


def gone(db, kind, values, words=False, origins=None):
    """Removes what the registry ties to these values of one kind (inventory.DELETION_KINDS), in the caller's
    transaction. For a person, values are their identifiers and graph ids; their addresses come from those. Rows go
    children first; a caller removing decisions and their to-dos passes the decisions first. origins: {message id:
    its account}, kept on a row whose link to that message is cleared. Returns how many rows went or lost their link."""
    values = [v for v in (values or ()) if v is not None and str(v) != '']
    if not values:
        return 0
    if kind in ('message', 'account'):  # what they said of someone, before the rows go: another source's value counts again
        from machine.sources import enrichment  # it imports machine/export's registry
        enrichment.read_in_gone(db, values if kind == 'message' else (), values if kind == 'account' else ())
    plain = addresses(values) if kind == 'person' else []
    tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    done, found = 0, []
    for link in inventory.links(kind):
        if link.keep or link.form == '~' or link.table in inventory.LEDGER or link.table in inventory.OWN or (words and not link.words):
            continue
        if link.table in tables and link.column in _columns(db, link.table):
            found.append(link)
    if kind == 'message' and 'note_pages' in tables:  # a page keeps rows of its own, in one JSON with its undo: a rule of its own, for every path
        from machine.knowledge import page_gone
        page_gone.gone(db, values)
    if 'note_pages' in tables:  # and one as it was last drawn, whatever goes
        from machine.knowledge import page_drawn
        page_drawn.gone(db, kind, values)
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
                # an id is a number or a text: JSON true is never id 1, and a null stays where it is
                test = (f"EXISTS (SELECT 1 FROM json_each(CASE WHEN json_valid({c}) THEN {c} ELSE '[]' END) "
                        f"WHERE type IN ('integer','text') AND value IN ({marks})){where}")
                args = part + extra
                # the rows its side table names (machine/store/list_refs.py), each still checked against its own list
                held = list_refs.holding(db, link.table, c, part)
                if held is not None:
                    if not held:
                        continue
                    test, args = 'rowid IN (SELECT value FROM json_each(?)) AND ' + test, [json.dumps([r[0] for r in held])] + args
                touched = [r[0] for r in db.execute(f'SELECT rowid FROM "{link.table}" WHERE {test}', args)] if link.table in AFTER_LIST else []
                done += db.execute(f'DELETE FROM "{link.table}" WHERE {test} AND NOT EXISTS '
                                   f"(SELECT 1 FROM json_each(CASE WHEN json_valid({c}) THEN {c} ELSE '[]' END) "
                                   f"WHERE NOT (type IN ('integer','text') AND value IN ({marks})))", args + part).rowcount
                done += db.execute(f'UPDATE "{link.table}" SET {c}='
                                   # what stays keeps its JSON type, written out as text: json_each gives true and false
                                   # as 1 and 0, and older SQLite turns an object passed through a CASE into a string
                                   f"(SELECT '[' || coalesce(group_concat(CASE WHEN type IN ('object','array') THEN value "
                                   f"WHEN type='text' THEN json_quote(value) WHEN type IN ('true','false','null') THEN type "
                                   f"ELSE CAST(value AS TEXT) END, ','), '') || ']' FROM json_each(CASE WHEN json_valid({c}) THEN {c} ELSE '[]' END) "
                                   f"WHERE NOT (type IN ('integer','text') AND value IN ({marks}))) WHERE {test}", part + args).rowcount
                if touched:
                    AFTER_LIST[link.table](db, touched)
                continue
            test = (f'lower({link.column}) IN ({marks})' if link.form == '@' else f'{link.column} IN ({marks})') + where
            if not link.unlink:
                done += db.execute(f'DELETE FROM "{link.table}" WHERE {test}', part + extra).rowcount
                continue
            columns = _columns(db, link.table)
            cleared = ''.join(f',{c}=NULL' for c in link.cleared if c in columns)
            groups = {}  # the account each message came from: the row keeps it, so leaving a Work Fleet still finds it
            for value in part:
                account = (origins or {}).get(int(value)) if 'account_id' in columns and str(value).lstrip('-').isdigit() else None
                groups.setdefault(account, []).append(value)
            for account, ids in groups.items():
                origin = ',account_id=coalesce(account_id,?)' if account else ''
                test = f"{link.column} IN ({','.join('?' * len(ids))}){where}"
                done += db.execute(f'UPDATE "{link.table}" SET {link.column}=NULL{cleared}{origin} WHERE {test}',
                                   ([account] if account else []) + ids + extra).rowcount
    return done


def _unnamed_titles(db, rowids):
    from machine.graph import core as graph  # machine/graph/core.py imports this module
    graph.unnamed_lost_messages(db, rowids)


# A list's row that keeps some of its messages, made right again after one leaves
AFTER_LIST = {'graph_unnamed': _unnamed_titles}
