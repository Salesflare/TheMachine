"""Measures what the Graph says about people against made-up worlds (JSON files) whose writer didn't know its rules:
python3 people_world.py worlds.json [--wrong | --one out.json]. Prints, per kind of statement, how many were shown, how many are right, and how many
true ones were not shown. --one: only who the build takes for one person (--careful=on or later: with that flag), kept in out.json to hold two versions of the code against each
other (python3 people_world.py worlds.json --lost before.json after.json)."""
import collections
import datetime as dt
import itertools
import json
import os
import re
import sys
import tempfile
from pathlib import Path

import machine.main as machine_main
import timeutil
from machine.graph import core as graph, doubles, fill, who_knows

NOW = dt.datetime(2026, 12, 20, 23, tzinfo=dt.timezone.utc)


class World:
    def __init__(self, world, folder, one=False, careful=None):
        self.w, owner = world, world['owner']
        timeutil.pin(NOW)
        companies = {d for group in world['truth']['companies'] for d in group} | {owner['email'].lower().split('@')[1]}
        moved = {}
        for who in world['identities'].values():  # a made-up mail provider is one here too: a domain that is nobody's company
            name, _, domain = str(who.get('email') or '').lower().partition('@')
            if domain and domain not in companies:
                was = who['email'].lower()
                who['email'] = moved[was] = f"{name}.{domain.split('.')[0]}@gmail.com" if 'gmail' not in domain else f'{name}@gmail.com'
        for who in (*world['identities'].values(), *world['events']):  # wherever it is written too
            for field in ('text', 'reply_to', 'profile_email'):
                for was, is_ in moved.items() if '@' in (who.get(field) or '') else ():
                    who[field] = re.sub(r'(?i)(?<![\w.+-])' + re.escape(was), is_, who[field])
        self.owner = owner['email'].lower()
        accounts = [{'id': 'work', 'service': 'gmail', 'email': self.owner, 'boundary': 'work:Home', 'scope': 'work'},
                    {'id': 'phone', 'service': 'whatsapp', 'email': 'WhatsApp', 'boundary': 'personal:', 'scope': 'personal'},
                    {'id': 'slack', 'service': 'slack', 'email': self.owner, 'user_id': 'U0OWNER', 'scope': 'work'},
                    {'id': 'linkedin', 'service': 'linkedin', 'email': 'LinkedIn', 'scope': 'work'}]
        self.config = {'accounts': accounts, 'owner_name': owner['name'], 'people_known': True, 'people_doubles': True, 'careful_names': careful == 'on', 'database': str(Path(folder) / 'events.sqlite')}
        self.store = machine_main.Store(Path(self.config['database']), protect=True)
        self.store.accounts, self.store.config = accounts, self.config
        self.chat_with = {x['chat']: x['from'] for x in reversed(world['events']) if x['kind'] == 'chat' and x['from'] != 'owner'}
        events = [self.event(n, e) for n, e in enumerate(world['events'])]
        for account in accounts:
            self.store.commit_page(account['id'], {}, [e for e in events if e['account_id'] == account['id']])
        self.build()
        with self.store.connect() as db:  # as a CRM or a contact card says it
            db.executemany("INSERT OR REPLACE INTO person_facts(identifier,field,value,rank,source,seen_at) VALUES(?,'linkedin_url',?,1,'google',?)",
                           [(self.identifier(i), p['linkedin'], timeutil.stamp()) for i, p in world['identities'].items() if p.get('linkedin')])
            db.executemany("INSERT OR REPLACE INTO person_facts(identifier,field,value,rank,source,seen_at) VALUES(?,'phone',?,1,'google',?)",
                           [(self.identifier(i), str(p['phone']), timeutil.stamp()) for i, p in world['identities'].items() if p.get('phone')])
            db.executemany('INSERT OR REPLACE INTO person_facts(identifier,field,value,rank,source,seen_at) VALUES(?,?,?,1,?,?)',
                           [(self.identifier(i), field, p[field], 'linkedin' if p.get('linkedin_chat') else 'google', timeutil.stamp())
                            for i, p in world['identities'].items() for field in ('location', 'birthday') if p.get(field)])
            db.executemany('INSERT OR REPLACE INTO identity_names(identifier,name,email,checked_at) VALUES(?,?,?,?)',
                           [(self.identifier(i), p.get('name'), (p.get('profile_email') or '').lower() or None, timeutil.stamp())
                            for i, p in world['identities'].items() if p.get('slack')])
        self.build()
        if careful == 'later':  # turned on over a Graph made without it
            self.config['careful_names'] = True
            self.build()
        with self.store.connect() as db:
            self.before = {node: ids for node, ids in self.people(db).items()}
        if one:
            return
        while doubles.step(self.store.connect, self.config, timeutil.stamp()):
            self.build()
        while not fill.some(self.store.connect, self.config, timeutil.stamp(), 5):
            pass
        self.person = {i: tuple(group) for group in world['truth']['people'] for i in group}
        with self.store.connect() as db:
            self.node = {i: graph.resolve(db, self.identifier(i))['id'] for i in world['identities'] if graph.resolve(db, self.identifier(i))}
        self.of = collections.defaultdict(set)
        for i, node in self.node.items():
            self.of[node].add(self.person[i])

    def build(self):
        with self.store.connect() as db:
            graph.build(db, self.config, timeutil.stamp())

    def people(self, db):
        return {r['id']: json.loads(r['info'] or '{}').get('identifiers') or [r['id']] for r in db.execute("SELECT id,info FROM graph_nodes WHERE kind='person'")}

    def identifier(self, i):
        who = self.w['identities'][i]
        return ('email:' + who['email'].lower() if who.get('email') else 'slack:' + who['slack'] if who.get('slack') else 'li:' + who['linkedin_chat']
                if who.get('linkedin_chat') else 'wa:' + str(who['whatsapp']))

    def said(self, i):
        if i == 'owner':
            return f"{self.w['owner']['name']} <{self.owner}>"
        who = self.w['identities'][i]
        return f"\"{who['name']}\" <{who['email']}>" if who.get('name') else who['email']

    def event(self, n, e):
        at = NOW.replace(hour=0) - dt.timedelta(days=e['day']) + dt.timedelta(minutes=min(e.get('minute', 720), 1370), seconds=n % 60)
        out = {'account_id': 'work', 'source_id': f'e{n}', 'occurred_at': at.isoformat(), 'title': 'Plan', 'body': e.get('text') or 'Hello', 'deleted': False}
        if e['kind'] == 'mail':
            return {**out, 'kind': 'gmail.message', 'metadata': {
                'from': self.said(e['from']), 'to': ', '.join(map(self.said, e.get('to') or ())), 'cc': ', '.join(map(self.said, e.get('cc') or ())),
                'thread_id': e.get('thread') or f't{n}', 'message-id': f'<{n}@x>', 'labels': ['SENT'] if e['from'] == 'owner' else ['INBOX'],
                **({'reply-to': self.w['identities'].get(e['reply_to'], {}).get('email') or e['reply_to']} if e.get('reply_to') else {}),
                **({'list-id': '<list.example>', 'list-unsubscribe': '<mailto:off@list.example>'} if e.get('list') else {})}}
        if e['kind'] == 'meeting':
            there = [self.w['identities'][i] for i in dict.fromkeys((*e['people'], *filter(None, [e.get('booked_by')]))) if i in self.w['identities']]
            return {**out, 'kind': 'calendar.event', 'metadata': {
                'attendees': [{'email': self.owner, 'self': True}, *({'email': p['email'], 'displayName': p.get('name')} for p in there if p.get('email'))],
                **({'recurring_event_id': str(e['series'])} if e.get('series') else {})}}
        mine = e['from'] == 'owner'
        other = self.chat_with.get(e['chat'])
        who = self.w['identities'][e['from'] if not mine else other] if not mine or other else {}
        if e.get('app') == 'slack':
            return {**out, 'account_id': 'slack', 'kind': 'slack.message', 'metadata': {
                'conversation_type': 'channel' if e.get('group') else 'dm', 'channel_name': e.get('group') or f"DM {who.get('slack')}", 'channel_id': 'D' + e['chat'],
                'user_id': 'U0OWNER' if mine else who.get('slack')}}
        if e.get('app') == 'linkedin':
            return {**out, 'account_id': 'linkedin', 'kind': 'linkedin.message', 'metadata': {
                'conversation_id': who.get('linkedin_chat'), 'from_me': mine, 'from': 'You' if mine else who.get('name'), 'chat_name': who.get('name'), 'name': who.get('name'),
                **({'headline': said} if not mine and (said := who.get('headline') or who.get('company') and f"{who.get('title') or 'Manager'} at {who['company']}") else {})}}
        number = str(who.get('whatsapp') or '')
        chat = f"{sum(map(ord, e['chat'])):018d}@g.us" if e.get('group') else number + '@s.whatsapp.net'
        return {**out, 'account_id': 'phone', 'kind': 'whatsapp.message', 'metadata': {
            'chat_id': chat, 'chat_name': e.get('group') or who.get('name'), 'from_me': mine, 'from': 'You' if mine else who.get('name'),
            **({} if mine else {'sender_id': number + '@s.whatsapp.net'})}}

    def same(self, node, i):
        return self.person[i] in self.of.get(node, ())

    def statements(self):
        """[(kind, right, text)] of all that the pages say, and [(kind, text)] of what is true and wasn't said."""
        truth, said, missed = self.w['truth'], [], []
        domain_of = {d: tuple(group) for group in truth['companies'] for d in group}
        whose = {self.identifier(i): self.person[i] for i in self.person}
        same = lambda a, b: bool({whose[i] for i in a if i in whose} & {whose[i] for i in b if i in whose})
        company = lambda a, b: domain_of.get(a[4:], a) == domain_of.get(b[4:], b)
        with self.store.connect() as db:
            for node, ids in self.before.items():  # what a build joins by itself, before anything here
                if len({whose[i] for i in ids if i in whose}) > 1:
                    said.append(('joined by the build', False, node))
                elif len(ids) > 1:
                    said.append(('joined by the build', True, node))
            groups = {**{i: ids for ids in self.before.values() for i in ids}}
            for r in db.execute('SELECT a,b,why FROM graph_doubles WHERE merged_at IS NOT NULL'):
                right = company(r['a'], r['b']) if r['a'].startswith('org:') else same(groups.get(r['a'], [r['a']]), groups.get(r['b'], [r['b']]))
                said.append(('merged ' + r['why'], right, f"{r['a']} {r['b']}"))
            for p in doubles.asked(db, 'person'):
                said.append(('asked person', same(groups.get(p['a']['id'], ()), groups.get(p['b']['id'], ())), f"{p['a']['id']} {p['b']['id']}: {p['why']}"))
            for p in doubles.asked(db, 'org'):
                said.append(('asked company', company(p['a']['id'], p['b']['id']), f"{p['a']['id']} {p['b']['id']}: {p['why']}"))
            for group in truth['people']:
                if len(nodes := {self.node.get(i) for i in group} - {None}) > 1:
                    asked = {frozenset((p['a']['id'], p['b']['id'])) for p in doubles.asked(db, 'person')}
                    if not any(len(nodes & pair) == 2 for pair in asked):
                        missed.append(('asked person', ' '.join(sorted(nodes))))
            rows = {r['id']: r for r in db.execute("SELECT * FROM graph_nodes WHERE kind IN ('person','org')")}
            pages = {i: who_knows.page(db, r, graph.node_view(r))['known'] for i, r in rows.items()}
        know = [{self.person[a], self.person[b]} for a, b in truth['know']]
        knows = lambda x, y: any({p, q} in know for p in self.of[x] for q in self.of[y])
        contact = {self.person[i]: v for i, v in truth['contact'].items()}
        for node, page in pages.items():
            name = rows[node]['name']
            for p in page.get('known', ()):
                said.append(('in touch both ways', any(contact.get(x) == 'both' for x in self.of[p['id']]), f"{name}: {p['name']}"))
            if page.get('known'):
                at = domain_of.get(node[4:], (node[4:],))
                best = {self.person[i] for d in at for i in truth['best_at'].get(d, ())}
            if page.get('known') and any(d in truth['best_at'] for d in at):
                said.append(('best there', bool(best & self.of[page['known'][0]['id']]), f"{name}: {page['known'][0]['name']}"))
            for p in page.get('through', ()):
                said.append(('introduce at a company', knows(p['id'], p['with']['id']), f"{name}: {p['name']} with {p['with']['name']}"))
            for p in page.get('introduce', ()):
                right = {self.person[b] for a, all_ in truth['introduce'].items() for b in all_ if self.same(node, a)}
                said.append(('introduce', bool(right & self.of[p['id']]), f"{name}: {p['name']}"))
            if first := page.get('first_through'):
                said.append(('first through', any(self.same(node, a) and self.same(first['id'], b) for a, b in truth['first_through'].items()), f"{name}: {first['name']}"))
        for a, all_ in truth['introduce'].items():
            if all_ and not pages.get(self.node.get(a), {}).get('introduce'):
                missed.append(('introduce', a))
        for a in truth['first_through']:
            if not pages.get(self.node.get(a), {}).get('first_through'):
                missed.append(('first through', a))
        for d, best in truth['best_at'].items():
            if best and d in domain_of and d not in domain_of.get(self.owner.split('@')[1], ()) and not pages.get('org:' + d, {}).get('known'):
                missed.append(('best there', d))
        return said, missed


