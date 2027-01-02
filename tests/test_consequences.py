"""What changed and what it touches (machine/routines/consequences.py, affected.py): plain code over what the sources kept, silent, counts
only. Everything here is made up."""
import contextlib
import datetime as dt
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from zoneinfo import ZoneInfo

import cli
import machine.main as machine_main
from machine import change_log
from machine.knowledge import trip_notes
from machine.routines import affected, consequences
from pinned import pinned

TZ = ZoneInfo('Europe/Brussels')
CONFIG = {'accounts': [{'id': 'home', 'email': 'sam@home.example', 'service': 'gmail', 'boundary': 'personal'}, {'id': 'homecal', 'email': 'sam@home.example', 'service': 'calendar', 'boundary': 'personal'},
                       {'id': 'work', 'email': 'sam@harbor.example', 'service': 'gmail', 'boundary': 'work:Harbor'},
                       {'id': 'workcal', 'email': 'sam@harbor.example', 'service': 'calendar', 'boundary': 'work:Harbor'}]}
FLIGHT = {'type': 'flight', 'code': 'QX7', 'number': 'TP 617', 'from': 'Brussels', 'to': 'Lisbon'}
HOTEL = {'type': 'hotel', 'code': 'H1', 'name': 'Hotel Alba', 'where': 'Lisbon', 'start': '2027-03-08', 'end': '2027-03-11'}


class Base(unittest.TestCase):
    protect = False
    config = {}

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'e.sqlite'
        self.store = machine_main.Store(self.path, protect=self.protect)
        self.n = 0

    def mail(self, at, title='', body='', account='home', **m):
        self.n += 1
        event = {'account_id': account, 'source_id': f'm{self.n}', 'kind': 'gmail.message', 'occurred_at': at, 'title': title, 'body': body, 'deleted': False,
                 'metadata': {'from': 'Ines <ines@sea.example>', 'to': 'sam@home.example', 'labels': ['INBOX'], 'thread_id': f't{self.n}', **m}}
        with pinned(at):
            self.store.commit_page(account, {'cursor': at}, [event])
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (f'm{self.n}',)).fetchone()[0]

    def booked(self, at, *rows, account='home'):
        event_id = self.mail(at, 'Your booking', account=account, **{'from': 'noreply@air.example'})
        with self.store.connect() as db:
            trip_notes.keep(db, event_id, account, at, list(rows))
        return event_id

    def event(self, at, name, start, end, account='homecal', title=None, status='confirmed', **m):
        event = {'account_id': account, 'source_id': name, 'kind': 'calendar.event', 'occurred_at': consequences.utc(start).isoformat(), 'title': title or name, 'body': '',
                 'deleted': status == 'cancelled', 'metadata': {'start': {'dateTime': start}, 'end': {'dateTime': end}, 'end_at': consequences.utc(end).isoformat(), 'all_day': False,
                                                                'status': status, 'attendees': [], 'ical_uid': name + '@x', **m}}
        with pinned(at):
            self.store.commit_page(account, {'cursor': at}, [event])
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (name,)).fetchone()[0]

    def changed(self, since='2027-02-01T00:00:00+00:00'):
        with self.store.connect() as db:
            self.found, self.left = consequences.changes(db, consequences.utc(since), {**CONFIG, **self.config}, TZ)
        return self.found

    def touched(self, n=0):
        """{(what, why, sure)} of the n-th change."""
        change = self.changed()[n]
        with self.store.connect() as db:
            self.rows = affected.Affected(db, CONFIG, TZ).rows(change)
        return {(r['what'], r['why'], r['sure']) for r in self.rows}

    def flight(self, start='2027-03-08T17:30', end='2027-03-08T19:40', **more):
        return {**FLIGHT, 'start': start, 'end': end, **more}

    def moved(self, *others, start='2027-03-08T21:30', end='2027-03-08T23:40', account='home'):
        self.booked('2027-01-10T09:00:00+00:00', self.flight(), *others, account=account)
        self.booked('2027-02-20T09:00:00+00:00', self.flight(start, end), account=account)


