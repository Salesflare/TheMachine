"""Background work gives way while somebody waits for a page (machine/turns.py)."""
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

import assistant
from machine import timing, turns


class Turns(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(); self.addCleanup(folder.cleanup)
        self.store = assistant.Store(Path(folder.name) / 'a.sqlite')
        self.store.connect().__enter__().close()
        self.addCleanup(turns._asked.clear)
        for name, value in {'OPEN': 60.0, 'TAIL': 0.0}.items():
            patch = mock.patch.object(turns, name, value); patch.start(); self.addCleanup(patch.stop)
        turns._last[0] = float('-inf')
        self.answer, self.open = threading.Event(), threading.Event()

    def request(self, page=True):
        """Somebody's request, open on a thread of its own until self.answer."""
        def run():
            turns.asked(); self.open.set()
            self.answer.wait(20); turns.answered(page)
        thread = threading.Thread(target=run, daemon=True); thread.start()
        self.addCleanup(thread.join, 20); self.addCleanup(self.answer.set)
        self.assertTrue(self.open.wait(5))
        return thread

    def worker(self, work, on=True):
        """work(db) on a thread that gives way; .done is set at its end."""
        done = threading.Event()

        def run():
            with turns.gives_way(on), self.store.connect() as db:
                work(db)
            done.set()
        threading.Thread(target=run, daemon=True).start()
        return done

    read = staticmethod(lambda db: db.execute('SELECT count(*) FROM events').fetchone())

    def test_a_workers_next_query_waits_until_the_request_is_answered(self):
        thread = self.request()
        done = self.worker(self.read)
        self.assertFalse(done.wait(0.5))
        self.answer.set(); thread.join(5)
        self.assertTrue(done.wait(5))

    def test_work_that_somebody_asked_for_does_not_wait(self):
        self.request()
        self.assertTrue(self.worker(self.read, on=False).wait(5))

    def test_a_part_somebody_waits_for_does_not_wait_inside_work_that_does(self):
        self.request()

        def work(db):
            with turns.gives_way(False):
                self.read(db)
        done = threading.Event()

        def run():
            with self.store.connect() as db, turns.gives_way():
                work(db)
            done.set()
        threading.Thread(target=run, daemon=True).start()
        self.assertTrue(done.wait(5))

    def test_a_worker_that_writes_ends_its_write_first_also_when_another_connection_reads(self):
        begun, go = threading.Event(), threading.Event()

        def work(db):
            db.execute('BEGIN IMMEDIATE'); begun.set(); go.wait(5)
            self.read(db)
            with self.store.connect() as other:  # the lock is still held, by the first
                self.read(other)
            db.execute("INSERT INTO milestones(name,at) VALUES('x','2026-12-24')")
        with mock.patch.object(self.store, 'KEEP', 0, create=True):
            done = self.worker(work)
            self.assertTrue(begun.wait(5))
            self.request(); go.set()
            self.assertTrue(done.wait(5))

    def test_after_its_write_it_gives_way_again(self):
        begun, go, wrote = threading.Event(), threading.Event(), threading.Event()

        def work(db):
            db.execute('BEGIN IMMEDIATE'); begun.set(); go.wait(5)
            db.commit(); wrote.set()
            self.read(db)
        done = self.worker(work)
        self.assertTrue(begun.wait(5))
        self.request(); go.set()
        self.assertTrue(wrote.wait(5))
        self.assertFalse(done.wait(0.4))
        self.answer.set()
        self.assertTrue(done.wait(5))

    def test_a_request_never_waits_for_another_or_for_itself(self):
        self.request()
        done = threading.Event()

        def run():
            turns.asked()
            with turns.gives_way(), self.store.connect() as db:
                self.read(db)
            turns.answered(False); done.set()
        threading.Thread(target=run, daemon=True).start()
        self.assertTrue(done.wait(5))

    def test_one_request_holds_the_others_back_only_so_long(self):
        """It may be waiting for a lock the worker holds."""
        with mock.patch.object(turns, 'OPEN', 0.4):
            self.request()
            began = time.monotonic()
            self.assertTrue(self.worker(self.read).wait(5))
            self.assertLess(time.monotonic() - began, 3)

    def test_a_worker_gets_its_work_done_however_many_requests_come(self):
        self.request()
        with mock.patch.object(turns, 'MOST', 0.5):
            began = time.monotonic()
            self.assertTrue(self.worker(lambda db: [self.read(db) for _ in range(200)]).wait(5))  # half a second in all, not for each
            self.assertGreaterEqual(time.monotonic() - began, 0.4)

    def test_the_next_click_is_waited_for_after_a_page_not_after_a_poll(self):
        with mock.patch.object(turns, 'TAIL', 30.0):
            for page in (False, True):
                turns.asked(); turns.answered(page)
                self.assertEqual(turns.somebody_waits(), page)

    def test_every_workers_step_gives_way_and_says_how_long(self):
        thread, steps, done = self.request(), timing.StepCpu('review'), threading.Event()

        def run():
            steps.begin()
            with self.store.connect() as db:
                with steps.step('review'):
                    self.read(db)
                self.read(db)
            done.said = turns.gave(); done.set()
        threading.Thread(target=run, daemon=True).start()
        self.assertFalse(done.wait(0.5))
        self.answer.set(); thread.join(5)
        self.assertTrue(done.wait(5))
        self.assertGreater(done.said, 0.3)


if __name__ == '__main__':
    unittest.main()
