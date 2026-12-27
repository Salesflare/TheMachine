"""The vector of what a to-do is about (machine/search/asked_vectors.py): one request for a start's rules and facts, none
when it was asked for before."""
import contextlib
import sqlite3
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch
import deletion_reach
import machine.main as machine_main
from machine import message_seal
from machine.store import seal_all

from machine.search import asked_vectors, embeddings

SETTINGS = {'url': 'http://127.0.0.1:9', 'model': 'm', 'dims': 4}


class Asked(unittest.TestCase):
    def setUp(self):
        self.texts, self.fails, self.wait = [], None, 0
        patcher = patch.object(embeddings, 'embed', self.embed)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.vectors = asked_vectors.AskedVectors()

    def embed(self, settings, texts, timeout=15):
        self.texts.append(list(texts))
        time.sleep(self.wait)
        if self.fails:
            raise embeddings.EmbeddingError(self.fails)
        return [[float(len(t)), 0.0, 0.0, 1.0] for t in texts]

    def both(self):
        """Two parts of one start that ask for the same text at once: what each got."""
        self.wait, out = .3, []

        def ask():
            with embeddings.preparing(), embeddings.watched() as failures:
                try:
                    out.append(self.vectors.get(SETTINGS, 'what it is about', 15))
                except embeddings.EmbeddingError as error:
                    out.append((str(error), list(failures)))
        threads = [threading.Thread(target=ask) for _ in range(2)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        return out

    def test_two_at_once_are_one_request(self):
        first, second = self.both()
        self.assertEqual(first, second)
        self.assertEqual(len(self.texts), 1)
        self.vectors.get(SETTINGS, 'what it is about', 15)
        self.assertEqual(len(self.texts), 1)

    def test_a_failure_is_both_theirs_and_isnt_kept(self):
        self.fails = 'timeout'
        out = self.both()
        self.assertEqual([o[0] for o in out], ['timeout', 'timeout'])
        self.assertTrue(any(o[1] == ['timeout'] for o in out))  # the one that waited says so too: what it read isn't kept for the press
        self.fails = None
        self.assertEqual(self.vectors.get(SETTINGS, 'what it is about', 15)[0], 16.0)

    def test_other_words_or_another_model_ask_again(self):
        self.vectors.get(SETTINGS, 'one', 15)
        self.vectors.get(SETTINGS, 'other', 15)
        self.vectors.get({**SETTINGS, 'model': 'new'}, 'one', 15)
        self.vectors.get({**SETTINGS, 'dims': 8}, 'one', 15)
        self.vectors.get({'program': 'p', 'file': 'f', 'model': 'm', 'dims': 4}, 'one', 15)  # a server's vector is never the program's
        self.assertEqual(len(self.texts), 5)

    def test_ahead_a_few_at_a_time(self):
        texts = [f'to-do {i}' for i in range(6)]
        self.assertEqual([self.vectors.ahead(SETTINGS, texts) for _ in range(3)], [4, 2, 0])
        self.assertEqual([len(t) for t in self.texts], [4, 2])

    def test_only_so_many_are_kept(self):
        for i in range(asked_vectors.KEPT + 5):
            self.vectors.put(SETTINGS, str(i), [1.0])
        self.assertEqual(len(self.vectors.kept), asked_vectors.KEPT)


class Start(Asked):
    def test_a_start_after_the_background_pass_asks_nothing(self):
        with tempfile.TemporaryDirectory() as temp:
            store = machine_main.Store(Path(temp) / 'events.sqlite')
            store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': '2026-10-09T10:00:00+00:00',
                                            'title': 'A subject', 'body': 'Original', 'metadata': {}, 'deleted': False}])
            sid = store.suggest('facts', 'Check the vendor', 'Body', [1])['id']
            store.decide(sid, 'other', 'a note from the owner', 'owner-note', 'dashboard')
            for text in ('Vendor newsletters can wait a week.', 'The office closes at five.'):
                store.remember_fact(text, 'owner-note', quote='a note from the owner')
            store.embed_new_facts(SETTINGS)
            with store.connect() as db:
                db.execute("UPDATE suggestions SET status='pending'")
            self.assertEqual(store.asked_ahead(SETTINGS), 1)
            self.texts.clear()
            picked = store.facts_for(sid, 'fact', SETTINGS, all_under=0, floor=-1)
            self.assertIn('newsletters', picked)
            self.assertEqual(self.texts, [])


