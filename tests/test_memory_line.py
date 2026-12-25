"""The hourly line on what the service holds in memory (machine/memory_line.py)."""
import ctypes
import platform
import re
import sys
import unittest
from unittest.mock import patch

from machine import memory_line
from machine.search import embeddings

MB = 1 << 20
GLIBC = sys.platform == 'linux' and platform.libc_ver()[0] == 'glibc'


class MemoryLine(unittest.TestCase):
    @unittest.skipUnless(GLIBC, 'glibc only')
    def test_what_is_in_use_and_what_was_given_back_are_told_apart(self):
        before = memory_line._heap()
        kept = [bytes(2000) for _ in range(20_000)]  # some 40 MB in pieces glibc hands out itself
        held = memory_line._heap()
        self.assertGreater(held[0] - before[0], 30 * MB)
        last = bytes(2000)  # the newest piece stays, so what is below it is not given back to the system
        del kept
        after = memory_line._heap()
        self.assertLess(after[0] - before[0], 10 * MB)
        self.assertGreater(after[1] - held[1], 30 * MB, 'glibc keeps it')
        del last

    @unittest.skipUnless(sys.platform == 'linux', 'reads /proc')
    def test_the_line_has_numbers_only(self):
        class Kept:
            def held(self):
                return 72 * MB
        with patch.dict(embeddings.INDEXES, {('a private/path', 'a model', 256): Kept()}, clear=True):
            said = memory_line.line()
        self.assertRegex(said, r'^resident=\d+MB swapped=\d+MB used=(\d+MB|-) freed=(\d+MB|-) mapped=(\d+MB|-) index=72MB threads=\d+$')
        self.assertGreater(int(re.search(r'resident=(\d+)', said)[1]), 5)

    def test_what_cannot_be_told_is_a_dash(self):
        with patch.object(sys, 'platform', 'darwin'), patch.object(ctypes, 'CDLL') as libc, patch('builtins.open', side_effect=FileNotFoundError):
            said = memory_line.line()
        libc.assert_not_called()
        self.assertTrue(said.startswith('resident=- swapped=- used=- freed=- mapped=- index='), said)
        with patch.object(sys, 'platform', 'linux'), patch.object(ctypes, 'CDLL', return_value=object()):  # an older glibc, or musl
            self.assertEqual(memory_line._heap(), (None, None, None))

    def test_once_an_hour_and_an_error_never_stops_the_upkeep(self):
        hourly, at = memory_line.Hourly(), [100.0]
        with patch.object(memory_line.time, 'monotonic', lambda: at[0]), patch.object(memory_line, 'line', return_value='x') as line:
            for at[0], times in ((100.0, 1), (700.0, 1), (3699.0, 1), (3700.0, 2), (4300.0, 2)):
                hourly.step()
                self.assertEqual(line.call_count, times, at[0])
            line.side_effect = ValueError
            at[0] = 9000.0
            with self.assertLogs(memory_line.LOG, 'INFO') as said:
                hourly.step()
        self.assertEqual(said.records[0].getMessage(), 'app memory error=ValueError')


if __name__ == '__main__':
    unittest.main()
