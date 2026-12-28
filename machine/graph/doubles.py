"""The same person or company twice (feature flag people_doubles): merged when it is certain, else asked once.
docs/intelligence.md, The same one twice.

After each Graph build (App.graph_worker) `step` looks at the pairs the build itself found alike ("Same person?", and crm.py's
likely doubles), so what is never asked (an imitated domain, a shared address, a pair kept apart, the owner's own name) never gets
here either. It writes no more than the owner's own press would: graph_merges and org_aliases, which every later build reads. So a
build over what changed and a build from scratch agree by themselves.

Certain, people: the same full name and the same LinkedIn profile, or the same full name and the same address before the @ at two
websites of one company. A phone number is never enough, with the same full name either: a father and a son share both.
A question needs more than a name too (`questions`).
Certain, companies: their names agree, and the same LinkedIn page or two people who each have an address at both websites.

`graph_doubles` has a row per pair asked or merged: when it was first asked, or what each side had at the merge (sealed). Undo
(`apart`) puts back what the merge or anything after it moved: each message says itself whose it was."""
import datetime as dt
import json

import timeutil
from machine import change_log, feature_flags, todo_states
from machine.graph import by_name, chat_proof, core as graph, lists
from machine.graph.join_keys import PERSONAL_SPACES
from machine.owner_error import OwnerError
from machine.people import crm, edits_apart, person_summary
from machine.store import facts

FLAG = 'people_doubles'
ASKED_MOST = 10  # questions at a time, people and companies each
ASKED_DAYS = 30  # one nobody answers goes, until there is new evidence
NAME = 'Same name'  # and nothing else (same_person.likely_same)
SAME_PROFILE = 'the same LinkedIn profile'  # same_person.likely_same
PROFILE, ADDRESS, PAGE, PEOPLE = 'same_profile', 'same_address', 'same_page', 'same_people'
WHY = {PAGE: 'the same name and LinkedIn page', PEOPLE: 'the same name, and people with an address at both'}
COLUMNS = {'person_roles': ('identifier', 'role', 'source', 'created_at', 'event_id', 'quote', 'hints', 'checked_at', 'run_id', 'run_attempt', 'account_id'),
           'person_orgs': ('identifier', 'org', 'org_id', 'source', 'via', 'event_id', 'quote', 'said_at', 'created_at', 'run_id', 'run_attempt', 'account_id')}
# not a change: move_row keeps the old value first
DROP = {'person_roles': 'DELETE FROM person_roles WHERE identifier=?', 'person_orgs': 'DELETE FROM person_orgs WHERE identifier=?'}
# not a change: move_row keeps the old value first
PUT = {'person_roles': 'INSERT OR REPLACE INTO person_roles(identifier,role,source,created_at,event_id,quote,hints,checked_at,run_id,run_attempt,account_id) VALUES(?,?,?,?,?,?,?,?,?,?,?)',
       'person_orgs': 'INSERT OR REPLACE INTO person_orgs(identifier,org,org_id,source,via,event_id,quote,said_at,created_at,run_id,run_attempt,account_id) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)'}
RELATIONS = 'SELECT * FROM graph_relations WHERE a IN (SELECT value FROM json_each(?1)) OR b IN (SELECT value FROM json_each(?1)) ORDER BY created_at,a,b'
# not a change: move_relation keeps the old value first
RELATION = 'INSERT OR REPLACE INTO graph_relations(a,b,relation,source,event_id,created_at,run_id,run_attempt,account_id) VALUES(?,?,?,?,?,?,?,?,?)'
ROWS = {'person_roles': 'SELECT * FROM person_roles WHERE identifier=?', 'person_orgs': 'SELECT * FROM person_orgs WHERE identifier=?'}


def on(config):
    return feature_flags.on(config, FLAG)


def ready(db):
    """Whether the lists say who is on each message."""
    return bool(graph._table(db, 'graph_lists') and lists.state(db) and not db.execute('SELECT 1 FROM graph_left LIMIT 1').fetchone())


def pair(a, b):
    return tuple(sorted((a, b)))


# What is certain

