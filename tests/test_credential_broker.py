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
import tempfile
import threading
import time
import unittest
import unittest.mock

from machine.credentials import CHATGPT, enabled, handover, refresh
from machine.credentials import __main__ as cli
from machine.credentials import broker as broker_mod
from machine.credentials.broker import Broker, Client, Refused, redact, serve
from machine.credentials.openclaw_side import OpenClawError, Side
from machine.credentials.vault import FileKey, Vault, VaultError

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
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def close(self):
        self.server.shutdown()
        self.server.server_close()

    def pair(self):
        now = int(time.time() + self.clock_offset)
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

    def __init__(self, base, oauth, with_key=True):
        self.base, self.oauth, self.running = Path(base), oauth, True
        self.pauses, self.crash_on = 0, {}
        db_path = self.base / 'state' / 'openclaw.sqlite'
        db_path.parent.mkdir(parents=True)
        access, rt = oauth.pair()
        profiles = {'openai:default': {'type': 'oauth', 'provider': 'openai', 'access': access, 'refresh': rt,
                                       'expires': (int(time.time()) + oauth.life) * 1000, 'accountId': 'acct-fake',
                                       'idToken': fake_jwt({'sub': 'fake'}), 'email': 'someone@example.invalid'},
                    'other:default': {'type': 'token', 'provider': 'other', 'token': 'tok_fake_other'}}
        if with_key:
            profiles['anthropic:key'] = {'type': 'api_key', 'provider': 'anthropic', 'key': 'sk-fake-' + 'k' * 24}
        with contextlib.closing(sqlite3.connect(db_path)) as db:
            db.execute('CREATE TABLE auth_profile_store(store_key TEXT PRIMARY KEY, store_json TEXT, updated_at INTEGER)')
            db.execute('CREATE TABLE other(x)')
            db.execute('INSERT INTO auth_profile_store VALUES (?,?,?)',
                       ('primary', json.dumps({'version': 1, 'profiles': profiles}), 1))
            db.commit()
        self.db_path = db_path
        self.config = {'openclaw_state_dir': str(self.base), 'credential_broker_pause': ['pause'],
                       'credential_broker_resume': ['resume'], 'credential_broker_is_active': ['is-active']}
        self.side = Side(self.config, run=self.run, probe=self.probe)

    def run(self, command, **kwargs):
        step = command[0]
        if step in self.crash_on and self.crash_on[step] is not None:
            self.crash_on[step] -= 1
            if self.crash_on[step] < 0:
                self.crash_on[step] = None
                raise Crash(step)
        if step == 'pause':
            self.running, self.pauses = False, self.pauses + 1
        elif step == 'resume':
            self.running = True
        return unittest.mock.Mock(stdout='active\n' if self.running else 'inactive\n', returncode=0)

    def store(self):
        with contextlib.closing(sqlite3.connect(self.db_path)) as db:
            return json.loads(db.execute("SELECT store_json FROM auth_profile_store WHERE store_key='primary'").fetchone()[0])

    def chatgpt(self):
        return self.store()['profiles']['openai:default']

    def probe(self):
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
            with contextlib.closing(sqlite3.connect(self.db_path)) as db:
                db.execute("UPDATE auth_profile_store SET store_json=? WHERE store_key='primary'", (json.dumps(store),))
                db.commit()
        return status


class Crash(BaseException):
    """A process killed at this point: nothing after it runs, no except clause in the code catches it."""


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix='broker-test-'))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        os.chmod(self.tmp, 0o700)
        self.oauth = FakeOAuth()
        self.addCleanup(self.oauth.close)
        self.openclaw = FakeOpenClaw(self.tmp / 'openclaw', self.oauth)
        self.clock = [time.time()]
        self.lines = []
        self.broker = self.make()

    def make(self, exchange=None, gate=None, on_rotated='sync'):
        vault = Vault(self.tmp / 'vault', key_source=FileKey(self.tmp / 'vault'), now=lambda: self.clock[0])
        exchange = exchange or functools.partial(refresh.exchange, url=self.oauth.url)
        broker = Broker(vault, now=lambda: self.clock[0], exchange=exchange, rotation_gate=gate, say=self.lines.append)
        broker.on_rotated = handover.sync(broker, self.openclaw.side) if on_rotated == 'sync' else on_rotated
        return broker.load()

    def take_over(self):
        self.assertEqual(handover.take_over(self.broker, self.openclaw.side, now=lambda: self.clock[0]), 'done')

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
            self.assertEqual(cli.main(['serve'], config={}), 2)


