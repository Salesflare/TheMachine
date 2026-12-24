"""Which threads are automated mail and which have someone kept private on them (machine/shared_graph/messages.py), with
only the changed messages opened: always what opening every message gives, whatever changed, whoever changed it, after a
restart, and in the publish's own process. Whatever makes a thread private counts at the next question."""
import json
import random
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import assistant as a
from machine import apart as child, forgotten_people
from machine.graph import core as graph
from machine.shared_graph import core as sg, messages, private

AT = '2026-09-01T09:00:00+00:00'
PEOPLE = ['vera@secret.example', 'lee@client.example', 'bo@buyer.example', 'no-reply@audit.example', 'billing@tool.example', 'own1@acme.example', 'kim@acme.example']
ACCOUNTS = ['work', 'desk', 'sl', 'cal', 'tm']


def everything(scope):
    """What a pass that opens every message says, each rule written out: the answer to compare with."""
    wrote, mail, found = set(), set(), (set(), set(), set())
    members = {u for u, address in scope.slack_email.items() if scope.private_address(address)}
    for e in scope._db.execute('SELECT id,kind,account_id,metadata FROM events WHERE deleted=0').fetchall():
        if e['account_id'] not in scope.accounts:
            continue
        m = json.loads(e['metadata'])
        thread, unit, tied = sg.thread_of(e['kind'], m, e['id']), sg.unit_of(e['kind'], m, e['id']), e['id'] in scope.private_events
        if e['kind'] in private.MAIL_KINDS:
            mail.add(thread)
            if scope.owner_side(m) or not private.automated_message(m):
                wrote.add(thread)
        if tied:
            found[2].add(unit)
        if e['kind'] == 'slack.message' and not tied and m.get('user_id') not in members:
            continue  # visibility reads this one from the message itself
        hit = any(map(scope.private_address, [*private.addresses(m), *(scope.slack_people(m) if e['kind'] == 'slack.message' else ())]))
        if hit:
            found[0].add(unit)
        if hit or e['kind'] in private.ITEMS and any(map(scope.private_address, private.item_people(m))):
            found[1].add(unit)
    return mail - wrote, found, mail


