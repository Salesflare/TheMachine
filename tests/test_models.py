"""models.py: which model OpenClaw runs, whether it can run, and what background work uses."""
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import models


class Models(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / 'openclaw.json'
        self.config = {'openclaw_config': str(self.path)}
        models._model_ready.clear()
        self.addCleanup(models._model_ready.clear)

    def openclaw(self, model, allowed=None):
        defaults = {'model': model, **({'models': allowed} if allowed is not None else {})}
        self.path.write_text(json.dumps({'agents': {'defaults': defaults}}))

    def test_openclaw_model(self):
        self.assertIsNone(models.openclaw_model(self.config))  # no file
        self.openclaw({'primary': ' openai/gpt-6-astra '})
        self.assertEqual(models.openclaw_model(self.config), 'openai/gpt-6-astra')
        self.openclaw('  ')
        self.assertIsNone(models.openclaw_model(self.config))

    def test_claude_plan_route(self):
        self.assertFalse(models.claude_plan_route(self.config))
        self.openclaw('claude-cli/claude-opus-5-5')
        self.assertTrue(models.claude_plan_route(self.config))
        self.openclaw('anthropic/claude-opus-5-5', {'anthropic/*': {'agentRuntime': {'id': 'claude-cli'}}})
        self.assertTrue(models.claude_plan_route(self.config))
        self.openclaw('anthropic/claude-opus-5-5', {'anthropic/*': {'agentRuntime': {'id': 'default'}}})
        self.assertFalse(models.claude_plan_route(self.config))
        self.openclaw('openai/gpt-6-astra')
        self.assertFalse(models.claude_plan_route(self.config))

    def test_background_model_swaps_only_the_costly_one_the_allowlist_allows(self):
        self.openclaw('openai/gpt-6.1-sol')
        self.assertIsNone(models.background_model(self.config))
        self.openclaw('openai/gpt-6-astra')
        self.assertEqual(models.background_model(self.config), ('openai', 'gpt-6.1-sol'))
        self.openclaw('openai/gpt-6-astra', {'openai/gpt-6-astra': {}})
        with self.assertRaises(models.BackgroundModelUnavailable):
            models.background_model(self.config)
        self.openclaw('openai/gpt-6-astra', {'openai/*': {}})
        self.assertEqual(models.background_model(self.config), ('openai', 'gpt-6.1-sol'))

    def test_astra_versions_swap_on_chatgpt_and_keys(self):
        for provider in ('openai', 'openai-codex'):
            main = f'{provider}/gpt-6.3-astra'
            self.openclaw(main, {main: {}, f'{provider}/gpt-6.1-sol': {}, f'{provider}/gpt-6.2-sol': {}})
            with self.subTest(provider=provider):
                self.assertEqual(models.background_model(self.config), (provider, 'gpt-6.1-sol'))
                with patch.object(models, 'key_configured', return_value=True):
                    self.assertEqual(models.background_model(self.config), (provider, 'gpt-6.2-sol'))
                with patch.object(models, 'openclaw_version', return_value=(2026, 11, 10)):
                    self.assertEqual(models.background_model(self.config), (provider, 'gpt-6.2-sol'))
        main = 'openai/gpt-10.12-astra'
        self.openclaw(main, {main: {}, 'openai/gpt-6.1-sol': {}})
        self.assertEqual(models.background_model(self.config), ('openai', 'gpt-6.1-sol'))
        self.assertIsNone(models.job_model({**self.config, 'job_models': {'drafts': main}}, 'drafts'))
        # GPT-6.2 Sol only where the allowlist names it (its OpenClaw entry is written with it); 6.1 where only it is named
        self.openclaw('openai/gpt-6-astra', {'openai/gpt-6-astra': {}, 'openai/gpt-6.2-sol': {}, 'openai/gpt-6.1-sol': {}})
        with patch.object(models, 'GPT_62_UNCACHED', False):
            self.assertEqual(models.background_model(self.config), ('openai', 'gpt-6.2-sol'))
            self.openclaw('openai/gpt-6.2-sol')
            self.assertIsNone(models.background_model(self.config))
        self.openclaw('openai/gpt-6-astra', {'openai/gpt-6-astra': {}, 'openai/gpt-6.1-sol': {}})
        self.assertEqual(models.background_model(self.config), ('openai', 'gpt-6.1-sol'))

    def test_drafts_run_on_terra_on_included_ai_and_the_owners_own_model_stays_as_before(self):
        both = {'included/gpt-6-luna': {}, 'included/gpt-6.1-terra': {}}
        self.openclaw('included/gpt-6-luna', both)
        self.assertTrue(models.included(self.config))
        self.assertEqual(models.job_model(self.config, 'drafts'), ('included', 'gpt-6.1-terra'))
        self.assertIsNone(models.job_model(self.config, 'review'))  # every other job: the main model, Luna
        self.assertIsNone(models.background_model(self.config))
        self.assertEqual(models.small_model(self.config), ('included/gpt-6-luna', 'low'))
        # Terra left out of the allowlist (a control plane that didn't add it): Luna, never a turn OpenClaw refuses
        self.openclaw('included/gpt-6-luna', {'included/gpt-6-luna': {}})
        self.assertIsNone(models.job_model(self.config, 'drafts'))
        # The owner's own model: drafts as before (background_model), unless their own map names one it allows
        self.openclaw('openai/gpt-6.2-sol', {'openai/*': {}})
        self.assertFalse(models.included(self.config))
        self.assertIsNone(models.job_model(self.config, 'drafts'))
        self.assertEqual(models.job_model({**self.config, 'job_models': {'drafts': 'openai/gpt-6.1-sol'}}, 'drafts'), ('openai', 'gpt-6.1-sol'))
        self.openclaw('openai/gpt-6.2-sol', {'openai/gpt-6.2-sol': {}})
        self.assertIsNone(models.job_model({**self.config, 'job_models': {'drafts': 'anthropic/claude-opus-5-5'}}, 'drafts'))
        self.assertIsNone(models.job_model({**self.config, 'job_models': 'openai/gpt-6.1-sol'}, 'drafts'))

    def test_small_model_asks_off_of_a_model_openclaw_lists_without_reasoning(self):
        # Included AI as the control plane writes it: its models listed without `reasoning`, so OpenClaw takes only "off"
        # (and "ultra") for them and refused every first pass asked at "low"
        listed = {'id': 'gpt-6-luna', 'name': 'gpt-6-luna', 'api': 'openai-responses'}
        data = {'agents': {'defaults': {'model': 'included/gpt-6-luna', 'models': {'included/gpt-6-luna': {}}}},
                'models': {'providers': {'included': {'baseUrl': 'https://cp.example/ai/v1', 'models': [listed]}}}}
        self.path.write_text(json.dumps(data))
        self.assertEqual(models.small_model(self.config), ('included/gpt-6-luna', 'off'))
        listed['reasoning'] = True
        self.path.write_text(json.dumps(data))
        self.assertEqual(models.small_model(self.config), ('included/gpt-6-luna', 'low'))
        # A ChatGPT sign-in: OpenClaw's own catalog has Luna, reasoning, so low as before
        self.openclaw('openai-codex/gpt-6.2-sol')
        self.assertEqual(models.small_model(self.config), ('openai-codex/gpt-6-luna', 'low'))

    def test_background_model_skips_uncached_gpt_62_sol_on_the_chatgpt_sign_in(self):
        allowed = {'openai/gpt-6-astra': {}, 'openai/gpt-6.2-sol': {}, 'openai/gpt-6.1-sol': {}}
        for main in ('openai/gpt-6.2-sol', 'openai/gpt-6-astra', 'openai-codex/gpt-6.2-sol'):
            self.openclaw(main, {**allowed, 'openai-codex/*': {}})
            self.assertEqual(models.background_model(self.config)[1], 'gpt-6.1-sol', main)
        self.openclaw('openai/gpt-6.2-sol', {'openai/gpt-6.2-sol': {}})
        self.assertIsNone(models.background_model(self.config))  # the allowlist doesn't have 6.1: the main model
        for main in ('salesflare-openai/gpt-6.2-sol', 'openai/gpt-6.1-sol', 'claude-cli/claude-opus-5-5'):
            self.openclaw(main)
            self.assertIsNone(models.background_model(self.config), main)

    def test_gpt_62_sol_swap_follows_the_installed_openclaw_version(self):
        # The package as the installer leaves it: openclaw_package_dir in config.json, OpenClaw's own package.json there
        package = Path(self.tmp.name) / 'lib/node_modules/openclaw'
        package.mkdir(parents=True)
        self.config['openclaw_package_dir'] = str(package)
        allowed = {'openai/gpt-6-astra': {}, 'openai/gpt-6.2-sol': {}, 'openai/gpt-6.1-sol': {}}
        older, cached = (('openai', 'gpt-6.1-sol'), ('openai', 'gpt-6.1-sol')), (('openai', 'gpt-6.2-sol'), None)
        cases = (('2026.11.2', older), ('2026.11.9', older),  # an older OpenClaw: as before
                 ('2026.11.10', cached), ('2026.12.1', cached), ('2027.1.0-beta.1', cached))
        for version, (from_astra, from_sol) in cases:
            (package / 'package.json').write_text(json.dumps({'name': 'openclaw', 'version': version}))
            self.openclaw('openai/gpt-6-astra', allowed)
            self.assertEqual(models.background_model(self.config), from_astra, version)
            self.openclaw('openai/gpt-6.2-sol', allowed)
            self.assertEqual(models.background_model(self.config), from_sol, version)  # None: the main model, 6.2
        with patch.object(models, 'GPT_62_UNCACHED', False):  # the switch still turns it off everywhere
            (package / 'package.json').write_text(json.dumps({'name': 'openclaw', 'version': '2026.11.2'}))
            self.assertIsNone(models.background_model(self.config))
        # Unknown version: today's swap. No folder, no package.json, another package, an unreadable version
        for body in (None, '{', json.dumps({'name': 'other', 'version': '2026.11.10'}), json.dumps({'name': 'openclaw', 'version': 'x'})):
            (package / 'package.json').unlink(missing_ok=True)
            if body:
                (package / 'package.json').write_text(body)
            self.assertIsNone(models.openclaw_version(self.config), body)
            self.assertEqual(models.background_model(self.config), ('openai', 'gpt-6.1-sol'), body)
        del self.config['openclaw_package_dir']
        self.assertEqual(models.background_model(self.config), ('openai', 'gpt-6.1-sol'))

    def test_main_model_reads_openclaw_settings(self):
        self.openclaw({'primary': 'openai/gpt-6-astra'})
        with patch.dict(os.environ, {'OPENCLAW_CONFIG_PATH': str(self.path)}):
            self.assertEqual(models.main_model(), 'openai/gpt-6-astra')
        with patch.dict(os.environ, {'OPENCLAW_CONFIG_PATH': str(self.path) + '.missing'}):
            self.assertEqual(models.main_model(), '')

    def test_model_ready_reads_models_status_once_a_while(self):
        calls = []

        def run(missing, fallbacks=()):
            out = json.dumps({'fallbacks': list(fallbacks), 'auth': {'missingProvidersInUse': missing}})
            return lambda args, **kw: calls.append(args) or type('R', (), {'stdout': out})()
        with patch.object(models, 'main_model', return_value='openai/gpt-6-astra'):
            self.assertFalse(models.model_ready({'openclaw': '/x/openclaw'}, run(['openai'])))
            self.assertFalse(models.model_ready({}, run([])))  # cached
            self.assertEqual(calls, [['/x/openclaw', 'models', 'status', '--json']])
            models._model_ready.clear()
            self.assertTrue(models.model_ready({}, run(['google'], ['google/gemini'])))  # only a fallback's
            models._model_ready.clear()
            self.assertIsNone(models.model_ready({}, lambda *a, **k: (_ for _ in ()).throw(OSError('no openclaw'))))
        with patch.object(models, 'main_model', return_value=''):
            self.assertFalse(models.model_ready({}, run([])))

    def test_has_model(self):
        with patch.object(models, 'main_model', return_value='openai/gpt-6-astra'):
            for ready, has in ((True, True), (None, True), (False, False)):
                with self.subTest(ready=ready), patch.object(models, 'model_ready', return_value=ready):
                    self.assertIs(models.has_model(), has)
            for ready, has in ((True, True), (None, None), (False, False)):
                with self.subTest(tristate=ready), patch.object(models, 'model_ready', return_value=ready):
                    self.assertIs(models.has_model(unknown=None), has)
        with patch.object(models, 'main_model', return_value=''):
            self.assertFalse(models.has_model())

    def test_model_ready_can_report_an_unread_or_stale_cache_without_starting_a_read(self):
        model = 'openai/gpt-test'
        with patch.object(models, 'main_model', return_value=model), patch.object(models.threading, 'Thread') as thread:
            self.assertIsNone(models.model_ready(wait=None))
            with patch.dict(models._model_ready, {model: (0, False)}):
                self.assertIs(models.model_ready(wait=None), False)
            thread.assert_not_called()


if __name__ == '__main__':
    unittest.main()
