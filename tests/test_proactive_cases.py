"""evals/proactive: the held-out set holds together and is the frozen one, and the runner scores three made-up implementations as it
should (evals/proactive/selftest.py). No model."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUN = ROOT / 'evals/proactive/run.py'


class ProactiveCases(unittest.TestCase):
    def play(self, part, mode, language):
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder) / 'out.json'
            env = {**os.environ, 'SELFTEST': mode, 'OPENAI_BASE_URL': 'http://127.0.0.1:9', 'OPENAI_API_KEY': 'none'}
            done = subprocess.run([sys.executable, str(RUN), '--part', part, '--with', 'selftest', '--languages', language, '--out', str(out)], env=env, capture_output=True, text=True)
            self.assertEqual(done.returncode, 0, done.stderr[-3000:])
            return json.loads(out.read_text())['summary']

    def test_the_set_holds_together_and_is_the_frozen_one(self):
        done = subprocess.run([sys.executable, str(RUN), '--check'], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout[-3000:] + done.stderr[-3000:])

    def test_doing_what_the_key_says_scores_full(self):
        for part, language in (('h', 'es'), ('c', 'de'), ('w', 'en')):
            with self.subTest(part):
                got = self.play(part, 'right', language)
                self.assertEqual(got['right among shown'][0], got['right among shown'][1], got)
                self.assertEqual(got['found'][0], got['found'][1], got)
                self.assertEqual((got['silent ones shown'][0], got['doubles'], got['about nothing in the set']), (0, 0, 0), got)

    def test_showing_everything_falls_into_every_trap(self):
        for part, language in (('h', 'de'), ('c', 'pt'), ('w', 'fr')):
            with self.subTest(part):
                got = self.play(part, 'everything', language)
                self.assertGreaterEqual(got['silent ones shown'][0], got['silent ones shown'][1] - 1, got)  # an open to-do again is a double
                if part == 'c':
                    self.assertGreater(got['wrong people written to'], 0, got)
                if part == 'w':
                    self.assertGreater(got['later knowledge in a replay'], 0, got)


if __name__ == '__main__':
    unittest.main()
