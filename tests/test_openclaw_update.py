"""machine/openclaw_update.py: an OpenClaw update ends on the new version healthy or on the old one with its data, also
when it runs out of time, fails or the agent died in it; a run OpenClaw left open is closed; `back` restores the copy
and keeps today's sign-ins. No OpenClaw, npm or systemd: a fake `run`."""
import json
import sqlite3
import subprocess
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

from machine import openclaw_update as up

STORE = '{"profiles": {"openai-codex:default": {"refresh": "%s"}}}'
OK = {'ok': True, 'plugins': {'loaded': [up.BRIDGE]}}


class Fake:
    """`openclaw --version` says `versions` in turn (the last one after that); `health` answers in turn (default OK)."""

    def __init__(self, versions, health=None, update_exit=0, status='{}', during=lambda: None):
        self.during, self.versions, self.health, self.update_exit, self.status, self.ran = during, list(versions), health, update_exit, status, []

    def __call__(self, args, timeout=300, stdin=None):
        tool = Path(args[0]).name
        if tool == 'systemd-run':
            args = args[args.index('--') + 1:]
            tool = Path(args[0]).name
        rest = tuple(args[1:])
        self.ran.append((tool, *rest))
        out = ''
        if tool == 'openclaw' and rest == ('--version',):
            out = f'OpenClaw {self.versions.pop(0) if len(self.versions) > 1 else self.versions[0]} (abc)'
        elif tool == 'openclaw' and rest[:2] == ('gateway', 'health'):
            out = json.dumps(self.health.pop(0) if self.health else OK)
        elif tool == 'openclaw' and rest[:2] == ('update', 'status'):
            out = self.status
        elif tool == 'openclaw' and rest[:1] == ('update',) and rest[1] not in ('repair',):
            self.during()
            return subprocess.CompletedProcess(args, self.update_exit, 'update log', '')
        return subprocess.CompletedProcess(args, 0, out, '')


