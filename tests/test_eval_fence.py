"""evals/fence.py: an eval's process ends the moment the app would ask a model any other way than with the test key. Each case runs in a
process of its own, with a home that has an OpenClaw of its own to find; nothing real is reached."""
import http.server
import os
import re
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Evals that build the app and yet don't close the fence, and why. Never one more without a reason here.
OPEN = {'own-loop/reviews.py': 'starts a Gateway and the engine in a home of its own',
        'pages/run.py': 'starts the engine, so it closes the same doors with a fence of its own',
        'attachment-passages/run.py': 'asks no model: a local embedding only', 'doc-passages/run.py': 'the same', 'result-search/run.py': 'the same'}
FROM_THE_APP = "import machine.main as main; app = object.__new__(main.App); app.config = {}; app.batch_ask('Say OK', (None, None))"


class Endpoint(http.server.BaseHTTPRequestHandler):
    asked = []

    def do_POST(self):
        self.asked.append(self.headers.get('Authorization'))
        self.rfile.read(int(self.headers.get('Content-Length') or 0))
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'{}')

    def log_message(self, *args):
        pass


class EvalFenceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        (self.home / '.openclaw').mkdir()
        (self.home / '.openclaw/openclaw.json').write_text('{}')
        (self.home / 'bin').mkdir()
        self.called = self.home / 'called'
        for name in ('openclaw', 'node', 'claude', 'systemctl'):  # what the wrong way would start: it leaves a mark
            (self.home / 'bin' / name).write_text(f'#!/bin/sh\necho {name} >> {self.called}\nexit 1\n')
            (self.home / 'bin' / name).chmod(0o755)
        Endpoint.asked = []
        self.test, self.other = (http.server.HTTPServer(('127.0.0.1', 0), Endpoint) for _ in range(2))
        for server in (self.test, self.other):
            threading.Thread(target=server.serve_forever, daemon=True).start()
            self.addCleanup(server.server_close)
            self.addCleanup(server.shutdown)

    def eval(self, code, fence=True):
        env = {'PATH': f'{self.home}/bin:/usr/bin:/bin', 'HOME': str(self.home), 'PYTHONPATH': f'{ROOT}/evals:{ROOT}:{ROOT}/tests', 'LANG': 'C.UTF-8',
               'OPENAI_BASE_URL': self.url(self.test), 'OPENAI_API_KEY': 'test-key'}
        ask = "import urllib.request, sys\ndef ask(url, key): urllib.request.urlopen(urllib.request.Request(url, b'{}', {'Authorization': key}), timeout=10).read()\n"
        return subprocess.run([sys.executable, '-W', 'ignore', '-c', ask + ('import fence; fence.close()\n' if fence else '') + code + "\nprint('WENT ON')"],
                              env=env, cwd=ROOT, capture_output=True, text=True, timeout=100)

    def url(self, server):
        return f'http://127.0.0.1:{server.server_port}'

    def stopped(self, code, why):
        done = self.eval(code)
        self.assertEqual(done.returncode, 3, done.stderr[-1500:])
        self.assertIn(why, done.stderr)
        self.assertNotIn('WENT ON', done.stdout)
        self.assertFalse(self.called.exists())
        self.assertEqual(Endpoint.asked, [])

    def test_the_apps_own_way_to_a_model_starts_this_computers_openclaw_without_the_fence_and_is_refused_with_it(self):
        self.eval('try:\n ' + FROM_THE_APP.replace('; ', '\n ') + '\nexcept Exception: pass', fence=False)
        self.assertTrue(self.called.exists(), 'the way this fence is for is gone: point the test at the one the app has now')
        self.called.unlink()
        self.stopped('try:\n ' + FROM_THE_APP.replace('; ', '\n ') + '\nexcept Exception: pass', 'it starts a program')  # also where the app catches what goes wrong

    def test_the_test_key_at_its_own_address_goes_through(self):
        done = self.eval(f"ask('{self.url(self.test)}/responses', 'test-key')")
        self.assertEqual((done.returncode, done.stdout.strip(), Endpoint.asked), (0, 'WENT ON', ['test-key']), done.stderr[-800:])

    def test_another_address_another_key_and_the_real_home_are_refused(self):
        self.stopped(f"ask('{self.url(self.other)}/responses', 'test-key')", 'it connects to another address')
        self.stopped(f"ask('{self.url(self.test)}/responses', 'the-owners-key')", 'it asks with another key')
        self.stopped("ask('https://example.invalid/', 'test-key')", 'it looks up another address')
        self.stopped("import socket; s = socket.socket(socket.AF_UNIX); s.connect('/tmp/none')", 'it connects to another address')
        self.stopped(f"open('{self.home}/.openclaw/openclaw.json')", 'it opened the real home')

    def test_home_and_path_have_no_openclaw(self):
        done = self.eval("import os, shutil; print(os.listdir(os.path.expanduser('~')), shutil.which('openclaw'), [n for n in os.environ if n.startswith('OPENCLAW')])")
        self.assertEqual(done.stdout.splitlines()[0], '[] None []')

    def test_every_eval_that_builds_the_app_closes_the_fence(self):
        builds = re.compile(r'\.__new__\(\w*\.?App\)|\bApp\(|\bload_app\(')
        missing = []
        for path in sorted((ROOT / 'evals').glob('*/*.py')):
            text, name = path.read_text(), f'{path.parent.name}/{path.name}'
            if builds.search(text) and not re.search(r'\bfence\.close\(', text) and not re.search(r'\bload_app\(', text) and name not in OPEN:
                missing.append(name)
        self.assertEqual(missing, [], 'call fence.close() before the app is imported (evals/fence.py)')
        self.assertIn('fence.close(', (ROOT / 'evals/review-batch/run.py').read_text())  # load_app, for the ones that use it


if __name__ == '__main__':
    unittest.main()
