"""The Machine's own record of a run (machine/runs/run_record.py, own_transcript): a to-do's run leaves its start, the owner's chat
messages, the replies and its attempts in the database, so the conversation reads back with the Gateway gone; unknown
stays unknown and a fallback is a second attempt; hidden reasoning is never stored; seeded secrets reach no stored
value; an older run, an older plugin and the flag off all keep working; deletes reach the rows. A temporary store with
made-up data, the Gateway's runner and its session read mocked. No model call, no send."""
import datetime as dt
import json
import logging
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import machine.main as machine_main
from machine.learning import memory_use
from machine.runs import run_record
from machine import timeutil

TOKEN = 'ghp_' + 'a1B2' * 9
SEEDS = (TOKEN, 'hunter2-made-up', '482913', '0123456789abcdef')  # a token, a password, a one-time code, a link's signature
LINK = 'https://files.example.com/a/report.pdf?X-Amz-Signature=0123456789abcdef&X-Amz-Expires=300'


class Rig(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                             'title': 'Quote', 'body': 'Please send the quote.', 'metadata': {}, 'deleted': False}])
        self.sid = self.store.suggest('task', 'Send the quote', 'I can draft this.', [1])['id']
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config = self.store, {'accounts': []}
        self.store.code_version = 'release-test'
        self.receipts = {'start': {'status': 'admitted'}, 'status': {'status': 'pending'}, 'stop': {'status': 'aborted'}}
        self.session = None  # what the Gateway's session read returns; None: the Gateway is gone

    def runner(self, request):
        def node(command, input=None, **kw):
            return type('R', (), {'returncode': 0, 'stdout': json.dumps(self.receipts[json.loads(input)['action']])})()
        with patch.object(subprocess, 'run', side_effect=node):
            return self.app.preparation_gateway(request)

    def step(self):
        self.app.preparation_step(self.runner)
        return self.one('SELECT job_id FROM preparations WHERE suggestion_id=?', self.sid)

    def rows(self, sql, *args):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute(sql, args)]

    def one(self, sql, *args):
        with self.store.connect() as db:
            return db.execute(sql, args).fetchone()[0]

    def tool(self, job, call, params, result=None, error=None):
        self.app.preparation_tool_action('preparation_tool_intent', {'job_id': job, 'call_id': call, 'tool': params.pop('_tool', 'assistant_signals'), 'params': params})
        return self.app.preparation_tool_action('preparation_tool_result', {'job_id': job, 'call_id': call, 'result': result, 'error': error})

    def saves(self, job, reply, call='c1'):
        return self.tool(job, call, {'action': 'prepare', 'args': {'suggestion_id': self.sid, 'reply': reply, 'next_actions': []}}, {'ok': True})

    def ends(self, status='ok', **receipt):
        self.receipts['status'] = {'status': status, **receipt}
        self.app.preparation_step(self.runner)
        self.receipts['status'] = {'status': 'pending'}

    def chat(self):
        """The to-do's chat as the dashboard reads it, the session read mocked."""
        with patch.object(type(self.app), 'card_chat_gateway', lambda app, request: self.session or {'error': 'unavailable', 'reason': 'offline'}):
            return self.app.card_chat(self.sid)

    def said(self, job, text, provider='openai-codex', model='gpt-made-up', **more):
        return {'role': 'assistant', 'provider': provider, 'model': model, 'timestamp': 1_800_000_000_000, 'content': [
            {'type': 'thinking', 'thinking': 'HIDDEN PLAN: weigh the options first'}, {'type': 'text', 'text': text}], '__openclaw': {'runId': job}, **more}

    def conversation(self, **more):
        with self.store.connect() as db:
            return run_record.conversation(db, self.sid, **more)

    def talk(self):
        """Do it, a saved reply, a chat message, then a free-text reply the chat reads from the session."""
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        first = self.step()
        self.saves(first, 'Here is the draft for the quote.')
        self.ends()
        self.store.decide(self.sid, 'other', 'Make it shorter please', 'chat-1', 'dashboard')
        second = self.step()
        self.ends()
        self.session = {'messages': [
            {'role': 'user', 'content': [{'type': 'text', 'text': 'THE SERVICE PROMPT'}], '__openclaw': {'runId': second}},
            self.said(second, 'Shorter now: the quote is attached.', usage={'input': 1200, 'output': 40}),
            {'role': 'toolResult', 'content': [{'type': 'text', 'text': 'A TOOL RESULT'}], '__openclaw': {'runId': second}}], 'deltaCursor': 'c1'}
        return first, second


