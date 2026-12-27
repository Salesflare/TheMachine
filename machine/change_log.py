"""Log before overwrite (docs/intelligence.md, "Changes kept"): what an in-place write replaces is kept first, in the same
transaction, so a later reader can tell what someone's role, organization, name or details were before, who changed
it, when and on what evidence.

`changes` is append-only. One row per replaced value:
- `tbl`, `node_id`, `other_id`, `field`: where it was. A record's id (a person's or organization's node id; for an
  organization's edits `org:<domain>`, as its node), the other person for a pair (a relation, a merge), and the column
  (for person_facts the fact's own field, such as `title`).
- `old`, `new`: the value before and after, as text (`new` is NULL when the row went). `old_row` is the whole row as it
  stood, with its own source, evidence, quote, run and time, so nothing the old value rested on is lost. Sealed at
  rest like the rows they come from (message_seal.DERIVED).
- `actor`: who wrote the new value, in the writer's own word (`owner`, `review`, `agent`, a connector's name).
  `why`: what kind of change (WHY). `event_id`: the message the new value rests on; `old_event_id`: the one the old
  value rested on. `run_id`, `run_attempt`: the run and try that wrote it (machine/runs/run_stamp.py), when there is one.
- For a detail about someone (person_facts, detail_sources) also `rule`: why the new value counts
  (machine/sources/detail_rules.py), or why there is none; `compared`: the ids of the detail_sources rows it was chosen
  from; `account_id`, `old_account_id`: the connected account each value was read with.

A value written where none was is not a change (the row itself says when it came). The same value again from the same
writer is not one either; the same value confirmed by another (the owner's ✓ on a review's role) is.

Which tables (TABLES: the whole row's value; COLUMNS: some columns of a row, such as a promise's date and note, a
to-do's done-when, a note's words, a skill's text, a project's condition), and each writer of one calls keep(),
replace() or change() before it writes. tests/test_architecture.py fails for a replace, update or delete on a TABLES
table, or an update of a COLUMNS column, in a function that doesn't (or says why not: a line `# not a change: ...`
just above it).

Deletion reaches it: Delete permanently (forget: every row about the person or naming them as the other one;
forget_mentions: the old words of their notes and to-dos, and any old value that names them), an organization the
owner deletes, a record an import's Undo takes back, a project deleted, and Work Fleet removal (forget_events: the rows
resting on a message that goes; work_removal also deletes by `event_id` itself, and the to-dos that go). A message
deleted at its source takes a detail read in it out of both values and the old row (empty_messages); the line stays. A to-do, note,
promise or skill that is gone by any other road takes its changes with it the next night (prune). Nothing is pruned by
time. Deleting the account deletes the database."""
from __future__ import annotations

import json
import sqlite3

from machine import run_call

LAYER = 0  # what a write replaced, kept (a leaf)

SCHEMA = ('CREATE TABLE IF NOT EXISTS changes(id INTEGER PRIMARY KEY,at TEXT NOT NULL,tbl TEXT NOT NULL,node_id TEXT NOT NULL,'
          'other_id TEXT,field TEXT NOT NULL,old TEXT,new TEXT,old_row TEXT,actor TEXT NOT NULL,why TEXT NOT NULL,event_id INTEGER,'
          'old_event_id INTEGER,run_id TEXT,run_attempt INTEGER,rule TEXT,compared TEXT,account_id TEXT,old_account_id TEXT)')
INDEXES = ('CREATE INDEX IF NOT EXISTS changes_node ON changes(node_id,at)',
           'CREATE INDEX IF NOT EXISTS changes_other ON changes(other_id) WHERE other_id IS NOT NULL',
           'CREATE INDEX IF NOT EXISTS changes_event ON changes(event_id) WHERE event_id IS NOT NULL',
           'CREATE INDEX IF NOT EXISTS changes_old_event ON changes(old_event_id) WHERE old_event_id IS NOT NULL')