class Messages(unittest.TestCase):
    PROTECT = None

    def setUp(self):
        messages._KEPT.clear(); self.addCleanup(messages._KEPT.clear)
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        self.path, self.n = Path(temp.name) / 'events.sqlite', 0
        self.store = a.Store(self.path, protect=self.PROTECT)
        self.accounts, self.internal, self.mine, self.personal = list(ACCOUNTS), {'acme.example'}, {'own1@acme.example'}, set()
        with self.store.connect() as db:
            sg.ensure(db)
            db.executemany('INSERT INTO identity_names(identifier,name,email,checked_at) VALUES(?,?,?,?)',
                           [('slack:U0VERA0001', 'Vera', 'vera@secret.example', AT), ('slack:U0LEE00001', 'Lee', 'lee@client.example', AT)])
            for who in PEOPLE[:3]:
                self.person(db, who)
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('org:client.example','org','Client',1,1,?)", (json.dumps({'domain': 'client.example'}),))

    def person(self, db, who, **info):
        db.execute("INSERT OR REPLACE INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,?)",
                   ('email:' + who, who, json.dumps({'identifiers': ['email:' + who], **info})))

    def scope(self, db):
        return sg.Scope(db, self.accounts, self.internal, self.mine, self.personal)

    def message(self, account, kind, **metadata):
        self.n += 1
        return {'account_id': account, 'source_id': f'{account}-{self.n}', 'kind': kind, 'occurred_at': AT, 'title': 'A message', 'body': 'Text', 'deleted': False, 'metadata': metadata}

    def mail(self, sender='lee@client.example', thread='t-1', to='own1@acme.example', **more):
        return self.message('work', 'gmail.message', **{'from': f'Someone <{sender}>', 'to': to, 'labels': ['INBOX'], 'thread_id': thread, **more})

    def add(self, *events):
        for account in dict.fromkeys(e['account_id'] for e in events):
            self.store.commit_page(account, {}, [e for e in events if e['account_id'] == account])
        with self.store.connect() as db:
            return [db.execute('SELECT id FROM events WHERE source_id=?', (e['source_id'],)).fetchone()[0] for e in events]

    def ask(self, note=''):
        """(automated, units) as a new scope has them, checked against opening everything."""
        with self.store.connect() as db:
            scope = self.scope(db)
            automated, units, mail = everything(scope)
            self.assertEqual({t for t in mail if t in scope.automated}, automated, note)
            self.assertNotIn('gm:nowhere', scope.automated)
            self.assertEqual(scope.private_units, units, note)
        return automated, units

    def change(self, sql, *args):
        with self.store.connect() as db:
            self.assertGreater(db.execute(sql, args).rowcount, 0)

    def rewrite(self, event, **metadata):
        with self.store.connect() as db:
            now = json.loads(db.execute('SELECT metadata FROM events WHERE id=?', (event,)).fetchone()[0])
            db.execute('UPDATE events SET metadata=? WHERE id=?', (json.dumps({**now, **metadata}), event))

    def filled(self, many=200):
        """A store with much mail that never changes, read once."""
        self.add(*(self.mail(thread=f'old-{i}') for i in range(many)))
        self.ask()

    def turns_private(self, make, unit='gm:t-1', part=0):
        """make() turns this unit private: not so before, so at the next question."""
        self.assertNotIn(unit, self.ask()[1][part])
        make()
        self.assertIn(unit, self.ask()[1][part])

    def keep(self, node, on=True):
        with self.store.connect() as db:
            sg.keep_private(db, node, on)

    # ---- everything that turns a thread private, each at the next question

    def test_keep_private_on_a_person(self):
        self.add(self.mail('vera@secret.example'), self.mail(thread='t-2'))
        self.turns_private(lambda: self.keep('email:vera@secret.example'))
        self.keep('email:vera@secret.example', False)
        self.assertEqual(self.ask()[1], (set(), set(), set()))

    def test_keep_private_on_an_organization(self):
        self.add(self.mail('new@client.example'))
        self.turns_private(lambda: self.keep('org:client.example'))

    def test_an_always_private_rule(self):
        self.add(self.mail(cc='Bo <bo@buyer.example>'))

        def rule():
            with self.store.connect() as db:
                sg.set_rule(db, '@buyer.example', 'private')
        self.turns_private(rule)

    def test_someone_of_the_owners_own_life(self):
        self.add(self.mail('vera@secret.example'))
        self.turns_private(lambda: self.personal.add('email:vera@secret.example'))

    def test_two_people_joined_and_split(self):
        self.keep('email:vera@secret.example')
        self.add(self.mail('bo@buyer.example'))

        def join():
            with self.store.connect() as db:
                self.person(db, 'vera@secret.example', identifiers=['email:vera@secret.example', 'email:bo@buyer.example'])
        self.turns_private(join)
        with self.store.connect() as db:
            self.person(db, 'vera@secret.example')
        self.assertEqual(self.ask()[1][0], set())

    def test_a_private_person_deleted_for_good(self):
        self.add(self.mail('gone@far.example'))

        def forget():
            with self.store.connect() as db:
                forgotten_people.remember_private(db, {'gone@far.example'}, AT)
        self.turns_private(forget)

        def another():
            with self.store.connect() as db:
                forgotten_people.remember_private(db, {'also@far.example'}, AT)
        self.add(self.mail('also@far.example', 't-9'))
        self.turns_private(another, 'gm:t-9')

    def test_a_reply_a_changed_message_and_a_link(self):
        self.keep('email:vera@secret.example')
        self.filled()
        one, two, three = self.add(self.mail(), self.mail(thread='t-2'), self.mail(thread='t-3'))
        self.turns_private(lambda: self.add(self.mail(cc='vera@secret.example')))
        self.turns_private(lambda: self.rewrite(two, cc='Vera <Vera@Secret.example>'), 'gm:t-2')
        self.turns_private(lambda: self.change('INSERT INTO graph_events(node_id,event_id,at,probable) VALUES(?,?,?,0)', 'email:vera@secret.example', three, AT), 'gm:t-3', 2)
        self.turns_private(lambda: self.rewrite(one, thread_id='t-4', cc='vera@secret.example'), 'gm:t-4')

    def test_a_message_back_and_an_account_added(self):
        self.keep('email:vera@secret.example')
        event, = self.add(self.mail('vera@secret.example'))
        self.change('UPDATE events SET deleted=1 WHERE id=?', event)
        self.turns_private(lambda: self.change('UPDATE events SET deleted=0 WHERE id=?', event))
        self.accounts.remove('work')
        self.turns_private(lambda: self.accounts.append('work'))
        self.change("UPDATE events SET account_id='home' WHERE id=?", event)
        self.turns_private(lambda: self.change("UPDATE events SET account_id='work' WHERE id=?", event))

    def test_a_slack_members_address(self):
        self.keep('email:vera@secret.example')
        self.add(self.message('sl', 'slack.message', channel_id='C1', message_ts='1.1', user_id='U0NEW00001'))
        self.turns_private(lambda: self.change("INSERT INTO identity_names(identifier,name,email,checked_at) VALUES('slack:U0NEW00001','V','vera@secret.example',?)", AT), 'sl:C1:1.1')

    def test_a_guest_added_to_a_meeting_and_a_chat(self):
        self.keep('email:vera@secret.example')
        event, _ = self.add(self.message('cal', 'calendar.event', attendees=[{'email': 'lee@client.example'}], recurring_event_id='weekly'),
                            self.message('tm', 'teams.message', chat_id='c-1', chat_kind='oneOnOne', to=['lee@client.example']))
        self.turns_private(lambda: self.rewrite(event, attendees=[{'email': 'vera@secret.example'}]), 'cal:weekly', 1)
        self.turns_private(lambda: self.add(self.message('tm', 'teams.message', chat_id='c-1', chat_kind='oneOnOne', to=['vera@secret.example'])), 'teams:c-1')

    # ---- everything that makes a thread automated mail, which never goes

    def test_what_makes_a_thread_automated_or_not(self):
        self.filled()
        reply, _ = self.add(self.mail('kim@acme.example'), self.mail('no-reply@audit.example'))
        self.assertNotIn('gm:t-1', self.ask()[0])
        self.change('DELETE FROM events WHERE id=?', reply)
        self.assertIn('gm:t-1', self.ask()[0])
        event, = self.add(self.mail())
        self.assertNotIn('gm:t-1', self.ask()[0])
        self.rewrite(event, labels=['CATEGORY_PROMOTIONS'])
        self.assertIn('gm:t-1', self.ask()[0])
        self.internal.add('audit.example')  # the company's own domain now: a colleague's side
        self.assertNotIn('gm:t-1', self.ask()[0])
        self.internal.remove('audit.example')
        self.assertIn('gm:t-1', self.ask()[0])
        self.mine.add('no-reply@audit.example')
        self.assertNotIn('gm:t-1', self.ask()[0])

    # ---- the same as opening everything, whatever happened

    def step(self, db, at):
        """One change, as the app or another process makes them."""
        ids = [r[0] for r in db.execute('SELECT id FROM events')]
        event, who, thread = at.choice(ids), at.choice(PEOPLE), 't-%d' % at.randrange(12)
        meta = json.loads(db.execute('SELECT metadata FROM events WHERE id=?', (event,)).fetchone()[0])
        what = at.randrange(13)
        if what == 0:
            db.execute('UPDATE events SET metadata=? WHERE id=?', (json.dumps({**meta, 'cc': who}), event))
        elif what == 1:
            db.execute('UPDATE events SET metadata=? WHERE id=?', (json.dumps({**meta, 'labels': at.choice([['INBOX'], ['SENT'], ['CATEGORY_UPDATES'], []])}), event))
        elif what == 2:
            db.execute('UPDATE events SET metadata=? WHERE id=?', (json.dumps({**meta, 'thread_id': thread, 'from': who}), event))
        elif what == 3:
            db.execute('UPDATE events SET deleted=1-deleted WHERE id=?', (event,))
        elif what == 4:
            db.execute('DELETE FROM events WHERE id=?', (event,))
        elif what == 5:
            db.execute('UPDATE events SET account_id=? WHERE id=?', (at.choice(['work', 'home', 'desk']), event))
        elif what == 6:
            db.execute('INSERT OR REPLACE INTO graph_events(node_id,event_id,at,probable) VALUES(?,?,?,?)', ('email:' + at.choice(PEOPLE[:3]), event, AT, at.randrange(2)))
        elif what == 7:
            db.execute('DELETE FROM graph_events WHERE event_id IN (SELECT event_id FROM graph_events LIMIT 1)')
        elif what == 8:
            sg.keep_private(db, at.choice(['email:vera@secret.example', 'email:bo@buyer.example', 'org:client.example']), at.random() < .6)
        elif what == 9:
            sg.set_rule(db, at.choice(['bo@buyer.example', '@audit.example', 'kim@acme.example']), at.choice(['private', 'team', None]))
        elif what == 10:
            self.person(db, 'bo@buyer.example', identifiers=['email:bo@buyer.example', 'email:' + who])
        elif what == 11:
            db.execute("UPDATE identity_names SET email=? WHERE identifier='slack:U0LEE00001'", (who,))
        else:
            forgotten_people.remember_private(db, {who}, AT)

    def random_message(self, at):
        who, other, n = at.choice(PEOPLE), at.choice(PEOPLE), at.randrange(12)
        return at.choice([
            lambda: self.mail(who, f't-{n}', other, labels=[at.choice(['INBOX', 'SENT', 'SPAM'])]),
            lambda: self.mail(who, None, other),
            lambda: self.message('desk', 'intercom.conversation', **{'from': who, 'conversation_id': n}),
            lambda: self.message('sl', 'slack.message', channel_id=f'C{n % 3}', message_ts=str(n), user_id=at.choice(['U0VERA0001', 'U0LEE00001', 'U0OTHER001']),
                                 **({'conversation_type': 'dm', 'dm_user': 'U0VERA0001'} if n % 3 == 0 else {})),
            lambda: self.message('cal', 'calendar.event', organizer={'email': who}, attendees=[{'email': other}], **({'recurring_event_id': f's-{n}'} if n % 2 else {})),
            lambda: self.message('tm', 'teams.message', chat_id=f'c-{n}', chat_kind=at.choice(['oneOnOne', 'group']), to=[who, other]),
            lambda: self.message('wa', 'whatsapp.message', chat_id=f'w-{n}', **{'from': who})])()

    def test_whatever_changes_it_says_what_opening_everything_says(self):
        self.accounts.append('wa')
        for seed in range(6):
            at = random.Random(seed)
            most = mock.patch.object(messages, 'MOST_KEPT', (4_000_000, 700)[seed % 2])  # 700: some of the accounts asked for fit, all of them don't
            most.start(); self.addCleanup(most.stop); messages._KEPT.clear()
            self.add(*(self.random_message(at) for _ in range(90)))
            other = a.Store(self.path, protect=self.PROTECT)  # as another process has it: its own connections
            for n in range(45):
                if at.random() < .4:
                    self.add(*(self.random_message(at) for _ in range(at.randrange(1, 4))))
                with (other if at.random() < .5 else self.store).connect() as db:
                    self.step(db, at)
                if at.random() < .1:
                    self.accounts = at.sample([*ACCOUNTS, 'wa'], at.randrange(1, 7))
                if at.random() < .05:
                    messages._KEPT.clear()  # a restart
                if at.random() < .1:  # by way of the publish's own process
                    messages.keep(self.accounts, child._loads(child._dumps(messages.handed(self.accounts))))
                self.ask((seed, n))
                self.assertLessEqual(sum(r.size() for r in messages._KEPT.values()), messages.MOST_KEPT)

    def test_a_change_of_its_own_that_is_undone_leaves_nothing(self):
        self.keep('email:vera@secret.example')
        event, = self.add(self.mail('vera@secret.example'))
        self.ask()
        with self.store.connect() as db:
            db.execute('UPDATE events SET metadata=? WHERE id=?', (json.dumps({'from': 'lee@client.example', 'thread_id': 't-1'}), event))
            self.assertNotIn('gm:t-1', self.scope(db).private_units[0])
            db.rollback()
        self.assertIn('gm:t-1', self.ask()[1][0])

    # ---- and only what changed is opened

    def opened(self):
        """How many messages the next question reads the content of."""
        seen, real = [], messages._Opening.stretch
        with mock.patch.object(messages._Opening, 'stretch', lambda self, rows, opened: seen.extend(rows) or real(self, rows, opened)):
            with self.store.connect() as db:
                scope = self.scope(db)
                scope.automated, scope.private_units
        return len(seen)

    def test_only_the_changed_messages_are_opened(self):
        self.keep('email:vera@secret.example')
        self.filled(400)
        self.assertEqual(self.opened(), 0)
        event = self.add(self.mail())[0]
        self.assertTrue(0 < self.opened() <= messages.STRETCH)
        self.assertEqual(self.opened(), 0)
        self.rewrite(event - 200, labels=['SENT'])
        self.assertTrue(0 < self.opened() <= messages.STRETCH)
        self.keep('email:bo@buyer.example')
        self.assertEqual(self.opened(), 401)
        self.assertEqual(self.opened(), 0)

    def test_a_mailbox_over_the_limit_is_opened_in_full_each_time_and_keeps_nothing(self):
        self.keep('email:vera@secret.example')
        self.filled(400)
        self.add(self.mail('vera@secret.example'), self.mail('no-reply@audit.example', 't-2'))
        messages._KEPT.clear()
        with mock.patch.object(messages, 'MOST_KEPT', 1500):
            for _ in range(2):
                self.assertEqual(self.opened(), 402)
                self.assertEqual(sum(r.size() for r in messages._KEPT.values()), 0)
            automated, units = self.ask()
            messages.keep(self.accounts, child._loads(child._dumps(messages.handed(self.accounts))))
            self.assertEqual(self.ask(), (automated, units))
        self.assertIn('gm:t-1', units[0])
        self.assertIn('gm:t-2', automated)

    def test_what_another_version_found_is_not_used(self):
        self.filled(40)
        with mock.patch.object(messages, 'RULES', b'another version'):
            self.assertEqual(self.opened(), 40)

    def test_the_publish_process_goes_by_what_is_kept_and_hands_back_what_it_found(self):
        self.keep('email:vera@secret.example')
        self.filled(100)
        self.add(self.mail('vera@secret.example'))
        from machine.shared_graph import apart
        args = (self.accounts, self.internal, self.mine, [])
        real, handed = child.call, []

        def call(module, request, *rest):
            made = request()
            handed.append(made['messages'])
            return real(module, lambda: made, *rest)
        with mock.patch.object(child, 'call', call):
            self.assertIsNotNone(apart.run(self.store, args, [b'k' * 32], b's' * 32, set(), []))
        self.assertTrue(handed[0]['digests'])
        self.assertEqual(self.opened(), 0)  # the new mail was opened there
        self.assertIn('gm:t-1', self.ask()[1][0])

    def test_every_file_a_question_runs_through_is_part_of_the_rules(self):
        self.accounts.append('wa')
        at, ran, root = random.Random(1), set(), str(messages.ROOT)
        with self.store.connect() as db:
            sg.keep_private(db, 'email:vera@secret.example')
            forgotten_people.remember_private(db, {'gone@far.example'}, AT)
        self.add(*(self.random_message(at) for _ in range(120)), self.message('cal', 'calendar.event', attendees=[{'email': 'room-1@resource.calendar.google.com', 'displayName': 'Room 1'}]))

        def follow(frame, what, arg):
            ran.add(frame.f_code.co_filename)
        with self.store.connect() as db:
            scope = self.scope(db)
            graph.bulk.cache_clear()
            sys.setprofile(follow)
            try:
                scope.private_units, 'gm:t-1' in scope.automated
            finally:
                sys.setprofile(None)
        ran = {str(Path(f).resolve().relative_to(root)) for f in ran if f.startswith(root)}
        self.assertIn('machine/graph/core.py', ran)
        self.assertEqual({f for f in ran if not f.startswith('tests/')} - set(messages.RULE_FILES), set())

    def test_who_is_private_is_worked_out_again_after_a_join_or_a_deletion(self):
        """A scope is kept between requests until one of its tables changes: also those of people who are not in the Graph."""
        from machine import stamps
        from machine.shared_graph import kept
        def now():
            with self.store.connect() as db:
                return stamps.stamp(db, kept.SCOPE_TABLES)
        at = [now()]
        self.change("INSERT INTO graph_merges(a,b,same,created_at) VALUES('email:new@far.example','email:old@far.example',1,?)", AT)
        at.append(now())
        with self.store.connect() as db:
            forgotten_people.remember_private(db, {'gone@far.example'}, AT)
        at.append(now())
        self.assertNotIn(None, at)
        self.assertEqual(len(set(map(repr, at))), 3)

    def test_the_rules_have_one_mark_in_every_process(self):
        told = subprocess.run([sys.executable, '-c', 'from machine.shared_graph import messages; print(messages.RULES.hex(), messages.thread_mark("gm:t-1"))'],
                              capture_output=True, text=True, cwd=Path(messages.__file__).resolve().parents[2], check=True).stdout.split()
        self.assertEqual(told, [messages.RULES.hex(), str(messages.thread_mark('gm:t-1'))])


class Sealed(Messages):
    PROTECT = True


if __name__ == '__main__':
    unittest.main()
