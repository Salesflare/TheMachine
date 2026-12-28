"""test_plan_failures.py for a sign-in that ended before the work begins. Its own file, as test_plan_failures_signin.py is."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import test_plan_failures as plan  # noqa: E402


class SignedOut(plan.Failures):
    SOME = ('ended before',)


if __name__ == '__main__':
    unittest.main()
