"""Phone hints and native messages, using the notification inbox and a sealed store."""
import datetime as dt
import json
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import assistant
from machine.app import sync
from machine.sources import phone_app
from machine.store import phone_previews


STAMP = dt.datetime(2026, 12, 16, 12, tzinfo=dt.timezone.utc)


class PhoneAhead(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.app = object.__new__(assistant.App)
        self.phone = {'id': 'phone', 'service': 'android', 'transport': 'machine-app'}
        self.li = {'id': 'li-work', 'service': 'linkedin', 'poll_seconds': 3600, 'active_hours': [0, 24]}
        self.other = {**self.li, 'id': 'li-other'}
        self.accounts = [self.phone, self.li, self.other, {'id': 'wa', 'service': 'whatsapp'},
                         {'id': 'slack', 'service': 'slack'}, {'id': 'mail', 'service': 'gmail'}]
        self.app.config = {'accounts': self.accounts}
        self.store = self.app.store = assistant.Store(Path(temp.name) / 'events.sqlite', protect=True)
        self.store.config = self.app.config
        self.store.accounts = self.accounts
        self.store.phone_read = lambda *args: self.app.phone_read(*args)
        self.app.collector_wake = Mock()
        self.app.stop = threading.Event()
        self.clock = 1000
        for target, value in [('machine.app.sync.time.monotonic', lambda: self.clock),
                              ('machine.store.events.now', lambda: STAMP.isoformat()),
                              ('machine.app.sync.now', lambda: STAMP.isoformat()),
                              ('machine.store.phone_previews.now', lambda: STAMP.isoformat())]:
            p = patch(target, side_effect=value)
            self.addCleanup(p.stop)
            p.start()

    def add(self, source_id, minute, *, account=None, name='Mira Vale', conversation='c1', group=False, body=None):
        account = account or self.li
        self.store.commit_page(account['id'], {'mode': 'incremental'}, [
            dict(account_id=account['id'], kind='linkedin.message', source_id=source_id,
                 occurred_at=(STAMP + dt.timedelta(minutes=minute)).isoformat(), title=name, body=body or 'An older message',
                 deleted=False, metadata=dict(conversation_id=conversation, chat_name=name, group=group, from_me=False,
                                              sender_display='Oren Marsh' if group else name))])
        return self.id(source_id)

    def note(self, key, minute=-1, text='3 new messages: Mira Vale - First line.\nMira Vale - The connection failed…',
             **extra):
        stamp = STAMP + dt.timedelta(minutes=minute)
        item = dict(key=key, package='com.linkedin.android', posted_at_ms=int(stamp.timestamp() * 1000),
                    text=text, **extra)
        raw = phone_app.envelope('fixture-phone', item, clock=STAMP.timestamp)
        row = {'id': raw['id'], 'payload': json.dumps(raw), 'received_at': stamp.isoformat()}
        events, _ = self.store.android_feed_batch(self.phone, [row], settle=False, transport='machine_app')
        self.store.commit_page(self.phone['id'], {}, events)
        return self.id(events[0]['source_id'])

    def id(self, source_id):
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (source_id,)).fetchone()[0]

    def test_three_notifications_wake_each_possible_account_only_once(self):
        for n in range(3):
            self.note(str(n))
        self.app.collector_wake.assert_not_called()
        self.ready()
        self.assertCountEqual([call.args for call in self.app.collector_wake.call_args_list],
                              [(self.li['id'],), (self.other['id'],)])
        self.app.collector_wake.reset_mock()
        self.note('another')
        self.ready(299)
        self.app.collector_wake.assert_not_called()
        self.ready(1)
        self.assertEqual(self.app.collector_wake.call_count, 2)

    def ready(self, seconds=5):
        self.clock += seconds
        self.app.queued_phone_reads()

    def test_named_account_is_the_only_one_woken(self):
        self.li['email'], self.other['email'] = 'one@example.test', 'two@example.test'
        self.note('named', subtext='two@example.test')
        self.ready()
        self.app.collector_wake.assert_called_once_with(self.other['id'])

    def test_live_sources_and_other_notification_categories_do_not_wake(self):
        for package in ('com.whatsapp', 'com.Slack', 'com.google.android.gm', 'com.linkedin.android'):
            note = {'account_id': self.phone['id'], 'kind': 'android.notification', 'source_id': package,
                    'occurred_at': STAMP.isoformat(), 'title': 'Reminder', 'body': 'A debug fixture.',
                    'deleted': False, 'metadata': {'package_name': package,
                                                   'category': 'reminder' if package == 'com.linkedin.android' else 'msg'}}
            self.store.commit_page(self.phone['id'], {}, [note])
        self.ready()
        self.app.collector_wake.assert_not_called()

    def test_hours_signin_security_and_backoff_still_hold(self):
        for error in ('linkedin_signed_out', 'linkedin_security_check', 'linkedin_browser_stalled'):
            with self.subTest(error=error):
                self.app.__dict__.pop('_phone_reads', None)
                self.store.failed(self.other['id'], assistant.SourceError(error, retry_after=3600))
                self.li['active_hours'] = [1, 2]
                self.note(error, subtext='unknown account')
                self.ready()
                self.app.collector_wake.assert_not_called()

    def test_conversation_shows_and_opens_a_read_then_replaces_the_preview(self):
        anchor = self.add('older', -180)
        self.store.phone_read = None  # a preview already kept before the service started
        note = self.note('rollup')
        todo = self.store.suggest('fixture:connection', 'Check the connection', 'It failed.', [anchor, note])['id']
        found = self.app.message_context_quiet(todo)
        self.assertEqual([p['body'] for p in found['phone']], ['First line.', 'The connection failed…'])
        self.assertEqual(found['phone'][-1]['phone'], note)
        self.ready()
        self.app.collector_wake.assert_called_once_with(self.li['id'])
        self.add('one', -2, body='First line.')
        self.assertEqual([p['body'] for p in self.app.message_context_quiet(todo)['phone']], ['The connection failed…'])
        direct = self.add('direct', -1, body='The connection failed after the update.')
        found = self.app.message_context_quiet(todo)
        self.assertFalse(found.get('phone'))
        self.assertEqual(found['phone_matches'][direct], [note])
        # The next review can keep the native evidence without rewriting or notifying the same to-do.
        echoed = self.store.suggest('fixture:new-key', 'Check the connection again', 'A new title from the review.', [direct], match=True)
        self.assertEqual(echoed['id'], todo)
        with self.store.connect() as db:
            self.assertEqual([tuple(r) for r in db.execute('SELECT id,title,body FROM suggestions')],
                             [(todo, 'Check the connection', 'It failed.')])

    def test_lines_of_one_message_are_that_message(self):
        """LinkedIn's notification gives a message's greeting and its next paragraph as two lines, or two messages."""
        self.add('old', -30)
        split = self.note('split', text='2 new messages: Mira Vale - Hi Sam,\nMira Vale - Hope you are doing well! Sorry for the slow…')
        with self.store.connect() as db:
            before, _ = phone_previews.thread(db, self.accounts, db.execute("SELECT * FROM events WHERE source_id='old'").fetchone())
            self.assertEqual(len(before), 2)
        full = self.add('full', -1, body='Hi Sam,\n\nHope you are doing well! Sorry for the slow reply, it was a busy week.\n\nThanks!')
        with self.store.connect() as db:
            row = db.execute('SELECT * FROM events WHERE id=?', (full,)).fetchone()
            previews, matches = phone_previews.thread(db, self.accounts, row)
        self.assertEqual((previews, matches), ([], {full: [split]}))

    def test_a_line_the_message_does_not_hold_stays_a_preview(self):
        full = self.add('full', -2, body='Hi Sam,\n\nHope you are doing well! Sorry for the slow reply.')
        self.note('more', text='3 new messages: Mira Vale - Hi Sam,\nMira Vale - Hope you are doing well! Sorry for the slow…\nMira Vale - And one more thing')
        with self.store.connect() as db:
            row = db.execute('SELECT * FROM events WHERE id=?', (full,)).fetchone()
            previews, matches = phone_previews.thread(db, self.accounts, row)
        self.assertEqual([p['body'] for p in previews], ['And one more thing'])
        self.assertEqual(list(matches), [full])

    def test_first_name_and_group_sender_are_not_conversation_matches(self):
        mira = self.add('mira', -180)
        other = self.add('second-mira', -180, name='Mira Reed', conversation='c2')
        group = self.add('group', -180, name='Field Crew', conversation='g1', group=True)
        self.note('short', text='1 new message: Mira - First line.')
        self.note('sender', text='1 new message: Oren Marsh - First line.')
        for anchor in (mira, other, group):
            self.assertFalse(self.app.message_context_quiet(None, event=anchor).get('phone'))
        self.note('named-group', text='Field Crew - Oren Marsh: The west gate is open.', category='msg')
        self.assertEqual([p['body'] for p in self.app.message_context_quiet(None, event=group)['phone']],
                         ['The west gate is open.'])

    def test_no_cross_account_guess_and_no_preview_from_a_second_sender(self):
        mira = self.add('mira-work', -60)
        other = self.add('mira-personal', -60, account=self.other)
        self.li['email'], self.other['email'] = 'one@example.test', 'two@example.test'
        self.note('ambiguous', text='3 new messages: Mira Vale - The green crate is here.')
        self.assertFalse(self.app.message_context_quiet(None, event=mira)['phone'])
        self.assertFalse(self.app.message_context_quiet(None, event=other)['phone'])
        note = self.note('scoped', text='3 new messages: Mira Vale - The red crate is here.\nPia Crow - Talk later.',
                         subtext='one@example.test')
        self.assertFalse(self.app.message_context_quiet(None, event=other)['phone'])
        todo = self.store.suggest('fixture:phone-only', 'Pick up the red crate', 'It is ready.', [note])['id']
        found = self.app.message_context_quiet(todo)
        self.assertEqual(found['event_id'], mira)
        self.assertEqual([p['body'] for p in found['phone']], ['The red crate is here.'])

    def test_busy_browser_retries_quickly_then_leaves_the_normal_delay(self):
        for service in ('linkedin', 'x'):
            with self.subTest(service=service):
                account = {**self.li, 'service': service}
                busy = lambda: assistant.SourceError(service + '_browser_busy', retry_after=600)
                success = {'mode': 'incremental', 'events': 0}
                self.app.stop.wait = Mock(return_value=False)
                with patch.object(sync, 'sync_source', side_effect=[busy(), busy(), success]) as read:
                    self.assertEqual(self.app.sync_retrying(account), success)
                    self.assertEqual(read.call_count, 3)
                self.assertLessEqual(sum(c.args[0] for c in self.app.stop.wait.call_args_list), 120)
                self.app.stop.wait.reset_mock()
                with patch.object(sync, 'sync_source', side_effect=busy()) as read, self.assertRaises(assistant.SourceError) as found:
                    self.app.sync_retrying(account)
                self.assertEqual(found.exception.retry_after, account['poll_seconds'])
                self.assertGreater(read.call_count, 2)
                self.assertLessEqual(read.call_count, 4)
