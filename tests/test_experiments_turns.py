"""An experiment's model turns have no tools (machine/experiments/turns.py), shown and not assumed: what OpenClaw really
sends the model for a one-shot turn, next to an ordinary turn that does carry tools; and Claude Code's own first line. A
route that isn't shown is refused. A private Gateway in an empty home with a stand-in model; no live calls."""
import http.server
import json
import os
from pathlib import Path
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest import mock

import claude_print
import help_chat
from machine.experiments import turns

ROOT = Path(__file__).resolve().parent.parent
ASK = '''
import {call} from %s;
import {gatewayRuntime} from %s;
const {callGatewayFromCli} = await gatewayRuntime();
const [params, options] = call({id: 'a', prompt: 'ONE-SHOT', timeout: 280000});
await callGatewayFromCli('agent', {timeout: '290000'}, params, options);
await callGatewayFromCli('agent', {timeout: '290000'}, {agentId: 'main', sessionKey: 'agent:main:probe', message: 'ORDINARY', idempotencyKey: crypto.randomUUID(),
  deliver: false}, {scopes: ['operator.admin', 'operator.read', 'operator.write'], expectFinal: true, timeoutMs: 280000});
process.exit(0);
''' % tuple(json.dumps(str(ROOT / 'helpers' / name)) for name in ('model-run-service.mjs', 'openclaw-root.mjs'))


class StandIn(http.server.BaseHTTPRequestHandler):
    """A model service that answers PONG and keeps what it was sent."""
    seen = []

    def log_message(self, *args):
        pass

    def do_POST(self):
        self.seen.append(json.loads(self.rfile.read(int(self.headers['Content-Length']))))
        self.send_response(200)
        self.send_header('Content-Type', 'text/event-stream')
        self.end_headers()
        for delta, end in (({'role': 'assistant', 'content': 'PONG'}, None), ({}, 'stop')):
            chunk = {'id': 'x', 'object': 'chat.completion.chunk', 'created': 1, 'model': 'm', 'choices': [{'index': 0, 'delta': delta, 'finish_reason': end}]}
            self.wfile.write(b'data: ' + json.dumps(chunk).encode() + b'\n\n')
        self.wfile.write(b'data: [DONE]\n\n')


