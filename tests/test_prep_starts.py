"""Starts go side by side, a press is looked at right away, and a start that timed out is sent again at once
(machine/app/prep_starts.py)."""
from pathlib import Path
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

from machine.learning import corrections
from machine.app import prep_starts
import machine.main as machine_main
from machine import timeutil

TIMEOUT = {'status': 'unavailable', 'reason': 'timeout'}


class Starts(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                             'title': 'Evidence', 'body': 'Actual evidence', 'metadata': {}, 'deleted': False}])
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config, self.app.stop = self.store, {'accounts': []}, threading.Event()
        self.app.prep_apart = True
        self.addCleanup(self.settle)
        patcher = patch.object(prep_starts, 'RESEND_PAUSES', (0, 0))
        patcher.start()
        self.addCleanup(patcher.stop)

    def settle(self):
        self.app.stop.set()
        for thread in threading.enumerate():
            if thread.name in ('preparation-start', 'preparation-press'):
                thread.join(10)

    def card(self, n, **extra):
        return self.store.suggest(f'task-{n}', f'Prepare draft {n}', 'I can draft this.', [1], **extra)['id']

    def press(self, n):
        sid = self.card(n)
        self.store.decide(sid, 'accept', '', f'click-{n}', 'dashboard')
        return sid

    def q(self, sql, *args):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute(sql, args)]

    def until(self, ready, seconds=10):
        end = time.monotonic() + seconds
        while not ready() and time.monotonic() < end:
            time.sleep(0.01)
        self.assertTrue(ready())

    def statuses(self):
        return sorted(r[0] for r in self.q('SELECT status FROM preparations'))

    def test_a_start_never_waits_for_the_one_before_it(self):
        both = threading.Barrier(2, timeout=10)  # passes only when two starts are on their way at the same time

        def runner(request):
            both.wait()
            return {'status': 'admitted'}
        self.press(1), self.press(2)
        self.app.preparation_step(runner)
        self.until(lambda: self.statuses() == ['running', 'running'])

    def test_a_press_starts_without_the_workers_round(self):
        started = threading.Event()
        self.app.preparation_gateway = lambda request: started.set() or {'status': 'admitted'}
        threading.Thread(target=self.app.preparation_press_worker, name='preparation-press', daemon=True).start()
        self.press(1)
        self.assertTrue(started.wait(10))

    def test_a_run_that_ended_is_settled_without_the_workers_round(self):
        """After its save the app had looked while it still wound up, and looks again in 10 seconds: the to-do's next run waited for that."""
        self.app.preparation_gateway = lambda request: {'status': 'admitted' if request['action'] == 'start' else 'ok'}
        self.app.run_timed = lambda *args: None
        sid = self.press(1)
        self.app.preparation_step()
        self.until(lambda: self.statuses() == ['running'])
        job = self.q('SELECT job_id FROM preparations')[0][0]
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='done'")
            db.execute("UPDATE preparation_runs SET saved_at=?,retry_at='2999-01-01T00:00:00+00:00'", (timeutil.now(),))
        self.app.stop_stale_runs(self.app.preparation_gateway)
        self.assertEqual(self.q('SELECT finished_at FROM preparation_runs WHERE suggestion_id=?', sid), [(None,)])
        threading.Thread(target=self.app.preparation_press_worker, name='preparation-press', daemon=True).start()
        self.app.preparation_ended(job)
        self.until(lambda: self.q('SELECT status FROM preparation_runs WHERE finished_at IS NOT NULL') == [('ok',)])

    def test_a_queued_run_wakes_only_once_it_is_in(self):
        sid = self.card(1)
        self.store.preparation_wake.clear()
        with self.assertRaises(RuntimeError), self.store.connect() as db:
            self.store.queue_preparation(db, sid, 'x')
            raise RuntimeError
        self.assertFalse(self.store.preparation_wake.is_set())
        with self.store.connect() as db:
            self.store.queue_preparation(db, sid, 'x')
            self.assertFalse(self.store.preparation_wake.is_set())
        self.assertTrue(self.store.preparation_wake.is_set())

    def test_one_start_is_never_sent_twice_at_once(self):
        going, sent = threading.Event(), []

        def runner(request):
            sent.append(request['action'])
            going.wait(10)
            return {'status': 'admitted'}
        self.press(1)
        self.app.preparation_step(runner)
        self.until(lambda: sent)
        self.app.preparation_step(runner)
        self.app.preparation_step(runner, pressed=True)
        going.set()
        self.until(lambda: self.statuses() == ['running'])
        self.assertEqual(sent, ['start'])

    def test_one_stopped_while_it_is_put_together_never_starts(self):
        sent = []
        real = self.app.full_start

        def stopped_meanwhile(job, *args):
            self.store.stop_chat(job['suggestion_id'], job['job_id'], '')
            self.app.stop_stale_runs(lambda request: sent.append(request) or {'status': 'lost'})  # leaves it alone: in hand
            return real(job, *args)
        sid = self.press(1)
        with patch.object(self.app, 'full_start', side_effect=stopped_meanwhile):
            self.app.preparation_step(lambda request: sent.append(request) or {'status': 'admitted'})
            self.until(lambda: not self.app.prep_in_hand())
        self.assertEqual(sent, [])
        self.assertEqual(self.q('SELECT status,error FROM preparations WHERE suggestion_id=?', sid), [('blocked', 'stopped')])

    def test_a_timed_out_start_is_sent_again_at_once_under_its_key(self):
        sent, answers = [], [TIMEOUT, {'status': 'admitted'}]

        def runner(request):
            sent.append((request['job_id'], request['message']))
            return answers.pop(0)
        self.press(1)
        self.app.preparation_step(runner)
        self.until(lambda: self.statuses() == ['running'])
        self.assertEqual(len(sent), 2)
        self.assertEqual(sent[0], sent[1])

    def test_another_failure_is_not_sent_again_at_once(self):
        sent = []
        self.press(1)
        self.app.preparation_step(lambda request: sent.append(1) or {'status': 'unavailable', 'reason': 'offline'})
        self.until(lambda: self.q('SELECT error FROM preparations') == [('openclaw_unavailable',)] and not self.app.prep_in_hand())
        self.assertEqual(len(sent), 1)

    def test_what_the_owner_asked_for_has_places_background_work_cannot_take(self):
        self.app.prep_apart = False
        with patch.object(prep_starts.os, 'cpu_count', return_value=8):
            for n in range(6):
                self.press(n)
            with self.store.connect() as db:  # the last one is a draft redone after a fix elsewhere: nobody waits for it
                db.execute("UPDATE preparations SET decision_id=? || rowid,created_at='2020' WHERE suggestion_id="
                           "(SELECT id FROM suggestions WHERE dedupe_key='task-5')", (corrections.REDO_PREFIX,))
            self.app.preparation_step(lambda request: {'status': 'admitted'})
        self.assertEqual(self.statuses(), ['queued'] + ['running'] * 5)
        self.assertEqual(self.q("SELECT dedupe_key FROM suggestions s JOIN preparations p ON p.suggestion_id=s.id WHERE p.status='queued'"), [('task-5',)])

    def test_places_and_starts_by_the_size_of_the_machine(self):
        self.assertEqual([prep_starts.owner_limit(n, 8) for n in (0, 1, 3)], [0, 1, 5])
        self.assertEqual(prep_starts.owner_limit(3, 2), 4)
        self.assertEqual([prep_starts.side_by_side(c) for c in (1, 2, 4, 8, 32)], [2, 2, 2, 4, 4])


if __name__ == '__main__':
    unittest.main()