class HandoverTest(Base):
    def test_forward_back_forward_never_signs_anyone_out(self):
        original = self.openclaw.chatgpt()['refresh']
        self.take_over()
        self.assertEqual(handover.owner(self.broker), 'broker')
        self.assertEqual(self.openclaw.chatgpt()['refresh'], original)  # OpenClaw's store untouched by the move
        self.assertIn('key:anthropic:anthropic:key', self.doc()['credentials'])
        self.assertEqual(handover.take_over(self.broker, self.openclaw.side), 'already')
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
        self.assertEqual(self.openclaw.openclaw_refreshes(), 200)  # someone refreshed OpenClaw's copy behind its back
        with self.assertRaises(handover.HandoverError):
            handover.hand_back(self.broker, self.openclaw.side)
        self.assertEqual(handover.owner(self.broker), 'broker')  # rolled back: nothing changed
        self.assertIsNone(self.doc().get('handover'))
        self.assertTrue(self.openclaw.running)

    def test_failed_model_call_rolls_the_move_back(self):
        self.openclaw.side._probe = lambda: (False, 'no answer')
        with self.assertRaises(handover.HandoverError):
            handover.take_over(self.broker, self.openclaw.side)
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
        with contextlib.closing(sqlite3.connect(self.openclaw.db_path)) as db:
            store = self.openclaw.store()
            store['profiles']['openai:default'] = {'type': 'oauth', 'provider': 'openai', 'refreshing': True}
            db.execute("UPDATE auth_profile_store SET store_json=? WHERE store_key='primary'", (json.dumps(store),))
            db.commit()
        with self.assertRaisesRegex(handover.HandoverError, 'mid-refresh'):
            handover.take_over(self.broker, self.openclaw.side)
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
        for _ in self.crash_each_step(lambda: handover.take_over(self.broker, self.openclaw.side), steps):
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
            handover.take_over(self.broker, self.openclaw.side)
        self.openclaw.running = False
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

    def test_flag_off_without_hand_back_yields_to_openclaw(self):
        self.take_over()
        self.assertIsNone(handover.reconcile(self.broker, self.openclaw.side))  # the copy is one it knows
        self.assertEqual(self.openclaw.openclaw_refreshes(), 200)  # the service was off; OpenClaw refreshed itself
        self.assertEqual(handover.reconcile(self.broker, self.openclaw.side), 'yielded')
        self.assertEqual(handover.owner(self.broker), 'openclaw')
        self.assertIsNone(self.record())
        self.assertEqual(self.broker.alerts[-1]['kind'], 'openclaw_refreshed')
        self.assert_signed_in()
        self.take_over()  # and it can move over again from OpenClaw's newest pair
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
        self.assertTrue((self.tmp / 'vault' / 'vault.sealed.prev').exists())

    def test_side_refuses_two_chatgpt_sign_ins(self):
        store = self.openclaw.store()
        store['profiles']['openai:second'] = dict(store['profiles']['openai:default'])
        with contextlib.closing(sqlite3.connect(self.openclaw.db_path)) as db:
            db.execute("UPDATE auth_profile_store SET store_json=? WHERE store_key='primary'", (json.dumps(store),))
            db.commit()
        with self.assertRaises(OpenClawError):
            self.openclaw.side.read_chatgpt()


if __name__ == '__main__':
    unittest.main()
