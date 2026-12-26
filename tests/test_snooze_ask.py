"""A Change note that asks for the card itself back later snoozes the card (the Snooze button's own snooze),
instead of the run adding a separate reminder that the card doesn't show."""
import importlib.util
import json
import os
import shutil
import sqlite3
from pathlib import Path
import subprocess
import tempfile
import unittest
from contextlib import closing
from unittest.mock import Mock, patch
import dashboard_parts
from machine import message_seal
from machine import timeutil
from machine.store.cards import wait_until
from seams import patch_everywhere  # noqa: E402


def setUpModule():  # these read snoozes landing at 09:00, the old default (now 08:00, before the 08:30 digest)
    timeutil.set_work_hours({'morning': '09:00'})


def tearDownModule():
    timeutil.set_work_hours(None)

spec = importlib.util.spec_from_file_location('snooze_ask_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
BXL = a.ZoneInfo('Europe/Brussels')


def at(y, m, d, h, mi=0):
    return a.dt.datetime(y, m, d, h, mi, tzinfo=BXL).astimezone(a.dt.timezone.utc).isoformat()


class SnoozeFromChange(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        zone = a.local_tz()
        a.set_timezone('Europe/Brussels')
        self.addCleanup(lambda: setattr(timeutil, 'LOCAL_TZ', zone))
        self.clock = patch_everywhere(a, 'now', side_effect=lambda: self.at)  # Thursday, summer time
        self.at = at(2026, 10, 22, 10, 6)
        self.clock.start()
        self.addCleanup(self.clock.stop)
        self.store = a.Store(Path(self.temp.name) / 'events.sqlite')
        self.app = object.__new__(a.App)
        self.app.store = self.store
        self.app.config = {'accounts': [{'id': 'work', 'service': 'gmail', 'transport': 'gog', 'email': 'owner@example.com', 'boundary': 'work:Example'}]}
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': a.now(),
                                             'title': 'New build', 'body': 'Please test the new build and send feedback.', 'deleted': False,
                                             'metadata': {'from': 'Sam <sam@example.com>', 'thread_id': 't1', 'labels': ['INBOX']}}])
        self.sid = self.store.suggest('task', 'Follow up: Test further and send feedback', 'Test it and send Sam feedback.', [1])['id']
        self.store.decide(self.sid, 'other', 'I will test it the coming weeks. Remind me about sending this feedback next week Tuesday?', 'n1', 'dashboard')

    def run_job(self):
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='running'")
            return db.execute('SELECT job_id FROM preparations').fetchone()[0]

    def row(self):
        return dict(self.store.snapshot(self.app.config['accounts'])['suggestions'][0])

    def test_remind_me_about_this_card_snoozes_it(self):
        job = self.run_job()
        saved = self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': job, 'body': 'Back on Tuesday morning.',
                                            'outcome': 'snoozed', 'snooze_until': '2026-10-27T09:00', 'note_kind': 'new_ask'})
        # 09:00 in the owner's zone after the clock change (CET), not the UTC offset of today.
        self.assertEqual(saved['status'], 'snoozed')
        self.assertEqual(saved['snoozed_until'], '2026-10-27T08:00:00+00:00')
        # The run tells them how it comes back, as delivery does it: no Telegram and no phone here, so the dashboard.
        self.assertTrue(saved['note'].endswith('in these words: It’ll be back on the dashboard then.'))
        row = self.row()
        self.assertEqual((row['status'], row['snoozed_until']), ('snoozed', '2026-10-27T08:00:00+00:00'))
        self.assertTrue(a.card(row).endswith('Snoozed until Tue, Oct 27 at 09:00.'))
        self.assertNotIn('Mark it done', a.card(row))
        with self.store.connect() as db:
            # The same decision the Snooze button records; no notification goes out now.
            self.assertEqual(db.execute("SELECT choice,source FROM decisions ORDER BY rowid DESC LIMIT 1").fetchone()[:], ('snooze', 'assistant'))
            self.assertIsNone(db.execute("SELECT 1 FROM deliveries WHERE suggestion_id=? AND status='queued' AND reminder=1", (self.sid,)).fetchone())
        # A retried identical save is a no-op.
        again = self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': job, 'body': 'Back on Tuesday morning.',
                                            'outcome': 'snoozed', 'snooze_until': '2026-10-27T09:00', 'note_kind': 'new_ask'})
        self.assertTrue(again['replayed'])
        # It comes back on Tuesday as it was, ready, saying it is back as asked.
        with patch_everywhere(a, 'now', return_value=at(2026, 10, 27, 9, 1)):
            self.assertEqual(self.store.wake_snoozed(), 1)
        row = self.row()
        self.assertEqual(row['status'], 'prepared')
        self.assertIn('Back, as you asked.', a.card(row))

    def test_the_check_runs_after_the_clock_change_and_reports_the_result(self):
        self.at = at(2026, 10, 24, 10, 30)
        words = 'The trial ends tonight. Check tomorrow at 10:30 whether the new limit is in effect.'
        self.store.decide(self.sid, 'other', words, 'chat-trial', 'dashboard')
        calls = []
        runner = lambda request: calls.append(request) or {'status': 'admitted' if request['action'] == 'start' else 'ok'}
        self.app.preparation_step(runner)
        first = calls[-1]
        with self.store.connect() as db:
            # Earlier delivery, with a reminder already queued: the timer must only deliver the new result.
            db.execute("UPDATE deliveries SET status='queued',message_id='100',reminder=1 WHERE suggestion_id=?", (self.sid,))
        saved = self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': first['job_id'],
                                            'body': 'The trial ends on Saturday. Check the limit after it ends.',
                                            'outcome': 'snoozed', 'snooze_until': '2026-10-25T10:30',
                                            'recheck': True, 'note_kind': 'new_ask'})
        self.assertEqual((saved['status'], saved['snoozed_until']), ('snoozed', '2026-10-25T09:30:00+00:00'))
        self.assertIn('Check scheduled', saved['note'])
        self.at = at(2026, 10, 25, 10, 29)
        self.assertEqual(self.store.wake_snoozed(), 0)
        self.app.preparation_step(runner)
        self.assertEqual([r['action'] for r in calls].count('start'), 1)
        self.at = at(2026, 10, 25, 10, 30)
        self.app.stop = Mock()
        self.app.stop.wait.side_effect = [False, True]
        self.app.delivery_worker()  # timed work still starts on a dashboard-only setup
        self.assertEqual(self.row()['status'], 'instructions')
        self.assertEqual(self.store.wake_snoozed(), 0)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT reminder FROM deliveries WHERE suggestion_id=?', (self.sid,)).fetchone()[0], 0)
        self.app.preparation_step(runner)
        check = [r for r in calls if r['action'] == 'start'][-1]
        self.assertNotEqual(check['job_id'], first['job_id'])
        self.assertEqual(check['session_job_id'], first['session_job_id'])
        self.assertIn(words, check['message'])
        self.assertIn('Check the limit after it ends.', check['message'])
        self.assertIn('This timer is not a new approval', check['message'])
        self.assertNotIn('owner tapped Do it', check['message'])
        step = {'kind': 'finish', 'label': 'Apply the new limit', 'url': 'https://settings.example.com',
                'instructions': 'Change the limit to five.', 'preview': 'Set the limit to five.'}
        result = {'suggestion_id': self.sid, 'job_id': check['job_id'], 'body': 'The new limit is in effect.',
                  'outcome': 'needs_you', 'needs': 'Approve the change', 'next_actions': [step], 'do_now': True}
        with self.assertRaisesRegex(ValueError, 'owner’s own message'):
            self.app.action('prepare', result)
        self.app.action('prepare', {**result, 'do_now': False})
        row = self.row()
        self.assertEqual((row['status'], row['body']), ('prepared', 'The new limit is in effect.'))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status,reminder FROM deliveries WHERE suggestion_id=?', (self.sid,)).fetchone()[:],
                             ('queued', 1))
            self.assertIsNone(db.execute('SELECT 1 FROM action_jobs WHERE suggestion_id=?', (self.sid,)).fetchone())

    def waiting(self, **extra):
        return self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': self.run_job(),
                                           'body': 'Waiting for the answer.', 'outcome': 'waiting',
                                           'waiting_on': 'The supplier to confirm the limit', 'note_kind': 'continue', **extra})

    def test_waiting_on_someone_defaults_to_the_review_schedule(self):
        self.store.config = {**self.app.config, 'digest_at': '09:15'}
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET due='2026-10-27' WHERE id=?", (self.sid,))
        saved = self.waiting()
        self.assertEqual(saved['returns_at'], wait_until('2026-10-27', '09:15'))
        self.assertEqual(self.row()['status'], 'prepared')
        self.at = saved['returns_at']
        self.store.wake_snoozed()
        self.assertEqual(json.loads(self.row()['outcome'])['state'], 'still_waiting')

    def test_waiting_on_someone_uses_an_explicit_local_time(self):
        saved = self.waiting(wait_until='2026-10-27T10:30')
        self.assertEqual(saved['returns_at'], '2026-10-27T09:30:00+00:00')
        self.at = at(2026, 10, 27, 10, 29)
        self.store.wake_snoozed()
        self.assertEqual(json.loads(self.row()['outcome'])['state'], 'waiting')
        self.at = saved['returns_at']
        self.store.wake_snoozed()
        self.assertEqual(json.loads(self.row()['outcome'])['state'], 'still_waiting')

    def test_wait_without_a_reminder_still_comes_back_on_new_evidence(self):
        self.store.decide(self.sid, 'other', 'Wait for their answer. Do not remind me.', 'chat-no-reminder', 'dashboard')
        self.assertIsNone(self.waiting(no_reminder=True)['returns_at'])
        self.at = at(2026, 11, 10, 9)
        self.store.wake_snoozed()
        self.assertNotIn('until', json.loads(self.row()['outcome']))
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'two', 'kind': 'gmail.message',
            'occurred_at': a.now(), 'title': 'New build', 'body': 'Here is the answer.', 'deleted': False,
            'metadata': {'from': 'sam@example.com', 'thread_id': 't1', 'labels': ['INBOX']}}])
        updated = self.store.suggest('reply', 'Review the answer', 'The supplier replied.', [2], card_id=self.sid)
        self.assertEqual(updated['status'], 'pending')

    def test_conflicting_timing_fields_save_nothing(self):
        job = self.run_job()
        for outcome, fields in [
            ('waiting', {'recheck': True}), ('waiting', {'snooze_until': '2026-10-27'}),
            ('snoozed', {'recheck': True}), ('answered', {'wait_until': '2026-10-27'}),
            ('waiting', {'wait_until': '2026-10-27', 'no_reminder': True}),
            ('waiting', {'wait_until': 'not a date'}),
        ]:
            with self.subTest(outcome=outcome, fields=fields), self.assertRaises(ValueError):
                self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': job, 'body': 'Result.',
                                            'waiting_on': 'The supplier to reply', 'outcome': outcome, **fields})
        self.assertEqual(self.row()['status'], 'instructions')

    def test_legacy_waits_are_spread_across_local_mornings_even_on_a_sealed_machine(self):
        self.store = a.Store(Path(self.temp.name) / 'sealed.sqlite', protect=True)
        self.at = at(2026, 10, 24, 1)
        with self.store.connect() as db:
            for i, due in enumerate((None, None, '2026-10-01', '2026-10-02', None)):
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at,due,outcome) "
                           "VALUES(?,?,'Check the order','Waiting.','[]','[]','prepared',?,?,?)",
                           (str(i), str(i), at(2026, 10, i + 1, 9), due,
                            json.dumps({'state': 'waiting', 'waiting_on': 'The supplier to reply'})))
        self.store.wake_snoozed()
        with self.store.connect() as db:
            slots = dict((row['id'], json.loads(row['outcome'])['until']) for row in db.execute('SELECT id,outcome FROM suggestions'))
        self.assertEqual(slots, {'2': at(2026, 10, 24, 9), '3': at(2026, 10, 24, 9), '0': at(2026, 10, 25, 9),
                                 '1': at(2026, 10, 25, 9), '4': at(2026, 10, 26, 9)})
        with closing(sqlite3.connect(self.store.path)) as db:
            raw = db.execute("SELECT outcome FROM suggestions WHERE id='2'").fetchone()[0]
        self.assertNotIn(slots['2'], raw)
        self.assertTrue(message_seal.is_sealed_json(raw))
        def returned():
            with self.store.connect() as db:
                return [r[0] for r in db.execute("SELECT suggestion_id FROM todo_moves WHERE reason='legacy_chase_time' ORDER BY id")]
        self.at = at(2026, 10, 27, 2)  # the Machine missed the scheduled mornings
        self.store.wake_snoozed()
        self.assertEqual(returned(), [])
        for day, expected in [(27, ['2', '3']), (28, ['2', '3', '0', '1']), (29, ['2', '3', '0', '1', '4'])]:
            self.at = at(2026, 10, day, 9)
            self.store.wake_snoozed()
            self.store.wake_snoozed()
            self.assertEqual(returned(), expected)

    def test_a_date_alone_lands_in_the_morning_and_offsets_are_kept(self):
        self.assertEqual(a.asked_snooze_time('2026-10-27'), '2026-10-27T08:00:00+00:00')
        self.assertEqual(a.asked_snooze_time('2026-10-27T09:00:00+01:00'), '2026-10-27T08:00:00+00:00')
        for bad in ('next tuesday', '', '2026-10-21T09:00', '2028-01-01'):
            with self.assertRaises(ValueError):
                a.asked_snooze_time(bad)

    def test_bad_time_saves_nothing(self):
        with self.assertRaises(ValueError):
            self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': self.run_job(), 'body': 'Later.',
                                        'outcome': 'snoozed', 'snooze_until': 'someday', 'note_kind': 'new_ask'})
        self.assertEqual(self.row()['status'], 'instructions')

    def test_the_run_is_told_a_reminder_about_the_card_is_its_snooze(self):
        job = {'job_id': 'a' * 32, 'suggestion_id': self.sid}
        prompt = a.preparation_prompt(job)
        self.assertIn("outcome:'snoozed'", prompt)
        self.assertIn('Do not also add an automation', prompt)
        self.assertIn('Europe/Brussels', prompt)
        self.assertIn('Thu 2026-10-22 10:06', prompt)
        self.assertIn("outcome:'snoozed'", (Path(__file__).parent.parent.joinpath('PREPARATION.md')).read_text())


