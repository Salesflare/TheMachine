"""The vector of what a to-do is about (machine/search/asked_vectors.py): one request for a start's rules and facts, none
when it was asked for before."""
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch
import machine.main as machine_main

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


if __name__ == '__main__':
    unittest.main()
