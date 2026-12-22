"""The Machine's own agent loop (machine/runtime), against a fake model server: what it sends, what it lets a run do,
how it stops, carries on, folds a long session and fails."""
import datetime as dt
import http.server
import json
import re
import sqlite3
import sys
import tempfile
import threading
import time
import types
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from machine.runtime import gate, loop, model, record, runner  # noqa: E402
from machine.runtime.route import Route, route  # noqa: E402

JOB, SESSION = 'a' * 32, 'b' * 32


def says(text):
    return {'type': 'message', 'id': 'msg_1', 'status': 'completed', 'role': 'assistant', 'content': [{'type': 'output_text', 'text': text}]}


def calls(action, n=1, **args):
    return {'type': 'function_call', 'id': f'fc_{n}', 'call_id': f'call_{n}', 'name': gate.NAME, 'arguments': json.dumps({'action': action, 'args': args}), 'status': 'completed'}


class FakeModel:
    """Answers each request with the next of `script`: a list of items, a number (that HTTP status), or a function of the request."""

    def __init__(self, *script, tokens=100):
        self.script, self.asked, fake = list(script), [], self

        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
                fake.asked.append(body)
                step = fake.script.pop(0) if fake.script else [says('Done.')]
                step = step(self, body) if callable(step) else step
                if step is None:
                    return
                if not isinstance(step, list):
                    status, text = step if isinstance(step, tuple) else (step, 'no')
                    self.send_response(status)
                    self.send_header('Retry-After', '0')
                    self.end_headers()
                    return self.wfile.write(text.encode())
                self.send_response(200)
                self.end_headers()
                used = tokens(body) if callable(tokens) else tokens
                for item in step:
                    self.wfile.write(b'data: ' + json.dumps({'type': 'response.output_item.done', 'item': item}).encode() + b'\n\n')
                self.wfile.write(b'data: ' + json.dumps({'type': 'response.completed', 'response': {'usage': {'input_tokens': used, 'output_tokens': 5}}}).encode() + b'\n\n')

        self.server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.route = Route(f'http://127.0.0.1:{self.server.server_port}/v1', 'fake-key', 'fake-model', 'included', 20_000)

    def close(self):
        self.server.shutdown()
        self.server.server_close()


