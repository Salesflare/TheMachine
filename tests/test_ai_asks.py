"""Ask links (machine/store/ai_asks.py, machine/app/ai_asks.py, docs/ai-connections.md "Ask links"): what a connected AI asks its owner for, behind
a link that changes nothing until the owner's one press on the dashboard. Fake data only."""
import datetime as dt
import http.client
import json
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent.parent))
from machine import ai_access
from machine.owner_error import OwnerError
from machine.store import ai_asks
import served  # noqa: E402
import timeutil
from test_ai_access import HOST, ISSUER, OWNER, TOKEN, Base, a

WHATSAPP = {'source': 'whatsapp'}


class Change:
    """A kind that changes something, as a later one will: what it does is kept in the database."""
    fails = False

    @staticmethod
    def check(app, connection, what):
        if connection['area'] != 'both':
            raise ValueError('Only a connection that sees both')

    @staticmethod
    def view(app, connection, what):
        return {'title': 'Change it?', 'lines': [what['to']]}

    @staticmethod
    def apply(app, db, connection, what):
        db.execute("INSERT INTO milestones(name,at,detail) VALUES('ask-test',?,?)", (a.now(), what['to']))
        if Change.fails:
            raise ValueError('Could not')
        return {'to': what['to']}


class AskBase(Base):
    def setUp(self):
        super().setUp()
        self.app.config.pop('ai_setup')
        kinds = patch.dict(ai_asks.KINDS, {'change': Change})
        kinds.start()
        self.addCleanup(kinds.stop)
        self.addCleanup(setattr, Change, 'fails', False)
        self.signed_in('read')
        self.at = timeutil.clock()

    def connection(self):
        with self.db() as db:
            return dict(db.execute('SELECT * FROM ai_connections ORDER BY created_at DESC,rowid DESC LIMIT 1').fetchone())

    def ask(self, kind='connect', what=None, connection=None, current=None):
        with self.db() as db:
            return ai_asks.make(self.app, db, connection or self.connection(), kind, what or (WHATSAPP if kind == 'connect' else {'to': 'seven'}), current or self.at)

    def act(self, name, ident, owner=True):
        return self.app.action(name, {'id': ident}, owner_dashboard=owner)

    def kept(self):
        with self.db() as db:
            return [dict(r) for r in db.execute('SELECT * FROM ai_asks ORDER BY rowid')]

    def done(self):
        with self.db() as db:
            return [r[0] for r in db.execute("SELECT detail FROM milestones WHERE name='ask-test'")]

    def later(self, **delta):
        clock = patch.object(timeutil, 'clock', return_value=self.at + dt.timedelta(**delta))
        clock.start()
        self.addCleanup(clock.stop)


