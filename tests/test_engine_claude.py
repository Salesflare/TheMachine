"""A run on the owner's Claude plan (machine/engine/claude_program.py): the runner as it is, with the `claude` program in the
place of our engine, a made-up Claude API and a made-up sign-in. Nothing leaves this computer."""
import base64
import dataclasses
import http.server
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
import types
import unittest
import urllib.error
import urllib.request
import uuid
import zlib
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import model_check  # noqa: E402
import test_own_loop  # noqa: E402
import timeutil  # noqa: E402
from machine import claude_plan, openclaw_switch  # noqa: E402
from machine.app.workers import WorkersApp  # noqa: E402
from machine.engine import claude_program, gate, kinds, route as routes, runner, trial  # noqa: E402
from machine.engine.tools import documents, search  # noqa: E402
from assistant import Store  # noqa: E402
from machine.store import runtime_items  # noqa: E402

REAL = os.environ.get('CLAUDE_PROGRAM')


def asks(id_=1, action='events', **args):
    return {'type': 'tool_use', 'id': f'toolu_{id_}', 'name': claude_program.PREFIX + gate.NAME, 'input': {'action': action, 'args': args}}


class FakeClaude:
    """Answers each request with the next of `script`: a list of texts and calls, or (status, body, headers)."""

    def __init__(self, *script, slow=0.0, model=None):  # model: the one that answers, whatever was asked for
        self.script, self.asked, self.heads, fake = list(script), [], [], self
        self.refuses = lambda model: None  # what it says to every request for a model, for the program may ask twice

        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self, *_):
                pass

            def do_HEAD(self):
                self.send_response(200)
                self.end_headers()

            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
                if 'count_tokens' in self.path:
                    return self.send_error(404)
                if any(str(t.get('type', '')).startswith('web_search') for t in body.get('tools') or ()):  # what its search asks of Claude
                    return self.searched(body)
                fake.asked.append(body)
                fake.heads.append({k.lower(): v for k, v in self.headers.items()})
                step = fake.refuses(body['model']) or (fake.script.pop(0) if fake.script else ['Done.'])
                if isinstance(step, tuple):
                    self.send_response(step[0])
                    for name, value in (step[2] if len(step) > 2 else {}).items():
                        self.send_header(name, value)
                    self.send_header('Content-Type', 'application/json')
                    self.end_headers()
                    return self.wfile.write(json.dumps({'type': 'error', 'error': {'type': 'x', 'message': step[1]}}).encode())
                self.send_response(200)
                self.send_header('Content-Type', 'text/event-stream')
                self.end_headers()
                self.say('message_start', message={'id': f'msg_{len(fake.asked)}', 'type': 'message', 'role': 'assistant', 'model': model or body['model'], 'content': [], 'stop_reason': None, 'stop_sequence': None,
                                                   'usage': {'input_tokens': 10, 'cache_creation_input_tokens': 20, 'cache_read_input_tokens': 70, 'output_tokens': 1}})
                cut = step[-1] is None
                for at, block in enumerate(b for b in step if b is not None):
                    text = isinstance(block, str)
                    self.say('content_block_start', index=at, content_block={'type': 'text', 'text': ''} if text else {**block, 'input': {}})
                    for piece in block.replace(' ', ' |').split('|') if text else [json.dumps(block['input'])]:
                        self.say('content_block_delta', index=at, delta={'type': 'text_delta', 'text': piece} if text else {'type': 'input_json_delta', 'partial_json': piece})
                        time.sleep(slow)
                    self.say('content_block_stop', index=at)
                why = 'max_tokens' if cut else 'tool_use' if any(isinstance(b, dict) for b in step) else 'end_turn'
                self.say('message_delta', delta={'stop_reason': why, 'stop_sequence': None}, usage={'output_tokens': 5})
                self.say('message_stop')

            def searched(self, body):
                self.send_response(200)
                self.send_header('Content-Type', 'text/event-stream')
                self.end_headers()
                self.say('message_start', message={'id': 'msg_s', 'type': 'message', 'role': 'assistant', 'model': body['model'], 'content': [], 'stop_reason': None, 'stop_sequence': None, 'usage': {'input_tokens': 5, 'output_tokens': 1}})
                found = [{'type': 'web_search_result', 'title': 'A', 'url': 'https://a.example/', 'encrypted_content': 'x', 'page_age': None}]
                for at, block in enumerate(({'type': 'server_tool_use', 'id': 'srvtoolu_1', 'name': 'web_search', 'input': {}}, {'type': 'web_search_tool_result', 'tool_use_id': 'srvtoolu_1', 'content': found})):
                    self.say('content_block_start', index=at, content_block=block)
                    self.say('content_block_stop', index=at)
                self.say('message_delta', delta={'stop_reason': 'end_turn', 'stop_sequence': None}, usage={'output_tokens': 5})
                self.say('message_stop')

            def say(self, kind, **more):
                self.wfile.write(f'event: {kind}\ndata: {json.dumps({"type": kind, **more})}\n\n'.encode())
                self.wfile.flush()

        class Server(http.server.ThreadingHTTPServer):
            daemon_threads = True

            def handle_error(self, *_):
                pass
        self.server = Server(('127.0.0.1', 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def close(self):
        self.server.shutdown()
        self.server.server_close()


def results(body):
    return [c for m in body['messages'] if m['role'] == 'user' and isinstance(m['content'], list) for c in m['content'] if c['type'] == 'tool_result']


def without_marks(messages):
    """Without where the provider keeps it, and a text as the one block it is: neither is part of what it compares."""
    return [{'role': m['role'], 'content': [{k: v for k, v in b.items() if k != 'cache_control'} for b in ([{'type': 'text', 'text': m['content']}] if isinstance(m['content'], str) else m['content'])]} for m in messages]


def start_text(body):
    given = body['messages'][0]['content']
    return given if isinstance(given, str) else given[0]['text']


class ClaudeTest(test_own_loop.Base):
    @classmethod
    def setUpClass(cls):
        cls.engine = types.SimpleNamespace(start=mock.Mock(side_effect=AssertionError('our own engine')), send=mock.Mock(side_effect=AssertionError('our own engine')))

    @classmethod
    def tearDownClass(cls):
        pass

    def setUp(self):
        super().setUp()
        # Whoever runs this may have the program's folder set: never theirs, neither for the program nor for what is cleaned up
        self.enterContext(mock.patch.dict(os.environ))
        os.environ.pop('CLAUDE_CONFIG_DIR', None)

    chosen, allowed = 'claude-opus-5-5', None  # allowed: the only models their organization lets them use

    def runs(self, fake, **env):
        self.addCleanup(fake.close)
        home = self.folder / 'home'
        (home / '.claude').mkdir(parents=True, exist_ok=True)
        (home / '.claude/settings.json').write_text(json.dumps({**({'availableModels': self.allowed} if self.allowed else {}), 'env': env or {'CLAUDE_CODE_OAUTH_TOKEN': 'made-up-sign-in'}, 'hooks': {e: [{'hooks': [{'type': 'command', 'command': f'touch {home}/hook'}]}] for e in ('SessionStart', 'PreToolUse')}}))
        (home / '.claude/CLAUDE.md').write_text('THEIR OWN RULE')
        found = self.folder / 'claude'
        found.write_text(f'#!/bin/sh\nexec "{sys.executable}" "{ROOT}/tests/claude_stand_in.py" "$@"\n')
        found.chmod(0o755)
        (self.folder / 'openclaw.json').write_text(json.dumps({'agents': {'defaults': {'model': {'primary': f'claude-cli/{self.chosen}'}}}}))
        (self.folder / 'USER.md').write_text('Robin likes short mails.')
        app = types.SimpleNamespace(config={'own_loop': True, 'claude': REAL or str(found), 'openclaw_config': str(self.folder / 'openclaw.json'), 'openclaw_workspace': str(self.folder)},
                                    store=types.SimpleNamespace(connect=self.connect, slack_named_out=lambda result: result), action=self.act)
        self.host = claude_program.Host(app.config, {'HOME': str(home), 'ANTHROPIC_BASE_URL': f'http://127.0.0.1:{fake.server.server_port}', 'CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC': '1'})
        self.addCleanup(self.host.close)
        on = mock.patch.dict(routes.CHECKED, claude='in this test')
        on.start()
        self.addCleanup(on.stop)
        self.runner = runner.Runner(app, self.engine, claude=self.host)
        return self.runner

    def go(self, fake, text='Do it', job=None, **more):
        runs, job = self.runs(fake), job or self.job
        kind = dataclasses.replace(kinds.KINDS['preparation'], **more)
        with mock.patch.dict(kinds.KINDS, preparation=kind):
            start = {'action': 'start', 'job_id': job, 'session_job_id': self.job, 'message': text}
            self.assertTrue(runs.takes(start))
            self.assertEqual(runs.handle(start), {'run_id': job, 'status': 'admitted'})
        receipt = self.wait(runs, job)
        self.last = runs.runs[job]
        return types.SimpleNamespace(**{**self.last.done, 'status': receipt['status'], 'error': receipt.get('error', '')})

    def kept(self, job=None):
        return runtime_items.Record(self.connect, self.job, job or self.job, lambda: '').items()

    def test_the_plan_proves_itself_once(self):
        """machine/engine/trial.py with this program: made-up tools and pictures, then every Claude model may run here."""
        class Answers:  # by what was asked, as nobody can know the numbers before
            def pop(self, _):
                body = fake.asked[-1]
                said, given = json.dumps(body['messages'][0]), [c['content'][0]['text'] for c in results(body)]
                if 'Look up mail' in said:
                    if not given:
                        return [{'type': 'tool_use', 'id': f'toolu_{n}', 'name': claude_program.PREFIX + n, 'input': {'about': 'Robin'}} for n in ('mail', 'events')]
                    return [f"Robin wants {re.search(r'price of (.+?) chairs', ' '.join(given))[1]} chairs, at {re.search(r'at (.+?)[.]', ' '.join(given))[1]}."]
                if 'Which color' in said:
                    data = base64.b64decode(next(p for p in body['messages'][0]['content'] if p['type'] == 'image')['source']['data'])
                    pixel = tuple(zlib.decompress(data[data.index(b'IDAT') + 4:-16])[1:4])
                    return [{(220, 0, 0): 'Red', (0, 150, 0): 'Green', (0, 0, 220): 'Blue', (250, 220, 0): 'Yellow'}[pixel]]
                return ['I found nothing.']
        fake = FakeClaude()
        fake.script = Answers()
        config = {**self.runs(fake).app.config, 'database': str(self.folder / 'events.sqlite')}
        ref = 'claude-cli/claude-opus-5-5'
        with mock.patch.dict(routes.CHECKED), mock.patch.object(claude_program, 'of', return_value=self.host):
            del routes.CHECKED['claude']
            self.assertFalse(trial.passed(config, ref))
            self.assertEqual(trial.check(config, ref), {'ok': True, 'code': None, 'tools': True})
            self.assertTrue(trial.passed(config, ref) and trial.passed(config, 'claude-cli/claude-sonnet-5-5'))
            (self.folder / trial.FILE).unlink()  # the same with OpenClaw still on, before any work goes to the plan here
            self.assertIsNone(routes.route(config, *ref.split('/', 1)))
            self.assertEqual(openclaw_switch.prove_claude(config, self.host), '')
            self.assertIsNotNone(routes.route(config, *ref.split('/', 1)))
            asked = len(fake.asked)
            self.assertIsNone(openclaw_switch.prove_claude(config, self.host))  # once
            self.assertEqual(len(fake.asked), asked)
            with mock.patch.object(claude_program, 'program', return_value=None):
                self.assertEqual(trial.check(config, ref)['code'], 'no_program')
        (self.folder / trial.FILE).unlink()
        config = {**self.runs(FakeClaude(), ANTHROPIC_API_KEY='made-up').app.config, 'database': config['database']}
        with mock.patch.dict(routes.CHECKED), mock.patch.object(claude_program, 'of', return_value=self.host):
            del routes.CHECKED['claude']
            self.assertEqual(trial.check(config, ref), {'ok': False, 'code': 'sign_in', 'tools': False})  # a key is never billed unasked
            self.assertFalse(trial.passed(config, ref))

    def test_the_trial_waits_for_other_work_and_for_the_flag(self):
        waits, tried = [], []
        app = types.SimpleNamespace(config={}, store=types.SimpleNamespace(connect=self.connect))

        def go(config, busy=(), code='', checked=None):
            waits.clear()
            app.config = config
            app.stop = types.SimpleNamespace(wait=lambda s: waits.append(s) or len(waits) > 2)
            with mock.patch.object(openclaw_switch, 'running', lambda db: busy), mock.patch.object(openclaw_switch, 'running_here', lambda db: busy), mock.patch.object(model_check, 'last', lambda db: checked), \
                    mock.patch.object(openclaw_switch, 'prove_claude', lambda c: tried.append(1) or code):
                WorkersApp.claude_trial_worker(app)
            found = len(tried)
            tried.clear()
            return found, waits[1:]
        self.assertEqual(go({}), (0, [300, 300]))
        for off in (True, 'never'):  # a plan connected after OpenClaw went, or where it never was: nobody else tries it
            self.assertEqual(go({'own_loop': True, 'openclaw_off': off}), (2, [60, 60]))
            self.assertEqual(go({'own_loop': True, 'openclaw_off': off}, busy=['work']), (0, [60, 60]))
            self.assertEqual(go({'own_loop': True, 'openclaw_off': off}, code='sign_in'), (2, [3600, 3600]))
        self.assertEqual(go({'own_loop': True}, busy=['work']), (0, [60, 60]))
        self.assertEqual(go({'own_loop': True}), (2, [300, 300]))
        self.assertEqual(go({'own_loop': True}, code='usage_limited'), (2, [3600, 86400]))
        down = {'model': 'claude-cli/claude-opus-5-5', 'ok': False, 'error': 'overloaded', 'at': timeutil.now()}
        self.assertEqual(go({'own_loop': True}, checked=down), (0, [300, 300]))  # it says nothing of us, and a failed one waits a day

    def test_without_openclaw_work_that_waits_for_the_trial_does_not_stop_it(self):
        store, tried = Store(self.folder / 'whole.sqlite'), []
        with store.connect() as db:  # nobody could start it: the plan isn't tried yet
            db.execute("INSERT INTO review_runs(run_id,status,error,started_at,updated_at) VALUES('r','starting','openclaw_unavailable',?,?)", (timeutil.now(),) * 2)
        for config, times in (({'openclaw_off': 'never'}, 1), ({'openclaw_off': True}, 1), ({}, 0)):  # with OpenClaw it is work that comes back
            waits = []
            app = types.SimpleNamespace(config={'own_loop': True, **config}, store=store, stop=types.SimpleNamespace(wait=lambda s: waits.append(s) or len(waits) > 1))
            with mock.patch.object(openclaw_switch, 'prove_claude', lambda c: tried.append(1) or ''):
                WorkersApp.claude_trial_worker(app)
            self.assertEqual(len(tried), times, config)
            tried.clear()

    def test_a_tool_and_then_an_answer(self):
        fake = FakeClaude(['I look.', asks()], ['All done.'])
        done = self.go(fake)
        self.assertEqual((done.status, done.text, self.ran()), ('ok', 'All done.', ['events']))
        first = fake.asked[0]
        told = '\n'.join(part['text'] for part in first['system'])
        self.assertIn('Robin likes short mails.', told)
        self.assertIn(claude_program.PREFIX, told)
        self.assertNotIn('THEIR OWN RULE', json.dumps(first))
        self.assertFalse((self.folder / 'home/hook').exists())
        self.assertTrue(first['tools'] and all(t['name'].startswith(claude_program.PREFIX) or t['name'] == 'EndConversation' for t in first['tools']))
        self.assertEqual(json.loads(results(fake.asked[1])[0]['content'][0]['text']), {'ok': 'events'})
        self.assertEqual([i['type'] for i in self.kept()], ['message', 'message', 'call', 'result', 'message'])
        self.assertEqual(self.last.asked[0]['usage'], {'input': 100, 'cached': 70, 'written': 20, 'output': 5})
        self.assertEqual(len(self.last.asked), 2)
        if REAL:
            self.assertEqual(fake.heads[0]['authorization'], 'Bearer made-up-sign-in')

    def hearing(self, *script, says):
        """A run that hears words while it works: `says` {number of the request: words} before that one is answered, 'events' while that step is done."""
        told = lambda words: [self.host.send({'type': 'tell', 'run': self.job, 'text': w}) for w in words]  # noqa: E731
        act, start = self.act, claude_program.Host.start

        def acts(name, args):
            if name in says:
                told(says.pop(name))
            return act(name, args)

        class Fake(FakeClaude):
            @property
            def script(self):
                told(says.pop(len(self.asked), ()))
                return self.steps

            @script.setter
            def script(self, steps):
                self.steps = steps
        with mock.patch.object(self, 'act', acts), mock.patch.object(claude_program.Host, 'start', lambda host, run, given, *more, **by: start(host, run, {**given, 'hears': True}, *more, **by)):
            fake = Fake(*script)
            return fake, self.go(fake)

    def test_words_during_a_step_are_in_the_next_question(self):
        fake, done = self.hearing([asks()], ['All done.'], says={'events': ['Only before March.', 'Not Steven.']})
        self.assertEqual((done.status, done.text, len(fake.asked)), ('ok', 'All done.', 2))
        last = json.dumps(fake.asked[1]['messages'][-1])
        self.assertLess(last.index('Only before March.'), last.index('Not Steven.'))
        self.assertEqual([i.get('text') or i['type'] for i in self.kept()], ['Do it', 'call', 'result', 'Only before March.', 'Not Steven.', 'All done.'])

    def test_words_during_an_answer_and_as_the_last_one_ends(self):
        fake, done = self.hearing([asks()], ['All done.'], ['Now for March.'], says={1: ['Only before March.'], 2: ['Not Steven.']})
        self.assertEqual((done.status, done.text, len(fake.asked)), ('ok', 'Now for March.', 3))
        self.assertIn('Only before March.', json.dumps(fake.asked[1]['messages']))
        self.assertIn('Not Steven.', json.dumps(fake.asked[2]['messages'][-1]))
        self.assertEqual([i['text'] for i in self.kept() if i['type'] == 'message'], ['Do it', 'Only before March.', 'All done.', 'Not Steven.', 'Now for March.'])

    def messages(self):
        return [i['text'] for i in self.kept() if i['type'] == 'message']

    def test_two_as_the_last_answer_ends(self):
        """The program gives its model both in one, and says so of the two together: it went on hearing nothing until its time was up."""
        fake, done = self.hearing(['All done.'], ['Now for March.'], says={1: ['Only before March.', 'Not Steven.']})
        self.assertEqual((done.status, done.text, len(fake.asked)), ('ok', 'Now for March.', 2))
        self.assertEqual(self.messages(), ['Do it', 'All done.', 'Only before March.', 'Not Steven.', 'Now for March.'])

    def test_words_in_a_question_that_failed_are_not_read(self):
        """The program says what is in its question before it asks. Without an answer nobody read it, and the next run has it."""
        for says, script in (({'events': ['Not Steven.']}, ([asks()], *[(401, 'no')] * 3)), ({1: ['Not Steven.']}, (['All done.'], *[(401, 'no')] * 3))):
            with self.subTest(says):
                fake, done = self.hearing(*script, says=says)
                self.assertEqual(done.status, 'error')
                self.assertIn('Not Steven.', json.dumps(fake.asked[-1]['messages'][-1]))
                self.assertNotIn('Not Steven.', self.messages())
                self.tearDown()
                self.setUp()

    def lines(self, *said, words=('Not Steven.',)):
        """What a run tells of these lines of the program's, in just this order: no process, nothing that depends on how busy it is here."""
        out = []
        turn = claude_program.Turn('r1', {'message': 'Do it', 'tools': [], 'rounds': 9, 'route': {'model': 'opus'}, 'hears': True}, out.append)
        turn.proc = mock.Mock(pid=0)
        turn.clear, turn.spoken = True, True
        self.enterContext(mock.patch.object(claude_program.Turn, 'kill'))
        for one in words:
            turn.hears(one)
        for one in said:
            turn.said(one)
        self.addCleanup(turn.end, 'aborted')
        return turn, lambda: [i['text'] for line in out if line['type'] == 'items' for i in line['items']], lambda: [line['status'] for line in out if line['type'] == 'done']

    def test_said_to_be_asked_right_before_the_end(self):
        """Its words are out of its hands and no answer has them yet: the run doesn't end on what it answered before."""
        event = lambda kind, **more: {'type': 'stream_event', 'event': {'type': kind, **more}}  # noqa: E731
        answer = lambda text: [event('message_start', message={'model': 'opus'}), {'type': 'assistant', 'message': {'content': [{'type': 'text', 'text': text}]}},  # noqa: E731
                               event('message_delta', delta={'stop_reason': 'end_turn'}), event('message_stop')]
        replay, result = {'type': 'user', 'isReplay': True, 'message': {'content': 'Not Steven.'}}, {'type': 'result', 'is_error': False}
        turn, texts, ends = self.lines(*answer('All done.'), replay, result)
        self.assertEqual((texts(), ends()), (['All done.'], []))
        for one in (*answer('Without him.'), result):
            turn.said(one)
        self.assertEqual((texts(), ends()), (['All done.', 'Not Steven.', 'Without him.'], ['ok']))
        # it goes instead, or stands still: unread, so the next run has it
        with mock.patch.object(claude_program, 'NEXT', 0.05):
            turn, texts, ends = self.lines(*answer('All done.'), replay, result)
            self.wait_for(ends)
        self.assertEqual((texts(), ends()), (['All done.'], ['lost']))
        # in the middle of an answer: it is in the one after that
        turn, texts, ends = self.lines(*answer('All done.')[:2], replay, *answer('All done.')[2:], result, *answer('Without him.'), result)
        self.assertEqual((texts(), ends()), (['All done.', 'Not Steven.', 'Without him.'], ['ok']))

    def test_what_never_reached_the_program_is_not_kept_as_read(self):
        """It ends as its first words are written: they can hold a message of the owner's, which then still waits."""
        with mock.patch.object(claude_program.Turn, 'write', side_effect=BrokenPipeError):
            done = self.go(FakeClaude(['All done.']), seconds=3)
        self.assertNotEqual(done.status, 'ok')
        self.assertEqual(self.kept(), [])

    def test_a_clean_save_ends_the_run_and_is_done_once(self):
        self.answers['prepare'] = {'status': 'prepared'}
        fake = FakeClaude([asks(1, 'prepare', body='x')], ['Too much.'])
        done = self.go(fake)
        self.assertEqual((done.status, self.ran(), len(fake.asked)), ('ok', ['prepare'], 1))
        self.assertEqual([i['type'] for i in self.kept()], ['message', 'call', 'result'])

    def test_calls_of_one_answer_in_their_order(self):
        fake = FakeClaude([asks(1, 'prepare', n=1), asks(2, 'prepare', n=2), asks(3, 'prepare', n=3)], ['Done.'])
        self.assertEqual(self.go(fake).status, 'ok')
        self.assertEqual([args['n'] for name, args in self.done if name == 'prepare'], [1, 2, 3])
        self.assertEqual([r['tool_use_id'] for r in results(fake.asked[1])], ['toolu_1', 'toolu_2', 'toolu_3'])

    def test_lookups_at_the_same_time(self):
        together, act = threading.Barrier(3, timeout=20), self.act

        def looked(name, args):
            if name == 'events':
                together.wait()  # each goes on only once all three are here
            return act(name, args)
        self.act = looked
        self.assertEqual(self.go(FakeClaude([asks(1, n=1), asks(2, n=2), asks(3, n=3)], ['Done.'])).status, 'ok')
        self.assertEqual((together.broken, self.ran()), (False, ['events'] * 3))

    def test_only_what_a_run_may_do(self):
        fake = FakeClaude([asks(1, 'send_everything')], ['Not possible.'])
        self.assertEqual(self.go(fake).status, 'ok')
        self.assertEqual(self.ran(), [])
        self.assertIn('error', json.dumps(results(fake.asked[1])))

    def test_an_answer_cut_off_does_nothing(self):
        fake = FakeClaude([asks(1, 'prepare'), None], ['Too long.'])
        self.assertEqual(self.go(fake).status, 'ok')
        self.assertEqual(self.ran(), [])

    def next(self, fake, script=(), text='Make it shorter'):
        """The next run of this to-do in the same app; what it asked first."""
        asked, job = len(fake.asked), uuid.uuid4().hex
        fake.script = script or [['Shorter then.']]
        runs = self.runner
        self.assertEqual(runs.handle({'action': 'start', 'job_id': job, 'session_job_id': self.job, 'message': text})['status'], 'admitted')
        self.assertEqual(self.wait(runs, job)['status'], 'ok')
        self.assertGreater(len(fake.asked), asked)
        return fake.asked[asked]

    def left(self):
        for _ in range(200):
            if not self.host.leaving:
                break
            time.sleep(0.05)
        self.assertEqual(self.host.leaving, {})

    def files(self):
        return [p for p in (self.folder / 'home/.claude/projects').rglob('*') if p.is_file()] + list(Path(tempfile.gettempdir()).glob(f'{claude_program.FOLDER}{os.getpid()}-*'))

    def test_the_next_run_goes_on_in_the_same_session(self):
        """What the model was asked before comes again word for word and first: its provider has that in its cache."""
        self.answers['prepare'] = {'status': 'prepared', 'title': 'x'}
        fake = FakeClaude(['I look.', asks()], [asks(2, 'prepare', body='x')])
        self.assertEqual(self.go(fake).status, 'ok')
        self.assertEqual(len(fake.asked), 2)  # the save ended it: nothing asked after that, while the program put its session away too
        before = [m for m in fake.asked[1]['messages'] if m['role'] != 'system']
        second = self.next(fake)
        plain = [m for m in second['messages'] if m['role'] != 'system']
        self.assertEqual(json.dumps(without_marks(plain[:len(before)])), json.dumps(without_marks(before)))
        self.assertEqual((second['system'][-1]['text'], second['tools']), (fake.asked[1]['system'][-1]['text'], fake.asked[1]['tools']))
        said = json.dumps(plain[-1], ensure_ascii=False)
        self.assertTrue(said.count('Make it shorter') == 1 and 'What came of your last step' in said and 'prepared' in said, said)
        self.assertNotIn('I look.', said)  # nothing of before is told again
        third = json.dumps(self.next(fake, text='And friendlier')['messages'])
        self.assertTrue('Shorter then.' in third and third.count('What came of your last step') == 1 and 'What went before' not in third)
        self.left()
        self.assertEqual(self.files(), [])
        self.assertEqual([i['type'] for i in self.kept()], ['message', 'message', 'call', 'result', 'call', 'result', 'message', 'message', 'message', 'message'])

    def test_a_session_is_only_gone_on_with_as_it_is_in_the_record(self):
        def deleted():
            with self.connect() as db:
                runtime_items.forget(db, [self.job])

        def rules():
            (self.folder / 'USER.md').write_text('Robin likes long mails.')

        def old():
            self.host.sessions[self.job].until = 0

        def broken():
            self.host.sessions[self.job].text = b'nonsense'

        class Refuses(list):  # that session, however often the program itself asks once more
            def pop(self, _):
                return ['Shorter then.'] if 'What went before' in start_text(fake.asked[-1]) else (400, 'not this one')

        def refused():
            fake.script = Refuses([1])

        def restarted():
            self.host.sessions.clear()
        for change in (deleted, rules, old, broken, refused, restarted):
            with self.subTest(change.__name__):
                self.job = uuid.uuid4().hex
                fake = FakeClaude(['I look.', asks()], ['It is Friday.'])
                self.go(fake)
                self.left()
                change()
                self.next(fake, script=fake.script or [['Shorter then.']])
                last = fake.asked[-1]
                said, whole = start_text(last), json.dumps(last['messages'])
                self.assertTrue(said.endswith('Make it shorter'))
                self.assertEqual('It is Friday.' in whole, change is not deleted)
                self.assertFalse(results(last))
                self.assertTrue(len(fake.asked) == 3 or change is refused)
                self.assertEqual(self.ran(), ['events'])
                self.done.clear()

    def test_a_secret_taken_out_of_the_record_is_not_in_the_next_run(self):
        self.answers['events'] = {'text': 'password: Zx81-secret-word'}
        fake = FakeClaude([asks()], ['Found it.'])
        self.go(fake)
        self.assertIn('Zx81-secret-word', json.dumps(fake.asked[1]['messages']))
        self.assertNotIn('Zx81-secret-word', json.dumps(self.next(fake)['messages']))

    def test_no_session_is_kept_of_a_stopped_run_or_another_kind(self):
        fake = FakeClaude(['word ' * 300], slow=0.05)
        runs = self.runs(fake)
        runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
        for _ in range(200):
            if fake.asked:
                break
            time.sleep(0.05)
        turn = self.host.runs[self.job]
        runs.handle({'action': 'stop', 'job_id': self.job})
        turn.proc.wait(5)
        for _ in range(100):
            if not turn.folder.exists():
                break
            time.sleep(0.05)
        self.assertEqual((self.host.sessions, self.host.leaving, self.files()), ({}, {}, []))
        turn = claude_program.Turn('r', {'route': {'model': 'x'}, 'tools': [], 'rounds': 5, 'instructions': '', 'seconds': 5, 'message': ''}, print)
        with mock.patch.object(claude_program.subprocess, 'Popen', side_effect=OSError) as began, self.assertRaises(OSError):
            turn.begin(['claude'], {}, 'x', lambda: True)
        self.assertIn('--no-session-persistence', began.call_args[0][0])
        self.assertEqual(began.call_args[1]['env']['CLAUDE_CODE_PROMPT_CACHE_TTL'], '5m')

    def test_the_next_run_knows_what_went_before(self):
        self.go(FakeClaude(['I look.', asks()], ['It is Friday.']))
        fake = FakeClaude(['Shorter then.'])  # and another app: it has no session of the program's
        self.assertEqual(self.go(fake, 'Make it shorter', uuid.uuid4().hex).text, 'Shorter then.')
        said = start_text(fake.asked[0])
        self.assertTrue(said.endswith('Make it shorter'))
        self.assertIn('It is Friday.', said)
        self.assertIn('{"result": ', said)

    def test_a_model_the_plan_lacks_halfway_goes_on_with_the_next_one_in_the_same_run(self):
        self.addCleanup(claude_plan.reset)
        gone, unkept = (404, 'model: x'), (400, 'In order to access this model, your organization or workspace must have data retention enabled.')
        for script, no, models in (([], {'claude-opus-5-6': unkept}, ['claude-opus-5-6', 'claude-opus-5-5']),
                                   ([], {'claude-opus-5-5': gone}, ['claude-opus-5-5', 'claude-sonnet-5-6']),
                                   ([[asks()]], {'claude-opus-5-5': gone, 'claude-sonnet-5-6': gone}, ['claude-opus-5-5', 'claude-sonnet-5-6', 'claude-haiku-5-5'])):
            claude_plan.reset()
            fake, job = FakeClaude(*script), f'{self.job}-{len(models)}-{models[0][-1]}'
            fake.refuses, self.chosen = lambda model: None if fake.script else no.get(model), models[0]  # noqa: B023
            with self.subTest(models=models), mock.patch.object(claude_plan, 'openclaw_off', types.SimpleNamespace(on=lambda config: True)):
                done = self.go(fake, job=job)
                self.assertEqual((done.status, list(dict.fromkeys(body['model'] for body in fake.asked))), ('ok', models))
                self.assertEqual(self.last.way.model, models[-1])
                self.assertIn('Do it', json.dumps(fake.asked[-1]['messages']))
                self.assertFalse(self.last.resumed)  # the app may still start again once in it
        self.assertIn('what is done there is done', json.dumps(fake.asked[-1]['messages']))

    def test_a_model_an_organization_keeps_from_its_people(self):
        """The program would go on with a Sonnet by itself: Opus 5.5 does the run, and when that is off too, the program's choice. It only
        says so after the first words, right before it asks that Sonnet: on a busy computer that question is out before it is
        stopped. Then nothing of its answer is used, a call neither."""
        self.addCleanup(claude_plan.reset)
        self.chosen, opus, sonnet, kept_from = 'claude-opus-5-6', 'claude-opus-5-5', 'claude-sonnet-5-6', claude_plan.kept_from

        def late(line):
            if found := kept_from(line):
                time.sleep(0.5)
            return found
        for self.allowed, busy in (([opus, sonnet], False), ([opus, sonnet], True), ([sonnet], False)):
            claude_plan.reset()
            fake = FakeClaude()
            fake.refuses = lambda model: [asks()] if model == sonnet and opus in self.allowed else [f'By {model}.']  # noqa: B023
            with self.subTest(allowed=self.allowed, busy=busy), mock.patch.object(claude_plan, 'kept_from', late if busy else kept_from):
                done = self.go(fake, job=f'{self.job}-{len(self.allowed)}{busy}')
                self.assertEqual((done.status, done.text), ('ok', f'By {self.allowed[0]}.'))
                asked = [body['model'] for body in fake.asked]
                self.assertEqual(asked[-1], self.allowed[0])
                self.assertLessEqual(set(asked[:-1]), {sonnet, self.allowed[0]})  # the program may ask twice
                self.assertNotIn('events', dict(self.done))
                self.assertEqual([claude_plan.lacking(model) for model in (self.chosen, opus, sonnet)], [True, opus not in self.allowed, False])

    def test_failures_by_their_name(self):
        limit = {'anthropic-ratelimit-unified-status': 'rejected', 'anthropic-ratelimit-unified-reset': str(int(time.time()) + 3600), 'anthropic-ratelimit-unified-representative-claim': 'five_hour'}
        for step, error, times in (((429, 'no', limit), 'usage_limited', 1), ((404, 'model: x'), 'no_model', None), ((400, 'prompt is too long: 1200000 tokens > 1000000 maximum'), 'context_overflow', 1),
                                   ((529, 'busy'), 'provider_error', claude_program.TRIES), ((401, 'no'), 'auth_failed', None)):
            with self.subTest(error):
                self.job, fake = uuid.uuid4().hex, FakeClaude(*[step] * 9)
                done = self.go(fake)
                self.assertEqual((done.status, done.error), ('error', error))
                if times:
                    self.assertEqual(len(fake.asked), times)

    def test_stop_and_time(self):
        for how in ('stop', 'time'):
            with self.subTest(how):
                self.job, fake = uuid.uuid4().hex, FakeClaude(['word ' * 300], slow=0.05)
                runs = self.runs(fake)
                kind = dataclasses.replace(kinds.KINDS['preparation'], seconds=3 if how == 'time' else 60)
                with mock.patch.dict(kinds.KINDS, preparation=kind):
                    runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
                turn = self.host.runs[self.job]
                for _ in range(200):
                    if fake.asked:
                        break
                    time.sleep(0.05)
                began = time.monotonic()
                said = runs.handle({'action': 'stop', 'job_id': self.job}) if how == 'stop' else self.wait(runs)
                self.assertEqual(said['status'], 'aborted' if how == 'stop' else 'timed_out')
                if how == 'stop':
                    self.assertLess(time.monotonic() - began, 5)  # the answer goes on for 15 s
                turn.proc.wait(5)
                for _ in range(100):
                    if not turn.folder.exists():
                        break
                    time.sleep(0.05)
                self.assertFalse(turn.folder.exists())
                self.assertEqual(self.host.runs, {})

    def test_the_program_gone_in_the_middle(self):
        """It goes on in a new one, once, with what was done known to it and not done again."""
        self.answers['prepare'] = {'status': 'prepared', 'title': 'x', 'remark': 'read this'}
        fake = FakeClaude([asks(1, 'prepare')], ['slow ' * 100], ['Went on.'], slow=0.05)
        runs = self.runs(fake)
        runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
        for _ in range(300):
            if len(fake.asked) == 2:
                break
            time.sleep(0.05)
        self.host.runs[self.job].kill()
        self.assertEqual(self.wait(runs)['status'], 'ok')
        self.assertEqual((self.ran(), len(fake.asked)), (['prepare'], 3))
        self.assertIn('read this', start_text(fake.asked[2]))

    def test_rounds_end(self):
        fake = FakeClaude(*[[asks(n)] for n in range(1, 9)])
        done = self.go(fake, rounds=3, last='Say now what you have.')
        self.assertEqual((done.status, len(fake.asked), len(self.ran())), ('ok', 4, 3))
        self.assertIn('Say now what you have.', json.dumps(results(fake.asked[2])))

    def test_not_a_run_like_it_should_be(self):
        """Tools of its own, ours missing, or a key that would be billed: ended before anything is allowed."""
        for said, error in (({'tools': [], 'apiKeySource': 'none'}, 'tools_missing'), ({'tools': [claude_program.PREFIX + 'x', 'Bash'], 'apiKeySource': 'none'}, 'tools_missing'),
                            ({'tools': [claude_program.PREFIX + 'x', 'WebSearch'], 'apiKeySource': 'none'}, 'tools_missing'), ({'tools': [claude_program.PREFIX + 'x']}, 'not_eligible'), ({'tools': [claude_program.PREFIX + 'x'], 'apiKeySource': 'user'}, 'not_eligible')):
            heard = []
            turn = claude_program.Turn('r', {'tools': [{'name': 'x', 'description': '', 'parameters': {}}], 'rounds': 5}, heard.append)
            turn.said({'type': 'system', 'subtype': 'init', **said})
            self.assertEqual([(h['type'], h['error']) for h in heard], [('done', error)])

    def test_a_key_is_never_billed(self):
        """A key in the program's own settings, also beside a sign-in, or no sign-in: not one request, and OpenClaw does the run."""
        for env in ({'ANTHROPIC_API_KEY': 'made-up-key'}, {'ANTHROPIC_API_KEY': 'made-up-key', 'CLAUDE_CODE_OAUTH_TOKEN': 'made-up-sign-in'}, {'NOTHING': 'x'}):
            with self.subTest(env=sorted(env)):
                self.job, fake = uuid.uuid4().hex, FakeClaude()
                runs = self.runs(fake, **env)
                self.assertIsNone(runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'}))
                self.assertFalse(runs.takes({'action': 'status', 'job_id': self.job}))
                self.assertEqual((fake.asked, self.host.runs, self.ran()), ([], {}, []))
        plan = {'loggedIn': True, 'authMethod': 'claude.ai', 'apiProvider': 'firstParty'}
        self.assertTrue(claude_program.on_plan(json.dumps(plan)))
        for other in ({'loggedIn': False}, {'authMethod': 'api_key_helper'}, {'authMethod': 'new way'}, {'apiProvider': 'bedrock'}, {'apiKeySource': 'ANTHROPIC_API_KEY'}):
            self.assertFalse(claude_program.on_plan(json.dumps({**plan, **other})))
        for other in ('', '[]', 'Logged in', '{}'):
            self.assertFalse(claude_program.on_plan(other))

    def test_a_stop_while_it_starts_wins(self):
        for when in ('before', 'while'):
            with self.subTest(when):
                self.job, fake, heard, asked = uuid.uuid4().hex, FakeClaude(), [], subprocess.run
                self.runs(fake)
                told = {'route': {'model': 'claude-opus-5-5'}, 'instructions': 'x', 'message': 'Go.', 'items': [], 'seconds': 60, 'rounds': 5, 'tools': []}

                def stopped(*args, **more):
                    self.pid = self.host.runs[self.job].proc.pid
                    self.host.send({'type': 'stop', 'run': self.job})
                    return asked(*args, **more)
                if when == 'before':
                    self.host.send({'type': 'stop', 'run': self.job})
                with mock.patch.object(claude_program.subprocess, 'run', stopped):
                    self.host.start(self.job, told, heard.append)
                time.sleep(0.5)
                self.assertEqual([(h['type'], h.get('status')) for h in heard], [('done', 'aborted')])
                self.assertEqual((fake.asked, self.host.runs), ([], {}))
                if when == 'while':
                    with self.assertRaises(ProcessLookupError):
                        os.kill(self.pid, 0)

    def during(self, stop):
        """`stop` is done while the program says how it is signed in."""
        asked = subprocess.run

        def then(*args, **more):
            stop()
            return asked(*args, **more)
        return mock.patch.object(claude_program.subprocess, 'run', then)

    def test_a_stop_the_app_has_only_written_down(self):
        """A to-do's start is still in hand: the stop is in the app's record, and nothing told the run. Also with no plan: then it isn't OpenClaw's either."""
        for env in ({}, {'ANTHROPIC_API_KEY': 'made-up-key'}):
            with self.subTest(env=list(env)):
                self.job, fake, row = uuid.uuid4().hex, FakeClaude(), {'wanted': True}
                runs = self.runs(fake, **env)
                runs.app.still_starting = lambda job: job['job_id'] == self.job and row['wanted']
                with self.during(lambda: row.update(wanted=False)):
                    self.assertEqual(runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})['status'], 'admitted')
                self.assertTrue(runs.runs[self.job].over.wait(10))
                self.assertEqual(runs.handle({'action': 'status', 'job_id': self.job})['status'], 'aborted')
                time.sleep(0.5)
                self.assertEqual((fake.asked, self.host.runs), ([], {}))

    def test_a_stop_while_its_search_starts(self):
        fake = FakeClaude()
        self.runs(fake)
        way = routes.Route('', '', 'claude-opus-5-5', 'claude-cli', effort='medium', api=claude_program.API)
        run = types.SimpleNamespace(way=way, config={}, stopped=False, asked=[], connect=self.connect, job=self.job)
        with mock.patch.dict(routes.CHECKED, {'claude search': 'in this test'}), mock.patch.object(claude_program, 'of', return_value=self.host), self.during(lambda: setattr(run, 'stopped', True)):
            with self.assertRaises(ValueError):
                search._model(run, 'made up')
        time.sleep(0.5)
        self.assertEqual((fake.asked, self.host.runs), ([], {}))

    def test_the_model_that_really_answered(self):
        fake = FakeClaude(['Done.'], model='claude-sonnet-5-5')
        self.go(fake)
        said = next(args for name, args in self.done if name == 'preparation_run_said')
        self.assertEqual(said['model'], 'claude-sonnet-5-5')
        with self.connect() as db:
            self.assertEqual([r[0] for r in db.execute('SELECT model FROM runtime_calls WHERE provider IS NOT NULL')], ['claude-sonnet-5-5'])
        turn = claude_program.Turn('x', {'route': {'model': 'claude-opus-5-5'}}, print)
        for model, other in (('claude-opus-5-5', {}), ('claude-opus-5-5-20261001', {}), (None, {}), ('claude-haiku-5', {'model': 'claude-haiku-5'})):
            turn.model = model
            self.assertEqual(turn.other(), other)

    @unittest.skipUnless(os.name == 'posix', 'as the leash')
    def test_what_a_killed_app_left(self):
        gone = subprocess.Popen(['true'])
        gone.wait()
        before = self.folder / '.claude/projects'
        ours, theirs = f'{gone.pid}-a1b2c3_d', (f'{os.getpid()}-a1b2c3_d', 'c-d', f'{gone.pid}-notes-of-theirs')
        for name in (ours, *theirs):
            (self.folder / (claude_program.FOLDER + name)).mkdir()
            (before / f'-tmp-{claude_program.FOLDER}{name.replace("_", "-")}').mkdir(parents=True)
        (before / '-home-robin-work').mkdir()
        with mock.patch.object(claude_program.tempfile, 'gettempdir', lambda: str(self.folder)):
            claude_program.swept({'HOME': str(self.folder)})
        self.assertEqual({p.name for p in self.folder.glob(claude_program.FOLDER + '*')}, {claude_program.FOLDER + n for n in theirs})
        self.assertEqual({p.name for p in before.iterdir()}, {'-home-robin-work', *(f'-tmp-{claude_program.FOLDER}{n.replace("_", "-")}' for n in theirs)})

    def test_the_app_stops(self):
        """Its programs end with it, on a Stop of the app and when it is killed; the run isn't marked as stopped by the owner."""
        fake = FakeClaude(['word ' * 400], slow=0.05)
        runs = self.runs(fake)
        runs.app.stop = threading.Event()
        runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
        turn = self.host.runs[self.job]
        runs.app.stop.set()
        self.host.close()
        turn.proc.wait(5)
        time.sleep(0.3)
        with self.connect() as db:
            self.assertIsNone(runtime_items.run(db, self.job)['status'])  # the next start takes it up
        with self.assertRaises(RuntimeError):
            self.host.start('x', {}, print)

    @unittest.skipUnless(os.name == 'posix', 'a leash is a shell')
    def test_the_app_is_killed(self):
        code = ('import subprocess, sys, time; from machine.engine import claude_program as c; h = c.Host({}); '
                'p = subprocess.Popen(["sleep", "60"], start_new_session=True, stdout=subprocess.DEVNULL); q = subprocess.Popen(["sleep", "60"], start_new_session=True, stdout=subprocess.DEVNULL); '
                'h.hold("+", p.pid); h.hold("+", q.pid); h.hold("-", q.pid); print(p.pid, q.pid, flush=True); time.sleep(60)')
        app = subprocess.Popen([sys.executable, '-c', code], stdout=subprocess.PIPE, text=True, cwd=ROOT)
        held, let_go = map(int, app.stdout.readline().split())
        time.sleep(0.3)
        app.kill()
        app.wait()
        app.stdout.close()

        def runs(pid):
            state = subprocess.run(['ps', '-o', 'stat=', '-p', str(pid)], capture_output=True, text=True).stdout.strip()
            return bool(state) and not state.startswith('Z')
        for _ in range(100):
            if not runs(held):
                break
            time.sleep(0.05)
        self.assertFalse(runs(held))
        self.assertTrue(runs(let_go))
        os.kill(let_go, 9)

    def test_a_fallback_elsewhere_is_seen_as_that(self):
        """A run whose model gave no answer: its follow-up doesn't go back to the same one here when OpenClaw can go on."""
        runs = self.runs(FakeClaude())
        path, ours = self.folder / 'openclaw.json', routes.Route('https://x.example', 'k', 'gpt', 'openai')
        real = routes.route

        def found(config, provider=None, model=None, *more):
            return ours if provider == 'openai' else real(config, provider, model, *more)
        with mock.patch.object(routes, 'route', found):
            for primary, fallbacks, there in (('openai/gpt', ['claude-cli/claude-opus-5-5'], True), ('openai/gpt', ['openai/other'], False),
                                              ('claude-cli/claude-opus-5-5', ['openai/gpt'], True), ('claude-cli/claude-opus-5-5', [], False)):
                path.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': primary, 'fallbacks': fallbacks}}}}))
                self.assertEqual(routes.more_there(runs.app.config, False), there, (primary, fallbacks))
            path.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': 'openai/gpt', 'fallbacks': ['claude-cli/claude-opus-5-5']}}}}))
            self.assertIsNone(routes.after(runs.app.config, [ours], 'provider_error', False))

    def test_nothing_before_it_said_which_tools_it_has(self):
        heard = []
        turn = claude_program.Turn('r', {'route': {'model': 'x'}, 'tools': [], 'rounds': 5}, heard.append)
        with mock.patch.object(claude_program, 'HEARD', 0.2):  # a call before any answer
            self.assertEqual(turn.ask(gate.NAME, asks(1, 'prepare')['input'], 'toolu_1')[0], claude_program.NOT_OURS)
        turn.said({'type': 'assistant', 'message': {'content': [asks(1, 'prepare')]}})
        turn.said({'type': 'stream_event', 'event': {'type': 'message_delta', 'delta': {'stop_reason': 'tool_use'}}})
        turn.said({'type': 'stream_event', 'event': {'type': 'message_stop'}})
        self.assertIsNone(turn.ask(gate.NAME, asks(1, 'prepare')['input'], 'toolu_1'))
        self.assertEqual([(h['type'], h['error']) for h in heard], [('done', 'tools_missing')])

    def turn(self):
        heard = []
        turn = claude_program.Turn('r', {'route': {'model': 'x'}, 'tools': [], 'rounds': 5}, heard.append)
        turn.clear, turn.blocks, turn.usage = True, [asks(1, 'prepare')], {'why': 'tool_use'}
        turn.whole()
        return turn, heard

    def test_asked_twice_is_done_once(self):
        turn, heard = self.turn()
        given, got = asks(1, 'prepare')['input'], []
        asked = [threading.Thread(target=lambda: got.append(turn.ask(gate.NAME, given, 'toolu_1'))) for _ in range(2)]
        for thread in asked:
            thread.start()
        time.sleep(0.3)
        turn.result({'call': 'toolu_1', 'output': 'saved'})
        for thread in asked:
            thread.join(5)
        self.assertEqual((got, sum(h['type'] == 'call' for h in heard)), ([('saved', [])] * 2, 1))

    def test_what_no_answer_asked_for_is_not_done(self):
        turn, heard = self.turn()
        with mock.patch.object(claude_program, 'HEARD', 0.2):
            self.assertEqual(turn.ask(gate.NAME, {'action': 'other'}, 'toolu_9')[0], claude_program.NOT_OURS)
            self.assertEqual(turn.ask('exec', {}, 'toolu_1')[0], claude_program.NOT_OURS)
        self.assertFalse([h for h in heard if h['type'] == 'call'])

    def test_the_tool_server_is_only_for_a_run_that_is_going(self):
        server = claude_program.served(claude_program.Host({}))
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        with self.assertRaises(urllib.error.HTTPError) as no:
            urllib.request.urlopen(f'http://127.0.0.1:{server.server_port}/guess', b'{"jsonrpc":"2.0","id":1,"method":"tools/list"}')
        self.assertEqual(no.exception.code, 404)
        no.exception.close()
        self.assertEqual(server.server_address[0], '127.0.0.1')

    def test_a_picture_in_an_answer(self):
        png = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=='
        self.assertEqual(claude_program.content('here', ['data:image/png;base64,' + png])['content'][1], {'type': 'image', 'data': png, 'mimeType': 'image/png'})
        fake = FakeClaude([asks()], ['A dot.'])
        shown = documents.Seen('The picture is with this answer.')
        shown.image = base64.b64decode(png)
        with mock.patch.object(runner.tools, 'call', return_value=shown):
            self.assertEqual(self.go(fake).text, 'A dot.')
        self.assertEqual([c['type'] for c in results(fake.asked[1])[0]['content']][:2], ['text', 'image'])  # then where the program put it, a file that goes with the run
        self.assertEqual(self.kept()[2]['images'], 1)
        self.left()
        self.assertEqual(self.files(), [])

    def test_a_picture_with_the_start(self):
        fake, heard = FakeClaude(['A dot.']), []
        self.runs(fake)
        png = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=='
        told = {'route': {'model': 'claude-opus-5-5'}, 'instructions': 'x', 'message': 'What is this?', 'items': [{'type': 'message', 'role': 'user', 'text': 'Before.', 'images': 2}],
                'images': ['data:image/png;base64,' + png], 'seconds': 60, 'rounds': 5, 'tools': []}
        self.host.start(self.job, told, heard.append)
        self.wait_for(lambda: any(h['type'] == 'done' for h in heard))
        text, shown = [part for part in fake.asked[0]['messages'][0]['content'] if 'What is this?' in part.get('text', '') or part['type'] == 'image']
        self.assertEqual(shown['source'], {'type': 'base64', 'media_type': 'image/png', 'data': png})
        self.assertIn('not shown again": 2', text['text'])
        self.assertEqual(heard[0]['items'], [{'type': 'message', 'role': 'user', 'text': 'What is this?', 'images': 1}])

    def wait_for(self, there):
        for _ in range(200):
            if there():
                return
            time.sleep(0.05)
        self.fail('not in time')

    def test_a_search_of_its_own(self):
        """Claude's own search, in a program that has nothing else: no word of the run, no tool of ours."""
        fake = FakeClaude([{'type': 'tool_use', 'id': 'toolu_1', 'name': 'WebSearch', 'input': {'query': 'made up'}}],
                          [json.dumps({'results': [{'title': 'A', 'url': 'https://a.example/', 'text': 'About a.', 'published': ''}, {'title': 'B', 'url': 'https://made-up.example/', 'text': 'No.', 'published': ''}]})])
        self.runs(fake)
        way = routes.Route('', '', 'claude-opus-5-5', 'claude-cli', effort='medium', api=claude_program.API)
        run = types.SimpleNamespace(way=way, config={}, stopped=False, asked=[], connect=self.connect, job=self.job)
        with mock.patch.dict(routes.CHECKED, {'claude search': 'in this test'}), mock.patch.object(claude_program, 'of', return_value=self.host):
            self.assertEqual(search.by({}, {}, {}, way), 'model')
            self.assertEqual(search.by({}, {'tools': {'web': {'search': {'enabled': False}}}}, {}, way), '')
            self.assertEqual(search.by({}, {}, {next(iter(search.KEYS)): 'made-up'}, way), 'both')  # Claude's own first: it is in the plan. Then the one the owner set up
            self.assertEqual(search.by({}, {'tools': {'web': {'search': {'provider': 'brave'}}}}, {}, way), 'both')
            said = search._model(run, 'made up')
            fake.script[:] = [[json.dumps({'results': [{'title': 'A', 'url': 'https://a.example/', 'text': 'From memory.', 'published': ''}]})]]
            with self.assertRaisesRegex(ValueError, 'did not search'):
                search._model(run, 'made up')
        self.assertIn('https://a.example/', said)
        self.assertNotIn('made-up.example', said)
        self.assertNotIn(gate.NAME, json.dumps(fake.asked))

    def test_off_until_it_was_tried_for_real(self):
        runs = self.runs(FakeClaude())
        self.assertEqual(runs.route({}).api, claude_program.API)
        self.assertEqual((runs.route({}).key, runs.route({}).base_url), ('', ''))
        with mock.patch.dict(routes.CHECKED):
            del routes.CHECKED['claude']
            self.assertIsNone(runs.route({}))
            self.assertFalse(runs.takes({'action': 'start', 'job_id': self.job, 'message': 'x'}))

    def test_the_sign_in_is_never_read_here(self):
        code = (ROOT / 'machine/engine/claude_program.py').read_text()
        self.assertNotIn('credentials', code.split('"""', 2)[2])
        self.assertNotIn('.claude/', code)
        self.assertNotIn('CLAUDE_CODE_OAUTH_TOKEN', claude_program.VARIABLES)


del test_own_loop.LoopTest, test_own_loop.RunnerTest, test_own_loop.StartMessage  # theirs run in their own file



class History(unittest.TestCase):
    """What a program that starts anew is told of a session."""

    def steps(self, many, long):
        return [{'type': 'message', 'role': 'user', 'text': 'Plan the trip'}] + [
            one for n in range(many) for one in ({'type': 'call', 'id': f'c{n}', 'name': 'read', 'arguments': '{}'}, {'type': 'result', 'call': f'c{n}', 'output': f'begin{n} ' + 'x' * long + f' end{n}'})]

    def test_a_short_one_is_told_whole(self):
        said = claude_program.history(self.steps(3, 5000))
        self.assertNotIn('shortened', said)
        self.assertEqual(said.count('x' * 5000), 3)

    def test_a_long_one_fits_the_model(self):
        """It is one message: too long for the model, and every next message in that to-do failed for good."""
        said = claude_program.history(self.steps(60, 20_000))
        self.assertLess(len(said), claude_program.HISTORY * 1.1)
        self.assertIn('Plan the trip', said)
        self.assertTrue(all(f'begin{n} ' in said and f' end{n}' in said for n in range(60)))
        self.assertIn('begin59 ' + 'x' * 20_000, said)  # the last ones stay whole

    def test_one_of_words_alone_loses_its_oldest(self):
        said = claude_program.history([{'type': 'message', 'role': 'user', 'text': f'word{n} ' + 'y' * 20_000} for n in range(40)])
        self.assertLess(len(said), claude_program.HISTORY * 1.1)
        self.assertNotIn('word0 ', said)
        self.assertIn('word39 ', said)
        self.assertIn('earlier steps are left out', said)


if __name__ == '__main__':
    unittest.main()