class Kept(Asked):
    """The open to-dos' vectors are still there after a restart."""
    def setUp(self):
        super().setUp()
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'events.sqlite'
        self.store = machine_main.Store(self.path)
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': '2026-10-09T10:00:00+00:00',
                                             'title': 'A subject', 'body': 'Original', 'metadata': {}, 'deleted': False}])
        self.ids = [self.store.suggest(f'key{n}', f'Check vendor {n}', 'Body', [1])['id'] for n in range(3)]

    def ahead(self, store):
        while store.asked_ahead(SETTINGS, lambda db, todo: f'notes of {todo}'):
            pass

    def rows(self):
        with self.store.connect() as db:
            return {(r[0], r[1]) for r in db.execute('SELECT suggestion_id,kind FROM todo_vectors')}

    def about(self, store, todo):
        with store.connect() as db:
            card, text = store.asked_of(db, todo)
        return embeddings.document(card['title'], text)

    def test_nothing_is_asked_again_after_a_restart(self):
        self.ahead(self.store)
        self.assertEqual(self.rows(), {(i, kind) for i in self.ids for kind in asked_vectors.KINDS})
        had = [self.store.asked_vectors.held(SETTINGS, t) for t in (self.about(self.store, self.ids[0]), f'notes of {self.ids[0]}')]
        self.texts.clear()
        again = machine_main.Store(self.path)
        self.assertEqual([tuple(v) for v in had], [tuple(again.asked_vectors.held(SETTINGS, t)) for t in (self.about(again, self.ids[0]), f'notes of {self.ids[0]}')])
        self.ahead(again)
        self.assertEqual(self.texts, [])
        self.assertIsNone(again.asked_vectors.held({**SETTINGS, 'model': 'new'}, self.about(again, self.ids[0])))

    def test_a_closed_or_deleted_to_do_takes_its_own(self):
        self.ahead(self.store)
        self.store.decide(self.ids[0], 'reject', '', 'no', 'dashboard')
        self.assertEqual({i for i, _ in self.rows()}, set(self.ids[1:]))
        self.ahead(self.store)
        self.assertEqual({i for i, _ in self.rows()}, set(self.ids[1:]))
        with self.store.connect() as db:
            deletion_reach.gone(db, 'todo', [self.ids[1]])
        self.assertEqual({i for i, _ in self.rows()}, {self.ids[2]})

    def test_other_words_take_the_place_of_the_old_ones_and_only_the_newest_to_dos_have_them(self):
        self.ahead(self.store)
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET title='Another matter' WHERE id=?", (self.ids[0],))
        self.ahead(self.store)
        self.assertEqual(len(self.rows()), 6)
        self.assertIsNotNone(machine_main.Store(self.path).asked_vectors.held(SETTINGS, self.about(self.store, self.ids[0])))
        with patch.object(asked_vectors, 'AHEAD', 1):
            self.ahead(self.store)
        self.assertEqual(len(self.rows()), 2)

    def test_sealed_where_messages_are(self):
        self.store = machine_main.Store(self.path, protect=True)
        self.ahead(self.store)

        def raw():
            with contextlib.closing(sqlite3.connect(self.path)) as db:
                return [r[0] for r in db.execute('SELECT vector FROM todo_vectors')]
        sealed = lambda: [blob.startswith(message_seal.VECTOR_MAGIC) for blob in raw()]
        self.assertEqual(sealed(), [True] * 6)
        again = machine_main.Store(self.path)
        self.assertIsNotNone(again.asked_vectors.held(SETTINGS, self.about(again, self.ids[0])))
        for work, is_sealed in ((seal_all.unprotect, False), (seal_all.protect, True)):  # and back, as message protection goes off and on
            with again.connect() as db:
                work(db)
                found = asked_vectors.AskedVectors()
                found.load(db)
            self.assertEqual(sealed(), [is_sealed] * 6)
            self.assertIsNotNone(found.held(SETTINGS, self.about(again, self.ids[0])))


if __name__ == '__main__':
    unittest.main()
