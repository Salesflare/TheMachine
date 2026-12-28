"""The Machine's own agent loop, whole: the engine (engine/, Rust) driven by the app's half (machine/engine) against a fake
model server. What it sends, what it lets a run do, how it stops, carries on, folds a long session and fails."""
import contextlib
import dataclasses
import datetime as dt
import http.server
import functools
import json
import os
import queue
import re
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
import types
import unittest
import uuid
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import engine_program  # noqa: E402
from machine.engine import finish, gate, host, kinds, runner  # noqa: E402
from machine.engine.kinds import rules  # noqa: E402
from machine.engine.route import Route, route  # noqa: E402
from machine.store import runtime_items  # noqa: E402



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

            def begins(self):
                """For a step that is a function: the answer begins, and what was asked counts as read, before the step is over."""
                self.begun = True
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b'data: {"type": "response.output_item.added", "item": {"type": "reasoning"}}\n\n')

            def do_POST(self):
                self.begun = False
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
                if not self.begun:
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
    @classmethod
    def setUpClass(cls):
        cls.program = engine_program.built()
        if not cls.program:
            raise unittest.SkipTest('no Rust here')
        cls.engine = host.Host([cls.program])

    @classmethod
    def tearDownClass(cls):
        cls.engine.close()

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.done, self.refuse, self.slow, self.answers = [], {}, 0, {}
        self.job = uuid.uuid4().hex
        with self.connect() as db:
            runtime_items.ensure(db)
            db.execute('CREATE TABLE chat_stops(job_id)')

    @contextlib.contextmanager
    def connect(self):
        """Closed by the thread that opened it, as the app's: a run's thread may still write its last line when a test ends."""
        with contextlib.closing(sqlite3.connect(self.folder / 'x.sqlite')) as db, db:
            yield db

    def act(self, name, args):
        self.done.append((name, dict(args)))
        if name == 'preparation_tool_intent':
            return self.refuse or {'active': True}
        time.sleep(self.slow)
        if name == 'events' and args.get('fail'):
            raise ValueError('No event 9')
        return self.answers.get(name, {'ok': name})

    def ran(self):
        return [name for name, _ in self.done if name not in ('preparation_tool_intent', 'preparation_tool_result', 'preparation_run_said')]

    def app(self, fake, **config):
        self.addCleanup(fake.close)
        (self.folder / 'key').write_text('fake-key\n')
        (self.folder / 'openclaw.json').write_text(json.dumps({
            'gateway': {'auth': {'mode': 'token', 'token': 'made-up'}},  # as its setup writes it: without one nobody can ask who has the browser
            'agents': {'defaults': {'model': {'primary': 'included/fake-model'}}},
            'secrets': {'providers': {'k': {'source': 'file', 'mode': 'singleValue', 'path': str(self.folder / 'key')}}},
            'models': {'providers': {'included': {'api': 'openai-responses', 'baseUrl': fake.route.base_url, 'models': [{'id': 'fake-model', 'contextWindow': 40_000}],
                                                  'apiKey': {'source': 'file', 'provider': 'k', 'id': 'value'}}}}}))
        (self.folder / 'USER.md').write_text('Robin likes short mails.')
        return types.SimpleNamespace(config={'own_loop': True, 'own_loop_browser': True, 'openclaw_config': str(self.folder / 'openclaw.json'), 'openclaw_workspace': str(self.folder), **config},
                                     store=types.SimpleNamespace(connect=self.connect, slack_named_out=lambda result: result), action=self.act)

    def asked(self, fake):
        """The model has the first request."""
        until = time.monotonic() + 20
        while not fake.asked and time.monotonic() < until:
            time.sleep(0.01)
        self.assertTrue(fake.asked)

    def wait(self, runs, job=None):
        for _ in range(400):
            receipt = runs.handle({'action': 'status', 'job_id': job or self.job})
            if receipt['status'] != 'pending':
                return receipt
            time.sleep(0.02)
        self.fail('still running')

    def go(self, fake, text='Do it', job=None, **more):
        """One run to its end: its receipt with what the engine said of it."""
        runs, job = runner.Runner(self.app(fake), self.engine), job or self.job
        kind = dataclasses.replace(kinds.KINDS['preparation'], **more)
        with mock.patch.dict(kinds.KINDS, preparation=kind) if more else contextlib.nullcontext():
            runs.handle({'action': 'start', 'job_id': job, 'session_job_id': self.job, 'message': text})
        receipt = self.wait(runs, job)
        return types.SimpleNamespace(**{**runs.runs[job].done, 'status': receipt['status'], 'error': receipt.get('error', '')})


