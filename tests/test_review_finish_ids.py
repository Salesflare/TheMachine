"""finish_analysis leaves out ids that are not of this batch, without another round for the review."""
import tempfile
import unittest
from pathlib import Path

from machine import main
from seams import flag_off  # noqa: E402

SESSION, RUN = 'agent:main:assistant-review-signals-a', 'a'


# These reviews end without a word on each message: review_who_next has its own tests (test_review_no_todo.py)
setUpModule, tearDownModule = flag_off('review_who_next')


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

    def state(self):
        with self.store.connect() as db:
            return {r['id']: (r['analyzed_version'] == r['version'], r['deferrals']) for r in db.execute('SELECT id,version,analyzed_version,deferrals FROM events')}

    def test_ids_from_outside_the_batch_are_left_out(self):
        done = self.finish([self.ids[0], 901, 77], projects={'Fair': [self.ids[0], 77], 'Move': [901]})
        self.assertEqual(done, {'status': 'complete'})
        self.assertEqual(self.state(), {self.ids[0]: (True, 0), self.ids[1]: (False, 1)})  # what it didn't name comes back
        with self.store.connect() as db:
            labels = [tuple(r) for r in db.execute('SELECT p.name,e.event_id FROM projects p LEFT JOIN event_projects e ON e.project_id=p.id')]
        self.assertEqual(labels, [('Fair', self.ids[0])])

    def test_a_list_with_none_of_the_batch_is_refused(self):
        with self.assertRaisesRegex(ValueError, 'must belong to this batch: leave out 77, 901, and finish again'):
            self.finish([901, 77])
        self.assertEqual(self.finish([])['status'], 'complete')

    def test_an_id_given_as_text_is_not_called_wrong(self):
        with self.assertRaisesRegex(ValueError, 'give them as numbers'):
            self.finish([str(i) for i in self.ids])
        with self.assertRaisesRegex(ValueError, 'give them as numbers'):
            self.finish([self.ids[0], str(self.ids[1])])
        with self.assertRaisesRegex(ValueError, 'give them as numbers'):
            self.finish(self.ids, projects={'Fair': [str(self.ids[0])]})


if __name__ == '__main__':
    unittest.main()
