"""Which model our own engine uses (machine/engine/route.py): every provider the app offers, with its key where OpenClaw keeps
it, and how a run goes on when its model gives no answer."""
import dataclasses
import datetime
import http.server
import io
import json
import sqlite3
import sys
import tempfile
import threading
import types
import unittest
import uuid
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import engine_program  # noqa: E402
from machine import chatgpt_plan, claude_plan  # noqa: E402
from machine.engine import host, kinds, runner  # noqa: E402
from machine.engine import route as routes  # noqa: E402
from machine.engine.route import after, route  # noqa: E402
from machine.engine.kinds import once  # noqa: E402
from machine.engine.tools import documents, policy  # noqa: E402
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
        self.config = {'openclaw_config': str(self.folder / 'openclaw.json'), 'openclaw_state': str(self.folder / 'state/openclaw.sqlite'),
                       'credential_broker_dir': str(self.folder / 'vault')}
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


class ThroughOpenClaw(Settings):
    """A ChatGPT sign-in OpenClaw keeps: it makes the call (openclaw-plugin/route/model-route.ts). Really through one: test_engine_through_openclaw.py."""

    def setUp(self):
        super().setUp()
        self.config.update(database=str(self.folder / 'events.sqlite'), own_loop_through_openclaw=True)
        routes._there.clear()
        self.asked, self.can = [], True
        test = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def do_GET(self):
                test.asked.append((self.path, self.headers.get('Authorization')))
                self.send_response(200 if test.can else 501)
                self.end_headers()
                self.wfile.write(b'{"ok": true}' if test.can else b'{}')
        server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        self.address = f'http://127.0.0.1:{server.server_port}/assistant/model'
        self.port = self.enterContext(mock.patch.object(routes.openclaw_gateway, 'port', return_value=server.server_port))  # never this computer's own Gateway
        self.enterContext(mock.patch.dict(routes.CHECKED, openclaw='a test'))
        self.openclaw('openai/gpt-6.1-sol', profiles={'a': ('openai', 'oauth')})

    def test_who_answers_for_others_is_never_on_a_plan(self):
        mine = {'mine': {'api': 'openai-completions', 'baseUrl': 'https://api.mistral.ai/v1', 'apiKey': self.ref, 'models': [{'id': 'big'}]}}
        keys = {'a': ('anthropic', 'api_key')}
        for fallbacks, found in ((), None), (('openai/gpt-6-luna',), None), (('mine/unknown-to-us', 'anthropic/claude-opus-5-6'), 'anthropic/claude-opus-5-6'):
            with self.subTest(fallbacks):
                self.openclaw('openai/gpt-6.2-sol', fallbacks, providers=mine, profiles=keys)
                self.assertEqual(routes.for_others(self.config), found)
        with mock.patch.object(routes.chat_model, 'claude_code', return_value=True):  # the owner's Claude plan is their own too
            self.assertIsNone(routes.for_others(self.config))

    def test_the_call_goes_through_it_and_no_token_does(self):
        way = route(self.config)
        self.assertEqual((way.base_url, way.kind(), way.api, way.provider, way.model), (self.address, 'openclaw', 'responses', 'openai', 'gpt-6.1-sol'))
        key = self.folder / 'model-route.key'
        self.assertEqual((way.key, key.stat().st_mode & 0o777), (key.read_text(), 0o600))
        self.assertNotIn('NEVER', repr(way))
        self.assertEqual(self.asked, [('/assistant/model/responses', 'Bearer ' + way.key)])
        self.assertEqual((route(self.config).key, len(self.asked)), (way.key, 1))  # the same key, and not asked each time

    def test_it_gets_pictures(self):
        """In the message that starts a run or a short call, and in what a tool gave back; the Spark models read words only."""
        way = route(self.config)
        self.assertEqual((routes.reads_pictures(self.config, way), documents.sees(self.config, way)), (True, True))
        self.assertEqual(once.way(self.config, 'openai/gpt-6-luna', 'low', images=[(b'', 'image/png')]).model, 'gpt-6-luna')
        self.assertFalse(routes.reads_pictures(self.config, dataclasses.replace(way, model='gpt-5.3-codex-spark')))

    def test_a_short_call_goes_through_it_with_its_level(self):
        """The small model is asked at `low` on a ChatGPT plan, and with OpenClaw lean no other way is left."""
        for lean in ({}, {'openclaw_off': 'lean'}):
            for level in ('off', 'low', 'high'):
                way = once.way({**self.config, **lean}, 'openai/gpt-6-luna', level)
                self.assertEqual((way.kind(), way.model, way.effort), ('openclaw', 'gpt-6-luna', 'none' if level == 'off' else level))

    def test_whose_runs_stay_openclaws(self):
        for change in ({'own_loop_through_openclaw': False}, {'own_loop_through_openclaw': None}):
            self.assertIsNone(route({**self.config, **change}))
        self.assertEqual(self.asked, [])
        self.can = False  # this OpenClaw can't do it, or no longer: then the next look decides, not the last one
        for _ in range(2):
            self.assertIsNone(route(self.config))
        self.assertEqual(len(self.asked), 2)
        self.can = True
        self.assertIsNotNone(route(self.config))
        self.assertIsNone(route(self.config, asked='max'))
        for profiles in ({}, {'a': ('anthropic', 'oauth')}):  # no such sign-in
            self.openclaw('openai/gpt-6.1-sol', profiles=profiles)
            self.assertIsNone(route(self.config))
        self.openclaw('openai/gpt-6.1-sol', profiles={'a': ('openai', 'oauth')})
        self.openclaw('openai/gpt-6.1-sol@work', profiles={'a': ('openai', 'oauth'), 'work': ('openai', 'oauth')})  # which of them, only OpenClaw can
        self.assertIsNone(route(self.config))
        self.openclaw('openai/gpt-6.1-sol', profiles={'a': ('openai', 'oauth')})
        self.port.return_value = 9  # it is down
        self.assertIsNone(route(self.config))

    def test_the_owners_own_sign_in_goes_first(self):
        self.plan(background=True, fresh=True)
        with mock.patch.dict(routes.CHECKED, chatgpt='a test'):
            found = route(self.config)
        self.assertEqual((found.kind(), self.asked), ('chatgpt', []))

    def both(self):
        """An OpenAI key beside that sign-in: what the owner chose answers, never the other one (config.json `openai_by`)."""
        self.openclaw('openai/gpt-6.1-sol', profiles={'openai:me@example.com': ('openai', 'oauth'), 'openai:key': ('openai', 'api_key')})
        self.enterContext(mock.patch.object(routes.openclaw_side, 'profile_routes', return_value=[['openai', 'api_key', 1], ['openai', 'oauth', 1]]))
        self.enterContext(mock.patch.object(routes.openclaw_side.Side, 'read_api_keys', return_value=[{'profile': 'openai:key', 'provider': 'openai', 'key': 'made-up'}]))

    def test_the_chosen_one_is_the_way_there(self):
        self.both()
        way = lambda by, model='openai/gpt-6.1-sol': routes.way_to({**self.config, **({'openai_by': by} if by else {})}, *model.split('/'))
        self.assertEqual([way(by).kind() for by in ('key', 'plan', None)], ['openai', 'openclaw', 'openclaw'])
        self.assertEqual((way('key').key, way('key').base_url), ('made-up', 'https://api.openai.com/v1'))
        self.plan(background=True, fresh=True)
        self.assertEqual([way(by).kind() for by in ('key', 'plan', None)], ['openai', 'chatgpt', 'chatgpt'])

    def test_the_other_one_never_stands_in(self):
        self.both()
        self.can = False  # OpenClaw can't pass the plan's question on now
        self.assertIsNone(routes.way_to({**self.config, 'openai_by': 'plan'}))
        with mock.patch.object(routes.openclaw_side.Side, 'read_api_keys', return_value=[]):
            self.assertIsNone(routes.way_to({**self.config, 'openai_by': 'key'}))

    def test_the_short_question_names_the_sign_in(self):
        self.both()
        from machine.engine import account
        asked = []

        def opener(said):
            def call(request, timeout):
                asked.append((request.full_url, json.loads(request.data)['model']))
                return io.BytesIO(said.encode())
            return call
        with mock.patch.object(account.own_chatgpt, 'status', return_value={}):
            chosen = {**self.config, 'openai_by': 'plan'}
            self.assertEqual(account.ask_plan(chosen, 'openai/gpt-6.1-sol', opener('event: response.output_text.delta\ndata: {}\n\n')), (True, None))
            self.assertEqual(account.ask_plan(chosen, 'openai/gpt-6.1-sol', opener('event: response.failed\ndata: usage limit reached'))[0], False)
            self.assertEqual(asked, [(self.address + '/responses', 'gpt-6.1-sol@openai:me@example.com')] * 2)
            self.can = False
            routes._there.clear()
            self.assertFalse(account.ask_by(self.config, 'openai/gpt-6.1-sol', 'plan')[0])  # not said by the key instead
        with mock.patch.object(account, 'ask_plan', side_effect=AssertionError), mock.patch.object(account.model_key, '_open', side_effect=OSError):
            self.assertFalse(account.ask_by(self.config, 'openai/gpt-6.1-sol', 'key')[0])


