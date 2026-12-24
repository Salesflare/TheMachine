"""Vectors from the program on this computer instead of a server (embeddings.Helper): started when needed, ended when quiet, and
on its own terms: only with the flag or a block that names it."""
import os
import re
import stat
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from machine.search import embeddings as emb, local

FAKE = f'''#!{sys.executable}
import json, os, resource, sys, time
for line in sys.stdin:
    ask = json.loads(line)
    if ask['texts'] == ['slow']: time.sleep(30)
    if any('die' in text for text in ask['texts']): sys.exit(1)
    if ask['texts'] == ['odd']: print('nonsense', flush=True); continue
    if ask['texts'] == ['drip']:
        while True: print('[', end='', flush=True); time.sleep(.01)
    if ask['texts'] == ['none']: print('{{"vectors": [[null, 1]]}}', flush=True); continue
    if ask['texts'] == ['zero']: print('{{"vectors": [[0, 0]]}}', flush=True); continue
    if ask['texts'] == ['few']: print(json.dumps({{'vectors': []}}), flush=True); continue
    if ask['texts'] == ['limit']: time.sleep(.2); print(json.dumps({{'vectors': [resource.getrlimit(resource.RLIMIT_DATA)]}}), flush=True); continue
    print(json.dumps({{'id': 1, 'vectors': [[float(len(t)), float(os.getpid())] for t in ask['texts']]}}), flush=True)
'''


@unittest.skipIf(os.name == 'nt', 'on Windows The Machine runs in WSL')
class Program(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(); self.addCleanup(folder.cleanup)
        program = Path(folder.name) / 'program'; program.write_text(FAKE); program.chmod(program.stat().st_mode | stat.S_IXUSR)
        self.settings = {'program': str(program), 'file': 'model', 'model': 'm', 'dims': 2}
        for helper in (emb.SEARCHES, emb.BACKGROUND):
            self.addCleanup(helper.rest)

    def ask(self, *texts, timeout=10):
        return emb.request(self.settings, list(texts), timeout)

    def test_the_persons_own_block_goes_first_and_the_flag_fills_in(self):
        self.assertIsNotNone(emb.settings({'embeddings': self.settings}))
        with patch.object(local, 'settings', return_value=self.settings) as came:
            self.assertEqual(emb.settings({'meaning_search': True}), self.settings)
            came.reset_mock()
            for own in ({'url': 'http://127.0.0.1:9'}, {'url': 'http://127.0.0.1:9', 'enabled': False}, {**self.settings, 'enabled': False}, {}):
                self.assertEqual(emb.settings({'meaning_search': True, 'embeddings': own}), own if 'url' in own and 'enabled' not in own else None)
            came.assert_not_called()
        self.assertIsNone(emb.settings({}))
        self.assertIsNone(emb.settings(None))

    def test_one_place_says_where_vectors_come_from(self):
        """embeddings.settings: a module that reads the block itself misses the program that comes with the flag. Only
        local.py reads it too, for whether the owner chose one of their own."""
        root = Path(__file__).resolve().parent.parent
        reads = re.compile(r'''(?:\.get\(|\[)['"]embeddings['"]''')
        code = [*root.glob('*.py'), *(root / 'machine').rglob('*.py')]
        self.assertEqual(sorted(str(f.relative_to(root)) for f in code if reads.search(f.read_text(encoding='utf-8'))),
                         ['machine/search/embeddings.py', 'machine/search/local.py'])

    def test_searches_share_one_and_the_background_has_its_own(self):
        first, second = self.ask('one'), self.ask('three')
        self.assertEqual((first[0][0], second[0][0], first[0][1]), (3.0, 5.0, second[0][1]))
        with emb.background():
            self.assertNotEqual(self.ask('one')[0][1], first[0][1])

    @unittest.skipUnless(sys.platform == 'linux', 'only Linux can limit another process')
    def test_its_own_memory_has_a_ceiling(self):
        self.assertEqual(self.ask('limit'), [[emb.Helper.MEMORY] * 2])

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
        for text, error, timeout in (('slow', 'timeout', 0.2), ('die', 'ended', 10), ('odd', 'bad_response', 10), ('few', 'bad_response', 10),
                                     ('none', 'bad_response', 10), ('zero', 'no_vector', 10), ('drip', 'timeout', 0.3)):
            with self.subTest(text), self.assertRaisesRegex(emb.EmbeddingError, f'^{error}$'):
                self.ask(text, timeout=timeout)
            self.assertEqual(self.ask('one')[0][0], 3.0)
        self.settings['program'] += '-not-there'
        with self.assertRaisesRegex(emb.EmbeddingError, '^unreachable$'):
            self.ask('one')

    def test_one_that_does_not_read_holds_nobody_longer_than_asked(self):
        Path(self.settings['program']).write_text(f'#!{sys.executable}\nimport time\ntime.sleep(30)\n')
        began = time.monotonic()
        with self.assertRaisesRegex(emb.EmbeddingError, '^timeout$'):
            self.ask('x' * (1 << 20), timeout=0.5)  # more than a pipe holds
        self.assertLess(time.monotonic() - began, 10)
        self.assertIsNone(emb.SEARCHES.child)

    def test_a_text_it_ends_on_is_set_aside_and_the_rest_goes_on(self):
        done, failed = emb.embed_isolating(self.settings, [1, 2, 3, 4], ['one', 'two', 'die', 'four'])
        self.assertEqual(([row for row, _ in done], failed), ([1, 2, 4], [(3, 'ended')]))
        with self.assertRaisesRegex(emb.EmbeddingError, '^ended$'), patch.object(emb, 'embed', side_effect=emb.EmbeddingError('ended')):
            emb.blame(self.settings, [], failed)  # nothing goes through at all: it's the program, no message's fault


if __name__ == '__main__':
    unittest.main()