class LoopTest(Base):
    def test_tool_then_answer(self):
        fake = FakeModel([calls('events', 1, event_ids=[1]), calls('graph', 2, _run='made up', about='Dana')], [says('Saved.')])
        result = self.go(fake)
        self.assertEqual((result.status, result.text, result.rounds, result.tokens_in), ('ok', 'Saved.', 2, 200))
        sent = fake.asked[1]
        self.assertEqual([i['type'] for i in sent['input']], ['message', 'function_call', 'function_call', 'function_call_output', 'function_call_output'])
        self.assertFalse(any('id' in i or 'status' in i for i in sent['input']))
        self.assertEqual((sent['store'], sent['stream'], sent['model'], sent['prompt_cache_key']), (False, True, 'fake-model', fake.asked[0]['prompt_cache_key']))
        self.assertEqual(dict(self.done)['events'], {'event_ids': [1], '_prep_run': self.job, '_review_read': True})
        self.assertNotIn('_run', dict(self.done)['graph'])  # the host's, taken out by run_stamp.bound; never the model's
        self.assertEqual(len([1 for name, _ in self.done if name == 'preparation_tool_result']), 2)

    def test_the_log_says_where_its_time_went(self):
        with self.assertLogs('personal-assistant', 'INFO') as logs:
            self.go(FakeModel([calls('events', 1, about='Dana'), calls('events', 2, fail=True)], [says('A secret answer.')]))
        line = next(r.getMessage() for r in logs.records if 'engine run turns' in r.getMessage())
        self.assertRegex(line, r'^engine run turns job=\w+ @\d+\.\d \d+\.\d/\d+\.\ds in=100 cached=0 out=5 assistant_signals\.events:\d+\.\d assistant_signals\.events:\d+\.\d '
                               r'\| @\d+\.\d \d+\.\d/\d+\.\ds in=100 cached=0 out=5$')

    def test_a_run_that_is_over_is_told_at_once(self):
        fake, ended = FakeModel([says('Saved.')]), []
        app = self.app(fake)
        app.preparation_ended = ended.append
        runs = runner.Runner(app, self.engine)
        runs.handle({'action': 'start', 'job_id': self.job, 'session_job_id': self.job, 'message': 'Do it'})
        self.wait(runs)
        for _ in range(100):
            if ended:
                break
            time.sleep(0.02)
        self.assertEqual(ended, [self.job])

    def test_only_what_a_run_may_do(self):
        unlisted = {**calls('events', 1), 'name': 'nodes'}
        broken = {**calls('events', 5), 'arguments': '{"action":'}
        fake = FakeModel([unlisted, calls('decide', 2, choice='complete'), calls('skills_found', 3), calls('routine_result', 4), broken], [says('Stopped.')])
        self.go(fake)
        self.assertEqual(self.ran(), [])
        for item in fake.asked[1]['input'][-5:]:
            self.assertIn('error', json.loads(item['output']))

    def test_refused_by_the_service(self):
        self.refuse = {'active': False, 'reason': 'The owner changed or stopped this task. End this run.'}
        fake = FakeModel([calls('prepare', 1, body='x')], [says('Ended.')])
        self.go(fake)
        self.assertEqual(self.ran(), [])
        self.assertIn('The owner changed', fake.asked[1]['input'][-1]['output'])

    def test_tool_error_goes_to_the_model(self):
        fake = FakeModel([calls('events', 1, fail=True)], [says('Not there.')])
        self.assertEqual(self.go(fake).status, 'ok')
        self.assertEqual(json.loads(fake.asked[1]['input'][-1]['output']), {'error': 'No event 9'})
        self.assertEqual([a['error'] for n, a in self.done if n == 'preparation_tool_result'], ['No event 9'])

    def test_next_run_carries_on(self):
        thought = {'type': 'reasoning', 'id': 'rs_1', 'summary': [], 'encrypted_content': 'secret-thought'}
        self.go(FakeModel([thought, calls('prepare', 1, body='Draft')], [says('Saved.')]))
        with self.connect() as db:
            db.execute("INSERT INTO runtime_items(session,run_id,item,at) VALUES(?,?,?,'')", (self.job, self.job, json.dumps({'type': 'call', 'id': 'call_7', 'name': gate.NAME, 'arguments': '{}'})))
        fake = FakeModel([says('Shorter.')])
        self.go(fake, 'Make it shorter', 'c' * 32)
        items = fake.asked[0]['input']
        self.assertEqual([i['type'] for i in items], ['message', 'function_call', 'function_call_output', 'message', 'function_call', 'function_call_output', 'message'])
        self.assertIn('Interrupted', items[5]['output'])
        self.assertNotIn('secret-thought', json.dumps(items))
        with self.connect() as db:
            self.assertTrue(runtime_items.known(db, self.job))
            self.assertFalse(runtime_items.known(db, 'd' * 32))

    def test_a_deleted_session(self):
        """Deleted between two runs: the next one starts without it and is told. Deleted while one works: nothing of that run is kept after."""
        self.go(FakeModel([says('Saved.')]), 'About Dana')
        with self.connect() as db:
            self.assertEqual(runtime_items.forget(db, [self.job]), 2)

        def deleted(model, body):
            with self.connect() as db:
                runtime_items.forget(db, [self.job])
            return [says('Dana again.')]
        fake = FakeModel(deleted)
        self.assertEqual(self.go(fake, 'Make it shorter', 'c' * 32).status, 'ok')
        self.assertEqual(len(fake.asked[0]['input']), 1)
        self.assertNotIn('About Dana', json.dumps(fake.asked[0]['input']))
        self.assertIn('no longer here', json.dumps(fake.asked[0]['input']))
        with self.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM runtime_items').fetchone()[0], 0)

    def test_deleted_before_its_first_line_is_kept(self):
        with self.connect() as db:
            runtime_items.open_run(db, self.job, 'c' * 32, 'preparation', None, None, '')
            runtime_items.forget(db, [self.job])
        for _ in range(2):  # the second as after a restart of the app
            runtime_items.Record(self.connect, 'c' * 32, self.job, lambda: '').add([{'type': 'message', 'role': 'user', 'text': 'About Dana'}])
        with self.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM runtime_items').fetchone()[0], 0)

    def test_deleted_while_a_line_is_being_kept(self):
        real = runtime_items.cleaned

        def cleaned(item):
            with self.connect() as other:
                runtime_items.forget(other, [self.job])
            return real(item)
        with self.connect() as db:
            runtime_items.open_run(db, self.job, self.job, 'preparation', None, None, '')
        with mock.patch.object(runtime_items, 'cleaned', cleaned):
            runtime_items.Record(self.connect, self.job, self.job, lambda: '').add([{'type': 'message', 'role': 'user', 'text': 'About Dana'}])
        with self.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM runtime_items').fetchone()[0], 0)

    def test_what_is_kept_is_what_was_sent(self):
        """The next run sends the same bytes again, so the model's prompt cache holds them (journal_scrub's dedupe_key)."""
        first, second = FakeModel([says('Saved.')]), FakeModel([says('Shorter.')])
        self.go(first, 'Do it. Card: {"dedupe_key":"eval:d01","title":"Chairs"}')
        self.go(second, 'Shorter', 'c' * 32)
        self.assertEqual(second.asked[0]['input'][0], first.asked[0]['input'][0])

    def test_long_session_is_folded(self):
        big = FakeModel([calls('events', 1)], [says('Dana wants 14 chairs (event 5).')], [says('Saved.')], tokens=lambda b: 30_000 if len(b['input']) < 3 and 'tool_choice' not in b else 300)
        result = self.go(big, 'Do it for Dana')
        self.assertEqual((result.status, result.folds), ('ok', 1))
        self.assertEqual((big.asked[1]['tool_choice'], big.asked[1]['tools']), ('none', big.asked[0]['tools']))
        after = big.asked[2]['input']
        self.assertEqual([i['type'] for i in after], ['message', 'message', 'function_call', 'function_call_output'])
        self.assertEqual(after[0]['content'][0]['text'], 'Do it for Dana')
        self.assertIn('14 chairs', after[1]['content'][0]['text'])
        with self.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM runtime_items WHERE folded=1').fetchone()[0], 3)

    def test_the_last_steps_stay_word_for_word_when_folded(self):
        """As many whole steps as fit in an eighth of the context, and never a result without its call."""
        step = lambda n, *more: [calls('events', n, query=f'step {n} ' + 'x' * 3000), *more]
        fake = FakeModel(step(1), step(2), step(3), step(4, calls('graph', 9, about='Dana')), step(5), step(6), [says('Notes of steps 1 and 2.')], [says('Saved.')],
                         tokens=lambda b: 30_000 if len(b['input']) == 13 and 'tool_choice' not in b else 300)
        result = self.go(fake)
        self.assertEqual((result.status, result.folds), ('ok', 1))
        after = fake.asked[-1]['input']
        self.assertEqual([i.get('call_id') for i in after], [None, None, 'call_3', 'call_3', 'call_4', 'call_9', 'call_4', 'call_9', 'call_5', 'call_5', 'call_6', 'call_6'])
        self.assertIn('Notes of steps 1 and 2', json.dumps(after[1]))

    def test_context_refusal_folds_once(self):
        """Then what the fold left is cut (test_engine_fold.py), and after that it is over."""
        full = (400, '{"error":{"code":"context_length_exceeded"}}')
        self.assertEqual(self.go(FakeModel(full, [says('Notes.')], [says('Saved.')])).folds, 1)
        self.assertEqual(self.go(FakeModel(full, [says('Notes.')], full, full), job='c' * 32).error, 'context_overflow')

    def test_tries_again_only_what_can_pass(self):
        fake = FakeModel(429, 503, [says('Done.')])
        self.assertEqual((self.go(fake).status, len(fake.asked)), ('ok', 3))
        fake = FakeModel(401)
        result = self.go(fake, job='c' * 32)
        self.assertEqual((result.status, result.error, len(fake.asked)), ('error', 'auth_failed', 1))

    def test_broken_answer_does_nothing(self):
        def half(handler, body):
            handler.send_response(200)
            handler.end_headers()
            handler.wfile.write(b'data: ' + json.dumps({'type': 'response.output_item.done', 'item': calls('prepare', 1, body='x')}).encode() + b'\n\n')
        self.assertEqual(self.go(FakeModel(half, [says('Done.')])).status, 'ok')
        self.assertEqual(self.ran(), [])

    def test_rounds_end_with_a_last_step(self):
        fake = FakeModel(*[[calls('events', n)] for n in range(1, 4)])
        result = self.go(fake, rounds=2)
        self.assertEqual((result.status, result.rounds), ('ok', 3))
        self.assertEqual(fake.asked[2]['input'][-1]['role'], 'developer')

    def test_a_clean_save_ends_the_run(self):
        """No further model call for a "saved". Anything the model must react to or say still goes to it."""
        saved = {'status': 'prepared', 'note': 'Result saved. The service itself executed nothing.', 'title': 'Chairs'}
        self.answers['prepare'] = saved
        fake = FakeModel([calls('graph', 1, node_id='x'), calls('prepare', 2, body='Draft')])
        result = self.go(fake)
        self.assertEqual((result.status, len(fake.asked), self.ran()), ('ok', 1, ['graph', 'prepare']))
        for n, more in enumerate(({**saved, 'title_note': 'Title not changed'}, {**saved, 'not_applied': ['due']}, {**saved, 'note': saved['note'] + ' Tell them how it comes back'},
                                  {**saved, 'status': 'held'}, {'status': 'held', 'note': 'Saved and held: it goes to the owner by itself once'}, {'something': 'new'},
                                  {**saved, 'procedure': 'not kept: only a run that got its task done teaches a skill'}, {**saved, 'doc_created': 'waits for the owner'},
                                  {**saved, 'skill_hint': 'shown'}, {**saved, 'auto_merge': 'queued'}, {'status': 'prepared', 'replayed': True})):
            self.answers['prepare'] = more
            fake = FakeModel([calls('prepare', 1, body='Draft')], [says('Saved.')])
            self.go(fake, job=f'{n}' * 32)
            self.assertEqual(len(fake.asked), 2, more)
        self.answers['prepare'] = saved
        fake = FakeModel([calls('events', 1, fail=True), calls('prepare', 2, body='Draft')], [says('Saved.')])
        self.go(fake, job='a' * 32)
        self.assertEqual(len(fake.asked), 2)  # a step beside it failed: the model sees that

    def test_a_save_that_did_more_ends_the_run_too(self):
        """A skill or a way of working kept with it, a new doc: said in fixed words that ask nothing. They are the app's own, word for word."""
        saved = {'status': 'prepared', 'note': 'Result saved. The service itself executed nothing.', 'title': 'Chairs'}
        source = ''.join((ROOT / 'machine/app' / name).read_text() for name in ('card_actions.py', 'learned_skills.py'))
        for n, (field, words) in enumerate(finish.DONE_TOO.items()):
            self.assertIn(f"'{words}'", source)
            self.answers['prepare'] = {**saved, field: words}
            fake = FakeModel([calls('prepare', 1, body='Draft')], [says('Saved.')])
            self.go(fake, job=f'{n}' * 32)
            self.assertEqual(len(fake.asked), 1, field)

    def test_words_into_a_running_run(self):
        """What the owner says meanwhile is in its next model call, also when it was about to end."""
        def during(handler, body):
            self.engine.send({'type': 'tell', 'run': self.job, 'text': 'Make it 14 chairs'})
            time.sleep(0.2)
            return [says('Saved.')]
        fake = FakeModel(during, [says('Saved with 14.')])
        runs = runner.Runner(self.app(fake), self.engine)
        runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
        self.assertEqual(self.wait(runs)['status'], 'ok')
        self.assertEqual((runs.runs[self.job].done['text'], fake.asked[1]['input'][-1]['content'][0]['text']), ('Saved with 14.', 'Make it 14 chairs'))

    def engine_run(self, fake, answers=(), **told):
        """A run straight on the engine, without the app's half: its lines, with an answer to each `route` line."""
        self.addCleanup(fake.close)
        lines, over, answers, job = [], threading.Event(), list(answers), uuid.uuid4().hex

        def hear(said):
            lines.append(said)
            if said['type'] == 'route':
                self.engine.send({'type': 'route', 'run': job, 'route': answers.pop(0)})
            if said['type'] == 'done':
                over.set()
        self.engine.start(job, {'route': fake.route.told(), 'message': 'x', 'tries': 1, **told}, hear)
        self.assertTrue(over.wait(10))
        return lines

    def test_another_model_or_token_in_the_middle(self):
        other = FakeModel([says('Here.')])
        self.addCleanup(other.close)
        done = self.engine_run(FakeModel(401, 401), [{**other.route.told(), 'model': 'second'}], routes=True)[-1]
        self.assertEqual((done['status'], done['text'], other.asked[0]['model']), ('ok', 'Here.', 'second'))
        self.assertEqual(self.engine_run(FakeModel(401), [None], routes=True)[-1]['error'], 'auth_failed')
        self.assertNotIn('route', [line['type'] for line in self.engine_run(FakeModel(401))])
        self.assertNotIn('route', [line['type'] for line in self.engine_run(FakeModel(400), routes=True)])  # a refusal is the same everywhere

    def test_one_answer_only(self):
        """No tools, no rules, no notes: the fields stay out, a cut answer says so and a too long one ends."""
        fake = FakeModel([says('Half')])
        self.assertFalse(self.engine_run(fake)[-1]['cut'])
        self.assertFalse({'tools', 'instructions', 'prompt_cache_key'} & set(fake.asked[0]))
        long = FakeModel((400, '{"error":{"code":"context_length_exceeded"}}'), [says('Notes.')])
        self.assertEqual((self.engine_run(long)[-1]['error'], len(long.asked)), ('context_overflow', 1))

    def test_an_engine_of_another_protocol(self):
        script = self.folder / 'other.py'
        script.write_text("import sys\nprint('{\"type\": \"ready\", \"protocol\": 99}', flush=True)\nsys.stdin.read()\n")
        with mock.patch.object(host, 'READY', 1), self.assertLogs('personal-assistant', 'ERROR'), self.assertRaises(RuntimeError):
            host.Host([sys.executable, str(script)]).running()

    def test_time_is_up(self):
        late = lambda handler, body: time.sleep(1.2)
        self.assertEqual(self.go(FakeModel(late), seconds=1).status, 'timed_out')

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
        fake = FakeModel(slow)
        runs = runner.Runner(self.app(fake), self.engine)
        runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
        self.asked(fake)
        time.sleep(0.4)
        begun = time.monotonic()
        self.assertEqual(runs.handle({'action': 'stop', 'job_id': self.job})['status'], 'aborted')
        self.assertLess(time.monotonic() - begun, 5)  # the answer goes on for 10 s

    def test_a_stopped_answer_is_counted_by_its_size(self):
        """The provider bills what it read, also when it never got to say how much."""
        fake = FakeModel([calls('events', 1)], lambda handler, body: time.sleep(5))
        result = self.go(fake, 'Do it. ' + 'word ' * 3000, seconds=1)
        self.assertEqual(result.status, 'timed_out')
        self.assertGreater(result.tokens_in, 100 + 4000)

    def test_each_request_only_adds_to_the_one_before(self):
        """Otherwise the provider's cache misses, and every call of a run is paid in full (idea: nanopi's cache test)."""
        fake = FakeModel([calls('events', 1)], [calls('events', 2)], [says('Done.')])
        self.assertEqual(self.go(fake, 'Do it').status, 'ok')
        for before, after in zip(fake.asked, fake.asked[1:]):
            self.assertEqual(after['input'][:len(before['input'])], before['input'])
            self.assertEqual([after[k] for k in ('instructions', 'tools', 'prompt_cache_key')], [before[k] for k in ('instructions', 'tools', 'prompt_cache_key')])

    def test_nothing_after_stop(self):
        self.slow = 0.5
        fake = FakeModel([calls('events', 1), calls('prepare', 2, body='x')])
        runs = runner.Runner(self.app(fake), self.engine)
        runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
        while not self.ran():
            time.sleep(0.01)
        self.assertEqual(runs.handle({'action': 'stop', 'job_id': self.job})['status'], 'aborted')
        time.sleep(1)
        self.assertEqual((self.ran(), len(fake.asked)), (['events'], 1))

    def test_nothing_between_the_owners_stop_and_the_end(self):
        self.slow = 0.5
        fake = FakeModel([calls('events', 1), calls('prepare', 2, body='x')], [calls('graph', 3)], [says('Done.')])
        runs = runner.Runner(self.app(fake), self.engine)
        runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
        while not self.ran():
            time.sleep(0.01)
        runs.halt(self.job)
        runs.halt('not-a-run')
        time.sleep(1.5)
        self.assertEqual(self.ran(), ['events'])
        self.assertEqual(runs.handle({'action': 'stop', 'job_id': self.job})['status'], 'aborted')

    def test_its_tools_let_go_once_when_it_is_over(self):
        """A run stuck on the owner says so (its browser tabs stay); one that is stopped lets go while its tool is still busy."""
        self.answers = {'prepare': {'status': 'prepared'}, 'preparation_blocked': {'status': 'blocked'}}
        for action, blocked in (('prepare', False), ('preparation_blocked', True)):
            with mock.patch.object(runner.tools, 'close') as close:
                job = uuid.uuid4().hex
                self.go(FakeModel([calls(action, 1, body='x')]), job=job)
                time.sleep(0.3)
            self.assertEqual([(c.args[0].job, c.args[1]) for c in close.call_args_list], [(job, blocked)])
        self.done, self.slow = [], 5
        runs = runner.Runner(self.app(FakeModel([calls('graph', 1)])), self.engine)
        with mock.patch.object(runner.tools, 'close') as close:
            runs.handle({'action': 'start', 'job_id': uuid.uuid4().hex, 'message': 'Do it'})
            while not self.ran():
                time.sleep(0.01)
            begun, job = time.monotonic(), next(iter(runs.runs))
            runs.handle({'action': 'stop', 'job_id': job})
            while not close.called:
                time.sleep(0.01)
            self.assertLess(time.monotonic() - begun, 4)  # its tool is busy for 5 s
            time.sleep(5)
        self.assertEqual(close.call_count, 1)

    def test_what_stays_with_openclaw(self):
        """A try again after our model gave no answer, when OpenClaw has a fallback that doesn't run here; and an owner's setting we don't follow."""
        app, again = self.app(FakeModel()), {'action': 'start', 'job_id': 'c' * 32, 'session_job_id': self.job, 'provider': 'included', 'model': 'fake-model', 'message': 'Again'}
        runs = runner.Runner(app, self.engine)
        for error, there, ours in ((None, True, True), ('provider_error', True, False), ('provider_error', False, True), ('timed_out', True, True)):
            with self.connect() as db:
                runtime_items.open_run(db, self.job, self.job, 'preparation', 'included', 'fake-model', '2026-12-10')
                runtime_items.mark(db, self.job, status='error' if error else 'ok', error=error)
            with mock.patch.object(runner, 'more_there', lambda *_: there), self.subTest(error=error, there=there):
                self.assertEqual(runs.takes(again), ours)
        settings = json.loads((self.folder / 'openclaw.json').read_text())
        (self.folder / 'openclaw.json').write_text(json.dumps({**settings, 'tools': {'deny': ['personal-assistant-bridge']}}))
        self.assertFalse(runs.takes({**again, 'session_job_id': 'c' * 32}))

    def test_several_runs_at_once(self):
        together = threading.Barrier(4, timeout=20)

        def later(handler, body):
            together.wait()  # no answer until all four have asked
            return [says(body['input'][-1]['content'][0]['text'])]
        fake = FakeModel(*[later] * 4)
        runs, jobs = runner.Runner(self.app(fake), self.engine), [uuid.uuid4().hex for _ in range(4)]
        for job in jobs:
            runs.handle({'action': 'start', 'job_id': job, 'message': job})
        self.assertEqual([self.wait(runs, job)['status'] for job in jobs], ['ok'] * 4)
        self.assertEqual([runs.runs[job].done['text'] for job in jobs], jobs)
        self.assertFalse(together.broken)

    def test_the_engine_gone(self):
        """Killed in the middle: the program is brought back and the run goes on from its record, and so does the next start."""
        engine = host.Host([self.program])
        self.addCleanup(engine.close)
        fake = FakeModel(lambda handler, body: time.sleep(3), [says('Done.')], [says('Done.')])
        runs = runner.Runner(self.app(fake), engine)
        runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
        self.asked(fake)
        time.sleep(0.3)
        engine.proc.kill()
        self.assertEqual(self.wait(runs)['status'], 'ok')
        job = uuid.uuid4().hex
        runs.handle({'action': 'start', 'job_id': job, 'message': 'Again'})
        self.assertEqual(self.wait(runs, job)['status'], 'ok')
        self.assertEqual(len(fake.asked), 3)

    def test_started_again_at_once(self):
        """The same run, right after its `done` (it was told what is still open): never dropped."""
        fake = FakeModel(*[[says('Done.')]] * 60)
        self.addCleanup(fake.close)
        told = {'route': {'base_url': fake.route.base_url, 'key': 'fake-key', 'model': 'm', 'window': 9000}, 'instructions': '', 'items': [], 'message': 'x', 'tools': []}
        said, run = queue.SimpleQueue(), uuid.uuid4().hex
        for _ in range(60):
            self.engine.start(run, told, lambda line: line['type'] == 'done' and said.put(line['status']))
            self.assertEqual(said.get(timeout=10), 'ok')

    def test_the_app_gone(self):
        """Its stdin closed: the engine ends at once, also with a call waiting for an answer."""
        fake = FakeModel([calls('prepare', 1, body='x')])
        self.addCleanup(fake.close)
        proc = subprocess.Popen([self.program], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, env={})
        self.addCleanup(proc.stdout.close)
        told = {'type': 'start', 'run': 'r', 'route': {'base_url': fake.route.base_url, 'key': 'fake-key', 'model': 'm', 'window': 9000}, 'instructions': '', 'items': [], 'message': 'x', 'tools': [gate.TOOL]}
        proc.stdin.write(json.dumps(told) + '\n')
        proc.stdin.flush()
        while json.loads(proc.stdout.readline())['type'] != 'call':
            pass
        proc.stdin.close()
        self.assertEqual(proc.wait(15), 0)  # the call it waits for is never answered
        self.assertEqual(len(fake.asked), 1)

    def test_the_key_stays_in_the_pipe(self):
        fake = FakeModel(lambda handler, body: time.sleep(0.6), [says('Done.')])
        runs = runner.Runner(self.app(fake), self.engine)
        runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
        time.sleep(0.2)
        proc = Path(f'/proc/{self.engine.proc.pid}')
        if proc.exists():
            self.assertNotIn(b'fake-key', (proc / 'cmdline').read_bytes() + (proc / 'environ').read_bytes())
        self.wait(runs)
        with self.connect() as db:
            self.assertNotIn('fake-key', '\n'.join(db.iterdump()))

    def test_same_tool_as_the_plugin(self):
        source = (ROOT / 'openclaw-plugin/index.ts').read_text(encoding='utf-8')
        actions = re.findall(r"'([a-z_]+)'", re.search(r'const TOOL_ACTIONS = \[(.*?)\]', source).group(1))
        more = re.findall(r"'([a-z_]+)'", re.search(r'toDoRun \? \[\.\.\.TOOL_ACTIONS, (.*?)\]', source).group(1))  # a to-do's run has these as well
        self.assertEqual(list(gate.ACTIONS), [*actions, *more])
        self.assertIn("description: '" + gate.TOOL['description'] + "'", source)
        gone = set(re.findall(r'delete args\.(\w+)', source.split('async execute(_id: string, params: any)')[1].split('return { content')[0]))
        self.assertEqual(gone, set(gate.HOST))
        rules = (ROOT / 'openclaw-plugin/review-recovery.ts').read_text(encoding='utf-8')
        reads = re.search(r"name!=='assistant_signals' \|\| \[(.*?)\]", rules).group(1)
        self.assertEqual(re.findall(r"'([a-z_]+)'", reads), list(gate.READS))


