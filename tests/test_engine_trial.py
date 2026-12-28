"""A provider none of us tested proves itself on the owner's Machine (machine/engine/trial.py): our engine against servers that
behave as their documentation says, or go wrong in the ways such servers do. Scripted: no real provider is called."""
import base64
import http.server
import json
import re
import sys
import threading
import time
import unittest
import zlib
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import engine_program  # noqa: E402
from machine import openclaw_switch  # noqa: E402
from machine.engine import account, host, route as routes, trial, trial_price  # noqa: E402
from machine.engine.kinds import once  # noqa: E402
from test_engine_route import Settings  # noqa: E402

# developers.openai.com/api/reference/resources/responses/methods/create, read on 2026-12-24
OPENAI = {'access_programs', 'background', 'background_options', 'context_management', 'conversation', 'image', 'include', 'input', 'instructions', 'max_output_tokens', 'max_tool_calls',
          'metadata', 'model', 'moderation', 'parallel_tool_calls', 'previous_response_id', 'prompt', 'prompt_cache_key', 'prompt_cache_options', 'prompt_cache_retention', 'reasoning',
          'safety_identifier', 'service_tier', 'storage_routing', 'store', 'stream', 'stream_options', 'temperature', 'text', 'tool_choice', 'tools', 'top_logprobs', 'top_p', 'truncation', 'user'}


class Server(http.server.ThreadingHTTPServer):
    """A model behind an address. keeps: how much of a text it reads (characters, from the end). tools: whether it uses them."""
    daemon_threads = True

    def __init__(self, speaks, keeps=None, tools=True, sees=True, streams=True, key='', pages=None):
        super().__init__(('127.0.0.1', 0), Handler)
        self.speaks, self.keeps, self.tools, self.sees, self.streams, self.key, self.pages, self.asked, self.wrong = speaks, keeps, tools, sees, streams, key, pages or {}, [], []
        threading.Thread(target=self.serve_forever, daemon=True).start()
        self.at = f'http://127.0.0.1:{self.server_address[1]}'

    def reply(self, said, given, pictures, searches):
        """What the model answers: (text, calls)."""
        said = said[-self.keeps:] if self.keeps else said
        if 'Look up mail' in said:
            if not self.tools:
                return 'Robin wants 12 chairs at 14:30.', []
            if len(given) < 2:
                return '', [('call_1', 'mail', {'about': 'chairs'}), ('call_2', 'events', {'about': 'Robin'})]
            return f"Robin wants {re.search(r'price of (.+?) chairs', given[0])[1]} chairs and visits at {re.search(r'at (.+?)[.]$', given[1])[1]}.", []
        if 'code word' in said:
            found = re.search(r'KITE-\d+', said)
            return found[0] if found else 'There is no code word.', []
        if 'Which color' in said:
            return color(pictures[0]) if self.sees and pictures else 'Red, I think.', []
        if searches:
            return 'It was finished in 1889: https://example.org/tower', []
        return 'OK, fine.', []


def color(address):
    data = base64.b64decode(address.partition(',')[2] or address)
    at = data.index(b'IDAT')
    row = zlib.decompress(data[at + 4:at + 4 + int.from_bytes(data[at - 4:at])])
    return {(220, 0, 0): 'Red', (0, 150, 0): 'green.', (0, 0, 220): 'blue', (250, 220, 0): 'Yellow'}[tuple(row[1:4])]


