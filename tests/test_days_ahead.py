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

    def block(self, *days, ids=('work-mail', 'work-cal'), area='work', tz=BRUSSELS):
        with self.store.connect() as db:
            return days_ahead.block(db, self.app.config, NOW, tz, [dt.date(2026, 12, d) for d in days], ids, area)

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
        sent, today = dt.date(2026, 12, 9), dt.date(2026, 12, 10)  # sent on a Wednesday, read on Thursday
        for words, days in (('Can we meet Tuesday at 14:00?', [15]), ('Past vrijdag of maandag?', [11, 14]), ('Mardi 15 décembre ou jeudi ?', [10, 15]),
                            ('Passt Ihnen Mittwoch?', [16]), ('Am 17. Dezember um 14 Uhr?', [17]), ('Donnerstag, der 17. Dezember, passt', [17]), ('Friday the 18th?', [18]), ('Dinsdag 14 uur?', [15]), ('Dinsdag 22, 10:00?', [22]), ('水曜日はいかがですか', [16]), ('周五下午可以吗？', [11]), ('수요일에 만날까요?', [16]),
                            ('Wednesday, December 16 works', [16]), ('On December 3 we spoke; thanks!', []), ('Mon ami, merci. Tu as le set ?', []), ('How are you?', []),
                            ('Monday, Tuesday, Wednesday, Thursday or Friday?', [])):
            with self.subTest(words):
                self.assertEqual([d.day for d in days_ahead.about([(words, sent)], today)], days)


if __name__ == '__main__':
    unittest.main()
