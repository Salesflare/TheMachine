"""The marketplace skills' eval (evals/marketplace-skills/), as far as code settles it: no model. It runs in a home of its
own, so this computer's Machine never reaches a model, and its frozen set is the one its results are about."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
EVAL = ROOT / 'evals' / 'marketplace-skills'
HELD = EVAL / 'held-out'


class Fence(unittest.TestCase):
    def run_in(self, home, code):
        return subprocess.run([sys.executable, '-c', f'import sys; sys.path.insert(0, {str(EVAL)!r}); import run; from pathlib import Path\n{code}'],
                              env={'HOME': home, 'PATH': '/usr/bin:/bin'}, capture_output=True, text=True, timeout=120)

    def test_the_computers_own_machine_is_never_read(self):
        with tempfile.TemporaryDirectory() as home:
            user = Path(home, '.openclaw', 'workspace', 'USER.md')
            user.parent.mkdir(parents=True)
            user.write_text('Name: Somebody Real')
            own = self.run_in(home, "print(Path.home())")
            self.assertEqual(own.returncode, 0, own.stderr)
            self.assertNotEqual(own.stdout.strip(), home)  # the app looks under this one
            caught = self.run_in(home, f'print(open({str(user)!r}).read())')
            self.assertEqual((caught.returncode, caught.stdout), (3, ''))

    def test_the_fence_is_up_before_the_app_is_imported(self):
        text = (EVAL / 'run.py').read_text(encoding='utf-8')
        self.assertLess(text.index('sys.addaudithook(fenced)'), text.index('import skill_package'))
        self.assertLess(text.index('sys.addaudithook(fenced)'), text.index('import test_ai_access'))


class Limit(unittest.TestCase):
    def test_a_skills_test_stops_at_its_limit_over_all_its_runs(self):
        with tempfile.TemporaryDirectory() as home:
            said = subprocess.run([sys.executable, '-c', f"""import sys; sys.path.insert(0, {str(EVAL)!r}); import run
ledger = {str(Path(home, 'kept.json'))!r}
one = run.Spend('a-skill', 1000, ledger)
first = one.hold({{'max_output_tokens': 500}})
try: one.hold({{'max_output_tokens': 500}}); print('passed')
except run.Stopped: print('stopped')
one.settle(first, {{'input_tokens': 700, 'output_tokens': 100}})
print(run.Spend('a-skill', 1000, ledger).total(), run.Spend('another', 1000, ledger).total())
try: run.Spend('a-skill', 1000, ledger).hold({{'max_output_tokens': 300}}); print('passed')
except run.Stopped: print('stopped')"""], env={'HOME': home, 'PATH': '/usr/bin:/bin'}, capture_output=True, text=True, timeout=60)
        self.assertEqual(said.stdout.split(), ['stopped', '800', '0', 'stopped'], said.stderr)


class TheSet(unittest.TestCase):
    def test_every_file_is_frozen(self):
        frozen = dict(reversed(line.split()) for line in (EVAL / 'FROZEN').read_text().splitlines())
        self.assertEqual(frozen, {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in HELD.glob('*.json')})

    def test_every_skill_but_the_core_one_was_tested_and_has_its_requests(self):
        wanted = {name for case in json.loads((HELD / 'activation.json').read_text()) for name in case['want'] or []}
        for folder in sorted((ROOT / 'claude-plugin' / 'skills').glob('*/')):
            self.assertIn(folder.name, wanted)
            if folder.name != 'the-machine':
                cases = json.loads((HELD / f'{folder.name}.json').read_text())
                self.assertEqual(len({c['id'] for c in cases}), len(cases))
                self.assertTrue(all(c['points'] for c in cases))
                self.assertIn(f'### {folder.name} (', (EVAL / 'README.md').read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
