"""A to-do the owner was told about once, closed and reopened, then taken on again: when its run gets stuck, or brings a
new result, or it comes back from Later, the owner hears of it, as on any to-do. Its close stopped its delivery
row, and every later notification used to skip a stopped row: the card said Needs your help and nothing told the
owner (notify_again.py). A to-do that never had a message, quiet on purpose, stays quiet. A new signal on a to-do
whose run waits on the owner keeps that run's notification instead of queueing one that never goes."""
import unittest

import test_preparation as p
from machine import timeutil


class StuckRunNotice(unittest.TestCase):
    setUp_base = p.Preparation.setUp
    accept = p.Preparation.accept
    deliver = p.Preparation.deliver
    q = p.Preparation.q
    job = p.Preparation.job

    def setUp(self):
        self.setUp_base()
        self.accept()
        self.app.preparation_step(lambda r: {'status': 'admitted'})

    def delivery(self):
        return self.q('SELECT status,reminder,message_id FROM deliveries WHERE suggestion_id=?', self.sid)

    def closed_then_taken_on(self, message_id='100'):
        # The row as a close left it (complete cancels what was queued), the to-do open and in a run again
        with self.store.connect() as db:
            db.execute("UPDATE deliveries SET status='cancelled',reminder=0,message_id=?,needs_edit=0 WHERE suggestion_id=?", (message_id, self.sid))

    def test_a_stuck_run_tells_the_owner_after_a_reopen(self):
        self.closed_then_taken_on()
        self.store.preparation_blocked(self.sid, self.job()['job_id'], 'Sign in on the open tab, then tap Continue')
        self.assertEqual((self.delivery()['status'], self.delivery()['reminder']), ('queued', 1))
        sent = []
        self.deliver(sent)
        self.assertEqual(len(sent), 1)
        self.assertEqual(self.delivery()['status'], 'sent')

    def test_a_new_result_tells_the_owner_after_a_reopen(self):
        self.closed_then_taken_on()
        self.store.prepare(self.sid, "A useful draft is ready.", self.job()["job_id"])
        self.assertEqual((self.delivery()['status'], self.delivery()['reminder']), ('queued', 1))

    def test_coming_back_from_later_tells_the_owner_after_a_reopen(self):
        self.store.decide(self.sid, 'snooze', '', 's1', 'dashboard', snooze_option='tomorrow')
        self.closed_then_taken_on()
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET snoozed_until=? WHERE id=?", ('2000-01-01T00:00:00+00:00', self.sid))
        self.store.wake_snoozed()
        self.assertEqual((self.delivery()['status'], self.delivery()['reminder']), ('queued', 1))

    def test_a_to_do_that_never_had_a_message_stays_quiet(self):
        self.closed_then_taken_on(message_id=None)
        self.store.preparation_blocked(self.sid, self.job()['job_id'], 'Sign in on the open tab, then tap Continue')
        self.assertEqual(self.delivery()['status'], 'cancelled')

    def test_a_new_signal_keeps_the_stuck_runs_notification(self):
        self.store.preparation_blocked(self.sid, self.job()['job_id'], 'Sign in on the open tab, then tap Continue')
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'later', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                             'title': 'More evidence', 'body': 'A later message', 'metadata': {}, 'deleted': False}])
        self.store.suggest('task', 'Prepare a useful draft', 'I can draft this, with the later message.', [2], card_id=self.sid)
        self.assertEqual(self.q('SELECT status FROM suggestions WHERE id=?', self.sid)['status'], 'accepted')
        self.assertEqual(self.q('SELECT status FROM preparations WHERE suggestion_id=?', self.sid)['status'], 'blocked')
        self.assertEqual((self.delivery()['status'], self.delivery()['reminder']), ('queued', 1))
        sent = []
        self.deliver(sent)
        self.assertEqual(len(sent), 1)


if __name__ == '__main__':
    unittest.main()
