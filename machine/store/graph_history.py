"""History in the Graph (docs/help/history.md): older mail and meetings count toward closeness, last talked, who knows
whom and the people and organizations, by counting only. Never toward projects, to-dos, promises, "new" or reviews.

How a build (graph.build with history=True) takes it in: history rows from `since` on (graph_history), newest first.
`since` starts empty, so a new Machine's builds read no history at all; a graph pass after the first look (and only
while nothing of setup runs, machine/app/history.py history_hold) moves it back by at most STEP rows, so each pass
adds a bounded slice and the first pass over a year of history is spread over several builds.

What history adds to a person or organization node: its contact days in strength, wrote/heard/met, last_at and the
links between people. info.history counts its history rows, and info.live is the node's closeness from signals alone:
what the reviews, summaries, lookups and the Network pick people by (live()), so history never makes one of those
(a roles run also asks what someone close through history is to the owner, in the turns there are: Store.role_lines). A
history row goes to graph_history_events, never to graph_events, so nothing that reads a node's signals (reviews,
preparations, to-dos, the Team Graph) reads history. Three read both: Fleet's "who knows someone" (fleet._work_last),
under the same work-account and Team Graph rules as signals; the owner's own page Timeline (graph.timeline
history=True), as its last contact counts them; and a meeting briefing (machine/briefings/prep.py, machine/briefings/earlier_notes.py: BOTH)."""
import hashlib
import threading

# A node's signals and its history, for a join: their nodes are bound twice, as JSON lists
BOTH = ('(SELECT node_id,event_id,direct FROM graph_events WHERE node_id IN (SELECT value FROM json_each(?)) UNION ALL '
        'SELECT node_id,event_id,direct FROM graph_history_events WHERE node_id IN (SELECT value FROM json_each(?)))')
STEP = 5000  # history rows a graph pass may add to the ones the Graph has (a history of 27k: six passes, an hour)


def live(alias=''):
    """SQL for a node's closeness from signals alone (info.live, else strength: a node without history)."""
    prefix = alias + '.' if alias else ''
    return f"coalesce(json_extract({prefix}info,'$.live'),{prefix}strength)"


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS graph_history(id INTEGER PRIMARY KEY CHECK(id=1),since TEXT,at TEXT)')
    db.execute('CREATE TABLE IF NOT EXISTS graph_history_events(node_id TEXT NOT NULL,event_id INTEGER NOT NULL,at TEXT NOT NULL,'
               'direct INTEGER NOT NULL DEFAULT 0,PRIMARY KEY(node_id,event_id))')
    db.execute('CREATE INDEX IF NOT EXISTS graph_history_events_event ON graph_history_events(event_id)')  # a deletion goes by the message
    if 'direct' not in {r[1] for r in db.execute('PRAGMA table_info(graph_history_events)')}:  # as graph_events has it (2026-11-24): the next build fills it
        db.execute('ALTER TABLE graph_history_events ADD COLUMN direct INTEGER NOT NULL DEFAULT 0')


def since(db):
    """The oldest moment of history the Graph takes in, None before the first pass."""
    row = db.execute('SELECT since FROM graph_history WHERE id=1').fetchone()
    return row[0] if row else None


_opened, _opened_lock = {}, threading.Lock()  # database file -> {event id: (fingerprint, opened row)}, in this process
COLUMNS = 'SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE history=1 AND deleted=0 AND '
KEEP = True  # False in a process that builds once and ends (machine/graph/apart.py): nothing kept, rows stream one at a time


def rows(db, horizon, stored=False):
    """The history rows a build counts, from max(horizon, since) on, as (id, account_id, kind, occurred_at, metadata)
    with the metadata opened. [] before the first pass. A history row is sealed, and opening all of them on each build
    (an owner edit rebuilds the Graph) doubled a build's cost, so this process keeps them opened, as text, and opens
    only rows that are new or changed: a row is told by its account, kind, time and its stored, still sealed metadata,
    so one rewritten in place opens again, and one deleted or no longer history drops out. Without KEEP the rows come
    one at a time, opened as read: a year of history (tens of thousands of rows) is never held whole a second time.
    stored: a caller that opens rows itself (a build) then gets them as they are in the database."""
    start = since(db)
    if not start:
        return []
    if not KEEP:
        cursor = db.cursor()
        if stored:
            cursor.row_factory = None
        return (tuple(r) for r in cursor.execute(COLUMNS + 'occurred_at>=? ORDER BY occurred_at,id', (max(start, horizon),)))
    path = next((r[2] for r in db.execute('PRAGMA database_list') if r[1] == 'main'), '')
    raw = db.cursor()
    raw.row_factory = None  # as stored: nothing is opened to tell whether a row changed
    with _opened_lock:
        kept = _opened.get(path, {}) if path else {}
    order, out, marks = [], {}, {}
    for event_id, *row in raw.execute(COLUMNS + 'occurred_at>=? ORDER BY occurred_at,id', (max(start, horizon),)):  # one row at a time
        mark = hashlib.blake2b(repr(row).encode(), digest_size=16).digest()
        order.append(event_id)
        hit = kept.get(event_id)
        if hit and hit[0] == mark:
            out[event_id] = hit
        else:
            marks[event_id] = mark
    for r in _open(db, list(marks)):
        out[r[0]] = (marks[r[0]], r)
    if path:
        with _opened_lock:
            _opened.clear()  # one database per process: never a second copy kept
            _opened[path] = out
    return [out[i][1] for i in order if i in out]


