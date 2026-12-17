"""Model discovery uses OpenClaw's catalog and validated writer, without starting OpenClaw."""
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import chat_model
import models
from machine import openclaw_cli
from machine.upkeep import model_discovery as discovery


class Discovery(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.path = self.folder / 'openclaw.json'
        self.package = self.folder / 'package.json'
        self.package.write_text(json.dumps({'name': 'openclaw', 'version': '2026.11.2'}))
        self.config = {'openclaw': 'fake-openclaw', 'openclaw_config': str(self.path),
                       'openclaw_package_dir': str(self.folder), 'database': str(self.folder / 'events.sqlite'),
                       'openclaw_state': str(self.folder / 'state/openclaw.sqlite')}
        self.addCleanup(patch.stopall)
        patch.dict(os.environ, {'HOME': tmp.name, 'USERPROFILE': tmp.name}).start()
        self.starting = patch.object(discovery.openclaw_gateway, 'starting', return_value=False).start()
        self.rows, self.calls, self.write_ok = [], [], True

    def settings(self, allowed, main='openai/gpt-6.2-sol', **extra):
        defaults = {'model': {'primary': main, 'fallbacks': ['example-key/other']}, 'thinkingDefault': 'low',
                    'utilityModel': 'example-key/utility', **extra}
        if allowed is not None:
            defaults['models'] = allowed
        self.path.write_text(json.dumps({'agents': {'defaults': defaults}}))
        return defaults

    def defaults(self):
        return json.loads(self.path.read_text())['agents']['defaults']

    def run_cli(self, argv, **kwargs):
        self.calls.append(argv)
        self.assertEqual(kwargs['env']['OPENCLAW_CONFIG_PATH'], str(self.path))
        if argv[1:] == ['models', 'list', '--all', '--json']:
            return subprocess.CompletedProcess(argv, 0, json.dumps({'models': self.rows}))
        self.assertEqual(argv[1:4], ['config', 'set', '--batch-json'])
        if not self.write_ok:
            return subprocess.CompletedProcess(argv, 1, 'private error details')
        data = json.loads(self.path.read_text())
        allowed = data['agents']['defaults']['models']
        for operation in json.loads(argv[4]):
            path = operation['path']
            self.assertTrue(path.startswith('agents.defaults.models['))
            ref = json.loads(path[len('agents.defaults.models['):-1])
            self.assertNotIn(ref, allowed)
            allowed[ref] = operation['value']
        self.path.write_text(json.dumps(data))
        return subprocess.CompletedProcess(argv, 0, '')

    def add(self, *names, available=True, tags=()):
        self.rows.extend({'key': name, 'available': available, 'tags': tags} for name in names)

    def step(self, now=100000):
        return discovery.step(self.config, self.folder, self.run_cli, now)

    def test_installs_with_a_main_only_allowlist_get_their_own_newest_sibling(self):
        cases = (
            ('openai/gpt-6.2-sol', 'openai/gpt-6.10-sol', {'agentRuntime': {'id': 'openclaw'}}, {}, 'siwc'),
            ('openai-codex/gpt-6.2-sol', 'openai-codex/gpt-6.10-sol', {'agentRuntime': {'id': 'codex'}}, {}, 'codex'),
            ('openai/gpt-6.2-astra', 'openai/gpt-6.10-astra', {}, {'manage_url': 'https://host.example'}, 'oauth'),
            ('openai/gpt-6-luna', 'openai/gpt-6.2-luna', {}, {}, 'api_key'),
            ('anthropic/claude-opus-4-6', 'anthropic/claude-opus-4-10', {}, {}, 'api_key'),
            ('anthropic/claude-sonnet-4-5', 'anthropic/claude-sonnet-4-6', {'agentRuntime': {'id': 'claude-cli'}},
             {'manage_url': 'https://host.example'}, 'cli'),
            ('claude-cli/claude-3-5-haiku-20241022', 'claude-cli/claude-haiku-4-5', {}, {}, 'cli'),
            ('google/gemini-3-pro-preview', 'google/gemini-3.1-pro-preview', {}, {}, 'api_key'),
            ('google/gemini-4-carbon', 'google/gemini-4.1-carbon', {}, {}, 'api_key'),
            ('google/gemini-4-neon', 'google/gemini-4.1-neon', {}, {}, 'api_key'),
            ('google/gemini-4-argon', 'google/gemini-4.1-argon', {}, {}, 'api_key'),
            ('google/gemini-4-hydrogen', 'google/gemini-4.1-hydrogen', {}, {}, 'api_key'),
            ('azure.test/gpt-6.1-terra', 'azure.test/gpt-6.2-terra', {}, {}, 'api_key'),
        )
        for index, (old, new, entry, config, signin) in enumerate(cases):
            with self.subTest(old=old, signin=signin, hosted=bool(config)):
                before = self.settings({old: {**entry, 'alias': 'favorite'}}, main=old)
                data = json.loads(self.path.read_text())
                provider = old.partition('/')[0]
                data['auth'] = {'profiles': {f'{provider}:{signin}': {'provider': provider, 'mode': signin}}}
                self.path.write_text(json.dumps(data))
                self.rows = []
                self.add(new)
                if old.startswith('google/gemini-4-'):
                    self.add(*(f'google/gemini-99-{tier}' for tier in ('carbon', 'neon', 'argon', 'hydrogen', 'pro', 'flash')
                               if not old.endswith('-' + tier)))
                # A folder each: two writes within one clock tick leave the same file time, which reads as already checked.
                folder = self.folder / f'case-{index}'
                folder.mkdir()
                self.assertTrue(discovery.step({**self.config, **config}, folder, self.run_cli, 100000 + index))
                self.assertEqual(self.defaults(), {**before, 'models': {**before['models'], new: entry}})

    def test_astra_only_on_chatgpt_and_a_key_adds_sol_on_first_check_and_preserves_removal(self):
        main, sol = 'openai/gpt-6-astra', 'openai/gpt-6.10-sol'
        for mode, version, expected in (('oauth', '2026.11.10', sol), ('api_key', '2026.11.2', 'openai/gpt-6.2-sol'),
                                        ('oauth', '2026.11.2', 'openai/gpt-6.1-sol')):
            with self.subTest(mode=mode, version=version):
                self.package.write_text(json.dumps({'name': 'openclaw', 'version': version}))
                entry = {'agentRuntime': {'id': 'openclaw'}}
                before = self.settings({main: {**entry, 'alias': 'main'}}, main=main)
                data = json.loads(self.path.read_text())
                data['auth'] = {'profiles': {'openai:default': {'provider': 'openai', 'mode': mode}}}
                self.path.write_text(json.dumps(data))
                folder = self.folder / f'{mode}-{version}'
                folder.mkdir()
                self.rows = []
                self.add('openai/gpt-6.1-sol', 'openai/gpt-6.2-sol', 'openai-codex/gpt-6.99-sol', 'openai/gpt-6.99-luna')
                if expected == sol:
                    self.add(sol)
                self.add('openai/gpt-6.99-sol', available=False)
                self.add('openai/gpt-6.98-sol', tags=['missing'])
                self.assertIsNone(models.background_model(self.config))
                self.assertTrue(discovery.step(self.config, folder, self.run_cli, 100000))
                self.assertEqual(self.defaults(), {**before, 'models': {**before['models'], expected: entry}})
                self.assertEqual(models.background_model(self.config), tuple(expected.split('/')))
                self.assertEqual(json.loads((folder / discovery.STATE).read_text())['added'][expected]['from'], main)
                self.assertFalse(discovery.step(self.config, folder, self.run_cli, 100001))
                self.path.write_text(json.dumps(data))  # remove the added Sol
                self.add('openai/gpt-6.11-sol')
                self.assertFalse(discovery.step(self.config, folder, self.run_cli, 100000 + discovery.DAY))
                self.assertEqual(self.defaults(), before)
                self.assertIsNone(models.background_model(self.config))

    def test_older_unknown_unavailable_missing_and_other_families_or_providers_are_not_added(self):
        old = 'openai/gpt-6.2-sol'
        before = self.settings({old: {}})
        self.add('openai/gpt-6.1-sol', 'openai/gpt-6.2-sol', 'openai/gpt-6.2.0-sol', 'openai/gpt-6.99-astra',
                 'openai/gpt-6.99-sol-experimental', 'unconfigured/gpt-6.99-sol')
        self.add('openai/gpt-6.99-sol', available=False)
        self.add('openai/gpt-6.98-sol', available=None)
        self.add('openai/gpt-6.97-sol', tags=['missing'])
        self.assertFalse(self.step())
        self.assertEqual(len(self.calls), 1)
        self.assertEqual(self.defaults(), before)
        self.add('openai/gpt-6.3-sol', 'openai/gpt-6.10-sol')
        self.assertTrue(self.step(100000 + discovery.DAY))
        self.assertEqual(set(self.defaults()['models']), {old, 'openai/gpt-6.10-sol'})

    def test_no_explicit_allowlist_wildcard_and_included_only_do_not_check(self):
        for allowed, extra in ((None, {}), ({}, {}), ({'openai/*': {}, 'openai/gpt-6.2-sol': {}}, {}),
                               ({'openai/gpt-6.2-sol': {}}, {'modelPolicy': {'allow': ['*']}}),
                               ({'included/gpt-6-luna': {}, 'included/gpt-6.1-terra': {}}, {})):
            with self.subTest(allowed=allowed, extra=extra):
                before = self.settings(allowed, **extra)
                self.assertFalse(self.step())
                self.assertEqual(self.defaults(), before)
        self.assertEqual(self.calls, [])

    def test_removed_model_stays_removed_but_a_later_version_can_be_added(self):
        old, new, later = ('openai/gpt-6.2-sol', 'openai/gpt-6.4-sol', 'openai/gpt-6.9-sol')
        self.settings({old: {}})
        self.add(new)
        self.assertTrue(self.step())
        self.settings({old: {}})
        self.add('openai/gpt-6.3-sol')
        self.assertFalse(self.step(100000 + discovery.DAY))
        self.assertEqual(list(self.defaults()['models']), [old])
        self.add(later)
        self.assertTrue(self.step(100000 + discovery.DAY * 2))
        self.assertEqual(set(self.defaults()['models']), {old, later})

    def test_blank_catalog_on_old_openclaw_and_a_new_sign_in_or_update_trigger_an_early_check(self):
        old = 'openai/gpt-6.2-sol'
        self.settings({old: {}})
        self.assertFalse(self.step())
        self.assertFalse(self.step(100001))
        self.assertEqual(len(self.calls), 1)
        db_path = Path(self.config['openclaw_state'])
        db_path.parent.mkdir()
        with sqlite3.connect(db_path) as db:
            db.execute('CREATE TABLE auth_profile_store(store_key TEXT, store_json TEXT)')
            db.execute('INSERT INTO auth_profile_store VALUES (?,?)', ('primary', '{"profiles":{"openai:siwc":{"provider":"openai","type":"oauth"}}}'))
        self.assertFalse(self.step(100002))
        self.assertEqual(len(self.calls), 2)
        self.package.write_text(json.dumps({'name': 'openclaw', 'version': '2026.11.10'}))
        self.add('openai/gpt-6.3-sol')
        self.assertTrue(self.step(100003))
        self.assertFalse(self.step(100004))

    def test_failure_leaves_config_and_retries_next_day(self):
        before = self.settings({'openai/gpt-6.2-sol': {}})
        self.add('openai/gpt-6.3-sol')
        self.write_ok = False
        with self.assertLogs(discovery.LOG, 'WARNING') as logs:
            self.assertFalse(self.step())
        self.assertNotIn('private error details', '\n'.join(logs.output))
        self.assertEqual(self.defaults(), before)
        self.assertFalse(self.step(100001))
        self.assertEqual(len(self.calls), 2)
        self.write_ok = True
        self.assertTrue(self.step(100000 + discovery.DAY))

    def test_the_shared_picker_sees_the_new_entry_without_changing_saved_choices(self):
        old, new = 'openai/gpt-6.2-sol', 'openai/gpt-6.3-sol'
        self.settings({old: {}})
        self.config['chat_model'] = {'model': old, 'thinking': 'low'}
        gateway_rows = {'models': [{'provider': 'openai', 'id': ref.split('/')[1], 'available': True,
                                    'thinkingLevels': [{'id': 'low'}]} for ref in (old, new)]}
        self.assertEqual([m['ref'] for m in chat_model.parse_catalog(gateway_rows, self.config)], [old])
        self.add(new)
        self.assertTrue(self.step())
        view = chat_model.view(self.config, chat_model.parse_catalog(gateway_rows, self.config))
        self.assertEqual([m['ref'] for m in view['models']], [old, new])
        self.assertEqual(view['main'], view['default'])
        self.assertEqual(view['saved'], {'model': old, 'thinking': 'low'})

    def test_startup_or_memory_rebuild_do_not_consume_the_check(self):
        self.settings({'openai/gpt-6.2-sol': {}})
        self.add('openai/gpt-6.3-sol')
        self.starting.return_value = True
        self.assertFalse(self.step())
        self.starting.return_value = False
        with patch.object(discovery.memory_rebuild, 'holding', return_value={'until': 1}):
            self.assertFalse(self.step())
        self.assertEqual(self.calls, [])
        with patch.object(discovery.memory_rebuild, 'rebuild_running', side_effect=[False, True]):
            self.assertFalse(self.step())
        self.assertEqual(len(self.calls), 1)  # rebuild began during discovery, so no write
        def busy(*args, **kwargs):
            raise openclaw_cli.SlotBusy('fake-openclaw', 0)
        self.assertFalse(discovery.step(self.config, self.folder, busy, 100000))
        self.assertTrue(self.step())
