"""Checking a project's next step joins the review that runs anyway (App.review_step): it starts one of its own only
when no review ended for steps_gap_seconds. Projects just put on a board still start one within minutes."""
import datetime as dt
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from machine.projects import next as project_next
import review_day
from seams import patch_everywhere

AT = dt.datetime(2026, 11, 12, 11, 0, tzinfo=dt.timezone.utc)
a = review_day.load()


class NextStepsJoin(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.app = object.__new__(a.App)
        self.app.store = a.Store(Path(temp.name) / 'events.sqlite')
        self.app.batch_review_on = lambda: False
        self.app.quick_first_review = lambda db: 0
        self.app.config = {'accounts': [{'id': 'mail'}], 'review_worker': {
            'enabled': True, 'min_signals': 40, 'max_wait_minutes': 15, 'gap_seconds': 600, 'timeout_seconds': 1500, 'night_pause': False}}
        with self.app.store.connect() as db:
            old, ended = (AT - dt.timedelta(days=9)).isoformat(), AT.isoformat()
            db.execute("UPDATE milestones SET at=? WHERE name='tracking_since'", (old,))
            db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,finished_at) VALUES(?, 'ok', ?, ?, ?)", ('0' * 32, ended, ended, ended))
        for name in ('pending', 'claim'):  # one project's next step to check, from here on
            mocked = patch.object(project_next, name,
                                  return_value=[('project',)] if name == 'pending' else [])
            mocked.start()
            self.addCleanup(mocked.stop)

    def mail(self, minutes):
        at = AT + dt.timedelta(minutes=minutes)
        (account, event), _ = review_day.signal('person', minutes, at)
        with patch_everywhere(a, 'now', return_value=at.isoformat()):
            self.app.store.commit_page(account, {}, [{**event, 'account_id': account}])

    def started(self, minutes):
        """Whether a review starts at this minute after the last one ended."""
        with patch_everywhere(a, 'now', return_value=(AT + dt.timedelta(minutes=minutes)).isoformat()):
            self.app.review_step(lambda request: {'status': 'admitted'})
        with self.app.store.connect() as db:
            return bool(db.execute('SELECT 1 FROM review_runs WHERE run_id<>?', ('0' * 32,)).fetchone())

    def test_a_step_to_check_waits_for_the_review_of_the_next_messages(self):
        self.mail(2)
        self.assertFalse(self.started(3))
        self.assertFalse(self.started(12))  # past the gap, the message still waits for its batch
        self.assertTrue(self.started(18))

    def test_with_no_messages_it_goes_an_hour_after_the_last_review(self):
        self.assertFalse(self.started(5))
        self.assertFalse(self.started(59))
        self.assertTrue(self.started(61))

    def test_a_project_just_put_on_a_board_still_starts_one_within_minutes(self):
        with patch('machine.graph.board_reviews.fit_due', return_value=True):
            self.assertTrue(self.started(2))


if __name__ == '__main__':
    unittest.main()
