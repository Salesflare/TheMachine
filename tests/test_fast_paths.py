"""How often each quick way to a draft works, a line a day (machine/fast_paths.py), and a press that no longer waits for a turn
that mostly passes on. Offline: made-up messages, a stand-in model."""
import datetime as dt
import logging
import unittest
from unittest.mock import patch

from machine import fast_paths, speed_days
from machine.app.settings_actions import activity_report
from machine.config import LOG
from machine.engine import turn_log
from machine.store import open_drafts
from test_draft_on_open import DraftOnOpen
from test_one_turn import OneTurn

DAY, NEXT = '2026-12-23', dt.datetime(2026, 12, 24, 9, tzinfo=dt.timezone.utc)


def clean(test):
    speed_days._waiting.clear()
    test.addCleanup(speed_days._waiting.clear)


def noted():
    return sorted(what[len(speed_days.PATH):] for _, what in speed_days._waiting if what.startswith(speed_days.PATH))


class Paths(unittest.TestCase):
    setUp0, model, todo, do, step, rows = OneTurn.setUp, OneTurn.model, OneTurn.todo, OneTurn.do, OneTurn.step, OneTurn.rows

    def setUp(self):
        clean(self)
        self.setUp0()

    def day(self, *notes):
        for path, outcome, seconds in notes:
            with patch.object(speed_days, 'clock', return_value=dt.datetime(2026, 12, 23, 12, tzinfo=dt.timezone.utc)):
                fast_paths.note(path, outcome, seconds)
        speed_days.keep(self.store.connect)

    def lines(self):
        with patch.object(fast_paths, 'clock', return_value=NEXT), self.assertLogs(LOG, logging.INFO) as logs:
            LOG.info('-')
            fast_paths.told(self.store.connect)
        return [r.getMessage() for r in logs.records][1:]

    def test_a_line_a_path_once_the_day_is_over_and_only_once(self):
        self.day(('reply', 'worked', 4), ('reply', 'needs_more', 6), ('reply', 'needs_more', 6), ('reply', 'no_answer', 20), ('reply', 'skip_too_long', 0),
                 ('opened', 'skip_tried', 0), ('full', 'worked', 60))
        with patch.object(fast_paths, 'clock', return_value=dt.datetime(2026, 12, 23, 23, tzinfo=dt.timezone.utc)), self.assertNoLogs(LOG, logging.INFO):
            fast_paths.told(self.store.connect)  # the day isn't over
        self.assertEqual(self.lines(), [
            f'fast path day={DAY} path=full tries=1 worked=1 handed_over=- not_tried=- middle=58.6s',
            f'fast path day={DAY} path=opened tries=0 worked=0 handed_over=- not_tried=tried:1 middle=-',
            f'fast path day={DAY} path=reply tries=4 worked=1 handed_over=needs_more:2,no_answer:1 not_tried=too_long:1 middle=5.9s'])
        self.assertEqual(self.lines(), [])

    def test_only_fixed_words_and_known_paths_are_kept(self):
        self.day(('reply', 'Sam Example', 1), ('reply', 'KeyError', 1), ('sam@client.example', 'worked', 1))
        self.assertIn('handed_over=failed:2 ', self.lines()[0])

    def test_it_is_no_kind_of_work_in_the_speed_numbers(self):
        self.day(('reply', 'worked', 4))
        with self.store.connect() as db:
            self.assertEqual(speed_days.report(db, NEXT.isoformat()), {})
            self.assertEqual(activity_report(db, 'UTC', NEXT.isoformat())['fast_paths'],
                             [{'day': DAY, 'path': 'reply', 'tries': 1, 'worked': 1, 'handed_over': {}, 'not_tried': {}, 'middle': 4.0}])

    def test_a_press_counts_by_how_it_went(self):
        self.do(self.todo())
        self.assertEqual(noted(), ['reply:worked'])

    def test_a_press_that_was_passed_on_counts_with_its_full_run(self):
        self.reply = 'MORE: a calendar'
        sid = self.todo()
        self.assertEqual(len(self.do(sid)), 1)
        job = self.rows(sid)[1]['job_id']
        self.store.prepare(sid, 'Ready draft', job)
        self.app.run_timed(job, 'ok')
        self.app.run_timed(job, 'ok')  # an ended run that is looked at again
        self.assertEqual(noted(), ['full:worked', 'reply:needs_more'])
        self.assertEqual([len(v) for (_, what), v in speed_days._waiting.items() if what.startswith(speed_days.PATH)], [1, 1])

    def test_a_press_waits_for_no_turn_where_they_mostly_pass_on(self):
        self.day(*[('ahead', 'needs_more', 4)] * (fast_paths.TRIES - 2), ('reply', 'worked', 4), ('change', 'needs_more', 4))
        with self.store.connect() as db:
            self.assertTrue(fast_paths.worth_a_press(db))  # too few to tell: a Change is another turn
        self.day(*[('ahead', 'needs_lookup', 4)] * 3, ('ahead', 'skip_too_long', 0))
        sid = self.todo()
        self.assertEqual((len(self.do(sid)), self.asked), (1, []))  # the full run, at once
        self.app.run_timed(self.rows(sid)[1]['job_id'], 'ok')
        self.assertEqual(noted(), ['reply:skip_rarely_works'])

    def test_a_press_gets_the_turn_where_they_work(self):
        self.day(*[('ahead', 'needs_more', 4)] * 8, *[('ahead', 'worked', 4)] * 2)
        self.assertEqual((self.do(self.todo()), len(self.asked)), ([], 1))

    def test_a_draft_ahead_is_always_tried(self):
        with patch.object(fast_paths, 'worth_a_press', return_value=False):
            self.assertTrue(self.app.one_turn_worth({'ahead': True}))
            self.assertTrue(self.app.one_turn_worth({'decision_id': open_drafts.PREFIX + 'x'}))
            self.assertFalse(self.app.one_turn_worth({'decision_id': 'click-1'}))


