"""Disconnect (connect_remove) stops a source in the running app, without restarting the service
(WorkersApp.retire_account): disconnecting the phone and connecting it again restarted the whole Machine, and its
dashboard said "Your Machine is restarting." Its collector ends and never reads again; the same id connected again is
a new collector. Sources a start sets up, and a connection a Fleet share rests behind, still restart."""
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
from machine.runs import preparation_state
from machine.owner_error import OwnerError
from machine.sources import phone_app
from seams import patch_everywhere

PHONE = {'id': 'phone', 'service': 'android', 'transport': phone_app.TRANSPORT, 'boundary': 'personal:phone', 'poll_seconds': 3600}
MAIL = {'id': 'work', 'service': 'gmail'}


class LiveRemoval(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'config.json'
        self.path.write_text(json.dumps({'accounts': [MAIL, PHONE], 'database': str(Path(temp.name) / 'events.sqlite')}))
        self.app = app = object.__new__(assistant.App)
        app.config, app.config_path = json.loads(self.path.read_text()), self.path
        app.config_stamp = self.path.stat().st_mtime_ns
        app.store = machine_main.Store(Path(temp.name) / 'events.sqlite3', protect=True)
        app.store.accounts, app.store.exclusions, app.store.owner_user_ids = app.config['accounts'], {'phone': ['x'], 'work': ['y']}, set()
        app.stop = threading.Event()
        self.addCleanup(app.stop.set)
        app.collector_wakes, app.collector_reads, app.collector_resting = {}, {}, set()
        self.restarts = []
        restart = patch_everywhere(assistant, 'restart_self', side_effect=lambda delay=5: self.restarts.append(delay) or True)
        restart.start()
        self.addCleanup(restart.stop)

    def remove(self, account_id):
        return self.app.action('connect_remove', {'account': account_id}, owner_dashboard=True)

    def test_one_disconnect_after_another_is_noted_without_a_restart(self):
        for account in ('phone', 'work'):
            self.assertTrue(self.remove(account)['live'])
            self.app.follow_config()
        self.assertEqual(self.restarts, [])
        self.assertEqual(set(json.loads(self.path.read_text())['left_accounts']), {'phone', 'work'})
        self.assertIsNotNone(machine_app_workers.live_changes(self.app.config, json.loads(self.path.read_text())))

    def test_disconnecting_the_phone_stops_its_reads_without_a_restart(self):
        reads = []
        self.app.read_account = lambda account, source: reads.append(account['id']) or {'mode': 'incremental', 'events': 0}
        self.app.store.checkpoint = lambda account_id: {'mode': 'incremental'}
        phone = self.app.config['accounts'][1]
        collector = threading.Thread(target=self.app.collector, args=(phone,), daemon=True)
        collector.start()
        for _ in range(500):  # its first read, then its rest of an hour
            if 'phone' in self.app.collector_resting:
                break
            time.sleep(0.01)
        self.assertEqual(reads, ['phone'])
        self.assertEqual(self.remove('phone'), {'removed': 'phone', 'live': True, 'restarting': False})
        self.assertEqual(self.restarts, [])
        collector.join(5)
        self.assertFalse(collector.is_alive())  # it looked at once and ended, an hour before its next read
        self.assertEqual(reads, ['phone'])  # and never read again
        self.assertEqual([a['id'] for a in self.app.config['accounts']], ['work'])
        self.assertIs(self.app.store.accounts, self.app.config['accounts'])  # the store reads the same list
        self.assertEqual(self.app.store.exclusions, {'work': ['y']})
        self.assertEqual([a['id'] for a in json.loads(self.path.read_text())['accounts']], ['work'])

    def test_a_push_for_a_disconnected_phone_reads_nothing(self):
        # waiting out an error, a phone's collector wakes on its pushes (wait_for_retry): the removal's wake ends it
        reads = []
        self.app.read_account = lambda account, source: reads.append(account['id']) or {'mode': 'incremental', 'events': 0}
        with self.app.store.connect() as db:
            db.execute("INSERT INTO checkpoints(account_id,state,retry_at,error) VALUES('phone','{}','2999-01-01T00:00:00+00:00','network:x')")
        collector = threading.Thread(target=self.app.collector, args=(self.app.config['accounts'][1],), daemon=True)
        collector.start()
        time.sleep(0.2)
        self.remove('phone')
        collector.join(10)
        self.assertFalse(collector.is_alive())
        self.assertEqual(reads, [])

    def collect_with_read(self, read):
        """The phone's collector, with sync_source (inside the account's sync lock) replaced by `read`."""
        self.app.store.checkpoint = lambda account_id: {'mode': 'incremental'}
        patched = patch.object(machine_app_sync, 'sync_source', read)
        patched.start()
        self.addCleanup(patched.stop)
        collector = threading.Thread(target=self.app.collector, args=(self.app.config['accounts'][1],), daemon=True)
        collector.start()
        return collector

    def test_a_read_under_way_finishes_before_the_account_leaves_and_none_starts_after(self):
        # A read in flight at Disconnect committed its rows after the account had left the running list, so they were
        # stamped with no side for good, and its checkpoint moved on. The removal now waits for it, under its lock.
        inside, release, reads = threading.Event(), threading.Event(), []

        def read(store, config, account):
            inside.set()
            release.wait(10)
            reads.append([a['id'] for a in config['accounts']])  # what its rows' side is worked out from
            return {'mode': 'incremental', 'events': 1}
        collector = self.collect_with_read(read)
        self.assertTrue(inside.wait(5))
        removed = []
        remover = threading.Thread(target=lambda: removed.append(self.remove('phone')), daemon=True)
        remover.start()
        time.sleep(0.3)
        self.assertEqual(removed, [])  # waits for the read
        self.assertIn('phone', [a['id'] for a in self.app.config['accounts']])
        release.set()
        remover.join(5)
        collector.join(5)
        self.assertEqual(removed, [{'removed': 'phone', 'live': True, 'restarting': False}])
        self.assertFalse(collector.is_alive())
        self.assertEqual(reads, [['work', 'phone']])  # it committed while the phone was still connected, and was the last

    def test_a_read_that_starts_after_the_removal_reads_nothing(self):
        phone = self.app.config['accounts'][1]
        self.assertTrue(self.app.retire_account('phone'))
        with patch.object(machine_app_sync, 'sync_source', side_effect=AssertionError('read after Disconnect')):
            self.assertEqual(self.app.sync_retrying(phone)['retired'], True)
            self.app.config['accounts'].append(phone)  # sync_soon finds it by id; the object is retired
            self.app.sync_soon('phone')
            time.sleep(0.2)

    def test_a_read_that_runs_long_leaves_it_to_the_restart(self):
        lock = self.app.sync_lock('phone')
        lock.acquire()
        self.addCleanup(lock.release)
        with patch.object(machine_app_workers, 'RETIRE_WAIT', 0.1):
            self.assertEqual(self.remove('phone'), {'removed': 'phone', 'live': False, 'restarting': True})
        self.assertEqual(self.restarts, [3])
        self.assertIn('phone', [a['id'] for a in self.app.config['accounts']])  # nothing half done

    def test_a_history_step_that_read_before_the_removal_keeps_nothing_after_it(self):
        work = self.app.config['accounts'][0]
        late = {'account_id': 'work', 'source_id': 'late-1', 'kind': 'gmail.message', 'occurred_at': '2026-01-01T00:00:00+00:00',
                'title': 'Hello', 'body': 'Text', 'metadata': {'thread_id': 'late-1'}, 'deleted': False}
        self.assertTrue(self.app.retire_account('work'))
        self.assertEqual(self.app.history_keep(work, [late]), (0, None))
        with self.app.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM events WHERE source_id='late-1'").fetchone()[0], 0)

    def test_a_history_commit_under_way_holds_the_removal(self):
        lock = self.app.sync_lock('work')  # what history_keep holds while it commits
        lock.acquire()
        released = threading.Timer(0.3, lock.release)
        released.start()
        started = time.monotonic()
        self.assertTrue(self.app.retire_account('work'))
        self.assertGreaterEqual(time.monotonic() - started, 0.25)

    def test_a_send_later_read_of_a_disconnected_mailbox_reads_nothing(self):
        import machine.app.send_later as machine_app_send_later
        work = self.app.config['accounts'][0]
        self.assertTrue(self.app.retire_account('work'))
        with patch.object(machine_app_send_later, 'sync_source', side_effect=AssertionError('read after Disconnect')):
            with self.assertRaisesRegex(machine_app_send_later.Unread, 'disconnected'):
                self.app.send_later_read(work, '2026-01-01T00:00:00+00:00')

    def test_its_kept_imap_connection_closes(self):
        mailbox = {'id': 'mail', 'service': 'imap'}
        self.app.config['accounts'].append(mailbox)
        with patch.object(machine_app_workers.imap_mail, 'forget') as forget:
            self.assertTrue(self.app.retire_account('mail'))
        forget.assert_called_once_with(mailbox)

    def test_an_action_only_connection_ends_its_check_at_once(self):
        docs = {'id': 'docs', 'service': 'docs', 'signals': False}
        self.app.config['accounts'].append(docs)
        refreshed = []
        plugin = type('Plugin', (), {'refresh': staticmethod(lambda store, config, account, helpers: refreshed.append(account['id']))})
        with patch_everywhere(assistant, 'load_connector', lambda name: plugin):
            checker = threading.Thread(target=self.app.ability_checker, args=(docs,), daemon=True)
            checker.start()
            for _ in range(200):
                if refreshed:
                    break
                time.sleep(0.01)
            self.assertTrue(self.app.retire_account('docs'))
            checker.join(5)
        self.assertFalse(checker.is_alive())  # not an hour later
        self.assertEqual(refreshed, ['docs'])

    def test_an_ability_check_under_way_holds_the_removal_and_never_writes_after_it(self):
        # A check under way at Disconnect wrote its checkpoint after it, over the state of the same id connected again
        docs = {'id': 'docs', 'service': 'docs', 'signals': False}
        self.app.config['accounts'].append(docs)
        inside, release, wrote = threading.Event(), threading.Event(), []

        def refresh(store, config, account, helpers):
            inside.set()
            release.wait(5)
            wrote.append(account['id'])
        plugin = type('Plugin', (), {'refresh': staticmethod(refresh)})
        with patch_everywhere(assistant, 'load_connector', lambda name: plugin):
            checker = threading.Thread(target=self.app.ability_checker, args=(docs,), daemon=True)
            checker.start()
            self.assertTrue(inside.wait(5))
            removed = []
            remover = threading.Thread(target=lambda: removed.append(self.app.retire_account('docs')), daemon=True)
            remover.start()
            time.sleep(0.3)
            self.assertEqual((removed, wrote), ([], []))  # the removal waits for the check's write
            release.set()
            remover.join(5)
            checker.join(5)
        self.assertEqual((removed, wrote), ([True], ['docs']))
        self.assertFalse(checker.is_alive())

    def test_a_disconnected_slack_users_kept_messages_stay_the_owners(self):
        # Removing the last Slack account dropped its user ID, while its messages stayed: the owner's own replies read
        # as someone else's, waiting on them
        from machine.store.review import own_message
        slack = {'id': 'team', 'service': 'slack', 'user_id': 'U0OWNER', 'team_id': 'T0TEAM'}
        self.app.config['accounts'].append(slack)
        self.app.store.owner_user_ids = self.app.store.own_slack_ids(self.app.config['accounts'])  # the start (App.__init__)
        self.assertTrue(self.app.retire_account('team'))
        reply = {'kind': 'slack.message', 'metadata': {'user_id': 'U0OWNER'}}
        self.assertTrue(own_message(reply, self.app.store.owner_user_ids))
        self.assertTrue(own_message(reply, self.app.store.own_slack_ids(self.app.config['accounts'])))  # and after a restart

    def test_a_google_photos_read_under_way_keeps_nothing_after_the_removal(self):
        gmail = {'id': 'home', 'service': 'gmail', 'transport': 'gog', 'email': 'owner@example.com'}
        self.app.config['accounts'].append(gmail)
        reads = []

        def read(config, account, *args):
            if not reads:
                self.assertTrue(self.app.retire_account('home'))  # Disconnect while the contacts are read
            reads.append(account['id'])
            return {}
        self.assertEqual(self.app.google_photos_step(read), 0)
        self.assertTrue(reads)
        from machine.sources import enrichment
        with self.app.store.connect() as db:
            self.assertTrue(enrichment.contact_run_due(db, 'google:owner@example.com', '2026-12-01T00:00:00+00:00'))  # not marked done
        reads.clear()
        self.assertEqual(self.app.google_photos_step(read), 0)
        self.assertEqual(reads, [])  # never read again

    def test_own_addresses_of_a_mailbox_disconnected_while_read_are_not_kept(self):
        from machine import own_addresses
        gmail = {'id': 'home', 'service': 'gmail', 'transport': 'gog', 'email': 'owner@example.com'}
        self.app.config['accounts'] = [gmail]

        def read(config, account, *args):
            self.assertTrue(self.app.retire_account('home'))
            return {'sendAs': [{'sendAsEmail': 'owner@example.com', 'isPrimary': True}]}
        self.app.own_addresses_fetch(read)
        with self.app.store.connect() as db:
            self.assertEqual(own_addresses.fetched(db, {'accounts': [gmail]}), {})

    def test_connected_again_it_reads_with_a_new_collector(self):
        begun = []
        self.app.collector = lambda account: begun.append(account)
        self.assertTrue(self.remove('work')['live'])
        saved = json.loads(self.path.read_text())
        self.path.write_text(json.dumps({**saved, 'accounts': [*saved['accounts'], dict(MAIL)]}))
        stamp = self.path.stat().st_mtime_ns + 1_000_000
        os.utime(self.path, ns=(stamp, stamp))
        self.assertEqual(self.app.action('accounts_follow', {}), {'accounts': ['phone', 'work'], 'taken': True})
        for _ in range(100):
            if begun:
                break
            time.sleep(0.01)
        self.assertEqual([a['id'] for a in begun], ['work'])
        self.assertFalse(self.app.collector_retired(begun[0]))  # the new one reads; only the old object is retired
        self.assertEqual(self.restarts, [])

    def hold_read(self, account_id, seconds=0.4):
        """A read under way on the account (its sync lock held), ending after `seconds`; the event is set once it ended."""
        lock, ended = self.app.sync_lock(account_id), threading.Event()
        lock.acquire()

        def end():
            ended.set()
            lock.release()
        threading.Timer(seconds, end).start()
        return ended

    def test_a_phone_registering_during_a_disconnect_waits_for_it_and_is_read(self):
        # The register read the file without the phone while the running app still read it (the Disconnect waited on a
        # read), so it took no account, gave out a token, and the Disconnect then dropped the phone: every upload 410.
        self.app.collector = lambda account: None
        ended = self.hold_read('phone')
        remover = threading.Thread(target=self.remove, args=('phone',), daemon=True)
        remover.start()
        for _ in range(200):  # the file lost it; the running app waits for the read
            if 'phone' not in [a['id'] for a in json.loads(self.path.read_text())['accounts']]:
                break
            time.sleep(0.01)
        answer = self.app.action('phone_notifications_register', {'label': 'Phone'}, owner_dashboard=True)
        self.assertTrue(ended.is_set())  # it waited for the Disconnect
        remover.join(5)
        self.assertEqual(answer['account'], 'phone')
        self.assertIn('phone', [a['id'] for a in self.app.config['accounts']])  # read by the running app
        self.assertIn('phone', [a['id'] for a in json.loads(self.path.read_text())['accounts']])
        self.assertFalse(self.app.collector_retired(next(a for a in self.app.config['accounts'] if a['id'] == 'phone')))

    def test_a_disconnect_forgets_the_sign_in_and_ends_the_phones_only_after_a_read_under_way(self):
        # The sign-in was forgotten and the phones' tokens ended before the read under way finished: it failed on the
        # missing sign-in, and the phones' last batch was swept from under it.
        ended, seen = self.hold_read('phone'), []
        self.app.forget_device_grant = lambda account, grant=True: seen.append(('grant', ended.is_set()))
        revoke = self.app.store.phone_revoke
        self.app.store.phone_revoke = lambda *args, **kwargs: seen.append(('phones', ended.is_set())) or revoke(*args, **kwargs)
        self.assertTrue(self.remove('phone')['live'])
        self.assertEqual(dict(seen), {'grant': True, 'phones': True})  # each only once the read had ended
        self.assertTrue(all(after for _, after in seen))

    def test_a_read_that_fails_as_its_account_is_disconnected_records_no_error(self):
        work = self.app.config['accounts'][0]

        def read(account, source):
            self.assertTrue(self.app.retire_account('work'))  # Disconnect while the read failed
            raise machine_app_sync.SourceError('network:x', retry_after=60)
        self.app.read_account = read
        rested = []
        self.app.collector_rest = lambda account_id, delay: rested.append(account_id)
        collector = threading.Thread(target=self.app.collector, args=(work,), daemon=True)
        collector.start()
        collector.join(5)
        self.assertFalse(collector.is_alive())
        with self.app.store.connect() as db:
            self.assertIsNone(db.execute("SELECT error FROM checkpoints WHERE account_id='work'").fetchone())
        self.assertEqual(rested, [])

    def test_a_collector_whose_account_left_as_it_read_never_rests(self):
        # it rested once more, clearing the shared wake and resting mark of the same id connected again (Check now)
        work = self.app.config['accounts'][0]
        self.app.read_account = lambda account, source: self.app.retire_account('work') and {'mode': 'incremental', 'events': 0}
        self.app.store.checkpoint = lambda account_id: {'mode': 'incremental'}
        rested = []
        self.app.collector_rest = lambda account_id, delay: rested.append(account_id)
        collector = threading.Thread(target=self.app.collector, args=(work,), daemon=True)
        collector.start()
        collector.join(5)
        self.assertFalse(collector.is_alive())
        self.assertEqual(rested, [])

    def test_the_same_id_connected_again_as_it_leaves_keeps_its_settings(self):
        again = {**MAIL, 'exclude': ['from:news@example.com']}
        self.app.collector = lambda account: None

        def forget(account):  # the removal's last steps: the same id is connected again meanwhile
            if account is not again:
                self.app.adopt_accounts([again], {}, {})
        with patch.object(machine_app_workers.imap_mail, 'forget', forget):
            self.assertTrue(self.app.retire_account('work'))
        self.assertIn('work', self.app.store.exclusions)

    def test_a_mailbox_with_read_mail_off_is_not_searched(self):
        import machine.app.mail as machine_app_mail
        self.app.config['accounts'][0]['signals'] = False
        with patch.object(machine_app_mail, 'Gmail', side_effect=AssertionError('the mailbox was opened')):
            self.assertEqual(self.app.mailbox_lookup(['work'], 'from:sam'), ([], {}))

    def test_a_mailbox_search_disconnected_under_way_keeps_nothing(self):
        import machine.app.mail as machine_app_mail
        found = {'id': 'm1', 'threadId': 'm1'}

        class Mailbox:
            def __init__(_, config, account): pass
            def profile(_): return {}

            def get(_, path, params=None):
                if path == 'messages':
                    return {'messages': [found, {'id': 'm2'}]}
                self.assertTrue(self.app.retire_account('work'))  # Disconnect as the first message is read
                return found
        event = {'account_id': 'work', 'source_id': 'm1', 'kind': 'gmail.message', 'occurred_at': '2026-01-01T00:00:00+00:00',
                 'title': 'Hello', 'body': 'Text', 'metadata': {'thread_id': 'm1'}, 'deleted': False}
        with patch.object(machine_app_mail, 'Gmail', Mailbox), patch.object(machine_app_mail, 'message_event', lambda *a, **_: dict(event)):
            self.assertEqual(self.app.mailbox_lookup(['work'], 'from:sam'), ([], {}))
        with self.app.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM events WHERE account_id='work'").fetchone()[0], 0)

    def test_a_mailbox_search_keeps_nothing_by_itself_stops_and_rests(self):
        import threading
        import machine.app.mail as machine_app_mail
        from machine.sources.reading import SourceError
        stop, read, asked = threading.Event(), [], []

        class Mailbox:
            limited = False

            def __init__(_, config, account): pass
            def profile(_): asked.append(1)

            def get(_, path, params=None):
                if Mailbox.limited:
                    raise SourceError('http', 429)
                if path == 'messages':
                    return {'messages': [{'id': 'm1'}, {'id': 'm2'}]}
                read.append(path)
                stop.set()  # not needed any more
                return {}
        event = {'account_id': 'work', 'source_id': 'm1', 'kind': 'gmail.message', 'occurred_at': '2026-01-01T00:00:00+00:00',
                 'title': 'Hello', 'body': 'Text', 'metadata': {'thread_id': 'm1'}, 'deleted': False}
        with patch.object(machine_app_mail, 'Gmail', Mailbox), patch.object(machine_app_mail, 'message_event', lambda *a, **_: dict(event)):
            found, failed = self.app.mailbox_find(['work'], 'from:sam', stop=stop)
            self.assertEqual((read, failed), (['messages/m1'], {}))  # no request after it
            with self.app.store.connect() as db:
                self.assertEqual(db.execute("SELECT count(*) FROM events WHERE source_id='m1'").fetchone()[0], 0)
            with patch.object(self.app.store, 'keep_found', return_value=[7]) as keep:
                self.assertEqual(self.app.mailbox_keep(found), [7])
            keep.assert_called_once()
            Mailbox.limited = True
            self.assertEqual(list(self.app.mailbox_find(['work'], 'from:sam')[1]), ['work'])
            before = len(asked)
            self.assertEqual(self.app.mailbox_find(['work'], 'from:sam'), ([], {'work': 'rate_limit'}))  # left alone for a while
            self.assertEqual(len(asked), before)

    def test_cached_access_tokens_and_imap_login_trouble_go_with_the_account(self):
        from machine.sources import google_api
        from machine.sources import imap_mail
        from machine.sources.connectors import load_connector
        home = {'id': 'home', 'service': 'gmail', 'transport': 'broker', 'email': 'owner@example.com'}
        meet = {'id': 'meet', 'service': 'zoom', 'transport': 'broker', 'email': 'owner@example.com'}
        mailbox = {'id': 'mail', 'service': 'imap'}
        self.app.config['accounts'] += [home, meet, mailbox]
        self.path.write_text(json.dumps({**json.loads(self.path.read_text()), 'accounts': self.app.config['accounts']}))
        zoom = load_connector('zoom')
        google_api._tokens[('google', 'owner@example.com', 'gmail.readonly')] = ('old', time.monotonic() + 3600)
        google_api._tokens[('google', 'other@example.com', 'gmail.readonly')] = ('kept', time.monotonic() + 3600)
        zoom._tokens['owner@example.com'] = ('old', time.monotonic() + 3600)
        imap_mail._login_trouble['mail'] = 2
        self.addCleanup(google_api._tokens.clear)
        with patch('machine.sources.mail_grants.forget'):
            for account_id in ('home', 'meet', 'mail'):
                self.assertTrue(self.remove(account_id)['live'])
        self.assertEqual(list(google_api._tokens), [('google', 'other@example.com', 'gmail.readonly')])
        self.assertNotIn('owner@example.com', zoom._tokens)
        self.assertNotIn('mail', imap_mail._login_trouble)  # connected again, its first dropped login is no refusal

    def test_a_crm_card_action_that_waited_on_a_disconnect_keeps_nothing(self):
        salesforce = {'id': 'crm', 'service': 'salesforce'}
        salesflare = {'id': 'sf', 'service': 'salesflare'}
        self.app.config['accounts'] += [salesforce, salesflare]
        plugin = type('Plugin', (), {'preview': staticmethod(lambda *a: (self.app.retire_account('crm') and [], None)),
                                     'card': staticmethod(lambda account, state: {})})
        with patch_everywhere(assistant, 'load_connector', lambda name: plugin):
            with self.assertRaisesRegex(OwnerError, 'not connected'):
                self.app.connector_contact_sync({'account': 'crm', 'do': 'preview'})
        lock = self.app.sync_lock('sf')
        lock.acquire()
        refused = []

        def stop():
            try:
                self.app.connector_sync({'account': 'sf', 'do': 'stop'})
            except OwnerError as error:
                refused.append(str(error))
        stopping = threading.Thread(target=stop, daemon=True)
        stopping.start()
        time.sleep(0.1)  # Stop waits on a read; the Disconnect lands first (retire_account's own steps, under the lock)
        self.app.config['accounts'].remove(salesflare)
        self.app.__dict__.setdefault('retired_accounts', []).append(salesflare)
        lock.release()
        stopping.join(5)
        self.assertEqual(refused, ['That account is not connected here'])
        with self.app.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM checkpoints WHERE account_id IN ('crm','sf')").fetchone()[0], 0)

    def test_a_run_waiting_on_a_disconnected_slacks_read_waits_no_more(self):
        self.app.store.checkpoint = lambda account_id: {'channels': [{'id': 'C1', 'name': 'sales', 'type': 'channel', 'last_scan': 0}]}
        self.app.config['accounts'].append({'id': 'team', 'service': 'slack'})
        with patch.object(preparation_state, 'slack_asks', lambda db, job_id: {('team', 'C1'): time.time()}):
            self.assertEqual([c['name'] for c, _ in self.app.slack_still_coming('job').values()], ['sales'])
            self.assertTrue(self.app.retire_account('team'))
            self.assertEqual(self.app.slack_still_coming('job'), {})

    def test_sources_a_start_sets_up_still_restart(self):
        accounts = [{'id': 'chats', 'service': 'telegram'}, {'id': 'whatsapp', 'service': 'whatsapp'},
                    {'id': 'node', 'service': 'android', 'transport': 'openclaw-feed'},
                    {'id': 'own-intercom', 'service': 'intercom', 'workspace_id': 'w1'},
                    {'id': 'team-intercom', 'service': 'intercom', 'workspace_id': 'w1', 'shared': {'fleet_id': 'f1'}},
                    {'id': 'other-intercom', 'service': 'intercom', 'workspace_id': 'w2'}]
        live = {a['id']: machine_app_workers.live_removal(accounts, a) for a in accounts}
        # the owner's own Intercom a Fleet share rests behind: the share reads again, which a start sets up
        self.assertEqual(live, {'chats': False, 'whatsapp': False, 'node': False, 'own-intercom': False,
                                'team-intercom': True, 'other-intercom': True})
        self.assertTrue(machine_app_workers.live_removal(accounts, PHONE))
        self.app.config['accounts'].append({'id': 'node', 'service': 'android', 'transport': 'openclaw-feed'})
        self.assertEqual(self.app.retire_account('node'), False)
        self.assertIn('node', [a['id'] for a in self.app.config['accounts']])  # left to the restart


if __name__ == '__main__':
    unittest.main()
