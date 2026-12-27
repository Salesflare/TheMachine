"""Kept documents on the project they belong to by meaning, where their own words name none (machine/graph/doc_about.py). Behind
`docs_by_meaning`, off; it needs search by meaning (machine/search/embeddings.py), whose vectors it compares. No model is
asked. evals/doc-about/README.md has how often it is right.

- Only a document that is on no project yet, and whose title and folder say nothing: what the owner, a link or a name says always
  goes first. A note about the one person it names is that person's, and so is one whose title or first words name them.
- Near: the average of the project's messages nearest to it, as if every project had FAIR messages: among hundreds, three are
  always near. Only projects that were busy around the document's day count (MARGIN).
- On the project (decide) when that is at NEAR or closer, AHEAD of every other project, and names somebody of it and nobody else the
  owner knows (SURE with others); or when it names two or more of its people and nobody else, is at TEAM_NEAR and CLEAR of the other projects with two of them; or when
  the documents beside it (beside: its folder, a link between them, a title like it but for its number) are on that one project for sure,
  it is at BESIDE_NEAR and no other is nearer.
- Kept: doc_meaning, the document, the project and the ids of the messages it is close to; doc_meaning_state, which version
  was looked at; doc_off, what the owner took off a project, for good, whatever the document becomes. Ids only: whom it names is
  read from it when its page is shown. All follow their document (triggers), and a project that goes takes its own along (project_gone).
- A project that is new, grew by a quarter, has other people or goes on into other weeks (grown): the documents of its days that are
  near enough by their vectors alone are looked at again (again), WALK of them a round, once nothing else waits. Never all of them.
- What became of each is kept as a code (WHYS), and how near its nearest project was: counts reads them (`assistant raw doc_meaning_counts`), and
  every round logs its own. Codes and numbers only.
- Looked at in the background, after doc_about: new and changed documents, shared ones before the owner's own notes, newest first, STEP a round, in a process of its
  own (machine/steps_apart.py), and one whose messages all left the project again. Never in QUIET, while the night's work runs.
- Shown (doc_links.for_record) with why, on the owner's page of the project only, on the document's side (Work or Personal)."""
import collections
import datetime as dt
import json
import logging
import re
import statistics

from machine import apart, feature_flags, folding, kinds
from machine.graph import about_rules, core as graph
from machine.search import embeddings
import timeutil

