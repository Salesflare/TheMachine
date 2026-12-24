"""Our engine on the ChatGPT sign-in that OpenClaw keeps (docs/models.md, "Through OpenClaw"): the real engine, the real plugin
in a real OpenClaw, and a made-up OpenAI. It fails when an OpenClaw we install no longer has what openclaw-plugin/route/model-route.ts uses.

Run by itself it puts itself in a network of its own (evals/own-loop/sealed.sh) where OpenAI's names are the made-up one, and
does the cases an OpenClaw update could break. All of them: evals/own-loop/sealed.sh <folder> -v. OPENCLAW_MJS names another
installed OpenClaw's openclaw.mjs; REPEAT runs each case that often; LEAN=1: with the settings of machine/openclaw_lean.py.
Nothing here ever reaches the real one: every token is made up."""
import base64
import contextlib
import datetime as dt
import http.client
import http.server
import json
import os
import shutil
import signal
import socket
import sqlite3
import ssl
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import uuid
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import installer  # noqa: E402
import machine.main as machine_main  # noqa: E402
from machine import openclaw_lean  # noqa: E402
from machine.engine import host, runner  # noqa: E402
from machine.engine import route as routes  # noqa: E402
from machine.engine.kinds import once  # noqa: E402
import test_own_loop  # noqa: E402
from test_own_loop import FakeModel, calls, says  # noqa: E402

TIMES = int(os.environ.get('REPEAT') or 1)
LEAN = os.environ.get('LEAN') == '1'
SEALED = os.environ.get('SEALED') == '1'
MODEL = 'gpt-6.1-sol'
UNPACK = "process.stdout.write(require('zlib').zstdDecompressSync(require('fs').readFileSync(0)))"


def package():
    named = os.environ.get('OPENCLAW_MJS')
    found = Path(named).parent if named else installer.openclaw_package_dir(shutil.which('openclaw'))
    return found if found and (found / 'openclaw.mjs').is_file() else None


def token(name, life):
    def part(data):
        return base64.urlsafe_b64encode(json.dumps(data).encode()).decode().rstrip('=')
    return '.'.join((part({'alg': 'none', 'typ': 'JWT'}), part({
        'exp': int(time.time()) + life, 'client_id': 'made-up', 'name': name,
        'https://api.openai.com/auth': {'chatgpt_account_id': 'made-up-account', 'chatgpt_plan_type': 'free'},
        'https://api.openai.com/profile': {'email': 'robin@example.com'}}), 'x'))


