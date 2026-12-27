"""What the AI work used (machine/store/model_use.py): one-shots per purpose and day, each call of a run in our engine, no
content in either, and what goes after its days."""
import datetime as dt
import sqlite3
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine.help import chat as help_chat  # noqa: E402
import model_service  # noqa: E402
from machine.engine import runner  # noqa: E402
from machine.store import model_use  # noqa: E402
import test_own_loop  # noqa: E402
from test_own_loop import FakeModel, calls, says  # noqa: E402


class OneShots(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'events.sqlite'
        self.db = sqlite3.connect(self.path)
        self.addCleanup(self.db.close)
        model_use.ensure(self.db)
        self.db.commit()

    def test_a_day_of_one_purpose_is_one_row(self):
        used = {'provider': 'included', 'model': 'small', 'input': 10, 'cached': 90, 'output': 5}

        def turn(config, text, model, thinking, timeout, usage, purpose, on_text, asked, way, work):
            way.append('gateway')
            if text == 'no':
                raise help_chat.Unavailable('x')
            usage.append(used)
            return 'yes'
        config = {'database': str(self.path), 'own_loop': True}
        with mock.patch.object(model_service, '_turn', turn):
            for text in ('yes', 'yes', 'no'):
                try:
                    model_service.run(config, text, purpose='first_pass')
                except help_chat.Unavailable:
                    pass
        rows = self.db.execute('SELECT purpose,way,model,calls,failed,input,cached,output FROM model_use ORDER BY failed').fetchall()
        self.assertEqual(rows, [('first_pass', 'gateway', 'small', 2, 0, 20, 180, 10), ('first_pass', 'gateway', '-', 1, 1, 0, 0, 0)])

    def test_a_busy_or_missing_database_never_stops_an_answer(self):
        self.db.execute('BEGIN IMMEDIATE')
        model_use.one_shot({'database': str(self.path), 'own_loop': True}, 'x', 'key', True, {}, 1)
        self.db.rollback()
        gone = self.path.with_name('none.sqlite')
        model_use.one_shot({'database': str(gone), 'own_loop': True}, 'x', 'key', True, {}, 1)
        model_use.one_shot({}, 'x', 'key', True, {}, 1)
        self.assertFalse(gone.exists())
        self.assertEqual(self.db.execute('SELECT count(*) FROM model_use').fetchone()[0], 0)

    def test_nothing_is_written_without_our_engine(self):
        model_use.one_shot({'database': str(self.path), 'own_loop': False}, 'x', 'key', True, {}, 1)
        self.assertEqual(self.db.execute('SELECT count(*) FROM model_use').fetchone()[0], 0)

    def test_the_night(self):
        now = dt.datetime(2026, 12, 22, 3, tzinfo=dt.timezone.utc)
        for purpose, tokens in (('small_one', 5), ('first_pass', 500)):
            self.db.execute('INSERT INTO model_use VALUES(?,?,?,?,?,1,0,?,0,1,1)', ('2026-12-21', purpose, 'key', 'p', 'm', tokens))
        way = types.SimpleNamespace(provider='p', model='m', effort=None)
        for days in (1, 91):
            model_use.asked(self.db, 'run', (now - dt.timedelta(days=days)).isoformat(), way, {'usage': {'input': 10, 'cached': 4, 'output': 1}})
        with self.assertLogs('personal-assistant', 'INFO') as log:
            self.assertEqual(model_use.nightly(self.db, now), 1)
        self.assertEqual([line.split('purpose=')[1].split()[0] for line in log.output], ['first_pass', 'small_one'])
        self.assertEqual(self.db.execute('SELECT input,cached FROM runtime_calls').fetchall(), [(6, 4)])


class Runs(test_own_loop.Base):
    def test_each_call_with_its_time(self):
        self.slow = 0.05
        runs = runner.Runner(self.app(FakeModel(503, [calls('events', 1, event_ids=[1], q='Dana')], [says('About Dana.')])), self.engine)
        runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
        self.assertEqual(self.wait(runs)['status'], 'ok')
        with self.connect() as db:
            db.row_factory = sqlite3.Row
            rows = [dict(row) for row in db.execute('SELECT * FROM runtime_calls ORDER BY id')]
        self.assertEqual([(r['tool'], r['model'], r['error'], r['input'], r['output']) for r in rows],
                         [('', 'fake-model', 'provider_error', None, None), ('', 'fake-model', None, 100, 5), ('assistant_signals', None, None, None, None), ('', 'fake-model', None, 100, 5)])
        self.assertGreaterEqual(rows[2]['whole_ms'], 50)
        self.assertIsNotNone(rows[1]['first_ms'])
        self.assertNotIn('Dana', str(rows))
        self.assertEqual(next(args['tokens_in'] for name, args in self.done if name == 'preparation_run_said'), 200)


del test_own_loop.Base  # its own tests run in their own file
if __name__ == '__main__':
    unittest.main()
