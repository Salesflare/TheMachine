"""A permanent id for each person and organization (`entity_ids`, off by default; Machine for Life, step 17).

The Graph is rebuilt from the last 400 days of signals, and a node's id is an address ("email:ann@client.example",
"org:client.example") that changes when a join changes. So nothing lasting can point at a node. With `"entity_ids": true`
in config.json a build also keeps, and never recomputes:

- `entities(id, kind, created_at)`: one opaque id ("e-" and 16 random hex characters; nothing of the person is in it)
  per person or organization;
- `entity_identifiers(entity_id, identifier, valid_from, valid_to, basis, assertion_id, event_id, run_id)`: which
  address, number, handle or hand-made record is which entity, from when, until when and why. `basis`: `seen` (the
  identifier the entity was first known by), the join that added it (graph.JOINED_WHY's keys: `owner`, `agent`,
  `directory`, `message`, `thread`, `profile`, `signature`, `name`, `written`, `booking`; `alias` for an
  organization's other website), or `joined`. A row is never changed but for `valid_to`, set once when the identifier
  leaves the entity; at most one row per identifier is open (a unique index). `event_id`: the earliest signal the
  identifier was read from when the row was written, the handle Work Fleet removal takes it by. `run_id`: empty until
  runs are kept (step 4);
- `entity_assertions(at, change, entity_id, other_id, basis, said_by, run_id)`: one row each time who is who
  changed. `join`: other_id became part of entity_id. `split`: other_id came apart from entity_id (or, when both lived
  on, some of entity_id's identifiers moved to other_id). `said_by`: `owner`, `agent` (a review's merge) or `machine`
  (a join rule). `basis`: the join's reason, `not_same` or `apart` for the owner's word, or `no_join` when the join
  that held them is no longer made (a rule changed, its evidence went, a merge was undone). The identifier rows a
  change moved name it (`assertion_id`), so no list of identifiers is kept in the row;
- `graph_nodes.entity_id`: each person's and organization's entity, set by the build.

How an id stays (assign): an identifier that has an open row keeps that entity, whatever the node is called now. A node
none of whose identifiers has one gets a new entity. Two entities in one node: the older stays, the other's identifiers
move to it, one `join`. One entity over two nodes: the node with its oldest identifier keeps it; the other gets the
entity its identifiers had before when that one has none left (so a join undone gives the old id back), else a new
one; one `split`. An identifier the Graph no longer has (faded past its horizon) stays with its entity. The owner's
merges and "not the same" win as they do in the build (graph.Union), and are what the next build finds again.

Where a row names a person or an organization by a string, it carries their entity next to it (link, after assign;
the columns are the Store's, core.ENTITY_REFS): `promises.entity_id` beside `who`, when who names exactly one person on
the promise's message (graph_promises.whose; a first name, a role or two people give none); `fact_about.entity_id`
beside `node_id`; `suggestions.org_entity_id` beside `org`; `record_changes.entity_id` beside `node_id`. Each is set
once, by the first build that can tell, and not re-pointed by a join: the id may be one that became part of another,
which entity_assertions says. When the name itself is rewritten, a trigger clears the id (core.entity_columns) and the
next build sets the new name's. A row older
than the oldest entity was filled back, not stamped when it was written. Projects have no entity, so a fact about a
project has none: a project's own id (projects.id) is kept through a rename, so a to-do's `suggestions.project_id`
beside `project` holds that (core.PROJECT_REFS), by the same rules; deleting the project takes it off (project_gone),
and a project renamed onto another's name is that one's from the next build. The histories kept since (a message's earlier readings, the proposal log, a to-do's moves) name a
signal or a to-do, never a person, and get no column.

Nothing reads these yet: no prompt, share, export for other AIs or page. A split or a join moves no permission, share
or deletion, since none is keyed on an entity. Deleting wins: Delete permanently (forget) takes the person's entity,
every row that names one of their identifiers and each assertion about it, clears their id from every row that
carries it, and a forgotten identifier never gets a row again; Work Fleet removal takes the rows by `event_id`
(work_removal.purge sweeps that column) and the next build drops what is left without any (tidy); account deletion
wipes the Machine. No model is called.

Work Fleet removal and an id that should stay: a row's `event_id` is the first signal its identifier was on, which may
be a work one for someone the owner also knows personally. So before the sweep (leaving), each row that is about to go
leaves a line in `entity_returns`: a salted hash of the identifier, never the identifier, with its entity. The rebuild
that removal runs right after gives the entity back to each identifier that is still on a signal that stayed, and
then empties the table, claimed or not. An identifier only the company's signals had is not in that rebuild, so its
row and, with no row left, its entity are gone."""
from __future__ import annotations