class OpenAI:
    """The made-up OpenAI: model calls go on to the test's script, a renewal gives a new pair and uses up the old one."""

    def __init__(self):
        self.live, self.renews, self.renewals, self.calls, self.cut = set(), None, [], [], []
        self.says, self.refuses, self.model, self.lock, self.signed_out, self.away, world = None, None, None, threading.Lock(), False, False, self

        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def give(self, status, body, **heads):
                raw = json.dumps(body).encode()
                self.send_response(status)
                for name, value in {'Content-Type': 'application/json', 'Content-Length': str(len(raw)), **heads}.items():
                    self.send_header(name, value)
                self.end_headers()
                self.wfile.write(raw)

            def do_GET(self):
                self.give(404, {})

            def do_POST(self):
                raw = self.rfile.read(int(self.headers.get('Content-Length') or 0))
                if self.headers.get('Content-Encoding') == 'zstd':  # as OpenClaw sends it to OpenAI's own address
                    raw = subprocess.run(['node', '-e', UNPACK], input=raw, capture_output=True, check=True).stdout
                if self.path.endswith('/oauth/token'):
                    return self.renew(raw)
                if not self.path.endswith('/codex/responses'):
                    return self.give(404, {})
                bearer = self.headers.get('Authorization', '').removeprefix('Bearer ')
                body = json.loads(raw)
                with world.lock:
                    world.calls.append({'live': bearer in world.live, 'heads': {k.lower(): v for k, v in self.headers.items() if k.lower() != 'authorization'}, 'body': body})
                if bearer not in world.live:
                    return self.give(401, {'error': {'message': 'Provided authentication token is expired.', 'code': 'token_expired'}})
                if world.refuses:
                    return self.give(*world.refuses)
                to = http.client.HTTPConnection('127.0.0.1', world.model, timeout=60)
                to.request('POST', '/v1/responses', raw)
                answer = to.getresponse()
                self.send_response(answer.status)
                self.send_header('Content-Type', 'text/event-stream')
                self.end_headers()
                try:
                    while part := answer.read1(65536):
                        self.wfile.write(part)
                        self.wfile.flush()
                except OSError:
                    world.cut.append(time.monotonic())
                finally:
                    to.close()

            def renew(self, raw):
                try:
                    asked = json.loads(raw)
                except ValueError:
                    asked = dict(pair.split('=', 1) for pair in raw.decode().split('&'))
                with world.lock:
                    world.renewals.append(asked.get('refresh_token'))
                    if world.away:
                        return self.give(503, {'error': 'temporarily_unavailable'})
                    if world.signed_out or asked.get('refresh_token') != world.renews:
                        return self.give(400, {'error': 'invalid_grant', 'error_description': 'refresh_token_reused'})
                    fresh = world.pair()
                self.give(200, {'access_token': fresh['access'], 'refresh_token': fresh['refresh'], 'id_token': fresh['access'], 'expires_in': 864000})

        self.server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        self.port = self.server.server_port
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        secure = http.server.ThreadingHTTPServer(('0.0.0.0', 443), Handler)
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        context.load_cert_chain(os.environ['SEALED_CERT'], os.environ['SEALED_KEY'])
        secure.socket = context.wrap_socket(secure.socket, server_side=True)
        threading.Thread(target=secure.serve_forever, daemon=True).start()

    def pair(self, life=864000):
        """A new sign-in: the one before is over."""
        name = uuid.uuid4().hex
        access, self.renews = token(name, life), 'rt_' + name
        if life > 0:
            self.live = {access}
        return {'access': access, 'refresh': self.renews, 'expires': int((time.time() + life) * 1000)}


class Gateway:
    """An OpenClaw of the test's own: its folder, port and settings, with our plugin in it and nothing else on."""

    def __init__(self, folder, openai, lean=LEAN):
        self.folder, self.openai, self.proc = Path(folder), openai, None
        with socket.socket() as free:
            free.bind(('127.0.0.1', 0))
            self.port = free.getsockname()[1]
        self.state, self.data = self.folder / '.openclaw', self.folder / 'data'
        self.data.mkdir(parents=True)
        (self.folder / 'work').mkdir()
        self.state.mkdir()
        self.settings = self.state / 'openclaw.json'
        self.config = {'own_loop': True, 'own_loop_browser': True, 'own_loop_through_openclaw': True, 'database': str(self.data / 'events.sqlite'),
                       'openclaw_config': str(self.settings), 'openclaw_state': str(self.state / 'state/openclaw.sqlite'), 'openclaw_workspace': str(self.folder / 'work')}
        (self.data / 'config.json').write_text(json.dumps(self.config))
        plugin = {'personal-assistant-bridge': {'enabled': True, 'hooks': {'allowConversationAccess': True}}}
        self.settings.write_text(json.dumps({
            'gateway': {'mode': 'local', 'port': self.port, 'bind': 'loopback', 'auth': {'mode': 'token', 'token': 'made-up'}},
            'agents': {'defaults': {'model': {'primary': 'openai/' + MODEL}, 'workspace': str(self.folder / 'work'), 'skipBootstrap': True}},
            'auth': {'profiles': {'openai:default': {'provider': 'openai', 'mode': 'oauth'}}},
            'plugins': {'slots': {'memory': 'none'}, 'allow': ['personal-assistant-bridge', 'openai'], 'load': {'paths': [str(ROOT / 'openclaw-plugin')]}, 'entries': plugin},
            'cron': {'enabled': False}}))
        if lean:
            self.settings.write_text(json.dumps(openclaw_lean.settings(json.loads(self.settings.read_text()))))

    def start(self):
        env = {'HOME': str(self.folder), 'PATH': os.environ['PATH'], 'OPENCLAW_STATE_DIR': str(self.state), 'OPENCLAW_SKIP_CHANNELS': '1', 'NO_COLOR': '1',
               'ASSISTANT_CONFIG': str(self.data / 'config.json'), **{k: v for k, v in os.environ.items() if k == 'NODE_EXTRA_CA_CERTS'}}
        with open(self.folder / 'gateway.log', 'a') as log:
            command = ['node', str(package() / 'openclaw.mjs'), 'gateway', 'run', '--port', str(self.port)]
            self.proc = subprocess.Popen(command, env=env, stdout=log, stderr=log,
                                         cwd=self.folder, start_new_session=True)

    def ready(self, within=240):
        until = time.monotonic() + within
        while time.monotonic() < until:
            with contextlib.suppress(OSError, http.client.HTTPException):
                ask = http.client.HTTPConnection('127.0.0.1', self.port, timeout=3)
                ask.request('GET', '/readyz')
                if ask.getresponse().status == 200:
                    return
            if self.proc.poll() is not None:
                break
            time.sleep(0.3)
        raise RuntimeError('OpenClaw did not start: ' + (self.folder / 'gateway.log').read_text()[-3000:])

    def stop(self, how=signal.SIGTERM):
        if self.proc and self.proc.poll() is None:
            os.killpg(self.proc.pid, how) if how == signal.SIGKILL else self.proc.send_signal(how)
            try:
                self.proc.wait(60)
            except subprocess.TimeoutExpired:
                os.killpg(self.proc.pid, signal.SIGKILL)
                self.proc.wait(10)

    def sign_in(self, pair):
        """As its own sign-in leaves it; only while it is stopped."""
        store = {'version': 1, 'profiles': {'openai:default': {'type': 'oauth', 'provider': 'openai', 'accountId': 'made-up-account', **pair}}}
        with contextlib.closing(sqlite3.connect(self.config['openclaw_state'])) as db, db:
            for key, value in (('auth.sharedStore', {'location': 'state-db'}), ('authProfiles.store', store)):
                db.execute('INSERT INTO config_machine_state(state_key,value_json,updated_at_ms) VALUES(?,?,?) '
                           'ON CONFLICT(state_key) DO UPDATE SET value_json=excluded.value_json', (key, json.dumps(value), int(time.time() * 1000)))