def _open(db, ids):
    """These history rows, opened the usual way: the connection's own rows."""
    opened = []
    for begin in range(0, len(ids), 500):
        chunk = ids[begin:begin + 500]
        opened += [tuple(r) for r in db.execute(COLUMNS + f"id IN ({','.join('?' * len(chunk))})", chunk)]
    return opened


def advance(db, horizon, at, step=STEP):
    """One pass: `since` moves back so the next build takes in at most `step` more history rows. False when all history
    within the horizon is in already."""
    start = since(db)
    if start and start <= horizon:
        return False  # in up to the horizon: what the backfill adds from now on is in its next build
    row = db.execute('SELECT occurred_at FROM events WHERE history=1 AND deleted=0 AND occurred_at>=? AND occurred_at<? '
                     'ORDER BY occurred_at DESC LIMIT 1 OFFSET ?', (horizon, start or '9999', step - 1)).fetchone()
    if not row and not db.execute('SELECT 1 FROM events WHERE history=1 AND deleted=0 AND occurred_at<? LIMIT 1', (start or '9999',)).fetchone():
        return False  # no history (yet): nothing to take in
    db.execute('INSERT INTO graph_history(id,since,at) VALUES(1,?,?) ON CONFLICT(id) DO UPDATE SET since=excluded.since,at=excluded.at',
               (row[0] if row else horizon, at))
    return True


def stage(db, history_rows):
    """The build's node -> history row links in a temporary table (the first for a node and row counts): a year of them
    is never held as two dictionaries at once."""
    db.execute('CREATE TEMP TABLE IF NOT EXISTS staged_history_events(node_id TEXT NOT NULL,event_id INTEGER NOT NULL,'
               'at TEXT NOT NULL,direct INTEGER NOT NULL,PRIMARY KEY(node_id,event_id))')
    db.execute('DELETE FROM temp.staged_history_events')
    db.executemany('INSERT OR IGNORE INTO temp.staged_history_events(node_id,event_id,at,direct) VALUES(?,?,?,?)', history_rows)


def compare(db, some=False):
    """What publish would write for the staged links, in temporary tables: found before the write lock (machine.graph.publish.compare).
    some: only the messages in temp.changed_events were made again."""
    if some:
        db.execute('CREATE TEMP TABLE gone_history_events AS SELECT node_id,event_id FROM graph_history_events g '
                   'WHERE event_id IN (SELECT event_id FROM temp.changed_events) AND NOT EXISTS '
                   '(SELECT 1 FROM temp.staged_history_events s WHERE s.node_id=g.node_id AND s.event_id=g.event_id)')
    else:
        db.execute('CREATE TEMP TABLE gone_history_events AS SELECT node_id,event_id FROM graph_history_events g WHERE NOT EXISTS '
                   '(SELECT 1 FROM temp.staged_history_events s WHERE s.node_id=g.node_id AND s.event_id=g.event_id)')
    db.execute('CREATE TEMP TABLE new_history_events AS SELECT node_id,event_id,at,direct FROM temp.staged_history_events s WHERE NOT EXISTS '
               '(SELECT 1 FROM graph_history_events g WHERE g.node_id=s.node_id AND g.event_id=s.event_id AND g.at IS s.at AND g.direct IS s.direct)')


def publish(db, history_rows, compared=False):
    """The node -> history row links of a build, in place of the last build's: only what changed is written, as most
    builds (an owner edit) change few of them. history_rows: None when they are staged already; compared: what compare
    found still holds (machine.graph.publish.holds)."""
    if compared:
        db.execute('DELETE FROM graph_history_events WHERE (node_id,event_id) IN (SELECT node_id,event_id FROM temp.gone_history_events)')
        db.execute('INSERT OR REPLACE INTO graph_history_events(node_id,event_id,at,direct) SELECT node_id,event_id,at,direct FROM temp.new_history_events')
        return
    if history_rows is not None:
        stage(db, history_rows)
    db.execute('DELETE FROM graph_history_events WHERE NOT EXISTS (SELECT 1 FROM temp.staged_history_events s '
               'WHERE s.node_id=graph_history_events.node_id AND s.event_id=graph_history_events.event_id)')
    db.execute('INSERT OR REPLACE INTO graph_history_events(node_id,event_id,at,direct) SELECT node_id,event_id,at,direct '
               'FROM temp.staged_history_events s WHERE NOT EXISTS (SELECT 1 FROM graph_history_events g WHERE g.node_id=s.node_id '
               'AND g.event_id=s.event_id AND g.at IS s.at AND g.direct IS s.direct)')
    db.execute('DROP TABLE temp.staged_history_events')
