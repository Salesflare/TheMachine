"""The sign-in service as a running part of the Machine (docs/credential-broker.md): its unit, the quiet moment it
waits for before it pauses OpenClaw, its health for Settings and ops, and the one-shot turns that take the ChatGPT
sign-in straight from it. Only made-up tokens, a fake OAuth server and a fake OpenClaw (tests/test_credential_broker.py):
nothing here reads a real sign-in, a real keyring or a real OpenClaw, and nothing starts or stops a real unit.

Covered: OpenClaw is never paused while a to-do run, a review or a chat turn runs (any time of day otherwise); a
rotation waits for a quiet moment unless urgent, and its copy waits even then; take-over and hand-back wait for a
quiet moment (or --now); the app's caller; health states; the Settings line, Needs you and the error feed; a turn
through the service, its fallback when the service is down, off, refusing or late, and no access token sent after
its end; the unit and its restart after an update."""
import contextlib
import datetime
import io
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
import unittest
import unittest.mock
import urllib.error
from pathlib import Path
from types import SimpleNamespace

from test_credential_broker import DAY, Base
import help_chat
import installer
import model_direct
import model_service
import service
from machine.app import status as app_status
from machine.credentials import APP_CALLER, APP_TOKEN, CHATGPT, handover, health, quiet
from machine.credentials import __main__ as cli
from machine.credentials.broker import Refused, runtime_socket, serve
from machine.credentials.openclaw_side import Busy, Side
from machine.credentials.vault import FileKey

ROOT = Path(__file__).resolve().parent.parent