def certain_people(db):
    """[(a, b, which)] among the pairs the last build found alike, and the people of companies with several websites."""
    out = [(r['a'], r['b'], PROFILE) for r in db.execute("SELECT a,b,why FROM graph_same ORDER BY a,b")
           if (said := r['why'].split(', '))[0] == 'Same name' and SAME_PROFILE in said]
    several = sorted(set(crm.aliases(db).values()))
    alike = {}
    for r in db.execute("SELECT l.b AS org,n.id,n.name,n.info FROM graph_links l CROSS JOIN graph_nodes n ON n.id=l.a WHERE l.kind='member' AND n.kind='person' "
                        'AND l.b IN (SELECT value FROM json_each(?)) ORDER BY n.id', (json.dumps(several),)):
        full, info = graph.plain_name(r['name']), json.loads(r['info'] or '{}')
        if full and not info.get('lookalike') and not info.get('name_from_address'):
            for i in info.get('identifiers') or [r['id']]:
                if i.startswith('email:') and '@' in i:
                    alike.setdefault((r['org'], full, i[6:].split('@')[0]), {})[r['id']] = i
    return out + [(*pair(*nodes), ADDRESS) for nodes in alike.values() if len(nodes) == 2]


def certain_companies(db):
    """[(a, b, which)] among the companies that look alike."""
    out, both = [], None
    for x in crm.org_doubles(db, 200):
        if x['why'] == 'Same company name on another website' or not _names_agree(x['a'], x['b']):
            page = False
        else:
            page = x['why'] == 'Same LinkedIn page'
        if both is None:
            both = _at_both(db)
        if page:
            out.append((x['a']['id'], x['b']['id'], PAGE))
        elif _names_agree(x['a'], x['b']) and both.get(pair(x['a']['id'], x['b']['id']), 0) >= 2:
            out.append((x['a']['id'], x['b']['id'], PEOPLE))
    return out


def _names_agree(a, b):
    a, b = graph.folded_words(a['name']), graph.folded_words(b['name'])
    return bool(a) and len(a) >= 3 and a == b


def _at_both(db):
    """{(company, company): how many people have an address at each}"""
    out = {}
    for r in db.execute("SELECT info FROM graph_nodes WHERE kind='person'"):
        at = sorted({crm.canonical(db, 'org:' + i.rsplit('@', 1)[1]) for i in json.loads(r[0] or '{}').get('identifiers') or () if i.startswith('email:') and '@' in i})
        for n, a in enumerate(at if len(at) <= 4 else ()):
            for b in at[n + 1:]:
                out[(a, b)] = out.get((a, b), 0) + 1
    return out


# After a build

def step(connect, config, now):
    """Merges what is certain and notes what is asked for the first time. How many were merged: the Graph is built again then."""
    if not on(config):
        with connect() as db:  # what the owner's own merges remember
            forget(db)
        return 0
    with connect() as db:
        found = [(a, b, which) for a, b, which in certain_people(db) if not decided(db, a, b)]
        companies = certain_companies(db)
        asks = _all_asked(db, config)
    done = 0
    for a, b, which in found:
        with connect() as db:
            done += merge_people(db, a, b, which, now)
    for a, b, which in companies:
        with connect() as db:
            done += merge_companies(db, a, b, which, now)
    with connect() as db:
        db.execute('BEGIN IMMEDIATE')
        forget(db)
        _note_asked(db, asks, now)
    return done


def _identifiers(db, node_id):
    row = graph.resolve(db, node_id)
    return sorted({*(json.loads(row['info'] or '{}').get('identifiers') or ()), row['id']}) if row else [node_id]


def decided(db, a, b):
    """Someone said something about these two already, themselves or any of their identities: that word stays."""
    x, y = json.dumps(_identifiers(db, a)), json.dumps(_identifiers(db, b))
    return bool(db.execute('SELECT 1 FROM graph_merges WHERE a IN (SELECT value FROM json_each(?1)) AND b IN (SELECT value FROM json_each(?2)) '
                           'OR a IN (SELECT value FROM json_each(?2)) AND b IN (SELECT value FROM json_each(?1)) LIMIT 1', (x, y)).fetchone())


