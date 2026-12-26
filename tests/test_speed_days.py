"""How fast this Machine's own work went, for the hosted health report (machine/speed_days.py): counts and seconds."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
from machine import speed_days, timing
from machine.app import graph_actions, review_loop
from machine.app.settings_actions import activity_report

DAY, NOW = '2026-12-23', '2026-12-23T20:00:00+00:00'


class SpeedDays(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        speed_days._waiting.clear(); self.addCleanup(speed_days._waiting.clear)
        speed_days._parts.clear(); self.addCleanup(speed_days._parts.clear)

    def report(self):
        with self.store.connect() as db:
            return speed_days.report(db, NOW)

    def test_counts_seconds_longest_and_middle_per_day_added_up_over_the_day(self):
        for seconds in (10, 20):
            speed_days.note('graph', seconds, DAY)
        speed_days.keep(self.store.connect)
        speed_days.note('graph', 60, DAY)
        speed_days.note('slow_list', 7.5, '2026-12-22')
        speed_days.keep(self.store.connect)
        speed_days.keep(self.store.connect)  # nothing new: nothing twice
        found = self.report()
        self.assertEqual([(d['day'], d['what'], d['n'], d['seconds'], d['longest']) for d in found['days']],
                         [('2026-12-22', 'slow_list', 1, 8, 7.5), (DAY, 'graph', 3, 90, 60)])
        self.assertAlmostEqual(found['days'][1]['middle'], 20, delta=1)  # in steps of 5%
        self.assertEqual({k for d in found['days'] for k in d}, {'day', 'what', 'n', 'seconds', 'longest', 'middle'})

    def test_the_slowest_part_of_the_longest_start_of_a_day(self):
        def told():
            speed_days.keep(self.store.connect)
            return [(d['day'], d.get('part'), d.get('part_seconds')) for d in self.report()['days'] if d['what'] == 'context']
        speed_days.start(3, {'files': 1.5, 'base': 1.2}, DAY)
        speed_days.start(11.1, {'base': 9.04, 'files': 1.5}, DAY)
        speed_days.start(5, {'related': 4}, DAY)
        speed_days.start(4, {}, '2026-12-22')  # one put together before: no parts
        self.assertEqual(told(), [('2026-12-22', None, None), (DAY, 'base', 9)])
        speed_days.start(6, {'files': 6}, DAY)  # shorter, later
        speed_days.start(8, {'base': 7}, DAY)
        self.assertEqual(told()[1], (DAY, 'base', 9))
        speed_days.start(20, {'Sam Example': 19}, DAY)  # a name that isn't in the list never leaves
        self.assertEqual(told()[1], (DAY, 'other', 19))
        self.assertEqual([d['what'] for d in self.report()['days']], ['context', 'context'])
        self.assertEqual(self.report()['days'][1]['n'], 6)

    def test_a_part_that_could_not_be_written_is_kept_for_the_next_time(self):
        speed_days.start(11, {'base': 9}, DAY)
        with self.assertRaises(OSError):
            speed_days.keep(lambda: (_ for _ in ()).throw(OSError('locked')))
        speed_days.keep(self.store.connect)
        self.assertEqual(self.report()['days'][0]['part'], 'base')

    def test_a_size_class_never_the_number_of_messages(self):
        speed_days.note('graph', 1, DAY); speed_days.keep(self.store.connect)
        with patch.object(speed_days, 'SIZES', ((3, 'small'), (6, 'medium'))):
            seen = []
            for _ in range(3):
                seen.append(self.report()['size'])
                with self.store.connect() as db:
                    have = db.execute('SELECT count(*) FROM events').fetchone()[0]
                self.messages_from(have, 3)
            seen.append(self.report()['size'])
            self.assertEqual(seen, ['small', 'medium', 'large', 'large'])
            with self.store.connect() as db:
                db.execute('DELETE FROM events WHERE id>2')  # a mailbox removed: its class goes down with it
            self.assertEqual(self.report()['size'], 'small')

    def messages_from(self, start, n):
        with self.store.connect() as db:
            db.executemany('INSERT INTO events(account_id,source_id,kind,occurred_at,ingested_at,title,body,metadata,version,content_hash) '
                           "VALUES('a',?,'gmail.message',?,?,'','','{}',1,'x')", [(str(i), NOW, NOW) for i in range(start, start + n)])

    def test_a_day_older_than_a_week_goes(self):
        speed_days.note('graph', 1, '2026-12-01'); speed_days.keep(self.store.connect)
        speed_days.note('graph', 1, DAY); speed_days.keep(self.store.connect)
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute('SELECT day FROM speed_days')], [DAY])

    def test_what_could_not_be_written_is_kept_for_the_next_time(self):
        speed_days.note('context', 3, DAY)
        with self.assertRaises(OSError):
            speed_days.keep(lambda: (_ for _ in ()).throw(OSError('locked')))
        speed_days.keep(self.store.connect)
        self.assertEqual([d['n'] for d in self.report()['days']], [1])

    def test_a_review_counts_in_its_size_class_only(self):
        with patch.object(speed_days, 'clock', return_value=speed_days.dt.datetime.fromisoformat(NOW)):
            for messages, seconds in ((0, 5), (1, 10), (20, 20), (21, 30), (60, 40), (61, 50), (240, 60)):
                speed_days.review(messages, seconds)
        speed_days.keep(self.store.connect)
        self.assertEqual({d['what']: (d['n'], d['seconds']) for d in self.report()['days']}, {'review_20': (2, 30), 'review_60': (2, 70), 'review_120': (2, 110)})

    def test_a_long_review_also_counts_by_its_first_reason(self):
        self.assertEqual(set(speed_days.LONG), set(review_loop.WHY))  # a new reason goes in both, and in the cloud's list
        self.assertEqual([review_loop.reason(why) for why in ('agent_roles agent_boards ai_included', 'agent_batch_failed ai_own', 'ai_own', '', None)],
                         ['roles', 'failed', None, None, None])
        with patch.object(speed_days, 'clock', return_value=speed_days.dt.datetime.fromisoformat(NOW)):
            for messages, seconds, reason in ((5, 90, 'roles'), (5, 10, None), (0, 80, 'roles'), (5, 70, 'someone@client.example')):
                speed_days.review(messages, seconds, reason)
        speed_days.keep(self.store.connect)
        self.assertEqual({d['what']: (d['n'], d['seconds']) for d in self.report()['days']}, {'review_20': (3, 170), 'long_roles': (1, 90)})

    def test_only_known_kinds_and_plain_seconds(self):
        for what, seconds in (('/api/action sam@client.example', 6), ('graph', -1), ('graph', None)):
            speed_days.note(what, seconds, DAY)
        speed_days.keep(self.store.connect)
        self.assertEqual(self.report(), {})

    def test_a_worker_s_cpu_is_noted_with_its_line(self):
        cpu = timing.StepCpu('fleet')
        cpu.begin()
        with patch.object(timing, 'STEP_CPU_SECONDS', 0):
            cpu.begin()
        self.assertEqual([what for _, what in speed_days._waiting], ['cpu'])

    def test_a_skipped_graph_build_is_no_build(self):
        self.assertEqual(graph_actions.build_ms({'skipped': True}), 0)
        self.assertEqual(graph_actions.build_ms({'passes_ms': {'people': 1200, 'setup': 300}, 'took_ms': 9}), 1500)

    def test_in_the_report_the_agent_already_reads(self):
        speed_days.note('graph', 12, DAY); speed_days.keep(self.store.connect)
        with self.store.connect() as db:
            self.assertEqual(json.loads(json.dumps(activity_report(db, 'UTC', NOW)))['speed'], self.report())


if __name__ == '__main__':
    unittest.main()
