import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from machine import browser, feature_flags  # noqa: E402
from machine.app import workers  # noqa: E402
from machine.config import BRAND_ASSETS  # noqa: E402


class RobotAtWork(unittest.TestCase):
    def test_every_named_step_is_a_line_a_run_can_say(self):
        said = {*browser.PREPARING_TOOLS.values(), *browser.PREPARING_BROWSER.values(), *browser.PREPARING_ACTIONS.values(),
                *browser.PREPARING_PROGRAMS.values(), *browser.PREPARING_GOG.values(), browser.PREPARING_DRAFT, browser.PREPARING_PDF,
                browser.PREPARING_DOC, browser.PREPARING_RESULT, *browser.PREPARING_AFTER.values()}
        self.assertEqual(set(browser.AT_WORK) - said, set())

    def test_the_rest_thinks_and_the_step_keeps_its_words(self):
        steps = [{'title': browser.PREPARING_START, 'at': None}, {'title': browser.PREPARING_DRAFT, 'at': None}, {'title': 'Something new', 'at': None}]
        self.assertEqual([s['look'] for s in browser.at_work(steps)], ['read', 'type', 'think'])
        self.assertEqual([s['title'] for s in browser.at_work(steps)], [s['title'] for s in steps])

    def test_a_step_that_does_something_says_so_and_a_look_up_or_thinking_never(self):
        does = {t for t in (*browser.AT_WORK, browser.PREPARING_OTHER, browser.PREPARING_THINKING, browser.PREPARING_NEEDS, browser.PREPARING_NEXT, 'Something new')
                if browser.at_work([{'title': t, 'at': None}])[0].get('does')}
        self.assertLessEqual({browser.PREPARING_DRAFT, browser.PREPARING_RESULT, browser.PREPARING_OTHER, 'Working on the page'}, does)
        self.assertFalse([t for t in does if t.startswith(('Reading', 'Searching', 'Looking', 'Going through', 'Checking', 'Opening', 'Thinking', 'Working out'))])

    def test_every_picture_is_served(self):
        css = (ROOT / 'dashboard/todos-at-work.css').read_text(encoding='utf-8')
        names = set(re.findall(r'brand/work-[a-z-]+[.]webp', css))
        self.assertEqual(len(names), 6)
        for name in names:
            self.assertTrue(BRAND_ASSETS['/' + name].is_file(), name)

    def test_the_moods_are_served_and_on_unless_switched_off(self):
        code = (ROOT / 'dashboard/todos-moods.js').read_text(encoding='utf-8') + (ROOT / 'dashboard/todos-moods.css').read_text(encoding='utf-8')
        names = {f'mood-{n}' for n in re.findall(r"mood-(listen|speak|ways|needs|sorry|did|s)(?='|[.]webp)", code)}
        self.assertEqual(names, {'mood-listen', 'mood-speak', 'mood-ways', 'mood-s', 'mood-needs', 'mood-sorry', 'mood-did'})
        for name in names:
            self.assertTrue(BRAND_ASSETS[f'/brand/{name}.webp'].is_file(), name)
        self.assertTrue(feature_flags.on({}, 'robot_moods'))
        self.assertFalse(feature_flags.on({'robot_moods': False}, 'robot_moods'))
        self.assertIn('robot_moods', workers.LIVE_ENGINE)


if __name__ == '__main__':
    unittest.main()