class Heard(Base):
    def test_who_the_owner_wrote_since_has_heard_it(self):
        self.moved({**HOTEL, 'start': '2027-03-08T15:00'})
        self.assertEqual(self.touched(), {('booking', 'late_check_in', True)})
        self.mail('2027-02-20T10:00:00+00:00', 'Late arrival', 'I will be there around 00:30.', **{'from': 'sam@home.example', 'to': 'noreply@air.example', 'labels': ['SENT']})
        self.assertEqual(self.touched(), set())

    def test_somebody_who_waits_at_a_time_they_still_travel_is_a_maybe(self):
        self.mail('2027-02-15T09:00:00+00:00', 'Dinner', 'Shall we say 20:30 on March 8?')
        self.mail('2027-02-15T09:00:00+00:00', 'Windows', 'We clean your windows on March 8 at 11:00.')
        self.moved()
        self.assertEqual(self.touched(), {('told', 'waits', False)})

    def test_who_waits_where_a_night_train_arrives_counts_on_the_next_day(self):
        train = {'type': 'train', 'code': 'N3', 'number': 'TH 332', 'from': 'Madrid', 'to': 'Lisboa', 'start': '2027-03-08T21:50', 'end': '2027-03-09T08:20'}
        self.booked('2027-01-10T09:00:00+00:00', train)
        self.mail('2027-02-15T09:00:00+00:00', 'Breakfast', 'I wait for you at the station in Lisboa on March 9 at 08:20.')
        self.booked('2027-02-20T09:00:00+00:00', {**train, 'status': 'canceled'})
        self.assertEqual(self.touched(), {('told', 'old_day', False)})

    def test_the_mails_of_the_bookings_are_nobody_who_was_told(self):
        self.booked('2027-01-10T09:00:00+00:00', self.flight())
        event = self.mail('2027-01-11T09:00:00+00:00', 'Your stay in Lisbon', 'March 8, arrival 17:30')
        with self.store.connect() as db:
            trip_notes.keep(db, event, 'home', '2027-01-11T09:00:00+00:00', [HOTEL])
        self.booked('2027-02-20T09:00:00+00:00', self.flight('2027-03-09T17:30', '2027-03-09T19:40'))
        self.assertNotIn('told', {what for what, _, _ in self.touched()})


class Short(Base):
    """Mails about a change that leave things out, as an airline's do."""

    def after(self, row, *before):
        self.booked('2027-01-10T09:00:00+00:00', *(before or (self.flight(),)), HOTEL)
        self.booked('2027-02-20T09:00:00+00:00', row)
        return [(c['kind'], c['was']['start'], c['now'] and c['now']['start'], c['booking'].get('from')) for c in self.changed()]

    def test_a_new_time_without_the_code_or_where_it_leaves(self):
        self.assertEqual(self.after({'type': 'flight', 'number': 'TP617', 'to': 'Lisbon', 'start': '2027-03-08T21:30', 'end': '2027-03-08T23:40'}),
                         [('booking_moved', '2027-03-08T17:30', '2027-03-08T21:30', 'Brussels')])
        self.assertEqual(self.touched(), {('booking', 'late_check_in', True)})  # and the same flight is no other one to catch

    def test_a_cancellation_that_gives_the_day_and_where_to(self):
        self.assertEqual(self.after({'type': 'flight', 'status': 'canceled', 'to': 'Lisbon', 'start': '2027-03-08'}), [('booking_canceled', '2027-03-08T17:30', None, 'Brussels')])

    def test_another_flight_under_the_same_code(self):
        self.assertEqual(self.after(self.flight('2027-03-08T20:00', '2027-03-08T22:10', number='TP 621')), [('booking_moved', '2027-03-08T17:30', '2027-03-08T20:00', 'Brussels')])

    def test_the_way_back_and_another_trip_are_not_it(self):
        back = self.flight('2027-03-11T18:00', '2027-03-11T22:00', number='TP 618', **{'from': 'Lisbon', 'to': 'Brussels'})
        other = {'type': 'flight', 'number': 'TP 617', 'to': 'Lisbon', 'start': '2027-04-20T17:30'}
        self.assertEqual((self.after(back), self.after(other)), ([], []))

    def test_when_two_fit_it_is_neither(self):
        twice = self.flight(), self.flight('2027-03-09T17:30', '2027-03-09T19:40', code='AB12CD')
        self.assertEqual(self.after({'type': 'flight', 'number': 'TP 617', 'start': '2027-03-08T21:30'}, *twice), [])


