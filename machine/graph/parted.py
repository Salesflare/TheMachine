"""People a Graph build tells apart again (docs/intelligence.md, Same person?): what was kept on them while they were one goes to
whom it is about.

Messages, meetings and the projects they are on follow by themselves: a build works them out from who is on each message. What is
kept on a person is not: a role, where they work, a relation, a fact. `note`, in a build's publish, writes down whose identities came
apart (graph_parted), and `step`, right after it, gives each of those back by who is on the message it came from. One that rests on
no message, or on one with both of them, goes to the only one there was at the time; when both were there nobody can tell, and it
leaves their pages (its old value is kept in `changes`) until a message says it again. What the owner wrote or picked stays where
they put it. `assistant careful-names` counts, before the
flag careful_names is on, how many people that would be (dry_run)."""
import collections
import json
import time

import timeutil
from machine import change_log
from machine.graph import by_name, core as graph, doubles, lists
from machine.people import fact_links, person_summary
from machine.sources import enrichment
from machine.store import facts

JOINED = ('SELECT i.identifier,i.node_id FROM (SELECT node_id FROM graph_identifiers GROUP BY node_id HAVING count(*)>1) m '
          'CROSS JOIN graph_identifiers i ON i.node_id=m.node_id')
THEIRS = ('SELECT identifier,node_id FROM graph_identifiers WHERE node_id IN (SELECT i.node_id FROM json_each(?) j CROSS JOIN graph_identifiers i ON i.identifier=j.value)')
THERE = 'SELECT 1 FROM graph_on WHERE n IN (SELECT value FROM json_each(?)) AND bits&1 AND at<=? LIMIT 1'


def _groups(db, only=None):
    """{person: their identities} of everyone with two or more, as the Graph has them. only: who has one of these identities."""
    out = collections.defaultdict(set)
    for identifier, node in db.execute(JOINED) if only is None else db.execute(THEIRS, (json.dumps(sorted(only)),)):
        out[node].add(identifier)
    return out


def apart(groups, union):
    """{person: {person they are now: identities}} of those a build's joins (union) make two or more."""
    out = {}
    for node, ids in groups.items():
        sides = collections.defaultdict(set)
        for i in ids:
            if i in union.parent:  # not one the Graph let go of, nor one outside a build of only some people
                sides[union.find(i)].add(i)
        if len(sides) > 1:
            out[node] = dict(sides)
    return out


def coming(db, union, part=None):
    """Whom a build tells apart, from the snapshot it is made of: everyone's identities are too many to read under the write lock.
    part: a build of only some people (machine/graph/part.py)."""
    return apart(_groups(db, part and part.fresh), union)


def note(db, found, now):
    """In a build's publish, before the new rows: whose identities it tells apart (found: coming)."""
    for node, sides in found.items():
        ids = sorted(i for s in sides.values() for i in s)
        told = db.execute('SELECT 1 FROM graph_merges WHERE same=0 AND a IN (SELECT value FROM json_each(?1)) AND b IN (SELECT value FROM json_each(?1)) LIMIT 1',
                          (json.dumps(ids),)).fetchone()
        db.executemany('INSERT OR REPLACE INTO graph_parted(identifier,was,why,at) VALUES(?,?,?,?)', [(i, node, 'told' if told else 'name', now) for i in ids])


def step(connect, now):
    """Gives back what was kept on people that came apart. How many rows moved or went. Nothing while the lists are being filled."""
    with connect() as db:
        if not graph._table(db, 'graph_parted') or not db.execute('SELECT 1 FROM graph_parted LIMIT 1').fetchone() or not doubles.ready(db):
            return 0
        people = [r[0] for r in db.execute('SELECT DISTINCT was FROM graph_parted ORDER BY was')]
    done = 0
    for was in people:  # each in a short write of its own
        with connect() as db:
            db.execute('BEGIN IMMEDIATE')
            rows = db.execute('SELECT identifier,why,at FROM graph_parted WHERE was=?', (was,)).fetchall()
            sides = collections.defaultdict(set)
            for r in rows:
                if found := graph.resolve(db, r['identifier']):
                    sides[found['id']].add(r['identifier'])
            if len(sides) > 1:
                done += _do(db, plan(db, was, sides, any(r['why'] == 'name' for r in rows), min(r['at'] for r in rows)), now, _private(db, sides))
                person_summary.forget(db, sorted({was, *sides, *(r['identifier'] for r in rows)}))  # written about both: again for each
            db.execute('DELETE FROM graph_parted WHERE was=?', (was,))
    return done


class _Whose:
    """Whose a kept thing is, of the sides one person came apart into."""

    def __init__(self, db, was, sides, named):
        self.db, self.was, self.sides, self.named, self.who = db, was, sides, named, lists.Who(db)
        self.of = {i: side for side, ids in sides.items() for i in ids}
        self.numbers = {side: json.dumps([n for i in sorted(ids) if (n := self.who.number(i, make=False)) is not None]) for side, ids in sides.items()}

    def __call__(self, identifier, events, at):
        """The side it goes to, None: nobody can tell. One kept under another of their identities was said of that one."""
        if found := doubles._whose(self.db, [e for e in events if e], self.of.get):
            return found
        if not self.named or identifier != self.was:
            return self.of[identifier]
        until = lists.micros(graph.parse_time(at))
        there = [side for side, numbers in self.numbers.items() if self.db.execute(THERE, (numbers, until)).fetchone()]
        return there[0] if len(there) == 1 else None


