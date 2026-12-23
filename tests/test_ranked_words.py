"""The keyword ranking over a large history (embeddings.fts_ids): every match is ranked, whichever words are common."""
import random
import tempfile
import unittest
from pathlib import Path

import message_seal
from machine.main import Store
from machine.search import embeddings

COMMON, OFTEN, RARE = 'budget', 'garden', 'zebra'


class RankedWords(unittest.TestCase):
    PROTECT = None

    def store(self, count, rare=40):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        store, rnd = Store(Path(temp.name) / 'events.sqlite', protect=self.PROTECT), random.Random(3)
        with_rare = set(rnd.sample(range(count), rare))
        store.commit_page('a', {}, [{
            'account_id': 'a', 'source_id': f's{n}', 'kind': 'slack.message' if n % 100 == 0 else 'gmail.message', 'occurred_at': '2026-05-01T09:00:00+00:00', 'title': f'Message {n}',
            'body': ' '.join([COMMON] * (rnd.random() < .8) + [OFTEN] * (rnd.random() < .3) + [RARE] * (n in with_rare) + ['filler'] * rnd.randrange(1, 40)),
            'metadata': {}, 'deleted': False} for n in range(count)])
        return store

    def every(self, db, query, more=''):
        """Every match ranked, as it is with few matches."""
        return [r[0] for r in db.execute('SELECT rowid FROM event_search WHERE event_search MATCH ?' + more + ' ORDER BY rank',
                                         (message_seal.match(db, query.split(), ' OR '),))]

    def test_few_matches_are_all_ranked(self):
        with self.store(300).connect() as db:
            for query in (COMMON, f'{COMMON} {RARE} {OFTEN}'):
                self.assertEqual(embeddings.fts_ids(db, ['a'], query, 30), self.every(db, query)[:30])

    def test_only_common_words_still_rank_every_match(self):
        with self.store(1500).connect() as db:
            for query in (COMMON, f'{COMMON} {OFTEN}', f'{COMMON} {OFTEN} nowhere'):
                with self.subTest(query):
                    self.assertEqual(embeddings.fts_ids(db, ['a'], query, 30), self.every(db, query)[:30])

    def test_an_old_message_with_both_common_words_is_found(self):
        store = self.store(1500, rare=0)
        store.commit_page('a', {}, [{'account_id': 'a', 'source_id': f'n{n}', 'kind': 'gmail.message', 'occurred_at': '2026-05-02T09:00:00+00:00', 'title': 'Later',
                                     'body': f'{COMMON} ' + 'filler ' * 30, 'metadata': {}, 'deleted': False} for n in range(300)])
        with store.connect() as db:
            old = db.execute("SELECT max(id) FROM events WHERE source_id LIKE 's%'").fetchone()[0]
            self.assertTrue(all(i <= old for i in embeddings.fts_ids(db, ['a'], f'{COMMON} {OFTEN}', 10)))

    def test_a_narrow_search_still_finds_all_it_did(self):
        with self.store(1500).connect() as db:
            slack = {r[0] for r in db.execute("SELECT id FROM events WHERE kind='slack.message'")}
            wanted = [i for i in self.every(db, f'{COMMON} {RARE}') if i in slack]
            self.assertGreater(len(wanted), 5)
            self.assertEqual(embeddings.fts_ids(db, ['a'], f'{COMMON} {RARE}', 30, kinds=['slack.message']), wanted[:30])
            self.assertEqual(embeddings.fts_ids(db, ['a'], f'{COMMON} {RARE}', 30, visible=lambda r: r['id'] in slack), wanted[:30])
            self.assertEqual(embeddings.fts_ids(db, ['a'], f'{COMMON} {RARE}', 30, only_ids=wanted[:3]), wanted[:3])

    def test_what_is_not_asked_costs_no_index(self):
        """The conditions stand in one fixed text, NULL when not asked: still the words choose the messages, each read by its id."""
        with self.store(300).connect() as db:
            for sql in (embeddings.FOUND_RANKED, embeddings.FOUND_NEWEST):
                plan = [r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql, dict.fromkeys(
                    ('words', 'accounts', 'signals', 'kinds', 'ids', 'since', 'until', 'browsed_since', 'browsed_until', 'skip', 'limit')))]
                self.assertIn('SEARCH e USING INTEGER PRIMARY KEY (rowid=?)', plan)
                self.assertFalse([step for step in plan if step.startswith('SCAN e ')], plan)

    def test_a_sign_alone_is_no_word(self):
        with self.store(300).connect() as db:
            self.assertEqual(len(embeddings.fts_ids(db, ['a'], f'{RARE} __ {COMMON}', 30)), 30)


class SealedRankedWords(RankedWords):
    """The same on a protected store, where the word index holds hashes."""
    PROTECT = True


if __name__ == '__main__':
    unittest.main()
