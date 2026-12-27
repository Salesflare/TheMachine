"""What a person's page says about the people around them, by plain code (feature flag people_relations): who they were
seen together with, who else the owner knows at their organization, the small groups they share with the owner, and a role
worked out from where they work. docs/intelligence.md, People around them.

Nothing here is stored: the page reads that person's last year from the Graph's lists (machine/graph/lists.py), by their own
rows, so a new message counts at once and there is nothing to add up again. Seen together is only what counts between the
two: one answered the other in a small thread, or both were in a small meeting; both writing in a small group adds to it.
Being copied on the same mail, a mailing list, a large meeting or a large group is nothing. It never says that two people
are close: the owner's messages show only what the owner was part of."""
from __future__ import annotations

import collections
import datetime as dt
import json
import sqlite3

import timeutil
from machine import feature_flags
from machine.graph import core as graph, lists
from machine.sources import chat_groups
from machine.store import graph_identifiers

FLAG = 'people_relations'
SINCE_DAYS = 365
HALF_LIFE = 180
THREAD, MEETING, WRITERS, GROUP = 7, 5, 11, 30  # the most others there, next to the owner; GROUP: members of a group shown by name
ANSWER, MET, WROTE, DAY_CAP = 0.3, 0.3, 0.1, 0.5
DAYS = 3  # different days before it shows
MOST = 3  # shown per part
THEM, MET_ROLE, SEEN = 1, 2, 3  # lists.ROLES

THREADS = ('SELECT DISTINCT m.talk FROM graph_on me JOIN graph_message m ON m.event_id=me.event_id WHERE me.n IN (SELECT value FROM json_each(?)) '
           'AND me.at>=? AND me.at<=? AND me.bits&1 AND me.bits&131072 '
           'AND EXISTS(SELECT 1 FROM graph_on o WHERE o.event_id=me.event_id AND o.bits&1 AND o.n NOT IN (SELECT value FROM json_each(?)))')
MAILS = ('SELECT m.talk,m.event_id,m.day,o.n,o.role,o.bits FROM graph_message m JOIN graph_on o ON o.event_id=m.event_id '
         'WHERE m.talk IN (SELECT value FROM json_each(?)) AND m.at>=? AND m.at<=? AND o.bits&1 AND o.bits&131072 ORDER BY m.talk,m.at,m.event_id,o.seq')
MEETINGS = ('SELECT me.event_id,m.day,m.talk,me.bits,o.n FROM graph_on me JOIN graph_message m ON m.event_id=me.event_id JOIN graph_on o ON o.event_id=me.event_id '
            'WHERE me.n IN (SELECT value FROM json_each(?)) AND me.at>=? AND me.at<=? AND me.bits&1 AND me.bits&262144 AND me.role=2 AND o.bits&1 AND o.role=2')
GROUP_DAYS = 'SELECT DISTINCT m.day,o.n FROM graph_message m JOIN graph_on o ON o.event_id=m.event_id WHERE m.talk=? AND m.at>=? AND m.at<=? AND o.bits&1'
GROUP_LAST = 'SELECT event_id FROM graph_message WHERE talk=? ORDER BY event_id DESC LIMIT 1'
AT_ORG = ("SELECT n.* FROM graph_links l JOIN graph_nodes n ON n.id=l.a WHERE l.b=? AND l.kind='member' AND n.kind='person' AND n.id<>? "
          'AND n.strength>=1 ORDER BY n.strength DESC LIMIT ?')


def on(config):
    return feature_flags.on(config, FLAG)


def page(db, row, now=None):
    """What a person's page adds, {} when there is nothing to say: 'together' [{'id', 'name', 'days', 'last', 'both_at'}],
    'same_org' {'name', 'people'} and 'groups' [{'name', 'people'}], people as [{'id', 'name'}], each at most MOST."""
    info = json.loads(row['info'] or '{}')
    mine = set(info.get('identifiers') or ()) | {row['id']}
    groups = shared_groups(db, mine)
    out = {'together': together(db, row['id'], info, groups, now or timeutil.clock()), 'same_org': same_org(db, row['id'], info),
           'groups': named_groups(db, row['id'], groups)}
    return {k: v for k, v in out.items() if v}


# Seen together

