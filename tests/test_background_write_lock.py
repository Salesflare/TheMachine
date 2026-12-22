"""A press on a to-do never fails behind background work: the review step (machine/app/review.py review_step), the
recurring step (machine/app/recurring.py recurring_step), the Intercom redraft (Store.redraft_intercom_emails), the preparation
step (machine/app/preparation.py preparation_step) and a task app's write pass (connectors/<app>.py write) read what
they need outside a write transaction and take the write lock only briefly to write, so a snooze waits a moment, never
past its busy timeout. Like test_history_write_lock.py: every source is faked, and the slowness of a large, busy database is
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
import types
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).parent))
from seams import patch_everywhere  # noqa: E402

spec = importlib.util.spec_from_file_location('assistant_background_lock', Path(__file__).parent.parent / 'assistant.py')
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
from connectors import google_tasks, todoist  # noqa: E402
from machine.search import embeddings  # noqa: E402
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


class PreparationStep(PressDuringStep, unittest.TestCase):
    def setUp(self):
        super().setUp()
        self.app = object.__new__(a.App); self.app.store = self.store
        self.app.config = {'accounts': []}
        self.other = self.store.suggest('send-deck', 'Send the deck', 'They asked for the deck', [self.event])['id']
        for sid in (self.card, self.other):
            self.store.decide(sid, 'accept', '', f'do-{sid}', 'dashboard')  # both queued to be prepared
        self.admitted = []  # what it admits; each run's own start (preparation_run_step) is not this step's
        self.app.preparation_run_step = lambda job, runner: self.admitted.append(job['suggestion_id'])

    def scan(self, sql):  # its looks over every preparation or to-do; a row read again by its id is one row
        return 'id=?' not in sql

    def statuses(self):
        with self.store.connect() as db:
            return {r[0]: r[1] for r in db.execute('SELECT suggestion_id,status FROM preparations')}

    def test_a_snooze_goes_through_while_the_preparation_step_admits(self):
        # the press lands once the step has read which runs to start: the snoozed one is not started after all
        error, holds, _ = self.press_during(lambda: self.app.preparation_step(Runner()), 0.4, which=self.scan,
                                            since="SELECT 1 FROM milestones WHERE name='first_ahead_started'")
        self.assertIsNone(error)
        self.assertTrue(self.snoozed())
        self.assertEqual(self.admitted, [self.other])
        self.assertEqual(self.statuses()[self.other], 'starting')
        self.assertNotEqual(self.statuses()[self.card], 'starting')
        self.assertLess(max(holds), BUSY)

    def test_never_more_runs_than_the_limit(self):
        self.app.config['preparation_concurrency'] = 1
        self.app.preparation_step(Runner())
        self.assertEqual(len(self.admitted), 1)
        self.assertEqual(list(self.statuses().values()).count('starting'), 1)


class Offline(Exception):
    category = 'network'


class TaskAppWrite(PressDuringStep, unittest.TestCase):
    """A task app's write pass (connectors/<app>.py write) plans with reads only; what it changes is one statement each.
    The app itself is offline here: the pass ends at its first call, after its reads."""

    def write(self, module):
        account = {**module.SETUP['account'], 'email': 'owner@example.org'}
        source = types.SimpleNamespace(config={'accounts': [account]}, account=account, call=mock.Mock(side_effect=Offline),
                                       helpers=types.SimpleNamespace(now=lambda: NOW, SourceError=Offline))
        try:
            return module.write(source, self.store, {'writes_since': ''}, {})
        except Offline:
            return 'offline'

    def copies(self):
        with self.store.connect() as db:
            return [r[0] for r in db.execute('SELECT suggestion_id FROM task_links')]

    def test_a_snooze_goes_through_while_todoist_plans(self):
        error, holds, _ = self.press_during(lambda: self.write(todoist), 0.4)
        self.assertIsNone(error)
        self.assertTrue(self.snoozed())
        self.assertEqual(self.copies(), [self.card])  # its copy still reserved
        self.assertLess(max(holds, default=0), BUSY)

    def test_a_snooze_goes_through_while_google_tasks_plans(self):
        error, holds, _ = self.press_during(lambda: self.write(google_tasks), 0.4)
        self.assertIsNone(error)
        self.assertTrue(self.snoozed())
        self.assertEqual(self.copies(), [self.card])
        self.assertLess(max(holds, default=0), BUSY)


class AnsweredElsewhere(PressDuringStep, unittest.TestCase):
    """The look for to-dos the owner answered themselves runs after every read that brought messages."""

    def setUp(self):
        super().setUp()
        chat = lambda n, at, mine: {'account_id': 'phone', 'source_id': f'w{n}', 'kind': 'whatsapp.message', 'occurred_at': at, 'title': 'Sam', 'deleted': False,
                                    'body': 'Yes, that works for me', 'metadata': {'chat_id': 'c1', 'message_id': str(n), 'from_me': mine}}
        self.store.commit_page('phone', {}, [chat(1, '2026-11-06T08:00:00+00:00', False)])
        with self.store.connect() as db:
            asked = db.execute("SELECT id FROM events WHERE source_id='w1'").fetchone()[0]
        self.reply = self.store.suggest('reply-chat', 'Answer Sam', 'Asked in a chat', [asked])['id']
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',next_action=? WHERE id=?",
                       (json.dumps({'kind': 'whatsapp', 'label': 'Send', 'account_id': 'phone', 'chat_id': 'c1', 'body': 'Yes.', 'revision': 'r1'}), self.reply))
        self.answer = lambda: self.store.commit_page('phone', {}, [chat(2, '2026-11-06T09:30:00+00:00', True)])

    def test_nothing_answered_takes_no_write_lock(self):
        error, holds, closed = self.press_during(self.store.answered_elsewhere, 0.3)
        self.assertIsNone(error)
        self.assertTrue(self.snoozed())
        self.assertEqual((closed, holds), ([], []))

    def test_a_to_do_closed_between_the_look_and_the_write_stays_as_the_owner_left_it(self):
        self.answer()
        look, looks = self.store._answered, []

        def then_rejected(db, only=None):
            found = look(db, only)
            if only is None:
                looks.append([row['id'] for row, _, _ in found])
                self.store.decide(self.reply, 'reject', '', 'reject-1', 'dashboard')
            return found
        with mock.patch.object(self.store, '_answered', then_rejected):
            self.assertEqual(self.store.answered_elsewhere(), [])
        self.assertEqual(looks, [[self.reply]])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM suggestions WHERE id=?', (self.reply,)).fetchone()[0], 'rejected')


class PassagePass(unittest.TestCase):
    """The embedding step's write takes the lock before it writes: waiting for it while another write holds it is not
    a hold (an implicit transaction kept a read open meanwhile, timed as one, up to the whole busy timeout)."""

    def test_its_wait_for_the_lock_is_not_a_hold(self):
        tmp = tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup)
        store = a.Store(Path(tmp.name) / 'events.sqlite')
        store.BUSY_TIMEOUT = BUSY
        got = []
        with busy_database(0, which=lambda sql: False) as (_, holds), store.connect() as other:
            other.execute('BEGIN IMMEDIATE')  # another step writing for a while
            worker = threading.Thread(target=lambda: got.append(embeddings.passage_pass(store.connect, {'model': 'local', 'dims': 256})), name=STEP)
            worker.start()
            time.sleep(0.6)
            other.commit()
            worker.join(10)
        self.assertEqual(got, [(0, False)])
        self.assertLess(max(holds, default=0), 0.3)


if __name__ == '__main__':
    unittest.main()
