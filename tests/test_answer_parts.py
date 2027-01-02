"""Answers they can change (machine/app/answer_parts.py): meeting times, to-dos and tables under an answer in Chat. Made-up calendars, to-dos and
messages, and a stand-in for the model."""
import datetime as dt
import json
import unittest
from unittest import mock
from zoneinfo import ZoneInfo

import next_actions
import timeutil
from machine import chat, locale_prefs, owner_tools
from machine.app import answer_parts as ap, main_chat, main_chat_voice
from machine.graph import core as graph
from machine.owner_error import OwnerError
from machine.sending import calendar_writes
from machine.store import main_chat as lines
import test_main_chat

ZONE = ZoneInfo('Europe/Brussels')
NOW = dt.datetime(2027, 1, 1, 8, 0, tzinfo=dt.timezone.utc)  # a Friday
CAL = {'id': 'wcal', 'service': 'calendar', 'boundary': 'work:acme', 'email': 'pat@acme.example', 'transport': 'gog', 'client': 'default'}
TIMES = ('2027-01-05T10:00+01:00', '2027-01-06T14:00+01:00', '2027-01-07T09:30+01:00')
SLOTS = {'kind': 'slots', 'minutes': 30, 'with': 'Robin Vale', 'rows': [{'start': t} for t in TIMES]}


def load_tests(_loader, _tests, _pattern):
    """Only what is new here: the classes these build on run in their own files."""
    return unittest.TestSuite(Parts(name) for name in Parts.__dict__ if name.startswith('test_'))


