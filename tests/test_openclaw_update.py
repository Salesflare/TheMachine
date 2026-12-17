"""machine/openclaw_update.py: an OpenClaw update ends on the new version healthy or on the old one with its data, also
when it runs out of time, fails or the server is reset in it; a run OpenClaw left open is closed first, and one that
stays open is a failure; `back` changes nothing until the old package and data are ready and checked, keeps today's
sign-ins, puts the live set back when the old one does not run, and goes on after a reset. No OpenClaw, npm or
systemd: a fake `run` over a real folder (the package's version is its package.json, as npm leaves it)."""
import json
import shutil
import sqlite3
import subprocess
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

import installer
from machine import openclaw_update as up

STORE = '{"profiles": {"openai-codex:default": {"refresh": "%s"}}}'
OK = {'ok': True, 'plugins': {'loaded': [up.BRIDGE]}}
OPEN = '{"abandonedRun": {"rule": "inactive-driver-dead"}}'


class Reset(BaseException):
    """The server reset: nothing after it runs."""


class Fake:
    """OpenClaw, npm and systemd over the test's home. `health`: the Gateway's answers in turn (then OK). `lands`: the
    version `openclaw update` leaves (default the one asked). `status`: `update status` answers in turn (then {})."""

    def __init__(self, test, health=None, update_exit=0, lands=None, status=(), repair_exit=0, npm_ok=True, stopped='inactive', broken=False):
        self.test, self.health, self.update_exit, self.lands = test, list(health or []), update_exit, lands
        self.status, self.repair_exit, self.npm_ok, self.stopped, self.ran = list(status), repair_exit, npm_ok, stopped, []
        self.broken = broken  # the kept package does not start

    def __call__(self, args, timeout=300, stdin=None, **kw):
        tool = Path(args[0]).name
        if tool == 'systemd-run':
            args = args[args.index('--') + 1:]
            tool = Path(args[0]).name
        rest = tuple(args[1:])
        self.ran.append((tool, *rest))
        out, code = '', 0
        if tool == 'openclaw' and rest == ('--version',):
            out = f'OpenClaw {up.package_version(up.PACKAGE)} (abc)'
        elif tool == 'openclaw' and rest[:2] == ('gateway', 'health'):
            out = json.dumps(self.health.pop(0) if self.health else OK)
        elif tool == 'openclaw' and rest[:2] == ('update', 'status'):
            out = self.status.pop(0) if self.status else '{}'
        elif tool == 'openclaw' and rest[:2] == ('update', 'repair'):
            code = self.repair_exit
        elif tool == 'openclaw' and rest[:1] == ('update',):
            self.test.config.write_text('{"migrated": true}')
            self.test.relocate()
            self.test.package(self.lands or rest[rest.index('--tag') + 1])
            code = self.update_exit
        elif tool == 'openclaw' and rest[:2] == ('models', 'status'):  # the main model; a provider it names but has not: missing
            cfg = json.loads(self.test.config.read_text())
            model = ((cfg.get('agents') or {}).get('defaults') or {}).get('model', {}).get('primary') or 'openai/gpt-6'
            known = model.startswith('openai/') or model.split('/')[0] in ((cfg.get('models') or {}).get('providers') or {})
            out = json.dumps({'resolvedDefault': model, 'auth': {'missingProvidersInUse': [] if known else [model.split('/')[0]]}})
        elif tool == 'node':
            out = '' if self.broken else f'OpenClaw {up.package_version(Path(args[1]).parent)}'
        elif tool == 'npm' and self.npm_ok:
            prefix, wanted = Path(args[args.index('--prefix') + 1]), next(a for a in args if a.startswith('openclaw@')).split('@')[1]
            self.test.package(wanted, prefix / 'lib/node_modules/openclaw')
        elif tool == 'npm':
            code, out = 1, 'npm ERR! network'
        elif tool == 'systemctl' and rest[1] == 'is-active':
            out = self.stopped
        return subprocess.CompletedProcess(args, code, out, '')


