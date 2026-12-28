"""One line per Do it run says where its time went, in numbers only (machine/app/run_timing.py)."""
import datetime as dt
import logging
from pathlib import Path
import tempfile
import threading
import time
import unittest

from machine import speed_days
from machine.app import run_timing
from machine.config import LOG
import machine.main as machine_main
import timeutil


class RunTiming(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                             'title': 'Evidence', 'body': 'Actual evidence', 'metadata': {}, 'deleted': False}])
        self.sid = self.store.suggest('task', 'A private title', 'I can draft this.', [1])['id']
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config, self.app.stop = self.store, {'accounts': []}, threading.Event()
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')

    def job(self):
        with self.store.connect() as db:
            return db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone()[0]

    def line(self, end):
        with self.assertLogs(LOG, logging.INFO) as logs:
            end()
        lines = [r.getMessage() for r in logs.records if 'preparation run timing' in r.getMessage()]
        self.assertEqual(len(lines), 1)
        return dict(p.split('=', 1) for p in lines[0].split() if '=' in p), lines[0]

    def run_it(self, model_calls=()):
        self.app.preparation_step(lambda r: {'status': 'admitted'})
        job = self.job()
        for call in model_calls:
            self.assertEqual(self.app.action('preparation_model_call', {'job_id': job, **call}), {'kept': True})
        self.app.action('preparation_tool_intent', {'job_id': job, 'call_id': 'c1', 'tool': 'exec', 'params': {'command': 'secret words'}, 'read_only': True})
        self.app.action('preparation_tool_result', {'job_id': job, 'call_id': 'c1', 'result': 'x'})
        self.store.prepare(self.sid, 'Ready draft', job)
        return self.line(lambda: self.app.preparation_step(lambda r: {'status': 'ok'}))

    def test_a_run_says_where_its_time_went(self):
        found, text = self.run_it([{'duration_ms': 1500, 'first_byte_ms': 400, 'ok': True}, {'duration_ms': 500, 'ok': False}])
        self.assertEqual({k: found[k] for k in ('asked', 'status', 'turns', 'model_time', 'failed_turns', 'calls', 'failed_calls')},
                         {'asked': 'owner', 'status': 'ok', 'turns': '2', 'model_time': '2.0s', 'failed_turns': '1', 'calls': '1', 'failed_calls': '0'})
        for name in ('press_to_model', 'queue', 'build', 'runner', 'first_byte', 'first_call', 'saved', 'ended'):
            self.assertRegex(found[name], r'^\d+\.\ds$', name)
        for private in ('private', 'secret', 'Ready', self.sid):
            self.assertNotIn(private, text)

    def test_a_run_is_told_once(self):
        """Its end came by several ways, each with a line of its own: the counts of a day were too high."""
        self.run_it()
        with self.assertNoLogs(LOG, logging.INFO):
            self.app.run_timed(self.job(), 'ok')

    def test_the_part_of_the_start_that_took_longest_goes_with_its_time(self):
        for kept in (speed_days._waiting, speed_days._parts):
            kept.clear()
            self.addCleanup(kept.clear)
        real = self.app.store.style_text
        self.app.store.style_text = lambda sid: time.sleep(.6) or real(sid)
        self.addCleanup(delattr, self.app.store, 'style_text')
        self.run_it()
        (build, name, took), = speed_days._parts.values()
        self.assertEqual(name, 'style')
        self.assertTrue(.6 <= took <= build)

    def test_an_older_bridge_leaves_the_models_times_unknown(self):
        found, _ = self.run_it()
        self.assertEqual({found[k] for k in ('press_to_model', 'first_byte', 'turns', 'model_time', 'failed_turns')}, {'-'})

    def test_the_wait_before_the_model_is_from_the_press_to_its_first_call(self):
        with self.store.connect() as db:
            db.execute("UPDATE decisions SET created_at=? WHERE id='click'", (dt.datetime.fromtimestamp(time.time() - 60, dt.timezone.utc).isoformat(),))
        found, _ = self.run_it([{'duration_ms': 20000, 'first_byte_ms': 400, 'ok': True}, {'duration_ms': 0, 'ok': True}])
        self.assertAlmostEqual(float(found['press_to_model'][:-1]), 40, delta=5)  # the first call began 20 s ago, not when it ended

    def test_a_run_that_failed_has_its_line_too(self):
        self.app.preparation_step(lambda r: {'status': 'admitted'})
        found, _ = self.line(lambda: self.app.preparation_step(lambda r: {'status': 'timed_out'}))
        self.assertEqual((found['status'], found['saved']), ('timed_out', '-'))

    def test_what_is_no_time_is_not_kept_and_memory_is_bounded(self):
        for bad in ({}, {'job_id': 'a'}, {'job_id': 'a', 'duration_ms': 'x'}, {'job_id': 'a', 'duration_ms': -1}):
            self.assertEqual(self.app.action('preparation_model_call', bad), {'kept': False})
        for n in range(run_timing.KEPT + 20):
            self.app.action('preparation_model_call', {'job_id': str(n), 'duration_ms': 1})
        self.assertEqual(len(self.app._run_timing), run_timing.KEPT)


if __name__ == '__main__':
    unittest.main()
