"""The small storage of the program's vectors (8 bits a value, sealed where messages are) and its index in two bits a value
(embeddings.SmallIndex): the same results as comparing every stored vector, gone when the message is, and nothing of it without
the program."""
import contextlib
import math
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
from machine import message_seal
from machine.store import seal_all
from machine.graph import core as graph
from machine.search import embeddings as emb, recall_index
from machine.store import core, events
from tests import test_embedding_index as big
from tests.test_embedding_index import DIMS, Fake

SMALL = {'program': '/nowhere/program', 'file': 'model', 'model': 'm', 'dims': DIMS}


class SmallSearch(big.Search):
    """Every test of the big index, with the small storage and index."""
    def setUp(self):
        for patched in (patch.dict(big.SETTINGS, SMALL), patch.object(emb, 'pack', emb.pack_small)):
            patched.start(); self.addCleanup(patched.stop)
        super().setUp()

    def tearDown(self):
        self.assertFalse([index for index in emb.INDEXES.values() if type(index) is not emb.SmallIndex])

    def test_a_mix_with_vectors_stored_as_floats_is_searched_alike(self):
        with self.store.connect() as db:
            for i in self.events[::2]:
                blob = db.execute('SELECT vector FROM event_vectors WHERE event_id=?', (i,)).fetchone()[0]
                db.execute('UPDATE event_vectors SET vector=? WHERE event_id=?', (emb.struct.pack(f'<{DIMS}f', *emb.unpack(blob)), i))
        self.assert_same(3)

    def test_hidden_ones_do_not_push_others_out(self):
        probe, shown = self.fake.topics[0], set(self.events[::50])
        look = lambda db: lambda row: row['id'] in shown
        with patch.object(emb, 'FIRST', 20), patch.object(emb, 'TAIL', 5):
            found = self.search(probe, query='zzz', visible=look, query_floor=-1.0)
        self.assertTrue(found and {hit[0] for hit in found} <= shown)
        self.assertEqual(found, self.every_vector(probe, query='zzz', visible=look, query_floor=-1.0))


