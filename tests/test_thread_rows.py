"""A conversation's messages are found by the conversation's own index, not by a pass over the whole account, and a very
long conversation is still walked in time order; both ways read the same rows (machine/store/thread_rows.py). A trigger
routine's look for changed messages reads an index too (routine_triggers.UPDATED). And a worker says where its CPU went
(machine/timing.py StepCpu)."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import machine.main as machine_main
from machine.routines import triggers as routine_triggers
from machine import table_names, timing
from machine.app import action_runs, history as history_app
from machine.app.follow_ups import newer_activity
from machine.meetings import meeting_notes
from machine.store import conversation, events as event_store, thread_rows

KINDS = {'gmail.message': ('mail', 'thread_id'), 'slack.message': ('slack', 'channel_id'), 'whatsapp.message': ('wa', 'chat_id'),
         'linkedin.message': ('li', 'conversation_id')}


class ThreadRowsTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.store = machine_main.Store(Path(folder.name) / 'events.sqlite')
        rows = []
        for n in range(240):
            kind = list(KINDS)[n % 4]
            account, key = KINDS[kind]
            where = ('D' if kind == 'slack.message' else 't') + str(n // 4 % 5)
            rows.append((account, f's{n}', kind, f'2026-11-{1 + n // 24:02d}T{n % 24:02d}:00:00+00:00', 'Hi', 'Hello', json.dumps({
                key: where, 'message_ts': f'{n}.1', 'from': 'Kai <kai@north.example>'}), f'h{n}', '2026-11-20T00:00:00+00:00'))
        with self.store.connect() as db:
            db.executemany('INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) VALUES(?,?,?,?,?,?,?,?,?)', rows)

    def anchors(self, db):
        return [db.execute('SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE kind=? ORDER BY id LIMIT 1 OFFSET 25', (k,)).fetchone() for k in KINDS]

    def test_both_ways_read_the_same_messages(self):
        with self.store.connect() as db:
            def read():
                return [([r['id'] for r in conversation.conversation_ids(db, a, 'before')], [r['id'] for r in conversation.conversation_ids(db, a, 'after')],
                         newer_activity(db, [a['id']])) for a in self.anchors(db)]
            by_key = read()
            with mock.patch.object(thread_rows, 'SHORT', -1):
                self.assertEqual(read(), by_key)
        self.assertTrue(all(before and after and newer for before, after, newer in by_key), by_key)

    def test_a_short_conversation_is_found_by_its_key(self):
        with self.store.connect() as db:
            for (side, key, by_key), sql in conversation._SIDE_SQL.items():
                plan = ' '.join(r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql, ('a', 'k', 'k', 'v', 'x', 'x', 1, 5)))
                self.assertEqual('events_account_time' in plan, not by_key, (side, key, plan))
                self.assertNotIn('SCAN events', plan)

    def test_an_answer_in_a_thread_is_found_by_the_thread(self):
        """Not by the index on kind and time that mail and Slack have, which walks every later message."""
        plans = []
        with self.store.connect() as db:
            class Spy:
                def execute(self, sql, params=()):
                    if 'e.occurred_at>?' in sql:
                        plans.append(' '.join(r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql, params)))
                    return db.execute(sql, params)
            for a in self.anchors(db):
                newer_activity(Spy(), [a['id']])
        self.assertEqual(len(plans), len(KINDS))
        for plan, index in zip(plans, ('events_thread_id', 'events_channel', 'events_chat', 'events_conversation')):
            self.assertIn(index, plan)

    def test_no_table_or_whole_account_is_read_without_statistics(self):
        """The app never runs ANALYZE, so SQLite guesses. A thread's replies, a conversation's days and a meeting's notes
        are found by an index all the same, and in the same order."""
        plans = []
        with self.store.connect() as db:
            self.assertIsNone(db.execute("SELECT 1 FROM sqlite_master WHERE name='sqlite_stat1'").fetchone())

            class Spy:
                def execute(self, sql, params=()):
                    plans.append(' '.join(r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql, params)))
                    return db.execute(sql, params)
            for a in self.anchors(db):
                event_store.conversation_ids(Spy(), a, '2026-11-01', '2026-11-30', 50)
                event_store.conversation_ids(Spy(), a, '2026-11-01', '2026-11-30', 50, 'before')
            meeting_notes.for_event(Spy(), 1, '2026-11-04')
            self.assertEqual({r[0] for r in db.execute('SELECT id FROM ' + table_names.ACCOUNTS)}, {a for a, _ in KINDS.values()})
        for plan in plans:
            self.assertIn('INDEX events_', plan)
            self.assertNotIn('SCAN events', plan)
        self.assertEqual([p for p in plans if 'events_account_time' in p], plans[-1:])  # the meeting's, by its few days
        self.assertIn('occurred_at>? AND occurred_at<?', plans[-1])

    def test_the_look_for_changed_messages_reads_an_index(self):
        trigger = {'kinds': ['gmail.message'], 'when': 'mail comes in'}
        with self.store.connect() as db:
            db.execute("UPDATE events SET version=2,ingested_at='2026-11-21T00:00:00+00:00' WHERE id=1")
            watch = {'seen': 240, 'looked': '2026-11-20T12:00:00+00:00'}
            self.assertTrue(routine_triggers.updated(db, trigger, ['mail'], watch))
            db.execute('UPDATE events SET history=1 WHERE id=1')
            self.assertFalse(routine_triggers.updated(db, trigger, ['mail'], watch))  # history never starts a run
            plan = ' '.join(r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + routine_triggers.SCOPE + routine_triggers.UPDATED, ('["mail"]', '["gmail.message"]', 9, 'x')))
        self.assertIn('events_signal_counts', plan)


class StepCpuTests(unittest.TestCase):
    def test_a_worker_says_where_its_cpu_went(self):
        clock, cpu = [0.0], [0.0]
        with mock.patch.object(timing.time, 'monotonic', lambda: clock[0]), mock.patch.object(timing.time, 'thread_time', lambda: cpu[0]), \
                mock.patch.object(timing.LOG, 'info') as info:
            steps = timing.StepCpu('review')
            steps.begin()
            with steps.step('review'):
                cpu[0] += 3
            cpu[0] += 1
            steps.begin()
            info.assert_not_called()
            clock[0] += timing.STEP_CPU_SECONDS
            steps.begin()
            line = info.call_args[0]
            self.assertEqual(line[0] % line[1:], 'worker cpu worker=review seconds=600 rounds=2 cpu=4.0s parts=review:3.0,other:1.0')

    def said(self, app, worker, part, spend):
        """The parts on the worker's line after two rounds ten minutes apart; spend(cpu) goes in place of the step `part`."""
        clock, cpu, rounds = [10_000.0], [0.0], [0]

        class Two:
            def wait(self, _seconds):
                clock[0] += timing.STEP_CPU_SECONDS
                rounds[0] += 1
                return rounds[0] > 2
        app.stop = Two()
        setattr(app, part, lambda *_a, **_k: spend(cpu))
        with mock.patch.object(timing.time, 'monotonic', lambda: clock[0]), mock.patch.object(timing.time, 'thread_time', lambda: cpu[0]), \
                mock.patch.object(timing.LOG, 'info') as info:
            getattr(app, worker + '_worker')()
        lines = [c[0][0] % c[0][1:] for c in info.call_args_list if c[0][0].startswith('worker cpu')]
        self.assertEqual(len(lines), 1)
        self.assertIn(f'worker={worker} seconds=600 rounds=1 ', lines[0])
        return lines[0].rpartition('parts=')[2]

    def test_the_follow_and_history_workers_say_it_too(self):
        def spend(cpu):
            cpu[0] += 2
            return False

        class Follow(action_runs.ActionRunsApp):
            pass
        for name in ('owed', 'held', 'promise', 'handled', 'done_elsewhere', 'style', 'bounce', 'follow_up'):
            setattr(Follow, name + '_step', lambda self: None)
        self.assertEqual(self.said(Follow.__new__(Follow), 'follow', 'style_step', spend), 'style:2.0,other:0.0')

        class History(history_app.HistoryApp):
            history_wait = lambda self, current=None: None
            history_gaps = lambda self, current: True
        with mock.patch.object(history_app, 'lowest_priority'):
            self.assertEqual(self.said(History.__new__(History), 'history', 'history_bounces', spend), 'bounces:2.0,other:0.0')


if __name__ == '__main__':
    unittest.main()
