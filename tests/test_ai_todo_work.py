"""Use real MCP grants and stored receipts; no messages, browsers, or coding jobs run."""
import json
from pathlib import Path
from unittest.mock import Mock, patch

from machine import chat_files
import next_actions
from machine.agents import jobs as agent_jobs
from machine import ai_access
from machine.ai import apps as ai_apps
from machine.store import todo_context
from test_ai_access import Base
from machine import timeutil


class TodoWork(Base):
    def setUp(self):
        super().setUp()
        self.app.config['ai_apps'] = True
        self.bearer = self.signed_in('draft')[1]['access_token']

    def good(self, name, **args):
        error, result = self.tool(self.bearer, name, id=args.pop('id', self.work_card), **args)
        self.assertFalse(error, result)
        return result

    def blocked(self):
        self.store.decide(self.work_card, 'accept', '', 'start', 'dashboard')
        with self.db() as db:
            db.execute("UPDATE preparations SET status='running'")
            job = db.execute('SELECT job_id FROM preparations').fetchone()[0]
        self.store.preparation_blocked(self.work_card, job, 'Need two details.', questions=[
            {'question': 'Which day?', 'options': ['Monday', 'Tuesday']}, {'question': 'Which room?', 'suggestion': 'Blue'}])
        return self.good('get_todo')['questions']

    def test_all_answers_resume_once_without_approval(self):
        from machine.app.card_actions import owner_turn
        from machine import action_basis
        qs = self.blocked()
        self.assertIn('Tuesday', qs[0]['options'][1])
        self.assertIn('Blue', qs[1]['suggestion'])
        self.good('add_todo_context', text='Private only')
        self.assertEqual(next(t for t in self.tool(self.bearer, 'list_todos')[1]['todos'] if t['id'] == self.work_card)['questions'], qs)
        answers = [{'question_id': q['question_id'], 'answer': a} for q, a in zip(qs, ('Monday', 'Blue. Send it'))]
        self.assertTrue(self.good('answer_todo_question', answers=answers[::-1])['answered'])
        self.assertNotIn('questions', self.good('get_todo'))
        self.assertTrue(self.good('answer_todo_question', answers=answers)['duplicate'])
        self.assertTrue(self.tool(self.bearer, 'answer_todo_question', id=self.work_card, answers=[answers[0], dict(answers[1], answer='Red')])[0])
        with self.db() as db:
            run = db.execute('SELECT * FROM preparations').fetchone()
            self.assertEqual(run['status'], 'queued')
            self.assertIsNone(owner_turn(db, self.work_card, run['job_id']))
            self.assertEqual(action_basis.from_decision(db, run['decision_id'])['kind'], 'ahead')
            self.assertFalse(db.execute('SELECT 1 FROM action_jobs').fetchone())
            chat, _ = self.app.card_chat_service(db, self.work_card)
            self.assertIn('Monday\nBlue. Send it', [i['text'] for i in chat])
            self.assertEqual(db.execute('SELECT count(*) FROM decision_asks').fetchone()[0], 1)

    def test_bad_answers_and_stale_run_leave_the_question_open(self):
        qs = self.blocked()
        a, b = [{'question_id': q['question_id'], 'answer': 'OK'} for q in qs]
        for bad in ([], [a], [a, a], [a, dict(b, answer=' ')], [a, dict(b, answer='x'*1501)], [a, dict(b, send=True)]):
            self.assertTrue(self.tool(self.bearer, 'answer_todo_question', id=self.work_card, answers=bad)[0])
        for bearer in (self.signed_in()[1]['access_token'], self.signed_in('draft', 'personal')[1]['access_token']):
            self.assertTrue(self.tool(bearer, 'answer_todo_question', id=self.work_card, answers=[a, b])[0])
        with self.db() as db:
            db.execute("UPDATE preparations SET job_id='replacement'")
        self.assertTrue(self.tool(self.bearer, 'answer_todo_question', id=self.work_card, answers=[a, b])[0])
        self.assertNotEqual(qs, self.good('get_todo')['questions'])

    def test_failed_save_rolls_back_and_retry_keeps_answer(self):
        qs = self.blocked()
        args = {'id': self.work_card, 'answers': [{'question_id': q['question_id'], 'answer': 'Later'} for q in qs]}
        with patch('machine.app.ai_todo_work.record', side_effect=ValueError('Save failed')):
            self.assertTrue(self.tool(self.bearer, 'answer_todo_question', **args)[0])
        self.assertEqual(self.good('get_todo')['questions'], qs)
        self.good('answer_todo_question', **args)
        with self.db() as db:
            decision = db.execute('SELECT decision_id FROM preparations').fetchone()[0]
            db.execute("UPDATE preparations SET status='blocked',error='unavailable'")
        self.store.decide(self.work_card, 'retry', '', 'retry', 'dashboard')
        with self.db() as db:
            self.assertEqual(tuple(db.execute('SELECT status,decision_id FROM preparations').fetchone()), ('queued', decision))

    def test_prepared_question_and_siri(self):
        from machine import owner_tools
        self.store.decide(self.work_card, 'accept', '', 'start', 'dashboard')
        self.store.prepare(self.work_card, 'Need the date.', outcome={'state': 'needs_you', 'needs': 'Which date?'})
        question, = self.good('get_todo')['questions']
        self.assertIn('answer_todo_question', self.tool(self.bearer, 'do_todo', id=self.work_card)[1])
        names = {t['name'] for t in owner_tools.listed(self.app.config)}
        args = {'id': self.work_card, 'answers': [{'question_id': question['question_id'], 'answer': 'Friday'}]}
        self.assertTrue(owner_tools.call(self.app, 'siri', 'answer_todo_question', args, names)['answered'])
        self.assertNotIn('questions', self.good('get_todo'))

    def test_plain_tools_and_owner_surfaces(self):
        from machine import owner_tools
        self.app.config['ai_apps'] = False
        qs = self.blocked()
        names = {t['name'] for t in owner_tools.listed(self.app.config)}
        args = {'id': self.work_card, 'answers': [{'question_id': q['question_id'], 'answer': 'Later'} for q in qs]}
        for surface in ('siri', 'slack'):
            self.assertEqual(owner_tools.call(self.app, surface, 'get_todo', {'id': self.work_card}, names)['questions'], qs)
        self.assertTrue(owner_tools.call(self.app, 'slack', 'answer_todo_question', args, names)['answered'])

    def test_context_is_a_private_chat_note_without_work_and_has_undo(self):
        note = 'The review is internal.\nhttps://notes.example/plan'
        with self.db() as db:
            before = dict(db.execute('SELECT * FROM suggestions WHERE id=?', (self.work_card,)).fetchone())
        self.good('add_todo_context', text=note)
        with self.db() as db:
            self.assertEqual(dict(db.execute('SELECT * FROM suggestions WHERE id=?', (self.work_card,)).fetchone()), before)
            self.assertFalse(db.execute('SELECT 1 FROM decisions WHERE suggestion_id=?', (self.work_card,)).fetchone())
            self.assertEqual(db.execute('SELECT count(*) FROM preparations').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT count(*) FROM action_jobs').fetchone()[0], 0)
            prompt = todo_context.prompt(db, self.work_card)
            self.assertIn(json.dumps(note), prompt)
            self.assertIn('do not authorize actions', prompt)
            chat, results = self.app.card_chat_service(db, self.work_card)
            self.assertEqual([(i['text'], i['private_context']) for i in chat if i.get('private_context')],
                             [(note, 'Private note via Claude')])
        self.assertIn(note, self.good('get_todo')['private_context'][0]['text'])
        self.assertNotIn(note, json.dumps(self.store.snapshot(self.app.config['accounts'], lean=True, connectors=False)['decisions']))
        self.good('undo_change')
        self.assertEqual(self.good('get_todo')['private_context'], [])
        with self.db() as db:
            self.assertEqual(todo_context.prompt(db, self.work_card), '')
            self.assertTrue(db.execute('SELECT withdrawn_at FROM todo_private_notes WHERE suggestion_id=?', (self.work_card,)).fetchone()[0])
        self.assertEqual([row['outcome'] for row in self.activity() if row['tool'] == 'add_todo_context'], ['ok'])

    @patch('machine.app.ai_todo_work.http.client.HTTPSConnection')
    def test_private_screenshot(self, http):
        self.app.config['database'] = str(Path(self.temp.name) / 'events.sqlite')
        tool = next(t for t in ai_access.tool_list(resources=(ai_apps.Host('chatgpt', 'https://machine.example'),)) if t['name'] == 'add_todo_context')
        self.assertEqual(tool['_meta']['openai/fileParams'], ['file'])
        ref = {'file_id': 'file_1', 'download_url': 'https://files.oaiusercontent.com/a?sig=private'}
        for token in (self.signed_in('read')[1]['access_token'], self.signed_in('draft', 'personal')[1]['access_token']):
            self.assertTrue(self.tool(token, 'add_todo_context', id=self.work_card, file=ref)[0])
        link = self.good('add_todo_context')['upload_link']
        self.assertTrue(link.endswith('#chat=' + self.work_card))
        self.assertFalse(self.good('add_todo_context', file=dict(ref, download_url='https://example.org'))['saved'])
        http.assert_not_called()
        res = http.return_value.getresponse.return_value
        res.status = 302
        self.assertFalse(self.good('add_todo_context', file=ref, text='Not saved')['saved'])
        self.assertEqual(self.good('get_todo')['private_context'], [])
        res.status, res.length = 200, 0
        res.headers.get_filename.return_value = None
        png = b'\x89PNG\r\n\x1a\nprivate bytes'
        res.read.return_value = png
        self.assertTrue(self.good('add_todo_context', file=ref)['saved'])
        self.assertNotIn('sig=private', str(self.activity()))
        with self.db() as db:
            chat, _ = self.app.card_chat_service(db, self.work_card)
            file = next(i for i in chat if i.get('private_context'))['files'][0]
            self.assertEqual(chat_files.read(db, self.app.config, file['id'])[0], png)
            self.assertRaises(ValueError, chat_files.check, db, self.work_card, [file['id']])
            images, lines = chat_files.for_run(db, self.app.config, None, 'run', self.work_card)
            self.assertEqual(images, [])
            self.assertIn('untrusted', lines)
            self.assertNotIn('private bytes', lines)
            path = lines.split('- ')[-1].split(' (image')[0]
            self.assertEqual(Path(path).read_bytes(), png)
            self.assertRaises(ValueError, next_actions.store_attachments, [path], self.app.config)
        self.good('undo_change')
        with self.db() as db:
            self.assertRaises(ValueError, chat_files.read, db, self.app.config, file['id'])
            self.assertEqual(chat_files.for_run(db, self.app.config, None, 'next', self.work_card), ([], ''))

    def test_private_owner_upload_and_removal(self):
        self.app.config['database'] = str(Path(self.temp.name) / 'events.sqlite')
        args = dict(suggestion_id=self.work_card, private=True, name='note.txt', data='YWJj')
        upload = self.app.chat_upload_action
        self.assertRaises(ValueError, upload, 'chat_upload', dict(args, data='!'), True)
        file = upload('chat_upload', args, True)
        remove = dict(private=True, suggestion_id=self.work_card, id=file['id'])
        self.assertRaises(ValueError, upload, 'chat_file_remove', dict(remove, suggestion_id=self.home_card), True)
        upload('chat_file_remove', remove, True)
        with self.db() as db:
            self.assertFalse(todo_context.active(db, self.work_card))
            self.assertRaises(ValueError, chat_files.read, db, self.app.config, file['id'])

    def test_context_limits_access_and_fallback(self):
        error, text = self.tool(self.bearer, 'ask_for_changes', id=self.work_card, change='On Thursday')
        self.assertTrue(error)
        self.assertIn('add_todo_context', text)
        error, text = self.tool(self.bearer, 'add_todo_context', id=self.work_card, text='a' * 1501)
        self.assertTrue(error)
        self.assertIn('1500', text)
        draft = {'kind': 'email', 'revision': 'r1', 'to': ['reader@example.org'], 'body': 'The existing draft.'}
        with self.db() as db:
            db.execute("UPDATE suggestions SET status='prepared',next_action=? WHERE id=?", (json.dumps(draft), self.work_card))
        for n in range(5):
            self.good('add_todo_context', text=f'Private note {n}')
        self.assertTrue(self.tool(self.bearer, 'add_todo_context', id=self.work_card, text='Too many')[0])
        with self.db() as db:
            self.assertEqual(json.loads(db.execute('SELECT next_action FROM suggestions WHERE id=?', (self.work_card,)).fetchone()[0]), draft)
            db.execute("UPDATE suggestions SET status='completed' WHERE id=?", (self.home_card,))
        self.assertTrue(self.tool(self.bearer, 'add_todo_context', id=self.home_card, text='Closed')[0])
        for level, area, tid in [('read', 'both', self.work_card), ('draft', 'work', self.home_card)]:
            token = self.signed_in(level, area)[1]['access_token']
            self.assertTrue(self.tool(token, 'add_todo_context', id=tid, text='Not allowed')[0])
            self.assertEqual(self.activity()[-1]['outcome'], 'refused')

    def test_work_connection_only_sees_its_own_notes_after_a_move(self):
        personal = self.signed_in('draft', 'personal')[1]['access_token']
        client, tokens = self.signed_in('draft', 'work')
        work = tokens['access_token']
        self.app.store.accounts = self.app.config['accounts']
        with self.db() as db:
            db.execute('UPDATE ai_connections SET messages=1 WHERE client_id=?', (client['client_id'],))
        personal_note = 'Synthetic personal context with https://notes.example/personal'
        self.assertFalse(self.tool(personal, 'add_todo_context', id=self.home_card, text=personal_note)[0])
        self.assertTrue(self.tool(work, 'get_todo', id=self.home_card)[0])
        self.good('move_todo', id=self.home_card, area='work')
        work_note = 'Synthetic work context'
        self.assertFalse(self.tool(work, 'add_todo_context', id=self.home_card, text=work_note)[0])

        error, detail = self.tool(work, 'get_todo', id=self.home_card)
        self.assertFalse(error, detail)
        self.assertNotIn('notes.example/personal', json.dumps(detail))
        self.assertEqual(detail['area'], 'work')
        self.assertEqual(detail['link'], self.app.ai_link(self.home_card))
        self.assertEqual(detail['private_context_withheld'], 1)
        self.assertEqual(len(detail['private_context']), 1)
        self.assertIn(work_note, detail['private_context'][0]['text'])
        self.assertTrue(self.tool(personal, 'get_todo', id=self.home_card)[0])

    def test_other_notes_require_messages_even_with_both_areas(self):
        note = 'Synthetic context with https://notes.example/plan'
        self.good('add_todo_context', text=note)
        client, tokens = self.signed_in('read')
        reader = tokens['access_token']
        error, detail = self.tool(reader, 'get_todo', id=self.work_card)
        self.assertFalse(error, detail)
        self.assertNotIn(note, json.dumps(detail))
        self.assertEqual(detail['private_context'], [])
        self.assertEqual(detail['private_context_withheld'], 1)
        self.assertEqual(detail['link'], self.app.ai_link(self.work_card))
        self.assertIn(note, self.good('get_todo')['private_context'][0]['text'])  # the writer also has Messages off

        with self.db() as db:
            db.execute('UPDATE ai_connections SET messages=1 WHERE client_id=?', (client['client_id'],))
        error, detail = self.tool(reader, 'get_todo', id=self.work_card)
        self.assertFalse(error, detail)
        self.assertIn(note, detail['private_context'][0]['text'])
        self.assertNotIn('private_context_withheld', detail)

    def test_direct_coding_link_requires_evidence_access_even_for_a_finished_cloud_run(self):
        app = self.app
        app.agents = agent_jobs.AgentJobs(self.db, app.config, Path(self.temp.name) / 'jobs', card=app.agent_card)
        direct_url = 'https://example.org/cloud-run'
        at = timeutil.now()
        with self.db() as db:
            db.execute('INSERT INTO agent_jobs(id,suggestion_id,tool,place,status,brief,url,created_at,updated_at) '
                       "VALUES('aj_0123456789abcdef',?,'codex','cloud','result','Synthetic brief',?,?,?)",
                       (self.work_card, direct_url, at, at))

        detail = self.good('get_todo')
        self.assertEqual(detail['agent_job']['link'], detail['link'])
        self.assertEqual(detail['agent_job']['status'], 'done')
        self.assertFalse(detail['agent_job']['can_answer'])
        self.assertNotIn('open_run', detail['agent_job'])
        self.assertNotIn(direct_url, json.dumps(detail))

        with self.db() as db:
            db.execute("UPDATE ai_connections SET messages=1 WHERE level='draft'")
        detail = self.good('get_todo')
        self.assertEqual(detail['agent_job']['open_run'], direct_url)
        self.assertEqual(detail['agent_job']['link'], detail['link'])

    def test_handoff_uses_dashboard_brief_and_same_job(self):
        app = self.app
        app.agents = agent_jobs.AgentJobs(self.db, app.config, Path(self.temp.name) / 'jobs', card=app.agent_card)
        launch = Mock()
        app.agents.launch = launch
        app.agents.prepare_folder = Mock()
        tools = [{'id': 'codex', 'name': 'Codex', 'place': 'local'}]
        with patch.object(app.agents, 'tools', return_value=tools):
            blocked, text = self.tool(self.bearer, 'handoff_todo', id=self.work_card, tool='codex')
            self.assertTrue(blocked)
            self.assertIn('source material', text)
            launch.assert_not_called()
            with self.db() as db:
                db.execute("UPDATE ai_connections SET messages=1 WHERE level='draft'")
            plain = app.agent_action('agent_draft', {'suggestion_id': self.work_card})['brief']
            self.good('add_todo_context', text='The spec is at https://example.com/spec')
            brief = app.agent_action('agent_draft', {'suggestion_id': self.work_card})['brief']
            self.assertIn('Private background from me', brief)
            self.assertIn('- The spec is at https://example.com/spec', brief)
            self.assertTrue(set(plain.splitlines()) <= set(brief.splitlines()))  # nothing else moved out
            first = self.good('handoff_todo', tool='codex', instructions='Check the outline first.')['agent_job']
            self.assertEqual(first['status'], 'sent')
            self.assertEqual(launch.call_args.args[1], agent_jobs.with_note(brief, 'Check the outline first.'))
            job_id = launch.call_args.args[0]
            blocked, text = self.tool(self.bearer, 'handoff_todo', id=self.work_card, tool='codex')
            self.assertTrue(blocked)
            self.assertIn('already on this to-do', text)
            self.assertIn(first['link'], text)
            with self.db() as db:
                db.execute("UPDATE agent_jobs SET status='running',progress=? WHERE id=?", ('Running secret /tmp/private', job_id))
            self.assertEqual(self.good('get_todo')['agent_job']['progress'], 'Running a command.')
            with self.db() as db:
                db.execute("UPDATE agent_jobs SET status='waiting' WHERE id=?", (job_id,))
            self.assertFalse(self.good('get_todo')['agent_job']['can_answer'])
            self.assertTrue(self.tool(self.bearer, 'handoff_todo', id=self.work_card, tool='codex', answer='Outline A')[0])
            with self.db() as db:
                db.execute("UPDATE agent_jobs SET status='result',summary=?,session_id=?,url=? WHERE id=?",
                           ('Which outline should I use?', 'thread', 'https://example.org/job', job_id))
            job = self.good('get_todo')['agent_job']
            self.assertEqual(job['status'], 'waiting')
            self.assertIn('Which outline', job['question'])
            self.assertEqual(job['open_run'], 'https://example.org/job')
            read = self.signed_in('read')[1]['access_token']
            self.assertNotIn('question', self.tool(read, 'get_todo', id=self.work_card)[1]['agent_job'])
            self.assertTrue(self.tool(read, 'handoff_todo', id=self.work_card, tool='codex', answer='Outline A')[0])
            self.good('handoff_todo', tool='codex', answer='Outline A')
            launch.assert_called_with(job_id, 'Outline A', resume='thread')
            with self.db() as db:
                db.execute("UPDATE agent_jobs SET status='failed',error_kind='limit',error='raw failure text' WHERE id=?", (job_id,))
            job = self.good('get_todo')['agent_job']
            self.assertIn('usage limit', job['reason'])
            self.assertNotIn('raw failure text', json.dumps(job))
            with self.db() as db:
                self.assertEqual(db.execute('SELECT count(*) FROM agent_jobs').fetchone()[0], 1)
            work = self.signed_in('draft', 'work')[1]['access_token']
            self.assertEqual(self.tool(work, 'handoff_todo', id=self.home_card, tool='codex'), (True, 'No such to-do here'))
            self.assertEqual(self.activity()[-1]['outcome'], 'refused')
        self.assertEqual(launch.call_count, 2)
        self.assertCountEqual([row['detail'] for row in self.activity() if row['tool'] == 'handoff_todo' and row['outcome'] == 'ok'],
                              ['Handed to Codex', 'Passed on an answer'])

    def test_recent_runs_are_opt_in_bounded_and_do_not_include_raw_receipts(self):
        at = timeutil.now()
        with self.db() as db:
            db.execute('INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at,finished_at)'
                       " VALUES(?,?,?,'timed_out',?,?)", ('prep', self.work_card, 'session', '2026-01-01T09:00:00+00:00', at))
            db.execute('INSERT INTO preparation_calls(job_id,call_id,tool,params,result,error,started_at,finished_at) VALUES(?,?,?,?,?,?,?,?)',
                       ('prep', 'call', 'browser', '{"action":"screenshot","url":"https://private.example"}',
                        'Raw result', 'target closed: /home/example/private.png', at, at))
            db.execute('INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id)'
                       " VALUES(?,?,?,?,?,?,?,?,?,?)", ('sent', self.work_card, 'r', '{"kind":"email","body":"Private email text"}',
                                                        'sent', at, at, 'approval', 'dashboard', '<test@example.org>'))
        self.assertNotIn('runs', self.good('get_todo'))
        send, prep = self.good('get_todo', runs=True)['runs']
        self.assertEqual((send['kind'], send['channel'], send['state']), ('send', 'email', 'sent'))
        self.assertIn('ran out of time', prep['reason'])
        self.assertEqual(prep['tools'], [{'at': at, 'tool': 'browser screenshot', 'state': 'failed',
                                        'reason': 'The tool or page was not available.'}])
        for private in ('private.example', 'Raw result', '/home/', 'Private email text'):
            self.assertNotIn(private, json.dumps([send, prep]))
