"""The models a chat can pick without OpenClaw's Gateway (machine/engine/account.py): the providers' own lists, in the shapes of
their documentation, read into the rows chat_model.parse_catalog knows."""
import io
import json
import subprocess
import sys
import urllib.error
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import chat_model  # noqa: E402
from machine.help import chat as help_chat  # noqa: E402
import model_check  # noqa: E402
from machine.models import direct as model_direct  # noqa: E402
from machine.engine import account  # noqa: E402
from test_engine_route import KEY, Settings  # noqa: E402

LISTS = {
    'https://api.openai.com/v1/models': {'data': [{'id': i} for i in ('gpt-6-luna', 'gpt-6-luna-2026-09-01', 'gpt-6-image', 'gpt-5.2', 'gpt-5', 'text-embedding-3-large', 'whisper-1')]},
    'https://api.anthropic.com/v1/models?limit=1000': {'data': [
        {'id': 'claude-sonnet-5-6', 'display_name': 'Claude Sonnet 5.6', 'capabilities': {'effort': {'supported': True, 'low': {'supported': True}, 'high': {'supported': True}, 'max': {'supported': False}, 'xhigh': None}}},
        {'id': 'claude-haiku-4-5', 'display_name': 'Claude Haiku 4.5', 'capabilities': None}]},
    'https://generativelanguage.googleapis.com/v1beta/models?pageSize=1000': {'models': [
        {'name': 'models/gemini-3-pro', 'displayName': 'Gemini 3 Pro', 'supportedGenerationMethods': ['generateContent'], 'thinking': True},
        {'name': 'models/gemini-3-image', 'supportedGenerationMethods': ['generateContent']}, {'name': 'models/gemini-embedding-2', 'supportedGenerationMethods': ['embedContent']},
        {'name': 'models/gemma-4', 'supportedGenerationMethods': ['generateContent']}]},
    'https://api.mistral.ai/v1/models': {'data': [{'id': i, 'capabilities': {'completion_chat': chat, 'function_calling': chat, 'reasoning': True}}
                                                  for i, chat in (('mistral-large-latest', True), ('mistral-large-2611', True), ('mistral-ocr-latest', False))]},
    'https://openrouter.ai/api/v1/models': {'data': [
        {'id': 'some/thinker', 'name': 'Thinker', 'supported_parameters': ['tools'], 'architecture': {'output_modalities': ['text']},
         'reasoning': {'supported_efforts': ['high', 'low', 'none'], 'default_effort': 'none'}},
        {'id': 'some/always', 'name': 'Always', 'supported_parameters': ['tools'], 'architecture': {'output_modalities': ['text']}, 'reasoning': {'mandatory': True}},
        {'id': 'some/plain', 'name': 'Plain', 'supported_parameters': ['tools'], 'architecture': {'output_modalities': ['text']}, 'reasoning': {}},
        {'id': 'some/plain:batch', 'supported_parameters': ['tools'], 'architecture': {'output_modalities': ['text']}},
        {'id': 'some/toolless', 'supported_parameters': [], 'architecture': {'output_modalities': ['text']}}]},
}
PLAN = {'models': [{'slug': 'gpt-6.1-sol', 'display_name': 'GPT-6.1 Sol', 'visibility': 'list'}, {'slug': 'hidden', 'visibility': 'hide'}]}


