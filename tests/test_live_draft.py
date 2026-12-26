"""The draft on a to-do while its run writes it: read from the pieces of the save (machine/engine/writing.py), on our own engine
and on a Claude plan, shown by api/progress and the chat, and nowhere else."""
import json
import re
import sys
import threading
import types
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import test_engine_claude  # noqa: E402
import test_own_loop  # noqa: E402
from machine.app import preparation  # noqa: E402
from machine.engine import gate, runner, writing  # noqa: E402

TEXT = 'Hi Tess,\n\nThursday "works" 👋 for the folders: C:\\new, café. ' + 'We print them on Tuesday. ' * 8 + '\n\nBest,\nRobin'


def save(text=TEXT, **more):
    return {'action': 'prepare', 'args': {'suggestion_id': 'a', 'outcome': 'needs_you', 'body': 'A reply is ready.', 'next_actions': [{'kind': 'email', 'to': ['t@example.org'], 'body': text, 'label': 'Send'}], **more}}


def write(said, text, upto=None):
    said.hear({'type': 'writing', 'new': True})
    for at in range(0, upto or len(text), 7):
        said.hear({'type': 'writing', 'text': text[at:min(at + 7, upto or len(text))]})


class SoFar(unittest.TestCase):
    def test_every_place_it_can_stop(self):
        for text in (json.dumps(save()), json.dumps(save(), ensure_ascii=False, indent=1)):
            last = ''
            for end in range(len(text)):
                said, whole = writing.so_far(text[:end])
                self.assertFalse(whole)
                drafts = writing.checks.drafts(writing.checks.of(said)[1]) if isinstance(said, dict) else []
                now = drafts[0][1] if drafts else ''
                self.assertTrue(TEXT.startswith(now) and len(now) >= len(last), (end, now[-20:]))  # only ever the text itself, and longer
                last = now
            self.assertEqual(last, TEXT)
            self.assertEqual(writing.so_far(text), (json.loads(text), True))

    def test_what_is_no_json(self):
        for text in ('no', '{"a" 1}', '{"a": nope }', '"a\\qb"', '[' * 100_000):
            self.assertIsNone(writing.so_far(text)[0], text[:20])
        for text in ('', ' ', '{', '{"a', '{"a":', '{"a": tr', '[1, 2'):
            self.assertFalse(writing.so_far(text)[1], text)


class Written(unittest.TestCase):
    def test_grows_and_never_shrinks_away(self):
        said, whole = writing.Writing(), json.dumps(save())
        self.assertEqual(said.draft(), ('', False))
        write(said, whole, whole.index('We print'))
        first, writes = said.draft()
        self.assertTrue(writes and TEXT.startswith(first) and len(first) > 40)
        write(said, whole)
        self.assertEqual(said.draft(), (TEXT, False))
        # held back and looked further: it stays, and is no longer "writing"
        write(said, json.dumps({'action': 'events', 'args': {'query': 'x'}}))
        self.assertEqual(said.draft(), (TEXT, False))
        # written anew: in its place once it is as long, or whole
        new = json.dumps(save('Dear Tess, no.'))
        write(said, new, new.index('Tess, no'))
        self.assertEqual(said.draft(), (TEXT, True))
        write(said, new)
        self.assertEqual(said.draft(), ('Dear Tess, no.', False))
        said.over()
        self.assertEqual((said.draft(), said.pieces, said.shown), (('', False), [], ''))

    def test_only_a_message_of_a_save(self):
        for call in ({'action': 'messages', 'args': {'next_actions': [{'kind': 'email', 'body': 'x'}]}}, {'action': 'preparation_blocked', 'args': {'body': 'Needs a sign-in'}},
                     {'action': 'prepare', 'args': {'next_actions': [{'kind': 'finish', 'body': 'x'}], 'body': 'Card text'}}, {'action': 'prepare', 'args': 'words'}):
            said = writing.Writing()
            write(said, json.dumps(call))
            self.assertEqual(said.draft()[0], '', call)

    def test_a_code_it_was_given_is_not_shown(self):
        said = writing.Writing()
        write(said, json.dumps(save('Your code is 482913, bye')))
        run = types.SimpleNamespace(codes={'482913'})
        self.assertNotIn('482913', said.draft(run)[0])


