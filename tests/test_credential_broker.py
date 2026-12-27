"""The sign-in service (machine/credentials): against a fake OAuth server with single-use refresh tokens and a fake
OpenClaw auth store. Only made-up tokens: nothing here reads a real sign-in, a real keyring or a real OpenClaw.

Covered: a rotation; a crash before, during and after a rotation; many callers at once and their scopes; two
refreshers at once (one wins, no refresh token is used twice); a real revocation; a wrong local clock; no network and
the backoff; the move to the broker and back, again and again, with a crash at every step and a rotation during the
move; the audit log, redaction, file modes and the socket's peer check."""
import base64
import contextlib
import email.utils
import functools
import http.server
import io
import json
import os
from pathlib import Path
import secrets
import shutil
import socket
import sqlite3
import stat
import struct
import subprocess
import sys
import tempfile
import threading
import time
import types
import unittest
import unittest.mock

from machine.credentials import CHATGPT, enabled, handover, own_chatgpt, refresh
from machine.credentials import __main__ as cli
from machine.credentials import broker as broker_mod
from machine.credentials.broker import Broker, Client, Refused, redact, serve
from machine.credentials.openclaw_side import TOKEN_FIELDS, OpenClawError, Side
from machine.credentials import openclaw_side
from machine.credentials import vault as vault_mod
from machine.credentials.vault import FileKey, Vault, VaultError
from machine import message_keyring
import models

DAY = 86400
CLIENT = 'app_fake_client'


def b64(data):
    return base64.urlsafe_b64encode(json.dumps(data).encode()).rstrip(b'=').decode()


def fake_jwt(claims):
    return f'{b64({"alg": "none"})}.{b64(claims)}.fakesig'


class FakeOAuth:
    """A token endpoint like OpenAI's: each refresh token works once and is then spent (refresh_token_reused)."""

    def __init__(self, life=10 * DAY, clock_offset=0):
        self.life, self.clock_offset = life, clock_offset
        self.valid_refresh, self.valid_access, self.spent = set(), set(), set()
        self.calls = self.reused = 0
        self.fail_next = []  # 'unavailable', 'drop_after' (rotates, then the answer is lost), 'revoked'
        self.revoked = False
        self.lock = threading.Lock()
        self.on_request = None
        owner = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def date_time_string(self, timestamp=None):
                return email.utils.formatdate(time.time() + owner.clock_offset, usegmt=True)

            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
                if self.path.endswith('/codex/responses'):  # a model call on the ChatGPT route
                    status, answer = owner.model_call(self.headers, body)
                else:
                    status, answer = owner.answer(body)
                if status is None:  # the answer is lost on the way
                    self.connection.shutdown(socket.SHUT_RDWR)
                    return
                data = json.dumps(answer).encode()
                self.send_response(status)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Content-Length', str(len(data)))
                self.end_headers()
                self.wfile.write(data)

        self.server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        self.url = f'http://127.0.0.1:{self.server.server_address[1]}/oauth/token'
        self.model_url = f'http://127.0.0.1:{self.server.server_address[1]}/backend-api/codex/responses'
        self.model_calls = []
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def model_call(self, headers, body):
        """The Codex responses endpoint: answers only a live access token of the right account."""
        token = (headers.get('Authorization') or '').removeprefix('Bearer ')
        self.model_calls.append({'model': body.get('model'), 'account': headers.get('chatgpt-account-id')})
        with self.lock:
            live = token in self.valid_access and not self.revoked
        if not live or headers.get('chatgpt-account-id') != 'acct-fake' or not body.get('input'):
            return 401, {'error': {'code': 'token_invalid'}}
        return 200, {'type': 'response.completed'}

    def close(self):
        self.server.shutdown()
        self.server.server_close()

    def pair(self):
        with self.lock:  # each pair issued after the one before, as a real server's clock would
            now = self.issued = max(int(time.time() + self.clock_offset), getattr(self, 'issued', 0) + 1)
        access = fake_jwt({'exp': now + self.life, 'iat': now, 'client_id': CLIENT, 'jti': secrets.token_hex(4),
                           'https://api.openai.com/auth': {'chatgpt_account_id': 'acct-fake'}})
        rt = 'rt_fake_' + secrets.token_hex(12)
        with self.lock:
            self.valid_refresh.add(rt)
            self.valid_access.add(access)
        return access, rt

    def answer(self, body):
        if self.on_request:
            self.on_request()
        with self.lock:
            self.calls += 1
            fail = self.fail_next.pop(0) if self.fail_next else None
            if fail == 'unavailable':
                return 503, {'error': 'temporarily_unavailable'}
            if 'scope' in body or body.get('client_id') != CLIENT or body.get('grant_type') != 'refresh_token':
                return 400, {'error': 'invalid_request'}
            rt = body.get('refresh_token')
            if self.revoked or fail == 'revoked':
                return 400, {'error': 'invalid_grant'}
            if fail == 'invalid_refresh_token':
                return 400, {'error': {'code': 'invalid_refresh_token', 'type': 'invalid_request_error'}}
            if rt in self.spent:
                self.reused += 1
                return 401, {'error': {'code': 'refresh_token_reused'}}
            if rt not in self.valid_refresh:
                return 400, {'error': 'invalid_grant'}
            self.valid_refresh.discard(rt)
            self.spent.add(rt)
        access, new_rt = self.pair()
        if fail == 'drop_after':
            return None, None
        return 200, {'access_token': access, 'refresh_token': new_rt, 'id_token': fake_jwt({'sub': 'fake'})}

    def works(self, access, rt):
        """What a model call through OpenClaw would find: its access token is good, its refresh token unspent."""
        return access in self.valid_access and rt in self.valid_refresh


class FakeOpenClaw:
    """OpenClaw's auth store in a SQLite file, a Gateway that is running or paused, and a model call that works when
    the store's sign-in is a live one at the fake server."""

    SHARED = ('config_machine_state', 'state_key', 'value_json', 'updated_at_ms', 'authProfiles.store')  # 2026.11.10
    OLD = ('auth_profile_store', 'store_key', 'store_json', 'updated_at', 'primary')  # before, and an agent's own

    def __init__(self, base, oauth, with_key=True, layout=SHARED):
        self.base, self.oauth, self.running = Path(base), oauth, True
        self.pauses, self.crash_on = 0, {}
        self.boot, self.booting = 0, 0  # a slow start: how many looks after a start find the Gateway not up yet
        db_path = self.base / 'state' / 'openclaw.sqlite'
        db_path.parent.mkdir(parents=True)
        access, rt = oauth.pair()
        profiles = {'openai:default': {'type': 'oauth', 'provider': 'openai', 'access': access, 'refresh': rt,
                                       'expires': (int(time.time()) + oauth.life) * 1000, 'accountId': 'acct-fake',
                                       'idToken': fake_jwt({'sub': 'fake'}), 'email': 'someone@example.invalid'},
                    'other:default': {'type': 'token', 'provider': 'other', 'token': 'tok_fake_other'}}
        if with_key:
            profiles['anthropic:key'] = {'type': 'api_key', 'provider': 'anthropic', 'key': 'sk-fake-' + 'k' * 24}
        self.layout = layout
        table, key, value, stamp, row = layout
        store = {'version': 1, 'profiles': profiles}
        if layout == self.SHARED:  # OpenClaw 2026.11.10's id per sign-in, which a refresh keeps
            store['authorizationLifetimes'] = {'openai:default': '0f0f0f0f-1111-4222-8333-444455556666'}
        with contextlib.closing(sqlite3.connect(db_path)) as db:
            db.execute(f'CREATE TABLE {table}({key} TEXT PRIMARY KEY, {value} TEXT NOT NULL, {stamp} INTEGER NOT NULL)')
            db.execute('CREATE TABLE other(x)')
            if layout == self.SHARED:  # the machine state's other rows stay as they are
                db.execute(f'INSERT INTO {table} VALUES (?,?,?)', ('auth.sharedStore', '{"location":"state-db"}', 1))
            db.execute(f'INSERT INTO {table} VALUES (?,?,?)', (row, json.dumps(store), 1))
            db.commit()
        self.db_path = db_path
        self.config = {'openclaw_state': str(db_path), 'credential_broker_pause': ['pause'],
                       'credential_broker_resume': ['resume'], 'credential_broker_is_active': ['is-active']}
        self.side = Side(self.config, run=self.run, probe=self.probe, ready=self.ready)
        self.fail = {}  # step -> an Exception to raise there (a timeout, a sqlite error), like a real failure
        self.commands = []

    def run(self, command, **kwargs):
        self.commands.append(list(command))
        step = command[0]
        if step == 'systemctl':  # the Gateway found and driven as onboarding does
            step = {'list-unit-files': 'units', 'stop': 'pause', 'start': 'resume', 'is-active': 'is-active'}[command[2]]
        if step in self.crash_on and self.crash_on[step] is not None:
            self.crash_on[step] -= 1
            if self.crash_on[step] < 0:
                self.crash_on[step] = None
                raise Crash(step)
        if step in self.fail:
            raise self.fail.pop(step)
        if step == 'units':
            return unittest.mock.Mock(stdout='openclaw-gateway.service enabled enabled\nopenclaw-node.service disabled '
                                             'enabled\n', returncode=0)
        if step == 'pause':
            self.running, self.pauses = False, self.pauses + 1
        elif step == 'resume':
            self.running, self.booting = True, self.boot
        return unittest.mock.Mock(stdout='active\n' if self.running else 'inactive\n', returncode=0)

    def store(self):
        table, key, value, _, row = self.layout
        with contextlib.closing(sqlite3.connect(self.db_path)) as db:
            return json.loads(db.execute(f'SELECT {value} FROM {table} WHERE {key}=?', (row,)).fetchone()[0])

    def save(self, store):
        """OpenClaw (or a backup) writing its store: a document, or raw text."""
        table, key, value, _, row = self.layout
        with contextlib.closing(sqlite3.connect(self.db_path)) as db:
            db.execute(f'UPDATE {table} SET {value}=? WHERE {key}=?', (store if isinstance(store, str) else json.dumps(store), row))
            db.commit()

    def chatgpt(self):
        return self.store()['profiles']['openai:default']

    def ready(self):
        """Whether the Gateway accepts connections: a slow start (`boot`) says no that many times after each start."""
        if self.booting:
            self.booting -= 1
            return False
        return self.running

    def probe(self):
        if self.running and self.booting:  # OpenClaw's own words while its Gateway starts
            return False, 'Gateway not reachable at ws://127.0.0.1:18789 (ECONNREFUSED).'
        cred = self.chatgpt()
        return (True, None) if self.running and self.oauth.works(cred['access'], cred['refresh']) else (False, 'signed out')

    def openclaw_refreshes(self):
        """OpenClaw's own refresh of its copy (what it does near the end): spends its refresh token."""
        store = self.store()
        cred = store['profiles']['openai:default']
        status, answer = self.oauth.answer({'grant_type': 'refresh_token', 'refresh_token': cred['refresh'],
                                            'client_id': CLIENT})
        if status == 200:
            cred.update(access=answer['access_token'], refresh=answer['refresh_token'])
            self.save(store)
        return status


