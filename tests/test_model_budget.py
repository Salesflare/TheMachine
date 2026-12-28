"""The usage budget for The Machine's own background turns (machine/models/budget.py and its checks in assistant.py): pausing at
the 5-hour and weekly budget, waiting out a usage limit until it resets, the first look going first, and background work
prefers a cheaper model. 2026-10-25: a new owner's onboarding spent their 5-hour ChatGPT window in 11 minutes and
then retried every few minutes. No Gateway, no model call, nothing is sent."""
import datetime as dt
import importlib.util
import json
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch
from seams import patch_everywhere  # noqa: E402

from machine import error_feed
from machine.models import budget as b
import models
from machine.app import model_pacing
from machine.app.prep_starts import owner_limit
from seams import patch_everywhere  # noqa: E402

spec = importlib.util.spec_from_file_location('budget_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)

NOW = 1_800_000_000
HOUR, DAY = 3600, 86400
VAGUE = {'status': 'error', 'error': 'runtime_error', 'error_phase': 'runtime', 'reason': 'unclassified'}  # no reason of its own


def usage(short=None, week=None, short_reset=NOW + 2 * HOUR, week_reset=NOW + 5 * DAY):
    windows = ([{'label': '5h', 'used': short, 'reset': short_reset}] if short is not None else []) + \
              ([{'label': 'Week', 'used': week, 'reset': week_reset}] if week is not None else [])
    return [{'provider': 'openai', 'name': 'ChatGPT', 'windows': windows}]


class Budget(unittest.TestCase):
    def test_the_5_hour_window_pauses_background_work_with_room_left_for_the_owner(self):
        self.assertIsNone(b.pause(usage(short=64), NOW))
        found = b.pause(usage(short=65), NOW)
        self.assertEqual((found['window'], found['until']), ('5h', NOW + 2 * HOUR))
        self.assertIsNone(b.pause(usage(short=80), NOW, first=True))  # the first look may go further
        self.assertEqual(b.pause(usage(short=85), NOW, first=True)['window'], '5h')
        self.assertIsNone(b.pause(usage(short=99, short_reset=NOW - 1), NOW))  # an old reading of a window that reset

    def test_the_week_is_paced_at_a_seventh_a_day_and_a_quiet_day_carries_over(self):
        # Day 3 of the week (2 days and a bit in): up to 3/7 = 42.9%
        reset = NOW + 4 * DAY + HOUR
        self.assertIsNone(b.pause(usage(week=42, week_reset=reset), NOW))
        found = b.pause(usage(week=43, week_reset=reset), NOW)
        self.assertEqual((found['window'], found['until']), ('week', reset - 4 * DAY))  # until the next day of the week
        self.assertIsNone(b.pause(usage(week=43, week_reset=reset), NOW, first=True))
        self.assertEqual(b.allowed_this_week(NOW + 10, NOW), b.WEEK_CAP)  # the last day: never past the cap
        self.assertEqual(b.pause(usage(week=95), NOW, first=True)['window'], 'week')

    def test_reviews_of_new_signals_go_on_until_the_week_cap(self):
        # 2026-10-27: day 2 of the week, 29% allowed, mostly spent by Codex: 109 new signals waited until the next day.
        reset = NOW + 5 * DAY + HOUR
        self.assertEqual(b.pause(usage(week=40, week_reset=reset), NOW)['threshold'], 29)  # heavier work keeps the day's share
        self.assertIsNone(b.pause(usage(week=89, week_reset=reset), NOW, signals=True))
        found = b.pause(usage(week=90, week_reset=reset), NOW, signals=True)
        self.assertEqual((found['window'], found['until'], found['threshold']), ('week', reset, b.WEEK_CAP))  # until the week resets
        found = b.pause(usage(short=65, week=10), NOW, signals=True)  # the 5-hour window still holds them
        self.assertEqual((found['window'], found['threshold']), ('5h', b.SHORT_PAUSE))

    def test_a_sign_in_without_usage_windows_is_never_paused(self):
        self.assertIsNone(b.pause(None, NOW))
        self.assertIsNone(b.pause([{'provider': 'openai', 'windows': []}], NOW))
        self.assertEqual(b.window_kind('168h'), 'week'); self.assertEqual(b.window_kind('5h'), 'short')

    def test_a_usage_limit_holds_until_the_reset_it_named_else_the_windows(self):
        self.assertEqual(b.limit_until(NOW + 600, None, NOW), NOW + 600)
        self.assertEqual(b.limit_until(None, usage(short=100, week=60), NOW), NOW + 2 * HOUR)
        self.assertEqual(b.limit_until(None, usage(short=40, week=100), NOW), NOW + 5 * DAY)
        self.assertEqual(b.limit_until(NOW + 30 * DAY, None, NOW), NOW + b.LIMIT_WAIT)  # not believed


class Runner:
    def __init__(self): self.requests = []
    def __call__(self, request): self.requests.append(request); return {'status': 'admitted'}


class Checks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = a.Store(Path(self.temp.name) / 'events.sqlite')
        self.app = object.__new__(a.App); self.app.store = self.store
        self.app.batch_review_on = lambda: False  # the agent turn (batched runs: test_review_batch_calls.py)
        self.app.config = {'accounts': [{'id': 'work', 'service': 'gmail'}], 'review_worker': {'enabled': True}}
        model = patch_everywhere(a, 'has_model', return_value=True); model.start(); self.addCleanup(model.stop)  # its check answered
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': f's{n}', 'kind': 'gmail.message', 'occurred_at': a.now(),
                                             'title': 'Question', 'body': 'Can you confirm?', 'metadata': {}, 'deleted': False} for n in range(3)])

    def test_reviews_wait_while_the_budget_is_spent_and_the_quick_look_may_go_further(self):
        self.app.model_usage = usage(short=70, short_reset=time.time() + HOUR)
        runner = Runner()
        self.assertEqual(self.app.review_step(runner), 'admitted')  # the quick first review is the first magic
        with self.store.connect() as db:
            db.execute("UPDATE review_runs SET status='ok',finished_at='2000-01-01T00:00:00+00:00'")
            db.execute("UPDATE events SET analyzed_version=0")
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': f'n{n}', 'kind': 'gmail.message', 'occurred_at': a.now(),
                                             'title': 'New', 'body': 'Hi', 'metadata': {}, 'deleted': False} for n in range(50)])
        runner = Runner()
        self.assertEqual(self.app.review_step(runner), 'admitted')  # the first review digs on, also at 70% (its own share: first_dig)
        with self.store.connect() as db:
            db.execute("UPDATE review_runs SET status='ok',finished_at='2000-01-01T00:00:00+00:00'")
            db.execute("INSERT INTO milestones(name,at,detail) VALUES('first_dig_done',?,'cards')", (a.now(),))
        runner = Runner()
        self.assertIsNone(self.app.review_step(runner))  # after it, a regular review waits at 70%
        self.assertEqual(runner.requests, [])
        self.app.model_usage = usage(short=30, short_reset=time.time() + HOUR)
        self.assertEqual(self.app.review_step(runner), 'admitted')

    def after_the_quick_look(self, new=50):
        self.app.model_usage = None
        self.assertEqual(self.app.review_step(Runner()), 'admitted')
        with self.store.connect() as db:
            db.execute("UPDATE review_runs SET status='ok',finished_at='2000-01-01T00:00:00+00:00'")
            db.execute("UPDATE events SET analyzed_version=0")
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': f'n{n}', 'kind': 'gmail.message', 'occurred_at': a.now(),
                                             'title': 'New', 'body': 'Hi', 'metadata': {}, 'deleted': False} for n in range(new)])

    def test_reviews_of_new_signals_are_not_held_by_the_days_share_but_heavier_work_is(self):
        self.after_the_quick_look()
        day_two = time.time() + 5 * DAY + HOUR  # 29% of the week allowed today
        self.app.model_usage = usage(short=10, week=40, short_reset=time.time() + HOUR, week_reset=day_two)
        self.assertEqual(self.app.review_step(Runner()), 'admitted')
        self.assertIsNone(self.app.review_paused)
        self.assertEqual(self.app.background_pause(job='preparation')['window'], 'week')  # drafts prepared ahead, the profile
        self.assertTrue(self.app.history_paced())  # a board's look through the history
        self.assertEqual(self.app.backfill_text('r1'), '')
        with self.store.connect() as db:
            rows = db.execute('SELECT win,threshold,jobs FROM pacing_starts').fetchall()
        self.assertEqual([tuple(r) for r in rows], [('week', 29, 1)])  # machine/upkeep/pacing.py still counts the work that waited
        with self.store.connect() as db:
            db.execute("UPDATE review_runs SET status='ok',finished_at='2000-01-01T00:00:00+00:00'")
        self.assertEqual(self.app.review_step(Runner()), 'admitted')
        with self.store.connect() as db:  # a review that went meanwhile doesn't end that stretch
            self.assertEqual(db.execute('SELECT count(*),max(ended_at) FROM pacing_starts').fetchone()[:], (1, None))
        self.app.model_usage = usage(short=10, week=90, short_reset=time.time() + HOUR, week_reset=day_two)
        with self.store.connect() as db:
            db.execute("UPDATE review_runs SET status='ok',finished_at='2000-01-01T00:00:00+00:00'")
        self.assertIsNone(self.app.review_step(Runner()))  # at the week's cap they wait too
        self.assertEqual((self.app.review_paused['window'], self.app.review_paused['until']), ('week', day_two))

    def test_reviews_that_wait_say_so_on_the_dashboard_and_review_now_starts_one(self):
        self.after_the_quick_look(new=5)  # a small batch: it would wait for more, or an hour
        self.app.config['openclaw_config'] = str(Path(self.temp.name) / 'openclaw.json')
        Path(self.app.config['openclaw_config']).write_text(json.dumps({'agents': {'defaults': {'model': 'openai/gpt-6.1-sol'}}}))
        reset = int(time.time()) + HOUR
        self.app.model_usage = usage(short=70, short_reset=reset)
        self.assertIsNone(self.app.review_step(Runner()))
        self.assertEqual(self.app.review_pause(), {'window': '5h', 'until': reset, 'name': 'ChatGPT'})
        self.assertIsNone(self.app.model_pause())  # not a usage limit: the limit banner stays away
        with self.assertRaises(ValueError):
            self.app.action('review_now', {})  # the owner's, on the dashboard
        self.assertEqual(self.app.action('review_now', {}, owner_dashboard=True), {'asked': True})
        self.assertIsNone(self.app.review_pause())
        runner = Runner()
        self.assertEqual(self.app.review_step(runner), 'admitted')
        self.assertEqual(runner.requests[0]['kind'], 'review')
        self.assertEqual(self.app.review_asked, 0)  # once
        with self.store.connect() as db:
            db.execute("UPDATE review_runs SET status='ok',finished_at='2000-01-01T00:00:00+00:00'")
            db.execute("UPDATE events SET analyzed_version=0")
        self.app.model_usage = usage(short=100, short_reset=reset)  # a full window holds even Review now
        self.app.action('review_now', {}, owner_dashboard=True)
        self.assertIsNone(self.app.review_step(Runner()))
        self.assertIsNone(self.app.review_pause())
        self.assertEqual(self.app.model_pause()['window'], '5h')

    def test_a_usage_limit_a_run_hit_holds_everything_until_it_resets(self):
        # Pressed before the limit was heard: a press after it is tried at once (pressed_at_limit, test_limit_wait_ends_early.py)
        sid = self.store.suggest('task', 'Reply to Sam', 'I can draft it.', [1])['id']
        self.store.decide(sid, 'accept', '', 'click', 'dashboard')
        until = int(time.time()) + 2 * HOUR
        self.assertEqual(self.app.note_usage_limit({'status': 'error', 'error': 'usage_limited', 'retry_at': until}), until)
        self.assertEqual(self.app.background_pause(owner=True), {'window': 'limit', 'until': until, 'limited': True})
        self.assertIsNone(self.app.review_step(Runner()))
        self.app.config['openclaw_config'] = str(Path(self.temp.name) / 'openclaw.json')
        Path(self.app.config['openclaw_config']).write_text(json.dumps({'agents': {'defaults': {'model': 'openai/gpt-6.1-sol'}}}))
        self.assertEqual(self.app.model_pause(), {'window': 'limit', 'until': until, 'name': 'ChatGPT'})
        # The card the owner accepted waits too, in its place, and starts once the limit lifts
        calls = []
        self.app.preparation_step(lambda r: calls.append(r) or {'status': 'admitted'})
        self.assertEqual(calls, [])
        self.app.usage_limit = None
        self.app.preparation_step(lambda r: calls.append(r) or {'status': 'admitted'})
        self.assertEqual([c['action'] for c in calls], ['start'])

    def test_a_preparation_that_hits_the_usage_limit_waits_for_the_reset_without_using_its_retry(self):
        sid = self.store.suggest('task', 'Reply to Sam', 'I can draft it.', [1])['id']
        self.store.decide(sid, 'accept', '', 'click', 'dashboard')
        self.app.preparation_step(lambda r: {'status': 'admitted'})
        self.app.usage_limit = {'until': int(time.time()) + HOUR, 'at': int(time.time())}
        self.app.preparation_step(lambda r: {'status': 'error', 'error': 'usage_limited'})
        with self.store.connect() as db:
            row = dict(db.execute('SELECT status,error,auto_retries,retry_at FROM preparations WHERE suggestion_id=?', (sid,)).fetchone())
        self.assertEqual((row['status'], row['error'], row['auto_retries']), ('queued', 'usage_limited', 0))
        self.assertGreater(row['retry_at'], a.now())

    def rate_limited_run(self, status, failure=None):
        """A to-do's run that ends rate limited right after a start (no usage read yet), with `status` as the Gateway's
        usage reading: its preparation row, and how often the usage was read."""
        path = Path(self.temp.name) / 'openclaw.json'
        path.write_text(json.dumps({'agents': {'defaults': {'model': 'openai/gpt-6.2-sol'}}}))
        self.app.config['openclaw_config'] = str(path)
        sid = self.store.suggest('task', 'Reply to Sam', 'I can draft it.', [1])['id']
        self.store.decide(sid, 'accept', '', 'click', 'dashboard')
        read = []
        def gateway(command, input=None, **_):
            receipt = {'status': 'admitted'} if json.loads(input)['action'] == 'start' else dict(failure or {'status': 'error', 'error': 'rate_limited', 'error_phase': 'model'})
            return type('R', (), {'returncode': 0, 'stdout': json.dumps(receipt)})()
        with patch.object(model_pacing, 'usage_status', lambda config: read.append(1) or status), patch.object(a.subprocess, 'run', side_effect=gateway):
            self.app.preparation_step(self.app.preparation_gateway)
            self.app.preparation_step(self.app.preparation_gateway)
        with self.store.connect() as db:
            row = dict(db.execute('SELECT status,error,auto_retries,retry_at FROM preparations WHERE suggestion_id=?', (sid,)).fetchone())
            error_feed.ensure(db)
            row['reported'] = [tuple(r) for r in db.execute("SELECT kind,message FROM error_feed WHERE source='job'")]
        return row, len(read)

    def usage_reply(self, week, reset):
        return {'providers': [{'provider': 'openai', 'displayName': 'ChatGPT', 'windows': [
            {'label': '5h', 'usedPercent': 39, 'resetAt': (reset - DAY) * 1000}, {'label': 'Week', 'usedPercent': week, 'resetAt': reset * 1000}]}]}

    def test_a_rate_limited_run_with_the_plan_full_waits_for_its_reset_also_right_after_a_start(self):
        reset = int(time.time()) + 2 * DAY
        row, read = self.rate_limited_run(self.usage_reply(100, reset))
        self.assertEqual((row['status'], row['error'], row['auto_retries']), ('queued', 'usage_limited', 0))
        self.assertEqual(row['retry_at'], dt.datetime.fromtimestamp(reset, dt.timezone.utc).isoformat())
        self.assertEqual((read, row['reported']), (1, []))
        self.assertEqual(self.app.model_pause(), {'window': 'limit', 'until': reset, 'name': 'ChatGPT'})

    def test_a_generic_failure_with_the_plan_full_waits_for_its_reset_and_keeps_its_retry(self):
        """A new owner's first preparations failed with no reason of their own while the plan read full: each spent its
        one automatic retry, and a run cut off minutes later left a to-do stuck on Try again."""
        row, _ = self.rate_limited_run(self.usage_reply(100, int(time.time()) + 2 * DAY), VAGUE)
        self.assertEqual((row['status'], row['error'], row['auto_retries'], row['reported']), ('queued', 'usage_limited', 0, []))

    def test_a_generic_failure_read_as_the_limit_no_longer_says_unclassified(self):
        receipt = dict(VAGUE)
        with patch.object(self.app, 'plan_full', lambda: True):
            self.app.note_usage_limit(receipt)
        self.assertEqual(receipt, {'status': 'error', 'error': 'usage_limited', 'error_phase': 'runtime'})

    def test_a_generic_failure_with_room_in_the_plan_is_tried_again_as_before(self):
        row, _ = self.rate_limited_run(self.usage_reply(60, int(time.time()) + 2 * DAY), VAGUE)
        self.assertEqual((row['status'], row['error'], row['auto_retries']), ('queued', 'ai_run_failed', 1))
        self.assertEqual(row['reported'], [('runtime_error.unclassified', 'runtime retry')])

    def test_a_failure_with_its_own_reason_is_never_taken_for_the_limit(self):
        row, _ = self.rate_limited_run(self.usage_reply(100, int(time.time()) + 2 * DAY),
                                       {'status': 'error', 'error': 'runtime_error', 'error_phase': 'runtime', 'reason': 'auth_failed'})
        self.assertEqual((row['status'], row['error'], row['auto_retries']), ('queued', 'ai_run_failed', 1))

    def retried(self, status):
        row, _ = self.rate_limited_run(status)
        self.assertEqual((row['status'], row['error'], row['auto_retries']), ('queued', 'ai_run_failed', 1))
        self.assertEqual(row['reported'], [('rate_limited', 'model retry')])
        self.assertIsNone(getattr(self.app, 'usage_limit', None))

    def test_a_rate_limited_run_with_room_in_the_plan_is_tried_again_as_before(self):
        self.retried(self.usage_reply(60, int(time.time()) + 2 * DAY))

    def test_a_rate_limited_run_without_a_usage_reading_is_tried_again_as_before(self):
        self.retried(None)

    def test_an_api_key_whose_check_hit_the_providers_limit_pauses_and_offers_included_ai(self):
        # 2026-12-06: a new owner's free-tier API key refused every turn (429). With no usage windows to read, each
        # review was a "model retry" a few minutes later, and nothing on the dashboard said why or offered Included AI.
        self.app.config['manage_url'] = 'https://app.example/account'
        check = {'model': 'google/gemini-test', 'ok': False, 'limit': 'limit', 'error': 'needs a short break', 'failed': 4}
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at,detail) VALUES('model_check',?,?)", (a.now(), json.dumps(check)))
        with patch.object(model_pacing, 'main_model', lambda *x: 'google/gemini-test'), \
                patch.object(model_pacing, 'openclaw_model', lambda config: 'google/gemini-test'), \
                patch.object(model_pacing, 'usage_status', lambda config: None):  # an API key: no usage windows
            receipt = {'status': 'error', 'error': 'rate_limited'}
            until = self.app.note_usage_limit(receipt)
            self.assertEqual(receipt['error'], 'usage_limited')
            self.assertAlmostEqual(until, time.time() + b.LIMIT_WAIT, delta=5)
            self.assertTrue(self.app.background_pause()['limited'])  # every background turn waits for it
            self.assertEqual(self.app.model_pause(), {'window': 'limit', 'until': None, 'name': None, 'standin': True})
            # a check of another model, or one that passed, keeps a rate limit a hiccup, tried again as before
            self.app.usage_limit = None
            for other in ({**check, 'model': 'google/other'}, {**check, 'ok': True}, {k: v for k, v in check.items() if k != 'limit'}):
                with self.store.connect() as db:
                    db.execute("UPDATE milestones SET detail=? WHERE name='model_check'", (json.dumps(other),))
                receipt = {'status': 'error', 'error': 'rate_limited'}
                self.assertIsNone(self.app.note_usage_limit(receipt))
                self.assertEqual(receipt['error'], 'rate_limited')

    def test_a_free_tier_key_at_its_limit_says_so_and_offers_no_stand_in_until_a_reset(self):
        # Waiting never gives a free-tier key room: the banner offers no stand-in "until it resets", Needs you says what helps
        self.app.config['manage_url'] = 'https://app.example/account'
        check = {'model': 'google/gemini-test', 'ok': False, 'limit': 'limit', 'free_tier': True, 'error': 'needs a short break', 'failed': 4}
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at,detail) VALUES('model_check',?,?)", (a.now(), json.dumps(check)))
        with patch.object(model_pacing, 'main_model', lambda *x: 'google/gemini-test'), \
                patch.object(model_pacing, 'openclaw_model', lambda config: 'google/gemini-test'), \
                patch.object(model_pacing, 'usage_status', lambda config: None):
            self.assertTrue(self.app.note_usage_limit({'status': 'error', 'error': 'rate_limited'}))
            self.assertEqual(self.app.model_pause(), {'window': 'limit', 'until': None, 'name': None, 'free_tier': True})

    def test_the_plan_is_read_at_most_once_a_minute_and_not_while_a_fallback_carries_the_work(self):
        read, reset = [], int(time.time()) + 2 * DAY
        with patch.object(model_pacing, 'usage_status', lambda config: read.append(1) or self.usage_reply(100, reset)):
            for _ in range(3):
                self.app.note_usage_limit({'status': 'error', 'error': 'rate_limited'})
            self.assertEqual(len(read), 1)
            self.app.usage_limit = None
            with patch.object(self.app, 'fallback_covers', lambda: 'other/model'):
                receipt = {'status': 'error', 'error': 'rate_limited'}
                self.assertIsNone(self.app.note_usage_limit(receipt))
        self.assertEqual((receipt['error'], self.app.usage_limit), ('rate_limited', None))

    def test_drafts_prepared_ahead_go_one_per_tick_after_the_first(self):
        made = [self.app.action('suggest', {'dedupe_key': f'k{n}', 'title': f'Reply {n}', 'body': 'I can draft it.', 'event_ids': [1],
                                            'when': 'now', 'prepare_ahead': True})['id'] for n in range(3)]
        calls = []
        self.app.preparation_step(lambda r: calls.append(r) or {'status': 'admitted'})
        self.assertEqual(len(calls), 1)  # the first magic: one draft at once
        self.assertTrue(calls[0]['background'])
        calls.clear()
        self.app.preparation_step(lambda r: calls.append(r) or {'status': 'pending'})
        self.assertNotIn('start', [c['action'] for c in calls])  # the others wait for the first card to be shown
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at) VALUES('first_card_shown',?)", (a.now(),))
        for _ in range(2):  # then one per tick (a few seconds), not one per BACKGROUND_GAP_SECONDS
            calls.clear()
            self.app.preparation_step(lambda r: calls.append(r) or {'status': 'admitted' if r['action'] == 'start' else 'pending'})
            self.assertEqual([c['action'] for c in calls].count('start'), 1)
        self.assertEqual(len(made), 3)

    def test_a_draft_prepared_ahead_starts_at_once_after_a_review_started(self):
        # 2026-10-29: a review started, made a to-do prepared ahead two minutes later, and that to-do showed "I'll start
        # shortly." for 8 minutes while nothing else ran: the review's start had used the background gap.
        with self.store.connect() as db:
            for name in ('first_card_shown', 'first_ahead_started'):
                db.execute("INSERT INTO milestones(name,at) VALUES(?,?)", (name, a.now()))
        self.app.background_started()  # the review that made the to-do just went
        sid = self.app.action('suggest', {'dedupe_key': 'k', 'title': 'Reply to Sam', 'body': 'I can draft it.', 'event_ids': [1],
                                          'when': 'now', 'prepare_ahead': True})['id']
        calls = []
        self.app.preparation_step(lambda r: calls.append(r) or {'status': 'admitted'})
        self.assertEqual([c['action'] for c in calls], ['start'])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()[0], 'running')
        self.assertFalse(self.app.background_spaced())  # profile, voices and other unseen turns still space behind it

    def hold(self, sid):
        with self.store.connect() as db:
            card = dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())
            self.store.card_views(db, [card])
        return card.get('preparation_hold')

    def test_a_queued_to_do_says_why_it_waits_and_until_when(self):
        accepted, room = [], owner_limit(3)  # what the owner asked for may go some over the limit
        for n in range(room + 1):
            sid = self.store.suggest(f'task{n}', f'Reply {n}', 'I can draft it.', [1])['id']
            self.store.decide(sid, 'accept', '', f'click{n}', 'dashboard')
            accepted.append(sid)
        self.app.config['preparation_concurrency'] = 3
        self.app.preparation_step(lambda r: {'status': 'admitted' if r['action'] == 'start' else 'pending'})
        self.assertEqual([self.hold(s) for s in accepted[:room]], [None] * room)  # running
        self.assertEqual(self.hold(accepted[room]), {'why': 'busy'})  # every slot taken: starts when one finishes
        # A usage limit: it waits for the reset and says when
        until = int(time.time()) + HOUR
        self.app.usage_limit = {'until': until, 'at': int(time.time())}
        self.app.preparation_step(lambda r: {'status': 'pending'})
        self.assertEqual(self.hold(accepted[room]), {'why': 'limit', 'until': until})
        # A slot free and no limit: no reason, it starts on this tick
        self.app.usage_limit = None
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='done' WHERE suggestion_id=?", (accepted[0],))
            db.execute("UPDATE preparation_runs SET finished_at=? WHERE suggestion_id=?", (a.now(), accepted[0]))
        calls = []
        self.app.preparation_step(lambda r: calls.append(r) or {'status': 'admitted' if r['action'] == 'start' else 'pending'})
        with self.store.connect() as db:
            job_id = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (accepted[room],)).fetchone()[0]
        self.assertEqual([c['job_id'] for c in calls if c['action'] == 'start'], [job_id])
        self.assertIsNone(self.hold(accepted[room]))

    def test_a_draft_prepared_ahead_held_by_the_budget_says_so(self):
        with self.store.connect() as db:
            for name in ('first_card_shown', 'first_ahead_started'):
                db.execute("INSERT INTO milestones(name,at) VALUES(?,?)", (name, a.now()))
        reset = int(time.time()) + 2 * HOUR
        self.app.model_usage = usage(short=70, short_reset=reset)
        sid = self.app.action('suggest', {'dedupe_key': 'k', 'title': 'Reply to Sam', 'body': 'I can draft it.', 'event_ids': [1],
                                          'when': 'now', 'prepare_ahead': True})['id']
        calls = []
        self.app.preparation_step(lambda r: calls.append(r) or {'status': 'admitted'})
        self.assertEqual(calls, [])
        self.assertEqual(self.hold(sid), {'why': 'budget', 'until': reset})

    def test_background_turns_prefer_sol_when_allowed(self):
        path = Path(self.temp.name) / 'openclaw.json'
        self.app.config['openclaw_config'] = str(path)
        path.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': 'openai/gpt-6-astra'}}}}))
        self.assertEqual(a.background_model(self.app.config), ('openai', 'gpt-6.1-sol'))
        path.write_text(json.dumps({'agents': {'defaults': {'model': 'openai/gpt-6-astra', 'models': {'openai/gpt-6-astra': {}}}}}))
        self.assertIsNone(a.background_model(self.app.config))  # the allowlist has no cheaper alternative
        self.assertIsNone(self.app.background_pause(signals=True))
        self.assertIsNone(self.app.background_pause(owner=True))
        path.write_text(json.dumps({'agents': {'defaults': {'model': 'openai/gpt-6.1-sol'}}}))
        self.assertIsNone(a.background_model(self.app.config))
        path.write_text(json.dumps({'agents': {'defaults': {'model': 'openai/gpt-6-astra'}}}))
        sent = []
        def run(command, input=None, **kw):
            sent.append(json.loads(input))
            return type('R', (), {'returncode': 0, 'stdout': json.dumps({'status': 'error', 'error': 'usage_limited', 'retry_at': int(time.time()) + 900})})()
        with patch.object(a.subprocess, 'run', side_effect=run):
            self.app.preparation_gateway({'kind': 'review', 'action': 'start', 'job_id': 'a' * 32, 'message': 'x'})
            self.app.preparation_gateway({'kind': 'preparation', 'action': 'start', 'job_id': 'b' * 32, 'message': 'x'})
        self.assertEqual((sent[0]['provider'], sent[0]['model']), ('openai', 'gpt-6.1-sol'))
        self.assertNotIn('model', sent[1])  # a card the owner asked for runs on their own model
        self.assertTrue(self.app.background_pause(owner=True)['limited'])

    def test_astra_only_allowlist_admits_a_review_and_a_background_preparation_on_either_signin(self):
        main = 'openai/gpt-6-astra'
        path = Path(self.temp.name) / 'openclaw.json'
        self.app.config['openclaw_config'] = str(path)
        for i, mode in enumerate(('oauth', 'api_key')):
            with self.subTest(mode=mode):
                path.write_text(json.dumps({'agents': {'defaults': {'model': main, 'models': {main: {}}}},
                                            'auth': {'profiles': {'openai:default': {'provider': 'openai', 'mode': mode}}}}))
                sent = []

                def run(command, input=None, **kw):
                    sent.append(json.loads(input))
                    return type('R', (), {'returncode': 0, 'stdout': json.dumps({'status': 'admitted'})})()

                with patch.object(a.subprocess, 'run', side_effect=run):
                    self.assertEqual(self.app.review_step(), 'admitted')
                    self.assertIsNone(self.app.background_pause())
                    self.app.preparation_gateway({'kind': 'preparation', 'action': 'start', 'job_id': str(i) * 32,
                                                  'message': 'x', 'background': True})
                self.assertEqual([s['kind'] for s in sent], ['review', 'preparation'])
                self.assertTrue(all('model' not in s and 'provider' not in s for s in sent))
                with self.store.connect() as db:
                    db.execute("DELETE FROM review_runs")

    def test_background_work_on_the_chatgpt_sign_in_runs_on_gpt_61_sol_while_62_is_uncached(self):
        path = Path(self.temp.name) / 'openclaw.json'
        self.app.config['openclaw_config'] = str(path)
        allowed = {'openai/gpt-6-astra': {}, 'openai/gpt-6.1-sol': {}, 'openai/gpt-6.2-sol': {}}  # as hosted Machines list them
        path.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': 'openai/gpt-6.2-sol'}, 'models': allowed}}}))
        sent = []

        def run(command, input=None, **kw):
            sent.append(json.loads(input))
            return type('R', (), {'returncode': 0, 'stdout': json.dumps({'status': 'admitted'})})()
        with patch.object(a.subprocess, 'run', side_effect=run):
            for i, (kind, extra) in enumerate((('review', {}), ('profile', {}), ('preparation', {'background': True}),
                                               ('routine', {'background': True}), ('preparation', {}))):
                self.app.preparation_gateway({'kind': kind, 'action': 'start', 'job_id': str(i) * 32, 'message': 'x', **extra})
        self.assertEqual([(s.get('provider'), s.get('model')) for s in sent], [('openai', 'gpt-6.1-sol')] * 4 + [(None, None)])
        self.assertEqual(a.background_model(self.app.config), ('openai', 'gpt-6.1-sol'))
        path.write_text(json.dumps({'agents': {'defaults': {'model': 'openai/gpt-6-astra', 'models': allowed}}}))
        self.assertEqual(a.background_model(self.app.config), ('openai', 'gpt-6.1-sol'))
        path.write_text(json.dumps({'agents': {'defaults': {'model': 'salesflare-openai/gpt-6.2-sol'}}}))
        self.assertIsNone(a.background_model(self.app.config))  # another route's 6.2 stays
        # The owner's own map: drafts prepared ahead on the model it names, every other kind as before
        self.app.config['job_models'] = {'drafts': 'openai/gpt-6.2-sol'}
        path.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': 'openai/gpt-6.2-sol'}, 'models': allowed}}}))
        sent.clear()
        with patch.object(a.subprocess, 'run', side_effect=run):
            for i, (kind, extra) in enumerate((('review', {}), ('preparation', {'background': True}), ('routine', {'background': True}))):
                self.app.preparation_gateway({'kind': kind, 'action': 'start', 'job_id': str(i + 5) * 32, 'message': 'x', **extra})
        self.assertEqual([(s.get('provider'), s.get('model')) for s in sent],
                         [('openai', 'gpt-6.1-sol'), ('openai', 'gpt-6.2-sol'), ('openai', 'gpt-6.1-sol')])
        del self.app.config['job_models']
        # Included AI (the account's, provider `included`): drafts on GPT-6.1 Terra, everything else on the main model, GPT-6 Luna
        path.write_text(json.dumps({'agents': {'defaults': {'model': 'included/gpt-6-luna',
                                                            'models': {'included/gpt-6-luna': {}, 'included/gpt-6.1-terra': {}}}}}))
        sent.clear()
        with patch.object(a.subprocess, 'run', side_effect=run):
            for i, (kind, extra) in enumerate((('review', {}), ('preparation', {'background': True}), ('routine', {'background': True}),
                                               ('preparation', {}))):
                self.app.preparation_gateway({'kind': kind, 'action': 'start', 'job_id': chr(97 + i) * 32, 'message': 'x', **extra})
        self.assertEqual([(s.get('provider'), s.get('model')) for s in sent], [(None, None), ('included', 'gpt-6.1-terra'), (None, None), (None, None)])
        with patch.object(models, 'GPT_62_UNCACHED', False):  # what the daily probe's "fixed" asks to change
            path.write_text(json.dumps({'agents': {'defaults': {'model': 'openai/gpt-6.2-sol', 'models': allowed}}}))
            self.assertIsNone(a.background_model(self.app.config))
            path.write_text(json.dumps({'agents': {'defaults': {'model': 'openai/gpt-6-astra', 'models': allowed}}}))
            self.assertEqual(a.background_model(self.app.config), ('openai', 'gpt-6.2-sol'))


