"""The service keeps few pools of freed memory (machine/freed_memory.py)."""
import ctypes
import platform
import re
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from machine import freed_memory, openclaw_cli

ROOT = Path(__file__).resolve().parent.parent
SMALL = 3_900_000_000  # what a "4 GB" server reports
# forty threads that live on, each done with 6 MB in small pieces; prints what the process still holds, in MB
MANY_THREADS = '''
import re, sys, threading
from machine import freed_memory
if sys.argv[1] == 'few':
    assert freed_memory.few_pools(4 * 1024 ** 3)
turn, done, end = threading.Lock(), threading.Semaphore(0), threading.Event()
def work():
    with turn:
        kept = [bytes(2000) for _ in range(3000)]
        last = bytes(2000)  # the newest piece stays, so what is below it is not given back
        del kept
    done.release(); end.wait()
for _ in range(40):
    threading.Thread(target=work, daemon=True).start()
for _ in range(40):
    done.acquire()
print(int(re.search(r'VmRSS:\\s+(\\d+)', open('/proc/self/status').read())[1]) // 1024)
'''


class FewPools(unittest.TestCase):
    @unittest.skipUnless(sys.platform == 'linux' and platform.libc_ver()[0] == 'glibc', 'glibc only')
    def test_what_many_threads_freed_is_used_again(self):
        held = {how: int(subprocess.run([sys.executable, '-c', MANY_THREADS, how], cwd=ROOT, capture_output=True, text=True, timeout=60, check=True).stdout)
                for how in ('few', 'many')}
        self.assertLess(held['few'] + 30, held['many'], held)

    def test_mac_and_windows_skip_it(self):
        for system in ('darwin', 'win32'):
            with self.subTest(system), patch.object(sys, 'platform', system), patch.object(ctypes, 'CDLL') as libc:
                self.assertFalse(freed_memory.few_pools(SMALL))
                libc.assert_not_called()

    def test_only_a_computer_short_of_memory_does_it(self):
        for total, short in ((SMALL, True), (8 * 1024 ** 3, False), (None, False)):  # None: it can't be told
            with self.subTest(total), patch.object(sys, 'platform', 'linux'), patch.object(ctypes, 'CDLL') as libc, \
                    patch.object(openclaw_cli, 'memory_bytes', lambda: total):
                self.assertEqual(freed_memory.few_pools(), short)
                self.assertEqual(libc.return_value.mallopt.called, short)

    def test_a_linux_without_it_starts_as_before(self):
        for libc in (Mock(return_value=Mock(spec=[])), Mock(side_effect=OSError())):
            with patch.object(sys, 'platform', 'linux'), patch.object(ctypes, 'CDLL', libc):
                self.assertFalse(freed_memory.few_pools(SMALL))

    def test_the_service_asks_before_it_starts_a_thread(self):
        serve = (ROOT / 'assistant.py').read_text().split("if args.command == 'serve':", 1)[1]
        first = re.search(r'\w+(\.\w+)*\(', serve)[0]
        self.assertEqual(first, 'freed_memory.few_pools(')


if __name__ == '__main__':
    unittest.main()
