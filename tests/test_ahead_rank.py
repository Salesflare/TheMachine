"""Ranked drafts on a real Store and worker, with a fake Gateway and clock."""
from types import SimpleNamespace
from urllib.parse import urlsplit
from unittest.mock import patch

from machine.runs import run_record
import timeutil
from machine.store import ahead_budget, ahead_rank
from machine.web.handler import make_handler
from test_ahead_hold import Fake, usage


class Ranked(Fake):
    def card(self, key, **fields):
        self.commit(1)
        return self.save(key, event=self.n, prepare_ahead=False, **fields)['id']

    def ranked(self):
        self.app.ahead_rank_at = -ahead_rank.CHECK_SECONDS
        return self.app.ahead_rank_step()

    def test_how_often_drafts_are_used_is_read_before_the_write_lock(self):
        sid, locked = self.card('ordinary'), []

        def share(db, kind, real=ahead_budget.share):
            locked.append(db.in_transaction)
            return real(db, kind)
        with patch.object(ahead_budget, 'share', share):
            self.assertEqual(self.ranked(), sid)
        self.assertEqual(locked, [False])

    def prep(self, sid):
        return self.q('SELECT job_id,decision_id,status FROM preparations WHERE suggestion_id=?', sid)[0]

    def runner(self, calls):
        def run(request):
            calls.append(request)
            if request['action'] != 'start':
                return {'status': 'aborted' if request['action'] == 'stop' else 'pending'}
            receipt = {'status': 'admitted'}
            with self.store.connect() as db:
                run_record.capture(db, self.app.config, request, receipt, self.store.code_version, timeutil.now())
            return receipt
        return run

    def finish(self, sid):
        job = self.prep(sid)[0]
        self.app.action('prepare', {'suggestion_id': sid, 'job_id': job, 'body': 'Draft ready for review.',
                                    'outcome': 'needs_you', 'needs': 'approve the draft'})
        with self.store.connect() as db:
            db.execute("UPDATE preparation_runs SET status='ok',finished_at=? WHERE job_id=?", (timeutil.now(), job))

    def test_rank_changes_and_open_fills_below_the_top_in_order(self):
        self.app.config['prepare_ahead_top'] = 1
        self.card('low', importance='low')
        high = self.card('high', importance='high')
        ordinary = self.card('ordinary')
        self.assertEqual(self.ranked(), high)
        self.app.preparation_step(self.runner([]))
        self.finish(high)
        self.assertIsNone(self.ranked())  # a ready to-do still occupies the first place
        self.at(1)
        later = self.card('dated', due=self.day(1))
        self.assertEqual(self.ranked(), later)
        self.app.preparation_step(self.runner([]))
        self.finish(later)
        self.app.note_ahead_open()
        self.assertEqual(self.app.ahead_rank_step(), ordinary)

    def test_owner_turn_stops_one_running_draft_and_blocks_others_until_done(self):
        self.app.config['preparation_concurrency'] = 3
        ranked = self.card('ranked', importance='high')
        owner = self.card('owner')
        self.assertEqual(self.ranked(), ranked)
        calls = []
        run = self.runner(calls)
        self.app.preparation_step(run)
        old, decision, _ = self.prep(ranked)
        self.at(0.1)
        other = self.save('review-ahead', event=2)['id']
        self.store.decide(owner, 'accept', '', 'owner-click', 'dashboard')
        self.app.note_ahead_open()
        self.assertIsNone(self.ranked())
        calls.clear()
        self.app.preparation_step(run)
        owner_job = self.prep(owner)[0]
        self.assertEqual([(c['action'], c['job_id']) for c in calls], [('stop', old), ('start', owner_job)])
        self.assertEqual(self.prep(ranked)[1:], (decision, 'queued'))
        self.assertEqual(self.prep(other)[2], 'queued')
        calls.clear()
        self.app.preparation_step(run)
        self.assertEqual([(c['action'], c['job_id']) for c in calls], [('status', owner_job)])
        self.finish(owner)
        calls.clear()
        self.app.preparation_step(run)
        self.assertEqual([(c['action'], c['job_id']) for c in calls], [('start', self.prep(ranked)[0])])
        self.assertEqual(calls[0]['session_job_id'], old)
        self.assertEqual(self.prep(ranked)[1], decision)

    def test_daily_budget_usage_windows_and_concurrency(self):
        sid = self.card('task')
        self.app.config['prepare_ahead_per_day'] = 0
        self.assertIsNone(self.ranked())
        self.app.config['prepare_ahead_per_day'] = 24
        self.app.config['preparation_concurrency'] = 0
        self.assertIsNone(self.ranked())
        self.app.config['preparation_concurrency'] = 1
        self.app.model_usage = usage(short=100)
        self.assertIsNone(self.ranked())
        self.app.model_usage = usage(week=99)
        self.assertIsNone(self.ranked())
        self.app.model_usage = usage()
        with patch('machine.app.ahead_hold.models.included', return_value=True):
            self.assertIsNone(self.ranked())  # Included AI has not reported a budget
        with patch.object(ahead_rank, 'DAILY', 0):
            self.assertIsNone(self.ranked())
        self.assertEqual(self.ranked(), sid)

    def test_one_ranked_draft_at_a_time_and_never_past_the_concurrency(self):
        self.app.config['preparation_concurrency'] = 3
        first = self.card('first', importance='high')
        second = self.card('second')
        self.app.note_ahead_open()  # the open window would fill down the list, still one at a time
        self.assertEqual(self.ranked(), first)
        self.assertIsNone(self.ranked())  # one queued already
        calls = []
        self.app.preparation_step(self.runner(calls))
        self.assertEqual(self.prep(first)[2], 'running')
        self.assertIsNone(self.ranked())  # none over a running draft ahead
        self.assertFalse(self.q('SELECT 1 FROM preparations WHERE suggestion_id=?', second))
        self.finish(first)
        self.assertEqual(self.ranked(), second)
        self.app.config['preparation_concurrency'] = 1
        third = self.card('third')
        self.app.preparation_step(self.runner(calls))
        self.assertIsNone(self.ranked())  # the only slot is taken
        self.assertFalse(self.q('SELECT 1 FROM preparations WHERE suggestion_id=?', third))

    def test_included_ai_cap_stops_ranked_drafts(self):
        sid = self.card('task')
        with (patch('machine.app.ahead_hold.models.included', return_value=True),
              patch.object(self.app, 'included_budget'),
              patch.object(self.app, 'included_per_day', return_value=0)):
            self.assertIsNone(self.ranked())  # its month has no room for drafts
        with (patch('machine.app.ahead_hold.models.included', return_value=True),
              patch.object(self.app, 'included_budget'),
              patch.object(self.app, 'included_per_day', return_value=1)):
            self.assertEqual(self.ranked(), sid)
            self.app.preparation_step(self.runner([]))
            self.finish(sid)
            self.card('next')
            self.assertIsNone(self.ranked())  # its one draft for the day is spent
        self.assertEqual(self.q("SELECT count(*) FROM decisions WHERE choice='prepare_ahead'"), [(1,)])

    def test_the_selected_drafts_provider_can_hold_a_start(self):
        sid = self.card('task')
        self.app.model_usage = usage() + [{'provider': 'anthropic', 'windows': [{'label': '5h', 'used': 100}]}]
        with (patch('machine.app.preparation.job_model', return_value=('anthropic', 'test')),
              patch('machine.app.preparation.openclaw_model', return_value='openai/test'),
              patch('machine.app.model_pacing.openclaw_model', return_value='openai/test')):
            self.assertIsNone(self.ranked())
            self.assertIsNone(self.app.background_pause())
            self.app.model_usage = usage()
            self.app.note_usage_limit({'error': 'usage_limited'}, draft_model='anthropic/test')
            self.assertIsNone(self.app.background_pause(owner=True))
            self.assertIsNone(self.ranked())
        self.assertFalse(self.q('SELECT 1 FROM preparations'))
        self.app.model_usage = usage()
        self.assertEqual(self.ranked(), sid)

    def test_each_evidence_version_only_gets_one_draft_even_after_a_restart(self):
        sid = self.card('question')
        event = self.n
        self.assertEqual(self.ranked(), sid)
        self.app.preparation_step(self.runner([]))
        self.finish(sid)
        self.start()
        self.app.note_ahead_open()
        self.assertIsNone(self.ranked())
        self.at(1)
        self.store.commit_page('work', {}, [{
            'account_id': 'work', 'source_id': f's{event - 1}', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
            'title': 'Question', 'body': 'A different question.', 'metadata': {'thread_id': f't{event - 1}'}, 'deleted': False,
        }])
        self.assertEqual(self.ranked(), sid)
        self.app.preparation_step(self.runner([]))
        self.finish(sid)
        self.assertIsNone(self.ranked())
        self.assertEqual(self.q("SELECT count(*) FROM decisions WHERE suggestion_id=? AND choice='prepare_ahead'", sid), [(2,)])

    def test_ranked_draft_passes_an_older_nonurgent_review_draft(self):
        waiting = self.save('review-ahead', event=2)['id']
        sid = self.card('ranked', importance='high')
        self.assertEqual(self.ranked(), sid)
        calls = []
        self.app.preparation_step(self.runner(calls))
        self.assertEqual(calls[0]['job_id'], self.prep(sid)[0])
        self.assertEqual(self.prep(waiting)[2], 'queued')

    def test_dashboard_page_read_opens_the_window_but_polls_do_not(self):
        handler = make_handler(self.app)
        with (patch.object(self.app, 'action', return_value={}),
              patch.object(self.app, 'talk_ready', return_value=False),
              patch('machine.web.handler.aside'), patch('machine.web.handler.desk.app', return_value=None)):
            for query, headers in [('?since=1', {}), ('?look=1', {'X-Status-Kept': '1'}), ('', {'X-Status-Kept': '1'})]:
                request = SimpleNamespace(headers=headers, output=lambda *a: None)
                handler.get_api_status(request, urlsplit('/api/status' + query))
                self.assertEqual(hasattr(self.app, 'ahead_open_until'), not query)

    def test_ask_keeps_drafts_queued_until_its_answer(self):
        self.card('ranked', importance='high')
        sid = self.ranked()
        self.assertIsNotNone(sid)
        calls = []

        def answer(*_, **_kw):
            self.app.preparation_step(self.runner(calls))
            self.assertEqual(calls, [])
            self.assertEqual(self.prep(sid)[2], 'queued')
            return {'answer': 'An answer'}

        with patch.object(self.app, 'search_ask', side_effect=answer):
            result = self.app.search_ask_action('search_ask', {'query': 'What changed?'}, owner_dashboard=True)
        self.assertEqual(result['answer'], 'An answer')
        self.app.preparation_step(self.runner(calls))
        self.assertEqual(calls[0]['job_id'], self.prep(sid)[0])
