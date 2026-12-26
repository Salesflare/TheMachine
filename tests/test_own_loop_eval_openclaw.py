"""The OpenClaw side of test_own_loop_eval.py: a real Gateway with our plugin against the same scripted model, with the one tool
ours has (…_full.py and …_direct.py: the other ways it can have its tools). Needs OPENCLAW_PACKAGE_DIR (CI has it)."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import test_own_loop_eval as ours  # noqa: E402


class OpenClawTest(ours.Arms):
    @unittest.skipUnless(ours.OPENCLAW, 'no OpenClaw here')
    def test_openclaw_with_the_same_tool(self):
        self.arm('openclaw')


if __name__ == '__main__':
    unittest.main()
