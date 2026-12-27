"""After a start the vectors are read into memory quietly, so the first search by meaning doesn't wait (App.warm_search_step,
embeddings.warm): only where someone searched in the past week. Made-up vectors."""
import contextlib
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

    def test_vectors_made_since_are_taken_in_by_the_worker_not_by_the_next_search(self):
        self.searched(1)
        self.start()
        index, = emb.INDEXES.values()
        with patch.object(emb, 'KEEP_UP', 100):
            for changed, kept in ((40, False), (70, True)):  # under and over KEEP_UP together
                with self.store.connect() as db:
                    db.executemany('UPDATE event_vectors SET vector=? WHERE event_id=?', [(emb.pack(self.fake.vector()), i) for i in self.events[:changed]])
                before = index.seq
                emb.keep_up(self.store.connect, base.SETTINGS)
                self.assertEqual(index.seq > before, kept)
        read = []
        real = emb.Index.read
        with patch.object(emb.Index, 'read', lambda self, db, model, changed: (read.append(changed), real(self, db, model, changed))[1]):
            found = self.search(self.fake.vector(), 'plan 3')
        self.assertEqual((read, bool(found)), ([[]], True))
        emb.INDEXES.clear()
        emb.keep_up(self.store.connect, base.SETTINGS)
        self.assertFalse(emb.INDEXES)  # it never makes one

    def test_a_search_that_does_not_wait_scores_only_the_word_matches_while_the_index_is_read(self):
        probe, seen = self.fake.vector(), []

        @contextlib.contextmanager
        def connect():
            with self.store.connect() as db:
                db.set_trace_callback(lambda sql: seen.append(sql) if 'FROM event_vectors v' in sql else None)
                yield db
                db.set_trace_callback(None)
        with patch.object(emb, 'embed', side_effect=lambda settings, texts, timeout=30: [probe] * len(texts)), \
                patch.object(emb, 'held_index', lambda *args: contextlib.nullcontext()):
            asked = lambda **k: [h[0] for h in emb.related(connect, base.SETTINGS, ['work'], query='plan 3', limit=20, **k)]  # noqa: E731
            some = asked(indexed=True)
            self.assertTrue(some)
            self.assertTrue(all('json_each' in sql.split('v.event_id IN')[-1] and 'v.event_id IN' in sql for sql in seen), seen)
            seen.clear()
            asked()
            self.assertFalse(any('v.event_id IN' in sql for sql in seen))
        with self.store.connect() as db:
            words = set(emb.fts_ids(db, ['work'], 'plan 3', 60))
        self.assertLessEqual(set(some), words)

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