class Crash(BaseException):
    """A process killed at this point: nothing after it runs, no except clause in the code catches it."""


class Base(unittest.TestCase):
    LAYOUT = FakeOpenClaw.SHARED  # OpenClaw 2026.11.10's; OldLayout* run the same tests on the one before

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix='broker-test-'))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        os.chmod(self.tmp, 0o700)
        # never this computer's own OpenClaw, keyring folder or vault: a home of its own, no OpenClaw state dir
        environ = {k: v for k, v in os.environ.items() if k != 'OPENCLAW_STATE_DIR'}
        # a runtime folder as short as a real one (/run/user/<uid>): a socket's path has 104 bytes on macOS, and the
        # sign-in service's under macOS's temp folder (/var/folders/../T/broker-test-../xdg/..) took more
        runtime = Path(tempfile.mkdtemp(prefix='xdg-', dir='/tmp' if os.path.isdir('/tmp') else None))
        self.addCleanup(shutil.rmtree, runtime, True)
        environ.update(HOME=str(self.tmp / 'home'), XDG_RUNTIME_DIR=str(runtime))
        patcher = unittest.mock.patch.dict(os.environ, environ, clear=True)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.sqlite((3, 53, 4))  # whatever this computer has
        self.oauth = FakeOAuth()
        self.addCleanup(self.oauth.close)
        self.openclaw = FakeOpenClaw(self.tmp / 'openclaw', self.oauth, layout=self.LAYOUT)
        self.clock = [time.time()]
        self.lines = []
        self.broker = self.make()

    def sqlite(self, version):
        patcher = unittest.mock.patch.object(openclaw_side, 'SQLITE', version)
        patcher.start()
        self.addCleanup(patcher.stop)

    def make(self, exchange=None, gate=None, on_rotated='sync'):
        vault = Vault(self.tmp / 'vault', key_source=FileKey(self.key_path), now=lambda: self.clock[0])
        exchange = exchange or functools.partial(refresh.exchange, url=self.oauth.url)
        broker = Broker(vault, now=lambda: self.clock[0], exchange=exchange, rotation_gate=gate, say=self.lines.append,
                        peer=handover.peer(self.openclaw.side))
        broker.on_rotated = handover.sync(broker, self.openclaw.side) if on_rotated == 'sync' else on_rotated
        broker.housekeeping = lambda: handover.recover_if_abandoned(broker, self.openclaw.side)
        return broker.load()

    @property
    def key_path(self):
        return self.tmp / 'keys' / 'credential-broker.key'  # apart from the vault's folder, as key_file()

    def prove(self, record):
        return refresh.probe(record, self.openclaw.side.chatgpt_model().partition('/')[2], url=self.oauth.model_url)

    def take_over(self):
        self.assertEqual(handover.take_over(self.broker, self.openclaw.side, self.prove, now=lambda: self.clock[0]),
                         'done')

    def record(self, broker=None):
        broker = broker or self.broker
        with broker.vault.locked():
            return broker.vault.read()['credentials'].get(CHATGPT)

    def doc(self):
        with self.broker.vault.locked():
            return self.broker.vault.read()

    def assert_signed_in(self):
        """OpenClaw answers from its own store and nobody spent a token twice."""
        self.assertEqual(self.openclaw.probe(), (True, None))
        self.assertEqual(self.oauth.reused, 0)


class RefreshTest(Base):
    def test_rotation_writes_the_new_pair_before_serving_and_hands_it_on(self):
        self.take_over()
        before = self.record()
        self.clock[0] += 6 * DAY  # past half the access token's life
        self.assertTrue(refresh.due(before, self.clock[0]))
        self.assertEqual(self.broker.refresh(CHATGPT), 'rotated')
        after = self.record()
        self.assertNotEqual(after['refresh_token'], before['refresh_token'])
        self.assertEqual(after['generation'], 1)
        self.assertNotIn('pending', after)
        self.assertEqual(self.openclaw.chatgpt()['refresh'], after['refresh_token'])  # OpenClaw's copy followed
        self.assertIsNone(after['openclaw_behind'])
        self.assertEqual(self.openclaw.chatgpt()['email'], 'someone@example.invalid')  # other fields stay
        self.assertTrue(self.openclaw.running)
        self.assert_signed_in()
        self.assertEqual(self.broker.refresh(CHATGPT), 'not_due')

    def test_request_never_carries_a_scope_and_keeps_the_client_id(self):
        sent = []
        record = {'refresh_token': 'rt_fake_x', 'client_id': CLIENT}

        class Answer(io.BytesIO):
            headers = {}

            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

        def opener(request, timeout):
            sent.append(json.loads(request.data))
            return Answer(json.dumps({'access_token': fake_jwt({'exp': 2}), 'refresh_token': 'rt_fake_y'}).encode())
        refresh.exchange(record, opener=opener)
        self.assertEqual(sent, [{'grant_type': 'refresh_token', 'refresh_token': 'rt_fake_x', 'client_id': CLIENT}])

    def test_idle_sign_in_is_refreshed_before_it_lapses(self):
        oauth = FakeOAuth(life=60 * DAY)
        self.addCleanup(oauth.close)
        access, rt = oauth.pair()
        record = refresh.record_from_tokens(access, rt, now=self.clock[0])
        self.assertFalse(refresh.due(record, self.clock[0] + 6 * DAY))
        self.assertTrue(refresh.due(record, self.clock[0] + refresh.IDLE))
        self.assertLessEqual(refresh.next_due(record, self.clock[0]), refresh.IDLE)

    def test_crash_before_the_request_left_is_resumed_with_the_same_token(self):
        self.take_over()
        self.clock[0] += 6 * DAY

        def crash(record, now):
            raise Crash('killed before sending')
        broker = self.make(exchange=crash)
        with self.assertRaises(Crash):
            broker.refresh(CHATGPT)
        self.assertIn('pending', self.record())  # the mark is on disk, no secret in it
        broker = self.make()  # the next start
        self.assertEqual(broker.refresh(CHATGPT), 'rotated')
        self.assertIn('resumed_after_crash', [e['kind'] for e in self.doc()['events']])
        self.assert_signed_in()

    def test_crash_after_the_new_pair_is_on_disk_is_caught_up_at_the_next_start(self):
        self.take_over()
        self.clock[0] += 6 * DAY

        def killed(name, record):
            raise Crash('killed before handing on')
        broker = self.make(on_rotated=killed)
        with self.assertRaises(Crash):
            broker.refresh(CHATGPT)
        self.assertTrue(self.record()['openclaw_behind'])  # OpenClaw's copy is known to lag
        self.assertNotEqual(self.openclaw.chatgpt()['refresh'], self.record()['refresh_token'])
        broker = self.make()
        broker.tick()
        self.assertIsNone(self.record()['openclaw_behind'])
        self.assertEqual(self.openclaw.chatgpt()['refresh'], self.record()['refresh_token'])
        self.assert_signed_in()

    def test_two_refreshers_never_spend_a_token_twice(self):
        self.take_over()
        brokers = [self.make() for _ in range(4)]  # as four processes: each its own lock handle
        outcomes = []

        def go(b):
            for _ in range(3):
                outcomes.append(b.refresh(CHATGPT, force=True))
        threads = [threading.Thread(target=go, args=(b,)) for b in brokers]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(30)
        self.assertEqual(outcomes.count('rotated'), 12)
        self.assertEqual(self.record()['generation'], 12)
        self.assertEqual(self.oauth.reused, 0)
        self.broker.tick()  # pairs handed on side by side can miss each other: the next look catches up
        self.assert_signed_in()

    def test_an_older_pair_that_arrives_late_leaves_the_copy_marked_behind(self):
        self.take_over()
        other, hand_on = self.make(), self.broker.on_rotated

        def busy(name, record):
            raise OpenClawError('work runs on OpenClaw')
        other.on_rotated = busy

        def meanwhile(name, record):
            hand_on(name, record)  # OpenClaw has the first pair; before that is noted, two newer ones can't go there
            self.assertEqual([other.refresh(CHATGPT, force=True) for _ in range(2)], ['rotated'] * 2)
        self.broker.on_rotated = meanwhile
        self.assertEqual(self.broker.refresh(CHATGPT, force=True), 'rotated')
        self.assertEqual(self.record()['generation'], 3)
        self.assertTrue(self.record()['openclaw_behind'])
        self.assertEqual(self.openclaw.probe(), (False, 'signed out'))
        self.broker.on_rotated = hand_on
        self.broker.tick()
        self.assertIsNone(self.record()['openclaw_behind'])
        self.assert_signed_in()

    def test_revocation_says_sign_in_again_and_stops_trying(self):
        alerts = []
        self.take_over()
        self.broker.alert = lambda *a: alerts.append(a)
        self.oauth.revoked = True
        self.clock[0] += 6 * DAY
        self.assertEqual(self.broker.refresh(CHATGPT), 'revoked')
        status = self.broker.status()['credentials'][CHATGPT]
        self.assertFalse(status['signed_in'])
        self.assertIn('Sign in again', status['line'])
        self.assertEqual(alerts[0][:2], ('signed_out', CHATGPT))
        calls = self.oauth.calls
        self.assertEqual(self.broker.refresh(CHATGPT), 'not_due')
        self.assertEqual(self.oauth.calls, calls)  # a dead grant is never sent again
        token = self.broker.add_caller('runner', [CHATGPT])
        with self.assertRaisesRegex(Refused, 'signed_out'):
            self.broker.get(token, CHATGPT)

    def test_invalid_refresh_token_is_a_signout_even_on_http_400(self):
        self.take_over()
        self.oauth.fail_next.append('invalid_refresh_token')
        self.clock[0] += 6 * DAY
        self.assertEqual(self.broker.refresh(CHATGPT), 'revoked')
        status = self.broker.status()['credentials'][CHATGPT]
        self.assertFalse(status['signed_in'])
        self.assertEqual(status['last_error']['code'], 'invalid_refresh_token')
        calls = self.oauth.calls
        self.assertEqual(self.broker.refresh(CHATGPT, force=True), 'not_due')
        self.assertEqual(self.oauth.calls, calls)

    def test_no_network_keeps_the_token_and_backs_off(self):
        self.take_over()
        kept = self.record()['refresh_token']
        closed = socket.socket()
        closed.bind(('127.0.0.1', 0))
        port = closed.getsockname()[1]
        closed.close()
        offline = self.make(exchange=functools.partial(refresh.exchange, url=f'http://127.0.0.1:{port}/oauth/token'))
        self.clock[0] += 6 * DAY
        waits = []
        for _ in range(4):
            self.assertEqual(offline.refresh(CHATGPT), 'retry')
            record = self.record()
            waits.append(record['retry_at'] - self.clock[0])
            self.assertEqual(record['refresh_token'], kept)
            self.assertEqual(offline.refresh(CHATGPT), 'not_due')  # waits for retry_at
            self.clock[0] = record['retry_at']
        self.assertTrue(all(b > a for a, b in zip(waits, waits[1:])))
        self.assertEqual(self.record()['state'], 'ok')
        self.oauth.fail_next = ['unavailable']  # back, with one more 503
        self.assertEqual(self.broker.refresh(CHATGPT), 'retry')
        self.clock[0] = self.record()['retry_at']
        self.assertEqual(self.broker.refresh(CHATGPT), 'rotated')
        self.assertEqual(self.record()['failures'], 0)
        self.assert_signed_in()

    def test_wrong_local_clock_is_corrected_from_the_server(self):
        self.oauth.clock_offset = 3 * DAY  # the server (and its tokens) are 3 days ahead of this computer
        self.take_over()
        self.assertEqual(self.broker.refresh(CHATGPT, force=True), 'rotated')
        self.assertAlmostEqual(self.doc()['skew'], 3 * DAY, delta=5)
        record = self.record()
        self.assertFalse(refresh.due(record, self.clock[0], self.doc()['skew']))
        self.assertTrue(refresh.due(record, self.clock[0] + 5.5 * DAY, self.doc()['skew']))
        token = self.broker.add_caller('runner', [CHATGPT])
        served = self.broker.get(token, CHATGPT)
        self.assertAlmostEqual(served['expires_at'], record['expires_at'] - 3 * DAY, delta=5)  # in local time
        self.assertEqual(refresh.server_skew({'Date': email.utils.formatdate(self.clock[0] + 10, usegmt=True)},
                                             self.clock[0]), 0)  # small differences are network time

    def test_rotation_waits_for_the_window_unless_urgent(self):
        self.take_over()
        gated = self.make(gate=lambda name, record: False)
        self.clock[0] += 6 * DAY
        self.assertEqual(gated.refresh(CHATGPT), 'waiting')
        self.assertEqual(self.openclaw.pauses, 1)  # only the take-over paused it
        self.clock[0] += 3.5 * DAY  # less than a day left
        self.assertEqual(gated.refresh(CHATGPT), 'rotated')
        self.assert_signed_in()

    def test_window_wraps_past_midnight(self):
        import datetime as dt
        config = {'credential_broker_window': '23:00-01:00'}
        self.assertTrue(cli.in_window(config, dt.datetime(2026, 1, 1, 0, 30)))
        self.assertTrue(cli.in_window(config, dt.datetime(2026, 1, 1, 23, 0)))
        self.assertFalse(cli.in_window(config, dt.datetime(2026, 1, 1, 1, 0)))
        self.assertTrue(cli.in_window({}, dt.datetime(2026, 1, 1, 4, 0)))


