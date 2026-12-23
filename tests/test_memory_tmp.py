"""CI's temporary files in memory (scripts/ci_memory_tmp.py): the command runs as it would without it, its files are gone
after, too many of them stop it with a clear error, and a server short of memory uses the disk."""
import contextlib
import importlib.util
import io
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / 'scripts' / 'ci_memory_tmp.py'
spec = importlib.util.spec_from_file_location('ci_memory_tmp', SCRIPT)
tmp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tmp)


@unittest.skipIf(os.name == 'nt', 'our runners are Linux')
class MemoryTmp(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.place = Path(self.temp.name) / 'place'; self.place.mkdir()
        self.said = Path(self.temp.name) / 'said'

    def go(self, code, **options):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            status = tmp.main([sys.executable, '-c', code, str(self.said)], place=str(self.place),
                              **{'free': lambda: 9999, 'pause': 0.05, **options})
        return status, out.getvalue()

    WHERE = 'import sys, tempfile, pathlib; pathlib.Path(sys.argv[1]).write_text(tempfile.gettempdir()); '

    def test_the_command_gets_the_folder_its_result_stands_and_nothing_is_left(self):
        for status in (0, 1, 3):
            got, out = self.go(self.WHERE + f'open(tempfile.gettempdir() + "/x", "w").write("x"); sys.exit({status})')
            self.assertEqual(got, status)
            self.assertTrue(self.said.read_text().startswith(str(self.place) + '/tests.'))
            self.assertEqual(list(self.place.iterdir()), [])
            self.assertNotIn('::error', out)

    def test_too_many_files_stop_it_with_an_error_that_says_so(self):
        started = time.monotonic()
        status, out = self.go('import tempfile, time; open(tempfile.gettempdir() + "/big", "wb").write(b"x" * 3 * 2**20); time.sleep(60)', limit=2)
        self.assertEqual(status, 1)
        self.assertLess(time.monotonic() - started, 30)
        self.assertRegex(out, r'::error::.* took 3 MB of memory, more than the 2 MB limit')
        self.assertEqual(list(self.place.iterdir()), [])

    def test_a_server_short_of_memory_uses_the_disk(self):
        status, out = self.go(self.WHERE + 'sys.exit(0)', free=lambda: tmp.FREE_MB - 1)
        self.assertEqual(status, 0)
        self.assertNotIn(str(self.place), self.said.read_text())
        self.assertIn('::notice::Temporary files on disk', out)

    def test_memory_that_cannot_be_read_counts_as_none(self):
        self.assertEqual(tmp.free_mb(self.temp.name + '/missing'), 0)


if __name__ == '__main__':
    unittest.main()
