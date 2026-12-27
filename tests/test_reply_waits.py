"""When they reply, in the Snooze menu (machine/store/reply_waits.py): the to-do waits without a reminder until a message comes in
its conversation, and Unsnooze puts it back as it was. Offered only where someone can answer."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import machine.main as machine_main
from machine.owner_error import OwnerError
from machine.store import cards, reply_waits


def mail(source_id, thread='t1', sender='Pia Lund <pia@harbor.example>', at='2026-10-19T09:00:00+00:00', **meta):
    return {'account_id': 'g', 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': at, 'title': 'Tent for the party', 'body': 'Which day suits you?',
            'metadata': {'from': sender, 'to': 'robin@larkspur.example', 'thread_id': thread, 'message-id': f'<{source_id}@harbor.example>', **meta}, 'deleted': False}


class ReplyWaits(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': [{'id': 'g', 'service': 'gmail', 'email': 'robin@larkspur.example', 'transport': 'gog'}], 'prepare_ahead': False}
        self.store.accounts, self.store.config = self.app.config['accounts'], self.app.config

    def todo(self, message=None):
        self.store.commit_page('g', {}, [message or mail('m1')])
        return self.app.action('suggest', {'title': 'Pick a day for the tent', 'body': 'Pia asks which day.', 'event_ids': [1], 'newer_checked': [1]})['id']

    def card(self, sid):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())

    def wait(self, sid, decision='w1'):
        return self.store.decide(sid, 'snooze', '', decision, 'dashboard', snooze_option='reply')

    def test_who_can_answer_is_read_again_only_when_the_message_changed(self):
        sid, known = self.todo(), {}
        with self.store.connect() as db:
            ask = lambda: reply_waits.names(db, [self.card(sid)], self.store.accounts, known)
            self.assertEqual(ask(), {sid: 'Pia Lund'})
            with mock.patch.object(reply_waits, '_name', side_effect=AssertionError('read again')):
                self.assertEqual(ask(), {sid: 'Pia Lund'})
        self.store.commit_page('g', {}, [mail('m1', sender='Tom Berg <tom@harbor.example>')])
        with self.store.connect() as db:
            self.assertEqual(reply_waits.names(db, [self.card(sid)], self.store.accounts, known), {sid: 'Tom Berg'})
            db.execute('UPDATE events SET deleted=1')
            self.assertEqual((reply_waits.names(db, [self.card(sid)], self.store.accounts, known), known), ({}, {}))

    def test_it_waits_without_a_reminder_and_their_message_brings_it_back(self):
        sid = self.todo()
        self.assertEqual(self.wait(sid)['waiting_on'], 'Pia Lund')
        card = self.card(sid)
        outcome = json.loads(card['outcome'])
        self.assertEqual((card['status'], outcome['state'], outcome['waiting_on'], outcome['no_reminder'], card['snoozed_until']),
                         ('prepared', 'waiting', 'Pia Lund', True, None))
        with self.store.connect() as db:
            self.assertEqual(cards.waiting_due(db, '2036-01-01T00:00:00+00:00', include_undated=True), [])  # no time brings it back
            self.assertEqual(db.execute("SELECT count(*) FROM deliveries WHERE status='queued'").fetchone()[0], 0)
        self.store.commit_page('g', {}, [mail('m2', at='2026-10-20T09:00:00+00:00')])
        self.app.action('suggest', {'title': 'Confirm Friday with Pia', 'body': 'She can do Friday.', 'event_ids': [2], 'newer_checked': [1, 2]})
        self.assertEqual((self.card(sid)['status'], self.card(sid)['title']), ('pending', 'Confirm Friday with Pia'))

    def test_unsnooze_puts_it_back_as_it_was_and_a_time_replaces_the_wait(self):
        sid = self.todo()
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',outcome=?,next_action=? WHERE id=?",
                       (json.dumps({'state': 'needs_you', 'needs': 'Which day?'}), json.dumps({'kind': 'open', 'label': 'Open it', 'url': 'https://harbor.example'}), sid))
        was = self.card(sid)
        self.wait(sid)
        self.wait(sid, 'w2')  # pressed again: still back to how it was
        self.assertEqual(self.card(sid)['next_action'], was['next_action'])  # what was ready stays with it
        self.assertTrue(self.store.decide(sid, 'accept', '', 'u1', 'dashboard')['unsnoozed'])
        card = self.card(sid)
        self.assertEqual((card['status'], json.loads(card['outcome']), card['next_action']), ('prepared', json.loads(was['outcome']), was['next_action']))
        self.wait(sid, 'w3')
        self.store.decide(sid, 'snooze', '', 's1', 'dashboard', snooze_option='1w')
        card = self.card(sid)
        self.assertEqual((card['status'], card['resume_status'], json.loads(card['outcome'])['state']), ('snoozed', 'prepared', 'needs_you'))
        self.wait(sid, 'w4')  # from Later too
        self.store.decide(sid, 'accept', '', 'u2', 'dashboard')
        self.assertEqual((self.card(sid)['status'], self.card(sid)['snoozed_until']), ('prepared', None))

    def test_a_run_it_stopped_starts_again(self):
        sid = self.todo()
        self.store.decide(sid, 'accept', '', 'a1', 'dashboard')
        self.wait(sid)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM preparations').fetchone()[0], 'cancelled')
        self.store.decide(sid, 'accept', '', 'u1', 'dashboard')
        with self.store.connect() as db:
            self.assertEqual((self.card(sid)['status'], db.execute('SELECT status FROM preparations').fetchone()[0]), ('accepted', 'queued'))

    def test_only_where_someone_can_answer(self):
        own = dict(sender='Robin <robin@larkspur.example>', labels=['SENT'])
        for name, message, who in (
                ('a person', mail('m1'), 'Pia Lund'),
                ('by address only', mail('m1', sender='pia@harbor.example'), 'pia@harbor.example'),
                ('the owner wrote last', mail('m1', **own, to='Pia Lund <pia@harbor.example>'), 'Pia Lund'),
                ('a no-reply address', mail('m1', sender='Harbor <no-reply@harbor.example>'), ''),
                ('a newsletter', mail('m1', list_unsubscribe=True), ''),
                ('a note to self', mail('m1', **own), '')):
            with self.subTest(name):
                self.setUp()
                sid = self.todo(message)
                with self.store.connect() as db:
                    self.assertEqual(reply_waits.names(db, [self.card(sid)], self.store.accounts).get(sid, ''), who)
                if not who:
                    with self.assertRaises(OwnerError):
                        self.wait(sid)
                    self.assertEqual(self.card(sid)['status'], 'pending')


if __name__ == '__main__':
    unittest.main()
