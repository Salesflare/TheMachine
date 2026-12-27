"""A graph build's publish (graph._build_in): the tables it makes, written as the changes from what is there.

A build used to empty graph_nodes, graph_links, graph_events, graph_unnamed and graph_same and write every row again,
under the write lock: seconds on a busy Machine, and every request that writes (Done, a sync, a merge) waited that long.
Most rows are the same from one build to the next, so only the rows that are new, changed or gone are written now;
what the tables hold afterwards is the same as before. Finding those rows happens before the lock (compare)."""
import json

import timeutil
from machine import change_log
from machine.sources import enrichment

# table: (how many lead columns are the key, its SELECT, DELETE and INSERT), written out: no SQL is put together
TABLES = {
    'graph_same': (2, 'SELECT a,b,why,score FROM graph_same',
                     'DELETE FROM graph_same WHERE a=? AND b=?',
                     'INSERT OR REPLACE INTO graph_same(a,b,why,score) VALUES(?,?,?,?)'),
    'graph_nodes': (1, 'SELECT id,kind,name,strength,last_at,signals,gap_days,quiet,trend,info FROM graph_nodes',
                      'DELETE FROM graph_nodes WHERE id=?',
                      'INSERT OR REPLACE INTO graph_nodes(id,kind,name,strength,last_at,signals,gap_days,quiet,trend,info) VALUES(?,?,?,?,?,?,?,?,?,?)'),
    'graph_links': (2, 'SELECT a,b,kind,strength,last_at FROM graph_links',
                      'DELETE FROM graph_links WHERE a=? AND b=?',
                      'INSERT OR REPLACE INTO graph_links(a,b,kind,strength,last_at) VALUES(?,?,?,?,?)'),
    'graph_events': (2, 'SELECT node_id,event_id,at,probable,direct FROM graph_events',
                       'DELETE FROM graph_events WHERE node_id=? AND event_id=?',
                       'INSERT OR REPLACE INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,?,?)'),
    'graph_unnamed': (1, 'SELECT key,event_ids,people,titles,size,last_at FROM graph_unnamed',
                        'DELETE FROM graph_unnamed WHERE key=?',
                        'INSERT OR REPLACE INTO graph_unnamed(key,event_ids,people,titles,size,last_at) VALUES(?,?,?,?,?,?)'),
}


# A row already there is changed in place: an UPDATE, which leaves its triggers the old row to compare with (an INSERT OR
# REPLACE is a new row to them). stamps.GRAPH_WHO counts a node only when who it is changed, not its strength or profile;
# stamps.GRAPH_SHARED and LINKS_SHARED count what the Team Graph's publish reads, not each link's new strength.
UPDATES = {
    'graph_nodes': 'UPDATE graph_nodes SET kind=?,name=?,strength=?,last_at=?,signals=?,gap_days=?,quiet=?,trend=?,info=? WHERE id=?',
    'graph_links': 'UPDATE graph_links SET kind=?,strength=?,last_at=? WHERE a=? AND b=?',
}


def _same(value):
    """A value as SQLite gives it back: a bool is an integer there."""
    return int(value) if isinstance(value, bool) else value


# graph_events, a row per node and signal (hundreds of thousands): the build's rows go to a temporary table, merged as
# the old INSERT ... ON CONFLICT left them (the first row's time, a confirmed label over a probable one, direct when any row is), and the difference is taken in SQL, so the build never holds them, and what the table has, as two
# dictionaries at once. Written out like TABLES.
EVENTS_STAGED = (
    'CREATE TEMP TABLE IF NOT EXISTS staged_graph_events(node_id TEXT NOT NULL,event_id INTEGER NOT NULL,at TEXT NOT NULL,'
    'probable INTEGER NOT NULL,direct INTEGER NOT NULL,PRIMARY KEY(node_id,event_id))',
    'INSERT INTO temp.staged_graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,?,?) ON CONFLICT(node_id,event_id) '
    'DO UPDATE SET probable=min(probable,excluded.probable),direct=max(direct,excluded.direct)',
    'DELETE FROM graph_events WHERE NOT EXISTS (SELECT 1 FROM temp.staged_graph_events s WHERE s.node_id=graph_events.node_id '
    'AND s.event_id=graph_events.event_id)',
    'INSERT OR REPLACE INTO graph_events(node_id,event_id,at,probable,direct) SELECT node_id,event_id,at,probable,direct '
    'FROM temp.staged_graph_events s WHERE NOT EXISTS (SELECT 1 FROM graph_events g WHERE g.node_id=s.node_id AND g.event_id=s.event_id '
    'AND g.at IS s.at AND g.probable IS s.probable AND g.direct IS s.direct)',
    'DROP TABLE temp.staged_graph_events',
)