class ServingTest(Base):
    def test_many_callers_at_once_each_within_its_scopes(self):
        self.take_over()
        runner = self.broker.add_caller('runner', [CHATGPT])
        keys = self.broker.add_caller('keys-only', ['key:anthropic:anthropic:key'])
        path = self.tmp / 'run' / 'broker.sock'
        server, _ = serve(self.broker, path)
        self.addCleanup(lambda: (self.broker.stop.set(), self.broker.wake.set(), server.shutdown(), server.server_close()))
        self.assertEqual(stat.S_IMODE(os.stat(path.parent).st_mode), 0o700)
        self.assertEqual(stat.S_IMODE(os.stat(path).st_mode), 0o600)
        errors, served = [], []

        def caller(token, name, expect):
            client = Client(token, path)
            try:
                for _ in range(50):
                    try:
                        got = client.get(name)
                        served.append(got['kind'])
                        if expect:
                            errors.append('served past its scope')
                    except Refused as refused:
                        if str(refused) != expect:
                            errors.append(str(refused))
            finally:
                client.close()
        threads = [threading.Thread(target=caller, args=a) for a in
                   [(runner, CHATGPT, None)] * 8 + [(keys, 'key:anthropic:anthropic:key', None)] * 4
                   + [(keys, CHATGPT, 'forbidden')] * 2 + [('not-a-token', CHATGPT, 'unauthorized')] * 2]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(30)
        self.assertEqual(errors, [])
        self.assertEqual(served.count('oauth'), 400)
        self.assertEqual(served.count('api_key'), 200)
        lines = self.broker.vault.audit_lines()
        self.assertEqual(len(lines), 800)
        self.assertEqual({line['outcome'] for line in lines}, {'served', 'forbidden', 'unauthorized'})
        audit = (self.tmp / 'vault' / 'audit.log').read_text()
        for value in (self.record()['access_token'], self.record()['refresh_token'], runner, 'sk-fake-'):
            self.assertNotIn(value, audit)

    def test_serving_broker_sees_a_move_another_process_made(self):
        serving = self.make()
        runner = serving.add_caller('runner', [CHATGPT])
        thread = threading.Thread(target=serving.run, kwargs={'step': 0.05}, daemon=True)
        thread.start()
        self.addCleanup(lambda: (serving.stop.set(), serving.wake.set(), thread.join(5)))
        self.take_over()  # another process: self.broker
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline:
            with contextlib.suppress(Refused):
                if serving.get(runner, CHATGPT)['access_token'] == self.record()['access_token']:
                    break
            time.sleep(0.02)
        self.assertEqual(serving.get(runner, CHATGPT)['access_token'], self.record()['access_token'])

    def test_another_account_is_turned_away(self):
        runner = self.broker.add_caller('runner', [CHATGPT])
        path = self.tmp / 'run' / 'broker.sock'
        server, _ = serve(self.broker, path)
        self.addCleanup(lambda: (self.broker.stop.set(), self.broker.wake.set(), server.shutdown(), server.server_close()))
        with unittest.mock.patch.object(broker_mod, 'peer_uid', return_value=os.getuid() + 1):
            with self.assertRaisesRegex(Refused, 'unavailable'):
                Client(runner, path, timeout=2).status()
        client = Client(runner, path)
        self.addCleanup(client.close)
        self.assertEqual(client.status()['owner'], 'openclaw')

    @unittest.skipUnless(hasattr(socket, 'SO_PEERCRED'), "Linux's ucred carries the peer's process; macOS's xucred has none")
    def test_the_peer_check_reads_the_process_that_connected_not_its_own(self):
        """The account the check compares is the connecting process's own: the same ucred it reads carries that
        process's id, another than the broker's. No second account needed to see it reads the other end."""
        self.broker.add_caller('runner', [CHATGPT])
        path = self.tmp / 'run' / 'broker.sock'
        server, _ = serve(self.broker, path)
        self.addCleanup(lambda: (self.broker.stop.set(), self.broker.wake.set(), server.shutdown(), server.server_close()))
        real, read, done = broker_mod.peer_uid, [], threading.Event()

        class Seen:  # the connection the handler checks, recording what the kernel answered
            def __init__(self, sock):
                self.sock = sock

            def getsockopt(self, *args):
                answer = self.sock.getsockopt(*args)
                read.append((args[:2], answer))
                return answer

        def spied(sock):
            try:
                got.append(real(Seen(sock)))
                return got[-1]
            finally:
                done.set()
        got = []
        with unittest.mock.patch.object(broker_mod, 'peer_uid', spied):
            child = subprocess.run([sys.executable, '-I', '-c', 'import socket,sys,os;s=socket.socket(socket.AF_UNIX);'
                                    's.connect(sys.argv[1]);print(os.getpid())', str(path)],
                                   capture_output=True, text=True, timeout=30, check=True)
            self.assertTrue(done.wait(10))
        self.assertEqual([r[0] for r in read], [(socket.SOL_SOCKET, socket.SO_PEERCRED)])
        pid, uid, _ = struct.unpack('3i', read[0][1])
        self.assertEqual(pid, int(child.stdout))
        self.assertNotEqual(pid, os.getpid())
        self.assertEqual(uid, os.getuid())
        self.assertEqual(got, [os.getuid()], 'the account field of that ucred, not its process id')

    def test_the_peer_check_reads_the_account_on_linux_and_macos(self):
        """Linux has SO_PEERCRED (struct ucred), macOS LOCAL_PEERCRED (struct xucred) at level 0 and no SO_PEERCRED:
        each gives the connecting account; a system with neither, or an xucred of another version, turns it away."""
        left, right = socket.socketpair(socket.AF_UNIX, socket.SOCK_STREAM)
        self.addCleanup(left.close)
        self.addCleanup(right.close)
        if hasattr(socket, 'SO_PEERCRED') or hasattr(socket, 'LOCAL_PEERCRED'):
            self.assertEqual(broker_mod.peer_uid(left), os.getuid())  # this system's own, for real

        class Mac:
            def __init__(self, version=0):
                self.version, self.asked = version, []

            def getsockopt(self, level, option, size):
                self.asked.append((level, option, size))
                return struct.pack('IIh16I', self.version, 501, 1, 20, *[0] * 15)
        mac_socket = types.SimpleNamespace(SOL_SOCKET=0xffff, LOCAL_PEERCRED=1)
        with unittest.mock.patch.object(broker_mod, 'socket', mac_socket):
            mac = Mac()
            self.assertEqual(broker_mod.peer_uid(mac), 501)
            self.assertEqual(mac.asked, [(0, 1, 76)])
            self.assertIsNone(broker_mod.peer_uid(Mac(version=1)))
        with unittest.mock.patch.object(broker_mod, 'socket', types.SimpleNamespace(SOL_SOCKET=1)):
            self.assertIsNone(broker_mod.peer_uid(Mac()))

    def test_nothing_secret_on_disk_in_the_clear_or_in_status(self):
        self.take_over()
        record = self.record()
        base = self.tmp / 'vault'
        for path in base.iterdir():
            if path.is_file():
                self.assertEqual(stat.S_IMODE(path.stat().st_mode), 0o600, path.name)
                data = path.read_bytes()
                for value in (record['access_token'], record['refresh_token'], 'sk-fake-'):
                    self.assertNotIn(value.encode(), data, path.name)
        status = json.dumps(self.broker.status())
        self.assertNotIn(record['refresh_token'], status)
        self.assertNotIn(record['access_token'], status)
        os.chmod(base / 'vault.sealed', 0o644)
        with self.assertRaises(VaultError):
            self.broker.vault.read()

    def test_a_changed_vault_never_opens(self):
        self.take_over()
        path = self.tmp / 'vault' / 'vault.sealed'
        data = bytearray(path.read_bytes())
        data[-5] ^= 1
        path.write_bytes(bytes(data))
        with self.assertRaisesRegex(VaultError, 'did not open'):
            self.broker.vault.read()

    def test_errors_are_redacted(self):
        self.take_over()
        record = self.record()

        def fails(name, rec):
            raise OSError(f'could not write {rec["refresh_token"]} and {rec["access_token"]}')
        self.broker.on_rotated = fails
        self.clock[0] += 6 * DAY
        self.broker.refresh(CHATGPT)
        said = '\n'.join(self.lines)
        self.assertIn('handing chatgpt on failed', said)
        for value in (record['refresh_token'], self.record()['refresh_token'], self.record()['access_token']):
            self.assertNotIn(value, said)
        self.assertNotIn('rt_fake_', redact('token rt_fake_abcdef123456 here', ['rt_fake_abcdef123456']))

    def test_exec_resolver_gives_api_keys_only(self):
        self.take_over()
        token = self.broker.add_caller('openclaw', [CHATGPT, 'key:anthropic:anthropic:key'])
        path = self.tmp / 'run' / 'broker.sock'
        server, _ = serve(self.broker, path)
        self.addCleanup(lambda: (self.broker.stop.set(), self.broker.wake.set(), server.shutdown(), server.server_close()))
        out = io.StringIO()
        cli.exec_resolver(token, io.StringIO(json.dumps({'protocolVersion': 1, 'provider': 'machine',
                                                         'ids': [CHATGPT, 'key:anthropic:anthropic:key', 'nope']})),
                          out, path)
        self.assertEqual(json.loads(out.getvalue()), {'protocolVersion': 1,
                                                      'values': {'key:anthropic:anthropic:key': 'sk-fake-' + 'k' * 24}})

    def test_flag_is_off_by_default(self):
        self.assertFalse(enabled({}))
        self.assertFalse(enabled({'credential_broker': 'yes'}))
        self.assertTrue(enabled({'credential_broker': True}))
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(cli.main(['take-over'], config={}), 2)
            self.assertEqual(cli.main(['serve'], config={}), 0)  # an installed unit stays quietly inactive