class Asks(AskBase):
    def test_opening_it_says_who_asked_for_what_and_changes_nothing(self):
        ident = self.ask()
        before = self.kept()
        for _ in range(2):
            out = self.act('ai_ask', ident)
            self.assertEqual({k: out[k] for k in ('kind', 'by', 'source', 'messages')},
                             {'kind': 'connect', 'by': self.connection()['name'], 'source': 'whatsapp', 'messages': False})
        self.assertEqual(self.kept(), before)

    def test_only_a_hash_of_the_id_is_kept(self):
        ident = self.ask()
        self.assertRegex(ident, '^' + ai_asks.ID.pattern + '$')
        self.assertNotIn(ident, json.dumps(self.kept()))
        self.assertEqual(self.kept()[0]['hash'], ai_access.digest(ident))

    def test_it_says_when_that_ai_also_reads_messages(self):
        ident = self.ask()
        with self.db() as db:
            db.execute('UPDATE ai_connections SET messages=1')
        self.assertTrue(self.act('ai_ask', ident)['messages'])

    def test_one_press_does_what_was_kept_once(self):
        ident = self.ask('change')
        self.assertEqual(self.act('ai_ask', ident)['lines'], ['seven'])
        self.assertEqual(self.done(), [])
        self.assertEqual(self.app.action('ai_ask_press', {'id': ident, 'to': 'eight', 'what': {'to': 'nine'}}, owner_dashboard=True), {'done': True, 'to': 'seven'})
        self.assertEqual(self.done(), ['seven'])
        self.assertEqual(self.act('ai_ask_press', ident), {'gone': True})
        self.assertEqual(self.act('ai_ask', ident), {'gone': True})
        self.assertEqual(self.done(), ['seven'])

    def test_two_presses_at_once_do_it_once(self):
        ident = self.ask('change')
        with self.db() as db:
            ask = ai_asks.find(self.app, db, ident, self.at)
            ai_asks.take(self.app, db, ask, self.at)
            with self.assertRaises(OwnerError):
                ai_asks.take(self.app, db, ask, self.at)
        self.assertEqual(self.done(), ['seven'])

    def test_one_that_could_not_be_done_stays_open(self):
        ident = self.ask('change')
        Change.fails = True
        with self.assertRaises(ValueError):
            self.act('ai_ask_press', ident)
        self.assertEqual((self.done(), self.kept()[0]['state']), ([], 'open'))
        Change.fails = False
        self.assertTrue(self.act('ai_ask_press', ident)['done'])

    def test_not_now_ends_the_link_and_does_nothing(self):
        ident = self.ask('change')
        self.assertEqual(self.act('ai_ask_dismiss', ident), {'dismissed': True})
        self.assertEqual((self.act('ai_ask_press', ident), self.done()), ({'gone': True}, []))

    def test_expired_unknown_and_malformed_links_say_the_same(self):
        ident = self.ask('change')
        for odd in ('x' * 32, ident[:-1], ident + 'a', '', None, 7, {'a': 1}, "' OR 1=1 --"):
            self.assertEqual(self.act('ai_ask', odd), {'gone': True})
            self.assertEqual(self.act('ai_ask_press', odd), {'gone': True})
        self.later(minutes=ai_asks.MINUTES, seconds=1)
        self.assertEqual((self.act('ai_ask', ident), self.act('ai_ask_press', ident), self.done()), ({'gone': True}, {'gone': True}, []))

    def test_gone_with_its_ai_or_what_it_may_ask(self):
        cases = {'off': "UPDATE ai_connections SET level='off',off_at='2026-01-01'", 'expired': "UPDATE ai_connections SET expires_at='2026-01-01'",
                 'area': "UPDATE ai_connections SET area='work'", 'removed': 'DELETE FROM ai_connections'}
        for name, change in cases.items():
            with self.subTest(name):
                self.signed_in('read')
                ident = self.ask('change')
                self.assertEqual(self.act('ai_ask', ident)['kind'], 'change')
                with self.db() as db:
                    db.execute(change)
                self.assertEqual((self.act('ai_ask', ident), self.act('ai_ask_press', ident), self.done()), ({'gone': True}, {'gone': True}, []))

    def test_the_owners_dashboard_only_and_only_with_the_flag(self):
        ident = self.ask('change')
        for name in ('ai_ask', 'ai_ask_press', 'ai_ask_dismiss'):
            with self.assertRaises(OwnerError):
                self.act(name, ident, owner=False)
        self.app.config['ai_setup'] = False
        self.assertEqual((self.act('ai_ask', ident), self.act('ai_ask_press', ident), self.done()), ({'gone': True}, {'gone': True}, []))

    def test_the_same_thing_asked_twice_is_done_once(self):
        for press, done in (('ai_ask_press', ['one']), ('ai_ask_dismiss', ['one'])):
            first, again, other = self.ask('change', {'to': 'one'}), self.ask('change', {'to': 'one'}), self.ask('change', {'to': 'two'})
            self.assertEqual([self.act('ai_ask', i)['lines'] for i in (first, again)], [['one'], ['one']])  # either link works
            self.act(press, first)
            self.assertEqual((self.act('ai_ask_press', again), self.done()), ({'gone': True}, done))
            self.assertEqual(self.act('ai_ask', other)['lines'], ['two'])

    def test_a_few_open_at_once(self):
        again = self.ask('change', {'to': 'one'})
        rest = [self.ask('change', {'to': str(n)}, current=self.at + dt.timedelta(seconds=n)) for n in range(1, ai_asks.OPEN + 1)]
        self.assertEqual(self.act('ai_ask', again), {'gone': True})
        self.assertEqual([self.act('ai_ask', i).get('kind') for i in rest], ['change'] * ai_asks.OPEN)
        for n in range(ai_asks.DAY - len(self.kept())):
            self.ask('change', {'to': f'more {n}'})
        with self.assertRaisesRegex(ValueError, 'a day'):
            self.ask('change', {'to': 'too many'})
        self.signed_in('read')
        self.ask('change', {'to': 'another AI'})  # each connection its own count

    def test_old_ones_are_dropped(self):
        self.ask()
        self.ask('change', current=self.at + dt.timedelta(days=ai_asks.KEPT_DAYS, seconds=1))
        self.assertEqual([r['kind'] for r in self.kept()], ['change'])

    def test_a_source_is_a_name_in_add_and_nothing_else(self):
        for what in ({'source': 'https://evil.example'}, {'source': 'imap/c_0123456789abcdef'}, {'source': ''}, {}, {**WHATSAPP, 'secret': 'x'}):
            with self.assertRaises(ValueError):
                self.ask(what=what or {'x': 1})
        self.assertEqual(self.kept(), [])

    def test_any_connected_ai_may_ask_for_any_source_and_only_its_one_area_is_picked(self):
        for area, picked in (('both', None), ('work', 'work'), ('personal', 'personal')):
            with self.subTest(area):
                self.signed_in('read')
                ident = self.ask()
                with self.db() as db:
                    db.execute('UPDATE ai_connections SET area=?', (area,))
                out = self.act('ai_ask', ident)
                self.assertEqual((out['source'], out.get('area')), ('whatsapp', picked))

    def test_opening_it_waits_for_no_write(self):
        ident = self.ask()
        with self.db() as db:
            db.execute('BEGIN IMMEDIATE')
            self.assertEqual(self.act('ai_ask', ident)['source'], 'whatsapp')

    def test_the_first_one_is_sealed_on_a_sealed_machine(self):
        with tempfile.TemporaryDirectory() as temp:
            store = a.Store(Path(temp) / 'events.sqlite', protect=True)
            with store.connect() as db:
                ai_asks.make(self.app, db, self.connection(), 'connect', WHATSAPP, self.at)
                self.assertEqual(json.loads(db.execute('SELECT asked_for FROM ai_asks').fetchone()[0]), WHATSAPP)
            raw = sqlite3.connect(Path(temp) / 'events.sqlite')
            self.addCleanup(raw.close)
            self.assertEqual(raw.execute('SELECT typeof(asked_for),instr(asked_for,?) FROM ai_asks', (b'whatsapp',)).fetchall(), [('blob', 0)])

    def test_only_these_tools_make_an_ask_and_only_with_the_flag(self):
        self.assertEqual(ai_access.ASKS, ('connect_source', 'decline_suggestion'))
        flagged = (*ai_access.ASKS, 'propose_routine', 'propose_setting')
        self.assertEqual({ai_access.FLAGGED[t] for t in flagged}, {'ai_setup'})
        named = [t for t in ai_access.TOOLS if 'ask' in t or t.startswith(('connect', 'propose'))]
        self.assertCountEqual(named, ['ask', 'ask_for_changes', 'connect_source', 'propose_routine', 'propose_setting'])  # ask answers a question, it makes none

    def test_a_hosted_press_is_noted_and_the_link_still_works(self):
        ident = self.ask()
        with self.db() as db:
            self.assertEqual(ai_asks.went_on(db, self.connection()['id'], 'connect', self.at - dt.timedelta(minutes=1)), [])
        self.assertEqual(self.act('ai_ask_press', ident), {'done': True})
        self.assertEqual((self.act('ai_ask', ident)['source'], self.kept()[0]['state']), ('whatsapp', 'open'))
        with self.db() as db:
            self.assertEqual(ai_asks.went_on(db, self.connection()['id'], 'connect', self.at - dt.timedelta(minutes=1)), [WHATSAPP])