def stage_events(db, rows):
    """Coalesce the build's event links in TEMP, without the main database's writer."""
    create, stage, _, _, _ = EVENTS_STAGED
    db.execute(create)
    db.execute('DELETE FROM temp.staged_graph_events')
    db.executemany(stage, ((row[0], int(row[1]), row[2], int(row[3]), int(row[4])) for row in rows))


def _staged_events(db, rows):
    if rows is not None:
        stage_events(db, rows)
    _, _, delete, insert, drop = EVENTS_STAGED
    out = db.execute(delete).rowcount + db.execute(insert).rowcount
    db.execute(drop)
    return out


# The rows of some only (machine/graph/part.py): with these ids, or one of them at either end
SOME = {
    'graph_same': 'SELECT a,b,why,score FROM graph_same WHERE a IN (SELECT value FROM json_each(:some)) UNION '
                  'SELECT a,b,why,score FROM graph_same WHERE b IN (SELECT value FROM json_each(:some))',
    'graph_nodes': 'SELECT id,kind,name,strength,last_at,signals,gap_days,quiet,trend,info FROM graph_nodes WHERE id IN (SELECT value FROM json_each(:some)) UNION '
                   "SELECT id,kind,name,strength,last_at,signals,gap_days,quiet,trend,info FROM graph_nodes WHERE id>='project:' AND id<'project;'",
    'graph_links': 'SELECT a,b,kind,strength,last_at FROM graph_links WHERE a IN (SELECT value FROM json_each(:some)) UNION '
                   'SELECT a,b,kind,strength,last_at FROM graph_links WHERE b IN (SELECT value FROM json_each(:some)) UNION '
                   "SELECT a,b,kind,strength,last_at FROM graph_links WHERE b>='project:' AND b<'project;'",
}


def differences(db, table, rows, some=None):
    """(keys gone, rows to change in place, rows to insert, [(node, old name, new name)]) to make `table` hold exactly `rows` (INSERT OR REPLACE order: a
    later row with the same key wins). Reads only. some: ids, when rows has only what is theirs (SOME)."""
    select = TABLES[table][1]
    return changes(table, rows, db.execute(select) if some is None or table not in SOME else db.execute(SOME[table], {'some': json.dumps(sorted(some))}))


def changes(table, rows, there):
    """differences, against these rows of the table."""
    keyed, new = TABLES[table][0], {}
    for row in rows:
        row = tuple(_same(v) for v in row)
        new[row[:keyed]] = row
    gone, held, renamed = [], set(), []
    for row in there:  # a row at a time, and what stays as it is goes from `new`: never the whole table a second time
        row = tuple(row)
        key = row[:keyed]
        if key not in new:
            gone.append(key)
        elif new[key] == row:
            del new[key]
        else:
            held.add(key)
            if table == 'graph_nodes' and row[2] and row[2] != new[key][2] and row[1] in ('person', 'org'):
                renamed.append((row[0], row[2], new[key][2]))
    in_place = [row for key, row in new.items() if key in held] if table in UPDATES else []
    return gone, in_place, [row for key, row in new.items() if key not in held] if in_place else list(new.values()), renamed


def write(db, table, found):
    """Write what differences found. Returns how many rows were written or deleted."""
    keyed, _, delete, insert = TABLES[table]
    gone, there, new, renamed = found
    db.executemany(delete, gone)
    if there:
        db.executemany(UPDATES[table], [(*row[keyed:], *row[:keyed]) for row in there])
    db.executemany(insert, new)
    if renamed and enrichment.details_on(db):  # what they were called, in the log (machine/people/detail_page.py)
        change_log.named(db, renamed, timeutil.stamp())
    return len(gone) + len(there) + len(new)


def replace(db, table, rows):
    """Make `table` hold exactly `rows`, writing only the difference. Returns how many rows were written or deleted."""
    return _staged_events(db, rows) if table == 'graph_events' else write(db, table, differences(db, table, rows))


