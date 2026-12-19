"""The Machine watch face (mobile/android/watchface): one robot at a time. Each mood draws a single animated robot
layer; stacking a greeting over an idle loop once showed two robots' arms at the same time when the face replayed
the greeting. Every robot image the face names exists."""
from pathlib import Path
import re
import unittest

FACE = Path(__file__).parent.parent / 'mobile' / 'android' / 'watchface' / 'src' / 'main' / 'res'


class WatchFaceTest(unittest.TestCase):
    def setUp(self):
        self.xml = (FACE / 'raw' / 'watchface.xml').read_text()

    def test_one_animated_robot_per_mood(self):
        branches = re.findall(r'<(Compare|Default)\b[^>]*>(.*?)</\1>', self.xml, re.S)
        self.assertGreaterEqual(len(branches), 4)
        for _, body in branches:
            self.assertLessEqual(body.count('<PartAnimatedImage'), 1, body[:200])

    def test_robot_images_exist(self):
        names = set(re.findall(r'resource="(robot_[a-z_]+)"', self.xml))
        self.assertTrue(names)
        for name in names:
            self.assertTrue((FACE / 'drawable-nodpi' / f'{name}.webp').is_file(), name)


if __name__ == '__main__':
    unittest.main()
