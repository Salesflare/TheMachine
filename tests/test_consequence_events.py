"""An appointment or a plan from a chat that changed, to a to-do with its lines (machine/app/consequences.py), and a question that went out until it is
answered (machine/store/matters.py). The model is a stand-in, everything is made up, nothing is sent."""
import json
import unittest

import test_consequence_step as base
from machine import todo_states
from machine.routines import consequence_look as look
from machine.store import findings, matters
from pinned import pinned

SAM = {'email': 'sam@home.example', 'self': True, 'responseStatus': 'accepted'}
MILA = {'email': 'mila@north.example', 'displayName': 'Mila Novak', 'responseStatus': 'accepted'}
PRIYA = {'email': 'priya@lumen.example', 'displayName': 'Priya Raman', 'responseStatus': 'accepted'}
FAIR = {'created': '2027-02-01T08:00:00.000Z', 'location': 'Fairgrounds, Lisbon', 'title': 'Trade fair', 'attendees': [SAM, PRIYA], 'organizer': {'email': 'priya@lumen.example'}}
BEFORE, LATER, NEW, AFTER = '2027-02-01T09:00:00+00:00', '2027-02-03T09:00:00+00:00', '2027-02-20T09:00:00+00:00', '2027-02-20T09:10:00+00:00'


class Appointments(base.Setup):
    def at(self, name, day, hour, said=BEFORE, until=None, **more):
        return self.event(said, name, f'2027-03-{day:02}T{hour:02}:00:00+01:00', f'2027-03-{day:02}T{until or hour + 1:02}:00:00+01:00', **{'organizer': {'email': 'priya@lumen.example'}, **more})

    def board(self, **more):
        self.at('board', 3, 10, title='Board meeting', attendees=[SAM, PRIYA], **more)
        return self.at('board', 4, 14, NEW, title='Board meeting', attendees=[SAM, PRIYA], **more)

    def counts(self):
        with self.store.connect() as db:
            return [db.execute(f'SELECT count(*) FROM {t}').fetchone()[0] for t in ('findings', 'suggestions')]

    def test_a_meeting_that_moves_onto_another_offers_that_one_another_time(self):
        self.at('call', 4, 14, title='Pricing call', attendees=[SAM, MILA])
        self.board()
        self.gate = {'ok': False, 'reason': 'unsure'}  # two stored times overlap: nobody has to judge that
        self.assertEqual(self.turn(AFTER), 'shown')
        row, (line,) = self.todo()
        self.assertEqual((row['title'], row['body']), ('Board meeting with Priya is now on Mar 4, 14:00', 'It was on Mar 3, 10:00. This goes with it:'))
        self.assertEqual((line['text'], line['ask'], line['state']), ('Pricing call with Mila is at the same time. Ask Mila Novak to move it?', False, 'open'))

    def test_who_moved_it_themselves_saw_what_was_there(self):
        self.at('call', 4, 14, title='Pricing call', attendees=[SAM, MILA])
        self.board(organizer={'email': 'sam@home.example', 'self': True})
        self.assertEqual((self.turn(AFTER), self.asked, self.counts()), (None, [], [0, 0]))

    def test_with_nobody_to_ask_or_a_maybe_it_is_no_sure_line(self):
        self.at('focus', 4, 14, title='Write the plan')
        self.at('call', 4, 14, title='Pricing call', attendees=[{**SAM, 'responseStatus': 'tentative'}, MILA])
        self.board()
        self.assertEqual((self.turn(AFTER), self.todo()), ('nothing', None))

    def test_a_meeting_that_touches_nothing_shows_nothing_and_asks_no_model(self):
        self.at('call', 5, 14, title='Pricing call', attendees=[SAM, MILA])
        self.board()
        self.assertEqual((self.turn(AFTER), self.asked, self.counts()), (None, [], [0, 0]))

    def test_the_other_side_is_left_to_the_calendar_clashes(self):
        self.at('call', 4, 14, title='Pricing call', attendees=[SAM, MILA], account='workcal')
        self.board()
        self.assertEqual((self.turn(AFTER), self.counts()), (None, [0, 0]))

    def test_a_canceled_appointment_gives_choices_and_drafts_nothing(self):
        self.event(BEFORE, 'fair', '2027-03-09T10:00:00+00:00', '2027-03-09T18:00:00+00:00', **FAIR)
        self.booked(LATER, base.base.HOTEL)
        self.event(NEW, 'fair', '2027-03-09T10:00:00+00:00', '2027-03-09T18:00:00+00:00', status='cancelled', **FAIR)
        self.assertEqual(self.turn(AFTER), 'shown')
        with self.store.connect() as db:
            self.assertIn('booked this after it was planned, to be there: Hotel Alba, 2027-03-08.', json.loads(db.execute('SELECT text FROM findings').fetchone()[0])['known'])
        row, lines = self.todo()
        self.assertEqual(row['title'], 'Trade fair with Priya was canceled')
        self.assertEqual([(x['text'], x['ask'], [p['label'] for p in x['picks']]) for x in lines], [
            ('Hotel Alba, Mar 8. What should happen to it?', True, ['Keep it', 'Change the dates', 'Cancel it'])])
        self.assertEqual(row['status'], 'pending')  # nothing is prepared before they choose

    def test_a_canceled_meeting_on_a_company_account_may_get_another_date(self):
        meeting = {'title': 'Pilot', 'created': FAIR['created'], 'account': 'workcal', 'organizer': {'email': 'eva@lang.example'}, 'attendees': [{'email': 'eva@lang.example', 'displayName': 'Eva Lang'}], 'location': 'Lisbon'}
        self.event(BEFORE, 'pilot', '2027-03-09T10:00:00+00:00', '2027-03-09T12:00:00+00:00', **meeting)
        self.booked(LATER, base.base.HOTEL, account='work')
        self.event(NEW, 'pilot', '2027-03-09T10:00:00+00:00', '2027-03-09T12:00:00+00:00', status='cancelled', **meeting)
        self.assertEqual(self.turn(AFTER), 'shown')
        self.assertEqual([x['text'] for x in self.todo()[1]], ['Should Pilot with Eva get another date?', 'Hotel Alba, Mar 8. What should happen to it?'])
        with self.store.connect() as db:
            self.assertIn('nothing is decided: another date for it', json.loads(db.execute('SELECT text FROM findings').fetchone()[0])['known'])

    def test_something_that_is_not_theirs_to_plan_gets_no_other_date(self):
        meeting = {**FAIR, 'account': 'workcal'}
        self.event(BEFORE, 'fair', '2027-03-09T10:00:00+00:00', '2027-03-09T18:00:00+00:00', **meeting)
        self.booked(LATER, base.base.HOTEL, account='work')
        self.event(NEW, 'fair', '2027-03-09T10:00:00+00:00', '2027-03-09T18:00:00+00:00', status='cancelled', **meeting)
        self.says(again=False)
        self.assertEqual(self.turn(AFTER), 'shown')
        self.assertEqual([x['text'] for x in self.todo()[1]], ['Hotel Alba, Mar 8. What should happen to it?'])

    def test_somebodys_own_occasion_is_not_the_owners_to_plan_again_and_a_day_without_its_month_is_known(self):
        row = {'what': 'booking', 'why': 'for_it', 'for': True, 'sure': False, 'id': 5, 'ref': 'b', 'type': 'hotel', 'name': 'The Rowan', 'who': '', 'at': '2027-04-17',
               'words': 'We kept the blue room for you, April 17 to 18. Let us know by the 14th.'}
        change = {'kind': 'event_canceled', 'key': 'k', 'area': 'personal', 'title': 'Christening', 'who': 'Eva <eva@claes.example>', 'guests': ['eva@claes.example'], 'event_id': 9, 'words': 'Christening',
                  'was': {'start': '2027-04-17T11:00', 'end': '2027-04-17T15:00'}, 'now': None, 'rows': [row]}
        says = lambda text: {'title': '', 'lead': '', 'aside': [], 'more': 0, 'lines': [{'row': 1, 'line': 0, 'event': 5, 'quote': 'Let us know by the 14th.', 'sure': False, 'says': text, 'step': ''}]}  # noqa: E731
        given = look.lines(change, says('The Rowan wants to know by April 14. Was the room for the christening?'), lambda i: row['words'])[2]
        self.assertEqual([x['text'][:36] for x in given], ['The Rowan wants to know by April 14.'])
        known = look.known(change, given)
        self.assertIn('"The 14" in them is 2027-04-14.', known)
        self.assertIn('April 14', look.judged(change, given, known)[0]['step'])
        wrong = look.lines(change, says('The Rowan wants to know by April 13. Was the room for the christening?'), lambda i: row['words'])[2]
        self.assertNotIn('April 13', wrong[0]['text'])
        self.assertEqual([(x['text'], [p['label'] for p in x['picks']]) for x in look.lines({**change, 'area': 'work'}, None)[2]],  # a meeting for work may get another date
                         [('Should Christening with Eva get another date?', ['Ask for another date', 'Let it go']), ('The Rowan, Apr 17. What should happen to it?', ['Keep it', 'Change the dates', 'Cancel it'])])

    def test_a_stay_is_for_a_canceled_event_only_when_booked_after_it_in_its_town_and_a_day_around_it(self):
        self.event(BEFORE, 'fair', '2027-03-09T10:00:00+00:00', '2027-03-09T18:00:00+00:00', **FAIR)
        stay = lambda said, name, start, end, where='Lisbon': self.booked(said, {'type': 'hotel', 'name': name, 'where': where, 'start': start, 'end': end})  # noqa: E731
        stay(LATER, 'The night before', '2027-03-07', '2027-03-08')
        stay(LATER, 'The night after', '2027-03-10', '2027-03-11')
        stay('2027-01-20T09:00:00+00:00', 'Booked before', '2027-03-08', '2027-03-09')
        stay(LATER, 'Another town', '2027-03-08', '2027-03-10', 'Porto')
        stay(LATER, 'Two days later', '2027-03-11', '2027-03-12')
        # A newer mail of a stay that was there first doesn't make it later
        stay(LATER, 'Booked before', '2027-03-08', '2027-03-09')
        self.event(NEW, 'fair', '2027-03-09T10:00:00+00:00', '2027-03-09T18:00:00+00:00', status='cancelled', **FAIR)
        with pinned(AFTER):
            rows = self.app.consequences_next()['rows']
        self.assertEqual(({r['name'] for r in rows}, {r['sure'] for r in rows}), ({'The night before', 'The night after'}, {False}))

    def test_a_hotel_for_something_that_moved_is_sure_only_when_it_is_for_nothing_else(self):
        self.event(BEFORE, 'fair', '2027-03-09T10:00:00+00:00', '2027-03-09T18:00:00+00:00', **FAIR)
        self.booked(BEFORE, base.base.HOTEL)
        self.event(NEW, 'fair', '2027-03-16T10:00:00+00:00', '2027-03-16T18:00:00+00:00', **FAIR)
        with pinned(AFTER):
            self.assertEqual([r['sure'] for r in self.app.consequences_next()['rows']], [True])
            self.event(BEFORE, 'visit', '2027-03-10T10:00:00+00:00', '2027-03-10T11:00:00+00:00', location='Rua Augusta 1, Lisbon')
            self.assertEqual([r['sure'] for r in self.app.consequences_next()['rows']], [False])

    def test_who_said_something_for_the_old_day_is_a_question_and_a_guest_is_not_asked(self):
        sitter = self.mail('2027-02-10T09:00:00+00:00', 'Wednesday', 'I can babysit on March 3, no problem.', **{'from': 'Nina <nina@friend.example>'})
        self.mail('2027-02-10T10:00:00+00:00', 'Agenda', 'See you on March 3!', **{'from': 'Priya <priya@lumen.example>'})
        self.board()
        self.says({'row': 1, 'sure': True, 'says': 'Nina would babysit on March 3.', 'step': 'Ask her for March 4.'},
                  {'row': 1, 'sure': False, 'says': 'Can Nina babysit on March 4 instead?'})
        self.assertEqual(self.turn(AFTER), 'shown')
        self.assertEqual(self.asked[0][1].count('| told |'), 1)
        line, = self.todo()[1]
        self.assertEqual((line['text'], line['ask'], line['step'], line['ref']), ('Can Nina babysit on March 4 instead?', True, '', f'told:{sitter}'))
        self.assertEqual([(p['label'], p['to']) for p in line['picks']], [('Write to them', 'waiting'), ('Not needed', 'skipped')])
        self.ready(self.todo()[0]['id'])
        with pinned(AFTER):
            matters.answer(self.app, self.todo()[0]['id'], line['id'], 'waiting', pick=0)
        self.assertIn('ask whether it still works', self.todo()[1][0]['step'])

    def test_the_judges_hear_what_the_calendar_says(self):
        self.mail('2027-02-10T09:00:00+00:00', 'Wednesday', 'I can babysit on March 3, no problem.', **{'from': 'Nina <nina@friend.example>'})
        self.board()
        self.says({'row': 1, 'sure': False, 'says': 'Can Nina babysit on March 4 instead?'})
        self.gate = {'ok': False, 'reason': 'waits'}
        self.assertEqual(self.turn(AFTER), 'gate waits')
        with self.store.connect() as db:
            self.assertIn('It was: 2027-03-03 10:00 to 11:00. It became: 2027-03-04 14:00 to 15:00.', json.loads(db.execute('SELECT text FROM findings').fetchone()[0])['known'])

    def test_it_moves_again(self):
        self.at('call', 4, 14, title='Pricing call', attendees=[SAM, MILA])
        self.board()
        self.turn(AFTER)
        first = self.todo()[0]['id']
        self.ready(first)
        self.at('board', 5, 9, '2027-02-22T09:00:00+00:00', title='Board meeting', attendees=[SAM, PRIYA])
        self.assertEqual(self.turn('2027-02-22T09:10:00+00:00'), 'again')  # the call is free again
        self.assertIn(self.todo()[0]['status'], todo_states.CLOSED)

    # --- a plan from a chat -----------------------------------------------------------------------------------------------------------------

    def test_an_old_plan_line_is_never_about_its_own_to_do(self):
        self.at('call', 4, 14, title='Pricing call', attendees=[SAM, MILA])
        self.at('swim', 5, 9, title='Swimming', attendees=[SAM, {'email': 'coach@swim.example'}])
        self.board()
        self.turn(AFTER)
        self.ready(self.todo()[0]['id'])
        self.at('board', 5, 9, '2027-02-22T09:00:00+00:00', title='Board meeting', attendees=[SAM, PRIYA])
        self.assertEqual(self.turn('2027-02-22T09:10:00+00:00'), 'again')
        self.assertEqual([x['text'] for x in self.todo()[1]], ['Swimming is at the same time. Ask them to move it?'])
        self.ready(self.todo()[0]['id'])
        self.assertIsNone(self.turn('2027-02-22T09:10:00+00:00'))

    def plan(self, **later):
        """A plan offered for the calendar, for 12:00 first and 14:00 by now."""
        chat = self.mail('2027-02-19T09:00:00+00:00', '', 'Lunch on March 4 at 12:00?', thread_id='chat')
        said = self.mail(NEW, '', 'Make it 14:00, ok?', thread_id='chat')
        action = {'kind': 'calendar', 'op': 'create', 'account_id': 'homecal', 'title': 'Lunch with Ines', 'start': '2027-03-04T14:00:00+01:00', 'end': '2027-03-04T15:00:00+01:00', 'all_day': False,
                  'revision': 'a1b2c3d4e5f6', 'later': {'event_id': said, 'suggested': False, 'line': 'x', 'time': '12:00', **later}}
        with self.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,next_action,created_at) VALUES('plan','chat-plan:x','Lunch','',?,'[\"home\"]','prepared',?,'2027-02-19T09:10:00+00:00')",
                       (json.dumps([chat, said]), json.dumps(action)))

    def test_a_plan_the_chat_settled_for_another_time_runs_into_a_call(self):
        self.at('call', 4, 14, title='Pricing call', attendees=[SAM, MILA])
        self.plan()
        with pinned(AFTER):
            change = self.app.consequences_next()
        self.assertEqual((change['kind'], change['was']['start'], change['now']['start']), ('plan_moved', '2027-03-04T11:00:00+00:00', '2027-03-04T13:00:00+00:00'))
        self.assertEqual([(r['what'], r['why'], r['clash']) for r in change['rows']], [('event', 'same_time', True)])  # and nobody of the chat itself

    def test_a_time_that_was_only_suggested_changes_nothing(self):
        self.at('call', 4, 14, title='Pricing call', attendees=[SAM, MILA])
        self.plan(suggested=True)
        self.assertIsNone(self.turn(AFTER))

    # --- until it is answered ---------------------------------------------------------------------------------------------------------------

    def asked_mila(self, body='Does 16:30 work for you?'):
        """The line to her prepared, and another one beside it."""
        self.at('call', 4, 14, title='Pricing call', attendees=[SAM, MILA])
        self.at('swim', 4, 14, title='Swimming', attendees=[SAM, {'email': 'coach@swim.example'}])
        self.board()
        self.turn(AFTER)
        row, lines = self.todo()
        steps = [{'kind': 'email', 'to': ['mila@north.example'], 'to_name': 'Mila', 'body': body, 'part': lines[0]['id'], 'revision': 'r1'}]
        with self.store.connect() as db:
            made, _ = matters.prepared(db, row['id'], steps[0], '', row, None, False)
            db.execute('UPDATE suggestions SET next_action=? WHERE id=?', (json.dumps(made), row['id']))
        self.ready(row['id'])
        return row['id'], lines

    def test_a_question_that_went_out_keeps_it_until_they_answered(self):
        sid, lines = self.asked_mila()
        self.assertEqual(self.todo()[0]['done_when'], 'An answer from Mila')
        with self.store.connect() as db:
            findings.part_state(db, lines[0]['id'], 'sent')
        with pinned(AFTER):
            self.assertFalse(matters.answer(self.app, sid, lines[1]['id'], 'skipped')['closed'])
            self.app.consequences_next()  # and the turn that closes what is settled leaves it too
        row = self.todo()[0]
        self.assertEqual((row['status'], json.loads(row['outcome'])['state']), ('prepared', 'waiting'))

    def test_a_message_that_asks_nothing_is_done_when_it_is_sent(self):
        sid, lines = self.asked_mila('I will be there at 16:30.')
        self.assertIsNone(self.todo()[0]['done_when'])
        with self.store.connect() as db:
            findings.part_state(db, lines[0]['id'], 'sent')
        with pinned(AFTER):
            self.assertTrue(matters.answer(self.app, sid, lines[1]['id'], 'skipped')['closed'])

    def test_a_question_they_put_aside_is_not_waited_for(self):
        sid, lines = self.asked_mila()
        with pinned(AFTER):
            matters.answer(self.app, sid, lines[0]['id'], 'skipped')
            self.assertFalse(self.todo()[0]['done_when'])
            self.assertTrue(matters.answer(self.app, sid, lines[1]['id'], 'skipped')['closed'])


if __name__ == '__main__':
    unittest.main()
