"""Kept documents on the project they belong to by meaning, where their own words name none (machine/graph/doc_about.py). Behind
`docs_by_meaning`, off; it needs search by meaning (machine/search/embeddings.py), whose vectors it compares. No model is
asked. evals/doc-about/README.md has how often it is right.

- A document is on a project when its NEAREST messages there are at NEAR or closer on average, that is AHEAD closer than
  every other open project, and somebody of the project is in it by first name. Only a document that is on no project
  yet and whose title and folder say nothing: what the owner, a link or a name says always goes first.
- Kept: doc_meaning, the document, the project and the ids of the messages it is close to; doc_meaning_state, which version
  was looked at; doc_off, what the owner took off a project, for good, whatever the document becomes. Ids only: whom it names is
  read from it when its page is shown. All follow their document (triggers), and a project that goes takes its own along (project_gone).
- Looked at in the background, after doc_about: new and changed documents, newest first, STEP a round, in a process of its
  own (machine/steps_apart.py), and one whose messages all left the project again. Never in QUIET, while the night's work runs.
- Shown (doc_links.for_record) with why, on the owner's page of the project only, on the document's side (Work or Personal)."""
import collections
import json

from machine import apart, feature_flags, kinds
from machine.graph import about_rules, core as graph
from machine.search import embeddings
import timeutil

FLAG = 'docs_by_meaning'
KINDS = kinds.of(flag='notes')
RULES = '1'   # raised when what follows changes: every document is looked at again
NEAREST = 3   # a project is as near as the average of its messages nearest to the document
NEAR = 0.42   # at least so near (cosine)
AHEAD = 0.04  # and so much nearer than any other project
MOST = 200    # of a project's messages compared, the newest
PEOPLE = 12   # of a project's people it is known by, the closest to it
STEP = 200
PART = 25
QUIET = ('01:30', '03:30')
SCHEMA = (
    'CREATE TABLE IF NOT EXISTS doc_meaning(node_id TEXT NOT NULL,event_id INTEGER NOT NULL,messages TEXT NOT NULL,PRIMARY KEY(node_id,event_id))',
    'CREATE INDEX IF NOT EXISTS doc_meaning_event ON doc_meaning(event_id)',
    'CREATE TABLE IF NOT EXISTS doc_meaning_state(event_id INTEGER PRIMARY KEY,version INTEGER NOT NULL,mark TEXT NOT NULL)',
    'CREATE TABLE IF NOT EXISTS doc_off(node_id TEXT NOT NULL,event_id INTEGER NOT NULL,at TEXT NOT NULL,PRIMARY KEY(node_id,event_id))',
    'CREATE INDEX IF NOT EXISTS doc_off_event ON doc_off(event_id)',
    'CREATE TRIGGER IF NOT EXISTS doc_meaning_event_deleted AFTER UPDATE OF deleted ON events WHEN new.deleted=1 BEGIN '
    'DELETE FROM doc_meaning WHERE event_id=new.id; DELETE FROM doc_meaning_state WHERE event_id=new.id; END',
    'CREATE TRIGGER IF NOT EXISTS doc_meaning_event_gone AFTER DELETE ON events BEGIN '
    'DELETE FROM doc_meaning WHERE event_id=old.id; DELETE FROM doc_meaning_state WHERE event_id=old.id; DELETE FROM doc_off WHERE event_id=old.id; END',
)
# Read by doc_about, not looked at since: its vector is asked for after, one by one
WAITING = """SELECT s.event_id,s.version FROM doc_about_state s LEFT JOIN doc_meaning_state m ON m.event_id=s.event_id
 CROSS JOIN event_vectors v ON v.event_id=s.event_id AND v.version=s.version AND v.model=:model AND v.dims=:dims
 WHERE s.read_at>'' AND (m.event_id IS NULL OR m.version<>s.version OR m.mark<>:mark) ORDER BY s.event_id DESC LIMIT :limit"""