import hashlib
import json
import secrets
import time

from machine.graph import publish as graph_publish
from machine.store import graph_promises

FLAG = 'entity_ids'
KINDS = ('person', 'org')
CREATE = (
    'CREATE TABLE IF NOT EXISTS entities(id TEXT PRIMARY KEY,kind TEXT NOT NULL,created_at TEXT NOT NULL)',
    'CREATE TABLE IF NOT EXISTS entity_identifiers(id INTEGER PRIMARY KEY,entity_id TEXT NOT NULL,identifier TEXT NOT NULL,'
    'valid_from TEXT NOT NULL,valid_to TEXT,basis TEXT NOT NULL,assertion_id INTEGER,event_id INTEGER,run_id TEXT,account_id TEXT)',
    'CREATE UNIQUE INDEX IF NOT EXISTS entity_identifiers_open ON entity_identifiers(identifier) WHERE valid_to IS NULL',
    'CREATE INDEX IF NOT EXISTS entity_identifiers_identifier ON entity_identifiers(identifier)',
    'CREATE INDEX IF NOT EXISTS entity_identifiers_entity ON entity_identifiers(entity_id)',
    'CREATE TABLE IF NOT EXISTS entity_assertions(id INTEGER PRIMARY KEY,at TEXT NOT NULL,change TEXT NOT NULL,entity_id TEXT NOT NULL,'
    'other_id TEXT NOT NULL,basis TEXT NOT NULL,said_by TEXT NOT NULL,run_id TEXT)',
    'CREATE INDEX IF NOT EXISTS entity_assertions_entity ON entity_assertions(entity_id)',
    'CREATE INDEX IF NOT EXISTS entity_assertions_other ON entity_assertions(other_id)',
)
# Made last by ensure, so having it means everything above and every column is there
RETURNS = ('CREATE TABLE IF NOT EXISTS entity_returns(digest TEXT PRIMARY KEY,salt TEXT NOT NULL,entity_id TEXT NOT NULL,kind TEXT NOT NULL,'
           'created_at TEXT NOT NULL,valid_from TEXT NOT NULL,basis TEXT NOT NULL,at TEXT NOT NULL)')
SAID_BY = {'owner': 'owner', 'agent': 'agent'}  # a join's reason -> who said so; any other reason is a rule's: machine


def on(config):
    """Whether entity_ids is on (off by default)."""
    return (config or {}).get(FLAG) is True


def _has(db, table):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone())


def ensure(db):
    """The tables, their indexes, graph_nodes.entity_id and the id columns next to names (core.ENTITY_REFS), each only
    when missing. Called by a build with the flag on, so a Machine that never turned it on has none of them. The id
    columns are looked at each time (four table infos), so a table made after the first build gets one too."""
    from machine.store import core  # it imports graph, which imports this module
    if not _has(db, 'entity_returns'):
        for sql in CREATE:
            db.execute(sql)
        graph_publish.entity_column(db)
        db.execute(RETURNS)
    if 'account_id' not in {r[1] for r in db.execute('PRAGMA table_info(entity_identifiers)')}:
        # the account of the message it was first seen on, kept when that message goes and the link is cleared (deletion_reach.py)
        db.execute('ALTER TABLE entity_identifiers ADD COLUMN account_id TEXT')
    core.entity_columns(db)


def settle(db):
    """A build with the flag off: what a Work Fleet removal kept back for a rebuild with it on is not kept longer."""
    if _has(db, 'entity_returns'):
        db.execute('DELETE FROM entity_returns')


def _digest(salt, identifier):
    return hashlib.sha256(f'{salt}\n{identifier}'.encode()).hexdigest()