class DashboardSnoozedLine(unittest.TestCase):
    def test_dashboard_says_until_when(self):
        html = dashboard_parts.assemble(Path(__file__).parent.parent)
        self.assertIn("return line('Snoozed until '+snoozedUntil(s.snoozed_until))", html)
        start = html.index("let DL='en-US'")  # the date and time helpers (machine/locale_prefs.py): a Machine without a region
        helpers = html[start:html.index('\n', html.index('const fmtDHM=', start))]
        root = Path(__file__).parent.parent  # t(), the page's own, over the English catalog
        english = (root / 'i18n/en.json').read_text(encoding='utf-8')
        words = f'const I18N={{en:{english}}};\n' + (root / 'dashboard/shell-kit-i18n.js').read_text(encoding='utf-8')
        script = (words + helpers + "\nconst snoozedUntil=" + html.split('const snoozedUntil=', 1)[1].split('\n', 1)[0]
                  + "\nconsole.log(snoozedUntil('2026-10-27T08:00:00+00:00'))")
        node = shutil.which('node')
        if not node:
            self.skipTest('node is not installed')
        out = subprocess.run([node, '-'], input=script, capture_output=True, text=True, env={**os.environ, 'TZ': 'Europe/Brussels'})
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(out.stdout.strip(), 'Tue, Oct 27 at 09:00')


if __name__ == '__main__':
    unittest.main()
