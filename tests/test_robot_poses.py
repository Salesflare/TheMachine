"""The robot's poses by the clock: one list, brand/robot-poses.json, that every place he stands goes by. Each place has its own small
function for it and runs the list's cases; here is what the list itself keeps: a new pose every three minutes, none again
within six turns, never one right after its second version or two treats in a row, and the dated ones only at their time."""
import datetime as dt
import json
from pathlib import Path
import unittest

POSES = json.loads((Path(__file__).parent.parent / 'brand/robot-poses.json').read_text(encoding='utf-8'))
EVERYDAY, FALLBACK = POSES['everyday'], POSES['fallback']
TREATS = ('icecream', 'chocolate', 'popcorn', 'cake', 'lollipop', 'donut', 'melon')
WEEKDAYS = ('monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday')


def turn(when):
    days = (when.year - 2025) * 365 + (when.year - 2025) // 4 + when.timetuple().tm_yday - 1  # what the watch face can count
    return days * 480 + when.hour * 20 + when.minute // 3


def hours(when):
    return next(h['list'] for h in EVERYDAY['hours'] if (h['from'] <= when.hour <= h['to'] if h['from'] <= h['to'] else when.hour >= h['from'] or when.hour <= h['to']))


def everyday(when):
    name = hours(when)
    place = turn(when) % len(EVERYDAY[name])
    if place in EVERYDAY['special']['places']:
        for s in EVERYDAY['special']['when']:
            day, weekday = f'{when:%m-%d}', WEEKDAYS[when.weekday()]
            if day in s.get('days', [day]) and weekday in s.get('weekdays', [weekday]) and s.get('not') != name:
                return s['pose']
    return EVERYDAY[name][place]


def turns(start, days):
    return [start + dt.timedelta(minutes=3 * n) for n in range(480 * days)]


class RobotPosesTest(unittest.TestCase):
    def test_the_cases_every_place_runs(self):
        for case in POSES['cases']:
            when = dt.datetime.fromisoformat(case['at'])
            self.assertEqual((everyday(when), POSES['working'][turn(when) % 3], POSES['state']['hat'][turn(when) % 2]), (case['everyday'], case['working'], case['hat']), case['at'])

    def test_no_pose_again_within_six_turns_nor_two_of_a_kind_in_a_row(self):
        family = {'bird': 'cat', 'dance': 'wiggle', **dict.fromkeys(TREATS, 'treat')}
        for start in (dt.datetime(2026, 12, 18), dt.datetime(2028, 12, 28)):  # a year's end after 365 days and after 366
            when = turns(start, 380 if start.year == 2026 else 8)
            shown = [everyday(w) for w in when]
            for n in range(6, len(shown)):
                self.assertNotIn(shown[n], shown[n - 6:n], when[n])
                last, now = (family.get(p, p.split('-')[0]) for p in shown[n - 1:n + 1])
                self.assertNotEqual(last, now, when[n])

    def test_every_pose_has_its_turn_and_the_dated_ones_only_at_their_time(self):
        seen = {}
        for when in turns(dt.datetime(2026, 12, 18), 30):
            seen.setdefault(everyday(when), []).append(when)
        states = {POSES['state'][s] for s in ('asleep', 'all_done')} | set(POSES['state']['hat']) | set(POSES['working'])
        self.assertEqual(set(seen) | states, set(FALLBACK) | {'calm'})
        self.assertEqual({w.hour for w in seen['telescope']}, {19, 20, 21, 22})
        self.assertEqual({w.hour for w in seen['nightcap']}, {23, 0, 1, 2, 3, 4})
        for treat in TREATS:
            self.assertFalse({w.hour for w in seen[treat]} & {23, 0, 1, 2, 3, 4}, treat)
        self.assertNotIn('cake-hat', seen)  # only on the birthday
        self.assertEqual({w.weekday() for w in seen['butterfly']}, {5, 6})
        self.assertEqual({f'{w:%m-%d}' for w in seen['party']}, {'12-31', '01-01'})
        self.assertEqual({f'{w:%m-%d}' for w in seen['santa']}, {f'12-{d}' for d in range(20, 27)})

    def test_a_place_with_fewer_poses_ends_at_calm(self):
        for pose in FALLBACK:
            way = [pose]
            while way[-1] != 'calm':
                way.append(FALLBACK[way[-1]])
                self.assertEqual(len(way), len(set(way)))


if __name__ == '__main__':
    unittest.main()