class News(Base):
    def read(self, *mails):
        """Which of these new mails are read for bookings."""
        self.moved(HOTEL)
        ids = [self.mail(f'2027-02-2{n}T12:00:00+00:00', title, body, **{'from': who, **more}) for n, (title, body, who, more) in enumerate(mails, 1)]
        with self.store.connect() as db:
            db.execute('UPDATE events SET metadata=json_set(metadata,\'$.from\',\'desk@alba.example\') WHERE id=(SELECT min(event_id) FROM trip_bookings)')
            news = trip_notes.follows(db, '2027-02-21')
            trip_notes.collect(db, None, news)
            waiting = {r[0] for r in db.execute('SELECT event_id FROM trip_pending')}
        return [i in waiting for i in ids]

    def test_news_of_a_booking_ahead_is_read_without_the_words_of_one(self):
        self.assertEqual(self.read(
            ('Your flight has a new time', 'TP617 now leaves at 22:30.', 'no-reply@air.example', {}),
            ('See you then', 'I saw TP 617 is late', 'bo@sea.example', {}),                      # a person is no booking
            ('We are sorry', 'We have to let your stay go.', 'Hotel Alba <desk@alba.example>', {}),
            ('Our spring deals', 'TP 6170 and more', 'no-reply@air.example', {}),
            ('Re: TP 617', 'Can I change TP 617?', 'sam@home.example', {'labels': ['SENT']})), [True, False, True, False, False])

    def test_nothing_ahead_follows_nothing(self):
        self.booked('2026-01-10T09:00:00+00:00', self.flight('2026-03-08T17:30', '2026-03-08T19:40'))
        late = self.mail('2027-02-21T12:00:00+00:00', 'Your flight has a new time', 'TP 617 now leaves at 22:30.', **{'from': 'no-reply@air.example'})
        with self.store.connect() as db:
            trip_notes.collect(db, None, trip_notes.follows(db, '2027-02-21'))
            self.assertIsNone(db.execute('SELECT 1 FROM trip_pending WHERE event_id=?', (late,)).fetchone())


class Crossing(Base):
    def over(self):
        change = self.changed()[0]
        with self.store.connect() as db:
            it = affected.Affected(db, CONFIG, TZ)
            return {(r['what'], r['why']) for r in it.rows(change)}, {(r['what'], r['why'], r['sure']) for r in it.crossing(change, 'personal')}

    def test_a_work_flight_that_runs_into_a_dinner_at_home_is_a_matter_there(self):
        self.mail('2027-02-15T09:00:00+00:00', 'Dinner', 'Shall we say 20:30 on March 8?')
        self.event('2027-02-01T09:00:00+00:00', 'padel', '2027-03-08T21:45:00+01:00', '2027-03-08T22:45:00+01:00', attendees=[{'email': 'sam@home.example', 'self': True}, {'email': 'bo@sea.example'}])
        self.event('2027-02-01T09:00:00+00:00', 'my own hour', '2027-03-08T22:00:00+01:00', '2027-03-08T23:00:00+01:00')
        self.moved(account='work')
        self.assertEqual(self.over(), (set(), {('told', 'waits', False), ('event', 'meanwhile', True)}))

    def test_a_short_delay_counts_when_it_breaks_what_comes_right_after(self):
        train = {'type': 'train', 'code': 'T1', 'number': 'IC 5', 'from': 'Lisbon', 'to': 'Porto', 'start': '2027-03-08T20:10', 'end': '2027-03-08T23:10'}
        self.moved(train, start='2027-03-08T17:50', end='2027-03-08T20:00')
        self.assertEqual(self.touched(), {('booking', 'missed_connection', True)})

    def test_a_short_delay_with_nothing_right_after_is_no_news(self):
        self.moved({**HOTEL, 'start': '2027-03-08T15:00'}, start='2027-03-08T19:10', end='2027-03-08T21:10')
        self.booked('2027-02-21T12:00:00+00:00', self.flight('2027-03-08T19:20', '2027-03-08T21:20'))
        found = self.changed('2027-02-21T00:00:00+00:00')
        self.assertEqual((found, self.left['booking_moved', 'small']), ([], 1))


