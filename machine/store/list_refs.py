"""The ids six columns keep as a JSON list, as rows (docs/intelligence.md, "Ids in a list, as rows"): one side table
per column, (the row's key, one id), with an index on the id. "Which to-dos rest on this message" and a deletion's
"which rows hold it" read an index here instead of opening every list.

- suggestions.event_ids: ref_suggestion_events(suggestion_id, ref)
- suggestions.account_ids: ref_suggestion_accounts(suggestion_id, ref)
- analyses.items (each item's id): ref_analysis_events(analysis_id, ref)
- card_uses.event_ids: ref_card_use_events(decision_id, ref)
- board_backfill_asks.event_ids: ref_board_backfill_ask_events(board_id, key, ref)
- graph_unnamed.event_ids: ref_graph_unnamed_events(key, ref)

The JSON column stays what is kept: its order (the first message is the one a to-do is made from), duplicates and
anything that is not an id are only there. These tables are derived from it: triggers on each column keep them in step
with every write, by any module or a test's own SQL, and fill() rebuilds them from the lists (schema step 6, chunked;
running it again gives the same rows). Dropping one loses nothing but speed: ensure() makes it again and fills it.
A reader on a database without them (another database, an older one) reads the lists as before (holding gives None).

A side table holds every value a lookup by id could have matched in a valid JSON list before: a whole number (5.0
as 5), a text, kept with its type (5 and "5" stay two values), and true and false as json_each gives them (1 and 0).
Null, a fraction, an object or a list is never one, and a column that is not valid JSON holds none. The check is the
one-argument json_valid, which every SQLite with JSON has; the two-argument form needs 3.45 or newer, so JSON5 lists
([5,], [0x5]) hold none here, though a json_each scan on a newer SQLite read them. In analyses.items it is an item's
"id". So a side table finds every row the list scan of valid JSON found, and a few more only where a list holds
true, false or 5.0: a reader that decides by a narrower
rule checks each row it finds against its own list with that rule (deletion_reach.py: only whole numbers and texts
of valid JSON, true is never message 1). A side table can keep rows of a key whose row an INSERT OR REPLACE took out
on another unique column (suggestions.dedupe_key): every reader joins the list table on the key, so those are never
read, and the key's next write clears them.

Only ids: no words, nothing sealed. Deletion reaches the list (inventory.LINKS); its trigger takes the rows along. The
ref column is named apart from event_id and account_id so the sweeps that delete by those names (work_removal.py,
events.py) leave a side table to its list."""
import json

# side table: (source table, [(source key column, side key column)], list column)
MIRRORS = {
    'ref_suggestion_events': ('suggestions', [('id', 'suggestion_id')], 'event_ids'),
    'ref_suggestion_accounts': ('suggestions', [('id', 'suggestion_id')], 'account_ids'),
    'ref_analysis_events': ('analyses', [('id', 'analysis_id')], 'items'),
    'ref_card_use_events': ('card_uses', [('decision_id', 'decision_id')], 'event_ids'),
    'ref_board_backfill_ask_events': ('board_backfill_asks', [('board_id', 'board_id'), ('key', 'key')], 'event_ids'),
    'ref_graph_unnamed_events': ('graph_unnamed', [('key', 'key')], 'event_ids'),
}
BY_COLUMN = {(table, column): mirror for mirror, (table, _keys, column) in MIRRORS.items()}
STEP = 6  # the schema step that fills them (machine/store/schema_version.py)
CHUNK = 400  # ids per statement
FILL_ROWS = 2000  # source rows per statement when filling

