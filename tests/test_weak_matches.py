"""The owner's search lists what has to do with the words typed, not every message with one of them (embeddings.weak)."""
import unittest

import test_graph as tg
from machine.search import embeddings
from test_search_ask import CONFIG, work_mail


class WeakMatches(unittest.TestCase):
    add = tg.Graph.add

    def setUp(self):
        tg.Graph.setUp(self)
        self.app.config = CONFIG
        self.add(work_mail(1, 'Kim Vale <kim@initech.example>', 'Pilot timing', 'The pilot moves to March, budget unchanged.'),
                 work_mail(2, 'Lee Park <lee@initech.example>', 'Lunch', 'Lunch in March?'),
                 work_mail(3, 'Shop News <news@shop.example>', 'Spring offers', 'New garden chairs in March, free delivery on every order.'),
                 work_mail(4, 'Ira Moss <ira@moss.example>', 'Papers', 'The signed invoices are in the folder.'),
                 *(work_mail(5 + n, 'News <news@daily.example>', f'Daily {n}', 'What happened today, in March and before.') for n in range(6)))

    def listed(self, query, **more):
        rows = self.app.action('events', {'account_ids': ['all'], 'query': query, 'semantic': True, 'full': True, 'weigh': True, **more}, owner_dashboard=True)
        return [(r['title'], bool(r.get('weak'))) for r in rows]

    def test_a_few_words_list_only_what_has_most_of_them(self):
        self.assertEqual(self.listed('pilot march'), [('Pilot timing', False)])
        self.assertEqual(self.listed('giraffe march'), [])  # only a common word of it is anywhere
        self.assertEqual(self.listed('spring march giraffe'), [])

    def test_who_sent_it_other_endings_and_a_word_half_typed_count(self):
        self.assertIn(('Pilot timing', False), self.listed('vale march'))
        self.assertIn(('Papers', False), self.listed('signed invoice'))
        self.assertIn(('Spring offers', False), self.listed('garden cha'))

    def test_a_sentence_keeps_them_and_says_which_are_weak(self):
        found = dict(self.listed('when does the pilot move to march'))
        self.assertFalse(found['Pilot timing'])
        self.assertTrue(found['Lunch'])

    def test_only_the_owners_own_search(self):
        self.assertGreater(len(self.listed('giraffe march', weigh=False)), 3)  # what an agent reads stays as it was

    def test_close_in_meaning_is_never_weak(self):
        with self.store.connect() as db:
            rows = [dict(r) for r in db.execute("SELECT * FROM events WHERE title='Lunch'")]
            self.assertEqual(embeddings.weak(db, 'pilot kickoff', rows, {rows[0]['id']: .9}), set())
            self.assertEqual(embeddings.weak(db, 'pilot kickoff', rows, {rows[0]['id']: .41}), {rows[0]['id']})

    def test_only_the_newest_are_counted_and_the_rest_follows(self):
        with self.store.connect() as db:
            whole = embeddings.words_weigh(db, 'march vale')
            for newest in (3, 5):  # March is in nearly all, Vale in one
                some = embeddings.words_weigh(db, 'march vale', newest)
                self.assertAlmostEqual(some['march'], whole['march'], delta=.4)
                self.assertEqual(some['vale'], whole['vale'])  # fewer than it counts: exact
            asked = []
            db.set_trace_callback(asked.append)
            embeddings.words_weigh(db, 'march', 3)
            db.set_trace_callback(None)
        self.assertTrue(any('LIMIT 1 OFFSET 2' in q for q in asked) and not any('count(*)' in q for q in asked), asked)

    def test_a_few_words_or_a_sentence(self):
        for text, few in (('pilot march', True), ('Q4 plan', True), ('when is the pilot', False), ('invoice?', False), ('請求書', True), ('来週の会議は何時に始まりますか', False), ('', True)):
            self.assertEqual(embeddings.few_words(text), few, text)


if __name__ == '__main__':
    unittest.main()
