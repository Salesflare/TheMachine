"""Run stamps (machine/runs/run_stamp.py): a row The Machine's AI writes names the run and the try that wrote it, and from the rows
alone that stamp resolves to the run, a try with its model, the fixed prompt text it was given and the code version. A
fallback is a second try; an older row, an older plugin and a call from outside a run stay NULL; a spoofed run binds
nothing; deletes reach the stamps. A temporary store with made-up data, the Gateway's runner and OpenClaw's session
store faked. No model call, no send."""
import contextlib
import json
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import unittest
from unittest.mock import patch

try:  # OpenClaw compresses some events with zstd; Python has it from 3.14 (an older one reads the plain events only)
    from compression import zstd
except ImportError:
    zstd = None

from machine.runs import experience
import machine.main as machine_main
import retention
from machine.config import RULE_FILES
from machine.prompts.review import instructions
from machine.store import proposals
from machine.store.review import REVIEW_SESSION_PREFIX
from machine.runs import run_record
from machine.runs import run_stamp
from machine import timeutil

RULES = {path.name: path.read_text(encoding='utf-8') for path in RULE_FILES}


class Rig(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.dir = Path(self.temp.name)
        self.store = machine_main.Store(self.dir / 'events.sqlite')
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                             'title': 'Quote', 'body': 'Please send the quote to Example Corp.', 'metadata': {}, 'deleted': False}])
        self.sid = self.store.suggest('task', 'Send the quote', 'I can draft this.', [1])['id']
        self.app = object.__new__(machine_main.App)
        self.app.batch_review_on = lambda: False  # the agent turn (batched runs: test_review_batch_calls.py)
        self.app.store = self.store
        self.app.config = {'accounts': [{'id': 'work', 'email': 'sam@example.com'}], 'review_worker': {'enabled': True},
                           'agent_db': str(self.dir / 'openclaw-agent.sqlite')}
        self.store.code_version = 'release-test'
        self.receipts = {'start': {'status': 'admitted'}, 'status': {'status': 'pending'}, 'stop': {'status': 'aborted'}}

    def runner(self, request):
        def node(command, input=None, **kw):
            return type('R', (), {'returncode': 0, 'stdout': json.dumps(self.receipts[json.loads(input)['action']])})()
        with patch.object(subprocess, 'run', side_effect=node):
            return self.app.preparation_gateway(request)

    def prepare(self):
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        self.app.preparation_step(self.runner)
        return self.one('SELECT job_id FROM preparations WHERE suggestion_id=?', self.sid)

    def rows(self, sql, *args):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute(sql, args)]

    def one(self, sql, *args):
        with self.store.connect() as db:
            row = db.execute(sql, args).fetchone()
            return row[0] if row else None

    def resolve(self, run_id, attempt):
        with self.store.connect() as db:
            return run_stamp.resolve(db, run_id, attempt)

    def session(self, key, said):
        """OpenClaw's own store of a session, as its database keeps it: windows and their events, some compressed."""
        with contextlib.closing(sqlite3.connect(self.dir / 'openclaw-agent.sqlite')) as db:
            db.execute('CREATE TABLE IF NOT EXISTS session_windows(session_id TEXT PRIMARY KEY,session_key TEXT,previous_session_id TEXT,created_at INTEGER,model_provider TEXT,model TEXT)')
            db.execute('CREATE TABLE IF NOT EXISTS transcript_events(session_id TEXT,seq INTEGER,event_json TEXT,event_zstd BLOB,created_at INTEGER,message_role TEXT)')
            db.execute('INSERT INTO session_windows VALUES(?,?,NULL,1,NULL,NULL)', ('w-' + key[-6:], key))
            for n, (role, provider, model) in enumerate(said):
                event = json.dumps({'type': 'message', 'message': {'role': role, 'provider': provider, 'model': model, 'usage': {'input': 1000, 'output': 50},
                                                                   'content': [{'type': 'text', 'text': 'MADE-UP REPLY TEXT'}]}})
                packed = n % 2 == 1 and zstd is not None
                db.execute('INSERT INTO transcript_events VALUES(?,?,?,?,?,?)', ('w-' + key[-6:], n, None if packed else event,
                                                                                 zstd.compress(event.encode()) if packed else None, n, role))
            db.commit()