def worlds(path):
    text = re.sub(r'\.([a-z]{2})\.example', lambda m: '.co.uk' if m[1] == 'co' else '.' + m[1], Path(path).read_text())  # made-up country endings as real ones read
    return json.loads(text)


def one(path, out, wrong=False, careful=None):
    """Who the build makes one person: each pair of identities that is, or should be. careful: careful_names 'on' from the start, or
    turned on 'later'."""
    kept, people, asks = [], 0, collections.Counter()
    for n, world in enumerate(worlds(path)):
        with tempfile.TemporaryDirectory(dir=os.environ.get('WORLD_TMP')) as folder:
            w = World(world, folder, one=True, careful=careful)
            with w.store.connect() as db:
                asks.update('a name alone' if r[0] == doubles.NAME else 'more than a name' for r in db.execute('SELECT why FROM graph_same'))
                asks['shown with people_doubles, no to-dos'] += len(doubles.questions(db, bool(careful)))
        of = {w.identifier(i): (k, i) for k, group in enumerate(world['truth']['people']) for i in group}
        people += len(world['truth']['people'])
        node = {i: node for node, ids in w.before.items() for i in ids if i in of}
        why = {frozenset(pair.split()): text for pair, text in (world['truth'].get('same_why') or {}).items()}
        groups = [[i for i in ids if i in of] for ids in w.before.values()] + [[w.identifier(i) for i in group] for group in world['truth']['people']]
        for a, b in sorted({tuple(sorted(pair, key=lambda i: of[i][1])) for group in groups for pair in itertools.combinations(group, 2)}):
            (one, i), (other, j) = of[a], of[b]
            nodes, true = [node.get(a), node.get(b)], one == other
            joined = None not in nodes and nodes[0] == nodes[1]
            said = why.get(frozenset((i, j)), '')
            trace = 'name only' if said.lower().startswith('only the name') else 'trace' if said else 'not said'
            kept.append({'pair': f'{n} {i} {j}', 'true': true, 'joined': joined, 'trace': trace, 'there': None not in nodes})
            if wrong and joined != true:
                print('wrong' if joined else 'not joined', n, a, b, said)
    Path(out).write_text(json.dumps(kept))
    count = lambda **want: sum(all(k[f] == v for f, v in want.items()) for k in kept)
    print('questions:', dict(asks))
    print(f"wrong joins: {count(true=False)}, {1000 * count(true=False) / people:.2f} per 1,000 people ({people})")
    for trace in ('trace', 'name only', 'not said'):
        print(f"{trace}: {count(true=True, joined=True, trace=trace)} of {count(true=True, trace=trace, there=True)} right joins made")


