"""What `assistant busy` and a switch of OpenClaw count as going on: the app's background runs and our engine's, never one that
was cut off or that still waits for its turn. Made-up rows in a real, empty database."""
import contextlib
import datetime as dt
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import cli  # noqa: E402
import machine.main as machine_main  # noqa: E402
from machine import timeutil  # noqa: E402
from machine import openclaw_switch  # noqa: E402
from machine.store import runtime_items  # noqa: E402
from scripts import release  # noqa: E402


def ago(minutes):
    return (timeutil.clock() - dt.timedelta(minutes=minutes)).isoformat()


class Going(unittest.TestCase):
    def setUp(self):
        self.path = Path(self.enterContext(tempfile.TemporaryDirectory())) / 'events.sqlite'
        self.store = machine_main.Store(self.path)

    def sql(self, statement, *args):
        with self.store.connect() as db:
            db.execute(statement, args)

    def run_row(self, table, ident, status, minutes=0, attempts=1):
        self.sql(f'INSERT INTO {table}(run_id,status,started_at,updated_at,attempts) VALUES(?,?,?,?,?)', ident, status, ago(minutes), ago(minutes), attempts)

    def routine(self, ident, admitted):
        self.sql("INSERT INTO routine_runs(id,routine_id,period,version,state,started_at,admitted_at) VALUES(?,?,'now:1',1,'running',?,?)", ident, ident, ago(0), admitted)

    def engine(self, ident, kind, minutes=0):
        with self.store.connect() as db:
            runtime_items.open_run(db, ident, ident, kind, None, None, ago(minutes))

    def busy(self):
        out, code = io.StringIO(), 0
        with contextlib.redirect_stdout(out):
            try:
                cli.cmd_busy({'database': str(self.path)}, mock.Mock(json=True))
            except SystemExit as error:
                code = error.code
        found = json.loads(out.getvalue())
        self.assertEqual(code, 3 if found['busy'] else 0)
        return {name: [row['id'] for row in rows] for name, rows in found.items() if name != 'busy' and rows}

    def switch_waits(self):
        with self.store.connect() as db:
            return bool(openclaw_switch.running(db))

    def test_nothing(self):
        self.assertEqual((self.busy(), self.switch_waits()), ({}, False))

    def test_each_background_run_is_named(self):
        self.run_row('review_runs', 'review', 'recovering')
        self.run_row('profile_runs', 'profile', 'running')
        self.run_row('profile_runs', 'sent', 'starting')
        self.routine('routine', ago(1))
        self.assertEqual(self.busy(), {'review_runs': ['review'], 'profile_runs': ['profile', 'sent'], 'routine_runs': ['routine']})
        self.assertTrue(self.switch_waits())

    def test_what_waits_for_its_turn_or_was_cut_off_is_not_running(self):
        self.run_row('profile_runs', 'queued', 'starting', attempts=0)
        self.routine('waiting', None)
        self.routine('cut-off', ago(50))
        self.run_row('review_runs', 'cut-off', 'running', 50)
        self.run_row('profile_runs', 'cut-off', 'running', 50)
        self.run_row('review_runs', 'over', 'ok')
        self.assertEqual((self.busy(), self.switch_waits()), ({}, False))

    def test_our_engines_runs_are_named_once_and_while_they_move(self):
        self.run_row('review_runs', 'review', 'running')
        self.engine('review', 'review')
        self.engine('chat', 'preparation', 40)
        self.assertEqual(self.busy(), {'review_runs': ['review']})  # the chat's app was killed 40 minutes ago
        self.sql("INSERT INTO runtime_items(session,run_id,item,at) VALUES('chat','chat','{}',?)", ago(1))
        self.assertEqual(self.busy(), {'review_runs': ['review'], 'engine_runs': ['chat']})
        self.sql("UPDATE runtime_runs SET status='ok'")
        self.assertEqual(self.busy(), {'review_runs': ['review']})

    def test_the_line_of_a_run_without_a_to_do(self):
        self.run_row('review_runs', 'review', 'running')
        with contextlib.redirect_stdout(io.StringIO()) as out, self.assertRaises(SystemExit):
            cli.cmd_busy({'database': str(self.path)}, mock.Mock(json=False))
        self.assertRegex(out.getvalue(), r'^  review_runs +running +review\n$')


class Update(unittest.TestCase):
    def busy(self, *codes):
        waits = []
        with mock.patch.object(release.subprocess, 'run', side_effect=[subprocess.CompletedProcess([], code) for code in codes]):
            return release.busy(tries=3, sleep=waits.append), len(waits)

    def test_the_update_waits_for_a_run_to_end_and_not_for_good(self):
        self.assertEqual(self.busy(0), (False, 0))
        self.assertEqual(self.busy(3, 0), (False, 1))
        self.assertEqual(self.busy(3, 3, 3), (True, 2))


if __name__ == '__main__':
    unittest.main()
