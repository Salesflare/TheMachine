"""The OpenClaw side of test_own_loop_eval.py: a real Gateway with our plugin against the same scripted model, with each way it can
have its tools. Needs OPENCLAW_PACKAGE_DIR (CI has it)."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tests'))
import test_engine_tool_lists  # noqa: E402
import test_own_loop_eval as ours  # noqa: E402


class OpenClawTest(ours.Arms):
    @unittest.skipUnless(ours.OPENCLAW, 'no OpenClaw here')
    def test_openclaw_with_the_same_tool(self):
        self.arm('openclaw')

    @unittest.skipUnless(ours.OPENCLAW, 'no OpenClaw here')
    def test_openclaw_with_every_tool(self):
        rows, calls = self.arm('openclaw', '--tools', 'full')
        self.assertEqual({row['tools'] for row in rows}, {'full'})
        self.assertNotIn('assistant_signals', calls[0]['names'])
        there = calls[0]['offered']
        self.assertGreater(len(there), 40, 'OpenClaw writes its list of tools another way now: read it again (test_engine_tool_lists.offered)')
        self.assertEqual(test_engine_tool_lists.unaccounted('preparation', there), [], 'new tools in OpenClaw: say in test_engine_tool_lists.py what our own engine does instead')

    @unittest.skipUnless(ours.OPENCLAW, 'no OpenClaw here')
    def test_openclaw_with_every_tool_and_ours_in_view(self):
        _, calls = self.arm('openclaw', '--tools', 'direct')
        self.assertIn('assistant_signals', calls[0]['names'])


if __name__ == '__main__':
    unittest.main()