class Starts(AskBase):
    """A source's own form or sign-in, pressed under an ask link: the Machine checks the ask where the source starts."""

    def setUp(self):
        super().setUp()
        self.started, self.out = [], {'state': 'running', 'session': 's1'}

        def connect_action(app, name, args):
            self.started.append((name, args))
            if isinstance(self.out, Exception):
                raise self.out
            return self.out
        stub = patch.object(a.App, 'connect_action', connect_action)
        stub.start()
        self.addCleanup(stub.stop)

    def start(self, ident, name='connect_start', owner=True, **args):
        return self.app.action(name, {'name': 'telegram', 'ask': ident, **args}, owner_dashboard=owner)

    def test_it_starts_the_kept_source_once(self):
        for name in ('connect_start', 'connect_signin'):
            with self.subTest(name):
                self.started.clear()
                ident = self.ask()
                self.assertEqual(self.start(ident, name, form=True, scope='work', account='someone'), self.out)
                (did, args), = self.started
                self.assertEqual((did, args['name'], args['form'], args['scope']), (name, 'whatsapp', True, 'work'))
                self.assertFalse({'ask', 'account'} & set(args))
                self.assertEqual(self.start(ident, name), {'gone': True})
                self.assertEqual((len(self.started), self.kept()[-1]['state']), (1, 'pressed'))

    def test_a_link_that_no_longer_works_starts_nothing(self):
        changes = {'off': "UPDATE ai_connections SET level='off',off_at='2026-01-01'", 'dismissed': "UPDATE ai_asks SET state='dismissed'",
                   'expired': "UPDATE ai_asks SET expires_at='2026-01-01'"}
        for name, change in changes.items():
            with self.subTest(name):
                self.signed_in('read')
                ident = self.ask()
                with self.db() as db:
                    db.execute(change)
                self.assertEqual(self.start(ident), {'gone': True})
        for odd in ('x' * 32, '', 7, {'a': 1}, self.ask('change')):  # nor one that is for something else
            self.assertEqual(self.start(odd), {'gone': True})
        ident = self.ask()
        self.app.config['ai_setup'] = False
        self.assertEqual((self.start(ident), self.started), ({'gone': True}, []))

    def test_one_that_could_not_start_stays_open_with_its_twin(self):
        first, twin = self.ask(), self.ask()
        self.out = OwnerError('Another source is being added; finish or stop that one first')
        with self.assertRaises(OwnerError):
            self.start(first)
        self.out = {'state': 'unavailable'}  # no sign-in to go to
        self.assertEqual(self.start(first, 'connect_signin'), self.out)
        self.assertEqual([(r['state'], r['decided_at']) for r in self.kept()], [('open', None)] * 2)
        self.out = {'state': 'started', 'url': 'https://signin.example/'}
        self.assertEqual(self.start(twin, 'connect_signin'), self.out)
        self.assertEqual([r['state'] for r in self.kept()], ['pressed'] * 2)

    def test_only_the_owner_and_without_an_ask_nothing_changes(self):
        ident = self.ask()
        with self.assertRaises(OwnerError):
            self.start(ident, owner=False)
        self.assertEqual((self.started, self.kept()[0]['state']), ([], 'open'))
        self.app.action('connect_start', {'name': 'telegram'}, owner_dashboard=True)
        self.assertEqual(self.started[0][1]['name'], 'telegram')