def merge_people(db, a, b, which, now):
    a, b = pair(a, b)
    db.execute('BEGIN IMMEDIATE')
    if decided(db, a, b) or not graph.resolve(db, a) or not graph.resolve(db, b):
        return 0
    try:
        graph.merge(db, a, b, True, now, which)
    except OwnerError:  # one imitates the other's domain, or was deleted
        db.rollback()
        return 0
    return 1


def remember(db, a, b, which, now):
    """What each of the two had, before any merge of them (graph.merge), for its Undo."""
    one, other = graph.resolve(db, a), graph.resolve(db, b)
    if not one or not other or one['id'] == other['id'] or {one['kind'], other['kind']} != {'person'}:
        return
    sides = {i: _identifiers(db, i) for i in (a, b)}
    kept = {table: [dict(r) for ids in sides.values() for i in ids for r in db.execute(sql, (i,))] for table, sql in ROWS.items()}
    kept['graph_relations'] = [dict(r) for r in db.execute(RELATIONS, (json.dumps(sorted({i for ids in sides.values() for i in ids})),))]
    _merged(db, a, b, which, now, {'sides': sides, 'rows': kept})


def merge_companies(db, a, b, which, now):
    db.execute('BEGIN IMMEDIATE')
    if db.execute('SELECT 1 FROM org_apart WHERE a=? AND b=?', pair(a, b)).fetchone():
        return 0
    try:
        said = crm.merge_orgs(db, b, into=a, now=now)  # a: the one the owner has more to do with (crm.org_doubles)
    except OwnerError:
        db.rollback()
        return 0
    if said.get('kept'):
        return 0
    _merged(db, said['alias'], said['node_id'], which, now, {'alias': said['alias'], 'target': said['node_id']})
    return 1


def _merged(db, a, b, which, now, undo):
    db.execute('INSERT OR REPLACE INTO graph_doubles(a,b,why,asked_at,merged_at,undo) VALUES(?,?,?,NULL,?,?)', (*pair(a, b), which, now, json.dumps(undo)))


# Asked once

def with_open_todos(db, pairs, others):
    """Of these pairs that have no more than a name in common (NAME), those where one of the two is on an open to-do: only then does it
    matter now who is who (careful_names, machine/graph/by_name.py). At most ASKED_MOST in ASKED_DAYS, with the owner's answers of those days and
    `others`, how many are asked for a better reason."""
    people = {i for p in pairs for i in p[:2]}
    busy = {r[0] for r in db.execute(
        "SELECT DISTINCT g.node_id FROM suggestions s JOIN ref_suggestion_events j ON j.suggestion_id=s.id JOIN graph_events g ON g.event_id=j.ref "
        "WHERE s.status IN (SELECT value FROM json_each(?)) AND g.probable=0 AND g.node_id IN (SELECT value FROM json_each(?))",
        (json.dumps(list(todo_states.OPEN)), json.dumps(sorted(people))))} if people else set()
    answered = db.execute("SELECT count(*) FROM graph_merges WHERE source='owner' AND created_at>=?", (_before(timeutil.stamp()),)).fetchone()[0]
    return [p for p in pairs if busy & set(p[:2])][:max(0, ASKED_MOST - answered - others)]


def listed(db):
    """Same person? on People with careful_names on and this flag off: as before, a name alone only with an open to-do, ASKED_MOST in all."""
    found = graph.same_people(db, 300)
    named = [pair(r['a']['id'], r['b']['id']) for r in found if r['why'] == NAME]
    busy = {p[:2] for p in with_open_todos(db, named, min(ASKED_MOST, len(found) - len(named)))}
    return [r for r in found if r['why'] != NAME or pair(r['a']['id'], r['b']['id']) in busy][:ASKED_MOST]


