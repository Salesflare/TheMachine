"""Who the owner knows best at an organization, who else is seen with the people there, and who could introduce the owner to
someone (feature flag people_known). By plain code from who wrote whom, both ways, who met and how long ago.
docs/intelligence.md, Who knows whom.

Nothing here is stored: a page reads the last year of the people on it from the Graph's lists (machine/graph/lists.py), so a new
message counts at once and one deleted for good is gone at once. What it says is only what can be checked in the messages: "in
touch both ways", "seen together on 12 days". Never that people are close, like each other or what they are to each other."""
from __future__ import annotations

import collections
import datetime as dt
import json

import timeutil
from machine import feature_flags, own_addresses
from machine.graph import core as graph, lists, together

FLAG = 'people_known'
SINCE_DAYS, HALF_LIFE, DAYS = together.SINCE_DAYS, together.HALF_LIFE, together.DAYS
SMALL = together.MEETING  # a meeting with more others than this is no contact with each of them
FEW = 4          # up to so many others on a mail it is written to each of them; beyond, a day counts for less
MEMBERS = 60     # people of an organization looked at, the strongest
ALWAYS = 4       # on so many mails of one person, and on more than half of them: always copied
COPIED_DAYS = 2  # different days on which someone had a colleague on their mail to the owner
MOST = 3         # shown per part
THREADS_MOST = 3000  # conversations read for one page, the newest
BROUGHT_MOST = 3     # new people on a mail that brings someone in
START_DAYS = 30      # what was first within so many days of the oldest message may well have been known before
OWNER, THEM, MET = 0, 1, 2  # lists.ROLES

MEMBERS_OF = "SELECT n.id,n.name,n.info,n.strength FROM graph_links l JOIN graph_nodes n ON n.id=l.a WHERE l.b=? AND l.kind='member' AND n.kind='person' ORDER BY n.strength DESC,n.id LIMIT ?"
CONTACT = ('SELECT me.n,me.event_id,m.day,m.talk,me.role,me.bits,(SELECT COUNT(DISTINCT o.n) FROM graph_on o WHERE o.event_id=me.event_id AND o.bits&1) AS size '
           'FROM graph_on me JOIN graph_message m ON m.event_id=me.event_id '
           'WHERE me.n IN (SELECT value FROM json_each(?)) AND me.at>=? AND me.at<=? AND me.bits&1 AND me.role IN (0,1,2)')
THREADS = ('SELECT m.talk,MAX(me.at) AS last FROM graph_on me JOIN graph_message m ON m.event_id=me.event_id WHERE me.n IN (SELECT value FROM json_each(?)) '
           'AND me.at>=? AND me.at<=? AND me.bits&1 AND me.bits&131072 GROUP BY m.talk ORDER BY last DESC LIMIT ?')
COPIED = ('SELECT f.n,m.day,(SELECT COUNT(DISTINCT o.n) FROM graph_on o WHERE o.event_id=me.event_id AND o.bits&1) AS size FROM graph_on me '
          'JOIN graph_message m ON m.event_id=me.event_id JOIN graph_on f ON f.event_id=me.event_id AND f.bits&4 AND f.bits&1 AND f.role IN (1,3) '
          'WHERE me.n IN (SELECT value FROM json_each(?)) AND me.at>=? AND me.at<=? AND me.bits&1 AND me.bits&131072 AND NOT me.bits&256')
WRITTEN = 'SELECT COUNT(*) FROM graph_on WHERE n=? AND at>=? AND at<=? AND bits&1 AND bits&4 AND bits&131072 AND role IN (1,3)'
FIRST = 'SELECT at,event_id,bits FROM graph_on WHERE n IN (SELECT value FROM json_each(?)) AND bits&1 ORDER BY at,event_id LIMIT 1'
ON_IT = 'SELECT n,seq,role,bits,at FROM graph_on WHERE event_id=? AND bits&1 ORDER BY seq'
EARLIER = 'SELECT 1 FROM graph_on WHERE n IN (SELECT value FROM json_each(?)) AND bits&1 AND at<? LIMIT 1'
OLDEST = 'SELECT MIN(at) FROM graph_message'


def on(config):
    return feature_flags.on(config, FLAG)


def ready(db):
    """Whether the lists are filled: a part of them would say too little."""
    return bool(graph._table(db, 'graph_lists') and lists.state(db) and not db.execute('SELECT 1 FROM graph_left LIMIT 1').fetchone())


def numbers(who, node_id, info):
    return [n for i in sorted(set(info.get('identifiers') or ()) | {node_id}) if (n := who.number(i, make=False)) is not None]


