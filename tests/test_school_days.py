"""Days from mail of a school, daycare, club or camp (machine/app/school_days.py, machine/knowledge/school_days.py, flag school_days): which mails
are asked about and read and by which model, what plain code lets through, what stands after a repeat, a change and a call-off, the Calendar, the
to-dos, and that it is Personal everywhere. Made-up mails, none from evals/school-days; no model runs."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
import timeutil
from machine.app import school_days as app_days, workers
from machine import model_reply
from machine.help import chat as help_chat
from machine.knowledge import school_days
from machine.store import first_pass

HOME = {'id': 'home', 'service': 'gmail', 'email': 'sam@rivers.example', 'boundary': 'personal'}
WORK = {'id': 'work', 'service': 'gmail', 'email': 'sam@acme.example', 'boundary': 'work:Acme'}
NOW = dt.datetime(2027, 1, 11, 9, tzinfo=dt.timezone.utc)  # a Monday
SCHOOL = 'Hill School <no-reply@hill.example>'
CLOSED = {'mail': None, 'what': 'Teacher training day', 'place': 'school', 'who': None, 'start': '2027-01-15', 'weekday': 'Fri', 'end': '2027-01-15', 'time': None, 'kind': 'closed', 'needs': [], 'noted': None}
TRIP = {**CLOSED, 'what': 'Trip to the farm', 'who': 'class 3B', 'start': '2027-01-14', 'weekday': 'Thu', 'end': '2027-01-14', 'time': '08:45', 'kind': 'activity',
        'needs': [{'what': 'Pack a lunch', 'by': None}]}


class SchoolDays(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.addCleanup(timeutil.pin, None)
        self.addCleanup(timeutil.set_timezone, timeutil.zone_name(timeutil.LOCAL_TZ))
        timeutil.set_timezone('UTC')
        timeutil.pin(NOW)
        self.store = machine_main.Store(Path(folder.name) / 'events.sqlite', protect=True)
        self.store.accounts = [HOME, WORK]
        self.app = object.__new__(machine_main.App)
        self.app.store = self.store
        self.app.config = {'accounts': [HOME, WORK], 'school_days': True, 'review_worker': {'enabled': True}, 'openclaw_config': str(Path(folder.name) / 'none.json')}
        self.app.background_pause, self.app.background_started = lambda **kwargs: None, lambda: None
        self.prompts, self.sent = [], 0

    def mail(self, title, body, sender=SCHOOL, account='home', at=NOW, reviewed=True, **meta):
        self.sent += 1
        key = f'm{self.sent}'
        self.store.commit_page(account, {}, [{'account_id': account, 'source_id': key, 'kind': 'gmail.message', 'occurred_at': at.isoformat(), 'title': title, 'body': body, 'deleted': False,
                                              'metadata': {'from': sender, 'to': 'sam@rivers.example', 'labels': ['INBOX'], 'message-id': f'<{key}@x>', 'thread_id': key, **meta}}])
        with self.store.connect() as db:
            if reviewed:
                db.execute('UPDATE events SET analyzed_version=version WHERE source_id=?', (key,))
            return db.execute('SELECT id FROM events WHERE source_id=?', (key,)).fetchone()[0]

    def read(self, event_id, *days, gone=()):
        """That mail named and read, the model giving these days."""
        with self.store.connect() as db:
            school_days.mark(db, [(event_id, 'home', NOW.isoformat())], school_days.WAIT, timeutil.now())
        self.app.school_days_model = lambda text: self.prompts.append(text) or json.dumps({'days': [{**d, 'mail': event_id} for d in days], 'gone': list(gone)})
        return self.app.school_read(self.app.school_waiting(), 'x/big')

    def standing(self):
        with self.store.connect() as db:
            return school_days.standing(db, timeutil.clock().date().isoformat())

    def todos(self, open_only=False):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute("SELECT * FROM suggestions WHERE dedupe_key LIKE 'school-day:%' ORDER BY created_at,id") if not open_only or r['status'] in ('pending', 'prepared', 'accepted')]

    # which mails, and who reads them
    def first(self, rows, said):
        self.app.first_pass_model = lambda text: self.prompts.append(text) or json.dumps(said)
        self.app.first_pass_run(rows, ('openai/gpt-6-luna', 'low'), ['sam@rivers.example'])

    def test_the_first_pass_names_them_and_mail_from_people_rides_along(self):
        school = self.mail('No school on Friday', 'No school on Friday, January 15.')
        partner = self.mail('Fwd: farm trip', 'See below. The trip is on January 14.', 'Kim <kim@mail.example>')
        mine = self.mail('Re: trip', 'On January 14 I can.', 'Sam <sam@rivers.example>')
        with self.store.connect() as db:
            first_pass.ensure(db)
            first_pass.record(db, [(i, 1) for i in (partner, mine)], 'review', 'rules', timeutil.now())
            rows = [dict(r) for r in db.execute('SELECT * FROM events WHERE id=?', (school,))]
        self.first(rows, {'aside': [], 'school': [school]})
        self.assertEqual(len(self.prompts), 1)  # one call for both
        self.assertIn(first_pass.RIDERS.strip(), self.prompts[0])
        self.assertIn(f'[{partner}]', self.prompts[0])
        self.assertNotIn(f'[{mine}]', self.prompts[0])
        self.assertEqual([m['id'] for m in self.app.school_waiting()], [school])
        self.assertEqual(app_days.riders(self.app, ['sam@rivers.example']), [])  # asked about once

    def test_four_mails_from_people_a_call_a_personal_mailbox_first(self):
        ids = [self.mail(f'Hi {n}', 'See you.', 'Kim <kim@mail.example>', account='home' if n < 2 else 'work') for n in range(6)]
        with self.store.connect() as db:
            first_pass.ensure(db)
            first_pass.record(db, [(i, 1) for i in ids], 'review', 'rules', timeutil.now())
        self.assertEqual([r['id'] for r in app_days.riders(self.app)], [ids[1], ids[0], ids[5], ids[4]])

    def test_mail_from_the_owners_own_life_goes_first(self):
        partner = self.mail('Fwd: farm trip', 'See below.', 'Kim <Kim@mail.example>', account='work', at=NOW - dt.timedelta(days=1))
        others = [self.mail(f'Hi {n}', 'See you.', f'Pat <pat{n}@corp.example>') for n in range(5)]
        with self.store.connect() as db:
            first_pass.ensure(db)
            first_pass.record(db, [(i, 1) for i in (partner, *others)], 'review', 'rules', timeutil.now())
            self.assertNotIn(partner, [r['id'] for r in app_days.riders(self.app)])
            for node, role, why in (('email:kim@mail.example', 'wife', 'relation'), ('email:pat0@corp.example', 'customer', None)):
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person','X',1,1,?)", (node, json.dumps({'side': 'personal' if why else 'work', 'side_why': why, 'role': role, 'identifiers': [node]})))
            db.commit()
        self.assertEqual([r['id'] for r in app_days.riders(self.app)], [partner, *others[:1:-1]])

    def test_off_nothing_is_asked_kept_or_shown(self):
        self.read(self.mail('No school', 'No school on January 15.'), CLOSED)
        self.app.config['school_days'] = False
        with self.store.connect() as db:
            rows = [dict(r) for r in db.execute('SELECT * FROM events')]
        self.first(rows, {'aside': [], 'school': [rows[0]['id']]})
        self.assertNotIn('"school"', self.prompts[-1])
        self.assertEqual((self.week('2027-01-11', '2027-01-18'), self.app.school_soon(NOW + dt.timedelta(days=3)), self.app.school_todo_step(), self.app.school_read_step()), ([], [], [], False))
        self.assertIn('school_days', workers.LIVE_ENGINE)

    def test_five_mails_a_day_in_one_call(self):
        ids = [self.mail(f'Note {n}', 'On January 15.') for n in range(7)]
        with self.store.connect() as db:
            school_days.mark(db, [(i, 'home', NOW.isoformat()) for i in ids], school_days.WAIT, timeutil.now())
        self.app.school_days_model = lambda text: self.prompts.append(text) or '{"days": [], "gone": []}'
        self.app.school_read(self.app.school_waiting(), 'x/big')
        self.assertEqual((self.prompts[0].count('\nMAIL ') + self.prompts[0].startswith('MAIL '), self.app.school_waiting()), (5, []))
        timeutil.pin(NOW + dt.timedelta(days=1))
        self.assertEqual(len(self.app.school_waiting()), 2)

    def test_never_a_small_model(self):
        with patch.object(app_days.models, 'openclaw_model') as main, patch.object(app_days.chat_model, 'allowed', return_value=True), \
                patch.object(app_days.models, 'included', side_effect=lambda config: main.return_value.startswith('included/')), patch.object(app_days.models, 'small_model', return_value=('openai/gpt-6-luna', 'low')):
            for model, wanted in (('openai/gpt-6.2-sol', 'openai/gpt-6.2-sol'), ('openai/gpt-6-luna', None), ('anthropic/claude-haiku-4-5', None), ('included/gpt-6-luna', app_days.TERRA), ('', None)):
                main.return_value = model
                self.assertEqual(app_days.reader(self.app), wanted, model)
            self.app.included_budget_seen = (None, {'resets_at': 9e12, 'used': 90, 'cap': 100})
            main.return_value = 'included/gpt-6-luna'
            self.assertIsNone(app_days.reader(self.app))

    # what stands
    def test_plain_code_lets_through_only_what_fits(self):
        event = self.mail('Dates', 'Class 3B goes on January 14.')
        wrong = [{**CLOSED, 'weekday': 'Thu'}, {**CLOSED, 'start': '2026-01-15', 'end': '2026-01-15', 'weekday': 'Thu'}, {**CLOSED, 'kind': 'deadline'}, {**CLOSED, 'end': '2027-01-13'}, {**CLOSED, 'what': ''}]
        self.assertEqual(self.read(event, *wrong, {**TRIP, 'who': 'Mila', 'needs': [{'what': 'Sign', 'by': 'soon'}, 'x']}), 1)
        day, = self.standing()
        self.assertEqual((day['who'], day['needs']), (None, [{'what': 'Sign', 'by': None}]))  # nobody named a Mila

    def test_the_same_day_from_two_mails_is_one(self):
        self.read(self.mail('No school', 'No school on January 15.'), CLOSED)
        second = self.mail('Fwd: No school', 'January 15', 'Kim <kim@mail.example>')
        self.read(second, {**CLOSED, 'what': 'Training of the team'})
        day, = self.standing()
        self.assertEqual(day['event_id'], second)
        self.assertIn('Teacher training day', self.prompts[-1])  # the model was told what is noted

    def test_a_moved_day_takes_its_place_and_one_called_off_goes(self):
        self.read(self.mail('Trip', 'class 3B goes on January 14.'), TRIP)
        first, = self.standing()
        self.app.school_todos()
        self.assertEqual(len(self.todos()), 1)
        self.read(self.mail('Trip moved', 'class 3B goes on January 21.'), {**TRIP, 'start': '2027-01-21', 'end': '2027-01-21', 'needs': [], 'noted': first['id']})
        moved, = self.standing()
        self.assertEqual((moved['id'], moved['start'], moved['needs']), (first['id'], '2027-01-21', TRIP['needs']))
        self.app.school_todos()
        self.assertEqual({t['dedupe_key'].rpartition(':')[2]: t['status'] for t in self.todos()}, {'2027-01-14': 'completed', '2027-01-21': 'pending'})
        self.read(self.mail('Trip off', 'No trip.'), gone=[first['id']])
        self.assertEqual(self.standing(), [])
        self.app.school_todos()
        self.assertEqual(self.todos(open_only=True), [])

    def test_a_deleted_mail_takes_its_day_with_it(self):
        event = self.mail('No school', 'No school on January 15.')
        self.read(event, CLOSED)
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (event,))
        self.assertEqual(self.standing(), [])

    def test_no_answer_is_tried_three_times(self):
        event = self.mail('No school', 'No school on January 15.')
        with self.store.connect() as db:
            school_days.mark(db, [(event, 'home', NOW.isoformat())], school_days.WAIT, timeutil.now())
        self.app.school_days_model = lambda text: 'sorry'
        for left in (1, 1, 0):
            self.app.school_read(self.app.school_waiting(), 'x/big')
            self.assertEqual(len(self.app.school_waiting()), left)

    def test_a_reading_that_runs_out_of_time_counts_and_no_model_lets_the_others_go_first(self):
        event = self.mail('No school', 'No school on January 15.')
        with self.store.connect() as db:
            school_days.mark(db, [(event, 'home', NOW.isoformat())], school_days.WAIT, timeutil.now())

        def fails(error):
            def ask(text):
                raise error
            self.app.school_days_model = ask
            return self.app.school_read(mails, 'x/big')
        mails = self.app.school_waiting()
        self.assertIsNone(fails(help_chat.Unavailable('away')))
        self.assertEqual(self.app.school_waiting(), [])  # not at the next look
        wait = model_reply.waiting(self.app, 'school-days')
        wait.away_at = 0  # half an hour later: another mail goes, this one still waits
        self.assertTrue(wait.spent(event))
        self.assertEqual(self.app.school_waiting(), [])
        for _ in range(school_days.TRIES):
            fails(help_chat.too_long())
        self.app.__dict__.pop('_unreadable')  # a restart: the tries are kept
        self.assertEqual(self.app.school_waiting(), [])

    def test_the_model_is_told_the_family_and_nothing_of_work(self):
        with self.store.connect() as db:
            for text, side in (('Mila is in class 3B', None), ('The Acme budget is due', 'work')):
                db.execute("INSERT INTO facts(text,decision_id,created_at,kind,side) VALUES(?,'',?,'fact',?)", (text, timeutil.now(), side))
            self.assertEqual(app_days.family(db, self.app.config['accounts']), ['Mila is in class 3B'])

    # what shows
    def week(self, start, end):
        return self.app.school_calendar(start + 'T00:00:00+00:00', end + 'T00:00:00+00:00')

    def test_the_days_are_in_the_calendar_and_nowhere_above_the_to_dos(self):
        event = self.mail('No school', 'No school on January 15.', account='work')
        trip = self.mail('Farm', 'class 3B goes on January 14.')
        self.read(event, CLOSED, {**CLOSED, 'start': '2027-02-15', 'end': '2027-02-19', 'weekday': 'Mon'})
        self.read(trip, TRIP)
        farm, closed = self.week('2027-01-11', '2027-01-18')
        self.assertEqual({k: closed[k] for k in ('kind', 'name', 'who', 'starts', 'ends', 'event_id', 'title')},
                         {'kind': 'school', 'name': 'School closed', 'who': None, 'starts': '2027-01-15', 'ends': '2027-01-15', 'event_id': event, 'title': 'No school'})
        self.assertEqual((farm['name'], farm['who'], farm['time'], farm['event_id'], 'time' in closed), ('Trip to the farm', 'class 3B', '08:45', trip, False))
        self.assertEqual([x['starts'] for x in self.week('2027-02-17', '2027-02-18')], ['2027-02-15'])  # a holiday the window is inside of
        self.assertEqual(self.week('2027-01-25', '2027-02-01'), [])
        self.assertEqual(self.app.school_calendar('', ''), [])
        timeutil.pin(NOW + dt.timedelta(days=30))
        self.assertEqual(len(self.week('2027-01-11', '2027-01-18')), 2)  # an earlier week keeps its days
        self.assertFalse(hasattr(self.app, 'school_line_view'))

    def test_a_holiday_of_weeks_is_not_in_every_morning(self):
        self.read(self.mail('Holiday', 'No school from January 18 to February 5.'), {**CLOSED, 'start': '2027-01-18', 'end': '2027-02-05', 'weekday': 'Mon'})
        self.assertEqual([len(self.app.school_soon(NOW + dt.timedelta(days=n))) for n in (5, 6, 14, 15)], [0, 1, 1, 0])

    def test_the_brief_has_tomorrows_and_never_for_a_work_connection(self):
        self.read(self.mail('No school', 'No school on January 15.'), CLOSED)
        self.assertEqual(self.app.school_soon(NOW), [])
        timeutil.pin(NOW + dt.timedelta(days=3))
        self.assertEqual([d['title'] for d in self.app.school_soon(NOW + dt.timedelta(days=3))], ['School closed Fri, Jan 15'])
        for area, said in (('personal', True), ('both', True), ('work', False)):
            speech = self.app.ai_tool_get_spoken_brief({'id': 'c', 'area': area}, {})[0]['speech']
            self.assertEqual('School closed' in speech, said, area)

    def test_words_for_a_day(self):
        day = {**CLOSED, 'id': '1-0', 'time': '12:00', 'who': 'class 3B'}
        self.assertEqual(app_days.said(day), 'School closes at 12:00 PM Fri, Jan 15 (class 3B)' if 'PM' in app_days.label(day) else 'School closes at 12:00 Fri, Jan 15 (class 3B)')
        self.assertEqual(app_days.label({**day, 'place': 'daycare', 'time': None}), 'Daycare closed')

    # the to-do
    def test_a_closing_on_a_work_day_is_one_personal_to_do_and_writes_to_no_calendar(self):
        self.read(self.mail('No school', 'No school on January 15.', account='work'), CLOSED)
        self.app.config['accounts'] = [HOME, WORK, {'id': 'cal', 'service': 'google_calendar', 'boundary': 'personal'}]
        made = self.app.school_todos()
        self.assertEqual(self.app.school_todos(), [])  # once
        todo, = self.todos()
        self.assertEqual([todo['id']], made)
        self.assertEqual((todo['title'], todo['area'], todo['due']), ('School closed Fri, Jan 15', 'personal', '2027-01-15'))
        self.assertIn('That is a work day for you.', todo['body'])
        self.assertIsNone(todo['next_action'])

    def test_a_run_on_it_takes_a_personal_calendar_and_never_a_work_one_by_itself(self):
        self.read(self.mail('No school', 'No school on January 15.'), CLOSED)
        made, = self.app.school_todos()
        with self.store.connect() as db:
            self.assertEqual(self.app.school_rule({'suggestion_id': 'none'}), '')
            db.execute("UPDATE suggestions SET dedupe_key='mail:1' WHERE id=?", (made,))
            db.commit()
            self.assertEqual(self.app.school_rule({'suggestion_id': made}), '')
            db.execute('UPDATE suggestions SET dedupe_key=? WHERE id=?', (app_days.KEY + '1-0:2027-01-15', made))
            db.commit()
        self.app.config['accounts'] = [HOME, WORK, {'id': 'cal-w', 'service': 'calendar', 'boundary': 'work:acme'}, {'id': 'cal-p', 'service': 'calendar', 'boundary': 'personal'}]
        both = [{'id': 'cal-w', 'name': 'Acme', 'own': True}, {'id': 'cal-p', 'name': 'Home', 'own': True}]
        with patch.object(app_days, 'writable_calendars', return_value=both):
            told = self.app.school_rule({'suggestion_id': made})
        self.assertIn('on a personal calendar: cal-p (Home).', told)
        self.assertNotIn('cal-w', told)
        with patch.object(app_days, 'writable_calendars', return_value=both[:1]):
            self.assertIn('they have none here you can change', self.app.school_rule({'suggestion_id': made}))

    def test_no_to_do_on_a_day_off_a_weekend_or_without_work(self):
        with self.store.connect() as db:
            self.assertEqual(app_days.clash(self.app, db, CLOSED, NOW.date()), dt.date(2027, 1, 15))
            self.assertIsNone(app_days.clash(self.app, db, {**CLOSED, 'start': '2027-01-16', 'end': '2027-01-17'}, NOW.date()))
            self.assertIsNone(app_days.clash(self.app, db, {**CLOSED, 'time': '19:00'}, NOW.date()))
            self.assertIsNone(app_days.clash(self.app, db, {**TRIP}, NOW.date()))
            with patch.object(app_days, 'days_off', return_value={dt.date(2027, 1, 15)}):
                self.assertIsNone(app_days.clash(self.app, db, CLOSED, NOW.date()))
            self.app.config['accounts'] = [HOME]
            self.assertIsNone(app_days.clash(self.app, db, CLOSED, NOW.date()))

    def test_what_a_day_needs_is_the_to_do_with_its_last_day(self):
        self.read(self.mail('Trip', 'class 3B goes on January 14.'), {**TRIP, 'needs': [{'what': 'Sign the form', 'by': '2027-01-12'}]})
        self.app.school_todos()
        todo, = self.todos()
        self.assertEqual((todo['title'], todo['due'], todo['next_action']), ('Sign the form: Trip to the farm Thu, Jan 14 8:45 AM (class 3B)' if ' AM ' in todo['title'] else 'Sign the form: Trip to the farm Thu, Jan 14 08:45 (class 3B)', '2027-01-12', None))

    def test_no_second_to_do_on_a_mail_that_has_one_and_none_before_its_review(self):
        event = self.mail('Trip', 'class 3B goes on January 14.', reviewed=False)
        self.read(event, TRIP)
        self.assertEqual(self.app.school_todos(), [])  # the review comes first
        with self.store.connect() as db:
            db.execute('UPDATE events SET analyzed_version=version')
        self.store.suggest('school-form', 'Sign the form for the farm', 'The school asks for it.', [event])
        self.assertEqual(self.app.school_todos(), [])


if __name__ == '__main__':
    unittest.main()
