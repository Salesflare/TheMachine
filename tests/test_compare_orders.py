"""`"closeness_ranking": "compare"` (machine/search/compare_orders.py): search keeps today's order, and the Machine counts where the
messages an answer cites stood in today's order and in the new one. Numbers only. Made-up messages."""
import datetime as dt
import sqlite3
import unittest
from unittest import mock

import test_closeness_ranking as closeness
import test_search_ask as asks
from machine.search import compare_orders, embeddings

DAY = dt.date(2026, 12, 1)
COMPARE = {**closeness.OFF, 'closeness_ranking': 'compare'}
QUESTION = 'When is the meeting moved?'
MESSAGES = [('Brightwater ziet ons liever donderdag', 0.62)] + [(f'The meeting notes are ready {n}', 0.41) for n in range(12)]


class Orders(unittest.TestCase):
    search = closeness.ClosenessRanking.search

    def test_todays_order_stays_and_both_are_noted(self):
        today, new = self.search(QUESTION, MESSAGES, closeness.OFF), self.search(QUESTION, MESSAGES, closeness.ON)
        with compare_orders.question(COMPARE) as runs:
            self.assertEqual(self.search(QUESTION, MESSAGES, COMPARE), today)
        self.assertNotEqual(today, new)
        ((old, other, ms),) = runs
        self.assertEqual((len(old), len(other), old == other, ms >= 0), (10, 10, False, True))

    def test_nothing_is_worked_out_unless_it_was_asked_for(self):
        with mock.patch.object(embeddings, 'joined', side_effect=AssertionError('worked out')):
            self.search(QUESTION, MESSAGES, COMPARE)  # a search that is no question
            with compare_orders.question(closeness.OFF) as runs:
                self.search(QUESTION, MESSAGES, closeness.OFF)
        self.assertEqual(runs, [])

    def test_a_failing_comparison_leaves_the_search_as_it_is(self):
        with mock.patch.object(embeddings, 'words_share', side_effect=sqlite3.OperationalError('busy')), compare_orders.question(COMPARE) as runs:
            found = self.search(QUESTION, MESSAGES, COMPARE)
        self.assertEqual((found, runs), (self.search(QUESTION, MESSAGES, closeness.OFF), []))


class Counts(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)

    def note(self, runs, cited, day=DAY, unread=None):
        compare_orders.note(lambda: self.db, runs, cited, day, unread)

    def kept(self):
        return {what: n for what, n in self.db.execute('SELECT what,sum(count) FROM search_order_counts GROUP BY what')}

    def test_places_in_both_orders(self):
        self.note([([7, 8, 9, 10], [9, 8, 7], 25)], [9, 8, 10, 55], unread=True)  # 55 came in another way
        self.assertEqual(self.kept(), {'questions': 1, 'ms_30': 1, 'open': 1, 'unread': 1, 'cited:top3:first': 1, 'cited:top3:top3': 1,
                                       'cited:top10:none': 1, 'new_higher': 1, 'level': 1, 'today_higher': 1})
        self.note([([7], [7], 400)], [])
        kept = self.kept()
        self.assertEqual((kept['questions'], kept['uncited'], kept['ms_more'], kept['open']), (2, 1, 1, 1))
        shown = compare_orders.report(self.db)
        self.assertIn("in the first 3: today's order 2 of 3, the new one 2 of 3", shown)
        self.assertIn('1 of 1 questions', shown)

    def test_it_ends_by_itself_and_old_days_go(self):
        self.note([([1], [1], 1)], [1])
        self.note([([1], [1], 1)], [1], DAY + dt.timedelta(days=compare_orders.MOST_DAYS))
        self.assertEqual(self.kept()['questions'], 1)
        self.note([([1], [1], 1)], [1], DAY + dt.timedelta(days=compare_orders.KEEP_DAYS + 1))
        self.assertEqual(self.kept(), {})
        with mock.patch.object(compare_orders, 'ENOUGH', 2):
            for _ in range(4):
                self.note([([1], [1], 1)], [1])
        self.assertEqual(self.kept()['questions'], 2)

    def test_nothing_counted_yet(self):
        self.assertIn('Nothing counted yet', compare_orders.report(self.db))


class Asked(unittest.TestCase):
    """The whole way: a question in search, answered from today's order."""
    add, ask = asks.SearchAsk.add, asks.SearchAsk.ask

    def setUp(self):
        asks.SearchAsk.setUp(self)
        self.app.config = {**asks.CONFIG, 'embeddings': {'url': 'http://embed.invalid', 'model': 'm', 'dims': 2, 'closeness_ranking': 'compare'}}
        near = lambda text: [1.0, 0.0] if 'pilot' in text.casefold() else [0.6, 0.8]  # noqa: E731
        patch = mock.patch.object(embeddings, 'embed', side_effect=lambda settings, texts, timeout=120: [near(t) for t in texts])
        patch.start()
        self.addCleanup(patch.stop)
        embeddings.embed_pending(self.store.connect, embeddings.settings(self.app.config), 16)

    def kept(self):
        with self.store.connect() as db:
            if not db.execute("SELECT 1 FROM sqlite_master WHERE name='search_order_counts'").fetchone():
                return []
            return [tuple(r) for r in db.execute('SELECT day,what,count FROM search_order_counts')]

    def test_a_question_leaves_numbers_and_nothing_else(self):
        found = self.ask('what did kim say about the pilot?', 'work')
        self.assertEqual([s['title'] for s in found['sources']], ['Pilot timing'])
        kept = self.kept()
        names = {'questions', 'open', 'unread', 'uncited', 'level', 'new_higher', 'today_higher', *(n for _, n in compare_orders.STEPS)}
        places = {n for _, n in compare_orders.PLACES} | {'none'}
        for day, what, count in kept:
            self.assertRegex(day, r'^\d{4}-\d\d-\d\d$')
            self.assertTrue(what in names or (what.startswith('cited:') and set(what.split(':')[1:]) <= places), what)
            self.assertIsInstance(count, int)
        self.assertIn(('questions', 1), [r[1:] for r in kept])
        self.assertEqual(sum(n for _, what, n in kept if what.startswith('cited:')), 1)

    def test_a_failing_count_never_costs_the_answer(self):
        with mock.patch.object(compare_orders, 'note', side_effect=sqlite3.OperationalError('locked')):
            self.assertEqual(self.ask('what did kim say about the pilot?', 'work')['answer'], 'Kim said the pilot moves to March.')
        self.assertEqual(self.kept(), [])

    def test_off_counts_nothing(self):
        self.app.config['embeddings'].pop('closeness_ranking')
        self.ask('what did kim say about the pilot?', 'work')
        self.assertEqual(self.kept(), [])


if __name__ == '__main__':
    unittest.main()
