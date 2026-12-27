"""Every way to a model (engine/src/providers), through the same tests: the engine against a server that answers as that
provider's documentation says it does, and in the ways it can go wrong. Scripted streams: no real provider is called."""
import base64
import contextlib
import hashlib
import http.server
import json
import re
import subprocess
import sys
import threading
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import engine_program  # noqa: E402

SAID = 'Déjà vu 👋'
CALLS = [('call_1', 'mail', {'about': 'Zoë'}), ('call_2', 'events', {})]
PNG = base64.b64encode(b'a picture').decode()
SHAPE = {'type': 'object', 'properties': {'ok': {'type': 'boolean'}}, 'required': ['ok'], 'additionalProperties': False}


def sse(*events, done=False):
    return b''.join(b'data: ' + json.dumps(e, ensure_ascii=False).encode() + b'\n\n' for e in events) + (b'data: [DONE]\n\n' if done else b'')


class Responses:
    api, path, plan = 'responses', '/v1/responses', False
    limit = {'type': 'response.failed', 'response': {'error': {'code': 'rate_limit_exceeded', 'message': 'slow down'}}}

    def answer(self, text='', calls=(), thinks=False, cut=False):
        out = [{'type': 'response.created', 'response': {}}]
        if thinks:
            out.append({'type': 'response.output_item.done', 'item': {'type': 'reasoning', 'id': 'rs_1', 'summary': [], 'encrypted_content': 'SECRET'}})
        if text:
            out += [{'type': 'response.output_text.delta', 'delta': text[:3]}, {'type': 'response.output_text.delta', 'delta': text[3:]},
                    {'type': 'response.output_item.done', 'item': {'type': 'message', 'id': 'm', 'phase': 'commentary', 'content': [{'type': 'output_text', 'text': text}]}}]
        for i, n, a in calls:
            item, whole = {'type': 'function_call', 'id': 'f' + i, 'call_id': i, 'name': n, 'arguments': ''}, json.dumps(a, ensure_ascii=False)
            out += [{'type': 'response.output_item.added', 'item': item}, *({'type': 'response.function_call_arguments.delta', 'delta': part} for part in (whole[:5], whole[5:])),
                    {'type': 'response.output_item.done', 'item': {**item, 'arguments': whole, 'status': 'completed'}}]
        usage = {'input_tokens': 100, 'input_tokens_details': {'cached_tokens': 60, 'cache_write_tokens': 7}, 'output_tokens': 9}
        return sse(*out, {'type': 'response.incomplete' if cut else 'response.completed', 'response': {'usage': usage, **({'incomplete_details': {'reason': 'max_output_tokens'}} if cut else {})}})

    def check(self, test, first, second):
        test.assertEqual((first['store'], first['stream'], first['instructions']), (False, True, 'Be brief.'))
        test.assertEqual(second['input'][1], {'type': 'reasoning', 'summary': [], 'encrypted_content': 'SECRET'})
        test.assertEqual(second['input'][2]['phase'], 'commentary')
        test.assertEqual([(i['type'], i['call_id']) for i in second['input'][3:]], [('function_call', 'call_1'), ('function_call', 'call_2'), ('function_call_output', 'call_1'), ('function_call_output', 'call_2')])
        tools = first['tools'][0]['tools'] if self.plan else first['tools']
        test.assertEqual([t['name'] for t in tools], ['mail', 'events'])
        test.assertEqual('max_output_tokens' in first, not self.plan)
        test.assertEqual(second['input'][3].get('namespace'), 'machine' if self.plan else None)

    def picture(self, body):
        return body['input'][0]['content'][1]['image_url']

    def shape(self, body):
        return body['text']['format']['schema']


class Plan(Responses):
    api, plan = 'chatgpt', True
    limit = {'type': 'response.failed', 'response': {'error': {'code': 'subscription_sharing_usage_limit_exceeded', 'message': 'x'}}}
    limited = 'usage_limited'


