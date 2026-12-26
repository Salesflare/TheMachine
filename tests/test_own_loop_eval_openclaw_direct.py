"""test_own_loop_eval_openclaw.py with every tool, and ours in view. Its own file: a Gateway of its own takes minutes on a busy server, and a file has ten."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import test_own_loop_eval as ours  # noqa: E402


class OpenClawDirectTest(ours.Arms):
    @unittest.skipUnless(ours.OPENCLAW, 'no OpenClaw here')
    def test_openclaw_with_every_tool_and_ours_in_view(self):
        _, calls = self.arm('openclaw', '--tools', 'direct')
        self.assertIn('assistant_signals', calls[0]['names'])


if __name__ == '__main__':
    unittest.main()
