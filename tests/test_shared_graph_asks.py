"""What decides whether a teammate's question may draw on a message (Fleet.team_gate) reads only the threads it is asked
about (Scope.as_asked). It has to say what reading every message says, whatever changed a moment before and whoever
changed it, and never yes about a thread it can't look up. No network, no model."""
import json
import random
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

import test_shared_graph as shared
from machine.graph import core as graph
from machine.shared_graph import core as sg
from machine.shared_graph import kept, private, series
from machine import timeutil

FLEET, ago, mail = shared.FLEET, shared.ago, shared.mail
VERA, LEE, ZOE, BO = 'vera@secret.example', 'lee@client.example', 'zoe@gmail.com', 'bo@buyer.example'
PEOPLE = {VERA: 'U0VERA0001', LEE: 'U0LEE00001', ZOE: 'U0ZOE00001', BO: 'U0BO000001'}
SERVICES = {'sl': 'slack', 'cal': 'calendar', 'tm': 'teams', 'wa': 'whatsapp', 'tg': 'telegram', 'sg': 'signal', 'im': 'imessage', 'li': 'linkedin',
            'x': 'x', 'crm': 'salesflare', 'desk': 'intercom', 'gh': 'github', 'docs': 'docs'}


def message(rng, n):
    """One made-up message of any kind, in one of a few threads, with one of a few people on it."""
    who, other, t = rng.choice(list(PEOPLE)), rng.choice(list(PEOPLE)), rng.randrange(4)
    mine, cc = 'own1@acme.example', {'cc': other} if rng.random() < .3 else {}
    account, kind, meta = rng.choice((
        ('work', 'gmail.message', {'from': who, 'to': mine, 'labels': rng.choice((['INBOX'], ['CATEGORY_UPDATES'])), 'thread_id': f't{t}', **cc}),
        ('work', 'gmail.message', {'from': 'no-reply@audit.example', 'to': mine, 'labels': ['INBOX'], 'thread_id': f't{t}'}),
        ('work', 'gmail.message', {'from': mine, 'to': who, 'labels': ['SENT'], 'thread_id': f't{t}', **cc}),
        ('work', 'gmail.message', {'from': who, 'to': mine, 'labels': ['INBOX'], **cc}),
        ('desk', 'intercom.conversation', {'from': who, 'contact_email': other, 'conversation_id': 450 + t}),
        ('sl', 'slack.message', {'user_id': PEOPLE[who], 'channel_id': f'C0TEAM000{t}', 'message_ts': f'{n}.1', 'thread_ts': f'{t}.1', 'conversation_type': 'channel', 'slack_connect': True}),
        ('sl', 'slack.message', {'user_id': PEOPLE[who], 'channel_id': f'D0TEAM000{t}', 'message_ts': f'{n}.1', 'conversation_type': 'dm', 'slack_connect': True}),
        ('tm', 'teams.message', {'from': who, 'to': [mine], 'chat_id': f'19:{t}', 'chat_kind': rng.choice(('oneOnOne', 'group'))}),
        ('wa', 'whatsapp.message', {'from': who, 'to': [other], 'chat_id': f'32{t}'}),
        ('tg', 'telegram.message', {'from': who, 'to': [mine], 'chat_id': 70 + t}),
        ('sg', 'signal.message', {'from': who, 'to': [mine], 'chat_id': f's{t}'}),
        ('im', 'imessage.message', {'from': who, 'to': [mine], 'chat_id': f'i{t}'}),
        ('li', 'linkedin.message', {'from': who, 'conversation_id': f'l{t}'}),
        ('x', 'x.dm', {'from': who, 'conversation_id': f'd{t}'}),
        ('cal', 'calendar.event', {'organizer': {'email': mine}, 'attendees': [{'email': who}, {'email': other}], 'recurring_event_id': f'week{t}'}),
        ('cal', 'calendar.event', {'organizer': {'email': mine}, 'attendees': [{'email': who}]}),
        ('gh', 'github.notification', {'from': who, 'repo': 'acme/app', 'number': t}),
        ('docs', 'docs.comment', {'from': who, 'file_id': f'f{t}', 'comment_id': 'c'}),
        ('home', 'gmail.message', {'from': who, 'to': 'own1@home.example', 'labels': ['INBOX'], 'thread_id': f't{t}'})))
    return {'account_id': account, 'source_id': f'{account}-r{n}', 'kind': kind, 'occurred_at': ago(rng.choice((0, 2, 9, 90)), rng.randrange(9)),
            'title': f'Message {n}', 'body': 'Text', 'deleted': False, 'metadata': meta}