# None of the messages it was close to is on the project any more
LEFT = """SELECT d.event_id,s.version FROM doc_meaning d JOIN doc_about_state s ON s.event_id=d.event_id AND s.read_at>'' WHERE NOT EXISTS
 (SELECT 1 FROM json_each(d.messages) m CROSS JOIN graph_events g ON g.node_id=d.node_id AND g.event_id=m.value) LIMIT :limit"""
# A project's messages, newest first: no document of its own, and no meeting, whose bare title reads like every other
MESSAGES = """SELECT g.event_id FROM graph_events g CROSS JOIN events e ON e.id=g.event_id WHERE g.node_id=:node AND g.probable=0 AND e.deleted=0
 AND e.kind NOT IN (SELECT value FROM json_each(:not)) ORDER BY g.at DESC,g.event_id DESC LIMIT :most"""
TEAM = """SELECT id FROM (SELECT node_id AS id,9e9 AS near FROM project_people WHERE project_id=:project
 UNION ALL SELECT a,strength FROM graph_links WHERE b=:node AND kind='project') GROUP BY id ORDER BY max(near) DESC,id LIMIT :most"""


def ensure(db):
    for sql in SCHEMA:
        db.execute(sql)


def project_gone(db, node):
    """A project deleted for good (graph.delete_project): its documents may be looked at again, and its id says nothing any more."""
    if graph._table(db, 'doc_meaning'):
        for sql in ('DELETE FROM doc_meaning_state WHERE event_id IN (SELECT event_id FROM doc_meaning WHERE node_id=?)',
                    'DELETE FROM doc_meaning WHERE node_id=?', 'DELETE FROM doc_off WHERE node_id=?'):
            db.execute(sql, (node,))


def on(config):
    return feature_flags.on(config, FLAG)


def mark_of(settings):
    return f"{RULES}.{settings.get('model', '')}.{int(settings.get('dims', 256))}"


def team(db, node, named):
    """{first name, folded: person id} of the project's people. named: {person id: their name}."""
    out = {}
    for r in db.execute(TEAM, {'project': int(node.split(':', 1)[1]), 'node': node, 'most': PEOPLE}):
        key = about_rules.key_of(about_rules.Record(r[0], 'person', named[r[0]])) if named.get(r[0]) else ()
        if key:
            out.setdefault(key[0], r[0])
    return out


def capitals(title, text):
    """The words of a document that are written as a name."""
    return {w.text for w in about_rules.words_of(f'{title}\n\n{str(text or "")[:about_rules.TEXT_CHARS]}') if w.capital}


class Projects:
    """The open projects, each with its people's first names and the vectors of its messages, read when asked for."""

    def __init__(self, db, settings, named):
        self.db, self.settings = db, settings
        self.nodes = ['project:' + str(r[0]) for r in db.execute('SELECT id FROM projects WHERE closed_at IS NULL AND merged_into IS NULL ORDER BY id')]
        self.team = {node: team(db, node, named) for node in self.nodes}
        self.vectors = {}

    def near(self, node, vector):
        """(how near a document is, its nearest messages there), or None with too few messages to say."""
        if node not in self.vectors:
            ids = [r[0] for r in self.db.execute(MESSAGES, {'node': node, 'not': json.dumps([*KINDS, 'calendar.event']), 'most': MOST})]
            self.vectors[node] = graph.load_vectors(self.db, ids, self.settings)
        found = sorted(((graph.cosine(vector, v), i) for i, v in self.vectors[node].items()), reverse=True)[:NEAREST]
        return (sum(c for c, _ in found) / NEAREST, [i for _, i in found]) if len(found) == NEAREST else None

    def of(self, vector, words):
        """(project, the messages it is near to) of a document with these words written as names, or None."""
        named = [node for node in self.nodes if self.team[node].keys() & words]
        near = {node: found for node in named if (found := self.near(node, vector))}
        best = max(near, key=lambda node: (near[node][0], node), default=None)
        if best is None or near[best][0] < NEAR:
            return None  # most documents: the other projects needn't be compared
        for node in self.nodes:
            other = near.get(node) or self.near(node, vector) if node != best else None
            if other and near[best][0] - other[0] < AHEAD:
                return None
        return best, near[best][1]