class Changes(Base):
    def test_a_flight_that_moves_twice_is_one_matter(self):
        self.booked('2027-01-10T09:00:00+00:00', self.flight())
        self.booked('2027-02-20T09:00:00+00:00', self.flight('2027-03-08T21:30', '2027-03-08T23:40'))
        one, = self.changed()
        self.assertEqual((one['kind'], one['area'], one['was']['end'], one['now']['end']), ('booking_moved', 'personal', '2027-03-08T19:40', '2027-03-08T23:40'))
        self.booked('2027-02-25T09:00:00+00:00', self.flight('2027-03-09T07:30', '2027-03-09T09:40'))
        first, second = self.changed()
        self.assertEqual((first['key'], second['key']), (one['key'], one['key']))
        self.assertEqual(second['was']['start'], '2027-03-08T21:30')

    def test_a_reminder_a_few_minutes_and_a_trip_that_is_over_are_no_news(self):
        self.booked('2027-01-10T09:00:00+00:00', self.flight())
        self.booked('2027-02-20T09:00:00+00:00', self.flight())
        self.booked('2027-02-21T09:00:00+00:00', self.flight('2027-03-08T17:40', '2027-03-08T19:50'))
        self.assertEqual(self.changed(), [])
        self.booked('2027-03-20T09:00:00+00:00', self.flight('2027-03-08T20:30', '2027-03-08T22:50'))
        self.assertEqual((self.changed(), self.left['booking_moved', 'over']), ([], 1))

    def test_canceled_and_another_flight_instead_is_a_move(self):
        self.booked('2027-01-10T09:00:00+00:00', self.flight())
        self.booked('2027-02-20T09:00:00+00:00', {**FLIGHT, 'start': '2027-03-08T17:30', 'status': 'canceled'})
        self.assertEqual([c['kind'] for c in self.changed()], ['booking_canceled'])
        self.booked('2027-02-20T12:00:00+00:00', self.flight('2027-03-09T07:30', '2027-03-09T09:40', number='TP 601'))
        one, = self.changed()
        self.assertEqual((one['kind'], one['now']['start']), ('booking_moved', '2027-03-09T07:30'))

    def test_an_event_that_is_excluded_or_kept_private_by_now_is_not_looked_at(self):
        for name, title in (('walk', 'Walk with Ann'), ('scan', 'Clinic visit')):
            self.event('2027-01-10T09:00:00+00:00', name, '2027-03-02T10:00:00+01:00', '2027-03-02T11:00:00+01:00', title=title)
            self.event('2027-02-20T09:00:00+00:00', name, '2027-03-03T10:00:00+01:00', '2027-03-03T11:00:00+01:00', title=title)
        self.assertEqual(sorted(c['title'] for c in self.changed()), ['Clinic visit', 'Walk with Ann'])
        held = lambda row: 'It is kept private.' if 'Clinic' in (row['title'] or '') else None  # noqa: E731
        with mock.patch.object(consequences.events, 'message_check', return_value=held):
            self.assertEqual([c['title'] for c in self.changed()], ['Walk with Ann'])

    def test_an_event_moved_and_then_canceled_was_at_its_first_time(self):
        self.event('2027-01-10T09:00:00+00:00', 'visit', '2027-03-02T10:00:00+01:00', '2027-03-02T11:00:00+01:00')
        self.event('2027-02-20T09:00:00+00:00', 'visit', '2027-03-03T10:00:00+01:00', '2027-03-03T11:00:00+01:00')
        self.event('2027-02-20T12:00:00+00:00', 'visit', '2027-03-03T10:00:00+01:00', '2027-03-03T11:00:00+01:00', status='cancelled')
        change, = self.changed()
        self.assertEqual((change['kind'], change['was']['start'], change['was']['end']), ('event_canceled', '2027-03-02T09:00:00+00:00', '2027-03-02T10:00:00+00:00'))
        self.event('2027-02-27T12:00:00+00:00', 'visit', '2027-03-03T10:00:00+01:00', '2027-03-03T11:00:00+01:00', status='cancelled', title='visit, off')
        self.assertEqual(self.changed('2027-02-26T00:00:00+00:00'), [])  # it was off already

    def test_one_mail_that_cancels_a_flight_and_gives_its_new_day(self):
        self.booked('2027-01-10T09:00:00+00:00', self.flight())
        self.booked('2027-02-20T09:00:00+00:00', self.flight('2027-03-09T17:30', '2027-03-09T19:40'), {**self.flight(), 'status': 'canceled'})
        one, = self.changed()
        self.assertEqual((one['kind'], one['now']['start']), ('booking_moved', '2027-03-09T17:30'))

    def test_a_canceled_booking_that_goes_on_after_all_and_someone_elses(self):
        self.booked('2027-01-10T09:00:00+00:00', self.flight(), {**self.flight(code='ZZ1', number='TP 9'), 'others': True})
        self.booked('2027-02-20T09:00:00+00:00', {'type': 'flight', 'code': 'QX7', 'status': 'canceled'}, {'type': 'flight', 'code': 'ZZ1', 'status': 'canceled'})
        self.booked('2027-02-21T09:00:00+00:00', self.flight())
        self.assertEqual(self.changed(), [])

    def test_an_event_moved_canceled_declined_or_put_back(self):
        self.event('2027-01-10T09:00:00+00:00', 'dentist', '2027-03-02T10:00:00+01:00', '2027-03-02T11:00:00+01:00')
        self.event('2027-02-20T09:00:00+00:00', 'dentist', '2027-03-03T10:00:00+01:00', '2027-03-03T11:00:00+01:00')
        self.assertEqual([(c['kind'], c['was']['start'][:10], c['now']['start'][:10]) for c in self.changed()], [('event_moved', '2027-03-02', '2027-03-03')])
        self.event('2027-02-20T15:00:00+00:00', 'dentist', '2027-03-02T10:00:00+01:00', '2027-03-02T11:00:00+01:00')
        self.assertEqual(self.changed(), [])
        self.event('2027-02-24T15:00:00+00:00', 'dentist', '2027-03-02T10:00:00+01:00', '2027-03-02T11:00:00+01:00', status='cancelled')
        self.assertEqual([c['kind'] for c in self.changed()], ['event_canceled'])
        self.event('2027-01-10T09:00:00+00:00', 'call', '2027-03-02T10:00:00+01:00', '2027-03-02T11:00:00+01:00', attendees=[{'email': 'ann@acme.example', 'responseStatus': 'accepted'}])
        self.event('2027-02-25T15:00:00+00:00', 'call', '2027-03-02T10:00:00+01:00', '2027-03-02T11:00:00+01:00', attendees=[{'email': 'ann@acme.example', 'responseStatus': 'declined'}])
        self.assertEqual([c['kind'] for c in self.changed()], ['event_canceled', 'event_declined'])

    def test_a_new_title_is_no_change_and_a_series_that_moves_is_one(self):
        for day in (2, 9, 16):
            for at, hour, title in (('2027-01-10T09:00:00+00:00', 10, 'Standup'), ('2027-02-20T09:00:00+00:00', 10, 'Team standup'), ('2027-02-25T09:00:00+00:00', 14, 'Team standup')):
                self.event(at, f's{day}', f'2027-03-{day:02}T{hour}:00:00+01:00', f'2027-03-{day:02}T{hour}:30:00+01:00', account='workcal', title=title, ical_uid='series@x',
                           recurring_event_id='series', original_start={'dateTime': f'2027-03-{day:02}T10:00:00+01:00'})
        one, = self.changed()
        self.assertEqual((one['kind'], one['was']['start'][:10], one['area']), ('event_moved', '2027-03-02', 'work:Harbor'))

    def test_the_same_change_told_twice_and_one_made_from_here(self):
        self.booked('2027-01-10T09:00:00+00:00', self.flight())
        self.event('2027-01-10T09:00:00+00:00', 'fly', '2027-03-08T17:30:00+01:00', '2027-03-08T19:40:00+01:00', title='Flight to Lisbon (TP 617)')
        self.event('2027-01-10T09:00:00+00:00', 'lunch', '2027-03-08T12:30:00+01:00', '2027-03-08T13:40:00+01:00')
        self.booked('2027-02-20T09:00:00+00:00', self.flight('2027-03-08T21:30', '2027-03-08T23:40'))
        self.event('2027-02-20T10:00:00+00:00', 'fly', '2027-03-08T21:30:00+01:00', '2027-03-08T23:40:00+01:00', title='Flight to Lisbon (TP 617)')
        self.event('2027-02-20T10:00:00+00:00', 'lunch', '2027-03-08T14:30:00+01:00', '2027-03-08T15:40:00+01:00')
        with self.store.connect() as db:
            db.execute("INSERT INTO action_effects(job_id,at,kind,provider_id) VALUES('j','2027-02-20T09:58:00+00:00','calendar','calendar:lunch')")
        self.assertEqual([c['kind'] for c in self.changed()], ['booking_moved'])
        self.assertEqual(dict(self.left), {('event_moved', 'twin'): 1, ('event_moved', 'ours'): 1})

    def test_a_promise_with_another_date_and_a_plan_that_was_dropped(self):
        said, later = self.mail('2027-02-01T09:00:00+00:00', 'Export', account='work'), self.mail('2027-02-20T09:00:00+00:00', 'Export slips', account='work')
        with self.store.connect() as db, pinned('2027-02-20T10:00:00+00:00'):
            p = db.execute("INSERT INTO promises(direction,who,what,due,check_at,event_id,account_id,status,created_at,updated_at) "
                           "VALUES('mine','Acme','the export','2027-02-26','2027-02-26','%d','work','open','2027-02-01T09:00:00+00:00','2027-02-01T09:00:00+00:00')" % said).lastrowid
            change_log.change(db, 'promises', (p,), {'due': '2027-03-09', 'note': None}, '2027-02-20T10:00:00+00:00', 'review', event_id=later)
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES('s','k','Book the venue','',?,'[\"work\"]','rejected','2027-02-01T09:00:00+00:00')", (json.dumps([said]),))
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at,actor) VALUES('plan-changed:x','s','reject','','plan','2027-02-21T09:00:00+00:00','model')")
        self.assertEqual([(c['kind'], c['event_id']) for c in self.changed()], [('promise_moved', later), ('plan_dropped', said)])
        self.assertEqual([c['kind'] for c in self.changed('2027-02-20T09:30:00+00:00')], ['plan_dropped'])  # a message of before, only read since, is no news