def questions(db, names=False):
    """[(a, b, why)] of the people the owner could be asked about, likeliest first: only with something that says more than a name,
    their LinkedIn profile (another surname too: people marry) or their own chat. A name alone, one company or the same people around
    them are what a namesake has as well. names: careful_names is on, so also a name alone when one of the two has an open to-do, last."""
    out, had, named = [], set(), []
    for r in graph.same_people(db, 300):
        said = r['why'].split(', ')
        if SAME_PROFILE in said or r['why'] in chat_proof.ASKS.values():
            out.append((*pair(r['a']['id'], r['b']['id']), r['why']))
            had.add(out[-1][:2])
        elif names and r['why'] == NAME:
            named.append((*pair(r['a']['id'], r['b']['id']), NAME))
    at = {}
    for r in db.execute("SELECT id,name,info FROM graph_nodes WHERE kind='person' ORDER BY strength DESC,id"):
        info = json.loads(r['info'] or '{}')
        if (key := graph.linkedin_key((info.get('profile') or {}).get('linkedin_url'))) and not info.get('lookalike'):
            at.setdefault(key, []).append((r['id'], set(graph.name_words(r['name']) or ())))
    for people in at.values():
        if len(people) == 2 and people[0][1] & people[1][1]:
            two = pair(people[0][0], people[1][0])
            if two not in had and not decided(db, *two):
                out.append((*two, SAME_PROFILE))
    return out + with_open_todos(db, named, len(out))


def _all_asked(db, config):
    return [*questions(db, feature_flags.on(config, by_name.FLAG)), *((*pair(r['a']['id'], r['b']['id']), r['why']) for r in crm.org_doubles(db, 200))]


def _note_asked(db, asks, now):
    had = {(r['a'], r['b']): r for r in db.execute('SELECT a,b,why,asked_at,merged_at FROM graph_doubles')}
    current = {(a, b): why for a, b, why in asks}
    db.executemany('DELETE FROM graph_doubles WHERE a=? AND b=?', [p for p, r in had.items() if not r['merged_at'] and p not in current])  # nothing says so any more
    open_ = {'person': 0, 'org': 0}
    for (a, b), why in current.items():
        kind, row = 'org' if a.startswith('org:') else 'person', had.get((a, b))
        if row and row['merged_at'] or row and row['why'] == why and row['asked_at'] < _before(now):
            continue
        if open_[kind] >= ASKED_MOST:
            continue
        open_[kind] += 1
        if not row or row['why'] != why:
            db.execute('INSERT OR REPLACE INTO graph_doubles(a,b,why,asked_at) VALUES(?,?,?,?)', (a, b, why, now))


def _before(now):
    return (graph.parse_time(now) - dt.timedelta(days=ASKED_DAYS)).isoformat()


def asked(db, kind):
    """The questions to ask now about people ('person') or companies ('org'), as the lists have them: noted by `step` and unanswered for
    less than ASKED_DAYS."""
    noted = [r for r in db.execute('SELECT a,b,why FROM graph_doubles WHERE merged_at IS NULL AND asked_at>=? ORDER BY asked_at,rowid', (_before(timeutil.stamp()),))
             if r['a'].startswith('org:') == (kind == 'org')]
    if kind == 'org':
        now = {(r['a'], r['b']): r['why'] for r in noted}
        return [p for p in crm.org_doubles(db, 200) if now.get(pair(p['a']['id'], p['b']['id'])) == p['why']][:ASKED_MOST]
    out = []
    for r in noted:
        rows = [db.execute('SELECT * FROM graph_nodes WHERE id=?', (i,)).fetchone() for i in (r['a'], r['b'])]
        if all(rows) and not decided(db, r['a'], r['b']):  # answered, or one went with something else
            out.append({'a': graph.node_view(rows[0]), 'b': graph.node_view(rows[1]), 'why': r['why']})
    return out[:ASKED_MOST]


def forget(db, ids=()):
    """What an Undo would put back never outlives where it came from: not a relation with someone deleted for good (ids), nor what
    was read in a message that is gone."""
    ids = set(ids)
    for r in db.execute('SELECT a,b,undo FROM graph_doubles WHERE merged_at IS NOT NULL').fetchall():
        try:
            undo = json.loads(r['undo'] or '{}')
        except ValueError:  # nobody can say whom it names, so none of it stays
            db.execute("UPDATE graph_doubles SET undo='{}' WHERE a=? AND b=?", (r['a'], r['b']))
            continue
        rows = undo.get('rows') or {}
        kept = {table: [k for k in had if not ids & {k.get('a'), k.get('b')}
                        and (not k.get('event_id') or db.execute('SELECT 1 FROM events WHERE id=?', (k['event_id'],)).fetchone())] for table, had in rows.items()}
        if kept != rows:
            db.execute('UPDATE graph_doubles SET undo=? WHERE a=? AND b=?', (json.dumps({**undo, 'rows': kept}), r['a'], r['b']))


