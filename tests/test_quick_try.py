"""A ready start waits only so long for the quick try at its draft (machine/app/quick_try.py)."""
import json
import sys
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import test_one_turn as plain  # noqa: E402
import test_one_turn_change as change  # noqa: E402
import test_one_turn_lookup as lookup  # noqa: E402
from machine.app import quick_try, workers  # noqa: E402
from machine.store import open_drafts  # noqa: E402

rewrite, draft = change.rewrite, change.draft


class Slow:
    """A model whose answer comes only once `late` says so."""

    def __init__(self, test, answer):
        self.go, self.said, self.asked = threading.Event(), answer, 0
        test.addCleanup(self.go.set)

    def __call__(self, *_):
        self.asked += 1
        self.go.wait(20)
        return self.said

    def late(self):
        self.go.set()
        for thread in threading.enumerate():
            if thread.name in ('quick-try', 'change-turn'):
                thread.join(20)


class Limits(unittest.TestCase):
    def test_whom_it_is_for(self):
        on = {quick_try.FLAG: True}
        self.assertEqual(quick_try.waits(on, {'decision_id': 'click-1'}), quick_try.WAIT)
        self.assertIsNone(quick_try.waits({}, {'decision_id': 'click-1'}))
        self.assertIsNone(quick_try.waits(on, {'decision_id': 'click-1', 'ahead': True}))
        with mock.patch.object(open_drafts, 'mine', return_value=True):
            self.assertIsNone(quick_try.waits(on, {'decision_id': 'opened'}))
        self.assertIn(quick_try.FLAG, workers.LIVE_ENGINE)

    def test_work_and_its_errors_come_through(self):
        for seconds in (None, 5):
            quick = quick_try.Try(seconds)
            self.assertEqual(quick.run(lambda a: a + 1, 1), 2)
            with self.assertRaises(KeyError):
                quick.run({}.__getitem__, 'x')

    def test_nothing_begins_once_the_time_is_over(self):
        ran, told = [], []
        quick = quick_try.Try(0)
        with self.assertRaises(quick_try.TooSlow):
            quick.run(ran.append, 1)
        quick.tell(told.append, 1)
        self.assertEqual((ran, told), ([], []))


@mock.patch.object(quick_try, 'WAIT', 0.4)
class Reply(plain.OneTurn):
    def test_a_slow_answer_is_thrown_away(self):
        self.app.config[quick_try.FLAG] = True
        sid, slow = self.todo(), Slow(self, draft())
        self.app.one_turn_model = slow
        begun = time.monotonic()
        sent = self.do(sid)
        self.assertLess(time.monotonic() - begun, 10)
        self.assertEqual(len(sent), 1)
        timed = dict(self.app._timed(sent[0]['job_id']))
        self.assertEqual((timed['path'], timed['why']), ('handed_over', 'too_slow'))
        before = [dict(row) for row in self.rows(sid)]
        slow.late()
        self.assertEqual([dict(row) for row in self.rows(sid)], before)
        self.assertIsNone(before[0]['next_action'])
        self.assertEqual((self.app.one_turn_shown, self.app._timed(sent[0]['job_id'])['why'], slow.asked), ({}, 'too_slow', 1))
        self.assertEqual(self.step(), [])  # one run, and no second one

    def test_text_that_still_comes_is_not_shown(self):
        self.app.config[quick_try.FLAG] = True
        sid, go, done = self.todo(), threading.Event(), threading.Event()
        self.app.one_turn_model = None

        def run(*_, on_text, **__):
            on_text('DRAFT:\nHi')
            go.wait(20)
            on_text('DRAFT:\nHi Tobias')
            done.set()
            return draft()
        with mock.patch('machine.app.one_turn.model_service.run', run):
            sent = self.do(sid)
            go.set()
            self.assertTrue(done.wait(20))
        self.assertEqual((len(sent), self.app.one_turn_shown), (1, {}))

    def test_stopped_while_it_waited(self):
        self.app.config[quick_try.FLAG] = True
        sid, self.app.one_turn_model = self.todo(), Slow(self, draft())
        with mock.patch.object(self.app, 'still_starting', lambda job: False, create=True):
            self.assertEqual(self.do(sid), [])  # nothing is wanted anymore: no full run either

    def test_a_quick_one_and_one_with_the_flag_off(self):
        self.app.config[quick_try.FLAG] = True
        self.assertEqual(self.do(self.todo()), [])
        self.setUp()
        self.reply = lambda: time.sleep(0.8) or draft()
        self.assertEqual(self.do(self.todo()), [])


