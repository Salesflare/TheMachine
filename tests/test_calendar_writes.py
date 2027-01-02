"""Owner-approved calendar changes (machine/sending/calendar_writes.py): only on the owner's own calendars and shared ones marked
writable, guests only as the owner approved them, and only after the owner saw the change and tapped it (a card's Add, or the Calendar
form). Synthetic data only: no Google call is made and no real event is created."""
import io
import json
from pathlib import Path
import tempfile
import threading
import types
import unittest
from unittest.mock import patch
from zoneinfo import ZoneInfo

import test_preparation as p
from machine.sending import calendar_writes
import machine.app.preparation as machine_app_preparation
import machine.config as machine_config
import machine.main as machine_main
import machine.sources.calendar as machine_sources_calendar
import machine.sources.connectors as machine_sources_connectors
import next_actions
from machine.people import places
from machine.store import outcomes
from machine.sources import google_api, other_calendars
from machine.sources.calendar import calendar_write_ids
from machine.sources import reading as sources
import timeutil
import urllib
import urllib.request

cw = calendar_writes

OWN = {'id': 'cal', 'email': 'owner@example.com', 'service': 'calendar', 'transport': 'gog', 'client': 'c', 'boundary': 'work:Example'}
KID = {'id': 'kid-cal', 'email': 'owner@example.com', 'service': 'calendar', 'transport': 'gog', 'client': 'c', 'boundary': 'personal:Kid',
       'calendar_id': 'kid.example@example.net', 'display_name': 'Kid’s calendar', 'writable': True}
PARTNER = {'id': 'partner-cal', 'email': 'owner@example.com', 'service': 'calendar', 'transport': 'gog', 'client': 'c',
           'boundary': 'personal:Partner', 'calendar_id': 'partner.example@example.net', 'display_name': 'Partner’s calendar'}
CONFIG = {'accounts': [OWN, KID, PARTNER], 'gog': '/bin/false', 'credentials': {}}
NEW = {'kind': 'calendar', 'op': 'create', 'calendar': 'kid-cal', 'title': 'Daycare pick-up',
       'start': '2026-10-27T16:00:00+01:00', 'end': '2026-10-27T16:30:00+01:00', 'location': 'Daycare'}


def raw(source_id, title, start, end, **extra):
    return {'id': source_id, 'summary': title, 'start': start, 'end': end, 'status': 'confirmed',
            'htmlLink': 'https://calendar.google.com/calendar/event?eid=' + source_id, **extra}


class FakeGoogle:
    """Stands in for gog: answers reads, records each write command, and never reaches Google."""

    def __init__(self, role='writer', scopes=('https://www.googleapis.com/auth/calendar',), events=None):
        self.role, self.scopes, self.events, self.writes = role, set(scopes), dict(events or {}), []
        self.answer = None

    def read(self, config, account, api, version, method, params, scope):
        assert scope == cw.READ_SCOPE
        if method == 'calendar.calendarList.get':
            return {'id': params['calendarId'], 'accessRole': self.role}
        if method == 'calendar.events.list':
            return {'items': list(self.events.values())}
        if method == 'calendar.events.get':
            if params['eventId'] not in self.events:
                raise sources.SourceError('calendar', 404)
            return self.events[params['eventId']]
        raise AssertionError(method)

    def run(self, command, **kwargs):
        method, params = command[5], json.loads(command[command.index('--params') + 1])
        payload = json.loads(Path(command[command.index('--body') + 1][1:]).read_text()) if '--body' in command else None
        self.writes.append((method, params, payload, command))
        if self.answer:
            return self.answer
        if method == 'calendar.events.insert':
            self.events[payload['id']] = {**payload, 'status': 'confirmed'}
        if method == 'calendar.events.patch' and params['eventId'] in self.events:
            self.events[params['eventId']].update(payload)
        return types.SimpleNamespace(returncode=0, stdout=json.dumps(payload or {}), stderr='')

    def transport(self):
        t = cw.CalendarTransport(CONFIG, lambda *x: 'pw', self.read, run=self.run)
        return t


def granted(google):
    return patch.object(next_actions, 'granted_scopes', lambda config, credential, account: google.scopes)


