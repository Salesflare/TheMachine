"""The owner's days ahead in the start of a run (machine/app/days_ahead.py). Made-up calendars, no model."""
import datetime as dt
import unittest
from unittest.mock import patch
from zoneinfo import ZoneInfo

import test_one_turn_lookup as lookup
from machine.app import days_ahead
from machine.knowledge import core as knowledge
from test_one_turn_lookup import meeting

BRUSSELS = ZoneInfo('Europe/Brussels')
NOW = dt.datetime(2026, 12, 10, 9, 0, tzinfo=BRUSSELS)  # a Thursday


class DaysAhead(unittest.TestCase):
    setUp = lookup.Lookups.setUp
    model = lookup.Lookups.model

    def calendars(self, work=(), home=(), until='2027-02-01T00:00:00+00:00', success=NOW):
        state = {'mode': 'incremental', 'read_from': '2026-12-01T00:00:00+00:00', 'read_until': until}
        self.store.commit_page('work-cal', state, list(work))
        self.store.commit_page('home-cal', state, list(home))
        with self.store.connect() as db:
            db.execute('UPDATE checkpoints SET last_success=?', (success.astimezone(dt.timezone.utc).isoformat(),))

    def block(self, ids=('work-mail', 'work-cal'), area='work', tz=BRUSSELS):
        with self.store.connect() as db:
            return days_ahead.block(db, self.app.config, NOW, tz, ids, area)

    def test_a_week_in_the_owners_time_with_only_this_sides_titles(self):
        self.calendars([meeting('c1', 'work-cal', '2026-12-10T13:00:00+00:00', '2026-12-10T14:00:00+00:00', 'Budget round'),
                        meeting('c2', 'work-cal', '2026-12-11T09:00:00+00:00', '2026-12-11T10:00:00+00:00', 'Turned down', attendees=[{'self': True, 'responseStatus': 'declined'}]),
                        meeting('c3', 'work-cal', '2026-12-10T07:00:00+00:00', '2026-12-10T07:30:00+00:00', 'Over already'),
                        meeting('c4', 'work-cal', '2026-12-11T12:00:00+00:00', '2026-12-11T13:00:00+00:00', 'Lunch hold', transparency='transparent'),
                        meeting('c5', 'work-cal', '2026-12-30T12:00:00+00:00', '2026-12-30T13:00:00+00:00', 'Far off')],
                       [meeting('c6', 'home-cal', '2026-12-12T09:00:00+00:00', '2026-12-12T12:00:00+00:00', 'Dentist')])
        found = self.block()
        self.assertIn('- Thu 2026-12-10: 14:00-15:00 Budget round\n- Fri 2026-12-11: nothing\n- Sat 2026-12-12: 10:00-13:00 taken (private)', found)
        self.assertIn('- Wed 2026-12-16: nothing', found)
        self.assertNotIn('2026-12-17', found)
        for hidden in ('Dentist', 'Turned down', 'Over already', 'Lunch hold', 'Far off'):
            self.assertNotIn(hidden, found)
        self.assertIn('- Thu 2026-12-10: 22:00-23:00 Budget round', self.block(tz=ZoneInfo('Asia/Tokyo')))

    def test_several_days_a_night_and_all_day(self):
        self.calendars([meeting('c1', 'work-cal', '2026-12-08T23:00:00+00:00', '2026-12-12T23:00:00+00:00', 'Fair', all_day=True, transparency='opaque'),
                        meeting('c2', 'work-cal', '2026-12-14T21:00:00+00:00', '2026-12-15T01:00:00+00:00', 'Release')])
        found = self.block()
        self.assertIn('- Sat 2026-12-12: all day Fair\n- Sun 2026-12-13: nothing\n- Mon 2026-12-14: 22:00-24:00 Release\n- Tue 2026-12-15: 00:00-02:00 Release', found)

    def test_only_days_that_are_known_and_nothing_when_there_is_nothing(self):
        one = meeting('c1', 'work-cal', '2026-12-10T13:00:00+00:00', '2026-12-10T14:00:00+00:00', 'Budget round')
        self.calendars([one], until='2026-12-12T12:00:00+00:00')
        found = self.block()
        self.assertIn('2026-12-11', found)
        self.assertNotIn('2026-12-12', found)
        self.calendars([one], success=NOW - dt.timedelta(days=2))  # not read since: nothing is known
        self.assertEqual(self.block(), '')

    def test_empty_calendars_and_no_calendar_give_no_block(self):
        self.calendars()
        self.assertEqual(self.block(), '')
        self.app.config = {**self.app.config, 'accounts': self.app.config['accounts'][:1]}
        self.assertEqual(self.block(), '')

    def test_a_held_title_stays_private_and_a_full_week_stays_short(self):
        self.calendars([meeting(f'c{d}-{h}', 'work-cal', f'2026-12-{d}T{h:02d}:00:00+00:00', f'2026-12-{d}T{h:02d}:45:00+00:00', f'Project Osprey meeting number {d}-{h}, with a long name')
                        for d in range(10, 17) for h in range(8, 17)])
        found = self.block()
        self.assertLess(len(found), days_ahead.CHARS + 400)
        self.assertIn('2026-12-11', found)
        with patch.object(knowledge, 'held', lambda db, rows, area=None: {r['id'] for r in rows}):
            self.assertNotIn('Osprey', self.block())


if __name__ == '__main__':
    unittest.main()