@mock.patch.object(quick_try, 'WAIT', 0.4)
class Change(change.Change):
    def test_a_slow_change_is_thrown_away(self):
        self.app.config[quick_try.FLAG] = True
        before, slow = self.now(), Slow(self, rewrite())
        self.app.one_turn_model = slow
        self.store.decide(self.sid, 'other', 'Make it shorter', 'chat-1', 'dashboard')
        sent = []
        self.app.preparation_step(lambda request: sent.append(request) or {'status': 'admitted'})
        sent = [r for r in sent if r.get('message')]
        self.assertEqual(len(sent), 1)
        self.assertEqual((self.app.one_turn_shown, self.app.change_turns), ({}, set()))
        self.app.one_turn_shown[sent[0]['job_id']] = 'its own'  # whatever the full run has there by then
        with self.store.connect() as db:  # the full run says what kind of note it was
            db.execute("INSERT INTO note_kinds VALUES('chat-1',?,'style','one-turn','2026-12-10')", (self.sid,))
        kept = self.kind()
        slow.late()
        self.assertEqual((self.now(), self.kind(), self.lessons), (before, kept, []))
        self.assertEqual(self.app.one_turn_shown, {sent[0]['job_id']: 'its own'})
        self.assertEqual(self.app._timed(sent[0]['job_id'])['why'], 'too_slow')


@mock.patch.object(quick_try, 'WAIT', 0.6)
class Chat(change.FirstWords):
    def test_its_own_full_start_counts_in_the_time(self):
        """The chat's own start is short and ready: it doesn't wait for the long one the try needs either."""
        self.app.config[quick_try.FLAG] = True
        real, go, slow = self.app.full_start, threading.Event(), []
        self.addCleanup(go.set)

        def full_start(job, *args):
            if job['decision_id'] == 'chat-2':
                slow.append(1)
                go.wait(20)
            return real(job, *args)
        with mock.patch.object(self.app, 'full_start', full_start, create=True):
            sent, first = self.in_a_chat(draft('Friday works.', **change.SAID), said='friday')
        self.assertEqual((len(sent), sent[0]['session_job_id'], slow, self.asked), (1, first, [1], []))
        self.assertIn('The owner wrote to you in the chat of suggestion', sent[0]['message'])
        self.assertEqual(self.app._timed(sent[0]['job_id'])['why'], 'too_slow')
        go.set()
        for thread in threading.enumerate():
            if thread.name == 'quick-try':
                thread.join(20)
        self.assertEqual((self.asked, self.kind('chat-2')), ([], ()))

    def test_a_quick_one_is_done_as_always(self):
        self.app.config[quick_try.FLAG] = True
        with mock.patch.object(quick_try, 'WAIT', 30):
            self.assertEqual(self.in_a_chat(draft('Friday works.', **change.SAID), said='friday')[0], [])
        self.assertEqual(self.now()['body'], 'Friday works.')


# Only what is new here: the classes above borrow their to-dos from the others, whose own tests run there
for kind, own in ((Reply, plain.OneTurn), (Change, change.Change), (Chat, change.FirstWords)):
    for name in [n for n in dir(own) if n.startswith('test_')]:
        setattr(kind, name, None)
del kind, own

if __name__ == '__main__':
    unittest.main()
