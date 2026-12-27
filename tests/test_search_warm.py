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

    def test_the_page_reads_every_vector_only_when_no_index_is_on_its_way(self):
        """Read in after a start, every vector took a minute at a million: the page's Search shows what the words found, scored by
        meaning, until the index is there. A search for work of its own still reads them all, and so does the page without one coming."""
        probe, seen = self.fake.vector(), []

        @contextlib.contextmanager
        def connect():
            with self.store.connect() as db:
                db.set_trace_callback(lambda sql: seen.append('v.event_id IN' in sql) if 'FROM event_vectors v' in sql else None)
                yield db
                db.set_trace_callback(None)

        def asked(**more):
            seen.clear()
            with patch.object(emb, 'embed', side_effect=lambda settings, texts, timeout=30: [probe] * len(texts)):
                return [h[0] for h in emb.related(connect, base.SETTINGS, ['work'], query='plan 3', limit=20, **more)], all(seen)
        emb.INDEXES.clear()
        emb.FAILED.clear()
        with patch.object(emb, 'INLINE', 100), patch.object(emb, 'WAIT', 0), patch.object(emb, 'build_index'):  # one that is never done
            some, few = asked(page=True)
            self.assertTrue(emb.BUILDING)
            self.assertEqual((bool(some), few), (True, True))
            every = asked()
            self.assertFalse(every[1])
        emb.BUILDING.clear()
        with patch.object(emb, 'held_index', lambda *args: contextlib.nullcontext()):
            self.assertEqual(asked(page=True), every)
        self.assertEqual(asked(page=True)[0], every[0])  # and with an index: the same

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

    def waited(self, probe, **patches):
        """(what a search finds with an index that a thread reads, whether every vector was read, seconds the database was not held for)"""
        whole, waits = [], []
        real, real_wait = emb._VECTOR_READ, emb.wait_for_index

        class Reads(tuple):
            def __getitem__(self, among):
                whole.append(not among)
                return real[among]

        def wait(*args):
            began = time.monotonic()
            real_wait(*args)
            waits.append(time.monotonic() - began)
        with patch.multiple(emb, INLINE=100, _VECTOR_READ=Reads(real), wait_for_index=wait, **patches):
            found = self.search(probe, 'plan 3')
        self.wait()
        return found, any(whole), waits[0]

    def test_a_search_waits_for_an_index_that_is_nearly_there_and_finds_the_same(self):
        for n in range(5):
            probe = self.fake.vector()
            emb.INDEXES.clear()
            every, whole, _ = self.waited(probe, WAIT=0)
            self.assertTrue(whole)
            emb.INDEXES.clear()
            found, whole, took = self.waited(probe, LOOK=4)  # so few are read in one go: no pace to see
            self.assertEqual((found, whole), (every, False))
            self.assertLess(took, emb.WAIT)
            self.assertEqual(self.waited(probe)[:2], (every, False))  # and once it is there

    def test_with_nothing_close_enough_no_vector_is_read_beside_the_index(self):
        probe, far = self.fake.vector(), dict(base.SETTINGS, query_floor=1.5)
        with patch.object(base, 'SETTINGS', far):
            emb.INDEXES.clear()
            every, whole, _ = self.waited(probe, WAIT=0)
            self.assertTrue(whole)
            self.assertEqual(self.waited(probe)[:2], (every, False))

    def test_one_that_will_not_be_there_in_time_is_not_waited_for(self):
        probe = self.fake.vector()
        real = emb.Index.place
        for pace, looks in ((.02, 3), (None, 3)):  # far too slow; not counting yet
            emb.INDEXES.clear()
            go = threading.Event()

            def place(index, key, row):
                go.wait(pace)
                return real(index, key, row)

            def end():
                go.set()
            with patch.object(emb.Index, 'place', place), patch.object(emb, 'PORTION', 1):
                threading.Timer(1.5, end).start()
                began = time.monotonic()
                found, whole, took = self.waited(probe, WAIT=1, LOOK=.05)
            self.assertTrue(whole)
            self.assertLess(took, looks * .05 + .5)
            emb.INDEXES.clear()
            self.assertEqual(found, self.waited(probe, WAIT=0)[0])

    def test_nothing_is_held_while_a_search_waits(self):
        emb.INDEXES.clear()
        real, held = emb.Build, []

        def connect():
            held.append(1)

            @contextlib.contextmanager
            def one():
                with self.store.connect() as db:
                    yield db
                held.pop()
            return one()
        go = threading.Event()

        def build(connect, key, *args):
            go.wait(5)
            emb.BUILDING.pop(key).over.set()
        with patch.object(emb, 'build_index', build), patch.object(emb, 'INLINE', 100), patch.object(emb, 'LOOK', 3):
            thread = threading.Thread(target=emb.wait_for_index, args=(connect, base.SETTINGS))
            thread.start()
            until = time.monotonic() + 5
            while not emb.BUILDING and time.monotonic() < until:
                PAUSE.wait(.01)
            while held and time.monotonic() < until:
                PAUSE.wait(.01)
            self.assertEqual((held, thread.is_alive(), emb.INDEX_LOCK.locked()), ([], True, False))
            go.set()
            thread.join(5)
            self.assertFalse(thread.is_alive())
        self.assertIs(emb.Build, real)

    def test_only_whether_there_are_many_is_counted(self):
        emb.INDEXES.clear()
        with self.store.connect() as db:
            seen = []
            db.set_trace_callback(seen.append)
            with patch.object(emb, 'INLINE', 100), patch.object(emb, 'build_index', lambda connect, key, *args: None), \
                    emb.held_index(db, self.store.connect, 'm', base.DIMS) as index:
                self.assertIsNone(index)
            db.set_trace_callback(None)
        emb.BUILDING.clear()
        self.assertTrue(all('LIMIT 101' in sql for sql in seen if 'count(*)' in sql), seen)

    def test_off_reads_nothing(self):
        self.searched(0)
        self.app = types.SimpleNamespace(store=self.store)
        self.step(None)
        self.assertFalse(emb.INDEXES)


PAUSE = threading.Event()  # waits without time.sleep, which the test replaces
if __name__ == '__main__':
    unittest.main()