class HandoverTest(Base):
    def test_forward_back_forward_never_signs_anyone_out(self):
        original = self.openclaw.chatgpt()['refresh']
        self.take_over()
        self.assertEqual(handover.owner(self.broker), 'broker')
        self.assertEqual(self.openclaw.chatgpt()['refresh'], original)  # OpenClaw's store untouched by the move
        self.assertIn('key:anthropic:anthropic:key', self.doc()['credentials'])
        self.assertEqual(handover.take_over(self.broker, self.openclaw.side, self.prove), 'already')
        for _ in range(3):  # the broker rotates a few times; OpenClaw's copy follows
            self.clock[0] += 6 * DAY
            self.assertEqual(self.broker.refresh(CHATGPT), 'rotated')
        live = self.record()['refresh_token']
        self.assertEqual(handover.hand_back(self.broker, self.openclaw.side), 'done')
        self.assertEqual(handover.owner(self.broker), 'openclaw')
        self.assertEqual(self.openclaw.chatgpt()['refresh'], live)
        self.assertIsNone(self.record())  # the broker forgot it: it can never refresh it again
        self.assertEqual(self.broker.refresh(CHATGPT), 'not_due')
        self.assertEqual(handover.hand_back(self.broker, self.openclaw.side), 'already')
        self.assert_signed_in()
        self.assertEqual(self.openclaw.openclaw_refreshes(), 200)  # OpenClaw refreshes on its own again, fine
        self.take_over()  # and forward again, from OpenClaw's newest pair
        self.assertEqual(self.record()['refresh_token'], self.openclaw.chatgpt()['refresh'])
        self.clock[0] += 6 * DAY
        self.assertEqual(self.broker.refresh(CHATGPT), 'rotated')
        self.assert_signed_in()

    def test_hand_back_with_openclaws_copy_behind(self):
        self.take_over()
        self.broker.on_rotated = None  # copies lost: two rotations OpenClaw never got
        for _ in range(2):
            self.clock[0] += 6 * DAY
            self.broker.refresh(CHATGPT)
        self.broker.on_rotated = handover.sync(self.broker, self.openclaw.side)
        self.assertEqual(handover.hand_back(self.broker, self.openclaw.side), 'done')
        self.assert_signed_in()

    def test_hand_back_refuses_to_overwrite_a_pair_it_does_not_know(self):
        self.take_over()
        self.openclaw.openclaw_refreshes()
        stranger = self.openclaw.store()
        stranger['profiles']['openai:default']['refresh'] = 'rt_fake_unknown'  # changed under the service's feet
        self.broker.peer = None  # and not one it may adopt
        self.openclaw.save(stranger)
        with self.assertRaises(handover.HandoverError):
            handover.hand_back(self.broker, self.openclaw.side)
        self.assertEqual(self.openclaw.chatgpt()['refresh'], 'rt_fake_unknown')  # never overwritten
        self.assertEqual(handover.owner(self.broker), 'broker')  # rolled back: nothing changed
        self.assertIsNone(self.doc().get('handover'))
        self.assertTrue(self.openclaw.running)

    def test_hand_back_after_openclaw_refreshed_hands_back_its_pair(self):
        self.take_over()
        self.assertEqual(self.openclaw.openclaw_refreshes(), 200)
        self.assertEqual(handover.hand_back(self.broker, self.openclaw.side), 'done')
        self.assert_signed_in()

    def test_failed_model_call_rolls_the_move_back(self):
        self.openclaw.side._probe = lambda: (False, 'no answer')
        with self.assertRaises(handover.HandoverError):
            handover.take_over(self.broker, self.openclaw.side, self.prove)
        self.assertEqual(handover.owner(self.broker), 'openclaw')
        self.assertIsNone(self.record())
        self.assertTrue(self.openclaw.running)
        self.openclaw.side._probe = self.openclaw.probe
        self.take_over()
        self.openclaw.side._probe = lambda: (False, 'no answer')
        with self.assertRaises(handover.HandoverError):
            handover.hand_back(self.broker, self.openclaw.side)
        self.assertEqual(handover.owner(self.broker), 'broker')  # the broker keeps refreshing
        self.assertIsNotNone(self.record())
        self.assertEqual(self.openclaw.chatgpt()['refresh'], self.record()['refresh_token'])  # copy is the same pair
        self.openclaw.side._probe = self.openclaw.probe
        self.assert_signed_in()

    def test_mid_refresh_store_is_refused(self):
        store = self.openclaw.store()
        store['profiles']['openai:default'] = {'type': 'oauth', 'provider': 'openai', 'refreshing': True}
        self.openclaw.save(store)
        with self.assertRaisesRegex(handover.HandoverError, 'mid-refresh'):
            handover.take_over(self.broker, self.openclaw.side, self.prove)
        self.assertEqual(handover.owner(self.broker), 'openclaw')

    def crash_each_step(self, move, steps):
        """Kill the move at each of `steps` in turn; after each, the store still answers, and running the move again
        finishes it."""
        for step, nth in steps:
            with self.subTest(step=step, nth=nth):
                self.openclaw.crash_on = {step: nth}
                with self.assertRaises(Crash):
                    move()
                self.assertIsNotNone(self.doc().get('handover'))  # the mark is left
                cred = self.openclaw.chatgpt()
                self.assertTrue(self.oauth.works(cred['access'], cred['refresh']), 'OpenClaw\'s store must stay live')
                handover.recover(self.broker, self.openclaw.side, 'test')
                self.assertTrue(self.openclaw.running)
                self.assert_signed_in()
                yield

    def test_crash_at_every_step_of_both_moves(self):
        steps = [('pause', 0), ('is-active', 0), ('resume', 0)]
        for _ in self.crash_each_step(lambda: handover.take_over(self.broker, self.openclaw.side, self.prove), steps):
            self.assertEqual(handover.owner(self.broker), 'openclaw')
            self.assertIsNone(self.record())
        self.take_over()
        self.clock[0] += 6 * DAY
        self.broker.refresh(CHATGPT)
        for _ in self.crash_each_step(lambda: handover.hand_back(self.broker, self.openclaw.side), steps):
            self.assertEqual(handover.owner(self.broker), 'broker')
        # a crash between writing OpenClaw's store and finishing: the write is kept, the move is simply run again
        with unittest.mock.patch.object(handover, '_finish', side_effect=Crash('after the write')):
            with self.assertRaises(Crash):
                handover.hand_back(self.broker, self.openclaw.side)
        self.assertEqual(self.openclaw.chatgpt()['refresh'], self.record()['refresh_token'])
        self.assertEqual(handover.hand_back(self.broker, self.openclaw.side), 'done')  # recover, then the move again
        self.assert_signed_in()
        self.take_over()  # and forward once more
        self.assert_signed_in()

    def test_crash_mid_take_over_then_the_broker_starts(self):
        self.openclaw.crash_on = {'resume': 0}
        with self.assertRaises(Crash):
            handover.take_over(self.broker, self.openclaw.side, self.prove)
        # as a killed process leaves it (Crash still ran the finally blocks here): stopped, and the mark saying so
        self.openclaw.running = False
        handover._write_mark(self.broker, 'stopping')
        broker = self.make()
        self.assertEqual(handover.recover(broker, self.openclaw.side, 'broker start'), 'forward')
        self.assertTrue(self.openclaw.running)
        self.assertEqual(broker.refresh(CHATGPT, force=True), 'not_due')  # nothing to refresh: OpenClaw owns it
        self.assert_signed_in()

    def test_rotation_during_the_move_back(self):
        self.take_over()
        self.clock[0] += 6 * DAY
        entered, release = threading.Event(), threading.Event()

        def slow():
            entered.set()
            release.wait(10)
        self.oauth.on_request = slow
        rotating = threading.Thread(target=self.broker.refresh, args=(CHATGPT,))
        rotating.start()
        self.assertTrue(entered.wait(10))
        result = []
        mover = threading.Thread(target=lambda: result.append(handover.hand_back(self.make(), self.openclaw.side)))
        mover.start()
        time.sleep(0.2)
        self.assertEqual(result, [])  # the move waits for the refresh that is under way (the vault lock)
        release.set()
        rotating.join(10)
        mover.join(10)
        self.oauth.on_request = None
        self.assertEqual(result, ['done'])
        self.assertEqual(handover.owner(self.broker), 'openclaw')
        self.assertEqual(self.oauth.calls, 1)
        self.assert_signed_in()  # OpenClaw got the pair the rotation made

    def test_flag_off_without_hand_back_adopts_openclaws_pair(self):
        self.take_over()
        self.assertIsNone(handover.reconcile(self.broker, self.openclaw.side))  # the copy is one it knows
        self.assertEqual(self.openclaw.openclaw_refreshes(), 200)  # the service was off; OpenClaw refreshed itself
        self.assertEqual(handover.reconcile(self.broker, self.openclaw.side), 'adopted')
        self.assertEqual(handover.owner(self.broker), 'broker')
        self.assertEqual(self.record()['refresh_token'], self.openclaw.chatgpt()['refresh'])
        self.assertEqual(self.broker.alerts[-1]['kind'], 'openclaw_refreshed')
        self.assertEqual(self.broker.refresh(CHATGPT, force=True), 'rotated')  # and refreshes on from it
        self.assert_signed_in()

    def test_no_refresh_while_a_move_is_marked(self):
        self.take_over()
        handover._mark(self.broker, 'back', 'started')
        self.clock[0] += 9.5 * DAY
        self.assertEqual(self.broker.refresh(CHATGPT), 'not_owner')
        handover.recover(self.broker, self.openclaw.side)
        self.assertEqual(self.broker.refresh(CHATGPT), 'rotated')

    def test_lost_answer_after_the_server_rotated(self):
        """The one case nobody can save: OpenAI rotated but the answer never arrived. The same token is tried again
        once, OpenAI says it was used, and it is a clear "sign in again", never a silent loop."""
        self.take_over()
        self.clock[0] += 6 * DAY
        self.oauth.fail_next = ['drop_after']
        self.assertEqual(self.broker.refresh(CHATGPT), 'retry')
        self.clock[0] = self.record()['retry_at']
        self.assertEqual(self.broker.refresh(CHATGPT), 'revoked')
        self.assertIn('Sign in again', self.broker.status()['credentials'][CHATGPT]['line'])