class Flow(Rig):
    def test_the_rows_alone_hold_the_visible_conversation(self):
        first, second = self.talk()
        shown = [(i['kind'], i['text']) for i in self.chat()['items'] if i['kind'] in ('you', 'reply')]
        self.assertEqual(shown, [('reply', 'Here is the draft for the quote.'), ('you', 'Make it shorter please'), ('reply', 'Shorter now: the quote is attached.')])
        self.session = None  # the Gateway and its session store are gone
        self.assertTrue(self.chat()['unavailable'])
        kept = self.conversation()
        self.assertEqual([(t['run_id'], t['role'], t['text'], t['gap']) for t in kept], [
            (first, 'reply', 'Here is the draft for the quote.', ''), (second, 'owner', 'Make it shorter please', ''),
            (second, 'reply', 'Shorter now: the quote is attached.', '')])
        self.assertEqual([t['source'] for t in kept], ['result', 'dashboard', 'history'])
        starts = [t for t in self.conversation(starts=True) if t['role'] == 'start']
        self.assertEqual([t['run_id'] for t in starts], [first, second])
        self.assertTrue(all(t['text'] and self.sid in t['text'] for t in starts))  # the start message as it was sent

    def test_the_run_its_attempt_and_its_inputs_are_named(self):
        first, second = self.talk()
        run = self.rows('SELECT * FROM runs WHERE id=?', first)[0]
        self.assertEqual((run['kind'], run['suggestion_id'], run['decision_id'], run['code_version'], run['status']),
                         ('preparation', self.sid, 'click', 'release-test', 'ok'))
        self.assertEqual(run['session_key'], 'agent:main:assistant-review-preparation-' + first)
        self.assertTrue(run['started_at'] <= run['finished_at'])
        # nothing reported which model ran the first run: asked for the default, ran unknown
        attempt = self.rows('SELECT * FROM run_attempts WHERE run_id=?', first)
        self.assertEqual([(a['attempt'], a['asked_model'], a['provider'], a['model'], a['effort'], a['basis'], a['fallback'], a['status'], a['tokens_in'])
                          for a in attempt], [(1, 'default', 'unknown', 'unknown', 'unknown', 'unknown', None, 'ok', None)])
        self.chat()  # the session read says what ran the second
        attempt = self.rows('SELECT * FROM run_attempts WHERE run_id=?', second)
        self.assertEqual([(a['provider'], a['model'], a['effort'], a['basis'], a['fallback'], a['tokens_in'], a['tokens_out']) for a in attempt],
                         [('openai-codex', 'gpt-made-up', 'unknown', 'reported', None, 1200, 40)])
        inputs = {(i['kind'], i['ref']): i for i in self.rows('SELECT * FROM run_inputs WHERE run_id=?', first)}
        self.assertEqual(inputs[('event', '1')]['event_id'], 1)
        self.assertEqual(inputs[('event', '1')]['version'], str(self.one('SELECT version FROM events WHERE id=1')))
        self.assertEqual((inputs[('todo', self.sid)]['suggestion_id'], ('decision', 'click') in inputs), (self.sid, True))
        self.assertGreater(inputs[('prompt', 'start')]['chars'], 1000)
        self.assertIn(('prompt_part', 'base'), inputs)
        self.assertTrue(all(len(i['version']) == 16 for key, i in inputs.items() if key[0].startswith('prompt')))

    def test_hidden_reasoning_and_working_notes_are_never_stored(self):
        first, second = self.talk()
        self.session['messages'].append(self.said(second, 'A WORKING NOTE', textSignature=None, openclawStreamFallback={'copy': True}))
        self.chat()
        everything = json.dumps(self.rows('SELECT * FROM run_turns') + self.rows('SELECT * FROM run_inputs') + self.rows('SELECT * FROM run_attempts'))
        for hidden in ('HIDDEN PLAN', 'A TOOL RESULT', 'A WORKING NOTE'):
            self.assertNotIn(hidden, everything)
        with self.store.connect() as db:
            columns = [r[1] for table in run_record.TABLES for r in db.execute(f'PRAGMA table_info({table})')]
        self.assertEqual([c for c in columns if any(word in c for word in ('reasoning', 'thinking', 'thought'))], [])

    def test_a_second_model_inside_a_run_is_a_second_attempt_marked_fallback(self):
        first, second = self.talk()
        self.session['messages'].append(self.said(second, 'And once more.', provider='anthropic', model='claude-made-up'))
        self.chat()
        attempts = self.rows('SELECT attempt,provider,model,basis,fallback,status FROM run_attempts WHERE run_id=? ORDER BY attempt', second)
        self.assertEqual([tuple(a.values()) for a in attempts], [(1, 'openai-codex', 'gpt-made-up', 'reported', None, 'replaced'),
                                                                (2, 'anthropic', 'claude-made-up', 'reported', 1, 'ok')])

    def test_what_was_asked_is_apart_from_what_ran(self):
        with self.store.connect() as db:
            run_record.open_run(db, 'r1', 'review', timeutil.now())
            self.assertFalse(run_record.open_run(db, 'r1', 'review', timeutil.now()))
            self.assertEqual(run_record.open_attempt(db, 'r1', timeutil.now(), {'provider': 'openai', 'model': 'gpt-made-up', 'effort': 'high'}), 1)
            self.assertEqual(db.execute('SELECT asked_model,asked_effort,model,effort,basis FROM run_attempts').fetchone()[:],
                             ('gpt-made-up', 'high', 'unknown', 'unknown', 'unknown'))
            self.assertEqual(run_record.report(db, 'r1', timeutil.now(), 'openai', None), 1)  # the provider only: the model stays unknown
            self.assertEqual(db.execute('SELECT provider,model,basis FROM run_attempts').fetchone()[:], ('openai', 'unknown', 'reported'))
            self.assertEqual(run_record.report(db, 'r1', timeutil.now(), 'openai', 'gpt-made-up'), 1)
            self.assertIsNone(run_record.report(db, 'no-such-run', timeutil.now(), 'openai', 'gpt-made-up'))
            self.assertTrue(run_record.finish(db, 'r1', 'error', timeutil.now(), 'A long sentence that is no code'))
            self.assertFalse(run_record.finish(db, 'r1', 'ok', timeutil.now()))
            self.assertEqual(db.execute('SELECT status,fail_reason FROM run_attempts').fetchone()[:], ('error', 'other'))

    def test_seeded_secrets_reach_no_stored_value(self):
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        job = self.step()
        self.tool(job, 'b1', {'_tool': 'browser', 'action': 'act', 'request': {'kind': 'type', 'ref': 'e1', 'text': '482913'},
                              'fields': [{'ref': 'e2', 'type': 'password', 'value': 'hunter2-made-up'}], 'url': LINK},
                  {'text': f'Signed in. Your code is 482913. token {TOKEN} password: hunter2-made-up', 'page': LINK})
        self.tool(job, 'b2', {'_tool': 'browser', 'action': 'open', 'url': 'https://example.com/pricing'}, None, f'Failed with Bearer {TOKEN}')
        self.saves(job, f'Done. I signed in with password: hunter2-made-up and verification code 482913, token {TOKEN}. The file: {LINK}', 'c9')
        self.ends()
        self.store.decide(self.sid, 'other', f'Use the verification code 482913 and my password: hunter2-made-up, {TOKEN}', 'chat-1', 'dashboard')
        second = self.step()
        self.ends()
        self.session = {'messages': [self.said(second, f'The verification code is 482913, password: hunter2-made-up, {TOKEN}, {LINK}')], 'deltaCursor': 'c'}
        self.chat()
        turns = json.dumps(self.rows('SELECT text FROM run_turns'))  # the tool calls: tests/test_journal_scrub.py
        for seed in SEEDS:
            self.assertNotIn(seed, turns)
        self.assertIn('https://files.example.com/a/report.pdf?X-Amz-Signature=[redacted:signature]', turns)  # the site and path stay
        for kind in ('secret', 'code', 'signature'):
            self.assertIn(f'[redacted:{kind}]', turns)
        self.assertEqual(self.one("SELECT count(*) FROM run_turns WHERE role IN ('reply','owner') AND text IS NOT NULL"), 3)

    def test_turns_follow_journal_scrub_as_the_tool_calls_do(self):
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        self.saves(self.step(), 'Done. Your verification code is 482913, the booking is for two.')
        self.assertEqual(self.one("SELECT text FROM run_turns WHERE role='reply'"), 'Done. Your verification code is [redacted:code], the booking is for two.')
        self.ends()
        self.store.config = {**(getattr(self.store, 'config', None) or {}), 'journal_scrub': False}  # as StoreCore._connect reads it
        self.store.decide(self.sid, 'other', 'Once more', 'chat-2', 'dashboard')
        self.saves(self.step(), 'Your verification code is 482913', 'c2')
        self.assertEqual(self.one("SELECT text FROM run_turns WHERE role='reply' ORDER BY id DESC LIMIT 1"), 'Your verification code is 482913')

    def test_with_the_flag_off_nothing_is_written(self):
        self.app.config['own_transcript'] = False
        self.talk()
        self.chat()
        self.store.decide(self.sid, 'other', 'Once more', 'chat-2', 'dashboard')
        self.step()
        with patch.object(type(self.app), 'card_chat_gateway', lambda app, request: {'inFlightRun': {'text': 'So far'}, 'messages': []}):
            self.assertTrue(self.app.chat_stop(self.sid)['stopped'])
        self.assertEqual([self.one(f'SELECT count(*) FROM {table}') for table in run_record.TABLES], [0, 0, 0, 0])

    def test_a_run_from_before_the_record_is_adopted_with_its_gap(self):
        # old and new together: the run started on an older release (or with the flag off), its reply comes in now
        self.app.config['own_transcript'] = False
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        job = self.step()
        del self.app.config['own_transcript']
        self.saves(job, 'Here is the draft.')
        self.ends()
        self.assertEqual([(t['role'], t['text'], t['gap']) for t in self.conversation(starts=True)],
                         [('start', None, 'not_captured'), ('reply', 'Here is the draft.', '')])
        self.assertEqual(self.rows('SELECT asked_model,model,status FROM run_attempts'), [{'asked_model': 'unknown', 'model': 'unknown', 'status': 'ok'}])

    def test_a_run_whose_reply_nothing_reported_says_so(self):
        # the installed plugin reports no reply: a run that saved no result and whose chat was never read
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        job = self.step()
        self.assertEqual([(t['role'], t['gap']) for t in self.conversation()], [('reply', 'not_yet')])
        self.ends('error', error='model_refused')
        self.assertEqual([(t['run_id'], t['role'], t['text'], t['gap']) for t in self.conversation()], [(job, 'reply', None, 'not_captured')])
        self.assertEqual(self.rows('SELECT status,fail_reason FROM run_attempts'), [{'status': 'error', 'fail_reason': 'model_refused'}])
        self.session = {'messages': [], 'deltaCursor': 'c'}  # the whole session, read: still nothing
        self.chat()
        self.assertIsNotNone(self.one('SELECT heard_at FROM runs'))
        self.assertEqual([t['gap'] for t in self.conversation()], ['not_captured'])

    def test_a_run_outside_the_read_waits_for_a_later_read(self):
        first, second = self.talk()
        self.session = {'messages': [], 'hasMore': True, 'deltaCursor': 'c'}
        self.chat()
        self.assertEqual(self.one('SELECT count(*) FROM runs WHERE heard_at IS NOT NULL'), 0)

    def test_a_start_sent_again_is_kept_once(self):
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        job = self.step()
        request = {'action': 'start', 'kind': 'preparation', 'job_id': job, 'session_job_id': job, 'message': 'Sent again'}
        self.runner(request)
        self.assertEqual((self.one('SELECT count(*) FROM runs'), self.one("SELECT count(*) FROM run_turns WHERE role='start'")), (1, 1))

    def test_another_kind_keeps_its_run_and_no_start_text(self):
        self.runner({'action': 'start', 'kind': 'review', 'job_id': 'a' * 32, 'message': 'THE REVIEW PROMPT', 'provider': 'openai', 'model': 'gpt-made-up',
                     'thinking': 'low'})
        self.receipts['status'] = {'status': 'ok'}
        self.runner({'action': 'status', 'kind': 'review', 'job_id': 'a' * 32})
        self.assertEqual(self.rows('SELECT kind,status,suggestion_id FROM runs'), [{'kind': 'review', 'status': 'ok', 'suggestion_id': ''}])
        self.assertEqual(self.rows('SELECT asked_provider,asked_model,asked_effort,model FROM run_attempts'),
                         [{'asked_provider': 'openai', 'asked_model': 'gpt-made-up', 'asked_effort': 'low', 'model': 'unknown'}])
        self.assertEqual(self.rows('SELECT role,text,gap FROM run_turns'), [{'role': 'start', 'text': None, 'gap': 'not_yet'}])
        self.assertEqual(self.rows("SELECT chars FROM run_inputs WHERE kind='prompt'"), [{'chars': len('THE REVIEW PROMPT')}])

    def test_a_record_that_fails_never_fails_the_start(self):
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        with patch.object(run_record, '_started', side_effect=RuntimeError('made up')), self.assertLogs(run_record.LOG, logging.ERROR) as logs:
            self.step()
        self.assertEqual(self.one('SELECT status FROM preparations'), 'running')
        self.assertIn('error=RuntimeError at=gateway', logs.output[0])
        self.assertNotIn('made up', logs.output[0])

    def test_stop_keeps_what_the_reply_said_so_far(self):
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        job = self.step()
        with patch.object(type(self.app), 'card_chat_gateway', lambda app, request: {'inFlightRun': {'text': 'So far I have'}, 'messages': []}):
            self.assertTrue(self.app.chat_stop(self.sid)['stopped'])
        self.assertEqual([(t['run_id'], t['role'], t['text'], t['source']) for t in self.conversation()], [(job, 'stopped', 'So far I have', 'chat')])

    def test_the_tables_are_sealed_and_in_the_data_dictionary(self):
        from machine import message_seal
        from machine.export import coverage, inventory
        self.assertEqual(message_seal.DERIVED['run_turns'], ('text',))
        listed = {name for names in inventory._BY_PART.values() for name in names}
        self.assertTrue(set(run_record.TABLES) <= listed)
        self.assertTrue(any('run_turns' in names for names in coverage.LEFT_OUT.values()))  # a run's conversation: never in the knowledge export
        self.assertEqual({t for t in run_record.TABLES if t in coverage.EXPORTED or t in coverage.READ}, {'runs', 'run_attempts', 'run_inputs'})


