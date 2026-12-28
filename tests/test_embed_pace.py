"""How fast history gets its vectors for search by meaning (machine/app/embed_pace.py)."""
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
from machine.app import embed_pace, history
from machine.search import embeddings

SERVER = {'url': 'http://127.0.0.1:9', 'model': 'm', 'dims': 2}


class Clock:
    def __init__(self):
        self.now = 1000.0

    def __call__(self):
        return self.now


class Rests(unittest.TestCase):
    def setUp(self):
        self.clock, self.used = Clock(), [0.0, 0.0]
        for p in (patch.object(embed_pace.time, 'monotonic', self.clock), patch.object(embed_pace, 'used', lambda: tuple(self.used)),
                  patch.dict(embed_pace.LAST, asked=-1e9, slow=-1e9)):
            p.start(); self.addCleanup(p.stop)
        self.pace = embed_pace.Pace(cores=8)

    def batch(self, took=4.0, others=0.0, disk=0.0, rest=0.5):
        began = self.clock.now
        self.clock.now += took
        self.used[0] += took * 4  # its own work is not counted
        self.pace.ran(began, 8)
        self.clock.now += rest
        self.used[0] += others * rest; self.used[1] += disk * rest

    def test_straight_on_while_nobody_needs_the_computer(self):
        self.batch(others=1.0)
        self.assertEqual(self.pace.rest(), 0)

    def test_the_pause_while_the_computer_is_busy(self):
        for more in ({'others': 6.0}, {'disk': 0.6}):
            self.batch(**more)
            self.assertAlmostEqual(self.pace.rest(), 29.5)
        self.batch()
        self.assertAlmostEqual(self.pace.rest('run'), 29.5)
        self.clock.now += 30
        self.assertEqual(self.pace.rest('run'), 0)  # slowly, but it goes on

    def test_someone_who_clicked_is_there_and_an_open_page_by_itself_is_not(self):
        self.batch()
        embed_pace.answered('/api/status', 0.1)
        self.assertEqual(self.pace.rest(), 0)
        embed_pace.answered('/api/graph', 0.1)
        self.assertAlmostEqual(self.pace.rest(), 29.5)

    def test_it_stops_while_pages_are_slow(self):
        self.batch()
        embed_pace.answered('/api/status', 3.0)
        self.clock.now += 40  # longer than the pause
        self.assertAlmostEqual(self.pace.rest(), 20)
        self.clock.now += 20
        self.assertEqual(self.pace.rest(), 0)

    def test_a_small_computer_rests_after_every_batch(self):
        self.pace = embed_pace.Pace(cores=2)
        self.batch(took=6.0)
        self.assertAlmostEqual(self.pace.rest(fast=True), 2.5)

    def test_where_it_cannot_be_told(self):
        self.batch()
        with patch.object(embed_pace, 'used', lambda: None):
            self.assertAlmostEqual(self.pace.rest(), 29.5)
            self.assertEqual(self.pace.rest(fast=True), 0)

    def test_the_hourly_line(self):
        self.batch(); self.pace.rest('run')
        self.assertIsNone(self.pace.line())
        self.clock.now += 3600
        self.assertEqual(self.pace.line(), 'messages=8 minutes=60 rests=run:30s')
        self.clock.now += 3600
        self.assertIsNone(self.pace.line())

    def test_what_linux_counts(self):
        with tempfile.TemporaryDirectory() as root:
            (Path(root) / 'stat').write_text('cpu  100 100 100 5000 700 0 0 0 0 0\ncpu0 1 1 1 1\n')
            embed_pace_used = USED(root)
            self.assertAlmostEqual(embed_pace_used[0], 300 / embed_pace.os.sysconf('SC_CLK_TCK'))
            self.assertEqual(embed_pace_used[1], 0.0)
            self.assertIsNone(USED(root + '/none'))


USED = embed_pace.used


class Order(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.app = machine_main.App.__new__(machine_main.App)
        self.app.config, self.app.store, self.app.stop = {'accounts': [], 'database': str(self.store.path)}, self.store, threading.Event()
        self.app.embed_pace = embed_pace.Pace(cores=8)
        self.sent = []

        def embed(settings, texts, timeout=120):
            self.sent += [t.split('title: ')[1].split(' |')[0] for t in texts]
            return [[1.0, 0.0] for _ in texts]
        for p in (patch.object(embeddings, 'embed', embed), patch.object(embed_pace, 'LOOK_SECONDS', 0), patch.object(embed_pace.Pace, 'others', lambda self: None),
                  patch.dict(embed_pace.LAST, asked=-1e9, slow=-1e9), patch.object(self.app, 'history_hold', return_value=None),
                  patch.object(self.app, 'computer_needed', return_value=None), patch.object(self.app, 'mail_before_docs', return_value=False)):
            p.start(); self.addCleanup(p.stop)

    def keep(self, first, count, history=True):
        self.store.commit_page('work', None if history else {}, [
            {'account_id': 'work', 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': f'2026-0{1 + n // 28}-{1 + n % 28:02}T10:00:00+00:00',
             'title': f'n{n}', 'body': 'Original', 'metadata': {}, 'deleted': False} for n in range(first, first + count)],
            **({'record_sync': False, 'history': True} if history else {}))

    def test_newest_first_each_once_and_one_removed_meanwhile_is_passed_over(self):
        self.keep(0, 30)
        with patch.object(history, 'EMBED_AHEAD', 12):
            self.assertEqual(self.app.history_embed_batch(SERVER, 8), 8)
            with self.store.connect() as db:
                db.execute("UPDATE events SET deleted=1 WHERE source_id='m20'")
            self.assertEqual(self.app.history_embed_step(SERVER), history.WAIT_SECONDS)  # all are in
        self.assertEqual(self.sent, [f'n{n}' for n in range(29, -1, -1) if n != 20])

    def test_a_new_message_goes_before_what_is_left(self):
        self.keep(0, 40)
        with patch.object(embed_pace, 'ROUND_SECONDS', 0), patch.object(self.app, 'warm_search_step'), \
                patch.object(self.store, 'embed_new_facts', return_value=0), patch.object(self.app, 'passage_step', return_value=300):
            self.assertLess(self.app.embed_pass(SERVER), 1)
            self.keep(100, 1, history=False)
            self.app.embed_pass(SERVER)
        self.assertEqual(self.sent, [f'n{n}' for n in range(39, 31, -1)] + ['n100'] + [f'n{n}' for n in range(31, 23, -1)])


if __name__ == '__main__':
    unittest.main()
