"""Accounts changed in config.json while the app runs are taken without a restart (WorkersApp.follow_config,
live_changes, swap_accounts): connecting a task app restarted the service, and the owner's dashboard said Offline for
about 15 s. A sign-in again, a Disconnect, Work or Personal and the two abilities now stop the old collector and start
the new one in the running app; a read under way finishes first, and there are never two collectors reading one account.
Sources a start sets up (a bridge of their own) still restart."""
import json
import os
from pathlib import Path
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

import assistant
import machine.app.sync as machine_app_sync
import machine.app.workers as machine_app_workers
import machine.main as machine_main
import onboarding
from seams import patch_everywhere
from test_connector_docs import ACCOUNT as DOCS

TASKS = {'id': 'home-tasks', 'service': 'google_tasks', 'transport': 'broker', 'email': 'owner@example.com', 'boundary': 'personal:me'}
MAIL = {'id': 'work', 'service': 'gmail', 'boundary': 'work:Acme'}


class LiveAccounts(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'config.json'
        self.path.write_text(json.dumps({'accounts': [MAIL, TASKS], 'database': str(Path(temp.name) / 'events.sqlite')}))
        self.app = app = object.__new__(assistant.App)
        app.config, app.config_path = json.loads(self.path.read_text()), self.path
        app.config_stamp = self.path.stat().st_mtime_ns
        app.store = machine_main.Store(Path(temp.name) / 'events.sqlite3', protect=True)
        app.store.accounts, app.store.exclusions, app.store.owner_user_ids = app.config['accounts'], {}, set()
        app.stop, before = threading.Event(), set(threading.enumerate())

        def stopped():  # the collectors are done with the database before its folder goes
            app.stop.set()
            for wake in list(app.collector_wakes.values()):
                wake.set()
            for thread in set(threading.enumerate()) - before:
                thread.join(10)
        self.addCleanup(stopped)
        app.collector_wakes, app.collector_reads, app.collector_resting = {}, {}, set()
        self.restarts = []
        restart = patch_everywhere(assistant, 'restart_self', side_effect=lambda delay=5: self.restarts.append(delay) or True)
        restart.start()
        self.addCleanup(restart.stop)
        self.reads = []
        self.app.store.checkpoint = lambda account_id: {'mode': 'incremental'}
        patched = patch.object(machine_app_sync, 'sync_source', lambda store, config, account: self.read(account))
        patched.start()
        self.addCleanup(patched.stop)

    def read(self, account):
        self.reads.append(dict(account))
        return {'mode': 'incremental', 'events': 0}

    def write(self, accounts):
        saved = json.loads(self.path.read_text())
        self.path.write_text(json.dumps({**saved, 'accounts': accounts}))
        # a stamp of its own, in the past: never one the app saw, and never one a real save right after gets (a 1 ms
        # clock tick could give that save this very stamp, and the change would look already seen)
        self.writes = getattr(self, 'writes', 0) + 1
        stamp = self.path.stat().st_mtime_ns - 1_000_000_000 - self.writes * 1_001
        os.utime(self.path, ns=(stamp, stamp))

    def start(self, account_id):
        """The running app's collector for this account, resting after its first read."""
        account = next(a for a in self.app.config['accounts'] if a['id'] == account_id)
        collector = threading.Thread(target=self.app.collector, args=(account,), daemon=True)
        collector.start()
        self.wait(lambda: account_id in self.app.collector_resting)
        return collector

    def wait(self, done, seconds=5):
        until = time.monotonic() + seconds
        while not done() and time.monotonic() < until:
            time.sleep(0.01)
        self.assertTrue(done())

    def test_signed_in_again_it_reads_now_with_one_collector_and_no_restart(self):
        old = self.start('home-tasks')
        self.assertEqual(len(self.reads), 1)
        again = {**TASKS, 'connected_at': '2026-12-05T06:29:30+00:00'}
        self.write([MAIL, again])
        self.assertEqual(self.app.action('accounts_follow', {}), {'accounts': ['work', 'home-tasks'], 'taken': True})
        old.join(5)
        self.assertFalse(old.is_alive())  # the old one ended before reading again
        self.wait(lambda: len(self.reads) == 2)  # the new one read at once, not after its 10 minutes
        self.assertEqual(self.reads[1], again)
        time.sleep(0.2)
        self.assertEqual(len(self.reads), 2)  # one collector: no second read
        self.assertEqual(self.restarts, [])
        self.assertEqual([a['id'] for a in self.app.config['accounts']], ['work', 'home-tasks'])  # in the file's order
        self.assertIs(self.app.store.accounts, self.app.config['accounts'])

    def backoff(self, account_id):
        """An error it waits out for an hour (outage_backoff): its checkpoint's retry_at."""
        with self.app.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO checkpoints(account_id,state,error,error_at,failures,retry_at) VALUES(?,'{}',?,?,3,?)",
                       (account_id, 'HTTP 503', '2026-12-05T06:00:00+00:00', '2999-01-01T00:00:00+00:00'))

    def test_a_sign_in_again_that_leaves_the_file_as_it_was_still_reads_now(self):
        # only its grant changed: config.json is the same, so nothing looks new, but it must not wait out its error
        self.backoff('home-tasks')
        old = threading.Thread(target=self.app.collector, args=(self.app.config['accounts'][1],), daemon=True)
        old.start()  # waiting out the error
        time.sleep(0.3)
        self.assertEqual(self.reads, [])
        self.assertEqual(self.app.take_accounts(account_ids=['home-tasks']), (True, False))
        self.wait(lambda: len(self.reads) >= 2)
        with self.app.store.connect() as db:
            self.assertIsNone(db.execute("SELECT retry_at FROM checkpoints WHERE account_id='home-tasks'").fetchone()['retry_at'])
        self.assertTrue(old.is_alive())  # the same collector: none started beside it
        self.assertEqual(self.restarts, [])

    def test_a_changed_account_reads_at_once_whatever_error_it_was_waiting_out(self):
        self.backoff('home-tasks')
        self.write([MAIL, {**TASKS, 'connected_at': '2026-12-05T06:29:30+00:00'}])
        self.assertEqual(self.app.action('accounts_follow', {}), {'accounts': ['work', 'home-tasks'], 'taken': True})
        self.wait(lambda: len(self.reads) >= 1)
        time.sleep(0.3)
        self.assertEqual(len(self.reads), 1)  # its old collector's wake is this read, not a second one

    def test_several_changed_wait_for_their_reads_then_swap_together_never_missing_or_noted_as_removed(self):
        inside, release = threading.Event(), threading.Event()

        def slow(account):
            if account['id'] == 'work' and not inside.is_set():
                inside.set()
                release.wait(10)
            return {'mode': 'incremental', 'events': 0}
        self.read = slow
        reader = threading.Thread(target=self.app.collector, args=(self.app.config['accounts'][0],), daemon=True)
        reader.start()
        self.assertTrue(inside.wait(5))
        noted, seen, watching = [], [], threading.Event()
        self.app.note_connections = lambda: noted.append([(a['id'], a.get('boundary')) for a in self.app.config['accounts']])

        def watch():
            while not watching.is_set():
                seen.append(tuple(a['id'] for a in self.app.config['accounts']))
                time.sleep(0.001)
        watcher = threading.Thread(target=watch, daemon=True)
        watcher.start()
        self.app.collector = lambda account, at_once=False: None
        self.write([{**MAIL, 'boundary': 'work:Beta'}, {**TASKS, 'boundary': 'work:Acme'}])
        taker = threading.Thread(target=lambda: self.app.action('accounts_follow', {}), daemon=True)
        taker.start()
        time.sleep(0.2)
        self.assertEqual([a['boundary'] for a in self.app.config['accounts']], ['work:Acme', 'personal:me'])  # neither swapped yet
        release.set()
        taker.join(5)
        watching.set()
        watcher.join(5)
        self.assertEqual([a['boundary'] for a in self.app.config['accounts']], ['work:Beta', 'work:Acme'])
        self.assertEqual(set(seen), {('work', 'home-tasks')})  # never one missing
        self.assertEqual(noted, [[('work', 'work:Beta'), ('home-tasks', 'work:Acme')]])  # noted once, with both
        self.assertEqual(self.restarts, [])

    def test_a_replacement_has_its_exclusion_rules_before_any_read_can_see_it(self):
        rules = [{'field': 'title', 'contains': 'Private'}]
        self.app.store.exclusions['home-tasks'] = list(rules)
        seen, adopt = [], self.app.adopt_accounts

        def adopting(*args, **kwargs):  # the moment the old code installed them: after the lock was free again
            seen.append(self.app.store.exclusions.get('home-tasks'))
            return adopt(*args, **kwargs)
        self.app.adopt_accounts = adopting
        self.app.collector = lambda account, at_once=False: None
        self.write([MAIL, {**TASKS, 'boundary': 'work:Acme', 'exclude': rules}])
        self.assertEqual(self.app.take_accounts(), (True, False))
        self.assertEqual(len(seen), 1)
        self.assertIn(rules[0], seen[0] or [])  # already in when the lock was let go
        self.assertIn(rules[0], self.app.store.exclusions['home-tasks'])

    def test_one_deadline_for_the_whole_change(self):
        for account_id in ('work', 'home-tasks'):
            self.app.sync_lock(account_id).acquire()
            self.addCleanup(self.app.sync_lock(account_id).release)
        self.write([{**MAIL, 'boundary': 'work:Beta'}, {**TASKS, 'boundary': 'work:Acme'}])
        with patch.object(machine_app_workers, 'RETIRE_WAIT', 0.3):
            began = time.monotonic()
            self.assertEqual(self.app.take_accounts(), (False, True))
            self.assertLess(time.monotonic() - began, 0.55)  # not 0.3 for each
        self.assertLess(machine_app_workers.RETIRE_WAIT, 10)  # under service.took_accounts' 10 s
        self.assertEqual([a['boundary'] for a in self.app.config['accounts']], ['work:Acme', 'personal:me'])  # nothing half done

    def test_a_read_under_way_finishes_before_the_change_is_taken(self):
        inside, release, seen = threading.Event(), threading.Event(), []

        def slow(account):
            if not inside.is_set():
                inside.set()
                release.wait(10)
            seen.append((account['boundary'], [a['id'] for a in self.app.config['accounts']]))
            return {'mode': 'incremental', 'events': 1}
        self.read = slow
        account = self.app.config['accounts'][1]
        collector = threading.Thread(target=self.app.collector, args=(account,), daemon=True)
        collector.start()
        self.assertTrue(inside.wait(5))
        self.write([MAIL, {**TASKS, 'boundary': 'work:Acme', 'boundary_by': 'owner'}])
        answers = []
        taker = threading.Thread(target=lambda: answers.append(self.app.action('accounts_follow', {})), daemon=True)
        taker.start()
        time.sleep(0.3)
        self.assertEqual(answers, [])  # waits for the read
        release.set()
        taker.join(5)
        collector.join(5)
        self.assertEqual(answers, [{'accounts': ['work', 'home-tasks'], 'taken': True}])
        self.assertFalse(collector.is_alive())
        self.wait(lambda: len(seen) == 2)
        self.assertEqual(seen, [('personal:me', ['work', 'home-tasks']), ('work:Acme', ['work', 'home-tasks'])])  # nothing lost
        self.assertEqual(self.restarts, [])

    def test_a_disconnect_saved_elsewhere_stops_it_without_a_restart(self):
        # the account page's Disconnect on a hosted Machine (the hosting agent's remove_account, onboarding.restart_and_sync)
        old = self.start('home-tasks')
        self.write([MAIL])
        self.assertEqual(self.app.action('accounts_follow', {}), {'accounts': ['work'], 'taken': True})
        old.join(5)
        self.assertFalse(old.is_alive())
        self.assertEqual(len(self.reads), 1)
        self.assertEqual(self.restarts, [])

    def test_work_or_personal_and_the_abilities_need_no_restart(self):
        begun = []
        self.app.collector = lambda account, at_once=False: begun.append(('read', account['id'], account.get('boundary')))
        self.app.ability_checker = lambda account: begun.append(('check', account['id']))
        dashboard = lambda name, args: self.app.action(name, args, owner_dashboard=True)
        self.assertEqual(dashboard('connect_scope', {'account': 'home-tasks', 'boundary': 'work:Acme'}),
                         {'changed': ['home-tasks'], 'live': True, 'restarting': False})
        self.wait(lambda: begun == [('read', 'home-tasks', 'work:Acme')])
        self.app.config['accounts'].append(dict(DOCS))
        self.write([*json.loads(self.path.read_text())['accounts'], DOCS])
        self.app.config_stamp = self.path.stat().st_mtime_ns  # as the app started with it
        view = dashboard('connect_abilities', {'account': DOCS['id'], 'signals': False, 'actions': True})
        self.assertEqual((view['signals'], view['live'], view['restarting']), (False, True, False))
        self.wait(lambda: begun[1:] == [('check', DOCS['id'])])
        self.assertEqual(self.restarts, [])

    def test_connecting_from_the_dashboard_does_not_restart(self):
        # Sign in with Google Tasks on a paired self-hosted Machine: the control plane's sealed sign-in comes back here
        begun = []
        self.app.collector = lambda account: begun.append(account['id'])
        new = {**TASKS, 'id': 'work-tasks', 'email': 'owner@acme.example'}

        def delivered(path, args, team=()):
            self.write([*json.loads(path.read_text())['accounts'], new])
            return {'ok': True, 'name': new['email']}
        with patch.object(onboarding, 'connect_delivered', delivered):
            result = self.app.fleet_connect_delivered({'command': 'connect', 'args': {'source': 'google_tasks'}})
        self.assertEqual(result, {'ok': True, 'name': 'owner@acme.example', 'restarting': False})
        self.wait(lambda: begun == ['work-tasks'])
        self.assertEqual(self.restarts, [])

    def test_a_source_a_start_sets_up_still_restarts(self):
        chat = {'id': 'chat', 'service': 'whatsapp', 'boundary': 'personal:me'}
        for running, saved in (([MAIL, TASKS, chat], [MAIL, TASKS, {**chat, 'boundary': 'work:Acme'}]),  # its bridge
                               ([MAIL, TASKS], [MAIL, TASKS, chat])):
            with self.subTest(saved=saved):
                self.app.config['accounts'][:] = [dict(a) for a in running]
                self.write(saved)
                self.assertEqual(self.app.take_accounts(), (False, True))
        self.assertEqual(self.restarts, [3, 3])
        self.assertEqual(machine_app_workers.live_changes({'accounts': [MAIL], 'port': 1}, {'accounts': [MAIL], 'port': 2}), None)

    def test_a_read_that_runs_long_leaves_it_to_the_restart_and_the_next_look_takes_it(self):
        lock = self.app.sync_lock('home-tasks')
        lock.acquire()
        self.write([MAIL, {**TASKS, 'boundary': 'work:Acme'}])
        with patch.object(machine_app_workers, 'RETIRE_WAIT', 0.1):
            self.assertEqual(self.app.take_accounts(), (False, True))
        self.assertEqual(self.app.config['accounts'][1]['boundary'], 'personal:me')  # nothing half done
        lock.release()
        self.app.collector = lambda account, at_once=False: None
        self.assertTrue(self.app.follow_config())  # the same file, looked at again
        self.assertEqual(self.app.config['accounts'][1]['boundary'], 'work:Acme')


if __name__ == '__main__':
    unittest.main()