class SealedChanges(Changes):
    protect = True


class Touched(Base):
    def test_what_no_longer_fits_a_later_flight(self):
        self.moved(HOTEL, {'type': 'car', 'code': 'C1', 'by': 'Rentco', 'from': 'Lisbon', 'start': '2027-03-08T20:15', 'end': '2027-03-11T09:00'})
        self.event('2027-01-11T09:00:00+00:00', 'dinner', '2027-03-08T21:00:00+01:00', '2027-03-08T22:30:00+01:00', title='Dinner with Ines')
        self.event('2027-01-11T09:00:00+00:00', 'later', '2027-03-09T10:00:00+01:00', '2027-03-09T11:00:00+01:00')
        self.assertEqual(self.touched(), {('booking', 'late_check_in', True), ('booking', 'before_arrival', True), ('event', 'meanwhile', True)})

    def test_what_still_fits_is_left_alone(self):
        self.moved(HOTEL, {'type': 'car', 'code': 'C1', 'by': 'Rentco', 'from': 'Lisbon', 'start': '2027-03-09T10:00', 'end': '2027-03-11T09:00'}, start='2027-03-08T18:30', end='2027-03-08T20:30')
        self.event('2027-01-11T09:00:00+00:00', 'there already', '2027-03-08T18:00:00+01:00', '2027-03-08T19:00:00+01:00')
        self.assertEqual(self.touched(), set())

    def test_another_day_costs_a_night_and_the_connection(self):
        self.moved(HOTEL, {'type': 'train', 'code': 'T1', 'number': 'AP 1', 'from': 'Lisbon', 'to': 'Porto', 'start': '2027-03-08T21:00', 'end': '2027-03-09T00:10'}, start='2027-03-09T07:30', end='2027-03-09T09:40')
        self.assertEqual(self.touched(), {('booking', 'night_unused', True), ('booking', 'missed_connection', True)})

    def test_the_way_back_moves_and_the_way_out_is_left_alone(self):
        back = {'type': 'flight', 'code': 'QX7', 'number': 'TP 618', 'from': 'Lisbon', 'to': 'Brussels', 'start': '2027-03-11T12:00', 'end': '2027-03-11T15:30'}
        parking = {'type': 'parking', 'code': 'P1', 'name': 'Brussels Airport P3', 'start': '2027-03-08T15:00', 'end': '2027-03-11T17:00'}
        self.booked('2027-01-10T09:00:00+00:00', self.flight(), back, HOTEL, parking)
        self.booked('2027-02-20T09:00:00+00:00', {**back, 'start': '2027-03-12T12:00', 'end': '2027-03-12T15:30'})
        self.assertEqual(self.touched(), {('booking', 'night_short', True), ('booking', 'other_days', True)})

    def test_a_canceled_flight_touches_the_whole_journey_and_a_trip_canceled_whole_touches_nothing(self):
        self.booked('2027-01-10T09:00:00+00:00', self.flight(), HOTEL)
        self.booked('2027-02-20T09:00:00+00:00', {'type': 'flight', 'code': 'QX7', 'status': 'canceled'})
        self.event('2027-01-11T09:00:00+00:00', 'visit', '2027-03-09T10:00:00+01:00', '2027-03-09T11:00:00+01:00', location='Rua Augusta 1, Lisbon')
        self.assertEqual(self.touched(), {('booking', 'trip', False), ('event', 'there', True)})
        self.event('2027-02-20T12:00:00+00:00', 'visit', '2027-03-09T10:00:00+01:00', '2027-03-09T11:00:00+01:00', status='cancelled')
        self.booked('2027-02-20T12:00:00+00:00', {'type': 'hotel', 'code': 'H1', 'status': 'canceled'})
        self.assertEqual([self.touched(n) for n in range(len(self.changed()))], [set()] * len(self.found))

    def test_the_other_side_is_never_looked_at(self):
        self.moved()
        self.event('2027-01-11T09:00:00+00:00', 'board', '2027-03-08T21:45:00+01:00', '2027-03-08T22:30:00+01:00', account='workcal')
        self.assertEqual(self.touched(), set())

    def test_who_was_told_the_old_time_and_not_who_knows_or_a_newsletter(self):
        self.booked('2027-01-10T09:00:00+00:00', self.flight())
        told = self.mail('2027-01-12T09:00:00+00:00', 'Lisbon', 'I land in Lisbon on 8 March at 19:40, see you then?')
        self.mail('2027-01-12T09:00:00+00:00', 'Lisbon deals', 'Lisbon from 8 March at 19:40', list_unsubscribe='<x>')
        knows = self.mail('2027-01-13T09:00:00+00:00', 'Lisbon', 'We meet in Lisbon on 8 March', thread_id='tk')
        self.mail('2027-02-21T09:00:00+00:00', 'Lisbon', 'It is 9 March now', thread_id='tk')
        self.booked('2027-02-20T09:00:00+00:00', self.flight('2027-03-09T07:30', '2027-03-09T09:40'))
        self.assertEqual(self.touched(), {('told', 'waits', True)})
        self.assertEqual([r['id'] for r in self.rows], [told])
        self.assertNotIn(knows, [r['id'] for r in self.rows])

    def test_a_meeting_that_moves_onto_another_and_a_trip_made_for_one(self):
        self.event('2027-01-11T09:00:00+00:00', 'swimming', '2027-03-04T18:00:00+01:00', '2027-03-04T19:00:00+01:00', attendees=[{'email': 'coach@swim.example'}])
        self.event('2027-01-11T09:00:00+00:00', 'parents', '2027-03-03T18:30:00+01:00', '2027-03-03T20:00:00+01:00', title='Parents evening')
        self.event('2027-02-20T09:00:00+00:00', 'parents', '2027-03-04T18:30:00+01:00', '2027-03-04T20:00:00+01:00', title='Parents evening')
        self.assertEqual(self.touched(), {('event', 'same_time', True)})
        self.event('2027-01-11T09:00:00+00:00', 'fair', '2027-03-09T10:00:00+00:00', '2027-03-09T18:00:00+00:00', location='Lisbon', created='2027-01-11T09:00:00Z')
        self.booked('2027-01-12T09:00:00+00:00', self.flight(), HOTEL)
        self.event('2027-02-22T09:00:00+00:00', 'fair', '2027-03-09T10:00:00+00:00', '2027-03-09T18:00:00+00:00', location='Lisbon', created='2027-01-11T09:00:00Z', status='cancelled')
        self.assertEqual(self.touched(1), {('booking', 'for_it', False)})
        self.assertEqual(len(self.rows), 2)  # the flight the evening before, and the hotel

    def test_an_open_to_do_on_the_same_message(self):
        event = self.event('2027-01-11T09:00:00+00:00', 'party', '2027-03-03T18:30:00+01:00', '2027-03-03T20:00:00+01:00')
        with pinned('2027-01-12T09:00:00+00:00'):
            todo = self.store.suggest('k', 'Buy a present for the party', 'For the party', [event])['id']
        self.event('2027-02-20T09:00:00+00:00', 'party', '2027-03-10T18:30:00+01:00', '2027-03-10T20:00:00+01:00')
        self.assertEqual(self.touched(), {('todo', 'same_message', False)})
        self.assertEqual(self.rows[0]['ref'], 'todo:' + todo)


