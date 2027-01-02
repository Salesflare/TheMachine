"""A change that is only said in a message (machine/routines/said_changes.py), from the small model's answer to the lines of a to-do. The model is a
stand-in, everything is made up, nothing is sent."""
import datetime as dt
import json
import re
import unittest
from unittest import mock

import test_consequence_step as base
from machine.routines import consequence_look, consequences, said_changes
from machine.store import findings
from pinned import pinned

AT, AFTER = '2027-02-20T09:00:00+00:00', '2027-02-20T09:10:00+00:00'
SLIPS = {'kind': 'date', 'quote': 'The CSV export moves to March 9.', 'topic': 'CSV export', 'was': '', 'now': 'March 9', 'day': '2027-03-09', 'promise': 1}


class Said(base.Setup):
    def setUp(self):
        super().setUp()
        self.read, self.found = [], [SLIPS]
        self.app.finding_model = self.small

    def small(self, config, text):
        if 'no longer work as they stand' in text:
            return json.dumps({'holds': True, 'known': 0, 'rows': []})
        self.read.append(text)
        return json.dumps({'changes': [{'message': self.news, **c} for c in self.found]})

    def on(self, event, at, node='project:1'):
        with self.store.connect() as db:
            db.execute("INSERT OR IGNORE INTO graph_nodes(id,kind,name,info,strength,signals) VALUES(?,'project','Export','{}',1,1)", (node,))
            db.execute('INSERT OR IGNORE INTO graph_events(node_id,event_id,at) VALUES(?,?,?)', (node, event, at))
        return event

    def wrote(self, at, to, title, body, account='work', **more):
        return self.on(self.mail(at, title, body, account, **{'from': 'sam@harbor.example', 'to': to, 'labels': ['SENT'], **more}), at)

    def promise(self, event, who='Ada Acker', what='the CSV export', due='2027-02-26', account='work', direction='mine'):
        with self.store.connect() as db:
            return db.execute("INSERT INTO promises(direction,who,what,due,check_at,event_id,account_id,status,created_at,updated_at) VALUES(?,?,?,?,?,?,?,'open','2027-02-01T09:00:00+00:00','2027-02-01T09:00:00+00:00')",
                              (direction, who, what, due, due or '2027-03-01', event, account)).lastrowid

    def slips(self, body='The CSV export moves to March 9. A customer found a leak.', account='work', **more):
        self.news = self.on(self.mail(AT, 'Export', body, account, **{'from': 'Priya <priya@harbor.example>', 'to': 'sam@harbor.example', **more}), AT)
        return self.news

    def turned(self, at=AFTER):
        with pinned(at):
            change = self.app.consequences_next()
            if not change and self.app._consequences_unread:
                self.app.consequences_read(self.app._consequences_unread)
                change = self.app.consequences_next()
            return change

    def rows(self, change):
        return [(r['what'], r['why'], r['sure'], r['who']) for r in change['rows'] if not r.get('loose')]  # the small model's own are in test_counts_on.py

    def test_who_was_promised_told_or_waits_and_what_announces_it(self):
        self.promise(self.wrote('2027-02-01T09:00:00+00:00', 'ada@acme.example', 'Going live', 'The CSV export will be there on February 26.'))
        self.wrote('2027-02-02T09:00:00+00:00', 'ben@bold.example', 'Proposal', 'With the CSV export in February.')
        self.on(self.mail('2027-02-03T09:00:00+00:00', 'Choice', 'We decide once the CSV export is there.', 'work', **{'from': 'Dora <dora@delta.example>'}), '2027-02-03T09:00:00+00:00')
        self.on(self.mail('2027-02-04T09:00:00+00:00', 'Lunch', 'Lunch on February 26?', 'work', **{'from': 'Tom <tom@other.example>'}), '2027-02-04T09:00:00+00:00')
        self.mail('2027-02-04T09:00:00+00:00', 'CSV export', 'The CSV export of February 26, for your home.', 'home')
        self.event('2027-02-01T09:00:00+00:00', 'news', '2027-03-01T10:00:00+01:00', '2027-03-01T10:30:00+01:00', title='Newsletter: CSV export is live', account='workcal')
        self.slips()
        change = self.turned()
        self.assertEqual((change['kind'], change['topic'], change['was']['start'], change['now']['start']), ('said_date', 'CSV export', '2027-02-26', '2027-03-09'))
        self.assertEqual(self.rows(change), [('event', 'announces', True, ''), ('told', 'promised', True, 'Ada Acker <ada@acme.example>'), ('told', 'old_value', True, 'ben@bold.example'), ('told', 'depends', False, 'Dora <dora@delta.example>')])
        with pinned(AFTER):
            self.assertEqual(self.app._consequences(change), 'shown')
        row, lines = self.todo()
        self.assertEqual(row['title'], 'CSV export is now on Mar 9')
        self.assertEqual([x['text'] for x in lines], ['Newsletter: CSV export is live is in the calendar on Mar 1. Move it?', 'Ada Acker still counts on Feb 26. Tell Ada Acker about the change?',
                                                      'ben@bold.example still counts on Feb 26. Tell them about the change?'])
        self.assertNotIn('leak', json.dumps(lines))  # what the team says stays there

    def test_it_reads_every_message_once_and_no_mailing(self):
        self.promise(self.wrote('2027-02-01T09:00:00+00:00', 'ada@acme.example', 'Going live', 'The CSV export will be there on February 26.'))
        self.on(self.mail(AT, 'CSV export news', 'The CSV export moves.', 'work', list_unsubscribe='<x>'), AT)
        self.slips()
        self.assertTrue(self.turned())
        self.assertEqual(len(self.read), 1)
        self.assertNotIn('CSV export news', self.read[0])
        self.turned()
        self.assertEqual(len(self.read), 1)  # each message once

    def letters(self, n, sender='Priya <priya@harbor.example>', on=True, **more):
        """n messages with nothing new in them; on: the same project as the promise."""
        for i in range(n):
            event = self.mail(AT, f'Note {i}', f'Nothing new, number {i}.', 'work', **{'from': sender, 'to': 'sam@harbor.example', **more})
            self.news = self.on(event, AT) if on else event

    def days(self):
        """The messages that are read on one day, turn after turn."""
        self.found = []
        for _ in range(8):
            self.turned()
        return [int(n) for t in self.read for n in re.findall(r'\nM(\d+) ', t)]

    def test_a_day_stops_at_its_share_of_the_purse_and_what_is_left_is_counted(self):
        self.promise(self.wrote('2027-02-01T09:00:00+00:00', 'ada@acme.example', 'Going live', 'The CSV export will be there on February 26.'))
        self.turned('2027-02-19T09:00:00+00:00')
        self.letters(60)
        with mock.patch.object(findings, '_purse', lambda config: 2.0), mock.patch.object(findings, '_dollars', lambda config, tokens_in, tokens_out, model: (tokens_in + tokens_out) / 1e5):
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                findings.set_state(db, 'all', 'purse:2027-02', 1.55)
            first = len(self.days())
            self.assertIn(first, (20, 30))
            with self.store.connect() as db:
                day = json.loads(findings.state(db, 'consequences', 'reading'))
                self.assertAlmostEqual(day['room'], 0.025)  # half of 45 cents, over the 9 days this month still has
                self.assertGreater(findings.left(db, {}), 0.4)
                counts = lambda now: consequences.report(db, base.CONFIG, dt.datetime.fromisoformat(now), dt.timezone.utc)['messages']  # noqa: E731
                self.assertEqual(counts('2027-02-20T12:00:00+00:00'), {'read': first, 'left': 0, 'waiting': 60 - first})
                self.assertEqual(counts('2027-02-25T12:00:00+00:00'), {'read': first, 'left': 60 - first, 'waiting': 0})
                self.assertIn(f"Messages read for it: {first}. Never read, as the days' share of the budget was used up: {60 - first}. Still to read: 0",
                              consequences.lines(consequences.report(db, base.CONFIG, dt.datetime.fromisoformat('2027-02-25T12:00:00+00:00'), dt.timezone.utc)))
            self.turned('2027-02-21T09:10:00+00:00')
            self.assertGreater(sum(len(re.findall(r'\nM\d', t)) for t in self.read), first)  # the next day has its own

    def test_ten_times_the_mail_leaves_the_end_of_the_month_its_own(self):
        left = 2.0
        for day in range(1, 32):
            room = said_changes.day_room(left, dt.date(2027, 3, day))
            left -= room
            self.assertGreater(room, 0.03)
        self.assertGreater(left, 0.2)

    @mock.patch.object(said_changes, 'PLAN_TOKENS', 3000)
    def test_where_words_cost_nothing_a_day_stops_too(self):
        self.promise(self.wrote('2027-02-01T09:00:00+00:00', 'ada@acme.example', 'Going live', 'The CSV export will be there on February 26.'))
        self.letters(60)
        with mock.patch.object(findings, '_purse', lambda config: None):
            self.assertLess(0, len(got := self.days()))
            self.assertLess(len(got), 60)

    def test_the_most_important_conversations_first(self):
        self.promise(self.wrote('2027-02-01T09:00:00+00:00', 'ada@acme.example', 'Going live', 'The CSV export will be there on February 26.'))
        self.letters(1, 'Shop <noreply@shop.example>', on=False, auto_submitted=True)
        with self.store.connect() as db:  # an automatic one that names a day, the last in line
            db.execute("UPDATE events SET body='It comes on February 24.' WHERE id=?", (self.news,))
        order = [self.news]
        self.letters(1, 'Somebody <some@body.example>', on=False)
        order.append(self.news)
        self.letters(1, 'Kim <kim@delta.example>', on=False)
        order.append(self.news)
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,info,strength,signals) VALUES('person:kim','person','Kim','{}',2,1)")
            db.execute("INSERT INTO graph_events(node_id,event_id,at) VALUES('person:kim',?,?)", (self.news, AT))
        self.letters(1, thread_id='ours')
        promised = self.news
        self.letters(1, 'Somebody <some@body.example>', on=False, thread_id='ours')  # the same conversation goes with it
        order += [self.news, promised]
        with mock.patch.object(said_changes, 'BATCH', 1):
            self.assertEqual(self.days(), [promised, self.news, *order[2::-1]])

    def test_only_what_the_message_says_and_no_word_of_it_is_kept(self):
        m = [{'id': 7, 'text': 'Export\nThe CSV export\nmoves to March 9.', 'promises': [{'id': 1}]}]
        parse = lambda **c: said_changes.parse({'changes': [{'message': 7, **SLIPS, 'quote': 'The CSV export moves to March 9.', **c}]}, m)[7]['changes']  # noqa: E731
        got = parse()
        self.assertEqual((m[0]['text'][slice(*got[0]['topic'])], got[0]['day'], got[0]['promise']), ('CSV export', '2027-03-09', 1))
        self.assertEqual([parse(quote='It slips.'), parse(topic='PDF export'), parse(now='April 2'), parse(kind='mood'), parse(message=8)], [[]] * 5)
        self.assertEqual(['was' in parse(was=w)[0] for w in ('PDF export', 'CSV')], [False, True])  # an old value it doesn't give is left out
        self.assertEqual([len(parse(message=x)) for x in ('M7', '7', 'M8', 'M#')], [1, 1, 0, 0])
        self.assertEqual([m[0]['text'][slice(*parse(topic=x)[0]['topic'])] for x in ('CSV export news moves', 'the CSV export slips')], ['CSV export', 'The CSV export'])
        self.assertEqual([c['day'] for c in parse(day='2027-04-02')], [''])
        self.assertEqual([c['promise'] for c in parse(promise=99)], [0])
        self.promise(self.wrote('2027-02-01T09:00:00+00:00', 'ada@acme.example', 'Going live', 'The CSV export will be there on February 26.'))
        self.slips()
        self.turned()
        with self.store.connect() as db:
            kept = findings.state(db, 'consequences', 'said')
        self.assertNotIn('export', kept.casefold())

    def test_a_document_with_the_old_date_gets_a_line_and_a_team_mate_who_talks_about_it_none(self):
        self.promise(self.wrote('2027-02-01T09:00:00+00:00', 'ada@acme.example', 'Going live', 'The CSV export will be there on February 26.'))
        page = self.on(self.mail('2027-02-02T09:00:00+00:00', 'Plan for the CSV export', 'Live on February 26.', 'work'), '2027-02-02T09:00:00+00:00')
        with self.store.connect() as db:
            db.execute("UPDATE events SET kind='docs.page' WHERE id=?", (page,))
        self.on(self.mail('2027-02-03T09:00:00+00:00', 'Work', 'I build the CSV export.', 'work', **{'from': 'Kim <kim@harbor.example>'}), '2027-02-03T09:00:00+00:00')
        self.slips()
        self.assertEqual([(r['what'], r['why'], r['id'] == page) for r in self.turned()['rows'] if not r.get('loose')], [('told', 'promised', False), ('doc', 'old_value', True)])

    def test_without_a_small_model_nothing_is_read(self):
        self.promise(self.wrote('2027-02-01T09:00:00+00:00', 'ada@acme.example', 'Going live', 'The CSV export will be there on February 26.'))
        self.slips()
        self.app.finding_model = None
        with pinned(AFTER), mock.patch('machine.app.consequences.models.small_model', return_value=None):
            self.app.consequences_next()
            self.assertEqual(self.app.consequences_read(self.app._consequences_unread), 0)
        with self.store.connect() as db:
            self.assertIsNone(findings.state(db, 'consequences', 'reading'))

    def test_on_a_machine_that_knows_each_message_is_work_it_shows(self):
        """A built Graph writes a message's side (work), while a change goes by its company (work:Harbor)."""
        self.promise(self.wrote('2027-02-01T09:00:00+00:00', 'ada@acme.example', 'Going live', 'The CSV export will be there on February 26.'))
        self.slips()
        with self.store.connect() as db:
            db.execute("UPDATE events SET side='work'")
        change, areas = self.turned(), []
        ask, self.app.finding_ask = self.app.finding_ask, lambda area, *more: areas.append(area) or ask(area, *more)
        with pinned(AFTER):
            self.assertEqual(self.app._consequences(change), 'shown')
        self.assertEqual((change['area'], areas), ('work:Harbor', ['work']))
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute('SELECT area FROM findings')], ['work'])

    def test_a_promise_to_somebody_else_about_something_else_is_not_touched(self):
        first = self.promise(self.wrote('2027-02-01T09:00:00+00:00', 'ada@acme.example', 'Going live', 'The CSV export will be there on February 26.'), what='Make the CSV export live')
        self.promise(self.wrote('2027-02-02T09:00:00+00:00', 'ben@bold.example', 'Training', 'I will run the training day on February 26.'), who='Ben Bold', what='Run the training day for the team')
        self.promise(self.wrote('2027-02-03T09:00:00+00:00', 'dora@delta.example', 'Tool', 'I will send you the import tool live.'), who='Dora', what='Send the import tool, live')
        self.found = []
        news = self.slips()
        with pinned('2027-02-20T09:05:00+00:00'):  # as the review gives it: the messages, as event_ids
            self.store.promise({'id': first, 'due': '2027-03-09', 'reason': 'It moves to March 9', 'event_ids': [news]})
        change = self.turned()
        self.assertEqual((change['kind'], change['event_id']), ('promise_moved', news))
        self.assertEqual([r['who'] for r in change['rows'] if r['why'] == 'promised'], ['Ada Acker <ada@acme.example>'])

    def test_an_edited_or_deleted_message_says_nothing_any_more(self):
        self.promise(self.wrote('2027-02-01T09:00:00+00:00', 'ada@acme.example', 'Going live', 'The CSV export will be there on February 26.'))
        news = self.slips()
        self.assertTrue(self.turned())
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (news,))
        self.assertIsNone(self.turned())

    def test_who_heard_the_new_day_is_left_out(self):
        self.promise(self.wrote('2027-02-01T09:00:00+00:00', 'ada@acme.example', 'Going live', 'The CSV export will be there on February 26.', thread_id='ada'))
        self.slips()
        self.wrote('2027-02-20T09:05:00+00:00', 'ada@acme.example', 'Re: Going live', 'It will be March 9.', thread_id='ada')
        self.assertIsNone(self.turned())

    def test_a_new_account_is_only_ever_a_question(self):
        self.promise(self.wrote('2027-02-01T09:00:00+00:00', 'ada@acme.example', 'Invoice', 'Please pay to our account ending in 7731.'), what='the invoice', due=None)
        self.found = [{'kind': 'payment', 'quote': 'All payments go to the account ending in 2204.', 'topic': 'payments', 'was': 'the account ending in 7731', 'now': 'the account ending in 2204', 'day': '', 'promise': 0}]
        self.slips('Not to the account ending in 7731. All payments go to the account ending in 2204.')
        change = self.turned()
        sure = {'title': '', 'lead': '', 'aside': [], 'more': 0, 'lines': [{'row': 1, 'line': '', 'event': change['rows'][0]['id'], 'quote': 'Please pay to our account ending in 7731.', 'sure': True, 'says': 'Ada has the old account. Tell Ada?', 'step': 'Tell Ada.'}]}
        given = consequence_look.lines(change, sure, lambda i: '')[2]
        self.assertEqual((bool(given), any(x['sure'] for x in given)), (True, False))
        with pinned(AFTER):
            self.assertEqual(self.app._consequences(change), 'shown')
        row, lines = self.todo()
        self.assertEqual(self.asked, [])  # no model writes it
        self.assertEqual([(x['ask'], x['step'], [p['label'] for p in x['picks']]) for x in lines], [(True, '', ['I checked it', 'Not needed'])])
        self.assertIn('by phone', row['body'])

    def test_a_contract_with_another_price_or_that_ended(self):
        event = self.mail(AT, 'New prices', 'From April the plan costs more.', 'work')
        with self.store.connect() as db:
            db.execute("INSERT INTO admin_contracts(id,kind,said) VALUES('a','subscription',?)", (json.dumps({'supplier': 'Hostly', 'price': '49', 'change': {'price': '59', 'event': event}}),))
            db.execute("INSERT INTO admin_contracts(id,kind,said) VALUES('b','subscription',?)", (json.dumps({'supplier': 'Syncline', 'canceled': True, 'papers': [{'event': event}]}),))
            got = said_changes.contract_changes(db, consequences.utc('2027-02-19T00:00:00+00:00'), consequences.matter)
        self.assertEqual([(c['kind'], c['topic'], c['old'], c['new'], bool(c['now'])) for c in got], [('said_price', 'Hostly', '49', '59', True), ('said_service', 'Syncline', '', '', False)])


if __name__ == '__main__':
    unittest.main()
