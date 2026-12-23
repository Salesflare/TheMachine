"""The Machine watch face (mobile/android/watchface): one robot at a time. Each mood draws a single animated robot
layer; stacking a greeting over an idle loop once showed two robots' arms at the same time when the face replayed
the greeting. Every robot image the face names exists."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import unittest

FACE = Path(__file__).parent.parent / 'mobile' / 'android' / 'watchface' / 'src' / 'main' / 'res'



def decoded(data):
    """A WebP's size in memory: width x height x 4 x frames."""
    chunks, i = [], 12
    while i + 8 <= len(data):
        size = int.from_bytes(data[i + 4:i + 8], 'little')
        chunks.append((data[i:i + 4], data[i + 8:i + 8 + size]))
        i += 8 + size + (size & 1)
    kind, head = chunks[0]
    if kind == b'VP8X':
        w, h = (int.from_bytes(head[k:k + 3], 'little') + 1 for k in (4, 7))
    elif kind == b'VP8L':
        bits = int.from_bytes(head[1:5], 'little')
        w, h = (bits & 0x3fff) + 1, (bits >> 14 & 0x3fff) + 1
    else:
        w, h = (int.from_bytes(head[k:k + 2], 'little') & 0x3fff for k in (6, 8))
    return w * h * 4 * max(1, sum(kind == b'ANMF' for kind, _ in chunks))


