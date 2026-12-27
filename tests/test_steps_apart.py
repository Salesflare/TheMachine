"""Steps that calculate over much of the store, in a process of their own (machine/steps_apart.py): the same answer as here,
read-only, and one that is stopped, busy or can't run leaves the step as it was."""
import contextlib
import json
import os
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from machine import message_seal
from machine import apart, openclaw_cli, steps_apart
from machine.routines import patterns
import test_routine_patterns as made


class StepsApart(made.Base):
    def setUp(self):
        super().setUp()
        for day in made.MONDAYS:
            self.ask(day, 'write the weekly report')
            self.event(day, 'gmail.message', 'Invoice', 'Hi', **{'from': 'Me <me@example.com>', 'to': 'books@example.org', 'labels': ['SENT']})

    def there(self):
        return steps_apart.routine_patterns(self.store, made.TODAY, made.TZ, set())

    def test_the_child_finds_what_looking_here_finds(self):
        with self.store.connect() as db:
            here = patterns.find(db, made.TODAY, made.TZ, set())
        self.assertGreater(len(here), 1, 'something to find')
        self.assertEqual(self.there(), here)
        with self.store.connect() as db:
            db.execute('DELETE FROM suggestions')
            db.execute('DELETE FROM events')
        self.assertEqual(self.there(), [])  # nothing found is an answer: no second look here

    def test_every_step_reads_only(self):
        with contextlib.closing(apart.reading(str(self.store.path), self.store._seal_key, False)) as db:
            for sql in ("INSERT INTO recurring_offers(key) VALUES('x')", 'DELETE FROM events', 'CREATE TABLE x(y)'):
                with self.subTest(sql), self.assertRaises(message_seal.sqlite3.OperationalError):
                    db.execute(sql)

    @contextlib.contextmanager
    def worker(self):
        app = object.__new__(made.machine_main.App)
        app.store, app.config = self.store, {'accounts': [{'id': 'w'}], 'timezone': 'Europe/Brussels'}
        app._routines_jobs_at = app._routines_patterns_at = 0
        app.signed_out_hold = lambda db: False
        with mock.patch('machine.routines.routine_imports.jobs', return_value=[]), self.store.connect() as db:
            yield app, lambda: app.routines_sort_candidate(db, made.T.fromisoformat(made.at(made.TODAY, 12)))

    def test_the_step_takes_the_child_and_never_calculates_here(self):
        with self.worker() as (app, look), mock.patch.object(patterns, 'find') as here:
            kind, item = look()
            self.assertEqual((kind, item['key'].split(':')[0]), ('pattern', 'pattern'))
            here.assert_not_called()
            self.assertIsNone(look())  # six hours to the next look

    def test_where_no_child_runs_it_looks_here(self):
        with self.worker() as (app, look), mock.patch.object(subprocess, 'Popen', side_effect=PermissionError('sandbox')):
            self.assertEqual(look()[0], 'pattern')

    def test_a_busy_slot_leaves_it_for_the_next_look_and_a_stopped_child_for_six_hours(self):
        with self.worker() as (app, look), mock.patch.object(patterns, 'find') as here:
            with openclaw_cli.slot(wait=False), mock.patch.object(openclaw_cli, 'SLOTS', 1), mock.patch.object(openclaw_cli, '_waiting', 1):
                self.assertIsNone(look())
            self.assertEqual(app._routines_patterns_at, 0)
            app._routines_jobs_at = 0
            killed = mock.Mock(returncode=-9)
            killed.communicate.return_value = (b'', b'')
            with mock.patch.object(subprocess, 'Popen', return_value=killed), self.assertLogs('personal-assistant', 'WARNING'):
                self.assertIsNone(look())
            self.assertTrue(app._routines_patterns_at)
            here.assert_not_called()  # the same work here would need the same memory

    @unittest.skipUnless(hasattr(os, 'nice'), 'no priorities here')
    def test_the_child_goes_behind_everything_else(self):
        with mock.patch.object(steps_apart.child_oom, 'raise_score'), mock.patch.object(steps_apart, 'sys'), \
                mock.patch.object(steps_apart, '_loads', return_value={'state': None, 'path': str(self.store.path), 'key': self.store._seal_key,
                                                                      'protected': False, 'step': 'none', 'args': []}), \
                mock.patch.object(steps_apart, '_set_state'), mock.patch.dict(steps_apart.READS, {'none': lambda db: []}), \
                mock.patch.object(os, 'nice') as nice:
            steps_apart.main()
        nice.assert_called_once_with(10)


# The app as its service runs it, on its own main thread with the real signals; its one worker waits for a child that takes a minute
SERVICE = '''
import json, sys, threading
from unittest import mock
import served
from machine import apart
from machine.main import App
folder, slow = sys.argv[1:]
app = App(json.load(open(folder + '/config.json')))
def work(self, *_):
    with mock.patch.object(apart.sys, 'executable', slow):
        try:
            apart.call('machine.steps_apart', dict, 'a slow step', 'step', 60)
        except apart.Stopped:
            pass
with mock.patch.object(App, 'start_workers', lambda self, *_: threading.Thread(target=work, args=(self,), daemon=True).start()):
    app.serve()
'''


@unittest.skipIf(os.name == 'nt', 'a stop comes as a signal here')
class StoppedService(unittest.TestCase):
    def test_a_stopped_service_leaves_no_child_behind(self):
        for how in (signal.SIGTERM, signal.SIGINT):
            with self.subTest(how.name), tempfile.TemporaryDirectory() as tmp:
                folder, slow = Path(tmp), Path(tmp, 'slow')
                slow.write_text(f'#!/bin/sh\necho $$ > {folder}/new && mv {folder}/new {folder}/pid\nexec sleep 60\n')
                slow.chmod(0o700)
                (folder / 'token').write_text('made-up')
                (folder / 'token').chmod(0o600)
                (folder / 'config.json').write_text(json.dumps({'database': str(folder / 'events.sqlite'), 'accounts': [], 'credentials': {'api-token': str(folder / 'token')}, 'port': 0, 'browser_control': False}))
                root = Path(__file__).resolve().parents[1]
                service = subprocess.Popen([sys.executable, '-W', 'ignore', '-c', SERVICE, tmp, str(slow)], cwd=root, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
                                           env={**os.environ, 'HOME': tmp, 'PYTHONPATH': os.pathsep.join((str(root), str(root / 'tests')))}, start_new_session=True)
                self.addCleanup(service.stderr.close)
                self.addCleanup(service.kill)
                until = time.monotonic() + 60
                while not (folder / 'pid').exists() and service.poll() is None and time.monotonic() < until:
                    time.sleep(.05)
                if not (folder / 'pid').exists():
                    service.kill()
                    self.fail('no child started: ' + service.communicate()[1].decode()[-2000:])
                child = int((folder / 'pid').read_text())
                os.kill(child, 0)
                service.send_signal(how)  # to the service alone, as nobody else ends its children on a Mac
                service.wait(30)
                with self.assertRaises(ProcessLookupError, msg='the child ended with the service'):
                    os.kill(child, 0)


if __name__ == '__main__':
    unittest.main()
