"""Once: how many messages reviews missed while OpenClaw cut long answers, and, switched off, their way back to the review."""
import datetime as dt
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from contextlib import closing
from unittest.mock import patch

import machine.main as machine_main
from machine.app.settings_actions import activity_report
from machine.store import review_missed
from machine.store.review import REVIEW_SESSION_PREFIX

NOW = dt.datetime(2026, 12, 23, 3, 30, tzinfo=dt.timezone.utc)
ANALYSIS = 'a' * 32
MARK = '[... 7416 more characters truncated; rerun with narrower args if needed]'


def packed(text):
    try:
        from compression import zstd
    except ImportError:
        return None  # the plain form then
    return zstd.compress(text.encode())


def mail(n, days=1, **metadata):
    return {'account_id': 'work', 'source_id': str(n), 'kind': 'gmail.message', 'title': f'Mail {n}', 'body': f'Can you send part {n}?', 'deleted': False,
            'occurred_at': (NOW - dt.timedelta(days=days, minutes=n)).isoformat(), 'metadata': {'from': f'p{n}@made-up.example', 'thread_id': f't{n}', 'labels': ['INBOX'], **metadata}}


def page(ids, cut=False):
    text = json.dumps({'tool': 'x', 'text': json.dumps({'analysis_id': ANALYSIS, 'events': [{'id': i, 'body': 'x'} for i in ids]})})
    return text + MARK if cut else text


