"""test_plan_failures.py for a sign-in that ends: before the work, during it, and one that can't be renewed. Its own file, so
that neither comes near the time a test file may take."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import test_plan_failures as plan  # noqa: E402


class SignIn(plan.Failures):
    SOME = ('ended', 'ended before', 'renew 400')


if __name__ == '__main__':
    unittest.main()