def plan(db, was, sides, named, at):
    """[(table, row, side or None)] of what was kept under one of these and isn't about them: goes to side, or to nobody.
    named: a name had made them one. at: when they came apart; what was kept since is right."""
    whose, out = _Whose(db, was, sides, named), []
    for table, sql in doubles.ROWS.items():
        for i in sorted(whose.of):
            for r in map(dict, db.execute(sql, (i,)).fetchall()):
                if r['source'] != 'owner' and r['created_at'] <= at and (goes := whose(i, [r.get('event_id')], r['created_at'])) != whose.of[i]:
                    out.append((table, r, goes))
    for r in map(dict, db.execute(doubles.RELATIONS, (json.dumps(sorted(whose.of)),)).fetchall()):
        mine = [i for i in (r['a'], r['b']) if i in whose.of]
        if r['source'] != 'owner' and r['created_at'] <= at and len(mine) == 1 and (goes := whose(mine[0], [r['event_id']], r['created_at'])) != whose.of[mine[0]]:
            out.append(('graph_relations', {**r, 'mine': mine[0]}, goes))
    for fact_id, node, events, tied in facts.linked_since(db, sorted(whose.of), '0001-01-01'):
        if tied <= at and (goes := whose(node, events, tied)) != whose.of[node]:
            out.append(('fact_about', {'fact_id': fact_id, 'node_id': node}, goes))
    if named:  # a contact list that finds people by their name too: it does so again, now there are more of that name
        for i, found in enrichment.people_facts(db, ids=sorted(whose.of)).items():
            if not i.startswith('li:'):
                out += [('person_facts', {'identifier': i, 'field': field, 'source': fact[2]}, None) for field, fact in sorted(found.items()) if fact[2] in by_name.BY_NAME]
    return out


def _private(db, sides):
    """Whether one of them is personal: what may be about them stays out of Work."""
    return any(who['side'] == 'personal' for who in fact_links.records(db, sides).values())


def _do(db, moves, now, private):
    for table, r, goes in moves:
        if table == 'fact_about':
            facts.move_link(db, r['fact_id'], r['node_id'], goes, private)
        elif table == 'person_facts':
            enrichment.drop_facts(db, [r['identifier']], r['field'], r['source'])
        elif table == 'graph_relations':
            doubles.move_relation(db, r, r['mine'], goes, now)
        else:
            doubles.move_row(db, table, r, goes, now)
    return len(moves)


# Counts only

WHAT = {'talk': 'both write in one conversation', 'born': 'different birthdays', 'profile': 'different LinkedIn profiles',
        'country': 'different countries'}


def dry_run(db, config, now):
    """What the next build would do with careful_names on, and what `step` would do then: {what: how many}. Nothing is written. Also
    from the lists an earlier version filled, which may read a name another way."""
    from machine.graph import fill, gather
    from machine.graph.joins import join_identities
    started = time.monotonic()
    if not doubles.ready(db):
        return {'lists': 'not filled yet'}
    config = {**config, by_name.FLAG: True}
    owner = fill.owner_of(db, config, gather.Gathered(db).evidence(db, config))
    found = gather.Gathered(db, every=True, earlier=True)
    *_, gone, _, names, _, _, _, _, _, _, _, keys, senders, _, _ = found.identities(db, owner, config, graph.parse_time(now))
    union, *_ = join_identities(db, found, gone, names, keys, senders, (config.get('booking_links') or {}).values(), careful=True)
    groups = _groups(db)
    parts, why, made, rows = apart(groups, union), collections.Counter(), collections.Counter(), collections.Counter()
    for node, sides in parts.items():
        ids = sorted(i for s in sides.values() for i in s)
        said = {keys.careful.two[pair] for n, a in enumerate(ids) for b in ids[n + 1:] if (pair := frozenset((a, b))) in keys.careful.two}
        why[WHAT[min(said, key=list(WHAT).index)] if said else 'something else'] += 1
        for j in json.loads(db.execute('SELECT info FROM graph_nodes WHERE id=?', (node,)).fetchone()[0] or '{}').get('joined') or ():
            if j['a'] in union.parent and j['b'] in union.parent and union.find(j['a']) != union.find(j['b']):
                made[j.get('by') or 'other'] += 1
        for table, _, goes in plan(db, node, sides, True, now):
            rows[f"{table}: {'to the other one' if goes else 'to nobody'}"] += 1
    was = dict(db.execute('SELECT identifier,node_id FROM graph_identifiers').fetchall())  # who isn't in the Graph yet is nobody's join
    return {'people': db.execute("SELECT count(*) FROM graph_nodes WHERE kind='person'").fetchone()[0], 'with several addresses or numbers': len(groups),
            'come apart': len(parts), 'into': sum(map(len, parts.values())), 'come apart, by what says they are two': dict(why.most_common()),
            'come apart, by what had made them one': dict(made.most_common()),
            'newly one': sum(1 for ids in union.members.values() if len(ids) > 1 and len({was[i] for i in ids if i in was}) > 1),
            'names that are common here': sum(keys.careful.common.values()), 'names looked at': len(keys.careful.common),
            # of who is one person for another reason than a name: how often the employer agrees, which decides about a common name
            'surely one on mail and LinkedIn, by company': dict(sorted(collections.Counter(
                keys.careful.company(a, b) for a, b, by in union.edges if by not in by_name.WHY and {a.split(':')[0], b.split(':')[0]} == {'email', 'li'}).items())),
            'kept things that move': dict(sorted(rows.items())), 'seconds': round(time.monotonic() - started, 1)}