class Http(AskBase):
    """Over the real handler: the press is the owner's, from this Machine's own page, with its CSRF token."""

    def test_the_press_needs_the_owner_the_origin_and_the_csrf_token(self):
        ident = self.ask('change')
        port = served.serve(self, a)
        csrf = a.dashboard_csrf(TOKEN, 'owner@example.com')

        def post(headers, action='ai_ask_press'):
            conn = http.client.HTTPConnection('127.0.0.1', port, timeout=10)
            conn.request('POST', '/api/action', json.dumps({'action': action, 'args': {'id': ident}}), {'Content-Type': 'application/json', **headers})
            response = conn.getresponse()
            data = json.loads(response.read())
            conn.close()
            return response.status, data
        good = {**OWNER, 'Origin': ISSUER, 'X-CSRF-Token': csrf}
        someone = {**good, 'Tailscale-User-Login': 'someone@example.com'}
        for headers in ({'Host': HOST, 'Origin': ISSUER, 'X-CSRF-Token': csrf}, someone, {**good, 'Origin': 'https://evil.example'},
                        {**good, 'Origin': 'null'}, {k: v for k, v in good.items() if k != 'Origin'}, {k: v for k, v in good.items() if k != 'X-CSRF-Token'},
                        {**good, 'X-CSRF-Token': 'wrong'}, {'Host': HOST, 'Authorization': 'Bearer ' + TOKEN}):
            for action in ('ai_ask', 'ai_ask_press', 'ai_ask_dismiss'):
                status, out = post(headers, action)
                self.assertNotEqual(status, 200, headers)
                self.assertNotIn('seven', json.dumps(out))
        self.assertEqual((self.done(), self.kept()[0]['state']), ([], 'open'))
        self.assertEqual(post(good, 'ai_ask')[0], 200)
        self.assertEqual(self.done(), [])
        self.assertEqual(post(good), (200, {'done': True, 'to': 'seven'}))
        self.assertEqual(self.done(), ['seven'])


if __name__ == '__main__':
    unittest.main()
