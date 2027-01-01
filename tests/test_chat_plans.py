"""What the owner agreed in a chat (machine/meetings/chat_plans.py): what plain code lets through of the review's `plans`, and that the
review's instructions are the same as before with the flag chat_plans off. Made-up chats, none from evals/chat-plans."""
import datetime as dt
import unittest
from zoneinfo import ZoneInfo

from machine.app import workers
from machine.meetings import chat_plans
from machine.prompts import batch_review as prompts

ZONE = ZoneInfo('Europe/Brussels')


def at(text):
    return dt.datetime.fromisoformat(text).replace(tzinfo=ZONE)


def said(n, when, who, text):
    return {'id': n, 'at': at(when), 'who': who, 'owner': who == 'owner', 'text': text}


ASK = said(1, '2027-03-09T18:00', 'Robin', 'Shall we go bowling on Friday at 8 pm?')
YES = said(2, '2027-03-09T18:05', 'owner', 'Sounds good, count us in!')
ENTRY = {'event_id': 2, 'what': 'Bowling with Robin', 'day': '2027-03-12', 'weekday': 'Fri', 'time': '20:00', 'asked': 'bowling on Friday at 8 pm', 'yes': 'count us in'}


class ChatPlans(unittest.TestCase):
    def why(self, message=YES, earlier=(ASK,), now='2027-03-09T18:10', **more):
        return chat_plans.checked({**ENTRY, 'event_id': message['id'], **more}, [*earlier, message], at(now))[1]

    def test_an_agreed_plan_counts(self):
        plan, why = chat_plans.checked(ENTRY, [ASK, YES], at('2027-03-09T18:10'))
        self.assertIsNone(why)
        self.assertEqual((plan['what'], plan['day'], plan['time'], plan['event_id']), ('Bowling with Robin', '2027-03-12', '20:00', 2))

    def test_the_yes_is_found_when_the_question_is_named(self):
        plan, why = chat_plans.checked({**ENTRY, 'event_id': 1}, [ASK, YES], at('2027-03-09T18:10'))
        self.assertEqual((why, plan['event_id']), (None, 2))

    def test_a_long_name_ends_after_a_whole_word(self):
        plan = chat_plans.checked({**ENTRY, 'what': 'Guided tour of the botanical gardens and the winter greenhouse with Bartholomew Featherstonehaugh'}, [ASK, YES], at('2027-03-09T18:10'))[0]
        self.assertEqual(plan['what'], 'Guided tour of the botanical gardens and the winter greenhouse with Bartholomew…')
        self.assertEqual(chat_plans.short('x' * 120), 'x' * 89 + '…')
        self.assertEqual(chat_plans.short(None), '')

    def test_only_asked_never_counts(self):
        self.assertEqual(self.why(message=ASK, earlier=(), yes='bowling on Friday'), 'asked')
        self.assertEqual(self.why(message={**ASK, 'who': 'owner', 'owner': True}, earlier=(), yes='bowling on Friday'), 'asked')
        self.assertEqual(self.why(yes='we will be there'), 'yes')  # words nobody wrote
        self.assertEqual(self.why(asked='see you Friday'), 'asked')
        again = said(2, '2027-03-09T18:05', 'Robin', 'Count us in is all you need to say')
        self.assertEqual(self.why(message=again), 'asked')  # both from the same person
        other = said(2, '2027-03-09T18:05', 'Alex', 'Sounds good, count us in!')
        self.assertEqual(self.why(message=other), 'asked')  # two others in a group, the owner silent

    def test_what_the_other_picked_in_between_is_what_the_yes_is_to(self):
        ask, pick = said(1, '2027-03-09T18:00', 'Robin', 'Lunch on Friday? 12 or 1?'), said(2, '2027-03-09T18:05', 'owner', '1 please')
        booked = said(3, '2027-03-09T18:07', 'Robin', 'Booked!')
        words = {'time': '13:00', 'time_said': '1 please', 'asked': 'Lunch on Friday?', 'yes': 'Booked!'}
        self.assertIsNone(self.why(booked, (ask, pick), **words))
        self.assertEqual(self.why(booked, (ask,), **words), 'asked')  # only the one who asked

    def test_an_open_choice_is_no_place_or_time(self):
        ask = said(1, '2027-03-09T18:00', 'Robin', 'Dinner on Friday at 8 pm, the Mill or the Dairy?')
        plan = lambda *more, **said_: chat_plans.checked({**ENTRY, 'asked': 'Dinner on Friday', 'yes': 'count us in', **said_}, [ask, *more, YES], at('2027-03-09T18:10'))[0]  # noqa: E731
        choice = {'where': 'the Mill', 'open': 'the Mill or the Dairy?', 'time_said': 'at 8 pm'}
        self.assertEqual([plan(**choice)[k] for k in ('time', 'where', 'open')], ['20:00', None, 'the Mill or the Dairy?'])
        self.assertEqual(plan(**{**choice, 'time_said': None})['time'], None)  # nobody said it
        self.assertEqual(plan(**{**choice, 'time_said': 'at nine'})['time'], None)
        self.assertEqual(plan(said(2, '2027-03-09T18:01', 'Robin', 'Or no, the Mill'), **choice)['where'], 'the Mill')

    def test_a_day_that_is_past_never_counts(self):
        self.assertEqual(self.why(day='2027-03-05'), 'past')
        self.assertEqual(self.why(now='2027-03-12T21:00'), 'past')
        self.assertEqual(self.why(day='2027-03-09', weekday='Tue', time='17:00'), 'past')
        self.assertIsNone(self.why(day='2027-03-09', weekday='Tue', time='20:00'))

    def test_a_day_that_does_not_fit_its_weekday_never_counts(self):
        self.assertEqual(self.why(day='2027-03-13'), 'weekday')
        self.assertEqual(self.why(weekday=None), 'weekday')
        self.assertEqual(self.why(day='2028-04-07'), 'far')
        self.assertEqual(self.why(day='next Friday'), 'shape')

    def test_a_moved_or_called_off_plan_leaves_the_old_day(self):
        first = chat_plans.checked(ENTRY, [ASK, YES], at('2027-03-09T18:10'))[0]
        later = said(3, '2027-03-10T09:00', 'Robin', 'Saturday at 8 pm would suit me better')
        fine = said(4, '2027-03-10T09:05', 'owner', 'Fine by me')
        moved = chat_plans.checked({**ENTRY, 'event_id': 4, 'day': '2027-03-13', 'weekday': 'Sat', 'asked': 'Saturday at 8 pm', 'yes': 'Fine by me', 'was': '2027-03-12'}, [ASK, YES, later, fine], at('2027-03-10T09:10'))[0]
        self.assertEqual([p['day'] for p in chat_plans.current([moved, first])], ['2027-03-13'])
        ill = said(5, '2027-03-10T12:00', 'Robin', 'I have to cancel, sorry')
        off, why = chat_plans.checked({'event_id': 5, 'what': 'Bowling', 'was': '2027-03-13', 'off': True, 'yes': 'I have to cancel'}, [ill], at('2027-03-10T12:05'))
        self.assertIsNone(why)  # one person calls it off alone
        self.assertEqual(chat_plans.current([first, moved, off]), [])

    def test_the_review_asks_for_them_only_with_the_flag(self):
        self.assertNotIn('"plans"', prompts.instructions())
        self.assertNotIn('PLANS', prompts.instructions())
        given = prompts.instructions(True, (chat_plans.FIELD, chat_plans.RULE))
        self.assertIn(chat_plans.FIELD, given)
        self.assertEqual(given.replace(chat_plans.FIELD + '\n ', '').replace('\n' + chat_plans.RULE, ''), prompts.instructions())
        self.assertIn('chat_plans', workers.LIVE_ENGINE)


if __name__ == '__main__':
    unittest.main()