LATER = {'rule': 'ALTER TABLE changes ADD COLUMN rule TEXT', 'compared': 'ALTER TABLE changes ADD COLUMN compared TEXT',
         'account_id': 'ALTER TABLE changes ADD COLUMN account_id TEXT', 'old_account_id': 'ALTER TABLE changes ADD COLUMN old_account_id TEXT'}

LINE = ('INSERT INTO changes(at,tbl,node_id,other_id,field,old,new,old_row,actor,why,event_id,old_event_id,run_id,run_attempt,rule,compared,account_id,old_account_id) '
        'VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)')

# The tables whose replaced values are kept: (key columns, value column)
TABLES = {
    'person_roles': (('identifier',), 'role'),
    'person_orgs': (('identifier',), 'org'),
    'graph_relations': (('a', 'b'), 'relation'),
    'graph_merges': (('a', 'b'), 'same'),
    'graph_names': (('node_id',), 'name'),
    'person_facts': (('identifier', 'field'), 'value'),
    'detail_sources': (('identifier', 'id'), 'value'),  # what one source says of a detail, also one that doesn't count
    'person_profiles': (('identifier',), 'profile'),  # a look-up
    'org_profiles': (('domain',), 'profile'),
    'person_edits': (('identifier',), 'fields'),
    'org_edits': (('domain',), 'fields'),
    'crm_values': (('node_id', 'field_id'), 'value'),  # a custom field's value; field: `field:<id>`
    'voices': (('channel',), 'text'),  # how the owner writes on a channel; node: `voice:<channel>`
    'person_summaries': (('node_id',), 'lines'),  # the lines on a person's page
}
# Tables where only some columns are kept, the rest of the row being the writer's own bookkeeping (when it was checked,
# its status): (key columns, the columns kept). A row that goes is not a change here: its record went (prune, forget).
COLUMNS = {
    'promises': (('id',), ('due', 'note')),
    'suggestions': (('id',), ('done_when',)),
    'facts': (('id',), ('text',)),
    'project_success': (('project_id',), ('condition', 'proof', 'blocker', 'evidence_url', 'evidence_note')),
    'projects': (('id',), ('next_step',)),
    'skills': (('id',), ('name', 'description', 'body')),
}
# The node id of a row that is no Graph record: a prefix and its key. The record table and id column nightly prune()
# checks, for the ones whose record can go by many roads (a to-do deleted, a note removed, a project deleted).
PREFIX = {'promises': 'promise:', 'suggestions': 'todo:', 'facts': 'fact:', 'projects': 'project:', 'project_success': 'project:', 'skills': 'skill:', 'voices': 'voice:'}
# old_row of a table whose row is mostly something else (a to-do's words and draft): only what the kept value rests on
ROW_PART = {'suggestions': ('id', 'done_when', 'done_when_by', 'status'),
            'projects': ('id', 'next_step', 'next_step_event_id', 'next_step_at', 'next_review_why'),
            'person_profiles': ('identifier', 'status', 'fetched_at'), 'org_profiles': ('domain', 'status', 'fetched_at')}
DETAILS = ('person_facts', 'detail_sources')  # their rows name the message and account a value was read with
LOOK_UPS = ('person_profiles', 'org_profiles')
RECORDS = {'promises': ('promises', 'id'), 'suggestions': ('suggestions', 'id'), 'facts': ('facts', 'id'),
           'project_success': ('projects', 'id'), 'skills': ('skills', 'id')}
# What kind of change: set (a new value), cleared (the value or row went), confirmed (the same value, now another's
# word), merged and split (two records joined or apart), undo (put back as it was before), import (a file's value)
WHY = ('set', 'cleared', 'confirmed', 'merged', 'split', 'undo', 'import')


def ensure(db):
    db.execute(SCHEMA)
    have = {r[1] for r in db.execute('PRAGMA table_info(changes)')}
    for column, sql in LATER.items():  # a log kept from before these
        if column not in have:
            db.execute(sql)
    for sql in INDEXES:
        db.execute(sql)


