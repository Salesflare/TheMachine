"""Voice while OpenClaw isn't used (machine/engine/hearing.py, machine/voice/voice_notes.py): first a speech model the owner listed for an
address of their own, then Included AI's, then the one on this computer, and never an `openclaw` command."""
import array
import io
import json
import sys
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine.models import key as model_key  # noqa: E402
import models  # noqa: E402
from machine.app.voice import VoiceApp  # noqa: E402
from machine.engine import hearing, trial  # noqa: E402
from machine.voice import voice_input, voice_notes  # noqa: E402
from test_engine_route import Settings  # noqa: E402

RATE = voice_input.RATE


class Without(Settings):
    def setUp(self):
        super().setUp()
        self.config.update(own_loop=True, openclaw_off='unused', database=str(self.folder / 'events.sqlite'))
        self.sent, self.says = [], 'The meeting has moved to Thursday afternoon.'
        self.enterContext(mock.patch.object(model_key, '_open', self.answer))
        self.enterContext(mock.patch.dict(hearing._asked, clear=True))
        self.never = mock.Mock(side_effect=AssertionError('an openclaw command'))
        self.note = self.folder / 'note.ogg'
        self.note.write_bytes(b'OggS PRIVATE')
        self.voice = mock.Mock(tiny=None)
        self.voice.status.return_value = {'state': 'failed'}
        self.voice.ready.side_effect = lambda model: model == 'small'
        self.voice.transcribe.side_effect = lambda frames, model, language, timeout: {'text': f'{len(frames) // 2 // RATE}s', 'language': 'nl'}
        self.engine('printf "\\001\\000\\002\\000"')
        voice_notes._opens.cache_clear()

    def engine(self, does):
        program = self.folder / 'engine'
        program.write_text(f'#!/bin/sh\n[ "$*" = "pcm 600" ] || exit 1\n{does}\n')
        program.chmod(0o700)
        self.config['engine'] = str(program)

    def answer(self, call, timeout):
        self.sent.append(call)
        if isinstance(self.says, Exception):
            raise self.says
        return io.BytesIO(json.dumps({'text': self.says}).encode())

    def gateway(self, *listed, **more):
        self.openclaw('openai/gpt-6-luna', providers={'mine': {'api': 'openai-responses', 'baseUrl': 'https://x.example/v1', 'apiKey': self.ref, 'models': [{'id': m} for m in listed]}}, **more)

    def test_a_listed_model_behind_the_owners_own_address(self):
        self.gateway('gpt-6-luna', 'whisper-large')
        self.assertIsNone(voice_input.direct(self.config))  # nothing of the owner's goes there before it wrote down our clip
        self.assertTrue(voice_input.openai_ready(self.config, self.never))
        self.assertEqual([call.full_url for call in self.sent], ['https://x.example/v1/audio/transcriptions'])
        self.assertIn(hearing.CLIP.read_bytes(), self.sent[0].data)
        self.assertTrue(voice_input.openai_ready(self.config, self.never))
        self.assertEqual(len(self.sent), 1)  # asked once
        self.assertNotIn('x.example', (self.folder / trial.FILE).read_text())
        self.says = 'Hallo'
        self.assertEqual(voice_notes.way(self.config, self.never, self.voice), 'openclaw')
        self.assertEqual(voice_notes.transcribe(self.config, self.note, self.never), 'Hallo')
        self.assertEqual(voice_input.openai_transcribe(self.config, self.folder / 'clips', b'\0\0' * 1600, 'nl', self.never)['text'], 'Hallo')
        self.assertTrue(all(b'\r\n\r\nwhisper-large\r\n' in call.data for call in self.sent))
        app = VoiceApp.__new__(VoiceApp)
        app.config, app._voice_openai, app._voice = self.config, (float('inf'), True), self.voice
        self.voice.status.return_value = {'state': 'missing'}
        with mock.patch.object(voice_input, 'openai_ready', return_value=True):
            self.assertTrue(app.voice_view({'engine': 'auto', 'model': 'small', 'language': ''}, check=True)['own_model'])  # Settings doesn't say OpenAI
        self.says = TimeoutError()
        with self.assertRaisesRegex(Exception, '^Your speech-to-text model'):
            voice_input.openai_transcribe(self.config, self.folder / 'clips', b'\0\0' * 1600, 'nl', self.never)

    def test_one_that_did_not_write_it_down_gets_nothing_else(self):
        self.gateway('gpt-6-luna', 'whisper-large')
        for self.says in ('something else', '', TimeoutError()):
            hearing._asked.clear()
            self.assertFalse(voice_input.openai_ready(self.config, self.never))
            asked = len(self.sent)
            self.assertFalse(voice_input.openai_ready(self.config, self.never))
            self.assertEqual(len(self.sent), asked)  # not again for a while
        self.assertEqual(voice_notes.way(self.config, self.never, self.voice), 'local')

    def test_what_is_never_asked(self):
        for name, change in {'no sound model listed': lambda: self.gateway('gpt-6-luna'), 'OpenClaw in use': lambda: self.config.update(openclaw_off=False) or self.gateway('whisper-large'),
                             'sound turned off': lambda: self.gateway('whisper-large') or self.setting(tools={'media': {'audio': {'enabled': False}}})}.items():
            with self.subTest(name):
                change()
                hearing._asked.clear()
                self.assertFalse(voice_input.openai_ready(self.config, mock.Mock(side_effect=FileNotFoundError)))
        self.assertTrue(all(b'PRIVATE' not in call.data for call in self.sent))

    def setting(self, **more):
        path = Path(self.config['openclaw_config'])
        path.write_text(json.dumps({**json.loads(path.read_text()), **more}))

    def test_included_ai_comes_after_the_owners_own_and_before_this_computer(self):
        self.config['google_broker'] = {'url': 'https://cloud.example'}
        with mock.patch.object(models, 'included', return_value=True):
            self.gateway('gpt-6-luna')
            self.assertEqual(voice_notes.way(self.config, self.never, self.voice), 'included')
            self.gateway('gpt-6-luna', 'whisper-large')
            voice_input.openai_ready(self.config, self.never)
            self.assertEqual(voice_notes.way(self.config, self.never, self.voice), 'openclaw')

    def test_this_computer_writes_down_what_nothing_else_does(self):
        self.gateway('gpt-6-luna')
        self.assertEqual(voice_notes.way(self.config, self.never, self.voice), 'local')
        seen = {}
        self.assertEqual(voice_notes.here(self.config, self.voice, self.note, seen), '0s')
        self.assertEqual((seen, self.sent), ({'provider': 'local', 'model': 'small'}, []))
        self.assertEqual(self.voice.transcribe.call_args.args[:3], (b'\1\0\2\0', 'small', None))
        self.assertIsNone(voice_notes.way(self.config, self.never))
        self.assertIsNone(voice_notes.way({**self.config, 'openclaw_off': False}, mock.Mock(side_effect=FileNotFoundError), self.voice))  # with OpenClaw: as today
        self.voice.ready.side_effect = lambda model: False
        self.assertIsNone(voice_notes.way(self.config, self.never, self.voice))

    def test_an_engine_from_before_it_could_open_a_note(self):
        self.gateway('gpt-6-luna')
        self.engine('exit 1')
        voice_notes._opens.cache_clear()
        self.assertIsNone(voice_notes.way(self.config, self.never, self.voice))
        self.assertIsNone(voice_notes.here(self.config, self.voice, self.note))
        self.voice.transcribe.assert_not_called()

    def test_a_long_note_goes_in_pieces_cut_where_it_is_quiet(self):
        sound = array.array('h', [1000] * (70 * RATE))
        for at in (20, 41, 60):
            sound[at * RATE:at * RATE + RATE // 2] = array.array('h', [0] * (RATE // 2))
        pieces = [array.array('h', piece) for piece in voice_notes._pieces(sound.tobytes())]
        self.assertEqual(array.array('h', b''.join(p.tobytes() for p in pieces)), sound)  # nothing lost, nothing twice
        self.assertTrue(all(len(p) <= 30 * RATE for p in pieces))
        self.assertTrue(all(p[-1] == 0 for p in pieces[:-1]))
        with mock.patch.object(voice_notes, '_pcm', return_value=sound.tobytes()):
            said = voice_notes.here(self.config, self.voice, self.note)
        self.assertEqual(len(said.split()), len(pieces))
        self.assertEqual([call.args[2] for call in self.voice.transcribe.call_args_list], [None] + ['nl'] * (len(pieces) - 1))
        self.voice.transcribe.side_effect = voice_input.NotReady  # that language comes down first: later again, and not the note's fault
        with self.assertRaises(voice_notes.NotNow):
            voice_notes.here(self.config, self.voice, self.note)

    def test_who_picked_openai_goes_on_here(self):
        prefs = {'engine': 'openai', 'model': 'small', 'language': ''}
        self.assertEqual(voice_input.in_use(self.config, prefs, False), 'local')
        self.assertEqual(voice_input.in_use(self.config, prefs, True), 'openai')
        self.assertEqual(voice_input.in_use({}, prefs, False), 'openai')
        app = VoiceApp.__new__(VoiceApp)
        app.config, app._voice_openai, app._voice = self.config, (float('inf'), False), self.voice
        self.assertEqual(app.voice_transcribe(b'\0\0' * RATE, 1, prefs)[1], 'local')


if __name__ == '__main__':
    import unittest
    unittest.main()