# Written out, one statement each: no SQL is put together. A trigger on insert also clears the key first (an INSERT OR
# REPLACE removes the old row without a delete trigger), one on update clears both keys (an UPDATE OR REPLACE onto
# another key). A row without a key gets no rows.
CREATE = (
    'CREATE TABLE IF NOT EXISTS ref_suggestion_events(suggestion_id TEXT NOT NULL,ref NOT NULL,PRIMARY KEY(suggestion_id,ref)) WITHOUT ROWID',
    'CREATE INDEX IF NOT EXISTS ref_suggestion_events_ref ON ref_suggestion_events(ref)',
    'CREATE TRIGGER IF NOT EXISTS ref_suggestion_events_insert AFTER INSERT ON suggestions BEGIN '
    'DELETE FROM ref_suggestion_events WHERE suggestion_id=new.id; '
    "INSERT OR IGNORE INTO ref_suggestion_events(suggestion_id,ref) SELECT new.id,CASE WHEN j.type='real' THEN CAST(j.value AS INTEGER) ELSE j.value END "
    "FROM json_each(CASE WHEN json_valid(new.event_ids) THEN new.event_ids ELSE '[]' END) j WHERE (j.type IN ('integer','text','true','false') OR (j.type='real' AND j.value=CAST(j.value AS INTEGER))) AND new.id IS NOT NULL; END",
    'CREATE TRIGGER IF NOT EXISTS ref_suggestion_events_update AFTER UPDATE OF id,event_ids ON suggestions '
    'WHEN old.id IS NOT new.id OR old.event_ids IS NOT new.event_ids BEGIN '
    'DELETE FROM ref_suggestion_events WHERE suggestion_id IN (old.id,new.id); '
    "INSERT OR IGNORE INTO ref_suggestion_events(suggestion_id,ref) SELECT new.id,CASE WHEN j.type='real' THEN CAST(j.value AS INTEGER) ELSE j.value END "
    "FROM json_each(CASE WHEN json_valid(new.event_ids) THEN new.event_ids ELSE '[]' END) j WHERE (j.type IN ('integer','text','true','false') OR (j.type='real' AND j.value=CAST(j.value AS INTEGER))) AND new.id IS NOT NULL; END",
    'CREATE TRIGGER IF NOT EXISTS ref_suggestion_events_delete AFTER DELETE ON suggestions BEGIN '
    'DELETE FROM ref_suggestion_events WHERE suggestion_id=old.id; END',

    'CREATE TABLE IF NOT EXISTS ref_suggestion_accounts(suggestion_id TEXT NOT NULL,ref NOT NULL,PRIMARY KEY(suggestion_id,ref)) WITHOUT ROWID',
    'CREATE INDEX IF NOT EXISTS ref_suggestion_accounts_ref ON ref_suggestion_accounts(ref)',
    'CREATE TRIGGER IF NOT EXISTS ref_suggestion_accounts_insert AFTER INSERT ON suggestions BEGIN '
    'DELETE FROM ref_suggestion_accounts WHERE suggestion_id=new.id; '
    "INSERT OR IGNORE INTO ref_suggestion_accounts(suggestion_id,ref) SELECT new.id,CASE WHEN j.type='real' THEN CAST(j.value AS INTEGER) ELSE j.value END "
    "FROM json_each(CASE WHEN json_valid(new.account_ids) THEN new.account_ids ELSE '[]' END) j WHERE (j.type IN ('integer','text','true','false') OR (j.type='real' AND j.value=CAST(j.value AS INTEGER))) AND new.id IS NOT NULL; END",
    'CREATE TRIGGER IF NOT EXISTS ref_suggestion_accounts_update AFTER UPDATE OF id,account_ids ON suggestions '
    'WHEN old.id IS NOT new.id OR old.account_ids IS NOT new.account_ids BEGIN '
    'DELETE FROM ref_suggestion_accounts WHERE suggestion_id IN (old.id,new.id); '
    "INSERT OR IGNORE INTO ref_suggestion_accounts(suggestion_id,ref) SELECT new.id,CASE WHEN j.type='real' THEN CAST(j.value AS INTEGER) ELSE j.value END "
    "FROM json_each(CASE WHEN json_valid(new.account_ids) THEN new.account_ids ELSE '[]' END) j WHERE (j.type IN ('integer','text','true','false') OR (j.type='real' AND j.value=CAST(j.value AS INTEGER))) AND new.id IS NOT NULL; END",
    'CREATE TRIGGER IF NOT EXISTS ref_suggestion_accounts_delete AFTER DELETE ON suggestions BEGIN '
    'DELETE FROM ref_suggestion_accounts WHERE suggestion_id=old.id; END',

    'CREATE TABLE IF NOT EXISTS ref_analysis_events(analysis_id TEXT NOT NULL,ref NOT NULL,PRIMARY KEY(analysis_id,ref)) WITHOUT ROWID',
    'CREATE INDEX IF NOT EXISTS ref_analysis_events_ref ON ref_analysis_events(ref)',
    'CREATE TRIGGER IF NOT EXISTS ref_analysis_events_insert AFTER INSERT ON analyses BEGIN '
    'DELETE FROM ref_analysis_events WHERE analysis_id=new.id; '
    "INSERT OR IGNORE INTO ref_analysis_events(analysis_id,ref) SELECT new.id,CASE WHEN json_type(j.value,'$.id')='real' THEN CAST(json_extract(j.value,'$.id') AS INTEGER) ELSE json_extract(j.value,'$.id') END "
    "FROM json_each(CASE WHEN json_valid(new.items) THEN new.items ELSE '[]' END) j "
    "WHERE j.type='object' AND (json_type(j.value,'$.id') IN ('integer','text','true','false') OR (json_type(j.value,'$.id')='real' AND json_extract(j.value,'$.id')=CAST(json_extract(j.value,'$.id') AS INTEGER))) AND new.id IS NOT NULL; END",
    'CREATE TRIGGER IF NOT EXISTS ref_analysis_events_update AFTER UPDATE OF id,items ON analyses '
    'WHEN old.id IS NOT new.id OR old.items IS NOT new.items BEGIN '
    'DELETE FROM ref_analysis_events WHERE analysis_id IN (old.id,new.id); '
    "INSERT OR IGNORE INTO ref_analysis_events(analysis_id,ref) SELECT new.id,CASE WHEN json_type(j.value,'$.id')='real' THEN CAST(json_extract(j.value,'$.id') AS INTEGER) ELSE json_extract(j.value,'$.id') END "
    "FROM json_each(CASE WHEN json_valid(new.items) THEN new.items ELSE '[]' END) j "
    "WHERE j.type='object' AND (json_type(j.value,'$.id') IN ('integer','text','true','false') OR (json_type(j.value,'$.id')='real' AND json_extract(j.value,'$.id')=CAST(json_extract(j.value,'$.id') AS INTEGER))) AND new.id IS NOT NULL; END",
    'CREATE TRIGGER IF NOT EXISTS ref_analysis_events_delete AFTER DELETE ON analyses BEGIN '
    'DELETE FROM ref_analysis_events WHERE analysis_id=old.id; END',

    'CREATE TABLE IF NOT EXISTS ref_card_use_events(decision_id TEXT NOT NULL,ref NOT NULL,PRIMARY KEY(decision_id,ref)) WITHOUT ROWID',
    'CREATE INDEX IF NOT EXISTS ref_card_use_events_ref ON ref_card_use_events(ref)',
    'CREATE TRIGGER IF NOT EXISTS ref_card_use_events_insert AFTER INSERT ON card_uses BEGIN '
    'DELETE FROM ref_card_use_events WHERE decision_id=new.decision_id; '
    "INSERT OR IGNORE INTO ref_card_use_events(decision_id,ref) SELECT new.decision_id,CASE WHEN j.type='real' THEN CAST(j.value AS INTEGER) ELSE j.value END "
    "FROM json_each(CASE WHEN json_valid(new.event_ids) THEN new.event_ids ELSE '[]' END) j WHERE (j.type IN ('integer','text','true','false') OR (j.type='real' AND j.value=CAST(j.value AS INTEGER))) AND new.decision_id IS NOT NULL; END",
    'CREATE TRIGGER IF NOT EXISTS ref_card_use_events_update AFTER UPDATE OF decision_id,event_ids ON card_uses '
    'WHEN old.decision_id IS NOT new.decision_id OR old.event_ids IS NOT new.event_ids BEGIN '
    'DELETE FROM ref_card_use_events WHERE decision_id IN (old.decision_id,new.decision_id); '
    "INSERT OR IGNORE INTO ref_card_use_events(decision_id,ref) SELECT new.decision_id,CASE WHEN j.type='real' THEN CAST(j.value AS INTEGER) ELSE j.value END "
    "FROM json_each(CASE WHEN json_valid(new.event_ids) THEN new.event_ids ELSE '[]' END) j WHERE (j.type IN ('integer','text','true','false') OR (j.type='real' AND j.value=CAST(j.value AS INTEGER))) AND new.decision_id IS NOT NULL; END",
    'CREATE TRIGGER IF NOT EXISTS ref_card_use_events_delete AFTER DELETE ON card_uses BEGIN '
    'DELETE FROM ref_card_use_events WHERE decision_id=old.decision_id; END',

    'CREATE TABLE IF NOT EXISTS ref_board_backfill_ask_events(board_id INTEGER NOT NULL,key TEXT NOT NULL,ref NOT NULL,'
    'PRIMARY KEY(board_id,key,ref)) WITHOUT ROWID',
    'CREATE INDEX IF NOT EXISTS ref_board_backfill_ask_events_ref ON ref_board_backfill_ask_events(ref)',
    'CREATE TRIGGER IF NOT EXISTS ref_board_backfill_ask_events_insert AFTER INSERT ON board_backfill_asks BEGIN '
    'DELETE FROM ref_board_backfill_ask_events WHERE board_id=new.board_id AND key=new.key; '
    "INSERT OR IGNORE INTO ref_board_backfill_ask_events(board_id,key,ref) SELECT new.board_id,new.key,CASE WHEN j.type='real' THEN CAST(j.value AS INTEGER) ELSE j.value END "
    "FROM json_each(CASE WHEN json_valid(new.event_ids) THEN new.event_ids ELSE '[]' END) j "
    "WHERE (j.type IN ('integer','text','true','false') OR (j.type='real' AND j.value=CAST(j.value AS INTEGER))) AND new.board_id IS NOT NULL AND new.key IS NOT NULL; END",
    'CREATE TRIGGER IF NOT EXISTS ref_board_backfill_ask_events_update AFTER UPDATE OF board_id,key,event_ids ON board_backfill_asks '
    'WHEN old.board_id IS NOT new.board_id OR old.key IS NOT new.key OR old.event_ids IS NOT new.event_ids BEGIN '
    'DELETE FROM ref_board_backfill_ask_events WHERE (board_id=old.board_id AND key=old.key) OR (board_id=new.board_id AND key=new.key); '
    "INSERT OR IGNORE INTO ref_board_backfill_ask_events(board_id,key,ref) SELECT new.board_id,new.key,CASE WHEN j.type='real' THEN CAST(j.value AS INTEGER) ELSE j.value END "
    "FROM json_each(CASE WHEN json_valid(new.event_ids) THEN new.event_ids ELSE '[]' END) j "
    "WHERE (j.type IN ('integer','text','true','false') OR (j.type='real' AND j.value=CAST(j.value AS INTEGER))) AND new.board_id IS NOT NULL AND new.key IS NOT NULL; END",
    'CREATE TRIGGER IF NOT EXISTS ref_board_backfill_ask_events_delete AFTER DELETE ON board_backfill_asks BEGIN '
    'DELETE FROM ref_board_backfill_ask_events WHERE board_id=old.board_id AND key=old.key; END',

    'CREATE TABLE IF NOT EXISTS ref_graph_unnamed_events(key INTEGER NOT NULL,ref NOT NULL,PRIMARY KEY(key,ref)) WITHOUT ROWID',
    'CREATE INDEX IF NOT EXISTS ref_graph_unnamed_events_ref ON ref_graph_unnamed_events(ref)',
    'CREATE TRIGGER IF NOT EXISTS ref_graph_unnamed_events_insert AFTER INSERT ON graph_unnamed BEGIN '
    'DELETE FROM ref_graph_unnamed_events WHERE key=new.key; '
    "INSERT OR IGNORE INTO ref_graph_unnamed_events(key,ref) SELECT new.key,CASE WHEN j.type='real' THEN CAST(j.value AS INTEGER) ELSE j.value END "
    "FROM json_each(CASE WHEN json_valid(new.event_ids) THEN new.event_ids ELSE '[]' END) j WHERE (j.type IN ('integer','text','true','false') OR (j.type='real' AND j.value=CAST(j.value AS INTEGER))) AND new.key IS NOT NULL; END",
    'CREATE TRIGGER IF NOT EXISTS ref_graph_unnamed_events_update AFTER UPDATE OF key,event_ids ON graph_unnamed '
    'WHEN old.key IS NOT new.key OR old.event_ids IS NOT new.event_ids BEGIN '
    'DELETE FROM ref_graph_unnamed_events WHERE key IN (old.key,new.key); '
    "INSERT OR IGNORE INTO ref_graph_unnamed_events(key,ref) SELECT new.key,CASE WHEN j.type='real' THEN CAST(j.value AS INTEGER) ELSE j.value END "
    "FROM json_each(CASE WHEN json_valid(new.event_ids) THEN new.event_ids ELSE '[]' END) j WHERE (j.type IN ('integer','text','true','false') OR (j.type='real' AND j.value=CAST(j.value AS INTEGER))) AND new.key IS NOT NULL; END",
    'CREATE TRIGGER IF NOT EXISTS ref_graph_unnamed_events_delete AFTER DELETE ON graph_unnamed BEGIN '
    'DELETE FROM ref_graph_unnamed_events WHERE key=old.key; END',
)
# Each side table filled again from its list, for one range of the list table's rowids
FILL = {
    'ref_suggestion_events': (
        'DELETE FROM ref_suggestion_events WHERE suggestion_id IN (SELECT id FROM suggestions WHERE rowid BETWEEN ? AND ?)',
        "INSERT OR IGNORE INTO ref_suggestion_events(suggestion_id,ref) SELECT s.id,CASE WHEN j.type='real' THEN CAST(j.value AS INTEGER) ELSE j.value END FROM suggestions s, "
        "json_each(CASE WHEN json_valid(s.event_ids) THEN s.event_ids ELSE '[]' END) j "
        "WHERE s.rowid BETWEEN ? AND ? AND (j.type IN ('integer','text','true','false') OR (j.type='real' AND j.value=CAST(j.value AS INTEGER))) AND s.id IS NOT NULL"),
    'ref_suggestion_accounts': (
        'DELETE FROM ref_suggestion_accounts WHERE suggestion_id IN (SELECT id FROM suggestions WHERE rowid BETWEEN ? AND ?)',
        "INSERT OR IGNORE INTO ref_suggestion_accounts(suggestion_id,ref) SELECT s.id,CASE WHEN j.type='real' THEN CAST(j.value AS INTEGER) ELSE j.value END FROM suggestions s, "
        "json_each(CASE WHEN json_valid(s.account_ids) THEN s.account_ids ELSE '[]' END) j "
        "WHERE s.rowid BETWEEN ? AND ? AND (j.type IN ('integer','text','true','false') OR (j.type='real' AND j.value=CAST(j.value AS INTEGER))) AND s.id IS NOT NULL"),
    'ref_analysis_events': (
        'DELETE FROM ref_analysis_events WHERE analysis_id IN (SELECT id FROM analyses WHERE rowid BETWEEN ? AND ?)',
        "INSERT OR IGNORE INTO ref_analysis_events(analysis_id,ref) SELECT a.id,CASE WHEN json_type(j.value,'$.id')='real' THEN CAST(json_extract(j.value,'$.id') AS INTEGER) ELSE json_extract(j.value,'$.id') END FROM analyses a, "
        "json_each(CASE WHEN json_valid(a.items) THEN a.items ELSE '[]' END) j "
        "WHERE a.rowid BETWEEN ? AND ? AND j.type='object' AND (json_type(j.value,'$.id') IN ('integer','text','true','false') OR (json_type(j.value,'$.id')='real' AND json_extract(j.value,'$.id')=CAST(json_extract(j.value,'$.id') AS INTEGER))) AND a.id IS NOT NULL"),
    'ref_card_use_events': (
        'DELETE FROM ref_card_use_events WHERE decision_id IN (SELECT decision_id FROM card_uses WHERE rowid BETWEEN ? AND ?)',
        "INSERT OR IGNORE INTO ref_card_use_events(decision_id,ref) SELECT c.decision_id,CASE WHEN j.type='real' THEN CAST(j.value AS INTEGER) ELSE j.value END FROM card_uses c, "
        "json_each(CASE WHEN json_valid(c.event_ids) THEN c.event_ids ELSE '[]' END) j "
        "WHERE c.rowid BETWEEN ? AND ? AND (j.type IN ('integer','text','true','false') OR (j.type='real' AND j.value=CAST(j.value AS INTEGER))) AND c.decision_id IS NOT NULL"),
    'ref_board_backfill_ask_events': (
        'DELETE FROM ref_board_backfill_ask_events WHERE (board_id,key) IN (SELECT board_id,key FROM board_backfill_asks WHERE rowid BETWEEN ? AND ?)',
        "INSERT OR IGNORE INTO ref_board_backfill_ask_events(board_id,key,ref) SELECT a.board_id,a.key,CASE WHEN j.type='real' THEN CAST(j.value AS INTEGER) ELSE j.value END FROM board_backfill_asks a, "
        "json_each(CASE WHEN json_valid(a.event_ids) THEN a.event_ids ELSE '[]' END) j "
        "WHERE a.rowid BETWEEN ? AND ? AND (j.type IN ('integer','text','true','false') OR (j.type='real' AND j.value=CAST(j.value AS INTEGER))) AND a.board_id IS NOT NULL AND a.key IS NOT NULL"),
    'ref_graph_unnamed_events': (
        'DELETE FROM ref_graph_unnamed_events WHERE key IN (SELECT key FROM graph_unnamed WHERE rowid BETWEEN ? AND ?)',
        "INSERT OR IGNORE INTO ref_graph_unnamed_events(key,ref) SELECT u.key,CASE WHEN j.type='real' THEN CAST(j.value AS INTEGER) ELSE j.value END FROM graph_unnamed u, "
        "json_each(CASE WHEN json_valid(u.event_ids) THEN u.event_ids ELSE '[]' END) j "
        "WHERE u.rowid BETWEEN ? AND ? AND (j.type IN ('integer','text','true','false') OR (j.type='real' AND j.value=CAST(j.value AS INTEGER))) AND u.key IS NOT NULL"),
}
# The rows of a list table whose list holds one of some ids, by its side table: (rowid, key...) of the list table
HOLDING = {
    'ref_suggestion_events': 'SELECT s.rowid,s.id FROM suggestions s WHERE s.id IN (SELECT suggestion_id FROM ref_suggestion_events WHERE ref IN (SELECT value FROM json_each(?)))',
    'ref_suggestion_accounts': 'SELECT s.rowid,s.id FROM suggestions s WHERE s.id IN (SELECT suggestion_id FROM ref_suggestion_accounts WHERE ref IN (SELECT value FROM json_each(?)))',
    'ref_analysis_events': 'SELECT a.rowid,a.id FROM analyses a WHERE a.id IN (SELECT analysis_id FROM ref_analysis_events WHERE ref IN (SELECT value FROM json_each(?)))',
    'ref_card_use_events': 'SELECT c.rowid,c.decision_id FROM card_uses c WHERE c.decision_id IN (SELECT decision_id FROM ref_card_use_events WHERE ref IN (SELECT value FROM json_each(?)))',
    'ref_board_backfill_ask_events': 'SELECT a.rowid,a.board_id,a.key FROM board_backfill_asks a WHERE (a.board_id,a.key) IN '
                                     '(SELECT board_id,key FROM ref_board_backfill_ask_events WHERE ref IN (SELECT value FROM json_each(?)))',
    'ref_graph_unnamed_events': 'SELECT u.rowid,u.key FROM graph_unnamed u WHERE u.key IN (SELECT key FROM ref_graph_unnamed_events WHERE ref IN (SELECT value FROM json_each(?)))',
}


