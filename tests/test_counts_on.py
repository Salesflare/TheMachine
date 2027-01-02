"""What counts on something somebody said changed (machine/routines/counts_on.py): told by whoever, to whoever, without anything in the Graph. Both models
are stand-ins, everything is made up, nothing is sent."""
import json
from unittest import mock

import test_consequence_step as base
from machine.routines import consequence_look, consequences, counts_on, said_changes
from machine.store import findings, matters
from pinned import pinned

AT, AFTER = '2027-04-07T09:00:00+00:00', '2027-04-07T09:10:00+00:00'
HALL = {'kind': 'address', 'quote': 'The party on May 8 is in the Weavers Room instead of the Mill Hall.', 'topic': 'The party', 'was': 'Mill Hall', 'now': 'Weavers Room', 'day': '', 'promise': 0}


class CountsOn(base.Setup):
    def setUp(self):
        super().setUp()
        self.found, self.named, self.holds, self.asked = [HALL], None, True, []
        self.app.finding_model = self.small
        self.look = self.app.finding_ask
        self.app.finding_ask = lambda area, text, schema: {'ok': False, 'answer': None, 'reason': 'no_engine'}

    def small(self, config, text):
        self.asked.append(text)
        if 'which others may have counted on' in text:
            return json.dumps({'changes': [{'message': self.news, **c} for c in self.found]})
        if 'no longer work as they stand' in text:
            rows = [n for n, line in enumerate((x for x in text.split('\n') if x.startswith('R')), 1) if self.named in line]
            return json.dumps({'holds': self.holds, 'known': 0, 'rows': [{'row': n, 'wrong': 'the wrong place'} for n in rows]})
        return json.dumps({'open': True, 'value': 3, 'sure': True, 'right': True, 'title': 't', 'why': 'w', 'step': 's', 'line': 'l'})

    def told(self, at, sender, title, body, account='home', **more):
        return self.mail(at, title, body, account, **{'from': sender, 'to': 'sam@home.example', 'labels': ['INBOX'], **more})

    def closes(self, body='The party on May 8 is in the Weavers Room instead of the Mill Hall.', **more):
        self.news = self.told(AT, 'Bart Kuyper <bart@parish.example>', 'May 8', body, **more)

    def turned(self, at=AFTER):
        with pinned(at):
            change = self.app.consequences_next()
            if not change and self.app._consequences_unread:
                self.app.consequences_read(self.app._consequences_unread)
                change = self.app.consequences_next()
            return change

    def band(self):
        return self.told('2027-03-10T09:00:00+00:00', 'Yara Stone <yara@stoneband.example>', 'Music', 'We play for you on May 8 from 20:00.')

    def test_who_was_never_written_to_and_told_by_somebody_unknown(self):
        band = self.band()
        self.told('2027-03-11T09:00:00+00:00', 'Nora <nora@lind.example>', 'Concert', 'I saw the Owls last night.')
        self.closes()
        change = self.turned()
        self.assertEqual([(r['id'], r['sure']) for r in change['rows'] if r.get('loose')], [(band, False)])
        self.named = 'Yara'
        rows = self.app._counting(change)
        self.assertEqual([r['id'] for r in rows], [band])

    def test_nothing_named_is_no_to_do_and_it_is_asked_once(self):
        self.band()
        self.closes()
        self.named, change = 'nobody', self.turned()
        loose = {**change, 'rows': [r for r in change['rows'] if r.get('loose')]}
        with pinned(AFTER):
            self.assertEqual(self.app._consequences(loose), 'nothing')
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM findings').fetchone()[0], 0)

    def test_what_a_newer_message_takes_back_is_dropped_also_where_code_was_sure(self):
        self.band()
        self.closes()
        self.told('2027-04-07T09:05:00+00:00', 'Bart Kuyper <bart@parish.example>', 'Correction', 'My last message was wrong, the party stays in the Mill Hall.')
        change = self.turned()
        self.assertIn('My last message was wrong', ' '.join(change['newer']))
        self.assertIn('My last message was wrong', consequence_look.prompt(change))
        self.named, self.holds = 'Yara', False
        sure = {'what': 'told', 'why': 'promised', 'sure': True, 'id': 1}
        self.assertEqual(self.app._counting({**change, 'rows': [*change['rows'], sure]}), [])
        self.assertEqual(self.app._counting({**change, 'rows': [*change['rows'], sure], 'newer': []}), [sure])  # nothing newer to go by: only the maybes go

    def test_what_the_owner_wrote_is_no_news_to_them(self):
        self.found = []
        self.mail(AT, 'Oslo', 'Our plans changed, we are not coming.', 'home', **{'from': 'sam@home.example', 'to': 'desk@fjord.example', 'labels': ['SENT']})
        self.assertEqual((self.turned(), self.asked), (None, []))

    def test_mailings_are_not_read_and_an_automatic_mail_only_with_a_day(self):
        self.found = []
        self.closes('The market moves from April 24 to May 1.', list_unsubscribe='<x>')
        self.assertEqual((self.turned(), self.asked), (None, []))
        self.told(AT, 'Shop <noreply@shop.example>', 'Thanks', 'We got your message.', auto_submitted=True)
        self.turned()
        self.assertEqual(self.asked, [])
        self.told(AT, 'Shop <noreply@shop.example>', 'Delivery', 'It now comes on April 16.', auto_submitted=True)
        self.turned()
        self.assertEqual(len(self.asked), 1)
        self.assertNotIn('We got your message', self.asked[0])

    def test_the_other_side_is_only_what_has_a_time_that_day_and_nobody_reads_there_why(self):
        self.event('2027-03-16T09:00:00+00:00', 'shop', '2027-04-16T13:00:00+02:00', '2027-04-16T17:00:00+02:00', title='Workshop at Fernway', account='workcal', guests=['mira@fernway.example'])
        self.told('2027-03-10T09:00:00+00:00', 'Lotte <lotte@harbor.example>', 'Sofa', 'The sofa in the office is red.', account='work')
        self.found = [{'kind': 'date', 'quote': 'Your sofa now comes on April 16.', 'topic': 'sofa', 'was': '', 'now': 'April 16', 'day': '2027-04-16', 'promise': 0}]
        self.closes('Your sofa now comes on April 16. You have to be home to sign.')
        change = self.turned()
        self.assertTrue(change['apart'])
        self.assertEqual((change['area'], [r['name'] for r in change['rows']]), ('work:Harbor', ['Workshop at Fernway']))
        self.named = 'Workshop'
        with pinned(AFTER):
            self.assertEqual(self.app._consequences(change), 'shown')
        with self.store.connect() as db:
            cards = [{'id': r['id'], 'status': 'pending'} for r in db.execute('SELECT id FROM suggestions')]
            matters.annotate(db, cards)
            self.assertEqual([(c['clash']['title'], c['clash']['when']) for c in cards], [('May 8', 'Apr 16')])  # only the owner's own dashboard says what it is
            kept = json.dumps([dict(r) for r in db.execute('SELECT title,body FROM suggestions')] + [r['text'] for r in db.execute('SELECT text FROM finding_parts')])
        self.assertIn('Workshop', kept)
        self.assertNotIn('sofa', kept.casefold())

    def test_without_an_answer_it_is_asked_again_and_then_only_code_speaks(self):
        self.band()
        self.closes()
        change = self.turned()
        change = {**change, 'rows': [r for r in change['rows'] if r.get('loose')]}
        with pinned(AFTER), mock.patch('machine.app.consequences.finding_gate._turn', return_value=(None, None, 'model')):
            self.assertEqual([self.app._consequences(change), self.app._consequences(change)], ['no answer', 'nothing'])

    def test_a_number_that_is_not_there_names_nothing(self):
        rows = [{'what': 'told', 'loose': True, 'id': 1}, {'what': 'event', 'id': 2}, {'what': 'todo', 'loose': True, 'ref': 'todo:x'}]
        kept = lambda **a: counts_on.kept({'holds': True, 'known': 0, 'rows': [], **a}, {'rows': rows})  # noqa: E731
        self.assertEqual(kept(rows=[{'row': 9}, {'row': 'one'}, 1]), [rows[1]])
        self.assertEqual((kept(rows=[{'row': 2}]), kept(rows=[{'row': 'R2'}])), (rows[1:], rows[1:]))
        self.assertEqual((kept(known='R2'), kept(known='R1'), counts_on.kept({}, {'rows': rows})), ([], [rows[1]], None))

    def test_the_same_news_from_the_calendar_and_from_a_message_is_one(self):
        said = {'kind': 'said_date', 'key': 'a', 'topic': 'the board meeting', 'new': 'April 28', 'now': {'start': '2027-04-28'}, 'at': AT}
        moved = {'kind': 'event_moved', 'key': 'b', 'title': 'Board meeting', 'now': {'start': '2027-04-28T10:00:00+00:00'}, 'at': AT}
        self.assertTrue(consequences._twin(said, [moved]))
        self.assertFalse(consequences._twin(said, [{**moved, 'title': 'Dentist'}]))
        self.assertFalse(consequences._twin(said, [{**moved, 'now': {'start': '2027-04-29T10:00:00+00:00'}}]))

    def test_the_day_it_was(self):
        self.assertEqual([said_changes._day(x, AT) for x in ('April 14', 'April 14 or 15 May', 'soon')], ['2027-04-14', '', ''])
        with self.store.connect() as db:
            self.assertIsNone(findings.state(db, 'consequences', 'said'))
