"""Card chat: card_chat reads the card's own session through the Gateway helper and shows it as a conversation (the
owner's own notes from the service, never the service prompts; steps and replies redacted), and a chat message is the
Change path with a short follow-up prompt."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from seams import patch_everywhere  # noqa: E402

from machine.chat import CHAT_STEP_GROUPS, chat_final_step, chat_unglued  # noqa: E402
import machine.actions as machine_actions
import machine.app.preparation as machine_app_preparation
import machine.chat as machine_chat
import machine.config as machine_config
import machine.main as machine_main
import machine.model_usage as machine_model_usage
import subprocess
import threading
from machine.runs import run_record
import timeutil



def row(role, content, run, ms):
    return {'role': role, 'content': content, 'timestamp': ms, '__openclaw': {'runId': run, 'seq': ms}}


class CardChat(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                             'title': 'Evidence', 'body': 'Actual evidence', 'metadata': {}, 'deleted': False}], None)
        self.sid = self.store.suggest('task', 'Reply to the venue', 'I can draft this.', [1])['id']
        self.app = object.__new__(machine_main.App)
        self.app.store = self.store
        self.app.config = {'accounts': [], 'database': str(Path(self.temp.name) / 'events.sqlite'),
                           'openclaw_config': str(Path(self.temp.name) / 'openclaw.json')}
        self.calls = []

    def gateway(self, result):
        return patch.object(self.app, 'card_chat_gateway', side_effect=lambda request: self.calls.append(request) or result)

    def job(self):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone())

    def test_items_show_the_owner_and_the_agent_never_the_prompts(self):
        messages = [
            row('user', [{'type': 'text', 'text': 'Prepare suggestion abc. Preparation job ID: 123. /home/someone/x'}], 'r1', 1000),
            row('assistant', [{'type': 'thinking', 'thinking': 'secret plan'},
                              {'type': 'toolCall', 'name': 'browser', 'arguments': {'title': 'Opening /home/someone/notes.txt'}},
                              {'type': 'toolCall', 'name': 'exec', 'arguments': {}}], 'r1', 2000),
            row('toolResult', [{'type': 'text', 'text': 'tool output'}], 'r1', 2500),
            row('assistant', [{'type': 'text', 'text': 'Drafted it. Key api_key=xxxxxxxxxx at /tmp/draft.md'}], 'r1', 3000),
            row('user', [{'type': 'text', 'text': 'This continues the SAME session'}], 'r2', 5000),
            row('assistant', [{'type': 'text', 'text': 'Shorter now.'}], 'r2', 6000),
        ]
        owner = [{'kind': 'you', 'text': 'Do it', 'button': True, 'at': 1000}, {'kind': 'you', 'text': 'Make it shorter', 'button': False, 'at': 5000}]
        items = machine_chat.chat_items(messages, owner)
        self.assertEqual([i['kind'] for i in items], ['you', 'steps', 'reply', 'you', 'reply'])
        self.assertEqual(items[1]['steps'], [{'text': 'Opening …', 'n': 1}, {'line': ['Ran a command'], 'n': 1}])
        self.assertEqual(items[1]['count'], 2)
        self.assertEqual(items[2]['text'], 'Drafted it. Key api_key=[redacted] at …')
        text = json.dumps(items)
        for hidden in ('Prepare suggestion', 'SAME session', 'secret plan', 'tool output', '/home/', 'xxxxxxxxxx'):
            self.assertNotIn(hidden, text)

    def test_steps_fold_by_kind_with_the_site_and_never_the_command(self):
        # A long Do it run: the browser and a command in turn, then the assistant's own lookups. Each kind is one line
        # with how many times; a browser step says its site (the host name only) and so do the steps on that tab after it.
        calls = []
        for n in range(11):
            calls.append({'type': 'toolCall', 'name': 'browser', 'arguments': {'action': 'open', 'targetId': 't1',
                          'url': 'https://www.shop.example.com/letters?order=12345&token=abcdefghijklmnop'} if n == 0 else {'action': 'snapshot'}})
            calls.append({'type': 'toolCall', 'name': 'exec', 'arguments': {'command': 'curl -H "Authorization: Bearer abcdefghijklmnopqrstuvwxyz" https://x.example'}})
        calls += [{'type': 'toolCall', 'name': 'assistant_signals', 'arguments': {'action': 'status'}},
                  {'type': 'toolCall', 'name': 'assistant_signals', 'arguments': {'action': 'bug_offer', 'args': {'words': 'private words'}}},
                  {'type': 'toolCall', 'name': 'browser', 'arguments': {'action': 'open', 'url': 'http://127.0.0.1:18789/secret'}},
                  {'type': 'toolCall', 'name': 'web_fetch', 'arguments': {'url': 'file:///home/someone/notes.txt'}},
                  {'type': 'toolCall', 'name': 'mystery_tool', 'arguments': {'q': 'search words'}}]
        items = machine_chat.chat_items([row('assistant', calls, 'r1', 1000), row('assistant', [{'type': 'text', 'text': 'Ordered.'}], 'r1', 2000)], [])
        steps = items[0]
        self.assertEqual(steps['kind'], 'steps')
        self.assertEqual(steps['count'], 27)
        self.assertEqual(steps['steps'], [{'line': ['Used the browser on {}', 'shop.example.com'], 'n': 11},
                                          {'line': ['Ran a command'], 'n': 11}, {'line': ['Checked open to-dos'], 'n': 1},
                                          {'line': ['Looked things up in The Machine'], 'n': 1}, {'line': ['Used the browser'], 'n': 1},
                                          {'line': ['Read a web page'], 'n': 1}])  # the mystery tool counts, without a row
        text = json.dumps(items)
        for hidden in ('curl', 'Bearer', 'order=', 'token', '/letters', '127.0.0.1', '/home/', 'private words', 'search words'):
            self.assertNotIn(hidden, text)

    def test_steps_keep_the_most_frequent_kinds(self):
        calls = [{'type': 'toolCall', 'name': 'browser', 'arguments': {'url': f'https://site{n}.example.org/'}} for n in range(30)]
        calls += [{'type': 'toolCall', 'name': 'exec', 'arguments': {}}] * 5
        steps = machine_chat.chat_items([row('assistant', calls, 'r1', 1000)], [])[0]
        self.assertEqual(steps['count'], 35)
        self.assertEqual(len(steps['steps']), CHAT_STEP_GROUPS)
        self.assertIn({'line': ['Ran a command'], 'n': 5}, steps['steps'])

    def test_learning_internals_stay_out_and_say_noted(self):
        msgs = [row('assistant', [{'type': 'text', 'text': 'Saved the reply.'}], 'r1', 1000),
                row('assistant', [{'type': 'text', 'text': '\U0001F4BE Learned: updated `some-skill` (Capture it.). Say "undo" to revert this skill change.'}], 'r1', 2000),
                row('assistant', [{'type': 'text', 'text': '\u2705 Found it in `the-file`.'}], 'r2', 3000),
                {'role': 'assistant', 'content': [{'type': 'text', 'text': 'Late.'}], 'timestamp': 'x', '__openclaw': {'runId': 'r3', 'recordTimestampMs': 4000}}]
        items = machine_chat.chat_items(msgs, [])
        self.assertEqual([i['kind'] for i in items], ['reply', 'reply', 'reply'])
        self.assertTrue(items[0]['noted'])  # "Saved to what I’ve learned" on the reply the learning came with
        self.assertNotIn('noted', items[1])
        self.assertNotIn('skill', json.dumps(items))
        self.assertEqual(items[1]['text'], 'Found it in the-file.')
        self.assertEqual(items[2]['at'], 4000)

    def test_a_cli_run_shows_its_reply_once_without_its_working_notes(self):
        # Claude Code as the agent: OpenClaw imports the CLI's own turns (no run ID) and then writes its own record of
        # the run, all the CLI's text joined. Only the last turn's text is the reply.
        cli = lambda content, stop, ms: {'role': 'assistant', 'content': content, 'stopReason': stop, 'timestamp': ms,
                                         'provider': 'claude-cli', '__openclaw': {'importedFrom': 'claude-cli', 'id': f'i{ms}'}}
        tool = [{'type': 'toolcall', 'name': 'exec', 'arguments': {}}]
        turn = lambda run, ms: [
            row('user', [{'type': 'text', 'text': 'The service prompt'}], None, ms),
            cli(tool, 'tool_use', ms + 1000),
            cli([{'type': 'text', 'text': 'Look up the thread first.'}], 'tool_use', ms + 2000),
            cli(tool, 'tool_use', ms + 3000),
            cli([{'type': 'text', 'text': 'Need the card details.'}], 'tool_use', ms + 4000),
            cli([{'type': 'text', 'text': f'The answer for {run}.'}], 'end_turn', ms + 5000),
            row('assistant', [{'type': 'text', 'text': f'Look up the thread first.\n\nNeed the card details.\n\nThe answer for {run}.'}], run, ms + 5500)]
        items = machine_chat.chat_items(turn('r1', 1000) + turn('r2', 100000), [{'kind': 'you', 'text': 'Again', 'at': 100000}])
        replies = [i['text'] for i in items if i['kind'] == 'reply']
        self.assertEqual(replies, ['The answer for r1.', 'The answer for r2.'])
        self.assertNotIn('Need the card details', json.dumps(items))
        self.assertEqual([i['kind'] for i in items], ['reply', 'you', 'reply'])
        # Without the CLI's last turn (an older session), the record shows without the notes
        record_only = [m for m in turn('r1', 1000) if m.get('stopReason') != 'end_turn']
        self.assertEqual([i['text'] for i in machine_chat.chat_items(record_only, []) if i['kind'] == 'reply'], ['The answer for r1.'])

    def test_progress_commentary_never_shows_as_the_reply(self):
        sig = lambda phase: json.dumps({'v': 1, 'id': 'msg_1', 'phase': phase})
        msgs = [row('assistant', [{'type': 'text', 'text': 'Checking the inbox first.', 'textSignature': sig('commentary')},
                                  {'type': 'toolCall', 'name': 'exec', 'arguments': {}}], 'r1', 1000),
                {**row('assistant', [{'type': 'text', 'text': 'Checking the inbox first.'}], 'r1', 1000),
                 'openclawStreamFallback': {'source': 'segment', 'itemId': 'msg_1', 'replacementText': 'Checking the inbox first.'}},
                row('assistant', [{'type': 'text', 'text': 'Drafted the reply.', 'textSignature': sig('final_answer')}], 'r1', 3000)]
        items = machine_chat.chat_items(msgs, [])
        self.assertEqual([(i['kind'], i.get('text')) for i in items], [('steps', None), ('reply', 'Drafted the reply.')])

    def test_steps_come_before_the_reply_and_saved_results_win(self):
        msgs = [row('assistant', [{'type': 'toolCall', 'name': 'exec', 'arguments': {}}], 'r1', 3000),
                row('assistant', [{'type': 'text', 'text': 'Free text the run also wrote.'}], 'r1', 4000)]
        saved = {'r1': [{'kind': 'reply', 'text': 'Drafted the reply.', 'drafts': [{'kind': 'email', 'body': 'Hi'}], 'at': 2000}],
                 'gone': [{'kind': 'reply', 'text': 'An older result.', 'drafts': [], 'at': 500}]}
        items = machine_chat.chat_items(msgs, [{'kind': 'source', 'text': 'Can you help?', 'at': 100}, {'kind': 'you', 'text': 'Shorter', 'at': 1000}], saved)
        self.assertEqual([(i['kind'], i.get('text')) for i in items],
                         [('source', 'Can you help?'), ('reply', 'An older result.'), ('you', 'Shorter'), ('steps', None), ('reply', 'Drafted the reply.')])
        self.assertLess(items[3]['at'], items[4]['at'])

    def test_the_service_side_tells_who_wrote_what_sent_and_tapped(self):
        with self.store.connect() as db:
            db.execute("UPDATE events SET metadata=? WHERE source_id='one'", (json.dumps({'from': 'Doe, Alex <alex@example.com>'}),))
        self.store.decide(self.sid, 'snooze', '', 'z1', 'dashboard')
        self.store.decide(self.sid, 'accept', '', 'a1', 'telegram')
        job = {'job_id': 'job1'}
        draft = {'kind': 'email', 'to': ['alex@example.com'], 'subject': 'Re: Evidence', 'body': 'Hi Alex, done.', 'thread_id': 't1'}
        with self.store.connect() as db:
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES('job1',?,'job1','ok',?)", (self.sid, timeutil.now()))
            db.execute('INSERT INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES(?,?,?,?,?)',
                       (job['job_id'], 'c1', 'assistant_signals', json.dumps({'action': 'prepare', 'args': {
                           'suggestion_id': self.sid, 'body': 'Drafted it. See [notes](file:///x/notes.md).', 'next_actions': [draft]}}), timeutil.now()))
            db.execute('INSERT INTO preparation_calls(job_id,call_id,tool,params,error,started_at) VALUES(?,?,?,?,?,?)',
                       (job['job_id'], 'c2', 'assistant_signals', json.dumps({'action': 'prepare', 'args': {'suggestion_id': self.sid, 'body': 'Failed one'}}), 'bad', timeutil.now()))
            for n, (source, status) in enumerate((('dashboard', 'sent'), ('auto', 'failed'))):
                db.execute('INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id) VALUES(?,?,?,?,?,?,?,?,?,?)',
                           (f'j{n}', self.sid, f'r{n}', json.dumps(draft), status, timeutil.now(), timeutil.now(), 'ap', source, ''))
            owner, results = self.app.card_chat_service(db, self.sid)
        source = owner[0]
        self.assertEqual((source['kind'], source['from'], source['via'], source['text']), ('source', 'Alex Doe', 'email', 'Actual evidence'))
        events = [(i['text'], i.get('mine')) for i in owner if i['kind'] == 'event']
        self.assertEqual(events, [('Snoozed', True), ('Do it in Telegram', True), ('Sent to Alex', True), ('Didn’t go out to Alex', False)])
        self.assertEqual(next(i for i in owner if i.get('sent'))['sent'], 'Hi Alex, done.')
        [result] = results[job['job_id']]
        self.assertEqual(result['text'], 'Drafted it. See notes.')
        self.assertEqual([(d['to'], d['body'], d['reply']) for d in result['drafts']], [(['Alex'], 'Hi Alex, done.', True)])

    def test_outlook_snooze_does_not_record_an_unconfirmed_reply_as_sent(self):
        self.app.config['accounts'] = [{'id': 'outlook', 'service': 'outlook'}, {'id': 'gmail', 'service': 'gmail'}]
        stamp = timeutil.now()
        draft = {'kind': 'email', 'to': ['recipient@example.com'], 'body': 'The workshop time works.'}
        with self.store.connect() as db:
            db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,source,created_at,updated_at,approval_id,rfc_message_id) "
                       "VALUES('j1',?,'r1',?,'sent','dashboard',?,?,'ap','')", (self.sid, json.dumps(draft), stamp, stamp))
            db.execute("INSERT INTO thread_snoozes(job_id,account_id,thread_id,until,status,created_at,updated_at) "
                       "VALUES('j1','outlook','thread',?,'queued',?,?)", (stamp, stamp, stamp))
            for account, snooze, sent in [('outlook', 'queued', []), ('outlook', 'send_unconfirmed', []),
                                          ('outlook', 'snoozed', [draft['body']]), ('gmail', 'queued', [draft['body']])]:
                with self.subTest(account=account, snooze=snooze):
                    db.execute('UPDATE thread_snoozes SET account_id=?,status=? WHERE job_id=?', (account, snooze, 'j1'))
                    owner, _ = self.app.card_chat_service(db, self.sid)
                    self.assertEqual([item['sent'] for item in owner if item.get('sent')], sent)
                    self.assertEqual([item['text'].startswith('Sent to ') for item in owner if item['kind'] == 'event'], [True] if sent else [])

    def test_a_final_step_shows_what_goes_out_before_the_tap(self):
        """A run that left a final step (Book …) for a calendar invitation: the chat's result carries its preview, the
        title, time, guests and Meet link the owner checks, never only the button (2026-11-15 agent users)."""
        preview = 'Intro call\nTue 17 Nov, 10:00-10:30 (Europe/Brussels)\nGuests: Robin Lee <robin@example.com>\nA Google Meet link is added.'
        step = {'kind': 'finish', 'label': 'Book intro call', 'instructions': 'Create the event and invite Robin.', 'preview': preview,
                'url': 'https://calendar.example.invalid/'}
        with self.store.connect() as db:
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES('job1',?,'job1','ok',?)", (self.sid, timeutil.now()))
            db.execute('INSERT INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES(?,?,?,?,?)', ('job1', 'c1', 'assistant_signals', json.dumps(
                {'action': 'prepare', 'args': {'suggestion_id': self.sid, 'body': 'The invitation is ready.', 'next_actions': [step]}}), timeutil.now()))
            _, results = self.app.card_chat_service(db, self.sid)
        [draft] = results['job1'][0]['drafts']
        self.assertEqual((draft['kind'], draft['label'], draft['body'], draft['to']), ('finish', 'Book intro call', preview, []))
        # a step that posts a message shows that message, to whom it goes
        posted = chat_final_step({**step, 'message': 'Hi Robin,\n\nSee you Tuesday.', 'to_name': 'Robin Lee'})
        self.assertEqual((posted['body'], posted['to']), ('Hi Robin,\n\nSee you Tuesday.', ['Robin Lee']))
        self.assertIsNone(chat_final_step({**step, 'preview': ' '}))
        self.assertIsNone(chat_final_step({'kind': 'merge', 'label': 'Merge fix'}))

    def test_a_step_without_a_draft_says_how_it_went(self):
        with self.store.connect() as db:
            for n, (label, status) in enumerate((('Add to calendar', 'sent'), ('Merge fix', 'failed'), ('Merge fix', 'cancelled'), ('Finish', 'finish_uncertain'))):
                db.execute('INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id) VALUES(?,?,?,?,?,?,?,?,?,?)',
                           (f's{n}', self.sid, f'r{n}', json.dumps({'kind': 'merge', 'label': label}), status, timeutil.now(), timeutil.now(), 'ap', 'dashboard', ''))
            owner, _ = self.app.card_chat_service(db, self.sid)
        self.assertEqual([(i['text'], i['mine']) for i in owner if i['kind'] == 'event'],
                         [('Add to calendar', True), ('Merge fix: didn’t work', False), ('Merge fix: canceled', True), ('Finish: not sure it finished', False)])

    def test_no_fleet_no_handoff_lines(self):
        with self.store.connect() as db:
            self.assertEqual(machine_chat.card_chat_handoffs(db, self.sid), [])

    def test_a_chat_answer_is_the_reply_and_the_card_keeps_its_status(self):
        """Card chat: "I hope it went well". The answer ("Yes, it went through") shows in the chat; the card's own text
        stays its status, never the last chat message, also while the next note is being prepared."""
        self.store.decide(self.sid, 'other', 'I hope it went well', 'chat-1', 'dashboard')
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='running'")
            job = db.execute('SELECT job_id FROM preparations').fetchone()[0]
        self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': job, 'reply': 'Yes, the venue confirmed it went through.',
                                    'outcome': 'answered', 'note_kind': 'continue'})
        with self.store.connect() as db:
            card = db.execute('SELECT status,body FROM suggestions WHERE id=?', (self.sid,)).fetchone()
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES(?,?,?,'ok',?)", (job, self.sid, job, timeutil.now()))
            db.execute('INSERT INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES(?,?,?,?,?)', (job, 'c1', 'assistant_signals', json.dumps(
                {'action': 'prepare', 'args': {'suggestion_id': self.sid, 'reply': 'Yes, the venue confirmed it went through.', 'body': 'I can draft this.'}}), timeutil.now()))
            owner, results = self.app.card_chat_service(db, self.sid)
        self.assertEqual((card['status'], card['body']), ('prepared', 'I can draft this.'))
        self.assertEqual(results[job][0]['text'], 'Yes, the venue confirmed it went through.')
        self.assertIn('reply=<your answer to their message', machine_app_preparation.chat_prompt({'job_id': job, 'suggestion_id': self.sid}))
        with self.assertRaises(ValueError):
            self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': job, 'reply': 'x' * 1001})

    def test_what_a_note_taught_shows_from_the_database_never_from_the_reply(self):
        """Card chat on a signing card: "next time keep it open in the browser for me". The reply alone claiming it noted
        something shows nothing; a rule remember_fact saved from that note shows as a learned line under the reply, which
        follows it when it is edited, removed (Undo) or condensed."""
        self.store.decide(self.sid, 'other', 'I hope it went well - next time keep it open in the browser for me', 'chat-1', 'dashboard')
        with self.store.connect() as db:
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES('job1',?,'job1','ok',?)", (self.sid, timeutil.now()))
            db.execute('INSERT INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES(?,?,?,?,?)', ('job1', 'c1', 'assistant_signals', json.dumps(
                {'action': 'prepare', 'args': {'suggestion_id': self.sid, 'body': 'It went through. I’ve noted your preference.'}}), timeutil.now()))
            owner, results = self.app.card_chat_service(db, self.sid)
        self.assertEqual([i for i in owner if i['kind'] == 'learned'], [], 'a claim in the reply is not a learning')
        rule = 'After signing or submitting in the browser, leave the confirmation page open for the owner to check.'
        saved = self.store.remember_fact(rule, 'chat-1', 'draft', quote='next time keep it open in the browser for me')
        with self.store.connect() as db:
            owner, results = self.app.card_chat_service(db, self.sid)
        learned = [i for i in owner if i['kind'] == 'learned']
        self.assertEqual([(i['what'], i.get('id'), i.get('text'), i.get('channel'), i['state']) for i in learned],
                         [('draft', saved['id'], rule, None, 'saved')])
        # Under the reply it came with (it was saved before the reply), not before it
        items = machine_chat.chat_items([], [o for o in owner if o['kind'] != 'learned'] + learned, results)
        kinds = [i['kind'] for i in items]
        self.assertEqual(kinds[kinds.index('reply') + 1:], ['learned'])
        self.assertTrue(all(i['at'] >= items[kinds.index('reply')]['at'] for i in items if i['kind'] == 'learned'))
        # Edited, it shows the new words; removed, it says so; condensed, it points at the fact it went into
        self.app.action('edit_fact', {'id': saved['id'], 'text': rule.replace('the owner', 'Sam')}, owner_dashboard=True)
        with self.store.connect() as db:
            self.assertIn('for Sam to check', self.app.card_chat_learned(db, self.sid)[0]['text'])
        other = self.store.remember_fact('Keep the browser tab with a signed contract open.', 'chat-1', 'draft', quote='keep it open in the browser')
        merged = self.store.remember_fact('After a last step in the browser, leave its confirmation page open.', None, 'draft', replaces=[saved['id'], other['id']])
        with self.store.connect() as db:
            learned = self.app.card_chat_learned(db, self.sid)
        self.assertEqual([(i.get('id'), i['state'], i.get('into')) for i in learned if i['what'] == 'draft'],
                         [(saved['id'], 'merged', merged['id']), (other['id'], 'merged', merged['id'])], 'the condensed one is no new learning')
        self.store.unmerge_fact(merged['id'])
        self.app.action('forget_fact', {'id': saved['id']}, owner_dashboard=True)
        with self.store.connect() as db:
            self.assertEqual(self.app.card_chat_learned(db, self.sid)[0]['state'], 'removed')

    def test_a_fact_about_a_record_says_which_one_it_went_to(self):
        """The Saved line names the person, organization or project the fact is about: it lives on that page."""
        self.store.decide(self.sid, 'other', 'Kim runs the venue bookings now, they need two weeks of notice', 'chat-2', 'dashboard')
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('email:kim@venue.example','person','Kim Vale',1,0,'{}')")
        fact = self.store.remember_fact('Kim Vale runs the venue bookings.', 'chat-2', about=['email:kim@venue.example'], quote='Kim runs the venue bookings')
        general = self.store.remember_fact('Venue bookings need two weeks of notice.', 'chat-2', quote='they need two weeks of notice')
        with self.store.connect() as db:
            learned = {i['id']: i.get('about') for i in self.app.card_chat_learned(db, self.sid)}
        self.assertEqual(learned, {fact['id']: {'id': 'email:kim@venue.example', 'name': 'Kim Vale'}, general['id']: None})
        self.store.fact_unlink(fact['id'], 'email:kim@venue.example')  # Not about them: a general fact, in Learning
        with self.store.connect() as db:
            self.assertNotIn('about', self.app.card_chat_learned(db, self.sid)[0])

    def test_only_the_owner_edits_what_was_learned(self):
        self.store.decide(self.sid, 'other', 'we stopped using that tool, and the team meets on mondays', 'n1', 'dashboard')
        fact = self.store.remember_fact('The team stopped using the old translation tool.', 'n1', quote='we stopped using that tool')
        self.assertIn('edit_fact', machine_actions.OWNER_ACTIONS)
        with self.assertRaises(ValueError):
            self.app.action('edit_fact', {'id': fact['id'], 'text': 'Something else entirely.'})
        for bad in ('', 'tiny', 'x' * 241):
            with self.assertRaises(ValueError):
                self.store.edit_fact(fact['id'], bad)
        self.store.remember_fact('The team meets on Mondays.', 'n1', quote='the team meets on mondays')
        with self.assertRaises(ValueError):
            self.store.edit_fact(fact['id'], 'the team meets on mondays.')
        self.assertEqual(self.store.edit_fact(fact['id'], '  The team   uses DeepL now. ')['text'], 'The team uses DeepL now.')
        self.assertIn('The team uses DeepL now.', [f['text'] for f in self.store.facts()])

    def test_result_file_links_are_chips_not_bare_titles(self):
        body, files = machine_chat.chat_result_files('Drafted it. Nothing sent.\n\n[Draft and sources](memory/assistant/261023-note.md)\n'
                                          'See [the plan](/home/x/.openclaw/workspace/memory/assistant/plan.md) too. [Bad](memory/assistant/../secret.md)')
        self.assertEqual(files, [{'label': 'Draft and sources', 'path': 'memory/assistant/261023-note.md'},
                                 {'label': 'the plan', 'path': 'memory/assistant/plan.md'}])
        self.assertNotIn('Draft and sources', body)
        self.assertIn('See too.', body)
        self.assertEqual(machine_chat.chat_reply(body)[0].splitlines()[0], 'Drafted it. Nothing sent.')

    def test_names_read_as_people_say_them(self):
        self.assertEqual(machine_chat.chat_person('Lee, Sam'), 'Sam Lee')
        self.assertEqual(machine_chat.chat_person('"Alex Doe"'), 'Alex Doe')
        self.assertEqual(machine_chat.chat_person('Acme, Inc, Sales'), 'Acme, Inc, Sales')

    def test_a_tap_taken_back_at_once_is_left_out(self):
        for n, (choice, at) in enumerate((('complete', '2026-01-01T10:00:00+00:00'), ('reopen', '2026-01-01T10:00:20+00:00'),
                                          ('snooze', '2026-01-01T11:00:00+00:00'), ('reject', '2026-01-01T12:00:00+00:00'), ('undo', '2026-01-01T12:00:05+00:00'))):
            with self.store.connect() as db:
                db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES(?,?,?,'','dashboard',?)", (f'd{n}', self.sid, choice, at))
        with self.store.connect() as db:
            owner, _ = self.app.card_chat_service(db, self.sid)
        self.assertEqual([i['text'] for i in owner if i['kind'] == 'event'], ['Snoozed'])

    def test_a_conversation_source_names_who_the_card_is_about(self):
        body = 'Can you confirm the plan?\n1792672698 · Fin · conversation_attribute_updated_by_admin:\n1792673603 · Sam Lee · note: Hi there, we need your call.\nThanks\n1792674070 · Owner Person · note: ask why'
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'two', 'kind': 'intercom.conversation', 'occurred_at': timeutil.now(),
                                             'title': 'Plan', 'body': body, 'metadata': {'from': ''}, 'deleted': False}], None)
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE source_id='two'").fetchone()['id']
        sid = self.store.suggest('plan', 'Sam needs your call on the plan', 'Sam asks.', [event])['id']
        with self.store.connect() as db:
            owner, _ = self.app.card_chat_service(db, sid)
        self.assertEqual({k: owner[0][k] for k in ('from', 'via', 'text', 'at')},
                         {'from': 'Sam Lee', 'via': 'Intercom', 'text': 'Hi there, we need your call.\nThanks', 'at': 1792673603000})  # the connector's label

    def test_a_conversation_source_is_what_was_asked_then_the_note(self):
        body = ('Can I sync all inboxes on this plan?\n1792673603 · Sam Lee · note: Hi there.\n1792683559 · user · comment: They belong to different people\n'
                '1792683579 · user · comment: Great!\n1792683630 · user · comment: Maybe 3 to 6 users\n1792685607 · Sam Lee · note: We need to ask for this')
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'three', 'kind': 'intercom.conversation', 'occurred_at': timeutil.now(),
                                             'title': 'Plan', 'body': body, 'metadata': {'from': '', 'created_at': 1792672698}, 'deleted': False}], None)
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE source_id='three'").fetchone()['id']
        sid = self.store.suggest('plan2', 'Sam needs your call on the plan', 'Sam asks.', [event])['id']
        with self.store.connect() as db:
            owner, _ = self.app.card_chat_service(db, sid)
        self.assertEqual([(i['from'], i['text'], i['at'], i.get('note', False)) for i in owner if i['kind'] == 'source'],
                         [('Contact', 'Can I sync all inboxes on this plan?', 1792672698000, False),
                          ('Contact', 'They belong to different people\nMaybe 3 to 6 users', 1792683630000, False),
                          ('Sam Lee', 'We need to ask for this', 1792685607000, True)])

    def test_an_agent_result_leads_with_what_it_found(self):
        text, quiet = machine_chat.chat_agent_text('I wrote `summary.md` in this folder. Nothing else was changed, sent or posted.\n\nThe price is lower.\n\n'
                                        'Saved [reply-draft.md](/home/x/reply-draft.md). Left for you: send it. Nothing sent or published.', ['summary.md', 'reply-draft.md'])
        self.assertEqual((text, quiet), ('The price is lower.\n\nLeft for you: send it.', True))
        self.assertEqual(machine_chat.chat_agent_text('Fixed the bug in parser.py.', ['parser.py']), ('Fixed the bug in parser.py.', False))

    def test_changes_asked_of_a_coding_agent_show_before_its_answer(self):
        from machine.agents import jobs as agent_jobs
        with self.store.connect() as db:
            db.executescript(agent_jobs.SCHEMA)
            db.execute("INSERT INTO agent_jobs(id,suggestion_id,tool,place,status,brief,asks,summary,files,created_at,updated_at,finished_at) "
                       "VALUES('aj_1',?,'codex','local','result','b',?,'I edited summary.md. No, it checked nothing.',?,"
                       "'2026-01-01T10:00:00+00:00','2026-01-01T10:09:00+00:00','2026-01-01T10:09:00+00:00')",
                       (self.sid, '[{"at": "2026-01-01T10:08:00+00:00", "text": "Did it check shops?"}]', '[{"path": "summary.md", "size": 3}]'))
        with self.store.connect() as db:
            owner, _ = self.app.card_chat_service(db, self.sid)
        agent = [i for i in owner if i.get('to') or i['kind'] == 'agent' or i.get('text', '').startswith('Handed')]
        self.assertEqual([(i['kind'], i['text']) for i in agent], [('event', 'Handed to Codex'), ('you', 'Did it check shops?'), ('agent', 'No, it checked nothing.')])
        self.assertEqual((agent[1]['to'], agent[2]['files'], agent[2]['nothing_sent']), ('Codex', ['summary.md'], False))

    def agent_turns(self, owner):
        return [(i['kind'], i['text']) for i in sorted(owner, key=lambda i: i['at']) if i.get('to') or i['kind'] == 'agent' or i.get('text', '').startswith('Handed')]

    def test_each_turn_of_a_coding_agent_gets_its_answer(self):
        from machine.agents import jobs as agent_jobs
        answers = [{'at': '2026-01-01T10:00:05+00:00', 'turn': 1, 'summary': 'Here is the summary.', 'files': []},
                   {'at': '2026-01-01T10:00:30+00:00', 'turn': 2, 'summary': 'Shorter now.', 'files': []},
                   {'at': '2026-01-01T10:09:00+00:00', 'turn': 3, 'summary': 'It checked no shops.', 'files': ['summary.md']}]
        with self.store.connect() as db:
            db.executescript(agent_jobs.SCHEMA)
            db.execute("INSERT INTO agent_jobs(id,suggestion_id,tool,place,status,brief,asks,summary,answers,turns,created_at,updated_at) "
                       "VALUES('aj_2',?,'claude','local','result','b',?,'It checked no shops.',?,3,'2026-01-01T10:00:00+00:00','2026-01-01T10:09:00+00:00')",
                       (self.sid, json.dumps([{'at': '2026-01-01T10:00:10+00:00', 'text': 'Make it shorter'}, {'at': '2026-01-01T10:08:00+00:00', 'text': 'Shops?'}]), json.dumps(answers)))
        with self.store.connect() as db:
            owner, _ = self.app.card_chat_service(db, self.sid)
        # the handoff is the first turn, also when a change follows at once: every message has its own answer
        self.assertEqual(self.agent_turns(owner), [('event', 'Handed to Claude Code'), ('agent', 'Here is the summary.'), ('you', 'Make it shorter'),
                                                   ('agent', 'Shorter now.'), ('you', 'Shops?'), ('agent', 'It checked no shops.')])

    def test_an_old_job_reads_each_turns_answer_from_its_transcripts(self):
        """Jobs from before every answer was kept saved only the latest (the summary): the others come from the job
        folder's turn-N.jsonl, for Codex (exec and app server) and Claude Code alike, each after its own message."""
        from machine.agents import jobs as agent_jobs
        folder = Path(self.temp.name) / 'agent-jobs' / 'aj_00000000000000aa'
        (folder / 'work').mkdir(parents=True)
        (folder / 'work' / 'summary.md').write_text('two lines')
        line = lambda *events: '\n'.join(json.dumps(e) for e in events) + '\n'
        msg = lambda text: {'type': 'item.completed', 'item': {'type': 'agent_message', 'text': text}}
        (folder / 'turn-1.jsonl').write_text(line({'type': 'thread.started', 'thread_id': 't'}, msg('I’ll read the card first.'),
                                                  {'type': 'item.completed', 'item': {'type': 'file_change', 'changes': [{'path': str(folder / 'work' / 'summary.md')}]}},
                                                  msg('Created [summary.md](/home/x/summary.md) with four short lines. Nothing else was changed or sent.'),
                                                  {'type': 'turn.completed'}))
        (folder / 'turn-2.jsonl').write_text(line({'method': 'item/completed', 'params': {'item': {'type': 'agentMessage', 'text': 'Shortened `summary.md` to two lines. Only that file was changed.'}}},
                                                  {'method': 'turn/completed', 'params': {'turn': {'status': 'completed'}}}))
        (folder / 'turn-3.jsonl').write_text(line(msg('I don’t know that. I read the files and edited `summary.md`; I didn’t check any shops.')))
        import os
        for n, at in ((1, '2026-01-01T10:00:20+00:00'), (2, '2026-01-01T10:01:10+00:00'), (3, '2026-01-01T10:20:30+00:00')):
            stamp = machine_chat.chat_ms(at) / 1000
            os.utime(folder / f'turn-{n}.jsonl', (stamp, stamp))
        asks = [{'at': '2026-01-01T10:01:00+00:00', 'text': 'Make it two lines shorter'}, {'at': '2026-01-01T10:20:00+00:00', 'text': 'Did it check shops?'}]
        with self.store.connect() as db:
            db.executescript(agent_jobs.SCHEMA)
            db.execute("INSERT INTO agent_jobs(id,suggestion_id,tool,place,status,brief,asks,summary,files,turns,created_at,updated_at,finished_at) "
                       "VALUES('aj_00000000000000aa',?,'codex','local','result','b',?,?,?,3,'2026-01-01T10:00:00+00:00','2026-01-01T10:20:31+00:00','2026-01-01T10:20:31+00:00')",
                       (self.sid, json.dumps(asks), 'I don’t know that. I read the files and edited `summary.md`; I didn’t check any shops.', '[{"path": "summary.md", "size": 3}]'))
        with self.store.connect() as db:
            owner, _ = self.app.card_chat_service(db, self.sid)
        self.assertEqual(self.agent_turns(owner), [
            ('event', 'Handed to Codex'), ('agent', 'Created summary.md with four short lines. Nothing else was changed or sent.'),
            ('you', 'Make it two lines shorter'), ('agent', 'Shortened summary.md to two lines. Only that file was changed.'),
            ('you', 'Did it check shops?'), ('agent', 'I don’t know that. I didn’t check any shops.')])
        agent = [i for i in sorted(owner, key=lambda i: i['at']) if i['kind'] == 'agent']
        self.assertEqual([i['files'] for i in agent], [['summary.md'], [], ['summary.md']])
        # the last one was shortened: the whole answer is there for its More
        self.assertEqual(agent[2]['full'], 'I don’t know that. I read the files and edited summary.md; I didn’t check any shops.')
        self.assertNotIn('full', agent[1])

    def test_claude_code_transcripts_and_failed_turns(self):
        from machine.agents import jobs as agent_jobs
        folder = Path(self.temp.name) / 'job'
        folder.mkdir()
        (folder / 'turn-1.jsonl').write_text(json.dumps({'type': 'result', 'subtype': 'success', 'result': 'The price is lower.'}) + '\n')
        (folder / 'turn-2.jsonl').write_text(json.dumps({'type': 'result', 'subtype': 'error_max_turns', 'is_error': True, 'result': 'x'}) + '\n')
        job = {'turns': 2, 'status': 'failed', 'created_at': '2026-01-01T10:00:00+00:00', 'asks': json.dumps([{'at': '2026-01-01T10:05:00+00:00', 'text': 'More?'}])}
        self.assertEqual([(x['turn'], x['summary']) for x in agent_jobs.turn_answers(job, folder)], [(1, 'The price is lower.')])
        self.assertIsNone(agent_jobs.transcript_answer(folder / 'missing.jsonl'))

    def test_a_shortened_agent_answer_keeps_what_it_says_after_a_semicolon(self):
        self.assertEqual(machine_chat.chat_agent_text('I edited `summary.md`; I didn’t check any shops.', ['summary.md'], full=True),
                         ('I didn’t check any shops.', False, 'I edited summary.md; I didn’t check any shops.'))
        self.assertEqual(machine_chat.chat_agent_text('Fixed it; tests pass.', ['x.py'], full=True), ('Fixed it; tests pass.', False, ''))

    def test_card_chat_reads_the_cards_session_with_its_own_notes(self):
        with self.gateway({}):
            empty = self.app.card_chat(self.sid)
        self.assertEqual((empty['session'], empty['active']), (False, False))
        self.assertEqual([(i['kind'], i['text']) for i in empty['items']], [('source', 'Actual evidence')])  # the card starts at its source
        self.assertEqual(self.calls, [])  # no session yet: nothing to ask the Gateway
        self.store.decide(self.sid, 'other', 'Make it shorter', 'chat-1', 'dashboard')
        job = self.job()
        with self.store.connect() as db:  # a send is shown by its action's own label, not as a decision too
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('s1',?,'send','','dashboard',?)", (self.sid, timeutil.now()))
        history = {'messages': [row('assistant', [{'type': 'text', 'text': 'On it.'}], job['job_id'], machine_chat.chat_ms(timeutil.now()) + 1000)],
                   'deltaCursor': 'cur1', 'hasMore': False, 'inFlightRun': {'runId': job['job_id'], 'text': 'Writing to /home/x/y'}}
        with self.gateway(history):
            chat = self.app.card_chat(self.sid)
        self.assertEqual(self.calls[0]['session_key'], 'agent:main:assistant-review-preparation-' + job['session_job_id'])
        self.assertEqual((self.calls[0]['limit'], self.calls[0]['cursor']), (machine_chat.CHAT_HISTORY_LIMIT, None))
        self.assertTrue(chat['active'])
        self.assertEqual(chat['cursor'].split('|')[0], 'cur1')
        self.assertEqual(chat['live'], {'text': 'Writing to …'})
        self.assertEqual([(i['kind'], i['text']) for i in chat['items']], [('source', 'Actual evidence'), ('you', 'Make it shorter'), ('reply', 'On it.')])
        # Polling with the cursor: nothing new is just "unchanged", with the live reply
        with self.gateway({'kind': 'delta', 'messages': [], 'deltaCursor': 'cur2', 'inFlightRun': {'text': 'Writing more'}}):
            delta = self.app.card_chat(self.sid, chat['cursor'])
        self.assertEqual(self.calls[-1]['cursor'], 'cur1')
        self.assertEqual((delta['unchanged'], delta['cursor'].split('|')[0], delta['live']), (True, 'cur2', {'text': 'Writing more'}))
        self.assertNotIn('items', delta)
        # A send moving on (queued, then sent) is the service's own news: the whole chat comes back, not "unchanged"
        with self.store.connect() as db:
            db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id) "
                       "VALUES('j1',?,'r1',?,'queued',?,?,'ap1','dashboard','')",
                       (self.sid, json.dumps({'kind': 'email', 'to': ['sam@example.com'], 'to_name': 'Sam', 'subject': 'Hi', 'body': 'Hello Sam'}), timeutil.now(), timeutil.now()))
        with self.gateway({'kind': 'delta', 'messages': [], 'deltaCursor': 'cur3'}):
            moved = self.app.card_chat(self.sid, delta['cursor'])
        self.assertIsNone(self.calls[-1]['cursor'])  # asked for the whole conversation again
        self.assertNotIn('unchanged', moved)
        self.assertIn(('event', 'Sending to Sam…'), [(i['kind'], i['text']) for i in moved['items']])
        with self.store.connect() as db:
            db.execute("UPDATE action_jobs SET status='sent',message_id='m1' WHERE id='j1'")
        with self.gateway({'messages': history['messages'], 'deltaCursor': 'cur4'}):
            sent = self.app.card_chat(self.sid, moved['cursor'])
        self.assertIn(('event', 'Sent to Sam'), [(i['kind'], i['text']) for i in sent['items']])
        with self.gateway({'error': 'unavailable', 'reason': 'timeout'}), self.assertLogs('personal-assistant', 'WARNING') as logged:
            down = self.app.card_chat(self.sid)
            self.app.card_chat(self.sid)  # asked again a second later: logged once a minute at most
        self.assertTrue(down['unavailable'])
        self.assertEqual(down['items'][1]['text'], 'Make it shorter')
        self.assertEqual(logged.output, [f'WARNING:personal-assistant:card chat history unavailable suggestion={self.sid} active=True reason=timeout'])

    def test_a_running_chat_without_openclaw_and_after_it_is_on_again(self):
        self.store.decide(self.sid, 'other', 'Make it shorter', 'chat-1', 'dashboard')
        self.app.config['openclaw_off'] = True
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='running'")
        with self.gateway({}), patch.object(self.app, 'live_draft', return_value=('Hi Sam, so far', True)):
            chat = self.app.card_chat(self.sid)
            again = self.app.card_chat(self.sid, chat['cursor'])
        self.assertEqual(self.calls, [])  # nothing is started for it
        self.assertEqual([(i['kind'], i['text']) for i in chat['items']], [('source', 'Actual evidence'), ('you', 'Make it shorter')])
        self.assertEqual((chat['active'], 'unavailable' in chat, again['unchanged'], again['draft'], bool(again['step']['title'])), (True, False, True, 'Hi Sam, so far', True))
        self.app.config['openclaw_off'] = False
        with self.gateway({'messages': [], 'deltaCursor': 'cur1'}):
            self.assertIn('items', self.app.card_chat(self.sid, again['cursor']))
        self.assertIsNone(self.calls[0]['cursor'])  # our own mark means nothing to the Gateway

    def test_a_chat_that_began_in_openclaw_and_goes_on_in_our_engine(self):
        """What only OpenClaw has is asked once per run, joined with ours, while the run works and after it: nothing lost, nothing twice."""
        def run(n, status, steps=None, reply=None):
            job, at = str(n) * 32, f'2026-01-0{n}T10:00:00+00:00'
            db.execute('INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES(?,?,?,?,?)', (job, self.sid, '1' * 32, status, at))
            db.execute("INSERT INTO runs(id,kind,suggestion_id,started_at,finished_at,status,steps,heard_at) VALUES(?,'preparation',?,?,?,?,?,?)",
                       (job, self.sid, at, at if steps else None, status, json.dumps(steps) if steps else None, at))
            if n > 1:
                db.execute("INSERT INTO runtime_runs(id,session,kind,provider,model,at) VALUES(?,?,'preparation','openai','m',?)", (job, '1' * 32, at))
            if reply:
                run_record.add_turn(db, job, 'reply', reply, at, 'history:0', 'history', suggestion_id=self.sid)
            return job
        self.store.decide(self.sid, 'other', 'Make it shorter', 'chat-1', 'dashboard')
        with self.store.connect() as db:
            db.execute('DELETE FROM preparation_runs')
            first = run(1, 'ok')  # from before our record: no steps kept
            run(2, 'ok', {'count': 1, 'steps': [{'title': 'Reading the messages', 'count': 1}]}, 'Second, by us.')
            now_ = run(3, 'running')
            db.execute("UPDATE preparations SET job_id=?,session_job_id=?,status='running'", (now_, first))
        old = {'messages': [row('assistant', [{'type': 'text', 'text': 'First, by OpenClaw.'}], first, machine_chat.chat_ms('2026-01-01T10:00:00+00:00'))], 'hasMore': False}
        said = lambda chat: [i['text'] for i in chat['items'] if i['kind'] == 'reply']  # noqa: E731
        with self.gateway({'error': 'unavailable', 'reason': 'timeout'}), self.assertLogs('personal-assistant', 'WARNING'):
            self.assertTrue(self.app.card_chat(self.sid)['unavailable'])
        self.assertEqual(len(self.calls), 1)
        self.calls.clear()
        with self.gateway(old):
            chat = self.app.card_chat(self.sid)
            again = self.app.card_chat(self.sid, chat['cursor'])
            with self.store.connect() as db:
                db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('chat-2',?,'other','And in Dutch','dashboard',?)", (self.sid, timeutil.now()))
            more = self.app.card_chat(self.sid, again['cursor'])
        self.assertEqual((said(chat), again['unchanged'], said(more), len(self.calls)), (['First, by OpenClaw.', 'Second, by us.'], True, ['First, by OpenClaw.', 'Second, by us.'], 1))
        self.assertIn('And in Dutch', [i['text'] for i in more['items'] if i['kind'] == 'you'])
        self.assertEqual(len([i for i in more['items'] if i['kind'] == 'steps']), 1)
        with self.store.connect() as db:  # and once it ended
            db.execute("UPDATE preparations SET status='done'")
            db.execute("UPDATE runs SET steps='{\"count\":0,\"steps\":[]}',finished_at=started_at,status='ok' WHERE id=?", (now_,))
            run_record.add_turn(db, now_, 'reply', 'Third, by us.', '2026-01-03T10:00:00+00:00', 'history:0', 'history', suggestion_id=self.sid)
        with self.gateway(old):
            self.assertEqual(said(self.app.card_chat(self.sid)), ['First, by OpenClaw.', 'Second, by us.', 'Third, by us.'])

    def test_a_run_of_our_engine_never_asks_openclaw_for_what_we_have(self):
        self.store.decide(self.sid, 'other', 'Make it shorter', 'chat-1', 'dashboard')
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='running'")
            db.execute("INSERT INTO runtime_runs(id,session,kind,provider,model,at) SELECT job_id,job_id,'preparation','openai','m','2026-01-01' FROM preparations")
        with self.gateway({'error': 'unavailable', 'reason': 'timeout'}):
            chat = self.app.card_chat(self.sid)
        self.assertEqual((self.calls, 'unavailable' in chat, chat['items'][-1]['text']), ([], False, 'Make it shorter'))

    def test_the_live_step_shows_only_for_a_run_whose_own_steps_do_not_reach_the_chat(self):
        self.store.decide(self.sid, 'other', 'Make it shorter', 'chat-1', 'dashboard')
        job = self.job()
        ms = machine_chat.chat_ms(timeutil.now()) + 1000
        call = lambda run: row('assistant', [{'type': 'toolCall', 'name': 'exec', 'arguments': {'title': 'Find the invoice'}}], run, ms)
        imported = {'role': 'assistant', 'provider': 'claude-cli', 'stopReason': 'tool_use', 'timestamp': ms,
                    'content': [{'type': 'toolcall', 'name': 'exec', 'arguments': {}}], '__openclaw': {'importedFrom': 'claude-cli', 'id': 'i1'}}

        def chat(messages, cursor=None, **found):
            with self.gateway({'messages': messages, 'deltaCursor': 'c', **found}):
                return self.app.card_chat(self.sid, cursor)
        with self.store.connect() as db:
            db.execute("INSERT INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES(?,'1','exec','{}',?)", (job['job_id'], timeutil.now()))
        self.assertIsNone(chat([])['step'])  # queued: nothing runs yet
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='running' WHERE job_id=?", (job['job_id'],))
        # Nothing of this run in the conversation: its journaled step, also next to an earlier run's steps or Claude Code's
        for messages in ([], [call('an-earlier-run')], [imported]):
            self.assertEqual(chat(messages)['step']['title'], 'Working on it')
        # Its own steps are there (any model on OpenClaw's own runtime): no live step, also on the reads that bring nothing new
        shown = chat([call(job['job_id'])])
        self.assertIsNone(shown['step'])
        self.assertEqual(shown['items'][-1]['kind'], 'steps')
        for _ in range(2):
            shown = chat([], shown['cursor'], kind='delta')
            self.assertTrue(shown['unchanged'])
            self.assertIsNone(shown['step'])
        # Its turn ended for Slack's reads: that shows also after its own steps, as nothing runs
        with self.store.connect() as db:
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at,finished_at,slack_resume_at) VALUES(?,?,?,'running',?,?,1)",
                       (job['job_id'], self.sid, job['job_id'], timeutil.now(), timeutil.now()))
        self.assertEqual(chat([], shown['cursor'], kind='delta')['step'], {'title': 'Waiting for Slack…', 'at': None, 'waits': True})
        with self.store.connect() as db:
            db.execute('DELETE FROM preparation_runs WHERE job_id=?', (job['job_id'],))
        # Without them an unchanged read still brings the step, as it moves
        bare = chat([])
        with self.store.connect() as db:
            db.execute("INSERT INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES(?,'2','web_search','{}',?)", (job['job_id'], timeutil.now()))
        moved = chat([], bare['cursor'], kind='delta')
        self.assertEqual((moved['unchanged'], moved['step']['title']), (True, 'Searching the web'))
        # A step the chat has no line for (its fold stays empty) is this run's own step all the same
        self.assertIsNone(chat([row('assistant', [{'type': 'toolCall', 'name': 'view_image', 'arguments': {}}], job['job_id'], ms)])['step'])
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='prepared' WHERE job_id=?", (job['job_id'],))
        self.assertIsNone(chat([]).get('step'))  # ended: read from The Machine's own record, no live step

    def test_claude_code_shows_working_while_it_writes_and_on_stop_drops_its_notes(self):
        # Claude Code's live text holds every note it wrote before a tool call, and only the run's end tells the answer
        # apart: its chat shows Working… (OpenAI's final channel streams, test above), and Stop keeps no partial text
        self.store.decide(self.sid, 'other', 'Make it shorter', 'chat-1', 'dashboard')
        job = self.job()
        flight = {'runId': job['job_id'], 'text': 'Check the inbox first.\n\nNeed the card details.\n\nHere is a short'}
        earlier = {'role': 'assistant', 'provider': 'claude-cli', 'content': [{'type': 'text', 'text': 'On it.'}], 'timestamp': machine_chat.chat_ms(timeutil.now()),
                   '__openclaw': {'runId': 'r0'}}
        with self.gateway({'messages': [earlier], 'deltaCursor': 'c1', 'inFlightRun': flight}):
            chat = self.app.card_chat(self.sid)
        self.assertTrue(chat['active'])
        self.assertIsNone(chat['live'])
        self.assertNotIn('Need the card details', json.dumps(chat))
        # The chat's model on the Claude CLI route says so too, before the session has a turn of its own
        Path(self.app.config['openclaw_config']).write_text(json.dumps({'agents': {'defaults': {'model': 'claude-cli/claude-opus-5-5'}}}))
        with self.gateway({'messages': [], 'deltaCursor': 'c2', 'inFlightRun': flight}):
            self.assertIsNone(self.app.card_chat(self.sid)['live'])
        with self.gateway({'messages': [], 'inFlightRun': flight}):
            self.assertEqual(self.app.chat_stop(self.sid), {'stopped': True})
        with self.gateway({'messages': []}):
            last = self.app.card_chat(self.sid)['items'][-1]
        self.assertEqual((last['kind'], last['text'], last['stopped']), ('reply', '', True))
        Path(self.app.config['openclaw_config']).write_text(json.dumps({'agents': {'defaults': {'model': 'openai/gpt-6.1'}}}))
        self.assertFalse(self.app.chat_run_notes({}, []))

    def test_a_slow_gateway_helper_is_a_timeout_not_a_hang(self):
        # The helper waits up to 15 s for a busy Gateway's greeting; the service gives it more than that before it gives up
        def slow(*args, **kwargs):
            self.assertGreaterEqual(kwargs['timeout'], 30)
            raise subprocess.TimeoutExpired('node', kwargs['timeout'])
        with patch.object(subprocess, 'run', side_effect=slow), patch_everywhere(machine_model_usage, 'node_bin', return_value='node'), patch_everywhere(machine_model_usage, 'node_env', return_value={}):
            self.assertEqual(self.app.card_chat_gateway({'session_key': 'x'}), {'error': 'unavailable', 'reason': 'timeout'})

    def test_missing_node_packages_are_put_in_so_the_next_read_works(self):
        # npm ci failed during the install (or never ran): the helper can't start. Instead of "Trying again…" for good,
        # the service puts the pinned packages in once, in the background, and says why in the log.
        import installer
        missing = subprocess.CompletedProcess(['node'], 1, '', "Error [ERR_MODULE_NOT_FOUND]: Cannot find package '@openclaw/gateway-client'")

        class Now:  # the repair's thread, run at once
            def __init__(self, target, **kwargs):
                self.target = target

            def start(self):
                self.target()
        with patch.object(subprocess, 'run', return_value=missing), patch_everywhere(machine_model_usage, 'node_bin', return_value='/opt/node/bin/node'), \
                patch_everywhere(machine_model_usage, 'node_env', return_value={}), patch.object(threading, 'Thread', Now), \
                patch.object(installer, 'install_node_packages', return_value=True) as install, self.assertLogs('personal-assistant', 'WARNING') as logged:
            self.assertEqual(self.app.card_chat_gateway({'session_key': 'x'}), {'error': 'unavailable', 'reason': 'setup'})
            self.app.card_chat_gateway({'session_key': 'x'})  # the dashboard asks again 4 s later: one install at a time
        install.assert_called_once_with('/opt/node/bin/node', machine_config.ROOT)
        self.assertEqual(logged.output, ['WARNING:personal-assistant:card chat node packages missing; installed=True'])
        # Any other failure stays a plain "unavailable", with no install
        with patch.object(subprocess, 'run', return_value=subprocess.CompletedProcess(['node'], 1, '', 'boom')), \
                patch_everywhere(machine_model_usage, 'node_bin', return_value='node'), patch_everywhere(machine_model_usage, 'node_env', return_value={}), \
                patch.object(installer, 'install_node_packages') as install:
            self.app._chat_packages_tried = -1e9
            self.assertEqual(self.app.card_chat_gateway({'session_key': 'x'}), {'error': 'unavailable'})
        install.assert_not_called()

    def test_card_chat_refuses_what_is_not_a_card(self):
        for bad in ('', '../x', 'ABCDEF0123456789', '0' * 16):
            with self.assertRaises(ValueError):
                self.app.card_chat(bad)
        with self.assertRaises(ValueError):
            self.app.card_chat(self.sid, 'x' * 5000)

    def test_card_chat_is_an_owner_dashboard_action(self):
        self.assertIn('card_chat', machine_actions.OWNER_ACTIONS)
        with self.gateway({}):
            self.assertEqual(self.app.action('card_chat', {'suggestion_id': self.sid, 'source': 'dashboard'}, owner_dashboard=True)['session'], False)

    def test_a_chat_message_gets_a_short_follow_up_prompt(self):
        self.store.decide(self.sid, 'accept', '', 'click', 'telegram')
        calls = []
        self.app.preparation_step(lambda r: calls.append(r) or {'status': 'admitted'})
        first = next(c['message'] for c in calls if c.get('message'))
        self.assertIn('the owner tapped Do it', first)
        with self.store.connect() as db:
            db.execute("UPDATE preparation_runs SET status='ok',finished_at=?", (timeutil.now(),))
            db.execute("UPDATE preparations SET status='done'")
            db.execute("UPDATE suggestions SET status='prepared'")
        self.store.decide(self.sid, 'other', 'Make it shorter', 'chat-' + 'a' * 36, 'dashboard')
        calls.clear()
        self.app.preparation_step(lambda r: calls.append(r) or {'status': 'admitted'})
        chat = next(c['message'] for c in calls if c.get('message'))
        self.assertIn('wrote to you in the chat', chat)
        self.assertIn('This continues the SAME session', chat)
        self.assertNotIn('the owner tapped Do it', chat)
        self.assertLess(len(chat), len(first))
        # A Change from the card itself keeps the full prompt
        with self.store.connect() as db:
            db.execute("UPDATE preparation_runs SET status='ok',finished_at=?", (timeutil.now(),))
            db.execute("UPDATE preparations SET status='done'")
            db.execute("UPDATE suggestions SET status='prepared'")
        self.store.decide(self.sid, 'other', 'Another note', 'd-change', 'dashboard')
        calls.clear()
        self.app.preparation_step(lambda r: calls.append(r) or {'status': 'admitted'})
        self.assertNotIn('wrote to you in the chat', next(c['message'] for c in calls if c.get('message')))

    def blocked_on(self, questions):
        self.store.decide(self.sid, 'accept', '', 'd-accept', 'dashboard')
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='running'")
        job = self.job()['job_id']
        self.store.preparation_blocked(self.sid, job, 'Which month to invoice decides the rest.', None, None, questions)
        return job

    def test_an_answer_shows_alone_under_the_question_it_answers(self):
        """A run stopped on "Should I invoice October now, or November on December 2?"; the owner picked "October now".
        Their message is the answer alone; the question is its own small line before it, and the run reads it as its
        own question (latest_feedback.asked), never glued into the owner's words."""
        question = 'Should I invoice October now, or November on December 2?'
        self.blocked_on([{'question': question, 'options': ['October now', 'November later']}])
        self.store.decide(self.sid, 'other', 'October now', 'd-answer', 'dashboard')
        with self.store.connect() as db:
            self.assertEqual(json.loads(db.execute("SELECT questions FROM decision_asks WHERE decision_id='d-answer'").fetchone()[0]), [question])
            owner, results = self.app.card_chat_service(db, self.sid)
        card = next(c for c in self.store.snapshot([])['suggestions'] if c['id'] == self.sid)
        self.assertEqual((card['latest_feedback']['feedback'], card['latest_feedback']['asked']), ('October now', [question]))
        items = machine_chat.chat_items([], owner, results)
        said = [(i['kind'], i['text']) for i in items if i['kind'] in ('you', 'event') and i['text'] != 'Do it']
        self.assertEqual(said, [('event', 'Asked: ' + question), ('you', 'October now')])
        self.assertFalse(next(i for i in items if i['text'].startswith('Asked')).get('mine'), 'The Machine asked, not the owner')
        # The next note asks nothing: no question line, and the run reads it as a plain note
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='done'")
            db.execute("UPDATE suggestions SET status='prepared'")
        self.store.decide(self.sid, 'other', 'Put the PDFs in Drive too', 'd-note', 'dashboard')
        with self.store.connect() as db:
            self.assertIsNone(db.execute("SELECT 1 FROM decision_asks WHERE decision_id='d-note'").fetchone())
            owner, _ = self.app.card_chat_service(db, self.sid)
        self.assertEqual([i['text'] for i in owner if i['kind'] == 'event' and i['text'].startswith('Asked')], ['Asked: ' + question])
        card = next(c for c in self.store.snapshot([])['suggestions'] if c['id'] == self.sid)
        self.assertNotIn('asked', card['latest_feedback'])
        self.assertIn('When latest_feedback has asked', machine_app_preparation.chat_prompt({'job_id': 'j', 'suggestion_id': self.sid}))

    def test_a_result_that_asks_keeps_its_question_beside_the_answer(self):
        """A result whose Needs you line is a question (nothing to send) takes the answer the same way."""
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',outcome=? WHERE id=?",
                       (json.dumps({'state': 'needs_you', 'needs': 'Which day suits the venue, Tuesday or Thursday?'}), self.sid))
        self.store.decide(self.sid, 'other', 'Tuesday', 'd-day', 'telegram')
        with self.store.connect() as db:
            owner, _ = self.app.card_chat_service(db, self.sid)
        self.assertEqual([(i['kind'], i['text']) for i in owner if i['kind'] in ('you', 'event')],
                         [('event', 'Asked: Which day suits the venue, Tuesday or Thursday?'), ('you', 'Tuesday')])

    def test_an_older_answer_glued_to_its_question_comes_apart(self):
        """Saved before the question was kept beside it: a quick pick wrote "<question> <pick>" into the answer. Only a
        line starting with the run's own question, exactly, comes apart; anything else stays the owner's words."""
        question = 'Should I invoice October now, or November on December 2?'
        job = self.blocked_on([{'question': question, 'options': ['October now', 'November later']}])
        with self.store.connect() as db:
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES(?,?,?,'ok',?)", (job, self.sid, job, '2026-01-05T10:00:00+00:00'))
            db.execute('INSERT INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES(?,?,?,?,?)', (job, 'c1', 'assistant_signals', json.dumps(
                {'action': 'preparation_blocked', 'args': {'suggestion_id': self.sid, 'reason': 'Which month', 'questions': [{'question': question, 'options': ['October now']}]}}),
                '2026-01-05T10:01:00+00:00'))
            for n, text in enumerate((question + ' October now', 'Should I invoice both? No', question + '\nOctober now')):
                db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES(?,?,'other',?,'dashboard',?)",
                           (f'old{n}', self.sid, text, f'2026-01-05T10:0{n + 2}:00+00:00'))
            # one from before the run asked: never taken apart
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('older',?,'other',?,'dashboard','2026-01-05T09:00:00+00:00')",
                       (self.sid, question + ' Maybe'))
            owner, results = self.app.card_chat_service(db, self.sid)
        items = machine_chat.chat_items([], owner, results)
        said = [(i['kind'], i['text']) for i in items if i['kind'] == 'you' or i['text'].startswith('Asked')]
        self.assertEqual(said, [('you', question + ' Maybe'), ('event', 'Asked: ' + question), ('you', 'October now'),
                                ('you', 'Should I invoice both? No'), ('you', question + '\nOctober now')])

    def test_a_change_asked_of_a_coding_agent_leaves_the_runs_questions_alone(self):
        """A to-do with the owner's notes, a run's question and a coding agent's job with a change asked of it: the
        chat reads (the agent's changes once took the questions' place, and every read failed) and the note that
        answered the run still comes apart from its question."""
        from machine.agents import jobs as agent_jobs
        question = 'Should I invoice October now, or November on December 2?'
        job = self.blocked_on([{'question': question, 'options': ['October now', 'November later']}])
        with self.store.connect() as db:
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES(?,?,?,'ok',?)", (job, self.sid, job, '2026-01-05T10:00:00+00:00'))
            db.execute('INSERT INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES(?,?,?,?,?)', (job, 'c1', 'assistant_signals', json.dumps(
                {'action': 'preparation_blocked', 'args': {'suggestion_id': self.sid, 'reason': 'Which month', 'questions': [{'question': question, 'options': ['October now']}]}}),
                '2026-01-05T10:01:00+00:00'))
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('old',?,'other',?,'dashboard','2026-01-05T10:02:00+00:00')",
                       (self.sid, question + ' October now'))
            db.executescript(agent_jobs.SCHEMA)
            db.execute("INSERT INTO agent_jobs(id,suggestion_id,tool,place,status,brief,asks,summary,turns,created_at,updated_at) "
                       "VALUES('aj_3',?,'codex','local','failed','b',?,'',2,'2026-01-05T10:03:00+00:00','2026-01-05T10:05:00+00:00')",
                       (self.sid, json.dumps([{'at': '2026-01-05T10:04:00+00:00', 'text': 'Make it shorter'}])))
            owner, results = self.app.card_chat_service(db, self.sid)
        items = machine_chat.chat_items([], owner, results)
        said = [(i['kind'], i['text']) for i in items if (i['kind'] == 'you' and not i.get('to')) or i['text'].startswith('Asked')]
        self.assertEqual(said, [('event', 'Asked: ' + question), ('you', 'October now')])
        self.assertIn(('you', 'Make it shorter'), [(i['kind'], i['text']) for i in items if i.get('to') == 'Codex'])

    def test_several_questions_answered_together(self):
        """A run asked two things, one a clear choice and one open with a suggestion; the card sends both answers as one
        message, a line per question with its answer. The run reads that message and both questions (asked); the chat
        shows the questions it answered as the asked line and the owner's message as the answers alone."""
        one, two = 'How many tickets should I order? Last time it was two.', 'Which room should I book'
        self.blocked_on([{'question': one, 'options': ['1', '2', '3', 'None']}, {'question': two, 'suggestion': 'Room B'}])
        card = next(c for c in self.store.snapshot([])['suggestions'] if c['id'] == self.sid)
        self.assertEqual(card['preparation_questions'], [{'question': one, 'options': ['1', '2', '3', 'None']}, {'question': two, 'suggestion': 'Room B'}])
        reply = one + ' 2\n' + two + '. Room C'  # what the card sends (askReply): each question as a sentence, then its answer
        self.store.decide(self.sid, 'other', reply, 'chat-answers', 'dashboard')
        with self.store.connect() as db:
            self.assertEqual(json.loads(db.execute("SELECT questions FROM decision_asks WHERE decision_id='chat-answers'").fetchone()[0]), [one, two])
            owner, results = self.app.card_chat_service(db, self.sid)
        card = next(c for c in self.store.snapshot([])['suggestions'] if c['id'] == self.sid)
        self.assertEqual((card['latest_feedback']['feedback'], card['latest_feedback']['asked']), (reply, [one, two]))
        said = [(i['kind'], i['text']) for i in machine_chat.chat_items([], owner, results) if i['kind'] in ('you', 'event') and i['text'] != 'Do it']
        self.assertEqual(said, [('event', 'Asked: ' + one + ' ' + two + '.'), ('you', '2\nRoom C')])

    def test_answer_lines_split_only_on_the_runs_own_questions(self):
        one, two = 'Which month?', 'Send it today'
        self.assertEqual(chat_unglued('Which month? October\nSend it today. Yes', [one, two]), ('October\nYes', ['Which month?', 'Send it today.']))
        self.assertEqual(chat_unglued('Which month?', [one]), ('Which month?', []))
        self.assertEqual(chat_unglued('Which month is it? October', [one]), ('Which month is it? October', []))


class ChatHandleTest(unittest.TestCase):
    def test_raw_chat_handles_never_name_anyone(self):
        import assistant
        self.assertEqual(assistant.chat_draft({'kind': 'slack', 'body': 'hi', 'to_name': 'andrea', 'to_email': 'andrea@example.com'})['to'], ['Andrea'])
        self.assertEqual(assistant.chat_draft({'kind': 'slack', 'body': 'hi', 'to': ['#DM']})['to'], [])
        for handle in ('#DM', '#DM U0A3LDWTNUS', 'D0A4EP54JM6', '#general'):
            self.assertTrue(assistant.CHAT_HANDLE.fullmatch(handle), handle)
            self.assertEqual(assistant.chat_name(handle, {}, 'Andrea Bustos'), 'Andrea')
        self.assertEqual(assistant.chat_name('sam@example.com', {}, ''), 'sam@example.com')


if __name__ == '__main__':
    unittest.main()
