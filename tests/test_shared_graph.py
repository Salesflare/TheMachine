"""The Shared Graph (machine/shared_graph/core.py, docs/shared-graph.md): a Work Fleet's Machines share their Work records, timelines
and client threads, sealed Machine to Machine. A fake Network stands in for the control plane, honest or not: it keeps
the sealed blobs until every Machine they were sealed for took them, and can't read, change, replay or forge them. No network, no model."""
import collections
import contextlib
import copy
import datetime as dt
import json
import random
import shutil
import sqlite3
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

from machine.fleet import core as fleet
from machine.graph import core as graph
from machine.fleet import trust as ft
from machine import message_seal
from machine.fleet import network_crypto as nc
from machine.shared_graph import core as sg
from machine.shared_graph import kept as sg_kept
from machine.shared_graph import logos as sgl
from kept_connections import kept_connections
from machine.sources import enrichment
from machine.app import recap_week
import machine.main as machine_main
import machine.store.profile as machine_store_profile
import timeutil
import uuid
from seams import flag_off  # noqa: E402

FLEET = 'fl_' + '3' * 16
BODY = 'The renewal quote for 40 seats is attached, valid until Friday.'
HEALTH = 'I will be out for surgery next week, please keep this between us.'
INTERNAL = 'Can you cover my Tuesday standup?'
PERSONAL = 'Dinner at ours on Saturday?'
DEAL = 'Our offer values the company at twelve million.'


def ago(days, hours=0):
    return (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days, hours=hours)).isoformat(timespec='seconds')


# These reviews end without a word on each message: review_who_next has its own tests (test_review_no_todo.py)
setUpModule, tearDownModule = flag_off('review_who_next')


class FakeNetwork:
    """Membership, roles, public keys and trust statements, as the control plane keeps them, and the Network's mailbox:
    sealed blobs, with a wrap per recipient, paged by the wraps' own sequence, each gone once its Machine took it."""
    def __init__(self):
        self.people = {'own1': ('Olive', 'owner'), 'adm2': ('Ada', 'admin'), 'mem3': ('Mo', 'member')}
        self.keys, self.trust, self.calls, self.blobs, self.wraps = {}, [], [], {}, []
        self.extra_members, self.gone = [], set()

    def held(self):
        """The blobs the mailbox still holds: those with a wrap nobody took yet."""
        return {w[0] for n, w in enumerate(self.wraps, 1) if n not in self.gone}

    def expire(self, member):
        """30 days on: what waited for this Machine is gone from the mailbox."""
        self.gone |= {n for n, w in enumerate(self.wraps, 1) if w[1] == member}

    def directory(self, me):
        if me not in self.people:
            return {'fleets': []}
        members = [{'member_id': m, 'name': n, 'label': n, 'role': r, 'account_email': m + '@acme.example', 'emails': [m + '@acme.example'],
                    'keys': self.keys.get(m), **({'me': True} if m == me else {})} for m, (n, r) in self.people.items()]
        group = {'id': FLEET, 'kind': 'work', 'name': 'Acme', 'asks': ['relationships'], 'trust': copy.deepcopy(self.trust),
                 'members': members + copy.deepcopy(self.extra_members), 'shared': [],
                 **({'security': {'level': self.level}} if getattr(self, 'level', None) else {})}
        return {'fleets': [group]}

    def graph_get(self, me, after):
        items = []
        for wseq, (blob_id, to, wrap, by) in enumerate(self.wraps, 1):
            if wseq > after and to == me and wseq not in self.gone:
                b = self.blobs[blob_id]
                items.append({'cursor': wseq, 'header': copy.deepcopy(b['header']), 'ct': b['ct'], 'sig': b['sig'], 'wrap': wrap, 'by': by})
        return {'items': items[:50], 'more': len(items) > 50}


class FakeRelay:
    def __init__(self, net, me):
        self.net, self.me = net, me

    def call(self, method, path, body=None, timeout=40):
        route = path.split('?')[0]
        self.net.calls.append((self.me, method, route, copy.deepcopy(body)))
        if self.me not in self.net.people and route not in ('/directory', '/me', '/keys'):
            raise ValueError('not in a Fleet')
        if route == '/directory':
            return self.net.directory(self.me)
        if route == '/keys':
            self.net.keys[self.me] = dict(body)
            return {'ok': True}
        if route == '/trust':
            self.net.trust.append(body['item'])
            return {'ok': True}
        if route == '/graph' and method == 'POST':
            if body['op'] == 'put':
                blob = body['blob']
                header = blob['header']
                assert header['from'] == self.me  # the control plane checks the publisher is who calls
                for n, w in enumerate(self.net.wraps, 1):  # as the control plane: a new snapshot or tag replaces what wasn't taken
                    old = self.net.blobs[w[0]]['header']
                    if n in self.net.gone or old['from'] != self.me:
                        continue
                    if header['kind'] == 'snapshot' and old['kind'] in ('snapshot', 'delta') and (
                            not header.get('only') or (old.get('only') and old.get('tag') == header.get('tag'))):
                        self.net.gone.add(n)  # the team's snapshot ends every chain; a chain's own only its own
                    elif header['kind'] in ('mail', 'file', 'ask', 'want') and old['kind'] == header['kind'] and old.get('tag') == header.get('tag'):
                        self.net.gone.add(n)
                self.net.blobs[header['id']] = {k: blob[k] for k in ('header', 'ct', 'sig')}
                for to, wrap in blob['wraps'].items():
                    if to in self.net.people:  # only members of the Fleet
                        self.net.wraps.append((header['id'], to, wrap, self.me))
            elif body['op'] == 'relay':  # passed on as its publisher signed it, a key sealed again for who missed it
                blob = body['blob']
                header = blob['header']
                assert header['kind'] in ('snapshot', 'delta', 'mail', 'file')
                if header.get('only') and set(body['wraps']) - set(header['to']):
                    raise ValueError('shared by name: only to the members it was sealed for')  # the control plane refuses it
                self.net.blobs.setdefault(header['id'], {k: blob[k] for k in ('header', 'ct', 'sig')})
                waiting = {w[1] for n, w in enumerate(self.net.wraps, 1) if w[0] == header['id'] and n not in self.net.gone}
                for to, wrap in body['wraps'].items():
                    if to in self.net.people and to != self.me and to not in waiting:
                        self.net.wraps.append((header['id'], to, wrap, self.me))
            elif body['op'] == 'ack':
                ids = set(body['ids'])
                self.net.gone |= {n for n, w in enumerate(self.net.wraps, 1) if w[1] == self.me and w[0] in ids}
            return {'ok': True}
        if route == '/graph':
            after = int(path.split('after=')[1].split('&')[0])
            return self.net.graph_get(self.me, after)
        if route == '/inbox':
            return {'asks': [], 'answers': [], 'ack': True}
        return {'ok': True}


def mail(account, n, sender, to, title, body, days, thread, cc=''):
    return {'account_id': account, 'source_id': f'{account}-{n}', 'kind': 'gmail.message', 'occurred_at': ago(days), 'title': title, 'body': body,
            'deleted': False, 'metadata': {'from': sender, 'to': to, 'cc': cc, 'labels': ['INBOX'], 'message-id': f'<{account}{n}@x>', 'thread_id': thread}}