class Parts(test_main_chat.MainChat):
    def setUp(self):
        super().setUp()
        self.addCleanup(locale_prefs._current.update, dict(locale_prefs._current))
        locale_prefs._current.update(locale='en-US', language='en')
        calendar_writes.GRANTS.clear()
        self.addCleanup(calendar_writes.GRANTS.clear)
        self.now = NOW
        for p in (mock.patch.object(timeutil, 'LOCAL_TZ', ZONE), mock.patch.object(timeutil, 'clock', lambda tz=None: self.now.astimezone(tz or dt.timezone.utc)),
                  mock.patch.object(next_actions, 'granted_scopes', lambda *a: {calendar_writes.SCOPE})):
            p.start()
            self.addCleanup(p.stop)
        self.app.config['accounts'].append(CAL)
        self.app.config['answer_parts'] = True
        self.store.accounts = self.app.config['accounts']
        self.read()

    def read(self, *events):
        """The calendar as it was read a moment ago."""
        rows = []
        for title, start, minutes in events:
            a = dt.datetime.fromisoformat(start)
            b = a + dt.timedelta(minutes=minutes)
            rows.append({'account_id': 'wcal', 'source_id': title, 'kind': 'calendar.event', 'occurred_at': a.astimezone(dt.timezone.utc).isoformat(), 'title': title, 'body': '', 'deleted': False,
                         'metadata': {'start': {'dateTime': a.isoformat()}, 'end': {'dateTime': b.isoformat()}, 'end_at': b.astimezone(dt.timezone.utc).isoformat(), 'all_day': False, 'status': 'confirmed'}})
        self.store.commit_page('wcal', {'mode': 'incremental', 'read_from': '2026-10-01T00:00:00+00:00', 'read_until': '2027-03-01T00:00:00+00:00'}, rows)
        with self.store.connect() as db:
            db.execute("UPDATE checkpoints SET last_success=? WHERE account_id='wcal'", (self.now.isoformat(),))
        self.app.__dict__.pop('_parts_read', None)

    def step_of(self, sid):
        return json.loads(self.rows('SELECT next_action FROM suggestions WHERE id=?', sid)[0][0])

    def part(self, n=-1):
        return [r['part'] for r in self.view()['lines'] if r.get('part')][n]

    def nrs(self):
        return [r['n'] for r in self.part()['rows']]

    def times(self):
        return self.say('When can I meet Robin Vale next week?', {'is': 'question', 'calls': [{'tool': 'free_times', 'args': {'day': '2027-01-04', 'days': 5, 'minutes': 30}}]},
                        {'answer': 'These fit.', 'part': SLOTS})

    def words(self, text, **args):
        return self.say(text, {'is': 'question', 'calls': [{'tool': 'change_rows', 'args': args}]})

    def test_off_nothing_is_different(self):
        self.app.config['answer_parts'] = False
        self.say('When can I meet Robin Vale next week?', {'is': 'question', 'answer': 'Tuesday at ten.', 'part': SLOTS})
        self.assertNotIn('change_rows', self.prompts[-1])
        self.assertNotIn('"part"', self.prompts[-1])
        self.assertFalse(any('part' in r for r in self.view()['lines']))
        with self.assertRaises(OwnerError):
            self.act('main_chat_part', id=1, do='remove', rows=[1])

    def test_times_show_with_what_is_beside_them(self):
        self.read(('Dentist', '2027-01-07T10:15+01:00', 30))
        self.times()
        part = self.part()
        self.assertEqual([(r['n'], r['name'], r['line']) for r in part['rows']], [
            (1, 'Tuesday, January 5, 10:00 AM to 10:30 AM', ''), (2, 'Wednesday, January 6, 2:00 PM to 2:30 PM', ''), (3, 'Thursday, January 7, 9:30 AM to 10:00 AM', 'Before “Dentist”')])
        self.assertTrue(part['picks'])
        self.read(('Board', '2027-01-06T13:00+01:00', 120))
        self.assertEqual(self.part()['rows'][1]['state'], 'Taken since')
        self.now = dt.datetime(2027, 1, 5, 12, tzinfo=dt.timezone.utc)
        self.assertEqual(self.part()['rows'][0]['state'], 'Passed')

    def test_free_times(self):
        self.read(('Standup', '2027-01-04T09:00+01:00', 60), ('Board', '2027-01-05T09:00+01:00', 600))
        found = ap.free(self.app, {'day': '2027-01-04', 'days': 3, 'minutes': 30})
        starts = [f['start'] for f in found['free']]
        self.assertEqual(starts[0], '2027-01-04T10:30+01:00')  # ten minutes of air after the one before
        self.assertFalse(any(s.startswith('2027-01-05') for s in starts))
        self.assertLessEqual(len(starts), ap.STARTS)
        self.assertTrue(all('09:00' <= s[11:16] < '18:00' for s in starts))
        evening = [f['start'][11:16] for f in ap.free(self.app, {'day': '2027-01-04', 'days': 1, 'after': '19:00'})['free']]
        self.assertEqual((evening[0], evening[-1] <= '22:30'), ('19:00', True))
        weekend = ap.free(self.app, {'day': '2027-01-09', 'days': 2})
        self.assertEqual({f['weekday'] for f in weekend['free']}, {'Saturday', 'Sunday'})
        self.assertEqual(ap.free(self.app, {'day': 'tomorrow', 'days': 1}), {'error': 'day is YYYY-MM-DD'})
        later = ap.free(self.app, {'day': '2027-04-05', 'days': 2})  # past what was read
        self.assertEqual((later['free'], later['not_known_on']), ([], ['2027-04-05', '2027-04-06']))

    def test_a_time_that_is_not_free_never_shows(self):
        self.read(('Board', '2027-01-06T13:00+01:00', 120))
        self.say('When can I meet Robin Vale?', {'is': 'question', 'answer': 'These.', 'part': SLOTS}, {'answer': 'Tuesday or Thursday.', 'part': {**SLOTS, 'rows': [SLOTS['rows'][0], SLOTS['rows'][2]]}})
        self.assertIn('2027-01-06T14:00+01:00', self.prompts[-1].rpartition('can\'t be shown')[2])
        self.assertEqual(self.view()['lines'][-1]['text'], 'Tuesday or Thursday.')
        self.assertEqual(len(self.part()['rows']), 2)
        # wrong twice: asked for words alone, as "Here they are" would not be true
        self.say('And other ones?', {'is': 'question', 'answer': 'Here they are.', 'part': SLOTS}, {'answer': 'Here they are.', 'part': SLOTS}, {'answer': 'Only Tuesday.'})
        last = self.view()['lines'][-1]
        self.assertEqual((last['text'], 'part' in last), ('Only Tuesday.', False))

    def test_removed_by_words_without_another_model_turn(self):
        self.times()
        asked = len(self.prompts)
        seen = self.words('Remove the second one', do='remove', rows=[2])
        self.assertEqual(len(self.prompts) - asked, 1)
        self.assertEqual([(r['who'], r['text']) for r in seen['lines'][-2:]], [('owner', 'Remove the second one'), ('event', 'Removed Wednesday, January 6')])
        self.assertEqual(self.nrs(), [1, 3])  # a row keeps its number
        self.assertIn('[rows ', self.prompts[-1])
        self.say('And what about the third?')
        self.assertIn('3. Thursday, January 7', self.prompts[-1])
        self.assertNotIn('2. Wednesday', self.prompts[-1])
        # a wrong number is told to the model, and nothing changes
        self.say('Remove the second one', {'is': 'question', 'calls': [{'tool': 'change_rows', 'args': {'do': 'remove', 'rows': [2]}}]}, {'answer': 'That one is gone already.'})
        self.assertIn('No row 2 shows there', self.prompts[-1])
        self.assertEqual(self.nrs(), [1, 3])

    def test_undo_takes_back_the_last_change_only(self):
        self.times()
        self.words('Remove the second one', do='remove', rows=[2])
        self.words('Thursday first', do='order', rows=[3])
        self.assertEqual(self.nrs(), [3, 1])
        first, second = [r for r in self.view()['lines'] if r['who'] == 'event']
        self.assertEqual(('undo' in first, second['undo']), (False, True))
        with self.assertRaises(OwnerError):
            self.act('main_chat_undo', id=first['id'])
        self.act('main_chat_undo', id=second['id'])
        self.assertEqual(self.nrs(), [1, 3])
        first, second = [r for r in self.view()['lines'] if r['who'] == 'event']
        self.assertEqual((first['undo'], second['undone']), (True, True))
        seen = self.words('put it back', do='undo')
        self.assertEqual((self.nrs(), seen['lines'][-1]['text']), ([1, 2, 3], 'It is back as it was.'))
        self.assertNotIn('undo', self.part())

    def test_a_tap_says_it_where_the_rows_are(self):
        self.times()
        number, count = self.part()['id'], len(self.view()['lines'])
        self.act('main_chat_part', id=number, do='keep', rows=[1, 3])
        part = self.part()
        self.assertEqual(([r['n'] for r in part['rows']], part['undo'], len(self.view()['lines'])), ([1, 3], 'Kept 2 rows', count))
        self.act('main_chat_part', id=number, do='undo')
        self.assertEqual(self.nrs(), [1, 2, 3])
        for wrong in ({'do': 'remove', 'rows': []}, {'do': 'drop', 'rows': [1]}, {'do': 'pick', 'rows': [1, 2]}, {'do': 'remove', 'rows': [9]}, {'do': 'undo'}):
            with self.assertRaises((ValueError, OwnerError)):
                self.act('main_chat_part', id=number, **wrong)
        with self.assertRaises(OwnerError):
            self.act('main_chat_part', id=number + 99, do='remove', rows=[1])

    def test_far_up_the_rows_show_again_under_the_change(self):
        self.times()
        for n in range(3):
            self.say(f'Something else {n}')
        seen = self.words('Remove the second one', do='remove', rows=[2])
        self.assertEqual([r['n'] for r in seen['lines'][-1]['part']['rows']], [1, 3])
        self.assertEqual(seen['lines'][-1]['part']['id'], self.part(0)['id'])

    def test_a_pick_makes_a_to_do_that_waits_and_writes_nothing(self):
        self.times()
        with mock.patch.object(self.app, 'calendar_write', side_effect=AssertionError, create=True):
            asked = len(self.prompts)
            seen = self.words('Go with Tuesday', do='pick', rows=[1])
        self.assertEqual(len(self.prompts) - asked, 1)
        sid = seen['lines'][-1]['cards'][0]
        row = self.rows('SELECT title,status,next_action FROM suggestions WHERE id=?', sid)[0]
        step = json.loads(row[2])
        self.assertEqual(row[:2], ('Meeting with Robin Vale: Tuesday, January 5, 10:00 AM to 10:30 AM', 'prepared'))
        self.assertEqual((step['kind'], step['op'], step['start'], step['end'], step.get('guests')), ('calendar', 'create', '2027-01-05T10:00:00+01:00', '2027-01-05T10:30:00+01:00', None))
        self.assertEqual(self.part()['pick'], 1)
        self.assertEqual(seen['lines'][-1]['text'], 'Press Add to calendar and it’s in. Robin Vale doesn’t know yet: shall I write them?')
        self.assertEqual(self.rows('SELECT count(*) FROM action_jobs'), [(0,)])
        # another one instead: the first to-do goes
        self.act('main_chat_part', id=self.part()['id'], do='pick', rows=[3])
        self.assertEqual(self.rows('SELECT status FROM suggestions WHERE id=?', sid), [('completed',)])
        other = self.view()['lines'][-1]['cards'][0]
        self.assertNotIn([sid], [r.get('cards') for r in self.view()['lines']], 'the card of the first is gone')
        self.act('main_chat_part', id=self.part()['id'], do='undo')
        self.assertEqual(self.rows('SELECT status FROM suggestions WHERE id=?', other), [('completed',)])
        self.assertIsNone(self.part().get('pick'), 'back to nothing picked: the first one is closed')
        with self.assertRaises(OwnerError):
            self.act('main_chat_part', id=self.part()['id'], do='undo')

    def test_a_yes_to_writing_them_is_no_ok_for_the_calendar(self):
        self.times()
        self.words('Go with Tuesday', do='pick', rows=[1])
        sid = self.view()['lines'][-1]['cards'][0]
        revision = self.step_of(sid)['revision']
        self.say('Yes', {'is': 'work', 'todo': None, 'title': 'Write Robin Vale', 'ask': 'Write Robin Vale to propose Tuesday at ten.'})
        self.assertIn('no OK to add the meeting', self.prompts[-1])
        self.assertEqual(self.rows("SELECT title FROM suggestions WHERE id<>? AND title='Write Robin Vale'", sid), [('Write Robin Vale',)])
        # Even when it goes to the meeting's own to-do
        self.say('And what is next?', {'is': 'question', 'answer': 'Good.'})
        self.assertNotIn('no OK to add the meeting', self.prompts[-1])
        with self.store.connect() as db:
            db.execute("UPDATE draft_saves SET saved_at='2020-01-01T00:00:00+00:00'")
            line = db.execute("SELECT ident FROM main_chat WHERE who='owner' AND text='Yes'").fetchone()['ident']
            db.execute("UPDATE decisions SET suggestion_id=? WHERE id=?", (sid, 'main-chat-' + line))
            self.assertIn('whether to write', chat.unseen_draft(db, sid, revision))

    def test_a_first_name_when_it_is_known_who(self):
        with self.store.connect() as db:
            graph.ensure(db)
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('p1','person','Robin Vale',1,1,'{}')")
        self.assertEqual([ap.called(self.app, who) for who in ('Robin Vale', 'robin vale', 'Design Team', 'Robin', None)], ['Robin', 'robin', 'Design Team', 'Robin', None])
        self.times()
        self.act('main_chat_part', id=self.part()['id'], do='pick', rows=[1])
        self.assertEqual(self.view()['lines'][-1]['text'], 'Press Add to calendar and it’s in. Robin doesn’t know yet: shall I write them?')
        self.assertEqual(self.part()['undoes'], 'pick')
        self.act('main_chat_part', id=self.part()['id'], do='remove', rows=[2])
        self.assertNotIn('undoes', self.part())

    def test_undo_of_a_pick_stops_once_the_owner_went_on_with_it(self):
        self.times()
        self.words('Go with Tuesday', do='pick', rows=[1])
        sid = self.view()['lines'][-1]['cards'][0]
        with self.store.connect() as db:
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('d1',?,'other','make it an hour','dashboard',?)", (sid, self.now.isoformat()))
        with self.assertRaises(OwnerError):
            self.act('main_chat_part', id=self.part()['id'], do='undo')
        self.assertEqual(self.part()['pick'], 1)

    def test_a_time_taken_meanwhile_is_not_picked(self):
        self.times()
        self.read(('Board', '2027-01-05T09:00+01:00', 120))
        seen = self.say('Go with Tuesday', {'is': 'question', 'calls': [{'tool': 'change_rows', 'args': {'do': 'pick', 'rows': [1]}}]}, {'answer': 'That one was just taken. Thursday?'})
        self.assertIn('taken meanwhile', self.prompts[-1])
        self.assertEqual((seen['lines'][-1]['text'], 'pick' in self.part()), ('That one was just taken. Thursday?', False))

    def test_a_guest_only_when_it_is_certain_who(self):
        with self.store.connect() as db:
            graph.ensure(db)
            for node, name, *mails in (('p1', 'Robin Vale', 'robin@vale.example'), ('p2', 'Kim Oak', 'kim@oak.example', 'kim@old.example'), ('p3', 'Sam Reed', 'sam@reed.example'), ('p4', 'Sam Reed', 'sam@other.example')):
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,'{}')", (node, name))
                for mail in mails:
                    db.execute("INSERT INTO graph_identifiers(identifier,node_id) VALUES(?,?)", ('email:' + mail, node))
        self.assertEqual(ap.guest_of(self.app, 'Robin Vale'), {}, 'the owner never named them here')
        self.times()
        self.assertEqual(ap.guest_of(self.app, 'Robin Vale'), {'robin@vale.example': 'Robin Vale'})
        self.say('And Kim Oak and Sam Reed?', {'is': 'question', 'answer': 'Who of them?'})
        self.assertEqual(list(ap.guest_of(self.app, 'Kim Oak').values()), ['Kim Oak'], 'two addresses: one of them is picked')
        self.assertEqual(ap.guest_of(self.app, 'Sam Reed'), {}, 'two people')
        self.words('Go with Tuesday', do='pick', rows=[1])
        step = json.loads(self.rows('SELECT next_action FROM suggestions WHERE id=?', self.view()['lines'][-1]['cards'][0])[0][0])
        self.assertEqual(step['guests'], ['robin@vale.example'])
        self.assertIn('Robin gets an invitation', self.view()['lines'][-1]['text'])
        self.assertEqual(self.rows('SELECT count(*) FROM action_jobs'), [(0,)])

    def test_to_dos(self):
        ids = [self.app.new_card({'text': t, 'scope': 'work'})['id'] for t in ('Send the offer', 'Call the printer', 'Book the hall')]
        self.say('What first today?', {'is': 'question', 'answer': 'These three.', 'part': {'kind': 'todos', 'title': 'Today', 'rows': [{'id': i} for i in ids]}})
        part = self.part()
        self.assertEqual(([r['name'] for r in part['rows']], part['name'], 'picks' in part), (['Send the offer', 'Call the printer', 'Book the hall'], 'Today', False))
        self.assertEqual(self.words('Leave out the printer', do='remove', rows=[2])['lines'][-1]['text'], 'Left out Call the printer')
        self.assertEqual(self.rows('SELECT status FROM suggestions WHERE id=?', ids[1]), [('pending',)])  # only off this list
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='completed',title='Send the new offer' WHERE id=?", (ids[0],))
        self.assertEqual({k: self.part()['rows'][0][k] for k in ('name', 'state')}, {'name': 'Send the new offer', 'state': 'Done'})  # read when it is shown
        self.assertEqual(self.words('Go with the hall', do='pick', rows=[3])['lines'][-1]['cards'], [ids[2]])
        seen = self.say('And these?', {'is': 'question', 'answer': 'Here.', 'part': {'kind': 'todos', 'rows': [{'id': ids[0]}, {'id': 'f' * 16}]}}, {'answer': 'One only.'})
        self.assertEqual(seen['lines'][-1]['text'], 'One only.')

    def quotes(self):
        for n, (who, text) in enumerate((('Aster', 'We can do it for EUR 1,250.00 in 12 days.'), ('Birch', 'Our price is 990 euros, 21 days.'))):
            self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': f'q{n}', 'kind': 'gmail.message', 'occurred_at': '2026-12-30T10:00:00+00:00', 'title': who, 'body': text,
                                                 'deleted': False, 'metadata': {'from': f'{who.lower()}@example.com'}}])
        with self.store.connect() as db:
            return [r[0] for r in db.execute("SELECT id FROM events WHERE source_id LIKE 'q%' ORDER BY id")]

    def test_a_table_rests_on_what_was_found(self):
        a, b = self.quotes()
        results = [('search_messages', {'messages': [{'id': a, 'text': 'We can do it for EUR 1,250.00 in 12 days.'}, {'id': b, 'text': 'Our price is 990 euros, 21 days.'}]})]
        table = {'kind': 'table', 'title': 'Quotes', 'cols': ['Who', 'Price', 'Days'], 'pick': True, 'rows': [{'from': a, 'cells': ['Aster', '€1.250', '12']}, {'from': b, 'cells': ['Birch', '€990', '21']}]}
        part, wrong = ap.check(self.app, table, results)
        self.assertIsNone(wrong)
        self.assertEqual(part['rows'][0], {'n': 1, 'ref': {'event': a}, 'cells': ['Aster', '€1.250', '12']})
        change = lambda **row: {**table, 'rows': [{**table['rows'][0], **row}, table['rows'][1]]}  # noqa: E731
        for value, why in ((change(cells=['Aster', '€1,350', '12']), 'in none of the results'), (change(**{'from': 99999}), 'needs in "from"'), (change(cells=['Aster', '€990']), '2 cells for 3 columns'),
                           ({**table, 'cols': ['Who']}, 'two to'), ({**table, 'rows': []}, 'no rows'), ({'kind': 'map', 'rows': []}, 'kind is'), ('x', 'kind is')):
            self.assertIn(why, ap.check(self.app, value, results)[1])
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            number = lines.add(db, 'answer-table-1', 'machine', 'Birch is cheaper.', data={'part': part})
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (a,))
        rows = self.part()['rows']
        self.assertEqual((rows[0]['name'], rows[0]['cells'], rows[1]['name']), ('No longer there', ['', ''], 'Birch'))
        with mock.patch('machine.app.owner_turn.start', return_value=(self.sid, False)) as started:
            self.act('main_chat_part', id=number, do='pick', rows=[2])
        self.assertEqual(started.call_args.args[3], 'Quotes: Birch\nPrice: €990, Days: 21\nPrepare it for my OK, and send, order or pay nothing yet.')

    def test_ask_gives_its_findings_back_for_a_table(self):
        self.app.ask_tool = lambda question, **_: {'answer': 'Aster asks 1250, Birch 990.', 'sources': [{'type': 'message', 'id': i} for i in self.ids]}
        self.ids = self.quotes()
        rows = [{'from': self.ids[0], 'cells': ['Aster', '1250']}, {'from': self.ids[1], 'cells': ['Birch', '990']}]
        seen = self.say('Compare the two quotes', {'is': 'question', 'calls': [{'tool': 'ask', 'args': {'question': 'What do Aster and Birch ask?', 'rows': True}}]},
                        {'answer': 'Birch is cheaper.', 'part': {'kind': 'table', 'title': 'Quotes', 'cols': ['Who', 'Price'], 'rows': rows}})
        self.assertEqual((seen['lines'][-1]['text'], len(seen['lines'][-1]['part']['rows'])), ('Birch is cheaper.', 2))
        self.say('What do they ask?', {'is': 'question', 'calls': [{'tool': 'ask', 'args': {'question': 'What do they ask?'}}]})
        self.assertEqual(self.view()['lines'][-1]['text'], 'Aster asks 1250, Birch 990.')  # as before

    def test_numbers_however_they_are_written(self):
        for cell, text, same in (('€1.250', 'EUR 1,250.00', True), ('1 250', '1250.00', True), ('12.5%', '12,5 %', True), ('€1,249', '1249.50', False), ('7', '', True), ('€990', '989.60', True), ('15:30', 'at 15:30', True)):
            there = [w for _, ways in ap.numbers(text) for w in ways]
            found = all(len(ap.re.sub(r'\D', '', f)) < 2 or any(ap.same(f, w, t) for w in ways for t in there) for f, ways in ap.numbers(cell))
            self.assertEqual(found, same, (cell, text))

    def test_deleted_with_its_line(self):
        self.times()
        self.words('Remove the second one', do='remove', rows=[2])
        self.act('main_chat_remove', id=self.part()['id'])
        last = self.view()['lines'][-1]
        self.assertEqual((last['text'], 'undo' in last, 'part' in last), ('Removed Wednesday, January 6', False, False))

    def test_by_voice(self):
        found = {'chat': True, 'at': 0}
        talk = mock.patch.object(type(self.app), 'talk', mock.Mock(open={'t1': found}, get=lambda talk_id: found, gone=lambda _: False))
        talk.start()
        self.addCleanup(talk.stop)
        self.assertEqual({t['name'] for t in ap.live_tools()}, {'show_rows', 'free_times', 'change_rows', 'what_changed'})
        with self.store.connect() as db:
            lines.add(db, 'said-0', 'owner', 'When can I meet?')
        shown = ap.in_talk(self.app, 'show_rows', SLOTS, 't1')
        self.assertIn('2. Wednesday, January 6', shown['rows'])
        self.assertIn('error', ap.in_talk(self.app, 'show_rows', {**SLOTS, 'rows': [{'start': 'soon'}, {'start': 'later'}]}, 't1'))
        gone = ap.in_talk(self.app, 'change_rows', {'do': 'remove', 'rows': [2]}, 't1')
        self.assertEqual((gone['done'], self.nrs()), ('Removed Wednesday, January 6', [1, 3]))
        self.assertEqual(self.view()['lines'][-1]['who'], 'event')
        self.assertIn('error', ap.in_talk(self.app, 'change_rows', {'do': 'remove', 'rows': [2]}, 't1'))
        with self.store.connect() as db:
            lines.add(db, 'said-1', 'owner', 'And Friday?')
        self.assertIn('[rows ', main_chat_voice.before(self.app))

    def test_what_it_adds_to_the_prompt(self):
        """The same words whatever is asked, so the part that is kept stays kept; and not many."""
        self.app.config['chat_fixed_first'] = True
        kept = lambda: owner_tools.model_direct.Opening.of  # noqa: E731
        openings = []
        with mock.patch.object(owner_tools.model_direct.Opening, 'of', side_effect=lambda opening, rest: openings.append(opening) or opening + rest):
            self.times()
            self.words('Remove the second one', do='remove', rows=[2])
            on = len(openings[-1])
            self.app.config['answer_parts'] = False
            self.say('And now?')
        self.assertEqual(openings[0].replace(', "light": true or false', ''), openings[2].replace(', "light": true or false', ''))
        self.assertLess((on - len(openings[-1])) / 4.3, 700)
        self.assertTrue(kept)


if __name__ == '__main__':
    unittest.main()
