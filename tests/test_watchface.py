"""The Machine watch face (mobile/android/watchface): one robot at a time. Each mood draws a single animated robot
layer; stacking a greeting over an idle loop once showed two robots' arms at the same time when the face replayed
the greeting. Every robot image the face names exists."""
from pathlib import Path
import datetime
import json
import math
import re
import xml.etree.ElementTree as ET
import unittest

FACE = Path(__file__).parent.parent / 'mobile' / 'android' / 'watchface' / 'src' / 'main' / 'res'



def picture(data):
    """A WebP's width, height and number of frames."""
    kinds, i = [], 12
    while i + 8 <= len(data):
        size = int.from_bytes(data[i + 4:i + 8], 'little')
        kinds.append((data[i:i + 4], data[i + 8:i + 18]))
        i += 8 + size + (size & 1)
    kind, head = kinds[0]
    if kind == b'VP8X':
        w, h = (int.from_bytes(head[k:k + 3], 'little') + 1 for k in (4, 7))
    elif kind == b'VP8L':
        bits = int.from_bytes(head[1:5], 'little')
        w, h = (bits & 0x3fff) + 1, (bits >> 14 & 0x3fff) + 1
    else:
        w, h = (int.from_bytes(head[k:k + 2], 'little') & 0x3fff for k in (6, 8))
    return w, h, max(1, sum(k == b'ANMF' for k, _ in kinds))


