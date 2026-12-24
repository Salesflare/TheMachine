"""Documents where they matter: a kept document (docs.page, machine/sources/doc_pages.py) linked to the projects it belongs to, and the
documents a person's, an organization's or a project's page lists and a to-do's preparation reads.

- People: the Graph links a document to who owns it and who edited it last (graph.touches, from doc_pages' `people`),
  and an organization has its people's documents. Nothing here: the Graph's own links (graph_events, and history's).
- Projects: a document goes on a project (event_projects, source DOC_LINK or DOC_TITLE) when one of the project's
  messages links it (a Google Doc's link; a Word file's sharing link doesn't name the file, so Word files go by title),
  or its title is the project's name exactly (case and spacing aside). Never across Work and Personal: the document's
  connection is on the side of the message that links it, or of the project (project_side). The messages are read
  once each for their Google links (doc_mentions, MENTION_BATCH a step after their id mark), so a link sent before
  the document came in still counts once it does.
- Shown (documents): newest edit first, DOCS_SHOWN a page, title, when it was last edited and its link; on a record's
  page only the documents on its side (a Work person's page never lists a Personal document; an organization is on
  its people's one side; a record on neither side yet lists them all). The owner's own dashboard only: an agent's Graph reads (graph.detail) never list them, and the team's Graph leaves documents out
  (shared_graph_private: docs.page is no team item).
- A to-do's preparation (todo_docs): the documents on its people and its project, before the ones found by meaning,
  through the same area check as every note (ObsidianApp.note_rows): a Personal document never reaches a Work to-do.
- A document that goes (deleted, unshared) leaves every list with its row (events.deleted)."""
import json
import sqlite3

from machine.graph import core as graph
from machine.kinds import of

KIND = 'docs.page'
DOC_LINK, DOC_TITLE = 'doc_link', 'doc_title'  # event_projects.source of a document linked in a project's message, or named like it
SOURCES = (DOC_LINK, DOC_TITLE)
MESSAGE_KINDS = tuple(k for group in ('email', 'meetings', 'intercom', 'chats') for k in of(timeline=group))
MENTION_BATCH = 5000  # events passed a step (only messages are opened): the first steps after an update walk the older ones
DOCS_SHOWN = 12
SOURCE_MARK = {'google': 'google_doc_page', 'microsoft': 'word_page'}  # its row's source icon on the dashboard (todos-logos.js MONO): Google Docs or Word
TODO_DOCS = 6
SCHEMA = '''
CREATE TABLE IF NOT EXISTS doc_mentions(event_id INTEGER NOT NULL,file_id TEXT NOT NULL,PRIMARY KEY(event_id,file_id));
CREATE INDEX IF NOT EXISTS doc_mentions_file ON doc_mentions(file_id);
CREATE TABLE IF NOT EXISTS doc_mention_mark(id INTEGER PRIMARY KEY CHECK(id=1),event_id INTEGER NOT NULL);
'''


def ensure(db):
    db.executescript(SCHEMA)


def name_key(text):
    return ' '.join(str(text or '').split()).casefold()


def sides(config):
    """{account id: 'work' or 'personal'} as its to-dos are labeled (graph.account_side)."""
    return {a.get('id'): graph.account_side(a) for a in (config or {}).get('accounts', []) if a.get('id')}


def project_side(db, pid, account_sides):
    """A project's side as the Graph reads it (machine/graph/sides.py): Work on a board, else the one side its messages
    came from; None when they came from both or it has none. Its documents aside."""
    row = db.execute('SELECT board_id FROM projects WHERE id=?', (pid,)).fetchone()
    if not row:
        return None
    if row['board_id'] is not None:
        return 'work'
    found = {account_sides.get(r[0]) for r in db.execute(
        f"SELECT DISTINCT account_id FROM events WHERE deleted=0 AND kind<>? AND id IN (SELECT event_id FROM event_projects WHERE project_id=? "
        f"AND source NOT IN ({','.join('?' * len(SOURCES))}) UNION SELECT event_id FROM graph_events WHERE node_id=? AND probable=0)",
        (KIND, pid, *SOURCES, 'project:' + str(pid)))} - {None}
    return found.pop() if len(found) == 1 else None


