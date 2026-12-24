"""A Graph build of only the people a change concerns (docs/graph-incremental.md, Only whom a change touches).

The passes are the full build's own (machine/graph/core.py _build_in). They get the people to be made again (Part.fresh:
every address and number of theirs) and, of everyone else, the row the last build kept (graph_person): whom they were joined
from, their exact strength, and what "Same person?", organizations and lookalikes ask of a person. graph_find says by keyed
marks who has a full name, a first name, a domain or an organization, so nobody else's row is opened.

Whose turn it is: whoever is or was on a message that changed (graph_who_due), whoever something else was said of
(graph_about, by triggers), and whom those can touch (Part.reach). When a pass comes upon somebody else it would change, it
raises Wider and the try is made again with them. Over everyone, as before, on the first build of a day (strengths fade),
when something changed that says nothing of whom (a setting, the owner's addresses), when it is about more than a tenth of
all people, and whenever this module can't tell."""
import collections
import datetime as dt
import hashlib
import json
import time

import enrichment
from machine import own_addresses  # noqa: F401 - loaded before core, as setup does
from machine.graph import chat_proof, core as graph, lists, setup
from machine.graph.core import FREEMAIL, Union, linkedin_key, name_match, name_words, plain_name
from machine.graph.same_person import PROJECT_EVIDENCE, SAME_BUCKET, SAME_MOST, project_weight, project_weights
from machine.graph.units import fade_day
from machine.people import lookalike
from machine.people.crm import aliases
from machine.store import entities

VERSION = 1       # another content of the rows: everyone is made again
SHARE = 10        # one in so many people at most, or everyone is made again
FEW = 50          # ... but so many always may
WIDER = 6         # tries before everyone is made again
TABLES = (
    'CREATE TABLE IF NOT EXISTS graph_person(n INTEGER PRIMARY KEY,digest INTEGER NOT NULL,what)',  # n: graph_who's number of the person, or of an organization
    'CREATE TABLE IF NOT EXISTS graph_find(mark INTEGER NOT NULL,n INTEGER NOT NULL,PRIMARY KEY(mark,n)) WITHOUT ROWID',
    'CREATE INDEX IF NOT EXISTS graph_find_n ON graph_find(n)',
    'CREATE TABLE IF NOT EXISTS graph_who_due(at INTEGER PRIMARY KEY AUTOINCREMENT,n INTEGER NOT NULL)',
    'CREATE TABLE IF NOT EXISTS graph_about(at INTEGER PRIMARY KEY AUTOINCREMENT,id TEXT NOT NULL)',
)
# Changed since the last build, and followed: the messages' lists and the triggers below say whose turn it is, or every build
# works it out again (projects, decisions). Any other table a build reads (setup.GRAPH_INPUTS): everyone.
FOLLOWED = frozenset({'events_shared', 'graph_edits', 'graph_nodes', 'graph_links', 'graph_same', 'graph_unnamed', 'graph_probable', 'mail_hidden', 'graph_history',
                      'mail_shown', 'suggestions', 'decisions', 'decision_annotations', 'promises', 'event_projects', 'event_vectors', 'projects',
                      'contact_marks', 'share_private', 'project_org_backfill'})


class Wider(Exception):
    """The try would change people outside it: again, with these numbers' people (None: everyone)."""

    def __init__(self, people=None):
        super().__init__()
        self.people = people


class Joined(Union):
    """The identifiers of a part joined into people; everyone else as the last build joined them."""

    def __init__(self, part, apart=(), refuse=None):
        super().__init__(apart, refuse)
        self.part = part

    def find(self, x):
        if x not in self.parent and x not in self.part.fresh and (row := self.part.row_of(x)):
            node, ids = row['node'], row['ids']
            self.parent.update(dict.fromkeys(ids, node))
            self.members[node] = set(ids)
        return super().find(x)

    def join(self, a, b, why=None):
        inside = (a in self.part.fresh) + (b in self.part.fresh)
        if not inside:
            return False  # both as they were: whatever joins them did so then
        if inside == 1:
            raise Wider({b if a in self.part.fresh else a})
        return super().join(a, b, why)


class Answers(dict):
    """A dict whose missing answers are looked up once, for .get and `in` too."""

    def __init__(self, look):
        super().__init__()
        self.look, self.asked = look, set()

    def _ask(self, key):
        if key not in self.asked and not dict.__contains__(self, key):
            self.asked.add(key)
            found = self.look(key)
            if found is not None:
                self[key] = found

    def get(self, key, default=None):
        self._ask(key)
        return dict.get(self, key, default)

    def __contains__(self, key):
        self._ask(key)
        return dict.__contains__(self, key)

    def __missing__(self, key):
        self._ask(key)
        return dict.__getitem__(self, key) if dict.__contains__(self, key) else None


class Firsts:
    """The first names people go by, as a set: whether somebody outside the part has one, or somebody in it."""

    def __init__(self, stored, kind, part):
        self.stored, self.kind, self.part, self.mine, self.known = stored, kind, part, set(), {}

    def __contains__(self, first):
        if first in self.mine:
            return True
        if first not in self.known:
            self.known[first] = bool(self.stored.find(self.kind, first) - self.part.old)
        return self.known[first]

    def __rand__(self, others):
        return {x for x in others if x in self}


class Kept(set):
    """The people and organizations in the Graph: those made now, and of the others who was in it."""

    def __init__(self, part, made):
        super().__init__(made)
        self.part = part

    def __contains__(self, node):
        if set.__contains__(self, node):
            return True
        return isinstance(node, str) and not self.part.made(node) and bool((row := self.part.row_of(node)) and row.get('kept') and row['node'] == node)