class SealedTouched(Touched):
    protect = True


class Counts(Base):
    def report(self):
        with self.store.connect() as db:
            before = db.total_changes
            found = consequences.report(db, CONFIG, dt.datetime(2027, 3, 1, 9, tzinfo=TZ), TZ)
            self.assertEqual(db.total_changes, before)  # it only reads
        return found

    def test_counts_and_no_word_of_anything(self):
        self.moved(HOTEL)
        self.event('2027-01-10T09:00:00+00:00', 'secret dinner', '2027-03-20T20:00:00+01:00', '2027-03-20T21:00:00+01:00')
        self.event('2027-02-22T09:00:00+00:00', 'secret dinner', '2027-03-21T20:00:00+01:00', '2027-03-21T21:00:00+01:00')
        found = self.report()
        self.assertEqual(found, {'messages': None, 'became': None, 'days': 30, 'kinds': {'booking_moved': {'changed': 1, 'touching': 1, 'sure': 1}, 'event_moved': {'changed': 1}}, 'touched': {'booking': 1}, 'said': 1,
                                 'held': 0, 'weeks': {'2027-02-15': 1}, 'most': 1})
        text = '\n'.join(consequences.lines(found))
        for word in ('secret', 'Alba', 'Lisbon', 'TP', 'QX7'):
            self.assertNotIn(word, text + json.dumps(found))

    def test_an_empty_machine(self):
        self.assertEqual(consequences.lines(self.report()), ['No changes found in the last 30 days.'])

    def test_the_command_reads_while_the_flag_is_off(self):
        self.moved(HOTEL)
        out = io.StringIO()
        with pinned('2027-03-01T09:00:00+01:00'), mock.patch.object(cli, 'TZ', TZ), contextlib.redirect_stdout(out):
            cli.cmd_changes({**CONFIG, 'database': str(self.path)}, mock.Mock(days=30, json=False))
        self.assertIn('Bookings that moved: 1. Touching something else: 1, 1 of them for sure', out.getvalue())


if __name__ == '__main__':
    unittest.main()