def _names(db, kind):
    return {r[0] for r in db.execute('SELECT name FROM sqlite_master WHERE type=?', (kind,))}


def _made(db, mirror):
    """Whether this side table is there. Kept on the connection for the schema version it was read at: the Inbox asks for
    each of its rows, and each ask read every name in the database. Never kept from inside a transaction, whose tables
    may still roll back."""
    version = db.execute('PRAGMA schema_version').fetchone()[0]
    kept = getattr(db, '__dict__', {}).get('_side_tables')
    if kept and kept[0] == version:
        return mirror in kept[1]
    have = _names(db, 'table') & set(MIRRORS)
    if not db.in_transaction and hasattr(db, '__dict__'):
        db._side_tables = (version, have)
    return mirror in have


def ensure(db):
    """Make each side table, its index and its triggers, each only when missing (safe to run again). On a database
    already past schema step 6, a side table that was missing, or whose triggers were, missed writes: it is filled
    again. Returns the side tables filled."""
    triggers, tables = _names(db, 'trigger'), _names(db, 'table')
    missed = [m for m in MIRRORS if m not in tables or {f'{m}_insert', f'{m}_update', f'{m}_delete'} - triggers]
    for sql in CREATE:
        db.execute(sql)
    if missed and db.execute("SELECT 1 FROM sqlite_master WHERE name='schema_migrations'").fetchone() and \
            db.execute('SELECT 1 FROM schema_migrations WHERE version=?', (STEP,)).fetchone():
        fill(db, missed)
        return missed
    return []


