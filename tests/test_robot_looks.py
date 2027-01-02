"""What the robot can do, how far and how long: one plain list, brand/robot-looks.json, that every robot of his follows. The page
has it in its own script (dashboard/robot-eyes.js); the watch's copy is compared here too, the desktop app's when it has one."""
import json
import re
import unittest
from pathlib import Path
from unittest import mock

from machine import browser, feature_flags, turn_steps
from machine.app import wear, workers
from machine.config import BRAND_ASSETS

ROOT = Path(__file__).resolve().parents[1]
LOOKS = json.loads((ROOT / 'brand/robot-looks.json').read_text(encoding='utf-8'))
MODEL = json.loads((ROOT / 'brand/robot-model.json').read_text(encoding='utf-8'))


def webp_size(data):
    """Width and height out of a WebP with see-through parts (VP8X)"""
    return tuple(int.from_bytes(data[at:at + 3], 'little') + 1 for at in (24, 27))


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

    def test_the_watch_has_the_same_list_and_pictures(self):
        res = ROOT / 'mobile/android/wear/src/main/res'
        self.assertEqual((res / 'raw/robot_looks.json').read_bytes(), (ROOT / 'brand/robot-looks.json').read_bytes())
        code = (ROOT / 'mobile/android/wear/src/main/java/computer/themachine/app/wear/Robot.kt').read_text(encoding='utf-8')
        sheets = dict(re.findall(r'"([a-z-]+)" to R\.drawable\.(\w+)', code))
        for name, drawable in sheets.items():
            self.assertEqual((res / f'drawable-nodpi/{drawable}.webp').read_bytes(), (ROOT / f'brand/{name}.webp').read_bytes(), name)
        # A hand up is for a message he starts himself: the watch has no place for that yet
        drawn = {picture for pose, x in LOOKS['poses'].items() if pose != 'hand' for picture, *_ in filter(None, (x['picture'], x.get('way')))}
        self.assertEqual(drawn | {'robot-eyes'}, set(sheets))

    def test_every_picture_of_a_pose_is_served(self):
        for name, pose in LOOKS['poses'].items():
            for picture, *_ in filter(None, (pose['picture'], pose.get('way'))):
                self.assertTrue(BRAND_ASSETS[f'/brand/{picture}.webp'].is_file(), f'{name}: {picture}')
        self.assertTrue(BRAND_ASSETS['/brand/robot-eyes.webp'].is_file())

    def test_the_one_from_the_model_has_a_sheet_and_numbers_for_every_picture(self):
        code = (ROOT / 'dashboard/robot-model.js').read_text(encoding='utf-8')
        self.assertEqual(json.loads(re.search(r'^const ROBOT_MODEL=(\{.*?\});$', code, re.S | re.M)[1]), MODEL)
        self.assertEqual(set(MODEL['poses']), set(LOOKS['poses']), 'the same poses as without the switch')
        sheets = {name: max([4, *(cell for act in pose['acts'] for cell, _ in act)]) + 1 + bool(pose.get('bits')) for name, pose in MODEL['poses'].items() if 'acts' in pose}
        sheets |= {'calm': 2, **dict.fromkeys(MODEL['direct'], 4)}
        self.assertEqual(set(MODEL['at']), set(sheets))
        for name, cells in sheets.items():
            self.assertEqual(webp_size(BRAND_ASSETS[f'/brand/him-{name}.webp'].read_bytes()), (cells * 320, 268), name)
            self.assertEqual(len(MODEL['at'][name]), cells - bool(MODEL['poses'].get(name, {}).get('bits')), name)
        for name, pose in MODEL['poses'].items():
            self.assertIn(pose.get('face', 'calm'), MODEL['faces'], name)
            self.assertIn(pose.get('as', 'calm'), MODEL['poses'], name)
            self.assertEqual('bits' in pose, 'stir' in pose, name)
        self.assertLess(sum(BRAND_ASSETS[f'/brand/him-{name}.webp'].stat().st_size for name in sheets), 550_000, 'all of a talk')
        # Small he has every picture where the other sheet has it
        small = LOOKS['small']
        self.assertEqual(webp_size(BRAND_ASSETS['/brand/him-small.webp'].read_bytes()), webp_size(BRAND_ASSETS[f"/brand/{small['picture']}.webp"].read_bytes()))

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

    def test_an_older_watch_reads_where_a_new_one_searches(self):
        for look, told in (('search', {'look': 'read', 'sees': 'search'}), ('type', {'look': 'type'})):
            machine = mock.Mock(preparation_progress=lambda _: {'steps': [{'title': 'Searching memory', 'look': look}]})
            self.assertEqual({k: v for k, v in wear.WearApp._wear_doing(machine, 'x').items() if k != 'step'}, told)

    def test_he_compares_only_with_several_things_in_front_of_him(self):
        for found, look in (([{'todos': [1, 2]}], 'compare'), ([{'todos': [1]}, {'events': [1]}], 'compare'), ([{'todos': [1]}], 'think'), ([{}], 'think')):
            seen = []
            with turn_steps.showing(lambda words, look: seen.append(look)):
                turn_steps.going_through(found)
            self.assertEqual(seen, [look], found)

    def test_off_until_switched_on_and_taken_without_a_restart(self):
        self.assertFalse(feature_flags.on({}, 'robot_alive'))
        self.assertIn('robot_alive', workers.LIVE_ENGINE)
        self.assertFalse(feature_flags.on({}, 'robot_model'))
        self.assertFalse(feature_flags.on({'robot_alive': True}, 'robot_model'), 'the other switch never brings him along')
        self.assertIn('robot_model', workers.LIVE_ENGINE)


if __name__ == '__main__':
    unittest.main()