def openclaw_db(path, heads=(), runs=()):
    """OpenClaw 2026.11's shared database, the two tables quiet.py reads (times in ms)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with contextlib.closing(sqlite3.connect(path)) as db:
        db.execute('CREATE TABLE IF NOT EXISTS session_state_heads(session_key TEXT PRIMARY KEY, updated_at INTEGER)')
        db.execute('CREATE TABLE IF NOT EXISTS task_runs(task_id TEXT PRIMARY KEY, status TEXT, created_at INTEGER, '
                   'started_at INTEGER, ended_at INTEGER, last_event_at INTEGER)')
        db.executemany('INSERT INTO session_state_heads VALUES (?,?)', heads)
        db.executemany('INSERT INTO task_runs VALUES (?,?,?,?,?,?)', runs)
        db.commit()
    return path


class QuietTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix='quiet-test-'))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.now = 1_800_000_000.0
        self.ms = int(self.now * 1000)

    def config(self, **extra):
        return {'openclaw_state': str(self.tmp / 'state' / 'openclaw.sqlite'), **extra}

    def test_a_chat_turn_or_a_task_run_holds_the_pause_back(self):
        config = self.config()
        path = Path(config['openclaw_state'])
        openclaw_db(path, heads=[('old', self.ms - 3600_000)])
        self.assertIsNone(quiet.openclaw_busy(config, lambda: self.now))
        openclaw_db(path, heads=[('telegram', self.ms - 20_000)])  # the owner's chat answered 20 s ago
        self.assertEqual(quiet.openclaw_busy(config, lambda: self.now), 'chat_turn')
        self.assertIsNone(quiet.openclaw_busy(config, lambda: self.now + quiet.SESSION_QUIET + 30))

    def test_a_task_run_counts_until_it_ends_or_goes_stale(self):
        config = self.config()
        path = openclaw_db(Path(config['openclaw_state']),
                           runs=[('done', 'succeeded', self.ms - 60_000, self.ms - 60_000, self.ms - 1000, self.ms - 1000)])
        self.assertIsNone(quiet.openclaw_busy(config, lambda: self.now))
        openclaw_db(path, runs=[('job', 'running', self.ms - 600_000, self.ms - 600_000, None, self.ms - 120_000)])
        self.assertEqual(quiet.openclaw_busy(config, lambda: self.now), 'task_run')
        later = self.now + quiet.TASK_STALE + 60  # a run whose process died without ending it no longer holds it back
        self.assertIsNone(quiet.openclaw_busy(config, lambda: later))

    def test_unreadable_database_fails_closed_and_session_files_still_count(self):
        config = self.config()
        Path(config['openclaw_state']).parent.mkdir(parents=True)
        Path(config['openclaw_state']).write_bytes(b'not a database' * 100)
        self.assertEqual(quiet.openclaw_busy(config, lambda: self.now), 'unknown')
        files = {'openclaw_state': ''}  # an OpenClaw that keeps sessions as files
        with unittest.mock.patch.dict(os.environ, {'OPENCLAW_STATE_DIR': str(self.tmp / 'files')}):
            transcript = self.tmp / 'files' / 'agents' / 'main' / 'sessions' / 's.jsonl'
            transcript.parent.mkdir(parents=True)
            transcript.write_text('{}\n')
            self.assertEqual(quiet.openclaw_busy(files, time.time), 'chat_turn')
            self.assertIsNone(quiet.openclaw_busy(files, lambda: time.time() + quiet.SESSION_QUIET + 30))

    def test_a_running_review_holds_it_back(self):
        path = self.tmp / 'assistant.db'
        with contextlib.closing(sqlite3.connect(path)) as db:
            db.execute('CREATE TABLE review_runs(id TEXT, status TEXT, updated_at TEXT)')
            db.execute("INSERT INTO review_runs VALUES ('a', 'done', datetime('now'))")
            db.commit()
        self.assertIsNone(quiet.review_busy({'database': str(path)}))
        with contextlib.closing(sqlite3.connect(path)) as db:
            db.execute("INSERT INTO review_runs VALUES ('b', 'running', datetime('now', '-3 hours'))")  # stale
            db.commit()
        self.assertIsNone(quiet.review_busy({'database': str(path)}))
        with contextlib.closing(sqlite3.connect(path)) as db:
            db.execute("INSERT INTO review_runs VALUES ('c', 'running', datetime('now'))")
            db.commit()
        self.assertEqual(quiet.review_busy({'database': str(path)}), 'review_running')
        empty = self.tmp / 'empty.db'
        sqlite3.connect(empty).close()
        self.assertIsNone(quiet.review_busy({'database': str(empty)}))  # no reviews table yet

    def test_the_apps_own_work_from_its_busy_check_failing_closed(self):
        calls = []

        def run(code):
            def answer(command, **kwargs):
                calls.append(command)
                if code is None:
                    raise subprocess.TimeoutExpired(command, 60)
                return SimpleNamespace(returncode=code)
            return answer
        self.assertIsNone(quiet.app_busy({}, run(0)))
        self.assertEqual(quiet.app_busy({}, run(3)), 'work_running')  # a to-do run, a send, a preparation
        self.assertEqual(quiet.app_busy({}, run(1)), 'unknown')
        self.assertEqual(quiet.app_busy({}, run(None)), 'unknown')
        self.assertEqual(quiet.app_busy({'_config_path': '/x/config.json'}, run(0)), None)
        self.assertEqual(calls[-1][1:], [str(ROOT / 'cli.py'), '--config', '/x/config.json', 'busy'])

    def test_busy_is_a_quiet_moment_at_any_hour(self):
        config = self.config()
        openclaw_db(Path(config['openclaw_state']))
        for hour in (3, 11, 15, 22):  # no window: the hour never matters, only work running
            self.assertTrue(cli.in_window({}, datetime.datetime(2026, 11, 30, hour, 0)))
        self.assertIsNone(quiet.busy(config, lambda *a, **k: SimpleNamespace(returncode=0), lambda: self.now))
        self.assertEqual(quiet.busy(config, lambda *a, **k: SimpleNamespace(returncode=3), lambda: self.now),
                         'work_running')


class QuietMomentTest(Base):
    """The service with OpenClaw at work: never paused then; the pause comes at the next quiet moment."""

    def setUp(self):
        super().setUp()
        self.why = [None]
        self.openclaw.side.quiet = lambda: self.why[0]

    def stops(self):
        return sum(1 for command in self.openclaw.commands if command[0] == 'pause')

    def test_pause_refused_while_work_runs(self):
        for why in ('chat_turn', 'task_run', 'work_running', 'review_running', 'unknown'):
            self.why[0] = why
            with self.assertRaises(Busy):
                self.openclaw.side.pause()
        self.assertEqual(self.stops(), 0)
        self.assertTrue(self.openclaw.running)
        self.openclaw.side.quiet = lambda: 1 / 0  # a check that breaks counts as busy
        with self.assertRaises(Busy):
            self.openclaw.side.pause()
        self.openclaw.side.force = True  # --now
        self.openclaw.side.pause()
        self.assertEqual(self.stops(), 1)
        self.openclaw.side.resume()

    def test_take_over_waits_for_a_quiet_moment_with_nothing_changed(self):
        self.why[0] = 'task_run'
        with self.assertRaises(handover.HandoverError) as raised:
            handover.take_over(self.broker, self.openclaw.side, self.prove, now=lambda: self.clock[0])
        self.assertTrue(raised.exception.busy)
        self.assertEqual(self.stops(), 0)
        self.assertTrue(self.openclaw.running)  # never stopped (the defensive start after a rollback finds it running)
        self.assertEqual(handover.owner(self.broker), 'openclaw')
        self.assertFalse((self.broker.vault.base / handover.PAUSED_MARK).exists())
        self.assert_signed_in()
        self.why[0] = None
        self.take_over()
        self.assertEqual(self.stops(), 1)

    def main(self, *argv):
        config = {**self.openclaw.config, 'credential_broker': True, 'credential_broker_dir': str(self.tmp / 'vault')}
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            code = cli.main(list(argv), config=config, side=self.openclaw.side, key_source=FileKey(self.key_path),
                            prove=self.prove)
        return code, out.getvalue()

    def test_commands_wait_then_give_up_or_go_now(self):
        self.why[0] = 'chat_turn'
        self.assertEqual(self.main('take-over', '--wait', '0'), (1, ''))
        self.assertEqual(self.stops(), 0)
        self.assertEqual(self.main('take-over', '--now'), (0, 'take-over: done\n'))
        self.assertEqual(self.stops(), 1)
        self.openclaw.side.force = False
        self.assertEqual(self.main('hand-back', '--wait', '0'), (1, ''))
        self.assertEqual(self.stops(), 1)
        self.why[0] = None
        self.assertEqual(self.main('hand-back'), (0, 'hand-back: done\n'))
        self.assert_signed_in()

    def test_when_quiet_tries_again_until_the_deadline(self):
        clock, slept, tries = [0.0], [], []

        def sleep(seconds):
            slept.append(seconds)
            clock[0] += seconds

        def move():
            tries.append(1)
            if len(tries) < 3:
                error = handover.HandoverError('busy')
                error.busy = True
                raise error
            return 'done'
        self.assertEqual(cli.when_quiet(move, 60, self.lines.append, sleep, lambda: clock[0]), 'done')
        self.assertEqual(slept, [cli.MOVE_POLL] * 2)
        always = handover.HandoverError('busy')
        always.busy = True
        busy_move = unittest.mock.Mock(side_effect=always)
        with self.assertRaises(handover.HandoverError):  # still busy at the deadline: gives up, nothing changed
            cli.when_quiet(busy_move, 20, self.lines.append, sleep, lambda: clock[0])
        self.assertEqual(busy_move.call_count, 2)
        failed = handover.HandoverError('failed')  # a real failure is never tried again
        with self.assertRaises(handover.HandoverError):
            cli.when_quiet(unittest.mock.Mock(side_effect=failed), 600, self.lines.append, sleep, lambda: clock[0])

    def test_renewal_at_any_hour_but_never_during_a_run(self):
        self.take_over()
        side = self.openclaw.side
        gated = self.make(gate=lambda name, record: cli.rotation_gate({}, side))
        self.clock[0] += 6 * DAY  # due: early, so there are days of quiet moments left
        self.why[0] = 'task_run'
        self.assertEqual(gated.refresh(CHATGPT), 'waiting')
        self.assertEqual(self.stops(), 1)  # only the take-over
        self.why[0] = None
        self.assertEqual(gated.refresh(CHATGPT), 'rotated')  # a quiet moment, whatever the hour
        self.assertEqual(self.stops(), 2)
        self.assert_signed_in()

    def test_urgent_renewal_goes_but_its_copy_waits_for_a_quiet_moment(self):
        self.take_over()
        side = self.openclaw.side
        gated = self.make(gate=lambda name, record: cli.rotation_gate({}, side))
        self.clock[0] += 9.5 * DAY  # less than a day left: renewed even while work runs
        self.why[0] = 'chat_turn'
        self.assertEqual(gated.refresh(CHATGPT), 'rotated')
        self.assertEqual(self.stops(), 1)  # OpenClaw was not paused for the copy
        record = self.record(gated)
        self.assertTrue(record['openclaw_behind'])
        self.assertTrue(record['waiting_since'])
        self.assertFalse(gated.hand_on(CHATGPT))  # still busy: one event for the whole wait
        events = [e['kind'] for e in self.doc()['events']]
        self.assertEqual(events.count('hand_on_waiting'), 1)
        self.assertNotIn('hand_on_failed', events)
        self.assertTrue(any('waits' in line for line in self.lines))
        self.why[0] = None
        self.assertTrue(gated.hand_on(CHATGPT))
        self.assertEqual(self.stops(), 2)
        self.assertIsNone(self.record(gated)['openclaw_behind'])
        self.assertNotIn('waiting_since', self.record(gated))
        self.assert_signed_in()

    def test_the_apps_caller_is_made_once_and_again_when_lost(self):
        base = self.tmp / 'vault'
        path = cli.ensure_app_caller(self.broker, base)
        self.assertEqual(path, base / APP_TOKEN)
        self.assertEqual(os.stat(path).st_mode & 0o777, 0o600)
        first = path.read_text()
        cli.ensure_app_caller(self.broker, base)
        self.assertEqual(path.read_text(), first)
        self.assertEqual(self.broker.caller_for(first)[1]['scopes'], [CHATGPT])
        self.broker.remove_caller(APP_CALLER)
        cli.ensure_app_caller(self.broker, base)
        self.assertNotEqual(path.read_text(), first)


class HealthTest(Base):
    def config(self):
        return {'credential_broker': True, 'credential_broker_dir': str(self.tmp / 'vault')}

    def test_states_never_a_value(self):
        self.assertIsNone(health.report({}))
        config = self.config()
        self.assertEqual(health.report(config, alive=lambda: False)['state'], 'down')
        self.broker.write_status()
        self.assertEqual(health.report(config, alive=lambda: True)['state'], 'ready')
        self.take_over()
        self.broker.write_status()
        view = health.report(config, alive=lambda: True)
        self.assertEqual((view['state'], view['owner'], view['signed_in']), ('kept', 'broker', True))
        secrets = [v for v in json.dumps(self.doc()).split('"') if v.startswith(('rt_fake_', 'eyJ'))]
        self.assertTrue(secrets)
        self.assertFalse([s for s in secrets if s in json.dumps(view)])
        with self.broker.memory:
            self.broker.doc['credentials'][CHATGPT]['failures'] = health.FAILING
        self.broker.write_status()
        self.assertEqual(health.report(config, alive=lambda: True)['state'], 'failing')
        with self.broker.memory:
            self.broker.doc['credentials'][CHATGPT]['state'] = 'revoked'
        self.broker.alerts.append({'kind': 'signed_out', 'at': int(time.time())})
        self.broker.alerts.append({'kind': 'signed_out_old', 'at': int(time.time())})
        self.broker.write_status()
        view = health.report(config, alive=lambda: True)
        self.assertEqual((view['state'], view['alerts']), ('signed_out', ['signed_out']))


class StatusTest(unittest.TestCase):
    def setUp(self):
        app_status._service.update(at=0.0, view=None, state=None)
        self.addCleanup(app_status._service.update, at=0.0, view=None, state=None)

    def test_settings_line_needs_you_and_the_error_feed(self):
        store = unittest.mock.Mock()
        clock = [1000.0]
        views = iter([{'state': 'down'}, {'state': 'down'}, {'state': 'kept'}, {'state': 'failing'}])
        with unittest.mock.patch.object(app_status.credentials_health, 'report', lambda config: next(views)):
            self.assertEqual(app_status.sign_in_service({}, store, lambda: clock[0])['state'], 'down')
            self.assertEqual(app_status.sign_in_service({}, store, lambda: clock[0] + 5)['state'], 'down')  # cached
            for step in (1, 2, 3):
                app_status.sign_in_service({}, store, lambda: clock[0] + step * app_status.SERVICE_EVERY)
        self.assertEqual([c.args[2] for c in store.record_error.call_args_list],
                         ['sign-in service down', 'sign-in service failing'])  # once per change, a code only
        with unittest.mock.patch.object(app_status.credentials_health, 'report', lambda config: None):
            app_status._service.update(at=0.0)
            self.assertIsNone(app_status.chatgpt_signin_item({}, ''))
        with unittest.mock.patch.object(app_status.credentials_health, 'report', lambda config: {'state': 'signed_out'}):
            app_status._service.update(at=0.0)
            item = app_status.chatgpt_signin_item({}, 'https://example.invalid/manage')
        self.assertEqual((item['id'], item['url'], item['stay']), ('chatgpt-signed-out', 'https://example.invalid/manage#model', True))

    def test_a_broken_report_never_breaks_the_dashboard(self):
        with unittest.mock.patch.object(app_status.credentials_health, 'report', unittest.mock.Mock(side_effect=OSError)):
            self.assertIsNone(app_status.sign_in_service({}, None))

    def test_settings_shows_the_line_from_status(self):
        source = (ROOT / 'dashboard' / 'settings-notify.js').read_text()
        self.assertIn("state.sign_in_service?.state", source)
        strings = json.loads((ROOT / 'i18n' / 'en.json').read_text())
        for text in ('Kept signed in by The Machine', 'Sign-in service not running', 'Renewing the sign-in keeps failing',
                     'ChatGPT is signed out, so nothing new gets checked or prepared.'):
            self.assertIn(text, strings)
            self.assertLessEqual(len(text), 70)  # short copy


def sse(*events):
    return io.BytesIO(b''.join(b'data: ' + json.dumps(e).encode() + b'\n\n' for e in events))


class DirectTest(Base):
    """One-shot turns on the ChatGPT sign-in straight from the service, and OpenClaw's path whenever it can't be sure."""

    def setUp(self):
        super().setUp()
        openclaw_json = self.tmp / 'openclaw.json'  # OpenClaw's main model on the ChatGPT sign-in
        openclaw_json.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': 'openai-codex/gpt-fake'}}}}))
        self.config = {'credential_broker': True, 'credential_broker_dir': str(self.tmp / 'vault'),
                       'openclaw_config': str(openclaw_json)}
        self.sent = []
        self.addCleanup(self.close_clients)

    def close_clients(self):
        for client in model_direct._clients.values():
            client.close()
        model_direct._clients.clear()

    def serving(self):
        self.take_over()
        cli.ensure_app_caller(self.broker, self.tmp / 'vault')
        server, _ = serve(self.broker, runtime_socket())
        self.addCleanup(lambda: (self.broker.stop.set(), self.broker.wake.set(), server.shutdown(), server.server_close()))

    def opener(self, *events, error=None):
        def open_(request, timeout):
            token = request.get_header('Authorization').removeprefix('Bearer ')
            self.sent.append({'live': token in self.oauth.valid_access, 'account': request.get_header('Chatgpt-account-id'),
                              'body': json.loads(request.data)})
            if error:
                raise error
            return sse(*events)
        return open_

    def test_a_turn_goes_straight_through_the_service(self):
        self.serving()
        answer = model_direct.run(self.config, 'Say hi', None, 'low', timeout=10, opener=self.opener(
            {'type': 'response.output_text.delta', 'delta': 'Hi'}, {'type': 'response.output_text.delta', 'delta': ' there'},
            {'type': 'response.completed', 'response': {}}))
        self.assertEqual(answer, 'Hi there')
        self.assertEqual(len(self.sent), 1)
        sent = self.sent[0]
        self.assertEqual((sent['live'], sent['account']), (True, 'acct-fake'))
        self.assertEqual((sent['body']['model'], sent['body']['reasoning'], sent['body']['stream']), ('gpt-fake', {'effort': 'low'}, True))
        completed = model_direct.run(self.config, 'Again', timeout=10, opener=self.opener(
            {'type': 'response.completed', 'response': {'output': [{'content': [{'type': 'output_text', 'text': 'Done'}]}]}}))
        self.assertEqual(completed, 'Done')

    def test_service_down_off_or_refusing_falls_back_with_nothing_sent(self):
        with self.assertRaises(model_direct.Down):  # no caller token yet
            model_direct.run(self.config, 'x', timeout=5, opener=self.opener())
        (self.tmp / 'vault').mkdir(exist_ok=True)
        (self.tmp / 'vault' / APP_TOKEN).write_text('made-up-caller-token')
        with self.assertRaises(model_direct.Down) as down:  # the service does not answer
            model_direct.run(self.config, 'x', timeout=5, opener=self.opener())
        self.assertEqual(str(down.exception), 'unavailable')
        self.serving()
        self.broker.remove_caller(APP_CALLER)
        (self.tmp / 'vault' / APP_TOKEN).write_text('made-up-caller-token')
        with self.assertRaisesRegex(model_direct.Down, 'unauthorized'):
            model_direct.run(self.config, 'x', timeout=5, opener=self.opener())
        self.assertEqual(self.sent, [])
        self.assertFalse(model_direct.takes({**self.config, 'credential_broker': False}))
        self.assertFalse(model_direct.takes(self.config, 'anthropic/claude-fake'))
        self.assertTrue(model_direct.takes(self.config, 'openai/gpt-fake'))

    def test_never_an_access_token_after_or_near_its_end(self):
        self.serving()
        ends = self.broker.get(self.broker.add_caller('look', [CHATGPT]), CHATGPT)['expires_at']
        for late in (ends - model_direct.MARGIN + 1, ends, ends + DAY):
            with self.assertRaisesRegex(model_direct.Down, 'ending'):
                model_direct.run(self.config, 'x', timeout=5, opener=self.opener(), now=lambda: late)
        self.assertEqual(self.sent, [])

    def test_an_error_before_any_answer_falls_back_but_a_started_answer_is_never_sent_again(self):
        self.serving()
        limit = urllib.error.HTTPError('https://example.invalid', 429, 'limit', {}, io.BytesIO(b'{}'))
        with self.assertRaisesRegex(model_direct.Down, 'http_429'):
            model_direct.run(self.config, 'x', timeout=5, opener=self.opener(error=limit))
        with self.assertRaises(model_direct.Down):
            model_direct.run(self.config, 'x', timeout=5, opener=self.opener(error=urllib.error.URLError(OSError('no route'))))
        with self.assertRaises(help_chat.Unavailable):  # it may be answering: never again
            model_direct.run(self.config, 'x', timeout=5, opener=self.opener(error=TimeoutError()))
        with self.assertRaises(help_chat.Unavailable):
            model_direct.run(self.config, 'x', timeout=5, opener=self.opener({'type': 'response.failed'}))

    def test_model_service_falls_back_to_openclaws_path(self):
        fallback = unittest.mock.Mock(return_value='from OpenClaw')
        with unittest.mock.patch.object(model_service, 'takes', lambda *a: False), \
                unittest.mock.patch.object(help_chat, 'openclaw_model_run', fallback):
            self.assertEqual(model_service.run(self.config, 'x', timeout=30), 'from OpenClaw')  # the service is down
            self.assertEqual(model_service.run({**self.config, 'credential_broker': False}, 'x', timeout=30), 'from OpenClaw')
            self.assertEqual(fallback.call_count, 2)
            self.assertLess(fallback.call_args_list[0].kwargs['timeout'], 30.01)
            with unittest.mock.patch.object(model_direct, 'run', return_value='direct'):
                self.assertEqual(model_service.run(self.config, 'x', timeout=30), 'direct')
            self.assertEqual(fallback.call_count, 2)
            with unittest.mock.patch.object(model_direct, 'run', side_effect=help_chat.Unavailable('sent')):
                with self.assertRaises(help_chat.Unavailable):  # sent already: never a second time on OpenClaw
                    model_service.run(self.config, 'x', timeout=30)
            self.assertEqual(fallback.call_count, 2)

    def test_refused_is_a_code_never_a_value(self):
        self.serving()
        token = (self.tmp / 'vault' / APP_TOKEN).read_text()
        with unittest.mock.patch.object(model_direct.Client, 'get', side_effect=Refused('signed_out')):
            with self.assertRaises(model_direct.Down) as down:
                model_direct.credential(self.config)
        self.assertNotIn(token, str(down.exception))


class UnitTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix='unit-test-'))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.paths = SimpleNamespace(config=self.tmp / 'config.json', unit=self.tmp / 'systemd' / 'the-machine.service',
                                     home=self.tmp)

    def test_unit_runs_this_checkout_so_an_update_restarts_it(self):
        text = installer.credentials_unit_text({'python': '/usr/bin/python3'}, self.paths)
        self.assertIn(f'ExecStart=/usr/bin/python3 {ROOT}/machine/credentials/__main__.py serve', text)
        self.assertIn('Before=openclaw-gateway.service', text)
        self.assertIn('Restart=on-failure', text)
        self.assertIn(f'ASSISTANT_CONFIG={self.paths.config}', text)
        path = self.tmp / installer.CREDENTIALS_UNIT
        path.write_text(text)
        self.assertTrue(service.runs_checkout(service.unit_program(path), ROOT))

    def test_install_enables_it_and_starts_it_only_with_the_flag(self):
        for config, start, expect in (({}, True, ['enable', installer.CREDENTIALS_UNIT]),
                                      ({'credential_broker': True}, True, ['enable', '--now', installer.CREDENTIALS_UNIT]),
                                      ({'credential_broker': True}, False, None)):
            runs = []
            with unittest.mock.patch.object(installer.service, 'manager', return_value='systemd'), \
                    unittest.mock.patch.object(installer, 'run', lambda c, **k: runs.append(c) or SimpleNamespace(returncode=0, stdout='', stderr='')), \
                    unittest.mock.patch.object(installer, 'say', lambda *a, **k: None):
                self.assertTrue(installer.install_credentials(config, {'systemctl': '/bin/systemctl'}, self.paths, start))
            self.assertTrue((self.paths.unit.parent / installer.CREDENTIALS_UNIT).exists())
            self.assertEqual(runs[-1][2:] if runs else None, expect)
        with unittest.mock.patch.object(installer.service, 'manager', return_value='launchd'):
            self.assertIsNone(installer.install_credentials({}, {'systemctl': None}, self.paths, True))

    def test_the_file_runs_by_its_path_and_ends_cleanly_with_the_flag_off(self):
        env = {'HOME': str(self.tmp), 'PATH': os.environ.get('PATH', ''), 'XDG_RUNTIME_DIR': str(self.tmp / 'xdg')}
        config = self.tmp / 'config.json'
        config.write_text('{}')
        for command in ('status', 'serve'):
            result = subprocess.run([sys.executable, str(ROOT / 'machine' / 'credentials' / '__main__.py'), '--config',
                                     str(config), command], cwd=self.tmp, env=env, capture_output=True, text=True, timeout=60)
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(subprocess.run(
            [sys.executable, str(ROOT / 'machine' / 'credentials' / '__main__.py'), '--config', str(config), 'status'],
            cwd=self.tmp, env=env, capture_output=True, text=True, timeout=60).stdout)['owner'], 'openclaw')


if __name__ == '__main__':
    unittest.main()