def _text(value):
    if value is None or isinstance(value, str):
        return value
    return json.dumps(value, sort_keys=True) if isinstance(value, (dict, list)) else str(value)


def _same(old, new):
    """The same value: equal text, or the same JSON written another way (the owner's details are JSON objects)."""
    if old == new:
        return True
    try:
        return old is not None and new is not None and old[:1] in ('{', '[') and json.loads(old) == json.loads(new)
    except ValueError:
        return False


def _node(table, key):
    """(node id, other id) of a row's key."""
    if table in ('org_edits', 'org_profiles'):
        domain = str(key[0])
        return (domain if domain.startswith('org:') else 'org:' + domain), None
    if table in ('graph_relations', 'graph_merges'):
        return str(key[0]), str(key[1])
    return PREFIX.get(table, '') + str(key[0]), None


def nodes(table, ids):
    """The node ids changes keeps these records' rows under (to-dos' ids: `todo:<id>`), for forget()."""
    return [_node(table, (i,))[0] for i in ids or ()]


def _keys(table):
    return (TABLES.get(table) or COLUMNS[table])[0]


# Fixed statements, one per kept table: no table or column name is joined into SQL at run time (tests/test_change_log.py
# checks each matches TABLES, COLUMNS, PREFIX and RECORDS).
ROW_SQL = {
    'person_roles': 'SELECT * FROM person_roles WHERE identifier=?',
    'person_orgs': 'SELECT * FROM person_orgs WHERE identifier=?',
    'graph_relations': 'SELECT * FROM graph_relations WHERE a=? AND b=?',
    'graph_merges': 'SELECT * FROM graph_merges WHERE a=? AND b=?',
    'graph_names': 'SELECT * FROM graph_names WHERE node_id=?',
    'person_facts': 'SELECT * FROM person_facts WHERE identifier=? AND field=?',
    'detail_sources': 'SELECT * FROM detail_sources WHERE identifier=? AND id=?',
    'person_profiles': 'SELECT * FROM person_profiles WHERE identifier=?',
    'org_profiles': 'SELECT * FROM org_profiles WHERE domain=?',
    'person_edits': 'SELECT * FROM person_edits WHERE identifier=?',
    'org_edits': 'SELECT * FROM org_edits WHERE domain=?',
    'crm_values': 'SELECT * FROM crm_values WHERE node_id=? AND field_id=?',
    'voices': 'SELECT * FROM voices WHERE channel=?',
    'person_summaries': 'SELECT * FROM person_summaries WHERE node_id=?',
    'promises': 'SELECT * FROM promises WHERE id=?',
    'suggestions': 'SELECT * FROM suggestions WHERE id=?',
    'facts': 'SELECT * FROM facts WHERE id=?',
    'project_success': 'SELECT * FROM project_success WHERE project_id=?',
    'projects': 'SELECT * FROM projects WHERE id=?',
    'skills': 'SELECT * FROM skills WHERE id=?',
}
PRUNE_SQL = {
    'promises': "DELETE FROM changes WHERE tbl='promises' AND substr(node_id,9) NOT IN (SELECT CAST(id AS TEXT) FROM promises)",
    'suggestions': "DELETE FROM changes WHERE tbl='suggestions' AND substr(node_id,6) NOT IN (SELECT CAST(id AS TEXT) FROM suggestions)",
    'facts': "DELETE FROM changes WHERE tbl='facts' AND substr(node_id,6) NOT IN (SELECT CAST(id AS TEXT) FROM facts)",
    'project_success': "DELETE FROM changes WHERE tbl='project_success' AND substr(node_id,9) NOT IN (SELECT CAST(id AS TEXT) FROM projects)",
    'skills': "DELETE FROM changes WHERE tbl='skills' AND substr(node_id,7) NOT IN (SELECT CAST(id AS TEXT) FROM skills)",
}


