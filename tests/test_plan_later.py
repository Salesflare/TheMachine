"""What a chat says later about a plan already offered (machine/app/plan_later.py): the open offer follows, what the owner made of it stays,
an added one gets a change of the same event, and a no takes a suggestion back. Made-up chats only; the model's answers are given."""
import datetime as dt
import json
import unittest

import next_actions
import test_plan_todos as base
from machine.app import plan_later, plan_look, plan_todos
from machine.prompts.plan_look import PLAN_LOOK
from machine.sending import calendar_writes

said, event = base.said, base.event
DAY = '**Friday, March 12:** “Bowling on Friday?”'


class PlanLater(unittest.TestCase):
    accounts, add, row = (getattr(base.PlanTodos, k) for k in ('accounts', 'add', 'row'))

    def setUp(self):
        base.PlanTodos.setUp(self)
        self.store.config = self.app.config

    def offered(self, **more):
        """Agreed for the whole day."""
        ids = self.add(said(1, '2027-03-09T10:00', 'Robin', 'Bowling on Friday?'), said(2, '2027-03-09T10:05', 'owner', 'Sounds good!'))
        made, = plan_todos.keep(self.app, [{'event_id': ids[1], 'what': 'Bowling with Robin', 'day': '2027-03-12', 'weekday': 'Fri', 'time': None, 'asked': 'Bowling on Friday', 'yes': 'Sounds good', **more}],
                                set(ids), dt.datetime.fromisoformat(base.NOW))
        return made

    def news(self, *messages, **entry):
        """What a review of these new messages answers."""
        ids = self.add(*messages)
        return plan_later.keep(self.app, [{'only_suggested': True, 'time': None, 'where': None, **entry}], set(ids), dt.datetime.fromisoformat(base.NOW))

    def one(self, sid, text='1 pm would be good', n=3, time='13:00', who='Robin', **entry):
        return self.news(said(n, f'2027-03-09T17:{n:02}', who, text), offer=sid, time=time, said=text, **entry)

    def step(self, sid):
        return next(iter(next_actions.actions(self.row(sid)['next_action'])))

    def open_ones(self):
        with self.store.connect() as db:
            return [r[0] for r in db.execute("SELECT id FROM suggestions WHERE status='prepared' ORDER BY rowid")]

    def edit(self, sid, **event):
        return self.store.revise_draft(sid, self.step(sid)['revision'], 'dashboard', event=event)['action']

    def test_a_time_suggested_later_is_filled_in_and_says_by_whom(self):
        sid = self.offered()
        before = self.step(sid)
        self.assertEqual((before['all_day'], self.row(sid)['body']), (True, DAY))
        self.assertEqual(self.one(sid), [sid])
        step, row = self.step(sid), self.row(sid)
        self.assertEqual((step['start'], step['end'], step['all_day'], step['title']), ('2027-03-12T13:00:00+01:00', '2027-03-12T14:00:00+01:00', False, 'Bowling with Robin'))
        self.assertNotEqual(step['revision'], before['revision'])  # a tab with the old one can't add it
        self.assertEqual((row['body'], step['later']['line']), (DAY, 'Suggested by Robin: “1 pm would be good”'))
        self.assertTrue(calendar_writes.preview(step).endswith('\nSuggested by Robin: “1 pm would be good”'))
        self.assertEqual((row['status'], row['expires_at'], len(json.loads(row['event_ids']))), ('prepared', '2027-03-12T12:00:00+00:00', 3))
        # Agreed after that: the line says so, and nothing else changes
        self.assertEqual(self.one(sid, 'Fine, 1 it is', 4, who='owner', only_suggested=False), [])
        self.assertEqual(self.news(said(5, '2027-03-09T17:05', 'owner', 'See you then')), [])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM draft_edits').fetchone()[0], 0)
        self.assertEqual(self.open_ones(), [sid])

    def test_given_or_agreed_it_names_who_said_it(self):
        sid = self.offered()
        self.news(said(3, '2027-03-09T17:03', 'Robin', 'We start at 1 pm. Bring socks!'), offer=sid, time='13:00', said='start at 1 pm', only_suggested=False)
        self.assertEqual(self.step(sid)['later']['line'], 'Robin: “We start at 1 pm.”')
        self.news(said(4, '2027-03-09T17:04', 'Robin', 'It is at Strike Alley by the way'), offer=sid, where='Strike Alley', said='at Strike Alley', only_suggested=False)
        self.assertEqual((self.step(sid)['location'], self.step(sid)['start']), ('Strike Alley', '2027-03-12T13:00:00+01:00'))
        self.assertEqual(self.step(sid)['later']['line'], 'Robin: “It is at Strike Alley by the way”')
        self.one(sid, 'I can only do 2', 5, '14:00', who='owner', only_suggested=False)
        self.assertEqual(self.step(sid)['later']['line'], 'Said later: “I can only do 2”')

    def test_the_latest_wins_and_a_no_takes_it_back(self):
        sid = self.offered()
        before = self.step(sid)
        self.one(sid)
        self.one(sid, 'Or rather 3 pm?', 4, '15:00')
        self.assertEqual((self.step(sid)['start'], self.step(sid)['later']['line']), ('2027-03-12T15:00:00+01:00', 'Suggested by Robin: “Or rather 3 pm?”'))
        self.assertEqual(self.one(sid, 'No, that doesn’t work', 5, None, who='owner', taken_back=True), [sid])
        self.assertEqual((self.step(sid), self.row(sid)['body']), (before, DAY))
        self.assertEqual(self.one(sid, 'Still no', 6, None, taken_back=True), [])  # nothing suggested is left
        self.assertEqual(self.one(sid, '4 pm then', 7, '16:00', only_suggested=False), [sid])
        self.assertEqual(self.one(sid, 'Hm, 5 pm?', 8, '17:00'), [sid])
        self.one(sid, 'No, 4', 9, None, who='owner', taken_back=True)
        self.assertEqual(self.step(sid)['start'], '2027-03-12T16:00:00+01:00')  # what was agreed, not the whole day
        self.assertEqual(self.open_ones(), [sid])

    def test_what_the_owner_edited_stays_and_the_box_offers_it(self):
        sid = self.offered()
        mine = self.edit(sid, all_day=False, start='2027-03-12T18:00', end='2027-03-12T20:00')
        self.assertEqual(self.one(sid), [sid])
        step = self.step(sid)
        self.assertEqual((step['revision'], step['start']), (mine['revision'], mine['start']))
        self.assertEqual((step['later']['edit'], step['later']['label']), ({'all_day': False, 'start': '2027-03-12T13:00', 'end': '2027-03-12T15:00'}, 'Change it to 13:00'))
        self.assertEqual(step['later']['line'], 'Suggested by Robin: “1 pm would be good”')
        self.assertEqual(self.one(sid), [])  # a message counts once
        pressed = self.edit(sid, **step['later']['edit'])
        self.assertEqual((pressed['start'], pressed['end'], 'later' in self.step(sid)), ('2027-03-12T13:00:00+01:00', '2027-03-12T15:00:00+01:00', False))
        self.one(sid, 'Or 2?', 4, '14:00')
        self.one(sid, 'No, sorry', 5, None, taken_back=True)
        self.assertEqual((self.step(sid)['start'], 'later' in self.step(sid)), ('2027-03-12T13:00:00+01:00', False))
        # Agreed at that hour, as a plan of its own in the answer: still this one
        ids = self.add(said(8, '2027-03-09T17:08', 'Robin', 'So 2 pm?'), said(9, '2027-03-09T17:09', 'owner', 'ok'))
        plan_todos.keep(self.app, [{'event_id': ids[1], 'what': 'Bowling', 'day': '2027-03-12', 'weekday': 'Fri', 'time': '14:00', 'asked': 'So 2 pm', 'yes': 'ok', 'was': '2027-03-12'}], set(ids),
                        dt.datetime.fromisoformat(base.NOW), settled=plan_later.settled)
        self.assertEqual((self.open_ones(), self.step(sid)['later']['label']), ([sid], 'Change it to 14:00'))

    def test_only_a_newer_message_of_that_chat_that_says_it(self):
        sid = self.offered()
        new = said(3, '2027-03-09T17:03', 'Robin', '1 pm would be good')
        for wrong in ({'offer': 'x'}, {'said': 'at one'}, {'time': '25:00'}, {'time': None}, {'time': None, 'where': 'Strike Alley'}, {'said': 'Bowling on Friday'}, {'taken_back': True}, {'time': ['13:00']}):
            with self.subTest(wrong):
                self.assertEqual(self.news(new, **{'offer': sid, 'time': '13:00', 'said': '1 pm would be good', **wrong}), [])
        other = said(4, '2027-03-09T17:04', 'Kim', '1 pm would be good', 'kim')
        self.assertEqual(self.news(other, offer=sid, time='13:00', said='1 pm would be good'), [])
        self.assertEqual((self.step(sid)['all_day'], self.row(sid)['body']), (True, DAY))

    def add_it(self, sid, title='Bowling with Robin', **meta):
        """Pressed, written, and read back from the calendar."""
        step = self.step(sid)
        self.store.confirm_action(sid, step['revision'], 'a' + sid, 'dashboard')
        written = event(title, step['start'][:19], **meta)
        if step['all_day']:
            written['metadata'].update(start={'date': step['start']}, end={'date': '2027-03-13'}, all_day=True)
        number, = self.add(written)
        with self.store.connect() as db:
            db.execute("UPDATE action_jobs SET status='sent',message_id=? WHERE suggestion_id=?", ('pcal:' + title, sid))
            db.execute("UPDATE suggestions SET status='completed' WHERE id=?", (sid,))
        return number

    def test_already_added_it_offers_a_change_of_that_event(self):
        sid = self.offered()
        number = self.add_it(sid)
        change, = self.one(sid)
        step, row = self.step(change), self.row(change)
        self.assertEqual((step['op'], step['event'], step['event_id'], step['start'], step['all_day']), ('update', number, 'Bowling with Robin', '2027-03-12T13:00:00+01:00', False))
        self.assertEqual((row['title'], row['body'], step['later']['line']), ('Bowling with Robin: change it to 13:00', '**Friday, March 12:** Bowling with Robin', 'Suggested by Robin: “1 pm would be good”'))
        self.app.plan_step(every=0)
        self.assertEqual(self.row(change)['status'], 'prepared')  # the event isn't changed yet
        # Another hour after that: the same to-do; and as a plan of its own in the answer never a second event
        self.assertEqual(self.one(change, 'Or 2 pm', 4, '14:00', only_suggested=False), [change])
        self.assertEqual((self.row(change)['title'], self.step(change)['start']), ('Bowling with Robin: change it to 14:00', '2027-03-12T14:00:00+01:00'))
        ids = self.add(said(5, '2027-03-09T17:05', 'Robin', '3 pm?'), said(6, '2027-03-09T17:06', 'owner', 'Fine'))
        plan_todos.keep(self.app, [{'event_id': ids[1], 'what': 'Bowling', 'day': '2027-03-12', 'weekday': 'Fri', 'time': '15:00', 'asked': '3 pm', 'yes': 'Fine', 'was': '2027-03-12'}], set(ids),
                        dt.datetime.fromisoformat(base.NOW), settled=plan_later.settled)
        self.assertEqual((self.open_ones(), self.step(change)['start'], self.step(change)['op']), ([change], '2027-03-12T15:00:00+01:00', 'update'))
        with self.store.connect() as db:  # not read back from the calendar yet: still no second one
            db.execute("UPDATE suggestions SET status='completed' WHERE id=?", (change,))
            db.execute("UPDATE events SET source_id='x' WHERE id=?", (number,))
        ids = self.add(said(7, '2027-03-09T17:07', 'Robin', '4 pm?'), said(8, '2027-03-09T17:08', 'owner', 'Fine'))
        plan_todos.keep(self.app, [{'event_id': ids[1], 'what': 'Bowling', 'day': '2027-03-12', 'weekday': 'Fri', 'time': '16:00', 'asked': '4 pm', 'yes': 'Fine', 'was': '2027-03-12'}], set(ids),
                        dt.datetime.fromisoformat(base.NOW), settled=plan_later.settled)
        self.assertEqual(self.open_ones(), [])
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared' WHERE id=?", (change,))
            db.execute("UPDATE events SET source_id='Bowling with Robin' WHERE id=?", (number,))
        self.add(event('Bowling with Robin', '2027-03-12T15:00'))  # done by hand
        self.app.plan_step(every=0)
        self.assertEqual(self.open_ones(), [])

    def test_added_and_a_suggestion_taken_back_closes_its_to_do(self):
        sid = self.offered(time='19:00', asked='Bowling on Friday')
        self.add_it(sid)
        change, = self.one(sid, 'Could we do 8 pm?', time='20:00')
        self.assertEqual(self.one(change, 'Never mind, 7 is fine', 4, None, taken_back=True), [change])
        self.assertEqual(self.open_ones(), [])
        self.assertEqual(self.one(sid, 'Really 8 pm?', 5, '20:00')[0] in (sid, change), False)

    def test_nothing_on_one_not_needed_gone_from_the_calendar_or_with_guests(self):
        sid = self.offered()
        number = self.add_it(sid, attendees=[{'email': 'kim@example.net'}, {'email': 'alex@home.example', 'self': True}])
        self.assertEqual(self.one(sid), [])  # its guests hear of a change from the calendar itself
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (number,))
        self.assertEqual(self.one(sid, '2 pm?', 4, '14:00'), [])
        with self.store.connect() as db:
            db.execute('DELETE FROM action_jobs')
            db.execute("UPDATE suggestions SET status='rejected'")
        self.assertEqual(self.one(sid, '3 pm?', 5, '15:00'), [])
        self.assertEqual(self.open_ones(), [])

    def test_the_review_is_told_only_of_offers_its_messages_are_about(self):
        sid = self.offered()
        now = dt.datetime.fromisoformat(base.NOW)
        here, there = self.add(said(3, '2027-03-09T17:03', 'Robin', '1 pm?')), self.add(said(4, '2027-03-09T17:04', 'Kim', 'Hi', 'kim'))
        self.assertEqual(plan_later.asked(self.app, set(here + there), now), [{'offer': sid, 'plan': 'Bowling with Robin', 'day': '2027-03-12', 'time': None, 'messages': here}])
        self.assertEqual(plan_later.block(self.app, set(there), current=now), '')
        self.assertIn('"plan_news"', plan_later.block(self.app, set(here), current=now))
        self.assertNotIn('plan_news', plan_later.block(self.app, set(here), names=True, current=now))
        self.assertEqual(plan_later.block(self.app, set(here), current=now + dt.timedelta(days=5)), '')  # past

    def test_a_review_leaves_the_calendar_step_alone(self):
        sid = self.offered()
        with self.store.connect() as db:
            given = plan_later.apart(db, {'todos': [{'card_id': sid, 'title': 'Reply to Robin', 'event_ids': [1]}, {'card_id': sid, 'waiting_on': 'Robin'}, {'card_id': 'x'}, 5],
                                          'handled': [{'suggestion_id': sid, 'next': 'other'}, {'suggestion_id': sid}, {'suggestion_id': 'x', 'next': 'other'}], 'defer': [1]})
            self.assertEqual(given, {'todos': [{'title': 'Reply to Robin', 'event_ids': [1], 'separate': True}, {'card_id': 'x'}, 5], 'handled': [{'suggestion_id': sid}, {'suggestion_id': 'x', 'next': 'other'}], 'defer': [1]})
            for odd in ({}, {'todos': {'card_id': sid}}, {'todos': [], 'handled': None}):
                self.assertIs(plan_later.apart(db, odd), odd)

    def look(self, ids, answer):
        self.asked = []
        self.app.plan_look_turn = lambda prompt: (self.asked.append(prompt), json.dumps(answer))[1]
        return plan_look.keep(self.app, [{'event_id': ids[-1]}], set(ids), dt.datetime.fromisoformat(base.NOW))

    def test_on_included_ai_the_one_look_answers_it(self):
        sid = self.offered()
        ids = self.add(said(3, '2027-03-09T17:03', 'Robin', '1 pm would be good'))
        self.assertEqual(self.look(ids, {'agreed': True, 'day': '2027-03-12', 'time': None, 'others': [], 'plan_news': [{'offer': sid, 'time': '13:00', 'said': '1 pm would be good', 'only_suggested': True}]}), [])
        self.assertTrue(self.asked[0].startswith(PLAN_LOOK) and '"plan_news"' in self.asked[0] and sid in self.asked[0])
        self.assertEqual((self.open_ones(), self.step(sid)['start']), ([sid], '2027-03-12T13:00:00+01:00'))
        self.look(self.add(said(7, '2027-03-09T17:03:30', 'owner', 'Perfect')), {'agreed': True, 'day': '2027-03-12', 'time': '13:00', 'others': []})
        self.assertEqual((self.step(sid)['later']['line'], self.step(sid)['later']['suggested']), ('Robin: “1 pm would be good”', False))  # the owner said yes
        # Agreed at yet another hour, told only as the plan it now is
        ids = self.add(said(4, '2027-03-09T17:04', 'Robin', 'Make it 2'), said(5, '2027-03-09T17:05', 'owner', 'ok'))
        self.look(ids, {'agreed': True, 'day': '2027-03-12', 'time': '14:00', 'others': [{'day': '2027-03-12', 'time': '13:00', 'stands': False}]})
        self.assertEqual((self.open_ones(), self.step(sid)['start'], self.step(sid)['later']['line']), ([sid], '2027-03-12T14:00:00+01:00', 'Robin: “Make it 2”'))
        self.assertEqual(self.look(self.add(said(6, '2027-03-09T17:06', 'Robin', 'Bye')), {'agreed': True, 'day': '2027-03-12', 'time': '13:00', 'plan_news': 'x'}), [])  # a time it had is no new plan
        self.assertEqual(self.open_ones(), [sid])


if __name__ == '__main__':
    unittest.main()
