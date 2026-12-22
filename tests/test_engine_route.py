"""Which model our own engine uses (machine/engine/route.py): every provider the app offers, with its key where OpenClaw keeps
it, and how a run goes on when its model gives no answer."""
import json
import sqlite3
import sys
import tempfile
import types
import unittest
import uuid
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import engine_program  # noqa: E402
from machine.engine import host, runner  # noqa: E402
from machine.engine import route as routes  # noqa: E402
from machine.engine.route import after, route  # noqa: E402
from machine.store import runtime_items  # noqa: E402
import test_engine_providers as speaks  # noqa: E402

KEY = 'sk-fake-' + 'k' * 24


class Settings(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        (self.folder / 'state').mkdir()
        (self.folder / 'key').write_text('file-key\n')
        self.config = {'openclaw_config': str(self.folder / 'openclaw.json'), 'openclaw_state': str(self.folder / 'state/openclaw.sqlite')}
        self.ref = {'source': 'file', 'provider': 'tm-x', 'id': 'value'}

    def openclaw(self, main, fallbacks=(), providers=None, profiles=None, models=None):
        """openclaw.json, and its key store. profiles: {id: (provider, type)}."""
        profiles = profiles or {}
        (self.folder / 'openclaw.json').write_text(json.dumps({
            'agents': {'defaults': {'model': {'primary': main, 'fallbacks': list(fallbacks)}, 'models': models or {}}},
            'secrets': {'providers': {'tm-x': {'source': 'file', 'mode': 'singleValue', 'path': str(self.folder / 'key')}}},
            'auth': {'profiles': {name: {'provider': provider, 'mode': mode} for name, (provider, mode) in profiles.items()}},
            'models': {'providers': providers or {}}}))
        store = {'version': 1, 'profiles': {name: {'type': mode, 'provider': provider, **({'key': KEY + provider} if mode == 'api_key' else {'access': 'NEVER', 'refresh': 'NEVER'})}
                                            for name, (provider, mode) in profiles.items()}}
        with sqlite3.connect(self.config['openclaw_state']) as db:
            db.execute('CREATE TABLE IF NOT EXISTS config_machine_state(state_key PRIMARY KEY, value_json, updated_at_ms)')
            db.execute('REPLACE INTO config_machine_state VALUES(?,?,0)', ('authProfiles.store', json.dumps(store)))
        db.close()

    def plan(self, **more):
        """The owner's ChatGPT sign-in to this app, as machine/credentials/own_chatgpt.py gives it."""
        class Refused(Exception):
            pass
        own = types.SimpleNamespace(Refused=Refused, turned_down=[], **more)

        def access(config, background, refused=None):
            if background and not own.background or refused and not own.fresh:
                raise Refused('no')
            return ('fresh' if refused else 'token'), 'client'
        own.access, own.not_eligible = access, lambda config, client: own.turned_down.append(client)
        self.enterContext(mock.patch.dict(sys.modules, {'machine.credentials.own_chatgpt': own}))
        return own


class Route(Settings):
    def test_the_providers_of_the_setup_page(self):
        for ref, api, address in [('openai/gpt-6-luna', 'responses', 'https://api.openai.com/v1'), ('anthropic/claude-sonnet-5-6', 'messages', 'https://api.anthropic.com/v1'),
                                  ('google/gemini-3-pro', 'gemini', 'https://generativelanguage.googleapis.com/v1beta/openai'), ('openrouter/anthropic/claude-opus-5-6', 'openrouter', 'https://openrouter.ai/api/v1')]:
            with self.subTest(ref=ref):
                provider, _, model = ref.partition('/')
                self.openclaw(ref, profiles={provider + ':key': (provider, 'api_key')})
                way = route(self.config)
                self.assertEqual((way.api, way.base_url, way.model, way.key, way.effort), (api, address, model, KEY + provider, None))
                self.assertNotIn(KEY, repr(way))

    def test_no_way_around_a_sign_in(self):
        self.openclaw('anthropic/claude-opus-5-6', profiles={'a': ('anthropic', 'oauth')})
        self.assertIsNone(route(self.config))
        self.openclaw('claude-cli/claude-opus-5-6', profiles={'a': ('anthropic', 'api_key')})
        self.assertIsNone(route(self.config))
        self.openclaw('anthropic/claude-opus-5-6', profiles={'a': ('anthropic', 'api_key')}, models={'anthropic/*': {'agentRuntime': {'id': 'claude-cli'}}})
        self.assertIsNone(route(self.config))
        # OpenClaw's ChatGPT sign-in is OpenClaw's, and a key beside it is not billed unasked
        self.openclaw('openai/gpt-6-luna', profiles={'a': ('openai', 'oauth'), 'b': ('openai', 'api_key')})
        self.assertIsNone(route(self.config))

    def test_the_owners_chatgpt_plan(self):
        self.openclaw('openai/gpt-6.1-sol')
        own = self.plan(background=False, fresh=True)
        self.assertIsNone(route(self.config))
        way = route(self.config, background=False)
        self.assertEqual((way.api, way.base_url, way.key), ('chatgpt', 'https://api.openai.com/v1', 'token'))
        own.background = True
        self.assertEqual(route(self.config).key, 'token')

    def test_a_key_in_openclaws_environment(self):
        self.openclaw('google/gemini-3-pro')
        self.assertIsNone(route(self.config))
        env = self.folder / '.env'
        env.write_text('# keys\nexport GEMINI_API_KEY="from-env"\nANTHROPIC_API_KEY=other # mine\n')
        self.assertEqual(route(self.config).key, 'from-env')
        self.assertEqual(route(self.config, 'anthropic', 'claude-opus-5-6').key, 'other')
        self.openclaw('google/gemini-3-pro', profiles={'a': ('google', 'api_key')})  # its key store goes first
        self.assertEqual(route(self.config).key, KEY + 'google')
        self.openclaw('anthropic/claude-opus-5-6', profiles={'a': ('anthropic', 'oauth')})  # and a key never replaces a sign-in
        self.assertIsNone(route(self.config))

    def test_providers_of_the_owners_own(self):
        (self.folder / '.env').write_text('MY_KEY=from-env\n')
        for entry, expected in [
                ({'api': 'openai-responses', 'baseUrl': 'https://x.example/v1', 'apiKey': self.ref}, ('responses', {}, 'file-key', 200_000)),
                ({'api': 'openai-responses', 'baseUrl': 'https://x.example/v1', 'authHeader': False, 'headers': {'api-key': self.ref}}, ('responses', {'api-key': 'file-key'}, '', 200_000)),
                ({'api': 'azure-openai-responses', 'baseUrl': 'https://x.example/openai/v1', 'apiKey': self.ref}, ('responses', {'api-key': 'file-key'}, '', 200_000)),
                ({'api': 'openai-completions', 'baseUrl': 'https://api.mistral.ai/v1', 'apiKey': self.ref}, ('mistral', {}, 'file-key', 200_000)),
                ({'api': 'openai-completions', 'baseUrl': 'https://x.example/v1', 'apiKey': 'written', 'models': [{'id': 'm', 'contextWindow': 9000, 'reasoning': True}]}, ('completions', {}, 'written', 9000)),
                ({'api': 'anthropic-messages', 'baseUrl': 'https://x.example', 'apiKey': self.ref}, ('messages', {}, 'file-key', 200_000)),
                ({'api': 'anthropic-messages', 'baseUrl': 'https://x.example', 'apiKey': self.ref, 'authHeader': True}, ('messages', {'Authorization': 'Bearer file-key'}, '', 200_000)),
                ({'api': 'ollama', 'baseUrl': 'http://192.168.1.5:11434'}, ('ollama', {}, '', 32_768)),
                ({'api': 'openai-completions', 'baseUrl': 'http://x.example/v1', 'apiKey': self.ref}, None),
                *(({'api': 'openai-responses', 'baseUrl': 'https://x.example/v1', 'apiKey': key}, ('responses', {}, 'from-env', 200_000))
                  for key in ('$MY_KEY', '${MY_KEY}', 'MY_KEY', {'source': 'env', 'provider': 'default', 'id': 'MY_KEY'})),
                ({'api': 'openai-responses', 'baseUrl': 'https://x.example/v1', 'apiKey': '$NO_KEY'}, None),
                ({'api': 'openai-responses', 'baseUrl': 'https://x.example/v1', 'apiKey': {'source': 'exec', 'id': 'x'}}, None),
                ({'api': 'openai-responses', 'baseUrl': 'https://x.example/v1', 'apiKey': self.ref, 'headers': {'X-Team': 'a'}}, ('responses', {'X-Team': 'a'}, 'file-key', 200_000)),
                ({'api': 'openai-responses', 'baseUrl': 'https://x.example/v1', 'apiKey': self.ref, 'headers': {'X-Team': '$NO_KEY'}}, None),
                ({'api': 'openai-responses', 'baseUrl': 'https://x.example/v1', 'apiKey': self.ref, 'request': {'proxy': {}}}, None),
                ({'api': 'google-generative-ai', 'baseUrl': 'https://x.example/v1', 'apiKey': self.ref}, None)]:
            with self.subTest(entry=entry):
                self.openclaw('mine/m', providers={'mine': entry})
                way = route(self.config)
                self.assertEqual(way and (way.api, way.headers, way.key, way.window), expected)

    def test_after_no_answer(self):
        profiles = {p: (p, 'api_key') for p in ('openai', 'anthropic', 'openrouter')}
        self.openclaw('openai/gpt-6-luna', ['openai/gpt-6.1-terra', 'claude-cli/claude-opus-5-6', 'anthropic/claude-haiku-5-5', 'openrouter/x/y'], profiles=profiles)
        first = route(self.config)
        name = lambda way: way and f'{way.provider}/{way.model}'  # noqa: E731
        self.assertEqual(name(after(self.config, [first], 'provider_error', background=False)), 'openai/gpt-6.1-terra')
        second = after(self.config, [first], 'usage_limited', background=False)  # the whole account is
        self.assertEqual(name(second), 'anthropic/claude-haiku-5-5')
        self.assertEqual(name(after(self.config, [first], 'provider_error')), 'anthropic/claude-haiku-5-5')  # in the background only another bill, as today
        third = after(self.config, [first, second], 'rate_limited')
        self.assertEqual(name(third), 'openrouter/x/y')
        self.assertIsNone(after(self.config, [first, second, third], 'rate_limited'))
        self.openclaw('included/gpt-6-luna', ['openai/gpt-6.3-astra'], profiles=profiles)
        included = routes.Route('https://x.example', 'k', 'gpt-6-luna', 'included')  # GPT Astra never works in the background, its cheaper Sol does
        self.assertEqual([name(after(self.config, [included], 'usage_limited', background)) for background in (True, False)], ['openai/gpt-6.1-sol', 'openai/gpt-6.3-astra'])

    def test_after_the_chatgpt_plan(self):
        self.openclaw('openai/gpt-6.1-sol', ['anthropic/claude-haiku-5-5'], profiles={'a': ('anthropic', 'api_key')})
        own = self.plan(background=True, fresh=True)
        first = route(self.config)
        fresh = after(self.config, [first], 'auth_failed')
        self.assertEqual((fresh.api, fresh.key), ('chatgpt', 'fresh'))
        self.assertEqual(after(self.config, [first, fresh], 'auth_failed').provider, 'anthropic')  # once
        self.assertEqual(after(self.config, [first], 'not_eligible').provider, 'anthropic')
        self.assertEqual(own.turned_down, ['client'])


class Whole(Settings):
    def test_a_run_goes_on_with_the_next_model(self):
        program = engine_program.built()
        if not program:
            self.skipTest('no Rust here')
        engine = host.Host([program])
        self.addCleanup(engine.close)
        main, other = speaks.Responses(), speaks.Messages()
        servers = speaks.Server((429, {'Retry-After': '900'}, 'insufficient_quota')), speaks.Server(other.answer('Done.'))
        for server in servers:
            self.addCleanup(server.server.server_close)
            self.addCleanup(server.server.shutdown)
        self.openclaw('one/m', ['two/claude-sonnet-5-6'], providers={'one': {'api': 'openai-responses', 'baseUrl': servers[0].url + '/v1', 'apiKey': self.ref},
                                                                    'two': {'api': 'anthropic-messages', 'baseUrl': servers[1].url, 'apiKey': self.ref}})
        connect = lambda: sqlite3.connect(self.folder / 'x.sqlite', check_same_thread=False)  # noqa: E731
        with connect() as db:
            runtime_items.ensure(db)
        said = []
        app = types.SimpleNamespace(config={'own_loop': True, 'openclaw_workspace': str(self.folder), **self.config}, store=types.SimpleNamespace(connect=connect, slack_named_out=lambda r: r),
                                    action=lambda name, args: said.append((name, args)) or {})
        runs, job = runner.Runner(app, engine), uuid.uuid4().hex
        runs.handle({'action': 'start', 'job_id': job, 'message': 'Do it'})
        self.assertTrue(runs.runs[job].over.wait(20))
        self.assertEqual(runs.handle({'action': 'status', 'job_id': job})['status'], 'ok')
        self.assertEqual((servers[1].asked[0]['model'], servers[1].paths[0], main.api), ('claude-sonnet-5-6', '/v1/messages', 'responses'))


if __name__ == '__main__':
    unittest.main()
