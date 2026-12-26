"""The real Inbox approval and send worker with a lock-holding fake WhatsApp mirror, no provider calls."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import socket
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

from machine.app import action_runs
from machine.app.action_runs import LOG
from machine.main import App, Store
from machine.sources import whatsapp
import served
from machine.timeutil import now
from machine.sending.whatsapp_send import AUTH_MAX_AGE, WhatsAppTransport


JID = '12345@g.us'
OWNER = '12345@s.whatsapp.net'
TEXT = 'A private fixture reply.'


class ChatSendSpeed(unittest.TestCase):
    def setUp(self):
        self.folder = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.mirror = self.folder / 'mirror'
        self.mirror.mkdir()
        self.account = {'id': 'wa', 'service': 'whatsapp', 'transport': 'wacli-local', 'boundary': 'personal',
                        'store': str(self.mirror), 'identity_sha256': hashlib.sha256(OWNER.encode()).hexdigest()}
        self.config = {'accounts': [self.account]}
        self.store = Store(self.folder / 'events.sqlite', protect=True)
        self.store.accounts, self.store.config = self.config['accounts'], self.config
        self.store.commit_page('wa', {}, [whatsapp.whatsapp_event(self.account, self.message('BEFORE', now()))])
        with self.store.connect() as db:
            self.event = db.execute('SELECT id FROM events').fetchone()[0]

    def message(self, ident, at, **fields):
        return {'ChatJID': JID, 'MsgID': ident, 'Timestamp': at, 'FromMe': False, 'ChatName': 'Fixture chat',
                'SenderJID': '23456@s.whatsapp.net', 'Text': 'Question for the fixture', **fields}

    def test_auth_reuse_expiry_and_session_change_skip_cli_chat_read(self):
        clock = [0]
        t = WhatsAppTransport(self.config, self.store, clock=lambda: clock[0])
        action = {'kind': 'whatsapp', 'account_id': 'wa', 'chat_id': JID, 'body': TEXT}
        with patch.object(t, 'read', return_value={'authenticated': True, 'linked_jid': OWNER}) as read:
            t.preflight(action)
            clock[0] = AUTH_MAX_AGE - 1
            t.preflight(action)
            self.assertEqual(action['proof']['whatsapp_before_ids'], ['BEFORE'])
            read.assert_called_once_with(action, ['auth', 'status'])
            clock[0] += 1
            t.preflight(action)
            self.assertEqual(read.call_count, 2)
            (self.mirror / 'session.db-wal').touch()  # relinking can change the WAL while leaving the main DB intact
            read.return_value = {'authenticated': True, 'linked_jid': '98765@s.whatsapp.net'}
            with self.assertRaisesRegex(ValueError, 'another number'):
                t.preflight(action)
            self.assertEqual(read.call_count, 3)

    def make_app(self):
        app = object.__new__(App)
        app.config, app.store = self.config, self.store
        app.stop = threading.Event()
        return app

    def approve(self, app, key, body=TEXT):
        reply = app.action('message_reply_send', {'event': self.event, 'body': body}, owner_dashboard=True)
        app.action('confirm_action', {**reply, 'approval_id': key}, owner_dashboard=True)
        return reply

    def test_serve_stops_every_idle_reply_worker(self):
        self.app = self.make_app()
        self.config.update(database=str(self.folder / 'events.sqlite'), port=0)
        resting = {lane: threading.Event() for lane in (True, *action_runs.SEND_LANES)}

        class Wake(threading.Event):
            def __init__(self, idle):
                super().__init__()
                self.idle = idle

            def wait(self, timeout=None):
                self.idle.set()
                return super().wait(timeout)

        for lane, idle in resting.items():
            self.app.reply_wakes[lane] = Wake(idle)
        self.app.action_step = lambda **_: None  # no provider calls, but let serve start its real reply workers
        served.serve(self, patches=(patch.object(App, 'reply_worker', App.reply_worker),))
        for lane, idle in resting.items():
            self.assertTrue(idle.wait(5), f'{lane} reached its idle wait')
        # The server fixture sets stop directly and checks that both the socket and all threads close.

    @unittest.skipUnless(os.name == 'posix', 'the fake delegate models the POSIX wacli lock and socket')
    def test_inbox_wakes_and_delegates_without_waiting_for_held_store(self):
        import fcntl
        fake = self.folder / 'wacli'
        fake.write_text('#!' + sys.executable + '\n' + r'''
import fcntl, json, pathlib, sys

args = sys.argv[1:]
store = pathlib.Path(args[args.index('--store') + 1])
with (store / 'commands').open('a') as log:
    log.write(('auth' if 'auth' in args else 'messages' if 'messages' in args else 'send') + '\n')
if 'auth' in args:
    assert '--read-only' in args
    data = {'authenticated': True, 'linked_jid': '12345@s.whatsapp.net'}
elif 'send' in args:
    assert '--read-only' not in args
    assert args[args.index('--post-send-wait') + 1] == '0s'
    with (store / 'LOCK').open('a') as lock:
        # The pinned CLI tries this lock before it can hand off to the mirror.
        if '--lock-wait' in args and args[args.index('--lock-wait') + 1] != '0s':
            fcntl.flock(lock, fcntl.LOCK_EX)
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            data = {'sent': True, 'id': 'RECEIPT' + str((store / 'commands').stat().st_size)}
        else:
            raise AssertionError('The fake mirror must still own the store')
else:
    raise AssertionError('A synced chat does not need a CLI message list')
print(json.dumps({'success': True, 'data': data}))
''', encoding='utf-8')
        fake.chmod(0o700)
        self.config['wacli'] = str(fake)
        app = self.make_app()
        resting = threading.Event()

        class Wake(threading.Event):
            def wait(self, timeout=None):
                resting.set()
                return super().wait(timeout)

        app.reply_wakes['whatsapp'] = Wake()
        done = threading.Event()
        action_step = app.action_step

        def step(**args):
            status = action_step(**args)
            if status in ('sent', 'uncertain', 'blocked', 'failed'):
                done.set()
            return status

        app.action_step = step
        worker = threading.Thread(target=app.reply_worker, args=('whatsapp',), daemon=True)
        with socket.socket(socket.AF_UNIX) as delegate, (self.mirror / 'LOCK').open('a') as lock, self.assertLogs(LOG, level='INFO') as log:
            delegate.bind(str(self.mirror / '.send.sock'))
            delegate.listen(4)
            fcntl.flock(lock, fcntl.LOCK_EX)
            worker.start()
            try:
                self.assertTrue(resting.wait(3), 'worker is already idle')
                times = []
                for i in range(2):
                    done.clear()
                    pressed = time.monotonic()
                    reply = self.approve(app, f'fixture-{i}', TEXT + str(i))
                    self.assertTrue(done.wait(3), 'approval wakes the worker even while the mirror holds the lock')
                    self.assertFalse(app.reply_wakes[True].is_set())
                    self.assertFalse(any(wake.is_set() for lane, wake in app.reply_wakes.items() if lane not in (True, 'whatsapp')))
                    status = app.action('message_reply_status', {'suggestion_id': reply['suggestion_id'], 'event': self.event}, owner_dashboard=True)
                    self.assertEqual(status['state'], 'sent')
                    times.append(time.monotonic() - pressed)
                self.assertLess(times[1], 3)
            finally:
                app.stop.set()
                app.wake_replies()
                worker.join(4)
                self.assertFalse(worker.is_alive())
        self.assertEqual((self.mirror / 'commands').read_text().splitlines(), ['auth', 'send', 'send'])
        lines = [line for line in log.output if 'chat send job=' in line]
        self.assertEqual(len(lines), 2)
        for line in lines:
            self.assertRegex(line, re.compile(r'chat send job=[0-9a-f]+ kind=whatsapp queue_ms=\d+ preflight_ms=\d+ '
                                              r'lock_wait_ms=\d+ send_ms=\d+ mirror_wait_ms=0 total_ms=\d+ outcome=sent$'))
            self.assertNotIn(TEXT, line)
            self.assertNotIn(JID, line)
            self.assertNotIn('RECEIPT', line)

    def test_a_locked_store_without_a_delegate_is_retried_after_five_seconds(self):
        app = self.make_app()
        self.approve(app, 'fixture-lock')
        stamp = dt.datetime.fromisoformat(now())
        refusal = subprocess.CompletedProcess([], 1, '', 'store is locked by another wacli process')
        accepted = subprocess.CompletedProcess([], 0, json.dumps({'success': True, 'data': {'sent': True, 'id': 'RECEIPT'}}), '')
        transport = app.whatsapp_transport()
        if os.name == 'posix':
            with socket.socket(socket.AF_UNIX) as stale:
                stale.bind(str(self.mirror / '.send.sock'))
        with patch.object(transport, 'read', return_value={'authenticated': True, 'linked_jid': OWNER}), \
                patch.object(transport, 'run', side_effect=[refusal, accepted]) as run, \
                patch.object(action_runs, 'now', return_value=stamp.isoformat()) as clock:
            self.assertEqual(app.action_step(replies='whatsapp'), 'waiting')
            with self.store.connect() as db:
                status, retry = db.execute('SELECT status,retry_at FROM action_jobs').fetchone()
            self.assertEqual(status, 'queued')
            self.assertEqual(dt.datetime.fromisoformat(retry) - stamp, dt.timedelta(seconds=5))
            self.assertEqual(app.action_step(replies='whatsapp'), 'waiting')
            self.assertEqual(run.call_count, 1)
            clock.return_value = retry
            self.assertEqual(app.action_step(replies='whatsapp'), 'sent')
            self.assertEqual(run.call_count, 2)
            for call in run.call_args_list:
                self.assertNotIn('--post-send-wait', call.args[1], 'standalone send still waits for retry receipts')

    def test_regular_polls_advance_and_daily_replay_picks_up_an_older_edit(self):
        t = dt.datetime(2026, 11, 9, 12, tzinfo=dt.timezone.utc)
        older = self.message('OLDER', (t - dt.timedelta(days=1)).isoformat())
        recent = self.message('NEW', (t + dt.timedelta(minutes=3)).isoformat())
        rows, windows = [older, recent], []

        class Mirror:
            def profile(self):
                return {}

            def read(self, args):
                if args[0] == 'calls':
                    return {'calls': None}
                if args[:2] == ['messages', 'changes']:
                    return {}  # a wacli without the change feed
                start, stop = (dt.datetime.fromisoformat(args[args.index(name) + 1]) for name in ('--after', '--before'))
                windows.append((start, stop))
                return {'messages': [r for r in rows if start <= dt.datetime.fromisoformat(r['Timestamp']) < stop]}

        def poll(at):
            with patch.object(whatsapp, 'now', return_value=at.isoformat()):
                return whatsapp.sync_whatsapp(self.store, {'poll_seconds': 300}, self.account, Mirror())['events']

        five, ten = (t + dt.timedelta(minutes=m) for m in (5, 10))
        self.assertEqual([poll(t), poll(five), poll(ten)], [1, 1, 0])
        self.assertEqual([w[0] for w in windows], [t - dt.timedelta(days=7), t - dt.timedelta(minutes=1),
                                                 five - dt.timedelta(minutes=1)])
        self.assertEqual(self.store.checkpoint('wa')['before'], ten.isoformat())
        self.assertEqual(self.store.checkpoint('wa')['full_at'], t.isoformat())
        older.update(Text='Edited later', Edited=True)
        self.assertEqual(poll(t + dt.timedelta(days=1)), 2)
        with self.store.connect() as db:
            edited = next(row for row in db.execute('SELECT metadata,version,body FROM events')
                          if json.loads(row['metadata']).get('message_id') == 'OLDER')
            self.assertEqual((edited['version'], edited['body']), (2, 'Edited later'))
