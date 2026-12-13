"""The counters on top of To-dos and the rare celebration (machine/store/done_tally.py): what counts as done by the owner
and in one click, the owner's day and week, and the daily threshold and roll, checked with seeded random streams."""
import datetime as dt
import random
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))
import machine.main as machine_main  # noqa: E402
from machine.store import decision_rows, done_tally  # noqa: E402
from pinned import pinned  # noqa: E402

# A Sunday evening in Brussels (the clock's zone in tests is the app's default, Europe/Amsterdam)
SUNDAY = '2026-12-13T20:00:00+00:00'


class Rolls(unittest.TestCase):
    def test_the_threshold_is_four_to_eight_and_each_comes(self):
        seen = Counter(done_tally.day_plan(random.Random(n))['at'] for n in range(3000))
        self.assertEqual(sorted(seen), [4, 5, 6, 7, 8])
        self.assertTrue(all(c > 450 for c in seen.values()), seen)  # about 600 each

    def test_sixty_percent_and_twenty_after_a_day_that_had_one(self):
        n = 5000
        wins = sum(done_tally.day_plan(random.Random(i))['wins'] for i in range(n)) / n
        after = sum(done_tally.day_plan(random.Random(i), True)['wins'] for i in range(n)) / n
        self.assertAlmostEqual(wins, 0.6, delta=0.03)
        self.assertAlmostEqual(after, 0.2, delta=0.03)

    def test_yesterday_changes_only_the_odds(self):
        for i in range(200):
            plain, after = done_tally.day_plan(random.Random(i)), done_tally.day_plan(random.Random(i), True)
            self.assertEqual((plain['at'], plain['variant']), (after['at'], after['variant']))
            self.assertTrue(plain['wins'] or not after['wins'])  # a win at 20% is a win at 60%

    def test_the_variants_follow_their_weights(self):
        names = [name for name, _ in done_tally.VARIANTS]
        self.assertTrue(8 <= len(names) <= 12)
        self.assertEqual(len(set(names)), len(names))
        n = 20000
        seen = Counter(done_tally.day_plan(random.Random(i))['variant'] for i in range(n))
        total = sum(w for _, w in done_tally.VARIANTS)
        for name, weight in done_tally.VARIANTS:
            self.assertAlmostEqual(seen[name] / n, weight / total, delta=0.015, msg=name)
        self.assertLess(seen['gold'], seen['confetti'] / 5)  # some are rare

    def test_the_same_day_gives_the_same_answer_on_every_reload(self):
        day, counts = dt.date(2026, 12, 13), {dt.date(2026, 12, 12): 9}
        self.assertEqual(done_tally.plan('abc', day, counts), done_tally.plan('abc', day, counts))
        days = [day + dt.timedelta(days=i) for i in range(60)]
        self.assertNotEqual({str(done_tally.plan('abc', d, {})) for d in days}, {str(done_tally.plan('abc', days[0], {}))})

    def test_a_day_after_one_that_celebrated_rolls_at_twenty_percent(self):
        day, checked = dt.date(2026, 12, 13), 0
        for n in range(300):
            seed, yesterday = f's{n}', day - dt.timedelta(days=1)
            if not done_tally.plan(seed, yesterday, {}):
                continue  # yesterday's roll lost: nothing to reach
            reached = {yesterday: 8}  # the most a threshold asks for
            expect = done_tally.day_plan(done_tally.day_rng(seed, day), True)
            self.assertEqual(done_tally.plan(seed, day, reached), {'at': expect['at'], 'variant': expect['variant']} if expect['wins'] else None)
            plain = done_tally.day_plan(done_tally.day_rng(seed, day))
            self.assertEqual(done_tally.plan(seed, day, {}), {'at': plain['at'], 'variant': plain['variant']} if plain['wins'] else None)
            checked += 1
        self.assertGreater(checked, 100)

    def test_over_many_days_about_one_in_two_busy_days_celebrates(self):
        start, wins, days = dt.date(2026, 1, 1), 0, 400
        counts = {start + dt.timedelta(days=i): 10 for i in range(-10, days)}  # busy every day: every threshold reached
        for i in range(days):
            wins += bool(done_tally.plan('fixed', start + dt.timedelta(days=i), counts))
        # alternating 60% and 20%: the long-run share is 0.6 / (1 + 0.6 - 0.2) = 0.43
        self.assertAlmostEqual(wins / days, 0.43, delta=0.07)


