"""A review's claim (Store.begin_analysis) chooses and reads its messages without the database's write lock and writes the
claim in one short step: on a large database the reading takes seconds, and presses and saves waited behind it. What
changed meanwhile is read again, and a stop at any point loses no message and claims none twice."""
import datetime as dt
import json
import os
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import machine.main as machine_main
import machine.store.review as store_review
from machine import timeutil
from machine.store.review import REVIEW_SESSION_PREFIX
from seams import flag_off  # noqa: E402


# These reviews end without a word on each message: review_who_next has its own tests (test_review_no_todo.py)
setUpModule, tearDownModule = flag_off('review_who_next')


class ClaimLock(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.store = machine_main.Store(Path(self.tmp.name) / 'events.sqlite')
        self.store.commit_page('work', {}, [self.event(n) for n in range(6)])

    def event(self, n, body='Text'):
        return {'account_id': 'work', 'source_id': str(n), 'kind': 'gmail.message', 'occurred_at': timeutil.now(), 'title': f'Mail {n}',
                'body': body, 'metadata': {'threadId': f't{n}'}, 'deleted': False}

    def begin(self, run='r1'):
        with self.store.connect() as db:
            db.execute("INSERT OR IGNORE INTO review_runs(run_id,status,started_at,updated_at) VALUES(?,'running',?,?)", (run, timeutil.now(), timeutil.now()))
        return self.store.begin_analysis(['work'], 120, REVIEW_SESSION_PREFIX + run, run)

    def finish(self, claim, run='r1'):
        return self.store.finish_analysis(claim['analysis_id'], 'Checked', REVIEW_SESSION_PREFIX + run, run)

    def ended(self, run='r1'):
        """What review_end leaves of a run that stopped: its claim, if it wrote one, to resume."""
        with self.store.connect() as db:
            db.execute("UPDATE review_runs SET status='error',finished_at=? WHERE run_id=?", (timeutil.now(), run))
            db.execute("UPDATE analyses SET status='retryable' WHERE owner_run=? AND status='running'", (run,))

    def rows(self, sql, *args):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute(sql, args)]

    def open_claims(self):
        return self.rows("SELECT id FROM analyses WHERE status IN ('running','retryable')")

    def untouched(self):
        self.assertEqual(self.rows('SELECT count(*),sum(analyzed_version),sum(deferrals) FROM events'), [(6, 0, 0)])

    def during(self, act, times=1):
        """act() while a claim's messages are read, the first `times` times."""
        real, left = self.store.review_claim, [times]

        def reading(rows):
            found = real(rows)
            if left[0]:
                left[0] -= 1
                act()
            return found
        return mock.patch.object(self.store, 'review_claim', reading)

    def lock_free(self):
        other = sqlite3.connect(self.store.path, timeout=0)
        try:
            other.execute('BEGIN IMMEDIATE')
        finally:
            other.close()

    def test_messages_are_read_while_others_can_write(self):
        with self.during(self.lock_free):
            claim = self.begin()
        self.assertEqual(claim['claimed'], 6)
        self.ended()
        with self.during(self.lock_free):  # resumed
            again = self.begin('r2')
        self.assertEqual((again['analysis_id'], again['claimed'], again['resumed']), (claim['analysis_id'], 6, True))

    def test_a_stop_while_reading_claims_nothing(self):
        def stop():
            raise SystemExit
        with self.during(stop), self.assertRaises(SystemExit):
            self.begin()
        self.assertEqual(self.open_claims(), [])
        self.untouched()
        claim = self.begin('r2')
        self.assertEqual(claim['claimed'], 6)
        self.finish(claim, 'r2')
        self.assertIsNone(self.begin('r3')['analysis_id'])  # each once, none left

    @unittest.skipUnless(hasattr(os, 'fork'), 'needs fork')
    def test_the_process_killed_at_each_step_loses_and_doubles_nothing(self):
        """Killed while reading, under the lock before the claim is written, right after the write but before it is
        committed, and right after the commit: the next review has all six, once."""
        real = store_review.encoded

        def before_the_write(db, *args):
            os._exit(9)

        def in_the_write(value):
            if isinstance(value, list) and value and isinstance(value[0], dict) and 'page' in value[0]:
                os._exit(9)  # the claim's own row is being written, its transaction open
            return real(value)
        steps = {'reading': lambda: self.during(lambda: os._exit(9)),
                 'locked': lambda: mock.patch.object(store_review.ReviewStore, 'claim_lock', staticmethod(before_the_write)),
                 'writing': lambda: mock.patch.object(store_review, 'encoded', in_the_write),
                 'written, not committed': lambda: mock.patch.object(self.store, 'review_result', lambda *a, **kw: os._exit(9))}
        for name, killed in steps.items():
            with self.subTest(name):
                child = os.fork()
                if not child:
                    try:
                        with killed():
                            self.begin('dead')
                    finally:
                        os._exit(1)  # never reached: the step kills it
                self.assertEqual(os.waitstatus_to_exitcode(os.waitpid(child, 0)[1]), 9)
                self.assertEqual(self.open_claims(), [])
                self.untouched()
        claim = self.begin('dead')  # committed, then the run is gone
        self.ended('dead')
        again = self.begin('r2')
        self.assertEqual((again['analysis_id'], again['claimed']), (claim['analysis_id'], 6))
        self.finish(again, 'r2')
        self.assertEqual(self.rows('SELECT count(*) FROM events WHERE analyzed_version=version'), [(6,)])
        self.assertEqual(self.rows("SELECT count(*) FROM analyses WHERE status='complete'"), [(1,)])

    def test_another_review_claims_first(self):
        first = []
        with self.during(lambda: first.append(self.store.begin_analysis(['work'], 120, 'other', None))):
            self.assertEqual(self.begin(), {'busy': True})
        self.assertEqual(first[0]['claimed'], 6)
        self.assertEqual(self.open_claims(), [(first[0]['analysis_id'],)])

    def test_a_message_changed_meanwhile_is_read_again(self):
        with self.during(lambda: self.store.commit_page('work', {}, [self.event(3, 'The new text')])):
            claim = self.begin()
        self.assertEqual(claim['claimed'], 6)
        self.assertIn('The new text', json.dumps(claim['events']))
        self.finish(claim)
        self.assertEqual(self.rows('SELECT count(*) FROM events WHERE analyzed_version<version'), [(0,)])

    def test_a_message_reviewed_or_removed_meanwhile_is_not_claimed(self):
        def aside():
            with self.store.connect() as db:
                db.execute("UPDATE events SET analyzed_version=version WHERE source_id='1'")  # the first pass set it aside
                db.execute("DELETE FROM events WHERE source_id='2'")  # left out by the owner
        with self.during(aside):
            claim = self.begin()
        self.assertEqual(claim['claimed'], 4)
        self.assertNotIn('Mail 2', json.dumps(claim['events']))

    def test_messages_that_keep_changing_are_claimed_all_the_same(self):
        count = [0]

        def change():
            count[0] += 1
            self.store.commit_page('work', {}, [self.event(3, f'Text {count[0]}')])
        with self.during(change, times=store_review.CLAIM_TRIES):  # the last try holds the lock, so nothing can change
            self.assertEqual(self.begin()['claimed'], 6)
        self.assertEqual(count[0], store_review.CLAIM_TRIES)
        self.assertEqual(len(self.open_claims()), 1)

    def test_a_stale_claim_is_let_go_and_its_messages_claimed_once(self):
        self.begin('old')
        with self.store.connect() as db:
            hours = (dt.datetime.fromisoformat(timeutil.now()) - dt.timedelta(hours=2)).isoformat()
            db.execute('UPDATE analyses SET started_at=?,owner_session=?', (hours, 'gone'))
        claim = self.store.begin_analysis(['work'], 120, 'someone', None)
        self.assertEqual(claim['claimed'], 6)
        self.assertEqual(self.rows('SELECT status,count(*) FROM analyses GROUP BY status ORDER BY status'), [('abandoned', 1), ('running', 1)])


if __name__ == '__main__':
    unittest.main()