LOG = logging.getLogger('personal-assistant')
FLAG = 'docs_by_meaning'
KINDS = kinds.of(flag='notes')
RULES = '2'       # raised when what follows changes: every document is looked at again
NEAREST = 3
FAIR = 15         # messages a project is compared as having at most
NEAR = 0.42       # cosine
AHEAD = 0.04
SURE = 0.48       # so near that a note that names one person, or somebody else too, is still the project's
TEAM_NEAR = 0.37
CLEAR = 0.04
BESIDE_NEAR = 0.37
MARGIN = 21       # days around a project's first and last message
MOST = 200        # of a project's messages compared, spread over its whole life
READ = 20_000     # of its messages looked at to choose them, the newest
BESIDE = 5_000    # documents that are on a project for sure, the newest
PEOPLE = 12       # of a project's people it is known by, the closest to it
STEP = 200
WALK = 2_000      # documents whose vectors one round compares with a project that grew
GROWN = 1.25      # times its messages
WEEK = 7
PART = 25
QUIET = ('01:30', '03:30')
# doc_meaning_state.why, the first that is true of a document, in the order they are looked at
WHYS = {
    'near': 'on a project by its own words and people', 'beside': 'on a project by the documents beside it',
    'on': 'already on a project', 'about': 'its title, folder or text says for sure what it is about', 'person': 'one person\'s note',
    'nobody': 'names nobody of any project, and nothing beside it is on one', 'days': 'no project was busy then', 'far': 'no project is near enough',
    'stranger': 'names nobody of the nearest project', 'others': 'names somebody from outside the nearest project too', 'second': 'another project is about as near',
    'side': 'the project is on the other side (Work or Personal)', 'sides': 'the project is on both sides, or on none', 'off': 'the owner took it off',
}
SCHEMA = (
    'CREATE TABLE IF NOT EXISTS doc_meaning(node_id TEXT NOT NULL,event_id INTEGER NOT NULL,messages TEXT NOT NULL,beside INTEGER,PRIMARY KEY(node_id,event_id))',
    'CREATE INDEX IF NOT EXISTS doc_meaning_event ON doc_meaning(event_id)',
    'CREATE TABLE IF NOT EXISTS doc_meaning_state(event_id INTEGER PRIMARY KEY,version INTEGER NOT NULL,mark TEXT NOT NULL)',
    'CREATE TABLE IF NOT EXISTS doc_off(node_id TEXT NOT NULL,event_id INTEGER NOT NULL,at TEXT NOT NULL,PRIMARY KEY(node_id,event_id))',
    'CREATE INDEX IF NOT EXISTS doc_off_event ON doc_off(event_id)',
    'CREATE TRIGGER IF NOT EXISTS doc_meaning_event_deleted AFTER UPDATE OF deleted ON events WHEN new.deleted=1 BEGIN '
    'DELETE FROM doc_meaning WHERE event_id=new.id; DELETE FROM doc_meaning_state WHERE event_id=new.id; END',
    'CREATE TRIGGER IF NOT EXISTS doc_meaning_event_gone AFTER DELETE ON events BEGIN '
    'DELETE FROM doc_meaning WHERE event_id=old.id; DELETE FROM doc_meaning_state WHERE event_id=old.id; DELETE FROM doc_off WHERE event_id=old.id; END',
)
# the document beside it that put it there (added later, so after the column), and the projects as they were when documents were last
# compared: since, the first day of those to look at again ('' all of its days); upto, how far that came, NULL when done
BESIDE_SCHEMA = (
    'CREATE TABLE IF NOT EXISTS doc_meaning_projects(node_id TEXT PRIMARY KEY,messages INTEGER NOT NULL,people INTEGER NOT NULL,last TEXT NOT NULL,since TEXT NOT NULL,upto INTEGER)',
    'CREATE INDEX IF NOT EXISTS doc_meaning_beside ON doc_meaning(beside)',
    'CREATE TRIGGER IF NOT EXISTS doc_meaning_beside_gone AFTER DELETE ON events BEGIN '
    'DELETE FROM doc_meaning_state WHERE event_id IN (SELECT event_id FROM doc_meaning WHERE beside=old.id); DELETE FROM doc_meaning WHERE beside=old.id; END',
)
# Read by doc_about, not looked at since, or before what became of it was kept: shared documents first, then the owner's own notes
WAITING = """SELECT s.event_id,s.version FROM doc_about_state s LEFT JOIN doc_meaning_state m ON m.event_id=s.event_id
 CROSS JOIN event_vectors v ON v.event_id=s.event_id AND v.version=s.version AND v.model=:model AND v.dims=:dims CROSS JOIN events e ON e.id=s.event_id
 WHERE s.read_at>'' AND (m.event_id IS NULL OR m.version<>s.version OR m.mark<>:mark OR m.why IS NULL) ORDER BY e.kind='obsidian.note',s.event_id DESC LIMIT :limit"""
# The documents that are on a project for sure: by their own words, or the owner's, a link's or a review's
PLACED = """SELECT a.event_id,a.node_id FROM doc_about a WHERE a.node_id>='project:' AND a.node_id<'project;' UNION
 SELECT s.event_id,'project:'||p.project_id FROM doc_about_state s CROSS JOIN event_projects p ON p.event_id=s.event_id ORDER BY 1 DESC LIMIT :most"""
# None of the messages it was close to is on the project any more, or the document beside it isn't
LEFT = """SELECT d.event_id,s.version FROM doc_meaning d JOIN doc_about_state s ON s.event_id=d.event_id AND s.read_at>'' WHERE NOT EXISTS
 (SELECT 1 FROM json_each(d.messages) m CROSS JOIN graph_events g ON g.node_id=d.node_id AND g.event_id=m.value)
 OR d.beside IS NOT NULL AND NOT EXISTS(SELECT 1 FROM doc_about a WHERE a.event_id=d.beside AND a.node_id=d.node_id)
 AND NOT EXISTS(SELECT 1 FROM event_projects p WHERE p.event_id=d.beside AND 'project:'||p.project_id=d.node_id) LIMIT :limit"""
