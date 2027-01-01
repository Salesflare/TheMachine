"""What the robot can do, how far and how long: one plain list, brand/robot-looks.json, that every robot of his follows. The page
has it in its own script (dashboard/robot-eyes.js); the desktop app's and the watch's copies come here too when they have one."""
import json
import re
import unittest
from pathlib import Path

from machine import browser, feature_flags, turn_steps
from machine.app import workers
from machine.config import BRAND_ASSETS

ROOT = Path(__file__).resolve().parents[1]
LOOKS = json.loads((ROOT / 'brand/robot-looks.json').read_text(encoding='utf-8'))


class RobotLooks(unittest.TestCase):
    def test_the_page_has_the_same_list(self):
        code = (ROOT / 'dashboard/robot-eyes.js').read_text(encoding='utf-8')
        self.assertEqual(json.loads(re.search(r'^const ROBOT_LOOKS=(\{.*?\});$', code, re.S | re.M)[1]), LOOKS)

    def test_the_desktop_app_has_the_same_robot(self):
        ui = ROOT / 'desktop/ui'
        self.assertEqual((ui / 'robot-eyes.js').read_bytes(), (ROOT / 'dashboard/robot-eyes.js').read_bytes(), 'copy it again')
        poses = set(re.findall(r"'(\w+)'", re.search(r'him\.pose\((.*?)\) && tries', (ui / 'robot.js').read_text(encoding='utf-8'))[1]))
        self.assertEqual(poses, {'hand', 'think', 'calm'})
        pictures = {p[0] for name in poses for p in (LOOKS['poses'][name]['picture'], LOOKS['poses'][name].get('way')) if p}
        for picture in {'robot-eyes', 'mood-ways', *pictures}:
            self.assertEqual((ui / f'img/{picture}.webp').read_bytes(), (ROOT / f'brand/{picture}.webp').read_bytes(), picture)

    def test_every_picture_of_a_pose_is_served(self):
        for name, pose in LOOKS['poses'].items():
            for picture, *_ in filter(None, (pose['picture'], pose.get('way'))):
                self.assertTrue(BRAND_ASSETS[f'/brand/{picture}.webp'].is_file(), f'{name}: {picture}')
        self.assertTrue(BRAND_ASSETS['/brand/robot-eyes.webp'].is_file())

    def test_small_he_has_every_pose_he_has_there_in_his_sheet(self):
        small = LOOKS['small']
        self.assertTrue(BRAND_ASSETS[f"/brand/{small['picture']}.webp"].is_file())
        self.assertLessEqual({look for _, look in turn_steps.TOOLS.values()} | set(browser.AT_WORK.values()) | {'compare', 'needs', 'sorry', 'calm'}, set(small['poses']))
        self.assertLessEqual(set(small['poses']), set(LOOKS['poses']))
        for name, pose in small['poses'].items():
            self.assertLess(max(pose['at'] + pose.get('many', 1) - 1, pose.get('way', 0) + 2, pose.get('shut', 0)), small['across'] * small['down'], name)

    def test_every_pose_stands_on_his_own_body(self):
        # A pose drawn on another body would make him change size and place at once. Each comes and goes by pictures of its way, or by a jump from case to case
        for name, pose in LOOKS['poses'].items():
            self.assertTrue(name == 'calm' or pose.get('way') or len(pose['case']) == 4 and pose['feet'], name)

    def test_every_look_of_a_step_is_a_pose(self):
        looks = {look for _, look in (*turn_steps.TOOLS.values(), *turn_steps.TALK.values())} | set(browser.AT_WORK.values())
        self.assertLessEqual(looks, set(LOOKS['poses']))
        self.assertIn('search', looks)

    def test_he_compares_only_with_several_things_in_front_of_him(self):
        for found, look in (([{'todos': [1, 2]}], 'compare'), ([{'todos': [1]}, {'events': [1]}], 'compare'), ([{'todos': [1]}], 'think'), ([{}], 'think')):
            seen = []
            with turn_steps.showing(lambda words, look: seen.append(look)):
                turn_steps.going_through(found)
            self.assertEqual(seen, [look], found)

    def test_off_until_switched_on_and_taken_without_a_restart(self):
        self.assertFalse(feature_flags.on({}, 'robot_alive'))
        self.assertIn('robot_alive', workers.LIVE_ENGINE)


if __name__ == '__main__':
    unittest.main()
