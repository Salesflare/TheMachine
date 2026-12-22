"""A one-turn reply that looks something up first (machine/app/one_turn_lookup.py): fixed reads inside the to-do's own
side, a second turn with what they found, and the full run when that isn't enough. Offline."""
import datetime as dt
import json
import tempfile
import time
import unittest
from pathlib import Path

import machine.main as machine_main
from machine.app import one_turn_lookup
from machine.prompts import one_turn as prompts

ACCOUNTS = [{'id': 'work-mail', 'service': 'gmail', 'transport': 'gog', 'email': 'robin@larkspur.example', 'boundary': 'work:Larkspur'},
            {'id': 'work-cal', 'service': 'calendar', 'transport': 'gog', 'email': 'robin@larkspur.example', 'boundary': 'work:Larkspur'},
            {'id': 'home-mail', 'service': 'gmail', 'transport': 'gog', 'email': 'robin@home.example', 'boundary': 'personal'},
            {'id': 'home-cal', 'service': 'calendar', 'transport': 'gog', 'email': 'robin@home.example', 'boundary': 'personal'}]


def mail(source_id, thread, body, account='work-mail', at='2026-11-20T09:15:00+00:00', title='Your order'):
    return {'account_id': account, 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': at, 'title': title, 'body': body, 'deleted': False,
            'metadata': {'from': 'Tobias Brandt <tobias@fjordline.example>', 'to': 'Robin Hale <robin@larkspur.example>', 'thread_id': thread,
                         'message-id': f'<{source_id}@mail.example>'}}


def meeting(source_id, account, start, end, title, **meta):
    return {'account_id': account, 'source_id': source_id, 'kind': 'calendar.event', 'occurred_at': start, 'title': title, 'body': '', 'deleted': False,
            'metadata': {'end_at': end, 'status': 'confirmed', **meta}}


def draft(text='Hi Tobias,\n\nIt is DL-88213.\n\nBest,\nRobin', **details):
    return f'DRAFT\n{text}\nEND\n' + json.dumps({'reply_to': 1, 'body': 'Gives the order number.', **details})


def look(**what):
    return 'LOOK UP: ' + json.dumps(what)


