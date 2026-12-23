"""The comparison of the own loop with OpenClaw (evals/own-loop/run.py), both sides whole against a scripted model: each
does a made-up to-do through the app's own steps, saves a result and carries on in the to-do's chat. It prints what each
side sent, how long it took and the memory it used. The OpenClaw side needs OPENCLAW_PACKAGE_DIR (CI has it)."""
import http.server
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tests'))
import engine_program  # noqa: E402
import test_engine_tool_lists  # noqa: E402
OPENCLAW = os.environ.get('OPENCLAW_PACKAGE_DIR')
PI = os.environ.get('PI_PACKAGE_DIR')
PI_VERSION = '1.11.0'
SHORT = {'An assistant did a to-do. The result below': 'No.',  # what the app asks the small model as a run saves: machine/prompts/words_only.py
         'An assistant is about to send its owner this reply': 'TRUE'}  # and machine/app/routine_chat.py


def job_id(items):
    """The run's own id as its newest start message names it. OpenClaw adds an item of its own after that message, and a
    chat's session holds the earlier starts too, so it is the last id said that way, not one in the last item."""
    texts = [''.join(p.get('text', '') for p in i['content']) if isinstance(i['content'], list) else i['content'] for i in items if i.get('role') == 'user']
    said = re.findall(r'Preparation job ID: ([a-f0-9]{32})', '\n'.join(texts))
    if not said:
        raise AssertionError('no job id in the start message')
    return said[-1]


class ScriptedRelay:
    """Stands where relay.py stands: status first, then prepare, then a last word. A call without tools is one of the app's
    short questions, not a run: a word back, as a model would, and kept in `short`. `wrong`: a run that didn't name its job."""

    def __init__(self):
        self.calls, self.short, self.wrong, self.label, relay = [], [], [], '', self

        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def do_GET(self):
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b'{"stopped": "", "left": 1000000}')

            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
                if self.path == '/label':
                    relay.label = body['label']
                    data = b'{}'
                    self.send_response(200)
                    self.send_header('Content-Length', '2')
                    self.end_headers()
                    return self.wfile.write(data)
                items = body['input']
                if not body.get('tools'):
                    asked = next((known for known in SHORT if known in json.dumps(items)), json.dumps(items))
                    relay.short.append(asked)
                    return self.say(body, {'type': 'message', 'id': f'msg_short_{len(relay.short)}', 'status': 'completed', 'role': 'assistant', 'content': [{'type': 'output_text', 'text': SHORT.get(asked, 'No.'), 'annotations': []}]})
                start = max(n for n, i in enumerate(items) if i.get('role') == 'user')
                done = sum(1 for i in items[start:] if i.get('type') == 'function_call_output')
                relay.calls.append({'label': relay.label, 'at': time.monotonic(), 'chars': len(json.dumps(body)), 'instructions': len(body.get('instructions') or ''),
                                    'tools': len(json.dumps(body.get('tools') or [])), 'names': [t.get('name') or t.get('type') for t in body.get('tools') or []], 'offered': test_engine_tool_lists.offered(body), 'done': done})
                text = json.dumps(items)
                sid = re.search(r'suggestion_id\W{1,6}([a-f0-9]{8,})', text) or re.search(r'uggestion (?:id )?([a-f0-9]{8,})', text)
                if done == 1:
                    try:
                        job_id(items)
                    except AssertionError as error:  # said to the run, which a cut connection would only make try again
                        relay.wrong.append(f"{relay.label}: {error}")
                        data = b'{"error": {"message": "made up: no job id", "type": "invalid_request_error"}}'
                        self.send_response(400)
                        self.send_header('Content-Type', 'application/json')
                        self.send_header('Content-Length', str(len(data)))
                        self.end_headers()
                        return self.wfile.write(data)
                if done < 2:
                    args = {'suggestion_id': sid.group(1) if sid else '', **({} if done == 0 else {
                        'job_id': job_id(items), 'outcome': 'needs_you', 'needs': 'read this', 'note_kind': 'continue', 'body': 'Made up result ' + relay.label})}
                    item = {'type': 'function_call', 'id': f'fc_{len(relay.calls)}', 'call_id': f'call_{len(relay.calls)}', 'status': 'completed', 'name': 'assistant_signals',
                            'arguments': json.dumps({'action': 'status' if done == 0 else 'prepare', 'args': args})}
                    if 'assistant_signals' not in relay.calls[-1]['names']:  # behind OpenClaw's tool search
                        item.update(name='dispatch_action', arguments=json.dumps({'id': 'assistant_signals', 'args': json.loads(item['arguments'])}))
                else:
                    item = {'type': 'message', 'id': f'msg_{len(relay.calls)}', 'status': 'completed', 'role': 'assistant', 'content': [{'type': 'output_text', 'text': 'Saved.', 'annotations': []}]}
                self.say(body, item)

            def say(self, body, item):
                text = json.dumps(body['input'])
                answer = {'id': 'resp_' + item['id'], 'object': 'response', 'created_at': 1, 'model': body['model'], 'output': [], 'status': 'in_progress'}
                events = [{'type': 'response.created', 'response': answer}, {'type': 'response.output_item.added', 'output_index': 0, 'item': {**item, **({'arguments': ''} if 'arguments' in item else {'content': []})}}]
                if 'arguments' in item:
                    events.append({'type': 'response.function_call_arguments.done', 'item_id': item['id'], 'output_index': 0, 'arguments': item['arguments']})
                events += [{'type': 'response.output_item.done', 'output_index': 0, 'item': item},
                           {'type': 'response.completed', 'response': {**answer, 'status': 'completed', 'output': [item], 'usage': {'input_tokens': len(text) // 4, 'output_tokens': 9, 'total_tokens': len(text) // 4 + 9,
                                                                                                             'input_tokens_details': {'cached_tokens': 0}, 'output_tokens_details': {'reasoning_tokens': 0}}}}]
                self.send_response(200)
                self.send_header('Content-Type', 'text/event-stream')
                self.send_header('Connection', 'close')
                self.end_headers()
                for n, event in enumerate(events):
                    self.wfile.write(f"event: {event['type']}\ndata: {json.dumps({**event, 'sequence_number': n})}\n\n".encode())
                self.close_connection = True
        self.server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()