class VaultTest(Base):
    def test_write_keeps_a_vault_at_every_moment(self):
        self.take_over()
        real = os.replace
        seen = []

        def watch(src, dst):
            seen.append((self.tmp / 'vault' / 'vault.sealed').exists())
            return real(src, dst)
        with unittest.mock.patch.object(os, 'replace', watch):
            self.broker.remove_caller('nobody')
        self.assertTrue(all(seen))
        self.assertEqual(self.broker.vault.read()['owner'], 'broker')

    def test_side_refuses_two_chatgpt_sign_ins(self):
        store = self.openclaw.store()
        store['profiles']['openai:second'] = dict(store['profiles']['openai:default'])
        self.openclaw.save(store)
        with self.assertRaises(OpenClawError):
            self.openclaw.side.read_chatgpt()

    def test_with_two_chatgpt_sign_ins_the_one_openclaw_json_names(self):
        """OpenClaw keeps an older sign-in in its store (a second setup); openclaw.json's auth.profiles names the one in
        use. That one moves; the other stays OpenClaw's own, untouched."""
        store = self.openclaw.store()
        second = dict(store['profiles']['openai:default'], access='access-fake-second', refresh='rt_fake_second')
        store['profiles']['openai:second'] = second
        self.openclaw.save(store)
        (self.openclaw.base / 'openclaw.json').write_text(json.dumps(
            {'auth': {'profiles': {'openai:default': {'provider': 'openai', 'mode': 'oauth'}}}}))
        self.assertEqual(self.openclaw.side.read_chatgpt()['profile'], 'openai:default')
        before = self.openclaw.chatgpt()['refresh']
        self.take_over()
        self.clock[0] += 6 * DAY
        self.assertEqual(self.broker.refresh(CHATGPT), 'rotated')
        self.assertNotEqual(self.openclaw.chatgpt()['refresh'], before)  # the new pair went to the named one
        self.assertEqual(self.openclaw.store()['profiles']['openai:second'], second)
        (self.openclaw.base / 'openclaw.json').write_text(json.dumps(
            {'auth': {'profiles': {'openai:default': {'provider': 'openai'}, 'openai:second': {'provider': 'openai'}}}}))
        with self.assertRaisesRegex(OpenClawError, 'more than one'):  # two named: never a guess
            self.openclaw.side.read_chatgpt()

    def test_a_write_changes_only_the_token_fields(self):
        """Everything else in the document (2026.11.10's authorizationLifetimes too: OpenClaw keeps it across its own
        refreshes) and the database's other rows stay as they were."""
        def rest():
            with contextlib.closing(sqlite3.connect(self.openclaw.db_path)) as db:
                table, key = self.openclaw.layout[:2]
                rows = db.execute(f'SELECT * FROM {table} WHERE {key}!=?', (self.openclaw.layout[4],)).fetchall()
            store = self.openclaw.store()
            store['profiles']['openai:default'] = {k: v for k, v in store['profiles']['openai:default'].items()
                                                   if k not in TOKEN_FIELDS}
            return rows, store
        before = rest()
        self.take_over()
        self.clock[0] += 6 * DAY
        self.assertEqual(self.broker.refresh(CHATGPT), 'rotated')
        self.assertEqual(rest(), before)
        if self.LAYOUT == FakeOpenClaw.SHARED:
            self.assertIn('authorizationLifetimes', before[1])