def leaving(db, events, config, now, accounts=()):
    """Work Fleet removal, before its sweep takes every row with one of these event ids, or of these accounts (a row
    whose message was taken out earlier keeps its account): each open row that is about to go leaves its entity under
    a salted hash of its identifier (entity_returns), for the rebuild right after (_returned). Nothing with the flag
    off or before a first build. Returns how many."""
    if not on(config) or not (events or accounts) or not _has(db, 'entity_returns'):
        return 0
    salt = (db.execute('SELECT salt FROM entity_returns LIMIT 1').fetchone() or [secrets.token_hex(16)])[0]
    going = []
    for column, values in (('event_id', sorted(events or ())), ('account_id', sorted(accounts or ()))):
        for i in range(0, len(values), 500):
            part = values[i:i + 500]
            going += db.execute('SELECT i.identifier,i.entity_id,e.kind,e.created_at,i.valid_from,i.basis FROM entity_identifiers i JOIN entities e ON e.id=i.entity_id '
                                f"WHERE i.valid_to IS NULL AND i.{column} IN ({','.join('?' * len(part))})", part).fetchall()
    db.executemany('INSERT OR REPLACE INTO entity_returns(digest,salt,entity_id,kind,created_at,valid_from,basis,at) VALUES(?,?,?,?,?,?,?,?)',
                   [(_digest(salt, r[0]), salt, *tuple(r)[1:], now) for r in going])
    return len(going)


def _returned(db, found, owner, first_event):
    """After a Work Fleet removal: an identifier the Graph still has (it is on a signal that stayed) whose row the
    sweep took gets its entity back, with the row's first date and reason. Then entity_returns is emptied: what was
    not claimed is on no signal any more. Returns how many came back."""
    kept = {r[0]: tuple(r) for r in db.execute('SELECT digest,salt,entity_id,kind,created_at,valid_from,basis FROM entity_returns')}
    if not kept:
        return 0
    salts = sorted({r[1] for r in kept.values()})
    have = {r[0] for r in db.execute('SELECT identifier FROM entity_identifiers WHERE valid_to IS NULL')}
    back = 0
    for identifier, node in owner.items():
        row = None if identifier in have else next((kept[d] for d in (_digest(s, identifier) for s in salts) if d in kept), None)
        if row and row[3] == found[node][0]:
            db.execute('INSERT OR IGNORE INTO entities(id,kind,created_at) VALUES(?,?,?)', row[2:5])
            db.execute('INSERT INTO entity_identifiers(entity_id,identifier,valid_from,basis,event_id) VALUES(?,?,?,?,?)',
                       (row[2], identifier, row[5], row[6], first_event(node, identifier)))
            back += 1
    db.execute('DELETE FROM entity_returns')
    return back


def link(db):
    """The entity next to each name that has none yet (core.ENTITY_REFS), set once through the Store's own function.
    Returns how many rows got one."""
    from machine.store import core  # it imports graph, which imports this module
    count = 0
    for table, name, column in core.ENTITY_REFS:
        if column not in {r[1] for r in db.execute(f'PRAGMA table_info({table})')}:
            continue
        if table == 'promises':
            nodes = graph_promises.whose(db, unlinked=True)  # its column is fixed in UNLINKED_SQL (test_entities checks)
            of = dict(db.execute("SELECT id,entity_id FROM graph_nodes WHERE kind='person' AND entity_id IS NOT NULL")) if nodes else {}
            pairs = [(of[node], promise) for promise, node in sorted(nodes.items()) if node in of]
        else:
            pairs = [tuple(r) for r in db.execute(f'SELECT i.entity_id,t.rowid FROM {table} t JOIN entity_identifiers i ON i.identifier=t.{name} AND i.valid_to IS NULL '
                                                  f'WHERE t.{column} IS NULL')]
        core.entity_link(db, table, pairs)
        count += len(pairs)
    if _has(db, 'projects'):
        for table, name, column in core.PROJECT_REFS:  # a project's own id, where its name is (projects.name is unique, any case)
            if column in {r[1] for r in db.execute(f'PRAGMA table_info({table})')}:
                pairs = [tuple(r) for r in db.execute(f'SELECT p.id,t.rowid FROM {table} t JOIN projects p ON p.name=t.{name} COLLATE NOCASE WHERE t.{column} IS NULL')]
                core.entity_link(db, table, pairs, column)
                count += len(pairs)
    return count


