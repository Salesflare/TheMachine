"""The small speech model on this Machine (machine/voice/tiny.py): its packs, its program and what happens when either breaks. A made-up
program and made-up packs; nothing is downloaded."""
import array
import gzip
import hashlib
import io
import math
import stat
import sys
import tempfile
import time
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine.voice import pauses, tiny, voice_input  # noqa: E402

PROGRAM = '''#!%s
import json, sys
if sys.argv[2:] == ['--can']: print('yes'); sys.exit()
print(json.dumps({'ready': True}), flush=True)
while line := sys.stdin.buffer.readline():
    head = json.loads(line); sound = sys.stdin.buffer.read(head['bytes'])
    language = head['language'] or ('ko' if sound[:1] == b'k' else 'nl')
    if sound[:1] == b'x': sys.exit(1)
    if sound[:1] == b'e': print(json.dumps({'error': 'pack'}), flush=True); continue
    if language not in head['packs']: print(json.dumps({'missing': language}), flush=True); continue
    print(json.dumps({'text': 'dag ' + language, 'language': language, 'words': [['dag', 0, .3, False], [language, .4, .6, False]]}), flush=True)
''' % sys.executable
SOUND = b'\1\0' * 16000


def tone(seconds, loud=6000):
    return array.array('h', [int(loud * math.sin(n / 9)) for n in range(int(seconds * pauses.RATE))]).tobytes()


def quiet(seconds, noise=0):
    return array.array('h', [(n * 7919 % (2 * noise + 1)) - noise for n in range(int(seconds * pauses.RATE))]).tobytes()


