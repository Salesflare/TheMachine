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

    def __init__(self, test, health=None, update_exit=0, lands=None, status=(), repair_exit=0, npm_ok=True, stopped='inactive', broken=False,
                 units=None, sessions=()):
        self.test, self.health, self.update_exit, self.lands = test, list(health or []), update_exit, lands
        self.status, self.repair_exit, self.npm_ok, self.stopped, self.ran = list(status), repair_exit, npm_ok, stopped, []
        self.broken = broken  # the kept package does not start
        self.units = dict(units or {})  # the app's and the node host's states (systemd), each stop/start changing it
        self.sessions = [list(s) for s in sessions]  # `sessions.list` activeOnly answers in turn (the last one stays)
        self.timeouts, self.scoped = {}, []  # scoped: what ran inside the agent's memory scope

    def __call__(self, args, timeout=300, stdin=None, **kw):
        tool = Path(args[0]).name
        if tool == 'systemd-run':
            args = args[args.index('--') + 1:]
            tool = Path(args[0]).name
            self.scoped.append((tool, *args[1:]))
        rest = tuple(args[1:])
        self.ran.append((tool, *rest))
        self.timeouts[(tool, *rest)] = timeout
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
        elif tool == 'openclaw' and rest[:3] == ('gateway', 'call', 'sessions.list'):
            found = (self.sessions[0] if len(self.sessions) == 1 else self.sessions.pop(0)) if self.sessions else []
            out = json.dumps({'sessions': [{'key': k, 'hasActiveRun': True} for k in found]})
        elif tool == 'systemctl' and rest[1] == 'is-active' and rest[2] in self.units:
            out = self.units[rest[2]]
        elif tool == 'systemctl' and rest[1] in ('stop', 'start') and rest[2] in self.units:
            self.units[rest[2]] = 'inactive' if rest[1] == 'stop' else 'active'
        elif tool == 'systemctl' and rest[1] == 'is-active':
            out = self.stopped if rest[2] == up.GATEWAY else 'inactive'
        return subprocess.CompletedProcess(args, code, out, '')