class Update(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        for name, value in (('HOME', self.home), ('KEPT', self.home / 'kept'), ('OPENCLAW', self.home / '.local/bin/openclaw'),
                            ('PACKAGE', self.home / '.local/lib/node_modules/openclaw'), ('DOING', self.home / 'kept/doing.json'),
                            ('STAGE', self.home / 'kept/stage'), ('LIVE_PACKAGE', self.home / 'kept/live-package'),
                            ('KEPT_PACKAGE', self.home / 'kept/package')):
            self.enterContext(patch.object(up, name, value))
        self.enterContext(patch.object(up.openclaw_gateway, 'wait', return_value=0))
        self.enterContext(patch.object(up.openclaw_gateway, 'port', return_value=18789))
        self.enterContext(patch.object(up.openclaw_gateway, 'accepts', return_value=True))
        self.enterContext(patch.object(up.time, 'sleep'))
        self.enterContext(patch('builtins.print'))
        names = {n for n in vars(up) if n.isupper() and isinstance(getattr(up, n), Path)}
        self.assertFalse({n for n in names if not str(getattr(up, n)).startswith(str(self.home))}, 'every path in the test home')
        (self.home / '.openclaw/state').mkdir(parents=True)
        self.config = self.home / '.openclaw/openclaw.json'
        self.config.write_text('{"before": true}')
        self.db = self.home / '.openclaw/state/openclaw.sqlite'
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute('CREATE TABLE config_machine_state(state_key TEXT PRIMARY KEY, value_json TEXT, updated_at_ms INTEGER)')
            db.execute("INSERT INTO config_machine_state VALUES('other','first',1)")
        self.agent_db = self.home / '.openclaw/agents/main/agent/openclaw-agent.sqlite'
        self.agent_db.parent.mkdir(parents=True)
        with closing(sqlite3.connect(self.agent_db)) as db, db:  # where 2026.11.10 keeps the shared sign-ins
            db.execute('CREATE TABLE auth_profile_store(store_key TEXT PRIMARY KEY, store_json TEXT, updated_at INTEGER)')
            db.execute("INSERT INTO auth_profile_store VALUES('primary',?,1)", (STORE % 'r1',))
        self.package('2026.11.10')

    def package(self, version, folder=None):
        folder = folder or up.PACKAGE
        folder.mkdir(parents=True, exist_ok=True)
        (folder / 'package.json').write_text(json.dumps({'name': 'openclaw', 'version': version, 'bin': {'openclaw': 'openclaw.mjs'}}))
        (folder / 'openclaw.mjs').write_text('// OpenClaw ' + version)

    def cfg(self):
        return json.loads(self.config.read_text())

    def relocate(self):
        """What 2026.11.33's doctor does: the shared store from the main agent's row into the state database's."""
        with closing(sqlite3.connect(self.agent_db)) as agent, agent, closing(sqlite3.connect(self.db)) as state, state:
            for (found,) in agent.execute("SELECT store_json FROM auth_profile_store WHERE store_key='primary'").fetchall():
                state.execute("INSERT INTO config_machine_state VALUES('authProfiles.store',?,1)", (found,))
                agent.execute("DELETE FROM auth_profile_store WHERE store_key='primary'")

    def signins(self):
        """Where the shared store is now: {'state' or 'agent': its refresh token}."""
        found = {}
        with closing(sqlite3.connect(self.db)) as db:
            for (text,) in db.execute("SELECT value_json FROM config_machine_state WHERE state_key='authProfiles.store'"):
                found['state'] = json.loads(text)['profiles']['openai-codex:default']['refresh']
        with closing(sqlite3.connect(self.agent_db)) as db:
            for (text,) in db.execute("SELECT store_json FROM auth_profile_store WHERE store_key='primary'"):
                found['agent'] = json.loads(text)['profiles']['openai-codex:default']['refresh']
        return found

    def rows(self):
        with closing(sqlite3.connect(self.db)) as db:
            return dict(db.execute('SELECT state_key, value_json FROM config_machine_state'))

    def go(self, action, fake, **payload):
        with patch.object(up, 'run', fake), patch.object(installer, 'run', fake):
            try:
                return getattr(up, action)({'have': '2026.11.10', 'want': '2026.11.33', 'bridge': True,
                                            'scope': ['systemd-run', '--'], **payload})
            except RuntimeError as error:
                return error

    def updated(self):
        self.assertEqual(self.go('update', Fake(self)), {'openclaw': '2026.11.33', 'updated': True})
        with closing(sqlite3.connect(self.db)) as db, db:  # after it: a sign-in, and a change the old one never saw
            db.execute("UPDATE config_machine_state SET value_json=? WHERE state_key='authProfiles.store'", (STORE % 'r2',))
            db.execute("UPDATE config_machine_state SET value_json='after' WHERE state_key='other'")

    def test_an_update_runs_the_command_that_names_its_channel_and_keeps_a_copy_first(self):
        fake = Fake(self)
        self.assertEqual(self.go('update', fake), {'openclaw': '2026.11.33', 'updated': True})
        self.assertIn(('openclaw', 'update', '--channel', 'stable', '--tag', '2026.11.33', '--yes', '--json', '--timeout', '2700'), fake.ran)
        self.assertEqual(json.loads((up.KEPT / 'kept.json').read_text())['version'], '2026.11.10')
        self.assertEqual((up.KEPT / 'openclaw.json').read_text(), '{"before": true}')
        self.assertEqual(up.package_version(up.KEPT_PACKAGE), '2026.11.10')  # the package too: going back needs no npm
        self.assertFalse(up.DOING.exists())
        self.assertEqual(sum(r[1:2] == ('update',) and '--tag' in r for r in fake.ran), 1)  # no retries on a log line

    def test_no_update_without_a_copy_of_the_package_that_runs_and_room_to_put_it_back(self):
        for fake, room in ((Fake(self, broken=True), 10 ** 12), (Fake(self), 10 ** 6)):
            with self.subTest(room=room), patch.object(up.shutil, 'disk_usage', return_value=shutil.disk_usage('/')._replace(free=room)):
                self.assertIn('stays on the version it runs', str(self.go('update', fake)))
                self.assertFalse(any('--tag' in r for r in fake.ran))
                self.assertEqual(up.package_version(up.PACKAGE), '2026.11.10')

    def test_one_that_fails_or_runs_out_of_time_ends_on_the_new_one_or_back_on_the_old_one(self):
        self.assertEqual(self.go('update', Fake(self, update_exit=124))['openclaw'], '2026.11.33')
        self.setUp()
        nothing = Fake(self, update_exit=1, lands='2026.11.10')
        self.assertIn('did not update', str(self.go('update', nothing)))
        self.assertFalse(any(r[0] == 'npm' for r in nothing.ran))
        self.setUp()  # in, never healthy, not even after the doctor: the old one, its data and its config back
        half = Fake(self, health=[{}] * 62, update_exit=124)
        result = self.go('update', half)
        self.assertIn('back on 2026.11.10', str(result))
        self.assertIn(('openclaw', 'doctor', '--fix', '--non-interactive'), half.ran)
        self.assertEqual((up.package_version(up.PACKAGE), self.cfg()), ('2026.11.10', {'before': True}))
        self.assertTrue(Path(f'{self.config}{up.ASIDE}').exists())  # the live set kept aside
        self.assertFalse(up.LIVE_PACKAGE.exists() or up.DOING.exists())

    def test_a_run_left_open_is_closed_first_and_one_that_stays_open_is_a_failure(self):
        fake = Fake(self, status=[OPEN, '{}'])
        self.assertEqual(self.go('update', fake)['updated'], True)
        repair = fake.ran.index(('openclaw', 'update', 'repair', '--json'))
        self.assertLess(repair, next(i for i, r in enumerate(fake.ran) if '--tag' in r))  # before the update
        self.setUp()
        stuck = Fake(self, status=[OPEN, OPEN], repair_exit=1)
        self.assertIn('still open', str(self.go('update', stuck)))
        self.assertFalse(any('--tag' in r for r in stuck.ran))
        self.setUp()  # left open by this update: closed after it; still open after the repair: try again
        self.assertIn('Try the update again', str(self.go('update', Fake(self, status=['{}', OPEN, OPEN]))))
        self.assertEqual(self.go('update', Fake(self, status=[OPEN, '{}']), have='2026.11.33'), {'openclaw': '2026.11.33', 'updated': False})

    def test_back_restores_the_copy_and_keeps_todays_signins_also_one_the_copy_never_had(self):
        self.updated()
        fake = Fake(self)
        self.assertEqual(self.go('back', fake), {'openclaw': '2026.11.10', 'updated': True, 'back': True})
        self.assertEqual((self.signins(), self.rows()['other']), ({'agent': 'r2'}, 'first'))  # its own place, never a second
        self.assertEqual((up.package_version(up.PACKAGE), self.cfg()), ('2026.11.10', {'before': True}))
        self.assertFalse(any(r[0] == 'npm' for r in fake.ran))  # the update's own copy of the package
        self.assertFalse(up.STAGE.exists() or up.LIVE_PACKAGE.exists() or up.DOING.exists())
        (up.KEPT / 'kept.json').unlink()
        self.assertIn('no kept OpenClaw', str(self.go('back', Fake(self))))

    def test_a_back_that_cannot_get_ready_changes_nothing_and_the_gateway_from_before_runs(self):
        self.updated()
        before = self.rows()
        full = OSError(28, 'No space left on device')
        on_disk = up.vault.write_private

        def no_room_for_switching(path, data):
            if b'"switching"' in data:
                raise full
            return on_disk(path, data)
        cases = (('does not run', Fake(self, broken=True), {}), ('did not stop', Fake(self, stopped='active'), {}),
                 ('could not be made ready', Fake(self), {'copy2': patch.object(up.shutil, 'copy2', side_effect=full)}),  # full after the stop
                 ('No space left', Fake(self), {'journal': patch.object(up.vault, 'write_private', side_effect=no_room_for_switching)}),
                 ('Not enough free disk', Fake(self), {'room': patch.object(up.shutil, 'disk_usage', return_value=shutil.disk_usage('/')._replace(free=10))}))
        for why, fake, patches in cases:
            with self.subTest(why=why):
                for each in patches.values():
                    each.start()
                try:
                    self.assertIn(why, str(self.go('back', fake)))
                finally:
                    for each in patches.values():
                        each.stop()
                self.assertEqual((up.package_version(up.PACKAGE), self.rows(), self.cfg()), ('2026.11.33', before, {'migrated': True}))
                self.assertFalse(list(self.home.rglob('*.putback')) or list(self.home.rglob('*' + up.ASIDE)))
                self.assertFalse(up.DOING.exists())  # nothing to go on with at the next start
                stops = [i for i, r in enumerate(fake.ran) if r == ('systemctl', '--user', 'stop', up.GATEWAY)]
                self.assertTrue(not stops or ('systemctl', '--user', 'start', up.GATEWAY) in fake.ran[stops[-1]:])  # started again
        shutil.rmtree(up.KEPT_PACKAGE), shutil.rmtree(up.STAGE)  # a copy kept without its package: npm, and without npm nothing changes
        self.assertIn('could not be installed', str(self.go('back', Fake(self, npm_ok=False))))
        with closing(sqlite3.connect(up.KEPT / 'db/agents/main/agent/openclaw-agent.sqlite')) as db, db:  # can't take the sign-ins
            db.execute('DROP TABLE auth_profile_store')
            db.execute('CREATE TABLE t(x)')
        self.assertIn('could not be made ready', str(self.go('back', Fake(self))))
        self.assertEqual(self.rows(), before)

    def test_back_keeps_a_provider_set_up_since_and_never_lands_without_the_main_model(self):
        self.updated()
        cfg = self.cfg()
        cfg.update(secrets={'providers': {'tm-included': {'source': 'file', 'path': '/k', 'mode': 'singleValue'}}},
                   models={'providers': {'included': {'baseUrl': 'https://x/ai/v1', 'apiKey': {'source': 'file', 'provider': 'tm-included', 'id': 'value'}}}},
                   agents={'defaults': {'model': {'primary': 'included/terra'}, 'models': {'included/terra': {}}}})
        self.config.write_text(json.dumps(cfg))
        self.assertEqual(self.go('back', Fake(self)), {'openclaw': '2026.11.10', 'updated': True, 'back': True})
        now = self.cfg()
        self.assertEqual((now['before'], now['models']['providers']['included']['apiKey']['provider'], now['agents']['defaults']['model']),
                         (True, 'tm-included', {'primary': 'included/terra'}))
        self.assertNotIn('migrated', now)  # the rest is the config from before
        self.setUp()
        self.updated()
        self.config.write_text(json.dumps(cfg))
        with patch.object(up, 'carry_config', side_effect=lambda kept, live: kept):  # an old one that would lose it
            self.assertIn('runs as before (2026.11.33)', str(self.go('back', Fake(self))))
        self.assertEqual((up.package_version(up.PACKAGE), self.cfg()), ('2026.11.33', cfg))

    def test_an_old_one_that_does_not_run_brings_the_live_set_back_as_it_was(self):
        self.updated()
        before = self.rows()
        result = self.go('back', Fake(self, health=[{}] * 31))
        self.assertIn('runs as before (2026.11.33)', str(result))
        self.assertEqual((up.package_version(up.PACKAGE), self.rows(), self.config.read_text()), ('2026.11.33', before, '{"migrated": true}'))
        self.assertFalse(list(self.home.rglob('*' + up.ASIDE)) or list(self.home.rglob('*.putback')) or up.LIVE_PACKAGE.exists() or up.DOING.exists())

    def test_a_reset_during_back_goes_on_at_the_next_start(self):
        for cut in ('switch', 'health'):
            with self.subTest(cut=cut):
                self.setUp()
                self.updated()
                replace, done = up.os.replace, []

                def cut_off(*a):  # the second rename of the switch, or the health check after it
                    done.append(a) if Path(a[1]) != up.DOING else None
                    if cut == 'switch' and len(done) == 2:
                        raise Reset()
                    return replace(*a)
                with patch.object(up.os, 'replace', side_effect=cut_off), \
                        patch.object(up, 'healthy', side_effect=Reset() if cut == 'health' else up.healthy):
                    with self.assertRaises(Reset):
                        self.go('back', Fake(self))
                self.assertIn(json.loads(up.DOING.read_text())['step'], ('switching', 'switched'))
                self.assertEqual(self.go('settle_left', Fake(self)), {'openclaw': '2026.11.10', 'updated': True, 'back': True})
                self.assertEqual((self.signins(), self.rows()['other']), ({'agent': 'r2'}, 'first'))
                self.assertEqual((up.package_version(up.PACKAGE), self.cfg()), ('2026.11.10', {'before': True}))
                self.assertFalse(up.DOING.exists() or list(self.home.rglob('*.putback')))

    def test_an_update_the_server_was_reset_in_is_settled_with_its_copy(self):
        with patch.object(up, 'settle', side_effect=Reset()), self.assertRaises(Reset):
            self.go('update', Fake(self))
        self.assertEqual(self.go('settle_left', Fake(self))['openclaw'], '2026.11.33')
        self.assertEqual(self.go('settle_left', Fake(self)), {'openclaw': '2026.11.33', 'settled': False})
        self.setUp()
        with patch.object(up, 'settle', side_effect=Reset()), self.assertRaises(Reset):
            self.go('update', Fake(self))
        self.assertIn('back on 2026.11.10', str(self.go('settle_left', Fake(self, health=[{}] * 62))))
        self.assertEqual(up.package_version(up.PACKAGE), '2026.11.10')

    def test_its_last_line_is_the_result_or_why_not(self):
        with patch('sys.stdin') as stdin, patch.object(up, 'version', return_value=None), patch('builtins.print') as said:
            stdin.read.return_value = '{}'
            self.assertEqual(up.main(['back']), 1)
            self.assertIn('no kept OpenClaw', json.loads(said.call_args[0][0])['error'])
            self.assertEqual(up.main(['other']), 2)


if __name__ == '__main__':
    unittest.main()