def together(db, node_id, info, groups, now):
    if not graph._table(db, 'graph_lists') or not lists.state(db) or db.execute('SELECT 1 FROM graph_left LIMIT 1').fetchone():
        return []  # the lists are not filled yet: a part of them would say too little
    who = lists.Who(db)
    mine = [n for i in sorted(set(info.get('identifiers') or ()) | {node_id}) if (n := who.number(i, make=False)) is not None]
    if not mine:
        return []
    days, solid = collections.defaultdict(lambda: collections.defaultdict(float)), set()  # person -> day -> points; the pairs with an answer or a meeting
    persons = _Persons(db, who)
    since, until, own = lists.micros(now - dt.timedelta(days=SINCE_DAYS)), lists.micros(now), json.dumps(mine)

    def count(others, day, points, how):
        for other in others:
            days[other][day] += points / len(others)
        if how:
            solid.update(others)

    threads = [r[0] for r in db.execute(THREADS, (own, since, until, own))]
    for chunk in lists.chunks(threads, 500):
        for there, one, other, day in answers(db.execute(MAILS, (json.dumps(chunk), since, until)), persons):
            if node_id in (one, other) and len(there) <= THREAD:
                days[other if one == node_id else one][day] += ANSWER / (len(there) - 1)
                solid.add(other if one == node_id else one)
    met, weeks = collections.defaultdict(lambda: [None, None, set()]), set()
    for event_id, day, talk, bits, n in db.execute(MEETINGS, (own, since, until)):
        met[event_id][:2] = day, None if bits & lists.ALONE else (talk, (day - 1) // 7)
        met[event_id][2].add(persons[n])
    for day, series, there in sorted(met.values(), key=lambda m: m[0]):
        others = there - {node_id}
        if not others or len(there) > MEETING or series in weeks:
            continue
        weeks |= {series} - {None}
        count(others, day, MET, True)
    for g in groups:
        if len(g['members']) > WRITERS + 1 or g['talk'] is None:
            continue
        wrote = collections.defaultdict(set)
        for day, n in db.execute(GROUP_DAYS, (who.mark(g['talk']), since, until)):
            wrote[day].add(persons[n])
        for day, there in wrote.items():
            if node_id in there and len(there) > 1:
                count(there - {node_id}, day, WROTE, False)
    today = now.date().toordinal()
    strength = {p: sum(min(DAY_CAP, v) * graph.fade(1.0, max(0, today - d), HALF_LIFE) for d, v in on_days.items())
                for p, on_days in days.items() if p in solid and len(on_days) >= DAYS}
    rows = _people(db, strength)
    found = sorted((p for p in strength if p in rows), key=lambda p: (-strength[p], p))[:MOST]
    org = info.get('org')
    return [{'id': p, 'name': rows[p]['name'], 'days': len(days[p]), 'last': dt.date.fromordinal(max(days[p])).isoformat(),
             **({'both_at': name} if org and rows[p]['info'].get('org') == org and (name := _name(db, org)) else {})} for p in found]


def answers(rows, persons):
    """(everyone on it, who answered, whom, day) for each mail that is the next one in its thread after one of somebody
    else's who is on it, and who had them on theirs. Mail the owner sent in between ends it: the answer is to that."""
    talk, before, mail = None, None, None  # before: (sender, everyone on it)
    for talk_, event_id, day, n, role, bits in [*rows, (None,) * 6]:
        if mail and mail[0] != event_id:
            _, sender, there, on_day, listed = mail
            if sender and not listed and before and before[0] != sender and before[0] in there and sender in before[1]:
                yield there, sender, before[0], on_day
            before, mail = (sender, there) if sender and not listed else None, None
        if talk_ != talk:
            talk, before = talk_, None
        if event_id is None:
            return
        if mail is None:
            mail = [event_id, persons[n] if bits & lists.FIRST and role in (THEM, SEEN) else None, set(), day, False]
        mail[2].add(persons[n])
        mail[4] = mail[4] or bool(bits & lists.LIST_ID)


class _Persons(dict):
    """A number of the lists -> their page in the Graph, else the address or handle itself."""

    def __init__(self, db, who):
        self.db, self.who = db, who

    def __missing__(self, n):
        text = self.who.text(n) or f'#{n}'
        found = graph_identifiers.having(self.db, [text])
        self[n] = found[0][0] if found else text
        return self[n]


def _people(db, ids):
    return {r['id']: {'name': r['name'], 'info': json.loads(r['info'] or '{}')} for r in
            db.execute("SELECT id,name,info FROM graph_nodes WHERE kind='person' AND id IN (SELECT value FROM json_each(?))", (json.dumps(list(ids)),))}


def _name(db, node_id):
    row = db.execute('SELECT name FROM graph_nodes WHERE id=?', (node_id,)).fetchone()
    return row['name'] if row else None


# The same organization, the same group

def same_org(db, node_id, info):
    """Who else the owner is regularly in touch with at their organization; nobody for the owner's own."""
    org = info.get('org')
    if not org or info.get('colleague') or not (name := _name(db, org)):
        return None
    people = [{'id': r['id'], 'name': r['name']} for r in db.execute(AT_ORG, (org, node_id, MOST))]
    return {'name': name, 'people': people} if people else None


def shared_groups(db, mine):
    """The chat groups that list one of these identifiers as a member, at most GROUP of them: account, chat, members and
    the conversation as the Graph's lists have it (graph.thread_key; Slack has one per thread, so none)."""
    try:
        rows = db.execute('SELECT account_id,chat_id,members FROM chat_groups WHERE members IS NOT NULL').fetchall()
    except sqlite3.OperationalError:  # no chats yet
        return []
    out = []
    for r in rows:
        try:
            members = [m for m in json.loads(r['members']) if isinstance(m, dict)]
        except (TypeError, ValueError):
            continue
        if len(members) <= GROUP and any(m.get('identifier') in mine for m in members):
            chat = str(r['chat_id'])
            out.append({'account': r['account_id'], 'chat': chat, 'members': members,
                        'talk': 'wa:' + chat if chat.endswith('@g.us') else 'tg:' + chat if chat.startswith('-') else None})
    return out


def named_groups(db, node_id, groups):
    """The groups by their own name, those with the newest message first, with who else in them the owner knows best."""
    who, found = lists.Who(db), []
    if not groups or not graph._table(db, 'graph_message'):
        return []
    for g in groups:
        last = g['talk'] and db.execute(GROUP_LAST, (who.mark(g['talk']),)).fetchone()
        event = last and db.execute('SELECT metadata FROM events WHERE id=? AND deleted=0', (last[0],)).fetchone()
        name = ' '.join(str(json.loads(event['metadata'] or '{}').get('chat_name') or '').split()) if event else ''
        if name:
            found.append((last[0], name, g))
    out = []
    for _, name, g in sorted(found, key=lambda f: -f[0])[:MOST]:
        nodes = {m['node'] for m in chat_groups.members(db, g['account'], g['chat']) if m.get('node')} - {node_id}
        best = db.execute("SELECT id,name FROM graph_nodes WHERE kind='person' AND id IN (SELECT value FROM json_each(?)) AND strength>=0.3 "
                          'ORDER BY strength DESC LIMIT ?', (json.dumps(sorted(nodes)), MOST)).fetchall()
        out.append({'name': name[:80], 'people': [{'id': r['id'], 'name': r['name']} for r in best]})
    return out


# The role worked out from where they work

def worked_out(db, view):
    """What the page shows as "To you" when nobody said it, never saved as a role: a colleague, or at an organization that
    is something to the owner. Also for a role that is only their job there ("CEO of Acme"), when their known title says
    the same and the owner didn't set it: the title is on the page already."""
    org = db.execute('SELECT name,info FROM graph_nodes WHERE id=?', (view['org'],)).fetchone() if view.get('org') else None
    if view.get('role') and not (view.get('role_by') != 'owner' and org and is_job(view['role'], org['name'], (view.get('profile') or {}).get('title') or view.get('headline'))):
        return None
    if view.get('colleague'):
        return {'colleague': True}
    role = json.loads(org['info'] or '{}').get('role') if org else None
    return {'org': org['name'], 'role': role} if role else None


def is_job(role, org, title):
    """Whether a role is a job title at their own organization: it names the organization, and what is left of it is in the
    title a source gives them. A "customer at Acme" is not: no title says customer."""
    words, name, known = graph.folded_words(role), graph.folded_words(org), set(str(graph.folded_words(title or '')).split())
    if not name or not known or f' {name} ' not in f' {words} ':
        return False
    left = [w for w in f' {words} '.replace(f' {name} ', ' ').split() if len(w) > 2 or w in known]
    return bool(left) and set(left) <= known


def one_tap(view):
    """Whether the page asks Friend, Family or Other: someone the owner is regularly in touch with, only in their personal
    life, whom nobody named."""
    return (not view.get('role') and view.get('side') == 'personal' and not view.get('org') and not view.get('colleague')
            and not view.get('seen_only') and view.get('strength', 0) >= 1)


# To judge it before it goes on for someone

def check(connect, pairs=50, people=200):
    """What the pages would say, for the owner to judge by hand (`assistant raw graph_people_check`), also with the flag
    off; nothing is written. roles: each role a review gave that names their organization, and what the page would show
    in its place (None: the role stays); worked_out: how many without a role would get one; pairs: the people seen
    together, from the closest people on, each pair once."""
    out = {'roles': [], 'worked_out': {}, 'pairs': []}
    with connect() as db:
        rows = db.execute("SELECT * FROM graph_nodes WHERE kind='person' AND strength>=0.5 ORDER BY strength DESC").fetchall()
        for row in rows:
            view = graph.node_view(row)
            if view.get('role') and view.get('org'):
                view['headline'] = graph.headline(db, row['id'])  # as their page reads it
            shown = worked_out(db, view)
            says = shown and ('Colleague' if shown.get('colleague') else f"At {shown['org']} ({shown['role']})")
            if not view.get('role'):
                if says:
                    kind = 'Colleague' if shown.get('colleague') else 'At their organization'
                    out['worked_out'][kind] = out['worked_out'].get(kind, 0) + 1
                continue
            org = view.get('org') and _name(db, view['org'])
            if view.get('role_by') != 'owner' and org and f" {graph.folded_words(org)} " in f" {graph.folded_words(view['role'])} ":
                out['roles'].append({'name': row['name'], 'role': view['role'], 'title': (view.get('profile') or {}).get('title'), 'org': org, 'shows': says or None})
    seen = set()
    for row in rows[:people]:
        with connect() as db:  # one page at a time: never one long read
            for other in page(db, row).get('together', ()):
                if len(out['pairs']) < pairs and (pair := frozenset((row['id'], other['id']))) not in seen:
                    seen.add(pair)
                    out['pairs'].append({'a': row['name'], 'b': other['name'], **{k: other[k] for k in ('days', 'last', 'both_at') if k in other}})
        if len(out['pairs']) >= pairs:
            break
    return out