def project_gone(db, project_id):
    """A project deleted for good (graph.delete_project): its id comes off every row that carries it (PROJECT_REFS),
    so a later project that gets the same number is never taken for it. The name strings stay, as they do today."""
    from machine.store import core  # it imports graph, which imports this module
    for table, _, column in core.PROJECT_REFS:
        if column in {r[1] for r in db.execute(f'PRAGMA table_info({table})')}:
            db.execute(f'UPDATE {table} SET {column}=NULL WHERE {column}=?', (int(project_id),))


def groups(nodes, gone=None):
    """{node id: (kind, its identifiers, the node's own first)} for the people and organizations of a build's nodes
    (id, kind, ..., info). A person's are info.identifiers; an organization's its id and the websites folded into it
    (info.aliases, crm.decorate). gone(identifier) -> True for one deleted permanently: it is never in a group. An
    identifier is in one group only (the first node's, by id)."""
    out, taken = {}, set()
    for node in sorted(nodes, key=lambda n: n[0]):
        if node[1] not in KINDS:
            continue
        if node[1] == 'org' and isinstance(node[9], str) and '"aliases"' not in node[9]:
            more = None  # most organizations: one website, nothing to read
        else:
            info = node[9] if isinstance(node[9], dict) else json.loads(node[9] or '{}')
            more = info.get('identifiers') if node[1] == 'person' else info.get('aliases')
        found = [i for i in dict.fromkeys([node[0], *sorted(str(i) for i in more or ())]) if i not in taken and not (gone and gone(i))]
        if found:
            taken.update(found)
            out[node[0]] = (node[1], found)
    return out


def _new_id(db):
    while True:
        found = 'e-' + secrets.token_hex(8)
        if not db.execute('SELECT 1 FROM entities WHERE id=?', (found,)).fetchone():
            return found


def _why_joined(edges, inside, kind):
    """(basis, said_by) of a join that took `inside` (one entity's identifiers) into a node, from the build's joins
    of that node [(a, b, why)]: the owner's own first, then a review's, then the first rule's."""
    if kind == 'org':
        return 'alias', 'owner'  # "Same organization as…" (crm.merge_orgs): the only way two organizations are one
    crossing = [why for a, b, why in edges or () if why and (a in inside) != (b in inside)]
    for said in ('owner', 'agent'):
        if said in crossing:
            return 'merge', said
    return (crossing[0] if crossing else 'joined'), 'machine'


def _why_split(db, kind, here, there, cache):
    """(basis, said_by) of a split between two groups of identifiers: someone's "not the same" about a pair across
    them, else no join holds them together any more."""
    if 'apart' not in cache:
        cache['apart'] = {}
        if _has(db, 'graph_merges'):
            source = 'source' if 'source' in {r[1] for r in db.execute('PRAGMA table_info(graph_merges)')} else "'owner'"
            cache['apart'].update({frozenset((r[0], r[1])): ('not_same', SAID_BY.get(r[2], 'agent'))
                                   for r in db.execute(f'SELECT a,b,{source} FROM graph_merges WHERE same=0')})
        if _has(db, 'org_apart'):
            cache['apart'].update({frozenset((r[0], r[1])): ('apart', 'owner') for r in db.execute('SELECT a,b FROM org_apart')})
    if cache['apart']:
        found = [cache['apart'][pair] for pair in (frozenset((a, b)) for a in here for b in there) if pair in cache['apart']]
        if found:
            return sorted(found, key=lambda f: f[1] != 'owner')[0]
    return 'no_join', 'machine'


def _first_events(found, signals, links):
    """first(node id, identifier) -> the earliest signal the identifier was read from, None when there is none: a
    person's identifier by itself (signals: {identifier: event ids}), an organization by its members' (links)."""
    orgs = {}

    def person(identifier):
        seen = (signals or {}).get(identifier)
        return min(seen) if seen else None

    def first(node, identifier):
        if found[node][0] == 'person':
            return person(identifier)
        if not orgs:
            orgs[None] = None  # worked out once, and only when an organization's row is written
            for link in links or ():
                if link[2] == 'member' and link[0] in found:
                    seen = [e for e in map(person, found[link[0]][1]) if e is not None]
                    if seen:
                        orgs[link[1]] = min(seen + [orgs[link[1]]] if link[1] in orgs else seen)
        return orgs.get(node)
    return first


