"""A snoozed to-do done meanwhile: Mark done closes it, and Undo puts it back in Later with its own date, starting nothing."""
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
from test_decision_rows import mail

UNTIL = '2027-06-01T07:00:00+00:00'


class SnoozedDoneTest(unittest.TestCase):
    def test_done_and_undone_while_snoozed(self):
        with tempfile.TemporaryDirectory() as folder:
            store = machine_main.Store(Path(folder) / 'events.sqlite')
            store.commit_page('work', {}, [mail('one')])
            sid = store.suggest('task', 'Pay the painter', 'The invoice is due on Friday.', [1])['id']
            store.decide(sid, 'snooze', '', 'd-0', 'dashboard', snoozed_until=UNTIL)
            self.assertEqual(store.decide(sid, 'complete', '', 'd-1', 'dashboard')['status'], 'completed')
            store.decide(sid, 'undo', '', 'd-2', 'dashboard')
            with store.connect() as db:
                row = db.execute("SELECT status,snoozed_until,resume_status FROM suggestions WHERE id=?", (sid,)).fetchone()
                self.assertEqual(tuple(row), ('snoozed', UNTIL, 'pending'))
                self.assertEqual(db.execute('SELECT count(*) FROM preparations').fetchone()[0], 0)


if __name__ == '__main__':
    unittest.main()
