"""Search by meaning scores from a small in-memory copy of the vectors (embeddings.FineIndex) and reads only the close ones
exactly: the same results as reading and comparing every stored vector, kept current as vectors change."""
import array
import contextlib
import math
import os
import random
import tempfile
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

from machine.search import embeddings as emb
import machine.main as machine_main
from machine import message_seal

DIMS = 256
SETTINGS = {'url': 'http://127.0.0.1:9', 'model': 'm', 'dims': DIMS}


def unit(vector):
    norm = math.sqrt(sum(x * x for x in vector)) or 1.0
    return [x / norm for x in vector]


class Fake:
    """Vectors around a few topics, so many are close to a question and to each other, like real mail."""
    def __init__(self, seed):
        self.rnd = random.Random(seed)
        self.topics = [unit([self.rnd.gauss(0, 1) for _ in range(DIMS)]) for _ in range(12)]

    def vector(self, topic=None, noise=None):
        centre = self.topics[self.rnd.randrange(len(self.topics)) if topic is None else topic]
        noise = self.rnd.uniform(0.6, 2.5) if noise is None else noise
        return unit([x + self.rnd.gauss(0, 1) * noise / 16 for x in centre])


class Scores(unittest.TestCase):
    def index(self, rows):
        index = emb.FineIndex(None, DIMS)
        for n, vector in enumerate(rows):
            index.put(n << emb.SHIFT, emb.pack(vector))
        return index

    def fine(self, index, probe):
        """{event id: its closeness by the finer code} of the best."""
        ranks = index.bounds([(probe, 0)], set())
        return {key >> emb.SHIFT: c for c, key in ranks.near(ranks.first)[0]}

    def test_the_finer_scores_are_near_the_exact_ones_also_with_a_place_that_is_large_in_every_vector(self):
        # as in real ones: levels fitted to vectors without such a place were off by .13
        for large in (0, 3.9 / 16):
            fake = Fake(1)
            shaped = lambda vector: unit([large, *vector[1:]]) if large else vector
            rows = [shaped(fake.vector()) for _ in range(1500)]
            index = self.index(rows)
            for probe in [shaped(fake.vector()) for _ in range(6)]:
                exact, fine = {i: math.sumprod(probe, v) for i, v in enumerate(rows)}, self.fine(index, probe)
                self.assertEqual(len(fine), 1500)
                self.assertLess(max(abs(c - exact[i]) for i, c in fine.items()), emb.NEARLY + .02)
                best = sorted(exact, key=lambda i: -exact[i])[:20]
                self.assertLessEqual(set(best), set(list(fine)[:90]))  # what a search for 20 reads

    def test_odd_vectors_are_scored_too(self):
        rows = [[1.0] + [0.0] * (DIMS - 1), [DIMS ** -0.5] * DIMS, [0.0] * DIMS]
        for probe in (*rows, unit([1.0] * 5 + [0.0] * (DIMS - 5))):
            self.assertEqual(len(self.fine(self.index(rows), probe)), 3)

    def test_a_slot_used_again_and_vectors_added_since_the_last_search_score_as_theirs(self):
        # Values are kept by column and new vectors wait until a search: a freed slot written over, between and after
        # searches, scores as the vector now in it
        fake = Fake(4)
        rows = [fake.vector() for _ in range(40)]
        index, probe = self.index(rows), fake.vector()
        before = index.bounds([(probe, 0)], set())
        for slot in (3, 17):
            index.keys[slot] = -1
            index.free.append(slot)
        for n in range(6):
            rows.append(fake.vector())
            index.put((40 + n) << emb.SHIFT, emb.pack(rows[-1]))
        fine = self.fine(index, probe)
        self.assertEqual((len(index.keys), set(fine)), (44, set(range(46)) - {3, 17}))
        for i, c in fine.items():
            self.assertAlmostEqual(c, math.sumprod(probe, rows[i]), delta=emb.NEARLY)
        # a search under way that needs more rows never takes what has come in a slot since for what was there
        self.assertEqual({key >> emb.SHIFT for key in before.rows(40)[0][0]}, set(range(40)) - {3, 17})

    def test_memory_is_two_and_four_bits_a_value_and_a_key(self):
        fake = Fake(2)
        index = self.index([fake.vector() for _ in range(1000)])
        self.assertEqual(index.held() + index.keys.itemsize * len(index.keys), 1000 * (DIMS // 4 + DIMS // 2 + 8))


class Search(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        for kept in (emb.INDEXES, emb.FAILED, emb.BUILDING):
            kept.clear(); self.addCleanup(kept.clear)
        self.fake = fake = Fake(3)
        with self.store.connect() as db:
            db.executemany("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) "
                           "VALUES(?,?,'meeting.transcript','2026-11-01T00:00:00+00:00',?,?,'{}','h','2026-11-01T00:00:00+00:00')",
                           [('work' if i % 3 else 'home', str(i), f'plan {i % 9}', f'notes on item {i % 13} and plan {i % 5}') for i in range(1500)])
            self.events = [r[0] for r in db.execute('SELECT id FROM events ORDER BY id')]
            db.executemany('INSERT INTO event_vectors(event_id,version,model,dims,vector) VALUES(?,1,?,?,?)',
                           [(i, 'm', DIMS, emb.pack(fake.vector())) for i in self.events])
            db.executemany('INSERT INTO event_passages(event_id,seq,version,model,dims,start,chars,vector) VALUES(?,?,1,?,?,?,80,?)',
                           [(i, s, 'm', DIMS, 2000 + 100 * s, emb.pack(fake.vector())) for i in self.events[:60] for s in range(6)])
            db.executemany('UPDATE events SET deleted=1 WHERE id=?', [(i,) for i in self.events[::41]])
            db.executemany('UPDATE events SET version=2 WHERE id=?', [(i,) for i in self.events[5::37]])  # vector not current
            db.executemany('UPDATE events SET history=1 WHERE id=?', [(i,) for i in self.events[7::29]])

    def search(self, probe, query='', seeds=(), **kwargs):
        with patch.object(emb, 'embed', side_effect=lambda settings, texts, timeout=30: [probe] * len(texts)):
            found = emb.related(self.store.connect, SETTINGS, kwargs.pop('accounts', ['work', 'home']), seeds, query, **kwargs)
        return [(hit[0], hit[1], hit.start, hit.chars) for hit in found]

    def every_vector(self, *args, **kwargs):
        with patch.object(emb, 'held_index', lambda *args: contextlib.nullcontext()):
            return self.search(*args, **kwargs)

    def assert_same(self, rounds=10):
        fake, some = self.fake, 0
        for n in range(rounds):
            probe = fake.vector(noise=fake.rnd.uniform(0.3, 1.2))
            cases = [((probe, 'plan 3 notes'), {}), ((probe, 'item 4'), {'accounts': ['work'], 'signals_only': True, 'limit': 20}),
                     ((probe, 'zzz'), {'limit': 3, 'query_floor': 0.1}),
                     ((None, '', [self.events[60 + 11 * n]]), {'floor': 0.2}),
                     ((probe, 'plan', self.events[100 + n:102 + n]), {'floor': 0.25, 'exclude': self.events[200:260]})]
            if n == 0:
                cases.append(((probe, 'notes'), {'floor': 0.0, 'query_floor': -1.0, 'limit': 40}))  # everything ranks
            for args, kwargs in cases:
                found = self.search(*args, **dict(kwargs))
                self.assertEqual(found, self.every_vector(*args, **dict(kwargs)), (n, kwargs))
                some += any(similarity is not None for _, similarity, _, _ in found)
        self.assertGreater(some, rounds * 4)  # the fixture has close ones: most searches find some by meaning

    def test_without_history_only_signals_are_scored_with_the_same_results_whatever_changed_since(self):
        """What a to-do's start lists never comes from history, which is most of a large mailbox: scoring it all took over a
        second for every message the to-do rests on."""
        rnd, scored, scores = random.Random(8), [], emb.SmallIndex.scores

        def counted(index, probe, part=False):
            found = scores(index, probe, part)
            scored.append(len(found))
            return found
        with self.store.connect() as db:
            db.executemany('UPDATE events SET history=1 WHERE id=?', [(i,) for i in self.events if i % 5])
        for turn in range(8):
            seeds = rnd.sample(self.events, 3)
            for kwargs in ({'floor': 0.2}, {'floor': 0.05, 'limit': 40}, {'floor': 0.2, 'accounts': ['work']}, {'floor': 0.2, 'exclude': rnd.sample(self.events, 90)}):
                with patch.object(emb.SmallIndex, 'scores', counted):
                    found = self.search(None, '', seeds, signals_only=True, **dict(kwargs))
                self.assertEqual(found, self.every_vector(None, '', seeds, signals_only=True, **dict(kwargs)), (turn, kwargs))
                self.assertTrue(found)
            self.assertLess(max(scored), 1000)  # of 1,860
            with self.store.connect() as db:
                some = rnd.sample(self.events, 12)
                db.executemany('UPDATE events SET history=1-history WHERE id=?', [(i,) for i in some])  # no vector changed: the index isn't told
                db.executemany('DELETE FROM event_vectors WHERE event_id=?', [(i,) for i in rnd.sample(self.events, 6)])  # slots come free
                db.executemany('INSERT OR REPLACE INTO event_vectors(event_id,version,model,dims,vector) SELECT id,version,?,?,? FROM events WHERE id=?',
                               [('m', DIMS, emb.pack(self.fake.vector()), i) for i in rnd.sample(self.events, 12)])
        index, = emb.INDEXES.values()
        with self.store.connect() as db:
            now = emb.signals(db)
        self.assertTrue(any(key >= 0 and key >> emb.SHIFT in now for key in index.keys[index.first:index.whole]))  # the case it is for

    def test_a_filter_that_lets_little_through_finds_all_it_allows_without_reading_the_rest(self):
        """The best of all are then nearly all others: 42% of what a search among a few named ones should find was missed."""
        probe, read, once = self.fake.topics[0], [], emb.closeness
        with self.store.connect() as db:
            db.executemany("UPDATE events SET kind='zoom.summary',occurred_at='2026-10-0'||(1+id%9)||'T00:00:00+00:00' WHERE id=?", [(i,) for i in self.events[3::60]])
            plan = [r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + emb._IDS, emb._candidates(['work'], 'm', DIMS, False, None, None))]
        self.assertTrue(any('events_account_time (account_id=? AND occurred_at>? AND occurred_at<?)' in step for step in plan), plan)
        for kwargs in ({'kinds': ['zoom.summary']}, {'only_ids': self.events[9::70]}, {'days': ('2026-10-01', '2026-10-05')}, {'days': ('2026-09-01', '2026-09-02')}):
            read.clear()
            with patch.object(emb, 'closeness', lambda vector, blob: (read.append(1), once(vector, blob))[1]):
                found = self.search(probe, query='zzz', query_floor=-1.0, **kwargs)
            self.assertEqual(found, self.every_vector(probe, query='zzz', query_floor=-1.0, **kwargs), kwargs)
            self.assertEqual(bool(found), '2026-09-01' not in kwargs.get('days', ()))
            self.assertLess(len(read), 200)  # of 1,860

    def test_the_older_of_two_searches_side_by_side_keeps_the_index_and_an_older_database_does_not(self):
        """Its view ends before a vector saved since, that the other search already put in the index: it threw the whole
        index away, and every search read every vector until it was built again."""
        probe, builds, began, go, found = self.fake.topics[0], [], threading.Event(), threading.Event(), []
        self.search(probe, 'plan')
        (key, index), = emb.INDEXES.items()
        words, read = emb.fts_ids, emb.Index.read

        def slow(*args, **kwargs):
            if threading.current_thread().name == 'older':
                began.set(); go.wait(20)
            return words(*args, **kwargs)
        counted = lambda index, db, model, changed: (builds.append(1) if changed is None else None, read(index, db, model, changed))[1]
        look = lambda: emb.related(self.store.connect, SETTINGS, ['work', 'home'], (), 'plan', query_vector=probe)
        with patch.object(emb, 'fts_ids', slow), patch.object(emb.Index, 'read', counted):
            expected = look()
            older = threading.Thread(target=lambda: found.append(look()), name='older')
            older.start(); self.assertTrue(began.wait(20))
            before = index.seq
            with self.store.connect() as db:  # the best one of all is gone, another takes its vector
                best = max(self.events, key=lambda i: dict(expected).get(i) or 0)
                db.execute('DELETE FROM event_vectors WHERE event_id=?', (best,))
                db.execute('UPDATE event_vectors SET vector=? WHERE event_id=?', (emb.pack(probe), self.events[1]))
            self.assertEqual(look()[0][0], self.events[1])
            newer = index.seq
            go.set(); older.join(20)
            self.assertEqual((builds, emb.INDEXES[key] is index, index.seq), ([], True, newer))
            self.assertGreater(newer, before)
            ids = [i for i, _ in found[0]]
            self.assertGreaterEqual(len(set(ids) & {i for i, _ in expected}), len(expected) - 1)  # its own view, but for the one just gone
            with self.store.connect() as db:  # put back from before those: its changes counted less far
                db.execute('DELETE FROM event_vector_changes WHERE seq>?', (before,))
            look()
            self.assertEqual((len(builds), emb.INDEXES[key].seq), (1, before))

    def keys_held(self):
        """What the index holds, each key once, and what is stored."""
        index, = emb.INDEXES.values()
        held = sorted(key for key in index.keys if key >= 0)
        with self.store.connect() as db:
            stored = [r[0] << emb.SHIFT for r in db.execute('SELECT event_id FROM event_vectors')]
            stored += [(r[0] << emb.SHIFT) + r[1] + 1 for r in db.execute('SELECT event_id,seq FROM event_passages')]
        return held, sorted(stored)

    def change(self, some):
        with self.store.connect() as db:
            db.executemany('UPDATE event_vectors SET vector=? WHERE event_id=?', [(emb.pack(self.fake.vector()), i) for i in some])

    def test_many_changes_are_taken_in_in_portions_none_lost_and_none_twice(self):
        self.search(self.fake.vector(), 'plan')
        index, = emb.INDEXES.values()
        self.change(self.events[:500])
        self.change(self.events[300:700])
        with self.store.connect() as db:
            db.executemany('DELETE FROM event_vectors WHERE event_id=?', [(i,) for i in self.events[650:680]])
        with patch.object(emb, 'RELOAD_AT', 100), patch.object(emb.Index, 'read_all', side_effect=AssertionError('read again')):
            seen, size = [], len(index.keys)
            while not seen or seen[-1] != index.seq:
                seen.append(index.seq)
                self.search(self.fake.vector(), 'plan')
                self.assertEqual(len(index.keys), size)
        self.assertIs(emb.INDEXES[next(iter(emb.INDEXES))], index)
        self.assertGreater(len(seen), 8)
        self.assertEqual(*self.keys_held())
        self.assert_same(2)

    def test_while_it_is_read_again_searches_use_the_old_one(self):
        self.search(self.fake.vector(), 'plan')
        (key, old), = emb.INDEXES.items()
        self.change(self.events[:300])
        with self.store.connect() as db:  # the log no longer reaches back to what the index has
            db.execute('DELETE FROM event_vector_changes WHERE seq<=(SELECT max(seq)-10 FROM event_vector_changes)')
        go, build = threading.Event(), emb.build_index
        with patch.object(emb, 'INLINE', 100), patch.object(emb, 'build_index', lambda *a: (go.wait(20), build(*a))):
            for _ in range(3):
                sql = []
                with patch.object(emb, 'closeness', lambda vector, blob, real=emb.closeness: (sql.append(1), real(vector, blob))[1]):
                    self.assertTrue(self.search(self.fake.topics[0], 'plan'))
                self.assertTrue(sql)  # from the index, not every vector
                self.assertIs(emb.INDEXES[key], old)
            waiting = emb.BUILDING[key]
            go.set(); self.assertTrue(waiting.over.wait(20))
        self.assertIsNot(emb.INDEXES[key], old)
        self.assertEqual(*self.keys_held())
        self.assert_same(2)

    def test_a_read_of_changes_that_is_broken_off_leaves_the_index_and_is_done_again(self):
        self.search(self.fake.vector(), 'plan')
        (key, index), = emb.INDEXES.items()
        self.change(self.events[:60])
        put, times = type(index).put, []

        def broken(*args):
            times.append(1)
            if len(times) == 20:
                raise emb.sqlite3.OperationalError('interrupted')
            return put(*args)
        with patch.object(type(index), 'put', broken), self.assertRaises(emb.sqlite3.OperationalError):
            self.search(self.fake.vector(), 'plan')
        self.search(self.fake.vector(), 'plan')
        self.assertIs(emb.INDEXES[key], index)
        self.assertEqual(*self.keys_held())
        self.assert_same(2)

    def test_read_whole_it_takes_its_exact_room_in_portions_and_loses_nothing(self):
        """A big index that grew was in memory twice at its first search: 170 MB more, for a moment, on a small server."""
        for portion in (1, 7 * DIMS, emb.PORTION):
            with self.subTest(portion), patch.object(emb, 'PORTION', portion), self.store.connect() as db:
                index = (emb.SmallIndex if SETTINGS.get('program') else emb.FineIndex)(None, DIMS)
                index.read(db, 'm', None)
                now, keys = emb.signals(db), {i << emb.SHIFT for i in self.events} | {(i << emb.SHIFT) + s + 1 for i in self.events[:60] for s in range(6)}
                self.assertEqual((set(index.keys), len(index.keys), len(index.added)), (keys, len(keys), 0))
                self.assertEqual({len(column) for column in index.columns}, {len(keys)})
                self.assertEqual({key for key in index.keys[:index.first]}, {key for key in keys if key >> emb.SHIFT in now})

    def test_results_are_the_same_as_comparing_every_stored_vector_also_after_changes(self):
        reads = []
        real_read = emb.Index.read
        with patch.object(emb.Index, 'read', lambda index, db, model, changed: (reads.append(changed), real_read(index, db, model, changed))[1]):
            self.assert_same()
            self.assertEqual(reads[0], None)  # the first search reads them all, the next ones nothing
            self.assertEqual({tuple(r) if r is not None else None for r in reads[1:]}, {()})
            fake, events = self.fake, self.events
            with self.store.connect() as db:  # re-embedded, gone, a new version, new passages, a new signal
                db.executemany('UPDATE event_vectors SET vector=? WHERE event_id=?', [(emb.pack(fake.vector()), i) for i in events[300:340]])
                db.executemany('DELETE FROM event_vectors WHERE event_id=?', [(i,) for i in events[400:420]])
                db.executemany('DELETE FROM event_passages WHERE event_id=? AND seq=2', [(i,) for i in events[:30]])
                db.executemany('UPDATE events SET version=version+1 WHERE id=?', [(i,) for i in events[500:510]])
                db.executemany('INSERT INTO event_passages(event_id,seq,version,model,dims,start,chars,vector) VALUES(?,9,1,?,?,3000,80,?)',
                               [(i, 'm', DIMS, emb.pack(fake.vector())) for i in events[600:620]])
                db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) "
                           "VALUES('work','new','gmail.message','2026-11-02T00:00:00+00:00','plan 3','notes','{}','h','2026-11-02T00:00:00+00:00')")
                db.execute("INSERT INTO event_vectors(event_id,version,model,dims,vector) SELECT id,1,'m',?,? FROM events WHERE source_id='new'",
                           (DIMS, emb.pack(fake.topics[0])))
            reads.clear()
            self.assert_same(4)
            self.assertEqual(len(reads[0]), 40 + 20 + 30 + 20 + 1)  # only the changed signals again
            self.assertNotIn(None, reads)
            with self.store.connect() as db:  # another model: its own index, the first one's kept as it was
                db.executemany("INSERT INTO event_vectors(event_id,version,model,dims,vector) VALUES(?,1,'m2',?,?) "
                               "ON CONFLICT(event_id) DO UPDATE SET model='m2',vector=excluded.vector", [(i, DIMS, emb.pack(fake.vector())) for i in events[:200]])
            SETTINGS['model'] = 'm2'
            try:
                self.assert_same(2)
            finally:
                SETTINGS['model'] = 'm'
            self.assertEqual(sorted(k[1] for k in emb.INDEXES), ['m', 'm2'])

    def test_an_index_left_behind_by_the_change_log_reads_everything_again(self):
        probe = self.fake.vector()
        self.assertEqual(self.search(probe, 'plan'), self.every_vector(probe, 'plan'))
        with self.store.connect() as db, patch.object(emb, 'CHANGES_KEPT', 10):
            db.executemany('UPDATE event_vectors SET vector=? WHERE event_id=?', [(emb.pack(self.fake.vector()), i) for i in self.events[:50]])
            emb.trim_changes(db)
            self.assertEqual(db.execute('SELECT count(*) FROM event_vector_changes').fetchone()[0], 10)
        reads = []
        real_read = emb.Index.read
        with patch.object(emb.Index, 'read', lambda index, db, model, changed: (reads.append(changed), real_read(index, db, model, changed))[1]):
            self.assertEqual(self.search(probe, 'plan'), self.every_vector(probe, 'plan'))
        self.assertEqual(reads, [None])

    def test_vectors_it_cannot_hold_are_searched_by_reading_each(self):
        with self.store.connect() as db:
            db.execute('UPDATE event_vectors SET vector=? WHERE event_id=?', (emb.pack([0.5] * 4), self.events[1]))  # another length
        probe = self.fake.vector()
        reads = []
        real_read = emb.Index.read
        with patch.object(emb.Index, 'read', lambda index, db, model, changed: (reads.append(changed), real_read(index, db, model, changed))[1]):
            for _ in range(2):
                self.assertEqual(self.search(probe, 'plan'), self.every_vector(probe, 'plan'))
        self.assertEqual((emb.INDEXES, reads), ({}, [None]))  # tried once, not on every search

    def test_a_big_index_is_read_by_a_thread_while_searches_read_every_vector(self):
        probe, reads = self.fake.vector(), []
        real_read = emb.Index.read
        with patch.object(emb, 'INLINE', 1000), patch.object(emb, 'WAIT', 0), \
                patch.object(emb.Index, 'read', lambda index, db, model, changed: (reads.append(changed), real_read(index, db, model, changed))[1]):
            self.assertEqual(self.search(probe, 'plan'), self.every_vector(probe, 'plan'))
            for thread in threading.enumerate():
                if thread.name == 'meaning-index':
                    thread.join()
            self.assertEqual(([key[1:] for key in emb.INDEXES], reads), ([('m', DIMS)], [None]))
            self.assertEqual(self.search(probe, 'plan'), self.every_vector(probe, 'plan'))
            self.assertEqual(reads, [None, []])  # then kept current like any other