class Repeats(unittest.TestCase):
    """The repeated runs' own arithmetic and cases (evals/own-loop/repeats.py, make_cases2.py). No model."""

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(ROOT / 'evals/own-loop'))
        cls.addClassCleanup(sys.path.remove, str(ROOT / 'evals/own-loop'))
        import make_cases2
        import repeats
        cls.repeats, cls.fresh = repeats, make_cases2

    def test_a_third_judge_only_decides_when_two_differ(self):
        for votes, out in (([], None), ([['x']], None), ([['x'], ['y']], True), ([[], []], False), ([['x'], []], None), ([['x'], [], ['z']], True), ([[], ['x'], []], False)):
            self.assertIs(self.repeats.serious(votes), out, votes)

    def test_the_verdict_counts_both_sides_and_cases_not_runs(self):
        side = lambda bad, cases=30: {f'c{n:02}': [n < bad] * 3 for n in range(cases)}
        same = self.repeats.verdict(side(10), side(10))
        self.assertEqual((same['gap'], same['says']), (0, 'passed'))
        self.assertEqual(self.repeats.verdict(side(20), side(10))['says'], 'worse')
        self.assertEqual(self.repeats.verdict(side(10), side(20))['says'], 'passed')
        mixed = [{f'c{n:02}': [n in bad] * 3 for n in range(30)} for bad in (range(5), range(5, 9))]  # each bad in other cases
        self.assertEqual(self.repeats.verdict(*mixed)['says'], 'undecided')
        self.assertAlmostEqual(self.repeats.t_value(29), 1.3114, 3)
        for wrong in (side(1, 9), {**side(1), 'c00': [True]}):
            with self.assertRaises(ValueError):
                self.repeats.verdict(wrong, wrong)
        self.assertNotIn('letter', self.repeats.ALONE)

    def test_only_a_clear_worse_ends_the_test_early(self):
        side = lambda bad, rounds: {f'c{n:02}': [n in bad] * rounds for n in range(30)}
        for own, openclaw, rounds, out in ((range(4), range(14), 1, ('go on', False)), (range(14), range(4), 1, ('worse', True)),
                                           (range(8), range(8, 13), 2, ('go on', False)), (range(4), range(14), 3, ('passed', True)),
                                           (range(8), range(8, 16), 3, ('undecided', True))):
            said = self.repeats.look(side(own, rounds), side(openclaw, rounds))
            self.assertEqual((said['rounds'], said['says'], said['stop']), (rounds, *out))

    def test_the_judges_see_how_it_came_and_who_was_in_copy(self):
        case = next(c for c in self.fresh.CASES if c['channel'] == 'whatsapp')
        self.assertEqual(self.repeats.judge.shown(case)['came by'], 'whatsapp')
        self.assertEqual(self.repeats.judge.shown({**case, 'cc': 'Mira'})['cc'], 'Mira')
        for channel, address in (('whatsapp', 'robin@northfold.example'), ('outlook', 'robin@northfold-uk.example')):  # the owner's own, so giving it is no invention
            self.assertIn(address, self.repeats.judge.shown({**case, 'channel': channel})['owner'])
        self.assertIn('"attached files" names the files', self.repeats.ALONE)

    def test_claude_calls_stop_at_a_number_of_dollars(self):
        import relay
        self.assertAlmostEqual(relay.dollars('claude-opus-5-5', 1000, 10000, 100000, 1000), .094)
        with tempfile.TemporaryDirectory() as folder:
            state = relay.State(folder, 1.0, 0, 'dollars')
            row = {'n': 1, 'input': 5, 'status': 200, 'dollars': .3}
            self.assertTrue(state.admit(.6))
            self.assertIsNone(state.admit(.5))  # with what is under way
            self.assertEqual(state.stopped, 'cap')
            state.done(dict(row), .6)
            self.assertAlmostEqual(relay.State(folder, 1.0, 0, 'dollars').used, .3)

    def test_runs_side_by_side_keep_their_own_label(self):
        import relay
        with tempfile.TemporaryDirectory() as folder:
            state = relay.State(folder, 100, 0)
            state.labels.update({'/a': ('own:c01:0', 1.0), '/b': ('openclaw:c01:0', 2.0)})
            self.assertEqual([state.admit(1, side)[1][0] for side in ('/a', '/b', '')], ['own:c01:0', 'openclaw:c01:0', 'none'])

    def test_fresh_cases_are_not_the_ones_that_ran_and_their_threads_look_real(self):
        ran = {c['key'] for c in json.loads((ROOT / 'evals/own-loop/cases.json').read_text())} - set(self.fresh.UNSEEN)
        fresh = json.loads((ROOT / 'evals/own-loop/cases2.json').read_text())
        self.assertEqual(fresh, self.fresh.CASES)
        self.assertFalse(ran & {c['key'] for c in fresh})
        for c in fresh:
            self.assertRegex(c['thread'], '^[a-f0-9]{15}$')
        for size, keys in self.fresh.SIZES.items():
            self.assertEqual(len(set(keys) & {c['key'] for c in fresh}), size)