class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def say(self, status, body, kind='application/json'):
        body = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(status)
        self.send_header('Content-Type', kind)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        self.page(None)

    def page(self, body):
        found = self.server.pages.get(self.path)
        self.say(200 if found else 404, found or {'error': 'not here'})

    def do_POST(self):
        s, body = self.server, json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        if self.path in s.pages:
            return self.page(body)
        s.asked.append(body)
        if s.key and self.headers['Authorization'] != 'Bearer ' + s.key:
            return self.say(401, {'error': {'code': 'invalid_api_key', 'message': 'no'}})
        wrong, lines = getattr(self, 'as_' + s.speaks)(body)
        if wrong:
            s.wrong.append(wrong)
            return self.say(400, {'error': {'type': 'invalid_request_error', 'message': wrong}})
        return self.say(200, lines, 'text/event-stream')

    def pieces(self, text):
        return [text[:4], text[4:]] if self.server.streams else [text]

    def as_responses(self, body):
        """OpenAI's Responses API, which refuses what it doesn't document."""
        items = body['input']
        calls, given = ([i for i in items if i['type'] == kind] for kind in ('function_call', 'function_call_output'))
        for bad, why in ((set(body) - OPENAI, 'unknown parameter'), (self.path != '/v1/responses', 'path'), (body.get('store') is not False, 'store'),
                         ({i['type'] for i in items} - {'message', 'function_call', 'function_call_output', 'reasoning'}, 'input type'),
                         ([c['call_id'] for c in calls] != [g['call_id'] for g in given], 'No tool output found for function call'),
                         (any(set(t) - {'type', 'name', 'description', 'parameters', 'strict'} for t in body.get('tools') or ()), 'tool'),
                         (not 16 <= body['max_output_tokens'], 'max_output_tokens'), (len(body.get('prompt_cache_key') or '') > 64, 'prompt_cache_key'),
                         (body.get('reasoning', {}).get('effort') not in (None, 'none', 'minimal', 'low', 'medium', 'high', 'xhigh', 'max'), 'effort')):
            if bad:
                return why, b''
        content = [part for i in items if i['type'] == 'message' and i['role'] == 'user' for part in i['content']]
        text, made = self.server.reply(''.join(p.get('text', '') for p in content), [g['output'] for g in given], [p['image_url'] for p in content if p['type'] == 'input_image'],
                                       {'type': 'web_search'} in (body.get('tools') or ()))
        out = [{'type': 'response.created', 'response': {'status': 'in_progress', 'output': []}}]
        for n, (call, name, arguments) in enumerate(made):
            item = {'type': 'function_call', 'id': 'fc_' + call, 'call_id': call, 'name': name, 'status': 'completed'}
            out += [{'type': 'response.output_item.added', 'output_index': n, 'item': {**item, 'arguments': '', 'status': 'in_progress'}},
                    {'type': 'response.function_call_arguments.delta', 'output_index': n, 'delta': json.dumps(arguments)},
                    {'type': 'response.output_item.done', 'output_index': n, 'item': {**item, 'arguments': json.dumps(arguments)}}]
        if text:
            out += [{'type': 'response.output_text.delta', 'delta': piece} for piece in self.pieces(text)]
            out.append({'type': 'response.output_item.done', 'item': {'type': 'message', 'id': 'msg_1', 'role': 'assistant', 'status': 'completed', 'content': [
                {'type': 'output_text', 'text': text, 'annotations': []}]}})
        out.append({'type': 'response.completed', 'response': {'status': 'completed', 'usage': {'input_tokens': 50, 'input_tokens_details': {'cached_tokens': 0}, 'output_tokens': 9}}})
        return '', b''.join(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode() for e in out)

    def read(self, body):
        """(what the person said, tool answers, pictures) of a chat, in either chat format."""
        said, given, pictures = '', [], []
        for m in body['messages']:
            if m['role'] == 'tool':
                given.append(m['content'])
            elif m['role'] == 'user':
                parts = m['content'] if isinstance(m['content'], list) else [{'type': 'text', 'text': m['content']}]
                said += ''.join(p.get('text', '') for p in parts)
                pictures += [p['image_url']['url'] for p in parts if p['type'] == 'image_url'] + (m.get('images') or [])
        return said, given, pictures

    def as_chat(self, body):
        text, made = self.server.reply(*self.read(body), False)
        deltas = [{'content': piece} for piece in self.pieces(text)] if text else []
        deltas += [{'tool_calls': [{'index': n, 'id': c, 'type': 'function', 'function': {'name': name, 'arguments': json.dumps(a)}}]} for n, (c, name, a) in enumerate(made)]
        out = [{'choices': [{'index': 0, 'delta': d}]} for d in deltas]
        out += [{'choices': [{'index': 0, 'delta': {}, 'finish_reason': 'tool_calls' if made else 'stop'}]}, {'choices': [], 'usage': {'prompt_tokens': 50, 'completion_tokens': 9}}]
        return '' if self.path == '/v1/chat/completions' else 'path', b''.join(b'data: ' + json.dumps(e).encode() + b'\n\n' for e in out) + b'data: [DONE]\n\n'

    def as_ollama(self, body):
        """docs/api.md and server/routes.go: what doesn't fit num_ctx is an error with truncate off; a level for a model that can't think is refused."""
        if self.path == '/v1/chat/completions':
            return self.as_chat(body)
        can = self.server.pages['/api/show']['capabilities']
        if body.get('think') and 'thinking' not in can:
            return 'does not support thinking', b''
        self.server.keeps = body['options']['num_ctx'] * 4
        text, made = self.server.reply(*self.read(body), False)
        out = [{'message': {'role': 'assistant', 'content': piece}, 'done': False} for piece in self.pieces(text)]
        if made:
            out.append({'message': {'role': 'assistant', 'content': '', 'tool_calls': [{'id': c, 'function': {'name': name, 'arguments': a}} for c, name, a in made]}, 'done': False})
        out.append({'message': {'role': 'assistant', 'content': ''}, 'done': True, 'done_reason': 'stop', 'prompt_eval_count': 50, 'eval_count': 9})
        return '' if self.path == '/api/chat' else 'path', b''.join(json.dumps(e).encode() + b'\n' for e in out)


