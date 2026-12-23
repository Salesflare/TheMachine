"""finish_analysis names the ids that are not of this batch, so the review can leave them out."""
import tempfile
import unittest
from pathlib import Path

from machine import main

SESSION, RUN = 'agent:main:assistant-review-signals-a', 'a'


class FinishIds(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.store = main.Store(Path(folder.name) / 'events.sqlite')
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': main.now(), 'title': f'Matter {n}',
                                             'body': 'Hello', 'metadata': {'from': 'sam@example.com', 'thread_id': f't{n}'}, 'deleted': False} for n in range(2)])
        claim = self.store.begin_analysis(['work'], 120, SESSION, RUN)
        self.claim, self.ids = claim['analysis_id'], sorted(e['id'] for e in claim['events'])

    def finish(self, reviewed, **more):
        return self.store.finish_analysis(self.claim, 'Reviewed', SESSION, RUN, reviewed, **more)

    def test_the_wrong_ids_are_named_and_the_rest_finishes(self):
        for given in ({'reviewed': [*self.ids, 901, 77]}, {'reviewed': self.ids, 'projects': {'Fair': [self.ids[0], 77], 'Move': [901]}}):
            with self.subTest(given=given), self.assertRaisesRegex(ValueError, 'must belong to this batch: leave out 77, 901, and finish again'):
                self.finish(**given)
        self.assertEqual(self.finish(self.ids, projects={'Fair': [self.ids[0]]})['status'], 'complete')

    def test_an_id_given_as_text_is_not_called_wrong(self):
        with self.assertRaisesRegex(ValueError, 'give them as numbers'):
            self.finish([str(i) for i in self.ids])


if __name__ == '__main__':
    unittest.main()