class StartMessage(unittest.TestCase):
    def test_the_same_rules_first_and_only_for_tools_it_has(self):
        """Two to-dos share the long start of their message (the model's prompt cache); this job, its ids and the time come after."""
        from machine.app import preparation
        said = [preparation.preparation_prompt({'job_id': c * 32, 'suggestion_id': c * 16}, fact, {}, tools={'assistant_signals'}) for c, fact in (('a', ''), ('b', 'Robin has 14 chairs.'))]
        shared = os.path.commonprefix(said)
        self.assertGreater(len(shared), 12_000)
        self.assertNotIn('it is now', shared)
        for text, own in zip(said, 'ab'):
            self.assertIn(f'suggestion_id={own * 16}, job_id={own * 32}', text)
            self.assertNotIn('assistant_browser_step', text)
        self.assertIn('assistant_browser_step', preparation.preparation_prompt({'job_id': 'a' * 32, 'suggestion_id': 'a' * 16}, '', {}))


    def test_rules_only_for_tools_it_has(self):
        whole = (runner.ROOT / 'PREPARATION.md').read_text()
        lines = whole.split('\n')
        for part in rules.PARTS:
            self.assertEqual(lines.count(part), 1, part)
        for begin in rules.LINES:
            self.assertEqual(sum(line.startswith(begin) for line in lines), 1, begin)
        self.assertEqual(rules.fitting(whole, {'browser', 'exec', rules.GOG}), functools.reduce(lambda text, change: text.replace(*change), [(words, '') for words in rules.NOT_HERE] + list(rules.OTHERWISE), whole))  # all but what is told to OpenClaw alone
        for words in (*rules.NOT_HERE, rules.OTHERWISE[0][0]):
            self.assertEqual(whole.count(words), 1, words)
        less = rules.fitting(whole, {'assistant_signals'})
        self.assertLess(len(less), len(whole) - 5000)
        left_out = [line for line in lines if line and line not in less.split('\n')]
        self.assertFalse([line for line in left_out if line.startswith('## ') and line != '## Browser'], left_out)
        for stays in ('## Authority', '## Get it right the first time', '### The last step: Submit, Pay, Book…', '- When the step posts a message', '## Saving'):
            self.assertIn('\n' + stays, less)