class RunStampTests(Rig):
    def test_a_preparation_names_its_run_try_model_prompt_and_code_version(self):
        job = self.prepare()
        with self.store.connect() as db, run_stamp.bound({'_session': 'agent:main:assistant-review-preparation-' + job, '_run': job}):
            db.execute("UPDATE suggestions SET body='The draft is ready.' WHERE id=?", (self.sid,))
            proposals.note(db, self.sid, 'preparation')  # what its calls write, without the run passed in by hand
        row = self.rows("SELECT run_id,attempt FROM proposal_revisions WHERE made_by='preparation'")[0]
        self.assertEqual(row, {'run_id': job, 'attempt': 1})
        said = self.resolve(row['run_id'], row['attempt'])
        self.assertEqual((said['run']['kind'], said['run']['code_version']), ('preparation', 'release-test'))
        self.assertEqual((said['attempt']['asked_model'], said['attempt']['basis']), ('default', 'unknown'))
        self.assertEqual([(p['name'], p['text']) for p in said['instructions']], [('rules.PREPARATION.md', RULES['PREPARATION.md'])])
        self.assertEqual(said['instructions'][0]['hash'], run_stamp.digest(RULES['PREPARATION.md']))

    def test_the_same_text_is_one_row_however_many_runs_used_it(self):
        with self.store.connect() as db:
            for n in range(3):
                run_record.open_run(db, f'r{n}', 'review', timeutil.now())
                run_record.open_attempt(db, f'r{n}', timeutil.now())
                self.assertEqual(run_stamp.given(db, f'r{n}', run_stamp.fixed_parts('review'), timeutil.now()), 2)
                self.assertEqual(run_stamp.given(db, f'r{n}', run_stamp.fixed_parts('review'), timeutil.now()), 0)  # a start sent again
        self.assertEqual(self.one('SELECT count(*) FROM prompt_parts'), 2)
        self.assertEqual(self.one("SELECT count(*) FROM run_inputs WHERE kind='instructions'"), 6)
        self.assertEqual(sorted(r['name'] for r in self.rows('SELECT name FROM prompt_parts')), ['review.instructions', 'rules.AGENTS.md'])
        self.assertEqual(self.one("SELECT text FROM prompt_parts WHERE name='review.instructions'"), instructions())

    def test_a_review_resolves_with_its_fallback_and_its_failure(self):
        run = 'a' * 32
        with self.store.connect() as db:
            db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,attempts,planned) VALUES(?,'starting',?,?,0,1)", (run, timeutil.now(), timeutil.now()))
        self.app.review_step(self.runner)
        self.assertEqual([r['ref'] for r in self.rows("SELECT ref FROM run_inputs WHERE run_id=? AND kind='instructions' ORDER BY id", run)],
                         ['review.instructions', 'rules.AGENTS.md'])
        with self.store.connect() as db, run_stamp.bound({'_session': REVIEW_SESSION_PREFIX + run, '_run': 'other-run'}):
            self.assertEqual(run_stamp.stamp(db), (run, 1))  # a signal review's session names its run (review.service_run)
        with run_stamp.bound({'_session': REVIEW_SESSION_PREFIX + run}):  # the review saves a to-do (cards.py, the proposal log)
            made = self.store.suggest('answer', 'Answer about the quote', 'They asked for the quote.', [1])['id']
        self.assertEqual(self.rows('SELECT run_id,attempt FROM proposal_revisions WHERE suggestion_id=?', made), [{'run_id': run, 'attempt': 1}])
        # It ran on one model, then the runtime fell back to another; then it timed out
        self.session(REVIEW_SESSION_PREFIX + run, [('assistant', 'openai-codex', 'gpt-made-up'), ('user', None, None),
                                                   ('assistant', 'openai-codex', 'gpt-made-up'), ('assistant', 'anthropic', 'claude-made-up')])
        self.receipts['status'] = {'status': 'timed_out'}
        self.app.review_step(self.runner)
        tries = self.rows('SELECT attempt,provider,model,basis,fallback,status,fail_reason,tokens_in FROM run_attempts WHERE run_id=? ORDER BY attempt', run)
        self.assertEqual([(t['attempt'], t['model'], t['basis'], t['fallback'], t['status']) for t in tries],
                         [(1, 'gpt-made-up', 'reported', None, 'replaced'), (2, 'claude-made-up', 'reported', 1, 'timed_out')])
        self.assertEqual(tries[1]['fail_reason'], 'runtime_timeout')
        self.assertEqual(tries[0]['tokens_in'], 2000)
        said = self.resolve(run, 2)
        self.assertEqual((said['run']['kind'], said['run']['code_version'], said['attempt']['provider']), ('review', 'release-test', 'anthropic'))
        self.assertTrue(all(p['text'] for p in said['instructions']))
        with self.store.connect() as db:  # read once: a second look changes nothing
            self.assertEqual(run_stamp.models(db, run, REVIEW_SESSION_PREFIX + run, self.dir / 'openclaw-agent.sqlite', timeutil.now()), 0)
        self.assertEqual(self.one('SELECT count(*) FROM run_attempts WHERE run_id=?', run), 2)

    def test_a_failure_code_stays_when_the_end_carries_none(self):
        job = self.prepare()
        with self.store.connect() as db:
            self.assertTrue(run_stamp.failed(db, job, 'completion_unconfirmed'))
            self.assertFalse(run_stamp.failed(db, job, 'later_code'))  # the first code known stays
            self.assertFalse(run_stamp.failed(db, job, 'not a code'))
            run_record.finish(db, job, 'aborted', timeutil.now(), '')
        self.assertEqual(self.rows('SELECT status,fail_reason FROM run_attempts WHERE run_id=?', job), [{'status': 'aborted', 'fail_reason': 'completion_unconfirmed'}])

    def test_outside_a_run_an_old_row_and_a_spoofed_run_stay_null(self):
        with self.store.connect() as db:
            proposals.note(db, self.sid, 'review')  # no call bound: the owner's own chat, an older plugin
        job = self.prepare()
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET title='Send the quote today' WHERE id=?", (self.sid,))
            with run_stamp.bound({'_session': 'agent:main:assistant-review-preparation-x', '_run': 'not-a-run-here'}):
                proposals.note(db, self.sid, 'review')
            db.execute("UPDATE suggestions SET title='Send the quote now' WHERE id=?", (self.sid,))
            with run_stamp.bound({'_session': 'agent:main:assistant-review-preparation-x', '_run': "'; DROP TABLE runs; --"}):
                proposals.note(db, self.sid, 'review')
        stamps = [(r['run_id'], r['attempt']) for r in self.rows('SELECT run_id,attempt FROM proposal_revisions ORDER BY revision')]
        self.assertEqual(stamps, [(None, None)] * 3)  # the suggest's own, then two edits under runs this Machine never started
        self.assertTrue(job)

    def test_the_binding_leaves_the_actions_arguments_as_they_were(self):
        args = {'suggestion_id': 's1', '_session': 'agent:main:assistant-review-preparation-x', '_run': 'r1'}
        with run_stamp.bound(args) as call:
            self.assertEqual(call, ('agent:main:assistant-review-preparation-x', 'r1'))
            self.assertEqual(args, {'suggestion_id': 's1'})
        with run_stamp.bound(None) as call:
            self.assertIsNone(call)
        with self.store.connect() as db:
            self.assertEqual(run_stamp.stamp(db), (None, None))  # nothing stays bound after the call

    def test_prompt_parts_hold_no_owner_data_and_deletes_reach_the_stamps(self):
        job = self.prepare()
        with self.store.connect() as db, run_stamp.bound({'_run': job}):
            db.execute("UPDATE suggestions SET body='The draft is ready.' WHERE id=?", (self.sid,))
            proposals.note(db, self.sid, 'preparation')
        texts = [r['text'] for r in self.rows('SELECT text FROM prompt_parts')]
        self.assertEqual(texts, [RULES['PREPARATION.md']])
        self.assertFalse(any(word in text for text in texts for word in ('Example Corp', 'Send the quote', 'sam@example.com')))
        with self.store.connect() as db:  # the to-do's runs go (Work Fleet removal, a deleted to-do: experience.forget_jobs)
            experience.forget_jobs(db, experience.jobs(db, [self.sid]))
        self.assertEqual(self.rows('SELECT id FROM runs WHERE id=?', job), [])
        self.assertEqual(self.rows('SELECT run_id FROM run_inputs WHERE run_id=?', job), [])
        self.assertEqual(len(self.rows('SELECT hash FROM prompt_parts')), 1)  # the release's own text stays until the nightly pass
        nightly = lambda: retention.run(self.store.connect, str(self.dir / 'events.sqlite'), rotate=False, busy=0, config={})['prompt_parts']
        with self.store.connect() as db:
            run_record.open_run(db, 'r-kept', 'review', timeutil.now())
            run_stamp.given(db, 'r-kept', run_stamp.fixed_parts('review'), timeutil.now())
        self.assertEqual(nightly(), 1)  # the text no run names any more goes
        self.assertEqual(sorted(r['name'] for r in self.rows('SELECT name FROM prompt_parts')), ['review.instructions', 'rules.AGENTS.md'])
        self.assertEqual(nightly(), 0)  # what a run names stays: a second pass changes nothing
        # a revision's stamp is two columns on its row: the row's own deletes take it (proposals.py), nothing else names it
        self.assertEqual(self.rows("SELECT run_id FROM proposal_revisions WHERE made_by='preparation'"), [{'run_id': job}])

    def test_the_table_is_in_the_data_dictionary(self):
        from machine.export import coverage, inventory
        self.assertIn('prompt_parts', {name for names in inventory._BY_PART.values() for name in names})
        self.assertIn('prompt_parts', coverage.EXPORTED)  # the knowledge export carries the parts its runs name


if __name__ == '__main__':
    unittest.main()