class Stored:
    """The rows and marks of the last build."""

    def __init__(self, db, who):
        self.db, self.who, self.rows = db, who, {}
        self.plain = db.cursor()
        self.plain.row_factory = None  # numbers and what is opened here: no row of its own for each

    def find(self, kind, value):
        return {r[0] for r in self.plain.execute('SELECT n FROM graph_find WHERE mark=?', (self.who.mark(f'{kind}:{value}'),))}

    def read(self, numbers):
        for chunk in lists.chunks([n for n in numbers if n not in self.rows]):
            self.rows.update(dict.fromkeys(chunk))
            for n, what in self.plain.execute('SELECT n,what FROM graph_person WHERE n IN (SELECT value FROM json_each(?))', (json.dumps(chunk),)).fetchall():
                text = self.who.sealer.open(what) if self.who.sealer else what
                self.rows[n] = json.loads(text) if text else None
        return {n: self.rows[n] for n in numbers if self.rows[n]}

    def changed(self, made):
        """Of {id: (row, marks)}, those that are not there like that: {id: (digest, the row as it is kept, its keyed marks)}. In the
        snapshot, so the write lock need not wait for it."""
        had, out = dict(self.db.execute('SELECT n,digest FROM graph_person').fetchall()) if len(made) > 1000 else None, {}
        for i, (row, marks) in made.items():
            n, text = self.who.number(i, make=False), json.dumps(row, sort_keys=True)
            digest = self.who.mark('row:' + text + '\n'.join(sorted(marks)))
            have = had.get(n) if had is not None else (self.db.execute('SELECT digest FROM graph_person WHERE n=?', (n,)).fetchone() or (None,))[0]
            if have != digest:
                out[i] = (digest, self.who.sealer.seal(text) if self.who.sealer else text, {self.who.mark(m) for m in marks})
        return out

    def write(self, made, gone):
        """made: changed's; gone: numbers whose rows go."""
        rows, off, on = [], [], []
        for i, (digest, text, now) in made.items():
            n = self.who.number(i)
            rows.append((n, digest, text))
            before = {r[0] for r in self.db.execute('SELECT mark FROM graph_find WHERE n=?', (n,))}
            off += [(m, n) for m in before - now]
            on += [(m, n) for m in now - before]
        self.db.executemany('INSERT OR REPLACE INTO graph_person(n,digest,what) VALUES(?,?,?)', rows)
        self.db.executemany('DELETE FROM graph_find WHERE mark=? AND n=?', off)
        self.db.executemany('INSERT INTO graph_find(mark,n) VALUES(?,?)', on)
        self.db.executemany('DELETE FROM graph_person WHERE n=?', [(n,) for n in gone])
        self.db.executemany('DELETE FROM graph_find WHERE n=?', [(n,) for n in gone])
        return len(rows)


