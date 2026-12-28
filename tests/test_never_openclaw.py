"""A Machine that never had OpenClaw: its own place for the AI and its keys (machine/own_place.py), choosing one (machine/engine/own_ai.py),
and an installer that neither needs nor names OpenClaw. Nothing leaves this computer; every key here is made up."""
import contextlib
import inspect
import io
import json
import os
import re
import signal
import stat
import subprocess
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import chat_model  # noqa: E402
import cli  # noqa: E402
import installer  # noqa: E402
import models  # noqa: E402
import onboarding  # noqa: E402
from machine import key_files, openclaw_off, own_place  # noqa: E402
from machine.app import status  # noqa: E402
from machine.app.chatgpt_own import ChatGPTOwnApp  # noqa: E402
from machine.app.own_ai import OwnAiApp  # noqa: E402
from machine.credentials import vault  # noqa: E402
from machine.engine import own_ai, route, trial  # noqa: E402
from machine.engine.tools import addresses, policy  # noqa: E402
from machine.export import moving  # noqa: E402
from machine.owner_error import OwnerError  # noqa: E402
from machine.setup import support  # noqa: E402

KEY = 'sk-ant-made-up-0123456789abcdef'


class Home(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.home = Path(folder.name).resolve()
        self.data = self.home / '.local/share/personal-assistant'
        self.data.mkdir(parents=True)
        kept = {k: v for k, v in os.environ.items() if not k.startswith(('OPENCLAW_', 'ASSISTANT_'))}
        self.enterContext(mock.patch.dict(os.environ, {**kept, 'HOME': str(self.home)}, clear=True))
        self.config = {'database': str(self.data / 'events.sqlite'), **own_place.config(self.home)}
        self.path = self.data / 'config.json'
        self.path.write_text(json.dumps(self.config))

    def choose(self, *args, answer=(True, None), **more):
        return own_ai.choose(self.config, *args, check=lambda config, provider: answer, models=lambda *a: ['claude-sonnet-5', 'claude-opus-5'], **more)


class Place(Home):
    def test_every_program_finds_the_place_from_config_json(self):
        self.assertTrue(own_place.enter())
        self.assertEqual(os.environ['OPENCLAW_CONFIG_PATH'], str(self.data / 'ai/settings.json'))
        self.assertEqual(os.environ['OPENCLAW_WORKSPACE'], str(self.home / '.the-machine/workspace'))
        self.assertNotIn('.openclaw', json.dumps(self.config) + json.dumps(own_place.variables(self.home)))

    def test_any_other_machine_is_left_as_it_is(self):
        for off in (None, True, 'lean', 'unused'):
            self.path.write_text(json.dumps({'openclaw_off': off}))
            self.assertFalse(own_place.enter())
        for argv in (['--config', str(self.home / 'none.json')], ['--config=' + str(self.home / 'none.json')]):
            self.assertFalse(own_place.enter(argv))
        self.assertNotIn('OPENCLAW_CONFIG_PATH', os.environ)

    def test_openclaw_is_off_there(self):
        self.assertTrue(openclaw_off.on(self.config) and openclaw_off.never(self.config))
        self.assertFalse(openclaw_off.never({'openclaw_off': True}) or openclaw_off.lean(self.config) or openclaw_off.unused(self.config))

    def test_the_main_model_is_read_from_the_file_config_json_names(self):
        self.choose('anthropic', KEY)
        self.assertEqual(models.main_model(self.config), 'anthropic/claude-sonnet-5')
        self.assertEqual(models.main_model({}), '')


class Choosing(Home):
    def test_a_key_gets_a_file_only_its_owner_reads(self):
        self.assertEqual(self.choose('anthropic', KEY), 'claude-sonnet-5')
        file, settings = self.data / 'ai/anthropic.key', self.data / 'ai/settings.json'
        self.assertEqual([stat.S_IMODE(p.stat().st_mode) for p in (file.parent, file, settings)], [0o700, 0o600, 0o600])
        self.assertEqual(file.read_text(), KEY)
        self.assertNotIn(KEY, settings.read_text() + self.path.read_text())
        way = route.route(self.config)
        self.assertEqual((way.api, way.base_url, way.key, way.model, way.kind()), ('messages', 'https://api.anthropic.com/v1', KEY, 'claude-sonnet-5', 'anthropic'))

    THINKS = {'anthropic': ('claude-opus-5-5', 'medium'), 'openai': ('gpt-6.2-sol', 'medium'), 'google': ('gemini-3.8-flash', 'medium'),
              'mistral': ('mistral-medium-latest', None), 'openrouter': ('anthropic/claude-sonnet-5', 'medium')}  # None: it thinks as it does by itself

    def with_key(self, provider, model):
        own_ai.choose(self.config, provider, KEY, model, check=lambda *a: (True, None))

    def thinks(self, provider, model, effort):
        way = route.way_to(self.config, provider, model)
        self.assertEqual((way.effort, way.key, way.kind(), way.sized), (effort, KEY, provider, True))
        with mock.patch.dict(os.environ, {'OPENCLAW_CONFIG_PATH': str(self.home / 'theirs.json'), 'OPENCLAW_STATE_DIR': str(self.home / 'theirs')}):
            (self.home / 'theirs.json').write_text(json.dumps({'env': {route.PROVIDERS[provider][2][0]: KEY}}))
            self.assertEqual(route.way_to({}, provider, model), way)  # the same key in OpenClaw

    def test_a_model_on_a_key_thinks_as_much_as_with_that_key_in_openclaw(self):
        self.assertEqual(set(self.THINKS), set(own_ai.KEYS))
        for provider, (model, effort) in self.THINKS.items():
            with self.subTest(provider):
                self.with_key(provider, model)
                self.thinks(provider, model, effort)

    def test_a_key_saved_the_old_way_thinks_after_the_next_start(self):
        path = self.data / 'ai/settings.json'
        for provider, (model, effort) in self.THINKS.items():
            with self.subTest(provider):
                self.with_key(provider, model)
                new = json.loads(path.read_text())
                old = json.loads(path.read_text())
                old['models']['providers'][provider].update(baseUrl=route.PROVIDERS[provider][1], models=[{'id': model}])
                path.write_text(json.dumps(old))
                self.assertNotEqual(route.way_to(self.config, provider, model).effort, effort or 'none')
                app = OwnAiApp()
                app.config = self.config
                app.own_ai_tidy()
                self.assertEqual((json.loads(path.read_text()), stat.S_IMODE(path.stat().st_mode)), (new, 0o600))
                self.thinks(provider, model, effort)

    def test_an_address_of_the_owners_own_stays_as_they_set_it(self):
        path, rows = self.data / 'ai/settings.json', [{'id': 'big', 'contextWindow': 90_000}]
        own_ai.choose(self.config, 'anthropic', KEY, 'big', check=lambda *a: (True, None), entry={'baseUrl': 'https://api.anthropic.com/v1', 'api': 'anthropic-messages', 'models': rows})
        before = path.read_bytes()
        own_ai.tidy(self.config)
        self.assertEqual(path.read_bytes(), before)
        for text in ('', '[]', '{"models": {"providers": {"openai": 1}}}'):
            path.write_text(text)
            own_ai.tidy(self.config)
            self.assertEqual(path.read_text(), text)

    def test_claude_runs_through_its_own_program(self):
        with mock.patch.object(own_ai.claude_program, 'program', return_value='/bin/claude'):
            self.assertEqual(self.choose('claude'), 'claude-sonnet-5')
            self.assertEqual(chat_model.main(self.config)[0], 'claude-cli/claude-sonnet-5')
            self.assertEqual(route.on_claude(self.config, None, None).api, 'claude')
        self.assertFalse(list((self.data / 'ai').glob('*.key')))

    def test_one_that_does_not_answer_changes_nothing(self):
        self.choose('anthropic', KEY)
        before = {p.name: p.read_bytes() for p in (self.data / 'ai').iterdir()}
        with self.assertRaisesRegex(own_ai.Refused, 'nothing changed') as said:
            self.choose('anthropic', KEY + 'wrong', answer=(False, 'Unauthorized.'))
        self.assertNotIn(KEY, str(said.exception))
        with self.assertRaises(RuntimeError):
            own_ai.choose(self.config, 'anthropic', KEY + 'other', check=mock.Mock(side_effect=RuntimeError), models=lambda *a: ['m'])
        self.assertEqual({p.name: p.read_bytes() for p in (self.data / 'ai').iterdir()}, before)

    def test_a_power_cut_in_the_middle_of_a_try_leaves_the_one_that_works(self):
        self.choose('anthropic', KEY)
        ai = self.data / 'ai'
        before = {p.name: p.read_bytes() for p in ai.iterdir()}
        code = '''import json, os, signal, sys
from pathlib import Path
from machine.engine import own_ai
config = json.loads(Path(sys.argv[1]).read_text())
def check(tried, provider):
    assert own_ai.route.route(tried).key.endswith('-new')
    os.kill(os.getpid(), signal.SIGKILL)
own_ai.choose(config, 'anthropic', sys.argv[2] + '-new', check=check, models=lambda *a: ['claude-opus-5'])
'''
        done = subprocess.run([sys.executable, '-c', code, str(self.path), KEY], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(done.returncode, -signal.SIGKILL, done.stderr)
        self.assertEqual({name: (ai / name).read_bytes() for name in before}, before)
        self.assertEqual((route.route(self.config).key, own_ai.chosen(self.config)), (KEY, 'anthropic/claude-sonnet-5'))
        app = OwnAiApp()
        app.config = self.config
        app.own_ai_tidy()  # the next start
        self.assertEqual({p.name: p.read_bytes() for p in ai.iterdir()}, before)

    def test_a_folder_and_keys_others_could_read_are_closed_and_a_linked_key_stays(self):
        self.choose('anthropic', KEY)
        ai, elsewhere = self.data / 'ai', self.home / 'mine'
        elsewhere.write_text(KEY)
        elsewhere.chmod(0o640)
        (ai / 'openai.key').symlink_to(elsewhere)
        for path, mode in ((ai, 0o755), (ai / 'anthropic.key', 0o644), (ai / 'settings.json', 0o644)):
            path.chmod(mode)
        own_ai.tidy(self.config)
        self.assertEqual([stat.S_IMODE(p.stat().st_mode) for p in (ai, ai / 'anthropic.key', ai / 'settings.json', elsewhere)], [0o700, 0o600, 0o600, 0o640])
        self.assertTrue((ai / 'openai.key').is_symlink())

    def test_what_is_refused(self):
        for args in (('openclaw',), ('anthropic', ''), ('anthropic', 'short'), ('anthropic', KEY + '\nx')):
            with self.assertRaises(own_ai.Refused):
                self.choose(*args)
        with mock.patch.object(own_ai.claude_program, 'program', return_value=None), self.assertRaisesRegex(own_ai.Refused, 'not on this computer'):
            self.choose('claude')
        self.config['openclaw_off'] = True  # its settings file is OpenClaw's own
        with self.assertRaises(own_ai.Refused):
            self.choose('anthropic', KEY)

    def test_the_middle_model_comes_first(self):
        rows = [{'id': name} for name in ('claude-opus-5-6', 'claude-sonnet-5-5', 'claude-haiku-5-5')]
        self.assertEqual(own_ai.offered('claude', claude=lambda config: rows)[0], 'claude-sonnet-5-5')
        self.assertEqual(own_ai.offered('anthropic', KEY, asked=lambda way: rows)[0], 'claude-sonnet-5-5')


class OtherWays(Home):
    def test_a_key_of_any_provider_becomes_its_own_file_and_route(self):
        for provider, api in (('openai', 'responses'), ('google', 'gemini'), ('mistral', 'mistral'), ('openrouter', 'openrouter')):
            self.choose(provider, 'made-up-key-0123456789', 'a-model')
            self.assertEqual(own_ai.uses(self.config), provider)
            way = route.way_to(self.config, provider, 'a-model')
            self.assertEqual((way.api, way.key), (api, 'made-up-key-0123456789'))

    def test_chatgpt_is_the_owners_own_sign_in_and_never_the_key_from_before(self):
        self.choose('openai', 'made-up-key-0123456789', 'gpt-6.2-sol')
        with self.assertRaisesRegex(own_ai.Refused, 'Sign in with ChatGPT'):
            self.choose('chatgpt', model='gpt-6.2-sol')
        self.assertEqual(own_ai.uses(self.config), 'openai')
        with mock.patch.object(own_ai.own_chatgpt, 'status', return_value={'plan': True}):
            self.choose('chatgpt', model='gpt-6.2-sol')
        self.assertEqual((own_ai.uses(self.config), chat_model.main(self.config)[0]), ('chatgpt', 'openai/gpt-6.2-sol'))
        self.assertNotIn('openai', route.settings(self.config)['models']['providers'])

    def test_each_way_has_its_own_short_test(self):
        self.choose('claude', model='claude-sonnet-5') if own_ai.claude_program.program(self.config) else None
        with mock.patch.object(own_ai.trial, 'check', return_value={'ok': False, 'code': 'sign_in', 'tools': False}):
            self.assertEqual(own_ai.answers(self.config, 'claude'), (False, own_ai.trial.why('sign_in')))
        with mock.patch.object(own_ai.chatgpt_plan, 'run', return_value='ok') as run:
            self.assertEqual(own_ai.answers(self.config, 'chatgpt'), (True, None))
        self.assertTrue(run.call_args.kwargs['asked'])
        with mock.patch.object(own_ai.chatgpt_plan, 'run', side_effect=own_ai.chatgpt_plan.Down('x')):
            self.assertEqual(own_ai.answers(self.config, 'chatgpt'), (False, None))
        with mock.patch.object(own_ai.account, 'check', return_value=(True, None)) as check:
            self.assertEqual(own_ai.answers(self.config, 'anthropic'), (True, None))
        check.assert_called_once()


class Dashboard(Home):
    def app(self):
        app = OwnAiApp()
        app.config = self.config
        return app

    def wait(self, app):
        with app._own_ai_lock:  # the try holds it to its end
            return app.own_ai_view()

    def test_a_key_is_tried_beside_the_request_and_is_in_no_answer_or_log(self):
        app = self.app()
        with mock.patch.object(own_ai, 'choose', side_effect=[own_ai.Refused('Anthropic did not answer, so nothing changed.'), RuntimeError(KEY), 'claude-sonnet-5']) as choose, \
                self.assertLogs('personal-assistant') as log:
            shown = []
            for _ in range(3):
                shown += [app.own_ai_action('own_ai', {'provider': 'anthropic', 'key': KEY + ' '}, True)['own_ai'], self.wait(app)]
        self.assertEqual(choose.call_args.args, (self.config, 'anthropic', KEY))
        self.assertEqual([view['problem'] for view in shown[1::2]], ['Anthropic did not answer, so nothing changed.', 'Your Machine couldn’t save that. Try again.', None])
        self.assertNotIn(KEY, json.dumps(shown) + ''.join(log.output))

    def test_only_the_owner_and_only_here(self):
        app = self.app()
        for args, owner in (({'provider': 'anthropic', 'key': KEY}, False), ({'provider': 'other'}, True), ({'provider': 'anthropic', 'key': 7}, True)):
            with self.assertRaises(ValueError):
                app.own_ai_action('own_ai', args, owner)
        self.config['openclaw_off'] = True
        self.assertIsNone(app.own_ai_view())
        with self.assertRaises(OwnerError):
            app.own_ai_action('own_ai', {'provider': 'claude'}, True)


    def test_a_host_with_a_setup_page_chooses_the_ai_there(self):
        app = self.app()
        with mock.patch.object(status, 'main_model', return_value=None), mock.patch.object(status, 'model_ready', return_value=None):
            def asks():
                return [item['url'] for item in status.needs_you({**self.config, 'accounts': []}) if item['id'] == 'no-ai']
            self.assertEqual(asks(), ['#settings/model'])
            self.assertIsNotNone(app.own_ai_view())
            self.config['manage_url'] = 'https://example.com/setup'
            self.assertEqual(asks(), ['https://example.com/setup?step=model#model'])
        self.assertIsNone(app.own_ai_view())
        with mock.patch.object(own_ai, 'choose') as choose, self.assertRaises(OwnerError):
            app.own_ai_action('own_ai', {'provider': 'anthropic', 'key': KEY}, True)
        choose.assert_not_called()

    def test_a_chatgpt_sign_in_becomes_the_ai_only_where_it_is_chosen_here(self):
        for manage, used in ((None, 1), ('https://example.com/setup', 0)):
            app = ChatGPTOwnApp()
            app.config, app.own_ai_use = {**self.config, 'manage_url': manage}, mock.Mock()
            app.chatgpt_own_wait(mock.Mock(wait=lambda: 'signed_in'))
            self.assertEqual(app.own_ai_use.call_count, used)


class Tools(Home):
    def test_no_tool_reaches_the_folder_with_the_keys_also_not_through_a_link(self):
        self.choose('anthropic', KEY)
        workspace, ai = self.home / '.the-machine/workspace', self.data / 'ai'
        workspace.mkdir(parents=True)
        (workspace / 'notes.md').write_text('made up')
        (workspace / 'folder').symlink_to(ai)
        (workspace / 'alias.json').symlink_to(ai / 'anthropic.key')
        rules = policy.load(home=str(self.home), environ={'ASSISTANT_CONFIG': str(self.path)})
        self.assertEqual(rules.workspace, str(workspace))
        paths = [ai / 'settings.json', ai / 'anthropic.key', '~/.local/share/personal-assistant/ai/anthropic.key',
                 workspace / '../../.local/share/personal-assistant/ai/anthropic.key', workspace / 'folder/anthropic.key', workspace / 'alias.json']
        for kind in policy.RULES:
            for path in paths:
                for tool, params in (('read', {'path': str(path)}), ('write', {'path': str(path), 'content': 'x'}), ('edit', {'path': str(path), 'oldText': 'a', 'newText': 'b'}),
                                     ('exec', {'command': f'cat {path}'}), ('exec', {'command': f'cp {path} /tmp/x'})):
                    with self.subTest(kind=kind, tool=tool, path=str(path)):
                        self.assertTrue(rules.decide(kind, tool, params, addresses.Seen()).refused)
        self.assertFalse(rules.decide('preparation', 'read', {'path': str(workspace / 'notes.md')}, addresses.Seen()).refused)


    def test_nor_the_sign_ins_and_the_key_they_are_kept_with(self):
        for config in ({}, {'credential_broker_dir': str(self.home / 'v'), 'credential_broker_key': str(self.home / 'k/own.key')}):
            config = {**self.config, **config}
            store, key = vault.folder(config), vault.key_file(config)
            store.mkdir(parents=True)
            key.parent.mkdir(parents=True, exist_ok=True)
            for file in (store / vault.VAULT, key):
                file.write_text('made up')
                self.assertTrue(key_files.refused('read', {'path': str(file)}, self.home, config), file)
                self.assertTrue(key_files.refused('exec', {'command': f'cat {file}'}, self.home, config), file)
                self.assertIn(f'Read(/{file})', key_files.claude_deny(config))
                self.assertFalse(key_files.refused('read', {'path': str(file)}, self.home, {**config, 'openclaw_off': True}))  # elsewhere as it was


class Bringing(unittest.TestCase):
    """A first install beside an OpenClaw: its model and keys come along after one yes."""
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.home = Path(folder.name).resolve()
        self.theirs = self.home / '.openclaw'
        (self.theirs / 'workspace').mkdir(parents=True)
        kept = {k: v for k, v in os.environ.items() if not k.startswith(('OPENCLAW_', 'ASSISTANT_'))}
        self.enterContext(mock.patch.dict(os.environ, {**kept, 'HOME': str(self.home)}, clear=True))
        self.addCleanup(installer.own_install.brought.clear)
        self.asked, self.said = [], []
        self.ui = types.SimpleNamespace(say=self.said.append, yes=lambda text, default: (self.asked.append((text, default)), self.answer)[1])
        self.answer = True

    def openclaw(self, main, more=(), providers=None, env=None):
        (self.theirs / 'openclaw.json').write_text(json.dumps({'agents': {'defaults': {'model': {'primary': main, 'fallbacks': list(more)}}},
                                                               'models': {'providers': providers or {}}, 'env': env or {}}))

    def bring(self, works=lambda tried: True):
        """The yes, and what the installer does with it once config.json is there."""
        paths = installer.Paths()
        self.assertTrue(installer.own_install.without_it(paths, self.ui))
        paths = installer.Paths()
        config = {'database': str(paths.data / 'events.sqlite'), **own_place.config(self.home)}
        choose = lambda *args, **more: own_ai.choose(*args, check=lambda tried, provider: (works(tried), None), **more)  # noqa: E731
        return paths, config, installer.own_install.own_bring.bring(config, installer.own_install.brought, self.ui, choose)

    def test_the_model_its_key_and_the_fallbacks_come_along_and_openclaw_stays_as_it_is(self):
        own = {'baseUrl': 'https://models.example/v1', 'api': 'openai-completions', 'apiKey': 'their-own-key-0123456789', 'models': [{'id': 'big', 'contextWindow': 90_000}, {'id': 'other'}]}
        self.openclaw('anthropic/claude-opus-5@work', ['mine/big', 'groq/unknown', 'claude-cli/claude-sonnet-5', 'ollama/llama'], {'mine': own}, {'ANTHROPIC_API_KEY': KEY})
        before = (self.theirs / 'openclaw.json').read_bytes()
        paths, config, done = self.bring()
        self.assertTrue(done and installer.own_install.never(paths.config))
        self.assertEqual((paths.workspace, len(self.asked), self.asked[0][1]), (self.home / '.the-machine/workspace', 1, False))
        self.assertEqual(own_ai.model_fallback.configured(config), ('anthropic/claude-opus-5', ['mine/big', 'ollama/llama']))
        self.assertEqual(route.way_to(config).key, KEY)
        way = route.way_to(config, 'mine', 'big')
        self.assertEqual((way.base_url, way.key, way.window), ('https://models.example/v1', 'their-own-key-0123456789', 90_000))
        self.assertEqual((self.theirs / 'openclaw.json').read_bytes(), before)
        ai = own_place.ai_folder(self.home)
        self.assertEqual({p.name for p in ai.iterdir()}, {'settings.json', 'anthropic.key', 'mine.key'})
        self.assertNotRegex((ai / 'settings.json').read_text() + ''.join(self.said) + repr(installer.own_install.brought), 'their-own-key|' + KEY)

    def test_one_that_does_not_answer_is_left_out(self):
        self.openclaw('mistral/large', ['openrouter/x'], env={'MISTRAL_API_KEY': 'made-up-key-0123456789', 'OPENROUTER_API_KEY': 'made-up-key-9876543210'})
        _, config, done = self.bring(lambda tried: 'openrouter' not in own_ai.chosen(tried))
        self.assertEqual((done, own_ai.model_fallback.configured(config)), (True, ('mistral/large', [])))
        own_ai.place(config).unlink()
        self.assertFalse(installer.own_install.own_bring.bring(config, installer.own_install.brought, self.ui, mock.Mock(side_effect=own_ai.Refused('no'))))

    def test_a_chatgpt_plan_is_signed_in_to_again_here(self):
        self.openclaw('openai/gpt-6.2-sol')
        _, config, done = self.bring()
        self.assertEqual((done, own_ai.chosen(config)), (False, None))
        self.assertIn('sign-in of its own', self.said[-1])

    def test_a_no_nothing_to_bring_or_a_machine_that_is_there_changes_nothing(self):
        self.answer = False
        self.openclaw('mistral/large', env={'MISTRAL_API_KEY': 'made-up-key-0123456789'})
        paths = installer.Paths()
        self.assertFalse(installer.own_install.without_it(paths, self.ui))
        self.answer = True
        self.openclaw('')
        self.assertFalse(installer.own_install.without_it(paths, self.ui))
        self.openclaw('mistral/large', env={'MISTRAL_API_KEY': 'made-up-key-0123456789'})
        paths.config.parent.mkdir(parents=True)
        paths.config.write_text('{}')
        self.assertFalse(installer.own_install.without_it(paths, self.ui))
        self.assertEqual(len(self.asked), 1)
        self.assertFalse(installer.own_install.never(paths.config))
        self.assertNotIn('OPENCLAW_CONFIG_PATH', os.environ)


class Words(Home):
    def test_no_source_to_connect_names_it(self):
        offered = onboarding.catalog(self.config)
        self.assertNotIn('gateway', [source['service'] for source in offered])
        shown = [{k: v for k, v in source.items() if k not in ('note', 'form')} for source in offered]  # android's: only on the OpenClaw app's own way
        self.assertNotIn('openclaw', json.dumps(shown).lower())
        self.assertEqual([s['service'] for s in offered if 'openclaw' in str((s['form'] or {}).get('note')).lower() and s['service'] != 'android'], [])
        self.assertIn('gateway', [source['service'] for source in onboarding.catalog({})])

    def test_the_first_review_and_the_profile_say_your_ai(self):
        for command in (cli.preview_progress, cli.cmd_preview, cli.cmd_profile):
            self.assertNotIn('OpenClaw', inspect.getsource(command))

    def test_a_help_page_names_it_only_for_someone_who_has_it(self):
        # A page is the same on every Machine: a line with the word says itself who it is for, or stands under a heading that does
        has = re.compile(r'\b(?:if|used|using|with|through|when)\b[^.?:]*OpenClaw|OpenClaw[^.]*if you (?:have|connected)|without OpenClaw', re.I)
        for path in sorted((ROOT / 'docs/help').glob('*.md')):
            under, led, front = '', '', path.read_text().split('---\n', 2)
            for line in front[2].splitlines():
                under = line if line.startswith('#') else under
                led = '' if line.startswith('#') else line if line.endswith(':') else led
                if 'openclaw' in line.lower() and 'OpenClaw' not in under + led:
                    self.assertRegex(line, has, f'{path.name}: say who this is for, or leave OpenClaw out')
        for page in ('README.md', 'docs/getting-started.md', 'docs/help/self-hosted-setup.md', 'install.ps1'):
            for line in (ROOT / page).read_text().splitlines():
                if re.search(r'git clone|^cd |^## .*OpenClaw', line):
                    self.assertNotIn('openclaw', line.lower(), page)

    def test_what_a_terminal_says(self):
        for service in ('linkedin', 'x', 'android'):
            note = str((onboarding.setup_of(service) or {}).get('note') or '')
            for off in ('never', True, 'lean', 'unused'):  # a command of OpenClaw's, or a phone at its Gateway, does nothing there either
                self.assertNotIn('OpenClaw', openclaw_off.note({**self.config, 'openclaw_off': off}, note))
        for off in ('never', True, 'lean', 'unused'):
            with self.assertRaises(onboarding.SetupError) as said:
                onboarding.step_android({**self.config, 'openclaw_off': off}, {}, None)
            self.assertNotIn('OpenClaw', str(said.exception) + str(vars(said.exception)))
        self.assertEqual((openclaw_off.logs(self.config), openclaw_off.logs({})), ('assistant service logs', 'openclaw logs'))
        self.assertEqual(openclaw_off.doctor(self.config, False), ('✗', 'no AI chosen yet', 'assistant ai'))
        self.choose('anthropic', KEY)
        self.assertEqual(openclaw_off.doctor(self.config, False), ('✓', 'AI: anthropic/claude-sonnet-5'))


class Moving(Home):
    def test_an_export_takes_the_keys_only_when_asked_as_with_openclaws(self):
        self.choose('anthropic', KEY)
        found = {name: kind for kind, _, name in moving.plan(self.path, self.home / 'none', self.home / 'none', home=self.home)}
        self.assertEqual({n: k for n, k in found.items() if '/ai/' in n}, {'secrets/data/ai/settings.json': 'secret', 'secrets/data/ai/anthropic.key': 'secret'})

    def test_the_model_and_the_tool_servers_names_come_along_never_a_key(self):
        self.choose('anthropic', KEY, 'claude-opus-5')
        settings = self.data / 'ai/settings.json'
        kept = json.loads(settings.read_text())
        kept['mcp'] = {'servers': {'tracker': {'url': 'https://tools.example/mcp', 'headers': {'Authorization': 'Bearer hidden-token'}}, 'notes': {'command': 'notes'}}}
        settings.write_text(json.dumps(kept))
        self.assertEqual(moving.ai_there(self.config), ('anthropic/claude-opus-5', ['notes', 'tracker']))
        line, = (x for x in moving.reconnect(self.config, False) if x.startswith('your model'))
        self.assertEqual(line, 'your model (anthropic/claude-opus-5): sign in to ChatGPT or your Claude plan again, or paste your API key; then your tool servers: notes, tracker')
        archive, manifest = moving.export(self.path, self.home / 'out', workspace=self.home / 'none', openclaw_home=self.home / 'none', home=self.home)
        self.assertNotIn('hidden-token', json.dumps(manifest))
        new = self.home / 'new/personal-assistant/config.json'
        new.parent.mkdir(parents=True)
        new.write_text(json.dumps({**own_place.config(self.home / 'new')}))
        done = moving.import_(archive, new, manifest['code'], workspace=self.home / 'new/space', openclaw_home=self.home / 'new/none', home=self.home / 'new')
        self.assertIn(line, done['reconnect'])
        self.assertEqual(json.loads(new.read_text())['model_before'], 'anthropic/claude-opus-5')
        settings.unlink()  # the new computer: nothing chosen, and signing in starts with the model from before
        self.config['model_before'] = 'anthropic/claude-opus-5'
        self.assertEqual(self.choose('anthropic', KEY), 'claude-opus-5')
        self.choose('anthropic', KEY, 'claude-sonnet-5')
        self.assertEqual(self.choose('anthropic', KEY), 'claude-sonnet-5')  # a later choice of the owner's own isn't undone
        settings.unlink()
        self.config['model_before'] = 'anthropic/gone'
        self.assertEqual(self.choose('anthropic', KEY), 'claude-sonnet-5')

    def test_support_access_shows_the_model_chosen_here_and_never_its_key(self):
        self.choose('anthropic', KEY)
        old = self.home / '.openclaw/openclaw.json'  # left behind by an OpenClaw that is gone
        old.parent.mkdir()
        old.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': 'anthropic/claude-old-1'}}}}))
        with mock.patch.object(onboarding, 'openclaw_dir', return_value=old.parent), mock.patch.object(support, 'versions', return_value=''):
            shown = json.dumps(support.snapshot(self.path)['openclaw'])
        self.assertIn('claude-sonnet-5', shown)
        self.assertNotIn('claude-old-1', shown)
        self.assertNotIn(KEY, shown)

    def test_no_reason_a_model_fails_its_trial_names_openclaw(self):
        self.assertEqual([code for code, words in trial.WHY.items() if 'OpenClaw' in words], [])

    def test_whether_a_computer_has_openclaw_does_not_move_along(self):
        theirs, ours = {'openclaw_config': '/x/openclaw.json', 'timezone': 'UTC'}, dict(self.config)
        there = self.home / 'there.json'
        self.assertEqual(own_place.stays(ours, there), ours)  # nothing there yet: as the export says
        there.write_text(json.dumps(theirs))
        self.assertEqual(own_place.stays(ours, there), {'database': ours['database']})
        there.write_text(json.dumps(ours))
        self.assertEqual(own_place.stays({**theirs}, there), {'timezone': 'UTC', **own_place.config(self.home)})
        for off in ({'openclaw_off': True, 'openclaw_want': 'off', 'own_loop': True}, {'openclaw_off': 'unused', 'ai_settings': '/d/ai/settings.json', 'own_loop': True}):
            there.write_text(json.dumps({'timezone': 'CET', **off}))  # it works without the OpenClaw it has: an export from before that doesn't start it
            self.assertEqual(own_place.stays({**theirs, 'own_loop': False}, there), {**theirs, **off})
            self.assertEqual(own_place.stays(ours, there), {'database': ours['database'], **off})


class Installer(Home):
    def setUp(self):
        super().setUp()
        self.path.unlink()
        self.which = {'node': '/bin/node'}
        for target, name, value in ((installer.shutil, 'which', self.which.get), (installer, 'resolve_tool', lambda path: path),
                                    (installer, 'run', lambda args, **kw: types.SimpleNamespace(returncode=0, stdout='v24.22.1\n', stderr='')),
                                    (installer.onboarding.portable, 'tailscale', lambda: None), (installer.service, 'available', lambda: True)):
            self.enterContext(mock.patch.object(target, name, value))
        os.environ.update(ASSISTANT_TAILSCALE_OWNER='robin@northfold.example', ASSISTANT_DASHBOARD_HOST='box.example.ts.net', ASSISTANT_CONNECTORS='none')

    def said(self, step):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            step()
        return out.getvalue()

    def test_a_computer_without_openclaw_passes_the_check_and_never_hears_of_it(self):
        found = []
        said = self.said(lambda: found.append(installer.check_prerequisites()))
        self.assertEqual((found[0][0], found[0][1]['never']), (True, True))
        args = types.SimpleNamespace(from_main=False, json=False, agree=False)
        for json_too in (False, True):
            args.json = json_too
            said += self.said(lambda: installer.setup_steps.plan(installer, installer.Paths(), args))
        self.assertNotIn('openclaw', said.lower())
        self.assertIn('Settings and keys', said)

    def test_with_openclaw_it_goes_as_before(self):
        self.which['openclaw'] = '/bin/openclaw'
        self.assertFalse(installer.own_install.never(installer.Paths().config))
        del self.which['openclaw']
        (self.home / '.openclaw').mkdir()
        (self.home / '.openclaw/openclaw.json').write_text('{"agents": {}}')
        self.assertFalse(installer.own_install.never(installer.Paths().config))  # its settings are here, only its program isn't

    def test_the_settings_it_writes(self):
        values = {'owner_name': 'Robin', 'timezone': 'UTC', 'telegram_owner': '', 'tailscale_owner': 'r', 'dashboard_host': 'h', 'connectors': 'none', 'email': '', 'boundary': ''}
        config = installer.new_config(values, {'never': True}, installer.Paths())
        self.assertLessEqual(own_place.config(self.home).items(), config.items())
        self.assertNotIn('openclaw', config)


if __name__ == '__main__':
    unittest.main()
