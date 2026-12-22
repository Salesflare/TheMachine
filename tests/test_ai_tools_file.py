"""ai_tools.json is what a connected AI gets from this code: the hosted service copies it (scripts/ai_tools.py)."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'scripts')]
import ai_tools  # noqa: E402


class AiToolsFile(unittest.TestCase):
    def test_it_is_what_a_connected_ai_gets(self):
        self.assertEqual(ai_tools.compared(ai_tools.FILE.read_text(encoding='utf-8')), ai_tools.compared(ai_tools.make()),
                         'ai_tools.json is behind the tools: run python3 scripts/ai_tools.py and commit the file')


if __name__ == '__main__':
    unittest.main()
