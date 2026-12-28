"""The owner's days ahead in the start of a run (machine/app/days_ahead.py). Made-up calendars, no model."""
import datetime as dt
import json
import re
import unittest
from unittest.mock import patch
from zoneinfo import ZoneInfo

from machine.shared_graph import core as shared_graph, private as shared_graph_private
import test_one_turn_lookup as lookup
import timeutil
from machine.app import days_ahead
from machine.knowledge import core as knowledge
from test_one_turn_lookup import meeting

BRUSSELS = ZoneInfo('Europe/Brussels')
NOW = dt.datetime(2026, 12, 10, 9, 0, tzinfo=BRUSSELS)  # a Thursday
SIDE = ('work:Larkspur', ['work-mail', 'work-cal'], 'work')  # as App.lookup_side gives it: the area's own name first


class DaysAhead(unittest.TestCase):
    setUp = lookup.Lookups.setUp
    model = lookup.Lookups.model

    def calendars(self, work=(), home=(), until='2027-02-01T00:00:00+00:00', success=NOW):
        state = {'mode': 'incremental', 'read_from': '2026-12-01T00:00:00+00:00', 'read_until': until}
        self.store.commit_page('work-cal', state, list(work))
        self.store.commit_page('home-cal', state, list(home))
        with self.store.connect() as db:
            db.execute('UPDATE checkpoints SET last_success=?', (success.astimezone(dt.timezone.utc).isoformat(),))

    def block(self, *days, tz=BRUSSELS):
        with self.store.connect() as db:
            return days_ahead.block(db, self.app.config, NOW, tz, [dt.date(2026, 12, d) for d in days], SIDE)

    def test_the_days_in_the_owners_time_with_only_this_sides_titles(self):
        self.calendars([meeting('c1', 'work-cal', '2026-12-10T13:00:00+00:00', '2026-12-10T14:00:00+00:00', 'Budget round'),
                        meeting('c2', 'work-cal', '2026-12-11T09:00:00+00:00', '2026-12-11T10:00:00+00:00', 'Turned down', attendees=[{'self': True, 'responseStatus': 'declined'}]),
                        meeting('c4', 'work-cal', '2026-12-11T12:00:00+00:00', '2026-12-11T13:00:00+00:00', 'Lunch hold', transparency='transparent'),
                        meeting('c5', 'work-cal', '2026-12-14T12:00:00+00:00', '2026-12-14T13:00:00+00:00', 'Another day')],
                       [meeting('c6', 'home-cal', '2026-12-12T09:00:00+00:00', '2026-12-12T12:00:00+00:00', 'Dentist')])
        found = self.block(10, 11, 12)
        self.assertIn('- Thu 2026-12-10: 14:00-15:00 Budget round\n- Fri 2026-12-11: nothing planned\n- Sat 2026-12-12: 10:00-13:00 taken (private)', found)
        for hidden in ('Dentist', 'Turned down', 'Lunch hold', 'Another day'):
            self.assertNotIn(hidden, found)
        self.assertLess(len(found), 520)  # three days: about 130 tokens
        self.assertIn('- Thu 2026-12-10: 22:00-23:00 Budget round', self.block(10, tz=ZoneInfo('Asia/Tokyo')))
        with patch.object(knowledge, 'held', lambda db, rows, area=None: {r['id'] for r in rows}):
            self.assertNotIn('Budget', self.block(10))

    def test_a_personal_appointment_on_a_work_calendar_stays_private_wherever_a_work_to_do_reads_it(self):
        at = dt.datetime.fromisoformat(timeutil.now()).replace(hour=9, minute=0, second=0, microsecond=0) + dt.timedelta(days=3)
        end = lambda start: (start + dt.timedelta(hours=1)).isoformat()  # noqa: E731
        later = at + dt.timedelta(hours=3)
        self.store.commit_page('work-cal', lookup.known(), [meeting('p1', 'work-cal', at.isoformat(), end(at), 'Dentist'), meeting('p2', 'work-cal', later.isoformat(), end(later), 'Budget round')])
        self.store.commit_page('home-cal', lookup.known(), [])
        with self.store.connect() as db:
            shared_graph.ensure(db)
            private = dict(db.execute("SELECT id,kind,metadata FROM events WHERE source_id='p1'").fetchone())
            db.execute("INSERT INTO share_threads(thread,verdict,at) VALUES(?,'personal',?)",
                       (shared_graph_private.thread_of(private['kind'], json.loads(private['metadata']), private['id']), timeutil.now()))
        side, day = self.app.lookup_side(self.sid), at.date().isoformat()
        self.assertEqual((side[0], side[2]), ('work:Larkspur', 'work'))  # the area's own name isn't the word the titles are checked by
        self.store.commit_page('work-mail', {}, [lookup.mail('m9', 'th-9', f'Does {day} at 09:00 work?')])
        with self.store.connect() as db:
            shown = [r[0] for r in db.execute("SELECT id FROM events WHERE source_id='m9'")]
        self.store.decide(self.sid, 'accept', '', 'click-1', 'dashboard')
        with self.store.connect() as db:
            job = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone()[0]
        asks = lambda job, **more: self.app.action('meeting_notes', {'day': day, '_notes_session': 'agent:main:assistant-review-preparation-' + job, **more})['meetings']  # noqa: E731
        current = dt.datetime.fromisoformat(timeutil.now())
        for name, said in (('the start', days_ahead.lines(self.app, shown, side, current, BRUSSELS)), ('the one-turn lookup', json.dumps(self.app.one_lookup({'job_id': job, 'suggestion_id': self.sid}, 0, 'day', day, side, []))),
                           ('its own lookup', json.dumps(asks(job)))):
            with self.subTest(name):
                self.assertNotIn('Dentist', said)
                self.assertIn('Budget round', said)
                self.assertEqual(said.count('taken (private)'), 1)
        by_name = asks(job, query='dentist')  # it names the meeting itself: the notes still find it
        self.assertEqual([(m['event_id'], m['title']) for m in by_name], [(private['id'], 'taken (private)')])
        opened = {'event_id': private['id'], '_notes_session': 'agent:main:assistant-review-preparation-' + job}
        for more in ({}, {'text': 'Bring the card'}):
            self.assertEqual(self.app.action('meeting_notes', {**opened, **more})['title'], 'taken (private)')
        self.assertEqual({m['title'] for m in asks('unknown')}, {'taken (private)'})  # a run whose to-do isn't known
        self.assertEqual([m['title'] for m in self.app.action('meeting_notes', {'day': day})['meetings']], ['Dentist', 'Budget round'])  # the owner's own

    def test_a_work_to_dos_run_that_searches_finds_a_private_appointment_as_only_a_time(self):
        self.calendars([meeting('p1', 'work-cal', '2026-12-14T09:00:00+00:00', '2026-12-14T10:00:00+00:00', 'Dentist Molenaar', location='Molenaar street 4', attendees=[{'email': 'desk@molenaar.example'}]),
                        meeting('p2', 'work-cal', '2026-12-14T12:00:00+00:00', '2026-12-14T13:00:00+00:00', 'Molenaar budget round')],
                       [meeting('p3', 'home-cal', '2026-12-15T09:00:00+00:00', '2026-12-15T10:00:00+00:00', 'Molenaar birthday')])
        self.store.commit_page('work-mail', {}, [lookup.mail('m9', 'th-9', 'The Molenaar order is ready')])
        with self.store.connect() as db:
            shared_graph.ensure(db)
            rows = {r['source_id']: dict(r) for r in db.execute("SELECT id,kind,source_id,metadata FROM events WHERE source_id IN ('p1','p2','p3','m9')")}
            db.execute("INSERT INTO share_threads(thread,verdict,at) VALUES(?,'personal',?)", (shared_graph_private.thread_of('calendar.event', json.loads(rows['p1']['metadata']), rows['p1']['id']), timeutil.now()))
        self.store.decide(self.sid, 'accept', '', 'click-1', 'dashboard')
        with self.store.connect() as db:
            job = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone()[0]
            db.execute('INSERT OR IGNORE INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES(?,?,?,?,?)', (job, self.sid, job, 'running', timeutil.now()))
        ids = {n: r['id'] for n, r in rows.items()}
        ask = lambda name, run=job, **more: self.app.events_action(name, {'account_ids': ['all'], 'again': True, **({'_prep_run': run} if run else {}), **more})  # noqa: E731
        ways = (('events', {'query': 'Molenaar'}), ('events', {'query': 'Molenaar', 'semantic': True}), ('events', {'event_ids': list(ids.values())}), ('related', {'query': 'Molenaar'}))
        for name, more in ways:
            with self.subTest(name, **more):
                owner, found = ask(name, None, **more), ask(name, **more)
                self.assertEqual([e['id'] for e in found['events']], [e['id'] for e in owner['events']])  # as much, in the same order
                said, mine = {e['id']: e for e in found['events']}, {e['id']: e for e in owner['events']}
                self.assertEqual(set(said), set(ids.values()))
                for private in ('p1', 'p3'):
                    self.assertEqual((said[ids[private]]['title'], said[ids[private]]['body']), ('taken (private)', ''))
                    self.assertEqual((said[ids[private]]['local_time'], said[ids[private]]['local_end']), (mine[ids[private]]['local_time'], mine[ids[private]]['local_end']))
                    self.assertNotRegex(json.dumps(said[ids[private]]), '(?i)molenaar|birthday')
                for shown in ('p2', 'm9'):
                    self.assertEqual(said[ids[shown]], mine[ids[shown]])
        self.assertNotIn('olenaar', ask('events', event_ids=[ids['p1']], metadata_offset=0)['metadata_text'])
        lines = lambda run: self.app.graph_event_lines(list(ids.values()), keep_order=True, args={'_prep_run': run} if run else {})  # noqa: E731
        for i, mine, said in zip(ids, lines(None), lines(job), strict=True):  # what the Graph lists about a person or project
            self.assertEqual(said, mine if i in ('p2', 'm9') else mine.split(' · ')[0] + ' · ' + mine.split(' · ')[1] + ' · taken (private)')
        with patch('machine.app.graph_actions.graph.detail', lambda *a, **k: {'id': 'org:x', 'kind': 'org', 'event_ids': list(ids.values()), 'probable_ids': []}), \
                patch('machine.app.graph_actions.graph.spread', lambda *a, **k: []):
            self.assertEqual(self.app.graph_read({'node_id': 'org:x', '_prep_run': job})['recent'], lines(job))
        hits = ([(ids[i], .9) for i in ('p1', 'p2', 'm9')], True)
        with patch.object(self.app, 'related', lambda *a, **k: hits), patch.object(self.app, 'related_by_words', lambda *a, **k: hits[0]):  # "Possibly related" in its start
            with self.store.connect() as db:
                db.execute('UPDATE suggestions SET account_ids=? WHERE id=?', (json.dumps(['work-mail', 'work-cal']), self.sid))
            start = self.app.related_lines(self.sid)
        self.assertNotIn('Dentist', start)
        self.assertEqual(([line.split(' ')[1] for line in start.splitlines() if line.startswith('- ')], start.count('taken (private)')), ([str(ids[i]) for i in ('p1', 'p2', 'm9')], 1))
        self.assertIn('Molenaar budget round', start)
        with self.store.connect() as db:  # the to-do is about that appointment itself: its run reads it
            db.execute('UPDATE suggestions SET event_ids=? WHERE id=?', (json.dumps([ids['p1']]), self.sid))
        self.assertIn('Dentist Molenaar', json.dumps(ask('events', query='Molenaar')))
        self.assertIn('Dentist Molenaar', json.dumps(lines(job)))
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET event_ids='[]',area='personal' WHERE id=?", (self.sid,))
        self.assertIn('Molenaar birthday', json.dumps(ask('events', query='Molenaar')))  # a Personal to-do's search stays as it was

    def test_an_empty_today_only_when_a_time_is_asked(self):
        self.calendars()
        self.assertEqual(self.block(10), '')
        self.assertIn('- Fri 2026-12-11: nothing planned', self.block(10, 11))
        with self.store.connect() as db:
            asked = days_ahead.times_named([('Today, Thursday 10 December, at 11:00?', dt.datetime(2026, 12, 10, 8), 1)], NOW.date())
            self.assertIn('- Thu 2026-12-10: nothing planned', days_ahead.block(db, self.app.config, NOW, BRUSSELS, [NOW.date()], None, asked))

    def test_several_days_and_a_night(self):
        self.calendars([meeting('c1', 'work-cal', '2026-12-08T23:00:00+00:00', '2026-12-12T23:00:00+00:00', 'Fair', all_day=True, transparency='opaque'),
                        meeting('c2', 'work-cal', '2026-12-14T21:00:00+00:00', '2026-12-15T01:00:00+00:00', 'Release')])
        self.assertIn('- Sat 2026-12-12: all day Fair\n- Sun 2026-12-13: nothing planned\n- Mon 2026-12-14: 22:00-24:00 Release\n- Tue 2026-12-15: 00:00-02:00 Release', self.block(12, 13, 14, 15))

    def test_only_days_that_are_known(self):
        one = meeting('c1', 'work-cal', '2026-12-10T13:00:00+00:00', '2026-12-10T14:00:00+00:00', 'Budget round')
        self.calendars([one], until='2026-12-12T12:00:00+00:00')
        found = self.block(11, 12)
        self.assertIn('2026-12-11', found)
        self.assertNotIn('2026-12-12', found)
        self.assertEqual(self.block(), '')
        self.calendars([one], success=NOW - dt.timedelta(days=2))  # not read since: nothing is known
        self.assertEqual(self.block(10), '')
        self.app.config = {**self.app.config, 'accounts': self.app.config['accounts'][:1]}
        self.assertEqual(self.block(10), '')

    def test_which_days_a_message_is_about(self):
        sent, today = dt.datetime(2026, 12, 9, 15), dt.date(2026, 12, 10)  # sent on a Wednesday, read on Thursday
        for words, days in (('Can we meet Tuesday at 14:00?', [15]), ('Past vrijdag of maandag?', [11, 14]), ('Mardi 15 décembre ou jeudi ?', [10, 15]),
                            ('Passt Ihnen Mittwoch?', [16]), ('Am 17. Dezember um 14 Uhr?', [17]), ('Donnerstag, der 17. Dezember, passt', [17]), ('Friday the 18th?', [18]), ('Dinsdag 14 uur?', [15]), ('Dinsdag 10u?', [15]), ('Friday 10 am?', [11]), ('Freitag 10 Uhr', [11]), ('vendredi 10h', [11]), ('Dinsdag 22, 10:00?', [22]), ('水曜日はいかがですか', [16]), ('周五下午可以吗？', [11]), ('수요일에 만날까요?', [16]),
                            ('Wednesday, December 16 works', [16]), ('On December 3 we spoke; thanks!', []), ('Mon ami, merci. Tu as le set ?', []), ('How are you?', []), ('Tomorrow at 10?', [10]), ('Overmorgen dan?', [11]),
                            ('Monday, Tuesday, Wednesday, Thursday or Friday?', [])):
            with self.subTest(words):
                self.assertEqual([d.day for d in days_ahead.about([(words, sent, 1)], today)], days)

    def test_a_message_that_names_last_year_keeps_its_days_around_new_year(self):
        sent = dt.datetime(2027, 1, 5, 15)
        for words, days in (('Invoice 2026-114 is due on January 20', ['2027-01-20']), ('Le bilan 2026 : rendez-vous le 14 janvier ?', ['2027-01-14']),
                            ('The 2027 plan, on 14 January?', ['2027-01-14']), ('As in 2025, on 14 January', [])):
            with self.subTest(words):
                self.assertEqual([d.isoformat() for d in days_ahead.about([(words, sent, 1)], sent.date())], days)
        summer = dt.datetime(2027, 6, 7, 15)  # by then a date next to last year may be last year's
        self.assertEqual(days_ahead.about([('In 2026 we met on June 14', summer, 1)], summer.date()), [])

    def test_a_named_week_is_its_monday_to_friday(self):
        sent, today = dt.datetime(2026, 12, 9, 15), dt.date(2026, 12, 10)
        weeks = lambda words, at=sent: [f'{m:%m-%d}' for m in days_ahead.weeks([(words, at, 5)], today)]  # noqa: E731
        for words, mondays in (('Our truck comes in week 2 of the new year.', ['01-11']), ('KW 2 passt', ['01-11']), ('In Woche 2 passt es', ['01-11']), ('Diese Woche 2 Termine', []), ('Pro Woche 2 Stunden', []), ('In einer Woche 2 Termine', []), ('Dans la semaine 2 ?', ['01-11']), ('En la semana 2', ['01-11']), ('第2周可以', ['01-11']),
                               ('Next week?', ['12-14']), ('Volgende week dan', ['12-14']), ('Nächste Woche', ['12-14']), ('La semaine prochaine', ['12-14']), ('来週', ['12-14']), ('下周', ['12-14']), ('다음 주', ['12-14']),
                               ('Week 2 or week 3?', ['01-11', '01-18']), ('Week 2, 3 people', ['01-11']), ('This week 3 people come', []), ('It takes 2 weeks', []), ('In week 48 it was fine', []),
                               ('Week 60', []), ('Week 1, week 2 or week 3', [])):
            with self.subTest(words):
                self.assertEqual(weeks(words), mondays)
        self.assertEqual(weeks('Next week?', dt.datetime(2026, 12, 2, 9)), ['12-07'])  # counted from the day it was sent
        about = lambda words: [f'{d:%m-%d}' for d in days_ahead.about([(words, sent, 1)], today)]  # noqa: E731
        self.assertEqual(about('Wednesday in week 2 at 14:00. And see you Friday!'), ['12-11', '01-13'])
        self.assertEqual(about('Next week Thursday, or 下周五'), ['12-17', '12-18'])

    def test_a_closed_day_in_a_named_week_stands_in_the_start(self):
        self.calendars([meeting('c1', 'work-cal', '2027-01-13T07:00:00+00:00', '2027-01-13T16:00:00+00:00', 'Goods-in closed')])
        self.store.commit_page('work-mail', {}, [{'account_id': 'work-mail', 'source_id': 'wk1', 'kind': 'gmail.message', 'occurred_at': '2026-12-08T09:00:00+00:00', 'title': 'Plywood', 'deleted': False,
                                                  'body': 'Our truck passes in week 2 of the new year. On which days can you take it in?', 'metadata': {'from': 'Ann <ann@acme.example>', 'to': 'me@acme.example'}}])
        with self.store.connect() as db:
            shown = [r[0] for r in db.execute("SELECT id FROM events WHERE source_id='wk1'")]
        found = days_ahead.lines(self.app, shown, SIDE, NOW, BRUSSELS)
        self.assertIn('is Mon 2027-01-11 to Sun 2027-01-17.', found)
        self.assertIn('- Tue 2027-01-12: nothing planned\n- Wed 2027-01-13: 08:00-17:00 Goods-in closed\n- Thu 2027-01-14: nothing planned', found)
        self.assertLess(len(found), 700)  # a whole week: about 200 tokens

    def test_the_times_a_message_names_are_worked_out(self):
        self.calendars([meeting('c1', 'work-cal', '2026-12-14T09:00:00+00:00', '2026-12-14T11:30:00+00:00', 'Board'), meeting('c2', 'work-cal', '2026-12-14T15:00:00+00:00', '2026-12-14T15:30:00+00:00', 'Bank')])
        sent, today = dt.datetime(2026, 12, 9, 15), NOW.date()
        with self.store.connect() as db:
            read = lambda words: days_ahead.block(db, self.app.config, NOW, BRUSSELS, [dt.date(2026, 12, 14)], None, days_ahead.times_named([(words, sent, 1)], today))  # noqa: E731
            self.assertIn('10:00-12:30 taken (private); 16:00-16:30 taken (private); so 11:00 is taken until 12:30<', read('Monday at 11:00, or 2 pm?').replace('</', '<'))
            for words, says in (('I am off on Monday. Could you take my demo at 11:00?', 'so 11:00 is taken until 12:30'), ('Lundi à 9 h 30 ?', 'so 09:30 is open until 10:00'), ('Maandag om 10u?', 'so 10:00 is taken'),
                                ('Montag um 16.30 Uhr?', 'so 16:30 is open<'), ('Monday at 2 pm?', 'so 14:00 is open until 16:00')):
                with self.subTest(words):
                    self.assertIn(says, read(words).replace('</', '<'))
            for words in ('Monday from 14:00 to 16:00?', 'Monday between 9:00 and 13:00', 'Maandag om half 10 uur?', 'Monday?', 'Monday, it takes 2 hours'):
                self.assertNotIn('so ', read(words))
        self.assertEqual(days_ahead.times_named([('Friday at 9:00 or Monday at 11:00?', sent, 1)], today), {})  # whose time is whose can't be told
        two = 'Friday at 9:00 is fine.\nMonday at 11:00 as well.'
        self.assertEqual(days_ahead.times_named([(two, sent, 1)], today), {dt.date(2026, 12, 11): {dt.time(9): ('Friday at 9:00 is fine.', two)}, dt.date(2026, 12, 14): {dt.time(11): ('Monday at 11:00 as well.', two)}})

    def test_a_time_in_another_zone_is_counted_over(self):
        self.calendars([meeting('c1', 'work-cal', '2026-12-14T09:00:00+00:00', '2026-12-14T10:00:00+00:00', 'Tax adviser')])
        sent, today = dt.datetime(2026, 12, 9, 15), NOW.date()
        with self.store.connect() as db:
            read = lambda words: days_ahead.block(db, self.app.config, NOW, BRUSSELS, [dt.date(2026, 12, 14)], None, days_ahead.times_named([(words, sent, 1)], today))  # noqa: E731
            for words, says in (('The people in Toronto propose Monday the 14th at 10:00 their time.', '10:00, if that is Toronto time, is 16:00 for the owner, open'),
                                ('Monday at 4am ET?', '04:00, if that is ET time, is 10:00 for the owner, taken'), ('Montag um 9:15 Uhr Londoner Zeit?', '09:15, if that is London time, is 10:15 for the owner, taken'), ('Monday 9:15 (GMT) works', '09:15, if that is GMT time, is 10:15 for the owner, taken'),
                                ('Monday 20:00 in Los Angeles?', '20:00, if that is Los Angeles time, is 05:00 for the owner on Tue 2026-12-15')):
                with self.subTest(words):
                    self.assertIn(says, read(words))
                    self.assertNotIn('so ', read(words))
            self.assertIn('so 10:00 is taken until 11:00', read('Monday at 10:00 in Paris?'))  # the same clock
            for words in ('Monday at 10:00, Tokyo and New York join', 'Monday at 10:00, says Tokyo', 'Monday at 10:00?\nSam, Sales, New York'):
                self.assertNotIn('so ', read(words))  # never counted as the owner's own time
            for words in ('Monday at 10:00, Tokyo and New York join', 'Monday at 10:00?\nSam, Sales, New York'):
                self.assertNotIn('if that is', read(words))  # two places: whose clock can't be told
        self.assertEqual(days_ahead.zone_named('Merry Christmas from Victoria', NOW), None)

    def test_an_offset_is_read_whole_or_not_at_all(self):
        self.calendars([meeting('c1', 'work-cal', '2026-12-14T13:00:00+00:00', '2026-12-14T14:00:00+00:00', 'Board'), meeting('c2', 'work-cal', '2026-12-14T15:15:00+00:00', '2026-12-14T16:00:00+00:00', 'Bank')])
        sent, today = dt.datetime(2026, 12, 9, 15), NOW.date()
        with self.store.connect() as db:
            read = lambda words: days_ahead.block(db, self.app.config, NOW, BRUSSELS, [dt.date(2026, 12, 14)], None, days_ahead.times_named([(words, sent, 1)], today))  # noqa: E731
            for words, says in (('Monday at 15:00 UTC+2?', 'is 14:00 for the owner, taken until 15:00'), ('Monday at 15:00 (UTC +2)?', 'is 14:00 for the owner, taken until 15:00'), ('Monday 08:30 UTC-05:30?', 'is 15:00 for the owner, open until 16:15'),
                                ('Monday at 18:30 GMT+5:30?', 'is 14:00 for the owner, taken until 15:00'), ('Monday 18:30 GMT+0530', 'is 14:00 for the owner, taken until 15:00'), ('Monday at 10:00 UTC−3?', 'is 14:00 for the owner, taken until 15:00'),
                                ('Monday at 15:00Z?', 'is 16:00 for the owner, open until 16:15'), ('Monday at 15:00 UTC?', 'is 16:00 for the owner, open until 16:15'), ('Monday at 15:00+02:00?', 'is 14:00 for the owner, taken until 15:00'),
                                ('Monday at 16:00 GMT+1?', 'so 16:00 is open until 16:15'), ('Monday at 16:00 CET?', 'so 16:00 is open until 16:15'), ('Monday at 5 pm UTC?', 'is 18:00 for the owner, open<')):
                with self.subTest(words):
                    self.assertIn(says, read(words).replace('</', '<'))
                    self.assertNotRegex(read(words), r'; (so )?0?5:[23]0')
            for words in ('Monday at 15:00 UTC+25?', 'Monday at 15:00 UTC+530?', 'Monday at 15:00 GMT+5:20?', 'Monday 10:00 UTC-11:00?', 'Monday at 15:00 EST-5?', 'Monday at 15:00 IST?', 'Monday at 15:00 CST?', 'Monday at 15:00 CEST?'):
                with self.subTest(words):  # not a guess: no word on whether it is free
                    said = read(words)
                    self.assertIn('14:00-15:00 taken', said)  # the calendar itself is still there
                    self.assertFalse(re.search(r'\bopen\b|so \d|taken until|for the owner', said), said)
            self.assertIn('so 15:00 is open until 16:15', read('Monday at 15:00, call +32 475 00 00 00'))
        summer = dt.datetime(2026, 7, 14, 15, tzinfo=BRUSSELS)
        self.assertIsNone(days_ahead.zone_named('at 15:00 CEST', summer))  # the owner's own clock then

    def test_tomorrow_in_an_older_message(self):
        sent, today = dt.datetime(2026, 12, 8, 22, 10), dt.date(2026, 12, 10)
        said = lambda words, at=sent: days_ahead.meant([(words, at, 7)], today)  # noqa: E731
        self.assertEqual(said('Mag ik de ladder morgen lenen?'), '\n\nCounted from the day it was sent: "morgen" in event 7 (sent Tue 2026-12-08) is Wed 2026-12-09, already past.')
        self.assertIn('is Thu 2026-12-10, today', said('See you the day after tomorrow!'))
        for words in ('Ich komme morgen.', 'On vient demain matin', 'Nos vemos mañana por la mañana', 'Arrivo domani', 'Chego amanhã', 'Приеду завтра', '明天见', '明日伺います', '내일 갈게요', 'tot morgenvroeg'):
            with self.subTest(words):
                self.assertIn('is Wed 2026-12-09', said(words))
        for words in ('Guten Morgen Robin', 'Morgen! Hoe gaat het?', 'Goede morgen', 'Maandag morgen past', 'Am Morgen geht es', 'Llega por la mañana', 'After lunch', 'Lendemain'):
            with self.subTest(words):
                self.assertEqual(said(words), '')
        self.assertEqual(said('Tomorrow?', dt.datetime(2026, 12, 10, 8)), '')  # from today: as it says
        self.assertEqual(said('Tomorrow?', dt.datetime(2026, 12, 9, 0, 30)), '')  # after midnight: which day can't be told

    def test_the_lines_for_a_run_unless_the_flag_is_off_and_without_quoted_words(self):
        self.calendars([meeting('c1', 'work-cal', '2026-12-10T13:00:00+00:00', '2026-12-10T14:00:00+00:00', 'Budget round')])
        self.store.commit_page('work-mail', {}, [{'account_id': 'work-mail', 'source_id': 'tm1', 'kind': 'gmail.message', 'occurred_at': '2026-12-09T09:00:00+00:00', 'title': 'Re: Visit', 'deleted': False,
                                                  'body': 'Can I come by tomorrow?\n\nOn Tue, Dec 1, 2026 at 9:00 AM Ann <ann@acme.example> wrote:\n> The day after tomorrow is fine.', 'metadata': {'from': 'Ann <ann@acme.example>', 'to': 'me@acme.example'}}])
        with self.store.connect() as db:
            shown = [r[0] for r in db.execute("SELECT id FROM events WHERE source_id='tm1'")]
        read = lambda: days_ahead.lines(self.app, shown, SIDE, NOW, BRUSSELS)  # noqa: E731
        self.assertIn('is Thu 2026-12-10, today.', read())
        self.assertIn('- Thu 2026-12-10: 14:00-15:00 Budget round', read())
        self.assertNotIn('after', read())
        self.app.config = {**self.app.config, 'days_ahead': False}
        self.assertEqual(read(), '')


if __name__ == '__main__':
    unittest.main()