def plan(db, nodes, gone=None, signals=None, links=None):
    """What assign works out over everyone, reading only: (the groups, their first events, {identifier: node}, the open rows, the groups
    whose entity stays as it is). A build makes it in its read snapshot, before the write lock: whoever else writes these tables (a
    person deleted, a Work Fleet removal) moves graph_edits too, and such a build never publishes (machine/graph/core.py)."""
    found = groups(nodes, gone)
    first_event = _first_events(found, signals, links)
    owner = {i: node for node, (_, ids) in found.items() for i in ids}
    return (found, first_event, owner, *_standing(db, found, owner))


def _standing(db, found, owner):
    open_of, rows_of = {}, {}  # identifier -> its entity; entity -> its open rows [(row id, identifier, event)], oldest first
    if _has(db, 'entity_identifiers'):
        for row_id, entity, identifier, event in db.execute('SELECT id,entity_id,identifier,event_id FROM entity_identifiers WHERE valid_to IS NULL ORDER BY id'):
            open_of[identifier] = entity
            rows_of.setdefault(entity, []).append((row_id, identifier, event))
    # An entity stays with the node that has its oldest identifier the Graph still has
    anchor = {entity: next((owner[r[1]] for r in rows if r[1] in owner), None) for entity, rows in rows_of.items()}
    same = {node: open_of[ids[0]] for node, (_, ids) in found.items()  # nothing to write for these: almost everyone, on almost every build
            if anchor.get(open_of.get(ids[0])) == node and all(open_of.get(i) == open_of[ids[0]] for i in ids)}
    return open_of, rows_of, anchor, same


def assign(db, nodes, now, joined=None, gone=None, signals=None, links=None, planned=None):
    """Give each person and organization of a build's nodes its entity, in the build's write transaction, after its
    publish. joined: {node id: [(a, b, why)]}, the build's joins (machine/graph/joins.py). gone: graph.forgotten(db).
    signals: {identifier: the ids of the signals it is on} (machine.graph.join_keys.Keys.signals) and links: the build's links,
    for each new row's event_id. planned: plan, made before the write lock. Writes only what changed: a second run over the same nodes writes nothing. Returns
    {'entities', 'new', 'joins', 'splits', 'ms'}."""
    started = time.perf_counter()
    ensure(db)
    found, first_event, owner, open_of, rows_of, anchor, same = planned or plan(db, nodes, gone, signals, links)
    back = _returned(db, found, owner, first_event)
    if back:
        open_of, rows_of, anchor, same = _standing(db, found, owner)
    age = {entity: rows[0][0] for entity, rows in rows_of.items()}
    counts = {'new': 0, 'joins': 0, 'splits': 0}
    cache, closes, opens, wanted = {}, [], [], dict(same)

    def assertion(change, entity, other, basis, said_by):
        counts[change + 's'] += 1
        return db.execute('INSERT INTO entity_assertions(at,change,entity_id,other_id,basis,said_by) VALUES(?,?,?,?,?,?)',
                          (now, change, entity, other, basis, said_by)).lastrowid

    def move(row, entity, basis, by):  # the row closes and a new one opens under the other entity, with its event
        closes.append((now, row[0]))
        opens.append((entity, row[1], now, basis, by, row[2]))

    for node, (kind, ids) in found.items():
        if node in same:
            continue
        touching = list(dict.fromkeys(open_of[i] for i in ids if i in open_of))
        mine = sorted((e for e in touching if anchor[e] == node), key=lambda e: age[e])
        edges = (joined or {}).get(node)
        if mine:
            entity = mine[0]
            for other in mine[1:]:  # two entities turned out to be one: the younger's identifiers move, faded ones too
                basis, said_by = _why_joined(edges, {r[1] for r in rows_of[other]}, kind)
                by = assertion('join', entity, other, basis, said_by)
                for row in rows_of[other]:
                    if owner.get(row[1], node) == node:  # one that another node has now comes apart there
                        move(row, entity, basis, by)
                        open_of[row[1]] = entity
        else:
            entity = None
            if touching:  # split off: the entity these identifiers were before, when it has none left; else a new one
                for row in db.execute('SELECT entity_id FROM entity_identifiers WHERE identifier IN (SELECT value FROM json_each(?)) AND valid_to IS NOT NULL ORDER BY id DESC', (json.dumps(list(ids)),)):
                    if row[0] not in rows_of and row[0] not in wanted.values() and db.execute('SELECT 1 FROM entities WHERE id=? AND kind=?', (row[0], kind)).fetchone():
                        entity = row[0]
                        break
            if entity is None:
                entity = _new_id(db)
                db.execute('INSERT INTO entities(id,kind,created_at) VALUES(?,?,?)', (entity, kind, now))
                counts['new'] += 1
        wanted[node] = entity
        moved = {}  # an entity that stays with another node: its identifiers here come apart from it, one split each
        for i in ids:
            was = open_of.get(i)
            if was == entity:
                continue
            if was is None:  # an identifier with no entity yet
                if not mine and i == ids[0]:
                    basis = 'seen'
                else:
                    basis = 'alias' if kind == 'org' else next((w for a, b, w in edges or () if w and i in (a, b)), 'joined')
                opens.append((entity, i, now, basis, None, first_event(node, i)))
                continue
            if was not in moved:
                basis, said_by = _why_split(db, kind, ids, [r[1] for r in rows_of[was] if owner.get(r[1]) != node], cache)
                moved[was] = (basis, assertion('split', was, entity, basis, said_by))
            move(next(r for r in rows_of[was] if r[1] == i), entity, *moved[was])
    db.executemany('UPDATE entity_identifiers SET valid_to=? WHERE id=?', closes)
    db.executemany('INSERT INTO entity_identifiers(entity_id,identifier,valid_from,basis,assertion_id,event_id) VALUES(?,?,?,?,?,?)', opens)
    graph_publish.entity_ids(db, wanted)
    tidy(db)
    linked = link(db)
    return {'entities': len(wanted), **counts, 'back': back, 'linked': linked, 'ms': round((time.perf_counter() - started) * 1000, 1)}