def models(name='m', **more):
    return {'/v1/models': {'object': 'list', 'data': [{'id': 'other', 'max_model_len': 1}, {'id': name, **more}]}}


def shown(tokens=131_072, can=('completion', 'tools')):
    return {'/api/version': {'version': '1.0.0'}, '/api/show': {'capabilities': list(can), 'model_info': {'general.architecture': 'x', 'x.context_length': tokens}}}


@unittest.skipUnless(engine_program.built(), 'no engine here')
class Trials(Settings):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.engine = host.Host([engine_program.built()])
        cls.addClassCleanup(cls.engine.close)

    def setUp(self):
        super().setUp()
        self.config['database'] = str(self.folder / 'events.sqlite')

    def server(self, speaks='chat', **more):
        server = Server(speaks, **more)
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        return server

    def own(self, server, api='openai-completions', path='/v1', entry=None, **model):
        """The owner's own address in openclaw.json, as the main model."""
        self.openclaw('mine/m', providers={'mine': {'api': api, 'baseUrl': server.at + path, 'models': [{'id': 'm', **model}], **(entry or {})}})
        return routes.untried(self.config, 'mine', 'm')

    def tried(self, way):
        return trial.run(self.config, way, self.engine)

    def test_an_address_of_the_owners_own_runs_here_once_it_proved_itself(self):
        server = self.server(pages=models(max_model_len=64_000))
        way = self.own(server)
        self.assertIsNone(routes.route(self.config))
        self.assertIsNone(self.tried(way))
        found = routes.route(self.config)
        self.assertEqual((found.base_url, found.window, found.api), (server.at + '/v1', 64_000, 'completions'))
        self.assertIsNone(routes.untried(self.config, 'mine', 'm'))
        self.assertEqual((self.folder / trial.FILE).stat().st_mode & 0o777, 0o600)
        self.assertNotIn('127.0.0.1', (self.folder / trial.FILE).read_text())
        self.assertEqual(once.run(self.config, 'Hello', engine=self.engine), 'OK, fine.')
        self.assertEqual(server.asked[-1]['max_tokens'], 16_000)  # its answer fits beside what it read
        self.own(server, entry={'baseUrl': server.at + '/v1/'})
        self.assertIsNone(routes.route(self.config))  # another address proves itself again

    def test_how_much_it_takes_is_read_from_its_server(self):
        lm = {'/api/v1/models': {'models': [{'key': 'm', 'max_context_length': 262_144, 'loaded_instances': [{'id': 'm', 'config': {'context_length': 40_000}}]}]}}
        for name, pages, set_, expected in (
                ('vLLM', models(max_model_len=64_000), {}, 64_000), ('llama.cpp', {**models(meta={'n_ctx_train': 131_072}), '/props': {'default_generation_settings': {'n_ctx': 48_000}}}, {}, 48_000),
                ('LM Studio', {**models(), **lm}, {}, 40_000), ('a list like OpenRouter\'s', models(context_length=90_000), {}, 90_000), ('a very large one', models(context_length=1_000_000), {}, routes.WINDOW), ('nobody says', models(), {}, 'size'),
                ('the owner says', models(), {'contextWindow': 50_000}, 50_000), ('the owner wants less', models(max_model_len=64_000), {'contextWindow': 33_000}, 33_000),
                ('the owner hopes for more', models(max_model_len=64_000), {'contextWindow': 200_000}, 64_000), ('too little', models(max_model_len=8_192), {}, 'small')):
            with self.subTest(name):
                failed = self.tried(self.own(self.server(pages=pages), **set_))
                self.assertEqual(failed or routes.route(self.config).window, expected)

    def test_what_goes_wrong_is_said_and_nothing_runs_here(self):
        for name, more, model, expected in (
                ('uses no tools', {'tools': False}, {}, 'tools'), ('drops the start of a long text', {'keeps': 16_000}, {'contextWindow': 128_000}, 'forgets'),
                ('reads no pictures', {'sees': False}, {'input': ['text', 'image']}, 'picture'), ('refuses the key', {'key': 'another'}, {}, 'auth_failed'),
                ('says all at once', {'streams': False}, {}, 'stream')):
            with self.subTest(name):
                way = self.own(self.server(pages=models(**({} if model.get('contextWindow') else {'max_model_len': 64_000})), **more), **model)
                self.assertEqual(self.tried(way), expected)
                self.assertIn(expected, trial.WHY)
                self.assertIsNone(routes.route(self.config))

    def test_a_picture_is_shown_only_to_a_model_that_is_set_up_to_read_them(self):
        for given, shown_ in ((['text', 'image'], True), (['text'], False)):
            server = self.server(pages=models(max_model_len=64_000))
            self.assertIsNone(self.tried(self.own(server, input=given)))
            self.assertEqual('image_url' in json.dumps(server.asked), shown_)

    def test_ollama(self):
        for name, pages, model, path, api, expected in (
                ('its own way', shown(), {}, '', 'ollama', trial.AT_HOME), ('its address for OpenAI\'s format, which can\'t say how much', shown(), {}, '/v1', 'openai-completions', trial.AT_HOME),
                ('more, set by the owner', shown(), {'contextWindow': 64_000}, '/v1', 'openai-completions', 64_000), ('more than the model has', shown(40_000), {'contextWindow': 64_000}, '', 'ollama', 40_000),
                ('a small model', shown(8_192), {}, '', 'ollama', 'small'), ('no tools', shown(can=['completion']), {}, '', 'ollama', 'no_tools'),
                ('told to think, but it can\'t', shown(), {'reasoning': True}, '', 'ollama', trial.AT_HOME)):
            with self.subTest(name):
                server = self.server('ollama', pages=pages)
                failed = self.tried(self.own(server, api, path, **model))
                self.assertEqual(server.wrong, [])
                self.assertEqual(failed or routes.route(self.config).window, expected)
                if not failed:
                    self.assertEqual({(b['options']['num_ctx'], b['think']) for b in server.asked}, {(expected, False)})

    def test_an_openai_key(self):
        """OpenAI's own address is a stand-in here, that refuses what OpenAI doesn't document."""
        server = self.server('responses', key='sk-fake-' + 'k' * 24 + 'openai')
        self.openclaw('openai/gpt-6-luna', profiles={'openai': ('openai', 'api_key')})
        with mock.patch.dict(routes.PROVIDERS, openai=('responses', server.at + '/v1', ('OPENAI_API_KEY',))), mock.patch.object(trial, 'WEB', '127.0.0.1'):
            self.assertIsNone(routes.route(self.config))
            self.assertIsNone(self.tried(routes.untried(self.config, 'openai', 'gpt-6-luna')))
            self.assertEqual(server.wrong, [])
            way = routes.route(self.config)
            self.assertEqual((way.kind(), way.searches(), way.window), ('openai', True, routes.WINDOW))
            self.assertIn('input_image', json.dumps(server.asked))
            self.assertNotIn('code word', json.dumps(server.asked))  # it is known how much it takes, and it is paid for
            self.assertEqual(once.run(self.config, 'Hello', engine=self.engine), 'OK, fine.')
            self.assertEqual(server.wrong, [])

    def test_by_itself_it_stays_under_its_limit(self):
        server = self.server('responses', key='sk-fake-' + 'k' * 24 + 'openai')
        for model, looker in (('gpt-6-astra', 'gpt-6-luna'), ('gpt-6.2-sol', 'gpt-6.2-sol')):  # a look on Astra alone is more than the limit
            self.openclaw('openai/' + model, profiles={'openai': ('openai', 'api_key')})
            with mock.patch.dict(routes.PROVIDERS, openai=('responses', server.at + '/v1', ('OPENAI_API_KEY',))), mock.patch.object(trial, 'WEB', '127.0.0.1'):
                way = routes.untried(self.config, 'openai', model)
                purses, purse = [], trial_price.Purse
                with mock.patch.object(trial_price, 'Purse', side_effect=lambda *a: purses.append(purse(*a)) or purses[-1]):
                    self.assertIsNone(trial.run(self.config, way, self.engine, by_itself=True))
                self.assertGreaterEqual(min(p.left for p in purses if p.rate), 0)  # one purse for the whole trial, the small model's look too
                self.assertEqual(sum(p.rate is not None for p in purses), 1)
                self.assertEqual(trial.row(self.config, way).get('looked_with'), None if looker == model else looker)  # on their own key: the server refuses any other
                self.assertEqual((routes.route(self.config).searches(), trial.row(self.config, way).get('skipped')), (True, None))
                self.assertEqual({body['model'] for body in server.asked if {'type': 'web_search'} in (body.get('tools') or ())}, {looker})
                server.asked.clear()
                self.assertIsNone(self.tried(way))  # the owner's press: all of it, on this model
                self.assertIn(model, {body['model'] for body in server.asked if {'type': 'web_search'} in (body.get('tools') or ())})
                server.asked.clear()
        long = lambda server: max((len(re.findall('Item', json.dumps(a))) for a in server.asked), default=0) * 18  # noqa: E731
        for name, pages, cost, expected in (('runs here', models(max_model_len=64_000), None, 16_000), ('a gateway that says no price', models(context_length=64_000), None, 8_000),
                                            ('a cheap one', models(context_length=64_000), {'input': 0.3, 'output': 1.2}, 16_000)):
            with self.subTest(name):
                server = self.server(pages=pages)
                self.assertIsNone(trial.run(self.config, self.own(server, **({'cost': cost} if cost else {})), self.engine, by_itself=True))
                self.assertAlmostEqual(long(server), expected, delta=20)
        way = self.own(self.server(pages=models(context_length=64_000)), cost={'input': 30, 'output': 180})
        self.assertEqual(trial.run(self.config, way, self.engine, by_itself=True), 'dear')

    def test_a_look_that_did_not_fit_is_taken_from_another_model_of_theirs(self):
        """2026-12-28: an OpenAI key starts on Astra, whose trial passed without the look, so its to-dos stayed with OpenClaw for good."""
        server = self.server('responses', key='sk-fake-' + 'k' * 24 + 'openai')
        self.openclaw('openai/gpt-6-astra', profiles={'openai': ('openai', 'api_key')})
        with mock.patch.dict(routes.PROVIDERS, openai=('responses', server.at + '/v1', ('OPENAI_API_KEY',))), mock.patch.object(trial, 'WEB', '127.0.0.1'):
            astra, sol = (routes.untried(self.config, 'openai', model) for model in ('gpt-6-astra', 'gpt-6.2-sol'))
            for row, there in (({'skipped': ['search']}, True), ({}, False)):  # one that tried and couldn't, can't
                trial.keep(self.config, astra, {'ok': True, 'passed': ['pictures'], **row})
                trial.keep(self.config, sol, {'ok': True, 'passed': []})
                self.assertFalse(routes.route(self.config).searches())
                trial.keep(self.config, sol, {'ok': True, 'passed': ['search']})
                self.assertEqual(routes.route(self.config).searches(), there)
                self.assertEqual(trial.looked_beside(self.config, astra), 'gpt-6.2-sol')

    def test_the_purse(self):
        for rate in ((10e-6, 50e-6), (5e-6, 30e-6), (1e-7, 5e-7)):  # the most every call could cost, all of them after each other
            purse = trial_price.Purse(rate)
            spent, keep = 0, (1_200, 600)
            for tokens, rounds in ((700, 3), (None, 1), (1_200, 1), (1_200, 1)):
                tokens = tokens or purse.text(16_000, keep)
                most = purse.answer(tokens, rounds)
                purse.used(tokens * rounds, most * rounds)
                spent += (tokens * rate[0] + most * rate[1]) * rounds if most else 0
                self.assertLessEqual(spent, trial_price.LIMIT + 1e-9)
        self.assertEqual(trial_price.Purse().answer(10 ** 9), trial_price.MOST)
        price = {'data': [{'id': 'm', 'context_length': 64_000, 'pricing': {'prompt': '0.000002', 'completion': '0.00001'}}]}
        way = self.own(self.server(pages={'/v1/models': price}))
        rate = trial_price.rate(way, trial.server(way), {}, True)
        self.assertAlmostEqual(rate[0] * 1e6, 2)
        self.assertAlmostEqual(rate[1] * 1e6, 10)

    def test_a_trial_that_failed_for_now_is_no_verdict(self):
        way = self.own(self.server(pages=models(max_model_len=64_000)))
        self.assertIsNone(self.tried(way))
        with mock.patch.object(trial, '_tools', side_effect=trial.Failed('usage_limited')):
            self.assertEqual(self.tried(way), 'usage_limited')
        with mock.patch.object(trial, '_tools', side_effect=trial.Failed('tools')):
            self.assertEqual(self.tried(way), 'tools')
        self.assertTrue(routes.route(self.config))  # it passed before: one bad day doesn't take it away

    def test_a_newly_chosen_model_is_tried_by_the_ais_own_check(self):
        for keeps, expected in ((None, (True, None)), (16_000, (False, trial.WHY['forgets']))):
            self.own(self.server(pages=models(), keeps=keeps), contextWindow=64_000)
            with mock.patch.object(host, 'of', return_value=self.engine):
                self.assertEqual(account.check(self.config), expected)

    def test_openclaw_goes_off_only_after_it(self):
        self.config['own_loop'] = True
        for keeps, expected in ((None, []), (16_000, [f"mine/m didn’t pass the short trial that The Machine’s own engine does first. {trial.WHY['forgets']}"])):
            self.own(self.server(pages=models(), keeps=keeps), contextWindow=64_000)
            self.assertIn('hasn’t tried mine/m yet', ' '.join(openclaw_switch.engine(self.config)))
            self.assertNotIn('mine/m', ' '.join(openclaw_switch.engine(self.config, untried=False)))
            self.assertEqual(openclaw_switch.proves(self.config, self.engine), expected)
            self.assertEqual('mine/m' in ' '.join(openclaw_switch.engine(self.config)), bool(expected))

    def test_a_key_that_was_only_typed(self):
        """The screen where an AI is chosen asks before anything is saved: nothing of the key stays, and the pass counts once it is."""
        server = self.server('responses', key='sk-typed-0123456789')
        self.openclaw('')
        with mock.patch.dict(routes.PROVIDERS, openai=('responses', server.at + '/v1', ('OPENAI_API_KEY',))), self.assertLogs(level='INFO') as logs:
            ask = lambda key, ref='openai/gpt-6-luna', entry=None: trial.check(self.config, ref, entry, key, engine=self.engine)  # noqa: E731
            self.assertEqual(ask('sk-typed-wrong'), {'ok': False, 'code': 'auth_failed', 'tools': False})
            self.assertEqual(ask('sk-typed-0123456789'), {'ok': True, 'code': None, 'tools': True})
            self.assertNotIn('sk-typed', (self.folder / trial.FILE).read_text() + ' '.join(logs.output))
            self.openclaw('openai/gpt-6-luna', profiles={'openai': ('openai', 'api_key')})
            self.assertTrue(trial.passed(self.config, 'openai/gpt-6-luna'))
            self.assertEqual(ask('k', 'nobody/m')['code'], 'no_way')
            entry = {'api': 'openai-completions', 'baseUrl': 'http://127.0.0.1:1/v1', 'models': [{'id': 'm', 'contextWindow': 64_000}]}
            self.assertEqual(ask('k', 'mine/m', entry), {'ok': False, 'code': 'unreachable', 'tools': False})
            self.assertEqual(trial.check(self.config, 'openai/gpt-6-luna', None, 'sk-typed-0123456789', seconds=0, engine=self.engine)['code'], 'timed_out')

    def test_a_server_that_asks_for_no_key(self):
        for address, there in (('http://127.0.0.1:1/v1', True), ('http://192.168.1.5:8000/v1', True), ('https://ai.example/v1', False)):
            self.openclaw('mine/m', providers={'mine': {'api': 'openai-completions', 'baseUrl': address, 'models': [{'id': 'm'}]}})
            self.assertEqual(bool(routes.way_to(self.config)), there)
        self.openclaw('mine/m', providers={'mine': {'api': 'openai-completions', 'baseUrl': 'http://127.0.0.1:1/v1', 'apiKey': '${NOT_THERE}', 'models': [{'id': 'm'}]}})
        self.assertIsNone(routes.way_to(self.config))  # one that has a key we can't read


if __name__ == '__main__':
    unittest.main()