class Models(Settings):
    def setUp(self):
        super().setUp()
        self.calls, self.down = [], set()
        account._last.clear()

    def opener(self, call, timeout):
        self.calls.append(call)
        if call.full_url in self.down:
            raise urllib.error.HTTPError(call.full_url, 503, 'KEY', {}, io.BytesIO(b''))
        plan = call.get_header('Authorization') == 'Bearer token'
        return io.BytesIO(json.dumps(PLAN if plan else LISTS[call.full_url]).encode())

    def picked(self, run=None):
        """{ref: levels} as the picker gets them."""
        found = chat_model.parse_catalog(account.listing(self.config, self.opener, run or self.fail), self.config)
        return {m['ref']: m['levels'] for m in found}

    def test_each_provider_with_a_key_says_what_it_has(self):
        for provider, expected in [
                ('openai', {'openai/gpt-6-luna': ['off', 'low', 'medium', 'high', 'xhigh'], 'openai/gpt-5.2': ['off', 'low', 'medium', 'high', 'xhigh']}),
                ('anthropic', {'anthropic/claude-sonnet-5-6': ['low', 'high'], 'anthropic/claude-haiku-4-5': []}),
                ('google', {'google/gemini-3-pro': ['off', 'low', 'medium', 'high']}),
                ('mistral', {'mistral/mistral-large-latest': ['off', 'low', 'medium', 'high']}),
                ('openrouter', {'openrouter/some/thinker': ['off', 'low', 'high'], 'openrouter/some/always': ['low', 'medium', 'high'], 'openrouter/some/plain': []})]:
            with self.subTest(provider=provider):
                self.calls.clear()
                self.openclaw(next(iter(expected)), profiles={'a': (provider, 'api_key')})
                self.assertEqual(self.picked(), expected)
                [call] = self.calls  # that provider alone, at its own address
                self.assertNotIn(KEY, call.full_url)
                self.assertIn(KEY + provider, ' '.join(call.headers.values()))

    def test_the_owners_settings_and_a_provider_that_is_down(self):
        self.openclaw('openai/gpt-6-luna', ['mistral/chosen-one'], profiles={'a': ('openai', 'api_key'), 'b': ('mistral', 'api_key')},
                      providers={'included-ai': {'baseUrl': 'https://ai.example/v1', 'api': 'openai-responses', 'apiKey': 'k', 'models': [{'id': 'luna', 'name': 'Included', 'reasoning': True}]}})
        everything = {'mistral/chosen-one', 'included-ai/luna', 'openai/gpt-6-luna', 'openai/gpt-5.2', 'mistral/mistral-large-latest'}
        self.assertEqual(set(self.picked()), everything)
        self.down = set(LISTS)
        with self.assertLogs('personal-assistant', 'INFO') as log:
            self.assertEqual(set(self.picked()), everything)  # the last lists
            account._last.clear()
            self.assertEqual(set(self.picked()), {'mistral/chosen-one', 'included-ai/luna', 'openai/gpt-6-luna'})
        self.assertNotIn(KEY, ' '.join(log.output))
        self.assertIn('code=503', log.output[0])

    def test_the_owners_chatgpt_plan(self):
        self.openclaw('openai/gpt-6.1-sol')
        self.plan(background=False, fresh=True)
        self.assertEqual(self.picked(), {'openai/gpt-6.1-sol': ['off', 'low', 'medium', 'high', 'xhigh']})

    def test_a_claude_plan_is_asked_through_the_owners_own_program(self):
        """No key, no prompt: Claude Code answers this without a model call."""
        self.openclaw('claude-cli/claude-opus-5-6', profiles={'a': ('anthropic', 'oauth')})
        self.config['claude'] = '/bin/claude'
        listed = [{'value': 'default', 'resolvedModel': 'claude-opus-5-6', 'displayName': 'Default'},
                  {'value': 'opus', 'resolvedModel': 'claude-opus-5-6', 'displayName': 'Opus', 'description': 'Opus 5.6 · For complex work', 'supportedEffortLevels': ['low', 'high', 'max']}]
        said = json.dumps({'type': 'control_response', 'response': {'subtype': 'success', 'request_id': 'init', 'response': {'models': listed}}})
        seen = []

        def run(args, **more):
            seen.append(more['input'])
            return subprocess.CompletedProcess(args, 0, '{"type":"system"}\n' + said + '\n', '')
        self.assertEqual(self.picked(run), {'claude-cli/claude-opus-5-6': ['low', 'high', 'max']})
        self.assertEqual([account.claude_name(m) for m in ('claude-opus-5-6', 'claude-haiku-4-5-20251001', 'claude-opus-5')], ['Claude Opus 5.6', 'Claude Haiku 4.5', 'Claude Opus 5'])
        self.assertEqual([json.loads(line)['type'] for line in seen[0].splitlines()], ['control_request'])
        self.assertEqual(self.calls, [])

    def test_a_check_says_what_model_check_knows(self):
        def ask(problem):
            def run(config, text, model, timeout):
                if problem:
                    raise problem
                return 'OK.'
            return run
        self.assertEqual(account.check({}, 'a/b', ask(None)), (True, None))
        self.assertEqual(account.check({}, 'a/b', ask(help_chat.Unavailable('late'))), (False, model_check.NOT_REACHED[0]))
        for code, limit, signed_out in [('usage_limited', 'limit', False), ('rate_limited', 'limit', False), ('auth_failed', None, True), ('not_eligible', None, True), ('no_model', None, False), ('route', None, False)]:
            with self.subTest(code=code):
                ok, said = account.check({}, 'a/b', ask(model_direct.Down(code)))
                self.assertEqual((ok, model_check.limit(said), bool(model_check.AUTH.search(said))), (False, limit, signed_out))