def why_merged(db, target, aliases):
    """{alias: why} of the companies the Machine itself made part of this one, for its Websites."""
    why = {(r['a'], r['b']): WHY.get(r['why']) for r in db.execute('SELECT a,b,why FROM graph_doubles WHERE merged_at IS NOT NULL AND (a=?1 OR b=?1)', (target,))}
    return {a: why[p] for a in aliases if why.get(p := pair(a, target))}


# Undo

def apart(db, a, b, now, since=None):
    """After the owner's Undo of a merge, in the same transaction: what was learned from the messages of one side since then, and
    what it replaced, goes back to that side, and so does what they wrote on that one's page before it (machine/people/edits_apart.py).
    What the owner wrote or picked after it stays where they did. since: when they were merged, for a merge from before each was
    remembered."""
    row = db.execute('SELECT * FROM graph_doubles WHERE a=? AND b=? AND merged_at IS NOT NULL', pair(a, b)).fetchone()
    undo = json.loads(row['undo'] or '{}') if row else {'sides': _sides(db, a, b), 'rows': {}} if since else {}
    since, moved = row['merged_at'] if row else since, 0
    if undo.get('sides'):
        moved = _people_apart(db, undo, since, now)
        edits_apart.apart(db, undo['sides'], since, now)
    elif undo.get('target'):
        moved = _companies_apart(db, undo, since)
    db.execute('DELETE FROM graph_doubles WHERE a=? AND b=?', pair(a, b))
    person_summary.forget(db, [i for ids in (undo.get('sides') or {}).values() for i in ids])  # it was written about both: written again for each
    return moved


def _sides(db, a, b):
    """{a: ids, b: ids} of the two in one record, by what else joins its ids (info.joined); None when they are joined another way too."""
    row = graph.resolve(db, a)
    if not row or (other := graph.resolve(db, b)) is None or other['id'] != row['id']:
        return None
    union = graph.Union()
    for j in json.loads(row['info'] or '{}').get('joined') or ():
        if {j['a'], j['b']} != {a, b}:
            union.join(j['a'], j['b'])
    if union.find(a) == union.find(b):
        return None
    return {i: sorted(union.members[union.find(i)]) for i in (a, b)}


