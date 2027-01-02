"""An agreed plan offered for the calendar (machine/app/plan_todos.py), and the day read a second time by code (plan_days.py): one to-do per
plan with one step, never written by itself, never twice, gone once it is called off, moved or in a calendar. Made-up chats only."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zoneinfo import ZoneInfo

import next_actions
import timeutil
from machine import locale_prefs
from machine.app import plan_days, plan_todos
from machine.sending import calendar_writes
from seams import patch_everywhere
import machine.main as machine_main

ZONE = ZoneInfo('Europe/Brussels')
NOW = '2027-03-09T17:10:00+00:00'  # Tue Mar 9, 18:10 there
CAL = {'id': 'pcal', 'service': 'calendar', 'boundary': 'personal:home', 'email': 'alex@home.example', 'transport': 'gog', 'client': 'default'}
WORK = {'id': 'wcal', 'service': 'calendar', 'boundary': 'work:Acme', 'email': 'alex@acme.example', 'transport': 'gog', 'client': 'default'}
CHAT = {'id': 'wa', 'service': 'whatsapp', 'boundary': 'personal:home'}
ENTRY = {'what': 'Bowling with Robin', 'day': '2027-03-12', 'weekday': 'Fri', 'time': '20:00', 'where': 'your place', 'asked': 'bowling on Friday at 8 pm', 'yes': 'count us in'}


def said(n, when, who, text, chat='robin', **meta):
    at = dt.datetime.fromisoformat(when).replace(tzinfo=ZONE).astimezone(dt.timezone.utc).isoformat()
    return {'account_id': 'wa', 'source_id': f'm{n}', 'kind': 'whatsapp.message', 'occurred_at': at, 'title': 'Robin', 'body': text, 'deleted': False,
            'metadata': {'chat_id': chat, 'chat_name': 'Robin', 'from_me': who == 'owner', 'from': who, 'sender_id': who, **meta}}


def event(title, start, account='pcal', **meta):
    begins = dt.datetime.fromisoformat(start).replace(tzinfo=ZONE)
    ends = begins + dt.timedelta(hours=1)
    return {'account_id': account, 'source_id': title, 'kind': 'calendar.event', 'occurred_at': begins.astimezone(dt.timezone.utc).isoformat(), 'title': title, 'body': '', 'deleted': False,
            'metadata': {'start': {'dateTime': begins.isoformat()}, 'end': {'dateTime': ends.isoformat()}, 'end_at': ends.astimezone(dt.timezone.utc).isoformat(), 'all_day': False,
                         'status': 'confirmed', **meta}}


class PlanTodos(unittest.TestCase):
    def setUp(self):
        self.addCleanup(locale_prefs._current.update, dict(locale_prefs._current))
        locale_prefs._current.update(locale='en-US', language='en')
        calendar_writes.GRANTS.clear()
        self.addCleanup(calendar_writes.GRANTS.clear)
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        for p in (patch.object(timeutil, 'LOCAL_TZ', ZONE), patch.object(next_actions, 'granted_scopes', lambda *a: {calendar_writes.SCOPE}), patch_everywhere(machine_main, 'now', return_value=NOW)):
            p.start()
            self.addCleanup(p.stop)
        self.store = machine_main.Store(Path(temp.name) / 'p.sqlite', protect=True)
        self.app = object.__new__(machine_main.App)
        self.app.store = self.store
        self.accounts([CAL, WORK, CHAT])

    def accounts(self, accounts):
        self.store.accounts = accounts
        self.app.config = {'accounts': accounts, 'chat_plans': True}

    def add(self, *events):
        for e in events:
            self.store.commit_page(e['account_id'], {}, [e])
        with self.store.connect() as db:
            return [db.execute('SELECT id FROM events WHERE source_id=?', (e['source_id'],)).fetchone()[0] for e in events]

    def agreed(self):
        return self.add(said(1, '2027-03-09T18:00', 'Robin', 'Shall we go bowling on Friday at 8 pm?'), said(2, '2027-03-09T18:05', 'owner', 'Sounds good, count us in!'))

    def keep(self, ids, *entries, at=-1):
        return plan_todos.keep(self.app, [{'event_id': ids[at], **e} for e in entries], set(ids), dt.datetime.fromisoformat(NOW))

    def first(self, sid):
        return next_actions.actions(json.loads(self.row(sid)['next_action']))[0]

    def row(self, sid):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())

    def test_one_to_do_with_one_step_and_nothing_written(self):
        ids = self.agreed()
        with patch.object(self.app, 'calendar_write', side_effect=AssertionError, create=True):
            made, = self.keep(ids, ENTRY, ENTRY)
        row = self.row(made)
        step, = next_actions.actions(json.loads(row['next_action']))
        self.assertEqual((row['title'], row['status']), ('Add to your calendar: Bowling with Robin', 'prepared'))
        self.assertEqual((step['kind'], step['op'], step['account_id'], step['start'], step['end']), ('calendar', 'create', 'pcal', '2027-03-12T20:00:00+01:00', '2027-03-12T21:00:00+01:00'))
        self.assertFalse(step.get('location'))  # "your place" is nobody's words
        self.assertFalse(step.get('guests'))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM action_jobs').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT status FROM deliveries').fetchone()[0], 'not_sent')
        self.assertEqual(row['expires_at'], '2027-03-12T19:00:00+00:00')

    def test_a_reaction_is_no_message_and_never_the_reason(self):
        """An open choice, a thumbs down on it, and "see you": the day stands, the choice stays open, and nothing of the reaction is quoted."""
        ids = self.add(said(1, '2027-03-09T17:00', 'Robin', 'We are free on Wednesday!'), said(2, '2027-03-09T17:10', 'owner', 'tomorrow the Mill or the Dairy? what time preferably?', message_id='q'),
                           said(3, '2027-03-09T17:20', 'Kim', 'Reacted 👎 to tomorrow the Mill or the Dairy? what time preferably?', reaction={'to': 'q', 'emoji': '👎'}),
                           said(4, '2027-03-09T17:30', 'Robin', 'We will be there'), said(5, '2027-03-09T17:40', 'owner', 'see you tomorrow!'))
        entry = {'what': 'Outing', 'day': '2027-03-10', 'weekday': 'Wed', 'time': '11:00', 'time_said': None, 'where': 'the Mill', 'open': 'the Mill or the Dairy? what time preferably?',
                 'asked': 'tomorrow the Mill or the Dairy?', 'yes': 'We will be there'}
        made, = self.keep(ids, entry, at=3)
        step, body = self.first(made), self.row(made)['body']
        self.assertEqual((step['all_day'], step['start'], step.get('location') or ''), (True, '2027-03-10', ''))
        self.assertEqual(body, '**Wednesday, March 10:** “tomorrow the Mill or the Dairy?”')
        self.assertEqual(step['later']['line'], 'Still open: “the Mill or the Dairy? what time preferably?”')
        with self.store.connect() as db:
            self.assertNotIn('Reacted', json.dumps([list(map(str, r)) for r in db.execute('SELECT title,body,next_action FROM suggestions')]))

    def test_an_emoji_on_a_proposal_is_a_yes_to_it(self):
        ids = self.add(said(1, '2027-03-09T17:00', 'Robin', 'bowling on Friday at 8 pm?', message_id='q'),
                           said(2, '2027-03-09T17:10', 'owner', 'Reacted 👍 to bowling on Friday at 8 pm?', reaction={'to': 'q', 'emoji': '👍'}), said(3, '2027-03-09T17:20', 'Robin', 'Booked a lane'))
        made, = self.keep(ids, {**ENTRY, 'yes': '👍', 'where': None}, at=2)
        self.assertEqual(self.row(made)['body'], '**Friday, March 12:** “bowling on Friday at 8 pm?”')
        self.assertEqual(self.first(made)['start'], '2027-03-12T20:00:00+01:00')

    def test_what_settled_the_time_stands_beside_the_day(self):
        ids = self.add(said(1, '2027-03-09T17:00', 'Robin', 'Lunch on Friday? 12 or 1?'), said(2, '2027-03-09T17:10', 'owner', '1 please, at Bar Nero'), said(3, '2027-03-09T17:20', 'Robin', 'Booked!'))
        made, = self.keep(ids, {**ENTRY, 'what': 'Lunch with Robin', 'time': '13:00', 'time_said': '1 please', 'where': 'Bar Nero', 'open': None, 'asked': 'Lunch on Friday?', 'yes': 'Booked!'}, at=2)
        self.assertEqual((self.first(made)['start'], self.first(made)['location']), ('2027-03-12T13:00:00+01:00', 'Bar Nero'))

    def test_never_twice_also_after_not_needed_or_from_another_chat(self):
        ids = self.agreed()
        made, = self.keep(ids, ENTRY)
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='dismissed' WHERE id=?", (made,))
        self.assertEqual(self.keep(ids, ENTRY), [])
        self.assertEqual(self.keep(ids, {**ENTRY, 'time': None}), [])
        other = self.add(said(3, '2027-03-09T18:06', 'Kim', 'Bowling on Friday at 8 pm with Robin?', chat='kim'), said(4, '2027-03-09T18:07', 'owner', 'Yes, count us in', chat='kim'))
        self.assertEqual(self.keep(other, ENTRY), [])

    def test_a_time_said_later_takes_the_place_of_the_whole_day(self):
        ids = self.add(said(1, '2027-03-09T18:00', 'Robin', 'Bowling on Friday?'), said(2, '2027-03-09T18:05', 'owner', 'Count us in'))
        first, = self.keep(ids, {**ENTRY, 'time': None, 'asked': 'Bowling on Friday'})
        step, = next_actions.actions(json.loads(self.row(first)['next_action']))
        self.assertEqual((step['all_day'], step['start']), (True, '2027-03-12'))
        more = self.add(said(3, '2027-03-09T18:06', 'Robin', '8 pm on Friday then?'), said(4, '2027-03-09T18:07', 'owner', 'Perfect'))
        second, = self.keep(more, {**ENTRY, 'asked': '8 pm on Friday', 'yes': 'Perfect'})
        self.assertEqual((self.row(first)['status'], self.row(second)['status']), ('completed', 'prepared'))

    def test_called_off_or_moved_it_goes(self):
        made, = self.keep(self.agreed(), ENTRY)
        off = self.add(said(3, '2027-03-10T09:00', 'Robin', 'Sorry, bowling is off, we are ill'))
        self.keep(off, {'what': 'Bowling', 'was': '2027-03-12', 'off': True, 'yes': 'bowling is off'})
        self.assertEqual(self.row(made)['status'], 'completed')

    def test_moved_it_is_one_to_do_on_the_new_day(self):
        made, = self.keep(self.agreed(), ENTRY)
        moved = self.add(said(3, '2027-03-09T18:07', 'Robin', 'Oh wait, Saturday at 8 pm instead?'), said(4, '2027-03-09T18:08', 'owner', 'Saturday works too'))
        new, = self.keep(moved, {**ENTRY, 'day': '2027-03-13', 'weekday': 'Sat', 'was': '2027-03-12', 'asked': 'Saturday at 8 pm instead', 'yes': 'Saturday works too'})
        self.assertEqual((self.row(made)['status'], self.row(new)['status']), ('completed', 'prepared'))

    def test_one_the_owner_worked_on_stays(self):
        made, = self.keep(self.agreed(), ENTRY)
        with self.store.connect() as db:
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('d1',?,'other','add snacks','dashboard',?)", (made, NOW))
        off = self.add(said(3, '2027-03-10T09:00', 'Robin', 'Sorry, bowling is off, we are ill'))
        self.keep(off, {'what': 'Bowling', 'was': '2027-03-12', 'off': True, 'yes': 'bowling is off'})
        self.assertEqual(self.row(made)['status'], 'prepared')

    def test_a_calendar_that_has_it(self):
        for has, wanted in ((event('Robin bowling', '2027-03-12T19:30'), 0), (event('Dentist', '2027-03-12T20:00'), 0), (event('Team sync', '2027-03-12T20:00', recurring_event_id='x'), 1),
                            (event('Dentist', '2027-03-12T19:30'), 1), (event('Robin bowling', '2027-03-12T20:00', status='cancelled'), 1), (event('Bowling', '2027-03-11T20:00'), 1)):
            with self.subTest(has['title'] + has['occurred_at']):
                self.setUp()
                self.add(has)
                self.assertEqual(len(self.keep(self.agreed(), ENTRY)), wanted)

    def test_added_by_hand_it_goes(self):
        made, = self.keep(self.agreed(), ENTRY)
        self.app.plan_step(0)
        self.assertEqual(self.row(made)['status'], 'prepared')
        self.add(event('Bowling', '2027-03-12T20:00'))
        self.app.plan_step(0)
        self.assertEqual(self.row(made)['status'], 'completed')

    def test_nothing_for_others_no_calendar_or_a_day_code_reads_otherwise(self):
        others = self.add(said(1, '2027-03-09T18:00', 'Robin', 'Shall we go bowling on Friday at 8 pm?'), said(2, '2027-03-09T18:05', 'Kim', 'Sounds good, count us in!'))
        self.assertEqual(self.keep(others, ENTRY), [])
        ids = self.add(said(3, '2027-03-09T18:06', 'owner', 'Count us in as well'))
        self.assertEqual(self.keep(ids, {**ENTRY, 'day': '2027-03-13', 'weekday': 'Sat', 'yes': 'Count us in as well'}), [])
        self.assertEqual(plan_todos.keep(self.app, [{**ENTRY, 'event_id': ids[0]}], set()), [])  # not a message of this review
        self.accounts([CHAT])
        self.assertEqual(self.keep(ids, {**ENTRY, 'yes': 'Count us in as well'}), [])
        self.accounts([CAL, {**CHAT, 'shared': 'x'}])
        self.assertEqual(self.keep(ids, {**ENTRY, 'yes': 'Count us in as well'}), [])

    def test_from_a_review_s_answer_and_never_a_reason_to_fail_it(self):
        ids = self.agreed()
        answer = {'plans': [{**ENTRY, 'event_id': ids[-1]}, 'not an entry']}
        apply = lambda: self.app.batch_apply(answer, set(ids), 'run', 'session')  # noqa: E731
        self.assertEqual(apply(), ([], [], set(), set()))  # the flag off: nothing asked, nothing kept
        with self.store.connect() as db:
            self.assertEqual(plan_todos.kept(db), [])
        self.app._batch_plans = ('field', 'rule')
        with patch.object(plan_todos, 'offer', side_effect=ValueError):
            self.assertEqual(apply(), ([], [], set(), set()))
        self.assertEqual(apply(), ([], [], set(), set()))
        with self.store.connect() as db:
            self.assertEqual(len(plan_todos.kept(db)), 1)
            plan = ' '.join(r[3] for r in db.execute("EXPLAIN QUERY PLAN SELECT id,dedupe_key,status FROM suggestions WHERE dedupe_key>='chat-plan:' AND dedupe_key<'chat-plan;'"))
        self.assertIn('SEARCH', plan)

    def test_only_on_a_model_that_passed(self):
        self.assertTrue(plan_todos.on(self.app, 'openai/gpt-6.2-sol'))
        self.assertFalse(plan_todos.on(self.app, 'included/gpt-6-luna'))
        with patch.object(plan_todos, 'PASSED', ('some-model',)):
            self.assertTrue(plan_todos.on(self.app, 'openai/some-model'))
            self.assertFalse(plan_todos.on(self.app, 'openai/gpt-6-luna'))
            self.app.config['chat_plans'] = False
            self.assertFalse(plan_todos.on(self.app, 'openai/some-model'))


class Days(unittest.TestCase):
    """Code may stop the model's day only where the quoted words surely say another; what it can't read never does."""

    def fits(self, day, asked, yes='Count us in!', at='2027-03-09T18:00', time='20:00', before=()):
        at = dt.datetime.fromisoformat(at).replace(tzinfo=ZONE)
        chat = [{'id': n, 'at': at, 'text': text} for n, text in enumerate([*before, asked, yes], 1)]
        return bool(plan_days.fits({'day': day, 'time': time, 'event_id': len(chat), 'asked_id': len(chat) - 1}, chat))

    def test_a_day_that_surely_is_another_one_stops_it(self):  # sent on Tue Mar 9
        for day, words in (('2027-03-13', 'Bowling on Friday at 8 pm?'), ('2027-03-20', 'Bowling on March 12?'), ('2027-03-13', '3月12日はどう？'), ('2027-03-12', '来週の金曜日20時はどう？'),
                           ('2027-03-12', '下周五晚上8点？'), ('2027-03-12', '다음 주 금요일 8시 어때?'), ('2027-03-12', 'Friday next week at 20:00?'), ('2027-03-15', '14/3 um 20 Uhr?')):
            with self.subTest(words):
                self.assertFalse(self.fits(day, words))

    def test_the_day_they_say_stands(self):
        for day, words in (('2027-03-12', 'Bowling on Friday at 8 pm?'), ('2027-03-12', 'Bowling on March 12?'), ('2027-03-19', '来週の金曜日20時はどう？'), ('2027-03-12', '12/3 at 8?'), ('2027-12-03', '12/3 at 8?')):
            with self.subTest(words):
                self.assertTrue(self.fits(day, words))

    def test_words_it_cannot_read_or_only_likely_reads_never_stop_it(self):
        for day, words in (('2027-03-19', 'Friday week at 8 pm?'), ('2027-03-19', 'Freitag in einer Woche um 20 Uhr?'), ('2027-03-19', 'el viernes en ocho a las 20:00?'), ('2027-03-12', 'fri at 8 pm?'),
                           ('2027-03-16', 'Same time next week?'), ('2027-03-13', 'Friday? Or the day after'), ('2027-03-11', 'Tomorrow, or a day later, 20:00?'), ('2027-03-17', 'the 17th?')):
            with self.subTest(words):
                self.assertTrue(self.fits(day, words))
        self.assertTrue(self.fits('2027-03-19', 'Friday next week at 20:00?', at='2027-03-14T18:00'))  # at a weekend either week may be meant

    def test_a_day_turned_down_earlier_never_stops_it(self):
        self.assertTrue(self.fits('2027-03-13', 'The day after then?', before=('Friday at 8 pm?', 'Can’t make that one')))
        self.assertTrue(self.fits('2027-03-13', 'It was fun on March 3! Saturday at 8 pm?'))

    def test_an_hour_after_a_weekday_is_no_day_of_the_month(self):
        self.assertTrue(self.fits('2027-03-12', 'Vrijdag 10u?', time='10:00'))


if __name__ == '__main__':
    unittest.main()
