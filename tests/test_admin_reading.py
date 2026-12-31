"""Admin's first reading on the owner's own plan (machine/app/admin_reading.py, machine/admin/pace.py): round after round, two calls side
by side, never past a limit, and truthful about how far it is. Made-up mail and a stand-in model; nothing leaves the test."""
import datetime as dt
import json
import re
import threading
import time
import unittest
from unittest import mock

from machine import hosted_load, timing
from machine.admin import pace, page, papers, sieve
from machine.app import admin_reading
from tests import test_admin

NOW = test_admin.NOW


class Reading(unittest.TestCase):
    small, model, mail, step, state, buys = (getattr(test_admin.Admin, k) for k in ('small', 'model', 'mail', 'step', 'state', 'buys'))

    def setUp(self):
        test_admin.Admin.setUp(self)
        self.fast = self.app.admin_fast = mock.Mock(return_value=True)
        self.app.stop = threading.Event()
        for name, value in (('now', lambda: NOW), ('BETWEEN', 0), ('WAIT', .2)):
            patch = mock.patch.object(admin_reading, name, value)
            patch.start()
            self.addCleanup(patch.stop)

    def orders(self, many, on='2026-06-10', first=5000):
        return [self.mail(f'Order {first + n}', f'Order {first + n} total €{n + 1}.00', {'role': 'order', 'supplier': 'Brightshop', 'order': str(first + n)}, on=on) for n in range(many)]

    def left(self):
        with self.store.connect() as db:
            return db.execute('SELECT count(*) FROM admin_queue WHERE done_at IS NULL').fetchone()[0]

    def test_one_step_reads_everything_two_calls_at_a_time(self):
        self.orders(30)
        at_once, most, lock, met = [0], [0], threading.Lock(), threading.Event()
        model = self.app.admin_model

        def slow(prompt):
            with lock:
                at_once[0] += 1
                most[0] = max(most[0], at_once[0])
                if at_once[0] == admin_reading.LANES:
                    met.set()
            met.wait(10)  # until they are there together, however busy the computer is
            with lock:
                at_once[0] -= 1
                return model(prompt)
        self.app.admin_model = slow
        self.assertTrue(self.step())
        self.assertEqual((self.left(), len(self.buys()), most[0]), (0, 30, admin_reading.LANES))
        read = [i for prompt in self.asked for i in prompt.split('<<<MAIL ')[1:]]
        self.assertEqual(len(read), 30)  # no mail in two calls
        self.assertEqual(self.ask_page()['reading'], None)

    def ask_page(self):
        with self.store.connect() as db:
            return page.shown(db, NOW)

    def test_the_last_two_months_are_read_before_older_mail_is_looked_at(self):
        old, new = self.orders(3, on='2025-11-02', first=7000), self.orders(3)
        order, model = [], self.app.admin_model

        def noted(prompt):
            with self.store.connect() as db:
                order.append(({int(x.split()[0]) for x in prompt.split('<<<MAIL ')[1:]}, papers.state(db, 'held')))
            return model(prompt)
        self.app.admin_model = noted
        with mock.patch.object(admin_reading, 'BATCH', 2):
            self.step()
        self.assertEqual(self.left(), 0)
        self.assertTrue(all(held == '' for ids, held in order if ids & set(new)))
        self.assertTrue(all(held == '1' for ids, held in order if ids & set(old)))

    def test_two_calls_never_pass_the_total_or_the_day(self):
        self.orders(40)

        def answer(prompt, usage=None, small=False):
            time.sleep(.02)
            if usage is not None:
                usage.append({'input': papers.tokens_of(prompt), 'output': papers.ANSWER // (5 if small else 1)})  # all that was kept free
            return (self.app.admin_small if small else self.app.admin_model)(prompt)
        self.app.admin_ask = answer
        for name, state in (('TOKENS_ALL', 'all'), ('PLAN_TOKENS_DAY', 'tokens')):
            with self.subTest(name), mock.patch.object(papers, name, 45_000):
                self.step()
                self.assertLessEqual(int(self.state(state).split()[1]), 45_000)
                self.assertGreater(int(self.state(state).split()[1]), 20_000)
                with self.store.connect() as db:
                    papers.state(db, 'all', '0 0'), papers.state(db, 'tokens', '')
                    db.execute("UPDATE admin_queue SET done_at=NULL WHERE sure>0")

    def test_the_plans_week_and_a_limit_hold_it_and_the_page_says_so(self):
        self.orders(3)
        self.app.config['model'] = 'x'
        usage = [{'provider': 'openai', 'windows': [{'label': 'Week', 'used': 76, 'reset': time.time() + 9000}]}]
        with mock.patch.object(pace, 'openclaw_model', lambda *_: 'openai/gpt-6-luna'), mock.patch.object(pace, 'background_model', lambda *_: None):
            self.app.model_usage = usage
            self.app.background_pause = lambda **_: {'window': 'week', 'until': None, 'limited': True}
            self.assertFalse(self.step())
            self.assertEqual((self.asked, self.questions), ([], []))
            self.assertTrue(self.ask_page()['reading']['waits'])
            self.app.background_pause = lambda **_: None
            self.assertTrue(self.app.admin_waits())
            usage[0]['windows'][0]['used'] = 75
            self.assertTrue(self.step())
            self.assertEqual(self.left(), 0)

    def included(self, used=1.0, cap=10.0):
        for of in (pace, admin_reading):
            patch = mock.patch.object(of, 'included', lambda _: True)
            patch.start()
            self.addCleanup(patch.stop)
        self.app.included_budget_seen = (0, {'used': used, 'cap': cap, 'drafts_used': 0.0, 'resets_at': time.time() + 9000, 'at': NOW})

    def test_included_ai_reads_on_one_call_at_a_time(self):
        self.included()
        del self.app.admin_fast
        self.assertEqual((self.app.admin_fast(), self.app.admin_lanes()), (True, 1))
        self.orders(30)
        at_once, most, model = [0], [0], self.app.admin_model

        def one(prompt):
            at_once[0] += 1
            most[0] = max(most[0], at_once[0])
            time.sleep(.02)
            at_once[0] -= 1
            return model(prompt)
        self.app.admin_model = one
        self.assertTrue(self.step())
        self.assertEqual((self.left(), most[0]), (0, 1))

    def test_past_half_of_included_ais_month_only_new_mail_is_read(self):
        self.included(used=5.1)
        self.orders(papers.MAILS * (papers.CALLS_DAY + 4))
        self.app.__dict__.pop('admin_waits', None)
        self.step()
        self.assertTrue(self.ask_page()['reading']['waits'])
        for _ in range(papers.CALLS_DAY + 3):
            self.step()
        self.assertEqual(len(self.asked), papers.CALLS_DAY, 'the newest first, as many calls as an ordinary day has')
        self.assertGreater(self.left(), 0)
        self.app.included_budget_seen[1]['used'] = 4.0
        self.step()
        self.assertEqual(self.left(), 0)

    def test_new_mail_is_read_once_the_total_is_used_up(self):
        for fast in (True, False):
            with self.subTest(fast=fast):
                self.fast.return_value = fast
                self.orders(3, first=6000 + 100 * fast)
                with self.store.connect() as db:
                    papers.state(db, 'all', f'700 {papers.TOKENS_ALL - 100}')
                self.step()
                self.assertIsNone(self.ask_page()['reading'])
                with mock.patch.object(test_admin.app_admin, 'now', lambda: '2026-06-21T09:00:00+00:00'):
                    new = self.orders(2, on='2026-06-21', first=8000 + 100 * fast)
                    for _ in range(3):
                        self.step()
                self.assertTrue({r['number'] for r in self.buys()} >= {str(8000 + 100 * fast), str(8001 + 100 * fast)}, new)

    def test_when_it_begins(self):
        hosted = {'manage_url': 'https://x.example'}
        with self.store.connect() as db:
            papers.ensure(db)
            self.assertEqual(pace.begins(db, {}, NOW, True), NOW, 'at home: at once')
            papers.forget(db, 'begins')
            at = pace.begins(db, hosted, NOW, True)
            self.assertTrue(NOW <= at <= papers.later(NOW, hosted_load.SPREAD_HOURS))
            self.assertEqual(pace.begins(db, hosted, papers.later(NOW, 1), True), at, 'the same moment each time')
            papers.forget(db, 'begins')
            self.assertEqual(pace.begins(db, hosted, NOW, False), papers.later(NOW, pace.LOOK_HOURS), 'a new Machine waits for its first look')
            later = papers.later(NOW, 2)
            self.assertEqual(pace.begins(db, hosted, later, True), later, 'and begins right after it')
            papers.state(db, 'top', '1')
            self.assertIsNone(pace.begins(db, hosted, NOW, False))
            papers.forget(db, 'top')
            papers.forget(db, 'begins')
        self.assertEqual([hosted_load.night(c, at) for c, at in ((hosted, '2026-01-10T00:45:00+00:00'), (hosted, '2026-01-10T02:31:00+00:00'), (hosted, '2026-06-10T00:45:00+00:00'), ({}, '2026-01-10T00:45:00+00:00'))], [True, False, True, False])
        self.app.first_look_over = lambda db: False
        self.orders(1)
        self.app.config['manage_url'] = hosted['manage_url']
        self.assertFalse(self.step())
        self.assertEqual(self.asked, [])
        with self.store.connect() as db:
            self.assertEqual([page.reading(db, NOW, mail) for mail in (True, False)], [{'starts': True}, None])
        self.assertTrue(self.app.admin_shows())
        self.app.config['accounts'] = []
        self.assertFalse(self.app.admin_shows(), 'no mailbox and nothing found: not in the menu')

    def test_whose_plan_it_is(self):
        windows = [{'provider': 'openai', 'windows': [{'label': '5h', 'used': 3}]}]
        for model, usage, signed_in, want in (('openai/gpt-6-luna', windows, False, True), ('openai/gpt-6-luna', [], True, True), ('openai/gpt-6-luna', [], False, False),
                                              ('included/gpt-6-luna', windows, False, False), ('anthropic/claude', windows, False, False), (None, windows, False, False)):
            with mock.patch.object(pace, 'openclaw_model', lambda *_, m=model: m), mock.patch.object(pace, 'background_model', lambda *_: None), \
                    mock.patch.object(pace.chatgpt_plan, 'takes', lambda *_, s=signed_in: s):
                self.assertEqual(pace.own_plan({}, usage), want, (model, usage, signed_in))

    def test_it_gives_way_for_a_while_only(self):
        self.orders(1)
        busy = [True]
        self.app.admin_gives_way = lambda since: (since or time.monotonic()) if busy[0] else None
        with mock.patch.object(admin_reading, 'GIVE_WAY', 1):
            start = time.monotonic()
            self.step()
        self.assertGreater(time.monotonic() - start, 1)
        self.assertEqual(self.left(), 0)

    def test_what_runs_now_is_seen(self):
        self.assertIsNone(type(self.app).admin_gives_way(self.app, 5))
        with mock.patch.object(admin_reading, 'BUSY', 'SELECT 1'):
            self.assertEqual(type(self.app).admin_gives_way(self.app, 5), 5)

    def test_a_restart_goes_on_from_the_queue(self):
        self.orders(20)
        model, n = self.app.admin_model, []

        def once(prompt):
            n.append(1)
            if len(n) == 2:
                self.app.stop.set()
            return model(prompt)
        self.app.admin_model = once
        self.step()
        self.assertGreater(self.left(), 0)
        self.app.stop = threading.Event()
        self.app.__dict__.pop('_admin_thread')
        self.app.__dict__.pop('admin_at')
        self.assertTrue(self.app.admin_step())  # at once
        self.app._admin_thread.join()
        self.assertEqual((self.left(), len(self.buys())), (0, 20))

    def test_no_answer_rests_ten_minutes(self):
        from machine.help import chat as help_chat
        self.orders(20)
        self.app.admin_model = lambda prompt: self.asked.append(prompt) or (_ for _ in ()).throw(help_chat.Unavailable('no'))
        self.step()
        self.step()
        self.assertLessEqual(len(self.asked), admin_reading.LANES)
        self.assertEqual(self.state('rest'), papers.later(NOW, papers.PLAN_REST_HOURS))

    def test_when_the_rest_is_there_follows_the_pace(self):
        self.orders(12, on='2026-03-02')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            sieve.collect(db, sieve.look(db, '2025-05-16'), NOW)
            sieve.collect(db, sieve.look(db, '2025-05-16'), NOW)
            db.execute('UPDATE admin_queue SET sure=2')
            said = lambda **more: pace.note(db, NOW, pace.look(db, '2025-05-16'), **more) or json.loads(papers.state(db, 'reading'))  # noqa: E731
            at = lambda x: dt.datetime.fromisoformat(x['by'])  # noqa: E731
            now = dt.datetime.fromisoformat(NOW)
            self.assertEqual(at(said(fast=True, rate=4)) - now, dt.timedelta(minutes=30))  # two calls
            self.assertEqual(said(fast=True)['to'], '2026-03-02')
            papers.state(db, 'tokens', f'{NOW[:10]} {papers.PLAN_TOKENS_DAY}')  # nothing left today
            self.assertEqual(at(said(fast=True, rate=4)).date(), now.date() + dt.timedelta(days=1))
            db.execute('UPDATE admin_queue SET done_at=?', (NOW,))
            papers.state(db, 'bottom', '1')
            self.assertIsNone(pace.note(db, NOW, pace.look(db, '2025-05-16'), True))
            self.assertEqual(papers.state(db, 'reading'), '')

    def test_no_round_reads_the_mailbox_while_it_holds_the_database(self):
        """A count over all messages took 41 seconds inside a write on a large Machine, and everything else that writes waited."""
        self.orders(12, on='2026-03-02')
        plans, plain_execute = set(), timing.StoreConnection.execute

        def execute(db, sql, parameters=()):
            if db.in_transaction and ' events' in sql and sql.lstrip()[:6].upper() in ('SELECT', 'WITH R', 'INSERT', 'UPDATE', 'DELETE'):
                for row in plain_execute(db, 'EXPLAIN QUERY PLAN ' + sql, parameters).fetchall():
                    plans.add((row[3], ' '.join(sql.split())))
            return plain_execute(db, sql, parameters)

        with mock.patch.object(timing.StoreConnection, 'execute', execute):
            for _ in range(3):
                self.step()
        wide = [p for p in plans if re.search(r'(SCAN|SEARCH) (events|e)\b', p[0]) and not re.search(r'\((rowid|id|INTEGER PRIMARY KEY)=\?\)|rowid=\?', p[0])]
        self.assertEqual(wide, [])

    def test_the_mail_still_to_look_at_is_counted_once_and_from_an_index(self):
        self.orders(40, on='2026-03-02')
        with self.store.connect() as db:
            papers.state(db, 'bottom', '41')
            self.assertEqual(pace._unlooked(db, '2025-05-16', 41), '41 40')
            papers.state(db, 'unlooked', '41 40')
            self.assertEqual(pace._unlooked(db, '2025-05-16', 30), '41 40')  # its share is near enough
            self.assertEqual(pace.look(db, '2025-05-16')['left'], 40)
            papers.state(db, 'bottom', '30')
            self.assertAlmostEqual(pace.look(db, '2025-05-16')['left'], 40 * 30 / 41)
            self.assertEqual(pace._unlooked(db, '2025-05-16', 11), '11 10')  # half way: counted again
            plan = ' '.join(r[3] for r in db.execute('EXPLAIN QUERY PLAN SELECT count(*) FROM events INDEXED BY events_account_time WHERE account_id=? AND occurred_at>=? AND id<?', ('a', 'b', 1)))
            self.assertIn('COVERING INDEX events_account_time', plan)


if __name__ == '__main__':
    unittest.main()