def fill(db, mirrors=None):
    """Each side table again from its list, FILL_ROWS list rows per statement, in the caller's transaction. Running it
    again gives the same rows. Returns {side table: rows}."""
    out = {}
    for mirror in mirrors or MIRRORS:
        table = MIRRORS[mirror][0]
        clear, insert = FILL[mirror]
        low, high = db.execute(f'SELECT min(rowid),max(rowid) FROM "{table}"').fetchone()  # table: from MIRRORS
        for start in range(low or 0, (high or -1) + 1, FILL_ROWS):
            db.execute(clear, (start, start + FILL_ROWS - 1))
            db.execute(insert, (start, start + FILL_ROWS - 1))
        out[mirror] = db.execute(f'SELECT count(*) FROM "{mirror}"').fetchone()[0]  # mirror: from MIRRORS
    return out


def note(counts):
    return 'ids in lists as rows: ' + ', '.join(f'{m} {n}' for m, n in counts.items())


def holding(db, table, column, ids):
    """[(rowid, key...)] of the rows of `table` whose `column` list holds one of `ids`, compared as they are given
    (pass 5 and '5' for both), by its side table; None when the column has none (another database, or an old one)."""
    mirror = BY_COLUMN.get((table, column))
    if mirror is None or not _made(db, mirror):
        return None
    ids = list(dict.fromkeys(ids))
    out = {}
    for start in range(0, len(ids), CHUNK):
        for row in db.execute(HOLDING[mirror], (json.dumps(ids[start:start + CHUNK]),)):
            out[row[0]] = tuple(row)
    return sorted(out.values())


def where(db, table, column, ids):
    """(sql, args) for a SELECT on `table`: only the rows whose `column` may hold one of `ids`, by its side table
    ('rowid IN ...'); without one, every row ('1', the scan as before). The caller's own check on each list decides."""
    found = holding(db, table, column, ids)
    if found is None:
        return '1', []
    return 'rowid IN (SELECT value FROM json_each(?))', [json.dumps([row[0] for row in found])]


def keys(db, table, column, ids):
    """The keys (one column: the value; more: a tuple) of the rows whose list holds one of `ids`, or None (holding)."""
    found = holding(db, table, column, ids)
    if found is None:
        return None
    return {row[1] if len(row) == 2 else row[1:] for row in found}