class Checked(Settings):
    ALL = {'openai': 'gpt-6-luna', 'anthropic': 'claude-opus-5-6', 'google': 'gemini-3-pro', 'mistral': 'mistral-large-latest', 'openrouter': 'x/y'}

    def test_each_has_the_day_and_outcome_of_its_real_check(self):
        for name, note in routes.CHECKED.items():
            with self.subTest(name=name):
                day, _, outcome = note.partition(': ')
                self.assertLessEqual(datetime.date.fromisoformat(day.partition(',')[0]), datetime.date.today())
                self.assertGreater(len(outcome), 20)

    def test_the_docs_name_them(self):
        told = (ROOT / 'docs/models.md').read_text().partition('## Which providers run in our own engine')[2].partition('\n## ')[0]
        for name in routes.CHECKED:
            provider, _, family = name.partition(' ')
            with self.subTest(name=name):
                self.assertIn(f'`{family}' if '-' in family else {'included': 'Included AI', 'azure': 'Azure', 'anthropic': 'Anthropic', 'chatgpt': 'Your ChatGPT plan', 'openclaw': 'A ChatGPT sign-in OpenClaw keeps'}[provider], told)

    def test_only_those_run_here(self):
        self.openclaw('openai/gpt-6-luna', profiles={p: (p, 'api_key') for p in self.ALL})
        self.assertEqual({p for p, model in self.ALL.items() if route(self.config, p, model)}, {'anthropic'})
        self.assertEqual({p for p, model in self.ALL.items() if routes.way_to(self.config, p, model)}, set(self.ALL))
        with mock.patch.dict(routes.CHECKED, {'mistral': 'a test'}):
            self.assertTrue(route(self.config, 'mistral', 'mistral-large-latest'))
        with mock.patch.dict(routes.CHECKED, clear=True):
            self.assertEqual([p for p, model in self.ALL.items() if route(self.config, p, model)], [])

    def test_one_family_of_a_providers_models(self):
        """OpenRouter has the models of many makers, and Gemini's own differ: each is on the list by itself."""
        self.openclaw('openai/gpt-6-luna', profiles={p: (p, 'api_key') for p in self.ALL})
        runs = lambda provider, model: bool(route(self.config, provider, model))
        self.assertEqual([runs('google', m) for m in ('gemini-3.8-flash', 'gemini-3.5-flash-lite', 'gemini-3.1-pro-preview', 'gemini-2.5-flash')], [True, True, False, False])
        self.assertEqual([runs('openrouter', m) for m in ('nvidia/nemotron-3-ultra-550b-a55b:free', 'nvidia/nemotron-3-ultra-550b-a55b', 'z-ai/glm-5.3:free', 'anthropic/claude-opus-5-6')], [True, True, False, False])
        self.openclaw('openrouter/nvidia/nemotron-3-ultra-550b-a55b', providers={'openrouter': {'api': 'openai-completions', 'baseUrl': 'https://x.example/v1', 'apiKey': self.ref}})
        self.assertIsNone(route(self.config))  # the same name at another address

    def test_the_owners_own_addresses(self):
        """Included AI and Azure run here. Any other address stays with OpenClaw, also under a name we know."""
        for name, api, address, runs in [
                ('included', 'openai-responses', 'https://ai.example/v1', True), ('included', 'openai-completions', 'https://ai.example/v1', False),
                ('mine', 'azure-openai-responses', 'https://mine.openai.azure.com/openai/v1', True), ('mine', 'openai-completions', 'https://mine.openai.azure.com/openai/v1', False),
                ('mine', 'openai-responses', 'https://openai.azure.com.example/v1', False), ('mine', 'openai-responses', 'https://x.example/v1', False),
                ('openai', 'openai-responses', 'https://x.example/v1', False), ('anthropic', 'anthropic-messages', 'https://x.example', False), ('ollama', 'ollama', 'http://127.0.0.1:11434', False)]:
            with self.subTest(name=name, api=api, address=address):
                self.openclaw(name + '/m', providers={name: {'api': api, 'baseUrl': address, 'apiKey': self.ref}})
                self.assertTrue(routes.way_to(self.config))
                self.assertEqual(bool(route(self.config)), runs)

    def test_a_chatgpt_plan_only_over_their_own_sign_in_here(self):
        self.openclaw('openai/gpt-6.1-sol')
        self.assertIsNone(route(self.config))  # a sign-in in OpenClaw is no way for us
        self.openclaw('openai/gpt-6.1-sol')
        self.plan(background=True, fresh=True)
        self.assertEqual(route(self.config).api, 'chatgpt')

    def test_a_run_never_goes_on_with_another(self):
        self.openclaw('anthropic/claude-haiku-5-5', ['openai/gpt-6-luna', 'google/gemini-3.8-flash'], profiles={p: (p, 'api_key') for p in self.ALL})
        self.assertEqual(after(self.config, [route(self.config)], 'usage_limited').provider, 'google')

    def test_whether_openclaw_has_a_fallback_that_does_not_run_here(self):
        for fallbacks, there in [([], False), (['google/gemini-3.8-flash'], False), (['google/gemini-3.8-flash', 'openai/gpt-6-luna'], True), (['claude-cli/claude-opus-5-6'], True)]:
            with self.subTest(fallbacks=fallbacks):
                self.openclaw('included/m', fallbacks, profiles={p: (p, 'api_key') for p in self.ALL})
                self.assertEqual([routes.more_there(self.config, background) for background in (True, False)], [there, there])

    def test_only_included_ai_hears_what_a_call_is_for(self):
        plain = routes.Route('https://cloud.example/ai/v1', 'k', 'm', 'included', headers={'a': 'b'})
        self.assertEqual(plain.for_work('review').headers, {'a': 'b', 'X-Machine-Purpose': 'review'})
        self.assertEqual(plain.headers, {'a': 'b'})  # the runner compares it as it was
        for word in (None, '', 'Review', 'two words', 'a\nb', 'x' * 31, 7):
            self.assertIs(plain.for_work(word), plain)
        others = [routes.Route(address, 'k', 'm', name, api=api) for name, (api, address, _) in routes.PROVIDERS.items()]
        for other in (*others, routes.Route('https://x.openai.azure.com/openai/v1', 'k', 'm', 'azure'), routes.Route('https://mine.example/v1', 'k', 'm', 'mine'),
                      routes.Route('https://chatgpt.com/x', 'k', 'm', 'openai', api='chatgpt')):
            self.assertIs(other.for_work('review'), other)

    def test_every_kind_of_run_has_its_word(self):
        """From here, or of a to-do's run from the app: by the names of the table of what each kind may do (tools/policy.py)."""
        self.assertEqual({*runner.WORK, 'preparation'}, set(policy.RULES))
        self.assertLessEqual({name for name, kind in kinds.KINDS.items() if kind.session}, {*runner.WORK, 'preparation'})

    def test_who_looks_on_the_web(self):
        self.openclaw('openai/gpt-6-luna', profiles={p: (p, 'api_key') for p in self.ALL})
        self.assertEqual({p for p, model in self.ALL.items() if routes.way_to(self.config, p, model).searches()}, {'anthropic'})