TRIGGERS = {  # table: what notes whom a change there is about, written out (tests/test_graph_lists.py: no SQL is put together)
    'person_roles': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_roles_insert AFTER INSERT ON person_roles BEGIN "
        "INSERT INTO graph_about(id) VALUES(new.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_roles_delete AFTER DELETE ON person_roles BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_roles_update AFTER UPDATE ON person_roles BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.identifier); INSERT INTO graph_about(id) VALUES(new.identifier); END",
    ),
    'person_orgs': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_orgs_insert AFTER INSERT ON person_orgs BEGIN "
        "INSERT INTO graph_about(id) VALUES(new.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_orgs_delete AFTER DELETE ON person_orgs BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_orgs_update AFTER UPDATE ON person_orgs BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.identifier); INSERT INTO graph_about(id) VALUES(new.identifier); END",
    ),
    'person_edits': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_edits_insert AFTER INSERT ON person_edits BEGIN "
        "INSERT INTO graph_about(id) VALUES(new.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_edits_delete AFTER DELETE ON person_edits BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_edits_update AFTER UPDATE ON person_edits BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.identifier); INSERT INTO graph_about(id) VALUES(new.identifier); END",
    ),
    'person_profiles': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_profiles_insert AFTER INSERT ON person_profiles BEGIN "
        "INSERT INTO graph_about(id) VALUES(new.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_profiles_delete AFTER DELETE ON person_profiles BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_profiles_update AFTER UPDATE ON person_profiles BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.identifier); INSERT INTO graph_about(id) VALUES(new.identifier); END",
    ),
    'person_photos': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_photos_insert AFTER INSERT ON person_photos BEGIN "
        "INSERT INTO graph_about(id) VALUES(new.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_photos_delete AFTER DELETE ON person_photos BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_photos_update AFTER UPDATE ON person_photos BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.identifier); INSERT INTO graph_about(id) VALUES(new.identifier); END",
    ),
    'person_facts': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_facts_insert AFTER INSERT ON person_facts BEGIN "
        "INSERT INTO graph_about(id) VALUES(new.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_facts_delete AFTER DELETE ON person_facts BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_person_facts_update AFTER UPDATE ON person_facts BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.identifier); INSERT INTO graph_about(id) VALUES(new.identifier); END",
    ),
    'graph_names': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_names_insert AFTER INSERT ON graph_names BEGIN "
        "INSERT INTO graph_about(id) VALUES(new.node_id); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_names_delete AFTER DELETE ON graph_names BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.node_id); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_names_update AFTER UPDATE ON graph_names BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.node_id); INSERT INTO graph_about(id) VALUES(new.node_id); END",
    ),
    'identity_names': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_identity_names_insert AFTER INSERT ON identity_names BEGIN "
        "INSERT INTO graph_about(id) VALUES(new.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_identity_names_delete AFTER DELETE ON identity_names BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_identity_names_update AFTER UPDATE ON identity_names BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.identifier); INSERT INTO graph_about(id) VALUES(new.identifier); END",
    ),
    'manual_nodes': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_manual_nodes_insert AFTER INSERT ON manual_nodes BEGIN "
        "INSERT INTO graph_about(id) VALUES(new.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_manual_nodes_delete AFTER DELETE ON manual_nodes BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.identifier); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_manual_nodes_update AFTER UPDATE ON manual_nodes BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.identifier); INSERT INTO graph_about(id) VALUES(new.identifier); END",
    ),
    'record_owners': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_record_owners_insert AFTER INSERT ON record_owners BEGIN "
        "INSERT INTO graph_about(id) VALUES(new.node_id); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_record_owners_delete AFTER DELETE ON record_owners BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.node_id); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_record_owners_update AFTER UPDATE ON record_owners BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.node_id); INSERT INTO graph_about(id) VALUES(new.node_id); END",
    ),
    'crm_tags': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_crm_tags_insert AFTER INSERT ON crm_tags BEGIN "
        "INSERT INTO graph_about(id) VALUES(new.node_id); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_crm_tags_delete AFTER DELETE ON crm_tags BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.node_id); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_crm_tags_update AFTER UPDATE ON crm_tags BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.node_id); INSERT INTO graph_about(id) VALUES(new.node_id); END",
    ),
    'project_people': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_project_people_insert AFTER INSERT ON project_people BEGIN "
        "INSERT INTO graph_about(id) VALUES(new.node_id); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_project_people_delete AFTER DELETE ON project_people BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.node_id); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_project_people_update AFTER UPDATE ON project_people BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.node_id); INSERT INTO graph_about(id) VALUES(new.node_id); END",
    ),
    'graph_nodes': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_nodes_insert AFTER INSERT ON graph_nodes BEGIN "
        "INSERT INTO graph_about(id) VALUES(new.id); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_nodes_delete AFTER DELETE ON graph_nodes BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.id); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_nodes_update AFTER UPDATE ON graph_nodes BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.id); INSERT INTO graph_about(id) VALUES(new.id); END",
    ),
    'graph_links': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_links_insert AFTER INSERT ON graph_links BEGIN "
        "INSERT INTO graph_about(id) VALUES(new.a); INSERT INTO graph_about(id) VALUES(new.b); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_links_delete AFTER DELETE ON graph_links BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.a); INSERT INTO graph_about(id) VALUES(old.b); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_links_update AFTER UPDATE ON graph_links BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.a); INSERT INTO graph_about(id) VALUES(old.b); INSERT INTO graph_about(id) VALUES(new.a); INSERT INTO graph_about(id) VALUES(new.b); END",
    ),
    'graph_same': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_same_insert AFTER INSERT ON graph_same BEGIN "
        "INSERT INTO graph_about(id) VALUES(new.a); INSERT INTO graph_about(id) VALUES(new.b); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_same_delete AFTER DELETE ON graph_same BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.a); INSERT INTO graph_about(id) VALUES(old.b); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_same_update AFTER UPDATE ON graph_same BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.a); INSERT INTO graph_about(id) VALUES(old.b); INSERT INTO graph_about(id) VALUES(new.a); INSERT INTO graph_about(id) VALUES(new.b); END",
    ),
    'graph_relations': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_relations_insert AFTER INSERT ON graph_relations BEGIN "
        "INSERT INTO graph_about(id) VALUES(new.a); INSERT INTO graph_about(id) VALUES(new.b); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_relations_delete AFTER DELETE ON graph_relations BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.a); INSERT INTO graph_about(id) VALUES(old.b); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_relations_update AFTER UPDATE ON graph_relations BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.a); INSERT INTO graph_about(id) VALUES(old.b); INSERT INTO graph_about(id) VALUES(new.a); INSERT INTO graph_about(id) VALUES(new.b); END",
    ),
    'graph_merges': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_merges_insert AFTER INSERT ON graph_merges BEGIN "
        "INSERT INTO graph_about(id) VALUES(new.a); INSERT INTO graph_about(id) VALUES(new.b); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_merges_delete AFTER DELETE ON graph_merges BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.a); INSERT INTO graph_about(id) VALUES(old.b); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_graph_merges_update AFTER UPDATE ON graph_merges BEGIN "
        "INSERT INTO graph_about(id) VALUES(old.a); INSERT INTO graph_about(id) VALUES(old.b); INSERT INTO graph_about(id) VALUES(new.a); INSERT INTO graph_about(id) VALUES(new.b); END",
    ),
    'org_profiles': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_org_profiles_insert AFTER INSERT ON org_profiles BEGIN "
        "INSERT INTO graph_about(id) VALUES('org:'||new.domain); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_org_profiles_delete AFTER DELETE ON org_profiles BEGIN "
        "INSERT INTO graph_about(id) VALUES('org:'||old.domain); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_org_profiles_update AFTER UPDATE ON org_profiles BEGIN "
        "INSERT INTO graph_about(id) VALUES('org:'||old.domain); INSERT INTO graph_about(id) VALUES('org:'||new.domain); END",
    ),
    'org_edits': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_org_edits_insert AFTER INSERT ON org_edits BEGIN "
        "INSERT INTO graph_about(id) VALUES('org:'||new.domain); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_org_edits_delete AFTER DELETE ON org_edits BEGIN "
        "INSERT INTO graph_about(id) VALUES('org:'||old.domain); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_org_edits_update AFTER UPDATE ON org_edits BEGIN "
        "INSERT INTO graph_about(id) VALUES('org:'||old.domain); INSERT INTO graph_about(id) VALUES('org:'||new.domain); END",
    ),
    'share_threads': (
        "CREATE TRIGGER IF NOT EXISTS graph_about_share_threads_insert AFTER INSERT ON share_threads BEGIN "
        "INSERT INTO graph_about(id) VALUES('thread:'||new.thread); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_share_threads_delete AFTER DELETE ON share_threads BEGIN "
        "INSERT INTO graph_about(id) VALUES('thread:'||old.thread); END",
        "CREATE TRIGGER IF NOT EXISTS graph_about_share_threads_update AFTER UPDATE ON share_threads BEGIN "
        "INSERT INTO graph_about(id) VALUES('thread:'||old.thread); INSERT INTO graph_about(id) VALUES('thread:'||new.thread); END",
    ),
    'events': (  # a chat's words, a signature: the lists have nothing of them
        'CREATE TRIGGER IF NOT EXISTS graph_about_events_insert AFTER UPDATE OF body ON events BEGIN '
        'INSERT OR IGNORE INTO graph_touched VALUES(new.id); END',
    ),
    'event_projects': (
        'CREATE TRIGGER IF NOT EXISTS graph_about_event_projects_insert AFTER INSERT ON event_projects BEGIN '
        'INSERT OR IGNORE INTO graph_touched VALUES(new.event_id); END',
        'CREATE TRIGGER IF NOT EXISTS graph_about_event_projects_delete AFTER DELETE ON event_projects BEGIN '
        'INSERT OR IGNORE INTO graph_touched VALUES(old.event_id); END',
        'CREATE TRIGGER IF NOT EXISTS graph_about_event_projects_update AFTER UPDATE ON event_projects BEGIN '
        'INSERT OR IGNORE INTO graph_touched VALUES(old.event_id); INSERT OR IGNORE INTO graph_touched VALUES(new.event_id); END',
    ),
}


def _prefixes(address):
    """The first names an address without a name may begin with (chat_proof._Proof._firsts_of)."""
    local = chat_proof.local_words(address)
    return {local[0][:n] for n in range(2, len(local[0]) + 1)} if local else set()


def _bucket(words):
    """Where "Same person?" compares a name (same_person.likely_same)."""
    return () if not words else (words[0], words[0][:3]) if len(words[0]) > 3 else (words[0],)


def domain_of(identifier):
    """The registrable domain lookalikes are judged by, '' for free mail and anything without one."""
    found = lookalike.registrable(identifier.rsplit('@', 1)[1]) if identifier.startswith('email:') and '@' in identifier else ''
    return '' if found in FREEMAIL else found


SAME = 'same:'  # the row with every "Same person?" there is, also those past the most it asks
WRITING = 'writing'
PIECE = 500  # rows in one transaction
KEPT = 'people'  # its place in the lists' state
DAY = 86_400_000_000  # in lists.micros


def digest(*values):
    return hashlib.blake2b(json.dumps(values, sort_keys=True, default=lambda v: sorted(map(str, v)) if isinstance(v, (set, frozenset)) else str(v)).encode(), digest_size=16).hexdigest()


