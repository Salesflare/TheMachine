"""timeutil.py: the owner's time zone and hours, and the clock, as plain functions."""
import datetime as dt
import unittest
from unittest.mock import patch
from zoneinfo import ZoneInfo

import timeutil


class TimeUtil(unittest.TestCase):
    def setUp(self):
        hours, zone = dict(timeutil.WORK_HOURS), timeutil.LOCAL_TZ
        self.addCleanup(lambda: (timeutil.set_work_hours(hours), setattr(timeutil, 'LOCAL_TZ', zone)))

    def test_now_is_utc_iso(self):
        value = dt.datetime.fromisoformat(timeutil.now())
        self.assertEqual(value.utcoffset(), dt.timedelta(0))

    def test_timezone(self):
        timeutil.set_timezone('Europe/London')
        self.assertEqual(timeutil.local_tz(), ZoneInfo('Europe/London'))
        timeutil.set_timezone('')  # nothing set keeps the zone
        self.assertEqual(timeutil.local_tz().key, 'Europe/London')

    def test_today_is_the_owners_day_whatever_zone_the_computer_is_on(self):
        self.addCleanup(timeutil.pin, None)
        timeutil.pin('2026-12-29T02:30:00+00:00')
        for zone, day in (('America/Los_Angeles', 28), ('UTC', 29), ('Pacific/Auckland', 29)):
            timeutil.set_timezone(zone)
            self.assertEqual(timeutil.today(), dt.date(2026, 12, day))

    def test_the_clock_reads_the_real_time_as_datetime_now_does(self):
        before = dt.datetime.now(dt.timezone.utc)
        utc, local, zoned = timeutil.clock(), timeutil.clock(None), timeutil.clock(ZoneInfo('Asia/Tokyo'))
        after = dt.datetime.now(dt.timezone.utc)
        self.assertTrue(before <= utc <= after)
        self.assertEqual(utc.tzinfo, dt.timezone.utc)
        self.assertIsNone(local.tzinfo)
        self.assertTrue(before <= local.astimezone() <= after)
        self.assertEqual(zoned.tzinfo, ZoneInfo('Asia/Tokyo'))
        self.assertIn(timeutil.today(), {before.astimezone(timeutil.LOCAL_TZ).date(), after.astimezone(timeutil.LOCAL_TZ).date()})

    def test_pinned_fixes_every_reading_of_the_clock(self):
        from pinned import pinned
        when = dt.datetime(2026, 11, 9, 23, 30, tzinfo=dt.timezone.utc)
        with pinned(when) as pin:
            self.assertEqual(timeutil.clock(), when)
            self.assertEqual(timeutil.clock().tzinfo, dt.timezone.utc)
            self.assertEqual(timeutil.now(), '2026-11-09T23:30:00+00:00')
            tokyo = timeutil.clock(ZoneInfo('Asia/Tokyo'))
            self.assertEqual((tokyo.date(), tokyo.hour), (dt.date(2026, 11, 10), 8))
            self.assertEqual(timeutil.clock(None), when.astimezone().replace(tzinfo=None))
            self.assertEqual(timeutil.today(), when.astimezone(timeutil.LOCAL_TZ).date())
            pin.move(days=4)
            self.assertEqual(timeutil.clock(), when + dt.timedelta(days=4))
            with pinned('2027-01-05T09:00:00+01:00'):  # an inner pin returns to the outer moment
                self.assertEqual(timeutil.now(), '2027-01-05T08:00:00+00:00')
            self.assertEqual(pin.at, when + dt.timedelta(days=4))
        self.assertIsNone(timeutil.PINNED)

        @pinned(when)
        def decorated():
            return timeutil.now()
        self.assertEqual(decorated(), when.isoformat())
        self.assertIsNone(timeutil.PINNED)
        for vague in (dt.datetime(2026, 11, 9), '2026-11-09T12:00:00', dt.date(2026, 11, 9)):
            with self.subTest(vague=vague), self.assertRaisesRegex(ValueError, 'time zone'), pinned(vague):
                pass
        self.assertIsNone(timeutil.PINNED)

    def test_hour_minute(self):
        self.assertEqual(timeutil.hour_minute('8:30'), (8, 30))
        self.assertEqual(timeutil.hour_minute(' 23:05 '), (23, 5))
        with self.assertRaisesRegex(ValueError, 'The start must be a time like 09:00'):
            timeutil.hour_minute('24:00', 'The start')

    def test_work_hours_are_checked_and_completed(self):
        self.assertEqual(timeutil.work_hours(), timeutil.WORK_HOURS_DEFAULT)
        self.assertEqual(timeutil.work_hours({'days': 'sun-thu', 'start': '7:00'}),
                         {'days': [1, 2, 3, 4, 7], 'start': '07:00', 'end': '23:00', 'morning': '08:00'})
        self.assertEqual(timeutil.work_hours({'days': ['mon', 3, 'Friday']})['days'], [1, 3, 5])
        for bad in ({'days': []}, {'days': [8]}, {'days': ['someday']}, {'end': '25:00'}, 'mon-fri'):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                timeutil.work_hours(bad)

    def test_set_work_hours_changes_the_one_dict_in_place(self):
        shared = timeutil.WORK_HOURS  # what another module imported
        timeutil.set_work_hours({'days': [6, 7], 'morning': '10:15'})
        self.assertIs(timeutil.WORK_HOURS, shared)
        self.assertEqual((shared['days'], shared['morning']), ([6, 7], '10:15'))
        with self.assertRaises(ValueError):
            timeutil.set_work_hours({'days': []})
        self.assertEqual(shared['days'], [6, 7])  # a wrong value changes nothing

    def test_work_days(self):
        saturday = dt.datetime(2026, 10, 31, 9, 0)
        self.assertFalse(timeutil.is_work_day(saturday))
        self.assertEqual(timeutil.next_work_day(saturday), dt.datetime(2026, 11, 2, 9, 0))
        weekend = {'days': [6, 7]}
        self.assertTrue(timeutil.is_work_day(saturday, weekend))
        self.assertEqual(timeutil.next_work_day(saturday, weekend), saturday)

    def test_in_hours(self):
        at = lambda h, m=0: dt.datetime(2026, 11, 2, h, m)  # noqa: E731
        self.assertTrue(timeutil.in_hours(at(8)))
        self.assertFalse(timeutil.in_hours(at(23)))
        self.assertFalse(timeutil.in_hours(at(7, 59)))
        night = {'start': '22:00', 'end': '06:00'}  # wraps past midnight
        self.assertTrue(timeutil.in_hours(at(23), night))
        self.assertTrue(timeutil.in_hours(at(5, 59), night))
        self.assertFalse(timeutil.in_hours(at(12), night))
        self.assertTrue(timeutil.in_hours(at(3), {'start': '09:00', 'end': '09:00'}))  # the same: always
        with patch.dict(timeutil.WORK_HOURS, end='18:00'):
            self.assertFalse(timeutil.in_hours(at(18)))

    def test_the_digest_comes_after_the_morning_snoozes(self):
        floor = timeutil.digest_floor
        self.assertEqual(floor('08:30'), '08:30')  # the defaults: snoozes at 08:00, the digest at 08:30
        self.assertEqual(floor('08:00'), '08:05')
        self.assertEqual(floor('8:30', {'morning': '09:00', 'start': '08:00', 'end': '23:00'}), '09:05')
        self.assertEqual(floor('10:00', {'morning': '09:00', 'start': '08:00', 'end': '23:00'}), '10:00')  # later: kept
        self.assertEqual(floor('08:30', {'morning': '17:58', 'start': '08:00', 'end': '18:00'}), '08:30')  # outside the hours
        self.assertEqual(floor('08:30', {'morning': '23:58', 'start': '00:00', 'end': '00:00'}), '08:30')  # past midnight
        self.assertEqual(floor('08:30', {'morning': '06:00', 'start': '05:00', 'end': '23:00'}), '08:30')


    def test_days_since_counts_the_owners_days_not_blocks_of_24_hours(self):
        for zone, value, current, days in (
                ('Europe/Brussels', '2026-12-08T10:05:00+00:00', '2026-12-10T09:00:00+00:00', 2),   # 47 hours: not "yesterday"
                ('Europe/Brussels', '2026-12-09T22:59:00+00:00', '2026-12-09T23:01:00+00:00', 1),   # two minutes, over midnight there
                ('Europe/Brussels', '2026-12-08T23:30:00+00:00', '2026-12-09T22:30:00+00:00', 0),   # two UTC days, one of theirs
                ('Europe/Brussels', '2026-10-24T22:30:00+00:00', '2026-10-25T22:30:00+00:00', 0),   # the 25-hour Sunday
                ('Europe/Brussels', '2026-03-28T22:30:00+00:00', '2026-03-29T22:15:00+00:00', 2),   # the 23-hour one: Saturday to Monday
                ('Pacific/Auckland', '2026-12-08T10:30:00+00:00', '2026-12-08T11:30:00+00:00', 1),  # 13 hours ahead of UTC
                ('America/Los_Angeles', '2026-12-09T07:30:00+00:00', '2026-12-10T07:30:00+00:00', 1),
                ('America/Los_Angeles', '2026-12-09T08:30:00+00:00', '2026-12-10T07:30:00+00:00', 0),
                ('Europe/Brussels', '2026-12-11T09:00:00+00:00', '2026-12-10T09:00:00+00:00', 0)):  # still to come: never under 0
            with self.subTest(zone, value=value):
                timeutil.set_timezone(zone)
                self.assertEqual(timeutil.days_since(value, dt.datetime.fromisoformat(current)), days)
                self.assertEqual(timeutil.days_since(value, current), days)

    def test_local_day_keeps_an_all_day_event_on_its_date_east_and_west(self):
        """An all-day event stored at midnight in the owner's zone is the day before in UTC east of it (Brussels) and the
        same day west of it (Los Angeles): its date is its own either way, and a timed one is on the owner's day."""
        on = {'all_day': True, 'start': {'date': '2026-12-05'}, 'end': {'date': '2026-12-06'}}
        for zone, stored in (('Europe/Brussels', '2026-12-04T23:00:00+00:00'), ('America/Los_Angeles', '2026-12-05T08:00:00+00:00')):
            with self.subTest(zone=zone):
                timeutil.set_timezone(zone)
                self.assertEqual(timeutil.local_day(stored, on), dt.date(2026, 12, 5))
                self.assertEqual(timeutil.local_day_text(stored, on), '2026-12-05')
                self.assertEqual(timeutil.local_day(stored), dt.date(2026, 12, 5))  # midnight there is that day there
        timeutil.set_timezone('Europe/Brussels')
        self.assertEqual(timeutil.local_day('2026-12-04T23:30:00+00:00'), dt.date(2026, 12, 5))  # 00:30 in Brussels
        timeutil.set_timezone('America/Los_Angeles')
        self.assertEqual(timeutil.local_day('2026-12-05T03:00:00+00:00'), dt.date(2026, 12, 4))  # 19:00 the evening before
        self.assertEqual(timeutil.local_day('2026-12-05'), dt.date(2026, 12, 5))  # a bare date stays
        self.assertIsNone(timeutil.local_day(None))
        self.assertEqual(timeutil.local_day_text(''), '')