class Base(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.done = []
        self.refuse = {}
        self.stop = model.Stop()

    def connect(self):
        db = sqlite3.connect(self.folder / 'x.sqlite', check_same_thread=False)
        self.addCleanup(db.close)
        return db

    def act(self, name, args):
        self.done.append((name, dict(args)))
        if name == 'preparation_tool_intent':
            return self.refuse or {'active': True}
        if name == 'events' and args.get('fail'):
            raise ValueError('No event 9')
        return {'ok': name}

    def ran(self):
        return [name for name, _ in self.done if not name.startswith('preparation_tool')]

    def run_loop(self, fake, text='Do it', job=JOB, **more):
        self.addCleanup(fake.close)
        kept = record.Record(self.connect, SESSION, job, lambda: '2026-12-22T10:00:00+00:00')
        return loop.run(fake.route, 'Rules', text, kept, self.act, self.stop, 'todo-1', **more)


class LoopTest(Base):
    def test_tool_then_answer(self):
        fake = FakeModel([calls('events', 1, event_ids=[1]), calls('graph', 2, _run='made up', about='Dana')], [says('Saved.')])
        result = self.run_loop(fake)
        self.assertEqual((result.status, result.text, result.rounds, result.tokens_in), ('ok', 'Saved.', 2, 200))
        sent = fake.asked[1]
        self.assertEqual([i['type'] for i in sent['input']], ['message', 'function_call', 'function_call', 'function_call_output', 'function_call_output'])
        self.assertFalse(any('id' in i or 'status' in i for i in sent['input']))
        self.assertEqual((sent['store'], sent['stream'], sent['model'], sent['prompt_cache_key']), (False, True, 'fake-model', 'todo-1'))
        self.assertEqual(dict(self.done)['events'], {'event_ids': [1], '_prep_run': JOB, '_review_read': True})
        self.assertNotIn('_run', dict(self.done)['graph'])  # the host's, taken out by run_stamp.bound; never the model's
        self.assertEqual(len([1 for name, _ in self.done if name == 'preparation_tool_result']), 2)

    def test_only_what_a_run_may_do(self):
        shell = {**calls('events', 1), 'name': 'exec'}
        broken = {**calls('events', 5), 'arguments': '{"action":'}
        fake = FakeModel([shell, calls('decide', 2, choice='complete'), calls('save_profile', 3), calls('routine_result', 4), broken], [says('Stopped.')])
        self.run_loop(fake)
        self.assertEqual(self.ran(), [])
        for item in fake.asked[1]['input'][-5:]:
            self.assertIn('error', json.loads(item['output']))

    def test_refused_by_the_service(self):
        self.refuse = {'active': False, 'reason': 'The owner changed or stopped this task. End this run.'}
        fake = FakeModel([calls('prepare', 1, body='x')], [says('Ended.')])
        self.run_loop(fake)
        self.assertEqual(self.ran(), [])
        self.assertIn('The owner changed', fake.asked[1]['input'][-1]['output'])

    def test_tool_error_goes_to_the_model(self):
        fake = FakeModel([calls('events', 1, fail=True)], [says('Not there.')])
        self.assertEqual(self.run_loop(fake).status, 'ok')
        self.assertEqual(json.loads(fake.asked[1]['input'][-1]['output']), {'error': 'No event 9'})
        self.assertEqual(self.done[-1][1]['error'], 'No event 9')

    def test_next_run_carries_on(self):
        thought = {'type': 'reasoning', 'id': 'rs_1', 'summary': [], 'encrypted_content': 'secret-thought'}
        self.run_loop(FakeModel([thought, calls('prepare', 1, body='Draft')], [says('Saved.')]))
        with self.connect() as db:
            db.execute("INSERT INTO runtime_items(session,run_id,item,at) VALUES(?,?,?,'')", (SESSION, JOB, json.dumps(calls('prepare', 7))))
        fake = FakeModel([says('Shorter.')])
        self.run_loop(fake, 'Make it shorter', 'c' * 32)
        items = fake.asked[0]['input']
        self.assertEqual([i['type'] for i in items], ['message', 'function_call', 'function_call_output', 'message', 'function_call', 'function_call_output', 'message'])
        self.assertIn('Interrupted', items[5]['output'])
        self.assertNotIn('secret-thought', json.dumps(items))
        self.assertTrue(record.known(self.connect, JOB))
        self.assertFalse(record.known(self.connect, 'd' * 32))

    def test_long_session_is_folded(self):
        big = FakeModel([calls('events', 1)], [says('Dana wants 14 chairs (event 5).')], [says('Saved.')], tokens=lambda b: 15_000 if len(b['input']) < 3 and b['tools'] else 300)
        result = self.run_loop(big, 'Do it for Dana')
        self.assertEqual((result.status, result.folds), ('ok', 1))
        self.assertEqual(big.asked[1]['tools'], [])
        after = big.asked[2]['input']
        self.assertEqual([i['type'] for i in after], ['message', 'message', 'function_call', 'function_call_output'])
        self.assertEqual(after[0]['content'][0]['text'], 'Do it for Dana')
        self.assertIn('14 chairs', after[1]['content'][0]['text'])
        with self.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM runtime_items WHERE folded=1').fetchone()[0], 3)

    def test_context_refusal_folds_once(self):
        full = (400, '{"error":{"code":"context_length_exceeded"}}')
        self.assertEqual(self.run_loop(FakeModel(full, [says('Notes.')], [says('Saved.')])).folds, 1)
        self.assertEqual(self.run_loop(FakeModel(full, [says('Notes.')], full)).error, 'context_overflow')

    def test_tries_again_only_what_can_pass(self):
        fake = FakeModel(429, 503, [says('Done.')])
        self.assertEqual((self.run_loop(fake).status, len(fake.asked)), ('ok', 3))
        fake = FakeModel(401)
        result = self.run_loop(fake)
        self.assertEqual((result.status, result.error, len(fake.asked)), ('error', 'auth_failed', 1))

    def test_broken_answer_does_nothing(self):
        def half(handler, body):
            handler.send_response(200)
            handler.end_headers()
            handler.wfile.write(b'data: ' + json.dumps({'type': 'response.output_item.done', 'item': calls('prepare', 1, body='x')}).encode() + b'\n\n')
        self.assertEqual(self.run_loop(FakeModel(half, [says('Done.')])).status, 'ok')
        self.assertEqual(self.ran(), [])

    def test_rounds_end_with_a_last_step(self):
        fake = FakeModel(*[[calls('events', n)] for n in range(1, 4)])
        result = self.run_loop(fake, rounds=2)
        self.assertEqual((result.status, result.rounds), ('ok', 3))
        self.assertEqual(fake.asked[2]['input'][-1]['role'], 'developer')

    def test_time_is_up(self):
        late = lambda handler, body: time.sleep(1.2)
        self.assertEqual(self.run_loop(FakeModel(late), seconds=1).status, 'timed_out')

    def test_stop_in_the_middle_of_an_answer(self):
        def slow(handler, body):
            handler.send_response(200)
            handler.end_headers()
            for _ in range(100):
                try:
                    handler.wfile.write(b'data: {"type":"response.in_progress"}\n\n')
                    handler.wfile.flush()
                except OSError:
                    return
                time.sleep(0.1)
        threading.Timer(0.4, self.stop.press).start()
        begun = time.monotonic()
        self.assertEqual(self.run_loop(FakeModel(slow)).status, 'aborted')
        self.assertLess(time.monotonic() - begun, 1.4)

    def test_same_tool_as_the_plugin(self):
        source = (ROOT / 'openclaw-plugin/index.ts').read_text(encoding='utf-8')
        actions = re.findall(r"'([a-z_]+)'", re.search(r'const TOOL_ACTIONS = \[(.*?)\]', source).group(1))
        self.assertEqual(list(gate.ACTIONS), [*actions, 'shop_search'])
        self.assertIn("description: '" + gate.TOOL['description'] + "'", source)
        gone = set(re.findall(r'delete args\.(\w+)', source.split('async execute(_id: string, params: any)')[1].split('return { content')[0]))
        self.assertEqual(gone, set(gate.HOST))
        rules = (ROOT / 'openclaw-plugin/review-recovery.ts').read_text(encoding='utf-8')
        reads = re.search(r"name!=='assistant_signals' \|\| \[(.*?)\]", rules).group(1)
        self.assertEqual(re.findall(r"'([a-z_]+)'", reads), list(gate.READS))


class RunnerTest(Base):
    def app(self, fake, **config):
        (self.folder / 'key').write_text('fake-key\n')
        (self.folder / 'openclaw.json').write_text(json.dumps({
            'agents': {'defaults': {'model': {'primary': 'included/fake-model'}}},
            'secrets': {'providers': {'k': {'source': 'file', 'mode': 'singleValue', 'path': str(self.folder / 'key')}}},
            'models': {'providers': {'included': {'api': 'openai-responses', 'baseUrl': fake.route.base_url, 'models': [{'id': 'fake-model'}],
                                                  'apiKey': {'source': 'file', 'provider': 'k', 'id': 'value'}}}}}))
        (self.folder / 'USER.md').write_text('Robin likes short mails.')
        return types.SimpleNamespace(config={'own_loop': True, 'openclaw_config': str(self.folder / 'openclaw.json'), 'openclaw_workspace': str(self.folder), **config},
                                     store=types.SimpleNamespace(connect=self.connect, slack_named_out=lambda result: result), action=self.act)

    def wait(self, runs):
        for _ in range(100):
            receipt = runs.handle({'action': 'status', 'job_id': JOB})
            if receipt['status'] != 'pending':
                return receipt
            time.sleep(0.05)

    def test_a_run_from_start_to_receipt(self):
        fake = FakeModel([calls('prepare', 1, body='x')], [says('Saved.')])
        self.addCleanup(fake.close)
        runs = runner.Runner(self.app(fake), lambda: dt.datetime(2026, 12, 22, 10, tzinfo=dt.timezone.utc))
        start = {'action': 'start', 'job_id': JOB, 'message': 'Do it'}
        self.assertTrue(runs.takes(start))
        self.assertEqual(runs.handle(start), {'run_id': JOB, 'status': 'admitted'})
        runs.handle(start)
        self.assertEqual(self.wait(runs), {'run_id': JOB, 'status': 'ok'})
        self.assertEqual((len(fake.asked), self.ran()[0]), (2, 'prepare'))
        self.assertIn('Robin likes short mails.', fake.asked[0]['instructions'])
        self.assertIn('# Preparation rules', fake.asked[0]['instructions'])
        again = runner.Runner(self.app(fake))
        self.assertTrue(again.takes({'action': 'status', 'job_id': JOB}))
        self.assertEqual(again.handle({'action': 'status', 'job_id': JOB})['status'], 'lost')

    def test_what_stays_with_openclaw(self):
        fake = FakeModel()
        self.addCleanup(fake.close)
        start = {'action': 'start', 'job_id': JOB, 'message': 'Do it'}
        self.assertFalse(runner.Runner(self.app(fake, own_loop=False)).takes(start))
        runs = runner.Runner(self.app(fake))
        self.assertFalse(runs.takes({**start, 'kind': 'review'}))
        self.assertFalse(runs.takes({**start, 'attachments': [{}]}))
        self.assertFalse(runs.takes({**start, 'provider': 'openai', 'model': 'gpt-6.2-sol'}))
        self.assertFalse(runs.takes({'action': 'status', 'job_id': 'e' * 32}))
        self.assertIsNone(route({'openclaw_config': str(self.folder / 'none.json')}))


if __name__ == '__main__':
    unittest.main()