class ReviewTest(Base):
    """The security review's findings, each a case that went wrong before the fix."""

    def set_chatgpt(self, **fields):
        store = self.openclaw.store()
        store['profiles']['openai:default'].update(fields)
        self.openclaw.save(store)

    def assert_rolled_back(self, move=None):
        move = move or (lambda: handover.take_over(self.broker, self.openclaw.side, self.prove))
        with self.assertRaises(handover.HandoverError):
            move()
        self.assertTrue(self.openclaw.running)  # the Gateway runs again, whatever failed
        self.assertIsNone(self.doc().get('handover'))
        self.assertFalse((self.tmp / 'vault' / handover.PAUSED_MARK).exists())

    # HIGH 1: every failure during a move rolls back and resumes the Gateway
    def test_unreadable_store_during_a_move_rolls_back(self):
        self.openclaw.save('{not json')
        self.assert_rolled_back()
        self.assertEqual(handover.owner(self.broker), 'openclaw')

    def test_database_error_during_a_move_rolls_back(self):
        with unittest.mock.patch.object(Side, 'read_api_keys', side_effect=sqlite3.DatabaseError('disk I/O error')):
            self.assert_rolled_back()
        self.assertIsNone(self.record())
        self.take_over()
        with unittest.mock.patch.object(Side, 'read_chatgpt', side_effect=sqlite3.OperationalError('locked')):
            self.assert_rolled_back(lambda: handover.hand_back(self.broker, self.openclaw.side))
        self.assertEqual(handover.owner(self.broker), 'broker')
        self.assert_signed_in()

    def test_resume_timeout_still_ends_with_the_gateway_running(self):
        import subprocess
        self.openclaw.fail['resume'] = subprocess.TimeoutExpired('systemctl', 120)
        with unittest.mock.patch.object(handover, 'RESUME_GAP', 0):  # a start that times out is tried again at once
            self.take_over()
        self.assertTrue(self.openclaw.running)
        self.assertFalse((self.tmp / 'vault' / handover.PAUSED_MARK).exists())
        self.assert_signed_in()

    def test_none_refresh_in_openclaws_store_rolls_back(self):
        self.set_chatgpt(refresh=None)
        self.assert_rolled_back()
        self.assertEqual(handover.owner(self.broker), 'openclaw')

    def test_access_token_that_is_not_a_jwt_moves_with_openclaws_expiry(self):
        opaque = 'opaque_fake_' + secrets.token_hex(8)
        self.oauth.valid_access.add(opaque)
        ends = int(time.time()) + 3 * DAY
        self.set_chatgpt(access=opaque, expires=ends * 1000)
        self.take_over()
        self.assertEqual(self.record()['expires_at'], ends)
        self.assertTrue(self.openclaw.running)

    def test_running_broker_rolls_back_a_move_whose_process_died(self):
        handover._mark(self.broker, 'forward', 'paused')
        (self.tmp / 'vault' / handover.PAUSED_MARK).touch(mode=0o600)
        self.openclaw.running = False  # paused by a process that was killed
        self.broker.tick()
        self.assertTrue(self.openclaw.running)
        self.assertIsNone(self.doc().get('handover'))
        self.assertIn('handover_rolled_back', [e['kind'] for e in self.doc()['events']])

    # HIGH 2: the new pair is never lost after the exchange
    def test_answer_without_exp_rotates_with_an_early_refresh(self):
        self.take_over()
        new_rt = 'rt_fake_' + secrets.token_hex(8)

        def opaque(record, now):
            return json.dumps({'access_token': 'opaque_fake_access', 'refresh_token': new_rt}), 0
        broker = self.make(exchange=opaque, on_rotated=None)
        self.assertEqual(broker.refresh(CHATGPT, force=True), 'rotated')
        record = self.record()
        self.assertEqual(record['refresh_token'], new_rt)
        self.assertTrue(record['expiry_unknown'])
        self.assertLessEqual(refresh.next_due(record, self.clock[0]), DAY)

    def test_full_disk_after_the_exchange_keeps_the_new_pair(self):
        self.take_over()
        alerts = []
        self.broker.alert = lambda *a: alerts.append(a[0])
        full = [False]
        real_write = vault_mod.write_private

        def write(path, data):
            if full[0] and Path(path).name == 'vault.sealed':
                raise OSError(28, 'No space left on device')
            return real_write(path, data)

        def exchange_then_full(record, now):
            answer = refresh.exchange(record, url=self.oauth.url, now=now)
            full[0] = True
            return answer
        self.broker.exchange = exchange_then_full
        with unittest.mock.patch.object(vault_mod, 'write_private', write):
            self.assertEqual(self.broker.refresh(CHATGPT, force=True), 'rotated')
            self.assertIn('vault_write_failed', alerts)
            self.assertFalse(self.broker.status()['vault_saved'])
            newest = self.broker.unsaved['credentials'][CHATGPT]['refresh_token']
            self.assertEqual(self.openclaw.chatgpt()['refresh'], newest)  # a second copy, on OpenClaw's side
            self.assertEqual(self.broker.refresh(CHATGPT, force=True), 'unsaved')  # nothing goes out meanwhile
            full[0] = False
            self.broker.tick()
        self.assertTrue(self.broker.status()['vault_saved'])
        self.assertEqual(self.record()['refresh_token'], newest)
        self.assert_signed_in()

    def test_crash_after_the_answer_was_written_ahead_is_applied_at_start(self):
        self.take_over()
        with unittest.mock.patch.object(Broker, '_apply_answer', side_effect=Crash('killed before parsing')):
            with self.assertRaises(Crash):
                self.broker.refresh(CHATGPT, force=True)
        self.assertIsNotNone(self.record()['pending'].get('answer'))
        broker = self.make()  # the next start
        self.assertEqual(self.record()['generation'], 1)
        self.assertNotIn('pending', self.record())
        self.assertIn('answer_applied_after_crash', [e['kind'] for e in self.doc()['events']])
        self.assertEqual(self.openclaw.chatgpt()['refresh'], self.record()['refresh_token'])
        self.assertEqual(broker.refresh(CHATGPT), 'not_due')
        self.assert_signed_in()

    def test_tick_survives_any_error_and_alerts(self):
        alerts = []
        self.broker.alert = lambda *a: alerts.append(a[0])
        self.broker.housekeeping = unittest.mock.Mock(side_effect=KeyError('anything'))
        self.assertEqual(self.broker.tick(), 60)
        self.assertEqual(alerts, ['broker_error'])
        thread = threading.Thread(target=self.broker.run, kwargs={'step': 0.02}, daemon=True)
        thread.start()
        self.broker.wake.set()
        time.sleep(0.2)
        self.assertTrue(thread.is_alive())
        self.broker.stop.set()
        self.broker.wake.set()
        thread.join(5)

    def test_serve_never_ends_quietly(self):
        path = self.tmp / 'run' / 'broker.sock'
        with unittest.mock.patch.object(Broker, 'run', lambda broker, step=30: None):  # the refresher dies
            self.assertEqual(cli.serve_until_stopped(self.make(), self.openclaw.side, path), 1)
        self.assertIn('a thread ended', '\n'.join(self.lines))

    # HIGH 3: OpenClaw's own refresh after the take-over is adopted, never a sign-out
    def test_openclaw_refresh_after_take_over_is_adopted_before_the_exchange(self):
        self.take_over()
        self.assertEqual(self.openclaw.openclaw_refreshes(), 200)
        self.clock[0] += 6 * DAY
        self.assertEqual(self.broker.refresh(CHATGPT), 'adopted')
        self.assertEqual(self.record()['refresh_token'], self.openclaw.chatgpt()['refresh'])
        self.assertEqual(self.broker.refresh(CHATGPT), 'rotated')
        self.assert_signed_in()

    def test_refresh_token_reused_is_adopted_when_openclaw_holds_a_newer_pair(self):
        self.take_over()

        def openclaw_first():
            self.oauth.on_request = None
            self.openclaw.openclaw_refreshes()  # OpenClaw refreshed just before the service's request
        self.oauth.on_request = openclaw_first
        self.assertEqual(self.broker.refresh(CHATGPT, force=True), 'adopted')
        self.assertNotEqual(self.record().get('state'), 'revoked')
        self.assertEqual(self.record()['refresh_token'], self.openclaw.chatgpt()['refresh'])
        self.assertEqual(self.openclaw.probe(), (True, None))

    # MED 4: writes fail closed; the Gateway is found as onboarding finds it
    def test_pause_check_fails_closed(self):
        import subprocess
        for answer in ('deactivating\n', 'unknown\n', '', 'inactive\nactive\n'):
            side = Side(self.openclaw.config, run=lambda *a, **k: unittest.mock.Mock(stdout=answer, returncode=3))
            self.assertFalse(side.paused(), answer)
        side = Side(self.openclaw.config, run=unittest.mock.Mock(side_effect=subprocess.TimeoutExpired('x', 30)))
        self.assertFalse(side.paused())
        before = self.openclaw.chatgpt()
        with self.assertRaisesRegex(OpenClawError, 'not paused'):
            self.openclaw.side.write_chatgpt({'access': 'a_fake', 'refresh': 'rt_fake_new'}, before['refresh'])
        self.assertEqual(self.openclaw.chatgpt(), before)

    def test_an_sqlite_that_damages_openclaws_database_never_writes_there(self):
        side, before = self.openclaw.side, self.openclaw.chatgpt()
        self.sqlite((3, 51, 1))
        with unittest.mock.patch.object(side, 'pause') as pause:
            with self.assertRaisesRegex(handover.HandoverError, 'take-over refused: .*SQLite 3.51.1 can damage'):
                self.take_over()
            pause.assert_not_called()  # OpenClaw goes on running
        self.assertIsNone(self.record())
        with unittest.mock.patch.object(side, 'paused', return_value=True), self.assertRaisesRegex(OpenClawError, 'can damage'):
            side.write_chatgpt({'access': 'a_fake', 'refresh': 'rt_fake_new'}, before['refresh'])
        self.assertEqual(self.openclaw.chatgpt(), before)
        self.sqlite((3, 51, 2))
        self.take_over()

    def test_a_service_that_already_owns_it_leaves_renewing_to_openclaw(self):
        self.take_over()
        self.sqlite((3, 45, 1))
        before = self.record()['refresh_token']
        with unittest.mock.patch.object(self.openclaw.side, 'pause') as pause:
            for _ in range(2):
                self.assertEqual(self.broker.refresh(CHATGPT, force=True), 'waiting')
            with self.assertRaisesRegex(OpenClawError, 'can damage'):
                self.broker.on_rotated(CHATGPT, self.record())
            pause.assert_not_called()
        self.assertEqual(self.record()['refresh_token'], before)  # not spent: OpenClaw still holds it too
        self.assertEqual([a['kind'] for a in self.broker.alerts], ['openclaw_unsafe_sqlite'])
        self.assert_signed_in()
        self.assertEqual(handover.hand_back(self.broker, self.openclaw.side), 'done')  # the way out stays: nothing to write
        self.assert_signed_in()

    def test_gateway_units_and_state_found_as_onboarding_does(self):
        config = {'openclaw_state': str(self.openclaw.db_path)}  # onboarding's setting; no pause commands
        side = Side(config, run=self.openclaw.run, ready=self.openclaw.ready)
        self.assertEqual(side.read_chatgpt()['refresh'], self.openclaw.chatgpt()['refresh'])
        side.pause()
        self.assertFalse(self.openclaw.running)
        self.assertIn(['systemctl', '--user', 'stop', 'openclaw-gateway.service'], self.openclaw.commands)
        self.assertNotIn('openclaw-node.service', json.dumps(self.openclaw.commands))
        side.resume()
        self.assertTrue(self.openclaw.running)
        self.assertEqual(side.chatgpt_model(), 'openai/' + models.SMALL_MODELS['openai'])  # no openclaw.json here

    # MED 5: no older vault kept; the key apart from the vault
    def test_no_older_vault_copy_is_kept(self):
        stale = self.tmp / 'vault' / 'vault.sealed.prev'
        stale.write_bytes(b'old')
        self.take_over()
        self.assertFalse(stale.exists())
        self.assertEqual(sorted(p.name for p in (self.tmp / 'vault').glob('*.prev')), [])

    def test_key_lives_outside_the_vault_folder(self):
        self.assertNotIn(vault_mod.folder({}), vault_mod.key_file({}).parents)
        self.take_over()
        self.assertTrue(self.key_path.exists())
        self.assertEqual(sorted(p.name for p in (self.tmp / 'vault').iterdir() if 'key' in p.name), [])
        chosen = vault_mod.choose_key(self.tmp / 'vault', self.key_path, prefer_keyring=False)
        self.assertEqual(chosen.path, self.key_path)

    # MED 6: the take-over proves the service's own copy with a model call on the ChatGPT route
    def test_take_over_proves_its_own_copy_on_the_chatgpt_route(self):
        self.take_over()
        self.assertEqual(self.oauth.model_calls, [{'model': models.SMALL_MODELS['openai'], 'account': 'acct-fake'}])
        handover.hand_back(self.broker, self.openclaw.side)
        self.assert_rolled_back(lambda: handover.take_over(self.broker, self.openclaw.side,
                                                           lambda record: (False, 'http_401')))
        self.assertEqual(handover.owner(self.broker), 'openclaw')
        self.assertIsNone(self.record())
        self.assertEqual(refresh.probe({'access_token': 'dead', 'account_id': 'acct-fake'}, 'gpt-fake',
                                       url=self.oauth.model_url), (False, 'http_401'))

    # LOW 7: the key created once; a live socket kept; a locked keyring waited for
    def test_key_is_created_exclusively(self):
        first = FileKey(self.key_path).load(create=True)
        self.assertFalse(vault_mod.create_private(self.key_path, b'x' * 32))
        self.assertEqual(FileKey(self.key_path).load(create=True), first)
        keys, shared = [], self.tmp / 'race' / 'shared.key'
        racers = [threading.Thread(target=lambda: keys.append(FileKey(shared).load(create=True))) for _ in range(8)]
        for thread in racers:
            thread.start()
        for thread in racers:
            thread.join(10)
        self.assertEqual(len(set(keys)), 1)

    def test_second_serve_keeps_the_live_socket(self):
        path = self.tmp / 'run' / 'broker.sock'
        server, _ = serve(self.broker, path)
        self.addCleanup(lambda: (self.broker.stop.set(), self.broker.wake.set(), server.shutdown(), server.server_close()))
        with self.assertRaises(broker_mod.AlreadyServing):
            broker_mod.Server(path, self.make())
        token = self.broker.add_caller('runner', [CHATGPT])
        client = Client(token, path)
        self.addCleanup(client.close)
        self.assertEqual(client.status()['owner'], 'openclaw')  # the first one still answers
        stale = self.tmp / 'run' / 'stale.sock'
        dead = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        dead.bind(str(stale))
        dead.close()
        replaced = broker_mod.Server(stale, self.broker)
        replaced.server_close()

    def test_locked_keyring_waits_with_a_clear_line(self):
        backend = unittest.mock.Mock()
        backend.read.side_effect = message_keyring.Unavailable('locked')
        (self.tmp / 'locked').mkdir(mode=0o700)
        (self.tmp / 'locked' / vault_mod.KEYRING_MARK).write_text(json.dumps({'id': 'abc123', 'check': 'x'}))
        key = vault_mod.KeyringKey(self.tmp / 'locked', backend)
        with self.assertRaisesRegex(vault_mod.KeyLocked, 'keyring is locked'):
            key.load(create=False)
        broker = Broker(Vault(self.tmp / 'locked', key), say=self.lines.append)
        (self.tmp / 'locked' / 'vault.sealed').write_bytes(b'sealed')
        os.chmod(self.tmp / 'locked' / 'vault.sealed', 0o600)
        done = []
        thread = threading.Thread(target=lambda: done.append(
            cli.serve_until_stopped(broker, self.openclaw.side, self.tmp / 'run' / 'b.sock', retry=0.05)))
        thread.start()
        deadline = time.monotonic() + 5
        while vault_mod.read_status(self.tmp / 'locked') is None and time.monotonic() < deadline:
            time.sleep(0.02)
        broker.stop.set()
        thread.join(5)
        self.assertEqual(done, [0])
        self.assertEqual(vault_mod.read_status(self.tmp / 'locked')['line'], vault_mod.KEYRING_LOCKED)


