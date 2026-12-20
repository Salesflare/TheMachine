"""A press on a to-do never fails behind background work: the review step (machine/app/review.py review_step), the
recurring step (recurring_app.py recurring_step) and the Intercom redraft (Store.redraft_intercom_emails) read what they
need outside a write transaction and take the write lock only briefly to write, so a snooze waits a moment, never past
its busy timeout. Like test_history_write_lock.py: every source is faked, and the slowness of a large, busy database is
simulated on the stepping thread's reads; each step's write transactions are timed with the service's own write timer
(machine/timing.py StoreConnection)."""
import contextlib
import datetime as dt
import importlib.util
import json
from pathlib import Path
import sqlite3
import sys
import tempfile
import threading
import time
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).parent))
from seams import patch_everywhere  # noqa: E402

spec = importlib.util.spec_from_file_location('assistant_background_lock', Path(__file__).parent.parent / 'assistant.py')
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
from machine import timing  # noqa: E402
from machine.app import review as app_review  # noqa: E402

NOW = '2026-11-06T09:00:00+00:00'
BUSY = 1.0  # the press's busy timeout here
STEP = 'stepping'  # the background step's thread


@contextlib.contextmanager
def busy_database(seconds, which=lambda sql: True, since=None, until=None):
    """Each SELECT on the stepping thread that `which` picks takes `seconds` more (a large database read from a busy
    disk), from the first statement that starts with `since` until one that starts with `until`. Yields (started: set at
    its first slow read; holds: how long each of its write transactions held the lock, from the service's write timer)."""
    execute, started, over, holds = timing.StoreConnection.execute, threading.Event(), [False], []
    begun = [since is None]

    def slow(self, sql, parameters=(), /):
        if threading.current_thread().name == STEP and not over[0]:
            begun[0] = begun[0] or sql.lstrip().startswith(since)
            if until and sql.lstrip().startswith(until):
                over[0] = True
            elif begun[0] and sql.lstrip().upper().startswith('SELECT') and which(sql):
                started.set()
                time.sleep(seconds)
        return execute(self, sql, parameters)

    def logged(message, *args):
        if message.startswith('slow database write') and args[1] == STEP:
            holds.append(args[2])

    with mock.patch.object(timing.StoreConnection, 'execute', slow), mock.patch.object(timing, 'SLOW_WRITE_SECONDS', 0.0), \
            mock.patch.object(timing, 'SLOW_WRITE_WINDOW', 0), mock.patch.object(timing, '_SLOW_WRITES', {}), \
            mock.patch.object(timing.LOG, 'warning', side_effect=logged):
        yield started, holds