# The owner and someone

def contact(db, people, now):
    """{node: {'both', 'score', 'days', 'last'}} for people as {node: [their numbers]} the owner had any contact with in the last
    year. both: they wrote each other, had a call or met in a small meeting. days: the days of that, score: those days, less the
    longer ago and the more others there were."""
    of = {n: node for node, mine in people.items() for n in mine}
    since, until = lists.micros(now - dt.timedelta(days=SINCE_DAYS)), lists.micros(now)
    talks, met = collections.defaultdict(lambda: ({}, {})), collections.defaultdict(dict)  # (node, conversation) -> what each side wrote: day -> weight
    weeks = set()
    for n, _, day, talk, role, bits, size in db.execute(CONTACT, (json.dumps(sorted(of)), since, until)):
        node = of[n]
        if role == MET or bits & lists.CALL:
            if size > SMALL:
                continue
            if bits & lists.MEETING and not bits & lists.ALONE:
                if (node, talk, (day - 1) // 7) in weeks:
                    continue
                weeks.add((node, talk, (day - 1) // 7))
            met[node][day] = 1.0
        else:
            side = talks[(node, talk if bits & lists.MAIL else None)][role]  # a chat is one conversation, however its app cuts it up
            side[day] = max(side.get(day, 0), min(1.0, FEW / max(1, size)))
    both, one = collections.defaultdict(dict), collections.defaultdict(lambda: [{}, {}])
    for (node, _), sides in talks.items():
        for side, days in enumerate(sides):
            for day, w in days.items():
                one[node][side][day] = max(one[node][side].get(day, 0), w)
                if all(sides):
                    both[node][day] = max(both[node].get(day, 0), w)
    today, out = now.date().toordinal(), {}
    for node in {*met, *one}:
        mine = dict(both[node])
        for day, w in met[node].items():
            mine[day] = max(mine.get(day, 0), w)
        sides = one[node]
        if not mine and min(len(sides[0]), len(sides[1])) >= 2:  # never in one thread, and yet both more than once
            mine = {**sides[0], **sides[1]}
        days = mine or {**sides[0], **sides[1]}
        out[node] = {'both': bool(mine), 'days': len(days), 'last': dt.date.fromordinal(max(days)).isoformat(),
                     'score': round(sum(w * graph.fade(1.0, max(0, today - d), HALF_LIFE) for d, w in days.items()), 4)}
    return out


# People and each other

def seen_with(db, who, people, now, outside=None):
    """{(node, other): {'days', 'last', 'score'}} for people as {node: [their numbers]}: who each was seen together with on DAYS
    days or more, by the rules of together.py (an answer in a small thread, a small meeting). outside: others that don't count."""
    of = {n: node for node, mine in people.items() for n in mine}
    if not of:
        return {}
    persons = together._Persons(db, who)
    days, own = collections.defaultdict(lambda: collections.defaultdict(float)), json.dumps(sorted(of))
    since, until, skip = lists.micros(now - dt.timedelta(days=SINCE_DAYS)), lists.micros(now), outside or set()

    def count(one, other, day, points):
        if one != other and one in people and other not in skip:
            days[(one, other)][day] += points

    threads = [r[0] for r in db.execute(THREADS, (own, since, until, THREADS_MOST))]
    for chunk in lists.chunks(threads, 500):
        for there, one, other, day in together.answers(db.execute(together.MAILS, (json.dumps(chunk), since, until)), persons):
            if len(there) <= together.THREAD:
                for a, b in ((one, other), (other, one)):
                    count(a, b, day, together.ANSWER / (len(there) - 1))
    met, weeks = collections.defaultdict(lambda: [None, None, set()]), set()
    for event_id, day, talk, bits, n in db.execute(together.MEETINGS, (own, since, until)):
        met[event_id][:2] = day, None if bits & lists.ALONE else (talk, (day - 1) // 7)
        met[event_id][2].add(persons[n])
    for day, series, there in sorted(met.values(), key=lambda m: m[0]):
        if len(there) < 2 or len(there) > together.MEETING or series in weeks:
            continue
        weeks |= {series} - {None}
        for one in there:
            for other in there:
                count(one, other, day, together.MET / (len(there) - 1))
    today = now.date().toordinal()
    return {pair: {'days': len(on_days), 'last': dt.date.fromordinal(max(on_days)).isoformat(),
                   'score': sum(min(together.DAY_CAP, v) * graph.fade(1.0, max(0, today - d), HALF_LIFE) for d, v in on_days.items())}
            for pair, on_days in days.items() if len(on_days) >= DAYS}


def _people(db, ids):
    return {r['id']: (r['name'], json.loads(r['info'] or '{}')) for r in
            db.execute("SELECT id,name,info FROM graph_nodes WHERE kind='person' AND id IN (SELECT value FROM json_each(?))", (json.dumps(sorted(ids)),))}


# The pages

def page(db, row, view, now=None):
    """What goes on a record's page next to what is there: 'known' for a person or an organization, and a person's relations."""
    known = (organization if row['kind'] == 'org' else person)(db, row, now)
    return {'known': known, **({'relations': told(db, row, view['relations'], now)} if view.get('relations') else {})}


def organization(db, row, now=None):
    """What an organization's page adds, {} when there is nothing to say: 'known' [{'id', 'name', 'last'}] whom the owner is in
    touch with there both ways, best first; when there is nobody, 'through' [{'id', 'name', 'days', 'last', 'with': {'id', 'name'}}]:
    people from elsewhere the owner is in touch with, seen together with someone there."""
    now = now or timeutil.clock()
    members = [(r['id'], r['name'], json.loads(r['info'] or '{}')) for r in db.execute(MEMBERS_OF, (row['id'], MEMBERS))]
    if not members or not ready(db) or any(info.get('colleague') for _, _, info in members):
        return {}  # nor for the owner's own organization
    who = lists.Who(db)
    people = {node: mine for node, _, info in members if (mine := numbers(who, node, info))}
    names, had = {node: name for node, name, _ in members}, contact(db, people, now)
    persons = {node for node, name, info in members if not mailbox(name, info, row['name'])}
    known = sorted((node for node, c in had.items() if c['both'] and node in persons), key=lambda node: (-had[node]['score'], node))
    if known:
        return {'known': [{'id': node, 'name': names[node], 'last': had[node]['last']} for node in known[:MOST]]}
    pairs, by = seen_with(db, who, people, now, outside=set(names)), collections.defaultdict(list)
    for (one, other), seen in pairs.items():
        by[other].append((-seen['score'], one, seen))
    others = introducers(db, who, by, now)
    through = []
    for other in sorted(others, key=lambda o: (sum(s[0] for s in by[o]), o))[:MOST]:
        best = sorted(by[other])
        through.append({'id': other, 'name': others[other], 'days': best[0][2]['days'], 'last': best[0][2]['last'], 'with': {'id': best[0][1], 'name': names[best[0][1]]}})
    return {'through': through} if through else {}


def mailbox(name, info, org):
    """Whether this is an address several people answer (info@, or one that goes by its organization's name) and not one person."""
    joined = lambda text: ''.join(str(graph.folded_words(text)).split())
    mails = [i[6:] for i in info.get('identifiers') or () if i.startswith('email:')]
    firm = joined(org)
    return bool(mails and all(own_addresses.role_like(a) for a in mails)) or len(firm) >= 4 and firm in joined(name.split('@')[0])  # no name: the address


def introducers(db, who, ids, now):
    """{id: name} of those among ids the Graph knows as a person and the owner is in touch with both ways on DAYS days or more."""
    rows = _people(db, ids)
    had = contact(db, {node: numbers(who, node, info) for node, (_, info) in rows.items()}, now)
    named = {org: together._name(db, org) for org in {info.get('org') for _, info in rows.values()} if org}
    return {node: rows[node][0] for node, c in had.items() if c['both'] and c['days'] >= DAYS
            and not mailbox(rows[node][0], rows[node][1], named.get(rows[node][1].get('org')) or '')}


def person(db, row, now=None):
    """What a person's page adds: 'introduce' [{'id', 'name', 'days', 'last'}], who could introduce the owner to someone the owner
    was never in touch with, seen together with them; and 'first_through' {'id', 'name', 'on'}: whose mail first had this
    person on it."""
    now, info = now or timeutil.clock(), json.loads(row['info'] or '{}')
    if info.get('colleague') or not ready(db):
        return {}
    who = lists.Who(db)
    mine = numbers(who, row['id'], info)
    if not mine:
        return {}
    had = contact(db, {row['id']: mine}, now).get(row['id'])
    if had and had['both']:
        first = first_through(db, who, row['id'], mine)
        return {'first_through': first} if first else {}
    pairs = {other: seen for (_, other), seen in seen_with(db, who, {row['id']: mine}, now).items()}
    for other, seen in (works_with(db, who, row['id'], mine, info['org'], now) if info.get('org') else {}).items():
        pairs.setdefault(other, seen)
    names = introducers(db, who, pairs, now)
    found = sorted(names, key=lambda o: (-pairs[o]['score'], o))[:MOST]
    return {'introduce': [{'id': o, 'name': names[o], **{k: v for k, v in pairs[o].items() if k != 'score'}} for o in found]} if found else {}


def works_with(db, who, node, mine, org, now):
    """{other: {'days', 'last', 'at', 'score'}}: people at the same organization who had this person on their own mail to the owner, in small
    company, on COPIED_DAYS days or more. Being copied alone says nothing of two people; at one organization it does. Nobody for an
    address that is on most of somebody's mail: an assistant's or an office's, there for the mail and not to be introduced to."""
    persons, days, times = together._Persons(db, who), collections.defaultdict(set), collections.Counter()
    since, until = lists.micros(now - dt.timedelta(days=SINCE_DAYS)), lists.micros(now)
    for n, day, size in db.execute(COPIED, (json.dumps(mine), since, until)):
        times[n] += 1
        if size <= together.THREAD and persons[n] != node:
            days[persons[n]].add(day)
    if any(c >= ALWAYS and 2 * c > db.execute(WRITTEN, (n, since, until)).fetchone()[0] for n, c in times.items()):
        return {}
    rows, today, name = _people(db, days), now.date().toordinal(), together._name(db, org)
    return {o: {'days': len(on_days), 'last': dt.date.fromordinal(max(on_days)).isoformat(), 'at': name,
                'score': sum(0.1 * graph.fade(1.0, max(0, today - d), HALF_LIFE) for d in on_days)}
            for o, on_days in days.items() if len(on_days) >= COPIED_DAYS and name and o in rows and rows[o][1].get('org') == org}


def first_through(db, who, node, mine):
    """Who wrote the first mail that had this person on it, when that was neither the owner nor they themselves."""
    own = json.dumps(mine)
    first, oldest = db.execute(FIRST, (own,)).fetchone(), db.execute(OLDEST).fetchone()[0]
    if not first or not first['bits'] & lists.MAIL or first['at'] < oldest + START_DAYS * 86_400_000_000:
        return None
    there = db.execute(ON_IT, (first['event_id'],)).fetchall()
    sender = there[0]
    if not sender['bits'] & lists.FIRST or sender['role'] not in (THEM, together.SEEN) or sender['n'] in mine or any(r['bits'] & lists.LIST_ID for r in there):
        return None  # the owner wrote it, or they did, or it came through a list
    persons, new = together._Persons(db, who), 0
    by = persons[sender['n']]
    row = _people(db, [by]).get(by)
    if by == node or not row:
        return None
    for r in there[1:]:
        if not db.execute(EARLIER, (json.dumps([r['n']]), first['at'])).fetchone():
            new += 1
    if new > BROUGHT_MOST or _known_by_chat(db, who, node, first['at']):
        return None
    return {'id': by, 'name': row[0], 'on': lists.moment(first['at']).date().isoformat()}


def _known_by_chat(db, who, node, at):
    """Whether somebody with the same first name was in a chat before: that may be them, the Graph can't tell."""
    word = lambda name: next(iter(graph.name_words(name) or ()), '')
    first = word(db.execute('SELECT name FROM graph_nodes WHERE id=?', (node,)).fetchone()['name'])
    if len(first) < 2:
        return False
    for r in db.execute("SELECT id,name,info FROM graph_nodes WHERE kind='person' AND id<>? AND id NOT LIKE 'email:%'", (node,)):
        if word(r['name']) == first and (mine := numbers(who, r['id'], json.loads(r['info'] or '{}'))) and db.execute(EARLIER, (json.dumps(mine), at)).fetchone():
            return True
    return False


# What they are to each other

def told(db, row, relations, now=None):
    """The relations of a person's page that hold: the owner's own word, or one a review read in a message when something else
    says it too: both work contacts at one organization, seen together. Any other stays off the page: one message is easily
    misread, and what two people are to each other in private is only for the owner to say."""
    kept = [r for r in relations if r.get('by') == 'owner']
    asked = [r for r in relations if r.get('by') != 'owner']
    info = json.loads(row['info'] or '{}')
    if not asked or not info.get('org') or info.get('side') == 'personal' or not ready(db):
        return kept
    who = lists.Who(db)
    others = _people(db, {r['b'] if r['a'] == row['id'] else r['a'] for r in asked})
    seen = {other for _, other in seen_with(db, who, {row['id']: numbers(who, row['id'], info)}, now or timeutil.clock())}
    there = {o for o, (_, i) in others.items() if i.get('org') == info['org'] and i.get('side') != 'personal'} & seen
    return [r for r in relations if r.get('by') == 'owner' or (r['b'] if r['a'] == row['id'] else r['a']) in there]
