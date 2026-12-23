"""The Machine watch face (mobile/android/watchface): one robot at a time. Each mood draws a single animated robot
layer; stacking a greeting over an idle loop once showed two robots' arms at the same time when the face replayed
the greeting. Every robot image the face names exists."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import unittest

FACE = Path(__file__).parent.parent / 'mobile' / 'android' / 'watchface' / 'src' / 'main' / 'res'


class WatchFaceTest(unittest.TestCase):
    def setUp(self):
        self.xml = (FACE / 'raw' / 'watchface.xml').read_text()

    def moods(self):
        """The Machine's slot, one branch per mood: {mood: element}, in the order the face tries them."""
        slot = next(e for e in ET.fromstring(self.xml).iter('ComplicationSlot') if e.get('slotId') == '0')
        condition = slot.find('Complication').find('Condition')
        return {b.get('expression', 'asleep'): b for b in condition if b.tag in ('Compare', 'Default')}

    def looks(self, mood='needsYou'):
        """A mood's lists, one per occasion: {occasion: (lit clips, always-on stills)}."""
        lit, dim = (c for g in self.moods()[mood] for c in g.iter('Condition'))
        names = lambda c, tag: {b.get('expression', 'any day'): [i.get('resource') for i in b.iter(tag)] for b in c if b.tag != 'Expressions'}
        lit, dim = names(lit, 'AnimatedImage'), names(dim, 'Image')
        self.assertEqual(list(lit), list(dim))
        return {k: (lit[k], dim[k]) for k in lit}

    def test_one_animated_robot_at_a_time(self):
        self.assertEqual(list(self.moods()), ['needsYou', 'preparing', 'allDone', 'asleep'])
        for mood, branch in self.moods().items():
            if mood not in ('needsYou', 'preparing'):
                self.assertEqual(len(list(branch.iter('PartAnimatedImage'))), 1, mood)
                continue
            picks = [c for c in branch.iter('Condition') if c.find('.//PartAnimatedImage') is not None]
            self.assertEqual(len(picks), 1)  # one choice, and one robot in each of its answers
            for answer in picks[0]:
                self.assertEqual(len(list(answer.iter('PartAnimatedImage'))), 0 if answer.tag == 'Expressions' else 1)
            self.assertEqual(len(list(branch.iter('PartAnimatedImage'))), len(picks[0]) - 1)  # and none beside it

    def test_always_on_shows_the_mood_of_the_lit_robot(self):
        """Always-on once drew the same awake robot whatever the mood, also while the lit one slept: each mood's branch
        has its lit robot and its own still, at the same place and size, and only one of the two shows in each mode."""
        stills = {'allDone': ('robot_happy_hello', 'happy'), 'asleep': ('robot_sleepy_idle', 'sleepy')}
        for mood, branch in self.moods().items():
            shown, places = {'lit': set(), 'ambient': set()}, {'lit': set(), 'ambient': set()}
            for group in branch:  # the branch's own groups, each switched by a mode Variant
                variant = group.find('Variant')
                self.assertEqual((variant.get('mode'), variant.get('target')), ('AMBIENT', 'alpha'))
                mode = 'lit' if group.get('alpha', '255') != '0' else 'ambient'
                self.assertEqual(variant.get('value'), '0' if mode == 'lit' else '255')
                if mode == 'ambient':
                    self.assertFalse(list(group.iter('PartAnimatedImage')))
                for part in group.iter():
                    images = [i.get('resource') for i in part.iter() if i.tag in ('Image', 'AnimatedImage')]
                    if part.tag in ('PartImage', 'PartAnimatedImage') and images:
                        shown[mode].update(images)
                        places[mode].add(tuple(part.get(k) for k in ('x', 'y', 'width', 'height')))
            self.assertEqual(places['lit'], places['ambient'], mood)
            self.assertEqual(len(places['lit']), 1, mood)
            text = ET.tostring(branch, encoding='unicode')
            self.assertEqual('[COMPLICATION.TEXT]' in text, mood in ('needsYou', 'preparing'))  # the to-do count, also while it works
            if mood in ('needsYou', 'preparing'):
                self.assertEqual({n.replace('robot_', 'robot_ambient_') for n in shown['lit']}, shown['ambient'])
            else:
                lit, still = stills[mood]
                self.assertEqual(shown, {'lit': {lit}, 'ambient': {f'robot_ambient_{still}'}})

    def test_each_look_at_the_watch_plays_another_clip(self):
        """The Machine did the same 15 seconds at every look. Now each look plays the next clip of the list: never one
        twice in a row, some of them almost still, the surprises rare, and always-on goes through the same list."""
        surprises = {'robot_juggle', 'robot_butterfly'}
        for occasion, (clips, stills) in [*self.looks().items(), *self.looks('preparing').items()]:
            self.assertGreaterEqual(len(clips), 14, occasion)
            for a, b in zip(clips, clips[1:] + clips[:1]):
                self.assertNotEqual(a, b, occasion)
            self.assertGreaterEqual(len(set(clips)), 7, occasion)
            for s in surprises:
                self.assertLessEqual(clips.count(s), 1, occasion)
            self.assertIn('robot_blink', clips)
            self.assertEqual([c.replace('robot_', 'robot_ambient_') for c in clips], stills, occasion)
        for part in re.findall(r'<PartAnimatedImage[^>]*><AnimationController[^>]*/><AnimatedImages.*?>', self.xml):
            # the next clip takes up to 0.85 s to load, and the switch to it stops a clip that already plays: 0.6 s cut some
            self.assertRegex(part, r'play="ON_VISIBLE" delayPlay="1\.[2-5]" loopCount="1" afterPlaying="FIRST_FRAME"')
            self.assertIn('<AnimatedImages change="ON_VISIBLE">', part)

    def test_working_on_a_to_do_keeps_the_usual_looks(self):
        """While a Do it ran the face showed one thinking robot without the count, all day for someone who uses Do it a
        lot: now it goes on with the looks of the hour, and about one in three or four shows it at work."""
        busy = {'robot_typing', 'robot_think', 'robot_paper'}
        usual, working = self.looks(), self.looks('preparing')
        self.assertEqual(list(usual), list(working))
        for occasion, (clips, _) in working.items():
            at_work = [i for i, c in enumerate(clips) if c in busy]
            self.assertTrue(3 <= len(clips) / len(at_work) <= 4, (occasion, len(at_work), len(clips)))
            for a, b in zip(at_work, at_work[1:] + [at_work[0] + len(clips)]):
                self.assertGreaterEqual(b - a, 3, occasion)  # at least two usual looks in between
            self.assertEqual({clips[i] for i in at_work}, busy, occasion)
            self.assertEqual({c for c in clips if c not in busy}, set(usual[occasion][0]), occasion)
            self.assertFalse(busy & set(usual[occasion][0]), occasion)  # and none when nothing is worked on

    def test_seasonal_clips_play_only_on_their_days(self):
        only = {'robot_santa': {'christmas'}, 'robot_party': {'newYear'}, 'robot_yawn': {'lateEvening'}, 'robot_music': {'weekend', 'christmas'}, 'robot_plant': {'weekend', 'christmas'}}
        looks = self.looks()
        self.assertEqual(list(looks), ['newYear', 'christmas', 'fewLeft', 'lateEvening', 'morning', 'weekend', 'any day'])
        for clip, days in only.items():
            self.assertEqual({k for k, (clips, _) in looks.items() if clip in clips}, days, clip)

    def test_always_on_without_any_data_still_has_a_robot(self):
        """Before the app's first answer the slot draws nothing: a still behind it shows, and each mood's own covers it."""
        behind = self.xml.index('<Group name="ambient_no_data" x="150" y="212" width="150" height="150" alpha="0">')
        self.assertLess(behind, self.xml.index('<ComplicationSlot slotId="0"'))
        cover = ('<PartDraw x="22" y="12" width="150" height="150"><Rectangle x="0" y="0" width="150" height="150">'
                 '<Fill color="#ff000000" /></Rectangle></PartDraw>')
        self.assertEqual(len(re.findall(re.escape(cover) + r'<PartImage x="22" y="12" width="150" height="150"><Image resource="robot_ambient_', self.xml)), 2)
        self.assertEqual(self.xml.count(cover + '<Condition>'), 2)  # needs you and at work: the still of the look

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
