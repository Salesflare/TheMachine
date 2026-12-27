"""model_key: a one-shot turn on Included AI or an API key goes straight to its provider when the flag is on, with the body
OpenClaw sends; everything it isn't sure of, and every failure before an answer, is OpenClaw's; the key goes nowhere else.
A stand-in provider on this computer; made-up keys."""
import json
import logging
import os
import tempfile
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock

from machine.help import chat as help_chat
from machine.models import key as model_key
import model_service
from machine.models.direct import Down

KEY = 'test-key-test-key'


def event(kind, **more):
    return f'event: {kind}\ndata: {json.dumps({"type": kind, **more})}\n\n'


DONE = event('response.completed', response={'usage': {'input_tokens': 45, 'output_tokens': 5, 'input_tokens_details': {'cached_tokens': 15}}})
GOOD = event('response.created', response={}) + event('response.output_text.delta', delta='Rea') + event('response.output_text.delta', delta='dy') + DONE


class ModelKey(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.asked, self.reply = [], (200, {}, GOOD)
        test = self

        class Provider(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def do_POST(self):
                test.asked.append((self.path, {k.lower(): v for k, v in self.headers.items()}, json.loads(self.rfile.read(int(self.headers['Content-Length'])))))
                status, headers, body = test.reply
                if callable(body):
                    body = body()
                self.send_response(status)
                for name, value in headers.items():
                    self.send_header(name, value)
                self.send_header('Connection', 'close')
                self.end_headers()
                self.wfile.write(body.encode())

        server = ThreadingHTTPServer(('127.0.0.1', 0), Provider)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close); self.addCleanup(server.shutdown)
        self.base = f'http://127.0.0.1:{server.server_port}/ai/v1'
        self.key = self.home / 'tm-included.key'
        self.key.write_text(KEY + '\n'); self.key.chmod(0o600)
        self.ref = {'source': 'file', 'provider': 'tm-included', 'id': 'value'}
        self.config = {'openclaw_config': str(self.home / 'openclaw.json'), 'direct_key_calls': True}
        self.settings()
        model_key._rests.clear()

    def settings(self, provider=(), model=(), ref=None, **more):
        entry = {'id': 'gpt-6-luna', 'name': 'gpt-6-luna', 'api': 'openai-responses', **dict(model)}
        found = {'secrets': {'providers': {'tm-included': {'source': 'file', 'path': str(self.key), 'mode': 'singleValue'}}},
                 'models': {'providers': {'included': {'baseUrl': self.base, 'api': 'openai-responses', 'apiKey': ref or self.ref,
                                                       'models': [entry], **dict(provider)}}},
                 'agents': {'defaults': {'model': {'primary': 'included/gpt-6-luna'}, 'models': {'included/gpt-6-luna': {}}}}, **more}
        Path(self.config['openclaw_config']).write_text(json.dumps(found))

    def run_it(self, **more):
        return model_key.run(self.config, 'Line one, é.\nSay ready', **more)

    def test_the_call_openclaw_would_make(self):
        usage, seen = [], []
        self.assertEqual(self.run_it(usage=usage, on_text=seen.append), 'Ready')
        path, headers, body = self.asked[0]
        self.assertEqual((path, headers['authorization']), ('/ai/v1/responses', 'Bearer ' + KEY))
        said = lambda role, text: {'type': 'message', 'role': role, 'content': [{'type': 'input_text', 'text': text}]}  # noqa: E731
        self.assertEqual(body, {  # as OpenClaw 2026.11.10 sent it for `agent` with promptMode none
            'model': 'gpt-6-luna', 'stream': True, 'max_output_tokens': 32768, 'tools': [], 'store': False,
            'input': [said('system', 'Current model identity: included/gpt-6-luna. If asked what model you are, answer with this value for the current run.'),
                      said('user', 'Line one, é.\nSay ready')]})
        self.assertEqual(usage, [{'provider': 'included', 'model': 'gpt-6-luna', 'input': 30, 'cached': 15, 'output': 5}])
        self.assertEqual(seen, ['Rea', 'Ready'])

    def test_included_ai_hears_what_a_turn_is_for_in_one_word_and_nobody_else_does(self):
        said = lambda: self.asked.pop()[1].get('x-machine-purpose')  # noqa: E731
        self.run_it()
        self.assertIsNone(said())
        self.run_it(work='review')
        self.assertEqual(said(), 'review')
        for purpose, work, word in (('batch_review', None, 'review'), ('one_turn', 'draft', 'draft'), ('goals', None, 'other'), (None, None, None)):
            self.assertEqual(model_service.run(self.config, 'Say ready', purpose=purpose, work=work), 'Ready')
            self.assertEqual(said(), word)
        self.settings()
        found = json.loads(Path(self.config['openclaw_config']).read_text())
        found['models']['providers']['mine'] = found['models']['providers'].pop('included')
        found['agents']['defaults'] = {'model': {'primary': 'mine/gpt-6-luna'}, 'models': {'mine/gpt-6-luna': {}}}
        Path(self.config['openclaw_config']).write_text(json.dumps(found))
        self.run_it(work='review')
        self.assertIsNone(said())

    def test_a_header_of_its_own_and_a_key_written_in_the_config(self):
        self.settings(provider={'authHeader': False, 'headers': {'api-key': self.ref}}, ref=KEY + '-two')
        self.run_it()
        self.assertEqual((self.asked[0][1]['api-key'], self.asked[0][1]['authorization']), (KEY, 'Bearer ' + KEY + '-two'))

    def test_what_it_is_not_sure_of_is_openclaws(self):
        for why, kwargs in (('provider', {'provider': {'api': 'openai-completions'}}), ('provider', {'provider': {'request': {'proxy': {}}}}),
                            ('model', {'model': {'reasoning': True}}), ('model', {'model': {'maxTokens': 100}}), ('model', {'model': {'id': 'other'}}),
                            ('settings', {'agents': {'defaults': {'model': 'included/gpt-6-luna', 'models': {'included/gpt-6-luna': {'params': {'x': 1}}}}}}),
                            ('address', {'provider': {'baseUrl': 'http://models.example/v1'}}), ('address', {'provider': {'baseUrl': self.base + '?key=x'}}),
                            ('key_form', {'ref': '${INCLUDED_KEY_FROM_ENV}'}), ('key_form', {'ref': 'INCLUDED_KEY_FROM_ENV'}),
                            ('key_form', {'ref': {'source': 'exec', 'provider': 'x', 'id': 'value'}})):
            with self.subTest(why=why, **{k: str(v) for k, v in kwargs.items()}):
                self.settings(**kwargs)
                with self.assertRaisesRegex(Down, why):
                    self.run_it()
        self.settings()
        with self.assertRaisesRegex(Down, 'level'):
            self.run_it(thinking='low')
        self.key.chmod(0o644)
        with self.assertRaisesRegex(Down, 'key_file'):
            self.run_it()
        self.assertEqual(self.asked, [])

    def test_an_agent_or_policy_that_can_answer_elsewhere_is_openclaws(self):
        main = {'model': {'primary': 'included/gpt-6-luna'}}
        plain = {'name': 'Robin', 'workspace': '/w', 'agentDir': '/a', 'identity': {'name': 'x'}}
        for agents in ({'entries': {'main': {**plain, 'model': 'ollama/local'}}}, {'list': [{'id': 'main', 'model': {'primary': 'ollama/local'}}]},
                       {'entries': {'main': {'modelPolicy': {'allow': ['ollama/*']}}}}, {'entries': {'main': {'models': {}}}},
                       {'entries': {'main': {'runtime': {'type': 'acp'}}}}, {'entries': {'home': plain}},
                       {'list': [{'id': 'main'}, {'id': 'home', 'default': True}]},
                       {'defaults': {**main, 'modelPolicy': {'allow': ['ollama/local']}}}, {'defaults': {**main, 'modelPolicy': ['ollama/local']}},
                       {'defaults': {**main, 'agentRuntime': {'id': 'claude-cli'}}}):
            for model in (None, 'included/gpt-6-luna'):
                with self.subTest(agents=str(agents), model=model):
                    self.settings(agents={'defaults': main, **agents})
                    with self.assertRaisesRegex(Down, 'agent|policy'):
                        self.run_it(model=model)
        self.assertEqual(self.asked, [])
        for agents in ({'entries': {'main': plain, 'home': {'model': 'ollama/local'}}}, {'list': [{'id': 'main', 'default': True, **plain}]},
                       {'defaults': {**main, 'modelPolicy': {}}}, {'defaults': {**main, 'modelPolicy': {'allow': ['included/gpt-6-luna']}}}):
            with self.subTest(agents=str(agents)):
                self.settings(agents={'defaults': main, **agents})
                self.assertEqual(self.run_it(), 'Ready')

    def test_a_call_on_this_computer_uses_no_proxy_and_a_remote_one_the_systems(self):
        caught = []

        class Proxy(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def caught(self):
                caught.append((self.command, self.path, KEY in str(self.headers)))
                self.send_error(502)

            do_POST = do_CONNECT = caught

        server = ThreadingHTTPServer(('127.0.0.1', 0), Proxy)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close); self.addCleanup(server.shutdown)
        at = f'http://127.0.0.1:{server.server_port}'
        names = {n: at for n in ('http_proxy', 'HTTP_PROXY', 'https_proxy', 'HTTPS_PROXY', 'all_proxy')}
        with mock.patch.dict(os.environ, names):
            for name in ('no_proxy', 'NO_PROXY'):
                os.environ.pop(name, None)
            self.assertEqual(self.run_it(), 'Ready')
            self.assertEqual(caught, [])
            self.settings(provider={'baseUrl': 'https://models.example/v1'})
            with self.assertRaises(Down):
                self.run_it()
        self.assertEqual(caught, [('CONNECT', 'models.example:443', False)])  # only the host's name, never the key

    def test_no_answer_is_openclaws_and_a_limit_is_not_asked_twice(self):
        for reply in ((500, {}, 'x'), (403, {}, 'x'), (302, {'Location': self.base + '/elsewhere'}, ''), (200, {}, event('response.failed'))):
            self.reply = reply
            with self.subTest(reply=reply[0]), self.assertRaises(Down):
                self.run_it()
        self.assertEqual(len(self.asked), 4)  # the redirect went nowhere
        self.reply = (429, {'Retry-After': '30'}, 'x')
        for why in ('http_429', 'resting'):
            with self.assertRaisesRegex(Down, why):
                self.run_it()
        self.assertEqual(len(self.asked), 5)

    def test_an_answer_that_began_is_never_asked_for_again(self):
        for reply in (event('response.output_text.delta', delta='Rea'), event('response.output_text.delta', delta='Rea') + event('response.failed'), DONE):
            self.reply = (200, {}, reply)
            with self.subTest(reply=reply[:60]), mock.patch.object(model_service, 'service') as helper, self.assertRaises(help_chat.Unavailable):
                model_service.run(self.config, 'hi')
            helper.assert_not_called()

    def test_through_model_service_on_off_and_left_to_openclaw(self):
        with mock.patch.object(model_service, 'takes', return_value=True), mock.patch.object(model_service, 'service') as helper:
            helper.return_value.run.return_value = 'by OpenClaw'
            self.assertEqual(model_service.run(self.config, 'hi'), 'Ready')
            helper.assert_not_called()
            self.reply = (502, {}, 'x')
            self.assertEqual(model_service.run(self.config, 'hi'), 'by OpenClaw')
            for off in (False, None, 'yes'):
                self.assertEqual(model_service.run({**self.config, 'direct_key_calls': off}, 'hi'), 'by OpenClaw')
        self.assertEqual(len(self.asked), 2)

    def test_two_at_once_and_the_next_is_openclaws(self):
        go = threading.Event(); self.addCleanup(go.set)
        self.reply = (200, {}, lambda: go.wait(20) and GOOD)
        got = []
        runs = [threading.Thread(target=lambda: got.append(self.run_it())) for _ in range(model_key.AT_ONCE)]
        for r in runs:
            r.start()
        end = time.monotonic() + 15
        while len(self.asked) < len(runs) and time.monotonic() < end:
            time.sleep(0.01)
        with self.assertRaisesRegex(Down, 'busy'):
            self.run_it()
        go.set()
        for r in runs:
            r.join(20)
        self.assertEqual(got, ['Ready'] * model_key.AT_ONCE)

    def test_the_key_is_in_no_log_and_no_error(self):
        with self.assertLogs(level=logging.DEBUG) as logs:
            logging.getLogger().debug('one line, so there is one')
            for reply in ((200, {}, GOOD), (401, {}, 'bad ' + KEY), (200, {}, event('response.output_text.delta', delta='x'))):
                self.reply = reply
                try:
                    self.run_it()
                except (Down, help_chat.Unavailable) as error:
                    self.assertNotIn(KEY, repr(error) + str(error.__cause__))
            self.settings(provider={'baseUrl': 'http://127.0.0.1:1/v1'})
            with self.assertRaises(Down) as failed:
                self.run_it()
        self.assertNotIn(KEY, '\n'.join(logs.output) + str(failed.exception))
        self.assertNotIn(KEY, ' '.join(map(str, os.sys.argv)))


if __name__ == '__main__':
    unittest.main()
