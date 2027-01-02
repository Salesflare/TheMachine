"""Who left their organization, by the automatic reply their address sends (machine/people/departures.py): which mail is read, what counts of an
answer, when it goes again, and the counts. Made-up people, no model: the replies are written here."""
import contextlib
import datetime as dt
import json
import sqlite3
import unittest
from unittest import mock

import deletion_reach
import test_graph as tg
from machine.graph import core as graph
from machine.people import bounces, departures, detail_page
from machine.sources import detail_sources, enrichment
from machine.store import mail_met

ON = {'detail_sources': True}  # departures is on by default
OFF = {'departures': False}
KIM = 'email:kim@globex.example'
GONE = 'I no longer work at Globex. Please write to Lee Bos, lee@globex.example.'
LEFT = {'says': 'left', 'quote': 'I no longer work at Globex.', 'leaves': 'organization', 'last_day': '', 'instead': [{'name': 'Lee Bos', 'email': 'lee@globex.example'}]}
AWAY = {'says': 'away', 'quote': '', 'last_day': '', 'instead': []}


class Departures(unittest.TestCase):
    add, build = tg.Graph.add, tg.Graph.build

    def setUp(self):
        tg.Graph.setUp(self)
        enrichment.detail_sources_step(self.store.connect, ON, '2026-06-01T08:00:00+00:00')
        self.add(tg.mail(40, 'Sam <sam@acme.com>', 'kim@globex.example', labels=['SENT']), tg.mail(39, 'Kim Peeters <kim@globex.example>', 'sam@acme.com'))

    def auto(self, days, text=GONE, who='Kim Peeters <kim@globex.example>', subject='Automatic reply: Quote', **more):
        m = tg.mail(days, who, 'sam@acme.com', **{'auto_submitted': True, **more})
        m['title'], m['body'] = subject, text
        self.add(m)
        return m['source_id']

    def run_once(self, *said):
        """One run that answers every reply with `said`, by turns; returns the texts it sent."""
        self.build()
        with self.store.connect() as db:
            state = departures.prepare(db, {**tg.CONFIG, **ON}, tg.NOW)
            items = [i for b in state['batches'] for i in b['items'].values()]
            answers = iter(said)
            self.found = departures.conclude(db, state, [json.dumps({str(n): next(answers) for n in b['items']}) for b in state['batches']])
        return [i['text'] for i in items]

    def left(self, identifier=KIM):
        with self.store.connect() as db:
            return [json.loads(r['value']) for r in detail_sources.rows(db, identifier, 'left')]

    def test_left_is_kept_with_who_to_write_to_and_read_once(self):
        self.auto(5)
        self.assertEqual(self.run_once(LEFT), [GONE])
        self.assertEqual(self.left(), [{'instead': [{'name': 'Lee Bos', 'email': 'lee@globex.example'}]}])
        self.auto(3, subject='Automatic reply: Another mail')
        self.assertEqual(self.run_once(), [], 'the same reply to another mail costs nothing')
        self.assertEqual(len(self.left()), 1)

    def test_which_mail_is_read(self):
        self.auto(9, 'Receipt for you', who='Kim Peeters <kim@globex.example>', auto_submitted=None)  # their own words
        self.auto(7, who='Info <info@globex.example>')
        self.auto(6, list_id='<news.globex.example>')
        self.auto(5, who='Mail Delivery Subsystem <mailer-daemon@globex.example>')
        self.auto(4, who='Sam <sam@acme.com>', labels=['SENT'])
        self.assertEqual(self.run_once(), [])
        self.auto(3, GONE + '\n\nOn Mon, 1 Jun 2026 at 10:00, Sam <sam@acme.com> wrote:\n> When are you on holiday?')
        self.assertEqual(self.run_once(AWAY), [GONE], 'never the mail it answers')
        self.assertEqual(self.left(), [])

    def test_only_what_stands_in_the_reply_counts(self):
        judged = lambda **said: departures.judged({**LEFT, **said}, 'Automatic reply', GONE + ' My last day was 29 May.', 'kim@globex.example', '2026-06-01T09:00:00+00:00')
        self.assertEqual(judged(), ('left', None, [{'name': 'Lee Bos', 'email': 'lee@globex.example'}]))
        self.assertEqual(judged(quote='She resigned.')[0], 'other')
        self.assertEqual(judged(quote='')[0], 'other')
        self.assertEqual([judged(leaves=x)[0] for x in ('part', 'unclear', '')], ['other'] * 3)
        oak = 'I no longer work on the Oak rollout. For anything else I am still at Globex.'
        said = {**LEFT, 'quote': 'I no longer work on the Oak rollout.', 'leaves': 'part', 'instead': []}
        self.assertEqual(departures.judged(said, '', oak, 'kim@globex.example', '2026-06-01T09:00:00+00:00')[0], 'other', 'a project is no organization')
        self.assertEqual(judged(last_day='2026-05-29')[1], '2026-05-29')
        self.assertEqual([judged(last_day=x)[1] for x in ('2062-05-29', 'May', None)], [None] * 3)
        self.assertEqual(judged(instead=[{'name': 'Ann Roe', 'email': 'ann@globex.example'}, {'name': 'Kim', 'email': 'kim@globex.example'}, 'Lee', {'name': 'Lee Bos'}])[2], [{'name': 'Lee Bos'}])
        self.assertEqual(judged(says='away')[0], 'away')

    def test_it_goes_when_they_write_again_or_are_only_away(self):
        self.auto(20)
        self.run_once(LEFT)
        self.assertEqual(len(self.left()), 1)
        self.add(tg.mail(10, 'Kim Peeters <kim@globex.example>', 'sam@acme.com'))
        self.run_once()
        self.assertEqual(self.left(), [], 'they still write from there')
        self.auto(8, GONE + ' Really.')
        self.run_once(LEFT)
        self.assertEqual(len(self.left()), 1)
        self.auto(6, 'Back on Monday')
        self.run_once(AWAY)
        self.assertEqual(self.left(), [])

    def test_a_mail_before_the_last_day_says_nothing(self):
        text = 'My last day at Globex is 28 May.'
        last = (tg.NOW - dt.timedelta(days=4)).date().isoformat()
        self.auto(20, text)
        self.add(tg.mail(10, 'Kim Peeters <kim@globex.example>', 'sam@acme.com'))
        self.run_once({**LEFT, 'quote': text, 'last_day': last, 'instead': []})
        self.assertEqual(self.left(), [{'on': last}])
        self.add(tg.mail(1, 'Kim Peeters <kim@globex.example>', 'sam@acme.com'))
        self.run_once()
        self.assertEqual(self.left(), [])

    def test_an_answer_that_is_none_is_asked_again_and_given_up(self):
        self.auto(5)
        for _ in range(departures.TRIES):
            self.assertEqual(self.run_once({'says': 'gone'}), [GONE])
            self.assertEqual(self.found, {'error': 'no_answer'})
        self.assertEqual((self.run_once(), self.left()), ([], []))

    def test_a_deleted_message_and_switching_off_take_it_along(self):
        source = self.auto(5)
        self.run_once(LEFT)
        with self.store.connect() as db:
            deletion_reach.gone(db, 'message', [db.execute('SELECT id FROM events WHERE source_id=?', (source,)).fetchone()[0]], words=True)
        self.assertEqual(self.left(), [])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM departure_reads').fetchone()[0], 0)
        self.auto(4)
        self.run_once(LEFT)
        self.assertEqual(len(self.left()), 1)
        with self.store.connect() as db:
            self.assertTrue(departures.clear(db))
            self.assertFalse(departures.clear(db))
        self.assertEqual(self.left(), [])

    def test_a_long_past_is_read_in_pages(self):
        for day in range(12, 2, -1):
            self.auto(day, f'Reply {day}')
        self.auto(400, 'Too long ago')
        with mock.patch.multiple(departures, PAGE=3, PAGES=1):
            self.build()
            with self.store.connect() as db:
                seen = [len(departures.prepare(db, {**tg.CONFIG, **ON}, tg.NOW)['batches']) and db.execute('SELECT count(*) FROM departure_reads').fetchone()[0] for _ in range(6)]
        self.assertEqual((seen[0], seen[-1]), (3, 10))

    def test_nobody_waits_while_it_reads(self):
        for days, who in ((9, 'Kim Peeters <kim@globex.example>'), (8, 'Lee Bos <lee@globex.example>')):
            self.auto(days, who=who)
        self.run_once(LEFT, {**LEFT, 'instead': []})
        for days, who in ((5, 'Kim Peeters <kim@globex.example>'), (4, 'Lee Bos <lee@globex.example>')):
            self.auto(days, GONE + ' Bye.', who=who)
        self.build()
        looks = []

        def free(real):
            def look(*args):
                with contextlib.closing(sqlite3.connect(self.store.path, timeout=0)) as other:
                    other.execute('BEGIN IMMEDIATE')  # "database is locked" when the reading holds it
                looks.append(real.__name__)
                return real(*args)
            return look
        with mock.patch.object(departures, 'PAGE', 1), mock.patch.object(departures, 'PAGES', 50), mock.patch.object(departures, 'sender', free(departures.sender)), \
                mock.patch.object(departures, '_stands', lambda *a: free(self.gone)(*a)), self.store.connect() as db:
            self.assertEqual(departures.prepare(db, {**tg.CONFIG, **ON}, tg.NOW)['asked'], 2)
        self.assertEqual((looks.count('gone'), 'sender' in looks), (2, True))

    @staticmethod
    def gone(*_):
        return False

    def test_the_counts_are_numbers(self):
        self.auto(9)
        self.auto(8)
        self.auto(6, list_id='<news.globex.example>')
        self.build()
        got = departures.counts(self.store.connect, {**tg.CONFIG, **OFF}, current=tg.NOW)
        self.assertEqual({k: got[k] for k in ('automatic', 'from_people', 'senders', 'from_known_people', 'known_people', 'different_replies', 'answers', 'on')},
                         {'automatic': 3, 'from_people': 2, 'senders': 1, 'from_known_people': 2, 'known_people': 1, 'different_replies': 1, 'answers': 0, 'on': False})
        self.run_once(LEFT)
        got = departures.counts(self.store.connect, {**tg.CONFIG, **ON}, current=tg.NOW)
        self.assertEqual(got['read'], {'left': 1, 'away': 0, 'other': 0, 'wait': 0, 'people_who_left': 1, 'name_who_to_write_to': 1, 'give_a_last_day': 0, 'still_stands': 1, 'looking_back': False})
        self.assertNotIn('kim', json.dumps(got).lower())
        with mock.patch.object(departures, 'COUNT_PAGE', 1):
            self.assertEqual(departures.counts(self.store.connect, {**tg.CONFIG, **ON}, current=tg.NOW), got, 'the same in more turns')