# A project's messages, newest first: no document of its own, and no meeting, whose bare title reads like every other
MESSAGES = """SELECT g.event_id,g.at FROM graph_events g CROSS JOIN events e ON e.id=g.event_id WHERE g.node_id=:node AND g.probable=0 AND e.deleted=0
 AND e.kind NOT IN (SELECT value FROM json_each(:not)) ORDER BY g.at DESC,g.event_id DESC LIMIT :most"""
TEAM = """SELECT id FROM (SELECT node_id AS id,9e9 AS near FROM project_people WHERE project_id=:project
 UNION ALL SELECT a,strength FROM graph_links WHERE b=:node AND kind='project') GROUP BY id ORDER BY max(near) DESC,id LIMIT :most"""


def ensure(db):
    for sql in SCHEMA:
        db.execute(sql)
    if 'beside' not in {r[1] for r in db.execute('PRAGMA table_info(doc_meaning)')}:
        db.execute('ALTER TABLE doc_meaning ADD COLUMN beside INTEGER')
    if 'why' not in {r[1] for r in db.execute('PRAGMA table_info(doc_meaning_state)')}:
        db.execute('ALTER TABLE doc_meaning_state ADD COLUMN why TEXT')
        db.execute('ALTER TABLE doc_meaning_state ADD COLUMN near REAL')
    for sql in BESIDE_SCHEMA:
        db.execute(sql)


def project_gone(db, node):
    """A project deleted for good (graph.delete_project): its documents may be looked at again, and its id says nothing any more."""
    if graph._table(db, 'doc_meaning'):
        for sql in ('DELETE FROM doc_meaning_state WHERE event_id IN (SELECT event_id FROM doc_meaning WHERE node_id=?)',
                    'DELETE FROM doc_meaning WHERE node_id=?', 'DELETE FROM doc_off WHERE node_id=?', 'DELETE FROM doc_meaning_projects WHERE node_id=?'):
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


def closest(cosines):
    """How near a project is by the cosines of its messages: the average of the nearest, as they would be among FAIR of them."""
    found, step = sorted(cosines, reverse=True), max(1, len(cosines) / FAIR)
    return sum(found[min(len(found) - 1, round(step * (n + 1)) - 1)] for n in range(NEAREST)) / NEAREST


def one_persons(names, said, given, title, text):
    """Whose note it is, when it is somebody's: 'title' or 'opening', nothing more to look at; 'only', the one person it names; or ''."""
    if any(w.capital and w.text in names.given for w in about_rules.words_of(title)):
        return 'title'
    words = about_rules.words_of(str(text or '')[:about_rules.TEXT_CHARS])
    who = next((i for ids, at, _ in about_rules.hits(names, words) if at <= about_rules.START and len(ids) == 1 for i in ids if names.records[i].kind == 'person'), None)
    if who:
        first = about_rules.key_of(names.records[who])[0]
        count = collections.Counter(w.text for w in words if w.capital and w.text in names.given)
        if count[first] >= 2 and count[first] > sum(count.values()) - count[first]:
            return 'opening'
    own = {about_rules.key_of(names.records[i])[0] for i in said if names.records[i].kind == 'person'}
    return 'only' if len(given) == 1 and given <= own else ''


def decide(near, teams, given, whose, beside):
    """(the project a document is on by meaning, whether it is by the documents beside it), or None. near: {project: how near}, those
    that were busy then; teams: {project: the first names of its people in the document}; given: everybody's it names; whose:
    one_persons; beside: the projects the documents beside it are on."""
    order = sorted(near, key=lambda p: (-near[p], p))
    if not order or whose in ('title', 'opening') or whose == 'only' and near[order[0]] < SURE:
        return None
    best = order[0]
    if near[best] >= (NEAR if given <= teams[best] else SURE) and teams[best] and all(near[best] - near[p] >= AHEAD for p in order[1:2]):
        return best, False
    if len(beside) == 1 and (p := next(iter(beside))) == best and near[p] >= BESIDE_NEAR:
        return p, True
    most = max(len(teams[p]) for p in order)
    team = next(p for p in order if len(teams[p]) == most)
    if (most >= 2 and given <= teams[team] and near[team] >= TEAM_NEAR
            and all(near[team] - near[p] >= CLEAR for p in order if p != team and len(teams[p]) >= 2)):
        return team, False
    return None