class WatchFaceTest(unittest.TestCase):
    def setUp(self):
        self.xml = (FACE / 'raw' / 'watchface.xml').read_text()

    def test_one_animated_robot_per_mood(self):
        branches = re.findall(r'<(Compare|Default)\b[^>]*>(.*?)</\1>', self.xml, re.S)
        self.assertGreaterEqual(len(branches), 4)
        for _, body in branches:
            self.assertLessEqual(body.count('<PartAnimatedImage'), 1, body[:200])

    def test_always_on_shows_the_mood_of_the_lit_robot(self):
        """Always-on once drew the same awake robot whatever the mood, also while the lit one slept: each mood's branch
        has its lit robot and its own still, at the same place and size, and only one of the two shows in each mode."""
        slot = re.search(r'<ComplicationSlot slotId="0".*?</ComplicationSlot>', self.xml, re.S).group(0)
        self.assertEqual(re.findall(r'expression="(\w+)"', re.sub(r'<Parameter[^>]*>', '', slot)), ['needsYou', 'preparing', 'allDone'])
        branches = re.findall(r'<(Compare|Default)\b[^>]*>(.*?)</\1>', slot, re.S)
        moods = [('robot_calm_hello', 'calm'), ('robot_busy_idle', 'busy'), ('robot_happy_hello', 'happy'), ('robot_sleepy_idle', 'sleepy')]
        self.assertEqual(len(branches), len(moods))
        for (_, body), (lit, mood) in zip(branches, moods):
            branch = ET.fromstring(f'<b>{body}</b>')
            shown = {'lit': [], 'ambient': []}
            for group in branch:  # the branch's own groups, each switched by a mode Variant
                variant = group.find('Variant')
                self.assertEqual((variant.get('mode'), variant.get('target')), ('AMBIENT', 'alpha'))
                images = [(i.get('resource'), tuple(part.get(k) for k in ('x', 'y', 'width', 'height')))
                          for part in group.iter() for i in part if i.tag in ('Image', 'AnimatedImage')]
                if group.get('alpha', '255') != '0':
                    shown['lit'] += images
                if variant.get('value') != '0':
                    shown['ambient'] += images
                    self.assertFalse(list(group.iter('PartAnimatedImage')))
            place = ('22', '12', '150', '150')
            self.assertEqual(shown, {'lit': [(lit, place)], 'ambient': [(f'robot_ambient_{mood}', place)]})
            self.assertEqual('[COMPLICATION.TEXT]' in body, mood in ('calm', 'busy'))  # the to-do count, also while it works

    def test_always_on_without_any_data_still_has_a_robot(self):
        """Before the app's first answer the slot draws nothing: a still behind it shows, and each mood's own covers it."""
        behind = self.xml.index('<Group name="ambient_no_data" x="150" y="212" width="150" height="150" alpha="0">')
        self.assertLess(behind, self.xml.index('<ComplicationSlot slotId="0"'))
        cover = ('<PartDraw x="22" y="12" width="150" height="150"><Rectangle x="0" y="0" width="150" height="150">'
                 '<Fill color="#ff000000" /></Rectangle></PartDraw><PartImage x="22" y="12" width="150" height="150">'
                 '<Image resource="robot_ambient_')
        self.assertEqual(self.xml.count(cover), 4)

    def test_working_on_a_to_do_shows_busy_one_minute_in_four(self):
        """While a Do it ran the face showed one thinking robot without the count, all day for someone who uses Do it a
        lot: it stays as when it needs you, with the count, and is busy one minute in four."""
        self.assertIn('<Expression name="needsYou">[COMPLICATION.RANGED_VALUE_MAX] &lt; 10.005 || ([COMPLICATION.RANGED_VALUE_MAX] '
                      '&lt; 10.015 &amp;&amp; [MINUTE] % 4 != 0)</Expression>', self.xml)

    def test_the_pictures_leave_the_watch_room(self):
        """Every picture decoded, all frames. 100032 went from 61 to 102 MB: Google's check still passed it (100 MB lit,
        10 MB always-on, after cropping), and on a Pixel Watch the robot and rings no longer came back after always-on."""
        lit = ambient = 0
        for name in set(re.findall(r'resource="(\w+)"', self.xml)):
            file = FACE / 'drawable-nodpi' / f'{name}.webp'
            if file.is_file():
                size = decoded(file.read_bytes())
                lit += size
                ambient += size if 'ambient' in name else 0
        self.assertGreater(lit, 10e6)  # the count sees the clips
        self.assertLess(lit, 62e6)
        self.assertLess(ambient, 2e6)

    def test_no_app_here_is_backed_up(self):
        """Android copies an app's data to the owner's cloud backup unless its manifest says no."""
        manifests = sorted(FACE.parents[3].glob('*/src/main/AndroidManifest.xml'))
        self.assertGreaterEqual(len(manifests), 3)
        for manifest in manifests:
            application = ET.parse(manifest).getroot().find('application')
            self.assertEqual(application.get('{http://schemas.android.com/apk/res/android}allowBackup'), 'false', manifest)

    def test_robot_images_exist(self):
        names = set(re.findall(r'resource="(robot_[a-z_]+)"', self.xml))
        self.assertTrue(names)
        for name in names:
            self.assertTrue((FACE / 'drawable-nodpi' / f'{name}.webp').is_file(), name)

    def test_robot_slot_box_holds_everything_it_draws(self):
        """Watches clip a slot's drawing to its BoundingBox (the emulator does not): a box that started below the
        head once cut off the head's top and half the to-do badge on a real watch."""
        root = ET.fromstring(self.xml)
        slot = next(s for s in root.iter('ComplicationSlot') if s.get('slotId') == '0')
        box = slot.find('BoundingBox')
        bx, by, bw = (float(box.get(k)) for k in ('x', 'y', 'width'))
        checked = []

        def walk(node, ox, oy):
            for child in node:
                x, y = ox + float(child.get('x', 0)), oy + float(child.get('y', 0))
                if child.tag in ('PartAnimatedImage', 'PartImage', 'PartDraw', 'PartText'):
                    w, h = float(child.get('width')), float(child.get('height'))
                    if (w, h) != (194, 206):  # full-slot canvases for the cheer rays: the rays are checked below
                        checked.append(child.tag)
                        self.assertGreaterEqual(y, by, (child.tag, x, y))
                        self.assertGreaterEqual(x, bx, (child.tag, x, y))
                        self.assertLessEqual(x + w, bx + bw, (child.tag, x, y))
                if child.tag == 'Line':
                    xs = [ox + float(child.get(k)) for k in ('startX', 'endX')]
                    ys = [oy + float(child.get(k)) for k in ('startY', 'endY')]
                    self.assertGreaterEqual(min(ys) - 3, by)
                    self.assertGreaterEqual(min(xs) - 3, bx)
                    self.assertLessEqual(max(xs) + 3, bx + bw)
                if child.tag in ('Group', 'PartDraw'):
                    walk(child, x, y)
                elif child.tag not in ('PartAnimatedImage', 'PartImage', 'PartText'):
                    walk(child, ox, oy)

        walk(slot, 0, 0)
        self.assertGreaterEqual(len(checked), 5)

    def test_always_on_switches_icons_by_group_and_keeps_the_bolt(self):
        """A Pixel Watch ignored a mode Variant on a PartImage (the red heart stayed on in always-on): icons switch on
        a Group around them, like the ring arcs. The always-on battery label keeps its bolt, in gray."""
        self.assertIsNone(re.search(r'<PartImage[^>]*>\s*<Variant', self.xml))
        labels = re.findall(r'<PartText[^>]*>(?:(?!</PartText>).)*BATTERY_PERCENT(?:(?!</PartText>).)*</PartText>', self.xml, re.S)
        self.assertEqual(len(labels), 2)
        self.assertTrue(any('face_bolt"' in t and 'target="alpha" value="0"' in t for t in labels))
        self.assertTrue(any('face_bolt_ambient"' in t and 'target="alpha" value="255"' in t for t in labels))
        self.assertTrue((FACE / 'drawable-nodpi' / 'face_bolt_ambient.webp').is_file())
        # the to-do count stays in always-on: the Machine's slot stays visible, a gray badge takes the badge's place
        slot = re.search(r'<ComplicationSlot slotId="0"[^>]*>(.*?)</ComplicationSlot>', self.xml, re.S).group(1)
        self.assertFalse(slot.lstrip().startswith('<Variant'))
        badge = re.search(r'<Group name="badge_ambient" x="126" y="16"[^>]*alpha="0"><Variant mode="AMBIENT" target="alpha" value="255" />.*?</Group>', slot, re.S)
        self.assertIn('[COMPLICATION.TEXT]', badge.group(0))

    def test_icons_are_colored_through_a_mask_not_tinted(self):
        """A Pixel Watch drew a heart-rate provider's heart in its own red, in both modes, though tintColor asked for
        orange or gray: each icon is a MASK, with a rectangle of the wanted color drawn through it."""
        self.assertNotIn('tintColor="', self.xml)
        images = re.findall(r'<PartImage[^>]*>\s*<Image resource="([^"]+)"', self.xml)
        masked = re.findall(r'<PartImage[^>]*renderMode="MASK"[^>]*>\s*<Image resource="([^"]+)" />\s*</PartImage>'
                            r'\s*<PartDraw[^>]*>\s*<Rectangle[^>]*>\s*<Fill color="#ff[0-9a-f]{6}" />', self.xml)
        for icon in ('face_heart', 'face_steps', '[COMPLICATION.MONOCHROMATIC_IMAGE]'):
            self.assertIn(icon, masked)
        # a provider's full-color image shows only while awake; always-on gets its gray silhouette
        self.assertEqual(images.count('[COMPLICATION.SMALL_IMAGE]'), 4)
        self.assertEqual(masked.count('[COMPLICATION.SMALL_IMAGE]'), 2)

    def test_ring_short_text_shrinks_to_fit_inside_the_ring(self):
        """A long short text ("In 13m") ran into a ring's arc: the text picks a smaller size as it gets longer, then
        ellipsizes, and every size stays inside the ring's inner width, centered on one line."""
        groups = re.findall(r'<Group name="ring_text\d+".*?</Condition></Group>', self.xml, re.S)
        self.assertEqual(len(groups), 4)
        for g in groups:
            self.assertIn('textLength([COMPLICATION.TEXT])', g)
            parts = re.findall(r'<PartText x="(\d+)" y="(\d+)" width="(\d+)" height="(\d+)"><Text align="CENTER" '
                               r'ellipsis="TRUE"><Font family="machine_sans" size="(\d+)"', g)
            sizes = [int(p[4]) for p in parts]
            self.assertEqual(sizes, sorted(sizes, reverse=True))
            self.assertGreaterEqual(min(sizes), 12)
            for x, y, w, h, _ in parts:
                self.assertEqual(int(x) * 2 + int(w), 110)  # centered in the 110 px slot
                self.assertLessEqual(int(w), 64)  # the ring's inner width
                self.assertLessEqual(abs(int(y) + int(h) / 2 - 66), 1)
        self.assertNotIn('<PartText x="8" y="46" width="94"', self.xml)

    def test_action_buttons_center_their_label(self):
        """A round screen's edge cuts the corners of a button at the bottom, and with them the first letter of a label
        that starts at the left ("ry again"): every button uses the centered label."""
        code = (FACE.parents[3] / 'wear/src/main/java/computer/themachine/app/wear/WearScreens.kt').read_text()
        centered = 0
        for part in re.split(r'\nfun |\nprivate fun ', code)[1:]:
            name = re.match(r'(?:\w+\.)?(\w+)', part)[1]
            for indent, body in re.findall(r'\n( +)(?:Button|FilledTonalButton|OutlinedButton)\(\n(.*?)\n\1\)', part, re.S):
                self.assertIn('ActionLabel(', body, name)
                centered += 1
        self.assertGreater(centered, 20)

    def test_robot_animation_frames_cover_the_whole_canvas(self):
        """The face runtime drew a cropped WebP frame blown up and shifted (the sleepy Machine rested on one): every
        frame of the face's animations is the full canvas."""
        for name in set(re.findall(r'<AnimatedImage resource="(robot_[a-z_]+)"', self.xml)):
            data = (FACE / 'drawable-nodpi' / f'{name}.webp').read_bytes()
            canvas = (int.from_bytes(data[24:27], 'little') + 1, int.from_bytes(data[27:30], 'little') + 1)
            i, frames = 12, 0
            while i + 8 <= len(data):
                tag, size = data[i:i + 4], int.from_bytes(data[i + 4:i + 8], 'little')
                if tag == b'ANMF':
                    d = data[i + 8:i + 20]
                    rect = (int.from_bytes(d[0:3], 'little'), int.from_bytes(d[3:6], 'little'),
                            int.from_bytes(d[6:9], 'little') + 1, int.from_bytes(d[9:12], 'little') + 1)
                    self.assertEqual(rect, (0, 0) + canvas, f'{name} frame {frames}')
                    frames += 1
                i += 8 + size + (size & 1)
            self.assertGreater(frames, 10, name)

    def test_app_launch_shows_the_machine_splash(self):
        wear = FACE.parent.parent.parent.parent / 'wear' / 'src' / 'main'
        self.assertIn('android:theme="@style/Theme.MachineWear.Starting"', (wear / 'AndroidManifest.xml').read_text())
        themes = (wear / 'res' / 'values' / 'themes.xml').read_text()
        self.assertIn('<item name="postSplashScreenTheme">@style/Theme.MachineWear</item>', themes)
        # without it Android shows the icon only for launcher starts: a tap on the face got a plain black screen
        self.assertIn('<item name="android:windowSplashScreenBehavior">icon_preferred</item>', themes)
        # Play's Wear review: the app icon on black at launch, and every app screen and tile on pure black
        self.assertIn('<item name="windowSplashScreenAnimatedIcon">@mipmap/ic_launcher</item>', themes)
        self.assertIn('<item name="windowSplashScreenBackground">#ff000000</item>', themes)
        self.assertIn('<color name="wear_bg">#000000</color>', (wear / 'res' / 'values' / 'colors.xml').read_text())
        code = wear / 'java' / 'computer' / 'themachine' / 'app' / 'wear'
        self.assertIn('val Background = Color(0xFF000000)', (code / 'WearTheme.kt').read_text())
        self.assertIn('COLOR_BG = 0xFF000000.toInt()', (code / 'TalkTileService.kt').read_text())
        self.assertIn('installSplashScreen()', (wear / 'java' / 'computer' / 'themachine' / 'app' / 'wear' / 'MainActivity.kt').read_text())


if __name__ == '__main__':
    unittest.main()