class RunnerTest(Base):
    def test_a_run_from_start_to_receipt(self):
        fake = FakeModel([calls('prepare', 1, body='x')], [says('Saved.')])
        runs = runner.Runner(self.app(fake), self.engine, lambda: dt.datetime(2026, 12, 22, 10, tzinfo=dt.timezone.utc))
        start = {'action': 'start', 'job_id': self.job, 'message': 'Do it'}
        self.assertTrue(runs.takes(start))
        self.assertEqual(runs.handle(start), {'run_id': self.job, 'status': 'admitted'})
        runs.handle(start)
        self.assertEqual(self.wait(runs), {'run_id': self.job, 'status': 'ok'})
        self.assertEqual((len(fake.asked), self.ran()), (2, ['prepare']))
        self.assertIn('Robin likes short mails.', fake.asked[0]['instructions'])
        self.assertIn('# Preparation rules', fake.asked[0]['instructions'])
        again = runner.Runner(self.app(fake), self.engine)
        self.assertTrue(again.takes({'action': 'status', 'job_id': self.job}))
        self.assertEqual(again.handle({'action': 'status', 'job_id': self.job})['status'], 'ok')  # as its record says, after a restart

    def test_each_model_call_reaches_the_timing_line_and_is_no_action_of_the_run(self):
        fake, told = FakeModel([calls('prepare', 1, body='x')], [says('Saved.')]), []
        app = self.app(fake)
        app.preparation_model_call_action = lambda name, args: told.append((name, args))
        runs = runner.Runner(app, self.engine)
        runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
        self.assertEqual(self.wait(runs)['status'], 'ok')
        self.assertEqual(self.ran(), ['prepare'])
        self.assertEqual([(name, args['job_id'], args['ok']) for name, args in told], [('preparation_model_call', self.job, True)] * 2)
        self.assertTrue(all(args['first_byte_ms'] is not None and args['duration_ms'] is not None for _, args in told))

    def test_an_earlier_save_kept_by_a_fold_is_not_the_end_of_this_run(self):
        """The app ended just after a long chat was folded: the last step kept is the save of the run before."""
        fake = FakeModel([says('Changed as you asked.')])
        save, kind = json.dumps({'action': 'prepare', 'args': {}}), kinds.KINDS['preparation']
        later = lambda: dt.datetime.now(dt.timezone.utc).isoformat()  # noqa: E731
        with self.connect() as db:
            runtime_items.open_run(db, self.job, 'c' * 32, kind.name, None, None, later())
        kept = runtime_items.Record(self.connect, 'c' * 32, self.job, later)
        steps = [{'type': 'message', 'role': 'user', 'text': 'Make it shorter'}, {'type': 'message', 'role': 'user', 'text': 'Your notes of the work so far: …'},
                 {'type': 'call', 'id': 'call_0', 'name': gate.NAME, 'arguments': json.dumps({'action': 'events'})}, {'type': 'result', 'call': 'call_0', 'output': '{}'},
                 {'type': 'call', 'id': 'call_1', 'name': gate.NAME, 'arguments': save}, {'type': 'result', 'call': 'call_1', 'output': '{"status": "prepared"}'}]
        kept.add(steps[:1])
        kept.fold(steps)
        self.assertEqual(kept.items(), steps)
        runs = runner.Runner(self.app(fake), self.engine)
        self.assertEqual(self.wait(runs)['status'], 'ok')
        self.assertEqual(len(fake.asked), 1)  # it went on, and only then ended

    def test_half_an_emoji_in_an_answer_does_not_silence_the_run(self):
        """A page or a service that cuts a text in the middle of an emoji: no pipe and no database takes that half."""
        self.answers['events'] = {'text': 'See you there \ud83d'}
        fake = FakeModel([calls('events', 1, query='x\ud83d')], [says('Read it.')])
        runs = runner.Runner(self.app(fake), self.engine)
        runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
        self.assertEqual(self.wait(runs)['status'], 'ok')
        self.assertIn('See you there \ufffd', json.dumps(fake.asked[1]['input'], ensure_ascii=False))

    def test_a_start_the_database_refused_can_be_made_again(self):
        """It read as running for good: known here, and followed by nobody."""
        fake = FakeModel([says('Done.')])
        runs, start = runner.Runner(self.app(fake), self.engine), {'action': 'start', 'job_id': self.job, 'message': 'Do it'}
        with mock.patch.object(runs, 'ask', side_effect=sqlite3.OperationalError('database is locked')), self.assertRaises(sqlite3.OperationalError):
            runs.handle(start)
        self.assertEqual(runs.handle(start)['status'], 'admitted')
        self.assertEqual((self.wait(runs)['status'], len(fake.asked)), ('ok', 1))

    def test_a_count_the_database_refused_costs_no_run(self):
        fake, busy = FakeModel([calls('events')], [says('Done.')]), sqlite3.OperationalError('database is locked')
        runs = runner.Runner(self.app(fake), self.engine)
        with mock.patch.object(runner.model_use, 'asked', side_effect=busy), mock.patch.object(runner.model_use, 'called', side_effect=busy):
            runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
            self.assertEqual(self.wait(runs)['status'], 'ok')

    def test_a_run_that_is_over_keeps_nothing_it_read(self):
        """The app keeps its runs until it stops: with all they read that was some megabytes for each."""
        fake = FakeModel([calls('events')], [says('Done.')])
        runs = runner.Runner(self.app(fake), self.engine)
        runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
        self.assertEqual(self.wait(runs)['status'], 'ok')
        run, until = runs.runs[self.job], time.monotonic() + 10
        while run.read and time.monotonic() < until:  # the thread that follows it ends just after
            time.sleep(0.01)
        self.assertEqual((run.read, run.before, run.outputs), ([], (), {}))

    def test_what_stays_with_openclaw(self):
        fake = FakeModel()
        start = {'action': 'start', 'job_id': self.job, 'message': 'Do it'}
        self.assertFalse(runner.Runner(self.app(fake, own_loop=False), self.engine).takes(start))
        runs = runner.Runner(self.app(fake), self.engine)
        self.assertFalse(runs.takes({**start, 'kind': 'routine'}))
        self.assertFalse(runs.takes({**start, 'attachments': [{'type': 'image', 'mimeType': 'image/png', 'fileName': 'a.png', 'content': 'AAAA'}]}))  # a model not known to read pictures
        self.assertFalse(runs.takes({**start, 'provider': 'openai', 'model': 'gpt-6.2-sol'}))
        self.assertFalse(runs.takes({'action': 'status', 'job_id': 'e' * 32}))
        self.assertIsNone(route({'openclaw_config': str(self.folder / 'none.json')}))

    def test_a_start_openclaw_was_given_stays_there(self):
        """Its answer came too late, and meanwhile our engine could do it: the same start again is not a second run."""
        app = self.app(FakeModel())
        runs, start = runner.Runner(app, self.engine), {'action': 'start', 'job_id': self.job, 'message': 'Do it'}
        self.assertTrue(runs.takes(start))
        runs.elsewhere[self.job] = True  # as App.preparation_gateway does when it hands one over
        self.assertFalse(runs.takes(start))
        self.assertTrue(runs.takes({**start, 'job_id': 'd' * 32}))
        with mock.patch.dict(app.config, openclaw_off='lean'):  # nobody else to do it
            self.assertTrue(runs.takes(start))

    def test_an_ended_sign_in_is_the_owners_to_mend(self):
        runs = runner.Runner(self.app(FakeModel(401)), self.engine)
        runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
        self.assertEqual(self.wait(runs), {'run_id': self.job, 'status': 'error', 'error': 'auth_failed', 'error_phase': 'model', 'reason': 'auth_failed'})

    def test_this_computer_itself_is_never_asked_through_a_proxy(self):
        with mock.patch.dict(os.environ, {'http_proxy': 'http://127.0.0.1:9', 'NO_PROXY': 'example.org'}):
            os.environ.pop('no_proxy', None)
            engine = host.Host(self.engine.command)
        self.addCleanup(engine.close)
        self.assertEqual(engine.env['no_proxy'], 'example.org,127.0.0.1,localhost,::1')
        fake = FakeModel([says('Here.')])
        runs = runner.Runner(self.app(fake), engine)
        runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
        self.assertEqual((self.wait(runs)['status'], len(fake.asked)), ('ok', 1))

    def test_no_program(self):
        """Not there: nothing ran and nothing is kept of it, so the run goes to OpenClaw."""
        runs = runner.Runner(self.app(FakeModel()), host.Host([str(self.folder / 'none')]))
        self.assertIsNone(runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'}))
        self.assertFalse(runs.takes({'action': 'status', 'job_id': self.job}))


if __name__ == '__main__':
    unittest.main()