class WhichCalendars(unittest.TestCase):
    def test_own_and_marked_shared_calendars_only(self):
        self.assertEqual([c['id'] for c in cw.calendars(CONFIG)], ['cal', 'kid-cal'])
        self.assertEqual(cw.calendars(CONFIG)[1]['name'], 'Kid’s calendar')
        for account in ({**OWN, 'shared': {'fleet_name': 'Team'}}, {**OWN, 'service': 'outlook_calendar'}, {**OWN, 'transport': 'imap'},
                        {**KID, 'writable': 'yes'}, PARTNER):
            self.assertFalse(cw.writable(account), account)

    def test_its_card_offers_changes_only_on_a_sign_in_that_may_write(self):
        with tempfile.TemporaryDirectory() as folder:
            app = object.__new__(machine_main.App)
            app.config, app.store = {'accounts': [dict(OWN)]}, machine_main.Store(Path(folder) / 'events.sqlite')
            def card(answer, **fields):
                app.config['accounts'][0].update(fields)
                cw.GRANTS.clear();self.addCleanup(cw.GRANTS.clear)
                cw.may_write(app.config, None, app.config['accounts'][0], lambda *x: {answer})  # the last check
                return app.status_connectors()[0]
            can = card('https://www.googleapis.com/auth/calendar')
            self.assertEqual((can['ability_switches'], can['acts']), (['signals', 'actions'], 'calendar'))
            self.assertEqual(can['ability_labels']['actions'], 'Add and change events you approve')
            reads = card(cw.READ_SCOPE)
            self.assertEqual((reads['abilities'], reads['ability_switches'], reads['ability_labels']), (['signals'], [], {'signals': 'Read events'}))
            self.assertNotIn('acts', reads)
            self.assertEqual(card(cw.READ_SCOPE, signals=False)['ability_switches'], ['signals'])  # it can be turned on again

    def test_offered_only_on_a_sign_in_that_may_write(self):
        cw.GRANTS.clear();self.addCleanup(cw.GRANTS.clear)
        asks, t = [], [0]
        def scopes(config, credential, account):
            asks.append(account['id'])
            if account['id'] == 'cal':
                return {'https://www.googleapis.com/auth/calendar.readonly'}  # what a default sign-in grants
            return {'https://www.googleapis.com/auth/calendar'}
        allowed = lambda account: cw.may_write(CONFIG, None, account, scopes, clock=lambda: t[0])
        self.assertEqual([c['id'] for c in cw.calendars(CONFIG, allowed)], ['kid-cal'])
        cw.calendars(CONFIG, allowed);t[0] = 599;cw.calendars(CONFIG, allowed)
        self.assertEqual(asks, ['cal', 'kid-cal'], 'asked once per sign-in for ten minutes')
        t[0] = 601;cw.calendars(CONFIG, allowed);self.assertEqual(len(asks), 4)
        def down(*x):
            raise ValueError('no keyring')
        cw.GRANTS.clear()
        self.assertEqual(cw.calendars(CONFIG, lambda account: cw.may_write(CONFIG, None, account, down)), [])
        with patch.object(next_actions, 'granted_scopes', scopes):
            cw.GRANTS.clear()
            self.assertEqual([c['id'] for c in machine_sources_connectors.writable_calendars(CONFIG)], ['kid-cal'])

    def test_a_start_asks_its_calendars_at_the_same_time(self):
        cw.GRANTS.clear();self.addCleanup(cw.GRANTS.clear)
        both = threading.Barrier(2, timeout=10)  # passes only while two checks run
        def scopes(config, credential, account):
            both.wait()
            if account['id'] == 'cal':
                raise ValueError('no keyring')
            return {'https://www.googleapis.com/auth/calendar'}
        with patch.object(next_actions, 'granted_scopes', scopes):
            self.assertEqual([c['id'] for c in machine_sources_connectors.writable_calendars(CONFIG, told=True)], ['kid-cal'])
        self.assertFalse(both.broken)

    def test_a_start_is_told_a_yes_of_the_last_day_and_it_is_asked_again_beside_it(self):
        cw.GRANTS.clear();self.addCleanup(cw.GRANTS.clear)
        asks, later, t = [], [], [0]
        def scopes(config, credential, account):
            asks.append(account['id'])
            return {'https://www.googleapis.com/auth/calendar'}
        told = lambda: [c['id'] for c in cw.calendars(CONFIG, lambda account: cw.may_write(CONFIG, None, account, scopes, clock=lambda: t[0], told=True))]
        with patch.object(cw, '_later', later.append):
            self.assertEqual(told(), ['cal', 'kid-cal'])  # nothing known yet: it waits, so nothing is missing from what it is told
            t[0] = 3000
            self.assertEqual((told(), len(asks), len(later)), (['cal', 'kid-cal'], 2, 2))
            for work in later:
                work()
            t[0] = 3100
            self.assertEqual((told(), len(asks), len(later)), (['cal', 'kid-cal'], 4, 2))
            t[0] = 3000 + cw.TOLD + 1
            told()
            self.assertEqual((len(asks), len(later)), (6, 2), 'older than a day: asked first')
        cw.GRANTS.clear()
        answers = [OSError('the program failed'), {'https://www.googleapis.com/auth/calendar'}]
        def after_a_failure(config, credential, account):
            if isinstance(answer := answers.pop(0), Exception):
                raise answer
            return answer
        ask = lambda: cw.may_write(CONFIG, None, CONFIG['accounts'][0], after_a_failure, clock=lambda: t[0], told=True)
        with patch.object(cw, '_later', later.append):
            self.assertFalse(ask())
            t[0] += 120
            self.assertTrue(ask(), 'an old no is never passed on')
        cw.GRANTS.clear()
        go, under_way, got, asked = threading.Event(), threading.Event(), [], []
        self.addCleanup(go.set)
        def slow(config, credential, account):
            asked.append(1);under_way.set();go.wait(10)
            return {'https://www.googleapis.com/auth/calendar'}
        both = [threading.Thread(target=lambda: got.append(cw.may_write(CONFIG, None, CONFIG['accounts'][0], slow, told=True))) for _ in range(2)]
        both[0].start()
        self.assertTrue(under_way.wait(10))
        both[1].start();go.set()
        for one in both:
            one.join(10)
        self.assertEqual((got, asked, cw.checking()), ([True, True], [1], False), 'one check answers both')

    def test_the_calendar_page_never_checks_inside_its_ask(self):
        # 2026-11-10 speed audit: each week's ask ran gog auth list (or the Graph check) inline, 43 asks at once, and
        # again every minute after a failed check. Now the page answers from the last check; one runs in the background.
        cw.GRANTS.clear();self.addCleanup(cw.GRANTS.clear)
        asks, later, t = [], [], [0]
        def scopes(config, credential, account):
            asks.append(account['id'])
            return {'https://www.googleapis.com/auth/calendar'}
        page = lambda: [c['id'] for c in cw.calendars(CONFIG, lambda account: cw.may_write(CONFIG, None, account, scopes, clock=lambda: t[0], wait=False))]
        with patch.object(cw, '_later', later.append):
            for _ in range(43):
                self.assertEqual(page(), [], 'no answer yet: no change offered, and nothing asked inline')
            self.assertEqual(asks, [])
            self.assertEqual(len(later), 2, 'one background check per sign-in, however many asks')
            self.assertTrue(cw.checking())
            for work in later:
                work()
            self.assertFalse(cw.checking())
            self.assertEqual(sorted(asks), ['cal', 'kid-cal'])
            self.assertEqual(page(), ['cal', 'kid-cal'])
            self.assertEqual((len(asks), len(later)), (2, 2), 'the cached answer, no new check')
            t[0] = 601  # gone stale: the old answer still shows while one new check runs behind it
            self.assertEqual(page(), ['cal', 'kid-cal']);page()
            self.assertEqual((len(asks), len(later)), (2, 4))
            for work in later[2:]:
                work()
            self.assertEqual((len(asks), cw.checking()), (4, False))
        def down(*x):
            raise ValueError('no keyring')
        cw.GRANTS.clear();later.clear()
        with patch.object(cw, '_later', later.append):
            cw.calendars(CONFIG, lambda account: cw.may_write(CONFIG, None, account, down, wait=False))
            for work in later:
                work()
            self.assertEqual(cw.calendars(CONFIG, lambda account: cw.may_write(CONFIG, None, account, down, clock=lambda: 0, wait=False)), [])

    def test_the_calendar_route_answers_without_the_check(self):
        # The handler asks writable_calendars with wait=False: granted_scopes (gog, Graph) never runs in the request
        import machine.web.handler as h
        src = Path(h.__file__).read_text()
        route = src[src.index('def get_api_calendar'):src.index('def get_api_routines')]
        self.assertIn('writable_calendars(app.config, wait=False)', route)
        self.assertNotIn('writable_calendars(app.config)', route)
        cw.GRANTS.clear();self.addCleanup(cw.GRANTS.clear)
        slow = []
        with patch.object(next_actions, 'granted_scopes', lambda *x: slow.append(1) or set()), patch.object(cw, '_later', lambda work: None):
            self.assertEqual(machine_sources_connectors.writable_calendars(CONFIG, wait=False), [])
        self.assertEqual(slow, [])

    def test_a_read_only_shared_calendar_is_refused_before_anything(self):
        with self.assertRaisesRegex(ValueError, 'can’t be changed'):
            cw.validate({**NEW, 'calendar': 'partner-cal'}, CONFIG)
        with self.assertRaisesRegex(ValueError, 'can’t be changed'):
            cw.validate({**NEW, 'calendar': 'nope'}, CONFIG)
        # A run is told "id (name)" and may give the second: the same connected calendar, with nothing asked of Google
        config = {'accounts': [{**OWN, 'email': 'robin@example.com'}, KID, PARTNER], 'gog': '/bin/false', 'credentials': {}}
        read = lambda *a, **k: self.fail('Google was asked')
        for words, there in (('Robin@example.com', 'cal'), ('kid.example@example.net', 'kid-cal'), ('Kid’s calendar', 'kid-cal')):
            action = {**NEW, 'calendar': words}
            self.assertEqual(cw.validate(action, config, other_calendars.for_writes(config, action, read=read))['account_id'], there)
        with self.assertRaisesRegex(ValueError, 'marked writable'):  # still never one that may not be changed
            cw.validate({**NEW, 'calendar': 'Partner’s calendar'}, config)
        twice = {**config, 'accounts': [*config['accounts'], {**KID, 'id': 'kid-2'}]}
        self.assertEqual(cw.by_name(twice, 'Kid’s calendar'), 'Kid’s calendar')  # two of that name: never a guess


class Validate(unittest.TestCase):
    def test_a_new_event_shows_what_where_and_when(self):
        action = cw.validate(NEW, CONFIG)
        self.assertEqual((action['account_id'], action['calendar_name'], action['when']), ('kid-cal', 'Kid’s calendar', 'Tue, Oct 27, 2026, 16:00 to 16:30'))
        self.assertEqual(cw.preview(action), 'Add to Kid’s calendar\nDaycare pick-up\nTue, Oct 27, 2026, 16:00 to 16:30\nWhere: Daycare')
        self.assertEqual(cw.label(action), 'Add to calendar')
        self.assertEqual(cw.done(action), 'Added to Kid’s calendar: Daycare pick-up')

    def test_never_guests_and_sane_times(self):
        for bad, why in (({'attendees': ['a@b.example']}, 'own calendar'), ({'start': '2026-10-27T16:00:00'}, 'offset'),
                         ({'end': '2026-10-27T15:00:00+01:00'}, 'ends after'), ({'title': ' '}, 'needs a title'),
                         ({'op': 'move'}, 'op is'), ({'all_day': 'yes'}, 'true or false')):
            with self.assertRaisesRegex(ValueError, why):
                cw.validate({**NEW, **bad}, CONFIG)

    def test_an_all_day_event_takes_its_last_day(self):
        action = cw.validate({**NEW, 'all_day': True, 'start': '2026-10-27', 'end': '2026-10-28'}, CONFIG)
        self.assertEqual(action['when'], 'Tue, Oct 27, 2026 to Wed, Oct 28, 2026')
        body = cw.body(action, 'tap')
        self.assertEqual((body['start'], body['end']), ({'date': '2026-10-27'}, {'date': '2026-10-29'}))  # Google's end is the day after
        self.assertEqual(cw.validate({**NEW, 'all_day': True, 'start': '2026-10-27', 'end': None}, CONFIG)['when'], 'Tue, Oct 27, 2026, all day')

    def test_a_new_event_has_a_stable_id_and_no_guests(self):
        body = cw.body(cw.validate(NEW, CONFIG), 'job-1')
        self.assertEqual(body['id'], cw.event_id('job-1'))
        self.assertRegex(body['id'], r'^[a-v0-9]{5,1024}$')
        self.assertNotIn('attendees', body)
        self.assertNotEqual(cw.event_id('job-1'), cw.event_id('job-2'))

    def test_an_update_sends_only_what_changes(self):
        events = {7: {'account_id': 'kid-cal', 'source_id': 'g7', 'title': 'Swimming', 'start': '2026-10-28T10:00:00+01:00',
                      'end': '2026-10-28T11:00:00+01:00', 'all_day': False, 'guests': 0}}
        action = cw.validate({'kind': 'calendar', 'op': 'update', 'event': 7, 'title': 'Swimming lesson'}, CONFIG, events)
        self.assertEqual(cw.body(action), {'summary': 'Swimming lesson'})
        self.assertEqual(action['when'], 'Wed, Oct 28, 2026, 10:00 to 11:00')
        moved = cw.validate({'kind': 'calendar', 'op': 'update', 'event': 7, 'start': '2026-10-28T11:00:00+01:00', 'end': '2026-10-28T12:00:00+01:00'}, CONFIG, events)
        self.assertEqual(set(cw.body(moved)), {'start', 'end'})
        self.assertIn('Was: Swimming, Wed, Oct 28, 2026, 10:00 to 11:00', cw.preview(moved))
        gone = cw.validate({'kind': 'calendar', 'op': 'delete', 'event': 7}, CONFIG, events)
        self.assertEqual(cw.validate({'kind': 'calendar', 'op': 'delete', 'event': '7'}, CONFIG, events), gone)  # the number as text
        self.assertEqual(calendar_write_ids({'kind': 'calendar', 'op': 'delete', 'event': '7'}), [7])
        self.assertEqual((gone['title'], cw.label(gone)), ('Swimming', 'Delete event'))
        with self.assertRaisesRegex(ValueError, 'only names the event'):
            cw.validate({'kind': 'calendar', 'op': 'delete', 'event': 7, 'title': 'x'}, CONFIG, events)

    def test_never_an_event_with_guests_or_on_a_read_only_calendar(self):
        events = {8: {'account_id': 'cal', 'source_id': 'g8', 'title': 'Team call', 'start': '2026-10-28T10:00:00+01:00',
                      'end': '2026-10-28T11:00:00+01:00', 'all_day': False, 'guests': 3},
                  9: {'account_id': 'partner-cal', 'source_id': 'g9', 'title': 'Theirs', 'start': '2026-10-28T10:00:00+01:00',
                      'end': '2026-10-28T11:00:00+01:00', 'all_day': False, 'guests': 0}}
        with self.assertRaisesRegex(ValueError, 'has guests'):
            cw.validate({'kind': 'calendar', 'op': 'delete', 'event': 8}, CONFIG, events)
        with self.assertRaisesRegex(ValueError, 'can’t be changed'):
            cw.validate({'kind': 'calendar', 'op': 'delete', 'event': 9}, CONFIG, events)
        with self.assertRaisesRegex(ValueError, 'event is the id'):
            cw.validate({'kind': 'calendar', 'op': 'delete', 'event': 99}, CONFIG, events)


