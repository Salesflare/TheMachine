"""`assistant openclaw off` and `back` on a Mac: OpenClaw's Gateway is a LaunchAgent there (machine/openclaw_gateway.py, openclaw_switch.py).
With a stand-in for launchctl everywhere, and on a Mac with launchd itself and a small program in the Gateway's place, under a label of its own."""
import os
import plistlib
import re
import socket
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine import openclaw_gateway, openclaw_switch  # noqa: E402
from machine.setup import service  # noqa: E402

LABEL = 'ai.openclaw.gateway'


class Launchd:
    """launchctl as it answers: a job is loaded or not and switched on or off, and one that is unloaded ends a moment later."""

    def __init__(self, home):
        self.home, self.loaded, self.off, self.ending, self.asked, self.env = home, {LABEL}, set(), 0, [], None

    def __call__(self, args, **_):
        self.asked.append(args[1])
        verb, name = args[1], args[-1].rpartition('/')[2].removesuffix('.plist')
        code, out = 0, ''
        if verb == 'print':
            if self.ending:
                self.ending -= 1
                out = 'state = SIGTERMed\n'
            elif name in self.loaded:
                out = f'gui/501/{name} = {{\n\tstate = running\n\tpid = 5\n}}'
            else:
                code = 113
        elif verb == 'print-disabled':
            out = '\tdisabled services = {\n' + ''.join(f'\t\t"{n}" => {"disabled" if n in self.off else "enabled"}\n' for n in (LABEL, 'com.example.other')) + '\t}\n'
        elif verb == 'bootout':
            code = 0 if name in self.loaded else 3
            self.ending = 2 if name in self.loaded else self.ending
            self.loaded.discard(name)
        elif verb == 'bootstrap':
            code = 37 if self.ending else 5 if name in self.off else 0
            self.ending = max(0, self.ending - 1)
            self.loaded |= {name} if not code else set()
        elif verb in ('enable', 'disable'):
            (self.off.discard if verb == 'enable' else self.off.add)(name)
        elif verb == 'kickstart':
            code = 0 if name in self.loaded else 113
        return subprocess.CompletedProcess(args, code, out, '')