class Deletes(Rig):
    """Deletion wins over keeping: Forget, a deleted to-do or chat, an excluded message, and the nightly pass."""

    def test_forget_takes_the_text_of_the_starts_that_read_the_note(self):
        first, second = self.talk()
        with self.store.connect() as db:
            fact = db.execute("INSERT INTO facts(text,decision_id,created_at) VALUES('Prefers short quotes','made-up',?)", (timeutil.now(),)).lastrowid
        memory_use.record(self.store, 'preparation', [('fact', str(fact), 'always', None, 20, True)], first, self.sid)
        self.store.forget_fact(fact)
        self.assertEqual(self.rows("SELECT run_id,text,gap,chars FROM run_turns WHERE role='start' ORDER BY id"), [
            {'run_id': first, 'text': None, 'gap': 'redacted', 'chars': 0},
            {'run_id': second, 'text': self.one("SELECT text FROM run_turns WHERE role='start' AND run_id=?", second), 'gap': '', 'chars': self.one(
                "SELECT chars FROM run_turns WHERE role='start' AND run_id=?", second)}])
        self.assertEqual(len([t for t in self.conversation() if t['text']]), 2)  # the conversation itself stays

    def test_a_deleted_to_do_or_chat_takes_its_runs_whole(self):
        self.talk()
        with self.store.connect() as db:
            run_record.open_run(db, 'other-run', 'preparation', timeutil.now(), suggestion_id='another-to-do')
            run_record.add_turn(db, 'other-run', 'reply', 'Stays', timeutil.now(), 'r1', suggestion_id='another-to-do')
            self.assertGreater(run_record.forget_todos(db, [self.sid]), 10)
        self.assertEqual([self.one(f'SELECT count(*) FROM {table}') for table in run_record.TABLES], [1, 0, 0, 1])

    def test_an_excluded_message_takes_its_link_and_the_start_that_was_given_it(self):
        first, second = self.talk()
        with self.store.connect() as db:
            self.store.exclude_sources(db, 'work', ['one'], reason='owner_exclude_rule')
        self.assertEqual(self.one("SELECT count(*) FROM run_inputs WHERE kind='event'"), 0)
        self.assertEqual(self.rows("SELECT DISTINCT gap,text FROM run_turns WHERE role='start'"), [{'gap': 'redacted', 'text': None}])

    def test_the_nightly_pass_settles_a_run_that_never_ended_and_cuts_by_days(self):
        self.talk()
        self.store.decide(self.sid, 'other', 'Once more', 'chat-2', 'dashboard')
        third = self.step()
        later = dt.datetime.fromisoformat(timeutil.now()) + dt.timedelta(days=3)
        self.assertEqual(run_record.nightly(self.store.connect, later, None), 'kept')
        self.assertEqual(self.rows('SELECT status FROM runs WHERE id=?', third), [{'status': 'unknown'}])
        self.assertEqual(self.rows('SELECT status FROM run_attempts WHERE run_id=?', third), [{'status': 'unknown'}])
        self.assertEqual(self.conversation()[-1]['gap'], 'unknown')
        self.assertEqual(self.one('SELECT count(*) FROM runs'), 3)
        self.assertGreater(run_record.nightly(self.store.connect, later + dt.timedelta(days=30), 30), 10)
        self.assertEqual([self.one(f'SELECT count(*) FROM {table}') for table in run_record.TABLES], [0, 0, 0, 0])