def row(db, table, *key):
    """The row as it stands, a dict, or None. table: one of TABLES or COLUMNS (KeyError otherwise)."""
    cursor = db.execute(ROW_SQL[table], key)
    found = cursor.fetchone()
    return dict(zip((d[0] for d in cursor.description), tuple(found))) if found else None


def keep(db, table, before, new, at, actor, why=None, event_id=None, column=None, rule=None, compared=None, account_id=None):
    """Keep what `before` (the row as it stood, or None) held before `new` replaces it (None: the row goes). Nothing
    when there was no row, or the same value comes again from the same writer. why: one of WHY; left out, it is
    cleared (no new value), confirmed (the same one) or set. column: for a COLUMNS table, the one replaced. rule,
    compared, account_id: for a detail about someone (DETAILS). True when a change was kept."""
    if not before:
        return False
    keys, column = _keys(table), column or TABLES[table][1]
    before = dict(before) if isinstance(before, dict) else {k: before[k] for k in before.keys()}
    old, new = _text(before.get(column)), _text(new)
    if table in ROW_PART:
        before = {k: before.get(k) for k in ROW_PART[table]}
    same = _same(old, new)
    if same and (table in COLUMNS or str(before.get('source') or actor) == str(actor)):
        return False
    if table in (*COLUMNS, *LOOK_UPS) and old in (None, ''):  # a column filled where it was empty: nothing replaced
        return False
    why = why or ('cleared' if new in (None, '') else 'confirmed' if same else 'set')
    if why not in WHY:
        raise ValueError(why)
    node, other = _node(table, [before.get(k) for k in keys])
    run_id, attempt = run_call.stamp(db)
    line = (str(at), table, node, other, _field(table, before, column), old, new,
            json.dumps(before, sort_keys=True, default=str), str(actor or 'unknown'), why,
            _int(event_id), _int(before.get('event_id', before.get('evidence_event_id', before.get('next_step_event_id')))), run_id, attempt,
            rule, json.dumps(compared) if compared else None, account_id, before.get('account_id') if table in DETAILS else None)
    try:
        db.execute(LINE, line)
    except sqlite3.OperationalError:  # a database the Graph's setup hasn't run on yet (a repair, a test's own tables)
        ensure(db)
        db.execute(LINE, line)
    return True


def _field(table, before, column):
    if table in DETAILS:
        return before['field']
    return f"field:{before['field_id']}" if table == 'crm_values' else column


def change(db, table, key, after, at, actor, why=None, event_id=None):
    """For a COLUMNS table: keep each kept column that `after` ({column: new value}) gives, from the row under `key` as
    it stands. Call it before the write. Returns how many were kept."""
    before = row(db, table, *key)
    return sum(keep(db, table, before, after[c], at, actor, why, event_id, c) for c in COLUMNS[table][1] if c in after)


def change_rows(db, table, cursor, after, at, actor, why=None):
    """change() for every row a write is about to replace: cursor, the caller's own SELECT * of them, run before it."""
    if table not in COLUMNS:
        raise ValueError(table)
    names = [d[0] for d in cursor.description]
    return sum(keep(db, table, dict(zip(names, tuple(r))), after[c], at, actor, why, None, c)
               for r in cursor.fetchall() for c in COLUMNS[table][1] if c in after)


def replace(db, table, key, new, at, actor, why=None, event_id=None, **more):
    """keep() for the row under `key` (a tuple of its key columns), read here. Call it before the write."""
    return keep(db, table, row(db, table, *key), new, at, actor, why, event_id, **more)


def named(db, renamed, at):
    """A Graph build shows these people and organizations under another name: [(node id, old, new)]. Not one the owner gave,
    which is kept as such (graph_names)."""
    ensure(db)
    db.executemany("INSERT INTO changes(at,tbl,node_id,field,old,new,old_row,actor,why,rule) VALUES(?,'graph_nodes',?,'name',?,?,'{}','messages','set','counted')",
                   [(at, node, old, new) for node, old, new in renamed])


