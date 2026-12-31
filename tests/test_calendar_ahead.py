"""Days past what the calendars are read in (30 days ahead): an event The Machine adds itself is there at once and stays through every later
sync, and the rest of those days is read live when someone looks, for the Calendar and for the models, under the same rules as a stored
event. Made-up calendars only: FakeGoogle answers every read and write, and nothing goes out."""
import datetime as dt
from pathlib import Path
import tempfile
import threading
import time
import unittest
from unittest import mock
from zoneinfo import ZoneInfo

from machine import main as machine_main
from machine.sending import calendar_writes as cw
from machine.sources import calendar as source, calendar_ahead, caldav_calendar, ics_feed
from machine.sources.reading import SourceError
import timeutil
from pinned import pinned

NOW = '2026-12-31T09:00:00+00:00'
WORK = {'id': 'work-cal', 'email': 'owner@example.com', 'service': 'calendar', 'transport': 'gog', 'client': 'test', 'boundary': 'work:Example', 'display_name': 'Work calendar'}
HOME = {'id': 'home-cal', 'email': 'owner@home.example', 'service': 'calendar', 'transport': 'gog', 'client': 'test', 'boundary': 'personal:Home', 'display_name': 'Home calendar'}
FAR = '2027-03-21'  # three months ahead


def event(ident, day, title, hour=10, **more):
    return {'id': ident, 'summary': title, 'status': 'confirmed', 'start': {'dateTime': f'{day}T{hour:02d}:00:00+01:00'},
            'end': {'dateTime': f'{day}T{hour + 1:02d}:00:00+01:00'}, **more}


class FakeGoogle:
    """Calendars by address, with Google's events.list, events.get and sync tokens. fail: addresses that answer 500; hold: an Event a read waits for."""

    def __init__(self):
        self.events, self.changes, self.asked, self.fail, self.hold = {}, {}, [], set(), {}

    def add(self, email, raw):
        self.events.setdefault(email, {})[raw['id']] = raw
        self.changes.setdefault(email, []).append(raw['id'])

    def read(self, config, account, api, version, method, params, scope=None):
        email = account['email']
        if method == 'calendar.calendars.get':
            return {'id': email, 'timeZone': 'Europe/Brussels'}
        there = self.events.get(email, {})
        if method == 'calendar.events.get':
            if params['eventId'] not in there:
                raise SourceError('calendar', 404)
            return there[params['eventId']]
        self.asked.append((email, params))
        if email in self.hold and not params.get('syncToken'):
            self.hold[email].wait(10)
        if email in self.fail:
            raise SourceError('calendar', 500)
        token = f'token-{len(self.changes.get(email, []))}'
        if params.get('syncToken'):
            if params['syncToken'] == 'expired':
                raise SourceError('calendar', 410)
            return {'items': [there[i] for i in self.changes.get(email, [])[int(params['syncToken'][6:]):]], 'nextSyncToken': token}
        start, end = (dt.datetime.fromisoformat(params[k]) for k in ('timeMin', 'timeMax'))
        at = lambda raw, k: dt.datetime.fromisoformat(raw[k]['dateTime'])  # noqa: E731
        return {'items': [r for r in there.values() if at(r, 'start') < end and at(r, 'end') > start], 'nextSyncToken': token}


class Transport:
    """What a write does at Google, and its reads."""

    def __init__(self, google):
        self.google = google

    def preflight(self, action):
        pass

    def get(self, account, method, params):
        return self.google.read(None, account, 'calendar', 'v3', 'calendar.' + method, params)

    def event(self, account, google_id):
        try:
            return self.get(account, 'events.get', {'eventId': google_id})
        except SourceError:
            return None

    def send(self, action, job):
        email = {a['id']: a['email'] for a in (WORK, HOME)}[action['account_id']]
        ident = cw.event_id(job['id']) if action['op'] == 'create' else action['event_id']
        if action['op'] == 'delete':
            self.google.add(email, {**self.google.events[email][ident], 'status': 'cancelled'})
        else:
            was = self.google.events.get(email, {}).get(ident, {'id': ident, 'status': 'confirmed'})
            changed = {k: v for k, v in cw.body(action, job['id']).items() if v is not None}
            self.google.add(email, {**was, **changed})
        return {'message_id': 'calendar:' + ident}