class Update(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        (self.home / '.openclaw/state').mkdir(parents=True)
        (self.home / '.openclaw/openclaw.json').write_text('{"before": true}')
        self.db = self.home / '.openclaw/state/openclaw.sqlite'
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute('CREATE TABLE config_machine_state(state_key TEXT PRIMARY KEY, value_json TEXT, updated_at_ms INTEGER)')
            db.execute("INSERT INTO config_machine_state VALUES('authProfiles.store',?,1),('other','first',1)", (STORE % 'r1',))
        for name, value in (('HOME', self.home), ('KEPT', self.home / 'kept'), ('OPENCLAW', self.home / 'openclaw')):
            self.enterContext(patch.object(up, name, value))
        self.enterContext(patch.object(up.openclaw_gateway, 'wait', return_value=0))
        self.enterContext(patch.object(up.openclaw_gateway, 'port', return_value=18789))
        self.enterContext(patch.object(up.openclaw_gateway, 'accepts', return_value=True))
        self.enterContext(patch.object(up.time, 'sleep'))

    def go(self, action, fake, **payload):
        with patch.object(up, 'run', fake):
            try:
                return getattr(up, action)({'have': '2026.11.10', 'want': '2026.11.33', 'bridge': True,
                                            'scope': ['systemd-run', '--'], **payload})
            except RuntimeError as error:
                return error

    def test_an_update_runs_the_command_that_names_its_channel_and_keeps_a_copy_first(self):
        fake = Fake(['2026.11.33'])
        self.assertEqual(self.go('update', fake), {'openclaw': '2026.11.33', 'updated': True})
        self.assertEqual([r for r in fake.ran if r[1:2] == ('update',)][0][:2], ('openclaw', 'update'))  # in the scope given
        self.assertIn(('openclaw', 'update', '--channel', 'stable', '--tag', '2026.11.33', '--yes', '--json', '--timeout', '2700'), fake.ran)
        self.assertEqual(json.loads((up.KEPT / 'kept.json').read_text())['version'], '2026.11.10')
        self.assertEqual((up.KEPT / 'openclaw.json').read_text(), '{"before": true}')

    def test_one_that_fails_or_runs_out_of_time_ends_on_the_new_one_or_back_on_the_old_one(self):
        self.assertEqual(self.go('update', Fake(['2026.11.33'], update_exit=124))['openclaw'], '2026.11.33')
        nothing = Fake(['2026.11.10'], update_exit=1)
        self.assertIn('did not update', str(self.go('update', nothing)))
        self.assertNotIn(('npm', 'install'), [r[:2] for r in nothing.ran])
        # in, never healthy, not even after the doctor: the old one, its data and its config back
        config = self.home / '.openclaw/openclaw.json'
        half = Fake(['2026.11.33', '2026.11.10'], health=[{}] * 62 + [{'ok': True}], update_exit=124,
                    during=lambda: config.write_text('{"migrated": true}'))
        self.assertIn('back on 2026.11.10', str(self.go('update', half)))
        self.assertIn(('openclaw', 'doctor', '--fix', '--non-interactive'), half.ran)
        self.assertIn(('npm', 'install', '-g', '--prefix', str(self.home / '.local'), 'openclaw@2026.11.10', '--allow-scripts=openclaw'), half.ran)
        self.assertEqual((self.home / '.openclaw/openclaw.json').read_text(), '{"before": true}')

    def test_a_run_openclaw_left_open_is_closed_so_the_next_update_can_come(self):
        fake = Fake(['2026.11.33'], update_exit=1, status='{"abandonedRun": {"rule": "inactive-driver-dead"}}')
        self.assertEqual(self.go('update', fake), {'openclaw': '2026.11.33', 'updated': True, 'update_repair': 0})
        self.assertIn(('openclaw', 'update', 'repair', '--json'), fake.ran)

    def test_back_restores_the_copy_and_keeps_todays_signins(self):
        self.go('update', Fake(['2026.11.33']))
        with closing(sqlite3.connect(self.db)) as db, db:  # after the update: a refresh, and a chat the old one never saw
            db.execute("UPDATE config_machine_state SET value_json=?, updated_at_ms=2", (STORE % 'r2',))
            db.execute("UPDATE config_machine_state SET value_json='after' WHERE state_key='other'")
        result = self.go('back', Fake(['2026.11.33', '2026.11.10']))
        self.assertEqual(result, {'openclaw': '2026.11.10', 'updated': True, 'back': True})
        with closing(sqlite3.connect(self.db)) as db, db:  # the copy again, with the sign-ins as they are now
            rows = dict(db.execute('SELECT state_key, value_json FROM config_machine_state'))
        self.assertEqual((json.loads(rows['authProfiles.store']), rows['other']), (json.loads(STORE % 'r2'), 'first'))
        (up.KEPT / 'kept.json').unlink()
        self.assertIn('no kept OpenClaw', str(self.go('back', Fake(['2026.11.10']))))

    def test_an_update_the_agent_died_in_is_settled_with_the_copy_kept_for_it(self):
        self.go('update', Fake(['2026.11.33']))
        self.assertEqual(self.go('settle_left', Fake(['2026.11.33']))['openclaw'], '2026.11.33')
        half = Fake(['2026.11.10'], health=[{}] * 7 + [{'ok': True}])
        self.assertIn('back on 2026.11.10', str(self.go('settle_left', half)))
        other = Fake(['2026.11.33'])
        self.assertEqual(self.go('settle_left', other, have='2026.9.1'), {'openclaw': '2026.11.33', 'settled': False})
        self.assertNotIn('install', [r[1] for r in other.ran if r[0] == 'npm'])

    def test_its_last_line_is_the_result_or_why_not(self):
        with patch('sys.stdin') as stdin, patch.object(up, 'version', return_value=None), patch('builtins.print') as said:
            stdin.read.return_value = '{}'
            self.assertEqual(up.main(['back']), 1)
            self.assertIn('no kept OpenClaw', json.loads(said.call_args[0][0])['error'])
            self.assertEqual(up.main(['other']), 2)


if __name__ == '__main__':
    unittest.main()
