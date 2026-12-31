"""What each to-do run is for, one word (Preparation.run_purpose), and that the plugin gets it by the run's id
(openclaw-plugin/purpose.ts, tests/test_purpose.mjs). No model and no Gateway."""
import json
import shutil
import subprocess
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from machine import action_basis
from machine.app import preparation
from tests import test_one_turn_lookup as lookup


class Purpose(unittest.TestCase):
    model = lookup.Lookups.model

    def setUp(self):
        """A made-up to-do with a draft."""
        lookup.Lookups.setUp(self)
        self.assertEqual(lookup.Lookups.do(self, lookup.draft()), [])

    def change(self, said='Make it shorter', id='chat-1'):
        """The runs the owner's words on it start."""
        self.store.decide(self.sid, 'other', said, id, 'dashboard')
        sent = []
        self.app.preparation_step(lambda request: sent.append(request) or {'status': 'admitted'})
        return [r for r in sent if r.get('message')]

    def job(self, **more):
        return {'suggestion_id': self.sid, 'job_id': 'a' * 32, 'ahead': False, 'decision_id': 'none', **more}

    def test_the_better_model_only_for_what_our_engine_takes(self):
        path = self.app.config['openclaw_config'] = str(Path(tempfile.mkdtemp()) / 'openclaw.json')
        self.addCleanup(shutil.rmtree, Path(path).parent)
        Path(path).write_text(json.dumps({'agents': {'defaults': {'model': 'included/gpt-6-luna', 'models': {'included/gpt-6-luna': {}, 'included/gpt-6.1-terra': {}}}}}))
        asked, takes = [], [True]
        loop = SimpleNamespace(elsewhere={}, takes=lambda r: takes[0], start_chars=lambda r: None, handle=lambda r: asked.append(r.get('model')) or {'run_id': r['job_id'], 'status': 'admitted'})
        there = []
        program = lambda config, payload, run: there.append(payload.get('model')) or {'run_id': payload['job_id'], 'status': 'admitted'}  # noqa: E731
        self.app.status_helper = True

        def start(n, **more):
            self.app.preparation_gateway({'action': 'start', 'job_id': f'{n:032x}', 'message': 'x', **more})
            return (asked or [None]).pop(), (there or [None]).pop()
        with patch.object(type(self.app), 'own_loop', lambda app: loop), patch.object(preparation.run_status, 'check', program):
            self.assertEqual(start(1), (None, None))  # off
            self.app.config['own_loop_terra'] = True
            self.assertEqual(start(2), ('gpt-6.1-terra', None))
            for used, model in ((15.9, 'gpt-6.1-terra'), (16.0, None)):  # near the month's end of Included AI: the main model again
                self.app.included_budget_seen = (0, {'used': used, 'drafts_used': 1.0, 'cap': 20.0, 'resets_at': time.time() + 9e5})
                self.assertEqual(start(8), (model, None), used)
            self.app.included_budget_seen[1]['resets_at'] = 0  # a new month
            self.assertEqual(start(9), ('gpt-6.1-terra', None))
            self.assertEqual(start(3, provider='included', model='gpt-6-luna'), ('gpt-6-luna', None))  # picked for this chat
            self.assertEqual(start(4, kind='review', background=True), (None, None))
            takes[0] = False
            there.clear()
            self.app.preparation_gateway({'action': 'start', 'job_id': f'{5:032x}', 'message': 'x'})
            self.assertEqual((asked, there), ([], [None]))  # OpenClaw's: on the main model, as before
            takes[0], loop.handle = True, lambda r: None  # our engine couldn't start it
            self.app.preparation_gateway({'action': 'start', 'job_id': f'{6:032x}', 'message': 'x'})
            self.assertEqual(there, [None, None])
            Path(path).write_text(json.dumps({'agents': {'defaults': {'model': 'openai/gpt-6.2-sol'}}}))
            loop.handle = lambda r: asked.append(r.get('model')) or {'run_id': r['job_id'], 'status': 'admitted'}
            self.assertEqual(start(7)[0], None)  # another AI: its own model

    def no_draft(self):
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET next_action=NULL WHERE id=?', (self.sid,))

    def test_the_word_a_start_carries(self):
        self.assertEqual([r['purpose'] for r in self.change()], ['change'])
        self.setUp()
        self.no_draft()
        self.assertEqual([r['purpose'] for r in self.change(said='What did they ask?')], ['chat'])

    def test_a_do_it_is_one_in_any_session(self):
        self.assertEqual(self.app.run_purpose(self.job()), 'do_it')
        self.assertEqual(self.app.run_purpose(self.job(session_job_id='b' * 32)), 'do_it')  # after a draft made ahead: the same session
        self.assertEqual(self.app.run_purpose(self.job(ahead=True)), 'draft')
        self.no_draft()
        self.assertEqual(self.app.run_purpose(self.job(), 'a follow-up review wants it changed'), 'change')

    def test_one_that_carries_on_is_for_what_it_carries_on(self):
        for words in (False, True):
            with self.subTest(words=words):
                if words:
                    self.assertEqual([r['purpose'] for r in self.change()], ['change'])
                expected = 'change' if words else 'do_it'
                for n, choice in enumerate(('continue', 'retry', 'continue')):  # Slack's reads, Try again, a tool server
                    with self.store.connect() as db:
                        db.execute('INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES(?,?,?,?,?,?)',
                                   (f'on:{words}{n}', self.sid, choice, '', 'assistant', preparation.now()))
                    self.assertEqual(self.app.run_purpose(self.job(decision_id=f'on:{words}{n}')), expected)
        self.assertEqual(self.app.run_purpose(self.job(decision_id=action_basis.SNOOZE_RESUMED + preparation.now())), 'change')
        # The automatic retry is a new job in the same session, on the same decision
        self.assertEqual(self.app.run_purpose(self.job(job_id='c' * 32, session_job_id='a' * 32, decision_id='chat-1', auto_retries=1)), 'change')

    def test_the_plugin_gets_it_by_the_runs_id(self):
        sent = []

        def program(command, input=None, **more):
            sent.append(json.loads(input))
            return subprocess.CompletedProcess(command, 0, json.dumps({'run_id': 'a' * 32, 'status': 'unavailable'}), '')
        ask = lambda job: self.app.action('run_purpose', {'job_id': job})  # noqa: E731
        self.assertEqual(ask('a' * 32), {'purpose': None})
        request = {'action': 'start', 'job_id': 'a' * 32, 'session_job_id': 'a' * 32, 'message': 'made up'}
        with patch.object(preparation.subprocess, 'run', program):
            self.app.preparation_gateway({**request, 'purpose': 'do_it'})
            self.app.preparation_gateway({**request, 'job_id': 'b' * 32})  # one that doesn't say: it goes all the same
        self.assertEqual([s['job_id'][0] for s in sent if s['action'] == 'start'], ['a', 'b'])
        self.assertEqual((ask('a' * 32), ask('b' * 32), ask(None)), ({'purpose': 'do_it'}, {'purpose': None}, {'purpose': None}))

    def test_after_a_restart_it_is_worked_out_again(self):
        for draft, words, word in ((True, 'Make it shorter', 'change'), (False, 'What did they ask?', 'chat')):
            with self.subTest(word):
                self.setUp()
                if not draft:
                    self.no_draft()
                job = self.change(said=words)[0]['job_id']
                self.app.__dict__.pop('run_purposes', None)
                self.assertEqual(self.app.action('run_purpose', {'job_id': job}), {'purpose': word})
                with self.store.connect() as db:
                    db.execute('UPDATE suggestions SET early=1 WHERE id=?', (self.sid,))
                self.assertEqual(self.app.action('run_purpose', {'job_id': job}), {'purpose': 'draft'})


if __name__ == '__main__':
    unittest.main()