def replace_each(db, table, ids, after, at, actor, why=None):
    """replace() for several one-column keys at once: after {id: new value} (an id it leaves out: the row goes)."""
    return sum(replace(db, table, (i,), after.get(i), at, actor, why) for i in ids)


def replace_pair(db, table, a, b, new, at, actor, event_id=None):
    """A pair kept one way round (a relation): (a, b) gets `new`, and the other way round, (b, a), goes."""
    return replace(db, table, (a, b), new, at, actor, None, event_id) + replace(db, table, (b, a), None, at, actor, None, event_id)


def keep_rows(db, table, cursor, at, actor, why=None):
    """keep() for rows that go (new value None): cursor, a SELECT * of them run before the delete."""
    names = [d[0] for d in cursor.description]
    return sum(keep(db, table, dict(zip(names, tuple(r))), None, at, actor, why) for r in cursor.fetchall())


def _int(value):
    try:
        return int(value) if value is not None else None
    except (TypeError, ValueError):
        return None


def forget(db, node_ids, events=()):
    """Delete permanently: every change about these records, or naming one of them as the other one, and (events)
    every change resting on one of their messages. Returns how many."""
    ids = sorted({str(i) for i in node_ids or ()})
    if not ids or not _there(db):
        return forget_events(db, events)
    marks = ','.join('?' for _ in ids)
    return db.execute(f'DELETE FROM changes WHERE node_id IN ({marks}) OR other_id IN ({marks})', ids + ids).rowcount + forget_events(db, events)


def forget_events(db, event_ids):
    """Messages that go (Work Fleet removal, Delete permanently): every change whose new or old value rested on one."""
    ids = sorted({int(i) for i in event_ids or () if str(i).lstrip('-').isdigit()})
    if not ids or not _there(db):
        return 0
    gone = 0
    for start in range(0, len(ids), 500):
        part = json.dumps(ids[start:start + 500])
        gone += db.execute('DELETE FROM changes WHERE event_id IN (SELECT value FROM json_each(?)) OR old_event_id IN (SELECT value FROM json_each(?))',
                           (part, part)).rowcount
    return gone


def drop_quotes(db, event_ids, words, node_ids=()):
    """Messages deleted at the source (machine/learning/source_quotes.py): an old row whose value rested on one (or of a record that
    quoted one, node_ids: a note's `fact:<id>`) keeps no words of it. words: {table: the old row's keys that quote the
    message}. The line stays. Returns how many changed."""
    ids = sorted({int(i) for i in event_ids or () if str(i).lstrip('-').isdigit()})
    nodes = sorted({str(n) for n in node_ids or ()})
    if not (ids or nodes) or not words or not _there(db):
        return 0
    changed, tables, found = 0, sorted(words), []
    for sql, values in (('SELECT id,tbl,old_row FROM changes WHERE old_event_id IN (SELECT value FROM json_each(?)) '
                         'AND tbl IN (SELECT value FROM json_each(?))', ids),
                        ('SELECT id,tbl,old_row FROM changes WHERE node_id IN (SELECT value FROM json_each(?)) '
                         'AND tbl IN (SELECT value FROM json_each(?))', nodes)):
        for start in range(0, len(values), 500):
            found += db.execute(sql, (json.dumps(values[start:start + 500]), json.dumps(tables))).fetchall()
    if found:
        for r in found:
            try:
                before = json.loads(r[2])
            except (TypeError, ValueError):
                continue
            if isinstance(before, dict) and any(before.get(k) is not None for k in words[r[1]]):
                # not a change: the old row loses the words of a message deleted at the source, its value stays
                db.execute('UPDATE changes SET old_row=? WHERE id=?', (json.dumps({**before, **dict.fromkeys(words[r[1]])}, sort_keys=True), r[0]))
                changed += 1
    return changed


