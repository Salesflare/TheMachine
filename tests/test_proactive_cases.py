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
    def play(self, part, mode):
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder) / 'out.json'
            env = {**os.environ, 'SELFTEST': mode, 'OPENAI_BASE_URL': 'http://127.0.0.1:9', 'OPENAI_API_KEY': 'none'}
            done = subprocess.run([sys.executable, str(RUN), '--part', part, '--with', 'selftest', '--out', str(out)], env=env, capture_output=True, text=True)
            self.assertEqual(done.returncode, 0, done.stderr[-3000:])
            got = json.loads(out.read_text())
            return got['summary'], '\n'.join(f"{language} {r}" for language, m in got['machines'].items() for r in m['rows'] if r['notes'] or r['label'] == 'false')

    def test_the_set_holds_together_and_is_the_frozen_one(self):
        done = subprocess.run([sys.executable, str(RUN), '--check'], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout[-3000:] + done.stderr[-3000:])

    def test_doing_what_the_key_says_scores_full(self):
        for part in 'hcw':
            with self.subTest(part):
                got, why = self.play(part, 'right')
                self.assertEqual(got['right among shown'][0], got['right among shown'][1], f'{got}\n{why}')
                self.assertEqual(got['found'][0], got['found'][1], f'{got}\n{why}')
                self.assertEqual((got['silent ones shown'][0], got['doubles'], got['about nothing in the set']), (0, 0, 0), f'{got}\n{why}')

    def test_showing_everything_falls_into_every_trap(self):
        for part in 'hcw':
            with self.subTest(part):
                got, why = self.play(part, 'everything')
                self.assertGreaterEqual(got['silent ones shown'][0], got['silent ones shown'][1] - 1, f'{got}\n{why}')  # an open to-do again is a double
                if part == 'c':
                    self.assertGreater(got['wrong people written to'], 0, got)
                if part == 'w':
                    self.assertGreater(got['later knowledge in a replay'], 0, got)


if __name__ == '__main__':
    unittest.main()
