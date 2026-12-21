"""What an experiment over topics can and can't tell (machine/experiments/judge.py), on made-up brands with a fixed
seed: it sees a real effect, stays quiet without one, says when it can't know, and never reads missing as zero."""
import datetime as dt
import random
import unittest

from machine.experiments import judge

START = dt.date(2026, 6, 1)


def day(n):
    return (START + dt.timedelta(days=n)).isoformat()


def brand(topics=16, per=3, days=72, live=None, effect=0.0, changed=(), drift=.04, shock=0.0, seed=1, every=1):
    """(rows, {question: topic}): 4 answers a question a day. drift: how far a topic wanders in six weeks; shock: what a new
    AI model does to every topic from the live day on."""
    r, rows, names = random.Random(seed), [], {}
    for t in range(topics):
        topic, base, level = f't{t:02}', min(.6, max(.05, r.betavariate(1, 4))), 0.0
        path = []
        for _ in range(days):
            level += r.gauss(0, drift / 42 ** .5)
            path.append(level)
        for q in range(per):
            names[f'{topic}-{q}'] = topic
            for d in range(0, days, every):
                on = live is not None and d >= live
                p = min(.98, max(.01, base + path[d] + (shock if on else 0) + (effect if on and topic in changed else 0)))
                rows.append((f'{topic}-{q}', day(d), sum(r.random() < p for _ in range(4)) / 4))
    return rows, names


CHANGED = {'t02', 't05', 't09', 't13'}


class Verdict(unittest.TestCase):
    def judged(self, **world):
        rows, topics = brand(live=30, changed=CHANGED, **world)
        return judge.judge(rows, topics, CHANGED, day(30), seed=1)

    def test_a_real_rise_is_a_win_with_its_range(self):
        found = self.judged(effect=.25)
        self.assertEqual(found['result'], 'win')
        self.assertLess(found['low'], .25)
        self.assertGreater(found['high'], .2)
        self.assertGreater(found['low'], 0)
        self.assertEqual(set(found['topics']), {f't{t:02}' for t in range(16)})  # each topic's change stays: made again from the readings

    def test_a_fall_is_a_loss(self):
        rows, topics = brand(live=30, changed=CHANGED, effect=0, seed=3)
        rows = [(q, d, max(0, s - .6) if topics[q] in CHANGED and d >= day(30) else s + .4 if s < .6 else s) for q, d, s in rows]
        self.assertEqual(judge.judge(rows, topics, CHANGED, day(30))['result'], 'loss')

    def test_a_new_ai_model_that_lifts_everything_is_no_win(self):
        self.assertEqual(self.judged(effect=0, shock=.25)['result'], 'inconclusive')
        self.assertEqual(self.judged(effect=.25, shock=-.04)['result'], 'win')

    def test_no_effect_rarely_passes(self):
        """The lottery is drawn anew each time, as in real life: about 1 in 20 may pass, not more."""
        pick, passed, runs = random.Random(9), 0, 400
        names = [f't{i:02}' for i in range(12)]
        for n in range(runs):
            moved = {t: pick.gauss(0, .05) for t in names}
            found = judge.compare(moved, set(pick.sample(names, 4)), n)
            self.assertEqual(found['p'] <= judge.SURE, found['low'] > 0 or found['high'] < 0)  # the range and the test agree
            passed += found['p'] <= judge.SURE
        self.assertLess(passed / runs, .08)

    def test_nothing_before_the_end(self):
        rows, topics = brand(live=30, changed=CHANGED, effect=.4)
        end = 30 + judge.SETTLE + judge.AFTER - 1
        self.assertIsNone(judge.judge(rows, topics, CHANGED, day(30), today=day(end)))  # however good it looks
        self.assertEqual(judge.judge(rows, topics, CHANGED, day(30), today=day(end + 1))['result'], 'win')

    def test_missing_is_missing(self):
        rows, topics = brand(live=30, changed=CHANGED, effect=0)
        gone = [r for r in rows if not (topics[r[0]] in CHANGED and day(45) <= r[1] <= day(60))]
        self.assertEqual(judge.judge(gone, topics, CHANGED, day(30))['result'], 'invalid')
        half = [r for r in rows if r[1] < day(50)]  # the source was off for the last weeks
        self.assertEqual((judge.judge(half, topics, CHANGED, day(30))['result'], judge.judge([], topics, CHANGED, day(30))['result']), ('invalid', 'invalid'))
        few = [r for r in rows if not (r[0].endswith('-0') and r[1] > day(40))]  # one question of three stopped: the topic stands on the others
        self.assertNotEqual(judge.judge(few, topics, CHANGED, day(30))['result'], 'invalid')

    def test_a_weekly_source_is_held_to_its_own_rhythm(self):
        rows, topics = brand(live=30, changed=CHANGED, effect=.5, every=7, per=5, days=80)
        self.assertEqual(judge.judge(rows, topics, CHANGED, day(30))['result'], 'win')

    def test_the_same_readings_give_the_same_verdict(self):
        self.assertEqual(self.judged(effect=.1), self.judged(effect=.1))


