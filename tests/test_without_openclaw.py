"""The whole service on a computer that has no `openclaw` program and none of its folders: it starts, answers its pages and its command line,
and never tries to start it. Each program it starts is noted by an audit hook, so a try that would only fail quietly shows here too."""
import json
import os
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTES = '''import os, sys
def note(event, args):
    if event in ('subprocess.Popen', 'os.exec', 'os.posix_spawn'):
        words = args[1] if isinstance(args[1], (list, tuple)) else [args[1]]
        with open(os.environ['STARTED'], 'a') as f:
            f.write(' '.join(str(w) for w in (args[0], *words))[:400].replace('\\n', ' ') + '\\n')
sys.addaudithook(note)
'''
PROGRAM = 'openclaw'


def free_port():
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        return s.getsockname()[1]


@unittest.skipIf(sys.platform == 'win32', 'on Windows The Machine runs inside WSL2 (Linux), which the Linux jobs test')
class WithoutOpenClaw(unittest.TestCase):
    def setUp(self):
        self.home = Path(self.enterContext(tempfile.TemporaryDirectory(ignore_cleanup_errors=True)))
        tools, hook = self.home / 'bin', self.home / 'hook'
        tools.mkdir()
        hook.mkdir()
        (hook / 'sitecustomize.py').write_text(NOTES)
        for name in ('node', 'git', 'sh', 'bash', 'uname', 'cat', 'ps', 'id'):  # never node's own folder: OpenClaw sits there
            if found := shutil.which(name):
                (tools / name).symlink_to(os.path.realpath(found) if name == 'node' else found)
        self.started = self.home / 'started'
        self.started.touch()
        self.port = free_port()
        self.path = self.home / 'config.json'
        self.path.write_text(json.dumps({'database': str(self.home / 'data' / 'assistant.sqlite'), 'accounts': [], 'port': self.port,
                                         'workspace': str(self.home / 'workspace'), 'openclaw_off': True, 'browser_control': False, 'dashboard_host': 'dash.example', 'tailscale_owner': 'you@example.com',  # its port is one for the whole computer
                                         'credentials': {'api-token': str(self.home / 'api-token')}}))
        (self.home / 'data').mkdir()
        (self.home / 'api-token').write_text('t' * 40)
        self.env = {'HOME': str(self.home), 'PATH': str(tools), 'PYTHONPATH': str(hook), 'STARTED': str(self.started), 'LANG': 'C.UTF-8',
                    'OPENCLAW_WORKSPACE': str(self.home / 'workspace'),  # the owner's files and skills, which are not in OpenClaw's folder here
                    'TZ': 'UTC'}
        self.assertIsNone(shutil.which(PROGRAM, path=str(tools)))

    def tries(self):
        return [line for line in self.started.read_text().splitlines()
                if any(Path(word).name == PROGRAM for word in line.split()[:3]) or 'openclaw-root' in line]

    def test_it_starts_answers_and_never_looks_for_the_program(self):
        log = (self.home / 'log').open('w+')
        self.addCleanup(log.close)
        service = subprocess.Popen([sys.executable, str(ROOT / 'assistant.py'), '--config', str(self.path), 'serve'], cwd=self.home, env=self.env,
                                   stdout=log, stderr=subprocess.STDOUT)

        def stop():
            if service.poll() is None:
                service.send_signal(signal.SIGTERM)
                try:
                    service.wait(30)
                except subprocess.TimeoutExpired:
                    service.kill()
                    service.wait()
        self.addCleanup(stop)

        def said():
            return (self.home / 'log').read_text()[-3000:]

        def page(path):
            asked = urllib.request.Request(f'http://127.0.0.1:{self.port}{path}', headers={'Host': 'dash.example', 'Tailscale-User-Login': 'you@example.com'})
            with urllib.request.urlopen(asked, timeout=20) as answer:
                return answer.status, answer.read()
        until = time.monotonic() + 60
        while True:
            self.assertIsNone(service.poll(), said())
            try:
                status, body = page('/api/status')
                break
            except urllib.error.HTTPError as error:
                self.fail(f'{error.code} {said()}')
            except OSError:
                self.assertLess(time.monotonic(), until, said())
                time.sleep(.3)
        self.assertEqual(status, 200)
        self.assertIn('deliveries', json.loads(body))
        for _ in range(6):  # its workers begin beside the first page
            status, body = page('/api/status')
            self.assertEqual(status, 200)
            time.sleep(1.5)
        self.assertIn(b'<title', page('/')[1])
        for words in (('tasks',), ('openclaw', 'status')):
            told = subprocess.run([sys.executable, str(ROOT / 'cli.py'), '--config', str(self.path), *words], cwd=self.home, env=self.env, capture_output=True, text=True, timeout=60)
            self.assertEqual(told.returncode, 0, told.stderr)
        self.assertIsNone(service.poll(), said())
        self.assertNotIn('Traceback', said())
        stop()
        self.assertEqual(service.returncode, 0, said())
        self.assertEqual(self.tries(), [])
        self.assertEqual([str(p.relative_to(self.home)) for p in self.home.glob('.openclaw/**/*')], [])
        self.assertTrue(self.started.read_text(), 'the hook noted nothing: this test would see no try either')


if __name__ == '__main__':
    unittest.main()
