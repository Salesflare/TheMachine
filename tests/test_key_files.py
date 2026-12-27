"""machine/key_files.py on the same calls as the plugin's check (test_key_files.mjs), with made-up files in a made-up home."""
import json
import os
from pathlib import Path
import tempfile
import threading
import time
import unittest
from unittest import mock

from machine.agents import jobs as agent_jobs
from machine import key_files

CASES = Path(__file__).parent / 'key_files_cases.json'


class KeyFiles(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.home = home = os.path.realpath(folder.name)
        self.workspace = home + '/.openclaw/workspace'
        env = {'HOME': home, 'CODEX_HOME': home + '/other-codex', 'OPENCLAW_STATE_DIR': '', 'OPENCLAW_CONFIG_PATH': home + '/settings/claw.json'}
        patched = mock.patch.dict(os.environ, env)
        patched.start()
        self.addCleanup(patched.stop)
        for name in ('.openclaw/openclaw.json', '.openclaw/openclaw.json.bak', '.openclaw/openclaw.json.bak.2', '.openclaw/logs/gateway.log',
                     '.openclaw/workspace/AGENTS.md', '.codex/auth.json', '.codex/auth.json~', '.codex/config.toml', '.aws/credentials',
                     '.aws/config', 'other-codex/auth.json', 'settings/claw.json', 'project/auth.json', 'project/.codex/auth.json',
                     'project/openclaw.json'):
            path = Path(home, name)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('made-up')
        os.symlink(home + '/.codex/auth.json', self.workspace + '/alias.json')
        os.symlink(home + '/.codex', self.workspace + '/Codex-link')
        os.link(home + '/.aws/credentials', self.workspace + '/hard.json')

    def test_same_calls_as_the_plugin(self):
        cases = json.loads(CASES.read_text().replace('<home>', self.home))
        for kind, said in (('refused', key_files.REFUSAL), ('allowed', '')):
            for tool, params, *own in cases[kind]:
                with self.subTest(kind, tool=tool, params=params):
                    self.assertEqual(key_files.refused(tool, params, *(own or [self.workspace]), {'block_key_files': True}), said)

    def test_off_unless_true(self):
        for config in (None, [], {}, {'block_key_files': False}, {'block_key_files': 'true'}):
            self.assertEqual(key_files.refused('read', {'path': '~/.codex/auth.json'}, self.workspace, config), '')
            self.assertEqual(key_files.claude_deny(config), [])

    def test_a_config_elsewhere_by_our_own_setting(self):
        config = {'block_key_files': True, 'openclaw_config': self.home + '/elsewhere/oc.json', 'openclaw_state': self.home + '/st/state/openclaw.sqlite'}
        for path in ('/elsewhere/oc.json', '/st/openclaw.json'):
            self.assertTrue(key_files.refused('read', {'path': self.home + path}, self.workspace, config))

    def test_a_folder_that_hangs_costs_one_wait(self):
        config, blocked = {'block_key_files': True, 'openclaw_config': '/slow/oc.json'}, threading.Event()
        self.addCleanup(blocked.set)
        listdir = os.listdir
        with (mock.patch.object(key_files, 'WAIT', 0.2), mock.patch.object(key_files._Around, 'known', {}),
              mock.patch.object(key_files.os, 'listdir', lambda path: blocked.wait(30) and [] if path == '/slow' else listdir(path))):
            self.assertEqual(key_files.refused('read', {'path': 'AGENTS.md'}, self.workspace, config), '')
            began = time.monotonic()
            for _ in range(20):
                self.assertEqual(key_files.refused('read', {'path': 'AGENTS.md'}, self.workspace, config), '')
            self.assertLess(time.monotonic() - began, 2)  # twenty waits would be four seconds
            self.assertTrue(key_files.refused('read', {'path': 'alias.json'}, self.workspace, config))
            self.assertTrue(key_files.refused('read', {'path': '/slow/oc.json'}, self.workspace, config))

    def test_a_claude_code_job_gets_them_as_its_own_rules(self):
        job = {'id': 'aj_' + '0' * 16, 'tool': 'claude', 'brief': 'x'}
        self.assertNotIn('--settings', agent_jobs.LocalClaude('claude').argv(job, None))
        deny = key_files.claude_deny({'block_key_files': True})
        self.assertIn(f'Read(/{self.home}/.codex/auth.json)', deny)
        self.assertTrue(deny[0].startswith('Read(//'))
        for copy in ('.*', '-*', '_*', '~*'):
            self.assertIn(f'Read(/{self.home}/.codex/auth.json{copy})', deny)
        argv = agent_jobs.LocalClaude('claude', deny=deny).argv(job, None)
        self.assertEqual(json.loads(argv[argv.index('--settings') + 1]), {'permissions': {'deny': deny}})
        self.assertEqual(json.loads(agent_jobs.BackgroundClaude('claude').settings), {'remoteControlAtStartup': True})
        self.assertEqual(json.loads(agent_jobs.BackgroundClaude('claude', deny=deny).settings),
                         {'remoteControlAtStartup': True, 'permissions': {'deny': deny}})


if __name__ == '__main__':
    unittest.main()
