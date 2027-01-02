"""The made-up Admin of evals/paid (30 suppliers, 14 months, three currencies): what add_up_payments says to each of its forty questions, asked with the
right companies and days, is what the payments themselves come to. No model."""
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class Sums(unittest.TestCase):
    def test_every_sum_is_right(self):
        ran = subprocess.run([sys.executable, str(ROOT / 'evals/paid/run.py'), '--fixed'], capture_output=True, text=True, timeout=500)
        self.assertEqual(ran.returncode, 0, ran.stdout[-5000:] + ran.stderr[-3000:])
        self.assertIn('40 of 40 sums are right', ran.stdout)


if __name__ == '__main__':
    unittest.main()