def look(db, config, limit):
    """What a step finds, only reading (it can be another process, machine/steps_apart.py), in plain values:
    [(document, version, project or None, message ids)]. It ends early when a Do it or a review starts."""
    from machine.graph import doc_about, doc_links  # noqa: PLC0415 - they show what this finds
    settings = embeddings.settings(config)
    if not settings or not graph._table(db, 'event_vectors'):
        return []
    asked = {'model': settings.get('model', ''), 'dims': int(settings.get('dims', 256)), 'mark': mark_of(settings), 'limit': limit}
    todo = dict(tuple(r) for r in (*db.execute(LEFT, {'limit': limit}).fetchall(), *db.execute(WAITING, asked).fetchall()))
    if not todo:
        return []
    records, _ = doc_about.records(db, config)
    names, account_sides = about_rules.Names(records), doc_links.sides(config)
    projects, side, out = Projects(db, settings, {r.id: r.name for r in records if r.kind == 'person'}), {}, []
    ids = sorted(todo, reverse=True)[:limit]
    for n in range(0, len(ids), PART):
        if n and apart.running(db, config):
            break
        part = json.dumps(ids[n:n + PART])
        vectors = graph.load_vectors(db, ids[n:n + PART], settings)
        have = {r[0] for r in db.execute("SELECT event_id FROM event_projects WHERE event_id IN (SELECT value FROM json_each(:ids)) UNION "
                                         "SELECT event_id FROM graph_events WHERE event_id IN (SELECT value FROM json_each(:ids)) AND node_id>='project:' AND node_id<'project;' AND probable=0", {'ids': part})}
        off = {(r[0], r[1]) for r in db.execute('SELECT node_id,event_id FROM doc_off WHERE event_id IN (SELECT value FROM json_each(?))', (part,))}
        for r in db.execute('SELECT id,version,account_id,title,body,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) ORDER BY id DESC', (part,)).fetchall():
            if r['version'] != todo[r['id']]:
                continue  # changed just now: doc_about reads it first
            found = None
            if r['id'] in vectors and r['id'] not in have:
                title, text, folder = doc_about.words_in(r)
                said = about_rules.judge(names, title, text, folder)
                if all(why == 'text' and names.records[i].kind != 'project' for i, why in said.items()):
                    found = projects.of(vectors[r['id']], capitals(title, text))
            if found and found[0] not in side:
                side[found[0]] = doc_links.project_side(db, int(found[0].split(':', 1)[1]), account_sides)
            fits = found and (found[0], r['id']) not in off and side[found[0]] and side[found[0]] == account_sides.get(r['account_id'])
            out.append((r['id'], r['version'], *(found if fits else (None, []))))
    return out


def look_here(store, *given):
    with store.connect() as db:
        return look(db, *given)


def quiet(config, now=None):
    """The hours of the night's own work, on the owner's clock."""
    at = (now or timeutil.clock()).astimezone(graph.owner_tz(config or {})).strftime('%H:%M')
    return QUIET[0] <= at < QUIET[1]