class StandInTest(unittest.TestCase):
    def test_the_newest_start_names_the_run(self):
        said = lambda text: {'role': 'user', 'content': [{'type': 'input_text', 'text': text}]}
        items = [said(f'Do it. Preparation job ID: {"a" * 32}.\njob_id={"a" * 32}'), said(f'Their note. Preparation job ID: {"b" * 32}. Attachments: x/{"c" * 32}'),
                 said('OpenClaw runtime context: session ' + 'd' * 32)]
        self.assertEqual((job_id(items), job_id(items[:1])), ('b' * 32, 'a' * 32))


def free_port():
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        return s.getsockname()[1]


class CompareTest(unittest.TestCase):
    def arm(self, name, *more):
        relay = ScriptedRelay()
        self.addCleanup(relay.server.server_close)
        self.addCleanup(relay.server.shutdown)
        with tempfile.TemporaryDirectory() as folder:
            env = {'PATH': os.environ['PATH'], 'LANG': 'C.UTF-8', 'HOME': folder, 'TMPDIR': folder, 'PYTHONWARNINGS': 'ignore', 'PYTHONFAULTHANDLER': '1', 'TZ': 'Europe/Brussels',
                   # OpenClaw's Gateway starts some twenty threads with a heap each, over 2 GB together: with these about 30% less (a CI slot has 5 GB)
                   'NODE_OPTIONS': '--max-semi-space-size=1', 'MALLOC_ARENA_MAX': '2',
                   **{k: os.environ[k] for k in ('LD_LIBRARY_PATH',) if k in os.environ}}  # where CI's Python finds its own library
            out = Path(folder) / 'out.json'
            ran = subprocess.run([sys.executable, str(ROOT / 'evals/own-loop/run.py'), '--arm', name, '--relay', f'http://127.0.0.1:{relay.server.server_port}', '--home', folder + '/home',
                                  '--openclaw', OPENCLAW or folder, '--node', shutil.which('node') or 'node', '--port', str(free_port()), '--only', 'a01,d01', '--out', str(out), *more],
                                 env=env, capture_output=True, text=True, timeout=600)
            logs = [Path(folder) / 'home' / name for name in ('gateway.log', 'engine.log')]
            told = ran.stdout[-3000:] + ''.join('\nError trace: ' + line for line in ran.stderr[-6000:].splitlines()[-12:]) + ''.join(log.read_text(errors='replace')[-3000:] for log in logs if log.exists())
            self.assertEqual(ran.returncode, 0, told)
            rows = json.loads(out.read_text()) if out.exists() else []
        print(f'\nok {name} {more}: ' + ran.stdout.strip().replace('\n', '\nok   '))
        for call in relay.calls:
            print('ok   call', {k: v for k, v in call.items() if k not in ('at', 'names', 'offered')}, len(call['names']), 'tools')
        print(f'ok   {len(relay.short)} short calls')
        self.assertEqual(relay.wrong, [], told)
        self.assertEqual([said for said in relay.short if said not in SHORT], [])
        for known in SHORT:  # at most once a run, of the three; on a busy server one comes only after the next run began
            self.assertLessEqual(relay.short.count(known), 3, relay.short)
        self.assertEqual(len(rows), 2, told)
        for row in rows:
            for result in row['results']:
                self.assertIn('Made up result', json.dumps(result), told)
            self.assertEqual(row['sends'], 0)
        self.assertEqual([len(r['runs']) for r in rows], [1, 2])
        return rows, relay.calls

    def speed(self, *which):
        ran = subprocess.run([sys.executable, str(ROOT / 'evals/own-loop/speed.py'), *which], capture_output=True, text=True, timeout=300)
        self.assertEqual(ran.returncode, 0, ran.stderr[-2000:])
        print('\nok speed ' + ran.stdout.strip())

    def test_own_loop(self):
        program = engine_program.built()
        if not program:
            self.skipTest('no Rust here')
        self.speed('--engine', program)
        rows, calls = self.arm('own', '--engine', program, '--tools', 'full')
        self.assertTrue(all({'assistant_signals', 'read', 'write', 'exec'} <= set(c['names']) for c in calls))
        self.assertTrue(all(row['tools'] == sorted(calls[0]['names']) for row in rows))  # the results say what the model was really offered

    def test_pi(self):
        package = PI
        if not package:
            if not os.environ.get('GITHUB_ACTIONS'):
                self.skipTest('no pi here')
            folder = tempfile.TemporaryDirectory()
            self.addCleanup(folder.cleanup)
            subprocess.run(['npm', 'install', '--prefix', folder.name, '--ignore-scripts', '--no-audit', '--no-fund', '@earendil-works/pi-coding-agent@' + PI_VERSION], check=True, capture_output=True, timeout=300)
            package = folder.name + '/node_modules/@earendil-works/pi-coding-agent'
        self.speed('--pi', package)
        rows, calls = self.arm('pi', '--pi', package)
        self.assertTrue(all(c['names'] == ['assistant_signals'] for c in calls))

    @unittest.skipUnless(OPENCLAW, 'no OpenClaw here')
    def test_openclaw_with_the_same_tool(self):
        self.arm('openclaw')

    @unittest.skipUnless(OPENCLAW, 'no OpenClaw here')
    def test_openclaw_with_every_tool(self):
        rows, calls = self.arm('openclaw', '--tools', 'full')
        self.assertEqual({row['tools'] for row in rows}, {'full'})
        self.assertNotIn('assistant_signals', calls[0]['names'])
        there = calls[0]['offered']
        self.assertGreater(len(there), 40, 'OpenClaw writes its list of tools another way now: read it again (test_engine_tool_lists.offered)')
        self.assertEqual(test_engine_tool_lists.unaccounted('preparation', there), [], 'new tools in OpenClaw: say in test_engine_tool_lists.py what our own engine does instead')

    @unittest.skipUnless(OPENCLAW, 'no OpenClaw here')
    def test_openclaw_with_every_tool_and_ours_in_view(self):
        _, calls = self.arm('openclaw', '--tools', 'direct')
        self.assertIn('assistant_signals', calls[0]['names'])


if __name__ == '__main__':
    unittest.main()
