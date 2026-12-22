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
from machine import timing
from machine.app.follow_ups import newer_activity
from machine.store import conversation, thread_rows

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


if __name__ == '__main__':
    unittest.main()