def scan(db):
    """One step of reading messages for the Google Docs they link (doc_mentions): the next MENTION_BATCH after the mark.
    Returns how many were read."""
    mark = db.execute('SELECT event_id FROM doc_mention_mark WHERE id=1').fetchone()
    passed = db.execute('SELECT id,kind FROM events WHERE id>? ORDER BY id LIMIT ?', (mark[0] if mark else 0, MENTION_BATCH)).fetchall()
    if not passed:
        return 0
    wanted = [r['id'] for r in passed if r['kind'] in MESSAGE_KINDS]  # only messages are opened
    rows = db.execute('SELECT id,title,body FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(wanted),)).fetchall() if wanted else []
    from machine import google_links  # noqa: PLC0415
    found = []
    for r in rows:
        text = f"{r['title'] or ''}\n{r['body'] or ''}"
        if 'google' in text.lower():
            found += [(r['id'], f) for f in dict.fromkeys(google_links.ids(text, google_links.DOC) + google_links.ids(text, google_links.ANY))]
    db.executemany('INSERT OR IGNORE INTO doc_mentions(event_id,file_id) VALUES(?,?)', found)
    db.execute('INSERT OR REPLACE INTO doc_mention_mark(id,event_id) VALUES(1,?)', (passed[-1]['id'],))
    return len(rows)


def documents(db):
    """[(event id, account id, file id, title)] of every kept document."""
    return [(r['id'], r['account_id'], r['source_id'][len('page:'):], r['title'])
            for r in db.execute("SELECT id,account_id,source_id,title FROM events WHERE kind=? AND deleted=0", (KIND,))]


def link(db, config, now):
    """Documents onto projects: linked in one of a project's messages (on the message's side), or titled with an open
    project's name (on the project's side). Returns how many links were added."""
    docs = documents(db)
    if not docs:
        return 0
    account_sides, rows = sides(config), []
    by_file = {}
    for event_id, account_id, file_id, _ in docs:
        by_file.setdefault(file_id, []).append((event_id, account_id))
    marks = ','.join('?' * len(SOURCES))
    for r in db.execute(f"SELECT m.file_id,e.account_id,p.project_id FROM doc_mentions m JOIN events e ON e.id=m.event_id AND e.deleted=0 "
                        f"JOIN (SELECT event_id,project_id FROM event_projects WHERE source NOT IN ({marks}) UNION "
                        "SELECT event_id,CAST(substr(node_id,9) AS INTEGER) FROM graph_events WHERE node_id LIKE 'project:%' AND probable=0) p "
                        "ON p.event_id=m.event_id JOIN projects o ON o.id=p.project_id AND o.closed_at IS NULL", SOURCES):
        side = account_sides.get(r['account_id'])
        rows += [(d, r['project_id'], DOC_LINK) for d, a in by_file.get(r['file_id'], ()) if side and account_sides.get(a) == side]
    open_ = {r['id']: r['name'] for r in db.execute('SELECT id,name FROM projects WHERE closed_at IS NULL')}
    names, seen = {name_key(n): pid for pid, n in open_.items()}, {}
    for event_id, account_id, _, title in docs:
        pid = names.get(name_key(title))
        if pid is None:
            continue
        if pid not in seen:
            seen[pid] = project_side(db, pid, account_sides)
        if seen[pid] and account_sides.get(account_id) == seen[pid]:
            rows.append((event_id, pid, DOC_TITLE))
    have = {(r[0], r[1]) for r in db.execute('SELECT event_id,project_id FROM event_projects WHERE event_id IN (SELECT value FROM json_each(?))',
                                             (json.dumps([d[0] for d in docs]),))}
    new = {}
    for event_id, pid, source in rows:
        if (event_id, pid) not in have and pid in open_:
            new.setdefault((pid, source), set()).add(event_id)
    for (pid, source), ids in new.items():  # through the Graph's one writer of labels, by its open project's name
        graph.label(db, sorted(ids), open_[pid], source, now)
    return sum(len(ids) for ids in new.values())


def step(db, config, now):
    """The step the Graph worker takes before a build (GraphActions.doc_links_step): nothing without a kept document."""
    if not db.execute('SELECT 1 FROM events WHERE kind=? AND deleted=0 LIMIT 1', (KIND,)).fetchone():
        return {}
    ensure(db)
    return {'read': scan(db), 'linked': link(db, config, now)}


# ------------------------------------------------------------------------------------------------ shown and read

def _ids(db, node):
    """The ids of the documents on a record: a person's (the Graph's links to their identities, history's too), an
    organization's (its people's) or a project's (on it, or linked by the Graph)."""
    row = graph.resolve(db, node)
    if not row:
        return []
    if row['kind'] == 'project':
        pid = int(row['id'].split(':', 1)[1])
        sql = 'SELECT event_id FROM event_projects WHERE project_id=? UNION SELECT event_id FROM graph_events WHERE node_id=? AND probable=0'
        return [r[0] for r in db.execute(sql, (pid, row['id']))]
    people = [row['id']] if row['kind'] == 'person' else [r[0] for r in db.execute(
        "SELECT a FROM graph_links WHERE b=? AND kind='member'", (row['id'],))] if row['kind'] == 'org' else []
    out = []
    for table in ('graph_events', 'graph_history_events'):
        try:
            out += [r[0] for r in db.execute(f"SELECT event_id FROM {table} WHERE node_id IN (SELECT value FROM json_each(?))", (json.dumps(people),))]
        except sqlite3.OperationalError:
            continue  # no history table on a bare graph
    return out


def record_side(db, node, account_sides):
    row = graph.resolve(db, node)
    if not row:
        return None
    if row['kind'] == 'project':
        return project_side(db, int(row['id'].split(':', 1)[1]), account_sides)
    if row['kind'] == 'org':  # the one side its people are on
        found = {json.loads(r[0] or '{}').get('side') for r in db.execute(
            "SELECT n.info FROM graph_links l JOIN graph_nodes n ON n.id=l.a WHERE l.b=? AND l.kind='member'", (row['id'],))} - {None}
        return found.pop() if len(found) == 1 else None
    return (json.loads(row['info'] or '{}') or {}).get('side')


def for_record(db, node, config, limit=DOCS_SHOWN):
    """The documents a record's page lists: [{'id', 'title', 'at', 'url', 'source'}], newest edit first. A Work or Personal record
    lists only the documents on its side; one that is neither yet (both, or nothing to go on) lists them all."""
    account_sides = sides(config)
    side = record_side(db, node, account_sides)
    ids = sorted(set(_ids(db, node)))
    if not ids:
        return []
    out = []
    # the kind written out: from the documents' own small index (events_kind_docs_page), not each of the record's messages
    for r in db.execute("SELECT id,account_id,occurred_at,title,metadata FROM events WHERE id IN (SELECT id FROM events WHERE kind='docs.page') AND deleted=0 "
                        "AND +id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at DESC,id", (json.dumps(ids),)):
        if side in ('work', 'personal') and account_sides.get(r['account_id']) != side:
            continue
        meta = json.loads(r['metadata'] or '{}') if isinstance(r['metadata'], str) else (r['metadata'] or {})
        url = str(meta.get('source_url') or '')
        out.append({'id': r['id'], 'title': ' '.join(str(r['title'] or '').split())[:200], 'at': r['occurred_at'],
                    'url': url if url.startswith('https://') else None, 'source': SOURCE_MARK.get(meta.get('provider'), 'google_doc_page')})
        if len(out) >= limit:
            break
    return out


def event_ids(value):
    """A to-do's event ids from its column, as ints ([] when unreadable)."""
    try:
        return [int(i) for i in json.loads(value or '[]')]
    except (TypeError, ValueError):
        return []


def todo_records(db, row):
    """The people and project a to-do is on (row: its event_ids and project): its signals' records, then its named
    project. Graph node ids, in order, once each."""
    nodes = [r[0] for r in db.execute("SELECT DISTINCT n.id FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id "
                                      "WHERE g.event_id IN (SELECT value FROM json_each(?)) AND g.probable=0 AND n.kind IN ('person','project')",
                                      (json.dumps(event_ids(row['event_ids'])),))]
    if row['project']:
        named = db.execute('SELECT id FROM projects WHERE name=? COLLATE NOCASE', (row['project'],)).fetchone()
        nodes += ['project:' + str(named[0])] if named else []
    return list(dict.fromkeys(nodes))


def todo_docs(db, suggestion_id, limit=TODO_DOCS):
    """The documents on a to-do's people and its project (its signals' records, its named project), newest edit first:
    event ids for its preparation, whose area check (ObsidianApp.note_rows) decides which it may read."""
    row = db.execute('SELECT event_ids,project FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if not row:
        return []
    own = event_ids(row['event_ids'])
    ids = {i for n in todo_records(db, row) for i in _ids(db, n)} - set(own)
    if not ids:
        return []
    return [r[0] for r in db.execute("SELECT id FROM events WHERE kind=? AND deleted=0 AND id IN (SELECT value FROM json_each(?)) "
                                     "ORDER BY occurred_at DESC LIMIT ?", (KIND, json.dumps(sorted(ids)), limit))]