class Asks(unittest.TestCase):
    PROTECT, _ready = True, {}
    machine, _set_up, setUp = shared.SharedGraph.machine, shared.SharedGraph._set_up, shared.SharedGraph.setUp
    rounds, ok, add, event_id, judge = (getattr(shared.SharedGraph, n) for n in ('rounds', 'ok', 'add', 'event_id', 'judge'))
    setUpClass = classmethod(shared.SharedGraph.setUpClass.__func__)

    def connect(self):
        box = self.own
        box.config['accounts'] += [{'id': i, 'email': 'own1@acme.example', 'service': s, 'boundary': 'work:Acme'} for i, s in SERVICES.items()]
        for c in box.graph_connections(FLEET):
            if not c['personal'] and not c['on']:
                box.graph_connection(FLEET, c['id'], True)
        self.assertEqual(set(box.graph_accounts(FLEET)), {'work', *SERVICES})
        with box.store.connect() as db:
            for address, user in PEOPLE.items():
                db.execute('INSERT OR REPLACE INTO identity_names(identifier,name,email,checked_at) VALUES(?,?,?,?)', ('slack:' + user, address, address, timeutil.now()))
            db.execute("INSERT INTO boards(id,name,stages,source,created_at) VALUES(90,'Sales','[\"Talks\"]','owner',?)", (timeutil.now(),))
            db.execute("INSERT INTO projects(id,name,board_id,stage,created_at) VALUES(90,'Renewal',90,'Talks',?)", (timeutil.now(),))

    def known(self):
        """Everyone in the graph, with their own address only."""
        for address in PEOPLE:
            self.sql("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,?) ON CONFLICT(id) DO NOTHING", 'email:' + address, address.split('@')[0].title(),
                     json.dumps({'identifiers': ['email:' + address]}))

    def verdicts(self):
        """{event id: (the gate's answer, how the thread is seen)}, each question on its own, asked in any order."""
        with self.own.store.connect() as db:
            rows = [{**dict(r), 'metadata': json.loads(r['metadata'])} for r in db.execute('SELECT id,account_id,kind,metadata FROM events WHERE deleted=0')]
            random.Random(len(rows)).shuffle(rows)
            gate, seen = self.own.team_gate(db, FLEET), self.own.scopes(db)[FLEET].as_asked()
            return {r['id']: (gate(r), sg.visibility(db, seen, r)) for r in rows}

    def same(self, note=''):
        """What the questions say, checked against reading every message."""
        found = self.verdicts()
        with patch.object(sg.Scope, 'as_asked', lambda scope: scope):
            every = self.verdicts()
        with self.own.store.connect() as db:  # said by kind and thread when they differ
            self.assertEqual([], [(tuple(db.execute('SELECT kind,metadata FROM events WHERE id=?', (i,)).fetchone()), found[i], every[i]) for i in every if found[i] != every[i]], note)
        return found

    def gate(self, source):
        return self.same()[self.event_id(self.own, source)][0]

    def sql(self, text, *args):
        with self.own.store.connect() as db:
            db.execute(text, args)

    def rewrite(self, table, column, key, **fields):
        """These fields of a JSON column, read and written as the app does (most of it is sealed)."""
        with self.own.store.connect() as db:
            where = 'source_id' if table == 'events' and isinstance(key, str) else 'id'
            now = json.loads(db.execute(f'SELECT {column} FROM {table} WHERE {where}=?', (key,)).fetchone()[0])
            db.execute(f'UPDATE {table} SET {column}=? WHERE {where}=?', (json.dumps({**now, **fields}), key))

    # Each thing that turns a thread private, and where it is decided. A yes before it, a no at the next question.
    def turned(self, change, source='work-2', first=True):
        self.assertIs(self.gate(source), first)
        change()
        self.assertIs(self.gate(source), not first)

    def thread(self):
        self.connect()
        self.add(self.own, mail('work', 1, f'Lee Park <{LEE}>', 'own1@acme.example', 'Quote', 'Text', 3, 't-a', cc=ZOE),
                 mail('work', 2, f'Lee Park <{LEE}>', 'own1@acme.example', 'Re: Quote', 'Text', 1, 't-a'))
        self.judge(self.own, ('work-2', 'client', 'Lee asked for a quote'))
        self.known()

    def test_keep_private_on_someone_who_is_only_on_an_older_message(self):  # sg.keep_private: share_private
        self.thread()
        with self.own.store.connect() as db:
            self.turned(lambda: (sg.keep_private(db, 'email:' + ZOE), db.commit()))

    def test_someone_kept_private_who_is_not_in_the_graph_any_more(self):  # Scope.private_ids, before the next graph build
        self.thread()
        self.sql("INSERT INTO share_private(node_id,at) VALUES(?,?)", 'email:' + VERA, timeutil.now())
        self.sql('DELETE FROM graph_nodes WHERE id=?', 'email:' + VERA)
        self.turned(lambda: self.own.store.commit_page('work', {}, [mail('work', 3, f'Vera <{VERA}>', 'own1@acme.example', 'Re', 'Text', 0, 't-a')]))

    def test_only_you_on_the_thread(self):  # sg.set_hand: share_threads.hand
        self.thread()
        with self.own.store.connect() as db:
            self.turned(lambda: sg.set_hand(db, self.event_id(self.own, 'work-1'), 'private') and db.commit())

    def test_the_review_calls_it_sensitive(self):  # sg.judge: share_threads.verdict
        self.thread()
        self.turned(lambda: self.judge(self.own, ('work-2', 'sensitive', 'x')))

    def test_the_review_calls_it_personal(self):
        self.thread()
        self.turned(lambda: self.judge(self.own, ('work-2', 'personal', 'x')))

    def test_a_rule_for_an_address_or_a_domain(self):  # sg.set_rule: share_rules
        self.thread()
        self.turned(lambda: self.sql("INSERT INTO share_rules(key,choice,name,at) VALUES(?,'private','Zoe',?)", ZOE, timeutil.now()))
        self.sql('DELETE FROM share_rules')
        self.turned(lambda: self.sql("INSERT INTO share_rules(key,choice,name,at) VALUES('@client.example','private','Client',?)", timeutil.now()))

    def test_someone_becomes_personal_or_family(self):  # graph.own_life of graph_nodes.info
        self.thread()
        self.turned(lambda: self.rewrite('graph_nodes', 'info', 'email:' + ZOE, side='personal', side_by='owner', side_why='owner'))

    def test_someone_merged_into_a_person_kept_private_and_split_off_again(self):  # graph_nodes.info identifiers
        self.thread()
        self.sql("INSERT INTO share_private(node_id,at) VALUES(?,?)", 'email:' + VERA, timeutil.now())
        ids = lambda *who: self.rewrite('graph_nodes', 'info', 'email:' + VERA, identifiers=['email:' + w for w in who])
        self.turned(lambda: ids(VERA, ZOE))
        self.turned(lambda: ids(VERA), first=False)

    def test_the_project_or_its_board_becomes_only_you(self):  # projects.visibility, boards.visibility (graph.hidden_project_ids)
        self.thread()
        self.sql('INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(?,90,?,?)', self.event_id(self.own, 'work-1'), 'owner', timeutil.now())
        self.turned(lambda: self.sql("UPDATE projects SET visibility='only_you' WHERE id=90"))
        self.sql('UPDATE projects SET visibility=NULL WHERE id=90')
        self.turned(lambda: self.sql("UPDATE boards SET visibility='only_you' WHERE id=90"))

    def test_the_connection_is_turned_off_or_becomes_personal(self):  # graph_connection, the account's boundary
        self.thread()
        self.turned(lambda: self.own.graph_connection(FLEET, 'work', False))
        self.own.graph_connection(FLEET, 'work', True)
        self.turned(lambda: self.own.config['accounts'][0].update(boundary='personal:Home'))

    def test_a_message_is_edited_arrives_or_goes(self):  # events: metadata, a new row, deleted
        self.thread()
        self.sql("INSERT INTO share_private(node_id,at) VALUES(?,?)", 'email:' + VERA, timeutil.now())
        self.turned(lambda: self.rewrite('events', 'metadata', 'work-1', cc=VERA))
        self.turned(lambda: self.sql("UPDATE events SET deleted=1 WHERE source_id='work-1'"), first=False)
        self.turned(lambda: self.own.store.commit_page('work', {}, [mail('work', 3, f'Vera <{VERA}>', 'own1@acme.example', 'Re', 'Text', 0, 't-a')]))

    def test_a_message_is_linked_to_someone_of_the_owners_own_life(self):  # graph_events (private_events)
        self.connect()
        self.add(self.own, *({'account_id': 'sg', 'source_id': f'sg-{n}', 'kind': 'signal.message', 'occurred_at': ago(n), 'title': 'Hi', 'body': 'Text', 'deleted': False,
                              'metadata': {'from': 'Lee', 'to': [LEE], 'chat_id': 's1'}} for n in (1, 2)))
        self.judge(self.own, ('sg-1', 'client', 'Lee wrote'))
        self.known()
        self.sql('INSERT OR REPLACE INTO event_projects(event_id,project_id,source,created_at) VALUES(?,90,?,?)', self.event_id(self.own, 'sg-1'), 'owner', timeutil.now())
        self.sql("INSERT INTO share_private(node_id,at) VALUES(?,?)", 'email:' + VERA, timeutil.now())
        self.turned(lambda: self.sql('INSERT OR REPLACE INTO graph_events(node_id,event_id,at,probable) VALUES(?,?,?,0)', 'email:' + VERA,
                                     self.event_id(self.own, 'sg-2'), timeutil.now()), source='sg-1')

    def test_sharing_is_paused_for_the_fleet(self):  # graph_paused
        self.thread()
        self.assertTrue(self.gate('work-2'))
        self.adm.graph_pause(FLEET, True)
        self.rounds()
        with self.own.store.connect() as db:
            self.assertIsNone(self.own.team_gate(db, FLEET))  # no gate: nothing is answered by itself

    # The same over made-up stores
    def test_it_says_what_reading_every_message_says_whatever_changed_and_whoever_changed_it(self):
        yes = held = 0
        self.connect()
        self.known()
        for seed in range(6):
            rng, n = random.Random(seed), seed * 1000
            self.sql('DELETE FROM events')
            for table in ('share_threads', 'share_private', 'share_rules', 'event_projects', 'graph_events'):
                self.sql(f'DELETE FROM {table}')
            events = [message(rng, n + i) for i in range(70)]
            for e in events:
                self.own.store.commit_page(e['account_id'], {}, [e])
            self.sort(rng)
            for step in range(8):
                change = rng.choice((self.new, self.edited, self.gone, self.private, self.linked, self.sort, self.on_board, self.elsewhere))
                change(rng, n + 100 + step)
                if step == 5:  # a restart: nothing kept in memory
                    kept.KEPT.items.clear(); kept.OVERVIEWS.items.clear()
                found = self.same((seed, step, change.__name__))
                yes += sum(v[0] for v in found.values())
                held += sum(v[1] == 'private' for v in found.values())
        self.assertGreater(yes, 200)
        self.assertGreater(held, 200)

    def any(self, rng, count=1, mail=False):
        with self.own.store.connect() as db:
            ids = [r[0] for r in db.execute("SELECT id FROM events WHERE deleted=0 AND (kind='gmail.message' OR ?) ORDER BY id", (not mail,))]
        return rng.sample(ids, count)

    def new(self, rng, n):
        e = message(rng, n)
        self.own.store.commit_page(e['account_id'], {}, [e])

    def edited(self, rng, n):
        key = rng.choice(('from', 'cc'))  # only mail has a cc
        self.rewrite('events', 'metadata', self.any(rng, mail=key == 'cc')[0], **{key: rng.choice(list(PEOPLE))})

    def gone(self, rng, n):
        self.sql('UPDATE events SET deleted=1 WHERE id=?', self.any(rng)[0])

    def private(self, rng, n):
        who = 'email:' + rng.choice(list(PEOPLE))
        self.sql(rng.choice(('INSERT OR REPLACE INTO share_private(at,node_id) VALUES(?,?)', 'DELETE FROM share_private WHERE ?<>node_id AND node_id=?')), timeutil.now(), who)

    def linked(self, rng, n):
        for i in self.any(rng, 3):
            self.sql('INSERT OR REPLACE INTO graph_events(node_id,event_id,at,probable) VALUES(?,?,?,0)', 'email:' + rng.choice(list(PEOPLE)), i, timeutil.now())

    def on_board(self, rng, n):
        for i in self.any(rng, 8):
            self.sql('INSERT OR REPLACE INTO event_projects(event_id,project_id,source,created_at) VALUES(?,90,?,?)', i, 'owner', timeutil.now())

    def sort(self, rng, n=0):
        with self.own.store.connect() as db:
            for r in db.execute('SELECT id,kind,metadata FROM events WHERE deleted=0').fetchall():
                if rng.random() < .8:
                    db.execute("INSERT INTO share_threads(thread,verdict,event_id,at) VALUES(?,?,?,?) ON CONFLICT(thread) DO UPDATE SET verdict=excluded.verdict",
                               (sg.thread_of(r['kind'], json.loads(r['metadata']), r['id']), rng.choice(('client',) * 6 + ('sensitive', 'other', 'internal')), r['id'], timeutil.now()))

    def elsewhere(self, rng, n):
        """Another process writes: someone is kept private, and one of the messages has them on it."""
        code = ('import sys,json; sys.path.insert(0,sys.argv[1]); import machine.main as m, timeutil\n'
                'from pathlib import Path\n'
                's=m.Store(Path(sys.argv[2]))\n'
                'with s.connect() as db:\n'
                " db.execute('INSERT OR REPLACE INTO share_private(node_id,at) VALUES(?,?)',('email:'+sys.argv[3],timeutil.now()))\n"
                " was=json.loads(db.execute('SELECT metadata FROM events WHERE id=?',(int(sys.argv[4]),)).fetchone()[0])\n"
                " db.execute('UPDATE events SET metadata=? WHERE id=?',(json.dumps({**was,'cc':sys.argv[3]}),int(sys.argv[4])))\n")
        subprocess.run([sys.executable, '-W', 'ignore', '-c', code, str(Path(graph.__file__).parents[2]), str(self.own.store.path), rng.choice(list(PEOPLE)), str(self.any(rng, mail=True)[0])],
                       check=True, capture_output=True, timeout=60)

    # What it reads, and what it does when it can't look a thread up
    def test_a_question_never_reads_every_message(self):
        self.thread()
        with patch.object(sg.Scope, '_read', side_effect=AssertionError('read every message')), self.own.store.connect() as db:
            sg.keep_private(db, 'email:' + VERA)
            self.assertTrue(self.own.team_gate(db, FLEET)(dict(db.execute("SELECT id,account_id,kind,metadata FROM events WHERE source_id='work-2'").fetchone())))

    def test_a_channel_is_read_once_for_all_its_threads(self):
        self.connect()
        self.add(self.own, *[{'account_id': 'sl', 'source_id': f'sl-{n}', 'kind': 'slack.message', 'occurred_at': ago(2), 'title': 'Message', 'body': 'Text', 'deleted': False,
                              'metadata': {'user_id': PEOPLE[VERA if n == 3 else LEE], 'channel_id': 'C0TEAM0001', 'message_ts': f'{n}.1', 'thread_ts': f'{n}.1',
                                           'conversation_type': 'channel', 'slack_connect': True}} for n in range(8)])
        with self.own.store.connect() as db:
            sg.keep_private(db, 'email:' + VERA)
            scope = self.own.scopes(db)[FLEET].as_asked()
            with patch.object(sg.Scope, '_unit_rows', autospec=True, side_effect=sg.Scope._unit_rows) as read:
                self.assertEqual([n for n in range(8) if scope.private_on(f'sl:C0TEAM0001:{n}.1')], [3])
            self.assertEqual(read.call_count, 1)

    def meetings(self, n=40):
        self.connect()
        self.add(self.own, *[{'account_id': 'cal', 'source_id': f'cal-{i}', 'kind': 'calendar.event', 'occurred_at': ago(i % 9), 'title': 'Weekly', 'body': '', 'deleted': False,
                              'metadata': {'organizer': {'email': 'own1@acme.example'}, 'attendees': [{'email': VERA if i == 1 else LEE}], 'recurring_event_id': f'week{i % 4}'}} for i in range(n)])

    def series(self):
        """The series someone kept private is on, asked as a person's page does and by reading every meeting."""
        with self.own.store.connect() as db:
            units = {f'cal:week{i}' for i in range(4)}
            found = self.own.scopes(db)[FLEET].private_among(units)
            with patch.object(series, 'private_on', return_value=None):
                self.assertEqual(found, self.own.scopes(db)[FLEET].private_among(units))
            return found[1]

    def opened(self, ask):
        with patch.object(private, 'item_people', wraps=private.item_people) as read:
            return ask(), read.call_count

    def test_only_a_changed_meeting_is_opened_again_and_who_is_private_is_asked_each_time(self):
        self.meetings()
        ask = lambda: series.private_on(scope, db, {f'cal:week{i}' for i in range(4)})[1]  # noqa: E731
        with self.own.store.connect() as db:
            sg.keep_private(db, 'email:' + VERA)
        self.assertEqual(self.series(), {'cal:week1'})
        with self.own.store.connect() as db:
            scope = self.own.scopes(db)[FLEET]
            self.assertEqual(self.opened(ask), ({'cal:week1'}, 0))
        self.add(self.own, mail('work', 5, f'Lee Park <{LEE}>', 'own1@acme.example', 'Quote', 'Text', 1, 't-b'))  # another message: nothing to read
        self.rewrite('events', 'metadata', 'cal-2', attendees=[{'email': VERA}])
        with self.own.store.connect() as db:
            self.assertEqual(self.opened(ask), ({'cal:week1', 'cal:week2'}, 1))
        self.sql("UPDATE events SET deleted=1 WHERE source_id='cal-1'")
        self.assertEqual(self.series(), {'cal:week2'})
        self.sql("UPDATE events SET deleted=0 WHERE source_id='cal-1'")
        self.assertEqual(self.series(), {'cal:week1', 'cal:week2'})
        with self.own.store.connect() as db:
            sg.set_rule(db, LEE, 'private')
        self.assertEqual(self.opened(self.series)[0], {f'cal:week{i}' for i in range(4)})
        self.sql("DELETE FROM events WHERE source_id='cal-2'")
        with self.own.store.connect() as db:
            sg.set_rule(db, LEE, None)
        self.assertEqual(self.series(), {'cal:week1'})

    def test_a_meeting_moved_to_another_series_or_not_saved_yet_counts_at_once(self):
        self.meetings()
        with self.own.store.connect() as db:
            sg.keep_private(db, 'email:' + VERA)
        self.assertEqual(self.series(), {'cal:week1'})
        self.rewrite('events', 'metadata', 'cal-1', recurring_event_id='week3')
        self.assertEqual(self.series(), {'cal:week3'})
        with self.own.store.connect() as db:  # in a write of its own: not kept, read as it is there
            now = json.loads(db.execute("SELECT metadata FROM events WHERE source_id='cal-1'").fetchone()[0])
            db.execute("UPDATE events SET metadata=? WHERE source_id='cal-1'", (json.dumps({**now, 'recurring_event_id': 'week0'}),))
            self.assertIsNone(series.private_on(self.own.scopes(db)[FLEET], db, {'cal:week0'}))
            self.assertEqual(self.own.scopes(db)[FLEET].private_among({'cal:week0', 'cal:week3'})[1], {'cal:week0'})
            db.rollback()
        self.assertEqual(self.series(), {'cal:week3'})

    def stored(self, source):
        with self.own.store.connect() as db:
            plain = db.cursor()
            plain.row_factory = None  # unopened
            return plain.execute('SELECT metadata FROM events WHERE source_id=?', (source,)).fetchone()[0]

    def during(self, change, sql):
        """The series, with this change by another connection right after the first read that starts so."""
        real, done = series.stamps._raw, []

        def raw(db, asked, args):
            if not done and asked.startswith(sql):
                done.append(change())
            return real(db, asked, args)
        with patch.object(series.stamps, '_raw', raw):
            found = self.series()
        self.assertTrue(done)
        return found

    def test_a_meeting_edited_while_it_is_read_and_put_back_later(self):
        self.meetings()
        with self.own.store.connect() as db:
            sg.keep_private(db, 'email:' + VERA)
        before = self.stored('cal-1')
        opening = 'SELECT id,kind,metadata FROM events WHERE id IN'
        self.assertEqual(self.during(lambda: self.rewrite('events', 'metadata', 'cal-1', attendees=[{'email': LEE}]), opening), set())
        self.sql("UPDATE events SET metadata=? WHERE source_id='cal-1'", before)
        self.assertEqual(self.stored('cal-1'), before)
        self.assertEqual(self.series(), {'cal:week1'})

    def test_a_meeting_replaced_between_what_is_kept_and_which_are_there(self):
        self.meetings()
        with self.own.store.connect() as db:
            sg.keep_private(db, 'email:' + VERA)
        self.assertEqual(self.series(), {'cal:week1'})
        real, done = series._found, []

        def found(*args):
            if not done:
                done.append(True)
                self.sql("UPDATE events SET deleted=1 WHERE source_id='cal-1'")
                self.rewrite('events', 'metadata', 'cal-5', attendees=[{'email': VERA}])
            return real(*args)
        with patch.object(series, '_found', found):
            self.assertEqual(self.series(), {'cal:week1'})
        self.assertTrue(done)

    def test_a_meeting_that_repeats_nothing_asked_with_a_series(self):
        self.meetings()
        self.add(self.own, {'account_id': 'cal', 'source_id': 'once', 'kind': 'calendar.event', 'occurred_at': ago(2), 'title': 'Once', 'body': '', 'deleted': False,
                            'metadata': {'attendees': [{'email': VERA}]}})
        with self.own.store.connect() as db:
            sg.keep_private(db, 'email:' + VERA)
            once = 'ev:' + str(db.execute("SELECT id FROM events WHERE source_id='once'").fetchone()[0])
        with self.own.store.connect() as db:
            self.assertEqual(self.own.scopes(db)[FLEET].private_among({once, 'cal:week2'})[1], {once})

    def test_where_the_series_can_not_be_kept_all_meetings_are_read_once(self):
        self.meetings()
        with self.own.store.connect() as db:
            sg.keep_private(db, 'email:' + VERA)
            scope = self.own.scopes(db)[FLEET].as_asked()
            with patch.object(series, 'private_on', return_value=None), patch.object(sg.Scope, '_unit_rows', autospec=True, side_effect=sg.Scope._unit_rows) as read:
                self.assertEqual([i for i in range(4) if scope.private_on(f'cal:week{i}', True)], [1])
            self.assertEqual(read.call_count, 1)

    def test_a_kind_of_thread_it_has_no_key_for_is_never_guessed(self):
        """A thread of a kind added later has no lookup yet: then every message is read, as before."""
        self.thread()
        with self.own.store.connect() as db:
            sg.keep_private(db, 'email:' + VERA)
            scope, read = self.own.scopes(db)[FLEET].as_asked(), []
            with patch.object(sg.Scope, '_read', lambda s: read.append(1) or s._private_found.update(units=({'new:1'}, {'new:1'}, set()))):
                self.assertTrue(scope.private_on('new:1'))
            self.assertEqual(read, [1])

    def test_a_question_that_can_not_be_read_is_no_answer(self):
        self.thread()
        with self.own.store.connect() as db:
            sg.keep_private(db, 'email:' + VERA)
            gate = self.own.team_gate(db, FLEET)
            with patch.object(sg.Scope, '_unit_rows', side_effect=OSError('disk')), self.assertRaises(OSError):
                gate(dict(db.execute("SELECT id,account_id,kind,metadata FROM events WHERE source_id='work-2'").fetchone()))


if __name__ == '__main__':
    unittest.main()