class FakeKeyring:
    """A Secret Service in memory. `on_store` runs once, at the next store (another first run racing this one)."""

    def __init__(self):
        self.items, self.on_store = {}, None

    def ready(self):
        pass

    def store(self, attributes, value):
        hook, self.on_store = self.on_store, None
        if hook:
            hook()
        self.items[json.dumps(attributes, sort_keys=True)] = value

    def read(self, attributes):
        try:
            return self.items[json.dumps(attributes, sort_keys=True)]
        except KeyError:
            raise message_keyring.Unavailable('missing') from None

    def clear(self, attributes):
        self.items.pop(json.dumps(attributes, sort_keys=True), None)


class ReReviewTest(Base):
    """The second review's findings, each a case that went wrong before the fix."""

    def rotate(self, times=1):
        for _ in range(times):
            self.clock[0] += 6 * DAY
            self.assertEqual(self.broker.refresh(CHATGPT), 'rotated')

    # HIGH 1: an older pair in OpenClaw's store (a restored backup) is never adopted
    def test_restored_older_pair_is_not_adopted(self):
        self.take_over()
        old_store = self.openclaw.store()
        self.rotate(2)
        self.openclaw.save(old_store)  # OpenClaw's store from a backup
        self.clock[0] += 6 * DAY
        self.assertEqual(self.broker.refresh(CHATGPT), 'rotated')
        self.clock[0] += 6 * DAY
        self.assertEqual(self.broker.refresh(CHATGPT), 'rotated')
        self.assertEqual(self.record()['state'], 'ok')
        self.assertEqual(self.oauth.reused, 0)
        self.assertNotIn('adopted_from_openclaw', [e['kind'] for e in self.doc()['events']])

    def test_reused_token_tries_the_previous_one_before_signing_out(self):
        self.take_over()
        live = self.record()['refresh_token']
        self.oauth.spent.add('rt_fake_spent_one')

        def wrongly_adopted(doc):  # the state an older broker's wrong adoption left behind
            doc['credentials'][CHATGPT].update(refresh_token='rt_fake_spent_one', previous_refresh=live)
        self.broker._commit(wrongly_adopted)
        self.assertEqual(self.broker.refresh(CHATGPT, force=True), 'rotated')
        self.assertEqual(self.record()['state'], 'ok')
        self.assertIn('previous_token_used', [e['kind'] for e in self.doc()['events']])
        self.assertEqual(self.openclaw.chatgpt()['refresh'], self.record()['refresh_token'])
        self.assertEqual(self.openclaw.probe(), (True, None))

    # MED 2: memory's unsaved copy never undoes a move made meanwhile
    def test_unsaved_pair_never_overwrites_a_hand_back(self):
        self.take_over()
        alerts = []
        self.broker.alert = lambda *a: alerts.append(a[0])
        real_write = vault_mod.write_private

        def full(path, data):
            if Path(path).name == 'vault.sealed':
                raise OSError(28, 'No space left on device')
            return real_write(path, data)
        self.clock[0] += 6 * DAY
        exchange = self.broker.exchange
        patcher = unittest.mock.patch.object(vault_mod, 'write_private', full)

        def exchange_then_full(record, now):
            answer = exchange(record, now=now)
            patcher.start()  # the disk fills up right after OpenAI answered
            self.addCleanup(patcher.stop)
            return answer
        self.broker.exchange = exchange_then_full
        self.assertEqual(self.broker.refresh(CHATGPT), 'rotated')
        patcher.stop()
        self.broker.exchange = exchange
        self.assertIsNotNone(self.broker.unsaved)
        self.assertEqual(handover.hand_back(self.make(), self.openclaw.side), 'done')  # another process, disk free
        self.broker.tick()
        self.assertEqual(handover.owner(self.broker), 'openclaw')
        self.assertIsNone(self.record())
        self.assertIn('unsaved_dropped', alerts)
        self.assertEqual(self.broker.refresh(CHATGPT, force=True), 'not_due')
        self.assert_signed_in()

    # LOW-MED 3: the check's model comes from models.py
    def test_check_model_follows_models_py(self):
        with unittest.mock.patch.object(models, 'background_model', return_value=('openai', 'gpt-fake-next')):
            self.assertEqual(self.openclaw.side.chatgpt_model(), 'openai/gpt-fake-next')
            prove = cli.prover({'credential_broker_probe_url': self.oauth.model_url}, self.openclaw.side)
            self.take_over_with(prove)
        self.assertEqual(self.oauth.model_calls[-1]['model'], 'gpt-fake-next')
        config = {**self.openclaw.config, 'openclaw_config': str(self.tmp / 'openclaw.json')}
        (self.tmp / 'openclaw.json').write_text(json.dumps({'agents': {'defaults': {'model': 'openai/gpt-fake-main'}}}))
        self.assertEqual(Side(config).chatgpt_model(), 'openai/gpt-fake-main')

    def take_over_with(self, prove):
        self.assertEqual(handover.take_over(self.broker, self.openclaw.side, prove, now=lambda: self.clock[0]), 'done')

    # LOW 4: two first runs never make two keyring keys
    def test_keyring_key_is_created_exclusively(self):
        base = self.tmp / 'keyring-vault'
        base.mkdir(mode=0o700)
        backend = FakeKeyring()
        first, second = vault_mod.KeyringKey(base, backend), vault_mod.KeyringKey(base, backend)
        won = []
        backend.on_store = lambda: won.append(first.load(create=True))  # the other run finishes first
        self.assertEqual(second.load(create=True), won[0])
        self.assertEqual(len(backend.items), 1)  # the loser's key was taken out again
        self.assertEqual(vault_mod.KeyringKey(base, backend).load(create=False), won[0])


class ThirdReviewTest(Base):
    """The third review's findings: each an edge that could still end in "sign in again"."""

    def refresh_then_disk_full(self):
        """One rotation whose new pair the vault can't take (the disk fills right after OpenAI answered)."""
        real_write = vault_mod.write_private

        def full(path, data):
            if Path(path).name == 'vault.sealed':
                raise OSError(28, 'No space left on device')
            return real_write(path, data)
        patcher = unittest.mock.patch.object(vault_mod, 'write_private', full)
        exchange = self.broker.exchange

        def exchange_then_full(record, now):
            answer = exchange(record, now=now)
            patcher.start()
            return answer
        self.broker.exchange = exchange_then_full
        try:
            self.assertEqual(self.broker.refresh(CHATGPT, force=True), 'rotated')
        finally:
            patcher.stop()
            self.broker.exchange = exchange
        self.assertIsNotNone(self.broker.unsaved)

    def test_reused_checks_openclaws_store_before_the_previous_token(self):
        self.take_over()
        self.clock[0] += 6 * DAY
        self.assertEqual(self.broker.refresh(CHATGPT), 'rotated')  # now the record knows a previous token

        def openclaw_first():
            self.oauth.on_request = None
            self.openclaw.openclaw_refreshes()  # OpenClaw spent the service's token just before its request
        self.oauth.on_request = openclaw_first
        self.assertEqual(self.broker.refresh(CHATGPT, force=True), 'adopted')
        self.assertEqual(self.oauth.reused, 1)  # only the one reuse that could not be avoided: no second one
        self.assertEqual(self.record()['refresh_token'], self.openclaw.chatgpt()['refresh'])
        self.assertEqual(self.openclaw.probe(), (True, None))

    def test_unsaved_pair_from_before_a_hand_back_and_take_over_never_wins(self):
        self.take_over()
        self.refresh_then_disk_full()
        other = self.make()  # another process, with the disk free again
        self.assertEqual(handover.hand_back(other, self.openclaw.side), 'done')
        self.assertEqual(self.openclaw.openclaw_refreshes(), 200)  # OpenClaw refreshes its own sign-in meanwhile
        self.assertEqual(handover.take_over(other, self.openclaw.side, self.prove), 'done')
        self.broker.peer = None  # OpenClaw's store not readable at this moment: no adoption to fall back on
        self.broker.tick()
        self.assertEqual(handover.owner(self.broker), 'broker')
        self.assertEqual(self.record()['refresh_token'], self.openclaw.chatgpt()['refresh'])  # the live pair stays
        self.clock[0] += 6 * DAY
        self.assertEqual(self.broker.refresh(CHATGPT), 'rotated')
        self.assert_signed_in()

    def test_newer_opaque_pair_without_expiry_is_tried_before_a_blind_reuse(self):
        self.take_over()
        self.assertEqual(self.openclaw.openclaw_refreshes(), 200)  # spends the service's token
        opaque = 'opaque_fake_' + secrets.token_hex(8)
        self.oauth.valid_access.add(opaque)
        store = self.openclaw.store()
        store['profiles']['openai:default'].update(access=opaque, expires=None)  # nothing to tell its age by
        self.openclaw.save(store)
        self.clock[0] += 6 * DAY
        self.assertEqual(self.broker.refresh(CHATGPT), 'rotated')
        self.assertEqual(self.record()['state'], 'ok')
        self.assertEqual(self.oauth.reused, 0)  # the spent token was never sent
        self.assertEqual(self.openclaw.probe(), (True, None))