class Opened(unittest.TestCase):
    setUp0 = DraftOnOpen.setUp
    start, model, todo, open, step, row, press, starts = (getattr(DraftOnOpen, k) for k in ('start', 'model', 'todo', 'open', 'step', 'row', 'press', 'starts'))

    def setUp(self):
        clean(self)
        self.setUp0()

    def why(self, sid):
        with self.assertLogs(LOG, logging.INFO) as logs:
            self.assertFalse(self.open(sid))
        return next(m.split('why=')[1] for m in (r.getMessage() for r in logs.records) if 'draft on opening not started' in m)

    def test_why_none_started_is_in_the_log(self):
        sid, step, drafted = self.todo(1), self.todo(2), self.todo(3)
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET owner_step=1 WHERE id=?', (step,))
            db.execute("UPDATE suggestions SET next_action='[]' WHERE id=?", (drafted,))
        self.assertEqual((self.why(step), self.why(drafted), self.why('f' * 16)), ('special', 'has_draft', 'has_draft'))
        with patch.object(self.app, 'ahead_pause', return_value={'window': 'week'}):
            self.assertEqual(self.why(sid), 'usage')
        with patch.object(open_drafts, 'DAILY', 0):
            self.assertEqual(self.why(sid), 'day_full')
        self.config['preparation_concurrency'] = 0
        self.assertEqual(self.why(sid), 'busy')
        del self.config['preparation_concurrency']
        self.reply = 'MORE: a calendar'
        self.assertTrue(self.open(sid)); self.step()
        self.assertEqual(self.why(sid), 'tried')
        self.assertEqual([w for w in noted() if 'skip' not in w], ['opened:needs_more'])

    def test_one_that_worked_counts(self):
        self.assertTrue(self.open(self.todo())); self.step()
        self.assertEqual(noted(), ['opened:worked'])

    def test_a_file_on_a_message_is_no_reason_where_the_turn_takes_those(self):
        sid = self.todo(1, attachments=[{'name': 'quote.pdf', 'type': 'application/pdf'}])
        self.assertEqual(self.why(sid), 'attachment')
        self.config['one_turn_lookups'] = True
        self.assertTrue(self.open(sid)); self.step()
        self.assertEqual((self.row(sid)['status'], len(self.asked), self.starts()), ('prepared', 1, []))
        self.assertIn('quote.pdf', self.asked[0])


class TurnsLine(unittest.TestCase):
    def test_a_file_is_told_by_its_sort_never_by_its_name(self):
        for path, sort in (('/home/x/skills/a-name/SKILL.md', 'skill'), ('USER.md', 'about'), ('memory/a-name.md', 'notes'),
                           ('data/assistant-attachments/j/a-name.pdf', 'attachment'), ('/home/x/a-name.txt', 'file'), (None, 'file')):
            self.assertEqual(turn_log.named('read', {'path': path}), 'read.' + sort)

    def test_a_page_that_was_not_at_rest_is_marked(self):
        turns = turn_log.Turns()
        turns.asked({})
        turns.called('browser', {'action': 'act', 'kind': 'click'}, 2.6, slow='asked')
        turns.called('browser', {'action': 'open'}, 0.4, slow='a name of theirs')
        self.assertTrue(turns.line().endswith(' browser.click:2.6~asked browser.open:0.4'), turns.line())


if __name__ == '__main__':
    unittest.main()
