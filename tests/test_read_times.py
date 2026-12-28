"""The databases' last-read time is left out (machine/store/read_times.py): once per file, by another program, and a
computer that can't do it goes on as before."""
import os
import sqlite3
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from machine.store import read_times


@unittest.skipUnless(os.uname().sysname == 'Linux', 'Linux only')
class ReadTimes(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(); self.addCleanup(folder.cleanup)
        self.path = Path(folder.name).resolve() / 'events.sqlite'
        self.db = sqlite3.connect(self.path); self.addCleanup(self.db.close)
        self.db.execute('PRAGMA journal_mode=WAL')
        self.db.execute('CREATE TABLE t(x)')
        read_times._DONE.clear()

    def asked(self, *paths):
        with mock.patch.object(subprocess, 'run', return_value=mock.Mock(returncode=0)) as run:
            read_times.leave(paths or [self.path])
        return [call.args[0] for call in run.call_args_list]

    def test_each_file_once_and_again_after_a_restore(self):
        files = [str(self.path) + end for end in ('', '-wal', '-shm')]
        self.assertEqual(self.asked(self.path, self.path.with_name('none.sqlite')), [['chattr', '+A', '--', *files]])
        self.assertEqual(self.asked(), [])
        other = self.path.with_name('other')
        other.write_bytes(b'')
        os.replace(other, self.path)
        self.assertEqual(self.asked(), [['chattr', '+A', '--', files[0]]])

    def test_a_computer_that_cannot_goes_on(self):
        for wrong in (FileNotFoundError('chattr'), subprocess.TimeoutExpired('chattr', 30)):
            read_times._DONE.clear()
            with mock.patch.object(subprocess, 'run', side_effect=wrong):
                read_times.leave([self.path])

    def test_the_locks_and_the_data_stay(self):
        self.db.execute('BEGIN IMMEDIATE')
        self.db.execute('INSERT INTO t VALUES(1)')
        read_times.leave([self.path])  # for real, where this disk can
        check = "import sqlite3,sys;d=sqlite3.connect(sys.argv[1],timeout=0,isolation_level=None);d.execute('BEGIN IMMEDIATE')"
        from sys import executable
        busy = subprocess.run([executable, '-c', check, str(self.path)], capture_output=True, text=True)
        self.assertIn('locked', busy.stderr)
        self.db.commit()
        self.assertEqual(self.db.execute('SELECT x FROM t').fetchall(), [(1,)])


if __name__ == '__main__':
    unittest.main()