class Ahead(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.app = object.__new__(machine_main.App)
        self.store = self.app.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.app.config = {'accounts': [dict(WORK), dict(HOME)]}
        self.store.config = self.app.config
        self.google = FakeGoogle()
        self.app.sync_soon = lambda account_id: None
        self.app.owner_emails = lambda: {'owner@example.com', 'owner@home.example'}
        for p in (pinned(NOW), mock.patch.object(timeutil, 'LOCAL_TZ', ZoneInfo('Europe/Brussels')), mock.patch.object(source, 'gog_read', self.google.read)):
            p.__enter__()
            self.addCleanup(p.__exit__, None, None, None)

    def account(self, ident='work-cal'):
        return next(a for a in self.app.config['accounts'] if a['id'] == ident)

    def sync(self, ident='work-cal'):
        source.sync_calendar(self.store, self.app.config, self.account(ident))

    def state(self, ident='work-cal', **change):
        state = {**self.store.checkpoint(ident), **change}
        self.store.commit_page(ident, state, [], record_sync=False)

    def add(self, day=FAR, title='Trade fair', ident='a' * 32):
        with mock.patch.object(cw, 'CalendarTransport', lambda *x: Transport(self.google)):
            return self.app.calendar_write({'request_id': ident, 'op': 'create', 'calendar': 'work-cal', 'title': title, 'start': f'{day}T10:00:00+01:00',
                                            'end': f'{day}T11:00:00+01:00', 'all_day': False}, Transport(self.google))

    def shown(self, day=FAR, live='1', **more):
        first = dt.date.fromisoformat(day)
        meetings, ahead = self.app.calendar_window({'from': f'{first}T00:00:00+01:00', 'to': f'{first + dt.timedelta(days=1)}T00:00:00+01:00', 'live': live, **more}, [], self.app.owner_emails())
        return [m['title'] for m in meetings], ahead


class Kept(Ahead):
    def test_an_event_added_three_months_ahead_stays_through_every_sync(self):
        self.sync()
        self.assertEqual(self.add()['status'], 'done')
        stored = lambda: [m['title'] for m in self.store.calendar(['work-cal'], f'{FAR}T00:00:00+01:00', '2027-03-22T00:00:00+01:00')]  # noqa: E731
        self.assertEqual(stored(), ['Trade fair'])  # before any sync
        self.sync()  # what changed: the event again
        self.assertEqual(stored(), ['Trade fair'])
        with pinned('2027-01-01T10:00:00+00:00'):  # the daily read of the whole window
            self.sync()
            self.assertEqual(stored(), ['Trade fair'])
        self.state(sync_token='expired')
        self.sync()
        self.assertEqual(self.store.checkpoint('work-cal')['mode'], 'resync')
        self.sync()
        self.assertEqual(stored(), ['Trade fair'])
        with pinned('2027-03-01T10:00:00+00:00'):  # its days are read by now
            self.sync()
            self.assertEqual(stored(), ['Trade fair'])
            with self.store.connect() as db:  # one event, one version, so a review sees it once
                self.assertEqual(db.execute("SELECT count(*),max(version) FROM events WHERE kind='calendar.event'").fetchone()[:], (1, 1))

    def test_a_change_and_a_delete_show_at_once_and_undo_takes_it_off(self):
        self.sync()
        self.add()
        with self.store.connect() as db:
            ident = db.execute("SELECT id FROM events WHERE title='Trade fair'").fetchone()[0]
        self.app.calendar_write({'request_id': 'b' * 32, 'op': 'update', 'event': ident, 'title': 'Fair, day one'}, Transport(self.google))
        self.assertEqual(self.shown(live='')[0], ['Fair, day one'])
        self.app.calendar_write({'request_id': 'c' * 32, 'op': 'delete', 'event': ident}, Transport(self.google))
        self.assertEqual(self.shown(live='')[0], [])

    def test_a_todos_step_is_kept_too_and_one_on_a_calendar_not_connected_here_is_not(self):
        self.google.add('owner@example.com', event('tm1', FAR, 'Board day'))
        step = {'kind': 'calendar', 'op': 'create', 'account_id': 'work-cal'}
        self.app.sent_echo({**step, 'google_calendar': 'other@example.com'}, {'id': 'j', 'suggestion_id': 's'}, {'message_id': 'calendar:tm1'}, Transport(self.google))
        self.assertEqual(self.shown(live='')[0], [])
        self.app.sent_echo(step, {'id': 'j', 'suggestion_id': 's'}, {'message_id': 'calendar:tm1'}, Transport(self.google))
        self.assertEqual(self.shown(live='')[0], ['Board day'])

    def test_a_read_that_began_before_the_change_never_hides_it(self):
        self.sync()
        self.google.hold['owner@example.com'] = gate = threading.Event()
        with mock.patch('machine.app.calendar.PAGE_WAIT', .05):
            self.assertTrue(self.shown()[1]['reading'])
        self.add()
        gate.set()
        self.assertEqual(self.shown()[0], ['Trade fair'])


class Filled(Ahead):
    def setUp(self):
        super().setUp()
        self.google.add('owner@example.com', event('w1', FAR, 'Supplier visit'))
        self.google.add('owner@home.example', event('h1', FAR, 'School play', 18))
        self.sync()
        self.sync('home-cal')


class Looking(Filled):
    def test_a_far_day_shows_what_is_on_it_and_stores_nothing(self):
        self.assertEqual(self.shown(live=''), ([], {'done': False, 'reading': False, 'missed': [], 'read': []}))  # only looking at what is there reads nothing
        titles, ahead = self.shown()
        self.assertEqual((titles, ahead), (['Supplier visit', 'School play'], {'done': True, 'reading': False, 'missed': [], 'read': ['work-cal', 'home-cal']}))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM events').fetchone()[0], 0)
        reads = len(self.google.asked)
        self.assertEqual(self.shown(live='')[0], titles)  # from memory
        self.shown()
        self.assertEqual(len(self.google.asked), reads)
        self.assertEqual(self.shown('2027-01-05'), ([], None))  # a day that is read anyway asks nothing

    def test_one_that_fails_is_named_and_holds_up_no_other(self):
        self.google.fail.add('owner@home.example')
        self.assertEqual(self.shown(), (['Supplier visit'], {'done': False, 'reading': False, 'missed': ['Home calendar'], 'read': ['work-cal']}))
        self.google.fail.clear()
        self.assertEqual(self.shown()[1]['missed'], ['Home calendar'])  # not again within the minute by itself
        self.assertEqual(self.shown(live='again')[0], ['Supplier visit', 'School play'])

    def test_a_slow_one_keeps_nobody_waiting_and_what_was_read_stays_when_a_read_fails(self):
        gate = self.google.hold['owner@home.example'] = threading.Event()
        self.addCleanup(gate.set)
        with mock.patch('machine.app.calendar.PAGE_WAIT', .3):
            self.assertEqual(self.shown(), (['Supplier visit'], {'done': False, 'reading': True, 'missed': [], 'read': ['work-cal']}))
            with mock.patch.object(calendar_ahead, 'SLOW', 0):
                self.assertEqual(self.shown()[1]['missed'], ['Home calendar'])
        gate.set()
        self.assertEqual(self.shown()[0], ['Supplier visit', 'School play'])
        self.google.fail |= {'owner@example.com', 'owner@home.example'}
        with mock.patch.object(calendar_ahead, 'FRESH', -1):
            titles, ahead = self.shown()
        self.assertEqual((titles, len(ahead['missed'])), (['Supplier visit', 'School play'], 2))

    def test_paging_on_drops_what_an_earlier_page_waited_for(self):
        gate = self.google.hold['owner@example.com'] = self.google.hold['owner@home.example'] = threading.Event()
        before = len(self.google.asked)
        with mock.patch('machine.app.calendar.PAGE_WAIT', .02):
            for month in range(4, 13):
                self.shown(f'2027-{month:02d}-15')
        gate.set()
        self.shown('2027-12-15')
        self.assertEqual(len(self.google.asked) - before, 4)  # of each: the read under way, then the page they stopped at

    def test_the_owners_exclusions_and_a_disconnected_calendar_hold(self):
        self.store.exclusions = {'work-cal': [{'titles': ['Supplier visit']}]}
        self.assertEqual(self.shown()[0], ['School play'])
        self.app.config['accounts'] = [self.account('work-cal')]
        self.assertEqual(self.shown()[0], [])

    def test_a_stored_event_its_calendar_moved_since_shows_once_as_it_is_now(self):
        self.add()
        with self.store.connect() as db:
            ident, google_id = db.execute("SELECT id,source_id FROM events WHERE title='Trade fair'").fetchone()
        self.google.events['owner@example.com'][google_id] = event(google_id, FAR, 'Trade fair, hall 2', 14)
        self.app.__dict__.pop('_calendar_reader')
        first = {'from': f'{FAR}T00:00:00+01:00', 'to': '2027-03-22T00:00:00+01:00', 'live': '1'}
        meetings, _ = self.app.calendar_window(first, [], set())
        self.assertEqual([m['title'] for m in meetings], ['Supplier visit', 'Trade fair, hall 2', 'School play'])
        self.assertEqual(meetings[1]['id'], ident)
        del self.google.events['owner@example.com'][google_id]
        self.app.__dict__.pop('_calendar_reader')
        self.assertEqual(self.shown()[0], ['Supplier visit', 'School play'])

    def test_an_event_read_ahead_can_be_opened_changed_and_given_notes(self):
        meetings, _ = self.app.calendar_window({'from': f'{FAR}T00:00:00+01:00', 'to': '2027-03-22T00:00:00+01:00', 'live': '1'}, [{'id': 'work-cal'}], self.app.owner_emails())
        ident = meetings[0]['id']
        self.assertTrue(calendar_ahead.is_ahead(ident) and ident < 2 ** 53 and meetings[0]['edit'])
        self.assertEqual(self.app.calendar_meeting(ident, [], self.app.owner_emails())['title'], 'Supplier visit')
        self.assertEqual(self.app.meeting_notes({'event_id': ident}, True), {'event_id': ident})
        self.app.calendar_write({'request_id': 'd' * 32, 'op': 'update', 'event': ident, 'title': 'Supplier visit, Ghent'}, Transport(self.google))
        self.assertEqual(self.shown()[0], ['Supplier visit, Ghent', 'School play'])
        stored = self.app.calendar_steps_stored([{'kind': 'calendar', 'op': 'delete', 'event': str(meetings[1]['id'])}, {'kind': 'email', 'body': ''}])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT title FROM events WHERE id=?', (stored[0]['event'],)).fetchone()[0], 'School play')


class Models(Filled):
    """Chat, voice, to-dos and connected AIs asked about a day past what is read."""

    def test_chat_and_voice_know_the_day(self):
        found = self.app.talk_machine_tool('calendar', {'day': FAR})
        self.assertEqual([m['title'] for m in found['meetings']], ['Supplier visit', 'School play'])
        self.assertNotIn('not_read', found)
        self.assertEqual(self.app.talk_machine_tool('calendar', {'day': '2027-03-22'})['meetings'], [])
        day = self.app.meeting_notes({'day': FAR})
        self.assertEqual([m['title'] for m in day['meetings']], ['Supplier visit', 'School play'])
        self.assertNotIn('not_read', day)

    def test_what_could_not_be_read_is_said_never_free(self):
        self.google.fail.add('owner@home.example')
        self.assertIn('Home calendar could only be read up to 2027-01-30', self.app.talk_machine_tool('calendar', {'day': FAR})['not_read'])
        self.assertIn('never call them free', self.app.meeting_notes({'day': FAR})['not_read'])

    def test_a_todos_day_is_known_with_titles_of_its_own_side_only(self):
        with self.store.connect() as db:
            db.execute('CREATE TABLE IF NOT EXISTS share_threads(thread TEXT PRIMARY KEY,verdict TEXT,hand TEXT,hand_at TEXT,event_id INTEGER,at TEXT NOT NULL)')
        side = ('work:Example', {'work-cal'}, 'work')
        day = lambda: self.app.lookup_day(self.app.meeting_notes({'day': FAR}), side)  # noqa: E731
        self.assertEqual([m['title'] for m in day()['taken']], ['Supplier visit', 'taken (private)'])
        self.google.fail.add('owner@home.example')
        self.app.__dict__.pop('_calendar_reader')
        self.assertIn('not_known', day())

    def test_a_held_series_shows_its_time_alone(self):
        from machine.briefings import titles
        with self.store.connect() as db:
            db.execute('CREATE TABLE IF NOT EXISTS share_threads(thread TEXT PRIMARY KEY,verdict TEXT,hand TEXT,hand_at TEXT,event_id INTEGER,at TEXT NOT NULL)')
            live = [{'id': calendar_ahead.FIRST_ID + n, 'kind': 'calendar.event', 'metadata': meta} for n, meta in enumerate(({'recurring_event_id': 'r1'}, {}))]
            asked = {r['id']: 'Clinic' for r in live}
            self.assertEqual(list(titles.shown(db, asked, None, live, judged=True).values()), ['Clinic', 'Clinic'])  # a Machine whose reviews judge nothing
            db.execute("INSERT INTO share_threads(thread,verdict,at) VALUES('cal:r1','sensitive','x')")
            self.assertEqual(list(titles.shown(db, asked, None, live).values()), [None, 'Clinic'])
            self.assertEqual(list(titles.shown(db, asked, None, live, judged=True).values()), [None, None])  # never judged: a connected AI gets its time


class Sources(unittest.TestCase):
    def test_a_look_ahead_asks_no_change_marker(self):
        asked = []
        page = {'timeMin': '2027-03-01T00:00:00+00:00', 'timeMax': '2027-03-29T00:00:00+00:00'}
        caldav_calendar.page_of({**page, 'ahead': True}, lambda *a: ([], 0), lambda: asked.append(1) or 'm')
        self.assertEqual(asked, [])
        caldav_calendar.page_of(page, lambda *a: ([], 0), lambda: asked.append(1) or 'm')
        self.assertEqual(asked, [1])

    def test_a_calendar_link_changed_during_a_look_still_reaches_the_next_sync(self):
        feed = 'BEGIN:VCALENDAR\r\nBEGIN:VEVENT\r\nUID:1\r\nDTSTART:20270321T090000Z\r\nDTEND:20270321T100000Z\r\nSUMMARY:{}\r\nEND:VEVENT\r\nEND:VCALENDAR\r\n'
        said, account = {'text': feed.format('Fair')}, {'id': 'ics-test', 'credential': 'x', 'email': 'feed'}
        call = lambda **p: ics_feed.calendar_call({}, lambda *a: 'https://example.com/feed.ics', account, 'events.list', p)  # noqa: E731
        page = {'timeMin': '2027-03-01T00:00:00+00:00', 'timeMax': '2027-03-29T00:00:00+00:00'}
        ics_feed._seen.pop('ics-test', None)
        self.addCleanup(ics_feed._seen.pop, 'ics-test', None)
        with mock.patch.object(ics_feed, 'fetch', lambda link, known=None: (True, said['text'], None, None)):
            token = call(**page)['nextSyncToken']
            said['text'] = feed.format('Fair, hall 2')
            ics_feed._seen['ics-test']['at'] = time.monotonic() - 2 * ics_feed.POLL_SECONDS
            self.assertEqual(call(**page, ahead=True)['items'][0]['summary'], 'Fair, hall 2')
            with self.assertRaises(caldav_calendar.CalendarError) as changed:
                call(syncToken=token)
            self.assertEqual(changed.exception.status, 410)


if __name__ == '__main__':
    unittest.main()