def why_not(near, teams, given, whose):
    """Why decide put a document on no project (WHYS): the first thing that kept it off."""
    if whose in ('title', 'opening'):
        return 'person'
    if not near:
        return 'days'
    best = min(near, key=lambda p: (-near[p], p))
    if whose == 'only' and near[best] < SURE:
        return 'person'
    if near[best] < TEAM_NEAR:
        return 'far'
    if not teams[best]:
        return 'stranger'
    if near[best] < NEAR:
        return 'far'
    return 'others' if near[best] < SURE and not given <= teams[best] else 'second'


def title_pattern(title):
    """A title without its numbers ("shop log #"), or None for one that has none, or nothing else."""
    text = folding.fold(title or '')
    first, *rest = re.split(r'\d+', text)
    if not rest:
        return None
    around = ''.join(set(re.findall(r'\W', text)))  # what stands next to a number goes with it
    found = '#'.join((first.rstrip(around), *(part.strip(around) for part in rest[:-1]), rest[-1].lstrip(around)))
    return found if found != text and re.search(r'[^\W\d]', found) else None


LINK = re.compile(r'\[\[([^\]|#\n]{1,200})')  # a note's link to another ([[Title]], [[Folder/Title|shown]])


def marks(row):
    """What a document has in common with those beside it: {(what, account, key)}. Its own name, to be linked by, is 'name'."""
    title, text, folder = words(row)
    account, own = row['account_id'], folding.fold(str(title or '').strip())
    out = {('name', account, own)} | {('link', account, folding.fold(m[1].strip().rsplit('/', 1)[-1])) for m in LINK.finditer(str(text or '')[:about_rules.TEXT_CHARS])}
    if folder:
        out.add(('folder', account, folder))
    if pattern := title_pattern(title):
        out.add(('title', account, pattern))
    return out


def words(row):
    from machine.graph import doc_about  # noqa: PLC0415 - it shows what this finds
    return doc_about.words_in(row)