class Revise(unittest.TestCase):
    """The owner's edit of a prepared change (calendar_writes.revise)."""
    EVENT = {7: {'account_id': 'cal', 'source_id': 'walk', 'title': 'Walk', 'start': '2026-10-28T10:00:00+01:00', 'end': '2026-10-28T11:00:00+01:00', 'all_day': False, 'guests': 0, 'organized': True}}

    def setUp(self):
        self.enterContext(patch.object(timeutil, 'LOCAL_TZ', ZoneInfo('Europe/Brussels')))

    def test_only_what_they_changed_changes(self):
        action = cw.validate({**NEW, 'notes': 'Bring boots'}, CONFIG)
        self.assertEqual(cw.revise(action, {}, CONFIG), action)
        self.assertEqual(cw.revise(action, {'location': ''}, CONFIG), {**action, 'location': ''})
        other = cw.revise(action, {'calendar': 'cal'}, CONFIG)
        self.assertEqual((other['account_id'], other['notes'], other['start']), ('cal', 'Bring boots', action['start']))
        day = cw.revise(action, {'all_day': True, 'start': '2026-10-29', 'end': ''}, CONFIG)
        self.assertEqual((day['start'], day['end'], day['all_day']), ('2026-10-29', '2026-10-29', True))

    def test_the_clock_is_the_owners_also_when_summer_time_ends(self):
        action = cw.validate(NEW, CONFIG)
        at = lambda start: cw.revise(action, {'start': start, 'end': ''}, CONFIG)  # noqa: E731
        self.assertEqual((at('2026-10-24T09:00')['start'], at('2026-10-25T09:00')['end']), ('2026-10-24T09:00:00+02:00', '2026-10-25T10:00:00+01:00'))

    def test_refused(self):
        action = cw.validate(NEW, CONFIG)
        for edit in ({'calendar': 'partner-cal'}, {'title': ''}, {'start': 'soon'}, {'start': '2026-10-27T18:00', 'end': '2026-10-27T17:00'}, {'account_id': 'cal'}, {'guests': ['x@example.org']}):
            with self.subTest(edit=edit), self.assertRaises(ValueError):
                cw.revise(action, edit, CONFIG)
        with self.assertRaises(ValueError):
            cw.revise(cw.validate({'kind': 'calendar', 'op': 'delete', 'event': 7}, CONFIG, self.EVENT), {'title': 'Other'}, CONFIG)

    def test_guests_can_only_leave(self):
        names = {('guests',): {'sam@example.org': 'Sam', 'kim@example.org': ''}}
        action = cw.validate({**NEW, 'calendar': 'cal', 'guests': ['sam@example.org', 'kim@example.org']}, CONFIG, names)
        one = cw.revise(action, {'guests': ['sam@example.org']}, CONFIG)
        self.assertEqual((one['guests'], cw.label(one)), (['sam@example.org'], 'Add and invite Sam'))
        for name, who in (('Maximiliana-Josephine Vale', 'Maximiliana-Jos…'), ('', '1')):  # cut off when long; nobody's name known: how many
            self.assertEqual(cw.label({**one, 'guest_names': {'sam@example.org': name}}), 'Add and invite ' + who)
        self.assertNotIn('guests', cw.revise(action, {'guests': []}, CONFIG))
        self.assertEqual(cw.revise(action, {'title': 'Tea'}, CONFIG)['guests'], action['guests'])
        with self.assertRaises(ValueError):
            cw.revise(action, {'guests': ['sam@example.org', 'new@example.org']}, CONFIG)
        with self.assertRaises(ValueError):  # invites go from their own calendar only
            cw.revise(action, {'calendar': 'kid-cal'}, CONFIG)

    def test_a_change_of_an_event_stays_one_of_that_event(self):
        action = cw.validate({'kind': 'calendar', 'op': 'update', 'event': 7, 'start': '2026-10-28T12:00:00+01:00', 'end': '2026-10-28T13:00:00+01:00'}, CONFIG, self.EVENT)
        later = cw.revise(action, {'start': '2026-10-28T14:00', 'end': '2026-10-28T15:00'}, CONFIG)
        self.assertEqual((later['event_id'], later['was'], later['changed'], later['start']), ('walk', action['was'], ['all_day', 'end', 'start'], '2026-10-28T14:00:00+01:00'))
        named = cw.revise(action, {'title': 'Long walk'}, CONFIG)
        self.assertEqual((named['title'], named['start'], named['changed']), ('Long walk', action['start'], ['all_day', 'end', 'start', 'title']))
        with self.assertRaises(ValueError):
            cw.revise(action, {'calendar': 'kid-cal'}, CONFIG)

    def test_one_on_a_calendar_that_is_not_connected(self):
        there = {'account_id': 'cal', 'google_calendar': 'club@example.net', 'calendar_name': 'Club'}
        action = cw.validate({**NEW, 'calendar': 'club@example.net'}, CONFIG, {('calendar', 'club@example.net'): there})
        self.assertEqual(cw.revise(action, {'title': 'Match'}, CONFIG), {**action, 'title': 'Match'})
        event = {**there, **self.EVENT[7], 'seen': 's1'}
        change = cw.validate({'kind': 'calendar', 'op': 'update', 'calendar': 'club@example.net', 'event': 'walk', 'title': 'Match'}, CONFIG,
                             {('calendar', 'club@example.net'): there, ('event', 'club@example.net', 'walk'): event})
        self.assertEqual(cw.revise(change, {'title': 'Final'}, CONFIG), {**change, 'title': 'Final'})