# The same difference as EVENTS_STAGED takes, kept in temporary tables: found before the write lock, written under it.
EVENTS_COMPARED = (
    'CREATE TEMP TABLE gone_graph_events AS SELECT node_id,event_id FROM graph_events g WHERE NOT EXISTS '
    '(SELECT 1 FROM temp.staged_graph_events s WHERE s.node_id=g.node_id AND s.event_id=g.event_id)',
    'CREATE TEMP TABLE new_graph_events AS SELECT node_id,event_id,at,probable,direct FROM temp.staged_graph_events s WHERE NOT EXISTS '
    '(SELECT 1 FROM graph_events g WHERE g.node_id=s.node_id AND g.event_id=s.event_id AND g.at IS s.at AND g.probable IS s.probable '
    'AND g.direct IS s.direct)',
)
EVENTS_WRITTEN = (
    'DELETE FROM graph_events WHERE (node_id,event_id) IN (SELECT node_id,event_id FROM temp.gone_graph_events)',
    'INSERT OR REPLACE INTO graph_events(node_id,event_id,at,probable,direct) SELECT node_id,event_id,at,probable,direct FROM temp.new_graph_events',
)


EVENTS_COMPARED_SOME = (  # a build that made only the rows of the messages in temp.changed_events, and of every project
    'CREATE TEMP TABLE gone_graph_events AS SELECT node_id,event_id FROM graph_events g WHERE (event_id IN (SELECT event_id FROM temp.changed_events) '
    "AND NOT (node_id>='project:' AND node_id<'project;') OR node_id>='project:' AND node_id<'project;') AND NOT EXISTS "
    '(SELECT 1 FROM temp.staged_graph_events s WHERE s.node_id=g.node_id AND s.event_id=g.event_id)',
    EVENTS_COMPARED[1],
)


def compare(db, same_rows, nodes, links, unnamed_rows, some=False, scope=None):
    """What publish would write ({table: differences}; the staged event links' in temporary tables), found in the build's
    read snapshot: a big Graph's rows are read and compared before the write lock, not under it. It holds for as long as
    nobody else changed a table (holds). some: only the messages in temp.changed_events were made again; scope: {table: whose rows were}."""
    scope = scope or {}
    for sql in EVENTS_COMPARED_SOME if some else EVENTS_COMPARED:
        db.execute(sql)
    return {table: differences(db, table, rows, scope.get(table)) for table, rows in (('graph_same', same_rows), ('graph_nodes', nodes),
                                                                    ('graph_links', links), ('graph_unnamed', unnamed_rows))}


COMPARED = (*TABLES, 'graph_history_events')


def holds(before, now):
    """Nobody changed a compared table between the snapshot and the lock: its counters (machine/graph/setup.py counters)."""
    return before is not None and now is not None and all(before.get(t) is not None and before[t] == now.get(t) for t in COMPARED)


def entity_column(db):
    """graph_nodes.entity_id, when missing (machine/store/entities.py, with entity_ids on)."""
    if 'entity_id' not in {r[1] for r in db.execute('PRAGMA table_info(graph_nodes)')}:
        db.execute('ALTER TABLE graph_nodes ADD COLUMN entity_id TEXT')


def entity_ids(db, wanted):
    """Each person's and organization's permanent id on its node ({node id: entity id}), after the publish: only the
    rows where it differs, so a build that changed nobody's writes none. No trigger counts it as a change to who
    someone is (stamps.GRAPH_WHO, GRAPH_SHARED, graph_identifiers)."""
    have = dict(db.execute("SELECT id,entity_id FROM graph_nodes WHERE kind IN ('person','org')").fetchall())
    return db.executemany('UPDATE graph_nodes SET entity_id=? WHERE id=?',
                          [(entity, node) for node, entity in wanted.items() if node in have and have[node] != entity]).rowcount


def publish(db, same_rows, nodes, links, event_rows, unnamed_rows, compared=None):
    """The build's tables, as the changes from what they hold (in the build's write transaction). A publish is a
    generation: it moves the fence (graph_edits), so a build computed from a snapshot before it (a sync's moved time, a
    link) computes again instead of publishing over it; the build's mark counts it as its own write (setup.mark).
    compared: what compare found, when it still holds; else the rows are compared here."""
    db.execute('UPDATE graph_edits SET n=n+1 WHERE id=1')
    if compared is not None:
        return sum(write(db, table, found) for table, found in compared.items()) + sum(db.execute(sql).rowcount for sql in EVENTS_WRITTEN)
    return sum(replace(db, table, rows) for table, rows in (('graph_same', same_rows), ('graph_nodes', nodes), ('graph_links', links),
                                                            ('graph_events', event_rows), ('graph_unnamed', unnamed_rows)))