@unittest.skipUnless(package(), 'OpenClaw is not installed here')
@unittest.skipIf(SEALED, 'already in one')
class InANetworkOfItsOwn(unittest.TestCase):
    """The pinned OpenClaw in every full test run, the newest one every week."""

    def test_what_an_update_could_break(self):
        if not package():
            self.skipTest('no OpenClaw installed')
        if (Path.home() / '.local/share/personal-assistant').exists():
            self.skipTest('a Machine lives here (sealed.sh)')
        if subprocess.run(['unshare', '--map-root-user', '--net', '--mount', 'ip', 'link', 'set', 'lo', 'up'], capture_output=True).returncode:
            self.skipTest('this computer allows no network of its own')
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
            done = subprocess.run(['bash', str(ROOT / 'evals/own-loop/sealed.sh'), folder, *(f'ThroughOpenClaw.{name}' for name in (
                'test_a_whole_run', 'test_a_picture_in_a_chat', 'test_a_short_call_with_a_level', 'test_openclaw_renews_the_sign_in', 'test_the_limit_is_reached'))], capture_output=True, text=True, timeout=900,
                env={**os.environ, 'LEAN': '1', 'OPENCLAW_MJS': str(package() / 'openclaw.mjs')})
        self.assertEqual(done.returncode, 0, done.stderr[-4000:])