class Transport(unittest.TestCase):
    def test_reconciliation_checks_every_changed_field_without_repeating_the_write(self):
        events = {7: {'account_id': 'kid-cal', 'source_id': 'g7', 'title': 'Swimming',
                      'start': '2026-10-28T10:00:00+01:00', 'end': '2026-10-28T11:00:00+01:00',
                      'all_day': False, 'guests': 0}}
        action = cw.validate({'kind': 'calendar', 'op': 'update', 'event': 7,
                              'start': '2026-10-28T11:00:00+01:00', 'end': '2026-10-28T12:00:00+01:00',
                              'location': 'Pool', 'notes': ''}, CONFIG, events)
        expected = cw.body(action)
        saved = {**expected, 'summary': 'Swimming', 'status': 'confirmed'}
        google = FakeGoogle(events={'g7': saved})
        t = google.transport()
        for field, wrong in [('start', {'dateTime': events[7]['start']}),
                             ('end', {'dateTime': events[7]['end']}), ('location', 'Old pool'),
                             ('description', 'Old note')]:
            with self.subTest(field=field):
                google.events['g7'] = {**saved, field: wrong}
                self.assertEqual(t.reconcile(action, {'id': 'j'}), {})
        google.events['g7'] = {**saved, 'start': {'dateTime': '2026-10-28T10:00:00Z'},
                               'end': {'dateTime': '2026-10-28T11:00:00Z'}}
        self.assertEqual(t.reconcile(action, {'id': 'j'}), {'message_id': 'calendar:g7'})
        self.assertEqual(google.writes, [])

    def test_reconciliation_checks_all_day_exclusive_end_and_create_contents(self):
        action = cw.validate({**NEW, 'all_day': True, 'start': '2026-10-27', 'end': '2026-10-28'}, CONFIG)
        expected = cw.body(action, 'j')
        google = FakeGoogle(events={cw.event_id('j'): {**expected, 'end': {'date': '2026-10-28'}}})
        self.assertEqual(google.transport().reconcile(action, {'id': 'j'}), {})
        google.events[cw.event_id('j')] = {**expected, 'summary': 'Different event'}
        self.assertEqual(google.transport().reconcile(action, {'id': 'j'}), {})
        google.events[cw.event_id('j')] = expected
        self.assertEqual(google.transport().reconcile(action, {'id': 'j'}), {'message_id': 'calendar:' + cw.event_id('j')})

    def test_checks_permission_and_the_share_before_writing(self):
        action = cw.validate(NEW, CONFIG)
        read_only = FakeGoogle(scopes=('https://www.googleapis.com/auth/calendar.readonly',))
        with granted(read_only), self.assertRaisesRegex(ValueError, 'can only read calendars'):
            read_only.transport().preflight(action)
        viewer = FakeGoogle(role='reader')
        with granted(viewer), self.assertRaisesRegex(ValueError, 'Make changes to events'):
            viewer.transport().preflight(action)
        self.assertEqual(read_only.writes + viewer.writes, [])

    def test_one_insert_on_the_pinned_calendar_with_no_updates_to_anyone(self):
        google = FakeGoogle()
        action = cw.validate(NEW, CONFIG)
        with granted(google):
            google.transport().preflight(action)
            result = google.transport().send(action, {'id': 'job-1'})
        self.assertEqual(result, {'message_id': 'calendar:' + cw.event_id('job-1')})
        [(method, params, payload, command)] = google.writes
        self.assertEqual((method, params), ('calendar.events.insert', {'calendarId': 'kid.example@example.net', 'sendUpdates': 'none'}))
        self.assertIn('--allow-write', command)
        self.assertEqual(payload['summary'], 'Daycare pick-up')
        # A retried tap is the same event: Google says it exists, and that counts as done
        google.answer = types.SimpleNamespace(returncode=1, stdout=json.dumps({'error': {'message': '{"code": 409}'}}), stderr='')
        self.assertEqual(google.transport().send(action, {'id': 'job-1'}), result)

    def test_refusals_and_unknown_outcomes(self):
        google = FakeGoogle()
        action = cw.validate(NEW, CONFIG)
        google.answer = types.SimpleNamespace(returncode=1, stdout=json.dumps({'error': {'message': '{"code": 403}'}}), stderr='')
        self.assertEqual(google.transport().send(action, {'id': 'j'}), {'rejected': 403})
        google.answer = types.SimpleNamespace(returncode=1, stdout='', stderr='timeout')
        self.assertEqual(google.transport().send(action, {'id': 'j'}), {})
        self.assertEqual(google.transport().reconcile(action, {'id': 'j'}), {})  # not there: still unknown, never written again
        google.events[cw.event_id('j')] = {**cw.body(action, 'j'), 'status': 'confirmed'}
        self.assertEqual(google.transport().reconcile(action, {'id': 'j'}), {'message_id': 'calendar:' + cw.event_id('j')})

    def test_a_delete_takes_only_the_event_the_owner_was_shown(self):
        shown = {'account_id': 'kid-cal', 'source_id': 'g7', 'title': 'Check-in', 'start': '2026-10-27T10:00:00+01:00', 'end': '2026-10-27T10:30:00+01:00', 'all_day': False, 'guests': 0}
        at = lambda day, hour, zone='+01:00': {'dateTime': f'2026-10-{day}T{hour}:00:00{zone}'}  # noqa: E731
        kept = {**raw('g7', 'Check-in', at(27, 10), {'dateTime': '2026-10-27T10:30:00+01:00'})}
        action = cw.validate({'kind': 'calendar', 'op': 'delete', 'event': 7}, CONFIG, {7: shown})
        old = {**action, 'was': {k: v for k, v in action['was'].items() if k in ('title', 'when')}}   # prepared before its start was kept
        for now, same in ((kept, True), ({**kept, 'start': at(27, '09', 'Z')}, True), ({**kept, 'summary': 'Board review'}, False), ({**kept, 'start': at(28, 10), 'end': at(28, 11)}, False),
                          ({**kept, 'start': {'date': '2026-10-27'}, 'end': {'date': '2026-10-28'}}, False)):
            for step in (action, old):
                if step is old and now['start'].get('dateTime', '').endswith('Z'):
                    continue
                with self.subTest(now=now, old=step is old):
                    google = FakeGoogle(events={'g7': now})
                    with granted(google):
                        if same:
                            google.transport().preflight(step)
                        else:
                            with self.assertRaisesRegex(ValueError, 'changed since you were shown this. Nothing was changed'):
                                google.transport().preflight(step)

    def test_a_delete_of_an_event_that_is_already_gone_is_done(self):
        events = {7: {'account_id': 'kid-cal', 'source_id': 'g7', 'title': 'Swimming', 'start': '2026-10-28', 'end': '2026-10-28', 'all_day': True, 'guests': 0}}
        action = cw.validate({'kind': 'calendar', 'op': 'delete', 'event': 7}, CONFIG, events)
        google = FakeGoogle()
        with granted(google), self.assertRaisesRegex(ValueError, 'no longer on the calendar'):
            google.transport().preflight(action)
        self.assertEqual(google.transport().reconcile(action, {'id': 'j'}), {'message_id': 'calendar:g7'})
        google.events['g7'] = {'status': 'confirmed', 'attendees': [{'email': 'x@example.net'}]}
        with granted(google), self.assertRaisesRegex(ValueError, 'has guests now'):
            google.transport().preflight(action)