class ProviderIsolation(unittest.TestCase):
    def test_unused_full_provider_does_not_hold_selected_openai(self):
        usage = [{'provider': 'anthropic', 'windows': [{'label': '5h', 'used': 100, 'reset': NOW + 3600}]},
                 {'provider': 'openai-codex', 'windows': [{'label': '5h', 'used': 10, 'reset': NOW + 3600}]}]
        self.assertIsNone(b.pause(b.for_model(usage, 'openai/gpt-6.1-sol'), NOW))
        self.assertTrue(b.pause(b.for_model(usage, 'claude-cli/opus'), NOW))
        self.assertEqual(b.for_model(usage, None), usage)
        # A provider name we don't map (or no usage reported for the selected one) never turns pacing off
        self.assertEqual(b.for_model(usage, 'google-gemini-cli/gemini-3-pro'), usage)

    def test_app_checks_only_the_current_provider_and_releases_a_previous_provider_hold(self):
        app = object.__new__(a.App); app.config = {}; app.model_usage = [
            {'provider': 'anthropic', 'windows': [{'label': '5h', 'used': 100, 'reset': time.time()+3600}]},
            {'provider': 'openai-codex', 'windows': [{'label': '5h', 'used': 10, 'reset': time.time()+3600}]}]
        app.usage_limit = {'provider': 'anthropic', 'until': time.time()+3600}
        with patch_everywhere(a, 'openclaw_model', return_value='openai/gpt-6.1-sol'):
            self.assertIsNone(app.background_pause(owner=True))
            self.assertIsNone(app.model_pause())
            self.assertIsNone(app.background_pause(signals=True))
        with patch_everywhere(a, 'openclaw_model', return_value='claude-cli/opus'):
            self.assertTrue(app.background_pause(owner=True)['limited'])

    def test_the_first_looks_next_batch_reads_the_usage_unless_it_was_just_read(self):
        """The usage the batch that just ended used decides the next one: read again unless under USAGE_FRESH seconds old,
        so the first look's 60% stop and 85% pause see it. A failed reading keeps the last one."""
        app = object.__new__(a.App); app.config = {}
        reads = []
        reply = {'providers': [{'provider': 'openai-codex', 'windows': [{'label': '5h', 'usedPercent': 90}]}]}

        def read():
            reads.append(1)
            app.model_usage_read_at = time.monotonic()
            return reply
        app.read_model_usage = read
        self.assertEqual(app.fresh_usage(), reply)  # never read yet
        self.assertIsNone(app.fresh_usage())  # just read: not again
        app.model_usage_read_at = time.monotonic() - model_pacing.USAGE_FRESH - 1
        self.assertEqual(app.fresh_usage(), reply)
        self.assertEqual(len(reads), 2)
        app.model_usage_read_at = -1e9
        app.read_model_usage = lambda: (_ for _ in ()).throw(OSError())
        self.assertIsNone(app.fresh_usage())
        with patch.object(model_pacing, 'usage_status', return_value=None):  # the real reader stamps only a reading
            del app.read_model_usage
            app.model_usage_read_at = -1e9
            self.assertIsNone(app.fresh_usage())
            self.assertEqual(app.model_usage_read_at, -1e9)

    def test_included_ai_is_never_held_by_a_full_sign_in_still_connected(self):
        """Switched to Included AI after the ChatGPT plan's limit: the plan's full 5-hour window (OpenClaw still reports
        it) holds nothing, and the limit the ChatGPT run hit doesn't either. Back on ChatGPT, both hold again."""
        full = [{'provider': 'openai-codex', 'windows': [{'label': '5h', 'used': 100, 'reset': time.time() + 3600}]}]
        self.assertEqual(b.for_model(full, 'included/gpt-6-luna'), [])
        self.assertEqual(b.for_model(full, 'other-provider/model'), full)  # an unknown provider still keeps all of it
        app = object.__new__(a.App); app.config = {}; app.model_usage = full
        app.usage_limit = {'provider': 'openai', 'until': time.time() + 3600}
        app.plan_read_at = time.monotonic()
        app.pacing = None
        with patch_everywhere(a, 'openclaw_model', return_value='included/gpt-6-luna'), patch.object(app, 'fallback_covers', return_value=None):
            self.assertIsNone(app.background_pause(owner=True))
            self.assertIsNone(app.background_pause(first=True))
            self.assertIsNone(app.model_pause())
            self.assertFalse(app.plan_full())
            receipt = {'status': 'error', 'error': 'rate_limited'}  # Included AI's own per-minute limit stays what it is
            self.assertIsNone(app.note_usage_limit(receipt))
            self.assertEqual(receipt['error'], 'rate_limited')
        with patch_everywhere(a, 'openclaw_model', return_value='openai/gpt-6-astra'), patch.object(app, 'fallback_covers', return_value=None):
            self.assertTrue(app.background_pause(owner=True)['limited'])


if __name__ == '__main__':
    unittest.main()