@unittest.skipUnless(os.environ.get('OPENCLAW_PACKAGE_DIR') and sys.platform.startswith('linux'), 'no OpenClaw package here')
class WhatTheModelIsSent(unittest.TestCase):
    def test_a_one_shot_turn_has_no_tools_and_an_ordinary_one_does(self):
        package = Path(os.environ['OPENCLAW_PACKAGE_DIR'])
        about = json.loads((package / 'package.json').read_text())
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        home = Path(temp.name)
        state = home / '.openclaw'
        (state / 'workspace').mkdir(parents=True)
        server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), StandIn)
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        with socket.create_server(('127.0.0.1', 0)) as free:
            port = free.getsockname()[1]
        (state / 'openclaw.json').write_text(json.dumps({
            'gateway': {'mode': 'local', 'port': port, 'bind': 'loopback', 'auth': {'mode': 'token', 'token': 'probe'}},
            'models': {'providers': {'standin': {'baseUrl': f'http://127.0.0.1:{server.server_port}/v1', 'apiKey': 'x', 'api': 'openai-completions',
                                                 'models': [{'id': 'm', 'name': 'm', 'contextWindow': 128000, 'maxTokens': 4096}]}}},
            'agents': {'defaults': {'model': {'primary': 'standin/m'}, 'workspace': str(state / 'workspace')}}}))
        node = shutil.which('node')
        env = {'HOME': str(home), 'PATH': os.path.dirname(node) + ':/usr/bin:/bin', 'OPENCLAW_STATE_DIR': str(state), 'OPENCLAW_CONFIG_PATH': str(state / 'openclaw.json'),
               'OPENCLAW_PACKAGE_DIR': str(package), 'OPENCLAW_GATEWAY_TOKEN': 'probe', 'OPENCLAW_SKIP_CHANNELS': '1', 'NO_COLOR': '1'}
        with open(home / 'log', 'w') as log:
            gateway = subprocess.Popen([node, str(package / about['bin']['openclaw']), 'gateway', 'run', '--port', str(port)], env=env, cwd=home,
                                       stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
        self.addCleanup(self.end, gateway)
        until = time.monotonic() + 240
        while time.monotonic() < until and gateway.poll() is None:
            try:
                socket.create_connection(('127.0.0.1', port), 1).close()
                break
            except OSError:
                time.sleep(.5)
        (home / 'ask.mjs').write_text(ASK)
        asked = subprocess.run([node, str(home / 'ask.mjs')], env=env, cwd=home, capture_output=True, text=True, timeout=700)
        self.assertEqual(asked.returncode, 0, asked.stderr[-1500:] + (home / 'log').read_text()[-1500:])
        sent = {word: [b for b in StandIn.seen if word in json.dumps(b['messages'])] for word in ('ONE-SHOT', 'ORDINARY')}
        self.assertTrue(sent['ORDINARY'] and any(b.get('tools') for b in sent['ORDINARY']))  # the control: this would show tools
        self.assertTrue(sent['ONE-SHOT'])
        for body in sent['ONE-SHOT']:
            self.assertFalse(body.get('tools') or body.get('functions') or body.get('tool_choice'), sorted(body))
        self.assertIn(about['version'], turns.PROVEN, 'proven here just now: add this version to turns.PROVEN')

    @staticmethod
    def end(gateway):
        for sign in (signal.SIGTERM, signal.SIGKILL):
            try:
                os.killpg(gateway.pid, sign)
                gateway.wait(15)
                return
            except ProcessLookupError:
                return
            except subprocess.TimeoutExpired:
                continue


class Routes(unittest.TestCase):
    def test_without_fcntl_a_claude_sign_in_still_works(self):
        """Windows: openclaw_update can't be imported there."""
        import machine
        from machine import openclaw_update
        self.addCleanup(setattr, machine, 'openclaw_update', openclaw_update)
        del machine.openclaw_update
        with mock.patch.dict('sys.modules', {'machine.openclaw_update': None}):
            with mock.patch.object(turns.claude_print, 'ref', return_value='claude-cli/haiku'):
                turns.shown({})
            with mock.patch.object(turns.claude_print, 'ref', return_value=None), self.assertRaises(turns.NotShown):
                turns.shown({})

    def test_an_openclaw_not_shown_is_refused(self):
        with mock.patch.object(turns.claude_print, 'ref', return_value=None), mock.patch.object(turns.model_service, 'run', return_value='hi') as run:
            for version in (None, '2026.12.1', '2025.1.1'):
                with mock.patch('machine.openclaw_update.version', return_value=version), self.assertRaises(turns.NotShown):
                    turns.shown({})
            with mock.patch('machine.openclaw_update.version', return_value='2026.11.33'):
                turns.shown({})
            self.assertEqual(turns.ask({}, 'x'), 'hi')
        self.assertEqual(run.call_count, 1)

    def test_the_sign_in_services_own_request_has_none(self):
        """model_direct builds the request itself: nothing in it can be a tool."""
        source = (ROOT / 'model_direct.py').read_text()
        self.assertNotRegex(source, r"""['"](?:tools|tool_choice|functions)['"]""")

    def claude(self, *lines, code=0):
        """Claude Code as a small program that prints these lines after it read the message."""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        path = Path(folder.name) / 'claude'
        path.write_text(f'#!{sys.executable}\nimport sys\nopen({str(Path(folder.name) / "args")!r}, "w").write("\\n".join(sys.argv))\n'
                        + ''.join(f'print({json.dumps(json.dumps(x))}, flush=True)\n' for x in lines) + f'sys.stdin.read()\nsys.exit({code})\n')
        path.chmod(0o755)
        self.args = Path(folder.name) / 'args'
        return {'claude': str(path)}

    INIT = {'type': 'system', 'subtype': 'init', 'tools': [], 'mcp_servers': []}
    DONE = {'type': 'result', 'subtype': 'success', 'is_error': False, 'result': ' An answer. '}

    def test_claude_code_goes_on_only_when_it_says_it_has_no_tools(self):
        self.assertEqual(claude_print.without_tools(self.claude(self.INIT, self.DONE), 'x', 'claude-cli/haiku', 30), 'An answer.')
        args = self.args.read_text().split('\n')
        self.assertEqual(args[args.index('--tools') + 1], '')
        self.assertIn('--strict-mcp-config', args)
        for lines in ([{**self.INIT, 'tools': ['Bash']}, self.DONE], [{**self.INIT, 'mcp_servers': [{'name': 'x'}]}, self.DONE], [self.DONE],
                      [{'type': 'system', 'subtype': 'init'}, self.DONE], [{'type': 'assistant', 'message': {}}, self.INIT, self.DONE]):
            with self.subTest(str(lines)[:80]), self.assertRaises(claude_print.HasTools):
                claude_print.without_tools(self.claude(*lines), 'x', 'claude-cli/haiku', 30)
        with mock.patch.object(turns.claude_print, 'ref', return_value='claude-cli/haiku'), self.assertRaises(turns.NotShown):
            turns.ask(self.claude({**self.INIT, 'tools': ['Read']}, self.DONE), 'x')

    def test_a_failure_is_no_answer(self):
        with mock.patch.object(turns.claude_print, 'ref', return_value='claude-cli/haiku'):
            for lines in ([self.INIT], [self.INIT, {**self.DONE, 'is_error': True, 'result': 'Not logged in'}], []):
                with self.subTest(len(lines)), self.assertRaises(help_chat.Unavailable):
                    turns.ask(self.claude(*lines), 'x')


if __name__ == '__main__':
    unittest.main()