class PressDuringStep:
    """The step on its own thread, slowed by busy_database; while it is well into its reads, a Snooze on a to-do."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup)
        self.store = a.Store(Path(tmp.name) / 'events.sqlite')
        self.store.BUSY_TIMEOUT = BUSY
        clock = patch_everywhere(a, 'now', return_value=NOW); clock.start(); self.addCleanup(clock.stop)
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'live', 'kind': 'gmail.message', 'occurred_at': NOW,
                                             'title': 'Quarterly numbers', 'body': 'Here are the numbers.', 'metadata': {}, 'deleted': False}])
        with self.store.connect() as db:
            self.event = db.execute("SELECT id FROM events WHERE source_id='live'").fetchone()[0]
        self.card = self.store.suggest('reply-sam', 'Reply to Sam', 'Answer about the numbers', [self.event])['id']

    def press_during(self, step, seconds, **slow):
        """(the press's error or None, the step's write transaction holds, what the step returned)"""
        error, got = None, []
        with busy_database(seconds, **slow) as (started, holds):
            worker = threading.Thread(target=lambda: got.append(step()), name=STEP)
            worker.start()
            self.assertTrue(started.wait(10))
            try:
                self.store.decide(self.card, 'snooze', '', 'snooze-1', 'dashboard')
            except sqlite3.OperationalError as failed:
                error = failed
            worker.join(30)
        self.assertFalse(worker.is_alive())
        return error, holds, got[0] if got else None

    def snoozed(self):
        with self.store.connect() as db:
            return db.execute('SELECT status FROM suggestions WHERE id=?', (self.card,)).fetchone()[0] == 'snoozed'


class Runner:
    def __init__(self):
        self.requests = []

    def __call__(self, request):
        self.requests.append(request)
        return {'status': 'admitted'}


class ReviewStep(PressDuringStep, unittest.TestCase):
    def setUp(self):
        super().setUp()
        self.app = object.__new__(a.App); self.app.store = self.store
        self.app.batch_review_on = lambda: False
        self.app.quick_first_review = lambda db: 0
        self.app.config = {'accounts': [{'id': 'work'}], 'review_worker': {'enabled': True, 'gap_seconds': 120, 'timeout_seconds': 1500, 'min_signals': 1}}

    def test_a_snooze_goes_through_while_the_review_step_decides(self):
        runner = Runner()
        # its reads from the look for a running review up to the new run's claim (INSERT INTO review_runs) each take a
        # while; the rest of the step reads as usual
        error, holds, result = self.press_during(lambda: self.app.review_step(runner), 0.15, since='SELECT * FROM review_runs WHERE status IN',
                                                 until='INSERT INTO review_runs')
        self.assertIsNone(error)
        self.assertTrue(self.snoozed())
        self.assertEqual(result, 'admitted')  # the run still claimed and started
        self.assertEqual([r['action'] for r in runner.requests], ['start'])
        self.assertLess(max(holds), BUSY)

    def test_a_run_claimed_meanwhile_is_left_alone(self):
        # another run was claimed between the step's reads and its claim: no second one
        claim = app_review.claim_run

        def claimed_first(db):
            with self.store.connect() as other:
                other.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at) VALUES('other','running',?,?)", (NOW, NOW))
            return claim(db)

        runner = Runner()
        with mock.patch.object(app_review, 'claim_run', claimed_first):
            self.assertIsNone(self.app.review_step(runner))
        self.assertEqual(runner.requests, [])
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute('SELECT run_id FROM review_runs')], ['other'])


class RecurringStep(PressDuringStep, unittest.TestCase):
    def setUp(self):
        super().setUp()
        self.app = object.__new__(a.App); self.app.store = self.store
        self.app.config = {'accounts': [{'id': 'work', 'boundary': 'work:acme.example'}], 'timezone': 'Europe/Brussels'}
        self.series = [self.app.action('card_new', {'text': f'Weekly report {n}', 'scope': 'work', 'repeat': 'weekly'}, owner_dashboard=True)['id']
                       for n in range(8)]
        self.store.decide(self.series[0], 'complete', '', 'done-0', 'dashboard')  # its series moves on to its next date

    def test_a_snooze_goes_through_while_the_recurring_step_looks(self):
        error, holds, result = self.press_during(self.app.recurring_step, 0.25)
        self.assertIsNone(error)
        self.assertTrue(self.snoozed())
        self.assertEqual(result, 0)  # nothing due today
        with self.store.connect() as db:
            moved = db.execute('SELECT current_id,next_due FROM recurring_series WHERE last_id=?', (self.series[0],)).fetchone()
        self.assertEqual((moved[0], bool(moved[1])), (None, True))  # the done one still moved on
        self.assertLess(max(holds, default=0), BUSY)


class IntercomRedraft(PressDuringStep, unittest.TestCase):
    ACCOUNT = {'id': 'intercom', 'service': 'intercom', 'credential': 'read', 'reply_credential': 'own', 'reply_admin_id': '42'}

    def setUp(self):
        super().setUp()
        self.store.accounts = [dict(self.ACCOUNT)]
        self.store.commit_page('intercom', {}, [{'account_id': 'intercom', 'source_id': '7', 'kind': 'intercom.conversation', 'occurred_at': NOW,
                                                 'title': 'Export question', 'body': 'How do I export?', 'metadata': {}, 'deleted': False}])
        with self.store.connect() as db:
            conversation = db.execute("SELECT id FROM events WHERE source_id='7'").fetchone()[0]
        self.emailed = self.store.suggest('answer-casey', 'Answer Casey', 'About the export', [conversation])['id']
        email = {'kind': 'email', 'label': 'Send email', 'to': ['casey@example.org'], 'subject': 'Export', 'body': 'Under Settings.',
                 'intercom_fallback': 'shared'}
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',next_action=? WHERE id=?", (json.dumps(email), self.emailed))
            db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES(?,?,?,'done',?,?)",
                       (self.emailed, 'd-1', 'job-1', NOW, NOW))

    def scan(self, sql):  # the look over every prepared to-do; the to-do's own read again under the lock is one row
        return 'json_group_array' in sql and 's.id=?' not in sql

    def test_a_snooze_goes_through_while_the_redraft_looks(self):
        error, holds, started = self.press_during(self.store.redraft_intercom_emails, 1.5, which=self.scan)
        self.assertIsNone(error)
        self.assertTrue(self.snoozed())
        self.assertEqual(started, [self.emailed])  # still drafted again
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM preparations WHERE suggestion_id=?', (self.emailed,)).fetchone()[0], 'queued')
        self.assertLess(max(holds), BUSY)


if __name__ == '__main__':
    unittest.main()
