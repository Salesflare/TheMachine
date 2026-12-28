"""Measures what the Graph says about people against made-up worlds (JSON files) whose writer didn't know its rules:
python3 people_world.py worlds.json [--wrong]. Prints, per kind of statement, how many were shown, how many are right, and how many
true ones were not shown."""
import collections
import datetime as dt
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
    def __init__(self, world, folder):
        self.w, owner = world, world['owner']
        timeutil.pin(NOW)
        companies = {d for group in world['truth']['companies'] for d in group} | {owner['email'].lower().split('@')[1]}
        for who in world['identities'].values():  # a made-up mail provider is one here too: a domain that is nobody's company
            name, _, domain = str(who.get('email') or '').lower().partition('@')
            if domain and domain not in companies:
                who['email'] = f"{name}.{domain.split('.')[0]}@gmail.com" if 'gmail' not in domain else f'{name}@gmail.com'
        self.owner = owner['email'].lower()
        accounts = [{'id': 'work', 'service': 'gmail', 'email': self.owner, 'boundary': 'work:Home', 'scope': 'work'},
                    {'id': 'phone', 'service': 'whatsapp', 'email': 'WhatsApp', 'boundary': 'personal:', 'scope': 'personal'}]
        self.config = {'accounts': accounts, 'owner_name': owner['name'], 'people_known': True, 'people_doubles': True, 'database': str(Path(folder) / 'events.sqlite')}
        self.store = machine_main.Store(Path(self.config['database']), protect=True)
        self.store.accounts, self.store.config = accounts, self.config
        events = [self.event(n, e) for n, e in enumerate(world['events'])]
        for account in accounts:
            self.store.commit_page(account['id'], {}, [e for e in events if e['account_id'] == account['id']])
        self.build()
        with self.store.connect() as db:  # as a CRM or a contact card says it
            db.executemany("INSERT OR REPLACE INTO person_facts(identifier,field,value,rank,source,seen_at) VALUES(?,'linkedin_url',?,1,'google',?)",
                           [(self.identifier(i), p['linkedin'], timeutil.stamp()) for i, p in world['identities'].items() if p.get('linkedin')])
        self.build()
        with self.store.connect() as db:
            self.before = {node: ids for node, ids in self.people(db).items()}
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
        return 'email:' + who['email'].lower() if who.get('email') else 'wa:' + str(who['whatsapp'])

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
                **({'list-id': '<list.example>', 'list-unsubscribe': '<mailto:off@list.example>'} if e.get('list') else {})}}
        if e['kind'] == 'meeting':
            there = [self.w['identities'][i] for i in e['people'] if i != 'owner']
            return {**out, 'kind': 'calendar.event', 'metadata': {
                'attendees': [{'email': self.owner, 'self': True}, *({'email': p['email'], 'displayName': p.get('name')} for p in there if p.get('email'))],
                **({'recurring_event_id': str(e['series'])} if e.get('series') else {})}}
        mine = e['from'] == 'owner'
        other = next((x['from'] for x in self.w['events'] if x['kind'] == 'chat' and x['chat'] == e['chat'] and x['from'] != 'owner'), None)
        who = self.w['identities'][e['from'] if not mine else other] if not mine or other else {}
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


def main(path, wrong=False):
    total = collections.defaultdict(lambda: [0, 0, 0])
    text = re.sub(r'\.([a-z]{2})\.example', lambda m: '.co.uk' if m[1] == 'co' else '.' + m[1], Path(path).read_text())  # made-up country endings as real ones read
    for n, world in enumerate(json.loads(text)):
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
    main(sys.argv[1], '--wrong' in sys.argv)
