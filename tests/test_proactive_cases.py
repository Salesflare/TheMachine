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

OWN = {'c-en.world': '''owner: Pat Example | tester | en | 2027-01-20T18:00
account: p gmail personal:home pat@home.example
person: air | Air Example | info@air.example
person: inn | Inn Example | desk@inn.example

@x1 p 2027-01-02T10:00 inn>me #inn | Your room
Desk closes at 21:00 on January 15.
@x2 p 2027-01-10T10:00 air>me #air auto | New time
You now land at 22:30 on January 15.
''', 'c-en.key': '''{"id":"x","kind":"right","show":true,"at":"2027-01-10T11:00","change":["x2"],"keys":["x1","x2"],"certain":[{"id":"inn","keys":["x1"],"to":["inn"],"do":"Ask for a late check-in."}],"maybe":[],"not":[],"half":"Without the time."}
''', 'own_adapter.py': '''import run
def play(app, part, now, ask):
    with app.store.connect() as db:
        ids = [r[0] for r in db.execute('SELECT id FROM events ORDER BY id')]
    run.noted(5, 6)
    run.showed('Flight moved', 'Lands at 22:30', [ids[1]], [{'to': 'desk@inn.example', 'text': 'Late check-in please', 'sure': True, 'event_ids': [ids[0]]}])
'''}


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

    def test_a_set_and_an_adapter_of_ones_own(self):
        with tempfile.TemporaryDirectory() as folder:
            for name, text in OWN.items():
                (Path(folder) / name).write_text(text)
            env = {**os.environ, 'PYTHONPATH': folder, 'OPENAI_BASE_URL': 'http://127.0.0.1:9', 'OPENAI_API_KEY': 'none'}
            done = subprocess.run([sys.executable, str(RUN), '--part', 'c', '--with', 'own_adapter', '--set', folder, '--languages', 'en', '--out', f'{folder}/out.json'],
                                  env=env, capture_output=True, text=True)
            self.assertEqual(done.returncode, 0, done.stderr[-3000:])
            got = json.loads((Path(folder) / 'out.json').read_text())['summary']
            self.assertEqual((got['right among shown'], got['certain consequences found'], got['tokens in and out']), ([1, 1], [1, 1], [5, 6]), got)


if __name__ == '__main__':
    unittest.main()