# Old names browsers still report, each with the zone the tz database links it to. Ubuntu 24.04 ships their files
# only in tzdata-legacy, which a hosted Machine doesn't have: the app crashed at start on America/Buenos_Aires.
OLD_NAMES = {'America/Buenos_Aires': 'America/Argentina/Buenos_Aires', 'Asia/Calcutta': 'Asia/Kolkata',
             'Asia/Saigon': 'Asia/Ho_Chi_Minh', 'Europe/Kiev': 'Europe/Kyiv', 'Asia/Katmandu': 'Asia/Kathmandu'}


class OldZoneNames(unittest.TestCase):
    def setUp(self):
        import tempfile
        from pathlib import Path
        from zoneinfo import ZoneInfoNotFoundError
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        # The tz database as on a Machine without tzdata-legacy: tzdata.zi lists the links, their files are missing
        (self.folder / 'tzdata.zi').write_text('# version\nZ Europe/Brussels 0:17:30 - LMT 1880\n'
                                              + ''.join(f'L {new} {old}\n' for old, new in OLD_NAMES.items()))

        def load(name):
            if name in OLD_NAMES or name == 'Nowhere/Atlantis':
                raise ZoneInfoNotFoundError(f'No time zone found with key {name}')
            return ZoneInfo(name)
        for patcher in (patch.object(timeutil.zoneinfo, 'TZPATH', (str(self.folder),)), patch.object(timeutil, 'ZoneInfo', load)):
            patcher.start()
            self.addCleanup(patcher.stop)
        zone = timeutil.LOCAL_TZ
        self.addCleanup(setattr, timeutil, 'LOCAL_TZ', zone)

    def test_an_old_name_loads_by_the_zone_it_links_to(self):
        for old, new in OLD_NAMES.items():
            with self.subTest(old=old):
                self.assertEqual(timeutil.zone_name(old), new)
                timeutil.set_timezone(old)
                self.assertEqual(timeutil.local_tz().key, new)
        self.assertEqual(timeutil.zone_name('Europe/Brussels'), 'Europe/Brussels')  # a name that loads stays

    def test_an_unknown_name_never_stops_the_app(self):
        self.assertIsNone(timeutil.zone_name('Nowhere/Atlantis'))
        self.assertIsNone(timeutil.zone_name(''))
        with self.assertLogs('timeutil', 'WARNING'):
            self.assertEqual(timeutil.zone('Nowhere/Atlantis').key, 'UTC')
        self.assertEqual(str(timeutil.zone('Nowhere/Atlantis', 'Europe/Amsterdam')), 'Europe/Amsterdam')

    def test_the_stored_old_name_heals_at_start(self):
        import json
        from machine.main import heal_timezone
        path = self.folder / 'config.json'
        path.write_text(json.dumps({'timezone': 'America/Buenos_Aires', 'digest_at': '08:30'}))
        config = json.loads(path.read_text())
        heal_timezone(config, path)
        self.assertEqual(config['timezone'], 'America/Argentina/Buenos_Aires')
        self.assertEqual(json.loads(path.read_text()), {'timezone': 'America/Argentina/Buenos_Aires', 'digest_at': '08:30'})
        self.assertIn('America/Buenos_Aires', (self.folder / 'config.json.bak').read_text())
        before = path.stat().st_mtime_ns
        heal_timezone(config, path)  # a second start leaves it be
        self.assertEqual(path.stat().st_mtime_ns, before)

    def test_work_hours_save_an_old_name_by_the_zone_it_links_to(self):
        from machine.app.settings_actions import hours_settings
        for old, new in OLD_NAMES.items():
            with self.subTest(old=old):
                self.assertEqual(hours_settings({'timezone': old}, {})['timezone'], new)
        with self.assertRaises(ValueError):
            hours_settings({}, {'timezone': 'Nowhere/Atlantis'})


class SystemZoneLinks(unittest.TestCase):
    def test_the_system_database_links_each_old_name(self):
        # The real tz database's tzdata.zi (Ubuntu's tzdata package, without tzdata-legacy) names each old name
        links = timeutil._links()
        if not links:
            self.skipTest('no tzdata.zi on this system')
        for old, new in OLD_NAMES.items():
            with self.subTest(old=old):
                self.assertEqual(links.get(old), new)
                self.assertIn(timeutil.zone_name(old), (old, new))


if __name__ == '__main__':
    unittest.main()
