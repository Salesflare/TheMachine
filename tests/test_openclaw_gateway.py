"""machine/openclaw_gateway.py: the Gateway's port (its unit first), whether it is starting, and the app's own
`openclaw` commands that wait for a starting Gateway instead of ending it (models.py, machine/help/chat.py, model_fallback.py).
No systemd and no OpenClaw: a fake `systemctl`."""
import http.server
import json
import os
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from machine.help import chat as help_chat
import model_check
import model_fallback
import models
from machine import openclaw_gateway as gw

UNIT = 'openclaw-gateway.service'


def systemctl(state='active', since=None, execstart='', environment='', units=('openclaw-tray.service', UNIT),
              sub='running', restarts=0):
    """A fake run for `systemctl --user`: list-unit-files lists `units`, show answers with these properties."""
    calls = []

    def run(args, **kw):
        calls.append(args)
        if args[:2] != ['systemctl', '--user']:
            raise AssertionError(f'not systemctl: {args}')
        if args[2] == 'list-unit-files':
            return SimpleNamespace(stdout=''.join(f'{u} enabled enabled\n' for u in units), returncode=0)
        at = str(int((since or 0) * 1e6))
        props = {'ActiveState': state, 'SubState': sub, 'NRestarts': str(restarts), 'ActiveEnterTimestampMonotonic': at,
                 'StateChangeTimestampMonotonic': at, 'ExecStart': execstart, 'Environment': environment}
        return SimpleNamespace(stdout=''.join(f'{k}={v}\n' for k, v in props.items()), returncode=0)
    run.calls = calls
    return run


class Up(unittest.TestCase):
    """What a real Gateway (2026.11.33) says while it starts, and after."""

    def test_the_port_alone_is_not_enough(self):
        said = {}

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                status, body = said['now']
                self.send_response(status)
                self.end_headers()
                self.wfile.write(body.encode())

            def log_message(self, *_):
                pass
        with http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler) as server:
            threading.Thread(target=server.serve_forever, daemon=True).start()
            for status, body, up in ((503, '{"ready":false,"coreReady":false,"failing":["startup-sidecars"]}', False), (200, '{"ready":true,"coreReady":true}', True),
                                     (503, '{"ready":false,"coreReady":true,"failing":["telegram"]}', True), (404, 'Not Found', True), (503, '{"ready":false}', True), (200, '[]', True)):
                with self.subTest(body):
                    said['now'] = status, body
                    self.assertEqual(gw.up(server.server_port), up)
            server.shutdown()
        self.assertFalse(gw.up(server.server_port))


class OnAMac(unittest.TestCase):
    """launchd doesn't say since when it runs; the age of its process does. launchctl and ps are stand-ins here."""

    def test_it_is_starting_while_its_process_is_young_and_not_done(self):
        def run(args, **_):
            return SimpleNamespace(returncode=0, stdout=age if args[0] == 'ps' else f'\tstate = {state}\n\tpid = 4711\n')
        with patch.object(gw, 'launchd', return_value=True), patch.object(gw, '_agents', return_value=[gw.AGENT]), patch.object(gw, '_agent', return_value={}):
            for age, state, done, expected in (('   00:12\n', 'running', False, True), ('00:12', 'running', True, False), ('05:12', 'running', False, False), ('01:00:12', 'running', False, False),
                                               ('2-01:00:12', 'running', False, False), ('', 'running', False, False), ('00:12', 'spawn scheduled', False, False)):
                with self.subTest(age=age, state=state, done=done):
                    self.assertEqual(gw.starting({}, run, lambda: done), expected)  # noqa: B023 - asked at once