def state_now(g, config, kin):
    return {'v': VERSION, 'day': fade_day(g.current, g.tz).toordinal(), 'for': digest(config, kin, graph.SIDE_RULE)}


def concern(db, numbers):
    """These are, or were, on a message that changed."""
    db.executemany('INSERT INTO graph_who_due(n) VALUES(?)', [(n,) for n in numbers])


def empty(db):
    """Nothing of anyone left, a note that something of theirs changed included: with the lists (lists.empty), and once more after
    the last of someone deleted for good is gone."""
    if graph._table(db, 'graph_about'):  # the last one ensure makes
        for sql in ('DELETE FROM graph_person', 'DELETE FROM graph_find', 'DELETE FROM graph_who_due', 'DELETE FROM graph_about'):
            db.execute(sql)
        had = lists.state(db)
        if had and (KEPT in had or WRITING in had):  # without them the next build goes over everyone
            lists.set_state(db, {k: v for k, v in had.items() if k not in (KEPT, WRITING)})


def same_since(db, table):
    """Whether nothing changed in this table (one of setup.GRAPH_INPUTS) since the build whose rows are kept."""
    had = lists.state(db).get(KEPT)
    return bool(had) and had['mark'].get(table) is not None and had['mark'][table] == (setup.counters(db) or {}).get(table)


def of(g, config, kin, before, wider):
    """The part this build makes again, None for everyone. before: the change counters it is computed from (setup.counters);
    wider: who the tries before came upon."""
    had = lists.state(g.db).get(KEPT)
    if not had or entities.on(config) or wider is None or before is None or any(had.get(k) != v for k, v in state_now(g, config, kin).items()):
        return None
    if any(before.get(t) != had['mark'].get(t) for t in {*before, *had['mark']} - FOLLOWED - set(had['watched'])):
        return None
    if g.db.execute("SELECT 1 FROM sqlite_master WHERE name='leaddelta_people'").fetchone() and g.db.execute('SELECT 1 FROM leaddelta_people WHERE node IS NOT NULL LIMIT 1').fetchone():
        return None  # whom a LeadDelta connection joins goes by the Graph as it was published
    try:
        return Part(g, had, wider)
    except Wider:
        return None