@unittest.skipUnless(SEALED, 'only where OpenAI has our address (evals/own-loop/sealed.sh)')
class ThroughOpenClaw(test_own_loop.Base):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        holder = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        cls.addClassCleanup(holder.cleanup)
        cls.openai = OpenAI()
        cls.gateway = Gateway(holder.name, cls.openai)
        cls.addClassCleanup(cls.gateway.stop, signal.SIGKILL)
        cls.gateway.start()  # makes its database
        cls.gateway.ready()
        cls.anew(cls.openai.pair())

    @classmethod
    def anew(cls, pair=None, how=signal.SIGTERM):
        cls.gateway.stop(how)
        if pair:
            cls.gateway.sign_in(pair)
        cls.gateway.start()
        cls.gateway.ready()
        routes._there.clear()

    def setUp(self):
        super().setUp()
        self.openai.calls.clear()
        self.openai.renewals.clear()
        self.openai.cut.clear()
        self.openai.refuses, self.openai.away = None, False
        if self.openai.signed_out:  # a test before this one failed there
            self.openai.signed_out = False
            self.anew(self.openai.pair())
        routes._there.clear()
        self.enterContext(mock.patch.object(routes.openclaw_gateway, 'port', return_value=self.gateway.port))  # never this computer's own
        self.enterContext(mock.patch.dict(routes.CHECKED, openclaw='a test'))

    def app(self, fake, **config):
        app = super().app(fake)
        self.openai.model = fake.server.server_port
        app.config = {**self.gateway.config, **config}
        return app

    def chat(self, fake, **config):
        return test_engine_documents.chat(self, self.app(fake, openclaw_off='lean', **config))

    def saves(self, body):
        """Looks, saves, says so: by what the run holds, so it goes on where it was."""
        had = [json.loads(i['arguments'])['action'] for i in body['input'] if i['type'] == 'function_call']
        return [says('Saved.')] if 'prepare' in had else [calls('prepare', 2, body='x')] if 'events' in had else [calls('events', 1, event_ids=[1])]

    def test_a_whole_run(self):
        thought = {'type': 'reasoning', 'id': 'rs_1', 'summary': [], 'encrypted_content': 'made-up-thought'}
        for _ in range(TIMES):
            self.job, self.done = uuid.uuid4().hex, []
            fake = FakeModel([thought, calls('events', 1, event_ids=[1]), calls('graph', 2, about='Dana')], [calls('prepare', 3, body='x')], [says('Saved.')])
            result = self.go(fake)
            self.assertEqual((result.status, result.text), ('ok', 'Saved.'))
            self.assertEqual(self.ran(), ['events', 'graph', 'prepare'])
            first, second = fake.asked[:2]
            text = json.dumps(first)
            self.assertNotIn('running inside OpenClaw', text)
            self.assertNotIn('Temporal Context', text)
            self.assertEqual([t['name'] for t in first['tools']], [t['name'] for t in second['tools']])
            self.assertEqual([i['type'] for i in second['input'] if i.get('role') not in ('developer', 'system')],
                             ['message', 'reasoning', 'function_call', 'function_call', 'function_call_output', 'function_call_output'])
            self.assertEqual(first['prompt_cache_key'], second['prompt_cache_key'])
            self.assertEqual((first['store'], first['stream']), (False, True))
            before = [i for i in first['input']]
            self.assertEqual(second['input'][:len(before)], before)  # only added to: the prompt cache holds
            self.assertGreater(result.tokens_in, 0)

    def test_a_picture_in_a_chat(self):
        """From the owner's message to OpenAI: the file they added, as the app keeps it, and one the model reads itself."""
        self.config = {**self.gateway.config, 'database': str(self.folder / 'events.sqlite')}
        (Path(self.gateway.config['openclaw_workspace']) / 'other.png').write_bytes(test_engine_documents.png(50, 60))
        fake = FakeModel([test_engine_documents.reads('other.png')], [says('A lamp and a chair.')])
        self.assertEqual(self.chat(fake)['status'], 'ok')
        first, second = [call['body'] for call in self.openai.calls]
        added = 'data:image/png;base64,' + test_engine_documents.SENT
        self.assertEqual([p.get('image_url') for i in first['input'] if i.get('role') == 'user' for p in i['content'] if p['type'] == 'input_image'], [added])
        self.assertIn(added, json.dumps(second))
        self.assertEqual([p['type'] for p in second['input'][-1]['output']], ['input_text', 'input_image'])
        self.assertNotIn("can't be shown", json.dumps(second['input']))

    def test_a_short_call_with_a_level(self):
        fake = FakeModel([says('TRUE')])
        app = self.app(fake)
        self.assertEqual(once.run(app.config, 'Is this true?', 'openai/gpt-6-luna', 'low', engine=self.engine), 'TRUE')
        self.assertEqual((fake.asked[0]['model'], fake.asked[0]['reasoning']['effort'], fake.asked[0].get('tools') or []), ('gpt-6-luna', 'low', []))

    def test_what_is_answered_comes_as_it_is_written(self):
        """Its words while it writes them, not at the end."""
        came = []

        def slowly(handler, body):
            handler.send_response(200)
            handler.end_headers()

            def event(data):
                handler.wfile.write(f"data: {json.dumps(data)}\n\n".encode())
                handler.wfile.flush()
            item = says('One two three.')
            event({'type': 'response.output_item.added', 'output_index': 0, 'item': {**item, 'content': []}})
            event({'type': 'response.content_part.added', 'output_index': 0, 'content_index': 0, 'part': {'type': 'output_text', 'text': '', 'annotations': []}})
            for word in ('One ', 'two ', 'three.'):
                event({'type': 'response.output_text.delta', 'output_index': 0, 'content_index': 0, 'delta': word})
                time.sleep(0.4)
            event({'type': 'response.output_item.done', 'output_index': 0, 'item': item})
            event({'type': 'response.completed', 'response': {'status': 'completed', 'usage': {'input_tokens': 100, 'output_tokens': 5}}})
        self.app(FakeModel(slowly))
        way = routes.route(self.gateway.config)
        ask = http.client.HTTPConnection('127.0.0.1', self.gateway.port, timeout=30)
        ask.request('POST', routes.THROUGH + '/responses', json.dumps({'model': MODEL, 'input': [{'type': 'message', 'role': 'user', 'content': [{'type': 'input_text', 'text': 'Hi'}]}]}),
                    {'Authorization': 'Bearer ' + way.key})
        answer = ask.getresponse()
        while line := answer.readline():
            if b'"response.output_text.delta"' in line and line.startswith(b'data'):
                came.append(time.monotonic())
        self.assertEqual(len(came), 3)
        self.assertGreater(came[2] - came[0], 0.5)

    def test_only_for_the_app(self):
        self.app(FakeModel())
        key = routes.through_key(self.gateway.config)

        def ask(**heads):
            to = http.client.HTTPConnection('127.0.0.1', self.gateway.port, timeout=30)
            to.request('GET', routes.THROUGH + '/responses', headers=heads)
            return to.getresponse().status
        self.assertEqual(ask(Authorization='Bearer ' + key), 200)
        self.assertEqual(ask(), 404)
        self.assertEqual(ask(Authorization='Bearer made-up'), 404)  # the Gateway's own token opens nothing here
        self.assertEqual(ask(**{'Authorization': 'Bearer ' + key, 'X-Forwarded-For': '1.2.3.4'}), 404)
        self.assertEqual(ask(**{'Authorization': 'Bearer ' + key, 'Origin': 'https://example.com'}), 404)

    def test_several_at_once(self):
        for _ in range(TIMES):
            def later(handler, body):
                time.sleep(0.3)
                return self.saves(body)
            app, jobs = self.app(FakeModel(*[later] * 18)), [uuid.uuid4().hex for _ in range(6)]
            runs = runner.Runner(app, self.engine)
            for job in jobs:
                runs.handle({'action': 'start', 'job_id': job, 'message': 'Do it'})
            self.assertEqual({self.end(runs, job)['status'] for job in jobs}, {'ok'})

    def end(self, runs, job, within=120):
        until = time.monotonic() + within
        while time.monotonic() < until:
            receipt = runs.handle({'action': 'status', 'job_id': job})
            if receipt['status'] != 'pending':
                return receipt
            time.sleep(0.05)
        self.fail('still running')

    def test_stopped_halfway(self):
        for _ in range(TIMES):
            asked, over = threading.Event(), threading.Event()

            def endless(handler, body):
                handler.send_response(200)
                handler.end_headers()
                asked.set()
                try:
                    for _ in range(600):
                        handler.wfile.write(b'data: {"type":"response.in_progress"}\n\n')
                        handler.wfile.flush()
                        time.sleep(0.05)
                except OSError:
                    over.set()
            runs = runner.Runner(self.app(FakeModel(endless)), self.engine)
            self.job = uuid.uuid4().hex
            runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
            self.assertTrue(asked.wait(30))
            runs.handle({'action': 'stop', 'job_id': self.job})
            self.assertEqual(self.end(runs, self.job)['status'], 'aborted')
            self.assertTrue(over.wait(5), 'OpenAI still writes for a run that was stopped')

    def test_the_limit_is_reached(self):
        for _ in range(TIMES):
            self.job = uuid.uuid4().hex
            self.openai.refuses = (429, {'error': {'type': 'usage_limit_reached', 'message': 'The usage limit has been reached', 'plan_type': 'free', 'resets_in_seconds': 3600}})
            runs = runner.Runner(self.app(FakeModel()), self.engine)
            runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
            receipt = self.end(runs, self.job)
            self.assertEqual((receipt['status'], receipt['error']), ('error', 'usage_limited'))
            self.assertEqual(self.ran(), [])
            self.openai.refuses = None

    def test_a_to_do_waits_until_the_limit_lifts_and_goes_on_where_it_was(self):
        """The whole app: the plan is used up halfway a to-do. It waits until the moment OpenAI named, the person sees which limit and until when, and it goes on in
        the same conversation without looking up again what it had."""
        lifts = int(time.time()) + 3600

        def last_one(_, body):  # answers, and the plan is used up from the next call on
            self.openai.refuses = (429, {'error': {'type': 'usage_limit_reached', 'message': 'The usage limit has been reached', 'plan_type': 'plus', 'resets_at': lifts}})
            return [calls('events', 1, event_ids=[1])]
        fake = FakeModel(last_one)
        self.addCleanup(fake.close)
        self.openai.model = fake.server.server_port
        (self.gateway.data / 'skills-catalog.json').write_text('{"skills": []}')  # as the app writes it once it knows OpenClaw's skills
        app = object.__new__(machine_main.App)
        app.config = {**self.gateway.config, 'accounts': []}
        app.store = machine_main.Store(app.config['database'])
        app.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': machine_main.now(), 'title': 'Evidence',
                                            'body': 'Made-up evidence', 'metadata': {}, 'deleted': False}])
        sid = app.store.suggest('task:limit', 'Prepare a useful draft', 'I can draft this.', [1])['id']
        app.store.decide(sid, 'accept', '', 'click', 'dashboard')

        def prep():
            with app.store.connect() as db:
                return dict(db.execute('SELECT * FROM preparations WHERE suggestion_id=?', (sid,)).fetchone())

        def steps(until, within=60):
            end = time.monotonic() + within
            while not until(prep()):
                self.assertLess(time.monotonic(), end, prep())
                app.preparation_step()
                time.sleep(0.2)
        with mock.patch.object(host, 'of', return_value=self.engine), mock.patch('machine.app.preparation.node_bin', side_effect=AssertionError('it went to OpenClaw')):
            steps(lambda row: row['error'] == 'usage_limited')
            row, asked = prep(), len(self.openai.calls)
            self.assertEqual((row['status'], row['auto_retries']), ('queued', 0))
            self.assertAlmostEqual(dt.datetime.fromisoformat(row['retry_at']).timestamp(), lifts, delta=5)
            pause = app.model_pause()
            self.assertAlmostEqual(pause['until'], lifts, delta=5)
            self.assertIn('ChatGPT', pause['name'])
            for _ in range(5):
                app.preparation_step()
            self.assertEqual((len(self.openai.calls), prep()['status']), (asked, 'queued'))  # not one call more while it waits
            # The limit is over
            self.openai.refuses, app.usage_limit = None, None
            with app.store.connect() as db:
                db.execute('UPDATE preparations SET retry_at=? WHERE suggestion_id=?', (machine_main.now(), sid))
            steps(lambda row: len(self.openai.calls) > asked)
        self.assertEqual(prep()['session_job_id'], row['session_job_id'])
        went_on = [i['type'] for i in self.openai.calls[-1]['body']['input']]
        self.assertIn('function_call_output', went_on)  # what it had looked up is still there

    def test_openclaw_ends_in_the_middle(self):
        """Restarted or killed between a run's look and its save: the run ends, and what it saved it saved once."""
        for how in (signal.SIGTERM, signal.SIGKILL) * TIMES:
            with self.subTest(how):
                self.job, self.done = uuid.uuid4().hex, []
                at = threading.Event()

                def slow(handler, body):
                    step = self.saves(body)
                    if step[0]['type'] == 'function_call' and 'prepare' in step[0]['arguments']:
                        at.set()
                        time.sleep(1.5)
                    return step
                runs = runner.Runner(self.app(FakeModel(*[slow] * 40)), self.engine)
                runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
                self.assertTrue(at.wait(60))
                began = time.monotonic()
                self.anew(how=how)
                receipt = self.end(runs, self.job, 300)
                print('OpenClaw', how.name, 'in a run:', receipt['status'], receipt.get('error', ''), 'after', round(time.monotonic() - began), 's; saves', self.ran().count('prepare'))
                self.assertLessEqual(self.ran().count('prepare'), 1)
                self.assertIn(receipt['status'], ('ok', 'error'))
                self.assertEqual(receipt['status'] == 'ok', self.ran().count('prepare') == 1)

    def test_openclaw_is_not_there(self):
        """Then no run starts here: it is OpenClaw's from the start."""
        self.app(FakeModel())
        self.assertEqual(routes.route(self.gateway.config).kind(), 'openclaw')
        self.assertIsNone(routes.route({**self.gateway.config, 'own_loop_through_openclaw': False}))
        self.gateway.stop()
        routes._there.clear()
        self.assertIsNone(routes.route(self.gateway.config))
        self.anew()
        self.assertEqual(routes.route(self.gateway.config).kind(), 'openclaw')

    def test_openclaw_renews_the_sign_in(self):
        """Its end near, six runs at once: renewed once, by OpenClaw, and every run goes on."""
        for _ in range(TIMES):
            self.anew(self.openai.pair(60))
            self.openai.renewals.clear()
            jobs, runs = [uuid.uuid4().hex for _ in range(6)], runner.Runner(self.app(FakeModel(*[lambda handler, body: self.saves(body)] * 18)), self.engine)
            for job in jobs:
                runs.handle({'action': 'start', 'job_id': job, 'message': 'Do it'})
            self.assertEqual({self.end(runs, job)['status'] for job in jobs}, {'ok'})
            self.assertEqual(len(self.openai.renewals), 1)

    def raw(self):
        to = http.client.HTTPConnection('127.0.0.1', self.gateway.port, timeout=60)
        to.request('POST', routes.THROUGH + '/responses', json.dumps({'model': MODEL, 'input': [{'type': 'message', 'role': 'user', 'content': [{'type': 'input_text', 'text': 'Hi'}]}]}),
                   {'Authorization': 'Bearer ' + routes.through_key(self.gateway.config)})
        answer = to.getresponse()
        said = answer.read().decode()
        print('OpenClaw said:', answer.status, said[:400] if answer.status != 200 else '')
        return answer.status, said

    def test_the_renewal_fails_once(self):
        """OpenAI's sign-in is away for a moment. OpenClaw then gives the sign-in up for good, for its own runs too: ours say so, and
        a new one works."""
        for _ in range(TIMES):
            self.anew(self.openai.pair(60))
            self.app(FakeModel([says('Hi.')]))
            self.openai.away, self.openai.live = True, set()
            self.assertGreaterEqual(self.raw()[0], 500)
            self.openai.away = False
            self.assertEqual([self.raw()[0] for _ in range(2)], [401] * 2)
            self.anew(self.openai.pair())
            self.assertEqual(self.raw()[0], 200)

    def test_signed_out_and_in_again(self):
        for _ in range(TIMES):
            self.anew(self.openai.pair(60))
            self.openai.signed_out, self.openai.live = True, set()
            self.assertEqual([self.raw()[0] for _ in range(3)], [401] * 3)  # the first call finds out; the ones after it get other words
            self.job = uuid.uuid4().hex
            runs = runner.Runner(self.app(FakeModel()), self.engine)
            runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
            receipt = self.end(runs, self.job)
            self.assertEqual((receipt['status'], receipt['error'], receipt['reason']), ('error', 'auth_failed', 'auth_failed'))
            self.openai.signed_out = False
            self.anew(self.openai.pair())
            self.job = uuid.uuid4().hex
            self.assertEqual(self.go(FakeModel(*[lambda handler, body: self.saves(body)] * 3)).status, 'ok')


if __name__ == '__main__':
    unittest.main()