def empty_messages(db, event_ids, nodes=()):
    """Messages deleted at the source: a detail's value read in one is emptied, as the new and as the old one, and so are the
    names (nodes) of the people it was from or to. When it changed, which detail, who by and which rule stay."""
    ids = json.dumps(sorted({int(i) for i in event_ids or () if str(i).lstrip('-').isdigit()}))
    if not _there(db):
        return 0
    tables = json.dumps(DETAILS)
    done = db.execute('UPDATE changes SET new=NULL WHERE new IS NOT NULL AND event_id IN (SELECT value FROM json_each(?)) '
                      'AND tbl IN (SELECT value FROM json_each(?))', (ids, tables)).rowcount
    for r in db.execute('SELECT id,old_row FROM changes WHERE old IS NOT NULL AND old_event_id IN (SELECT value FROM json_each(?)) '
                        'AND tbl IN (SELECT value FROM json_each(?))', (ids, tables)).fetchall():
        db.execute('UPDATE changes SET old=NULL,old_row=? WHERE id=?', (json.dumps({**json.loads(r[1]), 'value': None}, sort_keys=True), r[0]))
        done += 1
    return done + db.execute("UPDATE changes SET old=NULL,new=NULL WHERE tbl='graph_nodes' AND node_id IN (SELECT value FROM json_each(?))",
                             (json.dumps(sorted(nodes)),)).rowcount


def forget_mentions(db, about, node_ids=(), loose=None):
    """Delete permanently, for what can name someone in its words (a note, a to-do's done-when, a promise's note): the
    changes of these records (node_ids), and every change whose old or new value names them, about(text) -> True;
    loose: {node id: test} for records about them, read on a looser test (a first name). The texts are sealed at rest,
    so they are read through this connection and tested here. Returns how many."""
    if not _there(db):
        return 0
    gone, ids = [], {str(i) for i in node_ids or ()}
    for r in db.execute('SELECT id,node_id,old,new,old_row FROM changes').fetchall():
        test = (loose or {}).get(r[1])
        if r[1] in ids or any(isinstance(t, str) and (about(t) or (test and test(t))) for t in r[2:]):
            gone.append(r[0])
    for start in range(0, len(gone), 500):
        db.execute('DELETE FROM changes WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(gone[start:start + 500]),))
    return len(gone)


def prune(db):
    """Nightly (retention.py): the changes of a to-do, note, promise, skill or project whose record is gone, by
    whichever road it went. Not by time: a record that stays keeps its changes. Returns how many."""
    if not _there(db):
        return 0
    gone = 0
    for table, (records, _column) in RECORDS.items():
        if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (records,)).fetchone():
            gone += db.execute(PRUNE_SQL[table]).rowcount
    return gone


def history(db, node_ids, table=None):
    """The changes kept about these records, oldest first: what a value was and when it changed ("what was their role
    in March"). Rows as dicts."""
    ids = sorted({str(i) for i in node_ids or ()})
    if not ids or not _there(db):
        return []
    marks = ','.join('?' for _ in ids)
    sql = f'SELECT * FROM changes WHERE (node_id IN ({marks}) OR other_id IN ({marks}))' + (' AND tbl=?' if table else '') + ' ORDER BY at,id'
    cursor = db.execute(sql, ids + ids + ([table] if table else []))
    names = [d[0] for d in cursor.description]
    return [dict(zip(names, tuple(r))) for r in cursor]


def says_again(db, identifier, field, source, value, rank):
    """True when `source` brings nothing new with `value` (enrichment.offer_facts): it is what it last had as this
    person's fact before another source's replaced it, or a value of at least this rank that was replaced since (it
    agreed with a source that has moved on). A value the source itself cleared is new again."""
    for r in db.execute("SELECT old,new,old_row FROM changes WHERE node_id=? AND tbl='person_facts' AND field=? ORDER BY id DESC",
                        (identifier, field)):
        before = json.loads(r[2])
        own = before.get('source') == source
        if r[1] is not None and r[0] == value and (own or before.get('rank', 0) >= rank):
            return True
        if own:
            return False
    return False


def _there(db):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='changes'").fetchone())