class Agent(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.home = Path(folder.name)
        (self.home / 'Library/LaunchAgents').mkdir(parents=True)
        on = mock.patch.dict(os.environ, HOME=str(self.home), ASSISTANT_SERVICE_MANAGER='launchd')
        on.start()
        self.addCleanup(on.stop)

    def agent(self, label, *args, **env):
        (self.home / f'Library/LaunchAgents/{label}.plist').write_bytes(plistlib.dumps(
            {'Label': label, 'ProgramArguments': list(args), 'EnvironmentVariables': env, 'RunAtLoad': True, 'KeepAlive': True}, fmt=plistlib.FMT_BINARY))


class StandIn(Agent):
    def setUp(self):
        super().setUp()
        self.agent(LABEL, '/usr/local/bin/node', '/opt/openclaw/dist/index.js', 'gateway', '--port', '18799', OPENCLAW_GATEWAY_TOKEN='made-up-secret')
        self.run_ = Launchd(self.home)
        slept = mock.patch.object(time, 'sleep')
        slept.start()
        self.addCleanup(slept.stop)

    def test_the_gateway_is_found_and_nothing_else_of_openclaw(self):
        self.agent('ai.openclaw.node', 'node', 'index.js', 'node')
        self.agent('ai.openclaw.ssh-tunnel', 'ssh', '-N', 'host')
        self.assertEqual(openclaw_gateway.units(self.run_), [LABEL])
        self.agent('ai.openclaw.work', 'node', 'index.js', 'gateway')
        self.assertEqual(openclaw_gateway.units(self.run_), [LABEL, 'ai.openclaw.work'])  # then `off` asks which

    def test_its_port_and_none_of_its_secrets(self):
        shown = openclaw_gateway.show(self.run_)
        self.assertEqual((shown['ActiveState'], openclaw_gateway.port({}, self.run_)), ('active', 18799))
        self.assertNotIn('made-up-secret', str(shown))
        self.agent(LABEL, '/bin/sh', '/x/launcher', OPENCLAW_GATEWAY_PORT='18801')
        self.assertEqual(openclaw_gateway.port({}, self.run_), 18801)

    def test_off_and_back(self):
        self.assertTrue(openclaw_switch.at_login(self.run_, LABEL))
        self.assertTrue(openclaw_switch.gateway(self.run_, LABEL, True, False))
        self.assertEqual((self.run_.loaded, self.run_.off, self.run_.ending), (set(), {LABEL}, 0))  # and it has really ended
        self.assertFalse(openclaw_switch.alive(self.run_, LABEL))
        self.assertTrue(openclaw_switch.gateway(self.run_, LABEL, True, False))  # once more changes nothing
        self.assertFalse(openclaw_switch.at_login(self.run_, LABEL))
        self.assertTrue(openclaw_switch.gateway(self.run_, LABEL, True, True))
        self.assertEqual((self.run_.loaded, self.run_.off), ({LABEL}, set()))

    def test_one_that_did_not_start_at_login_stays_so(self):
        self.run_.off.add(LABEL)
        for on in (False, True):
            self.assertTrue(openclaw_switch.gateway(self.run_, LABEL, False, on))
            self.assertEqual((bool(self.run_.loaded), self.run_.off), (on, {LABEL}))

    def test_a_switch_made_on_linux_and_moved_here_finds_this_macs_gateway(self):
        path = self.home / 'config.json'
        for unit in ('openclaw-gateway.service', LABEL):
            openclaw_switch.keep(path, to='off', unit=unit, enabled=True, done=True)
            self.assertEqual((openclaw_switch.kept(path)['unit'], openclaw_switch.finished_off(path)), (LABEL, True))
        with mock.patch.dict(os.environ, ASSISTANT_SERVICE_MANAGER='systemd'), \
                mock.patch.object(openclaw_switch.openclaw_gateway, 'unit', return_value='openclaw-gateway.service'):
            self.assertEqual(openclaw_switch.kept(path)['unit'], 'openclaw-gateway.service')  # and the other way

    def test_a_restart_reads_its_file_again(self):
        self.assertTrue(openclaw_switch.gateway(self.run_, LABEL, True, True, anew=True))
        self.assertIn('bootstrap', self.run_.asked)
        self.assertEqual(self.run_.loaded, {LABEL})

    def test_one_that_does_not_end_is_said(self):
        self.run_.ending = 10**6
        self.run_.loaded.clear()
        with mock.patch.object(service, 'LOAD_WAIT', 0):
            self.assertFalse(openclaw_switch.gateway(self.run_, LABEL, True, False))


@unittest.skipUnless(sys.platform == 'darwin' and os.environ.get('GITHUB_ACTIONS'), 'launchd itself, on a test Mac only')
class Launchctl(Agent):
    def test_off_and_back(self):
        with socket.socket() as free:
            free.bind(('127.0.0.1', 0))
            port = free.getsockname()[1]
        label = f'ai.openclaw.test{os.getpid()}'
        program = self.home / 'gateway'
        program.write_text(f'import http.server\nhttp.server.HTTPServer(("127.0.0.1", {port}), http.server.BaseHTTPRequestHandler).serve_forever()\n')
        self.agent(label, sys.executable, str(program), 'gateway', '--port', str(port))
        run = service.default_run
        self.addCleanup(run, ['launchctl', 'enable', f'gui/{os.getuid()}/{label}'])
        self.addCleanup(run, ['launchctl', 'bootout', f'gui/{os.getuid()}/{label}'])
        self.assertEqual((openclaw_gateway.unit(run), openclaw_gateway.port({}, run)), (label, port))
        for _ in range(2):
            openclaw_switch.begin({}, run, label, True, True, within=60)
            self.assertEqual(openclaw_gateway.show(run, label)['ActiveState'], 'active')
            self.assertTrue(openclaw_switch.at_login(run, label))
            self.assertTrue(openclaw_switch.gateway(run, label, True, False))
            self.assertFalse(openclaw_switch.alive(run, label) or openclaw_gateway.accepts(port) or openclaw_switch.at_login(run, label))
        time.sleep(12)  # longer than launchd waits before it keeps something alive
        self.assertFalse(openclaw_gateway.accepts(port))
        openclaw_switch.begin({}, run, label, False, False, within=60)
        self.assertFalse(openclaw_switch.at_login(run, label))
        listed = run(['launchctl', 'print', f'gui/{os.getuid()}/{label}']).stdout
        self.assertTrue(re.search(r'^\s*state = running', listed, re.M), listed[:400])


if __name__ == '__main__':
    unittest.main()