def _whose(db, event_ids, belongs):
    """The one side these messages are of, by who is on them; None when both are, or nobody is."""
    if not event_ids:
        return None
    who, found, left = lists.Who(db), set(), set(event_ids)
    if ready(db):
        for r in db.execute('SELECT DISTINCT event_id,n FROM graph_on WHERE event_id IN (SELECT value FROM json_each(?)) AND bits&1', (json.dumps(sorted(event_ids)),)):
            left.discard(r[0])
            found.add(belongs(who.text(r[1]) or ''))
    owner = left and graph.Owner({}, db)
    for r in db.execute('SELECT kind,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(left)),)) if left else ():
        found |= {belongs(i) for i, *_ in graph.touches(r[0], json.loads(r[1] or '{}'), owner, set())}  # the lists don't have it (yet): the message itself
    found.discard(None)
    return found.pop() if len(found) == 1 else None


def move_row(db, table, row, goes, now, before=None):
    """A role, or where someone works, that was kept on one and is about another of them (goes; None: nobody can tell). before: what
    it replaced on the first. The owner's own word on the other stays."""
    change_log.replace(db, table, (row['identifier'],), None, now, 'owner', 'undo')
    db.execute(DROP[table], (row['identifier'],))
    theirs = goes and db.execute(ROWS[table], (goes,)).fetchone()
    if goes and not (theirs and theirs['source'] == 'owner'):
        change_log.replace(db, table, (goes,), row['role' if table == 'person_roles' else 'org'], now, 'owner', 'undo')
        db.execute(PUT[table], [{**row, 'identifier': goes}.get(c) for c in COLUMNS[table]])
    if before:
        db.execute(PUT[table], [before.get(c) for c in COLUMNS[table]])
    return 1


def move_relation(db, row, mine, goes, now, had=None):
    """The same for a relation. had: {(a, b): the relations there were}."""
    change_log.replace(db, 'graph_relations', (row['a'], row['b']), None, now, 'owner', 'undo')
    db.execute('DELETE FROM graph_relations WHERE a=? AND b=?', (row['a'], row['b']))
    had, new = had or {}, goes and {**row, 'a': goes if row['a'] == mine else row['a'], 'b': goes if row['b'] == mine else row['b']}
    if new and ((new['a'], new['b']) in had or db.execute("SELECT 1 FROM graph_relations WHERE a=? AND b=? AND source='owner'", (new['a'], new['b'])).fetchone()):
        new = None
    for r in filter(None, (had.get((row['a'], row['b'])) or had.get((row['b'], row['a'])), new)):
        db.execute(RELATION, [r.get(c) for c in ('a', 'b', 'relation', 'source', 'event_id', 'created_at', 'run_id', 'run_attempt', 'account_id')])
    return 1


def _people_apart(db, undo, since, now):
    sides, moved = undo['sides'], 0
    side_of = {i: side for side, ids in sides.items() for i in ids}
    here = next((r for r in (graph.resolve(db, i) for i in sides) if r), {'id': None, 'info': None})  # the record they were
    private = json.loads(here['info'] or '{}').get('side') != 'work' or any(
        i.partition(':')[0] in PERSONAL_SPACES or i.rsplit('@', 1)[-1] in graph.FREEMAIL for i in side_of)
    for table in ROWS:
        for r in [dict(r) for i in side_of for r in db.execute(ROWS[table], (i,))]:
            if r['created_at'] < since or r['source'] == 'owner':
                continue
            goes = _whose(db, [r['event_id']] if r.get('event_id') else [], side_of.get)
            if not goes or goes == side_of[r['identifier']]:
                continue
            moved += move_row(db, table, r, goes, now, next((k for k in undo['rows'].get(table, ()) if k['identifier'] == r['identifier']), None))
    moved += _relations_apart(db, undo, side_of, since, now)
    for fact_id, node, events, _ in facts.linked_since(db, list(side_of), since):
        goes = _whose(db, events, side_of.get)
        if not goes and node != here['id']:
            continue  # said of that one of their addresses
        if goes != side_of[node]:  # goes None: nobody can tell, so it is on neither page until a message says it again
            facts.move_link(db, fact_id, node, goes, private)
            moved += 1
    return moved


def _relations_apart(db, undo, side_of, since, now):
    moved, had = 0, {(r['a'], r['b']): r for r in undo['rows'].get('graph_relations', ())}
    for r in [dict(r) for r in db.execute(RELATIONS, (json.dumps(sorted(side_of)),))]:
        mine = next((i for i in (r['a'], r['b']) if i in side_of))
        if r['created_at'] < since or r['source'] == 'owner' or (r['a'] in side_of and r['b'] in side_of):
            continue
        goes = _whose(db, [r['event_id']] if r['event_id'] else [], side_of.get)
        if not goes or goes == side_of[mine]:
            continue
        moved += move_relation(db, r, mine, goes, now, had)
    return moved


def _companies_apart(db, undo, since):
    """Projects made while they were one are placed again by their people, unless the owner picked their organization."""
    target, alias = undo['target'], undo['alias']
    moved = crm.projects_since(db, target, since)
    domains = {org[4:]: org for org in (target, alias) if not org.startswith('org:named:')}
    side = lambda i: domains.get(i.rsplit('@', 1)[1]) if i.startswith('email:') and '@' in i else None
    for fact_id, node, events, _ in facts.linked_since(db, [target], since):
        if _whose(db, events, side) == alias:
            facts.move_link(db, fact_id, node, alias)
            moved += 1
    return moved