class Messages:
    api, path = 'messages', '/v1/messages'
    model = 'claude-opus-5-6'
    limit = {'type': 'error', 'error': {'type': 'rate_limit_error', 'message': 'slow down'}}

    def answer(self, text='', calls=(), thinks=False, cut=False):
        out, blocks = [{'type': 'message_start', 'message': {'usage': {'input_tokens': 33, 'cache_read_input_tokens': 60, 'cache_creation_input_tokens': 7, 'output_tokens': 1}}}, {'type': 'ping'}], []
        if thinks:
            blocks.append(({'type': 'thinking', 'thinking': '', 'signature': ''}, [{'type': 'thinking_delta', 'thinking': 'Hm'}, {'type': 'thinking_delta', 'thinking': 'm.'}, {'type': 'signature_delta', 'signature': 'SECRET'}]))
        if text:
            blocks.append(({'type': 'text', 'text': ''}, [{'type': 'text_delta', 'text': text[:3]}, {'type': 'text_delta', 'text': text[3:]}]))
        for i, n, a in calls:
            whole = json.dumps(a, ensure_ascii=False) if a else ''
            blocks.append(({'type': 'tool_use', 'id': i, 'name': n, 'input': {}}, [{'type': 'input_json_delta', 'partial_json': part} for part in (whole[:5], whole[5:])]))
        for at, (start, deltas) in enumerate(blocks):
            out += [{'type': 'content_block_start', 'index': at, 'content_block': start}, *({'type': 'content_block_delta', 'index': at, 'delta': d} for d in deltas), {'type': 'content_block_stop', 'index': at}]
        why = 'max_tokens' if cut else 'tool_use' if calls else 'end_turn'
        return sse(*out, {'type': 'message_delta', 'delta': {'stop_reason': why}, 'usage': {'output_tokens': 9}}, {'type': 'message_stop'})

    def check(self, test, first, second):
        test.assertEqual((first['thinking'], first['output_config']), ({'type': 'adaptive'}, {'effort': 'medium'}))
        test.assertEqual([m['role'] for m in second['messages']], ['user', 'assistant', 'user'])
        thought, said, *called = second['messages'][1]['content']
        test.assertEqual(thought, {'type': 'thinking', 'thinking': 'Hmm.', 'signature': 'SECRET'})
        test.assertEqual(said, {'type': 'text', 'text': SAID})
        test.assertEqual([c['input'] for c in called], [{'about': 'Zoë'}, {}])
        test.assertEqual([r['tool_use_id'] for r in second['messages'][2]['content']], ['call_1', 'call_2'])
        marked = [first['system'][-1], first['messages'][0]['content'][-1], second['messages'][0]['content'][-1], second['messages'][2]['content'][-1]]
        test.assertTrue(all(m.get('cache_control') == {'type': 'ephemeral'} for m in marked))
        test.assertEqual(json.dumps(second).count('cache_control'), 3)

    def picture(self, body):
        source = body['messages'][0]['content'][0]['source']
        return f"data:{source['media_type']};base64,{source['data']}"

    def shape(self, body):
        return body['output_config']['format']['schema']