def tidy(db):
    """An entity with no identifier row left (a delete took them) goes, with its id on any row that carries it and
    each assertion about one that is gone. Returns how many rows."""
    gone = [r[0] for r in db.execute('SELECT id FROM entities WHERE NOT EXISTS (SELECT 1 FROM entity_identifiers i WHERE i.entity_id=entities.id)')]
    if not gone:
        return 0
    from machine.store import core  # it imports graph, which imports this module
    count = core.entity_unlink(db, gone)
    count += db.execute('DELETE FROM entities WHERE NOT EXISTS (SELECT 1 FROM entity_identifiers i WHERE i.entity_id=entities.id)').rowcount
    return count + db.execute('DELETE FROM entity_assertions WHERE entity_id NOT IN (SELECT id FROM entities) '
                              'OR other_id NOT IN (SELECT id FROM entities)').rowcount


def forget(db, identifiers):
    """Delete permanently (graph.delete_person): the entities these identifiers are now go whole (also an identifier
    of theirs the Graph no longer had), with every row that ever named one of the identifiers and each assertion about
    an entity that is gone. Nothing is kept: the id is never given again. Returns how many rows went."""
    ids = sorted({str(i) for i in identifiers or ()})
    if not ids or not _has(db, 'entity_identifiers'):
        return 0
    gone, count = set(), 0
    for i in range(0, len(ids), 500):
        part = ids[i:i + 500]
        marks = ','.join('?' * len(part))
        gone |= {r[0] for r in db.execute(f'SELECT entity_id FROM entity_identifiers WHERE valid_to IS NULL AND identifier IN ({marks})', part)}
        count += db.execute(f'DELETE FROM entity_identifiers WHERE identifier IN ({marks})', part).rowcount
    from machine.store import core  # it imports graph, which imports this module
    for entity in sorted(gone):  # their graph_nodes rows, with the id on them, went before this (graph.delete_person)
        count += db.execute('DELETE FROM entity_identifiers WHERE entity_id=?', (entity,)).rowcount
        count += db.execute('DELETE FROM entities WHERE id=?', (entity,)).rowcount
        if _has(db, 'entity_returns'):
            count += db.execute('DELETE FROM entity_returns WHERE entity_id=?', (entity,)).rowcount
    return count + core.entity_unlink(db, sorted(gone)) + tidy(db)