def lost(before, after):
    """The right joins one version made and the other doesn't, and the wrong ones."""
    was, is_ = ({k['pair']: k for k in json.loads(Path(p).read_text()) if k['joined']} for p in (before, after))
    right = [k for k in was.values() if k['true']]
    gone = collections.Counter(k['trace'] for k in right if k['pair'] not in is_)
    print(f"wrong joins: {len(was) - len(right)} before, {sum(not k['true'] for k in is_.values())} after")
    print(f"right joins: {len(right)} before, {sum(k['true'] for k in is_.values())} after; lost {sum(gone.values())} {dict(gone)}; "
          f"new {sum(k['true'] and k['pair'] not in was for k in is_.values())}")


def main(path, wrong=False):
    total = collections.defaultdict(lambda: [0, 0, 0])
    for n, world in enumerate(worlds(path)):
        with tempfile.TemporaryDirectory(dir=os.environ.get('WORLD_TMP')) as folder:
            said, missed = World(world, folder).statements()
        for kind, right, text in said:
            total[kind][0] += 1
            total[kind][1] += right
            if wrong and not right:
                print(f'world {n}: {kind}: {text}')
        for kind, text in missed:
            total[kind][2] += 1
            if wrong:
                print(f'world {n}: not said: {kind}: {text}')
    for kind, (shown, right, not_said) in sorted(total.items()):
        print(f'{kind}: {right} of {shown} right ({100 * right / max(1, shown):.0f}%), {not_said} true ones not shown')


if __name__ == '__main__':
    if '--lost' in sys.argv:
        lost(*sys.argv[-2:])
    elif '--one' in sys.argv:
        one(sys.argv[1], sys.argv[3], '--wrong' in sys.argv, next((x[10:] for x in sys.argv if x.startswith('--careful=')), None))
    else:
        main(sys.argv[1], '--wrong' in sys.argv)