class PluginReport(Rig):
    """The plugin's llm_output report (preparation_run_said): a run whose chat is never opened still has its model,
    effort, tokens and reply. An older plugin sends none: the reply stays not_captured, as before."""
    REPORT = {'provider': 'openai-codex', 'model': 'gpt-made-up', 'effort': 'high', 'tokens_in': 1200, 'tokens_out': 80,
              'text': [{'text': 'A WORKING NOTE', 'signature': '{"phase":"commentary"}'}, {'text': 'The draft is ready.', 'signature': '{"phase":"final_answer"}'}]}

    def run_once(self):
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        job = self.step()
        return job

    def test_the_report_keeps_model_effort_tokens_and_the_shown_reply(self):
        job = self.run_once()
        self.assertEqual(self.app.action('preparation_run_said', {'job_id': job, **self.REPORT}), {'ok': True, 'kept': True})
        self.ends()
        self.assertEqual([(a['provider'], a['model'], a['effort'], a['basis'], a['tokens_in'], a['tokens_out']) for a in self.rows('SELECT * FROM run_attempts')],
                         [('openai-codex', 'gpt-made-up', 'high', 'reported', 1200, 80)])
        self.assertEqual([(t['role'], t['text'], t['source'], t['gap']) for t in self.conversation()], [('reply', 'The draft is ready.', 'plugin', '')])
        self.assertNotIn('WORKING NOTE', json.dumps(self.rows('SELECT * FROM run_turns')))
        self.session = {'messages': [self.said(job, 'The draft is ready.', usage={'input': 1200, 'output': 80})], 'deltaCursor': 'c1'}
        before = (self.rows('SELECT * FROM run_turns'), self.rows('SELECT * FROM run_attempts'))
        self.chat()  # the chat's own read afterwards adds nothing twice
        self.assertEqual((self.rows('SELECT * FROM run_turns'), self.rows('SELECT * FROM run_attempts')), before)

    def test_an_older_plugin_leaves_it_not_captured_and_flag_off_keeps_nothing(self):
        job = self.run_once()
        self.ends()
        self.assertEqual([(t['role'], t['text'], t['gap']) for t in self.conversation()], [('reply', None, 'not_captured')])
        self.app.config['own_transcript'] = False
        self.assertEqual(self.app.action('preparation_run_said', {'job_id': job, **self.REPORT}), {'ok': True, 'kept': False})
        self.assertEqual(self.one("SELECT model FROM run_attempts WHERE run_id=?", job), 'unknown')

    def test_a_report_for_no_known_run_or_a_bad_one_keeps_nothing(self):
        self.assertEqual(self.app.action('preparation_run_said', {'job_id': 'nobody', **self.REPORT}), {'ok': True, 'kept': False})
        job = self.run_once()
        self.assertEqual(self.app.action('preparation_run_said', {'job_id': job, 'model': 'not a model; DROP', 'tokens_in': True, 'text': 'not a list'}),
                         {'ok': True, 'kept': True})
        self.assertEqual([(a['model'], a['tokens_in']) for a in self.rows('SELECT * FROM run_attempts')], [('unknown', None)])
        self.assertEqual(self.one("SELECT count(*) FROM run_turns WHERE role='reply'"), 0)


