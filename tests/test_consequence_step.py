"""From a changed booking to a to-do with its lines (machine/app/consequences.py, machine/routines/consequence_look.py), and again when it changes a
second time. The model is a stand-in, everything is made up, nothing is sent."""
import json
import unittest
from unittest import mock

import machine.main as machine_main
import test_consequences as base
from machine import steps_apart, todo_states
from machine.routines import consequence_look, consequences, finding_gate
from machine.store import findings, matters
from pinned import pinned

CONFIG = {**base.CONFIG, 'consequences': {'enabled': True}}
START, MOVED, AGAIN = '2027-02-10T08:00:00+00:00', '2027-02-20T09:00:00+00:00', '2027-02-22T09:00:00+00:00'
JUST_AFTER, AFTER_AGAIN = '2027-02-20T09:10:00+00:00', '2027-02-22T09:10:00+00:00'
HOTEL = {**base.HOTEL, 'start': '2027-03-08T15:00'}


class Step(base.Base):
    def setUp(self):
        super().setUp()
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config = self.store, CONFIG
        self.asked, self.answer = [], {'ok': False, 'answer': None, 'reason': 'no_engine'}
        self.app.finding_ask = self.look
        self.gate = {'ok': True, 'value': 3, 'sure': True, 'step': '', 'line': 'x', 'reason': None}
        for target, name, new in ((steps_apart, 'finder', self.finder), (finding_gate, 'passes', lambda app, finding, **more: self.passed(finding))):
            patched = mock.patch.object(target, name, new)
            patched.start()
            self.addCleanup(patched.stop)
        with pinned(START):
            self.assertIsNone(self.app.consequences_next())  # it was just switched on

    def finder(self, store, name, *given):
        with store.connect() as db:
            return json.loads(json.dumps(consequences.look(db, *given)))  # as it comes back from the other process

    def look(self, area, message, schema):
        self.asked.append((area, message))
        return self.answer

    def passed(self, finding):
        if self.gate['ok']:
            with self.store.connect() as db:
                findings.looked(db, finding, True, 3, True)
        return self.gate

    def turn(self, at):
        with pinned(at):
            change = self.app.consequences_next()
            return change and self.app._consequences(change)

    def todo(self):
        with self.store.connect() as db:
            row = db.execute('SELECT s.* FROM suggestions s JOIN findings f ON f.suggestion_id=s.id').fetchone()
            return row and (dict(row), matters.lines(db, row['id']))

    def says(self, *lines, **more):
        line = {'row': 0, 'line': '', 'event': 0, 'quote': '', 'sure': True, 'says': '', 'step': 'Ask them.'}
        self.answer = {'ok': True, 'reason': None, 'answer': {'title': '', 'lead': '', 'aside': [], 'more': 0, 'lines': [{**line, **x} for x in lines], **more}}

    def ready(self, sid):
        """Its preparation ran."""
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='done' WHERE suggestion_id=?", (sid,))
            db.execute("UPDATE suggestions SET status='prepared' WHERE id=?", (sid,))

    def test_a_change_that_touches_nothing_asks_nothing_and_shows_nothing(self):
        self.moved()
        self.assertIsNone(self.turn(JUST_AFTER))
        with self.store.connect() as db:
            self.assertEqual([db.execute('SELECT count(*) FROM findings').fetchone()[0], db.execute('SELECT count(*) FROM suggestions').fetchone()[0]], [0, 0])
        self.assertEqual(self.asked, [])

    def test_what_changed_before_it_was_on_is_left_alone(self):
        self.booked('2027-01-10T09:00:00+00:00', self.flight(), HOTEL)
        self.booked('2027-02-09T09:00:00+00:00', self.flight('2027-03-08T21:30', '2027-03-08T23:40'))
        self.assertIsNone(self.turn('2027-02-10T09:00:00+00:00'))

    def test_a_moved_flight_makes_one_to_do_also_without_our_engine(self):
        self.moved(HOTEL)
        self.assertEqual(self.turn(JUST_AFTER), 'shown')
        row, lines = self.todo()
        self.assertEqual((row['title'], row['status']), ('Your flight to Lisbon now lands at 23:40', 'accepted'))
        self.assertEqual(row['body'], 'That is 4 hours later. This goes with it:')
        self.assertEqual([(x['text'], x['ask'], x['state']) for x in lines], [('Hotel Alba: you arrive late now, at 23:40.', False, 'open')])
        with self.store.connect() as db:
            self.assertIn(f"part {lines[0]['id']}", matters.brief(db, row['id']))
        self.assertEqual(self.asked[0][0], 'personal')
        self.assertIsNone(self.turn(JUST_AFTER))  # and only once

    def test_only_what_can_be_checked_becomes_a_line(self):
        self.moved(HOTEL)
        note = self.mail('2027-02-15T09:00:00+00:00', 'Dinner', 'I will pick you up at 20:00 on March 8, when you land.')
        self.says({'row': 1, 'says': 'Hotel Alba closes its desk at 22:00. You land at 23:40.'},
                  {'event': note, 'quote': 'pick you up at 20:00 on March 8', 'says': 'Ines comes for you at 20:00. You are still in the air.'},
                  {'event': note, 'quote': 'the table is at 21:00', 'says': 'The dinner is at 21:00. You miss it.'},  # words nobody wrote
                  {'row': 1, 'says': 'Hotel Alba keeps the room until March 19.'},                                     # a day nobody gave
                  {'event': 99999, 'quote': 'see you there', 'says': 'Somebody waits for you.'})
        self.turn(JUST_AFTER)
        self.assertEqual([(x['text'], bool(x['step'])) for x in self.todo()[1]], [('Hotel Alba closes its desk at 22:00. You land at 23:40.', True), ('Ines comes for you at 20:00. You are still in the air.', True)])

    def test_what_is_not_sure_is_a_question_and_never_a_step(self):
        self.moved(HOTEL)
        note = self.mail('2027-02-15T09:00:00+00:00', 'Dinner', 'Dinner on March 8?')
        self.says({'row': 1, 'says': 'Hotel Alba closes its desk at 22:00. You land at 23:40.'},
                  {'event': note, 'quote': 'Dinner on March 8?', 'sure': False, 'says': 'Is dinner with Ines still fine? She has no answer yet.', 'step': 'Cancel it.'})
        self.turn(JUST_AFTER)
        row, lines = self.todo()
        self.assertEqual([(x['ask'], x['step']) for x in lines], [(False, 'Ask them.'), (True, '')])
        with self.store.connect() as db:
            self.assertNotIn(lines[1]['id'], matters.brief(db, row['id']))

    def test_what_it_runs_into_on_the_other_side_never_hears_why(self):
        self.mail('2027-02-15T09:00:00+00:00', 'Dinner', 'Shall we say 20:30 on March 8 at Taberna?')
        self.moved(account='work')
        self.assertEqual(self.turn(JUST_AFTER), 'shown')
        row, (line,) = self.todo()
        with self.store.connect() as db:
            findings.part_state(db, line['id'], 'waiting')  # as Change it does: now it is prepared
            brief = matters.brief(db, row['id'])
            self.assertIn('may say what it is', brief)
            findings.part_state(db, line['id'], 'open')
            card = {'id': row['id'], 'status': 'pending'}
            matters.annotate(db, [card])
        self.assertEqual((self.asked, line['text'], line['ask']), ([], '“Dinner” at 20:30: can you still be there?', True))
        for text in (row['title'], row['body'], line['text'], brief):
            self.assertNotRegex(text, '(?i)work side|at work|personal|flight|Lisbon|617|21:30|23:40')
        self.assertEqual((card['clash']['title'], card['clash']['start']), ('TP 617, Lisbon', '2027-03-08T21:30'))  # the owner's own dashboard does
        self.booked('2027-02-20T15:00:00+00:00', self.flight(), account='work')  # and back to when it was
        self.assertEqual({self.turn('2027-02-20T15:05:00+00:00') for _ in range(2)}, {'nothing', 'again'})
        self.assertIn(self.todo()[0]['status'], todo_states.CLOSED)

    def test_change_it_on_a_question_prepares_that_line(self):
        self.moved(HOTEL)
        note = self.mail('2027-02-15T09:00:00+00:00', 'Dinner', 'Dinner on March 8?')
        self.says({'event': note, 'quote': 'Dinner on March 8?', 'sure': False, 'says': 'Is dinner with Ines still fine?'}, aside=[1])
        self.turn(JUST_AFTER)
        row, (line,) = self.todo()
        self.assertEqual(row['status'], 'pending')  # with only a question, nothing is prepared yet
        args = {'suggestion_id': row['id'], 'part': line['id'], 'to': 'waiting'}
        with pinned(JUST_AFTER):
            with self.assertRaises(ValueError):
                self.app.matter_line('matter_line', args, False)  # only the owner's own dashboard
            self.app.matter_line('matter_line', args, True)
        row, (line,) = self.todo()
        self.assertEqual((row['status'], line['state']), ('instructions', 'waiting'))
        with self.store.connect() as db:
            self.assertIn(f"part {line['id']}", matters.brief(db, row['id']))

    def test_a_sure_thing_the_look_forgot_gets_its_line_from_code_and_one_it_put_aside_does_not(self):
        self.moved(HOTEL)
        self.says()
        self.turn(JUST_AFTER)
        self.assertEqual(len(self.todo()[1]), 1)

    def test_everything_put_aside_shows_nothing(self):
        self.moved(HOTEL)
        self.says(aside=[1])
        self.assertEqual((self.turn(JUST_AFTER), self.todo(), self.turn(JUST_AFTER)), ('nothing', None, None))

    def test_when_it_moves_again_the_same_to_do_gets_the_new_time_and_who_knows_the_old_one(self):
        self.moved(HOTEL)
        self.says({'row': 1, 'says': 'Hotel Alba closes its desk at 22:00. You land at 23:40.'},
                  {'event': self.mail('2027-02-15T09:00:00+00:00', 'Dinner', 'Dinner on March 8?'), 'quote': 'Dinner on March 8?', 'sure': False, 'says': 'Is dinner still fine?'})
        self.turn(JUST_AFTER)
        row, (hotel, _) = self.todo()
        self.answer = {'ok': False, 'answer': None, 'reason': 'no_engine'}
        self.booked(AGAIN, self.flight('2027-03-08T19:00', '2027-03-08T21:15'))
        self.assertEqual(self.turn(AFTER_AGAIN), 'busy')  # its preparation still runs
        self.ready(row['id'])
        with self.store.connect() as db:
            findings.part_state(db, hotel['id'], 'sent')
        self.assertEqual(self.turn(AFTER_AGAIN), 'again')
        after, lines = self.todo()
        self.assertEqual((after['id'], after['title'], after['status']), (row['id'], 'Your flight to Lisbon now lands at 21:15', 'accepted'))
        self.assertEqual([x['state'] for x in lines], ['open', 'sent'])
        self.assertIn('| sent |', self.asked[-1][1])

    def test_a_line_not_sent_yet_keeps_its_place_when_it_moves_again(self):
        self.moved(HOTEL)
        self.turn(JUST_AFTER)
        row, (hotel,) = self.todo()
        self.ready(row['id'])
        self.booked(AGAIN, self.flight('2027-03-08T19:00', '2027-03-08T21:15'))
        self.assertEqual(self.turn(AFTER_AGAIN), 'again')
        line, = self.todo()[1]
        self.assertEqual((line['id'], line['text']), (hotel['id'], 'Hotel Alba: you arrive late now, at 21:15.'))

    def test_when_it_moves_back_before_anything_went_out_the_to_do_closes_without_a_look(self):
        self.moved(HOTEL)
        self.turn(JUST_AFTER)
        row, _ = self.todo()
        self.ready(row['id'])
        self.booked(AGAIN, self.flight())
        self.assertEqual((self.turn(AFTER_AGAIN), len(self.asked)), ('again', 1))
        row, lines = self.todo()
        self.assertEqual((row['status'], lines), ('completed', []))

    def test_when_it_moves_back_who_was_told_the_other_time_hears_of_it(self):
        self.moved(HOTEL)
        self.turn(JUST_AFTER)
        row, (hotel,) = self.todo()
        self.ready(row['id'])
        with self.store.connect() as db:
            findings.part_state(db, hotel['id'], 'sent')
        self.booked(AGAIN, self.flight())
        self.says({'line': hotel['id'], 'says': 'Hotel Alba still has 23:40.', 'step': 'Tell them it is 19:40 again.'})
        self.assertEqual(self.turn(AFTER_AGAIN), 'shown')  # the first was done, so this is a new one
        self.assertNotEqual(self.todo()[0]['id'], row['id'])
        self.assertEqual([(x['text'], x['state']) for x in self.todo()[1]], [('Hotel Alba still has 23:40.', 'open'), (hotel['text'], 'sent')])

    def test_moved_and_back_within_a_day_is_no_news(self):
        self.moved(HOTEL)
        self.booked('2027-02-20T11:00:00+00:00', self.flight())
        self.assertIsNone(self.turn('2027-02-20T12:00:00+00:00'))

    def test_a_line_they_put_aside_stays_so(self):
        self.moved(HOTEL)
        self.turn(JUST_AFTER)
        row, (hotel,) = self.todo()
        self.ready(row['id'])
        with pinned(JUST_AFTER):
            self.assertTrue(matters.answer(self.app, row['id'], hotel['id'], 'skipped')['closed'])

    def test_it_waits_while_there_is_no_room_and_gives_up_on_a_look_without_an_answer(self):
        self.moved(HOTEL)
        self.answer = {'ok': False, 'answer': None, 'reason': 'purse'}
        self.assertEqual((self.turn(JUST_AFTER), self.todo()), ('purse', None))
        self.answer = {'ok': False, 'answer': None, 'reason': 'model'}
        self.assertEqual((self.turn(JUST_AFTER), self.turn(JUST_AFTER)), ('model', 'shown'))

    def test_when_the_flight_is_canceled_nobody_hears_that_the_rest_is_off_on_a_guess(self):
        self.booked('2027-01-10T09:00:00+00:00', self.flight())
        car = self.mail('2027-01-11T09:00:00+00:00', 'Your car in Lisbon', 'We have your car ready at 19:40 on March 8 in Lisbon.')
        self.booked('2027-02-20T09:00:00+00:00', self.flight(status='canceled'))
        self.says({'row': 1, 'event': car, 'quote': 'your car ready at 19:40', 'says': 'The car still waits at 19:40.', 'step': 'Tell them it is off.'})
        self.assertEqual(self.turn(JUST_AFTER), 'shown')
        self.assertEqual([(x['text'], x['ask'], x['step']) for x in self.todo()[1]], [('Is “Your car in Lisbon” still on?', True, '')])
        self.assertIn('| maybe |', self.asked[0][1])

    def test_times_that_collide_need_no_judge(self):
        self.moved(HOTEL)
        self.gate = {'ok': False, 'reason': 'not_both'}
        self.assertEqual(self.turn(JUST_AFTER), 'shown')

    def test_a_question_at_the_end_of_a_sure_line_goes_and_a_lead_is_finished_in_their_language(self):
        self.moved(HOTEL)
        self.says({'row': 1, 'says': 'Hotel Alba closes its desk at 22:00. Shall I ask them?'}, lead='It moved 4 hours.')
        self.turn(JUST_AFTER)
        row, lines = self.todo()
        self.assertEqual((row['body'], [x['text'] for x in lines]), ('It moved 4 hours. This goes with it:', ['Hotel Alba closes its desk at 22:00.']))

    def test_a_gate_that_had_no_time_is_asked_again_without_a_new_look(self):
        self.moved()
        note = self.mail('2027-02-15T09:00:00+00:00', 'Dinner', 'I will wait for you at 20:30 on March 8 at Taberna.')
        self.says({'event': note, 'quote': 'wait for you at 20:30 on March 8', 'says': 'Ines waits at 20:30. You are still in the air.'})
        self.gate = {'ok': False, 'reason': 'waits'}
        self.assertEqual((self.turn(JUST_AFTER), len(self.asked)), ('gate waits', 1))
        self.gate = {'ok': True, 'value': 3, 'sure': True, 'step': '', 'line': 'x', 'reason': None}
        self.assertEqual((self.turn(JUST_AFTER), len(self.asked)), ('shown', 1))

    def test_a_message_kept_out_today_is_no_ground_for_a_line(self):
        self.moved(HOTEL)
        with mock.patch.object(consequence_look.event_store, 'message_check', return_value=lambda row: 'It is kept private.'):
            self.assertIsNone(self.turn(JUST_AFTER))


if __name__ == '__main__':
    unittest.main()
