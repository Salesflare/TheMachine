"""A graph build's publish (graph._build_in): the tables it makes, written as the changes from what is there.

A build used to empty graph_nodes, graph_links, graph_events, graph_unnamed and graph_same and write every row again,
under the write lock: seconds on a busy Machine, and every request that writes (Done, a sync, a merge) waited that long.
Most rows are the same from one build to the next, so only the rows that are new, changed or gone are written now;
what the tables hold afterwards is the same as before."""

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


def replace(db, table, rows):
    """Make `table` hold exactly `rows` (INSERT OR REPLACE order: a later row with the same key wins), writing only
    the difference. Returns how many rows were written or deleted."""
    keyed, select, delete, insert = TABLES[table]
    if table == 'graph_events':
        return _staged_events(db, rows)
    else:
        new = {}
        for row in rows:
            row = tuple(_same(v) for v in row)
            new[row[:keyed]] = row
    have = {tuple(r[:keyed]): tuple(r) for r in db.execute(select)}
    gone = [key for key in have if key not in new]
    db.executemany(delete, gone)
    changed = [row for key, row in new.items() if have.get(key) != row]
    update = UPDATES.get(table)
    if update:
        db.executemany(update, [(*row[keyed:], *row[:keyed]) for row in changed if row[:keyed] in have])
        db.executemany(insert, [row for row in changed if row[:keyed] not in have])
    else:
        db.executemany(insert, changed)
    return len(gone) + len(changed)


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


def publish(db, same_rows, nodes, links, event_rows, unnamed_rows):
    """The build's tables, as the changes from what they hold (in the build's write transaction). A publish is a
    generation: it moves the fence (graph_edits), so a build computed from a snapshot before it (a sync's moved time, a
    link) computes again instead of publishing over it; the build's mark counts it as its own write (setup.mark)."""
    db.execute('UPDATE graph_edits SET n=n+1 WHERE id=1')
    return sum(replace(db, table, rows) for table, rows in (('graph_same', same_rows), ('graph_nodes', nodes), ('graph_links', links),
                                                            ('graph_events', event_rows), ('graph_unnamed', unnamed_rows)))