class SearchCost(unittest.TestCase):
    def test_visible_results_match_full_check_without_opening_all_candidates(self):
        benchmark = bool(os.environ.get('MACHINE_SEARCH_BENCH'))
        count = 115_000 if benchmark else 6_000
        with tempfile.TemporaryDirectory(dir=Path.cwd() if benchmark else None) as temp:
            store = machine_main.Store(Path(temp) / 'events.sqlite', protect=True)
            fake = Fake(79)
            probe = fake.topics[0]
            # Common words and plenty of marginal vectors. One concentrated vector used to inflate every bound.
            vectors = [emb.pack(fake.vector(topic=0, noise=0.35)) for _ in range(90)]
            vectors += [emb.pack(fake.vector(topic=0, noise=1.05)) for _ in range(350)]
            vectors += [emb.pack(fake.vector(topic=0, noise=2.6)) for _ in range(360)]
            vectors += [emb.pack(fake.vector(topic=1 + i % 11, noise=0.7)) for i in range(1024)]
            vectors.append(emb.pack([1.0] + [0.0] * (DIMS - 1)))
            with store.connect() as db:
                db.executemany("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) "
                               "VALUES('work',?,'gmail.message','2026-11-01T00:00:00+00:00',?,?,?,'h','2026-11-01T00:00:00+00:00')",
                               [(str(i), 'Routing memo', f'Report {i}: planning updates and schedules.',
                                 '{"thread_id":"t%d","snippet":"fixture %d"}' % (i, i)) for i in range(1, count + 1)])
                db.executemany("INSERT INTO event_vectors(event_id,version,model,dims,vector) VALUES(?,1,'m',?,?)",
                               ((i, DIMS, vectors[-1] if i == count else vectors[(i - 1) if i <= 800 else 800 + (i % 1024)])
                                for i in range(1, count + 1)))
            checks = unseals = 0
            factory_count = 0
            first, second = threading.Event(), threading.Event()
            real_open = message_seal.Sealer.open_any

            def opened(sealer, value):
                nonlocal unseals
                unseals += message_seal.is_sealed(value) or message_seal.is_sealed_json(value)
                return real_open(sealer, value)

            def visible(row):
                nonlocal checks
                checks += 1
                return row['id'] > 85 and row['id'] % 7 != 0

            def gate(db):
                nonlocal factory_count
                factory_count += 1
                return visible

            def search(**kwargs):
                return emb.related(store.connect, SETTINGS, ['work'], query='routing timetable', query_vector=probe,
                                   query_floor=0.2, limit=15, **kwargs)

            with store.connect() as db:
                allowed = [r['id'] for r in db.execute('SELECT * FROM events') if visible(r)]
            with patch.object(emb, 'held_index', lambda *args: contextlib.nullcontext()):
                expected = search(only_ids=allowed)
            with store.connect() as db:
                # Warm the index explicitly. The production large-index cold path builds in the background.
                index = emb.FineIndex(None, DIMS)
                index.refresh(db, 'm')
            path = Path(store.path)
            stat = path.stat()
            index.ident = (stat.st_dev, stat.st_ino)
            emb.keep_index((str(path), 'm', DIMS), index)
            try:
                checks = 0
                with patch.object(message_seal.Sealer, 'open_any', opened):
                    self.assertEqual(search(visible=gate), expected)
                self.assertEqual(factory_count, 1)
                self.assertLess(checks, 600)
                self.assertLess(unseals, 1950)
                self.assertTrue(expected and all(i > 85 for i, _ in expected))

                def delayed(db):
                    def check(row):
                        if not first.is_set():
                            first.set()
                            self.assertTrue(second.wait(5), 'another search was blocked by a visibility check')
                        return visible(row)
                    return check

                with ThreadPoolExecutor(max_workers=2) as pool:
                    waiting = pool.submit(search, visible=delayed)
                    try:
                        self.assertTrue(first.wait(5))
                        self.assertEqual(pool.submit(search, visible=gate).result(5), expected)
                    finally:
                        second.set()
                    self.assertEqual(waiting.result(5), expected)
                if benchmark:
                    import time
                    def measured():
                        start = time.monotonic()
                        self.assertEqual(search(visible=gate), expected)
                        return round(time.monotonic() - start, 3)
                    one = measured()
                    with ThreadPoolExecutor(max_workers=6) as pool:
                        six = list(pool.map(lambda _: measured(), range(6)))
                    print(f'{count} sealed vectors: {checks} total checks; one {one} s; six {six} s')
            finally:
                emb.INDEXES.clear()
