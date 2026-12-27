"""The owner's booking link in a draft that offers to meet (machine/app/booking_link.py): the one they sent several people
lately, never one from someone else, and none when they have none."""
import datetime as dt
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

import machine.main as machine_main
from machine.app import booking_link, preparation
import timeutil

MINE = 'https://calendly.com/robin-hale/intro'


class BookingLink(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        accounts = [{'id': 'g', 'service': 'gmail', 'email': 'robin@larkspur.example'}]
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': accounts, 'openclaw_workspace': self.temp.name}
        self.store.accounts, self.store.config, self.count = accounts, self.app.config, 0

    def send(self, link, *people, days=10, sender='Robin Hale <robin@larkspur.example>', labels=('SENT',), before='Pick a time that suits you: '):
        at = dt.datetime.fromisoformat(timeutil.now()) - dt.timedelta(days=days)
        found = []
        for person in people:
            self.count += 1
            found.append({'account_id': 'g', 'source_id': f'm{self.count}', 'kind': 'gmail.message', 'occurred_at': at.isoformat(), 'title': 'Meeting',
                          'body': f'Hi,\n\n{before}{link}.\n\nRobin', 'deleted': False,
                          'metadata': {'from': sender, 'to': f'{person}@harbor.example', 'thread_id': f't{self.count}', 'labels': list(labels)}})
        self.store.commit_page('g', {}, found)

    def found(self):
        end = time.monotonic() + 20
        while booking_link._kept.finding and time.monotonic() < end:
            time.sleep(0.01)
        self.assertFalse(booking_link._kept.finding)

    def line(self):
        booking_link.line(self.app)  # the first ask only starts the look
        self.found()
        return booking_link.line(self.app)

    def test_a_press_with_nothing_kept_never_waits_for_the_look(self):
        go, looking, looks = threading.Event(), threading.Event(), []

        def look(store):
            looks.append(1)
            looking.set()
            return go.wait(30) and MINE

        self.addCleanup(self.found)
        self.addCleanup(go.set)
        with mock.patch.object(booking_link, 'sent_link', look):
            began = time.monotonic()
            self.assertEqual([booking_link.line(self.app) for _ in range(3)], ['', '', ''])
            self.assertLess(time.monotonic() - began, 5)
            self.assertTrue(looking.wait(20), 'the look runs beside it')  # its thread may start after the asks
            self.assertEqual(len(looks), 1, 'one looks at a time')
            go.set()
            self.found()
            self.assertIn(MINE, booking_link.line(self.app))
            self.assertEqual(len(looks), 1)

    def test_a_look_that_fails_leaves_the_line_out(self):
        with mock.patch.object(booking_link, 'sent_link', side_effect=OSError('no disk')):
            self.assertEqual(self.line(), '')
        self.found()

    def test_the_round_has_it_ready_but_not_while_the_app_starts(self):
        self.send(MINE, 'pia', 'tom', 'ann')
        key = str(self.store.path)
        for since in (None, time.monotonic()):
            self.app.workers_since = since
            booking_link.make_ready(self.app)
            self.assertNotIn(key, {**booking_link._kept.found, **booking_link._kept.finding})
        self.app.workers_since = time.monotonic() - booking_link.AFTER_START - 1
        booking_link.make_ready(self.app)
        self.found()
        self.assertIn(MINE, booking_link.line(self.app))

    def test_the_look_goes_no_further_than_an_accounts_newest_messages(self):
        self.send(MINE, 'pia', 'tom', 'ann', days=30)
        with mock.patch.object(booking_link, 'READ', 2):
            self.assertEqual(booking_link.sent_link(self.store), '')
        self.assertIn(MINE, booking_link.sent_link(self.store))
        with self.store.connect() as db:
            plan = ' '.join(r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + booking_link._SENT, ('g', '2026', 5, '[]')))
        self.assertIn('events_account_time (account_id=? AND occurred_at>?)', plan)
        self.assertNotIn('SCAN events', plan)

    def test_the_link_sent_to_several_people_is_theirs(self):
        self.send(MINE + '?utm_source=a', 'pia', 'tom')
        self.assertEqual(booking_link.sent_link(self.store), '')  # two people: too few
        self.send(MINE + '/', 'ann')
        self.assertIn(booking_link.sent_link(self.store), (MINE, MINE + '/'))
        line = self.line()
        self.assertIn(MINE, line)
        self.assertIn('never replaces a time', line)
        prompt = preparation.preparation_prompt({'job_id': 'j', 'suggestion_id': 's'}, config=self.app.config, booking=line)
        self.assertIn(MINE, prompt)

    def test_what_is_not_their_own_link(self):
        for name, args, options in (
                ('one person, many times', (MINE, 'pia', 'pia', 'pia'), {}),
                ('long ago', (MINE, 'pia', 'tom', 'ann'), {'days': 120}),
                ('no booking page', ('https://larkspur.example/robin', 'pia', 'tom', 'ann'), {}),
                ('someone else sent it', (MINE, 'pia', 'tom', 'ann'), {'sender': 'Kim <kim@harbor.example>', 'labels': ('INBOX',)}),
                ('only in what they quoted', (MINE, 'pia', 'tom', 'ann'), {'before': 'Fine.\n\nOn Mon, 5 Oct 2026 at 10:00, Kim <kim@harbor.example> wrote:\n> '})):
            with self.subTest(name):
                self.setUp()
                self.send(*args, **options)
                self.assertEqual(booking_link.sent_link(self.store), '')
                self.assertEqual(self.line(), '')

    def test_the_newest_of_two_wins(self):
        self.send(MINE, 'pia', 'tom', 'ann', days=30)
        self.send('https://cal.com/robin/30min', 'pia', 'tom', 'ann', days=3)
        self.assertEqual(booking_link.sent_link(self.store), 'https://cal.com/robin/30min')

    def test_a_link_in_the_config_goes_first(self):
        self.send(MINE, 'pia', 'tom', 'ann')
        self.app.config['booking_links'] = {'intro call': 'https://larkspur.example/meet'}
        line = booking_link.line(self.app)
        self.assertIn('intro call: https://larkspur.example/meet', line)
        self.assertNotIn(MINE, line)


if __name__ == '__main__':
    unittest.main()
