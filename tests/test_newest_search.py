"""Search as you type on the server (machine/web/newest.py): of one page's searches one runs and only the newest waits."""
import threading
import unittest

from machine.web import newest

PAGE = 'abcd1234.'


class NewestSearch(unittest.TestCase):
    def setUp(self):
        self.searches, self.ran, self.free = newest.Newest(), [], threading.Event()
        self.addCleanup(self.free.set)

    def search(self, turn, kind='', hold=False):
        started = threading.Event()

        def run():
            with self.searches.turn(turn, kind) as go:
                if go:
                    self.ran.append(turn)
                started.set()
                if go and hold:
                    self.free.wait(20)
        thread = threading.Thread(target=run, daemon=True)
        thread.start()
        return thread, started

    def waits_as(self, n):
        with self.searches.change:
            self.assertTrue(self.searches.change.wait_for(lambda: self.searches.latest.get((PAGE[:-1], '')) == n, 20))

    def test_typed_over_searches_are_never_started(self):
        first, started = self.search(PAGE + '1', hold=True)
        self.assertTrue(started.wait(20))
        later = []
        for n in range(2, 11):
            later.append(self.search(PAGE + str(n))[0])
            self.waits_as(n)
        for thread in later[:-1]:  # let go at once, while the first still runs
            thread.join(20)
            self.assertFalse(thread.is_alive())
        self.assertEqual(self.ran, [PAGE + '1'])
        self.free.set()
        for thread in (first, later[-1]):
            thread.join(20)
        self.assertEqual(self.ran, [PAGE + '1', PAGE + '10'])

    def test_an_older_one_that_comes_late_is_not_started(self):
        for turn in ('5', '4'):
            self.search(PAGE + turn)[0].join(20)
        self.assertEqual(self.ran, [PAGE + '5'])

    def test_other_pages_kinds_and_searches_without_a_turn_never_wait(self):
        _, started = self.search(PAGE + '1', hold=True)
        self.assertTrue(started.wait(20))
        for turn, kind in (('other123.1', ''), (PAGE + '1', 'words'), ('', ''), (None, ''), ('not a turn', '')):
            thread, _ = self.search(turn, kind)
            thread.join(20)
            self.assertFalse(thread.is_alive(), turn)
        self.assertEqual(len(self.ran), 6)

    def test_a_search_that_breaks_lets_the_next_one_run(self):
        with self.assertRaises(ValueError), self.searches.turn(PAGE + '1'):
            raise ValueError
        self.search(PAGE + '2')[0].join(20)
        self.assertEqual(self.ran, [PAGE + '2'])


if __name__ == '__main__':
    unittest.main()