class Lookups(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': ACCOUNTS, 'prepare_ahead': False, 'database': str(Path(self.temp.name) / 'e.sqlite'), 'owner_name': 'Robin Hale',
                           'openclaw_workspace': self.temp.name, 'one_turn_replies': True, 'one_turn_lookups': True}
        self.store.accounts, self.store.config = ACCOUNTS, self.app.config
        self.asked, self.replies = [], []
        self.app.one_turn_model = self.model
        self.store.commit_page('work-mail', {}, [mail('m1', 'th-41', 'Which order number do you have?')])
        self.sid = self.app.action('suggest', {'dedupe_key': 'order', 'title': 'Send Tobias the order number', 'body': 'He asks for it.', 'event_ids': [1]})['id']

    def model(self, text):
        self.asked.append(text)
        reply = self.replies[len(self.asked) - 1]
        return reply() if callable(reply) else reply

    def do(self, *replies):
        """The starts that went to the Gateway for this press."""
        self.replies = replies
        self.store.decide(self.sid, 'accept', '', 'click-1', 'dashboard')
        sent = []
        self.app.preparation_step(lambda request: sent.append(request) or {'status': 'admitted'})
        return [r for r in sent if r.get('message')]

    def saved(self):
        with self.store.connect() as db:
            return db.execute('SELECT next_action FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0] or ''

    def job(self):
        with self.store.connect() as db:
            return db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone()[0]

    def test_it_looks_up_then_answers_in_a_second_turn(self):
        self.store.commit_page('work-mail', {}, [mail('m2', 'th-7', 'Order confirmation DL-88213 for Larkspur.')])
        self.assertEqual(self.do(look(messages=['order confirmation']), draft()), [])
        self.assertEqual(len(self.asked), 2)
        self.assertTrue(self.asked[1].startswith(self.asked[0]))  # the provider's cache holds the first part
        self.assertIn('DL-88213', self.asked[1][len(self.asked[0]):])
        self.assertIn('It is DL-88213.', self.saved())

    def test_words_that_are_never_together_still_find_the_nearest_message(self):
        self.store.commit_page('work-mail', {}, [mail('m2', 'th-7', 'Order confirmation DL-88213 for Larkspur.')])
        self.do(look(messages=['DL-88213 delivery desks']), 'MORE: x')
        self.assertIn('Order confirmation DL-88213', self.asked[1])

    def test_a_search_stays_on_the_to_dos_own_side(self):
        self.store.commit_page('home-mail', {}, [mail('h1', 'th-9', 'Order confirmation HOME-1 for the garden.', 'home-mail')])
        for what in ({'messages': ['order confirmation']}, {'people': ['tobias@fjordline.example']}):
            with self.subTest(what):
                self.asked = []
                found = self.app.one_turn_lookups({'job_id': 'none', 'suggestion_id': self.sid}, one_turn_lookup.asked(what))
                self.assertNotIn('HOME-1', json.dumps(found))
        self.do(look(messages=['order confirmation']), 'MORE: the order number')
        self.assertNotIn('HOME-1', self.asked[1])

    def test_a_day_says_when_the_owner_is_taken_and_only_names_this_sides_meetings(self):
        self.store.commit_page('work-cal', {}, [
            meeting('c1', 'work-cal', '2026-12-15T09:00:00+00:00', '2026-12-15T10:00:00+00:00', 'Budget round'),
            meeting('c2', 'work-cal', '2026-12-15T13:00:00+00:00', '2026-12-15T14:00:00+00:00', 'Turned down', attendees=[{'self': True, 'responseStatus': 'declined'}])])
        self.store.commit_page('home-cal', {}, [meeting('c3', 'home-cal', '2026-12-15T11:00:00+00:00', '2026-12-15T12:00:00+00:00', 'Dentist')])
        self.do(look(days=['2026-12-15']), draft())
        told = self.asked[1]
        self.assertIn('Budget round', told)
        for hidden in ('Dentist', 'Turned down'):
            self.assertNotIn(hidden, told)
        self.assertEqual(told.count('Taken (private)'), 1)

    def test_without_a_calendar_an_empty_day_is_never_told_as_free(self):
        self.app.config['accounts'] = self.store.accounts = [a for a in ACCOUNTS if a['service'] == 'gmail']
        self.assertEqual(len(self.do(look(days=['2026-12-15']))), 1)
        self.assertEqual(len(self.asked), 1)

    def test_the_full_run_takes_over_with_what_was_found(self):
        self.store.commit_page('work-mail', {}, [mail('m2', 'th-7', 'Order confirmation DL-88213 for Larkspur.')])
        sent = self.do(look(messages=['order confirmation']), 'MORE: which of the two orders')
        self.assertEqual(len(sent), 1)
        self.assertIn('DL-88213', sent[0]['message'])
        self.assertIn('Looked up for this to-do a moment ago', sent[0]['message'])
        self.assertFalse(self.saved())

    def test_what_the_full_run_was_not_given_it_can_read(self):
        self.store.commit_page('work-mail', {}, [mail('m2', 'th-7', 'Order confirmation DL-88213 for Larkspur. ' + 'word ' * 4000)])
        self.do(look(messages=['order confirmation']))
        again = self.app.action('events', {'account_ids': ['work-mail'], 'event_ids': [2], '_prep_run': self.job()})
        self.assertNotIn('already_read', again)

    def test_it_asks_once(self):
        self.assertEqual(len(self.do(look(messages=['order']), look(messages=['confirmation']))), 1)
        self.assertEqual(len(self.asked), 2)

    def test_a_slow_or_broken_lookup_goes_to_the_full_run(self):
        real, limit = self.app.events_action, one_turn_lookup.LOOKUP_SECONDS

        def broken(*args, **kwargs):
            raise RuntimeError('no')
        for name, events in (('broken', broken), ('slow', lambda *a, **k: time.sleep(1) or real(*a, **k))):
            with self.subTest(name):
                self.setUp()
                one_turn_lookup.LOOKUP_SECONDS = 0.2
                self.app.events_action = events
                try:
                    self.assertEqual(len(self.do(look(messages=['order']))), 1)
                finally:
                    one_turn_lookup.LOOKUP_SECONDS = limit
                    time.sleep(1.2 if name == 'slow' else 0)  # its read ends before the store goes
                self.assertEqual(len(self.asked), 1)

    def test_off_it_has_three_forms_and_no_lookup(self):
        self.app.config['one_turn_lookups'] = None
        self.assertEqual(len(self.do(look(messages=['order']))), 1)
        self.assertEqual(len(self.asked), 1)
        self.assertNotIn('LOOK UP', self.asked[0])
        self.assertIn('exactly one of three forms', self.asked[0])

    def test_a_newer_message_that_is_here_whole_is_answered_too(self):
        self.store.commit_page('work-mail', {}, [mail('m2', 'th-41', 'Never mind the number, just the date please.', at='2026-11-21T09:15:00+00:00')])
        self.assertEqual(self.do(draft()), [])
        self.assertIn('just the date please', self.asked[0])

    def test_a_long_newer_message_goes_to_the_full_run(self):
        self.store.commit_page('work-mail', {}, [mail('m2', 'th-41', 'word ' * 20_000, at='2026-11-21T09:15:00+00:00')])
        self.assertEqual(len(self.do(draft())), 1)
        self.assertEqual(self.asked, [])

    def test_the_page_says_what_it_is_doing(self):
        seen = []

        def first():
            seen.append(self.app.preparation_progress(self.sid)['steps'])
            return look(messages=['order'], days=['2026-12-15'])

        def second():
            seen.append(self.app.preparation_progress(self.sid)['steps'])
            return draft()
        self.do(first, second)
        self.assertEqual([s['title'] for s in seen[0]], ['Thinking'])
        self.assertEqual(seen[1][-1]['title'], 'Thinking')
        self.assertEqual({s['title'] for s in seen[1][:-1]}, {'Reading the messages', 'Checking the calendar'})


class Asked(unittest.TestCase):
    def test_only_the_fixed_forms_count(self):
        self.assertEqual(one_turn_lookup.asked({'messages': ['a  b', 'a b', 3, ''], 'people': 'Tobias', 'days': ['2026-12-15', 'tomorrow'], 'files': ['x']}),
                         [('messages', 'a b'), ('day', '2026-12-15')])
        self.assertEqual(one_turn_lookup.asked(['a']), [])
        many = one_turn_lookup.asked({'messages': [str(n) for n in range(9)], 'days': [(dt.date(2026, 12, 1) + dt.timedelta(n)).isoformat() for n in range(20)]})
        self.assertEqual(len(many), one_turn_lookup.MOST + one_turn_lookup.DAYS)

    def test_parse(self):
        self.assertEqual(prompts.parse(look(messages=['order'])), ('look', {'messages': ['order']}))


if __name__ == '__main__':
    unittest.main()