class Open(Settings):
    """As when every way had been checked: what each of them is."""
    def setUp(self):
        super().setUp()
        self.enterContext(mock.patch.object(routes.Route, 'kind', lambda way: 'anthropic'))


class Route(Open):
    def test_the_providers_of_the_setup_page(self):
        for ref, api, address in [('openai/gpt-6-luna', 'responses', 'https://api.openai.com/v1'), ('anthropic/claude-sonnet-5-6', 'messages', 'https://api.anthropic.com/v1'),
                                  ('google/gemini-3-pro', 'gemini', 'https://generativelanguage.googleapis.com/v1beta/openai'), ('openrouter/anthropic/claude-opus-5-6', 'openrouter', 'https://openrouter.ai/api/v1')]:
            with self.subTest(ref=ref):
                provider, _, model = ref.partition('/')
                self.openclaw(ref, profiles={provider + ':key': (provider, 'api_key')})
                way = route(self.config)
                self.assertEqual((way.api, way.base_url, way.model, way.key), (api, address, model, KEY + provider))
                self.assertNotIn(KEY, repr(way))

    def test_two_keys_for_one_provider_are_left_to_openclaw(self):
        self.openclaw('openai/gpt-6-luna@work', profiles={'home': ('openai', 'api_key'), 'work': ('openai', 'api_key')})
        keys = [{'profile': name, 'provider': 'openai', 'key': KEY + name} for name in ('home', 'work')]
        with mock.patch.object(routes.openclaw_side.Side, 'read_api_keys', return_value=keys):
            self.assertIsNone(route(self.config))
        with mock.patch.object(routes.openclaw_side.Side, 'read_api_keys', return_value=keys[1:]):
            self.assertEqual(route(self.config).key, KEY + 'work')

    def test_no_way_around_a_sign_in(self):
        self.enterContext(mock.patch.object(routes.claude_program, 'program', return_value=None))  # also where this computer has one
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

    def test_the_plan_thinks_as_much_as_in_openclaw(self):
        self.plan(background=True, fresh=True)

        def effort(**defaults):
            self.openclaw('openai/gpt-6.2-sol')
            path = self.folder / 'openclaw.json'
            found = json.loads(path.read_text())
            found['agents']['defaults'].update(defaults)
            path.write_text(json.dumps(found))
            way = routes.signed_in(self.config, 'gpt-6.2-sol', True)
            return way and way.told()['effort']
        self.assertEqual(effort(thinkingDefault='low'), 'low')
        self.assertEqual(effort(), 'medium')  # OpenClaw's own default
        self.assertEqual(effort(thinkingDefault='low', models={'openai/gpt-6.2-sol': {'params': {'thinking': 'high'}}}), 'high')
        self.assertEqual(effort(thinkingDefault='off'), 'none')
        self.assertIsNone(effort(thinkingDefault='max'))  # which effort that is depends on the model: OpenClaw knows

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

    def test_another_main_model_counts_from_the_next_start(self):
        """Included AI used up until the 1st, and the owner's own AI takes over: no restart, and what runs keeps its route."""
        providers = {'included': {'api': 'openai-responses', 'baseUrl': 'https://x.example/v1', 'apiKey': self.ref}}
        profiles, name = {'a': ('anthropic', 'api_key')}, lambda way: way and f'{way.provider}/{way.model}'
        self.openclaw('included/gpt-6-luna', providers=providers, profiles=profiles)
        going = route(self.config)
        self.openclaw('anthropic/claude-haiku-5-5', providers=providers, profiles=profiles)
        self.assertEqual((name(route(self.config)), name(going), going.key), ('anthropic/claude-haiku-5-5', 'included/gpt-6-luna', 'file-key'))
        self.openclaw('openai/gpt-6.1-sol', providers=providers, profiles={'b': ('openai', 'oauth')})
        self.assertIsNone(route(self.config))  # a ChatGPT sign-in OpenClaw keeps: its runs are OpenClaw's
        self.openclaw('included/gpt-6-luna', providers=providers, profiles=profiles)
        self.assertEqual(name(route(self.config)), 'included/gpt-6-luna')

    def test_a_key_whose_data_is_not_kept_goes_on_with_the_model_before(self):
        self.addCleanup(claude_plan.reset)
        self.openclaw('anthropic/claude-opus-5-6', ['openai/gpt-6.1-sol'], profiles={'a': ('anthropic', 'api_key')})
        first = route(self.config)
        self.assertIsNone(after(self.config, [first], 'provider_error'))
        self.assertEqual(route(self.config).model, 'claude-opus-5-6')
        second = after(self.config, [first], 'no_model')
        self.assertEqual((second.provider, second.model, second.key), ('anthropic', 'claude-opus-5-5', first.key))
        self.assertEqual(route(self.config).model, 'claude-opus-5-5')  # what starts next too
        self.assertIsNone(after(self.config, [first, second], 'no_model'))  # nothing below it on a key
        self.assertEqual(claude_plan.there(self.config, 'claude-opus-5-6', 'another-key'), 'claude-opus-5-6')
        self.assertEqual(claude_plan.there(self.config, 'claude-opus-5-6'), 'claude-opus-5-6')  # nor does it say anything of a plan

    def test_after_the_chatgpt_plan(self):
        self.openclaw('openai/gpt-6.1-sol', ['anthropic/claude-haiku-5-5'], profiles={'a': ('anthropic', 'api_key')})
        own = self.plan(background=True, fresh=True)
        first = route(self.config)
        fresh = after(self.config, [first], 'auth_failed')
        self.assertEqual((fresh.api, fresh.key), ('chatgpt', 'fresh'))
        self.assertEqual(after(self.config, [first, fresh], 'auth_failed').provider, 'anthropic')  # once
        self.assertEqual(after(self.config, [first], 'not_eligible').provider, 'anthropic')
        self.assertEqual(own.turned_down, ['client'])

    def test_a_run_on_a_model_the_plan_lacks_goes_on_with_one_it_has(self):
        self.openclaw('openai/gpt-6.2-sol', ['anthropic/claude-haiku-5-5'], profiles={'a': ('anthropic', 'api_key')})
        self.plan(background=True, fresh=True)
        chatgpt_plan.forget()
        self.addCleanup(chatgpt_plan.forget)
        there = route(self.config)
        self.assertEqual(after(self.config, [there], 'no_model').provider, 'anthropic')  # OpenClaw is here: its own fallbacks, as before
        chatgpt_plan.forget()
        config = {**self.config, 'openclaw_off': 'never'}
        tried = [route(config)]
        with self.assertLogs('personal-assistant', 'INFO') as logs:
            stands_in = after(config, tried, 'provider_error')  # no room for it: this run goes on with the other Sol, the next starts as chosen
        self.assertEqual((stands_in.api, stands_in.model, route(config).model), ('chatgpt', 'gpt-6.1-sol', 'gpt-6.2-sol'))
        self.assertIn('busy=gpt-6.2-sol model=gpt-6.1-sol', logs.output[0])
        for error in ('provider_error', 'no_model'):  # never further down
            self.assertNotEqual(getattr(after(config, [*tried, stands_in], error), 'api', None), 'chatgpt')
        chatgpt_plan.forget()
        for name in ('gpt-6.1-sol', 'gpt-6-luna'):
            tried.append(after(config, tried, 'no_model'))
            self.assertEqual((tried[-1].api, tried[-1].model), ('chatgpt', name))
        self.assertEqual(route(config).model, 'gpt-6-luna')  # the next run starts on it
        self.assertNotEqual(getattr(after(config, tried, 'no_model'), 'api', None), 'chatgpt')  # none is left


class Whole(Open):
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
            db.execute('CREATE TABLE chat_stops(job_id)')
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
