"""Vectors from a program on this computer instead of a server (embeddings.Helper): started when needed, ended when quiet."""
import os
import stat
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from machine.search import embeddings as emb

FAKE = f'''#!{sys.executable}
import json, os, sys, time
for line in sys.stdin:
    ask = json.loads(line)
    if ask['texts'] == ['slow']: time.sleep(30)
    if ask['texts'] == ['die']: sys.exit(1)
    if ask['texts'] == ['odd']: print('nonsense', flush=True); continue
    print(json.dumps({{'id': 1, 'vectors': [[float(len(t)), float(os.getpid())] for t in ask['texts']]}}), flush=True)
'''


class Program(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(); self.addCleanup(folder.cleanup)
        program = Path(folder.name) / 'program'; program.write_text(FAKE); program.chmod(program.stat().st_mode | stat.S_IXUSR)
        self.settings = {'program': str(program), 'file': 'model', 'model': 'm', 'dims': 2}
        for helper in (emb.SEARCHES, emb.BACKGROUND):
            self.addCleanup(helper.rest)

    def ask(self, *texts, timeout=10):
        return emb.request(self.settings, list(texts), timeout)

    def test_a_block_with_a_program_turns_it_on(self):
        self.assertIsNotNone(emb.settings({'embeddings': self.settings}))
        self.assertIsNone(emb.settings({'embeddings': {**self.settings, 'enabled': False}}))

    def test_searches_share_one_and_the_background_has_its_own(self):
        first, second = self.ask('one'), self.ask('three')
        self.assertEqual((first[0][0], second[0][0], first[0][1]), (3.0, 5.0, second[0][1]))
        with emb.background():
            self.assertNotEqual(self.ask('one')[0][1], first[0][1])

    def test_it_ends_when_quiet_and_starts_again(self):
        with patch.object(emb.Helper, 'IDLE', 0.05):
            pid = self.ask('one')[0][1]
            deadline = time.monotonic() + 5
            while emb.SEARCHES.child and time.monotonic() < deadline:
                time.sleep(0.01)
        with emb.SEARCHES.lock:  # it has ended, not only begun to
            self.assertIsNone(emb.SEARCHES.child)
        with self.assertRaises(ProcessLookupError):
            os.kill(int(pid), 0)
        self.assertNotEqual(self.ask('one')[0][1], pid)

    def test_a_failure_has_its_class_and_the_next_call_works(self):
        for text, error, timeout in (('slow', 'timeout', 0.2), ('die', 'unreachable', 10), ('odd', 'bad_response', 10)):
            with self.subTest(text), self.assertRaisesRegex(emb.EmbeddingError, f'^{error}$'):
                self.ask(text, timeout=timeout)
            self.assertEqual(self.ask('one')[0][0], 3.0)
        self.settings['program'] += '-not-there'
        with self.assertRaisesRegex(emb.EmbeddingError, '^unreachable$'):
            self.ask('one')


if __name__ == '__main__':
    unittest.main()
