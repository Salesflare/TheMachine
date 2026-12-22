"""machine/setup/steps.py: ./install.sh --plan and --step, in a throwaway HOME with stub programs (test_installer.py's)."""
import http.server
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import types
import unittest
from pathlib import Path
from unittest import mock

import installer
from machine.setup import steps as setup_steps
from test_installer import ROOT, InstallerTest as Base


class Steps(Base):
    def setUp(self):
        super().setUp()
        self.claw = self.tmp / 'openclaw.json'
        self.claw.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': 'acme/lm-2'}}}}))

    def sh(self, *args, **extra):
        done = subprocess.run([sys.executable, str(ROOT / 'installer.py'), '--health-timeout', '0', *args], capture_output=True, text=True, timeout=120,
                              env=self.env(OPENCLAW_CONFIG_PATH=str(self.claw), **extra), stdin=subprocess.DEVNULL)
        self.err = done.stderr
        return done.returncode, json.loads(done.stdout) if '--plan' not in args or '--json' in args else done.stdout

    def files(self):
        return {str(p): p.read_bytes() for p in sorted(self.home.rglob('*')) if p.is_file()}

    def states(self, **extra):
        return {step['name']: step['state'] for step in self.sh('--plan', '--json', **extra)[1]['steps']}

    def test_the_plan_says_what_is_here_and_changes_nothing(self):
        code, plan = self.sh('--plan', '--json')
        self.assertEqual(code, 0, self.err)
        steps = {step['name']: step for step in plan['steps']}
        self.assertEqual(list(steps), list(setup_steps.NAMES))
        self.assertEqual({name: step['state'] for name, step in steps.items()},
                         {'node': 'done', 'openclaw': 'done', 'model': 'done', 'tailscale': 'done',
                          'settings': 'todo', 'bridge': 'todo', 'service': 'todo', 'pair': 'needs_you'})
        self.assertEqual(plan['next'], 'settings')
        self.assertEqual(steps['settings']['command'], './install.sh --step settings')
        self.assertIn(str(self.config), steps['settings']['writes'])
        self.assertTrue(steps['pair']['command'].endswith('/.local/bin/assistant pair'))
        self.assertEqual(self.files(), {})
        self.assertFalse([call for call in self.calls() if 'plugins' in call or 'enable' in call or 'restart' in call], self.calls())
        self.assertIn('todo  Settings and keys', self.sh('--plan')[1])
        self.assertIn('--from-main', json.dumps(self.sh('--plan', '--json', '--from-main')[1]))

    def test_the_steps_install_what_the_guided_install_does_and_can_be_repeated(self):
        code, found = self.sh('--step', 'service')  # not before the ones it needs
        self.assertEqual((code, found['state'], found['needs'], found['fix']), (1, 'failed', 'settings', './install.sh --step settings'))
        self.assertEqual(self.files(), {})
        code, found = self.sh('--step', 'settings')
        self.assertEqual((code, found['state'], found['next']), (0, 'done', 'bridge'), self.err)
        config, tokens = json.loads(self.config.read_text()), [(self.data / name).read_text() for name in ('api-token', 'owner-token')]
        self.assertEqual((config['owner_name'], config['delivery_enabled']), ('Alex Owner', False))
        self.assertEqual(self.mode(self.config), 0o600)
        shown = json.dumps(found) + self.err
        before = self.files()
        self.assertEqual(self.sh('--step', 'settings')[1]['state'], 'done')
        self.assertEqual(self.files(), before)
        code, found = self.sh('--step', 'bridge')
        self.assertEqual((code, found['state'], found['next']), (0, 'done', 'service'), self.err)
        self.assertIn(f'openclaw plugins install --link --force --accept-capabilities {ROOT}/openclaw-plugin', self.calls())
        shown += json.dumps(found) + self.err
        count = len([c for c in self.calls() if 'plugins install' in c])
        self.assertEqual(self.sh('--step', 'bridge')[1]['state'], 'done')
        self.assertEqual(len([c for c in self.calls() if 'plugins install' in c]), count)  # it is in: not again

        class Up(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b'{"ok": true}')

            def log_message(self, *args):
                pass
        server = http.server.HTTPServer(('127.0.0.1', 0), Up)  # the service, as if systemd had started it
        self.addCleanup(server.server_close)
        self.config.write_text(json.dumps({**config, 'port': server.server_address[1]}))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.shutdown)
        code, found = self.sh('--step', 'service')
        self.assertEqual((code, found['state'], found['next']), (0, 'done', 'pair'), self.err)
        self.assertIn('systemctl --user restart personal-assistant.service', self.calls())
        shown += json.dumps(found) + self.err
        code, found = self.sh('--step', 'pair')
        self.assertEqual((code, found['state']), (0, 'needs_you'))
        keys = re.findall(r'[A-Za-z0-9_+/-]{30,}', (self.data / 'vapid.json').read_text())
        self.assertTrue(keys)
        for secret in [*tokens, *keys]:
            self.assertNotIn(secret.strip(), shown + json.dumps(found) + self.err)

    def test_a_service_that_does_not_start_or_settings_that_miss_an_answer_fail_with_the_fix(self):
        code, found = self.sh('--step', 'settings', ASSISTANT_TIMEZONE='Nowhere/Land')
        self.assertEqual((code, found['state']), (1, 'failed'))
        self.assertIn('ASSISTANT_TIMEZONE', found['detail'])
        self.assertFalse(self.config.exists())
        self.sh('--step', 'settings')
        self.sh('--step', 'bridge')
        code, found = self.sh('--step', 'service', ASSISTANT_TEST_FAIL='--user restart personal-assistant.service')
        self.assertEqual((code, found['detail']), (1, 'The service did not start.'))
        self.assertIn('personal-assistant', found['fix'])

    def test_without_tailscale_the_person_is_sent_there(self):
        found = self.sh('--plan', '--json', ASSISTANT_TAILSCALE_OWNER='', ASSISTANT_DASHBOARD_HOST='')[1]
        step = next(s for s in found['steps'] if s['name'] == 'tailscale')
        if shutil.which('tailscale', path=str(self.bin)) is None and step['state'] == 'needs_you':
            self.assertTrue(step['terminal'])
            self.assertIn('tailscale up', step['command'])

    def model(self, status, settings=None, agree=False, onboard=0):
        """The model step with a Claude Code that says `status`: (what it answers, what OpenClaw was asked)."""
        self.claw.unlink(missing_ok=True)
        if settings is not None:
            self.claw.write_text(json.dumps(settings))
        ran = []

        def run(args, check=False, **kwargs):
            ran.append(args[1:])
            if args[1:3] == ['auth', 'status']:
                return subprocess.CompletedProcess(args, 0, json.dumps(status), '')
            if '--non-interactive' in args:
                if not onboard:
                    self.claw.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': 'anthropic/claude-x'}}}}))
                return subprocess.CompletedProcess(args, onboard, '', 'why not')
            return subprocess.CompletedProcess(args, 0, 'v24.22.1', '')
        facts = {'node': '/opt/x/node', 'openclaw': '/opt/x/openclaw', 'openclaw_package_dir': '/opt/x', 'openclaw_version': '1', 'tailscale': None, 'service': True}
        installer.claude_signin.reset()
        self.addCleanup(installer.claude_signin.reset)
        args = types.SimpleNamespace(step='model', agree=agree, from_main=False, json=True, health_timeout=0)
        with mock.patch.dict(os.environ, {'HOME': str(self.home), 'OPENCLAW_CONFIG_PATH': str(self.claw), 'PATH': str(self.bin)}), \
             mock.patch.object(installer, 'run', side_effect=run), mock.patch.object(installer, 'check_prerequisites', return_value=(True, facts)), \
             mock.patch.object(installer.claude_signin, 'binary', return_value='/opt/x/claude' if status else None):
            code, found = setup_steps.run_step(installer, installer.Paths(self.home), args)
        return code, found, ran

    def test_the_claude_plan_is_used_only_after_a_yes_to_the_risk(self):
        signed, onboard = {'loggedIn': True, 'subscriptionType': 'pro'}, list(installer.ONBOARD_ON_CLAUDE)
        code, found, ran = self.model(signed)
        self.assertEqual((code, found['state'], found['command']), (0, 'needs_you', './install.sh --step model --agree'))
        self.assertIn('your Claude Pro plan', found['detail'])
        self.assertIn(installer.RISK, found['detail'])
        self.assertNotIn(onboard, ran)
        code, found, ran = self.model(signed, agree=True)
        self.assertEqual((code, found['state']), (0, 'done'))
        self.assertIn(onboard, ran)
        code, found, _ = self.model(signed, agree=True, onboard=1)
        self.assertEqual((code, found['state'], found['fix']), (1, 'failed', 'openclaw onboard --install-daemon'))

    def test_a_yes_changes_nothing_where_the_person_has_to_act_or_a_model_is_there(self):
        onboard = list(installer.ONBOARD_ON_CLAUDE)
        for status, command in (({'loggedIn': False}, 'claude auth login'), (None, 'openclaw onboard --install-daemon'),
                                ({'loggedIn': True, 'subscriptionType': 'free'}, 'openclaw onboard --install-daemon')):
            _, found, ran = self.model(status, agree=True)
            self.assertEqual((found['state'], found['command'], found['terminal']), ('needs_you', command, True))
            self.assertNotIn(onboard, ran)
        _, found, ran = self.model({'loggedIn': True}, settings={'agents': {'defaults': {'model': 'acme/lm-2'}}}, agree=True)
        self.assertEqual(found['state'], 'done')
        self.assertNotIn(onboard, ran)

    def test_openclaw_in_the_local_folder_is_found_by_the_next_step(self):
        local = self.home / '.local/bin'
        local.mkdir(parents=True)
        shutil.move(self.bin / 'openclaw', local / 'openclaw')
        package = self.home / '.local/lib/node_modules/openclaw'
        package.mkdir(parents=True)
        (package / 'package.json').write_text(json.dumps({'name': 'openclaw'}))
        self.assertEqual(self.states()['openclaw'], 'done')

    def test_without_a_signed_release_a_step_installs_nothing_and_says_so_in_json(self):
        with mock.patch.dict(os.environ, {'HOME': str(self.home), 'ASSISTANT_FROM_MAIN': ''}), mock.patch.object(installer, 'to_signed_release', return_value=False), \
             mock.patch('builtins.print') as said:
            self.assertEqual(installer.main(['--step', 'settings']), 1)
        self.assertEqual(json.loads(said.call_args[0][0])['state'], 'failed')
        self.assertEqual(self.files(), {})

    @unittest.skipIf(os.name == 'nt', 'accounts as on Linux and macOS')
    def test_root_is_refused(self):
        with mock.patch.object(setup_steps.os, 'geteuid', return_value=0):
            code, found = setup_steps.run_step(installer, installer.Paths(self.home), types.SimpleNamespace(step='settings'))
        self.assertEqual((code, found['state']), (1, 'failed'))


def load_tests(loader, tests, pattern):
    """They borrow the installer tests' setup, not their tests."""
    return unittest.TestSuite(Steps(name) for name in vars(Steps) if name.startswith('test_'))


if __name__ == '__main__':
    sys.exit(unittest.main())