class Update(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        beside = self.home / '.local/lib/node_modules/.openclaw-before-update'
        for name, value in (('HOME', self.home), ('KEPT', self.home / 'kept'), ('OPENCLAW', self.home / '.local/bin/openclaw'),
                            ('PACKAGE', self.home / '.local/lib/node_modules/openclaw'), ('DOING', self.home / 'kept/doing.json'),
                            ('BESIDE', beside), ('STAGE', beside / 'stage'), ('LIVE_PACKAGE', beside / 'live-package'),
                            ('KEPT_PACKAGE', beside / 'package'), ('PAUSED', self.home / 'paused.json'), ('LOCK', self.home / 'update.lock')):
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

    def test_the_repair_after_an_update_runs_in_the_same_memory_scope(self):
        fake = Fake(self, health=[{}] * 4, update_exit=-9, status=['{}', OPEN, '{}'])  # the update ended for memory, the Gateway stopped
        self.assertEqual(self.go('update', fake), {'openclaw': '2026.11.33', 'updated': True, 'repaired': True})
        for step in (('openclaw', 'doctor', '--fix', '--non-interactive'), ('openclaw', 'update', 'repair', '--json')):
            self.assertIn(step, fake.ran)
            self.assertIn(step, fake.scoped)
        looks = [r for r in fake.ran[:fake.ran.index(('openclaw', 'doctor', '--fix', '--non-interactive'))] if r[:3] == ('openclaw', 'gateway', 'health')]
        self.assertEqual(len(looks), 4)  # a Gateway that is stopped: half a minute, not five
        self.setUp()
        fake = Fake(self, health=[{}] * 31, stopped='active', update_exit=1)  # one still starting gets its five minutes
        self.assertEqual(self.go('update', fake)['repaired'], True)
        self.setUp()  # an update that was cut off and is finished at the agent's next start: the same
        up.journal(action='update', have='2026.11.10', want='2026.11.33', step='update')
        self.package('2026.11.33')
        fake = Fake(self, health=[{}] * 4)
        self.assertEqual(self.go('settle_left', fake)['repaired'], True)
        self.assertIn(('openclaw', 'doctor', '--fix', '--non-interactive'), fake.scoped)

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

    def main(self, action, fake, **payload):
        """The command as the agent or the owner runs it: its result line, with what it paused started at its end."""
        with patch.object(up, 'run', fake), patch.object(installer, 'run', fake), patch('sys.stdin') as stdin, \
                patch('builtins.print') as said:
            stdin.read.return_value = json.dumps({'have': '2026.11.10', 'want': '2026.11.33', 'bridge': True, **payload})
            up.main([action])
        return json.loads(said.call_args[0][0])

    def test_on_a_self_hosted_machine_the_app_and_node_host_stay_stopped_until_the_end(self):
        units = {up.APP_UNIT: 'active', up.NODE_UNIT: 'active'}
        fake = Fake(self, units=units)
        self.assertEqual(self.main('update', fake), {'openclaw': '2026.11.33', 'updated': True})
        update = next(i for i, r in enumerate(fake.ran) if '--tag' in r)
        stops = [fake.ran.index(('systemctl', '--user', 'stop', u)) for u in units]
        starts = [i for i, r in enumerate(fake.ran) if r[:3] == ('systemctl', '--user', 'start') and r[3] in units]
        self.assertLess(max(stops), update)  # the node host no longer holds the state database
        self.assertEqual(len(starts), 2)  # each once, at the end: never midway
        self.assertGreater(min(starts), max(i for i, r in enumerate(fake.ran) if r[1:3] == ('gateway', 'health')))
        self.assertEqual(fake.units, units)
        self.assertFalse(up.PAUSED.exists())
        self.setUp()  # going back pauses them too, and a failed one starts them again
        self.updated()
        fake = Fake(self, units=units, health=[{}] * 31)
        self.assertIn('runs as before', self.main('back', fake)['error'])
        self.assertIn(('systemctl', '--user', 'stop', up.NODE_UNIT), fake.ran)
        self.assertEqual(fake.units, units)

    def test_a_hosted_machine_whose_agent_stopped_the_app_has_it_left_to_the_agent(self):
        fake = Fake(self)  # neither runs (the agent stopped the app; no node host)
        self.assertEqual(self.main('update', fake)['updated'], True)
        self.assertFalse([r for r in fake.ran if r[:2] == ('systemctl', '--user') and r[2] in ('stop', 'start') and r[3] != up.GATEWAY])

    def test_a_run_cut_off_starts_what_it_paused_at_its_settle(self):
        units = {up.APP_UNIT: 'active', up.NODE_UNIT: 'active'}
        fake = Fake(self, units=units)
        with patch.object(up, 'settle', side_effect=Reset()), patch.object(up, 'resume'), self.assertRaises(Reset):
            self.main('update', fake)  # the process ends there: nothing after it runs
        self.assertEqual(fake.units, {u: 'inactive' for u in units})  # still stopped: the switch is not settled
        self.assertTrue(up.PAUSED.exists())
        self.assertEqual(self.main('settle', fake)['openclaw'], '2026.11.33')
        self.assertEqual(fake.units, units)
        self.assertFalse(up.PAUSED.exists())

    def test_running_sessions_get_their_time_then_are_ended_the_way_openclaws_stop_ends_them(self):
        fake = Fake(self, sessions=[['agent:main:main', 'agent:main:cron:1'], ['agent:main:cron:1']])
        self.assertEqual(self.go('update', fake, drain=0)['updated'], True)
        aborts = [json.loads(r[r.index('--params') + 1]) for r in fake.ran if r[1:4] == ('gateway', 'call', 'sessions.abort')]
        self.assertEqual(aborts, [{'key': 'agent:main:cron:1', 'clearQueued': True}])
        self.assertLess(max(i for i, r in enumerate(fake.ran) if r[1:4] == ('gateway', 'call', 'sessions.abort')),
                        next(i for i, r in enumerate(fake.ran) if '--tag' in r))
        self.setUp()  # work that finishes within its time is not ended
        fake = Fake(self, sessions=[['agent:main:main'], []])
        self.go('update', fake, drain=600)
        self.assertFalse([r for r in fake.ran if 'sessions.abort' in r])
        self.setUp()  # a Gateway that does not say: OpenClaw's own drain, bounded by its stop budget
        fake = Fake(self)
        with patch.object(up, 'active_sessions', return_value=None):
            self.assertEqual(self.go('update', fake)['updated'], True)

    def test_with_keep_chats_what_still_runs_refuses_the_update_and_is_never_ended(self):
        for sessions in ([['agent:main:main']], [[], [], ['agent:main:main']], [[], [], [], ['agent:main:main']]):  # still going; since the app stopped; since the copy
            self.setUp()
            fake = Fake(self, sessions=sessions)
            self.assertIsInstance(self.go('update', fake, drain=0, keep_chats=True), up.Refused, sessions)
            self.assertFalse([r for r in fake.ran if 'sessions.abort' in r or '--tag' in r or r[:3] == ('systemctl', '--user', 'stop') and up.GATEWAY in r])
            self.assertFalse(up.DOING.exists())
        self.setUp()
        with patch.object(up, 'active_sessions', return_value=None):  # it can't say
            self.assertIsInstance(self.go('update', Fake(self), drain=0, keep_chats=True), up.Refused)
        self.setUp()
        self.assertEqual(self.go('update', Fake(self), keep_chats=True)['updated'], True)

    def test_its_time_grows_with_the_data_and_leaves_room_for_the_gateways_drain(self):
        for data, seconds in ((10 ** 6, 2700), (13.5e9, 6750), (40e9, up.BUDGET_MAX)):
            with self.subTest(data=data):
                self.setUp()
                fake = Fake(self)
                with patch.object(up, 'data_size', return_value=data), patch.object(up, 'stop_budget', return_value=330), \
                        patch.object(up, 'room', return_value=True):
                    self.go('update', fake)
                call = next(r for r in fake.ran if '--tag' in r)
                self.assertEqual(call[call.index('--timeout') + 1], str(seconds))
                self.assertEqual(fake.timeouts[call], seconds + 330 + 600)
        with patch.object(up, 'run', return_value=subprocess.CompletedProcess([], 0, 'TimeoutStopUSec=5min 30s\n', '')):
            self.assertEqual(up.stop_budget(), 330)
        with patch.object(up, 'run', return_value=subprocess.CompletedProcess([], 0, 'TimeoutStopUSec=infinity\n', '')):
            self.assertEqual(up.stop_budget(), 330)

    def test_the_package_copies_live_beside_the_package_so_going_back_renames_on_its_own_mount(self):
        self.updated()
        self.assertEqual(up.KEPT_PACKAGE.parent.parent, up.PACKAGE.parent)
        self.assertFalse(list(up.BESIDE.glob('rename-check')) or list(up.PACKAGE.parent.glob('.openclaw-rename-check')))
        self.assertEqual(self.go('back', Fake(self))['back'], True)
        self.setUp()  # where a rename into the package's folder fails (another mount): no update, nothing changed
        replace = up.os.replace

        def across(a, b):
            if Path(b).name == '.openclaw-rename-check':
                raise OSError(18, 'Invalid cross-device link')
            return replace(a, b)
        fake = Fake(self)
        with patch.object(up.os, 'replace', side_effect=across):
            self.assertIn('could not be switched by rename', str(self.go('update', fake)))
        self.assertFalse(any('--tag' in r for r in fake.ran) or up.BESIDE.exists() or up.KEPT.exists())
        self.assertEqual(up.package_version(up.PACKAGE), '2026.11.10')

    def test_room_is_counted_on_each_disk_its_copies_go_to(self):
        (self.home / 'a').mkdir()
        asked, disk = [], shutil.disk_usage('/')

        def usage(folder, free=25):
            asked.append(folder)
            return disk._replace(free=free)
        with patch.object(up.shutil, 'disk_usage', side_effect=usage):
            self.assertTrue(up.room({self.home / 'a': 10, self.home / 'b/c': 10}))  # one disk: asked once, for both
            self.assertEqual(len(asked), 1)
        with patch.object(up.shutil, 'disk_usage', side_effect=lambda f: usage(f, free=15)):
            self.assertFalse(up.room({self.home / 'a': 10, self.home / 'b/c': 10}))

    def test_tidy_removes_its_copies_once_an_ended_update_or_back_is_keep_days_old(self):
        self.updated()
        self.assertEqual(json.loads((up.KEPT / 'kept.json').read_text())['ended']['how'], 'updated')
        self.assertEqual(up.tidy(7), {'tidied': False})  # going back stays possible meanwhile
        self.assertEqual(self.go('back', Fake(self))['back'], True)
        aside = list(self.home.rglob('*' + up.ASIDE))
        self.assertTrue(aside)
        later = up.time.time() + 8 * 86400
        up.journal(action='back', have='2026.11.10', step='staging')  # one under way: never
        self.assertFalse(up.tidy(7, now=later)['tidied'])
        up.journal()
        with up.locked():  # another run holds the lock (the nightly pass during an update): never
            self.assertFalse(up.tidy(7, now=later)['tidied'])
        self.assertTrue(up.tidy(7, now=later)['tidied'])
        self.assertFalse(up.KEPT.exists() or up.BESIDE.exists() or list(self.home.rglob('*' + up.ASIDE)))
        self.assertEqual((up.package_version(up.PACKAGE), self.cfg()), ('2026.11.10', {'before': True}))  # the live set stays
        self.setUp()  # keep_days 0: gone right at the end of a verified update
        self.assertEqual(self.main('update', Fake(self), keep_days=0)['updated'], True)
        self.assertFalse(up.KEPT.exists() or up.BESIDE.exists())
        self.setUp()  # an update that ends nowhere verified keeps its copy for the next start's settle
        with patch.object(up, 'settle', side_effect=Reset()), patch.object(up, 'resume'), self.assertRaises(Reset):
            self.main('update', Fake(self), keep_days=0)
        self.assertTrue(up.KEPT_PACKAGE.exists() and up.DOING.exists())

    def test_its_own_copy_stays_beside_openclaws(self):
        """OpenClaw's capture is best effort and retired after a success; going back needs this one (module doc)."""
        fake = Fake(self)
        self.go('update', fake)
        self.assertTrue((up.KEPT / 'db/state/openclaw.sqlite').exists())
        self.assertIn('best effort', up.__doc__)

    def test_its_last_line_is_the_result_or_why_not(self):
        with patch('sys.stdin') as stdin, patch.object(up, 'version', return_value=None), patch('builtins.print') as said:
            stdin.read.return_value = '{}'
            self.assertEqual(up.main(['back']), 1)
            self.assertIn('no kept OpenClaw', json.loads(said.call_args[0][0])['error'])
            self.assertEqual(up.main(['other']), 2)


if __name__ == '__main__':
    unittest.main()