class SharedGraph(unittest.TestCase):
    PROTECT = None  # Sealed (below) runs the rules that read the messages themselves on a store with message protection on

    def machine(self, me, device='', kept=None):
        """A Machine of the made-up Fleet. kept: its Store's state when its database was copied (setUp): the Store opens
        that copy as it was, without its schema checks and migrations again, which took a third of each test."""
        root = Path(self.temp.name) / (me + device)
        root.mkdir(parents=True, exist_ok=True)
        email = me + '@acme.example'
        config = {'database': str(root / 'events.sqlite'), 'network_keys': str(root / 'network-keys.json'), 'credentials': {},
                  'fleet': {'url': 'https://cp.example/api/fleet'},
                  'accounts': [{'id': 'work', 'email': email, 'service': 'gmail', 'boundary': 'work:Acme'},
                               {'id': 'home', 'email': me + '@home.example', 'service': 'gmail', 'boundary': 'personal:Home'}]}
        if kept is None:
            store = machine_main.Store(root / 'events.sqlite', protect=self.PROTECT)
        else:
            store = object.__new__(machine_main.Store)
            store.__dict__.update(kept, path=root / 'events.sqlite')
            if store.sealer:  # the copy's own key file (the same key)
                store.sealer = message_seal.Sealer(message_seal.load_key(store.path))
        box = fleet.Fleet(kept_connections(store, self.addCleanup), config, lambda: 'token', relay=FakeRelay(self.net, me))
        box.member_id, box.store, box.email = me, store, email
        return box

    # The three Machines as setUp leaves them, kept once per variant of it and copied for every test: getting there
    # takes hundreds of key wraps and nine Graph rounds, which made this file take ten minutes.
    _ready = {}

    @classmethod
    def setUpClass(cls):
        cls._kept = tempfile.TemporaryDirectory(); cls.addClassCleanup(cls._kept.cleanup)
        cls._ready = {}

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        variant = (self._testMethodName.startswith('test_sharing_is_off_until'), self._testMethodName.startswith('test_the_first_share'))
        if variant in self._ready:
            folder, net, last, stores = self._ready[variant]
            shutil.copytree(folder, self.temp.name, dirs_exist_ok=True)
            self.net = copy.deepcopy(net)
            self.own, self.adm, self.mem = (self.machine(me, kept=stores[me]) for me in ('own1', 'adm2', 'mem3'))
            self.boxes = [self.own, self.adm, self.mem]
            for box in self.boxes:
                box.last = copy.deepcopy(last[box.member_id])
            hold = sg.HOLD; sg.HOLD = 0; self.addCleanup(setattr, sg, 'HOLD', hold)
            return
        self._set_up()
        for box in self.boxes:
            box.connect.close()  # all written to the database files before they are copied
        folder = Path(self._kept.name) / str(len(self._ready))
        shutil.copytree(self.temp.name, folder)
        self._ready[variant] = (folder, copy.deepcopy(self.net), {box.member_id: copy.deepcopy(box.last) for box in self.boxes},
                                {box.member_id: {k: v for k, v in vars(box.store).items() if k not in ('path', 'sealer')} | {'sealer': box.store.sealer}
                                 for box in self.boxes})

    def _set_up(self):
        self.net = FakeNetwork()
        self.own, self.adm, self.mem = self.machine('own1'), self.machine('adm2'), self.machine('mem3')
        self.boxes = [self.own, self.adm, self.mem]
        self.rounds()
        self.ok(self.own, 'admin', 'Ada')  # the owner's OK: Ada is an admin
        self.rounds()
        self.ok(self.adm, 'member', 'Mo')  # an admin's OK: Mo's Machine gets the team's Graph
        hold = sg.HOLD; sg.HOLD = 0; self.addCleanup(setattr, sg, 'HOLD', hold)  # its own test below
        if not self._testMethodName.startswith('test_sharing_is_off_until'):
            self.own.graph_pause(FLEET, False)  # an admin turned the team's Graph on (off by default: experimental)
        for box in self.boxes:
            if not self._testMethodName.startswith('test_the_first_share'):
                box.set_meta('graph_start:' + FLEET, {'shown': timeutil.now(), 'started': timeutil.now()})  # the owners looked it over
        self.rounds()

    def rounds(self, n=2):
        for _ in range(n):
            for box in self.boxes:
                box.directory(refresh=True)
                box.shared_round()
                box.graph_round(force=True)

    def ok(self, box, kind, name):
        prompt = next(p for p in box._prompts() if p['kind'] == kind and p['name'] == name)
        return box.share_ok(prompt['id'], 'yes')

    def add(self, box, *events):
        for e in events:
            box.store.commit_page(e['account_id'], {}, [e])
        with box.store.connect() as db:
            db.isolation_level = None
            graph.build(db, box.config, timeutil.now())

    def event_id(self, box, source_id):
        with box.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (source_id,)).fetchone()[0]

    def judge(self, box, *calls):
        with box.store.connect() as db:
            sg.judge(db, [{'event_id': self.event_id(box, s), 'share': v, 'line': line} for s, v, line in calls])

    def team(self, box, table='team_records'):
        with box.store.connect() as db:
            sg.ensure(db)
            return [dict(r) for r in db.execute(f'SELECT * FROM {table}')]

    def olive_mail(self):
        """Olive's Machine: a client thread, a sensitive one with the same client, one with only colleagues, and her
        personal account."""
        self.add(self.own,
                 mail('work', 1, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Renewal quote', BODY, 3, 't-renewal'),
                 mail('work', 2, 'Olive <own1@acme.example>', 'lee@client.example', 'Re: Renewal quote', 'Thanks, Lee. Checking with finance.', 2, 't-renewal'),
                 mail('work', 3, 'Lee Park <lee@client.example>', 'own1@acme.example', 'A personal note', HEALTH, 2, 't-health'),
                 mail('work', 4, 'Ada <adm2@acme.example>', 'own1@acme.example', 'Standup', INTERNAL, 1, 't-standup'),
                 mail('home', 5, 'Sam Friend <sam@friends.example>', 'own1@home.example', 'Saturday', PERSONAL, 1, 't-dinner'))
        self.judge(self.own, ('work-1', 'client', 'Lee asked for the renewal quote'), ('work-3', 'sensitive', 'Lee wrote about something private'),
                   ('work-4', 'internal', 'Ada asked about the standup'))

    # -- the whole way
    def test_client_thread_reaches_teammates_and_the_network_reads_none_of_it(self):
        self.olive_mail()
        self.rounds()
        for box in (self.adm, self.mem):
            people = [json.loads(r['body']) for r in self.team(box) if r['kind'] == 'person']
            self.assertEqual([p['name'] for p in people], ['Lee Park'])
            self.assertIn('Lee asked for the renewal quote', [x['line'] for x in people[0]['timeline']])
            threads = [json.loads(r['body']) for r in self.team(box, 'team_mail')]
            full = next(t for t in threads if not t.get('private'))
            self.assertEqual(full['subject'], 'Renewal quote')
            self.assertEqual(full['messages'][0]['body'], BODY)
        sent = json.dumps(self.net.calls) + json.dumps(self.net.blobs)
        for text in (BODY, 'Lee Park', 'lee@client.example', 'client.example', 'Renewal quote', 'renewal', HEALTH):
            self.assertNotIn(text, sent)  # every call and all the Network held: sealed

    def test_a_client_meeting_on_no_board_reaches_teammates_as_a_timeline_line(self):
        """A meeting's guests are in its organizer and attendees, not in from, to or cc. One with a client, on no board,
        that the review called client goes like a client email: its line on the client's Timeline (never the meeting
        itself). One with someone kept private, only colleagues, or called sensitive stays. One the review never
        judged waits for the history pass, which now gets it with its guests."""
        self.olive_mail()
        self.own.config['accounts'] += [{'id': 'cal', 'email': 'own1@acme.example', 'service': 'calendar', 'boundary': 'work:Acme'}]
        meet = lambda n, title, *guests: {
            'account_id': 'cal', 'source_id': f'cal-{n}', 'kind': 'calendar.event', 'occurred_at': ago(1, n), 'title': title, 'body': 'Agenda', 'deleted': False,
            'metadata': {'organizer': {'email': 'own1@acme.example'}, 'attendees': [{'email': 'own1@acme.example'}, *({'email': g} for g in guests)],
                         'end_at': ago(1, n)}}
        cancelled, declined = meet(6, 'Called off', 'lee@client.example'), meet(7, 'Said no', 'lee@client.example')
        cancelled['metadata']['status'] = 'cancelled'
        declined['metadata']['attendees'][0].update({'self': True, 'responseStatus': 'declined'})
        self.add(self.own, meet(1, 'Renewal walkthrough', 'lee@client.example'), meet(2, 'Intro with Vera', 'lee@client.example', 'vera@secret.example'),
                 meet(3, 'Team sync', 'adm2@acme.example'), meet(4, 'Price talk', 'lee@client.example'), meet(5, 'Follow-up call', 'lee@client.example'),
                 cancelled, declined, meet(8, 'Room sync', 'adm2@acme.example', 'conference-room-3@buildingco.onmicrosoft.com'))
        with self.own.store.connect() as db:
            sg.keep_private(db, 'email:vera@secret.example')
        self.judge(self.own, ('cal-1', 'client', 'Olive walked Lee through the renewal'), ('cal-2', 'client', 'Olive met Lee and Vera'),
                   ('cal-3', 'client', 'Olive and Ada synced'), ('cal-4', 'sensitive', 'Olive and Lee talked price'),
                   ('cal-6', 'client', 'Olive and Lee called it off'), ('cal-7', 'client', 'Olive skipped Lee'), ('cal-8', 'client', 'Olive and Ada in a room'))
        with self.own.store.connect() as db:
            scope = sg.Scope(db, ['work', 'cal'], {'acme.example'}, {'own1@acme.example'})
            row = lambda source: {**dict(db.execute('SELECT * FROM events WHERE source_id=?', (source,)).fetchone()),
                                  'metadata': json.loads(db.execute('SELECT metadata FROM events WHERE source_id=?', (source,)).fetchone()[0])}
            views = {s: sg.visibility(db, scope, row(s)) for s in ('cal-1', 'cal-2', 'cal-3', 'cal-4', 'cal-5', 'cal-6', 'cal-7', 'cal-8')}
            self.assertEqual(views, {'cal-1': 'team', 'cal-2': 'private', 'cal-3': 'internal', 'cal-4': 'sensitive', 'cal-5': 'pending',
                                     'cal-6': 'other', 'cal-7': 'other', 'cal-8': 'internal'})  # called off, said no to, a room is no client
            self.assertEqual(scope.company(row('cal-1')['metadata']), 'Client')  # its label says who it is with
            waiting = [x for x in sg.unjudged(db, scope, 20) if x['event_id'] == row('cal-5')['id']]
            self.assertEqual(len(waiting), 1)  # the history pass judges it, with who was on it
            self.assertIn('lee@client.example', waiting[0]['to'])
            self.assertEqual(waiting[0]['with'], 'Lee')
        self.rounds()
        for box in (self.adm, self.mem):
            lee = next(json.loads(r['body']) for r in self.team(box) if r['kind'] == 'person' and json.loads(r['body'])['name'] == 'Lee Park')
            lines = {x['line'] for x in lee['timeline']}
            self.assertIn('Olive walked Lee through the renewal', lines)
            self.assertFalse(lines & {'Olive met Lee and Vera', 'Olive and Ada synced', 'Olive and Lee talked price', 'Olive and Lee called it off',
                                      'Olive skipped Lee', 'Olive and Ada in a room'})
            sent = self.received(box)
            self.assertNotIn('Renewal walkthrough', sent)  # the meeting itself stays: only its line goes
            self.assertNotIn('Agenda', sent)
        # Nothing said in it is drawn on for the team either: no promise of it in a meeting-context answer (nor brief
        # facts or learnings, which read the same gate), unlike a client email's
        with self.own.store.connect() as db:
            gate, stamp = self.own.team_gate(db, FLEET), timeutil.now()
            ev = lambda s: dict(db.execute('SELECT id,account_id,kind,metadata FROM events WHERE source_id=?', (s,)).fetchone())
            self.assertEqual((gate(ev('work-1')), gate(ev('cal-1'))), (True, False))
            for s in ('cal-1', 'work-1'):
                db.execute("INSERT INTO promises(direction,who,what,check_at,event_id,account_id,status,created_at,updated_at) VALUES('mine','Lee',?,?,?,?,'open',?,?)",
                           (f'Promise in {s}', stamp, ev(s)['id'], ev(s)['account_id'], stamp, stamp))
                db.execute('INSERT OR REPLACE INTO graph_events(node_id,event_id,at,probable) VALUES(?,?,?,0)', ('email:lee@client.example', ev(s)['id'], stamp))
            opened = fleet._shared_promises(db, 'email:lee@client.example', ['work', 'cal'], gate)
            self.assertEqual([p['what'] for p in opened['you_promised']], ['Promise in work-1'])

    def test_a_project_on_no_board_takes_nothing_from_a_client_meeting_that_goes_as_its_line_only(self):
        """A client meeting on no board goes as its line on the person's Timeline only. It never makes a project on no
        board go, nor gives one that goes through mail its next step, stage reason, to-dos or moves."""
        self.olive_mail()
        self.own.config['accounts'] += [{'id': 'cal', 'email': 'own1@acme.example', 'service': 'calendar', 'boundary': 'work:Acme'}]
        self.add(self.own, {'account_id': 'cal', 'source_id': 'cal-1', 'kind': 'calendar.event', 'occurred_at': ago(1), 'title': 'Evaluation call',
                            'body': 'Agenda', 'deleted': False, 'metadata': {'organizer': {'email': 'own1@acme.example'},
                                                                             'attendees': [{'email': 'lee@client.example'}], 'end_at': ago(1)}})
        self.judge(self.own, ('cal-1', 'client', 'Olive walked Lee through the evaluation'))
        meeting, stamp = self.event_id(self.own, 'cal-1'), timeutil.now()
        with self.own.store.connect() as db:
            for name, sources in (('Evaluation: Lee', ['cal-1']), ('Renewal: Lee', ['cal-1', 'work-1'])):
                pid = graph.label(db, [self.event_id(self.own, s) for s in sources], name, 'review', stamp)
                db.execute('UPDATE projects SET next_step=?,next_step_event_id=?,stage_reason=?,stage_event_id=? WHERE id=?',
                           (f'Send the order form for {name}', meeting, f'Lee liked the demo of {name}', meeting, pid))
                db.execute("INSERT INTO project_moves(project_id,stage,reason,event_id,source,at,created_at) VALUES(?,'Talks',?,?,'review',?,?)",
                           (pid, f'Lee wants a trial of {name}', meeting, stamp, stamp))
                db.execute('INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at,project) VALUES(?,?,?,?,?,?,?,?,?)',
                           (f'c{pid}', f'c{pid}', f'Book the trial for {name}', '', json.dumps([meeting]), '["cal"]', 'pending', stamp, name))
        with self.own.store.connect() as db:
            db.isolation_level = None
            graph.build(db, self.own.config, stamp)
        self.rounds()
        for box in (self.adm, self.mem):
            projects, sent = self.projects_of(box), self.received(box) + json.dumps(self.team(box))
            self.assertNotIn('Evaluation: Lee', projects)  # by the meeting alone it never goes
            self.assertIn('Renewal: Lee', projects)  # its client email makes it go
            self.assertEqual((projects['Renewal: Lee'].get('next'), projects['Renewal: Lee'].get('why')), (None, None))
            for text in ('order form', 'liked the demo', 'wants a trial', 'Book the trial'):
                self.assertNotIn(text, sent)
            lee = next(json.loads(r['body']) for r in self.team(box) if r['kind'] == 'person' and json.loads(r['body'])['name'] == 'Lee Park')
            self.assertIn('Olive walked Lee through the evaluation', {x['line'] for x in lee['timeline']})  # its line still goes
        with self.own.store.connect() as db:  # nor does a hand-off offer it as the team's context
            rows = [dict(r) for r in db.execute('SELECT id,account_id,kind,title,metadata FROM events WHERE id=?', (meeting,))]
            self.assertEqual(self.own.thread_labels(db, rows)[meeting].get('line_only'), True)

    def test_a_to_do_moved_to_personal_leaves_its_projects_timeline_at_the_team(self):
        """A shared project's Timeline has its to-dos' titles. A Personal one's never (docs/help/cards.md), and one
        moved there later is taken back, also when the client email it came from stays shared."""
        self.olive_mail()
        stamp = timeutil.now()
        with self.own.store.connect() as db:
            graph.label(db, [self.event_id(self.own, 'work-1')], 'Renewal: Lee', 'review', stamp)
            for card, title, area in (('c1', 'Send Lee the quote', None), ('c2', 'Bring Lee the borrowed tent', 'personal')):
                db.execute('INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at,project,area) VALUES(?,?,?,?,?,?,?,?,?,?)',
                           (card, card, title, '', json.dumps([self.event_id(self.own, 'work-1')]), '["work"]', 'pending', stamp, 'Renewal: Lee', area))
        with self.own.store.connect() as db:
            db.isolation_level = None
            graph.build(db, self.own.config, stamp)
        self.rounds()
        lines = lambda box: {x['line'] for x in self.projects_of(box)['Renewal: Lee']['timeline']}
        for box in (self.adm, self.mem):
            self.assertIn('To-do: Send Lee the quote', lines(box))
            self.assertNotIn('borrowed tent', json.dumps(self.team(box)))
        with self.own.store.connect() as db:
            db.execute("UPDATE suggestions SET area='personal',account_ids='[\"home\"]' WHERE id='c1'")  # Area, Personal (Store.move_card)
        self.rounds()
        for box in (self.adm, self.mem):
            self.assertIn('Lee asked for the renewal quote', lines(box))  # the client email stays
            self.assertNotIn('Send Lee the quote', json.dumps(self.team(box)))

    def test_a_client_meeting_on_no_board_without_a_line_never_goes_as_its_title_to_someone_a_board_was_shared_with(self):
        """A board shared by name gives that teammate its items' titles as lines. A client meeting on no board is no
        item of it: without a review line nothing of it goes to them, not even "Meeting: <title>"."""
        self.olive_mail()
        self.own.config['accounts'] += [{'id': 'cal', 'email': 'own1@acme.example', 'service': 'calendar', 'boundary': 'work:Acme'}]
        self.add(self.own, {'account_id': 'cal', 'source_id': 'cal-1', 'kind': 'calendar.event', 'occurred_at': ago(1), 'title': 'Pricing walkthrough',
                            'body': 'Agenda', 'deleted': False, 'metadata': {'organizer': {'email': 'own1@acme.example'},
                                                                             'attendees': [{'email': 'lee@client.example'}], 'end_at': ago(1)}})
        self.judge(self.own, ('cal-1', 'client', ''))
        board = self.board(self.own, 'Hiring', 'only_you', {'Hire: Ada': ['work-4']})
        self.own.graph_board_share(board, [{'fleet': FLEET, 'member': 'mem3'}])
        self.rounds()
        for box in (self.adm, self.mem):
            self.assertNotIn('Pricing walkthrough', self.received(box) + json.dumps(self.team(box)))

    def brief(self, box):
        with box.store.connect() as db:
            return box.compute(db, 'brief', {'since': ago(30)[:10]}, False, FLEET)

    def personal_and_client(self):
        """A client thread and a personal one in the same work account, both with people Olive writes back to."""
        self.add(self.own,
                 mail('work', 21, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Renewal quote', BODY, 3, 't-c'),
                 mail('work', 22, 'Olive <own1@acme.example>', 'lee@client.example', 'Re: Renewal quote', 'Checking.', 2, 't-c'),
                 mail('work', 23, 'Kai Moss <kai@pal.example>', 'own1@acme.example', 'Your daughter', 'Congrats on the graduation!', 3, 't-p'),
                 mail('work', 24, 'Olive <own1@acme.example>', 'kai@pal.example', 'Re: Your daughter', 'Thank you!', 2, 't-p'))
        self.judge(self.own, ('work-21', 'client', 'Lee asked for the quote'), ('work-23', 'personal', 'Kai wrote'))

    def test_a_brief_answer_holds_only_what_the_team_graph_shares_never_a_personal_thread(self):
        # Brief facts in a Work Fleet follow the Team Graph's sharing: the client thread counts, the personal one in the
        # same work account never does, and the ask is answered by itself (no approval card).
        self.personal_and_client()
        facts = self.brief(self.own)
        self.assertIn('client.example', [x['domain'] for x in facts['touched']])
        self.assertNotIn('pal.example', json.dumps(facts))
        with self.own.connect() as db:
            self.assertEqual(self.own.rule(db, FLEET, 'adm2', 'brief')[0], 'always')
        self.own.set_rule(FLEET, fleet.ALL, 'brief', 'never')  # Share my brief facts with the team: off
        with self.own.connect() as db:
            self.assertEqual(self.own.rule(db, FLEET, 'adm2', 'brief')[0], 'never')

    def test_brief_facts_and_answers_stop_once_an_admin_agreed_this_member_stops_sharing(self):
        self.personal_and_client()
        self.rounds()
        self.own.graph_optout(FLEET, True)
        self.rounds()
        self.assertTrue(self.brief(self.own)['touched'])  # asked: on until an admin agrees, as the shared Graph
        self.ok(self.adm, 'optout', 'Olive')
        self.own.directory(refresh=True)  # the very next answer, before a round of its own
        facts = self.brief(self.own)
        self.assertEqual((facts['touched'], facts['unanswered'], facts['replied'], facts['meetings'], facts['quiet']), ([], [], [], [], []))
        self.assertEqual(self.teammate_asks(self.own, 'client.example', 'q-off'), ('waiting', None))  # its owner is asked, nothing by itself
        self.own.graph_optout(FLEET, False)
        self.assertTrue(self.brief(self.own)['touched'])

    def test_brief_facts_wait_for_the_hour_a_new_client_thread_is_held(self):
        self.personal_and_client()
        with patch.object(sg, 'HOLD', 3600):
            self.assertEqual(self.brief(self.own)['touched'], [])
        self.assertEqual([x['domain'] for x in self.brief(self.own)['touched']], ['client.example'])

    def test_sharing_is_off_until_an_admin_turns_it_on_and_brief_facts_hold_nothing_meanwhile(self):
        self.personal_and_client()
        facts = self.brief(self.own)
        self.assertEqual((facts['touched'], facts['unanswered'], facts['meetings'], facts['quiet']), ([], [], [], []))

    def test_personal_never_shared_not_even_that_it_exists(self):
        self.olive_mail()
        self.rounds()
        received = json.dumps(self.team(self.mem) + self.team(self.mem, 'team_mail'))
        for text in ('Sam', 'friends.example', 'Saturday', PERSONAL):
            self.assertNotIn(text, received)
        with self.own.store.connect() as db:
            labels = self.own.thread_labels(db, [dict(r) for r in db.execute('SELECT * FROM events')])
            self.assertNotIn(self.event_id(self.own, 'home-5'), labels)  # no label at all on a personal account

    def test_labels_read_only_their_own_threads_for_automated_mail_and_say_the_same(self):
        """A person's page labels its threads Team or Only you: whether a thread is automated mail is read from that
        thread's own messages, never from every mail message (seconds per page on a real mailbox), with the same labels."""
        self.olive_mail()
        receipt = mail('work', 80, 'Tool Co <hello@toolco.example>', 'own1@acme.example', 'Your receipt', 'Receipt 99, paid.', 1, 't-r')
        receipt['metadata']['labels'] = ['CATEGORY_UPDATES', 'INBOX']
        self.add(self.own, receipt, mail('work', 81, 'Site Audit <no-reply@audit.example>', 'own1@acme.example', 'Audit', 'Broken links.', 1, 't-audit'),
                 mail('work', 82, 'Olive <own1@acme.example>', 'no-reply@audit.example', 'Re: Audit', 'Thanks.', 0, 't-audit'),  # answered: not automated
                 mail('work', 83, 'Alerts <alerts@bank.example>', 'own1@acme.example', 'Alert', 'Login.', 1, None))  # no thread id
        self.judge(self.own, ('work-80', 'client', 'A receipt'), ('work-81', 'client', 'An audit'), ('work-83', 'client', 'An alert'))
        full_set = sg.Scope.automated.fget

        def never_all(scope):
            if scope._automated is None:
                raise AssertionError('read every mail message')
            return full_set(scope)
        with self.own.store.connect() as db:
            rows = [dict(r) for r in db.execute('SELECT * FROM events')]
            with patch.object(sg.Scope, 'automated', property(never_all)):
                fast = self.own.thread_labels(db, rows)
                one = self.own.thread_labels(db, [r for r in rows if r['source_id'] == 'work-80'])
            with patch.object(sg.Scope, 'automated_only', lambda scope, threads: None):  # every mail message, as before
                before = self.own.thread_labels(db, rows)
        self.assertEqual(fast, before)
        receipt_id = self.event_id(self.own, 'work-80')
        self.assertEqual(one, {receipt_id: before[receipt_id]})
        self.assertEqual(before[receipt_id]['why'], 'Only you: not a client conversation')  # automated mail, by rule
        self.assertNotEqual(before[self.event_id(self.own, 'work-81')]['view'], 'other')  # answered by the owner

    def test_held_back_reads_only_this_weeks_threads_for_automated_mail_and_says_the_same(self):
        """The Team tab's held-back list asks whether this week's threads are automated mail from their own messages,
        never from every mail message (seconds on each load of a real mailbox), with the same list."""
        self.olive_mail()
        self.add(self.own, mail('work', 90, 'Bo Hale <bo@buyer.example>', 'own1@acme.example', 'Acquisition terms', 'Term sheet attached.', 1, 't-deal'),
                 mail('work', 91, 'Alerts <no-reply@bank.example>', 'own1@acme.example', 'Wire alert', 'A wire went out.', 1, 't-wire'),
                 mail('work', 92, 'Bo Hale <bo@buyer.example>', 'own1@acme.example', 'Old terms', 'Last year.', 30, 't-old'))
        self.judge(self.own, ('work-90', 'sensitive', 'Bo sent terms'), ('work-91', 'sensitive', 'A wire'), ('work-92', 'sensitive', 'Old terms'))
        full_set = sg.Scope.automated.fget

        def never_all(scope):
            if scope._automated is None:
                raise AssertionError('read every mail message')
            return full_set(scope)
        with self.own.store.connect() as db:
            with patch.object(sg.Scope, 'automated', property(never_all)):
                fast = self.own.held_back(db)
            with patch.object(sg.Scope, 'automated_only', lambda scope, threads: None):  # every mail message, as before
                before = self.own.held_back(db)
        self.assertEqual(fast, before)
        titles = [h['title'] for h in fast]
        self.assertIn('Acquisition terms', titles)
        self.assertNotIn('Wire alert', titles)  # automated mail
        self.assertNotIn('Old terms', titles)  # not this week

    def test_held_back_opens_a_message_once_and_follows_every_change(self):
        """It opened and read every message of the week on each load, to list a few of them."""
        from machine.shared_graph import kept
        kept._THREADS.clear()
        self.olive_mail()
        self.add(self.own, mail('work', 90, 'Bo Hale <bo@buyer.example>', 'own1@acme.example', 'Acquisition terms', 'Term sheet attached.', 1, 't-deal'))

        def held():
            with self.own.store.connect() as db, patch.object(kept, 'thread_of', wraps=kept.thread_of) as opened:
                now = self.own.held_back(db)
                again = opened.call_count
                kept_before, calls = dict(kept._THREADS), kept._THREADS
                calls.clear()
                self.assertEqual(self.own.held_back(db), now)  # the same as from nothing
                calls.clear()
                calls.update(kept_before)
            return [h['title'] for h in now], again
        before, first = held()
        self.assertGreater(first, 3)
        self.assertNotIn('Acquisition terms', before)
        self.assertEqual(held(), (before, 0))
        self.judge(self.own, ('work-90', 'sensitive', 'Bo sent terms'))  # a call is no change to the messages
        self.assertEqual(held(), (['Acquisition terms', *before], 0))
        self.add(self.own, mail('work', 93, 'Bo Hale <bo@buyer.example>', 'own1@acme.example', 'Re: Acquisition terms', 'Signed.', 0, 't-deal'))
        self.assertEqual(held(), (['Re: Acquisition terms', *before], 1))  # only the new one
        with self.own.store.connect() as db:  # one moves to another thread
            m = json.loads(db.execute("SELECT metadata FROM events WHERE source_id='work-93'").fetchone()[0])
            db.execute("UPDATE events SET metadata=? WHERE source_id='work-93'", (json.dumps({**m, 'thread_id': 't-else'}),))
        self.assertEqual(held(), (['Acquisition terms', *before], 1))
        with self.own.store.connect() as db:
            db.execute("UPDATE events SET deleted=1 WHERE source_id='work-90'")
        self.assertEqual(held(), (before, 0))

    def test_a_personal_thread_in_a_work_account_never_goes_not_by_hand_nor_a_later_review(self):
        self.add(self.own, mail('work', 6, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Your daughter', 'Congrats on the graduation!', 1, 't-p'))
        self.judge(self.own, ('work-6', 'personal', 'Lee wrote'))
        self.rounds()
        self.assertEqual(self.team(self.mem, 'team_mail'), [])
        with self.own.store.connect() as db:
            with self.assertRaisesRegex(ValueError, 'Personal'):
                sg.set_hand(db, self.event_id(self.own, 'work-6'), 'team')
            label = self.own.thread_labels(db, [dict(db.execute("SELECT * FROM events WHERE source_id='work-6'").fetchone())])
        self.assertEqual((label[self.event_id(self.own, 'work-6')]['fixed'], label[self.event_id(self.own, 'work-6')]['view']), (True, 'personal'))
        app = object.__new__(machine_main.App); app.store, app.fleet, app.config = self.own.store, self.own, self.own.config
        with self.assertRaisesRegex(ValueError, 'Personal threads are never shared'):
            app.graph_share_action('graph_share', {'event_id': self.event_id(self.own, 'work-6'), 'share': 'team'})
        self.judge(self.own, ('work-6', 'client', 'Lee asked for a quote'), ('work-6', 'other', 'A note'), ('work-6', 'client', 'Lee wrote'))
        self.rounds()
        received = json.dumps(self.team(self.mem) + self.team(self.mem, 'team_mail'))
        for text in ('graduation', 'Your daughter', 'Lee asked for a quote', 'Lee wrote'):
            self.assertNotIn(text, received)  # not the thread, not a line about it

    def test_a_thread_later_sorted_personal_is_taken_back_and_stays_personal(self):
        self.add(self.own, mail('work', 7, 'Lee Park <lee@client.example>', 'own1@acme.example', 'New phone', 'Your new phone ships Friday.', 1, 't-phone'))
        self.judge(self.own, ('work-7', 'client', 'Lee wrote about a phone'))
        self.rounds()
        self.assertIn('New phone', json.dumps(self.team(self.mem, 'team_mail')))
        self.judge(self.own, ('work-7', 'personal', 'Lee wrote'))
        self.rounds()
        self.assertNotIn('New phone', json.dumps(self.team(self.mem, 'team_mail')))  # the owner's Machine took it back
        for later in ('sensitive', 'client', 'internal'):  # a later review never turns it back, not even into a line
            self.judge(self.own, ('work-7', later, 'Lee wrote'))
            self.rounds()
            self.assertEqual(self.team(self.mem, 'team_mail'), [])
        with self.own.store.connect() as db:
            self.assertEqual(db.execute('SELECT verdict FROM share_threads').fetchone()[0], 'personal')

    def test_family_friends_and_people_marked_personal_never_go(self):
        family = {'id': 'fl_' + '4' * 16, 'kind': 'family', 'name': 'Home', 'members': [
            {'member_id': 'fm_partner', 'name': 'Hana Lane', 'emails': ['hana@studio.example']}]}
        fleets = self.own.fleets
        self.own.fleets = lambda: {**fleets(), family['id']: family}
        self.add(self.own,
                 mail('work', 8, 'Hana Lane <hana@studio.example>', 'own1@acme.example', 'Weekend plans', 'The kids want the beach.', 1, 't-hana'),
                 mail('work', 9, 'Kim Moss <kim@pal.example>', 'own1@acme.example', 'Climbing trip', 'Trip is booked.', 1, 't-kim'),
                 mail('work', 10, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Renewal quote', BODY, 1, 't-renewal', cc='hana@studio.example'))
        with self.own.store.connect() as db:
            graph.person_edit(db, 'email:kim@pal.example', {'side': 'personal'}, timeutil.now())
            db.commit()
            db.isolation_level = None
            graph.build(db, self.own.config, timeutil.now())
        self.judge(self.own, ('work-8', 'client', 'Hana wrote'), ('work-9', 'client', 'Kim wrote'), ('work-10', 'client', 'Lee asked for a quote'))
        self.rounds()
        received = json.dumps(self.team(self.mem) + self.team(self.mem, 'team_mail'))
        for text in ('Hana', 'studio.example', 'beach', 'Kim', 'pal.example', 'Climbing', 'Renewal quote'):
            self.assertNotIn(text, received)  # a thread with a family member on it stays with the owner too
        with self.own.store.connect() as db:
            labels = self.own.thread_labels(db, [dict(r) for r in db.execute('SELECT * FROM events')])
        self.assertEqual({labels[self.event_id(self.own, s)]['share'] for s in ('work-8', 'work-9', 'work-10')}, {'only_you'})

    def test_a_shared_board_shares_every_project_and_someone_personal_on_one_stays_off_it(self):
        """Sharing a board shares every project on it. Someone Personal to the owner on one stays off it: no record, no
        mail, no line, and not their organization. Someone kept private by hand still keeps their project home."""
        self.add(self.own,
                 mail('work', 9, 'Kim Moss <kim@pal.example>', 'own1@acme.example', 'Climbing trip', 'Trip is booked.', 1, 't-kim'),
                 mail('work', 11, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Gym floor quote', BODY, 1, 't-floor'),
                 mail('work', 12, 'Rae Dunn <rae@vendor.example>', 'own1@acme.example', 'Wall panels', 'Panels ship Monday.', 1, 't-wall'))
        with self.own.store.connect() as db:
            graph.person_edit(db, 'email:kim@pal.example', {'side': 'personal'}, timeutil.now())
        self.judge(self.own, ('work-9', 'client', 'Kim wrote'), ('work-11', 'client', 'Lee sent the floor quote'), ('work-12', 'client', 'Rae ships panels'))
        self.board(self.own, 'Gyms', 'team', {'Gym: Boulder': ['work-9', 'work-11'], 'Gym: Ridge': ['work-9'], 'Gym: Wall': ['work-12']})
        with self.own.store.connect() as db:
            sg.keep_private(db, 'email:rae@vendor.example')
        self.rounds()
        projects = self.projects_of(self.mem)
        self.assertEqual(sorted(projects), ['Gym: Boulder', 'Gym: Ridge'])  # Rae is kept private by hand: Wall stays home
        self.assertIn('Lee sent the floor quote', json.dumps(projects['Gym: Boulder']['timeline']))
        self.assertIsNone(projects['Gym: Ridge'].get('org'))  # Kim's own organization would say who they are
        received = json.dumps(self.team(self.mem) + self.team(self.mem, 'team_mail'))
        for text in ('Kim', 'pal.example', 'Climbing', 'Trip is booked', 'Rae', 'Panels'):
            self.assertNotIn(text, received)

    def test_internal_thread_is_never_shared_even_by_hand(self):
        self.olive_mail()
        with self.own.store.connect() as db:
            sg.set_hand(db, self.event_id(self.own, 'work-4'), 'team')
        self.rounds()
        self.assertNotIn(INTERNAL, json.dumps(self.team(self.mem, 'team_mail')))
        self.assertNotIn('Standup', json.dumps(self.team(self.mem, 'team_mail') + self.team(self.mem)))
        app = object.__new__(machine_main.App); app.store, app.fleet, app.config = self.own.store, self.own, self.own.config
        with self.assertRaisesRegex(ValueError, 'Only colleagues'):
            app.graph_share_action('graph_share', {'event_id': self.event_id(self.own, 'work-4'), 'share': 'team'})
        with self.own.store.connect() as db:
            label = self.own.thread_labels(db, [dict(db.execute('SELECT * FROM events WHERE source_id=?', ('work-4',)).fetchone())])
        self.assertEqual(list(label.values())[0]['fixed'], True)

    def test_a_sensitive_thread_goes_nowhere_not_even_that_it_exists(self):
        self.olive_mail()
        self.rounds()
        held = [json.loads(r['body']) for r in self.team(self.mem, 'team_mail') if json.loads(r['body']).get('private')]
        self.assertEqual(held, [])  # not even that it exists
        self.assertNotIn('Private thread', json.dumps(self.team(self.mem)))
        received = json.dumps(self.team(self.mem) + self.team(self.mem, 'team_mail'))
        self.assertNotIn(HEALTH, received)
        self.assertNotIn('A personal note', received)
        self.assertNotIn('something private', received)  # the review's own line stays home too

    def test_override_by_hand_wins_both_ways(self):
        self.olive_mail()
        with self.own.store.connect() as db:
            sg.set_hand(db, self.event_id(self.own, 'work-3'), 'team')     # the review said sensitive; the owner shares it
            sg.set_hand(db, self.event_id(self.own, 'work-1'), 'private')  # the review said client; the owner keeps it
        self.rounds()
        threads = json.dumps(self.team(self.mem, 'team_mail'))
        self.assertIn(HEALTH, threads)
        self.assertNotIn(BODY, threads)
        # and a later review doesn't undo it
        self.judge(self.own, ('work-3', 'sensitive', 'Lee wrote'), ('work-1', 'client', 'Lee asked'))
        self.rounds()
        threads = json.dumps(self.team(self.mem, 'team_mail'))
        self.assertIn(HEALTH, threads)
        self.assertNotIn(BODY, threads)

    def test_a_later_review_never_turns_sensitive_into_client(self):
        self.olive_mail()
        self.judge(self.own, ('work-3', 'client', 'Lee wrote'))
        self.rounds()
        self.assertNotIn(HEALTH, json.dumps(self.team(self.mem, 'team_mail')))

    def test_keep_private_holds(self):
        self.olive_mail()
        self.rounds()
        self.assertTrue(self.team(self.mem))
        with self.own.store.connect() as db:
            sg.keep_private(db, 'org:client.example')
        self.rounds()
        self.assertEqual(self.team(self.mem), [])
        self.assertEqual(self.team(self.mem, 'team_mail'), [])

    def kickoff(self):
        """A client thread with Vera (kept private) in cc on its first message only; the reply quotes her."""
        self.add(self.own,
                 mail('work', 30, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Project kickoff', 'First message, with Vera on it.', 3, 't-mixed',
                      cc='vera@secret.example'),
                 mail('work', 31, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Re: Project kickoff', 'Vera said her budget is 90k.', 2, 't-mixed'))
        with self.own.store.connect() as db:
            sg.keep_private(db, 'email:vera@secret.example')
        self.judge(self.own, ('work-30', 'client', 'Lee kicked off the project'), ('work-31', 'client', 'Lee passed on the budget'))

    def labels(self, box):
        with box.store.connect() as db:
            rows = [dict(r) for r in db.execute('SELECT * FROM events')]
            found = box.thread_labels(db, rows)
            return {r['source_id']: found[r['id']] for r in rows if r['id'] in found}

    def test_someone_kept_private_on_one_message_keeps_the_whole_thread_also_what_arrives_later(self):
        self.olive_mail()
        self.kickoff()
        self.rounds()
        self.add(self.own, mail('work', 32, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Re: Project kickoff', 'One more thing about the 90k.', 0, 't-mixed'))
        self.judge(self.own, ('work-32', 'client', 'Lee added a detail'))
        self.rounds()
        for box in (self.adm, self.mem):
            got = self.received(box) + json.dumps(self.team(box))
            for text in ('90k', 'First message', 'Project kickoff', 'vera@secret.example', 'Lee passed on the budget', 'Lee added a detail'):
                self.assertNotIn(text, got)
            self.assertIn(BODY, got)  # the client's other thread, without her, goes as before
        labels = self.labels(self.own)
        for source in ('work-30', 'work-31', 'work-32'):
            self.assertEqual((labels[source]['share'], labels[source]['why']), ('only_you', 'Only you: kept private'))
        self.assertEqual(labels['work-1']['share'], 'team')
        with self.own.store.connect() as db:  # worked out once per scope, not once per message
            scope = sg.Scope(db, ['work'], {'acme.example'}, {'own1@acme.example'})
            reads, read = [], sg.Scope._read
            with patch.object(sg.Scope, '_read', lambda scope: reads.append(1) or read(scope)):  # with the automated threads, in one read
                views = {r['source_id']: sg.visibility(db, scope, {**dict(r), 'metadata': json.loads(r['metadata'])})
                         for r in db.execute("SELECT * FROM events WHERE account_id='work'")}
                self.assertEqual(sg.collect(db, scope.granted([], []), b'k' * 32, b's' * 32)[1].keys(), sg.collect(db, scope, b'k' * 32, b's' * 32)[1].keys())
            self.assertEqual(len(reads), 1)
            self.assertEqual({views[s] for s in ('work-30', 'work-31', 'work-32')}, {'private'})
            self.assertEqual(views['work-1'], 'team')
            sg.keep_private(db, 'email:vera@secret.example', False)  # no longer private: the thread goes like any other
            again = sg.Scope(db, ['work'], {'acme.example'}, {'own1@acme.example'})
            self.assertEqual(sg.visibility(db, again, {**dict(db.execute("SELECT * FROM events WHERE source_id='work-31'").fetchone()),
                                                       'metadata': {'from': 'lee@client.example', 'to': 'own1@acme.example', 'thread_id': 't-mixed'}}), 'team')

    def test_someone_kept_private_stays_private_once_they_are_not_in_the_graph(self):
        """The Graph reads 400 days back. Someone silent for longer leaves it with the next build, and the owner's Keep
        private went with their record: an old thread with them, and new mail until a build had them again, could go."""
        self.olive_mail()
        self.add(self.own,
                 mail('work', 50, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Old kickoff', 'With Vera on it.', 420, 't-long', cc='vera@secret.example'),
                 mail('work', 51, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Re: Old kickoff', 'Vera said her budget is 90k.', 1, 't-long'))
        with self.own.store.connect() as db:
            db.execute("INSERT INTO share_private(node_id,at) VALUES('email:vera@secret.example',?)", (timeutil.now(),))
            self.assertIsNone(db.execute("SELECT 1 FROM graph_nodes WHERE id='email:vera@secret.example'").fetchone())
        # new mail with her on it, in a thread that goes, before any build
        self.own.store.commit_page('work', {}, [mail('work', 52, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Re: Renewal quote', 'Vera joins us.', 0, 't-renewal',
                                                     cc='Vera Stone <Vera@secret.example>')])
        self.judge(self.own, ('work-51', 'client', 'Lee passed on the budget'), ('work-52', 'client', 'Lee added Vera'))
        with self.own.store.connect() as db:
            gate = self.own.team_gate(db, FLEET)
            rows = {r['source_id']: dict(r) for r in db.execute('SELECT source_id,id,account_id,kind,metadata FROM events')}
            self.assertEqual([gate(rows[s]) for s in ('work-51', 'work-52', 'work-1')], [False, False, False])  # a teammate's question
            by_hand = sg.shared_graph_private.kept_by_hand(db)
            self.assertEqual([by_hand(rows[s]) for s in ('work-50', 'work-52', 'work-1', 'work-51')], [True] * 4)  # work-1: she is on its thread now
        self.assertEqual(self.labels(self.own)['work-51']['view'], 'private')
        self.rounds()
        for box in (self.adm, self.mem):
            sent = json.dumps(self.team(box) + self.team(box, 'team_mail'))
            self.assertNotIn('Vera', sent)
            self.assertNotIn('Old kickoff', sent)

    def test_keep_private_of_someone_gone_follows_who_has_the_address_now_and_turns_off_whole(self):
        self.olive_mail()
        lost = lambda db: sg.shared_graph_private.left_the_graph(db, {r[0] for r in db.execute('SELECT node_id FROM share_private')})
        with self.own.store.connect() as db:
            db.executemany('INSERT INTO share_private(node_id,at) VALUES(?,?)', [(n, timeutil.now()) for n in (
                'email:vera@secret.example', 'org:gone.example', 'org:named:some-club', 'project:9', 'email:lee.old@client.example')])
            db.execute("INSERT INTO graph_merges(a,b,same,created_at) VALUES('email:vera@secret.example','email:vera@other.example',1,?)", (timeutil.now(),))
            info = json.loads(db.execute("SELECT info FROM graph_nodes WHERE id='email:lee@client.example'").fetchone()[0])
            info['identifiers'] = ['email:lee@client.example', 'email:lee.old@client.example']  # Lee has it now, and Lee is not private
            db.execute("UPDATE graph_nodes SET info=? WHERE id='email:lee@client.example'", (json.dumps(info),))
            self.assertEqual(lost(db), {'vera@secret.example', 'vera@other.example', '@gone.example'})
            sg.keep_private(db, 'email:lee@client.example')
            sg.keep_private(db, 'email:lee@client.example', False)
            db.execute("DELETE FROM graph_nodes WHERE id='email:lee@client.example'")
            self.assertNotIn('lee.old@client.example', lost(db))

    def private_vera(self, *more):
        """Vera kept private, on an old client thread of Lee's that goes on without her."""
        self.olive_mail()
        self.add(self.own,
                 mail('work', 50, 'Vera Stone <vera@secret.example>', 'own1@acme.example', 'Old kickoff', 'Hello.', 9, 't-long', cc='lee@client.example'),
                 mail('work', 51, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Re: Old kickoff', 'Vera is on it.', 8, 't-long', cc='vera@secret.example'),
                 mail('work', 52, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Re: Old kickoff', 'Her budget is 90k.', 1, 't-long'), *more)
        self.judge(self.own, ('work-51', 'client', 'Lee passed it on'), ('work-52', 'client', 'Lee passed on the budget'))
        with self.own.store.connect() as db:
            sg.keep_private(db, 'email:vera@secret.example')

    def built(self, at=None):
        with self.own.store.connect() as db:
            db.isolation_level = None  # it runs its own transaction
            graph.build(db, self.own.config, at or timeutil.now())

    def goes(self, *sources):
        with self.own.store.connect() as db:
            gate, by_hand = self.own.team_gate(db, FLEET), sg.shared_graph_private.kept_by_hand(db)
            rows = {r['source_id']: dict(r) for r in db.execute('SELECT source_id,id,account_id,kind,metadata FROM events WHERE deleted=0')}
            return [(gate(rows[s]), not by_hand(rows[s])) for s in sources]

    def test_someone_deleted_permanently_while_kept_private_stays_with_the_owner(self):
        from machine import forgotten_people
        self.private_vera()
        with self.own.store.connect() as db:
            graph.delete_person(db, 'email:vera@secret.example', self.own.config, timeutil.now())
            self.assertFalse(db.execute('SELECT 1 FROM share_private').fetchone())
            self.assertNotIn('vera', ' '.join(r[0] for r in db.execute('SELECT digest FROM forgotten_people')))
        self.assertEqual(self.goes('work-51', 'work-52', 'work-1'), [(False, False), (False, False), (True, True)])
        self.rounds()
        for box in (self.adm, self.mem):
            sent = json.dumps(self.team(box) + self.team(box, 'team_mail'))
            self.assertNotIn('Old kickoff', sent)
        with self.own.store.connect() as db:  # added back by the owner: private still, and theirs to switch off
            graph.create_record(db, 'person', {'name': 'Vera Stone', 'email': 'vera@secret.example'}, timeutil.now())
            self.assertFalse(forgotten_people.private(db)('vera@secret.example'))
            self.assertEqual([r[0] for r in db.execute('SELECT node_id FROM share_private')], ['email:vera@secret.example'])

    def known_as(self, node, *others):
        with self.own.store.connect() as db:
            info = json.loads(db.execute('SELECT info FROM graph_nodes WHERE id=?', (node,)).fetchone()[0])
            info['identifiers'] = [node, *others]
            db.execute('UPDATE graph_nodes SET info=? WHERE id=?', (json.dumps(info), node))

    def test_an_address_the_graph_joined_by_itself_stays_private_with_the_choice(self):
        self.private_vera()
        self.known_as('email:vera@secret.example', 'email:vera@other.example', 'wa:555')
        lost = lambda db: set(sg.shared_graph_private.left_the_graph(db, {r[0] for r in db.execute('SELECT node_id FROM share_private')}))
        with self.own.store.connect() as db:
            sg.shared_graph_private.store(db)  # what each build does, for one joined after the choice
            before = db.total_changes
            sg.shared_graph_private.store(db)
            self.assertEqual(db.total_changes, before)  # writes nothing when nothing changed
            db.execute("DELETE FROM graph_nodes WHERE id='email:vera@secret.example'")
            self.assertEqual(lost(db), {'vera@secret.example', 'vera@other.example'})
        self.own.store.commit_page('work', {}, [mail('work', 53, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Re: Renewal quote', 'Vera joins.', 0, 't-renewal',
                                                     cc='vera@other.example')])
        self.judge(self.own, ('work-53', 'client', 'Lee added Vera'))
        self.assertEqual(self.goes('work-53', 'work-1'), [(False, False)] * 2)
        self.built()  # she is back, under the other address
        with self.own.store.connect() as db:
            self.assertIn('email:vera@other.example', {r[0] for r in db.execute('SELECT node_id FROM share_private')})

    def test_keep_private_off_lets_go_of_an_address_they_no_longer_use(self):
        self.private_vera()
        with self.own.store.connect() as db:  # joined under a new address by a build, then the first one faded out of the record
            db.execute("UPDATE graph_nodes SET id='email:vera@new.example' WHERE id='email:vera@secret.example'")
        self.known_as('email:vera@new.example', 'email:vera@secret.example')
        with self.own.store.connect() as db:
            sg.keep_private(db, 'email:vera@new.example')
            sg.shared_graph_private.store(db)
        self.known_as('email:vera@new.example')
        self.assertEqual(self.goes('work-52'), [(False, False)])
        with self.own.store.connect() as db:
            sg.keep_private(db, 'email:vera@new.example', False)
            self.assertEqual(db.execute('SELECT count(*) FROM share_private').fetchone()[0], 0)
        self.assertEqual(self.goes('work-52'), [(True, True)])

    def test_someone_of_the_owners_own_life_stays_private_once_the_graph_lets_go_of_them(self):
        self.private_vera()
        vera = 'email:vera@secret.example'
        with self.own.store.connect() as db:
            sg.keep_private(db, vera, False)
            graph.person_edit(db, vera, {'side': 'personal'}, timeutil.now())
        self.built()
        with self.own.store.connect() as db:
            self.assertFalse(db.execute('SELECT 1 FROM share_private').fetchone())
        self.assertEqual([g for g, _ in self.goes('work-52', 'work-1')], [False, True])
        later = (timeutil.clock() + dt.timedelta(days=395)).isoformat()  # her last mail is over 400 days old, Lee's is not
        self.built(later)
        with self.own.store.connect() as db:
            self.assertFalse(db.execute('SELECT 1 FROM graph_nodes WHERE id=?', (vera,)).fetchone())
            self.assertEqual([tuple(r) for r in db.execute('SELECT node_id,by FROM share_private')], [(vera, 'side')])
        self.assertEqual([g for g, _ in self.goes('work-52', 'work-1')], [False, True])
        self.built()  # she is back: her record decides again, and no switch was turned on
        self.assertEqual((self.choices(), [g for g, _ in self.goes('work-52')]), ({}, [False]))
        with self.own.store.connect() as db:
            graph.person_edit(db, vera, {'side': 'work'}, timeutil.now())
        self.built()
        self.assertEqual([g for g, _ in self.goes('work-52')], [True])

    def test_who_left_while_their_organization_was_kept_private_is_let_go_of_with_it(self):
        """No switch of their own is on, and they have no page: private for as long as the organization is, not for good."""
        self.private_vera()
        with self.own.store.connect() as db:
            sg.keep_private(db, 'email:vera@secret.example', False)
            org = json.loads(db.execute("SELECT info FROM graph_nodes WHERE id='email:vera@secret.example'").fetchone()[0])['org']
            sg.keep_private(db, org)
        self.assertEqual([g for g, _ in self.goes('work-52', 'work-1')], [False, True])
        self.built((timeutil.clock() + dt.timedelta(days=395)).isoformat())
        with self.own.store.connect() as db:
            self.assertEqual(db.execute("SELECT by FROM share_private WHERE node_id='email:vera@secret.example'").fetchone()[0], org)
            if not db.execute('SELECT 1 FROM graph_nodes WHERE id=?', (org,)).fetchone():  # a page of it to switch off on
                db.execute("INSERT INTO graph_nodes(id,kind,name,info,strength,signals) VALUES(?,'org','Secret','{\"domain\": \"secret.example\"}',1,1)", (org,))
        self.assertEqual([g for g, _ in self.goes('work-52', 'work-1')], [False, True])
        with self.own.store.connect() as db:
            sg.keep_private(db, org, False)
        self.assertEqual((self.choices(), [g for g, _ in self.goes('work-52', 'work-1')]), ({}, [True, True]))

    def choices(self):
        with self.own.store.connect() as db:
            return {n: sorted(ids) for n, ids in sg.shared_graph_private.stored(db).items()}

    def test_a_record_merged_into_another_takes_its_keep_private_along(self):
        self.private_vera(mail('work', 60, 'V Stone <vs@bigger.example>', 'own1@acme.example', 'Plans', 'Hello.', 2, 't-60'),
                          mail('work', 61, 'own1@acme.example', 'V Stone <vs@bigger.example>', 'Re: Plans', 'Hi.', 1, 't-60'))
        with self.own.store.connect() as db:
            graph.merge(db, 'email:vera@secret.example', 'email:vs@bigger.example', True, timeutil.now(), 'owner', keep='email:vs@bigger.example')
        self.built()
        self.assertEqual([g for g, _ in self.goes('work-51', 'work-52', 'work-60')], [False] * 3)
        with self.own.store.connect() as db:
            stays = db.execute("SELECT id FROM graph_nodes WHERE id IN ('email:vera@secret.example','email:vs@bigger.example')").fetchall()
            self.assertEqual([r[0] for r in stays], list(self.choices()))

    def test_back_under_another_address_the_switch_is_for_all_of_them(self):
        self.private_vera()
        with self.own.store.connect() as db:
            db.execute("UPDATE share_private SET identifiers=?", (json.dumps(['email:vera@other.example']),))
            db.execute("UPDATE graph_nodes SET id='email:vera@other.example',info=json_set(info,'$.identifiers',json('[\"email:vera@other.example\"]')) "
                       "WHERE id='email:vera@secret.example'")  # gone for long, and back under the other one
            sg.keep_private(db, 'email:vera@other.example')  # what the build does (private_parts)
            sg.shared_graph_private.store(db)
        self.assertEqual(self.choices(), {'email:vera@other.example': ['email:vera@secret.example']})
        with self.own.store.connect() as db:
            sg.keep_private(db, 'email:vera@other.example', False)
        self.assertEqual(self.choices(), {})

    def test_deleting_them_takes_an_address_only_the_choice_still_had(self):
        self.private_vera(mail('work', 62, 'Vera Stone <vera@old.example>', 'own1@acme.example', 'Long ago', 'Hello.', 390, 't-62'))
        with self.own.store.connect() as db:
            db.execute("DELETE FROM graph_nodes WHERE id='email:vera@old.example'")
            db.execute('UPDATE share_private SET identifiers=?', (json.dumps(['email:vera@old.example']),))
            graph.delete_person(db, 'email:vera@secret.example', self.own.config, timeutil.now())
            self.assertFalse(db.execute("SELECT 1 FROM events WHERE deleted=0 AND source_id='work-62'").fetchone())
            self.assertTrue(graph.forgotten(db)('email:vera@old.example'))

    def test_an_update_keeps_the_addresses_there_are_with_the_choice_at_once(self):
        self.private_vera()
        self.known_as('email:vera@secret.example', 'email:vera@other.example')
        with self.own.store.connect() as db:
            db.execute('CREATE TABLE before AS SELECT node_id,at FROM share_private')
            db.execute('DROP TABLE share_private')
            db.execute('ALTER TABLE before RENAME TO share_private')
            sg._ensure(db)
        self.assertEqual(self.choices(), {'email:vera@secret.example': ['email:vera@other.example']})

    def test_a_signal_group_with_someone_kept_private_is_kept_whole(self):
        self.private_vera()
        chat = lambda n, who: {'account_id': 'work', 'source_id': f'sig-{n}', 'kind': 'signal.message', 'occurred_at': timeutil.now(), 'title': 'Group', 'body': 'Hi', 'deleted': False,
                               'metadata': {'chat_id': 'g1', 'from': who, 'to': 'Group'}}
        self.own.store.commit_page('work', {}, [chat(1, 'vera@secret.example'), chat(2, 'lee@client.example')])
        self.assertEqual([hidden for _, hidden in self.goes('sig-1', 'sig-2')], [False, False])

    def test_the_owners_own_address_is_nobodys_to_keep_private(self):
        self.private_vera()
        with self.own.store.connect() as db:
            sg.shared_graph_private.store(db, mine=lambda i: i == 'email:vera@secret.example')
            self.assertFalse(db.execute('SELECT 1 FROM share_private').fetchone())

    def test_the_version_before_reads_and_writes_who_is_kept_private(self):
        """After going back to it: the columns it doesn't know are left empty, and read as nothing here."""
        self.private_vera()
        with self.own.store.connect() as db:
            self.assertEqual({r[0] for r in db.execute('SELECT node_id FROM share_private')}, {'email:vera@secret.example'})
            db.execute('INSERT OR REPLACE INTO share_private(node_id,at) VALUES(?,?)', ('email:vera@secret.example', timeutil.now()))
            self.assertEqual((sg.shared_graph_private.stored(db), sg.shared_graph_private.by_side(db)), ({'email:vera@secret.example': set()}, set()))
            db.execute('CREATE TABLE before AS SELECT node_id,at FROM share_private')
            db.execute('DROP TABLE share_private')
            db.execute('ALTER TABLE before RENAME TO share_private')  # a store from before the columns
            self.assertEqual((sg.shared_graph_private.stored(db), sg.shared_graph_private.by_side(db)), ({'email:vera@secret.example': set()}, set()))
        self.built()

    def test_a_shared_to_do_lists_no_reply_of_a_thread_with_someone_kept_private(self):
        self.private_vera()
        with self.own.store.connect() as db:
            by_hand = sg.shared_graph_private.kept_by_hand(db)
            rows = {r['source_id']: dict(r) for r in db.execute('SELECT source_id,id,account_id,kind,metadata FROM events')}
            self.assertEqual([by_hand(rows[s]) for s in ('work-51', 'work-52', 'work-1')], [True, True, False])  # 52: she isn't on it

    def test_the_messages_read_for_someone_kept_private_give_what_reading_every_message_gives(self):
        """Only the messages they can be on are opened and checked (Scope._read). The same threads as opening every
        message, however they are on one: in cc on an old imported message, by Slack member id, in a Teams chat, as a
        guest of one meeting of a series, by link. On a sealed store SQLite sees none of cc, guests or kinds of chat."""
        self.olive_mail()
        self.kickoff()
        self.own.config['accounts'] += [{'id': 'sl', 'email': 'own1@acme.example', 'service': 'slack', 'boundary': 'work:Acme',
                                         'team_id': 'T0ACME0001', 'user_id': 'U0OLIVE001'},
                                        {'id': 'cal', 'email': 'own1@acme.example', 'service': 'calendar', 'boundary': 'work:Acme'}]
        meet = lambda n, who, series=None: {
            'account_id': 'cal', 'source_id': f'cal-{n}', 'kind': 'calendar.event', 'occurred_at': ago(1), 'title': 'Review', 'body': 'Agenda', 'deleted': False,
            'metadata': {'organizer': {'email': 'own1@acme.example'}, 'attendees': [{'email': who}], **({'recurring_event_id': series} if series else {})}}
        teams = lambda n, chat, who: {'account_id': 'tm', 'source_id': f'teams:{n}', 'kind': 'teams.message', 'occurred_at': ago(0, n), 'deleted': False,
                                      'title': 'Chat: hello', 'body': 'hello', 'metadata': {'chat_id': chat, 'chat_kind': 'oneOnOne', 'message_id': str(n),
                                                                                           'from': 'Olive Owner', 'from_me': True, 'to': [who]}}
        with self.own.store.connect() as db:
            # sealed where this class asks for it, and wherever the whole run is sealed (MESSAGE_PROTECTION_TEST)
            self.assertTrue(self.own.store.protected or not self.PROTECT)
            self.assertEqual(bool(db.execute("SELECT count(*) FROM events WHERE instr(metadata,'mc1_sealed')>0").fetchone()[0]), self.own.store.protected)
            db.executemany('INSERT OR REPLACE INTO identity_names(identifier,name,email,checked_at) VALUES(?,?,?,?)',
                           [('slack:U0VERA0001', 'Vera Stone', 'vera@secret.example', timeutil.now()), ('slack:U0LEE00001', 'Lee Park', 'lee@client.example', timeutil.now())])
        self.add(self.own,
                 mail('work', 40, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Old plan', 'From the import.', 300, 't-old', cc='Vera Stone <Vera@Secret.Example>'),
                 mail('work', 41, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Re: Old plan', 'A reply this week.', 1, 't-old'),
                 mail('work', 42, 'Zo\u00eb <zoe@client.example>', 'own1@acme.example', 'Lunch', 'Mentions vera@secret.example only in the text.', 1, 't-zoe'),
                 mail('work', 43, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Linked', 'About her, by link.', 1, 't-linked'),
                 self.slack(7, 'D0VERA0001', 'DM U0VERA0001', 'U0OLIVE001', 'Written to her'),
                 self.slack(8, 'D0VERA0001', 'DM U0VERA0001', 'U0VERA0001', 'Written by her'),
                 self.slack(9, 'C0TEAM0001', 'general', 'U0VERA0001', 'By her in a channel'),
                 self.lee_dm(10, 'Lee, without her'),
                 self.slack(11, 'D0VERA0002', 'DM U0VERA0001', 'U0OLIVE001', 'To her, in a chat she never wrote in'),
                 teams(1, '19:vera', 'vera@secret.example'), teams(2, '19:lee', 'lee@client.example'),
                 meet(1, 'vera@secret.example'), meet(2, 'lee@client.example'),
                 meet(3, 'vera@secret.example', 'weekly'), meet(4, 'lee@client.example', 'weekly'), meet(5, 'lee@client.example', 'monthly'))
        with self.own.store.connect() as db:
            db.execute("UPDATE events SET history=1 WHERE source_id='work-40'")
            db.execute('INSERT OR REPLACE INTO graph_events(node_id,event_id,at,probable) VALUES(?,?,?,0)',
                       ('email:vera@secret.example', self.event_id(self.own, 'work-43'), timeutil.now()))
            row = lambda source: db.execute('SELECT * FROM events WHERE source_id=?', (source,)).fetchone()
            unit = lambda source: sg.unit_of(row(source)['kind'], json.loads(row(source)['metadata']), row(source)['id'])
            scope = lambda: sg.Scope(db, ['work', 'sl', 'cal', 'tm'], {'acme.example'}, {'own1@acme.example'})
            db.execute('DELETE FROM graph_events WHERE event_id=?', (row('D0VERA0002:11.000100')['id'],))  # as before the Graph linked it to her
            checked, mark = [], sg.Scope._mark
            with patch.object(sg.Scope, '_mark', lambda scope, e, *rest: checked.append(e['id']) or mark(scope, e, *rest)):
                narrow = scope().private_units
            full = scope()._private_full()
            # a direct message to her in a chat she never wrote in has her in a sealed part only: visibility reads it from
            # the message itself, as for every message it decides on
            alone = unit('D0VERA0002:11.000100')
            self.assertEqual(tuple(f - n for f, n in zip(full, narrow)), ({alone}, {alone}, set()))
            self.assertEqual(tuple(n - f for f, n in zip(full, narrow)), (set(), set(), set()))
            self.assertEqual(sg.visibility(db, scope(), {**dict(row('D0VERA0002:11.000100')), 'metadata': json.loads(row('D0VERA0002:11.000100')['metadata'])}), 'private')
            plain, items, linked = narrow
            for source in ('work-30', 'work-40', 'D0VERA0001:7.000100', 'D0VERA0001:8.000100', 'C0TEAM0001:9.000100', 'teams:1'):
                self.assertIn(unit(source), plain)
            self.assertEqual(unit('work-41'), unit('work-40'))  # the reply without her: the thread of the old message she is on
            self.assertEqual(unit('teams:1'), 'teams:19:vera')
            self.assertIn(unit('cal-1'), items - plain)
            self.assertEqual(unit('cal-4'), unit('cal-3'))  # the week she was not a guest: the series she is a guest of
            self.assertIn('cal:weekly', items - plain)
            self.assertIn(unit('work-43'), linked)
            for source in ('work-1', 'work-42', 'D0LEE00001:10.000100', 'cal-2', 'cal-5', 'teams:2'):
                self.assertNotIn(unit(source), plain | items)
            read = {r[0] for r in db.execute('SELECT source_id FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(checked),))}
            self.assertFalse(read & {'work-1', 'cal-2', 'cal-5', 'D0LEE00001:10.000100', 'D0VERA0002:11.000100', 'teams:2'})
            # a page's lookup (labels) gives the same; a message that is its own thread is read by visibility itself
            asked = {unit(r[0]) for r in db.execute('SELECT source_id FROM events')}
            asked = {u for u in asked if not u.startswith('ev:')}
            self.assertEqual(tuple(part & asked for part in scope().private_among(asked, {'work', 'sl', 'cal', 'tm'})), tuple(part & asked for part in narrow))
            self.assertEqual(scope().private_among({'cal:monthly', unit('teams:2')}, {'tm'}), (set(), set(), set()))
            # a channel's and a chat's messages come from their own index, not from a pass over every message
            asks, looked = [], scope()
            real = looked._db

            class Watch:
                def execute(self, sql, args=()):
                    asks.append((sql, args))
                    return real.execute(sql, args)
            looked._db = Watch()
            looked.private_among({unit('C0TEAM0001:9.000100'), unit('teams:1')}, {'sl', 'tm'})
            plans = ' '.join(r[3] for sql, args in asks for r in db.execute('EXPLAIN QUERY PLAN ' + sql, args))
            self.assertIn('events_channel', plans)
            self.assertIn('events_chat', plans)
            sg.keep_private(db, 'org:client.example')  # a whole organization, by its domain
            narrow, full = scope().private_units, scope()._private_full()
            self.assertEqual(tuple(f - n for f, n in zip(full, narrow)), ({alone}, {alone}, set()))
            for source in ('work-1', 'D0LEE00001:10.000100', 'teams:2', 'cal-5'):
                self.assertIn(unit(source), narrow[1])
        labels = self.labels(self.own)
        self.assertEqual(labels['D0VERA0002:11.000100']['why'], 'Only you: kept private')

    def test_a_reply_that_went_before_is_taken_back_once_its_thread_has_someone_kept_private(self):
        """A Machine from before this rule shared the replies Vera wasn't on. After the update they leave the team's
        Machines by themselves, with what the records say of them."""
        self.kickoff()
        with patch.object(sg.Scope, 'private_on', return_value=False), patch.object(sg.Scope, 'private_linked', return_value=False):
            self.rounds()  # as it was: one message at a time
        for box in (self.adm, self.mem):
            self.assertIn('90k', self.received(box))
            self.assertNotIn('First message', self.received(box))
            self.assertIn('Lee Park', json.dumps(self.team(box)))
        self.rounds()
        for box in (self.adm, self.mem):
            self.assertEqual(self.team(box, 'team_mail'), [])
            self.assertEqual(self.team(box), [])
        with self.own.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM share_out WHERE kind IN ('thread','record')").fetchone()[0], 0)

    def lee_dm(self, n, text):
        return self.slack(n, 'D0LEE00001', 'DM U0LEE00001', 'U0LEE00001', text)

    def test_only_you_on_a_direct_message_holds_for_what_arrives_in_it_later(self):
        self.olive_mail()
        self.own.config['accounts'] += [{'id': 'sl', 'email': 'own1@acme.example', 'service': 'slack', 'boundary': 'work:Acme',
                                         'team_id': 'T0ACME0001', 'user_id': 'U0OLIVE001'}]
        with self.own.store.connect() as db:
            db.execute('INSERT OR REPLACE INTO identity_names(identifier,name,email,checked_at) VALUES(?,?,?,?)',
                       ('slack:U0LEE00001', 'Lee Park', 'lee@client.example', timeutil.now()))
            db.execute('INSERT OR REPLACE INTO slack_members(user_id,outside,checked_at) VALUES(?,?,?)', ('U0LEE00001', 1, timeutil.now()))
        self.add(self.own, self.lee_dm(4, 'Lee here: the renewal seats look right'))
        self.judge(self.own, ('D0LEE00001:4.000100', 'client', 'Lee confirmed the seats'))
        with self.own.store.connect() as db:
            sg.set_hand(db, self.event_id(self.own, 'D0LEE00001:4.000100'), 'private')
        self.add(self.own, self.lee_dm(5, 'Lee again: between us, we may cancel'))  # arrives after the choice
        self.board(self.own, 'Renewals', 'team', {'Renewal: Client': ['work-1', 'D0LEE00001:4.000100', 'D0LEE00001:5.000100']})
        self.judge(self.own, ('D0LEE00001:5.000100', 'client', 'Lee may cancel'))

        def views():
            with self.own.store.connect() as db:
                scope = sg.Scope(db, ['work', 'sl'], {'acme.example'}, {'own1@acme.example'})
                return {r['source_id'].split(':')[1][:1]: sg.visibility(db, scope, {**dict(r), 'metadata': json.loads(r['metadata'])})
                        for r in db.execute("SELECT * FROM events WHERE kind='slack.message'")}
        self.assertEqual(views(), {'4': 'private', '5': 'private'})
        self.assertEqual(self.labels(self.own)['D0LEE00001:5.000100']['why'], 'Only you: you chose this')
        self.rounds()
        for box in (self.adm, self.mem):
            self.assertNotIn('we may cancel', self.received(box) + json.dumps(self.team(box)))
            self.assertNotIn('Lee may cancel', json.dumps(self.team(box)))
        with self.own.store.connect() as db:
            shown = sg.overview(db, sg.Scope(db, ['work', 'sl'], {'acme.example'}, {'own1@acme.example'}))
            self.assertNotIn('cancel', json.dumps(shown['shared']))
            sg.set_hand(db, self.event_id(self.own, 'D0LEE00001:4.000100'), 'team')  # the owner's choice for all of it, both ways
        self.assertEqual(views(), {'4': 'team', '5': 'team'})
        self.add(self.own, self.lee_dm(6, 'Lee: one more'))
        self.assertEqual(views()['6'], 'pending')  # after Team nothing is held: the next one waits for the review, as before
        # A Teams one-on-one chat is one conversation too (a Teams message is its own thread); a group chat is not
        teams = lambda n, chat, kind: {'account_id': 'tm', 'source_id': f'teams:{n}', 'kind': 'teams.message', 'occurred_at': ago(0, n), 'deleted': False,
                                       'title': 'Lee: hello', 'body': 'hello', 'metadata': {'chat_id': chat, 'chat_kind': kind, 'message_id': str(n),
                                                                                           'from': 'Lee Park', 'to': ['lee@client.example']}}
        self.add(self.own, teams(1, '19:one', 'oneOnOne'), teams(2, '19:group', 'group'))
        with self.own.store.connect() as db:
            for n in (1, 2):
                sg.set_hand(db, self.event_id(self.own, f'teams:{n}'), 'private')
        self.add(self.own, teams(3, '19:one', 'oneOnOne'), teams(4, '19:group', 'group'))
        with self.own.store.connect() as db:
            scope = sg.Scope(db, ['work', 'tm'], {'acme.example'}, {'own1@acme.example'})
            hands = {r['source_id']: scope.hand(sg.thread_of(r['kind'], json.loads(r['metadata']), r['id']), r['kind'], json.loads(r['metadata']))
                     for r in db.execute("SELECT * FROM events WHERE kind='teams.message'")}
        self.assertEqual(hands, {'teams:1': 'private', 'teams:2': 'private', 'teams:3': 'private', 'teams:4': None})

    def taken_back_while(self, stop, start):
        """Sharing stops (stop), then the owner takes a thread back and new mail arrives: the thread and what the records
        say of it leave the team's Machines, and nothing new reaches them until sharing is back (start)."""
        self.olive_mail()
        self.add(self.own, mail('work', 40, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Seats', 'Ten more seats, please.', 2, 't-seats'))
        self.judge(self.own, ('work-40', 'client', 'Lee asked for more seats'))
        self.rounds()
        stop()
        lee = lambda box: next(json.loads(r['body']) for r in self.team(box) if r['kind'] == 'person')
        subjects = lambda box: {json.loads(r['body']).get('subject') for r in self.team(box, 'team_mail')}
        puts = lambda: [c[3]['blob'] for c in self.net.calls if c[0] == 'own1' and c[2] == '/graph' and c[3] and c[3].get('op') == 'put'
                        and c[3]['blob']['header']['kind'] in ('snapshot', 'delta', 'mail', 'file')]
        self.assertEqual({x['line'] for x in lee(self.mem)['timeline']}, {'Lee asked for the renewal quote', 'Lee asked for more seats'})
        self.add(self.own, mail('work', 41, 'Lee Park <lee@client.example>', 'own1@acme.example', 'After it stopped', 'Sent after sharing stopped.', 0, 't-after'),
                 mail('work', 42, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Re: Seats', 'Make it twelve seats.', 0, 't-seats'))
        self.judge(self.own, ('work-41', 'client', 'Lee wrote after it stopped'), ('work-42', 'client', 'Lee made it twelve'))
        before = len(puts())
        self.rounds()
        self.assertEqual(len(puts()), before)  # nothing taken back: nothing goes at all
        with self.own.store.connect() as db:
            sg.set_hand(db, self.event_id(self.own, 'work-1'), 'private')
        self.rounds()
        sent = puts()[before:]
        self.assertEqual(sorted((b['header']['kind'], bool(b['ct'])) for b in sent), [('delta', True), ('mail', False)])  # an empty blob for the thread, and less on the records
        for box in (self.adm, self.mem):
            self.assertEqual(subjects(box), {'Seats'})
            got = self.received(box) + json.dumps(self.team(box))
            for text in (BODY, 'Lee asked for the renewal quote', 'Sent after sharing stopped', 'Lee wrote after it stopped', 'twelve'):
                self.assertNotIn(text, got)
            self.assertEqual([x['line'] for x in lee(box)['timeline']], ['Lee asked for more seats'])
            self.assertEqual(len(lee(box)['threads']), 1)
        done = len(puts())
        self.rounds()
        self.assertEqual(len(puts()), done)  # once
        start()
        self.rounds()
        for box in (self.adm, self.mem):
            self.assertEqual(subjects(box), {'Seats', 'After it stopped'})
            self.assertIn('twelve', self.received(box))
            self.assertNotIn(BODY, self.received(box))
            self.assertEqual({x['line'] for x in lee(box)['timeline']}, {'Lee asked for more seats', 'Lee wrote after it stopped', 'Lee made it twelve'})

    def test_a_take_back_still_goes_while_this_machines_sharing_is_off_and_nothing_new_does(self):
        def stop():
            self.own.graph_optout(FLEET, True)
            self.rounds()
            self.ok(self.adm, 'optout', 'Olive')
            self.rounds()
            self.assertEqual(self.own.sharing()[0]['off'], 'off')
        self.taken_back_while(stop, lambda: self.own.graph_optout(FLEET, False))

    def test_a_take_back_still_goes_while_the_fleets_sharing_is_paused_and_nothing_new_does(self):
        def stop():
            self.adm.graph_pause(FLEET, True)
            self.rounds()
            self.assertTrue(self.own.sharing()[0]['paused'])
        self.taken_back_while(stop, lambda: self.adm.graph_pause(FLEET, False))

    def test_the_sharing_rules_are_kept_between_requests_until_one_of_their_tables_changes(self):
        """A person's page and the to-do list ask for the sharing rules on every request: worked out once (a pass over
        every person and organization) and kept, but a Keep private takes effect on the very next label."""
        self.olive_mail()
        self.rounds()
        made = []
        real = sg.Scope.__init__

        def counted(scope, *args, **kwargs):
            made.append(1)
            real(scope, *args, **kwargs)
        with patch.object(sg.Scope, '__init__', counted), self.own.store.connect() as db:
            rows = [dict(r) for r in db.execute("SELECT * FROM events WHERE account_id='work'")]
            first = self.own.thread_labels(db, rows)
            self.assertEqual(self.own.thread_labels(db, rows), first)
            self.assertEqual(len(made), 1)  # the second request reused the first one's rules
            self.assertIn('team', {x['share'] for x in first.values()})
            sg.keep_private(db, 'org:client.example')
            db.commit()
            after = self.own.thread_labels(db, rows)
        self.assertEqual(len(made), 2)  # worked out again after the change
        self.assertNotIn('team', {x['share'] for x in after.values()})

    def test_labels_look_up_only_the_messages_asked_and_say_what_reading_every_board_says(self):
        """Labeling a person's rows read every message of every project on a board the team sees. Now those rows only: the same
        labels for every kind of row, after any change (random ones here), all at once and a few at a time."""
        self.olive_mail()
        self.kickoff()
        rng, at = random.Random(7), timeutil.now()
        kinds = ('gmail.message', 'calendar.event', 'intercom.conversation', 'slack.message', 'whatsapp.message', 'telegram.message')
        for i in range(60):
            client = f'c{i % 9}@client{i % 4}.example'
            meta = {'from': f'C <{client}>' if i % 3 else 'Olive <own1@acme.example>', 'to': 'own1@acme.example' if i % 3 else client, 'thread_id': f'r-{i % 25}',
                    'channel_id': f'C{i % 5}', 'chat_id': f'c-{i % 5}', 'conversation_id': f'i-{i}', 'contact_email': client, 'slack_connect': i % 2 == 0,
                    'attendees': [{'email': client}, {'email': 'own1@acme.example'}], 'organizer': {'email': 'own1@acme.example'}}
            self.own.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': f'r{i}', 'kind': kinds[i % len(kinds)], 'occurred_at': ago(i % 20),
                                                     'title': f'Row {i}', 'body': BODY, 'deleted': False, 'metadata': meta}])
        with self.own.store.connect() as db:
            meetings = [r[0] for r in db.execute("SELECT id FROM events WHERE kind='calendar.event'")]
        for n, i in enumerate(meetings):  # what was added to a meeting goes as the meeting does
            kind, source = (('meeting.notes', f'notes:{i}'), ('meeting.notes', f'machine-notes:{i}'), ('meeting.transcript', f'transcript:{i}'))[n % 3]
            self.own.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': source, 'kind': kind, 'occurred_at': ago(1), 'title': 'Notes', 'body': BODY,
                                                     'deleted': False, 'metadata': {'from': 'Olive <own1@acme.example>'}}])
        self.add(self.own)
        boards = [self.board(self.own, f'Board {n}', seen, {f'Project {n}{k}': [f'r{rng.randrange(60)}' for _ in range(6)] for k in range(2)})
                  for n, seen in enumerate(('team', 'team', 'only_you'))]
        self.own.graph_board_share(boards[2], [{'fleet': FLEET, 'member': 'mem3'}])
        with self.own.store.connect() as db:
            rows = [dict(r) for r in db.execute('SELECT * FROM events')]
            people = [r[0] for r in db.execute("SELECT id FROM graph_nodes WHERE kind='person'")]
        threads = sorted({sg.thread_of(r['kind'], json.loads(r['metadata'] or '{}'), r['id']) for r in rows})
        ids = [r['id'] for r in rows]

        def change(db):
            what, one = rng.randrange(9), rng.choice(ids)
            if what == 0:
                db.execute('INSERT OR IGNORE INTO event_projects(event_id,project_id,source,created_at) VALUES(?,?,?,?)', (one, rng.randint(1, 6), 'review', at))
            elif what == 1:
                db.execute('DELETE FROM event_projects WHERE event_id=?', (one,))
            elif what == 2:
                db.execute('UPDATE projects SET closed_at=CASE WHEN closed_at IS NULL THEN ? END WHERE id=?', (at, rng.randint(1, 6)))
            elif what == 3:
                db.execute('UPDATE boards SET visibility=? WHERE id=?', (rng.choice(('team', 'only_you', 'people')), rng.choice(boards)))
            elif what == 4:
                graph.set_project_visibility(db, f'project:{rng.randint(1, 6)}', rng.choice(('team', 'only_you', None)))
            elif what == 5:
                sg.keep_private(db, rng.choice(people), rng.random() < 0.5)
            elif what == 6:
                sg.share_with(db, 'thread', rng.choice(threads), FLEET, rng.choice(([], ['mem3'])))
            elif what == 7:
                db.execute('UPDATE events SET deleted=1-deleted WHERE id=?', (rng.choice(meetings),))
            for thread in rng.sample(threads, 4):
                db.execute('INSERT OR REPLACE INTO share_threads(thread,verdict,hand,sorted_at,at) VALUES(?,?,?,?,?)',
                           (thread, rng.choice((None, 'client', 'client', 'sensitive', 'internal', 'other', 'unsure', 'personal')), rng.choice((None, None, None, 'team', 'private')), at, at))
        self.enterContext(patch.object(sg.timeutil, 'clock', return_value=sg.timeutil.clock()))  # the hour's hold must not end between two readings
        seen, notes = set(), set()
        for _ in range(60):
            with self.own.store.connect() as db:
                change(db)
            with self.own.store.connect() as db:
                with patch.object(sg.Scope, 'items_as_asked', lambda scope, ids: None):
                    whole = self.own.thread_labels(db, rows)
                self.assertEqual(self.own.thread_labels(db, rows), whole)
                few = rng.sample(rows, 5)
                self.assertEqual(self.own.thread_labels(db, few), {r['id']: whole[r['id']] for r in few if r['id'] in whole})
            seen |= {x['view'] for x in whole.values()}
            notes |= {whole[r['id']]['view'] for r in rows if r['kind'].startswith('meeting.') and r['id'] in whole}
        self.assertLessEqual({'team', 'private', 'pending', 'sensitive', 'personal', 'internal', 'other', 'ask'}, seen)
        self.assertLessEqual({'team', 'private', 'pending'}, notes)
        real = graph.project_event_ids
        with self.own.store.connect() as db, patch.object(graph, 'project_event_ids', side_effect=lambda db, ids, among=None: real(db, ids, among)) as asked:
            self.own.thread_labels(db, rows[-20:])
            asked_for = [c.args[2] for c in asked.call_args_list if len(c.args) == 3]
            self.assertEqual(len(asked_for), 1, 'once, all rows together')
            self.assertEqual(len(asked.call_args_list), 1, 'only the messages asked, never every one on a board')

    def board(self, box, name, visibility, projects, stage='Talks'):
        with box.store.connect() as db:
            for project, sources in projects.items():
                graph.label(db, [self.event_id(box, x) for x in sources], project, 'review', timeutil.now())
            graph.save_board(db, {'name': name, 'stages': [stage, 'Signed'], 'about': name, 'visibility': visibility,
                                  'projects': list(projects)}, timeutil.now())
            board = db.execute('SELECT id FROM boards WHERE name=?', (name,)).fetchone()[0]
        with box.store.connect() as db:
            db.isolation_level = None
            graph.build(db, box.config, timeutil.now())
        return board

    def projects_of(self, box):
        return {json.loads(r['body'])['name']: json.loads(r['body']) for r in self.team(box) if r['kind'] == 'project'}

    def test_team_project_summaries_do_not_repeat_withheld_signal_text(self):
        self.olive_mail()
        self.board(self.own, 'Renewals', 'team', {'Renewal: Lee': ['work-1', 'work-3', 'work-4']})
        for index, source in enumerate(('work-3', 'work-4')):
            with self.subTest(source=source):
                with self.own.store.connect() as db:
                    eid = self.event_id(self.own, source)
                    db.execute('UPDATE events SET occurred_at=? WHERE id=?', (ago(0, 2-index), eid))
                    graph.set_stage(db, 'project:1', 'Signed' if index == 0 else 'Talks', 'review', timeutil.now(),
                                    reason='Withheld project reason', event_id=eid, next_step='Withheld project next step')
                self.rounds()
                record = self.projects_of(self.mem)['Renewal: Lee']
                self.assertIsNone(record['why'])
                self.assertIsNone(record['next'])
                self.assertNotIn('Withheld project', json.dumps(self.team(self.mem)))

    def test_same_stage_next_step_uses_its_own_sharing_provenance(self):
        self.olive_mail()
        self.board(self.own, 'Renewals', 'team', {'Renewal: Lee': ['work-1', 'work-3']})
        with self.own.store.connect() as db:
            graph.set_stage(db, 'project:1', 'Signed', 'review', timeutil.now(), reason='Client signed',
                            event_id=self.event_id(self.own, 'work-1'), next_step='Send the client a welcome')
        self.rounds()
        self.assertEqual(self.projects_of(self.mem)['Renewal: Lee']['next'], 'Send the client a welcome')
        with self.own.store.connect() as db:
            graph.set_stage(db, 'project:1', 'Signed', 'review', timeutil.now(), reason='Private health update',
                            event_id=self.event_id(self.own, 'work-3'), next_step='Private follow-up for surgery')
        self.rounds()
        record = self.projects_of(self.mem)['Renewal: Lee']
        self.assertEqual(record['why'], 'Client signed')
        self.assertIsNone(record['next'])
        self.assertNotIn('Private follow-up', json.dumps(self.team(self.mem)))

    def test_explicit_board_sharing_still_includes_its_authorized_sensitive_summary(self):
        self.olive_mail()
        board = self.board(self.own, 'Renewals', 'only_you', {'Renewal: Lee': ['work-1', 'work-3']})
        with self.own.store.connect() as db:
            graph.set_stage(db, 'project:1', 'Signed', 'review', timeutil.now(), reason='Explicit sensitive reason',
                            event_id=self.event_id(self.own, 'work-3'), next_step='Explicit sensitive next step')
        self.own.graph_board_share(board, [{'fleet': FLEET, 'member': 'mem3'}])
        self.rounds()
        record = self.projects_of(self.mem)['Renewal: Lee']
        self.assertEqual(record['why'], 'Explicit sensitive reason')
        self.assertEqual(record['next'], 'Explicit sensitive next step')
        self.assertNotIn('Renewal: Lee', self.projects_of(self.adm))

    def test_an_only_you_board_its_projects_and_their_threads_never_reach_the_team_and_switching_retracts_them(self):
        self.olive_mail()
        board = self.board(self.own, 'Renewals', 'team', {'Renewal: Lee': ['work-1', 'work-2']})
        self.rounds()
        self.assertEqual(self.projects_of(self.mem)['Renewal: Lee']['board'], 'Renewals')
        self.assertIn('Renewal quote', [json.loads(r['body']).get('subject') for r in self.team(self.mem, 'team_mail')])
        with self.own.store.connect() as db:
            self.assertTrue(graph.visible_to_team(db, 'project:1'))
            graph.save_board(db, {'board_id': board, 'name': 'Renewals', 'stages': ['Talks', 'Signed'], 'about': 'Renewals', 'visibility': 'only_you'}, timeutil.now())
            self.assertFalse(graph.visible_to_team(db, 'project:1'))
            self.assertEqual(graph.hidden_project_ids(db), {1})
        self.rounds()
        self.assertEqual(self.projects_of(self.mem), {})
        self.assertNotIn('Renewal quote', [json.loads(r['body']).get('subject') for r in self.team(self.mem, 'team_mail')])
        self.assertNotIn('Lee Park', [json.loads(r['body'])['name'] for r in self.team(self.mem) if r['kind'] == 'person'])
        # The project's own setting wins over its board's, both ways
        with self.own.store.connect() as db:
            graph.set_project_visibility(db, 'project:1', 'team')
            self.assertEqual(graph.hidden_project_ids(db), set())
            graph.set_project_visibility(db, 'project:1', None)
            self.assertEqual(graph.hidden_project_ids(db), {1})
            with self.assertRaises(ValueError):
                graph.set_project_visibility(db, 'project:1', 'everyone')
        with self.own.store.connect() as db:
            view = self.own.team_overview(db)
            self.assertEqual([b['name'] for b in view['boards']], [])

    def test_the_team_view_reads_only_the_rows_it_shows_in_the_same_order(self):
        """It worked out every one of thousands of rows to show sixty."""
        self.olive_mail()
        self.add(self.own, *[mail('work', 200 + i, f'Client {i} <c{i}@client{i}.example>', 'own1@acme.example', 'Quote', BODY, 1 + i, f't-c{i}') for i in range(4)])
        self.add(self.own, *[mail('work', 210 + i, 'Olive <own1@acme.example>', f'c{i}@client{i}.example', 'Re: Quote', 'Thanks.', 1 + i, f't-c{i}') for i in range(4)])
        self.judge(self.own, *[(f'work-{200 + i}', 'client', 'They wrote') for i in range(4)])
        self.rounds()
        for box in (self.own, self.mem):
            with box.store.connect() as db:
                whole = box.team_overview(db)
                self.assertGreater(len(whole['people']), 2)
                with patch.dict(sg.shared_graph_boards.TEAM_ROWS, person=2, org=1), patch.object(sg, 'resolve', wraps=sg.resolve) as worked_out:
                    short = box.team_overview(db)
                self.assertLessEqual(worked_out.call_count, 3)
            self.assertEqual((short['people'], short['orgs'], short['counts']), (whole['people'][:2], whole['orgs'][:1], whole['counts']))
            self.assertEqual([p['strength'] for p in whole['people']], sorted((p['strength'] for p in whole['people']), reverse=True))

    def test_the_team_is_made_ahead_only_once_somebody_opened_it(self):
        """A large team's records are tens of MB: nothing keeps them on a Machine whose owner never opens them."""
        from machine.shared_graph import kept
        self.olive_mail()
        self.rounds()
        kept.KEPT.clear()
        with self.mem.store.connect() as db:
            self.mem.graph_ready(db)
            self.assertFalse(kept.KEPT.items)
            self.mem.team_overview(db)
        with self.mem.store.connect() as db:
            db.execute("UPDATE graph_nodes SET name=name||'x' WHERE id=(SELECT min(id) FROM graph_nodes)")
        with self.mem.store.connect() as db:
            self.mem.graph_ready(db)
            with patch.object(self.mem, '_team_graph') as again:
                self.mem.team_graph(db)
                again.assert_not_called()

    def test_after_a_restart_the_team_is_made_ahead_when_a_page_asked_for_it_lately(self):
        from machine import timing
        from machine.shared_graph import kept
        self.olive_mail()
        self.rounds()
        made = lambda: [k for k in kept.KEPT.items if k[0] == 'team_graph']

        def ready():
            kept.KEPT.clear()  # as after a restart
            self.mem.__dict__.pop('team_asked', None)
            with self.mem.store.connect() as db:
                self.mem.graph_ready(db)
            return bool(made())
        with self.mem.store.connect() as db:
            self.mem.team_graph(db)  # a background round, not a page
            self.mem.graph_ready(db)
        self.assertFalse(ready())
        with patch.object(timing._REQUEST_TIMING, 'value', collections.defaultdict(int, read=True), create=True), self.mem.store.connect() as db:
            self.mem.team_graph(db)
        with self.mem.store.connect() as db:
            self.mem.graph_ready(db)
        self.assertTrue(ready())
        self.mem.set_meta('graph_team_asked', '2020-01-01')
        self.assertFalse(ready())

    def test_a_teammates_news_opens_only_the_records_that_changed(self):
        """Held against a read of everything: one changed, one gone, one new, and one kind for another."""
        from machine.shared_graph import kept, logos
        self.olive_mail()
        self.rounds()

        def read(fresh):
            if fresh:
                kept._RECORDS.clear()
                kept.KEPT.clear()
            with self.mem.store.connect() as db, patch.object(logos, 'without_picture', wraps=logos.without_picture) as opened:
                return kept.team_records(db), opened.call_count

        def change(sql, *args):
            with self.mem.store.connect() as db:
                sg.ensure(db)
                db.execute(sql, args)
        put = 'INSERT OR REPLACE INTO team_records(fleet,member,rid,kind,body,at) VALUES(?,?,?,?,?,?)'
        fleet, who = next((f, m) for f, m in self.mem.team_sources())
        row = lambda rid, kind, **body: (put, fleet, who, rid, kind, json.dumps({'r': rid, 'k': kind, 'name': rid, **body}), '2026-10-01')
        change(*row('p1', 'person', photo_h='a' * 32, photo_key='b' * 32, photo_img='aGk='))
        change(*row('o1', 'org', d=['h1'], logo_h='c' * 32, logo_key='d' * 32, logo_img='aG8='))
        read(True)
        for step, opened in ((row('p1', 'person', role='Buyer'), 1), (row('p2', 'person'), 1), (("DELETE FROM team_records WHERE rid='p2'",), 0),
                             (row('o1', 'project', board='Sales'), 1), (row('o1', 'org', d=['h1'], logo_h='c' * 32, logo_key='d' * 32, logo_img='aG8='), 1),
                             (("UPDATE team_records SET member='mem9' WHERE rid='p1'",), 1), (("UPDATE team_records SET at='2026-10-02'",), 0)):
            change(*step)
            found, count = read(False)
            self.assertEqual(count, opened, step)
            self.assertEqual(found, read(True)[0], step)
        self.assertNotIn('logo_img', next(r for _, _, r in found['items']['org'] if r['r'] == 'o1'))
        self.assertEqual(found['pictures']['by_d'], {'h1': 'd' * 32})
        with self.mem.store.connect() as db:
            self.assertEqual(logos.photo(db, 'd' * 32), (b'ho', 'image/png'))
            self.assertIsNone(logos.photo(db, 'b' * 32))  # its record has none any more

    def test_the_team_view_answers_before_the_first_graph_round(self):
        """The Team view on a Machine with no graph secret yet (no Graph round since it joined) and its share tables
        new: it shares nothing yet, and it answers at once. It used to make the secret on a second connection while
        its own read's connection held the share tables' first write, and waited out the database's timeout."""
        box = self.machine('new9')
        with box.store.connect() as db:
            sg.ensure(db)
            self.assertFalse(db.in_transaction)  # its own setup writes are committed, not held for the read
            view = box.team_overview(db)  # was: sqlite3.OperationalError, database is locked, after 20 s
        self.assertEqual(view['people'], [])
        self.assertTrue(box.meta('graph_secret'))
        with box.store.connect() as db:
            db.execute('BEGIN')
            db.execute("DELETE FROM share_meta WHERE key='sorter'")
            sg.ensure(db)  # inside a caller's transaction: its writes stay the caller's to commit or roll back
            self.assertTrue(db.in_transaction)
            db.rollback()

    def test_a_teammates_board_tile_says_what_happened_and_whether_it_is_yours(self):
        """On a teammate's Machine a shared board's tile carries its newest shared line (not only its owner's name), and
        Mine / Needs me: on a thread of it, or an open to-do about it. Nothing more is shared for it."""
        self.olive_mail()
        self.add(self.own, mail('work', 8, 'Kim Lo <kim@buyer.example>', 'own1@acme.example', 'Pilot terms', 'Can we start the pilot Monday?', 1, 't-pilot',
                                cc='mem3@acme.example'))
        self.judge(self.own, ('work-8', 'client', 'Kim asked to start the pilot Monday'))
        self.board(self.own, 'Renewals', 'team', {'Renewal: Lee': ['work-1'], 'Hire: Ada': ['work-4'], 'Pilot: Kim': ['work-8']})
        self.rounds()
        sent = json.dumps(self.team(self.mem))
        with self.mem.store.connect() as db:
            board = next(b for b in self.mem.team_overview(db)['boards'] if b['name'] == 'Renewals')
        tiles = {p['name']: p for p in board['projects']}
        self.assertEqual(tiles['Renewal: Lee']['line'], 'Lee asked for the renewal quote')
        self.assertTrue(tiles['Renewal: Lee']['line_at'])
        self.assertNotIn('line', tiles['Hire: Ada'])  # nothing of it was shared: its stage and date say what happened
        self.assertEqual((tiles['Renewal: Lee']['yours'], tiles['Renewal: Lee']['needs_you']), (False, False))
        self.assertEqual((tiles['Pilot: Kim']['yours'], tiles['Pilot: Kim']['needs_you']), (True, True))  # cc'd, and Kim wrote last
        with self.mem.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at,project) VALUES('c1','c1','Call Lee','',"
                       "'[]','[]','pending',?,'Renewal: Lee')", (timeutil.now(),))
        with self.mem.store.connect() as db:
            view = self.mem.team_overview(db)
            tiles = {p['name']: p for b in view['boards'] for p in b['projects']}
        self.assertEqual((tiles['Renewal: Lee']['yours'], tiles['Renewal: Lee']['needs_you']), (True, True))
        # The team's list says the same (Mine / Needs me / All on the List as on the Board), and a tile has a state
        listed = {p['name']: p for p in view['projects']}
        for name in ('Renewal: Lee', 'Pilot: Kim', 'Hire: Ada'):
            self.assertEqual((listed[name]['yours'], listed[name]['needs_you']), (tiles[name]['yours'], tiles[name]['needs_you']), name)
            self.assertEqual(tiles[name]['state'], 'active')
        self.assertEqual(json.dumps(self.team(self.mem)), sent)  # what was shared stays as it was

    def test_a_teammates_board_tile_and_organization_show_its_logo(self):
        """A teammate's tile and organization show the logo the sharing Machine shows: a LinkedIn company logo goes with
        the record, any other address never does."""
        logo = 'https://media.licdn.com/dms/image/v2/C4D0BAQ/company-logo_200_200/0/1/client_logo?e=2147483647&v=beta&t=Ab_c-1'
        self.olive_mail()
        with self.own.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO org_profiles(domain,status,profile,fetched_at) VALUES('client.example','found',?,?)",
                       (json.dumps({'name': 'Client Co', 'logo': logo}), timeutil.now()))
        self.board(self.own, 'Renewals', 'team', {'Renewal: Lee': ['work-1']})
        with self.own.store.connect() as db:
            db.execute("UPDATE projects SET org='client.example' WHERE name='Renewal: Lee'")
        self.rounds()
        self.assertEqual(self.projects_of(self.mem)['Renewal: Lee']['org']['logo'], logo)
        with self.mem.store.connect() as db:
            view = self.mem.team_overview(db)
        tile = next(p for b in view['boards'] for p in b['projects'] if p['name'] == 'Renewal: Lee')
        self.assertEqual(tile['org']['logo'], logo)
        self.assertEqual(next(o for o in view['orgs'] if o.get('team_only'))['profile']['logo'], logo)
        # Only a LinkedIn company logo: a teammate's Machine never loads another address a teammate sent
        for bad in ('https://track.example/p.png', 'http://media.licdn.com/dms/image/x', 'https://media.licdn.com.evil.example/dms/image/x',
                    'https://static.licdn.com/aero-v1/sc/h/ghost', 'https://media.licdn.com/dms/image/x"onerror="y'):
            self.assertIsNone(sg.team_logo(bad), bad)
            cleaned = sg._clean_record({'r': 'a' * 32, 't': 'project', 'name': 'P', 'org': {'name': 'Client Co', 'd': 'b' * 32, 'logo': bad}})
            self.assertNotIn('logo', cleaned['org'])
            self.assertNotIn('logo', sg._clean_record({'r': 'a' * 32, 't': 'org', 'name': 'Client Co', 'd': ['b' * 32], 'logo': bad}))

    def test_a_board_says_whose_it_is_and_who_sees_it_and_its_owner_sees_what_stays_with_them(self):
        """A teammate's board says whose it is and whether the whole team has it or it was shared with them by name; the
        owner's says which of its projects never went (kept private here), so a teammate's board having fewer is no riddle."""
        deals = self.deal_board()
        self.board(self.own, 'Renewals', 'team', {'Renewal: Lee': ['work-1'], 'Hire: Ada': ['work-4']})
        with self.own.store.connect() as db:
            renewals = db.execute("SELECT id FROM boards WHERE name='Renewals'").fetchone()[0]
            kept = db.execute("SELECT id FROM projects WHERE name='Hire: Ada'").fetchone()[0]
            sg.keep_private(db, 'project:%d' % kept)
            self.assertIsNone(self.own.projects_went(db, ['project:%d' % kept]))  # nothing went yet: no project stays back
        self.own.graph_board_share(deals, [{'fleet': FLEET, 'member': 'mem3'}])
        self.rounds()
        with self.mem.store.connect() as db:
            boards = {b['name']: b for b in self.mem.team_overview(db)['boards']}
        self.assertEqual((boards['Renewals']['by'], boards['Renewals']['seen']), (['Olive'], 'team'))
        self.assertEqual((boards['Acquisition conversations']['by'], boards['Acquisition conversations']['seen']), (['Olive'], 'people'))
        self.assertNotIn('Hire: Ada', [p['name'] for p in boards['Renewals']['projects']])
        with self.mem.store.connect() as db:  # its organization links to the page this Machine has of it
            lee = next(p for p in boards['Renewals']['projects'] if p['name'] == 'Renewal: Lee')
            detail = self.mem.team_detail(db, lee['id'])
            self.assertEqual(detail['org_name'], 'Client')
            self.assertEqual(self.mem.team_detail(db, detail['org'])['name'], 'Client')
        with self.adm.store.connect() as db:
            self.assertNotIn('Acquisition conversations', [b['name'] for b in self.adm.team_overview(db)['boards']])  # Ada isn't on it
        with self.own.store.connect() as db:
            nodes = ['project:' + str(r[0]) for r in db.execute('SELECT id FROM projects WHERE board_id IN (?,?)', (renewals, deals))]
            went = self.own.projects_went(db, nodes)
        self.assertEqual(set(nodes) - went, {'project:%d' % kept})  # the deal went to Mo by name; Ada's hire stays with Olive

    def site_logo(self, box, domain, data):
        """A logo saved from an organization's own site (enrichment.site_logos_step), then the Graph built again."""
        with box.store.connect() as db:
            db.execute('INSERT OR REPLACE INTO person_photos(identifier,key,type,data,saved_at) VALUES(?,?,?,?,?)',
                       ('logo:' + domain, enrichment.photo_key('logo:' + domain), 'image/png', data, timeutil.now()))
        self.add(box)

    def test_a_logo_from_an_organizations_own_site_goes_as_a_small_picture_once_and_again_only_when_it_changes(self):
        """A teammate sees the organization's own site's logo: a new PNG of its pixels only, at most 64 pixels, with
        the organization's record; never the site's address. It goes once, not in each round or daily snapshot, and
        again when it changes. The receiving Machine shows it from its own address."""
        from machine.people import logo_image
        from test_logo_image import chunk, png
        self.olive_mail()
        source = png(160, 160, extra=chunk(b'tEXt', b'Source\x00https://www.client.example/apple-touch-icon.png'))
        self.site_logo(self.own, 'client.example', source)
        self.board(self.own, 'Renewals', 'team', {'Renewal: Lee': ['work-1']})
        with self.own.store.connect() as db:
            db.execute("UPDATE projects SET org='client.example' WHERE name='Renewal: Lee'")
        bodies = []
        put = self.own._put
        spy = lambda group, me, kind, body, to, **kw: (bodies.append((kind, json.dumps(body))), put(group, me, kind, body, to, **kw))[1]
        with patch.object(self.own, '_put', side_effect=spy):
            self.rounds(3)
            with_picture = [b for k, b in bodies if '"logo_img"' in b]
            self.assertEqual(len(with_picture), 1, 'once, not each round')
            records = ''.join(b for k, b in bodies if k in ('snapshot', 'delta'))
            self.assertNotIn('client.example', records)  # neither the site's address nor its domain (a shared thread's mail has its own)
            self.assertNotIn('apple-touch-icon', records)
            org = next(r for k, b in bodies if k in ('snapshot', 'delta') for r in json.loads(b)['records'] if r.get('logo_img'))
            self.assertLessEqual(len(org['logo_img']), logo_image.MAX_BYTES * 4 // 3 + 4)
            self.assertEqual(org['t'], 'org')
            # the daily snapshot: the record again, its picture not
            state = self.own.meta('graph_out:' + FLEET)
            self.own.set_meta('graph_out:' + FLEET, {**state, 'snapshot_at': 0})
            went = len(bodies)
            self.rounds()
            self.assertIn('snapshot', [k for k, _ in bodies[went:]])
            self.assertEqual(len([b for k, b in bodies if '"logo_img"' in b]), 1)
        with self.mem.store.connect() as db:
            view = self.mem.team_overview(db)
            tile = next(p for b in view['boards'] for p in b['projects'] if p['name'] == 'Renewal: Lee')
            logo = tile['org']['logo']
            self.assertRegex(logo, r'^api/person-photo\?p=[0-9a-f]{32}$')
            self.assertEqual(next(o for o in view['orgs'] if o.get('team_only'))['profile']['logo'], logo)
            served, kind = sgl.photo(db, logo[-32:])
        self.assertEqual(kind, 'image/png')
        self.assertEqual(logo_image.decode_png(served, max_side=64, strict=True)[:2], (64, 64))
        self.assertNotIn(b'client.example', served)
        # a new logo on the site: the picture goes again, once
        bodies.clear()
        self.site_logo(self.own, 'client.example', png(48, 48, rgba=bytes((10, 20, 30, 255)) * 48 * 48))
        with patch.object(self.own, '_put', side_effect=spy):
            self.rounds(3)
        self.assertEqual(len([b for k, b in bodies if '"logo_img"' in b]), 1)
        with self.mem.store.connect() as db:
            view = self.mem.team_overview(db)
            logo = next(o for o in view['orgs'] if o.get('team_only'))['profile']['logo']
            self.assertEqual(logo_image.decode_png(sgl.photo(db, logo[-32:])[0], strict=True)[:3],
                             (48, 48, bytes((10, 20, 30, 255)) * 48 * 48))
        # the Machine that knows the organization itself shows its own logo first
        own_logo = 'https://media.licdn.com/dms/image/v2/C4D/company-logo_200_200/0/1/own?e=1&v=beta&t=x'
        self.add(self.mem, mail('work', 9, 'Lee Park <lee@client.example>', 'mem3@acme.example', 'Hello', 'Hi Mo', 1, 't-mo'))
        with self.mem.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO org_profiles(domain,status,profile,fetched_at) VALUES('client.example','found',?,?)",
                       (json.dumps({'name': 'Client Co', 'logo': own_logo}), timeutil.now()))
        self.add(self.mem)
        with self.mem.store.connect() as db:
            view = self.mem.team_overview(db)
        self.assertEqual(next(p for b in view['boards'] for p in b['projects'] if p['name'] == 'Renewal: Lee')['org']['logo'], own_logo)

    def test_a_teammates_logo_picture_is_checked_and_drawn_again_and_a_picture_the_owner_set_never_goes(self):
        from machine.people import logo_image
        from test_logo_image import chunk, png
        good = logo_image.thumbnail(png(64, 64), 'image/png')
        record = lambda img: sg._clean_record({'r': 'a' * 32, 't': 'org', 'name': 'Client Co', 'd': ['b' * 32], 'logo_h': 'c' * 32, 'logo_img': img})
        cleaned = record(nc.b64(good))
        self.assertEqual(logo_image.decode_png(nc.unb64(cleaned['logo_img']), strict=True), logo_image.decode_png(good, strict=True))
        self.assertRegex(cleaned['logo_key'], '^[0-9a-f]{32}$')
        svg = b'<svg xmlns="http://www.w3.org/2000/svg"><script>alert(1)</script></svg>'
        for why, img in {'oversized': nc.b64(good + b'\x00' * 9000), 'svg with script': nc.b64(svg), 'polyglot': nc.b64(good + b'<script>alert(1)</script>'),
                         'jpeg': nc.b64(b'\xff\xd8\xff\xe0' + b'\x00' * 100), 'too big': nc.b64(png(200, 200)),
                         'text chunk': nc.b64(png(8, 8, extra=chunk(b'tEXt', b'a\x00b'))), 'not base64': '<img src=x onerror=alert(1)>', 'not text': 5}.items():
            cleaned = record(img)
            self.assertNotIn('logo_img', cleaned, why)
            self.assertNotIn('logo_key', cleaned, why)
        self.assertNotIn('logo_h', sg._clean_record({'r': 'a' * 32, 't': 'org', 'name': 'C', 'd': [], 'logo_h': 'x"><script>'}))
        # Only a logo saved from the organization's own site: a picture the owner set is never read for it
        with self.own.store.connect() as db:
            db.execute("INSERT INTO person_photos(identifier,key,type,data,saved_at) VALUES('pic:x',?,'image/png',?,?)", ('d' * 32, png(8, 8), timeutil.now()))
            self.assertIsNone(sgl.site_logo_thumb(db, 'api/person-photo?p=' + 'd' * 32))
            self.assertIsNone(sgl.site_logo_thumb(db, 'https://client.example/logo.png'))

    def test_a_project_on_a_team_board_goes_with_its_board_record_before_any_thread_of_it_is_shared(self):
        self.olive_mail()
        self.board(self.own, 'Hiring', 'team', {'Hire: Ada': ['work-4']}, stage='Screening')  # only colleagues on it
        self.rounds()
        project = self.projects_of(self.mem)['Hire: Ada']
        self.assertEqual((project['board'], project['stage'], project['timeline'], project['threads']), ('Hiring', 'Screening', [], []))
        self.assertNotIn('Standup', [json.loads(r['body']).get('subject') for r in self.team(self.mem, 'team_mail')])

    def test_a_teammates_board_keeps_the_owners_order_days_and_unanswered_mail_from_shared_threads_only(self):
        """A shared board on a teammate's Machine sorts like the owner's (newest move first), counts each project's days in
        its stage, and how long the owner's last message went unanswered: only from shared threads, so a sensitive
        thread's timing never goes."""
        def sent(n, title, days, thread):
            m = mail('work', n, 'Olive <own1@acme.example>', 'lee@client.example', title, 'Any news?', days, thread)
            m['metadata']['labels'] = ['SENT']
            return m
        self.olive_mail()
        self.add(self.own, sent(9, 'Re: Renewal quote', 1, 't-renewal'), sent(10, 'Re: A personal note', 1, 't-health'))
        self.board(self.own, 'Renewals', 'team', {'Renewal: Lee': ['work-1', 'work-9'], 'Note: Lee': ['work-3', 'work-10']})
        with self.own.store.connect() as db:
            db.execute("UPDATE projects SET stage_at=? WHERE name='Renewal: Lee'", (ago(5),))
            db.execute("UPDATE projects SET stage_at=? WHERE name='Note: Lee'", (ago(2),))
        self.rounds()
        records = self.projects_of(self.mem)
        self.assertTrue(records['Renewal: Lee']['waiting'])
        self.assertIsNone(records['Note: Lee'].get('waiting'))  # its thread is sensitive: nothing of it goes
        with self.mem.store.connect() as db:
            board = next(b for b in self.mem.team_overview(db)['boards'] if b['name'] == 'Renewals')
        self.assertEqual([p['name'] for p in board['projects']], ['Note: Lee', 'Renewal: Lee'])
        tiles = {p['name']: p for p in board['projects']}
        self.assertEqual((tiles['Renewal: Lee']['days'], tiles['Note: Lee']['days']), (5, 2))
        self.assertEqual((tiles['Renewal: Lee']['no_reply_days'], tiles['Note: Lee']['no_reply_days']), (1, None))

    def test_the_first_share_goes_an_hour_after_the_owner_is_told_with_no_start_now(self):
        told = []
        self.own.tell = lambda text, anchor: told.append((text, anchor))
        for box in (self.adm, self.mem):
            box.set_meta('graph_start:' + FLEET, {'shown': timeutil.now(), 'started': timeutil.now()})
        self.own.set_meta('graph_start:' + FLEET, None)  # Olive's Machine, about to share with the team for the first time
        self.olive_mail()
        self.rounds()
        self.assertEqual(self.team(self.mem, 'team_mail'), [])  # the hour to look it over first
        self.assertEqual(told, [('Your Work goes to Acme within the hour. Look it over and keep anything private first.', 'shared-' + FLEET)])
        self.rounds()
        self.assertEqual(len(told), 1)  # told once: nothing to answer
        self.assertFalse(self.own.sharing()[0]['started'])
        people = {p['name']: p['state'] for p in self.adm.sharing()[0]['people']}  # an admin sees who hasn't shared yet
        self.assertEqual(people['Olive'], 'not_started')
        with self.own.store.connect() as db:
            sg.ensure(db)
        view = self.own.graph_overview(FLEET)
        self.assertEqual(view['preview']['threads'], 1)
        self.assertEqual(view['preview']['orgs'][0]['key'], '@client.example')
        self.assertTrue(all(x['why'].startswith('Goes within the hour') for x in view['threads']))
        start = self.own.meta('graph_start:' + FLEET)
        start['look'] = ago(0, 2)  # the hour went by, nobody tapped anything
        self.own.set_meta('graph_start:' + FLEET, start)
        self.rounds()
        self.assertIn(BODY, json.dumps(self.team(self.mem, 'team_mail')))
        self.assertTrue(self.own.sharing()[0]['started'])
        self.assertEqual({p['name']: p['state'] for p in self.adm.sharing()[0]['people']}['Olive'], 'sharing')
        self.assertEqual(len(told), 1)

    def test_the_first_share_skips_the_hour_on_start_now_and_an_updated_machine_gets_its_hour_too(self):
        for box in (self.adm, self.mem):
            box.set_meta('graph_start:' + FLEET, {'shown': timeutil.now(), 'started': timeutil.now()})
        self.own.set_meta('graph_start:' + FLEET, {'shown': ago(9)})  # waited for Start now before this version
        self.olive_mail()
        self.rounds()
        self.assertEqual(self.team(self.mem, 'team_mail'), [])  # an hour from now, not at once
        self.own.graph_start(FLEET)
        self.rounds()
        self.assertIn(BODY, json.dumps(self.team(self.mem, 'team_mail')))

    def test_the_first_share_keeps_what_its_owner_keeps_private_in_the_hour(self):
        for box in (self.adm, self.mem):
            box.set_meta('graph_start:' + FLEET, {'shown': timeutil.now(), 'started': timeutil.now()})
        self.olive_mail()
        self.rounds()
        self.own.graph_rule('@client.example', 'private', 'Client')
        start = self.own.meta('graph_start:' + FLEET)
        start['look'] = ago(0, 2)
        self.own.set_meta('graph_start:' + FLEET, start)
        self.rounds()
        self.assertTrue(self.own.sharing()[0]['started'])
        self.assertNotIn(BODY, json.dumps(self.team(self.mem, 'team_mail')))

    # -- all the Work history, a batch at a time
    def client_threads(self, box, n, days):
        self.add(box, *[mail('work', 100 + i, 'Lee Park <lee@client.example>', box.email, f'Order {i}', f'Order number {i}', days + i, f't-order-{i}')
                        for i in range(n)])
        self.judge(box, *[(f'work-{100 + i}', 'client', f'Lee placed order {i}') for i in range(n)])

    def mail_puts(self, box, kind='mail'):
        return [c[3]['blob']['header'] for c in self.net.calls
                if c[0] == box.member_id and c[2] == '/graph' and c[3] and c[3].get('op') == 'put' and c[3]['blob']['header']['kind'] == kind]

    def test_history_goes_as_far_back_as_the_machine_has_it(self):
        self.client_threads(self.own, 2, 500)  # well past a year
        self.rounds()
        subjects = {json.loads(r['body']).get('subject') for r in self.team(self.mem, 'team_mail')}
        self.assertEqual(subjects, {'Order 0', 'Order 1'})

    def test_the_backfill_is_batched_newest_first_and_resumes_where_it_stopped(self):
        self.client_threads(self.own, 6, 10)
        hour = sg.PER_HOUR
        sg.PER_HOUR = 4; self.addCleanup(setattr, sg, 'PER_HOUR', hour)
        self.own.set_meta('graph_puts', [])
        self.own.graph_round(force=True)  # the snapshot and three threads
        for box in (self.adm, self.mem):
            box.graph_round(force=True)
        first = sorted(json.loads(r['body'])['subject'] for r in self.team(self.mem, 'team_mail'))
        self.assertEqual(first, ['Order 0', 'Order 1', 'Order 2'])  # the newest
        self.own.graph_round(force=True)
        self.assertEqual(len(self.mail_puts(self.own)), 3)  # the budget is spent: nothing more this hour
        self.own.set_meta('graph_puts', [])  # an hour later
        self.rounds()
        self.assertEqual(len({json.loads(r['body'])['subject'] for r in self.team(self.mem, 'team_mail')}), 6)
        tags = [h['tag'] for h in self.mail_puts(self.own)]
        self.assertEqual(len(tags), len(set(tags)))  # each thread went once

    def test_the_history_pass_judges_old_threads_through_the_same_labels(self):
        self.add(self.own, mail('work', 7, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Old order', BODY, 300, 't-old'),
                 mail('work', 8, 'Ada <adm2@acme.example>', 'own1@acme.example', 'Old standup', INTERNAL, 300, 't-old-standup'))
        waiting = self.own.graph_unjudged()
        self.assertEqual([t['subject'] for t in waiting], ['Old order'])  # colleagues only: never asked about, never shared
        run = 'r' * 32
        with self.own.store.connect() as db:
            db.execute("INSERT INTO profile_runs(run_id,status,started_at,updated_at,evidence,kind,auto) VALUES(?,'running',?,?,?,'share',1)",
                       (run, timeutil.now(), timeutil.now(), json.dumps({'threads': waiting, 'page_size': 20})))
        self.assertEqual(self.own.store.profile_evidence(1, machine_store_profile.PROFILE_SESSION_PREFIX + run)['threads'][0]['subject'], 'Old order')
        with self.assertRaises(ValueError):  # only threads this pass was given
            self.own.store.save_profile({'team': [{'event_id': self.event_id(self.own, 'work-8'), 'share': 'client', 'line': 'x'}]}, machine_store_profile.PROFILE_SESSION_PREFIX + run)
        self.own.store.save_profile({'team': [{'event_id': waiting[0]['event_id'], 'share': 'client', 'line': 'Lee placed an old order'}]},
                                    machine_store_profile.PROFILE_SESSION_PREFIX + run)
        self.assertEqual(self.own.graph_unjudged(), [])
        self.rounds()
        self.assertIn('Old order', {json.loads(r['body']).get('subject') for r in self.team(self.mem, 'team_mail')})

    # -- attachments go with a whole client thread
    def files(self, box, big=False):
        asked = []
        def fetch(event_id, part=None):
            asked.append((event_id, part))
            if part is None:
                return [{'id': 'p1', 'name': 'quote.pdf', 'mime': 'application/pdf', 'size': 9, 'kind': 'file'},
                        {'id': 'p2', 'name': 'logo.png', 'mime': 'image/png', 'size': 10, 'kind': 'file', 'inline': True},
                        {'id': 'p3', 'name': 'all-hands.mp4', 'mime': 'video/mp4', 'size': sg.MAX_FILE + 1, 'kind': 'file'}]
            return b'%PDF-1.4 ' if part == 'p1' else b'x' * (sg.MAX_FILE + 1)
        box.mail_files = fetch
        return asked

    def test_attachments_go_with_a_shared_client_thread_sealed_and_never_with_a_sensitive_one(self):
        self.olive_mail()
        asked = self.files(self.own)
        self.rounds()
        renewal, health = self.event_id(self.own, 'work-1'), self.event_id(self.own, 'work-3')
        self.assertNotIn(health, [e for e, _ in asked])  # a sensitive thread: no files, not even looked up
        self.assertNotIn('p3', [p for _, p in asked])  # too large: not even read
        with self.mem.store.connect() as db:
            rows = db.execute('SELECT fleet,member,tag,body FROM team_mail').fetchall()
            tid = next(f"{r['fleet']}:{r['member']}:{r['tag']}" for r in rows if not json.loads(r['body']).get('private'))
            thread = self.mem.team_thread(db, tid)
            listed = thread['messages'][0]['attachments']
            self.assertEqual([(x['name'], bool(x.get('file')), bool(x.get('too_large'))) for x in listed],
                             [('quote.pdf', True, False), ('all-hands.mp4', False, True)])
            self.assertEqual(self.mem.team_file(db, tid, listed[0]['file']), (b'%PDF-1.4 ', 'application/pdf', 'quote.pdf'))
            with self.assertRaises(ValueError):
                self.mem.team_file(db, tid, 'f' * 32)
        self.assertNotIn(nc.b64(b'%PDF-1.4 '), json.dumps(self.net.blobs))  # the Network had it sealed only
        self.assertNotIn('quote.pdf', json.dumps(self.net.blobs))
        files = len(self.mail_puts(self.own, 'file'))
        self.assertEqual(files, 2)  # one per message that has it
        self.rounds()
        self.assertEqual(len(self.mail_puts(self.own, 'file')), files)  # once, not every round

    def test_a_careful_fleet_shares_client_threads_without_their_attachments(self):
        self.net.level = 'careful'  # the Fleet's security level (machine/security_levels.py)
        self.olive_mail()
        asked = self.files(self.own)
        self.rounds()
        self.assertFalse([p for _, p in asked if p])  # no attachment is even read
        self.assertEqual(self.mail_puts(self.own, 'file'), [])
        with self.mem.store.connect() as db:
            rows = db.execute('SELECT fleet,member,tag,body FROM team_mail').fetchall()
            tid = next(f"{r['fleet']}:{r['member']}:{r['tag']}" for r in rows if not json.loads(r['body']).get('private'))
            listed = self.mem.team_thread(db, tid)['messages'][0]['attachments']
        self.assertEqual([(x['name'], bool(x.get('file')), bool(x.get('not_shared'))) for x in listed],
                         [('quote.pdf', False, True), ('all-hands.mp4', False, True)])

    # -- stopping takes an admin's OK, like in any CRM
    def test_stopping_needs_an_admins_ok_and_what_went_before_stays(self):
        self.olive_mail()
        self.rounds()
        self.assertEqual(self.own.graph_optout(FLEET, True)['off'], 'asked')
        self.add(self.own, mail('work', 20, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Asked meanwhile', BODY, 0, 't-meanwhile'))
        self.judge(self.own, ('work-20', 'client', 'Lee wrote again'))
        self.rounds()
        subjects = lambda: {json.loads(r['body']).get('subject') for r in self.team(self.mem, 'team_mail')}
        self.assertIn('Asked meanwhile', subjects())  # still on until an admin agrees
        self.assertFalse([p for p in self.own._prompts() if p['kind'] == 'optout'])  # nobody approves their own
        self.assertFalse([p for p in self.mem._prompts() if p['kind'] == 'optout'])  # not an admin
        self.assertEqual(self.ok(self.adm, 'optout', 'Olive'), {'ok': True, 'done': True})
        self.rounds()
        self.assertEqual(self.own.sharing()[0]['off'], 'off')
        self.add(self.own, mail('work', 21, 'Lee Park <lee@client.example>', 'own1@acme.example', 'After the OK', BODY, 0, 't-after'))
        self.judge(self.own, ('work-21', 'client', 'Lee wrote after'))
        self.rounds()
        self.assertNotIn('After the OK', subjects())
        self.assertIn('Renewal quote', subjects())  # what was shared before stays with the Fleet
        self.assertEqual(self.own.graph_optout(FLEET, False)['off'], None)  # sharing again: at once
        self.rounds()
        self.assertIn('After the OK', subjects())

    def test_the_network_cant_stop_someones_sharing(self):
        self.olive_mail()
        self.rounds()
        self.own.graph_optout(FLEET, True)
        wish = self.own.meta('graph_off:' + FLEET)['at']
        forged = ft.sign(self.mem._private(), ft.optout(FLEET, 'own1', self.net.keys['own1']['sign'], 'mem3', wish, timeutil.now()))  # not an admin
        own_ok = ft.sign(self.own._private(), ft.optout(FLEET, 'own1', self.net.keys['own1']['sign'], 'own1', wish, timeutil.now()))  # their own
        other = ft.sign(self.adm._private(), ft.optout(FLEET, 'own1', self.net.keys['own1']['sign'], 'adm2', 'an earlier ask', timeutil.now()))
        self.net.trust += [forged, own_ok, other]
        self.rounds()
        self.assertEqual(self.own.sharing()[0]['off'], 'asked')

    def test_member_who_left_gets_no_new_updates(self):
        self.olive_mail()
        self.rounds()
        self.assertTrue(self.team(self.mem))
        before = len(self.net.wraps)
        del self.net.people['mem3']
        self.rounds()
        self.add(self.own, mail('work', 7, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Signed', 'Signed order form attached.', 0, 't-renewal'))
        self.judge(self.own, ('work-7', 'client', 'Lee signed the order form'))
        self.rounds()
        self.assertFalse([w for w in self.net.wraps[before:] if w[1] == 'mem3'])
        later = [c[3]['blob'] for c in self.net.calls if c[2] == '/graph' and c[3] and c[3].get('op') == 'put'
                 and c[3]['blob']['header']['id'] not in {w[0] for w in self.net.wraps[:before]}]
        self.assertTrue(later)
        self.assertFalse([b for b in later if 'mem3' in b['wraps'] or 'mem3' in b['header']['to']])  # nothing sealed for them at all
        self.assertEqual(self.team(self.mem), [])  # and their Machine dropped what it had of this Fleet
        self.assertEqual(self.team(self.mem, 'team_mail'), [])
        kv_now, _ = self.own.graph_key(FLEET)
        self.assertNotIn('mem3', self.own.graph_keys(FLEET)[kv_now]['to'])  # a new graph key, without them

    def test_what_someone_who_left_shared_stays_with_the_fleet(self):
        self.add(self.mem, mail('work', 8, 'Kim Wu <kim@globex.example>', 'mem3@acme.example', 'Pilot', 'Pilot starts Monday.', 2, 't-pilot'))
        self.judge(self.mem, ('work-8', 'client', 'Kim confirmed the pilot'))
        self.rounds()
        self.assertIn('Kim Wu', json.dumps(self.team(self.own)))
        del self.net.people['mem3']
        self.rounds()
        self.assertIn('Kim Wu', json.dumps(self.team(self.own)))
        with self.own.store.connect() as db:
            self.assertTrue(db.execute('SELECT left_at FROM team_sources WHERE member=?', ('mem3',)).fetchone()['left_at'])
            self.assertIn('(left)', self.own.team_overview(db)['people'][0]['via'])

    # -- the Network as a mailbox, and catching up Machine to Machine
    def away(self, box, days):
        """A Machine that was off for this many days: the Network let go of what waited for it."""
        self.net.expire(box.member_id)
        box.set_meta('graph_fetched_at', ago(days))
        want = box.meta('graph_want:' + FLEET)
        if want:
            box.set_meta('graph_want:' + FLEET, {**want, 'at': ago(days)})

    def relays(self, to=None):
        return [c for c in self.net.calls if c[2] == '/graph' and c[3] and c[3].get('op') == 'relay' and (to is None or to in c[3]['wraps'])]

    def test_a_blob_goes_from_the_network_once_every_machine_took_it(self):
        self.olive_mail()
        self.rounds()
        for box in self.boxes:
            box.graph_fetch()
        self.assertEqual(self.net.held(), set())  # each Machine took what was sealed for it: the Network keeps nothing
        self.assertIn('Renewal quote', json.dumps([json.loads(r['body']) for r in self.team(self.mem, 'team_mail')]))
        kept = {r['kind'] for r in self.team(self.mem, 'team_blobs')}
        self.assertTrue({'snapshot', 'mail'} <= kept)  # the Machines keep it, to pass on to a teammate who missed it
        self.assertFalse(kept & {'key', 'ask', 'want'})

    def test_a_machine_away_longer_than_the_network_keeps_catches_up_from_a_teammate(self):
        self.boxes.remove(self.mem)  # away
        self.olive_mail()
        self.add(self.adm, mail('work', 9, 'Kim Wu <kim@globex.example>', 'adm2@acme.example', 'Pilot', 'Pilot starts Monday.', 1, 't-pilot'))
        self.judge(self.adm, ('work-9', 'client', 'Kim confirmed the pilot'))
        self.rounds()
        self.away(self.mem, 40)  # 30 days on: what waited for it is gone
        self.assertEqual(self.team(self.mem, 'team_mail'), [])
        self.boxes.append(self.mem)
        self.rounds(3)
        threads = json.dumps([json.loads(r['body']) for r in self.team(self.mem, 'team_mail')])
        self.assertIn('Renewal quote', threads)
        self.assertIn('Pilot', threads)
        names = json.dumps(self.team(self.mem))
        self.assertIn('Lee Park', names)
        self.assertIn('Kim Wu', names)
        self.assertTrue(self.relays('mem3'))  # passed on by teammates' Machines, still signed by their publishers
        self.assertNotIn(HEALTH, json.dumps(self.net.calls) + json.dumps(self.net.blobs))
        self.assertFalse([c for c in self.relays() if c[3]['blob']['header']['kind'] not in ('snapshot', 'delta', 'mail', 'file')])

    def test_a_new_member_gets_what_went_before_from_teammates(self):
        self.olive_mail()
        self.add(self.mem, mail('work', 8, 'Kim Wu <kim@globex.example>', 'mem3@acme.example', 'Pilot', 'Pilot starts Monday.', 2, 't-pilot'))
        self.judge(self.mem, ('work-8', 'client', 'Kim confirmed the pilot'))
        self.rounds()
        del self.net.people['mem3']  # Mo leaves: what they shared stays with the Fleet
        self.boxes.remove(self.mem)
        self.rounds()
        self.net.people['mem4'] = ('Noor', 'member')
        noor = self.machine('mem4'); self.boxes.append(noor)
        self.rounds()
        self.ok(self.adm, 'member', 'Noor')
        before = len(self.net.calls)
        self.rounds(4)
        threads = json.dumps([json.loads(r['body']) for r in self.team(noor, 'team_mail')])
        self.assertIn('Renewal quote', threads)
        self.assertIn('Pilot', threads)  # from someone who left, passed on by an admin's Machine
        self.assertIn('Lee Park', json.dumps(self.team(noor)))
        mo = [c for c in self.relays('mem4') if c[3]['blob']['header']['from'] == 'mem3']
        self.assertTrue(mo)
        self.assertEqual({c[0] for c in mo} - {'own1', 'adm2'}, set())
        later = [c[3]['blob']['header'] for c in self.net.calls[before:] if c[2] == '/graph' and c[3] and c[3].get('op') == 'put']
        self.assertFalse([h for h in later if h['kind'] == 'mail'])  # nobody published their threads again for Noor

    def test_a_signal_deleted_at_its_source_never_reaches_a_new_teammate_in_an_old_snapshot(self):
        # The Network passes on each publisher's last snapshot and the deltas since. A delta taking a deleted signal's
        # records back left the snapshot before it, with what that signal said, to be passed on to someone new.
        self.olive_mail()
        self.rounds()
        old = max(r['seq'] for r in self.team(self.adm, 'team_blobs') if r['member'] == 'own1' and r['kind'] == 'snapshot')
        self.snapshot_ago(self.own, 3600)
        self.delete(self.own, 'work-1', 'work-2', 'work-3')  # deleted in the mailbox
        self.rounds()
        self.boxes.remove(self.own)  # the publisher is away: only teammates' Machines pass on what it shared
        self.net.people['mem4'] = ('Noor', 'member')
        noor = self.machine('mem4'); self.boxes.append(noor)
        self.rounds()
        self.ok(self.adm, 'member', 'Noor')
        self.rounds(4)
        passed = [c[3]['blob']['header'] for c in self.relays('mem4') if c[3]['blob']['header']['from'] == 'own1']
        self.assertTrue([h for h in passed if h['kind'] == 'snapshot'])
        self.assertFalse([h for h in passed if h['kind'] in ('snapshot', 'delta') and int(h['seq']) <= old])  # never the old chain
        self.assertNotIn('Lee asked for the renewal quote', json.dumps(self.team(noor)))

    def snapshot_ago(self, box, seconds):
        state = box.meta('graph_out:' + FLEET)
        box.set_meta('graph_out:' + FLEET, {**state, 'snapshot_at': state['snapshot_at'] - seconds})

    def delete(self, box, *source_ids):
        for sid in source_ids:
            box.store.commit_page('work', None, [{'account_id': 'work', 'source_id': sid, 'kind': 'gmail.message', 'occurred_at': ago(1),
                                                  'title': '', 'body': '', 'metadata': {}, 'deleted': True, 'gone': 'deleted'}], record_sync=False)
        self.add(box)

    def test_deletions_at_the_source_in_a_burst_send_one_snapshot(self):
        self.olive_mail()
        self.add(self.own, *(mail('work', 10 + n, 'Lee Park <lee@client.example>', 'own1@acme.example', f'Quote {n}', f'Seat count {n}.', 2,
                                  't-renewal') for n in range(10)))
        self.rounds()
        self.snapshot_ago(self.own, 3600)
        before = len(self.net.calls)
        for n in range(10):  # ten deletions, a round after each: one snapshot
            self.delete(self.own, f'work-{10 + n}')
            self.own.directory(refresh=True)
            self.own.graph_round(force=True)
        sent = [c[3]['blob']['header']['kind'] for c in self.net.calls[before:]
                if c[0] == 'own1' and c[2] == '/graph' and c[3] and c[3].get('op') == 'put' and c[3]['blob']['header']['kind'] in ('snapshot', 'delta')]
        self.assertEqual(sent.count('snapshot'), 1)

    def test_share_with_all_signs_everyone_in_one_go_and_seals_after_the_request(self):
        """Share with all: one member statement each and one directory read in the request; the graph round (key, snapshot,
        catching up) runs once after it, not once per person while the owner waits."""
        joined = []
        for mid, name in (('mem4', 'Noor'), ('mem5', 'Ravi'), ('mem6', 'Sam')):
            self.net.people[mid] = (name, 'member')
            box = self.machine(mid); self.boxes.append(box); joined.append(box)
        self.rounds()
        self.assertEqual(sorted(p['name'] for p in self.own._prompts() if p['kind'] == 'member'), ['Noor', 'Ravi', 'Sam'])
        later = []
        self.own.soon = later.append  # the app runs it on its own thread, after the request
        before = len(self.net.calls)
        result = self.own.graph_share_all(FLEET)
        calls = self.net.calls[before:]
        self.assertEqual(result['done'], 3)
        self.assertEqual(sorted(result['names']), ['Noor', 'Ravi', 'Sam'])
        self.assertEqual(sorted(c[3]['item']['s']['member'] for c in calls if c[2] == '/trust'), ['mem4', 'mem5', 'mem6'])
        self.assertEqual([c for c in calls if c[2] == '/graph'], [])  # nothing sealed in the request
        self.assertEqual(sum(1 for c in calls if c[2] == '/directory'), 1)
        self.assertEqual([p for p in self.own._prompts() if p['kind'] == 'member'], [])  # every ask gone at once
        self.assertEqual(len(later), 1)  # one round for all of them
        self.assertEqual(self.own.sharing()[0]['sending'], 3)  # "Sharing with 3…"
        later[0]()
        self.assertEqual(self.own.sharing()[0]['sending'], 0)
        keys = [c[3]['blob']['header'] for c in self.net.calls if c[0] == 'own1' and c[2] == '/graph' and c[3] and c[3].get('op') == 'put']
        self.assertEqual(sum(1 for h in keys[-50:] if h['kind'] == 'snapshot' and {'mem4', 'mem5', 'mem6'} <= set(h['to'])), 1)
        for box in joined:  # each new Machine has the team's graph key from that one round
            box.directory(refresh=True)
            box.graph_fetch()
            self.assertTrue(box.graph_keys(FLEET))

    def test_a_member_ok_returns_before_the_round_and_oks_during_it_share_one_more(self):
        self.net.people['mem4'] = ('Noor', 'member')
        noor = self.machine('mem4'); self.boxes.append(noor)
        self.rounds()
        later = []
        self.own.soon = later.append
        before = len(self.net.calls)
        self.assertTrue(self.ok(self.own, 'member', 'Noor')['done'])
        self.assertEqual([c for c in self.net.calls[before:] if c[2] == '/graph'], [])
        self.assertEqual(self.own.sharing()[0]['sending'], 1)
        rounds = []
        real = self.own.graph_round

        def graph_round(force=False):  # another OK lands while this round runs: it is shared right after, by this thread
            rounds.append(force)
            if len(rounds) == 1:
                self.own.graph_soon(FLEET, ['Noor'])
                self.assertEqual(len(later), 2)
                later[1]()  # finds the round busy: asks for one more instead of a second round alongside
            return real(force=force)
        with patch.object(self.own, 'graph_round', graph_round):
            later[0]()
        self.assertEqual(rounds, [True, True])
        self.assertEqual(self.own.sharing()[0]['sending'], 0)

    def test_someone_new_sees_whose_ok_they_wait_for_and_gets_the_team_s_graph_at_the_ring_after_it(self):
        self.olive_mail()
        self.rounds()
        self.net.people['mem4'] = ('Noor', 'member')
        noor = self.machine('mem4'); self.boxes.append(noor)
        self.rounds()
        waiting = noor.sharing()[0]
        self.assertFalse(waiting['confirmed'])
        self.assertEqual(sorted(waiting['admins']), ['Ada', 'Olive'])  # by name, the admins whose OK it waits for
        self.assertFalse(noor.graph_rung())  # a ring before any OK changes nothing
        self.own.soon = lambda run: run()  # the round after the OK, at once
        self.ok(self.own, 'member', 'Noor')
        # Noor's Machine does nothing but what the Network's ring starts (fleet.step): take what came, and graph_rung
        noor.graph_fetch()
        self.assertTrue(noor.graph_rung())
        shown = noor.sharing()[0]
        self.assertTrue(shown['confirmed'])
        self.assertEqual(shown['admins'], [])
        self.assertEqual([json.loads(r['body'])['name'] for r in self.team(noor) if r['kind'] == 'person'], ['Lee Park'])
        self.assertFalse(noor.graph_rung())  # confirmed already: a later ring is only a fetch

    def test_a_ring_from_the_team_s_graph_makes_the_machine_look_whether_it_was_just_confirmed(self):
        calls = []
        real = self.mem.relay.call
        self.mem.relay.call = lambda method, path, body=None, timeout=40: {'graph': 7, 'asks': []} if path.startswith('/inbox') else real(method, path, body, timeout)
        self.mem.last['shared'] = 1e18  # the rounds are not due: only what the ring starts runs
        with patch.object(self.mem, 'graph_fetch', lambda: calls.append('fetch')), patch.object(self.mem, 'graph_rung', lambda: calls.append('rung')):
            self.mem.step(wait=1)
        self.assertEqual(calls, ['fetch', 'rung'])

    def test_a_round_that_never_ended_stops_saying_it_is_sharing(self):
        self.own.set_meta('graph_sending:' + FLEET, {'names': ['Noor'], 'at': ago(1)})
        self.assertEqual(self.own.sharing()[0]['sending'], 0)

    def test_only_an_admin_passes_on_what_someone_who_left_shared(self):
        self.add(self.mem, mail('work', 8, 'Kim Wu <kim@globex.example>', 'mem3@acme.example', 'Pilot', 'Pilot starts Monday.', 2, 't-pilot'))
        self.judge(self.mem, ('work-8', 'client', 'Kim confirmed the pilot'))
        self.rounds()
        self.net.people['mem4'] = ('Noor', 'member')
        noor = self.machine('mem4'); self.boxes.append(noor)
        self.rounds()
        self.ok(self.adm, 'member', 'Noor')
        self.rounds(4)
        self.assertIn('Pilot', json.dumps(self.team(noor, 'team_mail')))
        del self.net.people['mem3']
        self.rounds()
        with noor.store.connect() as db:
            sg.ensure(db)
            row = dict(db.execute("SELECT * FROM team_blobs WHERE member='mem3' AND kind='mail'").fetchone())
        header = json.loads(row['header'])
        wrap = nc.seal({'dk': row['dk'], 'h': row['sha'], 'from_key': self.net.keys['mem3']['sign']}, noor._private(), self.net.keys['adm2'],
                       sg.wrap_context(header, 'mem4', 'adm2'))
        with self.assertRaisesRegex(ValueError, 'admin'):  # Noor is a member, not an admin
            self.adm.graph_take({'header': header, 'ct': row['ct'], 'sig': row['sig'], 'wrap': wrap, 'by': 'mem4'})

    def test_catching_up_goes_newest_first_a_batch_a_round_and_resumes(self):
        for n in range(6):
            self.add(self.own, mail('work', 30 + n, 'Lee Park <lee@client.example>', 'own1@acme.example', f'Order {n}', BODY, 20 - n, f't-order{n}'))
            self.judge(self.own, (f'work-{30 + n}', 'client', f'Lee placed order {n}'))
        self.boxes.remove(self.mem)
        self.rounds(4)
        self.away(self.mem, 40)
        self.boxes.append(self.mem)
        old = sg.SERVE_BATCH
        sg.SERVE_BATCH = 2
        self.addCleanup(setattr, sg, 'SERVE_BATCH', old)
        before = len(self.net.calls)
        self.rounds(8)
        subjects = [json.loads(r['body'])['subject'] for r in self.team(self.mem, 'team_mail')]
        self.assertEqual(sorted(s for s in subjects if s.startswith('Order')), [f'Order {n}' for n in range(6)])
        mail_relays = [c for c in self.net.calls[before:] if c in self.relays('mem3') and c[3]['blob']['header']['kind'] == 'mail' and c[0] == 'own1']
        seqs = [c[3]['blob']['header']['seq'] for c in mail_relays]
        self.assertEqual(seqs, sorted(seqs, reverse=True))  # the newest first
        self.assertEqual(len(seqs), len(set(seqs)))  # each once: it went on where it stopped
        self.assertGreater(len({c[3]['blob']['header']['id'] for c in mail_relays}), 2)

    # -- a dishonest control plane
    def test_a_changed_blob_or_a_forged_one_is_refused(self):
        self.olive_mail()
        self.rounds()
        self.assertTrue(self.team(self.mem))
        blob_id, _, wrap, by = next(w for w in self.net.wraps if w[1] == 'mem3' and self.net.blobs[w[0]]['header']['kind'] == 'snapshot')
        b = self.net.blobs[blob_id]
        item = {'header': copy.deepcopy(b['header']), 'ct': b['ct'], 'sig': b['sig'], 'wrap': wrap, 'by': by}
        data = bytearray(nc.unb64(b['ct'])); data[60] ^= 1
        changes = [
            ('changed text', {**item, 'ct': nc.b64(bytes(data))}),
            ('another sender', {**item, 'header': {**item['header'], 'from': 'adm2'}}),
            ('another seq', {**item, 'header': {**item['header'], 'seq': item['header']['seq'] + 10**9}}),
            ('a replay', item),  # the same snapshot again: older than or equal to the one taken
            ('re-sealed by a member', {**item, 'by': 'mem3'}),
        ]
        for why, forged in changes:
            with self.subTest(why), self.assertRaises((nc.SealError, ValueError)):
                self.mem.graph_take(forged)

    def test_the_network_cant_add_a_member_or_an_admin(self):
        """The control plane lists a Machine of its own with its own keys and signs a member statement for it: no
        teammate's Machine seals anything for it, and nothing it publishes is taken."""
        self.olive_mail()
        evil = nc.new_keys()
        public = nc.public_keys(evil)
        self.net.extra_members = [{'member_id': 'cp9', 'name': 'Support', 'label': 'Support', 'role': 'admin', 'account_email': 'x@acme.example',
                                   'emails': [], 'keys': public}]
        self.net.trust.append(ft.sign(evil, ft.statement('member', FLEET, 'cp9', public['sign'], 'cp9')))
        self.net.trust.append(ft.sign(evil, ft.statement('admin', FLEET, 'cp9', public['sign'], 'own1')))
        self.rounds()
        self.assertFalse([w for w in self.net.wraps if w[1] == 'cp9'])
        for c in self.net.calls:
            if c[2] == '/graph' and c[3] and c[3].get('op') == 'put':
                self.assertNotIn('cp9', c[3]['blob']['wraps'])
        header = {'v': 1, 'fleet': FLEET, 'from': 'cp9', 'id': 'ab' * 16, 'seq': 10**13, 'kind': 'snapshot', 'at': timeutil.now(), 'to': ['mem3'], 'kv': 'x'}
        blob, _ = sg.make(evil, header, {'records': [{'r': 'cd' * 16, 't': 'person', 'name': 'Planted'}]},
                          {'mem3': self.net.keys['mem3']})
        with self.assertRaisesRegex(ValueError, 'confirmed member'):
            self.mem.graph_take({**blob, 'wrap': blob['wraps']['mem3'], 'by': 'cp9'})
        self.assertNotIn('Planted', json.dumps(self.team(self.mem)))

    def test_a_blob_from_a_teammate_not_confirmed_yet_waits_and_is_taken_once_they_are(self):
        self.net.people['mem4'] = ('Kim', 'member')
        kim = self.machine('mem4'); self.boxes.append(kim)
        self.rounds()
        header = {'v': 1, 'fleet': FLEET, 'from': 'mem4', 'id': 'ef' * 16, 'seq': 10**12, 'kind': 'snapshot', 'at': timeutil.now(), 'to': ['own1'], 'kv': None}
        blob, _ = sg.make(kim.relay.private, header, {'records': [{'r': 'cd' * 16, 't': 'person', 'name': 'Noa Quill', 'score': 1}], 'threads': []},
                          {'own1': self.net.keys['own1']})
        self.net.blobs[header['id']] = {k: blob[k] for k in ('header', 'ct', 'sig')}
        self.net.wraps.append((header['id'], 'own1', blob['wraps']['own1'], 'mem4'))
        self.own.graph_fetch()
        self.assertNotIn('Noa Quill', json.dumps(self.team(self.own)))
        self.ok(self.own, 'member', 'Kim')
        self.rounds()
        self.assertIn('Noa Quill', json.dumps(self.team(self.own)))

    # -- conflicts
    def test_conflict_hand_wins_else_the_closest(self):
        entry = {'kind': 'person', 'sources': [
            {'fleet': FLEET, 'member': 'adm2', 'name': 'Ada', 'left': False, 'record': {'name': 'Lee Park', 'role': 'Buyer', 'score': 4.0}},
            {'fleet': FLEET, 'member': 'mem3', 'name': 'Mo', 'left': False, 'record': {'name': 'Lee P.', 'role': 'CFO', 'score': 1.0}}]}
        out = sg.resolve(entry)
        self.assertEqual((out['name'], out['role'], out['owner']), ('Lee Park', 'Buyer', 'adm2'))
        entry['sources'][1]['record']['role_hand'] = True
        self.assertEqual(sg.resolve(entry)['role'], 'CFO')
        self.assertEqual(sg.via(entry['sources']), 'via Ada and Mo')
        stage = sg.pick_stage([{'value': 'Proposal', 'at': '2026-10-20', 'hand': False}, {'value': 'Signed', 'at': '2026-10-18', 'hand': False},
                               {'value': 'Lost', 'at': '2026-10-01', 'hand': False}])
        self.assertEqual(stage['value'], 'Proposal')  # the newest move a message showed
        stage = sg.pick_stage([{'value': 'Proposal', 'at': '2026-10-20', 'hand': False}, {'value': 'Signed', 'at': '2026-10-18', 'hand': True}])
        self.assertEqual(stage['value'], 'Signed')  # a move by hand stands

    def test_the_closer_teammate_owns_a_shared_person(self):
        self.olive_mail()
        self.add(self.adm, *[mail('work', 10 + i, 'Lee Park <lee@client.example>', 'adm2@acme.example', f'Call {i}', 'Notes from the call.', i, f't-call{i}')
                             for i in range(1, 9)],
                 *[mail('work', 30 + i, 'Ada <adm2@acme.example>', 'lee@client.example', f'Re: Call {i}', 'Thanks!', i, f't-call{i}') for i in range(1, 9)])
        self.judge(self.adm, *[(f'work-{10 + i}', 'client', 'Lee and Ada spoke') for i in range(1, 9)])
        self.rounds(3)
        with self.mem.store.connect() as db:
            people = self.mem.team_overview(db)['people']
            entry = next(e for e in self.mem.team_graph(db) if e['kind'] == 'person')
        lee = next(p for p in people if p['name'] == 'Lee Park')
        self.assertEqual(lee['via'], 'via Ada and Olive')  # one person, both teammates, the closest first
        self.assertEqual(sg.resolve(entry)['owner'], 'adm2')

    # -- the review's call
    def test_finish_analysis_takes_team_calls_only_for_its_batch(self):
        store = self.own.store
        self.add(self.own, mail('work', 40, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Hello', 'Hi', 1, 't-h'))
        claim = store.begin_analysis(['work'], 10, 'agent:main:assistant-review-x', 'run1')
        event = self.event_id(self.own, 'work-40')
        with self.assertRaisesRegex(ValueError, 'belong to this batch'):
            store.finish_analysis(claim['analysis_id'], 'ok', 'agent:main:assistant-review-x', 'run1', team=[{'event_id': 999999, 'share': 'client'}])
        with self.assertRaisesRegex(ValueError, 'share'):
            store.finish_analysis(claim['analysis_id'], 'ok', 'agent:main:assistant-review-x', 'run1', team=[{'event_id': event, 'share': 'public'}])
        store.finish_analysis(claim['analysis_id'], 'ok', 'agent:main:assistant-review-x', 'run1', team=[{'event_id': event, 'share': 'client', 'line': 'Lee said hello'}])
        with store.connect() as db:
            self.assertEqual(db.execute('SELECT verdict FROM share_threads').fetchone()['verdict'], 'client')

    def test_a_review_cant_set_team_or_only_you_by_hand(self):
        self.olive_mail()
        app = object.__new__(machine_main.App); app.store, app.fleet, app.config = self.own.store, self.own, self.own.config
        with self.assertRaisesRegex(ValueError, 'finish_analysis team'):
            app.graph_action({'event_id': self.event_id(self.own, 'work-3'), 'share': 'team', '_review_session': 'agent:main:assistant-review-x'})
        with self.assertRaisesRegex(ValueError, 'finish_analysis team'):
            app.graph_action({'node_id': 'org:client.example', 'keep_private': False, '_review_session': 'agent:main:assistant-review-x'})
        app.graph_action({'event_id': self.event_id(self.own, 'work-3'), 'share': 'team'})  # the owner in chat
        with self.own.store.connect() as db:
            self.assertEqual(db.execute("SELECT hand FROM share_threads WHERE thread='gm:t-health'").fetchone()['hand'], 'team')

    def test_weekly_report_line(self):
        self.olive_mail()
        self.rounds()
        self.assertEqual(recap_week.shared_week(self.own.store), [(FLEET, 1, 1, 'Acme')])


    def test_empty_removal_blobs_remove_threads_files_and_catchup_requests(self):
        self.olive_mail()
        self.files(self.own)
        self.rounds()
        group = self.own._group(FLEET)
        me = self.own._me_in(group)
        thread = next(r for r in self.team(self.mem, 'team_mail')
                      if r['member'] == 'own1' and not json.loads(r['body']).get('private'))
        tag = thread['tag']
        old_id, _, wrap, by = next(w for w in self.net.wraps if w[1] == 'mem3' and self.net.blobs[w[0]]['header'].get('tag') == tag)
        old_item = {**copy.deepcopy(self.net.blobs[old_id]), 'wrap': wrap, 'by': by}
        attachments = [r['tag'] for r in self.team(self.mem, 'team_files') if r['member'] == 'own1']
        self.assertTrue(attachments)
        for ftag in attachments:
            self.own._put(group, me, 'file', None, ['mem3'], tag=ftag)
        self.own._put(group, me, 'mail', None, ['mem3'], tag=tag)
        self.own._put(group, me, 'want', {'at': timeutil.now(), 'snap': {}, 'got': {}}, ['mem3'], tag='a' * 32)
        self.mem.graph_fetch()
        self.assertFalse([r for r in self.team(self.mem, 'team_mail') if r['tag'] == tag])
        self.assertFalse([r for r in self.team(self.mem, 'team_files') if r['tag'] in attachments])
        self.assertTrue([r for r in self.team(self.mem, 'team_wants') if r['member'] == 'own1'])
        self.own._put(group, me, 'want', None, ['mem3'], tag='a' * 32)
        self.mem.graph_fetch()
        self.assertFalse([r for r in self.team(self.mem, 'team_wants') if r['member'] == 'own1'])
        # The signed tombstones, not the old content, remain available for an offline teammate's catch-up.
        kept = [r for r in self.team(self.mem, 'team_blobs') if r['tag'] == tag]
        self.assertEqual(len(kept), 1)
        self.assertEqual(kept[0]['ct'], '')
        with self.assertRaisesRegex(ValueError, 'older'):
            self.mem.graph_take(old_item)

    @patch.object(sg, 'SERVE_BATCH', 3)  # same signed catch-up path, a smaller per-round budget keeps this fixture quick
    def test_catchup_chain_larger_than_one_round_advances_in_order(self):
        group = self.own._group(FLEET)
        me = self.own._me_in(group)
        initial = next(r for r in self.team(self.mem, 'team_sources') if r['member'] == 'own1')['seq']
        previous = self.own._put(group, me, 'snapshot', {'records': [], 'threads': []}, ['adm2', 'mem3'])
        for _ in range(sg.SERVE_BATCH + 1):
            previous = self.own._put(group, me, 'delta', {'prev': previous['seq'], 'records': [], 'threads': []}, ['adm2', 'mem3'])
        self.adm.graph_fetch()
        self.net.expire('mem3')
        self.mem._put(self.mem._group(FLEET), self.mem._me_in(self.mem._group(FLEET)), 'want',
                      {'at': timeutil.now(), 'snap': {}, 'got': {}}, ['adm2'], tag='b' * 32)
        self.adm.graph_fetch()
        self.adm.set_meta('graph_puts', [])
        adm_group = self.adm._group(FLEET)
        found, trusted, _ = self.adm.confirmed(adm_group)
        self.adm._graph_serve(adm_group, self.adm._me_in(adm_group), found, trusted)
        self.mem.graph_fetch()
        source = next(r for r in self.team(self.mem, 'team_sources') if r['member'] == 'own1')
        self.assertGreater(source['seq'], initial)
        self.assertLess(source['seq'], previous['seq'])
        self.adm._graph_serve(adm_group, self.adm._me_in(adm_group), found, trusted)
        self.mem.graph_fetch()
        source = next(r for r in self.team(self.mem, 'team_sources') if r['member'] == 'own1')
        self.assertEqual(source['seq'], previous['seq'])

    def traced(self, box):
        """(the SQL box's Fleet runs, a patch that records it while it holds)."""
        seen, real = [], box.connect

        @contextlib.contextmanager
        def connect():
            with real() as db:
                db.set_trace_callback(seen.append)
                try:
                    yield db
                finally:
                    db.set_trace_callback(None)
        connect.close = real.close
        return seen, patch.object(box, 'connect', connect)

    def test_catching_up_lists_the_blobs_once_and_reads_only_those_it_passes_on(self):
        group = self.own._group(FLEET)
        me = self.own._me_in(group)
        previous = self.own._put(group, me, 'snapshot', {'records': [], 'threads': []}, ['adm2', 'mem3'])
        for _ in range(sg.SERVE_BATCH + 1):
            previous = self.own._put(group, me, 'delta', {'prev': previous['seq'], 'records': [], 'threads': []}, ['adm2', 'mem3'])
        self.adm.graph_fetch()
        self.net.expire('mem3')
        self.mem._put(self.mem._group(FLEET), self.mem._me_in(self.mem._group(FLEET)), 'want',
                      {'at': timeutil.now(), 'snap': {}, 'got': {}}, ['adm2'], tag='b' * 32)
        self.adm.graph_fetch()
        self.adm.set_meta('graph_puts', [])
        adm_group = self.adm._group(FLEET)
        found, trusted, _ = self.adm.confirmed(adm_group)
        before, to_them = len(self.relays()), len(self.relays('mem3'))
        seen, traced = self.traced(self.adm)
        with traced:
            self.adm._graph_serve(adm_group, self.adm._me_in(adm_group), found, trusted)
        passed = len(self.relays()) - before  # to everyone who asked
        self.assertEqual(len(self.relays('mem3')) - to_them, sg.SERVE_BATCH)
        blobs = [s for s in seen if 'FROM team_blobs' in s]
        self.assertEqual(sum(s.startswith('SELECT id,member,kind,tag,seq,dk,header,sha FROM team_blobs') for s in blobs), 1)  # listed once
        self.assertEqual(sum(s.startswith('SELECT ct,sig FROM team_blobs WHERE id=') for s in blobs), passed)  # each blob read as it goes
        self.assertFalse([s for s in blobs if s.startswith('SELECT') and not s.startswith(('SELECT id,member', 'SELECT ct,sig'))])
        self.mem.graph_fetch()
        source = next(r for r in self.team(self.mem, 'team_sources') if r['member'] == 'own1')
        self.assertLess(source['seq'], previous['seq'])  # what it passed on arrived as signed: the rest next round

    def test_a_round_reads_the_messages_once_and_bodies_only_of_what_goes(self):
        self.olive_mail()
        self.rounds()
        went = {self.event_id(self.own, s) for s in ('work-1', 'work-2')}
        with self.own.store.connect() as db:
            scope = sg.Scope(db, ['work'], {'acme.example'}, {'own1@acme.example'})
            reads, events, asked, bodies = [], sg._events, [], sg._bodies
            with patch.object(sg, '_events', lambda *x, **k: reads.append(k.get('body')) or events(*x, **k)), \
                    patch.object(sg, '_bodies', lambda db, ids: asked.extend(ids) or bodies(db, ids)):
                threads = sg.collect(db, scope, b'k' * 32, b's' * 32)[1]
                chain = sg.collect(db, scope.granted([], []), b'k' * 32, b's' * 32)[1]
        self.assertEqual(reads, [None])  # once for the scope and the copy it made, without the bodies
        self.assertEqual(chain.keys(), threads.keys())
        self.assertEqual(sorted(asked), sorted(went))  # the client thread's; never the sensitive, internal or personal ones
        self.assertEqual([m['body'] for t in threads.values() for m in t['messages']], [BODY, 'Thanks, Lee. Checking with finance.'])

    def test_the_review_reads_bodies_only_of_the_messages_it_quotes(self):
        self.olive_mail()
        self.add(self.own, mail('work', 6, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Pilot dates', 'Can we start the pilot in May?', 1, 't-pilot'),
                 mail('work', 7, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Re: Pilot dates', 'Or June works too.', 0, 't-pilot'))
        seen = []
        with self.own.store.connect() as db:
            db.set_trace_callback(seen.append)
            found = sg.unjudged(db, sg.Scope(db, ['work'], {'acme.example'}, {'own1@acme.example'}), 10)
        pilot = next(x for x in found if x['subject'] == 'Re: Pilot dates')
        self.assertEqual((pilot['text'], [x['text'] for x in pilot['earlier']]), ('Or June works too.', ['Can we start the pilot in May?']))
        reads = [s for s in seen if 'FROM events' in s and 'body' in s]
        self.assertTrue(reads)
        self.assertFalse([s for s in reads if not s.startswith('SELECT id,body FROM events WHERE id IN')])  # never every message's body

    def test_a_kept_scope_reads_the_messages_again_for_each_request(self):
        with self.own.store.connect() as db:
            base = sg.Scope(db, ['work'], {'acme.example'}, {'own1@acme.example'})
            before = len(sg_kept.renewed(base, db, None, sg.HOLD).signals())
        self.add(self.own, mail('work', 8, 'Lee Park <lee@client.example>', 'own1@acme.example', 'Hello', 'Hi there', 0, 't-hello'))
        with self.own.store.connect() as db:
            self.assertEqual(len(sg_kept.renewed(base, db, None, sg.HOLD).signals()), before + 1)

    def test_records_sent_after_a_want_are_passed_on_only_when_still_missing(self):
        group, mem_group = self.own._group(FLEET), self.mem._group(FLEET)
        me, mem_me = self.own._me_in(group), self.mem._me_in(mem_group)
        asked = ago(1)  # mem3 asked a day ago and is back: what goes to it now reaches it directly

        def want():  # as _graph_want_round: what mem3 has of each teammate now, under the same ask
            snap = {r['member']: r['seq'] for r in self.team(self.mem, 'team_sources')}
            self.mem._put(mem_group, mem_me, 'want', {'at': asked, 'snap': snap, 'got': {}}, ['adm2'], tag='b' * 32)
            self.adm.graph_fetch()

        def serve():
            self.adm.set_meta('graph_puts', [])
            adm_group = self.adm._group(FLEET)
            found, trusted, _ = self.adm.confirmed(adm_group)
            self.adm._graph_serve(adm_group, self.adm._me_in(adm_group), found, trusted)
            self.mem.graph_fetch()

        def passed_on():
            return [c for c in self.relays('mem3') if c[3]['blob']['header']['from'] == 'own1' and c[3]['blob']['header']['kind'] in ('snapshot', 'delta')]

        def seq():
            return next(r for r in self.team(self.mem, 'team_sources') if r['member'] == 'own1')['seq']

        want()
        previous = self.own._put(group, me, 'snapshot', {'records': [], 'threads': []}, ['adm2', 'mem3'])
        for _ in range(2):
            previous = self.own._put(group, me, 'delta', {'prev': previous['seq'], 'records': [], 'threads': []}, ['adm2', 'mem3'])
        self.adm.graph_fetch()
        self.mem.graph_fetch()
        self.assertEqual(seq(), previous['seq'])
        with self.assertNoLogs('personal-assistant', level='INFO'):
            serve()  # mem3 took them itself: not passed on again, so no second copy to drop
        self.assertEqual(passed_on(), [])
        want()
        last = self.own._put(group, me, 'delta', {'prev': previous['seq'], 'records': [], 'threads': []}, ['adm2', 'mem3'])
        self.adm.graph_fetch()
        self.net.expire('mem3')  # lost on the way to mem3: a gap in its chain
        serve()
        self.assertEqual(passed_on(), [])  # not yet: it may still come directly
        with patch.object(sg, 'SERVE_SETTLE', 0):  # a while later, the want still says it lacks it
            serve()
        self.assertEqual([c[3]['blob']['header']['seq'] for c in passed_on()], [last['seq']])
        self.assertEqual(seq(), last['seq'])

    def test_a_second_copy_of_a_delta_is_dropped_quietly(self):
        group = self.own._group(FLEET)
        me = self.own._me_in(group)
        had = next(r for r in self.team(self.mem, 'team_sources') if r['member'] == 'own1')['seq']
        header = self.own._put(group, me, 'delta', {'prev': had, 'records': [], 'threads': []}, ['mem3'])
        item = next(i for i in self.net.graph_get('mem3', 0)['items'] if i['header']['id'] == header['id'])
        self.mem.graph_take(item)
        with self.assertRaises(sg.Had):
            self.mem.graph_take(item)

    def test_a_temporary_attachment_listing_failure_is_retried_without_new_mail(self):
        self.olive_mail()
        self.files(self.own)
        fetch = self.own.mail_files
        self.own.mail_files = lambda *args: (_ for _ in ()).throw(OSError('temporary provider outage'))
        self.rounds()
        self.assertFalse(self.team(self.mem, 'team_files'))
        self.own.mail_files = fetch
        self.rounds()
        self.assertTrue(self.team(self.mem, 'team_files'))

    # The rest of this file's tests are in tests/test_shared_graph_more.py, a file of their own so the two halves run side
    # by side; the helpers below are theirs (and some of the tests above use them too).

    # -- seamless, and still safe: removal, new devices, pause
    def new_thread(self, n, subject, body, days=0):
        self.add(self.own, mail('work', n, 'Lee Park <lee@client.example>', 'own1@acme.example', subject, body, days, f't-new-{n}'))
        self.judge(self.own, (f'work-{n}', 'client', 'Lee wrote'))

    def received(self, box):
        return json.dumps(self.team(box, 'team_mail'))

    def from_others(self, box):
        """What teammates shared with this Machine and it still has, per table."""
        return {table: n for table in ('team_records', 'team_mail', 'team_files', 'team_sources', 'team_blobs')
                if (n := len([r for r in self.team(box, table) if r['member'] != box.member_id]))}

    # -- what goes, judged per thread: when unsure, not
    def peers(self):
        """Fictional unsure threads: two listing swaps with software companies, a fund asking about a stake, one ungrouped."""
        self.add(self.own, mail('work', 40, 'Pat <pat@listy.example>', 'own1@acme.example', 'Listy x Acme', 'Shall we add each other to our comparison pages?', 3, 't-listy'),
                 mail('work', 41, 'Kim <kim@rankr.example>', 'own1@acme.example', 'Rankr x Acme', 'A backlink swap for our CRM roundup?', 2, 't-rankr'),
                 mail('work', 42, 'Ola <ola@northfund.example>', 'own1@acme.example', 'Quick catch-up', 'Would you consider selling a stake this year?', 1, 't-fund'),
                 mail('work', 43, 'Ray <ray@misc.example>', 'own1@acme.example', 'Hello', 'Hi there, a question for you.', 1, 't-misc'))
        with self.own.store.connect() as db:
            sg.judge(db, [{'event_id': self.event_id(self.own, 'work-40'), 'share': 'unsure', 'line': '', 'group': 'Partner and listing exchanges', 'suggest': 'team'},
                          {'event_id': self.event_id(self.own, 'work-41'), 'share': 'unsure', 'line': '', 'group': ' Partner and  listing exchanges ', 'suggest': 'team'},
                          {'event_id': self.event_id(self.own, 'work-42'), 'share': 'unsure', 'line': '', 'group': 'Investors and buyers', 'suggest': 'people'},
                          {'event_id': self.event_id(self.own, 'work-43'), 'share': 'unsure', 'line': '', 'suggest': 'whatever'}])

    # -- what went wrong in a live Fleet: these are its cases, with made-up names
    def side_company(self, box=None):
        """A second company of Olive's, connected as Work too: its own mailbox, at its own domain."""
        box = box or self.own
        box.config['accounts'].append({'id': 'side', 'email': 'olive@sidecorp.example', 'boundary': 'work:Sidecorp', 'client': 'x', 'transport': 'gog'})
        self.add(box, mail('side', 1, 'Pat Moss <pat@buyer.example>', 'olive@sidecorp.example', 'Clinic pilot', 'Sidecorp pilot for three clinics.', 1, 't-side'),
                 mail('side', 2, 'Olive <olive@sidecorp.example>', 'pat@buyer.example', 'Re: Clinic pilot', 'Happy to start in May.', 0, 't-side'))
        self.judge(box, ('side-1', 'client', 'Pat asked about a pilot'))

    # -- a board or a thread shared with chosen teammates, by name
    def deal_board(self):
        """Olive's Only you M&A board: a buyer's terms (sensitive), the buyer's billing robot, a personal note from the
        buyer, and the deal's thread in her second company's mailbox."""
        self.olive_mail()
        self.side_company()
        self.add(self.own,
                 mail('work', 20, 'Bo Hale <bo@buyer.example>', 'own1@acme.example', 'Acquisition terms', DEAL, 3, 't-deal'),
                 mail('work', 21, 'Olive <own1@acme.example>', 'bo@buyer.example', 'Re: Acquisition terms', 'Thanks, we will review.', 2, 't-deal'),
                 mail('work', 22, 'Buyer <billing-noreply@buyer.example>', 'own1@acme.example', 'Data room invoice', 'Invoice 88 for the data room.', 2, 't-room'),
                 mail('work', 23, 'Bo Hale <bo@buyer.example>', 'own1@acme.example', 'Our kids', 'Family weekend plans.', 2, 't-kids'))
        self.judge(self.own, ('work-20', 'sensitive', 'Bo sent the acquisition terms'), ('work-22', 'client', 'An invoice'), ('work-23', 'personal', 'Family'))
        return self.board(self.own, 'Acquisition conversations', 'only_you',
                          {'Sale: Buyer': ['work-20', 'work-21', 'work-22', 'work-23', 'side-1']})

    def only_blobs(self):
        return [c[3]['blob'] for c in self.net.calls if c[2] == '/graph' and c[3] and c[3].get('op') in ('put', 'relay')
                and c[3]['blob']['header'].get('only')]

    def deal_timeline(self):
        """The M&A board's project with its whole timeline: a meeting with the buyer and its Zoom notes, an Intercom
        conversation, and the same deal in Olive's second company's calendar and on her personal calendar."""
        board = self.deal_board()
        self.own.config['accounts'] += [{'id': 'cal', 'email': 'own1@acme.example', 'service': 'calendar', 'boundary': 'work:Acme'},
                                        {'id': 'zoom', 'service': 'zoom', 'boundary': 'work:Acme'},
                                        {'id': 'ic', 'service': 'intercom', 'boundary': 'work:Acme'},
                                        {'id': 'sidecal', 'email': 'olive@sidecorp.example', 'service': 'calendar', 'boundary': 'work:Sidecorp'},
                                        {'id': 'homecal', 'email': 'own1@home.example', 'service': 'calendar', 'boundary': 'personal:Home'}]
        meeting = lambda acct, n, title, body, who: {'account_id': acct, 'source_id': f'{acct}-{n}', 'kind': 'calendar.event', 'occurred_at': ago(1), 'title': title,
                                                     'body': body, 'deleted': False, 'metadata': {'organizer': {'email': who}, 'attendees': [
                                                         {'email': who}, {'email': 'bo@buyer.example'}], 'end_at': ago(1)}}
        self.add(self.own,
                 meeting('cal', 1, 'Due diligence call', 'Agenda: walk through the data room.', 'own1@acme.example'),
                 {'account_id': 'zoom', 'source_id': 'zoom-1', 'kind': 'zoom.summary', 'occurred_at': ago(1), 'title': 'Due diligence call',
                  'body': 'Bo wants the closing in June.', 'deleted': False, 'metadata': {'host_email': 'own1@acme.example', 'meeting_id': '9'}},
                 {'account_id': 'ic', 'source_id': 'ic-1', 'kind': 'intercom.conversation', 'occurred_at': ago(1), 'title': 'Buyer question',
                  'body': 'Can our team test the API before closing?', 'deleted': False,
                  'metadata': {'conversation_id': 'c1', 'from': 'Bo Hale <bo@buyer.example>'}},
                 meeting('sidecal', 1, 'Sidecorp board', 'Sidecorp board prep for the sale.', 'olive@sidecorp.example'),
                 meeting('homecal', 1, 'Dinner with Bo', 'Dinner at home, kids too.', 'own1@home.example'))
        with self.own.store.connect() as db:
            graph.label(db, [self.event_id(self.own, x) for x in ('cal-1', 'zoom-1', 'ic-1', 'sidecal-1', 'homecal-1')], 'Sale: Buyer', 'review', timeutil.now())
            graph.set_stage(db, 'Sale: Buyer', 'Signed', 'review', timeutil.now(), reason='Bo signed the letter of intent', event_id=self.event_id(self.own, 'work-20'))
            graph.set_stage(db, 'Sale: Buyer', 'Talks', 'review', timeutil.now(), reason='Sidecorp board wants to wait', event_id=self.event_id(self.own, 'sidecal-1'))
            db.isolation_level = None
            graph.build(db, self.own.config, timeutil.now())
        return board

    def slack(self, n, channel, name, user, text, connect=False):
        return {'account_id': 'sl', 'source_id': f'{channel}:{n}.000100', 'kind': 'slack.message', 'occurred_at': ago(1, n), 'deleted': False,
                'title': f'#{name}: {text}', 'body': text,
                'metadata': {'channel_id': channel, 'channel_name': name, 'conversation_type': 'dm' if name.startswith('DM ') else 'channel',
                             'user_id': user, 'message_ts': f'{n}.000100', 'thread_ts': f'{n}.000100', **({'slack_connect': True} if connect else {})}}

    # -- whose it is: each Machine shares what its own owner took part in
    def crm(self, account, n, sender, to, title, body, days, thread, kind='salesflare.email', host=None):
        """A CRM's copy of someone's email (or a meeting they logged): its From/To in the body, as the CRM keeps it."""
        meta = {'from': sender.split('<')[-1].rstrip('>'), 'thread_id': thread, 'mailbox_user_id': 7,
                'contacts': [{'name': 'Lee Park', 'email': 'lee@client.example'}], **({'host': host} if host else {})}
        return {'account_id': account, 'source_id': f'crm-{n}', 'kind': kind, 'occurred_at': ago(days), 'title': title,
                'body': f'From: {sender}\nTo: {to}\n\n{body}', 'deleted': False, 'metadata': meta}

    # -- team learnings from team conversations (machine/fleet/learnings.py), and asks answered from what the Team Graph shares
    CLIENTS = [('Lee Park', 'lee', 'client.example'), ('Ana Ruiz', 'ana', 'buyer.example'), ('Tom Berg', 'tom', 'shop.example'),
               ('Kim Ito', 'kim', 'store.example')]
    GRADUATION = 'Congrats on the graduation of your daughter at Springfield High!'

    def learn_mail(self):
        """Four client threads about refunds, each with a reply from Olive, and a personal thread in the same work account."""
        events, calls = [], []
        for i, (name, first, domain) in enumerate(self.CLIENTS):
            n = 60 + 2 * i
            events += [mail('work', n, f'{name} <{first}@{domain}>', 'own1@acme.example', 'Refund request', f'Hi, can I get a refund for invoice 4471{i}? {name}', 3, f't-l{i}'),
                       mail('work', n + 1, 'Olive <own1@acme.example>', f'{first}@{domain}', 'Re: Refund request',
                            'Thanks for asking. Refunds go through the support inbox with the refund template.', 2, f't-l{i}')]
            calls.append((f'work-{n}', 'client', f'{name.split()[0]} asked for a refund'))
        events += [mail('work', 90, 'Kai Moss <kai@pal.example>', 'own1@acme.example', 'Your daughter', self.GRADUATION, 3, 't-pp'),
                   mail('work', 91, 'Olive <own1@acme.example>', 'kai@pal.example', 'Re: Your daughter', 'Thank you so much!', 2, 't-pp')]
        self.add(self.own, *events)
        self.judge(self.own, *calls, ('work-90', 'personal', 'Kai wrote'))

    def learn_evidence(self, box):
        from machine.fleet import learnings as fleet_learnings
        from machine.learning import team_learnings
        with box.connect() as db:
            inputs = box.learn_inputs(db, FLEET)
            names = team_learnings.known_names(db, box.config)
            return (inputs and fleet_learnings.evidence(db, FLEET, inputs['gate'], inputs['accounts'], inputs['team_side'], inputs['company'], names)), names

    def learn_run(self, box, evidence, names, learnings):
        from machine.fleet import learnings as fleet_learnings
        run_id = uuid.uuid4().hex
        with box.connect() as db:
            db.execute("INSERT INTO profile_runs(run_id,status,started_at,updated_at,evidence,kind,auto,draft) VALUES(?,'ok',?,?,?,'fleet_learn',1,?)",
                       (run_id, timeutil.now(), timeutil.now(), json.dumps(evidence), json.dumps({'learnings': learnings})))
            return fleet_learnings.finish(db, run_id, names, log=box.log)

    REFUNDS = {'kind': 'process', 'text': 'Refund requests are answered from the support inbox with the refund template.', 'confidence': 0.9, 'threads': [1, 2, 3]}

    # -- when one person learns, everyone does: team learnings in a teammate's Work to-do preparations
    def todo(self, box, sid, title, body, accounts):
        with box.store.connect() as db:
            db.execute('INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,?,?,?,?,?,?)',
                       (sid, sid, title, body, '[]', json.dumps(accounts), 'accepted', timeutil.now()))
        return sid

    def shared_refunds(self):
        self.learn_mail()
        evidence, names = self.learn_evidence(self.own)
        self.learn_run(self.own, evidence, names, [self.REFUNDS])
        self.rounds()

    def teammate_asks(self, box, about, ask_id):
        calls = []  # the answer as it would be sealed for the teammate's Machine
        with patch.object(box.relay, 'call', side_effect=lambda method, path, body=None, timeout=40: calls.append((path, body)) or {'ok': True}):
            status = box.take_ask({'id': ask_id, 'fleet': FLEET, 'from': 'adm2', 'kind': 'relationships', 'question': {'about': about}})
        self.sealed = json.dumps(calls)
        sent = [body for path, body in calls if path == '/answer' and body['id'] == ask_id]
        return status, (sent[-1].get('answer') if sent else None)


class StaticSql(unittest.TestCase):
    def test_the_shared_graph_builds_no_sql_from_strings(self):
        """Every query is a fixed string: lists go in as one JSON parameter (json_each), tables by a fixed statement each."""
        import ast

        def fixed(node):
            """A string, one of a fixed statement per table (FLEET_DELETE[table]), or a name given one, also put together."""
            if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
                return fixed(node.left) and fixed(node.right)
            if isinstance(node, ast.IfExp):
                return fixed(node.body) and fixed(node.orelse)
            if isinstance(node, ast.Subscript):
                return isinstance(node.value, ast.Name) and node.value.id.isupper()
            return isinstance(node, ast.Name) or isinstance(node, ast.Constant) and isinstance(node.value, str)

        def built(source):
            calls = [n for n in ast.walk(ast.parse(source)) if isinstance(n, ast.Call)
                     and getattr(n.func, 'attr', '') in ('execute', 'executemany') and n.args]
            return len(calls), [n.lineno for n in calls if not fixed(n.args[0])]
        calls, found = built(Path(__file__).parent.parent.joinpath('machine/shared_graph/core.py').read_text(encoding='utf-8'))
        self.assertEqual(found, [], 'machine/shared_graph/core.py builds SQL from a string on these lines')
        self.assertGreater(calls, 50)
        self.assertEqual(built("db.execute('SELECT 1' + ' WHERE a=?', (a,))\ndb.execute(f'DELETE FROM {t}')\ndb.execute('DELETE FROM %s' % t)\n"
                               "db.execute('DELETE FROM {}'.format(t))\ndb.execute('SELECT ' + ','.join(c))\n"), (5, [2, 3, 4, 5]))

    def test_a_list_parameter_matches_like_the_placeholders_did(self):
        import sqlite3
        db = sqlite3.connect(':memory:')
        db.execute('CREATE TABLE event_projects(event_id, project_id)'); db.execute('CREATE TABLE graph_events(event_id, node_id, probable)')
        db.executemany('INSERT INTO event_projects VALUES (?,?)', [(1, 7), (2, 8), (3, 9)])
        db.executemany('INSERT INTO graph_events VALUES (?,?,?)', [(4, 'project:7', 0), (5, 'project:8', 1), (6, "project:7') OR 1=1 --", 0)])
        self.assertEqual(graph.project_event_ids(db, {7, 8}), {1, 2, 4})
        self.assertEqual(graph.project_event_ids(db, set()), set())
        self.assertEqual(set(sg.FLEET_DELETE), {'team_records', 'team_mail', 'team_files', 'team_asks', 'team_sources', 'team_blobs', 'team_wants', 'share_out',
                                                'fleet_learnings', 'fleet_learn_seen', 'fleet_learn_read', 'fleet_learn_removed'})


class AutomatedOnly(unittest.TestCase):
    """Scope.automated_only says for each thread asked what the full `automated` set says, on a sealed database: Gmail and
    CRM threads by their id (a number too), Intercom conversations, messages without a thread, deleted messages and
    another account's messages in the same thread."""

    def test_each_thread_as_the_full_set_says(self):
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        store = machine_main.Store(Path(temp.name) / 'events.sqlite', protect=True)

        def event(account, n, kind, sender, deleted=False, labels=('INBOX',), **meta):
            return {'account_id': account, 'source_id': f'{account}-{n}', 'kind': kind, 'occurred_at': ago(1), 'title': f'Message {n}', 'body': 'Text',
                    'deleted': deleted, 'metadata': {'from': sender, 'to': 'own1@acme.example', 'labels': list(labels), 'message-id': f'<{n}@x>', **meta}}
        events = [event('work', 1, 'gmail.message', 'Audit <no-reply@audit.example>', thread_id='t-auto'),
                  event('work', 2, 'gmail.message', 'Audit <no-reply@audit.example>', thread_id='t-auto'),
                  event('work', 3, 'gmail.message', 'Lee <lee@client.example>', thread_id='t-human'),
                  event('work', 4, 'gmail.message', 'Audit <no-reply@audit.example>', thread_id='t-mixed'),
                  event('work', 5, 'gmail.message', 'Olive <own1@acme.example>', labels=('SENT',), thread_id='t-mixed'),
                  event('work', 6, 'gmail.message', 'Shop <deals@shop.example>', labels=('CATEGORY_PROMOTIONS',), thread_id='t-promo'),
                  event('work', 7, 'gmail.message', 'Alerts <alerts@bank.example>', labels=('CATEGORY_UPDATES',)),  # no thread id
                  event('work', 8, 'gmail.message', 'Lee <lee@client.example>', deleted=True, thread_id='t-gone'),
                  event('work', 9, 'gmail.message', 'Billing <billing@tool.example>', thread_id='t-gone'),
                  event('home', 10, 'gmail.message', 'Sam <sam@friends.example>', thread_id='t-auto'),  # another account
                  event('crm', 11, 'salesflare.email', 'Billing <billing@tool.example>', thread_id=123),
                  event('crm', 12, 'salesflare.email', 'Lee <lee@client.example>', thread_id=124),
                  event('desk', 13, 'intercom.conversation', 'Notifications <notifications@tool.example>', conversation_id=456),
                  event('desk', 14, 'intercom.conversation', 'Kim <kim@client.example>', conversation_id='457')]
        for e in events:
            store.commit_page(e['account_id'], {}, [e])
            if e['deleted']:
                with store.connect() as db:
                    db.execute('UPDATE events SET deleted=1 WHERE source_id=?', (e['source_id'],))
        accounts = ['work', 'crm', 'desk']
        raw = sqlite3.connect(store.path)
        self.addCleanup(raw.close)
        self.assertIn('mc1_sealed', raw.execute("SELECT metadata FROM events WHERE source_id='work-1'").fetchone()[0])  # sealed on disk
        with store.connect() as db:
            sg.ensure(db)
            scope = lambda: sg.Scope(db, accounts, {'acme.example'}, {'own1@acme.example'})
            full = scope().automated
            rows = [dict(r) for r in db.execute('SELECT id,kind,metadata FROM events')]
            threads = {sg.thread_of(r['kind'], json.loads(r['metadata']), r['id']) for r in rows} | {'gm:nowhere', 'ev:999999'}
            for thread in sorted(threads):
                self.assertEqual(thread in scope().automated_only([thread]), thread in full, thread)
            self.assertEqual(scope().automated_only(threads), full & threads)
        self.assertEqual(sorted(full & threads), sorted(['gm:t-auto', 'gm:t-promo', 'gm:t-gone', 'sf:123', 'ic:456',
                                                         'ev:' + str(next(r['id'] for r in rows if 'thread_id' not in json.loads(r['metadata']) and r['kind'] == 'gmail.message'))]))


class Sealed(SharedGraph):
    """The rules that read the messages themselves, on a store with message protection on: SQLite sees only the plain
    keys of a message there (message_seal.PLAIN_METADATA), so what they read in SQL has to be among those."""
    PROTECT = True


for _name in dir(SharedGraph):
    if _name.startswith('test_') and _name not in (
            'test_someone_kept_private_on_one_message_keeps_the_whole_thread_also_what_arrives_later',
            'test_the_messages_read_for_someone_kept_private_give_what_reading_every_message_gives',
            'test_a_reply_that_went_before_is_taken_back_once_its_thread_has_someone_kept_private',
            'test_only_you_on_a_direct_message_holds_for_what_arrives_in_it_later',
            'test_a_client_meeting_on_no_board_reaches_teammates_as_a_timeline_line'):  # a meeting's guests are sealed
        setattr(Sealed, _name, None)  # tests/test_shared_graph_more.py runs its own with message protection on


if __name__ == '__main__':
    unittest.main()