class Missed(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        clock = patch('machine.timeutil.clock', lambda: NOW)
        clock.start()
        self.addCleanup(clock.stop)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.agent = Path(temp.name) / 'agent.sqlite'
        with closing(sqlite3.connect(self.agent)) as db, db:
            db.execute('CREATE TABLE session_windows(session_id TEXT, session_key TEXT, created_at INTEGER)')
            db.execute('CREATE TABLE transcript_events(session_id TEXT, seq INTEGER, event_json TEXT, created_at INTEGER, event_zstd BLOB)')

    def review(self, items, turns, run='1' * 32, analysis=ANALYSIS, days=1, pack=False):
        """A finished review of these messages, and its chat: [(arguments of the call, its answer)]."""
        key, at = REVIEW_SESSION_PREFIX + run, int((NOW - dt.timedelta(days=days)).timestamp() * 1000)
        with self.store.connect() as db:
            db.execute("INSERT INTO analyses(id,started_at,finished_at,items,status,owner_session,owner_run) VALUES(?,?,?,?,'complete',?,?)",
                       (analysis, NOW.isoformat(), NOW.isoformat(), json.dumps([{'id': i, 'version': 1} for i in items]), key, run))
        with closing(sqlite3.connect(self.agent)) as db, db:
            db.execute('INSERT INTO session_windows VALUES(?,?,?)', (run, key, at))
            for n, (args, answer) in enumerate(turns):
                for k, message in enumerate(({'role': 'assistant', 'content': [{'type': 'toolCall', 'id': f'c{n}', 'name': 'dispatch_action', 'arguments': {'id': 'signals', 'args': args}}]},
                                             {'role': 'toolResult', 'toolCallId': f'c{n}', 'content': [{'type': 'text', 'text': answer}]})):
                    text = json.dumps({'message': message})
                    blob = packed(text) if pack else None
                    db.execute('INSERT INTO transcript_events VALUES(?,?,?,?,?)', (run, 2 * n + k, None if blob else text, at, blob))

    def fill(self, *mails):
        self.store.commit_page('work', {}, list(mails))
        with self.store.connect() as db:
            db.execute('UPDATE events SET analyzed_version=version')

    def waiting(self):
        with self.store.connect() as db:
            return [r[0] for r in db.execute('SELECT id FROM events WHERE analyzed_version<version ORDER BY id')]

    def noted(self):
        with self.store.connect() as db:
            return {r[0] for r in db.execute('SELECT event_id FROM review_missed')}

    def test_a_page_and_a_long_mail_cut_in_the_middle(self):
        self.fill(*(mail(n) for n in range(1, 11)))
        for pack in (False, True):
            with self.subTest(pack=pack):
                self.review(range(1, 11), [({'action': 'begin_analysis', 'args': {}}, page([1, 2, 7, 8], cut=True)),
                                           ({'action': 'events', 'args': {'event_ids': [9], 'body_offset': 1500}}, page([9], cut=True)),
                                           ({'action': 'events', 'args': {'event_ids': [10]}}, page([10])),
                                           ({'action': 'events', 'args': {'event_ids': [4]}}, page([4]))], run=str(int(pack)) * 32, analysis=('b' if pack else 'a') * 32, pack=pack)
        numbers = review_missed.count(self.store, self.agent)
        self.assertEqual(self.noted(), {2, 3, 5, 6, 9})  # 2 broke off, 3, 5 and 6 never showed, 9 was cut inside; 4 was read again
        self.assertEqual({k: numbers[k] for k in ('gone', 'messages', 'left')}, {'gone': 0, 'messages': 5, 'left': 5})
        self.assertEqual(self.waiting(), [])  # only counted

    def test_an_uncut_review_and_one_that_quotes_the_mark_miss_nothing(self):
        self.fill(mail(1), mail(2))
        self.review([1, 2], [({'action': 'begin_analysis', 'args': {}}, page([1, 2]) + MARK + ' he wrote')])
        self.assertEqual(review_missed.count(self.store, self.agent) | {'reviews': 0}, dict.fromkeys(review_missed.count(self.store, self.agent), 0))

    def test_what_needs_no_look_any_more_is_counted_apart(self):
        self.fill(mail(1), mail(2), mail(3, days=20), mail(4), mail(5, labels=['INBOX', 'CATEGORY_PROMOTIONS']), mail(6),
                  {**mail(7, days=0), 'metadata': {'from': 'owner@made-up.example', 'to': 'p2@made-up.example', 'thread_id': 't2', 'labels': ['SENT']}})
        with self.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at) VALUES('s','k','t','b','[1]','[]',?)", (NOW.isoformat(),))
            db.execute("INSERT INTO promises(direction,who,what,due,check_at,event_id,account_id,status,created_at,updated_at) VALUES('mine','a','b','2026-12-20','x',4,'work','open','x','x')")
        self.review(range(1, 7), [({'action': 'events', 'args': {'event_ids': [1, 2, 3, 4, 5, 6]}}, page([1], cut=True))])
        numbers = review_missed.count(self.store, self.agent)
        self.assertEqual(numbers, {'reviews': 1, 'gone': 0, 'cut_answers': 1, 'messages': 6, 'todo': 1, 'answered': 1, 'old': 1, 'past': 1, 'newsletter': 1, 'left': 1})
        self.assertEqual(self.noted(), {6})
        with self.store.connect() as db:
            sent = activity_report(db, 'UTC', NOW.isoformat())['review_missed']
        self.assertEqual(sent, numbers)
        self.assertTrue(all(isinstance(v, int) for v in sent.values()))

    def test_a_chat_that_is_gone_is_said_and_no_openclaw_counts_nothing(self):
        self.fill(mail(1))
        self.review([1], [])
        self.assertEqual(review_missed.count(self.store, self.agent)['gone'], 1)
        self.assertEqual(review_missed.count(self.store, self.agent.with_name('none'))['reviews'], 0)

    def test_back_to_the_review_newest_first_twenty_a_day_and_once(self):
        self.fill(*(mail(n) for n in range(1, 31)))
        self.review(range(1, 31), [({'action': 'events', 'args': {'event_ids': list(range(1, 31))}}, page([1], cut=True))])
        review_missed.count(self.store, self.agent)
        self.assertEqual(review_missed.unread(self.store, NOW), 20)
        self.assertEqual(self.waiting(), list(range(1, 21)))  # mail 1 is the newest
        self.assertEqual(review_missed.unread(self.store, NOW + dt.timedelta(minutes=10)), 0)
        with self.store.connect() as db:
            db.execute('UPDATE events SET analyzed_version=version')
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at) VALUES('s','k','t','b','[21]','[]',?)", (NOW.isoformat(),))
        self.assertEqual(review_missed.unread(self.store, NOW + dt.timedelta(days=1)), 9)  # 21 got a to-do since
        self.assertNotIn(21, self.waiting())
        with self.store.connect() as db:
            db.execute('UPDATE events SET analyzed_version=version')
        self.assertEqual(review_missed.unread(self.store, NOW + dt.timedelta(days=2)), 0)

    def test_the_step_counts_once_at_night_never_beside_a_review_and_only_the_flag_sends_back(self):
        self.fill(mail(1))
        self.review([1], [({'action': 'events', 'args': {'event_ids': [1]}}, page([1], cut=True))])
        app = object.__new__(machine_main.App)
        app.store, app.config = self.store, {}
        with patch('machine.app.workers.AGENT_DB', self.agent), patch('machine.app.workers.local_tz', lambda: dt.timezone.utc):
            app.review_missed_step(NOW.replace(hour=14))
            self.assertIsNone(self.numbers())
            with self.store.connect() as db:
                db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at) VALUES('r','running','x','x')")
            app.review_missed_step(NOW)
            self.assertIsNone(self.numbers())
            with self.store.connect() as db:
                db.execute("UPDATE review_runs SET status='ok'")
            app.review_missed_step(NOW)
            self.assertEqual(self.numbers()['left'], 1)
            with patch('machine.store.review_missed.count', side_effect=AssertionError('counted twice')):
                app.review_missed_step(NOW)
                self.assertEqual(self.waiting(), [])
                app.config = {'reread_cut_answers': True}
                app.review_missed_step(NOW.replace(hour=14))
                self.assertEqual(self.waiting(), [])
                app.review_missed_step(NOW)
        self.assertEqual(self.waiting(), [1])

    def test_a_machine_that_is_off_at_night_counts_after_two_days(self):
        noon = NOW.replace(hour=12)
        with self.store.connect() as db:
            self.assertFalse(review_missed.due(db, noon, noon, (3, 6)))
            self.assertFalse(review_missed.due(db, noon + dt.timedelta(days=1), noon, (3, 6)))
            self.assertTrue(review_missed.due(db, noon + dt.timedelta(days=2), noon, (3, 6)))

    def numbers(self):
        with self.store.connect() as db:
            return review_missed.counted(db)


if __name__ == '__main__':
    unittest.main()
