"""The dashboard's status carries the promises its page shows: the open ones, those that are a to-do now, and a settled one
whose to-do is still open (the Calendar says who it came from). The others are only counted; the command line has them all."""
import unittest

from machine import todo_states
from machine.store.promises import promise_state
from machine.web.serving import dashboard_status


class PromisesShown(unittest.TestCase):
    def test_every_kind_of_promise_with_every_kind_of_to_do(self):
        rows = []
        for status in ('open', 'carded', 'kept', 'dropped', 'answered'):
            for card in (None, *todo_states.OPEN, *todo_states.CLOSED):
                row = {'id': len(rows), 'status': status, 'card_status': card, 'suggestion_id': card and f's{len(rows)}', 'note': 'x'}
                rows.append({**row, 'state': promise_state(row)})
        page = dashboard_status({'promises': rows})
        shown = {p['id'] for p in page['promises']}
        for row in rows:
            listed = row['state'] in ('open', 'card')             # To-dos' Promises, the sidebar's count, the Calendar's promises
            named = row['card_status'] in todo_states.OPEN        # the Calendar's due to-dos: From or To whom
            self.assertEqual(row['id'] in shown, listed or named, row)
        self.assertEqual(page['promises_settled'], len(rows) - len(shown))
        self.assertGreater(page['promises_settled'], 0)
        self.assertEqual([p['id'] for p in page['promises']], sorted(shown))  # in the order they came
        self.assertNotIn('note', page['promises'][0])
        self.assertEqual(len(rows), 5 * (1 + len(todo_states.OPEN) + len(todo_states.CLOSED)))  # the status itself is left as it was


if __name__ == '__main__':
    unittest.main()