class Harm(unittest.TestCase):
    def test_it_stops_for_harm_only(self):
        rows, topics = brand(live=30, changed=CHANGED, effect=.4)
        self.assertFalse(judge.harmed(rows, topics, CHANGED, day(30), day(50)))
        worse = [(q, d, 0.0 if topics[q] in CHANGED and d >= day(30) else min(1, s + .4)) for q, d, s in rows]
        self.assertTrue(judge.harmed(worse, topics, CHANGED, day(30), day(50)))
        self.assertFalse(judge.harmed(worse, topics, CHANGED, day(30), day(35)))  # too early to tell
        self.assertFalse(judge.harmed([], topics, CHANGED, day(30), day(50)))


class Feasible(unittest.TestCase):
    def test_enough_topics_and_history(self):
        found = judge.feasible(*brand(days=70))
        self.assertTrue(found['ok'])
        self.assertTrue(2 <= found['change'] <= 8)
        self.assertTrue(.03 < found['smallest'] <= judge.WORTH)
        rows, topics = brand(days=70)
        self.assertAlmostEqual(found['baseline'], sum(r[2] for r in rows) / len(rows), places=3)  # measured, never assumed

    def test_what_it_says_it_can_see_it_mostly_sees(self):
        pick, spread = random.Random(4), [random.Random(3).gauss(0, .05) for _ in range(14)]
        size, seen = judge.smallest(spread, 4), 0
        for n in range(150):
            moved = {f't{i:02}': pick.choice(spread) for i in range(14)}
            changed = set(pick.sample(sorted(moved), 4))
            seen += judge.compare({t: v + (size if t in changed else 0) for t, v in moved.items()}, changed, n)['low'] > 0
        self.assertGreater(seen / 150, .65)

    def test_not_yet_with_the_reason(self):
        self.assertEqual(judge.feasible([], {})['why'], 'history')
        self.assertEqual(judge.feasible(*brand(days=20))['why'], 'history')
        self.assertEqual(judge.feasible(*brand(topics=5, days=70))['why'], 'topics')
        self.assertEqual(judge.feasible(*brand(topics=9, days=70, drift=.9))['why'], 'noise')
        rows, topics = brand(days=70)
        few = [r for r in rows if topics[r[0]] < 't05']  # tracked, but only five topics are really read
        self.assertEqual(judge.feasible(few, topics)['why'], 'topics')

    def test_a_short_history_asks_for_a_bigger_effect(self):
        rows, topics = brand(days=70)
        self.assertGreaterEqual(judge.feasible([r for r in rows if r[1] >= day(40)], topics)['smallest'], judge.feasible(rows, topics)['smallest'] * .8)


class Draw(unittest.TestCase):
    def test_every_topic_can_be_drawn(self):
        seen = {t for _ in range(200) for t in judge.draw(['a', 'b', 'c', 'd', 'e'], 2)}
        self.assertEqual(seen, set('abcde'))
        self.assertEqual(len(judge.draw(list('abcdef'), 3)), 3)


if __name__ == '__main__':
    unittest.main()
