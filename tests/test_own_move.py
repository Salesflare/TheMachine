"""An installed Machine that takes its AI over from OpenClaw (machine/engine/own_move.py, `assistant openclaw unused` and `back`). A made-up home
folder with a made-up OpenClaw in it; no provider is asked anything and no service is touched."""
import contextlib
import io
import json
import os
import sqlite3
import stat
import subprocess
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import chat_model  # noqa: E402
import cli  # noqa: E402
import model_check  # noqa: E402
from machine.models import direct as model_direct  # noqa: E402
import model_fallback  # noqa: E402
import models  # noqa: E402
from machine import answer_size, key_files, openclaw_cli, openclaw_off, openclaw_switch, own_place  # noqa: E402
from machine.app import status  # noqa: E402
from machine.app.own_ai import OwnAiApp  # noqa: E402
from machine.credentials import own_chatgpt  # noqa: E402
from machine.engine import account, own_ai, own_move, release, route, runner  # noqa: E402
from machine.engine.tools import owner_settings, skill_env  # noqa: E402
from machine.export import moving  # noqa: E402

KEY, OTHER, HEAD, TOOL = 'sk-ant-made-up-0123456789abcdef', 'their-own-key-0123456789', 'made-up-header-0123456789', 'made-up-tool-key-0123456789'
MINE = {'baseUrl': 'https://models.example/v1', 'api': 'openai-completions', 'apiKey': OTHER, 'headers': {'X-Team': HEAD},
        'models': [{'id': 'big', 'contextWindow': 90_000, 'reasoning': True, 'note': 'x'}, {'id': 'other', 'contextWindow': 64_000}]}


class Home(unittest.TestCase):
    """HOME with a space in it, as on a Mac or below a Windows folder in WSL."""
    def setUp(self):
        self.home = Path(self.enterContext(tempfile.TemporaryDirectory())).resolve() / 'My Home'
        self.theirs, self.data = self.home / '.openclaw', self.home / '.local/share/personal-assistant'
        (self.theirs / 'workspace').mkdir(parents=True)
        self.data.mkdir(parents=True)
        kept = {k: v for k, v in os.environ.items() if not k.startswith(('OPENCLAW_', 'ASSISTANT_'))}
        self.enterContext(mock.patch.dict(os.environ, {**kept, 'HOME': str(self.home)}, clear=True))
        self.enterContext(mock.patch.object(release, 'starts', return_value=True))
        self.enterContext(mock.patch.object(openclaw_cli, 'closed', False))
        self.path, self.database = self.data / 'config.json', self.data / 'events.sqlite'
        self.config = {'database': str(self.database), 'openclaw_config': str(self.theirs / 'openclaw.json'), 'openclaw_state': str(self.theirs / 'state/openclaw.sqlite'), 'accounts': []}
        self.path.write_text(json.dumps(self.config))
        with contextlib.closing(sqlite3.connect(self.database)) as db, db:
            db.execute('CREATE TABLE preparations(status TEXT,error TEXT,decision_id TEXT,created_at TEXT,started_at TEXT,updated_at TEXT,retry_at TEXT,provider_wait TEXT)')
            db.execute('CREATE TABLE review_runs(run_id TEXT,status TEXT,updated_at TEXT,error TEXT,started_at TEXT)')
        self.openclaw('anthropic/claude-opus-5-5@work', ['mine/big', 'groq/unknown'])
        self.asked, self.fails, self.ran = [], (), []
        self.enterContext(mock.patch.object(account, 'check', self.answers))
        self.enterContext(mock.patch.object(openclaw_switch.service, 'restart', lambda *a, **k: self.done('app')))
        self.enterContext(mock.patch.object(openclaw_switch.service, 'active', lambda run=None: True))
        self.enterContext(mock.patch.object(openclaw_switch.openclaw_gateway, 'unit', lambda run=None: 'openclaw-gateway.service'))
        self.enterContext(mock.patch.object(openclaw_switch.openclaw_gateway, 'running', lambda *a, **k: True))
        self.enterContext(mock.patch('shutil.which', lambda name, *a, **k: '/x/' + str(name)))

    def openclaw(self, main, more=(), **settings):
        (self.theirs / 'openclaw.json').write_text(json.dumps({
            'agents': {'defaults': {'model': {'primary': main, 'fallbacks': list(more)}, 'thinkingDefault': 'low', 'models': {
                'anthropic/claude-opus-5-5': {'alias': 'opus', 'params': {'thinking': 'high', 'secret': TOOL}}, 'mine/big': {}}}},
            'models': {'providers': {'mine': MINE}}, 'env': {'ANTHROPIC_API_KEY': KEY, 'BRAVE_API_KEY': TOOL},
            'tools': {'deny': ['web_fetch']}, 'mcp': {'servers': {'notes': {'url': 'https://mcp.example', 'headers': {'Authorization': TOOL}}}},
            'skills': {'entries': {'weather': {'env': {'CITY': 'Ghent'}}}}, **settings}))

    def answers(self, config, model=None, ask=None):
        way = route.way_to(config, *model.split('/', 1))
        self.asked.append((model, way.key, openclaw_off.unused(config)))
        return model not in self.fails, None

    def done(self, name):
        self.ran.append(name)
        return subprocess.CompletedProcess([], int(name in self.fails), '', '')

    def run_it(self, args, **_):
        return self.done(args[2] if 'plugins' in args else 'other')

    def unused(self, **more):
        openclaw_switch.unused(self.path, self.run_it, **{'agreed': True, 'sleep': lambda s: None, 'check': lambda config: [], **more})

    def back(self):
        openclaw_switch.back(self.path, self.run_it, sleep=lambda s: None)

    def now(self):
        return json.loads(self.path.read_text())

    def refused(self, words, **more):
        with self.assertRaises(openclaw_switch.Refused) as said:
            self.unused(**more)
        self.assertIn(words, ' '.join(said.exception.reasons))
        for key in (KEY, OTHER, HEAD, TOOL):
            self.assertNotIn(key, ' '.join(said.exception.reasons))
        return said.exception.reasons

    def ours(self):
        folder = self.data / 'ai'
        return {p.name for p in folder.iterdir()} if folder.exists() else set()


