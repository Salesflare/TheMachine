"""test_plan_failures.py for a sign-in that ends during the work, and one that can't be renewed; one that ended before it is in
test_plan_failures_signed_out.py. Files of their own, so that none comes near the time a test file may take."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import test_plan_failures as plan  # noqa: E402


class SignIn(plan.Failures):
    SOME = ('ended', 'renew 400')


if __name__ == '__main__':
    unittest.main()