class Counts(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        self.n = 0

    def todo(self, status='prepared'):
        sid = f'{self.n:016x}'
        self.n += 1
        with self.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,?,?,'[]','[]',?,?)",
                       (sid, 'k' + sid, 'A to-do', 'Body', status, '2026-12-01T10:00:00+00:00'))
        return sid

    def sent(self, sid, by='dashboard'):
        """An approved step on sid went out: the approval (by its source), the job, and the to-do closing as sent."""
        job, approval = 'job' + sid, 'ap' + sid
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            decision_rows.write(db, approval, sid, 'send', '', by, who=decision_rows.AS_NAMED)
            db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id) "
                       "VALUES(?,?,'r1','{}','sent',?,?,?,?,'')", (job, sid, SUNDAY, SUNDAY, approval, by))
            self.store._decide(db, sid, 'complete', 'Sent', 'sent:' + job, 'assistant')

    def tally(self):
        return self.store.done_tally()

    @pinned(SUNDAY)
    def test_mark_done_and_an_approved_send_count_and_only_a_clean_send_is_one_click(self):
        self.store.decide(self.todo(), 'complete', '', 'd1', 'dashboard')       # Mark done
        self.sent(self.todo())                                                 # sent as prepared
        asked = self.todo()
        self.store.decide(asked, 'other', 'Shorter', 'c1', 'dashboard')        # Ask for changes first
        self.sent(asked)
        edited = self.todo()
        with self.store.connect() as db:
            db.execute("INSERT INTO draft_edits(id,suggestion_id,old_revision,new_revision,kind,before_body,after_body,source,created_at) "
                       "VALUES('e1',?,'r0','r1','email','a','b','dashboard',?)", (edited, SUNDAY))
        self.sent(edited)
        t = self.tally()
        self.assertEqual((t['day'], t['week_of'], t['today'], t['week'], t['one_click']), ('2026-12-13', '2026-12-07', 4, 4, 1))

    @pinned(SUNDAY)
    def test_what_closed_without_the_owner_does_not_count(self):
        self.store.decide(self.todo(), 'reject', '', 'r1', 'dashboard')        # Not needed
        self.store.decide(self.todo(), 'complete', 'Looks done', 'handled:x', 'handled')  # it closed by itself
        self.store.decide(self.todo(), 'complete', '', 'f1', 'fleet')          # a teammate's Done
        self.sent(self.todo(), by='auto')                                      # an automation sent it
        t = self.tally()
        self.assertEqual((t['today'], t['week'], t['one_click']), (0, 0, 0))

    def test_today_and_the_week_are_the_owners_own(self):
        with pinned('2026-12-07T06:00:00+00:00') as pin:  # Monday 07:00 in Brussels
            self.store.decide(self.todo(), 'complete', '', 'mon', 'dashboard')
            pin.move(hours=-7.5)  # Sunday 23:30 in Brussels: last week
            self.store.decide(self.todo(), 'complete', '', 'sun', 'dashboard')
            pin.move(hours=17.5)  # Monday 17:00 in Brussels
            t = self.tally()
            self.assertEqual((t['today'], t['week']), (1, 1))
            pin.move(days=1)
            t = self.tally()
            self.assertEqual((t['day'], t['today'], t['week']), ('2026-12-08', 0, 1))

    @pinned(SUNDAY)
    def test_undo_takes_it_off_again(self):
        sid = self.todo()
        self.store.decide(sid, 'complete', '', 'd1', 'dashboard')
        self.assertEqual(self.tally()['today'], 1)
        self.store.decide(sid, 'undo', '', 'u1', 'dashboard')
        self.assertEqual(self.tally()['today'], 0)

    @pinned(SUNDAY)
    def test_the_seed_is_kept_so_the_day_stays_the_same(self):
        self.assertIsNone(self.tally()['cheer'])      # the status only reads: no seed before the first done
        with self.store.connect() as db:
            self.assertIsNone(done_tally.stored_seed(db))
        self.store.decide(self.todo(), 'complete', '', 'd1', 'dashboard')
        with self.store.connect() as db:
            kept = done_tally.stored_seed(db)
            self.assertTrue(kept)
            self.assertEqual(done_tally.seed(db), kept)
        first = self.tally()['cheer']
        self.assertEqual(self.tally()['cheer'], first)
        self.assertEqual(first, done_tally.plan(kept, dt.date(2026, 12, 13), {dt.date(2026, 12, 13): 1}))


if __name__ == '__main__':
    unittest.main()
