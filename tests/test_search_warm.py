"""After a start the vectors are read into memory quietly, so the first search by meaning doesn't wait (App.warm_search_step,
embeddings.warm): only where someone searched in the past week. Made-up vectors."""
import datetime as dt
import threading
import time
import types
import unittest
from unittest.mock import patch

import test_embedding_index as base
from machine.app import history
from machine.search import embeddings as emb
from machine.store import first_look


class Warm(unittest.TestCase):
    search = base.Search.search

    def setUp(self):
        base.Search.setUp(self)
        emb.SEARCHED[0] = 0.0
        emb.HURRY.clear()
        self.addCleanup(emb.SEARCHED.__setitem__, 0, 0.0)
        self.rests = []

    def start(self):
        """A process just started: nothing read yet."""
        emb.INDEXES.clear()
        emb.SEARCHED[0] = 0.0
        self.app = types.SimpleNamespace(store=self.store)
        self.step()

    def step(self, settings=base.SETTINGS):
        with patch.object(emb.time, 'sleep', side_effect=self.rests.append):
            history.HistoryApp.warm_search_step(self.app, settings)
            self.wait()

    def wait(self):
        until = time.monotonic() + 30
        while emb.BUILDING and time.monotonic() < until:
            PAUSE.wait(.01)
        self.assertFalse(emb.BUILDING)

    def searched(self, days_ago):
        day = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days_ago)).date().isoformat()
        self.assertEqual(self.store.searched_by_meaning(day), day)

    def test_read_only_where_someone_searched_this_week(self):
        self.start()
        self.assertFalse(emb.INDEXES)
        self.searched(8)
        self.start()
        self.assertFalse(emb.INDEXES)
        self.searched(6)
        self.start()
        self.assertTrue(emb.INDEXES)
        self.assertEqual(set(self.rests), {emb.GENTLE_REST})  # in small steps

    def test_the_day_of_a_search_is_kept_and_nothing_else(self):
        self.start()
        self.search(self.fake.vector(), 'plan 3')
        self.step()
        with self.store.connect() as db:
            self.assertEqual([tuple(r)[1:] for r in db.execute('SELECT name,at,detail FROM milestones WHERE name=?', (first_look.SEARCHED_BY_MEANING,))],
                             [(dt.datetime.now(dt.timezone.utc).date().isoformat(), None)])
        self.start()
        self.assertTrue(emb.INDEXES)

    def test_background_work_is_no_search(self):
        with emb.background():
            self.search(self.fake.vector(), 'plan 3')
        with emb.preparing():
            self.search(self.fake.vector(), 'plan 3')
        self.assertEqual(emb.SEARCHED[0], 0.0)

    def test_the_same_results_as_read_at_the_first_search(self):
        probe = self.fake.vector()
        cold = self.search(probe, 'plan 3')
        self.searched(0)
        self.start()
        self.assertEqual(self.search(probe, 'plan 3'), cold)

    def test_a_search_that_comes_meanwhile_ends_the_rests(self):
        key = []
        with patch.object(emb, 'build_index', side_effect=lambda connect, k, *args: key.append(k)):
            emb.warm(self.store.connect, base.SETTINGS)
            self.assertFalse(emb.HURRY.is_set())
            self.assertTrue(self.search(self.fake.vector(), 'plan 3'))  # every vector read, as before
            self.assertTrue(emb.HURRY.is_set())
        emb.BUILDING.clear()

    def test_off_reads_nothing(self):
        self.searched(0)
        self.app = types.SimpleNamespace(store=self.store)
        self.step(None)
        self.assertFalse(emb.INDEXES)


PAUSE = threading.Event()  # waits without time.sleep, which the test replaces
if __name__ == '__main__':
    unittest.main()