def step(store, config, limit=STEP, look=look_here):
    """One background step. Returns how many documents were looked at."""
    settings = embeddings.settings(config) if on(config) else None
    if not settings or quiet(config):
        return 0
    with store.connect() as db:
        if (not graph._table(db, 'event_vectors') or apart.running(db, config)
                or not db.execute(WAITING, {'model': settings.get('model', ''), 'dims': int(settings.get('dims', 256)), 'mark': mark_of(settings), 'limit': 1}).fetchone()
                and not db.execute(LEFT, {'limit': 1}).fetchone()):
            return 0
    found = look(store, config, limit) or []
    for n in range(0, len(found), PART):
        with store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            for event_id, version, node, messages in found[n:n + PART]:
                if not db.execute('SELECT 1 FROM events WHERE id=? AND version=? AND deleted=0', (event_id, version)).fetchone():
                    continue
                db.execute('DELETE FROM doc_meaning WHERE event_id=?', (event_id,))
                if node and not db.execute('SELECT 1 FROM doc_off WHERE node_id=? AND event_id=?', (node, event_id)).fetchone():  # taken off meanwhile
                    db.execute('INSERT INTO doc_meaning(node_id,event_id,messages) SELECT ?,?,? WHERE EXISTS(SELECT 1 FROM projects WHERE id=?)',
                               (node, event_id, json.dumps(messages), int(node.split(':', 1)[1])))
                db.execute('INSERT OR REPLACE INTO doc_meaning_state(event_id,version,mark) VALUES(?,?,?)', (event_id, version, mark_of(settings)))
    return len(found)


def take_off(db, node, event_id, now, back=False):
    """The owner takes a document off a project for good; back: they pressed Undo."""
    pid = graph.project_row(db, node)['id']
    given = ('project:' + str(pid), int(event_id))
    if back:
        db.execute('DELETE FROM doc_off WHERE node_id=? AND event_id=?', given)
        return
    if not db.execute('SELECT 1 FROM doc_meaning WHERE node_id=? AND event_id=?', given).fetchone():
        raise ValueError('that document is not on this project by meaning')
    db.execute('INSERT OR REPLACE INTO doc_off(node_id,event_id,at) VALUES(?,?,?)', (*given, now))


def removed(db, node, events, now):
    """The owner takes these messages off a project (machine/projects/split.py): its documents among them don't come back by
    meaning. Returns their ids, for the Undo."""
    ids = [r[0] for r in db.execute('SELECT id FROM events WHERE id IN (SELECT value FROM json_each(?)) AND kind IN (SELECT value FROM json_each(?)) '
                                    'AND id NOT IN (SELECT event_id FROM doc_off WHERE node_id=?)', (json.dumps(list(events)), json.dumps(list(KINDS)), node))]
    db.executemany('INSERT INTO doc_off(node_id,event_id,at) VALUES(?,?,?)', [(node, i, now) for i in ids])
    return ids


def of(db, row, config):
    """{event id: how many of the messages it is close to are still there} of a project's documents by meaning (graph.resolve's row)."""
    if row['kind'] != 'project' or not on(config):
        return {}
    found = db.execute("""SELECT d.event_id,(SELECT count(*) FROM json_each(d.messages) m CROSS JOIN graph_events g ON g.node_id=d.node_id AND g.event_id=m.value
 JOIN events e ON e.id=g.event_id AND e.deleted=0) near FROM doc_meaning d WHERE d.node_id=? AND NOT EXISTS
 (SELECT 1 FROM doc_off o WHERE o.node_id=d.node_id AND o.event_id=d.event_id)""", (row['id'],))
    return {r[0]: r[1] for r in found if r[1]}


def why(db, row, docs, near):
    """Each of these rows of a page (doc_about.rows) with why it is there: {'near': messages, 'names': [the project's people in it]}."""
    ids = json.dumps([d['id'] for d in docs])
    named = {r[0]: r[1] for r in db.execute("SELECT id,name FROM graph_nodes WHERE kind='person' AND id IN (SELECT a FROM graph_links WHERE b=? AND kind='project' "
                                            'UNION SELECT node_id FROM project_people WHERE project_id=?)', (row['id'], int(row['id'].split(':', 1)[1])))}
    people = team(db, row['id'], named)
    words = collections.defaultdict(set, {r['id']: capitals(r['title'], r['body']) for r in db.execute(
        'SELECT id,title,body FROM events WHERE id IN (SELECT value FROM json_each(?))', (ids,))})
    for d in docs:
        d['why'] = {'near': near[d['id']], 'names': [named[i] for first, i in people.items() if first in words[d['id']]][:3]}