class SlowStartTest(Base):
    """A started Gateway binds its port about 15 s in. An `openclaw` command run before that (the check after a move)
    took OpenClaw's database for its startup cleanup, and the starting Gateway exited ("offline maintenance"): the
    first take-over on a real Machine rolled back on 2026-11-30. Now nothing of OpenClaw's runs until it is up."""

    def setUp(self):
        super().setUp()
        self.t = [0.0]
        side = self.openclaw.side
        side.clock, side.sleep = (lambda: self.t[0]), (lambda seconds: self.t.__setitem__(0, self.t[0] + seconds))
        self.checks = []  # whether the Gateway was up at each check through OpenClaw
        probe = side._probe
        side._probe = lambda: (self.checks.append(not self.openclaw.booting), probe())[1]

    def test_take_over_and_hand_back_wait_for_a_slow_start_and_never_check_before_it(self):
        self.openclaw.boot = 8  # 16 s at READY_POLL
        self.take_over()
        self.assertEqual(handover.owner(self.broker), 'broker')
        self.assertEqual(handover.hand_back(self.broker, self.openclaw.side), 'done')
        self.assertEqual(handover.owner(self.broker), 'openclaw')
        self.assertTrue(self.checks)
        self.assertTrue(all(self.checks), 'a check ran through OpenClaw while its Gateway was still starting')
        self.assert_signed_in()

    def test_a_check_that_finds_it_still_starting_is_asked_again_within_the_wait(self):
        side, answers = self.openclaw.side, [(False, 'agent unavailable during gateway startup')] * 3 + [(True, None)]
        side._probe = lambda: answers.pop(0)
        side.resume()
        self.assertEqual(side.answers(), (True, None))
        self.assertEqual(answers, [])
        # other errors are not waited for
        side._probe = lambda: (False, 'signed out')
        start = self.t[0]
        self.assertEqual(side.answers(), (False, 'signed out'))
        self.assertEqual(self.t[0], start)

    def test_a_gateway_that_never_comes_up_rolls_the_move_back_after_the_wait(self):
        from machine.credentials import openclaw_side
        self.openclaw.boot = 10 ** 6
        with self.assertRaises(handover.HandoverError):
            handover.take_over(self.broker, self.openclaw.side, self.prove, now=lambda: self.clock[0])
        self.assertEqual(handover.owner(self.broker), 'openclaw')
        self.assertLessEqual(self.t[0], 3 * (openclaw_side.GATEWAY_READY + openclaw_side.READY_POLL))  # bounded waits

    def test_the_gateway_port_and_the_readiness_check(self):
        from machine.credentials import openclaw_side
        config = {'openclaw_state': str(self.openclaw.db_path)}
        no_unit = lambda *a, **k: types.SimpleNamespace(stdout='', returncode=1)  # noqa: E731 (the unit: test_openclaw_gateway.py)
        self.assertEqual(openclaw_side.gateway_port(config, no_unit), openclaw_side.DEFAULT_GATEWAY_PORT)
        (self.openclaw.base / 'openclaw.json').write_text(json.dumps({'gateway': {'port': 18800, 'auth': {'token': 'x'}}}))
        self.assertEqual(openclaw_side.gateway_port(config, no_unit), 18800)
        (self.openclaw.base / 'openclaw.json').write_text('{not json')
        self.assertEqual(openclaw_side.gateway_port(config, no_unit), openclaw_side.DEFAULT_GATEWAY_PORT)
        with unittest.mock.patch.dict(os.environ, {'OPENCLAW_GATEWAY_PORT': '18811'}):
            self.assertEqual(openclaw_side.gateway_port(config, no_unit), 18811)
        with contextlib.closing(socket.socket()) as listener:
            listener.bind(('127.0.0.1', 0))
            listener.listen(1)
            port = listener.getsockname()[1]
            self.assertTrue(openclaw_side.accepts(port))
        self.assertFalse(openclaw_side.accepts(port))



class OldLayoutHandoverTest(HandoverTest):
    """The same moves on OpenClaw's store before 2026.11.10 (the auth_profile_store table), still read and written."""
    LAYOUT = FakeOpenClaw.OLD


class OldLayoutVaultTest(VaultTest):
    LAYOUT = FakeOpenClaw.OLD



def installed_openclaw(test):
    """The installed `openclaw` for a drift guard. Skipped where there is none, but never in CI, which installs the
    pinned OpenClaw: a guard that skips there guards nothing."""
    found = shutil.which('openclaw')
    if not found:
        if os.environ.get('GITHUB_ACTIONS') or os.environ.get('CI'):
            test.fail('CI installs OpenClaw: this drift guard must run there')
        test.skipTest('OpenClaw is not installed here')
    return found


class ATestStartedByHand(unittest.TestCase):
    def test_it_never_reads_the_sign_ins_of_whoever_works_here(self):
        with tempfile.TemporaryDirectory() as home:
            place = Path(home) / vault_mod.PLACE
            self.assertEqual(vault_mod.not_from_a_test(place, home=home), place)  # nothing there yet
            place.mkdir(parents=True)
            (place / vault_mod.VAULT).write_text('real')
            for program in (None, 'python3 -m unittest', '/x/tests/test_help.py', '/usr/bin/pytest'):
                with self.subTest(program), self.assertRaisesRegex(AssertionError, 'holds real ones'):
                    vault_mod.not_from_a_test(place, program, home)
            self.assertEqual(vault_mod.not_from_a_test(place, '/opt/the-machine/assistant.py', home), place)  # the app itself
            self.assertEqual(vault_mod.not_from_a_test(place, home=str(Path(home) / 'other')), place)  # a home folder of its own
            with unittest.mock.patch.object(vault_mod.Path, 'home', return_value=Path(home)), unittest.mock.patch.object(vault_mod, '_account_home', return_value=home):
                self.assertRaises(AssertionError, vault_mod.folder, {})
                self.assertRaises(AssertionError, own_chatgpt.status, {})
                self.assertEqual(vault_mod.folder({'credential_broker_dir': '/made/up'}), Path('/made/up'))


class OpenClawCellSqlTest(unittest.TestCase):
    """Each auth store cell is read and written by fixed SQL (openclaw_side.CELL_SQL), never built from names at run
    time, and that SQL names exactly its cell's table and columns."""

    def test_every_cell_has_fixed_sql_for_its_own_table_and_columns(self):
        self.assertEqual(set(openclaw_side.CELL_SQL), set(openclaw_side.CELLS))
        for cell, (read, write) in openclaw_side.CELL_SQL.items():
            table, key, value, stamp, _ = cell
            self.assertEqual(read, f'SELECT {value} FROM {table} WHERE {key}=?')
            self.assertEqual(write, f'UPDATE {table} SET {value}=?, {stamp}=? WHERE {key}=?')

    def test_the_fixed_sql_reads_and_writes_each_cell(self):
        for cell, (read, write) in openclaw_side.CELL_SQL.items():
            table, key, value, stamp, row = cell
            with contextlib.closing(sqlite3.connect(':memory:')) as db:
                db.execute(f'CREATE TABLE {table}({key} TEXT PRIMARY KEY, {value} TEXT NOT NULL, {stamp} INTEGER NOT NULL)')
                db.execute(f'INSERT INTO {table} VALUES (?,?,?)', (row, '{"profiles":{}}', 1))
                self.assertEqual(openclaw_side._stores(db), [(cell, {'profiles': {}})])
                db.execute(write, ('{"profiles":{"a":{}}}', 2, row))
                self.assertEqual(db.execute(read, (row,)).fetchone()[0], '{"profiles":{"a":{}}}')
                db.execute(f'DELETE FROM {table}')  # the upsert writes a missing row, and over one that is there
                for text in ('{"profiles":{"b":{}}}', '{"profiles":{"c":{}}}'):
                    db.execute(openclaw_side.CELL_UPSERT[cell], (row, text, 3))
                    self.assertEqual(db.execute(read, (row,)).fetchone()[0], text)
        self.assertEqual(set(openclaw_side.CELL_UPSERT), set(openclaw_side.CELLS))


class OpenClawLayoutTest(unittest.TestCase):
    """Drift guard on the real store: the installed OpenClaw writes its own auth store (a fake API key, in a state
    folder of its own), the sign-in service must find it there, and OpenClaw must read back a ChatGPT sign-in the
    service wrote. When OpenClaw moves its store again (2026.11.10 moved it to config_machine_state, and only fakes in
    our own guessed layout were tested before), this fails in CI. Fake credentials only; no Gateway, no network."""

    def setUp(self):
        self.binary = installed_openclaw(self)
        self.tmp = Path(tempfile.mkdtemp(prefix='openclaw-layout-'))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        state = self.tmp / '.openclaw'
        self.env = {'PATH': os.environ.get('PATH', ''), 'HOME': str(self.tmp), 'OPENCLAW_STATE_DIR': str(state),
                    'OPENCLAW_SYSTEMD_UNIT': 'openclaw-layout-test-absent.service',  # never this computer's Gateway
                    'OPENCLAW_GATEWAY_PORT': '1', 'NO_COLOR': '1'}  # nothing listens there: no Gateway is reached
        patcher = unittest.mock.patch.dict(os.environ, self.env, clear=True)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.config = {'openclaw_state': str(state / 'state' / 'openclaw.sqlite')}
        self.side = Side(self.config, run=lambda *a, **k: None, probe=lambda: (True, None), ready=lambda: True)

    def openclaw(self, *args, stdin=None):
        done = subprocess.run([self.binary, *args], input=stdin, env=self.env, cwd=self.tmp, capture_output=True,
                              text=True, timeout=180)
        self.assertEqual(done.returncode, 0, done.stderr[-800:])
        return done.stdout

    def oauth_seen(self):
        """OpenClaw's own reading of its sign-ins: {profile id: expiresAt}."""
        data = json.loads(self.openclaw('models', 'status', '--json'))
        return {p['profileId']: p.get('expiresAt') for p in data['auth']['oauth']['profiles'] if p.get('type') == 'oauth'}

    @unittest.mock.patch.object(openclaw_side, 'SQLITE', (3, 53, 4))  # its own store, no Gateway on it
    def test_the_service_reads_and_writes_the_store_where_openclaw_keeps_it(self):
        key = 'sk-fake-layout-' + 'k' * 24
        self.openclaw('models', 'auth', 'paste-api-key', '--provider', 'openrouter', stdin=key + '\n')
        self.assertIn(key, [k['key'] for k in self.side.read_api_keys()],
                      'OpenClaw keeps its auth profiles somewhere the sign-in service does not read (openclaw_side.CELLS)')
        path = Path(self.config['openclaw_state'])
        with contextlib.closing(sqlite3.connect(path)) as db:
            cells = openclaw_side._stores(db)
        self.assertEqual(len(cells), 1)
        cell, store = cells[0]
        ends = int(time.time() * 1000) + 5 * DAY * 1000
        store['profiles']['openai:fake'] = {'type': 'oauth', 'provider': 'openai', 'access': fake_jwt({'sub': 'fake'}),
                                            'refresh': 'rt_fake_layout_1', 'expires': ends, 'accountId': 'acct-fake'}
        table, column, value, _, row = cell
        with contextlib.closing(sqlite3.connect(path)) as db:  # a sign-in as OpenClaw's own setup leaves it
            db.execute(f'UPDATE {table} SET {value}=? WHERE {column}=?', (json.dumps(store), row))
            db.commit()
        self.assertEqual(self.oauth_seen(), {'openai:fake': ends})
        self.assertEqual(self.side.read_chatgpt()['refresh'], 'rt_fake_layout_1')
        later = ends + 3 * DAY * 1000
        with unittest.mock.patch.object(self.side, 'paused', return_value=True):
            self.assertEqual(self.side.write_chatgpt({'access': fake_jwt({'sub': 'fake', 'n': 2}), 'refresh': 'rt_fake_layout_2',
                                                      'expires': later, 'accountId': 'acct-fake'}, 'rt_fake_layout_1'), 'written')
        self.assertEqual(self.oauth_seen(), {'openai:fake': later})  # OpenClaw reads the service's write
        self.assertIn(key, [k['key'] for k in self.side.read_api_keys()])  # and the rest of its store is as it was


if __name__ == '__main__':
    unittest.main()