class Store(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        self.store.commit_page('kid-cal', {}, [
            machine_sources_calendar.calendar_event(KID, raw('swim', 'Swimming', {'dateTime': '2026-10-28T10:00:00+01:00'}, {'dateTime': '2026-10-28T11:00:00+01:00'},
                                      organizer={'email': 'kid.example@example.net', 'self': True}), 'Europe/Brussels'),
            machine_sources_calendar.calendar_event(KID, raw('party', 'Party', {'date': '2026-10-29'}, {'date': '2026-10-30'},
                                      attendees=[{'email': 'other@example.org'}]), 'Europe/Brussels')])
        self.store.commit_page('partner-cal', {}, [machine_sources_calendar.calendar_event(PARTNER, raw('away', 'Away', {'dateTime': '2026-10-28T09:00:00+01:00'},
                                                                                 {'dateTime': '2026-10-28T12:00:00+01:00'}), 'Europe/Brussels')])
        self.window = ('2026-10-26T00:00:00Z', '2026-11-01T00:00:00Z')

    def test_only_meetings_without_guests_on_a_writable_calendar_can_be_changed(self):
        rows = {r['title']: r for r in self.store.calendar(['kid-cal', 'partner-cal'], *self.window, {'owner@example.com'}, {'kid-cal', 'cal'})}
        self.assertEqual(rows['Swimming']['edit'], {'start': '2026-10-28T10:00:00+01:00', 'end': '2026-10-28T11:00:00+01:00', 'all_day': False})
        self.assertNotIn('edit', rows['Party'])
        self.assertNotIn('edit', rows['Away'])
        with self.store.connect() as db:
            ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
            found = machine_sources_calendar.calendar_write_events(db, [ids['swim'], ids['party'], 'x'], {'owner@example.com'})
        self.assertEqual(found[ids['swim']]['guests'], 0)
        self.assertEqual((found[ids['party']]['start'], found[ids['party']]['end'], found[ids['party']]['guests']), ('2026-10-29', '2026-10-29', 1))

    def test_an_event_with_a_place_and_its_own_zone_is_known_as_one(self):
        at = lambda zone: {'dateTime': '2026-10-28T10:00:00+01:00', **({'timeZone': zone} if zone else {})}  # noqa: E731
        with patch.object(timeutil, 'LOCAL_TZ', ZoneInfo('Europe/Brussels')):
            for zone, place, away in (('America/New_York', 'Pier 4', True), ('America/New_York', '', False), ('Europe/Amsterdam', 'Dam', False), ('UTC', 'Room 2', False), ('', 'Room 2', False)):
                with self.subTest(zone=zone, place=place):
                    self.store.commit_page('kid-cal', {}, [machine_sources_calendar.calendar_event(KID, raw('swim', 'Swimming', at(zone), {'dateTime': '2026-10-28T11:00:00+01:00'}, location=place), 'Europe/Brussels')])
                    with self.store.connect() as db:
                        event = db.execute("SELECT id FROM events WHERE source_id='swim'").fetchone()['id']
                        found = machine_sources_calendar.calendar_write_events(db, [event])
                    change = cw.validate({'kind': 'calendar', 'op': 'update', 'event': event, 'title': 'Swim'}, CONFIG, found)
                    self.assertEqual(cw.away(change), away)
        with patch.object(timeutil, 'LOCAL_TZ', ZoneInfo('Europe/Brussels')):
            self.assertFalse(cw.away(cw.validate(NEW, CONFIG)))
            self.assertTrue(cw.away(cw.validate({**NEW, 'start': '2026-10-27T16:00:00-04:00', 'end': '2026-10-27T16:30:00-04:00'}, CONFIG)))

    def test_marked_with_the_name_its_config_gives(self):
        self.assertEqual(machine_sources_calendar.calendar_account_owner(KID), 'Kid')
        self.assertEqual(machine_sources_calendar.calendar_account_owner({'display_name': "Sam's calendar"}), 'Sam')
        self.assertEqual(machine_sources_calendar.calendar_account_owner({'display_name': 'Family', 'calendar_owner': 'Robin'}), 'Robin')
        self.assertIsNone(machine_sources_calendar.calendar_account_owner({'display_name': 'Family'}))
        rows = self.store.calendar(['kid-cal', 'partner-cal'], *self.window, {'owner@example.com'}, (), {'kid-cal': 'Kid'})
        self.assertEqual({r['title']: r['shared'] for r in rows}, {'Swimming': 'Kid', 'Party': 'Kid', 'Away': 'Partner'})


class CalendarForm(unittest.TestCase):
    """The Calendar's New event and edit form: the owner's tap in the dashboard, run once."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        self.app = object.__new__(machine_main.App);self.app.store, self.app.config = self.store, CONFIG
        self.google = FakeGoogle()
        self.synced = []
        self.app.sync_soon = self.synced.append

    def write(self, args, owner=True):
        with granted(self.google):
            return self.app.action('calendar_write', args, owner_dashboard=owner) if owner else self.app.action('calendar_write', args)

    def test_only_from_the_owners_dashboard(self):
        with self.assertRaisesRegex(ValueError, 'your tap in the dashboard'):
            self.write({'request_id': 'a' * 32, **NEW}, owner=False)
        self.assertEqual(self.google.writes, [])

    def test_one_tap_one_event(self):
        t = self.google.transport()
        with patch.object(cw, 'CalendarTransport', lambda *x: t):
            first = self.write({'request_id': 'b' * 32, **NEW, 'source': 'dashboard'})
            again = self.write({'request_id': 'b' * 32, **NEW})
        self.assertEqual((first['status'], first['calendar'], again), ('done', 'Kid’s calendar', {'status': 'done', 'duplicate': True}))
        self.assertEqual(len(self.google.writes), 1)
        self.assertEqual(self.synced, ['kid-cal'])

    def test_a_view_only_calendar_is_never_written(self):
        t = self.google.transport()
        with patch.object(cw, 'CalendarTransport', lambda *x: t), self.assertRaises(ValueError):
            self.write({'request_id': 'c' * 32, **NEW, 'calendar': 'partner-cal'})
        self.assertEqual(self.google.writes, [])


class CardChange(unittest.TestCase):
    """A card offers the change; nothing happens until the owner confirms it, then exactly that change runs once."""
    setUp = p.Preparation.setUp
    job = p.Preparation.job
    accept = p.Preparation.accept

    def test_a_change_google_never_answered_can_be_tried_again(self):
        self.app.config = CONFIG
        self.accept();self.app.preparation_step(lambda r: {'status': 'admitted'})
        self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': self.job()['job_id'], 'body': 'Ready to add it.',
                                    'next_actions': [{**NEW, 'label': 'Add to calendar'}], 'outcome': 'needs_you', 'needs': 'Add it'})
        with self.store.connect() as db:
            db.execute("UPDATE preparation_runs SET status='ok',finished_at=?", (timeutil.now(),))
            action = next_actions.actions(db.execute('SELECT next_action FROM suggestions').fetchone()[0])[0]
        tap = lambda key: self.app.action('confirm_action', {'suggestion_id': self.sid, 'revision': action['revision'], 'approval_id': key}, owner_dashboard=True)
        google = FakeGoogle()
        google.answer = types.SimpleNamespace(returncode=1, stdout='', stderr='timeout')
        transport = next_actions.ActionTransport(None, None, calendar=google.transport())
        with granted(google):
            tap('tap')
            self.assertEqual(self.app.action_step(transport), 'uncertain')
            with self.store.connect() as db:
                db.execute("UPDATE action_jobs SET updated_at='2026-01-01T00:00:00+00:00'")  # looked for long enough, without a trace
            state = self.store.snapshot([])['suggestions'][0]['next_actions'][0]['state']
            self.assertEqual((state['retry_ok'], state['error']), (True, 'I found no sign of that change in the calendar. Try again.'))
            google.answer = None
            tap('second')
            self.assertEqual(self.app.action_step(transport), 'sent')
        self.assertEqual(len({w[2]['id'] for w in google.writes}), 1)  # the same event, so never two

    def test_offered_then_made_on_the_owners_confirm(self):
        self.app.config = CONFIG
        self.accept();self.app.preparation_step(lambda r: {'status': 'admitted'})
        self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': self.job()['job_id'], 'body': 'Ready to add it.',
                                    'next_actions': [{**NEW, 'label': 'Add to calendar'}], 'outcome': 'needs_you', 'needs': 'Add it'})
        with self.store.connect() as db:
            db.execute("UPDATE preparation_runs SET status='ok',finished_at=?", (timeutil.now(),))
            action = next_actions.actions(db.execute('SELECT next_action FROM suggestions').fetchone()[0])[0]
        self.assertEqual((action['kind'], action['account_id'], next_actions.label(action)), ('calendar', 'kid-cal', 'Add to calendar'))
        google = FakeGoogle()
        transport = next_actions.ActionTransport(None, None, calendar=google.transport())
        with granted(google):
            self.assertIsNone(self.app.action_step(transport))  # nothing approved yet: nothing runs
            self.assertEqual(google.writes, [])
            self.app.action('confirm_action', {'suggestion_id': self.sid, 'revision': action['revision'], 'approval_id': 'tap'}, owner_dashboard=True)
            self.assertEqual(self.app.action_step(transport), 'sent')
            self.assertIsNone(self.app.action_step(transport))
        self.assertEqual(len(google.writes), 1)
        with self.store.connect() as db:
            status, note = db.execute("SELECT s.status,d.feedback FROM suggestions s JOIN decisions d ON d.suggestion_id=s.id AND d.choice='complete'").fetchone()
        self.assertEqual((status, note), ('completed', 'Added to Kid’s calendar: Daycare pick-up'))

    def test_an_event_that_is_the_to_dos_result_closes_it_and_a_step_toward_it_waits(self):
        for step, edit, status in (({'done_when_met': True}, None, 'completed'), ({'done_when_met': True}, {'title': 'Pick-up'}, 'completed'), ({}, None, 'prepared')):
            with self.subTest(step=step, edit=edit):
                self.setUp()
                with self.store.connect() as db:
                    outcomes.set_done_when(db, self.sid, 'The pick-up is in the calendar', 'review')
                self.app.config = self.store.config = CONFIG
                self.accept();self.app.preparation_step(lambda r: {'status': 'admitted'})
                self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': self.job()['job_id'], 'body': 'Ready to add it.',
                                            'next_actions': [{**NEW, 'label': 'Add to calendar', **step}], 'outcome': 'needs_you', 'needs': 'Add it'})
                ready = lambda: self.store.snapshot([])['suggestions'][0]['next_actions'][0]['revision']  # noqa: E731
                with self.store.connect() as db:
                    db.execute("UPDATE preparation_runs SET status='ok',finished_at=?", (timeutil.now(),))
                if edit:
                    self.app.action('revise_draft', {'suggestion_id': self.sid, 'revision': ready(), 'event': edit}, owner_dashboard=True)
                google = FakeGoogle()
                with granted(google):
                    self.app.action('confirm_action', {'suggestion_id': self.sid, 'revision': ready(), 'approval_id': 'tap'}, owner_dashboard=True)
                    self.assertEqual(self.app.action_step(next_actions.ActionTransport(None, None, calendar=google.transport())), 'sent')
                with self.store.connect() as db:
                    self.assertEqual(db.execute('SELECT status FROM suggestions').fetchone()[0], status)

    def edited(self, step, event, seen=None, between=None):
        """The step saved and edited on its to-do: (its first revision, what the edit saved)."""
        self.app.config = self.store.config = CONFIG
        self.accept();self.app.preparation_step(lambda r: {'status': 'admitted'})
        self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': self.job()['job_id'], 'body': 'Ready to add it.',
                                    'next_actions': [step], 'outcome': 'needs_you', 'needs': 'Add it'})
        with self.store.connect() as db:
            db.execute("UPDATE preparation_runs SET status='ok',finished_at=?", (timeutil.now(),))
            old = next_actions.actions(db.execute('SELECT next_action FROM suggestions').fetchone()[0])[0]['revision']
        if between:
            between(old)
        return old, self.app.action('revise_draft', {'suggestion_id': self.sid, 'revision': old, 'event': event}, owner_dashboard=True)

    def test_what_is_added_is_the_edited_one_and_only_once(self):
        with patch.object(timeutil, 'LOCAL_TZ', ZoneInfo('Europe/Brussels')):
            old, saved = self.edited({**NEW, 'all_day': True, 'start': '2026-12-31', 'end': '2026-12-31'}, {'start': '2026-12-31T13:00', 'end': '', 'all_day': False, 'title': ' Walk  by the river '})
        self.assertEqual((saved['action']['start'], saved['action']['end'], saved['action']['title']), ('2026-12-31T13:00:00+01:00', '2026-12-31T14:00:00+01:00', 'Walk by the river'))
        google = FakeGoogle()
        transport = next_actions.ActionTransport(None, None, calendar=google.transport())
        confirm = lambda revision, key: self.app.action('confirm_action', {'suggestion_id': self.sid, 'revision': revision, 'approval_id': key}, owner_dashboard=True)  # noqa: E731
        with granted(google):
            with self.assertRaisesRegex(ValueError, 'changed or is no longer ready'):  # a tab that still shows the old one
                confirm(old, 'stale')
            with self.assertRaisesRegex(ValueError, 'changed or is no longer ready'):
                self.app.action('revise_draft', {'suggestion_id': self.sid, 'revision': old, 'event': {'title': 'Other'}}, owner_dashboard=True)
            confirm(saved['revision'], 'tap');confirm(saved['revision'], 'again')
            self.assertEqual(self.app.action_step(transport), 'sent')
            self.assertIsNone(self.app.action_step(transport))
        self.assertEqual([(w[2]['summary'], w[2]['start']['dateTime']) for w in google.writes], [('Walk by the river', '2026-12-31T13:00:00+01:00')])
        with self.store.connect() as db:
            edit = db.execute('SELECT kind,source,before_body,after_body FROM draft_edits').fetchone()
        self.assertEqual(edit[:2], ('calendar', 'dashboard'))
        self.assertNotEqual(edit[2], edit[3])
        self.assertEqual(self.store.draft_edits_text(), '')  # an event teaches nothing about how they write

    def test_one_that_may_be_there_already_is_never_edited_into_a_second(self):
        def unsure(revision):
            google = FakeGoogle()
            google.answer = types.SimpleNamespace(returncode=1, stdout='', stderr='timeout')
            with granted(google):
                self.app.action('confirm_action', {'suggestion_id': self.sid, 'revision': revision, 'approval_id': 'tap'}, owner_dashboard=True)
                self.assertEqual(self.app.action_step(next_actions.ActionTransport(None, None, calendar=google.transport())), 'uncertain')
            with self.store.connect() as db:
                db.execute("UPDATE action_jobs SET updated_at='2026-01-01T00:00:00+00:00'")
        with self.assertRaisesRegex(ValueError, 'may be in your calendar already'):
            self.edited(NEW, {'title': 'Other'}, between=unsure)

    def test_only_the_dashboard_edits_it(self):
        with self.assertRaisesRegex(ValueError, 'edited in the dashboard'):
            self.app.action('revise_draft', {'suggestion_id': self.sid, 'revision': 'x', 'event': {'title': 'Other'}})

    def test_the_prompt_names_the_calendars_and_still_fits(self):
        cw.GRANTS.clear();self.addCleanup(cw.GRANTS.clear)
        self.enterContext(granted(FakeGoogle()))
        self.accept()
        job = dict(self.job(), next_step='x' * 2000)
        limit = int(__import__('re').search(r'message\)\.length>(\d+)', (machine_config.ROOT / 'helpers' / 'preparation-run.mjs').read_text())[1])
        prompt = machine_app_preparation.preparation_prompt(job, '- ' + 'f' * 3000 + '\n…', config=CONFIG)
        self.assertIn('Calendars you can change: cal (owner@example.com), kid-cal (Kid’s calendar)', prompt)
        self.assertNotIn('partner-cal', prompt)
        self.assertLess(len(prompt), limit - 1000)
        self.assertNotIn('Calendars you can change', machine_app_preparation.preparation_prompt(job, '', config={'accounts': [PARTNER]}))


class Invites(unittest.TestCase):
    """Guests only from the Calendar form, only on the owner's own calendar, listed in what they approve. Google sends
    the invitations on that tap (sendUpdates all); every other write tells nobody. FakeGoogle: no invite is sent."""
    OWN_NEW = {**NEW, 'calendar': 'cal', 'guests': ['Sam@Example.org', 'sam@example.org', 'kim@example.net', 'owner@example.com']}

    def test_a_card_invites_only_who_was_checked(self):
        with self.assertRaisesRegex(ValueError, 'was not checked'):
            cw.validate(self.OWN_NEW, CONFIG)
        with self.assertRaisesRegex(ValueError, 'kim@example.net was not checked'):
            cw.validate(self.OWN_NEW, CONFIG, {('guests',): {'sam@example.org': 'Sam Lee'}})
        action = cw.validate(self.OWN_NEW, CONFIG, {('guests',): {'sam@example.org': 'Sam Lee', 'kim@example.net': ''}})
        self.assertEqual(cw.label(action), 'Add and invite 2')
        self.assertTrue(cw.preview(action).endswith('Invites: Sam Lee <sam@example.org>, kim@example.net\nEach of them gets an invitation by email.'))
        with self.assertRaisesRegex(ValueError, 'your own calendar only'):
            cw.validate({**self.OWN_NEW, 'calendar': 'kid-cal'}, CONFIG, {('guests',): {'sam@example.org': '', 'kim@example.net': ''}})

    def test_the_form_invites_from_the_owners_own_calendar_only(self):
        action = cw.validate(self.OWN_NEW, CONFIG, invite=True)
        self.assertEqual(action['guests'], ['sam@example.org', 'kim@example.net'])  # each once, never the owner
        self.assertEqual(cw.label(action), 'Add and invite 2')
        self.assertTrue(cw.preview(action).endswith('Invites: sam@example.org, kim@example.net\nEach of them gets an invitation by email.'))
        self.assertEqual(cw.done(action), 'Added to owner@example.com: Daycare pick-up, invited 2 people')
        with self.assertRaisesRegex(ValueError, 'your own calendar only'):
            cw.validate({**self.OWN_NEW, 'calendar': 'kid-cal'}, CONFIG, invite=True)
        for bad in (['not-an-address'], 'sam@example.org', ['a@b.example'] * 51, [7]):
            with self.assertRaises(ValueError):
                cw.validate({**self.OWN_NEW, 'guests': bad}, CONFIG, invite=True)
        self.assertNotIn('guests', cw.validate({**self.OWN_NEW, 'guests': []}, CONFIG, invite=True))

    def test_google_sends_the_invites_only_with_guests(self):
        google = FakeGoogle()
        action = cw.validate(self.OWN_NEW, CONFIG, invite=True)
        with granted(google):
            google.transport().preflight(action)
            self.assertEqual(google.transport().send(action, {'id': 'j'}), {'message_id': 'calendar:' + cw.event_id('j')})
        [(method, params, payload, _)] = google.writes
        self.assertEqual(params['sendUpdates'], 'all')
        self.assertEqual(payload['attendees'], [{'email': 'sam@example.org'}, {'email': 'kim@example.net'}])
        self.assertEqual(google.transport().reconcile(action, {'id': 'j'}), {'message_id': 'calendar:' + cw.event_id('j')})
        plain = cw.validate({**NEW, 'calendar': 'cal'}, CONFIG, invite=True)
        with granted(google):
            google.transport().send(plain, {'id': 'k'})
        self.assertEqual(google.writes[-1][1]['sendUpdates'], 'none')
        self.assertNotIn('attendees', google.writes[-1][2])

    def test_inviting_people_to_an_event_without_guests(self):
        events = {7: {'account_id': 'cal', 'source_id': 'g7', 'title': 'Lunch', 'start': '2026-10-28T12:00:00+01:00',
                      'end': '2026-10-28T13:00:00+01:00', 'all_day': False, 'guests': 0}}
        action = cw.validate({'kind': 'calendar', 'op': 'update', 'event': 7, 'guests': ['sam@example.org']}, CONFIG, events, invite=True)
        self.assertEqual((cw.body(action), cw.label(action)), ({'attendees': [{'email': 'sam@example.org'}]}, 'Save and invite 1'))
        google = FakeGoogle(events={'g7': {'status': 'confirmed'}})
        with granted(google):
            google.transport().preflight(action)
            google.transport().send(action, {'id': 'j'})
        self.assertEqual((google.writes[0][0], google.writes[0][1]['sendUpdates']), ('calendar.events.patch', 'all'))
        with self.assertRaisesRegex(ValueError, 'only names the event'):
            cw.validate({'kind': 'calendar', 'op': 'delete', 'event': 7, 'guests': ['sam@example.org']}, CONFIG, events, invite=True)
        events[7]['account_id'] = 'kid-cal'
        with self.assertRaisesRegex(ValueError, 'your own calendar only'):
            cw.validate({'kind': 'calendar', 'op': 'update', 'event': 7, 'guests': ['sam@example.org']}, CONFIG, events, invite=True)

    LUNCH = {'id': 'g7', 'status': 'confirmed', 'summary': 'Lunch', 'start': {'dateTime': '2026-10-28T12:00:00+01:00'}, 'end': {'dateTime': '2026-10-28T13:00:00+01:00'},
             'organizer': {'email': 'owner@example.com', 'self': True}, 'attendees': [{'email': 'owner@example.com', 'self': True, 'responseStatus': 'accepted'},
                 {'email': 'Kim@example.net', 'displayName': 'Kim Vale', 'responseStatus': 'accepted', 'optional': True}, {'email': 'room@resource.example', 'resource': True}]}

    def lunch(self, **change):
        """A card's change to who is on Lunch, validated against the event as it was synced."""
        meta = machine_sources_calendar.calendar_event(OWN, self.LUNCH, 'Europe/Brussels')['metadata']
        start, end, all_day = machine_sources_calendar.calendar_edit_times(meta)
        event = {'account_id': 'cal', 'source_id': 'g7', 'title': 'Lunch', 'start': start, 'end': end, 'all_day': all_day, 'guests': machine_sources_calendar.calendar_guests(meta, {'owner@example.com'}),
                 'people': machine_sources_calendar.event_guests(meta), 'organized': change.pop('organized', True)}
        return cw.validate({'kind': 'calendar', 'op': 'update', 'event': 7, **change}, CONFIG, {7: event, ('guests',): {'sam@example.org': 'Sam Lee'}})

    def test_a_card_adds_and_removes_guests_and_the_others_keep_their_answer(self):
        action = self.lunch(guests=['sam@example.org'])
        self.assertEqual(cw.preview(action).split('\n')[-3:], ['Invites: Sam Lee <sam@example.org>', 'Each of them gets an invitation by email.', 'Invited already: Kim Vale <kim@example.net>'])
        google = FakeGoogle(events={'g7': json.loads(json.dumps(self.LUNCH))})
        with granted(google):
            for job in ('j', 'k'):   # the second: a run that broke off, tried again
                google.transport().preflight(action)
                self.assertEqual(google.transport().send(action, {'id': job}), {'message_id': 'calendar:g7'})
        [(method, params, payload, _)] = google.writes
        self.assertEqual((method, params['sendUpdates'], payload), ('calendar.events.patch', 'all', {'attendees': [*self.LUNCH['attendees'], {'email': 'sam@example.org'}]}))
        gone = self.lunch(remove_guests=['kim@example.net'])
        self.assertEqual((cw.label(gone), cw.done(gone)), ('Save guest list', 'Changed on owner@example.com: Lunch, took 1 guest off'))
        self.assertIn('No longer invited: Kim Vale <kim@example.net>\nEach of them gets a cancellation by email.', cw.preview(gone))
        google = FakeGoogle(events={'g7': json.loads(json.dumps(self.LUNCH))})
        with granted(google):
            google.transport().preflight(gone)
            self.assertEqual(google.transport().reconcile(gone, {'id': 'j'}), {})
            google.transport().send(gone, {'id': 'j'})
        self.assertEqual((google.writes[0][1]['sendUpdates'], [a['email'] for a in google.writes[0][2]['attendees']]), ('all', ['owner@example.com', 'room@resource.example']))
        self.assertEqual(google.transport().reconcile(gone, {'id': 'j'}), {'message_id': 'calendar:g7'})

    def test_other_guests_time_or_title_than_shown_asks_again(self):
        action = self.lunch(guests=['sam@example.org'])
        for change in ({'summary': 'Dinner'}, {'start': {'dateTime': '2026-10-28T11:00:00+01:00'}}, {'end': {'dateTime': '2026-10-28T14:00:00+01:00'}}, {'attendees': []},
                       {'attendees': [*self.LUNCH['attendees'], {'email': 'lee@example.net'}]}, {'attendeesOmitted': True}):
            with self.subTest(change=change):
                google = FakeGoogle(events={'g7': {**self.LUNCH, **change}})
                with granted(google), self.assertRaisesRegex(ValueError, 'changed since you were shown this'):
                    google.transport().preflight(action)
                self.assertEqual(google.transport().send(action, {'id': 'j'}), {'rejected': 409, 'reason': cw.CHANGED})   # changed between the check and the write
                self.assertEqual(google.writes, [])

    def test_only_an_event_the_owner_organizes(self):
        with self.assertRaisesRegex(ValueError, 'Only an event you organize'):
            self.lunch(guests=['sam@example.org'], organized=False)
        google = FakeGoogle(events={'g7': {**self.LUNCH, 'organizer': {'email': 'kim@example.net'}}})
        with granted(google), self.assertRaisesRegex(ValueError, 'Only an event you organize'):
            google.transport().preflight(self.lunch(guests=['sam@example.org']))
        for bad, why in (({'guests': ['sam@example.org'], 'title': 'Dinner'}, 'only who is invited can change'), ({'title': 'Dinner'}, 'has guests'),
                         ({'guests': ['kim@example.net']}, 'invited already'), ({'remove_guests': ['lee@example.net']}, 'not a guest')):
            with self.assertRaisesRegex(ValueError, why):
                self.lunch(**bad)

    def test_an_event_that_is_there_with_those_guests_is_never_made_again(self):
        action = cw.validate(self.OWN_NEW, CONFIG, invite=True)
        there = {**cw.body(action, 'earlier'), 'status': 'confirmed'}
        for events, wrote in (({there['id']: there}, 0), ({there['id']: {**there, 'attendees': []}}, 1), ({there['id']: {**there, 'summary': 'Other'}}, 1), ({}, 1)):
            google = FakeGoogle(events=events)
            self.assertIn('message_id', google.transport().send(action, {'id': 'j'}))
            self.assertIn('message_id', google.transport().send(action, {'id': 'j'}))   # the same approval again
            self.assertEqual(len(google.writes), wrote)
        google = FakeGoogle()
        def down(*args):
            raise sources.SourceError('calendar', 500)
        google.read = down
        self.assertEqual(google.transport().send(action, {'id': 'j'}), {'rejected': 500})   # it couldn't look: nothing goes out
        self.assertEqual(google.writes, [])

    def test_an_event_that_is_there_with_some_of_them_is_not_made_twice(self):
        action = cw.validate(self.OWN_NEW, CONFIG, invite=True)
        there = {**cw.body(action, 'earlier'), 'status': 'confirmed'}
        google = FakeGoogle(events={there['id']: {**there, 'attendees': there['attendees'][:1]}})
        with granted(google), self.assertRaisesRegex(ValueError, 'already, with some of these guests. Nothing was sent; ask me to add the others'):
            google.transport().preflight(action)
        result = google.transport().send(action, {'id': 'j'})   # it came between the check and the write
        self.assertEqual((result['rejected'], 'ask me to add the others' in result['reason'], google.writes), (409, True, []))

    def test_a_change_between_the_read_and_the_write_is_refused_by_google(self):
        account = {**OWN, 'transport': 'broker', 'signin': 'x'}
        config, action = {**CONFIG, 'accounts': [account]}, self.lunch(guests=['sam@example.org'])
        google, sent = FakeGoogle(events={'g7': {**self.LUNCH, 'etag': '"3"'}}), []
        def opened(request, timeout=0):
            sent.append(request.headers.get('If-match'))
            raise urllib.error.HTTPError(request.full_url, 412, 'changed', {}, io.BytesIO(b'{}'))
        with patch.object(google_api, 'token', lambda *a, **k: 'x'), patch.object(urllib.request, 'urlopen', opened):
            result = cw.CalendarTransport(config, lambda *x: 'pw', google.read).send(action, {'id': 'j'})
        self.assertEqual((sent, result), (['"3"'], {'rejected': 412, 'reason': cw.CHANGED}))

    def test_a_time_is_shown_on_the_owners_own_clock(self):
        there = {**self.OWN_NEW, 'guests': ['sam@example.org'], 'start': '2027-01-05T09:00:00-05:00', 'end': '2027-01-05T09:30:00-05:00'}
        with patch.object(timeutil, 'LOCAL_TZ', ZoneInfo('Europe/Brussels')):
            far = cw.validate(there, CONFIG, invite=True)
            here = cw.validate({**there, 'start': '2027-01-05T09:00:00+01:00', 'end': '2027-01-05T09:30:00+01:00'}, CONFIG, invite=True)
        self.assertEqual((far['when'], here['when']), ('Tue, Jan 5, 2027, 15:00 to 15:30', 'Tue, Jan 5, 2027, 09:00 to 09:30'))
        self.assertEqual(cw.body(far, 'j')['start'], {'dateTime': '2027-01-05T09:00:00-05:00'})   # the same moment

    def test_the_form_sends_only_the_count_the_button_showed(self):
        form = CalendarForm('test_one_tap_one_event');form.setUp();self.addCleanup(form.doCleanups)
        t = form.google.transport()
        guests = ['sam@example.org', 'kim@example.net']
        with patch.object(cw, 'CalendarTransport', lambda *x: t):
            with self.assertRaisesRegex(ValueError, 'Nothing was sent'):
                form.write({'request_id': 'd' * 32, **NEW, 'calendar': 'cal', 'guests': guests})
            with self.assertRaisesRegex(ValueError, 'Nothing was sent'):
                form.write({'request_id': 'd' * 32, **NEW, 'calendar': 'cal', 'guests': guests, 'invite': 1})
            self.assertEqual(form.google.writes, [])
            done = form.write({'request_id': 'd' * 32, **NEW, 'calendar': 'cal', 'guests': guests, 'invite': 2})
        self.assertEqual((done['status'], done['invited']), ('done', 2))
        self.assertEqual(form.google.writes[0][2]['attendees'], [{'email': g} for g in guests])


class Suggestions(unittest.TestCase):
    """Where and Invite suggestions: the owner's own places and people first; the map only gets the typed text."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        self.store.commit_page('cal', {}, [
            machine_sources_calendar.calendar_event(OWN, raw(f'e{i}', 'Coffee', {'dateTime': f'2026-10-2{i}T10:00:00+01:00'}, {'dateTime': f'2026-10-2{i}T11:00:00+01:00'},
                                      location=place), 'Europe/Brussels')
            for i, place in enumerate(['Café Labath, Oude Houtlei 1, Gent', 'Café Labath, Oude Houtlei 1, Gent', 'https://zoom.us/j/1'])])
        with self.store.connect() as db:
            for node, kind, name, strength, info in (
                    ('org:acme.example', 'org', 'Acme', 3, {'domain': 'acme.example'}),
                    ('p1', 'person', 'Sam Lee', 5, {'identifiers': ['email:sam@acme.example', 'phone:+3212']}),
                    ('p2', 'person', 'Samira Bot', 1, {'identifiers': ['email:noreply@acme.example']}),
                    ('p3', 'person', 'Kim', 2, {'identifiers': ['email:kim.sammy@example.net']}),
                    ('p4', 'person', 'Me', 9, {'identifiers': ['email:owner@example.com']})):
                db.execute('INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,?,?,?,0,?)', (node, kind, name, strength, json.dumps(info)))
            db.execute("INSERT INTO org_profiles(domain,status,profile,fetched_at) VALUES('acme.example','found',?,'2026-10-01')",
                       (json.dumps({'location': 'Ghent, Belgium'}),))
        places._cache.clear();self.addCleanup(places._cache.clear)

    def test_people_from_the_graph(self):
        with self.store.connect() as db:
            self.assertEqual(machine_sources_calendar.invite_people(db, 'sam', {'owner@example.com'}),
                             [{'name': 'Sam Lee', 'email': 'sam@acme.example'}, {'name': 'Kim', 'email': 'kim.sammy@example.net'}])
            self.assertEqual(machine_sources_calendar.invite_people(db, 's'), [])
            self.assertEqual(machine_sources_calendar.invite_people(db, 'owner', {'owner@example.com'}), [])

    def test_teammates_by_email_come_from_the_company_domain(self):
        # Hand off, By email: Fleet teammates first, then Graph people on the company's domains, then what is typed
        # completed with each domain; never someone at another domain, a free mail domain or the owner
        mates = [{'name': 'Samuel Ortiz', 'email': 'samuel@acme.example'}, {'name': 'Pat Ray', 'email': 'pat@gmail.com'}]
        with self.store.connect() as db:
            self.assertEqual(machine_sources_calendar.team_people(db, 'sam', {'owner@acme.example'}, ['acme.example'], mates),
                             [{'name': 'Samuel Ortiz', 'email': 'samuel@acme.example'}, {'name': 'Sam Lee', 'email': 'sam@acme.example'}])
            self.assertEqual(machine_sources_calendar.team_people(db, 'bo', set(), ['acme.example'], mates), [{'name': '', 'email': 'bo@acme.example'}])
            self.assertEqual(machine_sources_calendar.team_people(db, 'bo@ac', set(), ['acme.example', 'beta.example']), [{'name': '', 'email': 'bo@acme.example'}])
            self.assertEqual(machine_sources_calendar.team_people(db, 'pat', set(), [], mates[1:]), [{'name': 'Pat Ray', 'email': 'pat@gmail.com'}])  # gmail.com is never completed
            self.assertEqual(machine_sources_calendar.team_people(db, 'owner', {'owner@acme.example'}, ['acme.example']), [])
            self.assertEqual(machine_sources_calendar.team_people(db, 'samuel o', set(), ['acme.example'], mates), [{'name': 'Samuel Ortiz', 'email': 'samuel@acme.example'}])
            self.assertEqual(machine_sources_calendar.team_people(db, 's', set(), ['acme.example'], mates), [])
        self.assertEqual(machine_sources_calendar.company_domains({'accounts': [{'email': 'o@acme.example', 'boundary': 'work:Acme'}, {'email': 'o@gmail.com', 'boundary': 'work:Side'},
                                                         {'email': 'o@home.example', 'boundary': 'personal'}]}), ['acme.example'])

    def test_own_places_first_then_the_map_with_only_the_text(self):
        asked = []
        def fetch(url, timeout):
            asked.append(url)
            return json.dumps({'features': [{'properties': {'name': 'Café Labath', 'street': 'Oude Houtlei', 'housenumber': '1',
                                                            'postcode': '9000', 'city': 'Gent', 'country': 'België / Belgique / Belgien'}},
                                            {'properties': {'name': 'Gent', 'city': 'Gent', 'country': 'Belgium'}}]}).encode()
        with self.store.connect() as db:
            found = places.suggest(db, {}, 'labath', fetch)
            self.assertEqual([(f['value'], f['source']) for f in found],
                             [('Café Labath, Oude Houtlei 1, Gent', 'calendar'), ('Gent, Belgium', 'map')])  # the café once: the owner's own
            self.assertEqual(asked, ['https://photon.komoot.io/api/?q=labath&limit=6'])
            places.suggest(db, {}, 'Labath ', fetch)
            self.assertEqual(len(asked), 1, 'cached')
            self.assertEqual([f['value'] for f in places.local(db, 'ghent')], ['Acme, Ghent, Belgium'])
            self.assertEqual([f['source'] for f in places.local(db, 'labath')], ['calendar'], 'an organization only when its name or place matches')
            self.assertEqual(places.local(db, 'zoom'), [], 'a link is not a place')
            places.suggest(db, {'place_search': False}, 'somewhere', fetch)
            places.suggest(db, {}, 'ab', fetch)
            self.assertEqual(len(asked), 1, 'off in the config, or too short: nothing goes out')
            def down(url, timeout):
                raise urllib.error.URLError('offline')
            self.assertEqual([f['source'] for f in places.suggest(db, {}, 'labath gent', down)], ['calendar'])

    def test_photon_server_and_key_are_private_to_the_configured_lookup(self):
        url = 'https://places.example.com/v1/photon/api'
        config = {'place_search': {'url': url, 'key_env': 'TEST_PHOTON_KEY'}}
        with self.store.connect() as db, patch.dict('os.environ', TEST_PHOTON_KEY='example-key'), \
                patch('urllib.request.urlopen') as send, patch.object(places, 'GAP', 0):
            send.return_value.__enter__.return_value.read.return_value = b'{"features":[{"properties":{"name":"Market"}}]}'
            found = places.suggest(db, config, 'labath')
            self.assertEqual([p['source'] for p in found], ['calendar', 'map'])
            request = send.call_args.args[0]
            self.assertEqual(request.full_url, url + '?q=labath&limit=6')
            self.assertEqual(request.get_header('X-api-key'), 'example-key')
            self.assertNotIn('X-api-key', request.headers, 'a redirect must not inherit the key')
            places.suggest(db, config, 'Labath')
            self.assertEqual(send.call_count, 1)
            for setting, endpoint in [({'url': 'http://localhost:2322/api'}, 'http://localhost:2322/api'), (True, places.PHOTON)]:
                places.suggest(db, {'place_search': setting}, 'labath')
                request = send.call_args.args[0]
                self.assertEqual(request.full_url, endpoint + '?q=labath&limit=6')
                self.assertIsNone(request.get_header('X-api-key'))
            self.assertEqual(send.call_count, 3, 'each server has its own cache')

    def test_unusable_photon_settings_keep_local_matches_without_contacting_another_server(self):
        with self.store.connect() as db, patch.dict('os.environ', TEST_PHOTON_KEY='example-key'), patch('urllib.request.urlopen') as send:
            for setting in [{'key_env': 'TEST_PHOTON_KEY'}, {'url': 'file:///tmp/api'},
                            {'url': 'https://places.example.com/api', 'key_env': 'MISSING_PHOTON_KEY'},
                            {'url': 'http://places.example.com/api', 'key_env': 'TEST_PHOTON_KEY'},
                            {'url': places.PHOTON, 'key_env': 'TEST_PHOTON_KEY'}]:
                with self.subTest(setting=setting):
                    found = places.suggest(db, {'place_search': setting}, 'labath')
                    self.assertEqual([p['source'] for p in found], ['calendar'])
            send.assert_not_called()

    def test_one_outside_request_a_second(self):
        t, slept = [10.0], []
        places._last[0] = 9.7
        places.photon('first place', fetch=lambda u, s: b'{}', clock=lambda: t[0], sleep=slept.append)
        self.assertEqual([round(x, 1) for x in slept], [0.7])


if __name__ == '__main__':
    unittest.main()