class Small(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        program = self.root / 'engine'
        program.write_text(PROGRAM)
        program.chmod(program.stat().st_mode | stat.S_IXUSR)
        tiny.able.cache_clear()
        self.packed = {name: gzip.compress(name.encode()) for name in tiny.FILES}
        self.enterContext(mock.patch.dict(tiny.FILES, {name: (len(data), hashlib.sha256(data).hexdigest()) for name, data in self.packed.items()}))
        self.asked = []
        self.voice = voice_input.Voice(self.root / 'voice', {'engine': str(program), 'voice_tiny': True}, opener=self.download)
        self.addCleanup(lambda: self.voice._tiny and (self.voice._tiny.stop(), self.voice._tiny.timer and self.voice._tiny.timer.cancel()))

    def download(self, call, timeout):
        self.asked.append(call.full_url)
        return io.BytesIO(self.packed[call.full_url.rsplit('/', 1)[1][:-3]])

    def until_ready(self):
        for _ in range(200):
            if self.voice.status('small')['state'] != 'preparing':
                return self.voice.status('small')
            time.sleep(.02)
        self.fail('still preparing')

    def test_only_the_packs_of_the_languages_spoken_come_down_and_once(self):
        self.assertEqual(self.voice.status('small'), {'state': 'missing'})
        self.voice.language = 'nl'
        self.voice.prepare('small')
        self.assertEqual(self.until_ready(), {'state': 'ready'})
        self.assertEqual([url.rsplit('/', 1)[1] for url in self.asked], ['tinylid.bin.gz', 'silero_vad.onnx.gz', 'nl-sv-no-da-is-af.tzf.gz'])
        self.assertTrue(all(url.startswith(f'https://huggingface.co/TelegramMessenger/TinyASR/resolve/{tiny.REVISION}/models/') for url in self.asked))
        self.assertEqual(self.voice.transcribe(SOUND, 'small', '', 20), {'text': 'dag nl', 'language': 'nl'})
        with self.assertRaises(voice_input.NotReady):
            self.voice.transcribe(b'k\0' + SOUND, 'small', '', 20)  # Korean, for the first time
        self.assertEqual(self.until_ready(), {'state': 'ready'})
        self.assertEqual(self.voice.transcribe(b'k\0' + SOUND, 'small', '', 20)['text'], 'dag ko')
        self.assertEqual(len(self.asked), 4)

    def test_two_languages_in_one_clip_and_a_new_one_among_them(self):
        two = b'k\0' + b'\x00\x20\x00\xe0' * 24000 + b'\0\0' * 16000 + b'\1\x20\x00\xe0' * 32000  # speech, a pause, speech
        two = two[:-2] + b'\0\0'
        self.voice.tiny.get(['nl'])
        heard = self.voice.heard(two)
        self.assertEqual((heard['text'], heard['language']), ('dag nl dag nl', 'nl'))  # Korean isn't here yet: as Dutch this time
        self.assertEqual(self.until_ready(), {'state': 'ready'})
        heard = self.voice.heard(two)
        self.assertEqual(heard['text'], 'dag ko dag nl')
        self.assertGreater(heard['words'][2][1], 3)  # when it was said in the whole clip

    def test_the_language_they_set_is_the_one_for_every_piece(self):
        clip = b'k\0' + b'\x00\x20\x00\xe0' * 24000 + b'\0\0' * 16000 + b'\1\x20\x00\xe0' * 24000 + b'\0\0' * 16000 + b'k\0' + b'\x00\x20\x00\xe0' * 24000
        self.voice.tiny.get(['nl', 'ko', 'fr'])
        asked = []
        with mock.patch.object(self.voice.tiny, 'hear', side_effect=lambda piece, language, timeout: asked.append(language) or {'text': 'x', 'language': language, 'words': []}):
            self.assertEqual(self.voice.heard(clip, 'fr')['language'], 'fr')
        self.assertEqual(asked, ['fr'] * 3)
        self.assertEqual(self.voice.transcribe(clip, 'small', 'nl', 20), {'text': 'dag nl dag nl dag nl', 'language': 'nl'})
        self.assertEqual(self.voice.transcribe(b'k\0' + SOUND, 'small', 'nl', 20)['language'], 'nl')  # a short one that sounds like another

    def test_a_download_that_isnt_what_it_should_be_is_never_used(self):
        self.packed['nl-sv-no-da-is-af.tzf'] = gzip.compress(b'something else')
        self.voice.language = 'nl'
        self.voice.prepare('small')
        self.assertEqual(self.until_ready()['state'], 'failed')
        self.assertFalse(list((self.root / 'voice/tiny').glob('nl-*')))

    def test_the_size_counts_before_anything_is_opened(self):
        name = 'nl-sv-no-da-is-af.tzf'
        with mock.patch.dict(tiny.FILES, {name: (len(self.packed[name]) - 5, tiny.FILES[name][1])}), mock.patch.object(tiny.gzip, 'open') as opened:
            opened.side_effect = lambda source: gzip.GzipFile(fileobj=source)
            with self.assertRaises(RuntimeError):
                self.voice.tiny.get(['nl'])
            self.assertEqual(opened.call_count, 2)  # the two others
        with mock.patch.object(tiny, 'UNPACKED', 3), self.assertRaises(RuntimeError):
            self.voice.tiny.get(['nl'])
        self.assertFalse(self.voice.tiny.has(name))

    def test_faster_whisper_goes_on_until_it_is_ready_and_when_it_wont_load(self):
        with mock.patch.object(self.voice, 'whisper_ready', return_value=True), mock.patch.object(self.voice, '_worker') as worker, \
                mock.patch.object(self.voice, '_line', return_value={'text': 'whisper', 'language': 'nl'}):
            self.assertEqual(self.voice.transcribe(SOUND, 'small', 'nl', 20)['text'], 'whisper')
            self.assertEqual(self.voice.status('small'), {'state': 'ready'})  # nobody waits for the download
            for _ in range(200):
                if not self.voice.preparing:
                    break
                time.sleep(.02)
            self.assertTrue(self.voice.tiny.ready('nl'))
            for _ in range(tiny.BROKEN):
                self.assertEqual(self.voice.transcribe(b'e\0' + SOUND, 'small', 'nl', 20)['text'], 'whisper')
            self.assertIsNone(self.voice.tiny)
            self.assertEqual(worker.call_count, 1 + tiny.BROKEN)
            self.assertFalse((self.root / 'voice/tiny/worked').exists())  # so what faster-whisper has stays

    def test_a_program_that_breaks_starts_again(self):
        self.voice.tiny.get(['nl'])
        for first in (b'x\0', b'e\0'):
            with self.assertRaises(voice_input.OwnerError):
                self.voice.transcribe(first + SOUND, 'small', 'nl', 20)
        self.assertEqual(self.voice.transcribe(SOUND, 'small', 'nl', 20)['text'], 'dag nl')

    def test_what_faster_whisper_kept_goes_only_once_this_one_has_worked(self):
        old = [self.root / 'voice/models/small/model.bin', self.root / 'voice/env/bin/python', self.root / 'voice/ready.json']
        for file in old:
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text('{}')
        self.voice.tiny.get(['nl'])
        for _ in range(tiny.WORKED - 1):
            self.voice.transcribe(SOUND, 'small', 'nl', 20)
        self.assertTrue(all(file.exists() for file in old))
        self.voice.transcribe(SOUND, 'small', 'nl', 20)
        self.assertFalse(any(file.exists() for file in old))
        self.assertTrue(self.voice.ready('small'))

    def test_off_or_with_a_program_from_before_it_is_faster_whisper(self):
        self.assertIsNotNone(self.voice.tiny)
        self.voice.config['voice_tiny'] = False
        self.assertIsNone(self.voice.tiny)
        old = self.root / 'old'
        old.write_text(f'#!{sys.executable}\nraise SystemExit(1)\n')
        old.chmod(0o700)
        self.voice.config.update(voice_tiny=True, engine=str(old))
        self.assertIsNone(self.voice.tiny)

    def test_offline_says_so(self):
        with mock.patch.object(self.voice, 'open', side_effect=urllib.error.URLError('x')):
            self.voice.prepare('small')
            self.assertIn('internet connection', self.until_ready()['error'])


class Pauses(unittest.TestCase):
    def test_cut_in_the_pauses_and_nothing_is_lost(self):
        for noise in (0, 120):
            sound = tone(3) + quiet(.5, noise) + tone(4) + quiet(1, noise) + tone(3)
            pieces = pauses.cut(sound)
            self.assertEqual(b''.join(pieces), sound)
            self.assertEqual([round(len(p) / 2 / pauses.RATE, 1) for p in pieces], [3.2, 4.8, 3.5])

    def test_a_short_breath_or_a_lone_word_is_no_place_to_cut(self):
        self.assertEqual(len(pauses.cut(tone(3) + quiet(.2) + tone(3))), 1)
        self.assertEqual(len(pauses.cut(tone(1) + quiet(.6) + tone(5))), 1)
        for sound in (b'', quiet(60 / pauses.RATE), quiet(8), tone(2)):
            self.assertEqual(b''.join(pauses.cut(sound)), sound)

    def test_without_a_pause_it_is_still_cut(self):
        sound = tone(70)
        pieces = pauses.cut(sound)
        self.assertEqual(b''.join(pieces), sound)
        self.assertTrue(all(len(p) <= 30 * 2 * pauses.RATE for p in pieces))


if __name__ == '__main__':
    unittest.main()