class Part:
    def __init__(self, g, had, wider):
        self.g, self.db, self.who, self.had = g, g.db, g.who, had
        self.stored, self.owner = Stored(g.db, g.who), g.owner
        self.fresh, self.old, self.rows_of, self.best = set(), set(), {}, {}
        self.many, self.named, self.domains, self.written = {}, {}, set(), set()  # written: addresses in a chat of the part
        self.weights_now, self.words_of = {}, {}
        self.orgs = set()  # organization ids to be made again
        self._links()
        g.met_before_this = self.met_before
        self.firsts, self.chat_firsts = Firsts(self.stored, 'G', self), Firsts(self.stored, 'F', self)
        todo = {str(i) for i in wider} | self._turn() | self._projects_moved()
        limit = max(FEW, self.db.execute("SELECT count(*) FROM graph_nodes WHERE kind='person'").fetchone()[0] // SHARE)
        while todo:  # past the limit before whom they can touch is looked up: when something changed of everyone, that takes longest
            todo = self.reach(self.take(todo, limit)) - self.fresh
        self.within(limit)

    # Whose turn it is

    def _turn(self):
        db, ids = self.db, set()
        numbers = {r[0] for r in db.execute('SELECT DISTINCT n FROM graph_who_due')}
        about = {r[0] for r in db.execute('SELECT DISTINCT id FROM graph_about')}
        threads = [self.who.mark(i[7:]) for i in about if i.startswith('thread:')]
        for chunk in lists.chunks(threads):
            numbers |= {r[0] for r in db.execute('SELECT DISTINCT o.n FROM graph_message m JOIN graph_on o ON o.event_id=m.event_id '
                                                 'WHERE m.talk IN (SELECT value FROM json_each(?)) AND o.bits&1', (json.dumps(chunk),))}
        self.who.read(numbers)
        for text in [*about, *map(self.who.text, numbers)]:
            if not text or text.startswith(('thread:', 'project:', 'name:')):
                continue
            if text.startswith('logo:'):
                self.orgs.add('org:' + text[5:])
            elif text.startswith('org:'):
                self.orgs.add(text)
            elif ':' not in text:  # a company's domain, as the CRM or Stripe names it (graph_says)
                self.orgs.add('org:' + text)
            else:
                ids.add(text)
        return ids

    def _projects_moved(self):
        """A name on a work and a personal contact: whether they are one goes by the small projects both are on too
        (join_keys.Keys.agree). Those who are on others now."""
        return {i for row in self.stored.read(self.stored.find('A', '')).values() if self.g.keys.small_of(row['ids']) != row['small'] for i in row['ids']}

    def _links(self):
        """What ties two identifiers whatever they are called: a merge, the directory, a relation, a question their chat raised."""
        self.tied = collections.defaultdict(set)
        for sql in ("SELECT a,b FROM graph_merges WHERE a NOT LIKE 'project:%' AND same=1", 'SELECT a,b FROM graph_relations',
                    "SELECT identifier,'email:'||lower(email) FROM identity_names WHERE email IS NOT NULL AND email!=''",
                    "SELECT a,b FROM graph_same WHERE why IN ('This address is in your chat','A meeting made from their chat')"):  # chat_proof.ASKS
            for a, b in self.db.execute(sql):
                self.tied[a].add(b)
                self.tied[b].add(a)

    def row_of(self, identifier):
        """The last build's row of who has this identifier, or None."""
        if identifier not in self.rows_of:
            found = self.stored.find('i', identifier)
            for row in self.stored.read(found).values():
                self.rows_of.update(dict.fromkeys(row['ids'], row))
            self.rows_of.setdefault(identifier, None)
        return self.rows_of[identifier]

    def within(self, limit):
        if len(self.old) > 2 * limit or sum(1 for n in self.old if self.stored.rows[n].get('kept')) > limit:
            raise Wider()

    def take(self, ids, limit):
        """These identifiers with the rest of their people, into the part. Returns those that are new to it."""
        new, seen = set(), set()
        for i in ids - self.fresh:
            if not self.g.rules.gone(i):
                row = self.row_of(i)
                new |= {i, *(row['ids'] if row else ())}
                if row and row.get('kept'):
                    seen.add(row['node'])
                if len(seen) > limit or len(new) > 20 * limit:
                    raise Wider()
        self.fresh |= new
        for i in new:
            self.old |= self.stored.find('i', i)
        self.stored.read(self.old)
        self.within(limit)
        return new

    def people(self, numbers):
        """The identifiers of these rows' people."""
        return {i for row in self.stored.read(numbers).values() for i in row.get('ids', ())}

    def reach(self, new):
        """Whom these can touch: tied to them, of the same full name or LinkedIn profile, a chat and an address that may be
        one person's, a number that may be in mail, at a domain that looks like theirs."""
        out = set().union(*(self.tied.get(i, ()) for i in new)) if new else set()
        written = set().union(*(self.g.written_in(i) for i in new if i.split(':', 1)[0] in chat_proof.SPACES)) - self.written
        self.written |= written
        new = new | written & self.fresh  # those are held against every chat they fit now
        carried = self.g.names_of(new)
        was = [self.stored.rows[n] for n in {m for i in new for m in self.stored.find('i', i)}]
        full = {name for names in carried.values() for name in names[1]} | {name for row in was for names in row['full'].values() for name in names}
        numbers = set().union(*(self.stored.find('n', name) for name in full)) if full else set()
        urls = {u for row in was for u in row['urls']} | set(self.g.urls(new).values())
        numbers |= set().union(*(self.stored.find('u', u) for u in urls)) if urls else set()
        for i in new:
            now = carried[i][0] if i in carried else None
            names = [self.words(best, i) for best in {now, *(row['best'].get(i) for row in was)}]
            for words in names:
                numbers |= self._chats(i, words, now)
                numbers |= self._numbers(i, words)
        for domain in {domain_of(i) for i in new} - {''}:
            near = {self.who.text(n)[2:] for key in lookalike._keys(domain) for n in self.stored.find('k', key)}
            like = [d for d in {*near, *self.owner.domains} if d != domain and lookalike.confusable(d, domain)]
            for d in [domain, *like] if like else ():
                numbers |= self.stored.find('g', d)
            out |= {i for i in self.fresh if like and domain_of(i) in like}
            for d in self.domains:  # two that are new at once
                if lookalike.confusable(d, domain):
                    numbers |= self.stored.find('g', d) | self.stored.find('g', domain)
            self.domains.add(domain)
        return out | self.people(numbers - self.old)

    def words(self, best, identifier):
        """name_words, once per name."""
        if (best, identifier) not in self.words_of:
            self.words_of[best, identifier] = name_words(best, identifier) if best else []
        return self.words_of[best, identifier]

    def _chats(self, identifier, words, best):
        """The chats an address may be of, or the addresses a chat may have (chat_proof): each that fits, when the address is
        written in anyone's chat or a meeting with it was made in the week after a message in this one. No other is joined or
        asked about. And the chats a meeting speaks for, whoever else has that first name (_rivals). best: the name it goes by now."""
        space = identifier.split(':', 1)[0]
        if space not in chat_proof.SPACES and space != 'email' or space != 'email' and not words:
            return set()
        firsts = {words[0]} if words else _prefixes(identifier[6:])
        out = set().union(*(self.stored.find('m', first) for first in firsts)) if firsts else set()
        if space == 'email':
            written, days = self._written(identifier), self._moved(identifier, best)
            if not written and not days:
                return out
            fits = chat_proof.Fits({identifier: words} if words else {}, self.chat_firsts).fits
            return out | {n for first in firsts for n, row in self.stored.read(self.stored.find('c', first)).items() for i, name in row['best'].items()
                          if i.split(':', 1)[0] in chat_proof.SPACES and (w := self.words(name, i)) and w[0] == first and fits(w, identifier)
                          and (written or days & self.g.days_in(i))}
        near = self.stored.read(self.stored.find('a', words[0]) | self.stored.find('l', words[0]))
        addresses = {i: (n, self.words(row['best'].get(i), i), row['met'].get(i, (0, ()))[1]) for n, row in near.items() for i in row['ids'] if i.startswith('email:')}
        fits = chat_proof.Fits({i: w for i, (_, w, _) in addresses.items() if w}, self.chat_firsts).fits
        return out | {n for i, (n, _, days) in addresses.items() if fits(words, i) and (self._written(i) or not self.g.days_in(identifier).isdisjoint(at // DAY for _, at in days))}

    def met_before(self, address, mailed):
        """[[event, when it was made]] of their meetings the last build kept, those that changed since aside."""
        had = ((self.row_of(address) or {}).get('met') or {}).get(address)
        if not had or had[0] != mailed:  # their first mail says when some were made
            return []
        due = self.g.due(e for e, _ in had[1])
        return [m for m in had[1] if m[0] not in due]

    def _moved(self, address, best):
        """The days meetings with an address were made, when any of it is new since the last build, or its name is: what the
        others said then stands (m: marks those that said something)."""
        met = self.g.met((address,)).get(address)
        if not met:
            return set()
        row = self.row_of(address)
        same = row and row['met'].get(address) == met and row['best'].get(address) == best and not self.g.due(e for e, _ in met[1])
        return set() if same else {at // DAY for _, at in met[1]}

    def of_first(self, first):
        """{identifier: (the words it goes by, its person's identifiers)} of whom this first name may be, outside the part: only read."""
        if first in self.named:
            return self.named[first]
        out = self.named[first] = {}
        for row in self.others(self.stored.find('a', first) | self.stored.find('l', first) | self.stored.find('c', first)).values():
            for i in row['ids']:
                words = self.words(row['best'].get(i), i)
                if i.startswith('email:'):
                    words = words or chat_proof.local_words(i[6:])[:1]
                elif i.split(':', 1)[0] not in chat_proof.SPACES or not self.g.days_in(i):
                    continue
                if words and words[0] == first:
                    out[i] = (words, row['ids'])
        return out

    def _written(self, address):
        return address in self.written or bool(self.stored.find('e', address))

    def _numbers(self, identifier, words):
        """Whose mail may have this number in it, or whose number this one's mail may have (core.signature_pairs)."""
        kind = 's' if identifier.startswith('wa:') else 'w' if identifier.startswith('email:') else ''
        if not kind or not words:
            return set()
        found, near = {}, self.stored.read(self.stored.find(kind, words[0][:2]))
        for n, row in near.items():
            for i, best in row['best'].items():
                if i.startswith('email:' if kind == 's' else 'wa:') and name_match(words, self.words(best, i)):
                    found[i] = (n, best)
        if not found:
            return set()
        best = lambda i: found[i][1] if i in found else ' '.join(words)
        senders = [i for i in found if i.startswith('email:')] if kind == 's' else [identifier]
        pairs = graph.signature_pairs(self.db, senders, self.g.mails, best, {*found, identifier})
        return {found[i][0] for pair in pairs for i in pair if i in found}

    # What the passes ask

    def joined(self, apart, refuse):
        self.union = Joined(self, apart, refuse)
        return self.union

    def kept(self, made):
        return Kept(self, made)

    def directory(self):
        return self.db.execute('SELECT identifier,name,email FROM identity_names WHERE identifier IN (SELECT value FROM json_each(?)) ORDER BY identifier', (json.dumps(sorted(self.fresh)),))

    def org_profiles(self, usable):
        def look(domain):
            r = self.db.execute("SELECT profile FROM org_profiles WHERE domain=? AND profile IS NOT NULL AND status!='wrong'", (domain,)).fetchone()
            return usable(domain, json.loads(r[0])) or None if r else None
        return Answers(look)

    def made(self, node):
        return node in self.fresh or node.startswith('org:')

    def node_of(self, identifier):
        row = self.row_of(identifier)
        return row['node'] if row else identifier

    def others(self, numbers):
        """The rows of people outside the part."""
        return {row['node']: row for row in self.stored.read(set(numbers) - self.old).values() if 'node' in row}

    def check_work(self, project_people, last, on, project_side, decided):
        """Projects and to-dos are worked out over everyone: who else they say something new of is made again too."""
        of = collections.defaultdict(dict)
        for (node, pid), value in project_people.items():
            of[node][pid] = value
        now = lambda node: work_of(node, of, last, on, project_side, decided)
        had = {node: row['work'] for node, row in self.others(self.stored.find('T', '')).items()}
        nothing = {'on': [], 'sides': [], 'decided': 0}
        wrong = {node for node in {*had, *of, *(n for n in on if on[n]), *decided} if node not in self.fresh and (node in had or self.row_of(node))
                 and json.loads(json.dumps(now(node))) != had.get(node, nothing)}
        if wrong:
            raise Wider(wrong)

    def others_in(self, members, named_orgs, inboxes, stated, org_name, last_day, live, history_events):
        """The organizations to be made again, with the rest of their people: what they add up to is over everyone in them."""
        self.orgs |= {row['org'][1] for n in self.old if (row := self.stored.rows[n]).get('org')} | {'org:' + d for d in (*members, *inboxes)} | set(named_orgs)
        self.there, seen, said = {}, set(), []
        families, folded = collections.defaultdict(set), aliases(self.db)
        for alias, target in folded.items():
            families[target] |= {alias, target}
        while self.orgs - seen:
            for org in sorted(self.orgs - seen):
                seen.add(org)
                self.orgs |= families.get(folded.get(org, org), set())
                for node, row in self.others(self.stored.find('d', org)).items():
                    kind, _, name = row['org']
                    if kind == 'box':
                        raise Wider({node})  # Hidden senders has it under the organization's name
                    if kind == 'at':
                        members[org[4:]].append((node, row['strength']))
                    else:
                        said.append((org, node, row['strength'], name))
                    if row['last']:
                        last_day[node] = dt.date.fromisoformat(row['last'])
                    live[node] = row['live']
                    if row['hist']:
                        history_events[node] = history_events.Many(1)
            self.there = {d: (graph.folded_words(org_name(d)), graph.folded_words(d.split('.')[0])) for d in members}
            for said_org in stated.values():
                if org := graph.named_org(said_org['org']):
                    given = str(said_org['org_id'] or '')
                    domain = given[4:] if given.startswith('org:') and given[4:] in self else self.get(graph.folded_words(said_org['org']))
                    self.orgs.add('org:' + domain if domain else org)
        for org, node, value, name in said:
            if org.startswith('org:named:'):
                named_orgs[org].append((node, value, name))
            else:
                members[org[4:]].append((node, value))
        had = {org[4:]: self._org(org[4:]) for org in self.orgs if not org.startswith('org:named:')}
        changed = {text for d in {*had, *self.there} if had.get(d) != self.there.get(d) for pair in (had.get(d), self.there.get(d)) for text in pair or ()}
        if people := self.others(n for text in changed for n in self.stored.find('S', text)):
            raise Wider(set(people))  # they said they work somewhere of that name

    def _org(self, domain):
        n = self.who.number('org:' + domain, make=False)
        row = self.stored.read((n,)).get(n) if n is not None else None
        return (row['name'], row['label']) if row else None

    def __contains__(self, domain):
        """Whether an organization with this domain is in the Graph."""
        return domain in self.there if 'org:' + domain in self.orgs else bool(self._org(domain))

    def get(self, text):
        """The domain of the organization of this name (organizations.place_in_organizations by_org_name)."""
        for i, kind in enumerate('OL'):
            found = {d for d, names in self.there.items() if names[i] == text}
            for n in self.stored.find(kind, text) if text else ():
                org = self.who.text(n)
                if org not in self.orgs:
                    found.add(org[4:])
            if found and text:
                return min(found)
        return None

    def weights(self, on_projects, alike):
        """same_person.project_weights, over everyone on them."""
        out, members = {}, collections.defaultdict(set)
        for node, pids in on_projects.items():
            for pid in pids:
                members[pid].add(node)
        rows = {n: (alike.get(n) or {}) if n in self.fresh else (self.row_of(n) or {}).get('alike') or {} for nodes in members.values() for n in nodes}
        for pid, nodes in members.items():
            out[pid] = project_weight(len(nodes), len({d for n in nodes for d in rows[n].get('domains', ())}))
        had = {int(k): v for k, v in self.had['weights'].items()}
        for pid in {*out, *had}:
            if max(out.get(pid, 0), had.get(pid, 0)) >= PROJECT_EVIDENCE and out.get(pid) != had.get(pid) and (others := members[pid] - self.fresh):
                raise Wider(others)
        self.weights_now = out
        return out

    def near(self, alike, about):
        """alike, with everyone whose name is held against one of these."""
        mine_in = collections.Counter(key for n in self.fresh if n in alike for key in set(_bucket(alike[n]['words'])))
        for key in sorted({key for node in about if node in alike for key in _bucket(alike[node]['words'])}):
            found, mine = self.stored.find('b', key), mine_in[key]
            self.many[key] = len(found - self.old) + mine
            if (self.many[key] > SAME_BUCKET) != (len(found) > SAME_BUCKET) and (others := self.others(found)):
                raise Wider(set(others))  # just common enough now to ask nobody of that name, or no longer
            if self.many[key] <= SAME_BUCKET:
                for other, row in self.others(found).items():
                    alike.setdefault(other, {**row['alike'], **{k: set(row['alike'][k]) for k in ('domains', 'mail', 'phones', 'linkedin')}})
        return alike

    def marked(self):
        return {row['node'] for row in self.stored.rows.values() if row and row.get('like')}

    def name_of(self, node):
        return (self.row_of(node) or {}).get('name')

    def check_same(self, rows, nodes, partners):
        """rows: every pair with somebody of the part, or one of partners, as asked now. Returns those of the part; who else is
        asked about something else than before is made again too."""
        names = {n[0]: n[2] for n in nodes}
        was = {self.stored.rows[n]['node'] for n in self.old}
        mine, about, kept = self.fresh, {*was, *names, *partners}, self.stored.read({self.who.number(SAME)})
        whole = {(a, b): (why, score) for row in kept.values() for a, b, why, score in row['same']}
        had = {pair: found for pair, found in whole.items() if about & set(pair)}
        now, asked = {(a, b): (why, score) for a, b, why, score in rows}, collections.Counter(x for pair in had for x in pair)
        wrong = set()
        for pair in {*had, *now}:
            others = [x for x in pair if x not in mine]
            if len(others) == 2 and not all(p[0].startswith(('Same name', 'Similar name')) for p in (had.get(pair), now.get(pair)) if p):
                continue  # asked for another reason than their names, which nothing here touched
            a, b = had.get(pair), now.get(pair)
            if a != b and (a is None or b is None or a[0] != b[0] or any(asked[x] > 1 for x in others)):
                wrong |= set(others)
            for x in pair:
                if x in mine and others and ((row := self.row_of(x)) is None or row.get('name') != names.get(x) or x.startswith('x:')):
                    wrong |= set(others)  # their page has this one's name
        ordered = lambda found: sorted(((*pair, *f) for pair, f in found.items()), key=lambda s: (-s[3], s[0], s[1]))
        before = ordered(whole)
        after = ordered({**{pair: f for pair, f in whole.items() if not mine & set(pair)}, **{pair: f for pair, f in now.items() if mine & set(pair)}})
        shown = lambda found: {s[:2] for s in found[:SAME_MOST]}
        wrong |= {x for pair in shown(before) ^ shown(after) for x in pair if x not in mine}  # only so many are asked: theirs comes in, or falls off
        if wrong:
            raise Wider(wrong)
        self.g.same_all = after
        return [s for s in after[:SAME_MOST] if mine & set(s[:2])]

    def check_firsts(self, now):
        """A first name somebody is the first or the last to have: it reads addresses that came without a name."""
        out = set()
        for kind in 'FG':
            had = {f for n in self.old for f in self.stored.rows[n]['firsts'][kind]}
            for first in had ^ {f for row in now for f in row['firsts'][kind]}:
                if not self.stored.find(kind, first) - self.old:
                    out |= set(self.others(self.stored.find('o', first)))
        if out:
            raise Wider(out)

    # What a publish writes: of the part only

    def scope(self, nodes, links):
        """(the nodes that may differ, the links: anything with one of the part, or of an organization made again)."""
        self.people_now = {n[0] for n in nodes if n[1] == 'person'}
        return {'graph_nodes': {self.stored.rows[n]['node'] for n in self.old} | self.orgs | {n[0] for n in nodes} | {i for i in self.fresh},
                'graph_links': self.fresh | self.orgs, 'graph_same': self.fresh}


def work_of(node, projects, last, on, project_side, decided):
    """What projects and to-dos say of a person, to see whether it changed."""
    return {'on': sorted([pid, value, last[(node, pid)].date().isoformat()] for pid, value in projects.get(node, {}).items()),
            'sides': sorted([pid, project_side.get(pid)] for pid in on.get(node, ())), 'decided': decided.get(node, 0)}


def describe(g, union, nodes_of, made, live, last_day, history_events, strength, alike, members, inboxes, named_orgs, stated, org_name, work_of, said_orgs):
    """({id: (row, marks)}, their domains) of the people (nodes_of: {node: identifiers}) and organizations of a build, for the next ones."""
    out, domains = {}, set()
    by_id = {n[0]: n for n in made}
    urls, org_of = g.urls({i for ids in nodes_of.values() for i in ids}), {}
    for domain, people in members.items():
        org_of.update({p[0]: ['said' if p[0] in stated else 'at', 'org:' + domain, stated[p[0]]['org'] if p[0] in stated else None] for p in people})
    for org, people in named_orgs.items():
        org_of.update({p[0]: ['said', org, p[2]] for p in people})
    for domain, people in inboxes.items():
        org_of.update({p[0]: ['box', 'org:' + domain, None] for p in people})
    met = g.met({i for ids in nodes_of.values() for i in ids if i.startswith('email:')})
    several, unsure = g.names_of(set().union(*nodes_of.values()) if nodes_of else ()), g.keys.unsure
    for node, ids in nodes_of.items():
        n, a = by_id.get(node), alike.get(node)
        info = json.loads(n[9]) if n and isinstance(n[9], str) else n[9] if n else {}
        best = {i: several[i][0] for i in ids if i in several and several[i][0]}
        words = {i: w for i in best if (w := name_words(best[i], i))}
        row = {'node': node, 'ids': sorted(ids), 'best': best, 'full': {i: sorted(several[i][1]) for i in ids if i in several and several[i][1]},
               'met': {i: met[i] for i in ids if i in met}, 'urls': sorted({urls[i] for i in ids if i in urls}), 'work': work_of(node), 'said': g.said_of(ids),
               'firsts': {'F': sorted({w[0] for w in words.values()}), 'G': sorted({x.split()[0].casefold() for i in ids for x in g.names.get(i, ()) if x and len(x.split()) >= 2})}}
        if node in org_of:
            row['org'] = org_of[node]
        if n or node in org_of:
            row.update(kept=n is not None, shown=g.who.mark('shown:' + json.dumps(n)) if n else None,  # so compare finds somebody a build left out
                       strength=strength[node], live=live[node], last=last_day[node].isoformat() if node in last_day else None,
                       hist=bool(history_events.get(node)), name=n[2] if n else None, like=bool(info.get('lookalike')),
                       alike={k: sorted(v) if isinstance(v, set) else v for k, v in a.items()} if a and n else {})
        marks = {'i:' + i for i in ids} | {'n:' + x for names in row['full'].values() for x in names} | {'u:' + u for u in row['urls']}
        marks |= {k + ':' + f for k in 'FG' for f in row['firsts'][k]} | {'q:' + d for d in row['said']}
        for i in ids:
            space, w = i.split(':', 1)[0], words.get(i)
            if space == 'email':
                local = chat_proof.local_words(i[6:])
                marks |= {'a:' + w[0], 's:' + w[0][:2]} if w else {'l:' + p for p in _prefixes(i[6:])}
                marks |= {'o:' + local[0]} if len(local) == 1 else set()
                if domain := domain_of(i):
                    marks.add('g:' + domain)
                    domains.add(domain)
            elif w:
                marks |= {'c:' + w[0], *('e:' + a for a in g.written_in(i))} if space in chat_proof.SPACES else set()
                marks |= {'m:' + g.booked[i]} if i in g.booked else set()
                marks |= {'w:' + w[0][:2]} if space == 'wa' else set()
        if n:
            marks |= {'b:' + k for k in _bucket(a['words'] if a else ())}
        if node in org_of:
            marks.add('d:' + org_of[node][1])
            if org_of[node][0] == 'said':
                marks.add('S:' + graph.folded_words(org_of[node][2]))
        if row['work']['on'] or row['work']['sides'] or row['work']['decided']:
            marks.add('T:')
        if unsure & {x for names in row['full'].values() for x in names}:
            marks.add('A:')
            row['small'] = g.keys.small_of(ids)
        out[node] = (row, marks)
    for domain in members:
        name, label = graph.folded_words(org_name(domain)), graph.folded_words(domain.split('.')[0])
        out['org:' + domain] = ({'name': name, 'label': label}, {'O:' + name, 'L:' + label})
    return out, domains


def of_build(g, union, nodes, strength, live, last_day, history_events, alike, members, inboxes, named_orgs, stated, org_name, work):
    """What this build leaves for the next (write)."""
    part, projects = g.part, collections.defaultdict(dict)
    for (node, pid), value in work[0].items():
        projects[node][pid] = value
    nodes_of = {node: ids for node, ids in union.members.items() if part is None or node in part.fresh}
    stored = part.stored if part is not None else Stored(g.db, g.who)
    rows, domains = describe(g, union, nodes_of, nodes, live, last_day, history_events, strength, alike, members, inboxes, named_orgs, stated, org_name,
                             lambda node: work_of(node, projects, *work[1:]), g.said_of)
    if part is not None:
        part.check_firsts([row for row, _ in rows.values() if 'firsts' in row])
        rows[SAME] = ({'same': g.same_all}, set())
        return stored.changed(rows), set(rows), domains, part.weights_now
    on = collections.defaultdict(set)
    for (node, pid), value in work[0].items():
        if value >= graph.FLOOR:
            on[node].add(pid)
    rows[SAME] = ({'same': g.same_all}, set())
    return stored.changed(rows), set(rows), domains, project_weights(on, alike)


def write(g, changed, made, domains, weights, config, kin, part, noted, mark):
    """In the publish: the rows for the next build. changed: those to write; made: the ids of all this build made; noted: the
    last note before the publish wrote; mark: the change counters it stands for. Returns what is left to do after the commit
    (None: nothing): the rows of everyone go in small transactions, so nobody waits for them."""
    db, stored = g.db, part.stored if part else Stored(g.db, g.who)
    due, about = g.noted  # what came after the snapshot stays for the next build; what the publish wrote is no change
    db.execute('DELETE FROM graph_who_due WHERE at<=?', (due,))
    db.execute('DELETE FROM graph_about WHERE at<=? OR at>?', (about, noted[1]))
    of = {**state_now(g, config, kin), 'mark': {k: v for k, v in (mark or {}).items() if k not in FOLLOWED}, 'watched': watched(db), 'weights': weights}
    rows, others = list(changed.items()), {k: v for k, v in lists.state(db).items() if k not in (KEPT, WRITING)}

    def last():
        numbers = {g.who.number(i) for i in made}
        had = part.old | {n for org in part.orgs if (n := g.who.number(org, make=False)) is not None} if part else {r[0] for r in db.execute('SELECT n FROM graph_person')}
        stored.write({}, had - numbers)
        db.executemany('INSERT OR IGNORE INTO graph_find(mark,n) VALUES(?,?)',
                       [(g.who.mark('k:' + key), g.who.number('g:' + domain)) for domain in domains for key in lookalike._keys(domain)])
        lists.set_state(db, {**{k: v for k, v in lists.state(db).items() if k != WRITING}, **({KEPT: of} if mark else {})})
    if part or len(rows) <= PIECE:
        lists.set_state(db, others)
        stored.write(dict(rows), ())
        last()
        return None
    whose = f'{noted}{due}{about}{mark}'
    lists.set_state(db, {**others, WRITING: whose})  # stopped before the last piece: the next build is over everyone

    def rest():
        for start in range(0, len(rows) + 1, PIECE):
            db.execute('BEGIN IMMEDIATE')
            try:
                if lists.state(db).get(WRITING) != whose:  # someone was deleted for good, or another build published: none of this
                    return
                stored.write(dict(rows[start:start + PIECE]), ())
                if start + PIECE > len(rows):
                    last()
                db.execute('COMMIT')
            finally:
                if db.in_transaction:
                    db.execute('ROLLBACK')
            time.sleep(0.12)  # a breath for other writers: one that waits looks again every 0.1 s
    return rest


def differing(g, changed, made):
    """How many of everyone's rows (of_build's) are not what the builds before left: the whole of compare (fill.py)."""
    if not lists.state(g.db).get(KEPT):
        return 0
    return len(changed) + len({r[0] for r in g.db.execute('SELECT n FROM graph_person')} - {g.who.number(i, make=False) for i in made})


OTHERS = ('graph_events', 'graph_history_events')


def noted(db):
    """The last note of a person on a changed message, and of something changed about someone."""
    if not graph._table(db, 'graph_about'):
        return None
    return tuple(db.execute('SELECT (SELECT coalesce(max(at),0) FROM graph_who_due),(SELECT coalesce(max(at),0) FROM graph_about)').fetchone())


def published(db, last, pre, now):
    """After a build from the messages published: what it wrote is no change (last: noted before it), and no reason to go over everyone."""
    if last is None:
        return
    db.execute('DELETE FROM graph_about WHERE at>?', (last[1],))
    had = lists.state(db)
    if had.pop(WRITING, None):
        lists.set_state(db, had)
    if had.get(KEPT) and pre and now and all(had[KEPT]['mark'].get(t) == pre.get(t) for t in OTHERS):
        had[KEPT]['mark'].update({t: now.get(t) for t in OTHERS})
        lists.set_state(db, had)


def watched(db):
    """The tables whose changes are noted in graph_about."""
    made = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='trigger' AND name GLOB 'graph_about_*'")}
    return sorted(t for t in TRIGGERS if f'graph_about_{t}_insert' in made)


def ensure(db):
    for sql in TABLES:
        db.execute(sql)
    there = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    made = watched(db)
    for table, sqls in TRIGGERS.items():
        if table in there and table not in made:
            for sql in sqls:
                db.execute(sql)
