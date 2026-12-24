"""What a skill's own settings in OpenClaw lend the commands of a run in our own engine (machine/engine/tools/skill_env.py):
its variables and its key, by OpenClaw's rules, and never in anything but a command's environment. Made-up skills and keys."""
import json
import logging
import os
import secrets
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import installer  # noqa: E402
from machine.engine import tools  # noqa: E402
from machine.engine.tools import commands, hand_over, owner_settings, skill_env  # noqa: E402
from test_engine_commands import manager  # noqa: E402
from test_engine_gate import Case, run_of  # noqa: E402

KEY = 'made-up-key-0123456789'
WHY = 'skills.entries.sheets has a key of its own'
ASKS = 'metadata: {"openclaw": {"primaryEnv": "SHEETS_API_KEY", "requires": {"env": ["SHEETS_TOKEN"]}}}\n'
FILE = {'source': 'file', 'provider': 'kept', 'id': 'value'}


class SkillEnv(Case):
    def setUp(self):
        super().setUp()
        self.config = {'database': self.home + '/data/events.sqlite'}
        self.kept = Path(self.home, 'keys/sheets.key')
        for folder in ('data', 'keys', '.openclaw/workspace'):
            Path(self.home, folder).mkdir(parents=True)
        self.keep(KEY + '\n')
        self.skill('sheets', ASKS)
        self.listed()
        for patch in (mock.patch.object(commands, '_owner', lambda: None), mock.patch.dict(commands._known, limit=True),
                      mock.patch.dict(os.environ, XDG_CACHE_HOME=self.home + '/cache')):
            patch.start()
            self.addCleanup(patch.stop)

    def keep(self, text, mode=0o600):
        self.kept.unlink(missing_ok=True)
        self.kept.write_text(text)
        self.kept.chmod(mode)

    def skill(self, name, more=''):
        file = Path(self.home, '.openclaw/workspace/skills', name, 'SKILL.md')
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(f'---\nname: {name}\ndescription: Made up\n{more}---\n\nThe steps.\n')

    def listed(self, visible=True, primary='SHEETS_API_KEY'):
        rows = [{'name': 'sheets', 'source': 'openclaw-workspace', 'modelVisible': visible, 'primaryEnv': primary}]
        Path(self.home, 'data/skills-catalog.json').write_text(json.dumps({'at': 1, 'skills': rows}))

    def openclaw(self, entry, store=None, more=None):
        store = {'source': 'file', 'mode': 'singleValue', 'path': str(self.kept), **(store or {})}
        Path(self.home, '.openclaw/openclaw.json').write_text(json.dumps(
            {'skills': {'entries': {'sheets': entry}}, 'secrets': {'providers': {'kept': store, 'default': {'source': 'env'}, 'asked': {'source': 'exec', 'command': '/bin/true'}}}, **(more or {})}))

    def run_now(self):
        self.runs = getattr(self, 'runs', 0) + 1
        run = run_of(number=self.runs, config=self.config, tools=('exec', 'process', 'hand_over'))
        self.addCleanup(tools.close, run)  # last: then the session is forgotten whole
        self.addCleanup(commands.forget, run.session)
        return run

    def ask(self, run, command, **more):
        return tools.call(run, 'call', 'exec', json.dumps({'command': command, **more}))

    def keeps(self):
        return owner_settings.of(self.config).keeps(['exec'])

    def lent(self):
        return skill_env.variables(self.config, owner_settings.of(self.config).lends)[0]

    def test_a_key_in_a_file_and_a_variable_reach_a_command(self):
        self.openclaw({'env': {'SHEETS_BACKEND': 'file'}, 'apiKey': FILE})
        self.assertEqual(self.keeps(), [])
        run = self.run_now()
        self.assertEqual(self.ask(run, f'[ "$SHEETS_API_KEY" = {KEY} ] && echo "$SHEETS_BACKEND"'), 'file\n')
        self.keep('another-made-up-key')  # read when the command starts, not when the run did
        self.assertEqual(self.ask(run, '[ "$SHEETS_API_KEY" = another-made-up-key ] && echo new'), 'new\n')
        self.assertEqual(self.ask(run, 'echo "$SHEETS_BACKEND"', env={'SHEETS_BACKEND': 'other'}), 'other\n')

    @unittest.skipUnless(manager(), 'needs a systemd user manager')
    def test_in_a_unit_of_its_own(self):
        owner = f'the-machine-test-{secrets.token_hex(3)}.service'
        subprocess.run(['systemd-run', '--user', '--quiet', '--collect', f'--unit={owner}', 'sleep', '60'], check=True, timeout=30)
        self.addCleanup(subprocess.run, ['systemctl', '--user', 'stop', owner], capture_output=True, timeout=30)
        self.openclaw({'env': {'SHEETS_BACKEND': 'file'}, 'apiKey': FILE})
        lines, start = [], subprocess.Popen
        with mock.patch.object(commands, '_owner', lambda: owner), mock.patch.object(commands, 'SLICE', f'app-machinetest{secrets.token_hex(3)}.slice'), \
                mock.patch.object(subprocess, 'Popen', lambda line, **more: lines.append(line) or start(line, **more)):
            self.assertEqual(self.ask(self.run_now(), f'[ "$SHEETS_API_KEY" = {KEY[:9]}"{KEY[9:]}" ] && echo "$SHEETS_BACKEND $SHEETS_API_KEY"'), 'file [redacted:secret]\n')
        self.assertIn('--setenv=SHEETS_API_KEY', lines[0])
        self.assertNotIn(KEY, str(lines))

    def test_the_key_is_nowhere_but_in_the_environment(self):
        self.openclaw({'apiKey': FILE})
        kept = []
        run = self.run_now()
        run.act = lambda name, args: kept.append((name, args)) or {'active': True}
        with self.assertLogs(level=logging.DEBUG) as log:
            logging.getLogger().debug('one line, for assertLogs')
            said = [self.ask(run, 'env'), self.ask(run, 'printf %s "$SHEETS_API_KEY"'), self.ask(run, 'printf %s "${SHEETS_API_KEY%789}"; sleep 0.02; printf 789; echo; echo end'),
                    self.ask(run, 'seq 9000; echo "$SHEETS_API_KEY"; seq 9000')]
        self.assertIn('SHEETS_API_KEY=[redacted:secret]\n', said[0])
        self.assertEqual(said[1:3], ['[redacted:secret]', '[redacted:secret]\nend\n'])
        files = [f.read_text() for f in Path(self.home, 'cache/the-machine-commands').iterdir()]
        self.assertTrue(any('[redacted:secret]' in text for text in files))
        for place in (*said, *files, *log.output, repr(kept), repr(vars(run.switched)), repr(run.switched.lends)):
            self.assertNotIn(KEY, place)

    def test_which_values_are_hidden(self):
        env = {'MYSQL_PWD': 'made-up-1', 'DB_PASS': 'made-up-2', 'DBPASSWORD': 'made-up-3', 'MY_CREDENTIALS': 'made-up-4', 'BYPASS': 'made-up-5', 'SHEETS_BACKEND': 'made-up-6', 'MY_PASSPHRASE': 'file'}
        self.openclaw({'env': env, 'apiKey': 'k3y!'})
        said = self.ask(self.run_now(), 'echo "$MYSQL_PWD $DB_PASS $MY_CREDENTIALS $BYPASS $SHEETS_BACKEND $MY_PASSPHRASE $SHEETS_API_KEY"')
        self.assertEqual(said, '[redacted:secret] [redacted:secret] [redacted:secret] made-up-5 made-up-6 file [redacted:secret]\n')

    def test_settings_in_another_file(self):
        """An $include: what is in it can't be seen here."""
        for skills in ({'$include': './skills.json5'}, {'entries': {'$include': './entries.json5'}}, {'entries': {'sheets': {'$include': './sheets.json5'}}}):
            Path(self.home, '.openclaw/openclaw.json').write_text(json.dumps({'skills': skills}))
            found = owner_settings.of(self.config)
            self.assertEqual((found.keeps(['exec']), found.keeps(['read'])), (['skills.entries'], []), skills)

    def test_what_only_looks_like_the_start_of_a_key_is_said(self):
        self.openclaw({'apiKey': FILE})
        self.assertEqual(self.ask(self.run_now(), 'echo made; printf made-up'), 'made\nmade-up')
        self.assertIn('made-up\n[Something it started still runs', self.ask(self.run_now(), 'sleep 5 & printf made-up'))

    def test_handed_to_openclaw_halfway(self):
        self.openclaw({'apiKey': FILE})
        run = self.run_now()
        self.assertNotIn(KEY, self.ask(run, 'env'))
        with mock.patch.object(owner_settings.shutil, 'which', lambda name: '/made/up'):
            run.switched = None
            said = tools.call(run, 'call', 'hand_over', json.dumps({'needs': 'the browser', 'notes': 'Looked at the environment.'}))
        self.assertTrue(hand_over.went('hand_over', said))
        self.assertNotIn(KEY, said)

    def test_a_file_openclaw_would_not_take(self):
        self.openclaw({'apiKey': FILE})
        self.assertEqual(self.keeps(), [])
        for mode in (0o640, 0o604, 0o620):
            self.kept.chmod(mode)
            self.assertEqual(self.keeps(), [WHY], oct(mode))
        self.keep(KEY)
        link = Path(self.home, 'keys/link.key')
        for make in (link.symlink_to, link.hardlink_to):
            make(self.kept)
            self.openclaw({'apiKey': FILE}, {'path': str(link)})
            self.assertEqual(self.keeps(), [WHY])
            link.unlink()
        self.assertEqual(self.keeps(), [WHY], 'there is no file')
        self.openclaw({'apiKey': FILE}, {'path': '~/keys/sheets.key'})
        self.assertEqual(self.keeps(), [])
        for store in ({'path': 'keys/sheets.key'}, {'path': self.home}, {'mode': 'json'}, {'maxBytes': 5}, {'source': 'env'}):
            self.openclaw({'apiKey': FILE}, store)
            self.assertEqual(self.keeps(), [WHY], store)
        self.openclaw({'apiKey': FILE})
        for text in ('', '\n', '__OPENCLAW_REDACTED__'):
            self.keep(text)
            self.assertEqual(self.keeps(), [WHY], text)
        with mock.patch.object(os, 'geteuid', lambda: os.getuid() + 1):
            self.keep(KEY)
            self.assertEqual(self.keeps(), [WHY], 'someone else’s')

    def test_a_key_we_do_not_read_keeps_the_run_on_openclaw(self):
        for key in ({'source': 'env', 'provider': 'default', 'id': 'SHEETS'}, {'source': 'exec', 'provider': 'asked', 'id': 'value'}, {**FILE, 'id': 'other'},
                    {**FILE, 'provider': 'none'}, '${SHEETS}', 'SHEETS_KEY', 7):
            self.openclaw({'env': {'A': 'b'}, 'apiKey': key})
            self.assertEqual((self.keeps(), owner_settings.of(self.config).keeps(['read'])), ([WHY], []), key)
            self.assertEqual(self.lent(), {}, key)

    def test_only_a_skill_the_run_is_offered(self):
        for visible, entry in ((False, {}), (True, {'enabled': False})):
            self.listed(visible)
            self.openclaw({'env': {'A': 'b'}, 'apiKey': FILE, **entry})
            self.assertEqual((self.keeps(), self.lent()), ([], {}))
        self.listed()
        self.openclaw({'env': {'A': 'b'}})
        run = self.run_now()
        run.switched = owner_settings.of(self.config, None, skills=False)
        self.assertEqual(self.ask(run, 'echo "[$A]"'), '[]\n')

    def test_a_key_no_variable_is_named_for_goes_nowhere(self):
        """As the gog skill that comes with OpenClaw."""
        self.skill('sheets')
        self.listed(primary=None)
        self.openclaw({'env': {'SHEETS_BACKEND': 'file'}, 'apiKey': FILE})
        self.assertEqual((self.keeps(), self.lent()), ([], {'SHEETS_BACKEND': 'file'}))

    def test_what_is_set_already_stays(self):
        self.openclaw({'env': {'SHEETS_BACKEND': 'file', 'SHEETS_REGION': 'here'}, 'apiKey': FILE}, more={'env': {'vars': {'SHEETS_REGION': 'there'}}})
        with mock.patch.dict(os.environ, SHEETS_BACKEND='mine', SHEETS_API_KEY='theirs'):
            self.assertEqual(self.lent(), {'SHEETS_BACKEND': 'mine', 'SHEETS_REGION': 'there', 'SHEETS_API_KEY': 'theirs'})
            self.assertEqual(self.ask(self.run_now(), 'echo "$SHEETS_BACKEND $SHEETS_REGION"'), 'mine there\n')

    def test_changed_while_the_run_works(self):
        self.openclaw({'env': {'A': 'b'}, 'apiKey': FILE})
        run = self.run_now()
        self.assertEqual(self.ask(run, 'echo "[$A]"'), '[b]\n')
        self.kept.unlink()
        with self.assertLogs(level='WARNING') as log:
            self.assertEqual(self.ask(run, 'echo "[$A]"'), '[]\n')
        self.assertNotIn('sheets', str(log.output))

    CASES = ({'env': {'A': 'b', ' B ': 'c', 'EMPTY': ''}}, {'env': {'SHEETS_API_KEY': 'its own'}, 'apiKey': KEY}, {'apiKey': KEY}, {'env': {'SHEETS_TOKEN': 'x', 'OTHER_TOKEN': 'y', 'OTHER_SECRET': 'z'}},
             {'env': {'LD_PRELOAD': 'x', 'NODE_OPTIONS': 'x', 'git_config_count': '1', 'GH_TOKEN': 'x', 'HTTPS_PROXY': 'x', 'CARGO_TARGET_X_RUNNER': 'x', 'OPENSSL_CONF': 'x', 'FINE': 'x'}},
             {'env': {'A': 'x\0y', 'B': 'c'}}, {'env': {'A': 'b'}, 'enabled': False})

    def test_the_names_it_may_set(self):
        given = []
        for entry in self.CASES:
            self.openclaw(entry)
            self.assertEqual(self.keeps(), [], entry)
            given.append(self.lent())
        self.assertEqual(given, [{'A': 'b', 'B': 'c'}, {'SHEETS_API_KEY': 'its own'}, {'SHEETS_API_KEY': KEY}, {'SHEETS_TOKEN': 'x'}, {'FINE': 'x'}, {'B': 'c'}, {}])
        for name in ('FAL_KEY', 'OPENCLAW_HOME', 'with space'):  # OpenClaw's to say
            self.openclaw({'env': {name: 'x'}})
            self.assertEqual(self.keeps(), [WHY], name)

    @unittest.skipUnless(shutil.which('openclaw') and shutil.which('node'), 'needs OpenClaw')
    def test_the_same_as_openclaw_itself(self):
        files = [f for f in Path(installer.openclaw_package_dir(shutil.which('openclaw')), 'dist').glob('env-overrides-*.mjs') if '//!src/skills/runtime/env-overrides.ts' in f.read_text()]
        if len(files) != 1:
            self.skipTest('this OpenClaw keeps it elsewhere')
        code = '''const [file, cases] = process.argv.slice(1), all = Object.values(await import(file)), out = []
            const lend = all.find((f) => f.name === 'applySkillEnvOverrides')
            for (const entry of JSON.parse(cases)) {
              const undo = lend({config: {skills: {entries: {sheets: entry}}}, skills: [{skill: {name: 'sheets'}, metadata: {primaryEnv: 'SHEETS_API_KEY', requires: {env: ['SHEETS_TOKEN']}}}]})
              const during = {...process.env}; undo()
              out.push(Object.fromEntries(Object.entries(during).filter(([k]) => !(k in process.env))))
            }
            console.log('\\n' + JSON.stringify(out)); process.exit(0)'''
        done = subprocess.run(['node', '--input-type=module', '-e', code, str(files[0]), json.dumps(self.CASES)], capture_output=True, text=True, timeout=120,
                              env={'PATH': os.environ['PATH'], 'HOME': self.home}, cwd=self.home)
        self.assertEqual(done.returncode, 0, done.stderr[-1000:])
        theirs = json.loads(done.stdout.strip().split('\n')[-1])
        for entry, said in zip(self.CASES, theirs, strict=True):
            self.openclaw(entry)
            self.assertEqual(self.lent(), said, entry)


if __name__ == '__main__':
    unittest.main()