class Port(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        state = Path(self.tmp.name) / 'state'
        state.mkdir()
        self.config = {'openclaw_state': str(state / 'openclaw.sqlite')}
        self.json = Path(self.tmp.name) / 'openclaw.json'
        env = patch.dict(os.environ)
        env.start()
        self.addCleanup(env.stop)
        os.environ.pop('OPENCLAW_GATEWAY_PORT', None)
        os.environ.pop('OPENCLAW_CONFIG_PATH', None)

    def test_the_units_own_port_comes_first(self):
        execstart = ('{ path=/usr/bin/node ; argv[]=/usr/bin/node /x/openclaw/dist/index.js gateway --port 18801 ; '
                     'ignore_errors=no ; start_time=[n/a] ; stop_time=[n/a] ; pid=0 ; code=(null) ; status=0/0 }')
        environment = 'HOME=/home/x OPENCLAW_GATEWAY_PORT=18802 "OTHER=a b"'
        self.json.write_text(json.dumps({'gateway': {'port': 18803}}))
        os.environ['OPENCLAW_GATEWAY_PORT'] = '18804'
        run = systemctl(execstart=execstart, environment=environment)
        self.assertEqual(gw.port(self.config, run), 18801)  # ExecStart's --port
        self.assertIn(['systemctl', '--user', 'show', UNIT, '-p', 'ActiveState', '-p', 'SubState', '-p', 'NRestarts',
                       '-p', 'ActiveEnterTimestampMonotonic', '-p', 'StateChangeTimestampMonotonic', '-p', 'ExecStart',
                       '-p', 'Environment'], run.calls)  # the gateway unit, not the first listed
        self.assertEqual(gw.port(self.config, systemctl(execstart='{ argv[]=/node gateway --port=18805 }')), 18805)
        self.assertEqual(gw.port(self.config, systemctl(environment=environment)), 18802)  # then the unit's environment
        self.assertEqual(gw.port(self.config, systemctl()), 18804)  # then ours
        del os.environ['OPENCLAW_GATEWAY_PORT']
        self.assertEqual(gw.port(self.config, systemctl()), 18803)  # then openclaw.json in the state folder
        self.json.write_text('{not json')
        self.assertEqual(gw.port(self.config, systemctl()), gw.DEFAULT_PORT)
        self.assertEqual(gw.port(self.config, systemctl(execstart='gateway --port 99999')), gw.DEFAULT_PORT)

    def test_no_systemd_or_no_unit_falls_back(self):
        self.json.write_text(json.dumps({'gateway': {'port': 18806}}))

        def missing(args, **kw):
            raise FileNotFoundError('systemctl')
        self.assertEqual(gw.port(self.config, missing), 18806)
        self.assertEqual(gw.port(self.config, systemctl(units=())), 18806)
        self.assertEqual(gw.show(missing), {})
        alt = Path(self.tmp.name) / 'alt.json'
        alt.write_text(json.dumps({'gateway': {'port': 18807}}))
        with patch.dict(os.environ, {'OPENCLAW_CONFIG_PATH': str(alt)}):
            self.assertEqual(gw.port(self.config, missing), 18807)


class Starting(unittest.TestCase):
    def test_a_starting_gateway(self):
        now = 10_000.0
        closed, open_ = (lambda: False), (lambda: True)
        self.assertTrue(gw.starting({}, systemctl(since=now - 5), closed, now))  # just started, port not bound yet
        self.assertFalse(gw.starting({}, systemctl(since=now - 5), open_, now))  # up
        self.assertFalse(gw.starting({}, systemctl(since=now - gw.READY), closed, now))  # long up: broken, not starting
        self.assertTrue(gw.starting({}, systemctl('activating', since=now - 5), open_, now))  # a start under way
        self.assertTrue(gw.starting({}, systemctl(since=now - 5, restarts=gw.LOOP - 1), closed, now))  # restarted once or twice
        self.assertFalse(gw.starting({}, systemctl('inactive'), closed, now))  # stopped: commands run as before
        self.assertFalse(gw.starting({}, systemctl(units=()), closed, now))  # no unit
        self.assertFalse(gw.starting({}, systemctl(since=0), closed, now))  # no start time known

    def test_a_crash_looping_gateway_never_counts_as_starting(self):
        """Else the status poll would skip forever and a real sign-out never reach the owner."""
        now = 10_000.0
        closed = lambda: False  # noqa: E731
        self.assertFalse(gw.starting({}, systemctl('activating', since=now - gw.READY), closed, now))  # activating too long
        self.assertFalse(gw.starting({}, systemctl('activating', since=now - 2, sub='auto-restart'), closed, now))  # between restarts
        self.assertFalse(gw.starting({}, systemctl(since=now - 5, restarts=gw.LOOP), closed, now))  # systemd keeps restarting it
        self.assertFalse(gw.starting({}, systemctl('activating', since=now - 5, restarts=gw.LOOP + 4), closed, now))
        t = [0.0]
        loop = systemctl('activating', since=1.0, sub='auto-restart', restarts=7)
        self.assertEqual(gw.wait({}, 90, loop, lambda s: None, lambda: t[0], closed, lambda: 2.0), 0.0)  # no wait at all

    def test_the_command_the_hosted_agent_runs(self):
        root = Path(__file__).resolve().parent.parent
        with patch.dict(os.environ, {'PATH': ''}):  # no systemctl: nothing is starting, so it says 0 at once
            done = subprocess.run([sys.executable, '-m', 'machine.openclaw_gateway'], cwd=root, timeout=60)
        self.assertEqual(done.returncode, 0)

    def test_the_port_checked_is_the_units(self):
        seen = []
        with patch.object(gw, 'accepts', side_effect=lambda p: seen.append(p) or False):
            self.assertTrue(gw.starting({}, systemctl(since=time.monotonic() - 1, execstart='gateway --port 18808')))
        self.assertEqual(seen, [18808])

    def test_wait_polls_until_it_accepts_and_gives_up_after_the_window(self):
        t, sleeps, boot = [0.0], [], [3]

        def sleep(s):
            sleeps.append(s)
            t[0] += s

        def ready():
            boot[0] -= 1
            return boot[0] < 0
        run = systemctl(since=1.0)
        self.assertEqual(gw.wait({}, 90, run, sleep, lambda: t[0], ready, lambda: 1.0 + t[0]), 6.0)
        self.assertEqual(sleeps, [gw.POLL] * 3)
        t[0] = 0.0
        self.assertIsNone(gw.wait({}, 10, run, sleep, lambda: t[0], lambda: False, lambda: 1.0 + t[0]))
        self.assertLessEqual(t[0], 10 + gw.POLL)
        self.assertEqual(gw.wait({}, 10, systemctl('inactive'), sleep, lambda: t[0]), 0.0)  # not starting: no wait


class Commands(unittest.TestCase):
    """The app's own `openclaw` commands never run while the Gateway starts."""

    def test_the_model_status_poll_skips_a_round(self):
        models._model_ready.clear()
        self.addCleanup(models._model_ready.clear)
        ran = []
        out = json.dumps({'fallbacks': [], 'auth': {'missingProvidersInUse': []}})
        run = lambda args, **kw: ran.append(args) or SimpleNamespace(stdout=out)  # noqa: E731
        with patch.object(models, 'main_model', return_value='openai/gpt-6-astra'):
            with patch.object(gw, 'starting', return_value=True):
                self.assertIsNone(models.model_ready({}, run))
            self.assertEqual(ran, [])
            self.assertEqual(models._model_ready, {})  # nothing cached: the next poll reads it
            with patch.object(gw, 'starting', return_value=False):
                self.assertTrue(models.model_ready({}, run))
            self.assertEqual(ran, [['openclaw', 'models', 'status', '--json']])

    def answer(self, *args, **kw):
        self.runs.append((args[0], kw.get('timeout')))
        return SimpleNamespace(stdout=json.dumps({'ok': True, 'outputs': [{'text': 'hi'}]}), returncode=0)

    def test_the_cli_model_turn_waits_for_a_starting_gateway(self):
        self.runs = []
        with patch.object(help_chat.claude_print, 'ref', return_value=None), \
                patch.object(help_chat.subprocess, 'run', side_effect=self.answer):
            with patch.object(gw, 'wait', return_value=None) as wait:
                with self.assertRaises(help_chat.Unavailable):
                    help_chat.openclaw_model_run({}, 'hello', timeout=60)
                self.assertEqual(wait.call_args.args, ({}, 60))
            self.assertEqual(self.runs, [])  # never run into a starting Gateway
            with patch.object(gw, 'wait', return_value=15.0):
                self.assertEqual(help_chat.openclaw_model_run({}, 'hello', timeout=60), 'hi')
            self.assertEqual(self.runs[0][1], 45.0)  # the wait comes off the turn's time

    def test_the_model_check_waits_too(self):
        self.runs = []
        with patch.object(model_fallback.claude_print, 'ref', return_value=None):
            with patch.object(gw, 'wait', return_value=None):
                self.assertEqual(model_check.probe({}, 'openai/gpt-6-astra', self.answer), (False, model_check.NOT_REACHED[1]))
            self.assertEqual(self.runs, [])
            with patch.object(gw, 'wait', return_value=0.0):
                self.assertEqual(model_check.probe({}, 'openai/gpt-6-astra', self.answer), (True, None))
            self.assertEqual(len(self.runs), 1)


if __name__ == '__main__':
    unittest.main()
