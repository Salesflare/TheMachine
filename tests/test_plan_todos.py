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
from machine.app import days_ahead, plan_days, plan_todos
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

    def keep(self, ids, *entries):
        return plan_todos.keep(self.app, [{'event_id': ids[-1], **e} for e in entries], set(ids), dt.datetime.fromisoformat(NOW))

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
    def read(self, text, at='2027-03-09T18:00'):
        return sorted(d.isoformat() for d in plan_days.read(text, dt.datetime.fromisoformat(at).replace(tzinfo=ZONE)))

    def test_the_day_from_the_words(self):
        for text, days in (('Bowling on Friday?', ['2027-03-12']), ('Next Friday?', ['2027-03-12', '2027-03-19']), ('Friday next week?', ['2027-03-19']), ('来週の金曜日はどう？', ['2027-03-19']),
                           ('下周五？', ['2027-03-19']), ('다음 주 금요일 어때?', ['2027-03-19']), ('Tuesday?', ['2027-03-09', '2027-03-16']), ('12/3 at 8?', ['2027-03-12', '2027-12-03']), ('See you there', [])):
            with self.subTest(text):
                self.assertEqual(self.read(text), days)

    def test_tomorrow_just_after_midnight_is_the_day_that_began(self):
        self.assertEqual(self.read('See you tomorrow', '2027-03-09T00:40'), ['2027-03-09'])

    def test_an_hour_after_a_weekday_is_no_day_of_the_month(self):
        at = dt.datetime(2027, 3, 9, 18, tzinfo=ZONE)
        for text in ('vrijdag 10u', 'Freitag 10 Uhr', 'Friday 10 am', 'vendredi 10h', 'Friday 10:30'):
            with self.subTest(text):
                self.assertEqual(days_ahead.about([(text, at, 1)], at.date()), [dt.date(2027, 3, 12)])
        self.assertEqual(days_ahead.about([('Friday 19', at, 1)], at.date()), [dt.date(2027, 3, 19)])


if __name__ == '__main__':
    unittest.main()