class Sealed(Messages):
    """Claude from 5.5 on: a thought is signed for all that stood before it and for the thought before it. One given back after
    anything of that changed is refused (platform.claude.com, preserved-thinking/prefix-checks)."""

    def seal(self, body, before):
        plain = json.dumps([body.get('system'), body['tools'], [b for b in before if b[1]['type'] != 'thinking'], [b[1]['signature'] for b in before if b[1]['type'] == 'thinking'][-1:]])
        return hashlib.sha256(plain.replace(', "cache_control": {"type": "ephemeral"}', '').encode()).hexdigest()

    def steps(self, *answers):
        return [lambda body, answer=answer: self.step(body, **answer) for answer in answers]

    def step(self, body, **answer):
        blocks = [(m['role'], block) for m in body['messages'] for block in m['content']]
        for at, (_, block) in enumerate(blocks):
            if block['type'] == 'thinking' and block['signature'] != self.seal(body, blocks[:at]):
                return 400, {}, json.dumps({'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'The block is bound to a different conversation.'}})
        return self.answer(**answer).replace(b'SECRET', self.seal(body, blocks).encode())


class Completions:
    api, path = 'completions', '/v1/chat/completions'
    limit = {'error': {'code': 429, 'message': 'slow down'}}

    def thought(self):
        return [{'reasoning_content': 'Hm'}, {'reasoning_content': 'm.'}]

    def called(self, at, call):
        i, n, a = call
        whole = json.dumps(a, ensure_ascii=False)
        return [{'tool_calls': [{'index': at, 'id': i, 'type': 'function', 'function': {'name': n, 'arguments': ''}}]},
                {'tool_calls': [{'index': at, 'function': {'arguments': whole[:5]}}]}, {'tool_calls': [{'index': at, 'function': {'name': '', 'arguments': whole[5:]}}]}]

    def answer(self, text='', calls=(), thinks=False, cut=False):
        deltas = [{'role': 'assistant', 'content': ''}] + (self.thought() if thinks else []) + ([{'content': text[:3]}, {'content': text[3:], 'tool_calls': None}] if text else [])
        for at, call in enumerate(calls):
            deltas += self.called(at, call)
        out = [{'choices': [{'index': 0, 'delta': d, 'finish_reason': None}]} for d in deltas]
        out.append({'choices': [{'index': 0, 'delta': {}, 'finish_reason': 'length' if cut else 'tool_calls' if calls else 'stop'}]})
        out.append({'choices': [], 'usage': {'prompt_tokens': 100, 'prompt_tokens_details': {'cached_tokens': 60}, 'completion_tokens': 9}})
        return b': KEEPALIVE\n\n' + sse(*out, done=True)

    def given_back(self, test, message, body):
        test.assertEqual(message['reasoning_content'], 'Hmm.')
        test.assertEqual(body['reasoning_effort'], 'medium')

    def check(self, test, first, second):
        test.assertEqual([m['role'] for m in second['messages']], ['system', 'user', 'assistant', 'tool', 'tool'])
        said = second['messages'][2]
        test.assertIn(SAID, json.dumps(said['content'], ensure_ascii=False))
        test.assertEqual([(c['function']['name'], json.loads(c['function']['arguments'])) for c in said['tool_calls']], [c[1:] for c in CALLS])
        ids = [c['id'] for c in said['tool_calls']]
        test.assertEqual([m['tool_call_id'] for m in second['messages'][3:]], ids)
        test.assertTrue(all(len(i) == 9 and i.isalnum() for i in ids) if self.api == 'mistral' else ids == ['call_1', 'call_2'])
        self.given_back(test, said, first)

    def picture(self, body):
        return body['messages'][1]['content'][1]['image_url']['url']

    def shape(self, body):
        return body['response_format']['json_schema']['schema']


class Gemini(Completions):
    api = 'gemini'
    limit = {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. GenerateRequestsPerMinute', 'details': [{'retryDelay': '34s'}]}}

    def thought(self):
        return []

    def answer(self, *args, **more):  # as it really counts: its thoughts are only in the total
        return super().answer(*args, **more).replace(b'"completion_tokens": 9', b'"completion_tokens": 2, "total_tokens": 109')

    def called(self, at, call):  # whole calls, and the first one has the signature
        i, n, a = call
        return [{'tool_calls': [{'index': 0, 'id': i, 'type': 'function', 'function': {'name': n, 'arguments': json.dumps(a, ensure_ascii=False)}, **({} if at else {'extra_content': {'google': {'thought_signature': 'SECRET'}}})}]}]

    def given_back(self, test, message, body):
        test.assertEqual([c.get('extra_content') for c in message['tool_calls']], [{'google': {'thought_signature': 'SECRET'}}, None])


class Mistral(Completions):
    api = 'mistral'

    def thought(self):
        return [{'content': [{'type': 'thinking', 'thinking': [{'type': 'text', 'text': part}]}]} for part in ('Hm', 'm.')]

    def given_back(self, test, message, body):
        test.assertEqual(message['content'], [{'type': 'thinking', 'thinking': [{'type': 'text', 'text': 'Hmm.'}]}, {'type': 'text', 'text': SAID}])
        test.assertEqual((body['prompt_cache_key'], 'stream_options' in body), ('todo-1', False))


class OpenRouter(Completions):
    api = 'openrouter'

    def thought(self):
        return [{'reasoning': 'Hm', 'reasoning_details': [{'type': 'reasoning.text', 'index': 0, 'text': 'Hm', 'format': 'x', 'signature': None}]},
                {'reasoning': 'm.', 'reasoning_details': [{'type': 'reasoning.text', 'index': 0, 'text': 'm.', 'signature': 'SECRET'}, {'type': 'reasoning.encrypted', 'index': 1, 'data': 'AAA'}]}]

    def given_back(self, test, message, body):
        test.assertEqual(message['reasoning_details'], [{'type': 'reasoning.text', 'index': 0, 'text': 'Hmm.', 'format': 'x', 'signature': 'SECRET'}, {'type': 'reasoning.encrypted', 'index': 1, 'data': 'AAA'}])
        test.assertNotIn('reasoning', message)
        test.assertEqual((body['reasoning'], body['session_id']), ({'effort': 'medium'}, 'todo-1'))


class Ollama:
    api, path = 'ollama', '/api/chat'
    limit = {'error': 'too many requests'}

    def answer(self, text='', calls=(), thinks=False, cut=False):
        out = [{'message': {'role': 'assistant', 'content': '', 'thinking': part}, 'done': False} for part in (('Hm', 'm.') if thinks else ())]
        out += [{'message': {'role': 'assistant', 'content': part}, 'done': False} for part in ((text[:3], text[3:]) if text else ())]
        out += [{'message': {'role': 'assistant', 'content': '', 'tool_calls': [{'id': i, 'function': {'name': n, 'arguments': a}}]}, 'done': False} for i, n, a in calls]
        out.append({'message': {'role': 'assistant', 'content': ''}, 'done': True, 'done_reason': 'length' if cut else 'stop', 'prompt_eval_count': 100, 'prompt_eval_cached_count': 60, 'eval_count': 9})
        return b''.join(json.dumps(e, ensure_ascii=False).encode() + b'\n' for e in out)

    def check(self, test, first, second):
        test.assertEqual((first['options'], first['truncate'], first['think']), ({'num_ctx': 50_000, 'num_predict': 16_000}, False, 'medium'))
        test.assertEqual([m['role'] for m in second['messages']], ['system', 'user', 'assistant', 'tool', 'tool'])
        said = second['messages'][2]
        test.assertEqual((said['thinking'], said['content']), ('Hmm.', SAID))
        test.assertEqual([c['function']['arguments'] for c in said['tool_calls']], [{'about': 'Zoë'}, {}])
        test.assertEqual([m['tool_name'] for m in second['messages'][3:]], ['mail', 'events'])

    def picture(self, body):
        return 'data:image/png;base64,' + body['messages'][1]['images'][0]

    def shape(self, body):
        return body['format']


SPEAKS = [Responses(), Plan(), Messages(), Completions(), Gemini(), Mistral(), OpenRouter(), Ollama()]


class Server:
    """Answers each request with the next of `script`: the bytes of a stream, in pieces of `piece` bytes or whole; (status,
    headers, text); a generator of pieces; or a function of the request that gives one of these."""

    def __init__(self, *script, piece=None):
        self.script, self.asked, self.heads, self.paths, self.links, fake = list(script), [], [], [], set(), self

        class Handler(http.server.BaseHTTPRequestHandler):
            protocol_version = 'HTTP/1.1'

            def log_message(self, *a):
                pass

            def do_POST(self):
                fake.asked.append(json.loads(self.rfile.read(int(self.headers['Content-Length']))))
                fake.heads.append(dict(self.headers))
                fake.paths.append(self.path)
                fake.links.add(self.client_address)
                step = fake.script.pop(0)
                step = step(fake.asked[-1]) if callable(step) else step
                status, heads, step = step if isinstance(step, tuple) else (200, {}, step)
                step = step.encode() if isinstance(step, str) else step
                self.send_response(status)
                for name, value in heads.items():
                    self.send_header(name, value)
                self.send_header('Transfer-Encoding', 'chunked')
                self.end_headers()
                pieces = step if not isinstance(step, bytes) else [step[i:i + piece] for i in range(0, len(step), piece)] if piece else [step]
                with contextlib.suppress(OSError):
                    if pieces == [step]:  # whole: its end comes with it, so what a test sees next doesn't hang on when a second write arrives
                        return self.wfile.write(b'%x\r\n%s\r\n0\r\n\r\n' % (len(step), step) if step else b'0\r\n\r\n')
                    for part in pieces:
                        if part is None:  # the connection breaks off
                            self.close_connection = True
                            return
                        self.wfile.write(b'%x\r\n%s\r\n' % (len(part), part))
                        self.wfile.flush()
                    self.wfile.write(b'0\r\n\r\n')

        self.server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        self.server.daemon_threads = True
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.url = f'http://127.0.0.1:{self.server.server_port}'

    def route(self, speaks, **more):
        return {'api': speaks.api, 'base_url': self.url + ('' if speaks.api == 'ollama' else '/v1'), 'key': 'fake-key',
                'model': getattr(speaks, 'model', 'a-model'), 'window': 50_000, 'effort': 'medium', **more}


class Providers(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.program = engine_program.built()
        if not cls.program:
            raise unittest.SkipTest('no Rust here')

    def setUp(self):
        self.engine = subprocess.Popen([self.program], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        self.addCleanup(self.stop)
        self.runs = 0

    def stop(self):
        self.engine.stdin.close()
        self.engine.wait(10)
        self.engine.stdout.close()

    def tell(self, **line):
        self.engine.stdin.write(json.dumps(line).encode() + b'\n')
        self.engine.stdin.flush()

    def server(self, *script, **more):
        server = Server(*script, **more)
        self.addCleanup(server.server.server_close)
        self.addCleanup(server.server.shutdown)
        return server

    def engine_starts(self, route, **start):
        self.runs += 1
        self.tell(**{'type': 'start', 'run': f'r{self.runs}', 'route': route, 'instructions': 'Be brief.', 'items': [], 'message': 'Hi', 'stream': True, 'tries': 1, 'cache_key': 'todo-1',
                     'tools': [{'name': n, 'description': 'd', 'parameters': {'type': 'object', 'properties': {}}} for n in ('mail', 'events')], **start})
        return f'r{self.runs}'

    def run_of(self, route, others=(), images_back=(), output='fine', words='', **start):
        """All lines of one run; its tool calls get 'fine', with `words` told just before, and a question for another route the next of `others`."""
        others, said = list(others), []
        run = self.engine_starts(route, routes=bool(others), **start)
        while True:
            line = json.loads(self.engine.stdout.readline())
            if line['type'] == 'ready' or line.get('run') != run:
                continue
            said.append(line)
            if line['type'] == 'done':
                return said
            if line['type'] == 'call':
                if words:
                    self.tell(type='tell', run=run, text=words)
                self.tell(type='result', run=run, call=line['call'], output=output, images=list(images_back))
            if line['type'] == 'route':
                self.tell(type='route', run=run, route=others.pop(0) if others else None)

    def test_thinks_calls_two_tools_and_answers(self):
        for speaks in SPEAKS:
            for piece in (None, 1):  # whole, and cut everywhere, also inside a character
                with self.subTest(api=speaks.api, piece=piece):
                    server = self.server(speaks.answer(SAID, CALLS, thinks=True), speaks.answer(SAID), piece=piece)
                    said = self.run_of(server.route(speaks))
                    done = said[-1]
                    self.assertEqual((done['status'], done['text'], done['error']), ('ok', SAID, ''))
                    self.assertEqual((done['tokens_in'], done['tokens_cached'], done['tokens_out']), (200, 120, 18))
                    self.assertEqual([(c['call'], c['name'], json.loads(c['arguments'])) for c in said if c['type'] == 'call'], CALLS)
                    self.assertEqual(''.join(t['text'] for t in said if t['type'] == 'text'), SAID * 2)
                    self.assertNotIn('SECRET', json.dumps(said))
                    self.assertEqual(server.paths, [speaks.path] * 2)
                    speaks.check(self, *server.asked)
                    # What was sent before is sent again as it was, or no provider's prompt cache holds
                    plain = [json.dumps({**{k: v for k, v in body.items() if k not in ('messages', 'input')}}).replace(', "cache_control": {"type": "ephemeral"}', '') for body in server.asked]
                    self.assertEqual(*plain)
                    if not piece:  # one by one, its end may come after the next call went out: that one doesn't wait, and opens another
                        self.assertEqual(len(server.links), 1)  # over the same connection

    def test_a_call_is_told_as_it_is_written(self):
        """Only of the tools the start names, and nothing of it for a start that names none."""
        for speaks in SPEAKS:
            with self.subTest(api=speaks.api):
                said = self.run_of(self.server(speaks.answer(SAID, CALLS), speaks.answer(SAID)).route(speaks), writes=['mail'])
                told = [line for line in said if line['type'] == 'writing']
                if speaks.api == 'ollama':  # gives a call in one piece
                    self.assertEqual(told, [])
                    continue
                self.assertEqual([line.get('new') for line in told].count(True), 1)
                self.assertIs(told[0]['new'], True)
                self.assertEqual(json.loads(''.join(line.get('text', '') for line in told)), next(args for _, name, args in CALLS if name == 'mail'))
                said = self.run_of(self.server(speaks.answer(SAID, CALLS), speaks.answer(SAID)).route(speaks))
                self.assertNotIn('writing', [line['type'] for line in said])

    def test_recorded_answers(self):
        """What GPT-6 on Azure and Claude really sent, with made-up mail: thoughts and two calls, then the answer."""
        for speaks, model, tokens in [(Responses(), 'gpt-6.1-terra', (247, 100)), (Completions(), 'gpt-6-luna', (377, 58)), (Messages(), 'claude-haiku-5-5', (2029, 1049))]:
            with self.subTest(api=speaks.api):
                server = self.server(*((ROOT / f'tests/fixtures/engine/{speaks.api}-{part}.sse').read_bytes() for part in ('one', 'two')), piece=100)
                said = self.run_of(server.route(speaks, model=model))
                self.assertEqual((said[-1]['status'], said[-1]['tokens_in'], said[-1]['tokens_out']), ('ok', *tokens))
                self.assertEqual([c['name'] for c in said if c['type'] == 'call'], ['mail', 'events' if speaks.api == 'messages' else 'mail'])
                self.assertTrue(''.join(t['text'] for t in said if t['type'] == 'text').endswith(said[-1]['text']))
                self.assertTrue(said[-1]['text'])
                if speaks.api == 'responses':
                    self.assertTrue(server.asked[1]['input'][1]['encrypted_content'])
                if speaks.api == 'messages':
                    thought = server.asked[1]['messages'][1]['content'][0]
                    self.assertEqual((thought['type'], sorted(thought)), ('thinking', ['signature', 'thinking', 'type']))
                    self.assertGreater(len(thought['signature']), 100)

    def test_picture_and_shape(self):
        for speaks in SPEAKS:
            with self.subTest(api=speaks.api):
                server = self.server(speaks.answer('{"ok":true}'))
                picture = 'data:image/png;base64,' + PNG
                said = self.run_of(server.route(speaks), images=[picture], shape=SHAPE)
                self.assertEqual(said[-1]['text'], '{"ok":true}')
                self.assertEqual((speaks.picture(server.asked[0]), speaks.shape(server.asked[0])), (picture, SHAPE))
                self.assertEqual(said[0]['items'][0]['images'], 1)  # the app's record gets no picture

    def test_a_picture_in_a_tools_answer(self):
        """With the words where the provider takes it and the model sees; else, also after a move to another model, words that say so."""
        picture, blind = 'data:image/png;base64,' + PNG, "You can't be shown the picture here"
        for speaks in SPEAKS:
            for sees, image in ((True, picture), (False, picture), (True, 'http://made.up/x.png')):
                with self.subTest(api=speaks.api, sees=sees, image=image[:4]):
                    server = self.server(speaks.answer('', CALLS[:1]), speaks.answer(SAID))
                    said = self.run_of(server.route(speaks, sees=sees), images_back=[image])
                    self.assertEqual(said[-1]['status'], 'ok')
                    sent = json.dumps(server.asked[1])
                    there = sees and image == picture and speaks.api in ('responses', 'chatgpt', 'messages')
                    self.assertEqual((PNG in sent, blind in sent, 'fine' in sent), (there, not there, True))
                    kept = [i for line in said if line['type'] == 'items' for i in line['items'] if i['type'] == 'result']
                    self.assertEqual([(i['output'], i['images']) for i in kept], [('fine', 1)])  # the app's record gets no picture
        first, claude = Responses(), Messages()
        bare = self.server(claude.answer('', CALLS[:1]), claude.answer(SAID))
        self.run_of(bare.route(claude, sees=True), images_back=[picture], output='')
        self.assertEqual([part['type'] for part in bare.asked[1]['messages'][2]['content'][0]['content']], ['image'])  # Claude takes no empty text
        one, two = self.server(first.answer('', CALLS[:1]), (401, {}, 'no')), self.server(claude.answer(SAID))
        said = self.run_of(one.route(first, sees=True), [two.route(claude, sees=False)], images_back=[picture])
        self.assertEqual(said[-1]['status'], 'ok')
        self.assertIn(PNG, json.dumps(one.asked[1]))
        self.assertNotIn(PNG, json.dumps(two.asked[0]))
        self.assertIn(blind, json.dumps(two.asked[0]))
        kept = [{'type': 'message', 'role': 'user', 'text': 'Look'}, {'type': 'call', 'id': 'c1', 'name': 'mail', 'arguments': '{}'}, {'type': 'result', 'call': 'c1', 'output': 'fine', 'images': 1}]
        again = self.server(first.answer(SAID))
        self.run_of(again.route(first, sees=True), items=kept)
        self.assertIn('The picture is no longer here', json.dumps(again.asked[0]))

    def test_a_look_on_the_web(self):
        """The provider's own search: asked for as each names it, and what comes of it before the answer is not ours to run."""
        looked = [{'type': 'content_block_start', 'index': 0, 'content_block': {'type': 'server_tool_use', 'id': 'srvtoolu_1', 'name': 'web_search', 'input': {}}},
                  {'type': 'content_block_delta', 'index': 0, 'delta': {'type': 'input_json_delta', 'partial_json': '{"query":"chairs"}'}}, {'type': 'content_block_stop', 'index': 0},
                  {'type': 'content_block_start', 'index': 1, 'content_block': {'type': 'web_search_tool_result', 'tool_use_id': 'srvtoolu_1', 'content': [{'type': 'web_search_result', 'url': 'https://example.com'}]}}, {'type': 'content_block_stop', 'index': 1}]
        for speaks, tool, before in [(Responses(), 'web_search', [{'type': 'response.output_item.done', 'item': {'type': 'web_search_call', 'id': 'ws_1', 'status': 'completed'}}]), (Plan(), 'web_search', []),
                                     (Messages(), 'web_search_20250305', looked), (OpenRouter(), 'openrouter:web_search', [])]:
            with self.subTest(api=speaks.api):
                start, _, rest = speaks.answer('Found.').partition(b'\n\n')
                server = self.server(start + b'\n\n' + sse(*before) + rest)
                said = self.run_of(server.route(speaks), tools=[], search=True)
                self.assertEqual((said[-1]['status'], said[-1]['text']), ('ok', 'Found.'))
                self.assertFalse([line for line in said if line['type'] == 'call'])
                self.assertEqual([t['type'] for t in server.asked[0]['tools']], [tool])
                server = self.server(speaks.answer('Hi.'), speaks.answer('Hi.'))
                self.run_of(server.route(speaks), tools=[])
                self.run_of(server.route(speaks), search=True)  # with tools of ours: never both
                self.assertNotIn('tools', server.asked[0])
                self.assertNotIn('web_search', json.dumps(server.asked[1]['tools']))

    def test_an_answer_cut_off_does_nothing(self):
        for speaks in SPEAKS:
            with self.subTest(api=speaks.api):
                said = self.run_of(self.server(speaks.answer(SAID, CALLS[:1], cut=True)).route(speaks))
                self.assertFalse([line for line in said if line['type'] == 'call'])
                self.assertEqual((said[-1]['status'], said[-1]['text'], said[-1]['cut']), ('ok', SAID, True))

    def test_broken_streams(self):
        for speaks in SPEAKS:
            whole = speaks.answer(SAID, CALLS)
            limit = json.dumps(speaks.limit).encode()
            limit = limit + b'\n' if speaks.api == 'ollama' else b'data: ' + limit + b'\n\n'
            limited = getattr(speaks, 'limited', 'rate_limited')
            for name, script, expected in [
                    ('cut in the middle', whole[:len(whole) // 2], 'connection_error'), ('broken off', iter([whole[:len(whole) // 2], None]), 'connection_error'),
                    ('empty', b'', 'connection_error'), ('an error in it', whole[:len(whole) // 3].rpartition(b'\n')[0] + b'\n' + limit, limited), ('only an error', limit, limited),
                    ('a page', b'<html>\n<b>Bad gateway</b>\n</html>\n', 'provider_error')]:
                with self.subTest(api=speaks.api, name=name):
                    said = self.run_of(self.server(script).route(speaks))
                    self.assertEqual((said[-1]['status'], said[-1]['error']), ('error', expected))
                    self.assertFalse([line for line in said if line['type'] == 'call'])

    def test_no_answer(self):
        for speaks in SPEAKS:
            for status, heads, text, expected in [
                    (429, {'Retry-After': '900'}, 'slow down', 'rate_limited'), (429, {}, 'insufficient_quota', 'usage_limited'), (401, {}, 'PRIVATE', 'auth_failed'), (404, {}, 'no such model', 'no_model'),
                    (400, {}, 'context_length_exceeded', 'context_overflow'), (400, {}, 'PRIVATE', 'refused'), (400, {}, 'model_not_allowed', 'no_model'), (429, {}, 'included_ai_cap', 'usage_limited'), (529, {}, 'overloaded', 'provider_error'), (503, {}, 'x' * 500_000, 'provider_error')]:
                with self.subTest(api=speaks.api, status=status, expected=expected):
                    said = self.run_of(self.server((status, heads, text)).route(speaks), others=[None])
                    self.assertEqual(said[-1]['error'], expected)
                    self.assertNotIn('PRIVATE', json.dumps(said))
                    if heads:
                        self.assertEqual(next(line for line in said if line['type'] == 'route')['wait'], 900)

    def test_goes_on_with_any_other_provider(self):
        for one in SPEAKS:
            for other in SPEAKS:
                with self.subTest(one=one.api, other=other.api):
                    first = self.server(one.answer(SAID, CALLS, thinks=True), (429, {'Retry-After': '900'}, 'slow down'))
                    then = self.server(other.answer('Done.'))
                    said = self.run_of(first.route(one), others=[then.route(other, model='another-model')])
                    self.assertEqual((said[-1]['status'], said[-1]['text']), ('ok', 'Done.'))
                    sent = json.dumps(then.asked[0], ensure_ascii=False)
                    self.assertNotIn('SECRET', sent)
                    self.assertNotIn('Hmm.', sent)
                    for word in (SAID, 'Zoë', 'fine'):
                        self.assertIn(word, sent)
                    if other.api == 'gemini':
                        self.assertIn('skip_thought_signature_validator', sent)

    def test_the_key_goes_in_the_header_that_takes_it(self):
        for speaks, more, name, value in [(Responses(), {}, 'authorization', 'Bearer fake-key'), (Responses(), {'key': '', 'headers': {'api-key': 'other', 'X-Team': 'a'}}, 'api-key', 'other'), (Messages(), {'headers': {'X-Team': 'a'}}, 'x-team', 'a'),
                                          (Responses(), {'key': '', 'headers': {'Authorization': 'other'}}, 'authorization', 'other'), (Messages(), {}, 'x-api-key', 'fake-key'), (Ollama(), {'key': ''}, 'authorization', None)]:
            with self.subTest(api=speaks.api, more=more):
                server = self.server(speaks.answer('Hi'))
                self.run_of(server.route(speaks, **more))
                heads = {k.lower(): v for k, v in server.heads[0].items()}
                self.assertEqual((heads.get(name), heads['user-agent']), (value, 'the-machine'))

    def test_newer_models_get_what_they_take(self):
        def sent(speaks, model, effort):
            server = self.server(speaks.answer('Hi'))
            self.run_of(server.route(speaks, model=model, effort=effort))
            return server.asked[0]
        body = sent(Responses(), 'gpt-6.2-sol', 'none')  # it bills top-level instructions uncached every time
        self.assertNotIn('instructions', body)
        self.assertEqual((body['input'][0]['role'], body['input'][0]['content'][0]['text'], body['reasoning']), ('developer', 'Be brief.', {'effort': 'low'}))
        self.assertEqual(sent(Responses(), 'gpt-6-luna', 'none')['reasoning'], {'effort': 'none'})
        old = sent(Messages(), 'claude-haiku-4-5', 'high')
        self.assertEqual((old['thinking'], 'output_config' in old), ({'type': 'enabled', 'budget_tokens': 14_976}, False))  # what 16,000 leaves for it
        for model, off in (('claude-haiku-5-5', 'disabled'), ('claude-opus-5', 'disabled'), ('claude-sonnet-5-5', 'between_tools')):
            body = sent(Messages(), model, 'none')
            self.assertEqual((body['thinking'], 'output_config' in body), ({'type': off}, False))
        self.assertEqual(sent(Messages(), 'claude-sonnet-5-6', 'none')['output_config'], {'effort': 'low'})
        self.assertEqual(sent(Gemini(), 'gemini-3-pro', 'none')['reasoning_effort'], 'low')
        self.assertEqual(sent(Gemini(), 'gemini-3.5-flash-lite', 'none')['reasoning_effort'], 'minimal')

    def test_thoughts_written_into_the_text(self):
        speaks = Completions()
        for text, expected in [('<think>\nHmm, é.</think>\n\nHi', 'Hi'), ('<thin air', '<thin air'), ('<', '<'), ('a <think> b', 'a <think> b')]:
            for piece in (1, 4, 100):
                with self.subTest(text=text, piece=piece):
                    out = [{'choices': [{'delta': {'content': text[i:i + piece]}}]} for i in range(0, len(text), piece)]
                    said = self.run_of(self.server(sse(*out, {'choices': [{'delta': {}, 'finish_reason': 'stop'}]}, done=True)).route(speaks))
                    self.assertEqual((said[-1]['text'], ''.join(t['text'] for t in said if t['type'] == 'text')), (expected, expected))

    def test_a_long_answer_is_fast_and_takes_no_more_memory(self):
        """200,000 pieces, about 20 MB of stream, each block sent when the one before it was heard: what the engine holds at the
        end is what it held after the first tenth, but for the words themselves."""
        blocks, size = 100, 2_000
        for speaks in SPEAKS:
            if speaks.api not in ('responses', 'messages', 'completions', 'ollama'):
                continue  # the others go through the same code
            with self.subTest(api=speaks.api):
                whole = speaks.answer('word ' * 40)
                start = whole.index(b'"wor"')
                line = whole[whole.rfind(b'\n', 0, start) + 1:whole.index(b'\n', start) + 1] + (b'' if speaks.api == 'ollama' else b'\n')
                piece = line.replace(json.dumps(('word ' * 40)[:3]).encode(), b'"word "')
                self.assertNotEqual(piece, line)
                at = whole.index(line) + len(line)
                heard, held, peak = threading.Semaphore(0), [], lambda: int(re.search(r'VmHWM:\s+(\d+)', Path(f'/proc/{self.engine.pid}/status').read_text())[1])

                def stream():
                    yield whole[:at]
                    for _ in range(blocks):
                        yield piece * size
                        heard.acquire(timeout=20)
                        held.append(peak() if sys.platform == 'linux' else 0)
                    yield whole[at:]
                pieces, began = 0, time.monotonic()
                self.engine_starts(self.server(stream()).route(speaks))
                while (said := json.loads(self.engine.stdout.readline()))['type'] != 'done':
                    pieces += said['type'] == 'text'
                    if said['type'] == 'text' and pieces > 1 and (pieces - 1) % size == 0:
                        heard.release()
                took = time.monotonic() - began
                self.assertEqual((said['status'], pieces), ('ok', blocks * size + 2))
                self.assertEqual(len(held), blocks)
                print(f'{speaks.api}: {took * 1e6 / pieces:.1f} microseconds a piece, app side included; peak memory {held[blocks // 10]} kB after a tenth, {held[-1]} kB at the end')
                self.assertLess(took, 60)
                self.assertLess(held[-1] - held[blocks // 10], 5_000)  # kB; the words are 1,000
        speaks = Responses()
        too_much = (sse({'type': 'response.output_text.delta', 'delta': 'word '}) * 20_000 for _ in range(100))
        self.assertEqual(self.run_of(self.server(too_much).route(speaks), stream=False)[-1]['error'], 'provider_error')

    def run_of_calls(self, answers, notes=False, **more):
        """Three steps with a thought and a call each, then the end; with `notes` the session is folded before each step but the first."""
        claude, step = Sealed(), {'thinks': True, 'text': 'On it.'}
        script = [{**step, 'calls': [(f'call_{n}', 'mail', {'about': str(n)})]} for n in range(3)] + [{'text': 'Done.', 'thinks': True}]
        script = [s for n, one in enumerate(script) for s in ([{'text': f'Notes {n}.'}] if notes and n else []) + [one]]
        server = self.server(*claude.steps(*script))
        said = self.run_of(server.route(claude, sees=True, pictures=True, **({'window': 150} if notes else {})), fold='Write notes.', **more, **answers)
        self.assertEqual((said[-1]['status'], said[-1]['text'], said[-1]['folds']), ('ok', 'Done.', 3 if notes else 0))
        return server.asked

    def test_a_folded_session_gives_no_thought_of_before_back(self):
        asked = self.run_of_calls({'images_back': ['data:image/png;base64,' + PNG]}, notes=True)
        for body in asked[2::2]:
            kinds = [block['type'] for m in body['messages'] for block in m['content']]
            self.assertEqual(kinds, ['text', 'text', 'text', 'tool_use', 'tool_result'])  # the start, the notes, and the last step whole but for its thought

    def test_all_else_only_adds(self):
        """A long tool result, its pictures and what the owner says meanwhile: every thought is given back, and holds."""
        asked = self.run_of_calls({'images_back': ['data:image/png;base64,' + PNG], 'output': 'x' * 9000}, words='Also this.')
        self.assertEqual(json.dumps(asked[-1]).count('"thinking", "thinking"'), 3)
        self.assertEqual(json.dumps(asked[-1]).count('Also this.'), 3)

    def test_another_model_for_one_step_and_back(self):
        claude, call = Sealed(), lambda n: {'thinks': True, 'calls': [(f'call_{n}', 'mail', {})]}  # noqa: E731
        slow = (429, {'Retry-After': '900'}, 'slow down')
        first = self.server(*claude.steps(call(1), call(2)), slow, *claude.steps(call(4), {'text': 'Done.'}))
        other = self.server(*claude.steps(call(3)), slow)
        home, away = first.route(claude), other.route(claude, model='claude-sonnet-5-6')
        self.assertEqual(self.run_of(home, others=[away, home])[-1]['text'], 'Done.')

    def test_an_unknown_way(self):
        self.assertEqual(self.run_of({'api': 'telepathy'})[-1]['error'], 'unknown_provider')


if __name__ == '__main__':
    unittest.main()