class WatchFaceTest(unittest.TestCase):
    def setUp(self):
        self.xml = (FACE / 'raw' / 'watchface.xml').read_text()

    def moods(self):
        """The Machine's slot, one branch per mood: {mood: element}, in the order the face tries them."""
        slot = next(e for e in ET.fromstring(self.xml).iter('ComplicationSlot') if e.get('slotId') == '0')
        condition = slot.find('Complication').find('Condition')
        return {b.get('expression', 'asleep'): b for b in condition if b.tag in ('Compare', 'Default')}

    def test_one_animated_robot_at_a_time(self):
        self.assertEqual(list(self.moods()), ['needsYou', 'preparing', 'allDone', 'asleep'])
        for mood, branch in self.moods().items():
            clips = len(list(branch.iter('PartAnimatedImage')))
            if mood in ('allDone', 'asleep'):
                self.assertEqual(clips, 1, mood)
                continue
            # one choice after another, by the occasion and the clock: every answer has one robot, and none stands beside it
            choices = [a for c in branch.iter('Condition') for a in c if a.tag != 'Expressions' and a.find('Condition') is None]
            lit = [a for a in choices if a.find('PartAnimatedImage') is not None]
            self.assertEqual([len(list(a.iter('PartAnimatedImage'))) for a in lit], [1] * clips)
            self.assertEqual(clips, 11 if mood == 'needsYou' else 3)

    def poses(self, group):
        """What the group draws in each answer: {pose: [pictures]}."""
        return {a.get('expression', 'wave'): [i.get('resource') for i in a.iter() if i.tag in ('Image', 'AnimatedImage')]
                for c in group.iter('Condition') for a in c if a.tag != 'Expressions'}

    def pose_at(self, group, default):
        """The face's own expressions as one function: (month, day, hour, minute, weekday) -> the pose the group shows then."""
        def python(e):
            depth, mark, nested = 0, None, 0
            for i, ch in enumerate(e):  # a ? b : c, the outermost one
                depth += (ch == '(') - (ch == ')')
                if ch == '?' and not depth:
                    mark, nested = (i if mark is None else mark), nested + 1
                elif ch == ':' and not depth:
                    nested -= 1
                    if not nested:
                        return f'({python(e[mark + 1:i])} if {python(e[:mark])} else {python(e[i + 1:])})'
            out, i = '', 0
            while i < len(e):  # and what stands between brackets
                if e[i] == '(':
                    depth, j = 1, i + 1
                    while depth:
                        depth, j = depth + (e[j] == '(') - (e[j] == ')'), j + 1
                    out, i = out + f'({python(e[i + 1:j - 1])})', j
                else:
                    out, i = out + e[i], i + 1
            return out
        node = next(g for g in ET.fromstring(self.xml).iter('Group') if g.get('name') == group)
        rules = [(e.get('name'), python(e.text)) for e in next(node.iter('Expressions'))]
        code = '[' + ', '.join(f'({name!r}, {re.sub(r"\[(\w+)\]", r"\1", e).replace("&&", " and ").replace("||", " or ")})' for name, e in rules) + ']'
        code = compile(code, group, 'eval')  # our own file
        def at(month, day, hour, minute, weekday):
            hits = [n for n, yes in eval(code, {'floor': math.floor, 'MONTH': month, 'DAY': day, 'HOUR_0_23': hour, 'MINUTE': minute, 'DAY_OF_WEEK': weekday}) if yes]  # noqa: S307
            self.assertLessEqual(len(hits), 1)
            return hits[0] if hits else default
        return at

    def day(self, group, default, date):
        """The pose in each three minutes of a day and of the first hour of the next one, the same in all three."""
        at, minutes = self.pose_at(group, default), []
        for hour in range(25):
            d = date + datetime.timedelta(days=hour // 24)
            minutes += [at(d.month, d.day, hour % 24, m, d.isoweekday() % 7 + 1) for m in range(60)]
        self.assertEqual(minutes, [p for p in minutes[::3] for _ in range(3)])
        return minutes[::3]

    def test_always_on_keeps_the_pose_of_the_lit_robot(self):
        """At a look he stands exactly as he stood in always-on, and before any data came he does too."""
        scene = ET.fromstring(self.xml).find('Scene')
        named = {g.get('name'): self.poses(g) for g in scene.iter('Group')}
        lit = named['needs_you']
        self.assertEqual(len(lit), 11)
        for group, base in (('ambient_calm', lit), ('lit_no_data', lit), ('ambient_no_data', lit), ('ambient_calm_working', named['needs_you_working'])):
            kind = 'rest' if group == 'lit_no_data' else 'ambient'
            self.assertEqual(named[group], {k: [v[0].replace('rest', kind)] for k, v in base.items()}, group)
        for still, clip in [*lit.values(), *named['needs_you_working'].values()]:
            self.assertEqual(still, 'robot_rest_' + {'robot_wave': 'calm', 'robot_stretch': 'calm', 'robot_yawn': 'calm'}.get(clip, clip[6:]))

    def test_always_on_shows_the_mood_of_the_lit_robot(self):
        """Always-on once drew the same awake robot whatever the mood, also while the lit one slept: each mood's branch
        has its lit robot and its own still, at the same place and size, and only one of the two shows in each mode."""
        for mood, branch in self.moods().items():
            still = {'allDone': 'happy', 'asleep': 'sleepy'}.get(mood, 'calm')
            for group in branch:  # the branch's own groups, each switched by a mode Variant
                variant = group.find('Variant')
                self.assertEqual((variant.get('mode'), variant.get('target')), ('AMBIENT', 'alpha'))
                lit = group.get('alpha', '255') != '0'
                self.assertEqual(variant.get('value'), '0' if lit else '255')
                images = [i.get('resource') for i in group.iter('Image')]
                if still == 'calm':  # the pose of the moment: test_always_on_keeps_the_pose_of_the_lit_robot
                    self.assertEqual({i[:len('robot_rest_' if lit else 'robot_ambient_')] for i in images} - {'robot_rest_' if lit else 'robot_ambient_'}, set(), mood)
                elif lit:
                    self.assertEqual(images, [f'robot_rest_{still}'], mood)
                elif images:
                    self.assertEqual(images, [f'robot_ambient_{still}'], mood)
                self.assertEqual(bool(list(group.iter('PartAnimatedImage'))), lit)
            text = ET.tostring(branch, encoding='unicode')
            self.assertEqual('[COMPLICATION.TEXT]' in text, mood in ('needsYou', 'preparing'))  # the to-do count, also while it works

    def test_a_clip_covers_the_still_beneath_it(self):
        """A still beneath a see-through clip showed two robots' arms, and an opaque still showed its box before the clip was there.
        So the clip is opaque, and the still is that clip's own first picture, cut out, in the same box."""
        box = {'x': '1', 'y': '10', 'width': '192', 'height': '152'}
        for mood, branch in self.moods().items():
            parts = [p for p in branch.iter() if p.tag == 'PartAnimatedImage' or (p.tag == 'PartImage' and 'robot_rest' in p[0].get('resource'))]
            self.assertEqual([p.tag for p in parts], ['PartImage', 'PartAnimatedImage'] * (len(parts) // 2), mood)
            for p in parts:
                self.assertEqual(p.attrib, box, mood)
            # behind the slot stands the awake robot, in the pose of "needs you": the other moods hide it first
            cover = [g for g in branch.iter('Group') if g.get('name') == 'cover']
            self.assertEqual([g.attrib for g in cover], [] if mood == 'needsYou' else [{'name': 'cover', **box}], mood)
            if cover:
                self.assertEqual(cover[0].find('PartDraw/Rectangle/Fill').get('color'), '#ff000000')
        behind = self.xml.index('<Group name="lit_no_data" x="129" y="210" width="192" height="152"><Variant mode="AMBIENT" target="alpha" value="0" />')
        self.assertLess(behind, self.xml.index('<ComplicationSlot slotId="0"'))
        # and not the sleeping one: after a restart the runtime sometimes draws once and waits for the next look
        # (https://issuetracker.google.com/issues/600089311)
        self.assertNotIn('sleepy', self.xml[:self.xml.index('<ComplicationSlot slotId="0"')])
        for name in set(re.findall(r'<(?:Animated)?Image resource="(robot_(?!ambient)\w+)"', self.xml)):
            data = (FACE / 'drawable-nodpi' / f'{name}.webp').read_bytes()
            see_through = b'ALPH' in data or data[12:16] == b'VP8L' or (data[12:16] == b'VP8X' and bool(data[20] & 0x10))
            self.assertEqual(see_through, name.startswith('robot_rest_'), name)
            self.assertEqual(picture(data)[:2], (192, 152), name)

    def test_the_pictures_leave_the_watch_room(self):
        """Every picture decoded, all frames. 100032 went from 61 to 102 MB: Google's check still passed it (100 MB lit,
        10 MB always-on), and on a Pixel Watch the robot, the rings and the battery were gone after always-on."""
        lit = ambient = 0
        for file in (FACE / 'drawable-nodpi').glob('*.webp'):
            w, h, frames = picture(file.read_bytes())
            lit += w * h * 4 * frames
            ambient += w * h * 4 * frames if 'ambient' in file.name else 0
        self.assertGreater(lit, 30e6)  # the count sees the clips
        self.assertLess(lit, 52e6)
        self.assertLess(ambient, 2e6)

    def test_the_left_ring_does_not_wait_for_a_data_source(self):
        """Weather or steps sat in the slot's EMPTY answer: after a restart of the face an empty slot got no data, and the
        ring never came back. The face draws it now, beneath the slot, and whatever someone puts there covers it."""
        ring = self.xml.index('<Group name="left_default" x="36" y="196" width="110" height="110">')
        slot = self.xml.index('<ComplicationSlot slotId="1"')
        self.assertLess(ring, slot)
        self.assertIn('[WEATHER.IS_AVAILABLE]', self.xml[ring:slot])
        inside = self.xml[slot:self.xml.index('</ComplicationSlot>', slot)]
        self.assertNotIn('[WEATHER.', inside)
        kinds = re.findall(r'<Complication type="(\w+)">(<Group name="\w+")', inside)
        self.assertEqual(kinds, [('EMPTY', '<Group name="left_empty"')] + [(k, '<Group name="cover"') for k in ('SHORT_TEXT', 'RANGED_VALUE', 'MONOCHROMATIC_IMAGE', 'SMALL_IMAGE')])

    def test_the_right_ring_does_not_wait_for_a_data_source(self):
        """After a start of the watch the heart rate source can take a while, and the slot draws nothing at all until then: a
        gap where the ring belongs. The face draws it beneath the slot, and whatever the slot gets covers it ("Empty" only until
        a restart: the watch hands the face nothing for it then)."""
        ring = self.xml.index('<Group name="right_default" x="304" y="196" width="110" height="110">')
        slot = self.xml.index('<ComplicationSlot slotId="2" x="304" y="196" width="110" height="110"')
        self.assertLess(ring, slot)
        drawn = self.xml[ring:slot]
        self.assertIn('<Expression name="known">round([HEART_RATE]) &gt; 0</Expression>', drawn)
        self.assertIn('<Template>%s<Parameter expression="round([HEART_RATE])" /></Template>', drawn)  # a decimal on some watches
        self.assertRegex(drawn, r'<Default><PartText [^>]*><Text [^>]*><Font [^>]*><Template>%s<Parameter expression="&quot;--&quot;" /></Template>')
        self.assertIn('<Launch target="HEALTH_HEART_RATE" />', drawn)
        inside = self.xml[slot:self.xml.index('</ComplicationSlot>', slot)]
        self.assertIn('supportedTypes="EMPTY SHORT_TEXT', inside)
        self.assertIn('defaultSystemProvider="HEART_RATE"', inside)
        kinds = re.findall(r'<Complication type="(\w+)">(<Group name="\w+")', inside)
        self.assertEqual(kinds, [(k, '<Group name="cover"') for k in ('EMPTY', 'SHORT_TEXT', 'RANGED_VALUE', 'MONOCHROMATIC_IMAGE', 'SMALL_IMAGE')])
        self.assertEqual(inside.count('<Group name="cover_ambient"'), 5)

    def test_the_battery_is_never_a_false_zero(self):
        """Just after a restart of the face the watch has no level yet: it showed 0% with a full arc."""
        level = next(c for c in ET.fromstring(self.xml).find('Scene').findall('Condition') if '[BATTERY_PERCENT] > 0' in c.find('Expressions')[0].text)
        self.assertEqual(ET.tostring(level, encoding='unicode').count('[BATTERY_PERCENT]') - 1, self.xml.count('[BATTERY_PERCENT]') - 1)

    def test_one_pose_per_look(self):
        """100034 ran through four poses in one look. Now the clock picks one, and a clip only moves within it, about two seconds;
        then he stands still for nine (delayRepeat). A long last picture is no pause: Google's runtime spreads a clip's time
        evenly over its pictures, and he moved slowly all the time. 100033 changed clips at each look, and the face hung."""
        self.assertNotIn('<AnimatedImages', self.xml)
        self.assertNotIn('<Images', self.xml)
        for mood in ('needsYou', 'preparing'):
            for part in self.moods()[mood].iter('PartAnimatedImage'):
                self.assertEqual(part.find('AnimationController').attrib,
                                 {'play': 'ON_VISIBLE', 'loopCount': '3', 'delayRepeat': '9', 'resumePlayBack': 'FALSE', 'afterPlaying': 'FIRST_FRAME'})
                data, times, i = (FACE / 'drawable-nodpi' / (part.find('AnimatedImage').get('resource') + '.webp')).read_bytes(), [], 12
                while i + 8 <= len(data):
                    size = int.from_bytes(data[i + 4:i + 8], 'little')
                    if data[i:i + 4] == b'ANMF':
                        times.append(int.from_bytes(data[i + 20:i + 23], 'little'))
                    i += 8 + size + (size & 1)
                self.assertEqual(len(set(times)), 1)
                self.assertLess(sum(times), 2600)

    def test_a_new_pose_every_three_minutes(self):
        """Through whole days, midnight included: never the same pose twice in a row, every pose of the moment gets its turn, by day
        at least six different ones in any half hour, and always-on follows. 100036 kept one for ten minutes, out of
        four: at every look in between he had his coffee."""
        ordinary = {'wave', 'wiggle', 'coffee', 'read', 'stretch', 'music', 'plant'}
        calm = {'read', 'stretch', 'music', 'plant', 'yawn'}
        alike = {'wave', 'wiggle', 'stretch', 'yawn'}  # standing still, and in always-on, you hardly see a difference
        seen = set()
        for date, extra in (((2027, 1, 6), set()), ((2027, 1, 8), set()), ((2027, 1, 9), {'butterfly'}), ((2027, 1, 10), {'butterfly'}), ((2026, 12, 19), {'butterfly'}),
                            ((2026, 12, 20), {'santa'}), ((2026, 12, 23), {'santa'}), ((2026, 12, 26), {'santa'}), ((2026, 12, 30), set()), ((2026, 12, 31), {'party'}), ((2027, 1, 1), {'party'})):
            with self.subTest(date=date):
                day = self.day('needs_you', 'wave', datetime.date(*date))
                self.assertFalse([i for i in range(len(day) - 1) if day[i] == day[i + 1] or {day[i], day[i + 1]} <= alike])
                self.assertEqual(set(day[5 * 20:22 * 20]), ordinary | extra)
                self.assertGreaterEqual(min(len(set(day[i:i + 10])) for i in range(5 * 20, 22 * 20 - 9)), 6)
                self.assertEqual(set(day[22 * 20:24 * 20]), ordinary | extra if extra == {'party'} else calm)
                self.assertGreater(len({tuple(day[h * 20:h * 20 + 7]) for h in range(8, 20)}), 1)  # another order per hour
                for block in range(20):  # who looks at the same minute each hour sees another one too
                    at = [day[h * 20 + block] for h in range(8, 20)]
                    self.assertLessEqual(max(map(at.count, at)), 6)
                for group in ('ambient_calm', 'lit_no_data', 'ambient_no_data'):
                    self.assertEqual(self.day(group, 'wave', datetime.date(*date)), day, group)
                seen |= set(day)
        self.assertEqual(len(seen), 11)

    def test_a_new_working_pose_every_three_minutes(self):
        day = self.day('needs_you_working', 'pose2', datetime.date(2027, 1, 6))
        self.assertFalse([i for i in range(len(day) - 1) if day[i] == day[i + 1]])
        self.assertEqual(set(day), {'pose0', 'pose1', 'pose2'})
        self.assertEqual(self.day('ambient_calm_working', 'pose2', datetime.date(2027, 1, 6)), day)

    def test_the_face_goes_by_the_list_every_robot_follows(self):
        """brand/robot-poses.json: the same pose at the same moment here, in the phone's widget and on the page."""
        rules = json.loads((FACE.parents[5] / 'brand/robot-poses.json').read_text(encoding='utf-8'))

        def pick(rule, hour, minute):
            odd = hour % 2
            turn = minute // rules['minutes'] * (rule['by'] + odd * rule['odd_by']) + hour // 2 * rule['pair_by'] + odd * rule['odd_from'] + rule['from']
            return rule['poses'][turn % len(rule['poses'])]

        def everyday(when):
            for rule in rules['everyday']:
                day, name = f'{when:%m-%d}', ('monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday')[when.weekday()]
                if day in rule.get('days', [day]) and when.hour in rule.get('hours', [when.hour]) and name in rule.get('weekdays', [name]):
                    return pick(rule, when.hour, when.minute)

        face, work = self.pose_at('needs_you', 'wave'), self.pose_at('needs_you_working', 'pose2')
        start = datetime.datetime(2026, 12, 18)
        for when in (start + datetime.timedelta(minutes=3 * n) for n in range(24 * 480)):
            at = when.month, when.day, when.hour, when.minute, when.isoweekday() % 7 + 1
            self.assertEqual(face(*at), everyday(when), when)
            self.assertEqual(['typing', 'think', 'paper'][int(work(*at)[-1])], pick(rules['working'], when.hour, when.minute), when)
        for case in rules['cases']:
            when = datetime.datetime.fromisoformat(case['at'])
            self.assertEqual((everyday(when), pick(rules['working'], when.hour, when.minute)), (case['everyday'], case['working']), case['at'])
        named = {p for r in rules['everyday'] for p in r['poses']} | set(rules['working']['poses'])
        for pose in named | {rules['state'][s] for s in ('asleep', 'hat', 'all_done')}:
            self.assertTrue((FACE / f"drawable-nodpi/robot_rest_{rules['still'].get(pose, pose)}.webp").is_file(), pose)

    def test_each_clip_is_named_once(self):
        """The runtime keeps what it has shown for each place that names a clip: with a pose under every occasion it belonged to,
        the face's memory grew with the day."""
        clips = re.findall(r'<AnimatedImage resource="(\w+)"', self.xml)
        self.assertEqual(sorted(clips), sorted(set(clips)))
        self.assertEqual(len(clips), 16)

    def test_always_on_without_any_data_still_has_a_robot(self):
        """Before the app's first answer the slot draws nothing: a still behind it shows, and each mood's own covers it."""
        behind = self.xml.index('<Group name="ambient_no_data" x="129" y="210" width="192" height="152" alpha="0">')
        self.assertLess(behind, self.xml.index('<ComplicationSlot slotId="0"'))
        cover = ('<PartDraw x="1" y="10" width="192" height="152"><Rectangle x="0" y="0" width="192" height="152">'
                 '<Fill color="#ff000000" /></Rectangle></PartDraw>')
        for mood, branch in self.moods().items():
            still = next(g for g in branch if (g.get('name') or '').startswith('ambient_'))
            first = [e for e in still if e.tag != 'Variant'][0]
            self.assertEqual(ET.tostring(first, encoding='unicode').strip(), ET.tostring(ET.fromstring(cover), encoding='unicode'), mood)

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
