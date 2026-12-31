"""What an empty first look offers (machine/app/first_ask.py): a person the mail just read is really from, to ask about, and
the next meeting, per view. Made-up mail, no model, nothing sent."""
import datetime as dt
import json
import unittest
from unittest import mock

import test_graph as tg
import test_search_ask as asks
from machine.app import first_ask
from machine.shared_graph import core as shared_graph

DONE = {'at': tg.NOW.isoformat(), 'todos': 0}


def meeting(title, hours, account='work', **meta):
    return {'account_id': account, 'source_id': title, 'kind': 'calendar.event', 'occurred_at': (tg.NOW + dt.timedelta(hours=hours)).isoformat(),
            'title': title, 'body': '', 'deleted': False, 'metadata': meta}


class FirstAsk(unittest.TestCase):
    add, graph = tg.Graph.add, asks.PersonAndDays.graph

    def setUp(self):
        asks.SearchAsk.setUp(self)  # Kim, Lee (this week, work) and Robin (yesterday, personal)

    def look(self, **groups):
        """Each message, by title, as the first look's reviewer sorted it; then what the dashboard gets."""
        with self.store.connect() as db:
            ids = {r['title']: r['id'] for r in db.execute('SELECT id,title FROM events')}
            items = [{'id': ids[t.replace('_', ' ')], 'version': 1, 'read': group} for t, group in groups.items()]
            db.execute("INSERT OR REPLACE INTO analyses(id,started_at,items,status) VALUES('an',?,?,'complete')", (DONE['at'], json.dumps(items)))
        self.app.__dict__.pop('_first_ask', None)
        with mock.patch.object(first_ask.timeutil, 'now', return_value=tg.NOW.isoformat()):
            return first_ask.view(self.app, DONE)

    def who(self, found, view='all'):
        person = ((found or {}).get(view) or {}).get('person')
        return person and (person['name'], person['week'])

    def test_last_week_first_else_this_week_and_no_model(self):
        self.add(asks.work_mail(7, 'Andrea Vale <andrea@initech.example>', 'Rollout', 'The rollout slips.'))
        self.graph()
        found = self.look(Rollout='people', Pilot_timing='people')
        self.assertEqual(found['all']['person'], {'id': 'email:andrea@initech.example', 'name': 'Andrea', 'week': 'last', **asks.LAST_WEEK})
        self.assertEqual(self.who(self.look(Pilot_timing='people')), ('Kim', 'this'))
        self.assertEqual((self.prompts, self.plans), ([], []))

    def test_never_a_newsletter_a_notice_or_a_machine(self):
        self.add({**asks.work_mail(2, 'Nora Print <nora@paper.example>', 'Weekly', 'News.'), 'metadata': {
                     'from': 'Nora Print <nora@paper.example>', 'to': 'sam@acme.example', 'labels': ['INBOX'], 'list_unsubscribe': '<https://x.example>'}},
                 asks.work_mail(2, 'Billy <no-reply@billing.example>', 'Invoice', 'Paid.'))
        self.graph()
        self.assertIsNone(self.who(self.look(Pilot_timing='newsletters', Lunch='notifications')))
        self.assertIsNone(self.who(self.look(Weekly='people', Invoice='people')))  # sorted wrong: still not a person

    def test_each_view_has_its_own(self):
        self.add(asks.work_mail(1, 'Dr Ash <ash@clinic.example>', 'Appointment', 'On Monday.', thread='tpriv'),
                 meeting('Dentist', 20), meeting('Design review', 26), meeting('Football', 3, 'chat'))
        self.graph()
        with self.store.connect() as db:
            shared_graph.ensure(db)
            for title in ('Appointment', 'Dentist'):
                row = db.execute('SELECT id,kind,metadata FROM events WHERE title=?', (title,)).fetchone()
                db.execute('INSERT INTO share_threads(thread,verdict,at) VALUES(?,?,?)',
                           (shared_graph.thread_of(row['kind'], json.loads(row['metadata']), row['id']), 'personal', DONE['at']))
        found = self.look(Appointment='people', Robin_Hart='people')
        self.assertIsNone(self.who(found, 'work'))  # neither the chat nor the clinic's mail in a work mailbox
        self.assertEqual(self.who(found, 'personal'), ('Robin', 'this'))
        self.assertEqual([found[v]['meeting']['title'] for v in ('all', 'work', 'personal')], ['Football', 'Design review', 'Football'])

    def test_a_meeting_they_go_to_within_a_week(self):
        self.add(meeting('Declined', 1, attendees=[{'self': True, 'responseStatus': 'declined'}]), meeting('Canceled', 1, status='cancelled'),
                 meeting('Holiday', 2, all_day=True), meeting('Far off', 24 * 9))
        self.graph()
        self.assertNotIn('meeting', self.look(Lunch='people')['all'])  # Lee, and nothing to go to
        self.add(meeting('Planning', 30))
        self.assertEqual(self.look(Lunch='people')['all']['meeting'], {'title': 'Planning', 'at': (tg.NOW + dt.timedelta(hours=30)).isoformat()})

    def test_only_for_an_ending_without_a_to_do(self):
        for done in (None, {**DONE, 'todos': 1}, {**DONE, 'failed': True}):
            self.assertIsNone(first_ask.view(self.app, done))


if __name__ == '__main__':
    unittest.main()
