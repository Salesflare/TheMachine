"""How the to-do runs went per day and engine (machine/run_counts.py), for the hosted health report: whole numbers only."""
import contextlib
import datetime as dt
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from zoneinfo import ZoneInfo

from machine.runs import run_record
from machine import run_counts
from machine.store import runtime_items

TZ, NOW = ZoneInfo('Europe/Brussels'), '2026-12-23T18:00:00+00:00'


class RunCounts(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)
        run_record.ensure(self.db)
        runtime_items.ensure(self.db)
        self.db.executescript('''CREATE TABLE decisions(id TEXT,suggestion_id TEXT,choice TEXT,feedback TEXT,source TEXT,created_at TEXT);
            CREATE TABLE draft_edits(id TEXT,suggestion_id TEXT,after_body TEXT,source TEXT,created_at TEXT);
            CREATE TABLE action_jobs(id TEXT,suggestion_id TEXT,payload TEXT,status TEXT,updated_at TEXT);''')

    def run_of(self, n, todo, at, took=20, status='ok', ours=True, saved=True, kind='preparation'):
        began, ended = f'2026-12-{at}:00+00:00', f'2026-12-{at}:{took:02d}+00:00'
        self.db.execute('INSERT INTO runs(id,kind,suggestion_id,started_at,finished_at,status) VALUES(?,?,?,?,?,?)', (n, kind, todo, began, ended, status))
        if saved:
            self.db.execute("INSERT INTO run_turns(run_id,n,role,text,at,ref) VALUES(?,1,'reply','Secret words to Priya',?,'r')", (n, ended))
        if ours:
            runtime_items.open_run(self.db, n, n, kind, 'included', 'gpt-6.1-terra', began)

    def press(self, todo, choice, at, source='dashboard'):
        self.db.execute('INSERT INTO decisions VALUES(?,?,?,?,?,?)', (f'{todo}{choice}{at}', todo, choice, 'Secret words', source, f'2026-12-{at}:00+00:00'))

    def edit(self, todo, at, source='dashboard'):
        self.db.execute('INSERT INTO draft_edits VALUES(?,?,?,?,?)', (at, todo, 'Secret words', source, f'2026-12-{at}:00+00:00'))

    def sent(self, todo, at, kind='email'):
        self.db.execute('INSERT INTO action_jobs VALUES(?,?,?,?,?)', (at, todo, json.dumps({'kind': kind, 'body': 'Secret words'}), 'sent', f'2026-12-{at}:00+00:00'))

    def report(self):
        return {(e['day'][-2:], e['engine']): {k: v for k, v in e.items() if k not in ('day', 'engine') and v} for e in run_counts.report(self.db, TZ, NOW)}

    def test_runs_per_day_and_engine(self):
        self.run_of('a', 't1', '22T10:00', 10)
        self.run_of('b', 't2', '22T11:00', 30)
        self.run_of('c', 't3', '22T23:30', 50)  # past midnight for the owner
        self.run_of('d', 't4', '23T09:00', status='timed_out', saved=False)
        self.run_of('e', 't5', '23T09:10', 12, saved=False)
        self.run_of('f', 't6', '23T09:20', status='aborted', saved=False)  # the owner stopped it
        self.run_of('g', 't7', '23T09:30', 40, ours=False)
        self.run_of('h', 't8', '10T09:30')  # too long ago
        self.run_of('i', 't9', '23T09:40', kind='review')
        self.assertEqual(self.report(), {('22', 'own'): {'runs': 2, 'median_s': 20, 'slowest_s': 30},
                                         ('23', 'own'): {'runs': 3, 'failed': 1, 'empty': 1, 'median_s': 31, 'slowest_s': 50, 'endings': {'timed_out': 1, 'settled': 1}},
                                         ('23', 'openclaw'): {'runs': 1, 'median_s': 40, 'slowest_s': 40}})

    def test_a_to_do_given_to_openclaw_is_no_failure(self):
        self.run_of('a', 't1', '23T09:00', 7, status='error', saved=False)
        self.db.execute("UPDATE runtime_runs SET status='error',error='handed_over' WHERE id='a'")
        self.run_of('b', 't1', '23T09:01', 40, ours=False)
        self.assertEqual(self.report(), {('23', 'own'): {'handed': 1}, ('23', 'openclaw'): {'runs': 1, 'median_s': 40, 'slowest_s': 40}})

    def test_runs_that_used_the_browser(self):
        self.run_of('a', 't1', '23T09:00')
        self.run_of('b', 't2', '23T09:10')
        self.run_of('c', 't3', '23T09:20', status='error')
        self.run_of('d', 't4', '23T09:30', saved=False)
        for run, tool in (('a', 'read'), ('b', 'browser'), ('b', 'browser'), ('c', 'browser'), ('d', 'browser')):
            self.db.execute("INSERT INTO runtime_calls(run_id,at,tool) VALUES(?,'2026-12-23T09:00:05+00:00',?)", (run, tool))
        ours = self.report()['23', 'own']
        self.assertEqual((ours['runs'], ours['browser'], ours['browser_failed']), (4, 3, 2))

    def test_what_the_owner_did_counts_for_the_last_run_before_it(self):
        self.run_of('a', 't1', '20T10:00', ours=False)
        self.press('t1', 'other', '20T11:00')
        self.run_of('b', 't1', '20T11:01')
        self.edit('t1', '21T09:00')
        self.edit('t1', '21T09:05')  # still typing
        self.edit('t1', '21T09:06', source='agent')
        self.sent('t1', '21T09:10')
        self.run_of('c', 't2', '21T10:00')
        self.sent('t2', '21T10:30')
        self.sent('t2', '21T10:31', kind='merge')
        self.press('t2', 'undo', '21T10:40')
        self.press('t2', 'reject', '21T10:50')
        self.press('t2', 'reject', '21T10:55', source='handled')  # The Machine's own
        self.press('t3', 'reject', '21T10:50')  # no run was ever on it
        found = self.report()
        self.assertEqual(found['20', 'openclaw']['changed'], 1)
        self.assertEqual({k: v for k, v in found['21', 'own'].items() if not k.endswith('_s')},
                         {'runs': 1, 'edited': 1, 'sent': 2, 'sent_as_is': 1, 'undone': 1, 'dismissed': 1})

    def test_whole_numbers_and_nothing_else(self):
        self.run_of('a', 'todo-secret-id', '22T10:00')
        self.press('todo-secret-id', 'reject', '22T11:00')
        self.db.execute("INSERT INTO runtime_calls(run_id,at,tool) VALUES('a','2026-12-22T10:00:05+00:00','held')")
        found = run_counts.report(self.db, TZ, NOW)
        self.assertEqual(found[0]['held'], 1)
        self.assertEqual(set(found[0]), {'day', 'engine', *run_counts.COUNTS})
        self.assertTrue(all(type(v) is int for k, v in found[0].items() if k not in ('day', 'engine')))
        self.assertNotIn('ecret', json.dumps(found))
        self.assertEqual(run_counts.report(sqlite3.connect(':memory:'), TZ, NOW), [])  # an older database

    def test_how_a_run_without_a_result_ended_is_a_code(self):
        for n, status, error in (('a', 'ok', 'not_saved'), ('b', 'ok', None), ('c', 'error', 'provider_error'), ('d', 'error', 'Secret words to Priya'), ('e', 'ok', 'not_saved')):
            self.run_of(n, n, '23T09:00', status=status, saved=False)
            self.db.execute('UPDATE runtime_runs SET error=? WHERE id=?', (error, n))
        self.run_of('f', 'f', '23T10:00', status='failed', saved=False, ours=False)  # OpenClaw's: no code of ours
        self.run_of('g', 'g', '22T10:00')
        self.assertEqual({key: e.get('endings') for key, e in self.report().items()},
                         {('22', 'own'): None, ('23', 'own'): {'not_saved': 2, 'settled': 1, 'provider_error': 1, 'error': 1}, ('23', 'openclaw'): None})

    def test_the_doctor_says_how_each_kind_of_work_went(self):
        self.run_of('a', 't1', '23T10:00', 10)
        self.run_of('b', 't2', '23T11:00', 30)
        self.run_of('c', 't3', '23T12:00', status='error', saved=False)
        self.db.execute("UPDATE runtime_runs SET status='error',error='rate_limited' WHERE id='c'")
        self.run_of('d', 't4', '23T12:10', ours=False)
        self.run_of('e', 't5', '23T12:20', status='error', saved=False)
        self.db.execute("UPDATE runtime_runs SET status='error',error='handed_over' WHERE id='e'")
        self.run_of('f', 't6', '23T12:30', status='aborted')
        self.run_of('g', '', '19T12:00', 50, kind='review')
        self.run_of('h', '', '10T12:00', 50, kind='review')
        self.db.executemany('INSERT INTO model_use VALUES(?,?,?,?,?,?,?,0,0,0,?)', [('2026-12-23', 'review', 'engine', 'x', 'secret-model', 10, 1, 30_000),
                                                                                    ('2026-12-23', 'review', 'gateway', 'x', 'secret-model', 2, 0, 9_000)])
        self.db.commit()
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'events.sqlite'
            with contextlib.closing(sqlite3.connect(path)) as kept:
                self.db.backup(kept)
            lines = list(run_counts.doctor({'database': str(path), 'own_loop': True}, dt.datetime.fromisoformat(NOW)))
            self.assertEqual(list(run_counts.doctor({'database': str(path), 'own_loop': False})), [])
            alone = list(run_counts.doctor({'database': str(path), 'own_loop': True, 'openclaw_off': 'never'}, dt.datetime.fromisoformat(NOW)))
        self.assertIn('to-dos: 3 done', alone[0][1])  # OpenClaw was never here: nothing was done by it
        self.assertEqual([line[1] for line in lines], [
            "The Machine's own engine, last day: to-dos: 2 done (usually 20 s), 1 failed (rate_limited), 1 by OpenClaw; short questions: 9 done (usually 3 s), 1 failed, 2 by OpenClaw",
            "The Machine's own engine, last 7 days: to-dos: 2 done (usually 20 s), 1 failed (rate_limited), 1 by OpenClaw; new messages: 1 done (usually 50 s); "
            'short questions: 9 done (usually 3 s), 1 failed, 2 by OpenClaw'])
        self.assertNotIn('ecret', str(lines))
        self.assertEqual({line[0] for line in lines}, {'✓'})


if __name__ == '__main__':
    unittest.main()
