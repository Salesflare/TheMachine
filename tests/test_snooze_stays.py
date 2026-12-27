"""A to-do the owner snoozed stays snoozed when only automated mail comes in about it, and keeps that mail; a person, or
anything that can't wait, brings it back as before."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
import timeutil


def mail(source_id, sender='Parcel Desk <no-reply@parcels.example>', title='Your parcel is on its way', **meta):
    return {'account_id': 'g', 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': '2026-10-20T09:00:00+00:00', 'title': title,
            'body': 'It arrives later this week.', 'metadata': {'from': sender, 'thread_id': source_id, **meta}, 'deleted': False}


class SnoozeStays(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': [{'id': 'g', 'service': 'gmail', 'email': 'robin@larkspur.example'}], 'prepare_ahead': False}
        self.store.commit_page('g', {}, [mail('first')])
        self.sid = self.suggest(1, dedupe_key='parcel', title='Collect the parcel', due=self.day(9))['id']
        with self.store.connect() as db:
            db.execute("UPDATE deliveries SET status='sent',message_id='42'")
        self.store.decide(self.sid, 'snooze', '', 'snooze-1', 'dashboard', snooze_option='1w')

    def day(self, days):
        return (dt.datetime.fromisoformat(timeutil.now()) + dt.timedelta(days=days)).date().isoformat()

    def suggest(self, event, **args):
        return self.app.action('suggest', {'title': 'Collect the parcel', 'body': 'It is at the shop.', 'event_ids': [event], 'newer_checked': list(range(1, 9)), **args})

    def later(self, message, **args):
        self.store.commit_page('g', {}, [message])
        return self.suggest(2, dedupe_key='parcel-2', card_id=self.sid, title='Collect the parcel at the station', body='It moved to the station.', **args)

    def card(self):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM suggestions WHERE id=?', (self.sid,)).fetchone())

    def test_automated_mail_is_kept_with_it_and_wakes_nothing(self):
        until = self.card()['snoozed_until']
        self.assertTrue(self.later(mail('second'))['attached'])
        card = self.card()
        self.assertEqual((card['status'], card['snoozed_until'], card['title']), ('snoozed', until, 'Collect the parcel'))
        self.assertEqual((sorted(json.loads(card['event_ids'])), card['body']), ([1, 2], 'It moved to the station.'))
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM deliveries WHERE status='queued'").fetchone()[0], 0)
            self.assertEqual(db.execute("SELECT count(*) FROM decisions WHERE choice='update'").fetchone()[0], 1)

    def test_what_wakes_it(self):
        group = {'list_id': '<team.larkspur.example>', 'google_group': '123'}
        for name, message, args in (
                ('a person', mail('second', 'Pia Lund <pia@harbor.example>'), {}),
                ('a reply', mail('second', **{'in-reply-to': '<x@parcels.example>'}), {}),
                ('a person through a group', mail('second', 'Pia Lund <pia@harbor.example>', **group), {}),
                ('only filed under Updates', mail('second', 'Pia Lund <pia@harbor.example>', labels=['CATEGORY_UPDATES']), {}),
                ('a payment that failed', mail('second', title='Payment failed for your parcel'), {}),
                ('urgent', mail('second'), {'urgent': True}),
                ('for now', mail('second'), {'when': 'now'}),
                ('another due date', mail('second'), {'due': self.day(3)}),
                ('more important', mail('second'), {'importance': 'high'})):
            with self.subTest(name):
                self.setUp()
                self.assertTrue(self.later(message, **args)['brought_back'])
                self.assertEqual(self.card()['status'], 'pending')

    def test_the_same_due_date_said_again_is_no_change(self):
        self.later(mail('second'), due=self.day(9))
        self.assertEqual(self.card()['status'], 'snoozed')

    def test_one_that_waits_for_an_answer_is_not_the_owners_snooze(self):
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET awaiting='{\"delegated\":true}'")
        self.later(mail('second'))
        self.assertEqual(self.card()['status'], 'pending')

    def test_a_prepared_result_keeps_its_words(self):
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET resume_status='prepared',body='The draft is ready.'")
        self.later(mail('second'))
        self.assertEqual((self.card()['status'], self.card()['body']), ('snoozed', 'The draft is ready.'))


if __name__ == '__main__':
    unittest.main()