class ChatReads(Rig):
    """own_transcript_reads (on by default): the chat reads its ended runs from these rows, steps too, with the Gateway
    gone; a run from before without its steps kept reads the session while it answers; off, the session as before."""
    def shown(self, chat):
        return [(i['kind'], i['text']) for i in chat['items'] if i['kind'] in ('you', 'reply')]

    def test_with_reads_on_the_chat_needs_no_gateway(self):
        self.talk()
        with self.store.connect() as db:  # nothing running or waiting to run
            db.execute("UPDATE preparations SET status='ready' WHERE suggestion_id=?", (self.sid,))
        self.app.config['own_transcript_reads'] = False
        before = self.shown(self.chat())  # read once from the session: the replies are kept
        self.session = None
        self.assertTrue(self.chat()['unavailable'])  # off: the Gateway gone, the chat can't load
        del self.app.config['own_transcript_reads']  # on by default
        chat = self.chat()
        self.assertNotIn('unavailable', chat)
        self.assertTrue(chat['own_record'])
        self.assertEqual(self.shown(chat), before)
        self.app.config['own_transcript'] = False  # the record off: reads off with it
        self.assertTrue(self.chat()['unavailable'])

    CALLS = [{'_tool': 'browser', 'action': 'open', 'url': 'https://www.example.com/quote?id=7'}, {'_tool': 'browser', 'action': 'snapshot'},
             {'action': 'events', 'args': {'query': 'quote'}}, {'_tool': 'exec', 'command': 'cat /tmp/notes.txt'}]

    def stepped(self):
        """Do it: four steps, then a saved reply; the session holds the same tool calls."""
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        job = self.step()
        for n, call in enumerate(self.CALLS):
            self.tool(job, f's{n}', dict(call))
        self.saves(job, 'Here is the draft for the quote.')
        self.ends()
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='ready' WHERE suggestion_id=?", (self.sid,))
        calls = [{'type': 'toolCall', 'name': c.get('_tool', 'assistant_signals'), 'arguments': {k: v for k, v in c.items() if k != '_tool'}}
                 for c in self.CALLS + [{'action': 'prepare', 'args': {}}]]
        self.session = {'messages': [{'role': 'assistant', 'timestamp': 1_800_000_000_000, 'content': calls, '__openclaw': {'runId': job}}], 'deltaCursor': 'c1'}
        return job

    def steps(self, chat):
        return [(i['count'], i['steps']) for i in chat['items'] if i['kind'] == 'steps']

    def test_ended_runs_show_their_steps_from_the_own_record_with_the_gateway_gone(self):
        job = self.stepped()
        self.app.config['own_transcript_reads'] = False
        from_session = self.steps(self.chat())
        self.assertEqual(from_session, [(5, [{'line': ['Used the browser on {}', 'example.com'], 'n': 2}, {'line': ['Searched messages'], 'n': 1},
                                             {'line': ['Ran a command'], 'n': 1}, {'line': ['Saved its work on this to-do'], 'n': 1}])])
        del self.app.config['own_transcript_reads']  # on by default
        self.session = None  # the Gateway gone
        chat = self.chat()
        self.assertTrue(chat['own_record'])
        self.assertNotIn('unavailable', chat)
        self.assertEqual(self.steps(chat), from_session)  # the same lines and counts as the session's
        kept = self.one('SELECT steps FROM runs WHERE id=?', job)
        self.assertNotIn('quote?id', kept)  # the host only, never an address, a command or its arguments
        self.assertNotIn('notes.txt', kept)

    def test_a_run_from_before_reads_its_steps_from_the_session_while_the_gateway_answers(self):
        job = self.stepped()
        with self.store.connect() as db:  # as a run that ended before steps were kept
            db.execute('UPDATE runs SET steps=NULL WHERE id=?', (job,))
        chat = self.chat()
        self.assertNotIn('own_record', chat)
        self.assertEqual(self.steps(chat)[0][0], 5)
        self.session = None  # the Gateway gone: the own record, without those steps
        chat = self.chat()
        self.assertTrue(chat['own_record'])
        self.assertNotIn('unavailable', chat)
        self.assertEqual(self.steps(chat), [])
        self.assertIn(('reply', 'Here is the draft for the quote.'), self.shown(chat))

    def test_a_running_run_still_reads_the_session(self):
        self.talk()
        self.app.config['own_transcript_reads'] = True
        self.store.decide(self.sid, 'other', 'One more change', 'chat-2', 'dashboard')
        self.step()
        self.session = None
        chat = self.chat()
        self.assertTrue(chat['active'])
        self.assertNotIn('own_record', chat)
        self.assertTrue(chat['unavailable'])


if __name__ == '__main__':
    unittest.main()