class Moving(Home):
    def test_the_model_its_key_and_what_stands_in_for_it_come_along(self):
        before = {p: p.read_bytes() for p in self.theirs.rglob('*') if p.is_file()}
        self.unused()
        config = self.now()
        self.assertEqual({name: config[name] for name in own_move.NAMES}, {'openclaw_off': 'unused', 'ai_settings': str(self.data / 'ai/settings.json'), **own_move.ENGINE})
        self.assertEqual(config['openclaw_config'], self.config['openclaw_config'])  # their file stays theirs
        self.assertEqual({p: p.read_bytes() for p in before}, before)
        self.assertEqual(model_fallback.configured(config), ('anthropic/claude-opus-5-5', ['mine/big']))
        self.assertEqual(self.asked, [('anthropic/claude-opus-5-5', KEY, True), ('mine/big', OTHER, True)])  # each once, before the switch
        way, old = route.way_to(config), route.way_to(self.config)
        self.assertEqual((way, way.key, way.effort), (old, KEY, 'high'))
        self.assertEqual(route.way_to(config, 'mine', 'big'), route.way_to(self.config, 'mine', 'big'))
        self.assertEqual(route.way_to(config, 'mine', 'big').headers, {'X-Team': HEAD})
        for read in (chat_model.main, models.openclaw_model, models.main_model, own_ai.chosen):
            (self.theirs / 'openclaw.json').write_text(json.dumps({'agents': {'defaults': {'model': 'x/y'}}}))  # what they change there is theirs
            self.assertIn('anthropic/claude-opus-5-5', str(read(config)), read)
        self.assertEqual(model_direct.level(config, 'mine/big'), 'low')
        self.assertEqual(answer_size.config_path(config), self.data / 'ai/settings.json')
        self.assertNotEqual(model_check.sign_in_stamp(config).split(',')[0], '-')

    def test_a_speech_model_they_listed_comes_along_and_nothing_else_of_its_provider(self):
        sound = {**MINE, 'models': [{'id': 'chat'}, {'id': 'whisper-large'}]}
        self.openclaw('anthropic/claude-opus-5-5', models={'providers': {'mine': MINE, 'sound': sound, 'bare': {'models': [{'id': 'whisper'}]}}})
        said = ' '.join(own_move.told(self.config, ['anthropic/claude-opus-5-5'], self.path))
        self.assertIn('sound/whisper-large comes along, to write down', said)
        self.unused()
        config = self.now()
        self.assertEqual(route.way_to(config, 'sound', 'whisper-large').key, OTHER)
        providers = json.loads((self.data / 'ai/settings.json').read_text())['models']['providers']
        self.assertEqual([row['id'] for row in providers['sound']['models']], ['whisper-large'])
        self.assertNotIn('bare', providers)
        self.assertEqual([ref for ref, _, _ in self.asked], ['anthropic/claude-opus-5-5'])  # tried when it is first needed: it never stops the switch

    def test_only_the_keys_of_its_models_and_only_for_this_account(self):
        self.unused()
        ai = self.data / 'ai'
        self.assertEqual(self.ours(), {'settings.json', 'anthropic.key', 'mine.key', 'mine-2.key'})
        self.assertEqual({stat.S_IMODE(p.stat().st_mode) for p in ai.iterdir()} | {stat.S_IMODE(ai.stat().st_mode) << 12}, {0o600, 0o700 << 12})
        self.assertEqual({p.read_text() for p in ai.glob('*.key')}, {KEY, OTHER, HEAD})
        said = (ai / 'settings.json').read_text() + self.path.read_text() + openclaw_switch.record(self.path).read_text()
        for key in (KEY, OTHER, HEAD, TOOL):
            self.assertNotIn(key, said)
        self.assertNotIn(TOOL, ''.join(p.read_text() for p in ai.iterdir()))
        self.assertIn('~/.local/share', said)  # and right after a move to another computer
        for file in ai.iterdir():
            for tool, params in (('read', {'path': str(file)}), ('exec', {'command': f'cat "{file}"'})):
                self.assertTrue(key_files.refused(tool, params, self.home, self.now()), file)
        link = self.home / 'notes.txt'
        link.symlink_to(ai / 'mine.key')
        self.assertTrue(key_files.refused('read', {'path': str(link)}, self.home, self.now()))
        self.assertFalse(key_files.refused('read', {'path': str(self.theirs / 'openclaw.json')}, self.home, self.now()))  # as today

    def test_what_is_openclaws_is_still_read_there(self):
        self.unused()
        config = self.now()
        self.assertTrue(owner_settings.of(config, route.way_to(config)).off_there('web_fetch'))
        self.assertEqual(route.theirs(config)['skills']['entries']['weather']['env'], {'CITY': 'Ghent'})
        self.assertEqual(skill_env.route.theirs(config)['mcp'], route.theirs(self.config)['mcp'])

    def test_an_openclaw_on_the_windows_side_of_wsl(self):
        there = self.home.parent / 'mnt/c/Users/Some One/.openclaw'
        there.parent.mkdir(parents=True)
        self.theirs.rename(there)
        self.path.write_text(json.dumps({**self.config, 'openclaw_config': str(there / 'openclaw.json'), 'openclaw_state': str(there / 'state/openclaw.sqlite'), 'openclaw_workspace': str(there / 'workspace')}))
        self.assertIn(f'({there})', ' '.join(self.refused('--yes', agreed=False)))
        self.unused()
        self.assertEqual((route.way_to(self.now()).key, own_move.lost(self.now()), len(self.ours())), (KEY, '', 4))
        (there / 'openclaw.json').unlink()  # the drive isn't there
        self.assertIn(str(there / 'openclaw.json'), own_move.lost(self.now()))

    def test_first_it_only_says_what_changes(self):
        said = ' '.join(self.refused('--yes', agreed=False))
        for words in ('anthropic/claude-opus-5-5 comes along, and so does your key for Anthropic', 'mine/big comes along', 'groq/unknown', 'Settings, Model', 'Keep OpenClaw’s folder (~/.openclaw)'):
            self.assertIn(words, said)
        self.assertEqual((self.now(), self.ours(), self.asked, self.ran), (self.config, set(), [], []))
        self.assertFalse(openclaw_switch.record(self.path).exists())

    def test_one_that_does_not_answer_leaves_openclaw_in_use(self):
        for fails in ('anthropic/claude-opus-5-5', 'mine/big'):
            self.fails = (fails,)
            self.refused(f'{fails} didn’t answer')
            self.assertEqual((self.now(), self.ours(), self.ran), (self.config, set(), []))
            self.assertFalse(openclaw_switch.record(self.path).exists())
        self.fails = ()
        said = iter(([], ['Something new']))
        self.refused('Something new', check=lambda config: next(said))
        for fails in ('app', 'disable'):
            self.fails = (fails,)
            self.refused('everything is as it was')
            self.assertEqual((self.now(), self.ours()), (self.config, set()))
        with mock.patch.object(own_move, 'write_private', side_effect=OSError(28, 'No space left on device')):
            self.refused('No space left')
        self.assertEqual((self.now(), self.ours()), (self.config, set()))

    def test_back_puts_every_setting_as_it_was(self):
        for own in ({}, {'own_loop': True, 'own_loop_kinds': ['review']}, {'own_loop': False, 'own_loop_browser': False}):
            with self.subTest(own):
                self.path.write_text(json.dumps({**self.config, **own}))
                self.unused()
                self.path.write_text(json.dumps({**self.now(), 'timezone': 'UTC'}))  # changed meanwhile
                self.back()
                self.assertEqual((self.now(), self.ours()), ({**self.config, **own, 'timezone': 'UTC'}, set()))
                self.assertFalse(openclaw_switch.record(self.path).exists())

    def test_a_way_back_that_does_not_start_leaves_it_working_without_openclaw(self):
        self.unused()
        there, files = self.now(), self.ours()
        starts = iter((False, True))
        with mock.patch.object(openclaw_switch, 'app_up', lambda run, sleep: next(starts)), self.assertRaises(openclaw_switch.Refused) as said:
            self.back()
        self.assertIn('The Machine works on without it', said.exception.reasons[0])
        self.assertEqual((self.now(), self.ours(), route.way_to(self.now()).key), (there, files, KEY))
        self.assertEqual((self.ran[-1], openclaw_switch.state(self.path, self.run_it)['unfinished']), ('disable', None))
        self.fails = ('enable',)
        with self.assertRaises(openclaw_switch.Refused):
            self.back()
        self.assertEqual((self.now(), self.ours(), self.ran[-1]), (there, files, 'disable'))
        self.fails = ()
        with mock.patch.object(openclaw_switch, 'app_up', side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
            self.back()  # cut off once config.json is OpenClaw's again
        starts = iter((False, True))
        with mock.patch.object(openclaw_switch, 'app_up', lambda run, sleep: next(starts)), self.assertRaises(openclaw_switch.Refused):
            self.back()
        self.assertEqual((self.now(), self.ours()), (there, files))
        self.back()
        self.assertEqual((self.now(), self.ours()), (self.config, set()))

    def test_what_blanks_keys_in_openclaw_goes_in_first_and_out_last(self):
        keep, bridge = 'the-machine-keep', 'personal-assistant-bridge'
        said, theirs = [], self.theirs / 'openclaw.json'

        def run(args, **_):
            if 'plugins' in args:
                name = Path(args[-1]).name.replace('openclaw-plugin', bridge) if not args[-1].endswith('openclaw-keep') else keep
                said.append((args[2], name))
                if args[2] in self.fails:
                    return subprocess.CompletedProcess([], 1, '', '')
                settings = json.loads(theirs.read_text())
                settings.setdefault('plugins', {}).setdefault('entries', {}).setdefault(name, {})['enabled'] = args[2] != 'disable'
                theirs.write_text(json.dumps(settings))
            return subprocess.CompletedProcess([], 0, '', '')
        with mock.patch.object(self, 'run_it', run):
            self.assertIn(openclaw_switch.KEEPS, self.refused('--yes', agreed=False))
            self.assertNotIn(openclaw_switch.KEEPS, self.refused('--yes', agreed=False, guard=False))
            self.assertEqual(said, [])
            self.unused()
            self.assertEqual(said, [('install', keep), ('enable', keep), ('disable', bridge)])
            self.unused(guard=False)  # changed their mind
            self.assertEqual(said[3:], [('disable', keep)])
            self.back()
            self.unused()
            said.clear()
            self.back()
            self.assertEqual(said, [('install', bridge), ('enable', bridge), ('disable', keep)])
            said.clear()
            self.unused(guard=False)
            self.assertEqual(said, [('disable', bridge)])
            self.back()
            said.clear()
            self.fails = ('install',)
            self.refused('--without-key-guard')
            self.assertEqual((self.now(), said), (self.config, [('install', keep)]))  # and the bridge stays

    def test_only_its_own_files_go(self):
        ai = self.data / 'ai'
        ai.mkdir()
        (ai / 'mine.key').write_text(OTHER)
        (ai / 'other.key').write_text('x' * 20)
        self.openclaw('mine/big', models={'providers': {'mine': {**MINE, 'apiKey': {'source': 'file', 'provider': 'k', 'id': 'value'}}}},
                      secrets={'providers': {'k': {'source': 'file', 'path': str(ai / 'mine.key'), 'mode': 'singleValue'}}})
        self.fails = ('mine/big',)
        self.refused('didn’t answer')
        self.fails = ()
        self.unused()
        self.assertEqual(self.ours(), {'settings.json', 'mine.key', 'other.key', 'mine-2.key', 'mine-2-2.key'})
        self.back()
        self.assertEqual((self.ours(), (ai / 'mine.key').read_text(), route.way_to(self.now()).key), ({'mine.key', 'other.key'}, OTHER, OTHER))

    def test_no_name_of_a_provider_is_that_of_a_try(self):
        self.openclaw('trying/big', ['Trying/big'], models={'providers': {'trying': MINE, 'Trying': MINE}})
        self.unused()
        own_ai.tidy(self.now())  # as at a start
        self.assertEqual((route.way_to(self.now()).key, route.way_to(self.now(), 'Trying', 'big').key), (OTHER, OTHER))
        self.assertEqual(len({name.lower() for name in self.ours()} - set(own_ai.TRYING)), 5)

    def test_each_key_and_header_is_asked_once(self):
        rows = [{'id': 'big'}, {'id': 'same'}, {'id': 'team', 'headers': {'X-Team': 'another-made-up-header'}}]
        self.openclaw('mine/big', ['mine/same', 'mine/team'], models={'providers': {'mine': {**MINE, 'models': rows}}})
        self.fails = ('mine/team',)
        self.refused('mine/team didn’t answer')
        self.fails, self.asked = (), []
        self.unused()
        self.assertEqual([ref for ref, *_ in self.asked], ['mine/big', 'mine/team'])

    def test_one_that_was_cut_off_is_finished_or_undone(self):
        for where in ('settle', 'put', 'new_buttons'):
            for then in (self.unused, self.back):
                with self.subTest(where=where, then=then.__name__):
                    with mock.patch.object(openclaw_switch, where, side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
                        self.unused()
                    self.assertEqual(openclaw_switch.state(self.path, self.run_it)['unfinished'], 'unused')
                    then()
                    if then == self.unused:
                        self.assertEqual((self.now()['ai_settings'], self.ours()), (str(self.data / 'ai/settings.json'), {'settings.json', 'anthropic.key', 'mine.key', 'mine-2.key'}))
                        self.back()
                    self.assertEqual((self.now(), self.ours()), (self.config, set()))
        self.unused()
        with mock.patch.object(openclaw_switch, 'settle', side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
            self.back()
        self.unused()
        self.back()
        self.assertEqual(self.now(), self.config)

    def test_one_that_was_unused_before_takes_its_ai_over_with_the_same_command(self):
        self.path.write_text(json.dumps({**self.config, 'openclaw_off': 'unused', 'own_loop': True}))
        openclaw_switch.keep(self.path, to='unused', unit='u', done=True)
        self.assertTrue(openclaw_switch.state(self.path, self.run_it)['take_over'])
        self.fails = ('mine/big',)
        self.refused('didn’t answer')
        self.assertEqual((self.now()['openclaw_off'], 'ai_settings' in self.now(), openclaw_switch.kept(self.path)), ('unused', False, {'to': 'unused', 'unit': 'u', 'done': True}))
        self.fails = ()
        self.unused()
        self.assertIn('ai_settings', self.now())
        asked = len(self.asked)
        self.unused()
        self.assertEqual(len(self.asked), asked)  # done already
        self.back()
        self.assertEqual(self.now(), {**self.config, 'own_loop': True})

    def test_a_hosted_machine_keeps_its_ai_where_the_service_puts_it(self):
        self.path.write_text(json.dumps({**self.config, 'manage_url': 'https://host.example/x'}))
        self.unused()
        self.assertEqual(({k for k in own_move.NAMES if k in self.now()}, self.asked, self.ours()), ({'openclaw_off'}, [], set()))

    def hosted_off(self):
        entry = {'baseUrl': 'https://ai.example.com/v1', 'api': 'openai-responses', 'apiKey': OTHER, 'models': [{'id': 'gpt-6-luna'}]}
        self.openclaw('included/gpt-6-luna', models={'providers': {'included': entry}})
        self.path.write_text(json.dumps({**self.config, 'manage_url': 'https://host.example/x', 'openclaw_off': True, 'openclaw_want': 'off'}))
        return self.now(), (self.theirs / 'openclaw.json').read_bytes()

    def test_a_hosted_machine_that_is_off_takes_another_ai_without_openclaw(self):
        config, before = self.hosted_off()
        with self.assertRaises(own_ai.Refused):
            own_move.choose(self.path, config, 'anthropic', KEY, 'claude-sonnet-5', check=lambda *a: (False, None))
        self.assertEqual((self.now(), self.ours(), own_ai.chosen(config)), (config, set(), 'included/gpt-6-luna'))  # one that doesn't answer changes nothing
        own_move.choose(self.path, config, 'anthropic', KEY, 'claude-sonnet-5', check=lambda config, provider: (route.way_to(config).key == KEY, None))
        self.assertEqual((config, own_ai.chosen(config), route.way_to(config).key), (self.now(), 'anthropic/claude-sonnet-5', KEY))  # the running app too, and after a restart
        self.assertEqual(route.way_to(config, 'included', 'gpt-6-luna').key, OTHER)  # there to choose again
        self.assertEqual((openclaw_off.on(config), (self.theirs / 'openclaw.json').read_bytes(), self.ran), (True, before, []))
        self.assertEqual({stat.S_IMODE(file.stat().st_mode) for file in (self.data / 'ai').iterdir()}, {0o600})
        own_move.choose(self.path, config, 'mistral', 'm' * 30, 'mistral-medium-latest', check=lambda *a: (True, None))
        self.assertEqual(own_ai.chosen(self.now()), 'mistral/mistral-medium-latest')

    def test_openclaw_does_not_come_back_by_itself_for_an_ai_chosen_there(self):
        config, _ = self.hosted_off()
        own_move.choose(self.path, config, 'anthropic', KEY, 'claude-sonnet-5', check=lambda *a: (True, None))
        with mock.patch.object(openclaw_switch, 'back') as back, mock.patch.object(openclaw_switch, 'alive', return_value=False), mock.patch.object(openclaw_switch, 'proves'):
            for why, times in (['Web searches go through OpenClaw.'], 0), ([openclaw_switch.NO_ENGINE[0]], 1):  # the engine turned off is our own way back
                with mock.patch.object(openclaw_switch, 'needs', lambda *a, why=why, **k: why):
                    openclaw_switch.toward(self.path, 'off', self.run_it, lambda s: None, {})
                self.assertEqual(back.call_count, times)

    def test_ops_can_still_put_openclaw_back_with_its_own_ai(self):
        config, before = self.hosted_off()
        own_move.choose(self.path, config, 'anthropic', KEY, 'claude-sonnet-5', check=lambda *a: (True, None))
        with mock.patch.object(openclaw_switch, 'begin'), mock.patch.object(openclaw_switch, 'whole'), mock.patch.object(openclaw_switch.service, 'stop'), \
                mock.patch.object(openclaw_switch.service, 'start'):
            self.back()
        self.assertEqual(({k for k in own_move.NAMES if k in self.now()}, self.ours(), (self.theirs / 'openclaw.json').read_bytes()), (set(), set(), before))

    def test_a_machine_without_our_own_settings_reads_openclaws_as_before(self):
        for config in (self.config, {**self.config, 'openclaw_off': 'unused'}, {**self.config, 'openclaw_off': True}, {}, None):
            self.assertIs(openclaw_off.ai(config), config)
        self.assertEqual((route.way_to(self.config).key, route.settings(self.config)), (KEY, route.theirs(self.config)))
        self.assertFalse(key_files.refused('read', {'path': str(self.theirs / 'openclaw.json')}, self.home, self.config))
        with self.assertRaises(own_ai.Refused):
            own_ai.place(self.config)

    def test_included_ai_comes_along_also_beside_another(self):
        entry = {'baseUrl': 'https://ai.example.com/v1', 'api': 'openai-responses', 'apiKey': OTHER, 'models': [{'id': 'gpt-6-luna'}, {'id': 'gpt-6.1-terra'}]}
        for main in ('included/gpt-6-luna', 'anthropic/claude-opus-5-5'):
            self.openclaw(main, models={'providers': {'included': entry}})
            self.unused()
            way = route.way_to(self.now(), 'included', 'gpt-6.1-terra')
            self.assertEqual((way.kind(), way.key, models.included(self.now()), models.included_beside(self.now())), ('included', OTHER, main[0] == 'i', main[0] != 'i'))
            self.back()

    def test_the_plan_or_the_key_is_kept_once_it_answered(self):
        path = Path(self.enterContext(tempfile.TemporaryDirectory())) / 'config.json'
        for before, provider, signed_in, after in ((None, 'openai', False, None), (None, 'openai', True, 'key'), ('key', 'chatgpt', True, 'plan'),
                                                   ('plan', 'openai', True, 'key'), ('plan', 'anthropic', True, 'plan')):
            config = {'openai_by': before} if before else {}
            path.write_text(json.dumps(config))
            with self.subTest(before=before, provider=provider), mock.patch.object(own_move.own_ai, 'choose'), mock.patch.object(own_move.openclaw_off, 'takes_over', return_value=False), \
                    mock.patch.object(own_move.own_chatgpt, 'status', return_value={'signed_in': signed_in}):
                own_move.choose(path, config, provider, 'made-up')
                self.assertEqual((config.get('openai_by'), json.loads(path.read_text()).get('openai_by')), (after, after))

    def test_the_owner_chooses_another_ai_afterward_in_the_machine(self):
        self.unused()
        app = OwnAiApp()
        app.config = self.now()
        self.assertEqual(app.own_ai_view()['uses'], 'anthropic')
        own_ai.choose(app.config, 'mistral', 'm' * 30, 'mistral-medium-latest', check=lambda config, provider: (route.way_to(config).key == 'm' * 30, None))
        self.assertEqual((own_ai.chosen(self.now()), route.way_to(self.now()).key), ('mistral/mistral-medium-latest', 'm' * 30))
        self.assertTrue(own_move.ruled(self.now()))
        self.assertIn(OTHER, (self.theirs / 'openclaw.json').read_text())

    def test_an_export_has_the_keys_only_when_asked_for_and_the_place_moves_along(self):
        self.unused()
        kinds = {name: kind for kind, _, name in moving.plan(self.path, self.theirs / 'workspace', self.theirs, home=self.home)}
        self.assertEqual({kind for name, kind in kinds.items() if '/ai/' in name}, {'secret'})
        self.assertEqual(moving._rebase(self.now(), str(self.data), '/new/data')['ai_settings'], '/new/data/ai/settings.json')
        never = self.home / 'never.json'
        never.write_text(json.dumps(own_place.config(self.home)))
        self.assertNotIn('ai_settings', own_place.stays(self.now(), never))


class Plans(Home):
    def plan(self, **said):
        return mock.patch.object(own_chatgpt, 'status', return_value={'offered': True, **said})

    def setUp(self):
        super().setUp()
        self.openclaw('openai/gpt-6.2-sol', auth={'profiles': {'openai:a': {'provider': 'openai', 'mode': 'oauth'}}})

    def test_a_chatgpt_plan_needs_the_machines_own_sign_in_first(self):
        said = openclaw_switch.engine({**self.config, **own_move.ENGINE}, unused=True)
        self.assertEqual([s for s in said if 'ChatGPT' in s or 'sol' in s], ['Your ChatGPT plan is signed in through OpenClaw, and that sign-in stays there. Sign in for The Machine too: assistant openclaw sign-ins'])
        with self.plan(signed_in=True, background=False):
            self.assertEqual([s for s in openclaw_switch.engine({**self.config, **own_move.ENGINE}, unused=True) if 'ChatGPT' in s], [openclaw_switch.PLAN_OWN])
        self.assertIn('Settings, Model', openclaw_switch.plan_sign_in(self.path))
        self.assertEqual(self.now(), self.config)  # the dashboard offers it already
        self.path.write_text(json.dumps({**self.config, 'chatgpt_own_sign_in': False}))
        openclaw_switch.plan_sign_in(self.path)
        self.assertEqual(self.now(), {**self.config, 'chatgpt_own_sign_in': True})  # switched off there: this asks for it
        self.assertEqual(openclaw_switch.plan_sign_in(self.path), openclaw_switch.plan_sign_in(self.path))
        with self.plan(signed_in=True, background=True):
            self.assertEqual(openclaw_switch.plan_sign_in(self.path), '')

    def test_with_it_the_plan_goes_on_and_no_token_of_openclaws_is_copied(self):
        with self.plan(signed_in=True, background=True), mock.patch.object(own_ai, 'answers', return_value=(True, None)) as asked:
            self.unused()
            self.assertEqual((asked.call_count, self.asked, self.ours()), (1, [], {'settings.json'}))
            self.assertEqual(own_ai.uses(self.now()), 'chatgpt')
        self.assertNotIn('auth', json.loads((self.data / 'ai/settings.json').read_text()))

    def test_a_plan_that_does_not_answer_leaves_openclaw_in_use(self):
        with self.plan(signed_in=True, background=True), mock.patch.object(own_ai, 'answers', return_value=(False, 'Its usage limit is reached.')):
            self.refused('usage limit')
        self.assertEqual((self.now(), self.ours()), (self.config, set()))

    def test_a_claude_plan_stays_with_its_own_program(self):
        self.openclaw('claude-cli/claude-sonnet-5')
        with mock.patch.object(own_ai, 'answers', return_value=(True, None)) as asked:
            self.unused()
        self.assertEqual((asked.call_args.args[1], self.ours()), ('claude', {'settings.json'}))
        self.assertTrue(chat_model.claude_code(self.now(), chat_model.main(self.now())[0]))

    def test_a_plan_that_only_stands_in_stays_behind_without_a_sign_in_here(self):
        claude = lambda signed: mock.patch.object(own_move.claude_signin, 'read', return_value={'signed_in': signed})  # noqa: E731
        self.openclaw('anthropic/claude-opus-5-5', ['openai/gpt-6.2-sol', 'claude-cli/claude-sonnet-5'], auth={'profiles': {'openai:a': {'provider': 'openai', 'mode': 'oauth'}}})
        with self.plan(signed_in=False), claude(False):
            said = self.refused('openai/gpt-6.2-sol stays behind', agreed=False)
            self.assertTrue(any(s.startswith('claude-cli/claude-sonnet-5 stays behind') and s.endswith('claude auth login') for s in said))
            self.assertIn('Settings, Model', openclaw_switch.plan_sign_in(self.path))
            self.unused()
            self.assertEqual(model_fallback.configured(self.now()), ('anthropic/claude-opus-5-5', []))
            self.back()
        with self.plan(signed_in=True, background=True), claude(True):
            self.assertNotIn('stays behind', ' '.join(self.refused('--yes', agreed=False)))
            self.unused()
            self.assertEqual(model_fallback.configured(self.now())[1], ['openai/gpt-6.2-sol', 'claude-cli/claude-sonnet-5'])

    def test_two_keys_for_one_provider_are_not_taken_for_a_plan(self):
        self.openclaw('openai/gpt-6.2-sol', auth={'profiles': {n: {'provider': 'openai', 'mode': 'api_key'} for n in 'ab'}})
        self.assertFalse(own_move.on_plan(self.config, 'openai/gpt-6.2-sol'))
        self.assertEqual(own_move.take(self.config, [], self.data / 'ai').left, ['openai/gpt-6.2-sol'])


class Gone(Home):
    """OpenClaw's folder deleted, or half of it: The Machine starts and says so."""
    def test_what_is_missing_is_said_and_nothing_breaks(self):
        self.unused()
        config, file, notes = self.now(), self.theirs / 'openclaw.json', self.theirs / 'workspace'
        self.assertEqual(own_move.lost(config), '')
        notes.rmdir()
        self.assertIn('Missing: ~/.openclaw/workspace.', own_move.lost(config))
        self.assertNotIn('wait', own_move.lost(config))
        file.unlink()
        said = own_move.lost(config)
        self.assertIn('~/.openclaw/openclaw.json and ~/.openclaw/workspace', said)
        self.assertIn('To-dos wait', said)
        self.assertEqual([item['text'] for item in status.needs_you(config) if item['id'] == 'openclaw-folder'], ['OpenClaw’s folder is missing or not complete. Your Machine still needs the notes, skills and tool rules in it.'])
        self.assertEqual(openclaw_off.doctor(config, None)[:2], ('✗', said))
        self.assertEqual(openclaw_switch.state(self.path, self.run_it)['missing'], said)
        self.assertEqual(route.way_to(config).key, KEY)
        kind = next(iter(runner.kinds.KINDS.values()))
        self.assertTrue(owner_settings.of(config, route.way_to(config)).keeps(kind.tools))  # their rules for tools aren't known: no tool opens by it
        self.refused('Missing', agreed=False)
        self.unused()  # --yes: on without what was in it
        self.assertEqual((own_move.lost(config), notes.is_dir()), ('', True))
        self.assertFalse(owner_settings.of(config, route.way_to(config)).keeps(['read']))

    def test_everything_that_was_off_there_is_remembered_not_only_tools(self):
        off = {'browser': {'browser': {'enabled': False}}, 'sandbox': {'agents': {'defaults': {'model': {'primary': 'mine/big'}, 'sandbox': {'mode': 'all'}}}},
               'memory': {'memory': {'search': {'enabled': False}}}, 'plugin': {'plugins': {'deny': ['bundle-mcp']}}, 'skill': {'skills': {'entries': {'weather': {'enabled': False}}}},
               'addresses': {'browser': {'ssrfPolicy': {'allowedHostnames': ['a.example']}}}, 'approvals': {}, 'nothing': {}}
        for name, settings in off.items():
            with self.subTest(name):
                self.openclaw('mine/big', tools={}, **settings)
                db = self.theirs / 'state/openclaw.sqlite'
                if name == 'approvals':
                    db.parent.mkdir()
                    with contextlib.closing(sqlite3.connect(db)) as there, there:
                        there.execute('CREATE TABLE exec_approvals_config(raw_json TEXT)')
                        there.execute('INSERT INTO exec_approvals_config VALUES(?)', (json.dumps({'version': 1, 'defaults': {'ask': 'always'}}),))
                self.unused()
                (self.theirs / 'openclaw.json').unlink()
                db.unlink(missing_ok=True)
                self.assertEqual(own_move.ruled(self.now()), name != 'nothing')
                self.assertEqual(bool(owner_settings.of(self.now(), route.way_to(self.now())).keeps(['browser', 'read'])), name != 'nothing')
                self.back()

    def test_the_command_says_it_in_words(self):
        self.unused()
        (self.theirs / 'workspace').rmdir()
        out = io.StringIO()
        with contextlib.redirect_stdout(out), mock.patch.object(openclaw_switch, 'state', lambda path, run=None, real=openclaw_switch.state: real(path, self.run_it)):
            cli.cmd_openclaw(self.now(), types.SimpleNamespace(state='status', config=self.path, json=False, yes=False, now=False))
        self.assertIn('Missing: ~/.openclaw/workspace', out.getvalue())


if __name__ == '__main__':
    unittest.main()