class Beside:
    """The documents that are on a project for sure, by what they have in common with one that isn't."""

    def __init__(self, db):
        self.on, self.by = collections.defaultdict(set), collections.defaultdict(list)
        if graph._table(db, 'doc_about'):
            for r in db.execute(PLACED, {'most': BESIDE}):
                self.on[r[0]].add(r[1])
        ids = sorted(self.on, reverse=True)
        for n in range(0, len(ids), PART):
            for r in db.execute('SELECT id,account_id,title,body,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (json.dumps(ids[n:n + PART]),)):
                for mark in marks(r):
                    self.by[mark].append(r['id'])

    def of(self, row):
        """{project: a document beside this one that is on it}."""
        out = {}
        for what, account, key in sorted(marks(row)):
            other = {'name': 'link', 'link': 'name'}.get(what, what)  # a link counts from either side
            for i in self.by.get((other, account, key), ()):
                if i != row['id']:
                    for node in self.on[i]:
                        out.setdefault(node, i)
        return out


class Projects:
    """The open projects, each with its people's first names, its days and the vectors of its messages, read when asked for."""

    def __init__(self, db, settings, named):
        self.db, self.settings = db, settings
        self.nodes = ['project:' + str(r[0]) for r in db.execute('SELECT id FROM projects WHERE closed_at IS NULL AND merged_into IS NULL ORDER BY id')]
        self.team = {node: team(db, node, named) for node in self.nodes}
        self.kept = {}

    def of(self, node):
        """(its first day, its last day, {message: vector}): up to MOST of its messages, spread over its life."""
        if node not in self.kept:
            rows = self.db.execute(MESSAGES, {'node': node, 'not': json.dumps([*KINDS, 'calendar.event']), 'most': READ}).fetchall()
            step = max(1, len(rows) / MOST)
            ids = [rows[int(n * step)][0] for n in range(min(MOST, len(rows)))]
            days = [str(r[1] or '')[:10] for r in rows if r[1]]
            self.kept[node] = min(days, default=''), max(days, default=''), graph.load_vectors(self.db, ids, self.settings)
        return self.kept[node]

    def busy(self, node, day):
        first, last, _ = self.of(node)
        return bool(first) and shifted(first, -MARGIN) <= day <= shifted(last, MARGIN)

    def place(self, vector, day, given, whose, beside, capital):
        """((project, the messages it is near to, the document beside it or None) or None, what became of it (WHYS), how near its nearest
        project is or None when none was compared)."""
        teams = {node: self.team[node].keys() & capital for node in self.nodes}
        if whose in ('title', 'opening'):
            return None, 'person', None
        if not (any(teams.values()) or beside):
            return None, 'nobody', None  # most documents: no project needs comparing
        near = {}
        for node in self.nodes:
            if self.busy(node, day) and len(self.of(node)[2]) >= NEAREST:
                near[node] = closest([graph.cosine(vector, v) for v in self.of(node)[2].values()])
        found = decide(near, teams, given, whose, beside) if near else None
        most = round(max(near.values()), 3) if near else None
        if not found:
            return None, why_not(near, teams, given, whose), most
        node, by = found
        nearest = sorted(((graph.cosine(vector, v), i) for i, v in self.of(node)[2].items()), reverse=True)[:NEAREST]
        return (node, [i for _, i in nearest], beside[node] if by else None), 'beside' if by else 'near', most


def shifted(day, days):
    return (dt.date.fromisoformat(day) + dt.timedelta(days)).isoformat()


def look(db, config, limit):
    """What a step finds, only reading (it can be another process, machine/steps_apart.py), in plain values:
    [(document, version, project or None, message ids, the document beside it or None, what became of it, how near)]. It ends early when a Do it or a review starts."""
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
    beside = Beside(db)
    ids = list(todo)[:limit]
    for n in range(0, len(ids), PART):
        if n and apart.running(db, config):
            break
        part = json.dumps(ids[n:n + PART])
        vectors = graph.load_vectors(db, ids[n:n + PART], settings)
        have = {r[0] for r in db.execute("SELECT event_id FROM event_projects WHERE event_id IN (SELECT value FROM json_each(:ids)) UNION "
                                         "SELECT event_id FROM graph_events WHERE event_id IN (SELECT value FROM json_each(:ids)) AND node_id>='project:' AND node_id<'project;' AND probable=0", {'ids': part})}
        off = {(r[0], r[1]) for r in db.execute('SELECT node_id,event_id FROM doc_off WHERE event_id IN (SELECT value FROM json_each(?))', (part,))}
        for r in db.execute('SELECT id,version,account_id,occurred_at,title,body,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) ORDER BY id DESC', (part,)).fetchall():
            if r['version'] != todo[r['id']]:
                continue  # changed just now: doc_about reads it first
            found, became, most = None, 'on' if r['id'] in vectors else None, None  # None: looked at again once it has a vector
            if became and r['id'] not in have:
                became = 'about'
                title, text, folder = doc_about.words_in(r)
                said = about_rules.judge(names, title, text, folder)
                if all(why == 'text' and names.records[i].kind != 'project' for i, why in said.items()):
                    capital = capitals(title, text)
                    given = capital & names.given.keys()
                    found, became, most = projects.place(vectors[r['id']], str(r['occurred_at'])[:10], given, one_persons(names, said, given, title, text), beside.of(r), capital)
            if found and found[0] not in side:
                side[found[0]] = doc_links.project_side(db, int(found[0].split(':', 1)[1]), account_sides)
            if found and ((found[0], r['id']) in off or not side[found[0]] or side[found[0]] != account_sides.get(r['account_id'])):
                became = 'off' if (found[0], r['id']) in off else 'side' if side[found[0]] else 'sides'
                found = None
            out.append((r['id'], r['version'], *(found or (None, [], None)), became, most))
    return out


def grown(db):
    """The open projects that aren't as they were when documents were last compared with them: [(project, messages, people, last day, since)].
    The first time, all of them as they are, with nothing to compare: every document is still to be looked at."""
    known = {r[0]: r for r in db.execute('SELECT node_id,messages,people,last,since,upto FROM doc_meaning_projects')}
    out = []
    for (pid,) in db.execute('SELECT id FROM projects WHERE closed_at IS NULL AND merged_into IS NULL ORDER BY id').fetchall():
        node = f'project:{pid}'
        messages = db.execute('SELECT count(*) FROM graph_events WHERE node_id=?', (node,)).fetchone()[0]
        people = db.execute('SELECT count(*) FROM (SELECT node_id FROM project_people WHERE project_id=? UNION '
                            "SELECT a FROM graph_links WHERE b=? AND kind='project')", (pid, node)).fetchone()[0]
        was = known.get(node)
        if messages < NEAREST or was and (was['messages'], was['people']) == (messages, people):
            continue
        last = str(db.execute('SELECT max(at) FROM graph_events WHERE node_id=?', (node,)).fetchone()[0] or '')[:10]
        if not was or messages >= was['messages'] * GROWN or people != was['people']:
            out.append((node, messages, people, last, ''))
        elif was['last'] and last >= shifted(was['last'], WEEK):  # a pass that isn't done yet begins again from where it began
            since = shifted(was['last'], MARGIN)
            out.append((node, was['messages'], people, last, since if was['upto'] is None else min(was['since'], since)))  # it can still grow by a quarter
    return out


def again(db, config, limit=WALK):
    """(project, the documents to look at again, how far this came or None when done) of one project that grew, or None. Only vectors
    are compared: what is further than every way onto a project allows can't match."""
    settings = embeddings.settings(config)
    row = db.execute('SELECT node_id,since,upto FROM doc_meaning_projects WHERE upto IS NOT NULL ORDER BY node_id LIMIT 1').fetchone()
    if not row or not settings:
        return None
    node, project = row['node_id'], Projects(db, settings, {})
    first, last, messages = project.of(node)
    ids = [r[0] for r in db.execute('SELECT event_id FROM doc_meaning_state WHERE event_id<? ORDER BY event_id DESC LIMIT ?', (row['upto'], limit))]
    out = []
    if len(messages) >= NEAREST and first:
        days = max(row['since'], shifted(first, -MARGIN)), shifted(last, MARGIN + 1)
        found = [r[0] for r in db.execute('SELECT id FROM events WHERE id IN (SELECT value FROM json_each(?)) AND deleted=0 AND occurred_at>=? AND occurred_at<? ORDER BY id', (json.dumps(ids), *days))]
        for n in range(0, len(found), STEP):
            for i, vector in graph.load_vectors(db, found[n:n + STEP], settings).items():
                if closest([graph.cosine(vector, v) for v in messages.values()]) >= BESIDE_NEAR:
                    out.append(i)
    return node, out, ids[-1] if len(ids) == limit else None


def again_here(store, *given):
    with store.connect() as db:
        return again(db, *given)


def look_here(store, *given):
    with store.connect() as db:
        return look(db, *given)


def quiet(config, now=None):
    """The hours of the night's own work, on the owner's clock."""
    at = (now or timeutil.clock()).astimezone(graph.owner_tz(config or {})).strftime('%H:%M')
    return QUIET[0] <= at < QUIET[1]


def step(store, config, limit=STEP, look=look_here, again=again_here):
    """One background step. Returns how many documents were looked at, or are to be again."""
    settings = embeddings.settings(config) if on(config) else None
    if not settings or quiet(config):
        return 0
    with store.connect() as db:
        if not graph._table(db, 'event_vectors') or apart.running(db, config):
            return 0
        if not db.execute('SELECT 1 FROM doc_meaning_projects LIMIT 1').fetchone():  # as they are now, before a document is looked at
            db.executemany('INSERT INTO doc_meaning_projects(node_id,messages,people,last,since,upto) VALUES(?,?,?,?,?,NULL)', grown(db))
        waits = (db.execute(WAITING, {'model': settings.get('model', ''), 'dims': int(settings.get('dims', 256)), 'mark': mark_of(settings), 'limit': 1}).fetchone()
                 or db.execute(LEFT, {'limit': 1}).fetchone())
    if not waits:
        return compare_again(store, config, again)
    found = look(store, config, limit) or []
    for n in range(0, len(found), PART):
        with store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            for event_id, version, node, messages, beside, became, most in found[n:n + PART]:
                if not db.execute('SELECT 1 FROM events WHERE id=? AND version=? AND deleted=0', (event_id, version)).fetchone():
                    continue
                db.execute('DELETE FROM doc_meaning WHERE event_id=?', (event_id,))
                if node and db.execute('SELECT 1 FROM doc_off WHERE node_id=? AND event_id=?', (node, event_id)).fetchone():  # taken off meanwhile
                    became = 'off'
                elif node:
                    db.execute('INSERT INTO doc_meaning(node_id,event_id,messages,beside) SELECT ?,?,?,? WHERE EXISTS(SELECT 1 FROM projects WHERE id=?)',
                               (node, event_id, json.dumps(messages), beside, int(node.split(':', 1)[1])))
                db.execute('INSERT OR REPLACE INTO doc_meaning_state(event_id,version,mark,why,near) VALUES(?,?,?,?,?)', (event_id, version, mark_of(settings), became, most))
    if found:
        LOG.info('documents by meaning looked=%d %s nearest=%s', len(found), ' '.join(f'{w}={n}' for w, n in tally(f[5] for f in found)), middle(f[6] for f in found))
    return len(found)


def tally(whys):
    """[(what became of them, how many)], in the order of WHYS."""
    count = collections.Counter(whys)
    return [(w, count[w]) for w in WHYS if count[w]]


def middle(near):
    found = [n for n in near if n is not None]
    return round(statistics.median(found), 2) if found else None


# Which accounts the messages of every open project came from; note: only documents came from there
SIDES = """SELECT p.id,p.board_id IS NOT NULL board,e.account_id,min(e.kind IN (SELECT value FROM json_each(:notes))) note FROM projects p LEFT JOIN
 (SELECT project_id,event_id FROM event_projects WHERE source NOT IN ('doc_link','doc_title') UNION
 SELECT CAST(substr(node_id,9) AS INTEGER),event_id FROM graph_events WHERE node_id>='project:' AND node_id<'project;' AND probable=0) s ON s.project_id=p.id
 LEFT JOIN events e ON e.id=s.event_id AND e.deleted=0 AND e.kind<>'docs.page' WHERE p.closed_at IS NULL AND p.merged_into IS NULL GROUP BY p.id,e.account_id"""


def counts(db, config):
    """What became of the documents looked at so far, to judge by (`assistant raw doc_meaning_counts`): codes and numbers only."""
    from machine.graph import doc_links  # noqa: PLC0415 - it shows what this finds
    if not graph._table(db, 'doc_meaning_state') or not graph._table(db, 'projects'):
        return {'on': on(config), 'looked': 0}
    settings, account_sides = embeddings.settings(config) or {}, doc_links.sides(config)
    groups = collections.defaultdict(list)
    for kind, account, became, near in db.execute('SELECT e.kind,e.account_id,m.why,m.near FROM doc_meaning_state m CROSS JOIN events e ON e.id=m.event_id'):
        groups[kind, account_sides.get(account) or 'none'].append((became, near))
    waiting = collections.Counter()
    if settings and graph._table(db, 'event_vectors'):
        asked = {'model': settings.get('model', ''), 'dims': int(settings.get('dims', 256)), 'mark': mark_of(settings), 'limit': -1}
        ids = json.dumps([r[0] for r in db.execute(WAITING, asked)])
        waiting.update(r[0] for r in db.execute('SELECT kind FROM events WHERE id IN (SELECT value FROM json_each(?))', (ids,)))
    accounts, boards = collections.defaultdict(list), set()
    for pid, board, account, note in db.execute(SIDES, {'notes': json.dumps(KINDS)}):
        accounts[pid].append((account_sides.get(account), note))
        if board:
            boards.add(pid)
    projects = collections.Counter()
    for pid, found in accounts.items():
        every, messages = ({s for s, n in found if s and not (n and less)} for less in (False, True))
        projects['work' if pid in boards else every.pop() if len(every) == 1 else 'none' if not every else 'both, by a document alone' if len(messages) == 1 else 'both'] += 1
    return {'on': on(config), 'looked': sum(map(len, groups.values())), 'waiting': dict(waiting), 'projects': dict(projects), 'meaning': WHYS,
            'documents': [{'kind': kind, 'side': side, 'looked': len(rows), 'nearest': middle(n for _, n in rows), 'became': dict(tally(w for w, _ in rows))}
                          for (kind, side), rows in sorted(groups.items())]}


def compare_again(store, config, again):
    """The documents that may be on a project that grew, back in line (look). Returns how many."""
    with store.connect() as db:
        db.executemany('INSERT OR REPLACE INTO doc_meaning_projects(node_id,messages,people,last,since,upto) VALUES(?,?,?,?,?,9223372036854775807)', grown(db))
        if not db.execute('SELECT 1 FROM doc_meaning_projects WHERE upto IS NOT NULL LIMIT 1').fetchone():
            return 0
    found = again(store, config)
    if not found:
        return 0
    node, ids, upto = found
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        db.execute('UPDATE doc_meaning_projects SET upto=? WHERE node_id=?', (upto, node))
        db.execute('DELETE FROM doc_meaning_state WHERE event_id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))
    return len(ids)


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
    """{event id: (how many of the messages it is close to are still there, the document beside it or None)} of a project's documents
    by meaning (graph.resolve's row)."""
    if row['kind'] != 'project' or not on(config):
        return {}
    found = db.execute("""SELECT d.event_id,(SELECT count(*) FROM json_each(d.messages) m CROSS JOIN graph_events g ON g.node_id=d.node_id AND g.event_id=m.value
 JOIN events e ON e.id=g.event_id AND e.deleted=0) near,d.beside FROM doc_meaning d WHERE d.node_id=? AND NOT EXISTS
 (SELECT 1 FROM doc_off o WHERE o.node_id=d.node_id AND o.event_id=d.event_id) AND (d.beside IS NULL OR EXISTS(SELECT 1 FROM events b WHERE b.id=d.beside AND b.deleted=0))""", (row['id'],))
    return {r[0]: (r[1], r[2]) for r in found if r[1]}


def why(db, row, docs, near):
    """Each of these rows of a page (doc_about.rows) with why it is there: {'near': messages, 'names': [the project's people in it],
    'beside': the title of the document it goes with, 'by': 'folder', 'link' or 'title'}."""
    ids = json.dumps([d['id'] for d in docs] + [near[d['id']][1] for d in docs])
    named = {r[0]: r[1] for r in db.execute("SELECT id,name FROM graph_nodes WHERE kind='person' AND id IN (SELECT a FROM graph_links WHERE b=? AND kind='project' "
                                            'UNION SELECT node_id FROM project_people WHERE project_id=?)', (row['id'], int(row['id'].split(':', 1)[1])))}
    people = team(db, row['id'], named)
    found = {r['id']: r for r in db.execute('SELECT id,account_id,title,body,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (ids,))}
    for d in docs:
        count, beside = near[d['id']]
        said = capitals(found[d['id']]['title'], found[d['id']]['body']) if d['id'] in found else ()
        d['why'] = {'near': count, 'names': [named[i] for first, i in people.items() if first in said][:3]}
        if beside in found and d['id'] in found and (by := common(found[d['id']], found[beside])):
            d['why'].update(beside=str(words(found[beside])[0] or ''), by=by)


def common(one, other):
    """What two documents have in common: 'folder', 'link' or 'title', or ''."""
    theirs = marks(other)
    return next((what if what != 'name' else 'link' for what, account, key in sorted(marks(one))
                 if ({'name': 'link', 'link': 'name'}.get(what, what), account, key) in theirs), '')