class Said(unittest.TestCase):
    """What a page and a draft say of it, and where a new email goes."""
    add, build, setUp, auto, run_once = Departures.add, Departures.build, Departures.setUp, Departures.auto, Departures.run_once
    LEE, NEW = 'lee@globex.example', 'kim@initech.example'
    DRAFT = {'kind': 'email', 'account_id': 'work', 'to': ['kim@globex.example'], 'subject': 'Hello', 'body': 'Hi Kim'}

    def gone(self, *more, **reply):
        self.auto(5, **reply)
        self.add(tg.mail(4, 'Sam <sam@acme.com>', self.LEE, labels=['SENT']), tg.mail(3, f'Lee Bos <{self.LEE}>', 'sam@acme.com'), *more)
        self.run_once({**LEFT, 'last_day': ''})

    def test_the_page_says_it_with_its_source_until_not_right(self):
        self.gone()
        with self.store.connect() as db:
            view = {'kind': 'person', 'id': KIM, 'emails': [{'value': 'kim@globex.example', 'by': 'messages'}]}
            said, = graph.with_bounces(db, view)['left']
            self.assertEqual((said['organization'], said['last_day'], said['write_to_instead']), ('Globex', None, [{'name': 'Lee Bos', 'email': self.LEE, 'id': 'email:' + self.LEE}]))
            answer = detail_page.answer(db, KIM, 'left', value='kim@globex.example')
            self.assertEqual((answer['can_say_not_right'], answer['values'][0]['said']), (True, [{'source': 'automatic_reply', 'at': said['said_on'], 'event_id': said['event_id']}]))
            self.assertEqual(detail_page.answer(db, KIM, 'left', value=self.LEE)['values'], [])
            graph.not_right(db, KIM, 'left', 'kim@globex.example', tg.NOW.isoformat())
            self.assertEqual((departures.left(db, ['kim@globex.example']), detail_page.answer(db, KIM, 'left', value='kim@globex.example')['values']), ({}, []))
            graph.not_right(db, KIM, 'left', 'kim@globex.example', tg.NOW.isoformat(), undo=True)
            self.assertEqual(list(departures.left(db, ['KIM@globex.example', None])), ['kim@globex.example'])

    def test_a_draft_says_it_and_keeps_its_address_without_a_newer_one(self):
        self.gone()
        with self.store.connect() as db:
            self.assertEqual(bounces.mark_draft(db, self.DRAFT)['left']['kim@globex.example']['write_to_instead'][0]['name'], 'Lee Bos')
            self.assertEqual(bounces.steer(db, self.DRAFT, [])[0], self.DRAFT, 'the text is for Kim: never sent to Lee by itself')
            self.assertEqual(bounces.steer(db, None, ['kim@globex.example', self.LEE])[1], ['kim@globex.example', self.LEE])
            self.assertNotIn('left', bounces.mark_draft(db, {**self.DRAFT, 'to': [self.LEE]}))

    def test_nothing_changes_who_a_draft_goes_to(self):
        """Not even to the address they write from since, with a reply their mail service checked."""
        self.gone(verified_sender=True)
        with self.store.connect() as db:
            graph.person_edit(db, KIM, {'emails': ['kim@globex.example', self.NEW]}, tg.NOW.isoformat())
        self.add(tg.mail(1, f'Kim Peeters <{self.NEW}>', 'sam@acme.com'))
        self.build()
        with self.store.connect() as db:
            while mail_met.step(db):
                pass
            for draft in (self.DRAFT, {**self.DRAFT, 'thread_id': 'x'}):
                self.assertEqual(bounces.steer(db, draft, [])[0], draft)
            self.assertIn('kim@globex.example', bounces.mark_draft(db, self.DRAFT)['left'], 'the draft says it')
            self.assertNotIn('left', bounces.mark_draft(db, {**self.DRAFT, 'to': [self.NEW]}))
            seen = graph.with_bounces(db, {'id': KIM, 'kind': 'person', 'emails': ['kim@globex.example', self.NEW]})
            self.assertEqual((seen['emails'], len(seen['left'])), (['kim@globex.example', self.NEW], 1))

    def test_a_bounce_never_sends_to_an_address_they_left(self):
        self.gone()
        with self.store.connect() as db:
            graph.person_edit(db, KIM, {'emails': ['kim@globex.example', self.NEW]}, tg.NOW.isoformat())
        self.build()
        with self.store.connect() as db:
            bounces.ensure(db)
            db.execute("INSERT INTO email_bounces(address,kind,bounced_at,updated_at) VALUES(?,'hard',?,?)", (self.NEW, tg.NOW.isoformat(), tg.NOW.isoformat()))
            draft = {**self.DRAFT, 'to': [self.NEW]}
            self.assertEqual((bounces.working(db, self.NEW), bounces.steer(db, draft, [])[0]), (None, draft))

    def test_a_forged_reply_sends_nobody_to_a_stranger(self):
        """Anyone can write Kim's address in a From. Unless the owner's mail service checked it, only an address at Kim's own organization is
        named, on the page, the draft and a reply; and it never goes anywhere by itself."""
        stranger = {'name': 'Accounts', 'email': 'pay@globex-invoices.example'}
        text = 'I no longer work at Globex. Please write to Accounts, pay@globex-invoices.example, or Lee Bos, lee@sales.globex.example.'
        said = {**LEFT, 'instead': [stranger, {'name': 'Lee Bos', 'email': 'lee@sales.globex.example'}]}
        for days, checked, named in ((5, {}, ['lee@sales.globex.example']), (4, {'verified_sender': True}, [stranger['email'], 'lee@sales.globex.example'])):
            self.auto(days, text=text + ' ' * days + str(days), **checked)
            self.run_once(said)
            with self.store.connect() as db:
                draft = bounces.steer(db, self.DRAFT, [])[0]
                self.assertEqual((draft, [w['email'] for w in bounces.mark_draft(db, draft)['left']['kim@globex.example']['write_to_instead']]), (self.DRAFT, named))

    def test_a_mailbox_at_a_mail_provider_is_no_organization(self):
        who = 'Pat Low <pat.low@gmail.com>'
        self.add(tg.mail(30, 'Sam <sam@acme.com>', 'pat.low@gmail.com', labels=['SENT']), tg.mail(29, who, 'sam@acme.com'))
        self.auto(5, who=who)
        self.run_once(LEFT)
        with self.store.connect() as db:
            self.assertEqual(departures.left(db, ['pat.low@gmail.com']), {})



class Sealed(Departures):
    """The same on a sealed database, as every Machine has."""

    def setUp(self):
        store = tg.machine_main.Store
        with mock.patch.object(tg.machine_main, 'Store', lambda path: store(path, protect=True)):
            super().setUp()
        self.assertTrue(self.store.protected)


if __name__ == '__main__':
    unittest.main()