def pieces(server, item, stops):
    """A call as a provider streams it, waiting in the middle until the test has looked."""
    text = item['arguments']

    def say(self, body):
        self.send_response(200)
        self.end_headers()

        def line(**said):
            self.wfile.write(b'data: ' + json.dumps(said).encode() + b'\n\n')
            self.wfile.flush()
        line(type='response.output_item.added', item={**item, 'arguments': ''})
        at = text.index('We print')
        line(type='response.function_call_arguments.delta', delta=text[:at])
        stops[0].set()
        stops[1].wait(10)
        line(type='response.function_call_arguments.delta', delta=text[at:])
        line(type='response.output_item.done', item=item)
        line(type='response.completed', response={'usage': {'input_tokens': 9, 'output_tokens': 5}})
    return say


class OnOurEngine(test_own_loop.Base):
    def test_shown_while_it_is_written_and_never_kept(self):
        self.answers['prepare'] = {'status': 'prepared'}
        stops = threading.Event(), threading.Event()
        item = {'type': 'function_call', 'id': 'fc_1', 'call_id': 'call_1', 'name': gate.NAME, 'arguments': json.dumps(save()), 'status': 'completed'}
        fake = test_own_loop.FakeModel(pieces(None, item, stops))
        runs = runner.Runner(self.app(fake), self.engine)
        with self.assertNoLogs('personal-assistant', 'WARNING'), self.assertLogs('personal-assistant', 'DEBUG') as logs:
            runner.LOG.info('begins')
            runs.handle({'action': 'start', 'job_id': self.job, 'session_job_id': self.job, 'message': 'Do it'})
            self.assertTrue(stops[0].wait(20))
            for _ in range(200):
                if runs.draft_of(self.job)[0]:
                    break
                threading.Event().wait(0.02)
            text, writes = runs.draft_of(self.job)
            self.assertTrue(writes and TEXT.startswith(text) and text.endswith('café.'), text)
            with self.connect() as db:
                self.assertNotIn('folders', '\n'.join(db.iterdump()))  # nothing of it is written down before the save
            stops[1].set()
            self.assertEqual(self.wait(runs)['status'], 'ok')
        self.assertEqual(self.ran(), ['prepare'])
        self.assertEqual(runs.draft_of(self.job), ('', False))
        for _ in range(200):  # let go of right after its end is known (Run.let_go)
            if not runs.runs[self.job].writing.pieces:
                break
            threading.Event().wait(0.02)
        self.assertEqual(runs.runs[self.job].writing.pieces, [])
        self.assertNotIn('folders', '\n'.join(logs.output))
        self.assertEqual(runs.draft_of('nobody'), ('', False))


class OnAClaudePlan(test_engine_claude.ClaudeTest):
    def test_the_same(self):
        self.answers['prepare'] = {'status': 'prepared'}
        heard, hear = [], writing.Writing.hear
        with mock.patch.object(writing.Writing, 'hear', lambda self, said: (hear(self, said), heard.append(self.draft()[0]))):
            fake = test_engine_claude.FakeClaude([{'type': 'tool_use', 'id': 'toolu_1', 'name': test_engine_claude.claude_program.PREFIX + gate.NAME, 'input': save()}])
            self.assertEqual(self.go(fake).status, 'ok')
        self.assertIn(TEXT, heard)


# The tests of the classes these stand on run in their own files
for one in (OnOurEngine, OnAClaudePlan):
    for name in dir(one):
        if name.startswith('test_') and name not in vars(one):
            setattr(one, name, None)


class OnThePage(unittest.TestCase):
    def test_from_the_run_and_from_nowhere_else(self):
        app = types.SimpleNamespace(one_turn_draft=lambda job: '')
        self.assertEqual(preparation.PreparationApp.live_draft(app, 'j'), ('', False))  # no engine of our own: as before
        app._own_loop = types.SimpleNamespace(draft_of=lambda job: ('Hi Tess', True), tell_runs=lambda: None)
        self.assertEqual(preparation.PreparationApp.live_draft(app, 'j'), ('Hi Tess', True))
        app.one_turn_draft = lambda job: 'One turn'
        self.assertEqual(preparation.PreparationApp.live_draft(app, 'j'), ('One turn', True))

    def test_talk_and_the_watch_only_know_the_saved_one(self):
        """Half a draft is never read out, sent or edited: only its page and its chat ask for it."""
        asks = {str(p.relative_to(ROOT)) for p in (ROOT / 'machine').rglob('*.py') if re.search(r'\blive_draft\(|\bdraft_of\(', p.read_text())}
        self.assertEqual(asks, {'machine/app/preparation.py', 'machine/app/card_chat.py', 'machine/engine/runner.py'})


if __name__ == '__main__':
    unittest.main()