class Codes(unittest.TestCase):
    def filled(self, fake, n):
        index, rows = emb.SmallIndex(None, DIMS), [fake.vector() for _ in range(n)]
        for i, vector in enumerate(rows):
            index.put(i << emb.SHIFT, emb.pack_small(vector))
        return index, rows

    def best(self, index, probe, most):
        return index.bounds([(probe, 0)], set()).best(most)[0]

    def test_the_closest_ones_are_among_the_best_codes(self):
        fake = Fake(1)
        index, rows = self.filled(fake, 2000)
        for _ in range(8):
            probe = fake.vector()
            exact = sorted(range(len(rows)), key=lambda i: -math.sumprod(probe, rows[i]))[:10]
            self.assertLessEqual(len(set(exact) - {key >> emb.SHIFT for key in self.best(index, probe, 100)}), 1)

    def test_a_deleted_vector_leaves_nothing_and_its_slot_is_used_again(self):
        fake = Fake(4)
        index, _ = self.filled(fake, 40)
        probe = fake.vector()
        before = index.bounds([(probe, 0)], set())
        with contextlib.closing(emb.sqlite3.connect(':memory:')) as db:
            db.execute('CREATE TABLE event_vectors(event_id,model,dims,vector)')
            db.execute('CREATE TABLE event_passages(event_id,seq,model,dims,vector)')
            index.read(db, 'm', [3, 17])
        self.assertEqual([bytes(c[slot] for c in index.columns) for slot in (3, 17)], [bytes(index.width)] * 2)
        self.assertEqual({key >> emb.SHIFT for key in self.best(index, probe, 40)}, set(range(40)) - {3, 17})
        self.assertEqual(len(before.best(40)[0]), 40)  # a search under way keeps what it began with
        for n in range(6):
            index.put((40 + n) << emb.SHIFT, emb.pack_small(probe if n == 0 else fake.vector()))
        self.assertEqual(len(index.keys), 44)
        self.assertEqual(self.best(index, probe, 1), [40 << emb.SHIFT])

    def test_memory_is_two_bits_a_value_and_a_key(self):
        index, _ = self.filled(Fake(2), 1000)
        self.assertEqual(index.held() + index.keys.itemsize * len(index.keys), 1000 * (DIMS // 4 + 8))

    def test_both_forms_give_the_same_and_a_sealed_one_is_never_read_as_either(self):
        fake, sealer = Fake(5), message_seal.Sealer(b'k' * 32)
        vector, probe = fake.vector(), fake.vector()
        old, new = emb.pack(vector), emb.pack_small(vector)
        self.assertEqual((emb.dims_of(old), emb.dims_of(new), len(new)), (DIMS, DIMS, DIMS + 5))
        for blob in (old, new):
            self.assertAlmostEqual(emb.closeness(probe, blob), math.sumprod(probe, vector), places=2)
            self.assertAlmostEqual(emb.closeness(probe, blob), emb.cosine(probe, emb.unpack(blob)), places=5)
        self.assertEqual(emb.code(old), emb.code(new))
        for odd in ([1.0], [0.6, 0.8], [0.0] * 4, [.1] * 7):  # small sizes in tests, and a vector of zeros
            small = emb.pack_small(odd)
            self.assertEqual([round(x, 2) for x in emb.unpack(small)], odd)
            sealed = sealer.seal_vector(small)
            self.assertEqual((sealer.open_any(sealed), emb.dims_of(sealed)), (small, -1))
            with self.assertRaises(message_seal.SealError):
                sealer.open_any(sealed[:-1] + bytes([sealed[-1] ^ 1]))
        self.assertEqual(sealer.open_any(old), old)


class Stored(unittest.TestCase):
    """What is on disk after the app's own writes."""
    def setUp(self):
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        self.path, self.fake = Path(temp.name) / 'events.sqlite', Fake(6)
        for kept in (emb.INDEXES, emb.FAILED, emb.BUILDING):
            kept.clear(); self.addCleanup(kept.clear)
        answers = patch.object(emb, 'request', side_effect=lambda settings, texts, timeout=120: [self.fake.vector() for _ in texts])
        answers.start(); self.addCleanup(answers.stop)

    def store(self, protect, settings, events=3):
        store = machine_main.Store(self.path, protect=protect)
        with store.connect() as db:
            db.executemany("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) "
                           "VALUES('work',?,'meeting.transcript','2026-11-01T00:00:00+00:00','plan',?,'{}','h','2026-11-01T00:00:00+00:00')",
                           [(str(i), f'Ann: item {i}. ' * 200) for i in range(events)])
        emb.embed_pending(store.connect, settings)
        emb.passage_pass(store.connect, settings)
        return store

    def lengths(self):
        with contextlib.closing(emb.sqlite3.connect(self.path)) as db:  # no key: what lies on disk
            return {len(r[0]) for table in ('event_vectors', 'event_passages') for r in db.execute(f'SELECT vector FROM {table}')}

    def test_with_a_server_of_the_persons_own_nothing_changes(self):
        for protect in (False, True):
            with self.subTest(protect), tempfile.TemporaryDirectory() as folder:
                self.path = Path(folder) / 'events.sqlite'
                self.store(protect, {'url': 'http://127.0.0.1:9', 'model': 'm', 'dims': DIMS})
                self.assertEqual(self.lengths(), {4 * DIMS})

    def test_sealed_where_messages_are_and_back(self):
        store = self.store(True, SMALL)
        self.assertEqual(self.lengths(), {DIMS + 5 + 38})
        with store.connect() as db:
            ids = [r[0] for r in db.execute('SELECT id FROM events')]
            before = {r[0]: r[1] for r in db.execute('SELECT event_id,vector FROM event_vectors')}
            self.assertEqual({len(b) for b in before.values()}, {DIMS + 5})  # its own rows open them
            self.assertEqual({i: tuple(v) for i, v in graph.load_vectors(db, set(ids), SMALL).items()},
                             {i: tuple(emb.array.array('f', emb.unpack(b))) for i, b in before.items()})
            seal_all.unprotect(db)
        self.assertEqual(self.lengths(), {DIMS + 5})
        with store.connect() as db:
            seal_all.protect(db)
        self.assertEqual(self.lengths(), {DIMS + 5 + 38})
        with store.connect() as db:
            self.assertEqual({r[0]: r[1] for r in db.execute('SELECT event_id,vector FROM event_vectors')}, before)
        found = emb.related(store.connect, SMALL, ['work'], [ids[0]], floor=-1.0)
        self.assertEqual({hit[0] for hit in found}, set(ids[1:]))

    def test_forgetting_a_message_leaves_no_vector_on_disk_or_in_memory(self):
        for protect in (False, True):
            with self.subTest(protect), tempfile.TemporaryDirectory() as folder:
                self.path = Path(folder) / 'events.sqlite'
                store = self.store(protect, SMALL)
                with contextlib.closing(emb.sqlite3.connect(self.path)) as raw:
                    gone = [r[0] for table in ('event_vectors', 'event_passages') for r in raw.execute(f'SELECT vector FROM {table} WHERE event_id=1')]
                self.assertGreater(len(gone), 1)
                search = lambda: {hit[0] for hit in emb.related(store.connect, SMALL, ['work'], query='item', query_floor=-1.0)}
                self.assertIn(1, search())
                with store.connect() as db:
                    db.execute("UPDATE events SET deleted=1,title='',body='' WHERE id=1")
                    emb.forget(db, 1)
                self.assertNotIn(1, search())
                index, = emb.INDEXES.values()
                self.assertFalse([key for key in index.keys if key >> emb.SHIFT == 1])
                with store.connect() as db:
                    db.execute('PRAGMA wal_checkpoint(TRUNCATE)')
                on_disk = b''.join(f.read_bytes() for f in Path(folder).iterdir() if f.is_file())
                self.assertFalse([blob for blob in gone if blob[8:40] in on_disk])
                emb.INDEXES.clear()

    def test_an_excluded_message_leaves_the_index_too(self):
        store = self.store(False, SMALL)
        search = lambda: {hit[0] for hit in emb.related(store.connect, SMALL, ['work'], query='item', query_floor=-1.0)}
        self.assertEqual(search(), {1, 2, 3})
        with store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            core.exclude_sources(db, 'work', ['2'], 'excluded')  # not the last one read in, so the log of changes ends as before
        self.assertEqual(search(), {1, 2})
        index, = emb.INDEXES.values()
        self.assertFalse([key for key in index.keys if key >> emb.SHIFT == 3])

    def test_removed_meeting_notes_leave_no_vector(self):
        store = self.store(False, SMALL)
        with store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            events.save_meeting_notes(db, ('remove', 1))
            self.assertEqual([db.execute(f'SELECT count(*) FROM {table} WHERE event_id=1').fetchone()[0] for table in ('event_vectors', 'event_passages')], [0, 0])

    def test_the_engines_notes_wait_for_a_program_that_fails_on_everything(self):
        store = self.store(False, SMALL, events=0)
        folder = Path(self.path).parent / 'workspace'; folder.mkdir()
        (folder / 'MEMORY.md').write_text('# Trip\n\nThe hotel is near the station.\n')
        with patch.object(emb, 'request', side_effect=emb.EmbeddingError('ended')), contextlib.suppress(emb.EmbeddingError):
            for _ in range(3):
                recall_index.step(store.connect, folder, False, SMALL)
        for _ in range(3):
            recall_index.step(store.connect, folder, False, SMALL)
        with store.connect() as db:
            self.assertEqual([len(r[0]) for r in db.execute('SELECT vector FROM recall_vectors')], [DIMS + 5])

    def test_the_engines_notes_and_chats_keep_the_same_form(self):
        store = self.store(True, SMALL, events=0)
        folder = Path(self.path).parent / 'workspace'; folder.mkdir()
        (folder / 'MEMORY.md').write_text('# Trip\n\nThe hotel is near the station.\n')
        for _ in range(3):
            recall_index.step(store.connect, folder, False, SMALL)
        with contextlib.closing(emb.sqlite3.connect(self.path)) as raw:
            self.assertEqual({len(r[0]) for r in raw.execute('SELECT vector FROM recall_vectors')}, {DIMS + 5 + 38})


if __name__ == '__main__':
    unittest.main()
