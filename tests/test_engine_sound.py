"""Clips written down straight from here (voice_input.direct): voice input and WhatsApp voice notes go to OpenAI with the
owner's own key only where OpenClaw would send them there too, once, and everyone else keeps today's way."""
import io
import json
import subprocess
import sys
import urllib.error
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine.models import key as model_key  # noqa: E402
from machine.voice import voice_input  # noqa: E402
from machine.voice import voice_notes  # noqa: E402
from machine.app.voice import VoiceApp  # noqa: E402
from machine.engine import hearing  # noqa: E402
from test_engine_route import Settings  # noqa: E402

KEYS = {'a': ('openai', 'api_key')}


class Sound(Settings):
    def setUp(self):
        super().setUp()
        self.config['own_loop'] = True
        self.enterContext(mock.patch.dict(hearing.routes.CHECKED, {'openai sound': 'a test', 'mistral sound': 'a test'}))
        self.sent, self.fails = [], None
        self.enterContext(mock.patch.object(model_key, '_open', self.answer))
        self.openclaw_asked = mock.Mock(return_value=subprocess.CompletedProcess([], 0, json.dumps({'ok': True, 'outputs': [{'text': 'by OpenClaw'}]}), ''))
        self.note = self.folder / 'note.ogg'
        self.note.write_bytes(b'OggS made up')

    def answer(self, call, timeout):
        self.sent.append(call)
        if self.fails:
            raise self.fails
        return io.BytesIO(b'{"text": " straight "}')

    def setting(self, **more):
        path = Path(self.config['openclaw_config'])
        path.write_text(json.dumps({**json.loads(path.read_text()), **more}))

    def heard(self):
        """(a WhatsApp voice note, a clip of the owner's) as text, with OpenClaw's command as given"""
        return (voice_notes.transcribe(self.config, self.note, self.openclaw_asked),
                voice_input.openai_transcribe(self.config, self.folder / 'clips', b'\0\0' * 1600, 'nl', self.openclaw_asked)['text'])

    def test_with_a_key_of_their_own(self):
        self.openclaw('openai/gpt-6-luna', profiles=KEYS)
        self.assertEqual(self.heard(), ('straight', 'straight'))
        self.openclaw_asked.assert_not_called()
        self.assertEqual({call.full_url for call in self.sent}, {'https://api.openai.com/v1/audio/transcriptions'})
        note, clip = (call.data for call in self.sent)
        self.assertTrue(b'gpt-transcribe' in note and b'name="language"' not in note and b'OggS made up' in note)
        self.assertTrue(b'gpt-4o-transcribe' in clip and b'\r\nnl\r\n' in clip and b'RIFF' in clip)  # the model voice input has today
        self.assertFalse((self.folder / 'clips').exists())  # no clip on disk
        never = mock.Mock(side_effect=AssertionError)
        self.assertTrue(voice_input.openai_ready(self.config, never) and voice_notes.ready(self.config, never))
        seen = {}
        voice_notes.transcribe(self.config, self.note, never, seen)
        self.assertEqual(seen, {'provider': 'openai', 'model': 'gpt-transcribe'})

    def test_everyone_else_keeps_todays_way(self):
        cases = {'the flag off': lambda: self.config.update(own_loop=False),
                 'a ChatGPT sign-in': lambda: self.openclaw('openai/gpt-6-luna', profiles={**KEYS, 'b': ('openai', 'oauth')}),
                 'no key': lambda: self.openclaw('openai/gpt-6-luna'),
                 'an address of their own': lambda: self.openclaw('openai/x', providers={'openai': {'api': 'openai-responses', 'baseUrl': 'https://x.example/v1', 'apiKey': self.ref}}),
                 'sound switched off there': lambda: self.setting(tools={'media': {'audio': {'enabled': False}}}),
                 'a list of their own': lambda: self.setting(tools={'media': {'models': [{'provider': 'groq', 'capabilities': ['audio']}]}}),
                 'only Mistral': lambda: self.openclaw('mistral/mistral-large-latest', profiles={'a': ('mistral', 'api_key')}),
                 'not checked with a real clip': lambda: hearing.routes.CHECKED.pop('openai sound')}
        for name, change in cases.items():
            with self.subTest(name):
                self.config['own_loop'] = True
                self.openclaw('openai/gpt-6-luna', profiles=KEYS)
                change()
                self.assertEqual(self.heard(), ('by OpenClaw', 'by OpenClaw'))
        self.assertEqual(self.sent, [])

    def test_a_main_model_of_another_provider(self):
        """OpenClaw may prefer another for a voice note then; voice input names OpenAI itself."""
        self.openclaw('anthropic/claude-opus-5-6', profiles={**KEYS, 'b': ('anthropic', 'api_key')})
        self.assertEqual(self.heard(), ('by OpenClaw', 'straight'))

    def test_azure_when_the_owner_listed_a_model_for_it(self):
        def azure(*models, main='azure-openai/gpt-6-luna', **more):
            self.openclaw(main, profiles=more.pop('profiles', None), providers={'azure-openai': {
                'api': 'azure-openai-responses', 'baseUrl': 'https://x.openai.azure.com/openai/v1', 'apiKey': self.ref, 'models': [{'id': m} for m in models], **more}})
        azure('gpt-6-luna', 'gpt-transcribe')
        self.assertEqual(self.heard(), ('straight', 'straight'))
        for call in self.sent:
            self.assertEqual((call.full_url, call.get_header('Api-key'), call.get_header('Authorization')), ('https://x.openai.azure.com/openai/v1/audio/transcriptions', 'file-key', None))
            self.assertIn(b'\r\n\r\ngpt-transcribe\r\n', call.data)
        self.sent.clear()
        azure('gpt-6-luna', 'gpt-transcribe', main='anthropic/claude-opus-5-6', profiles={'b': ('anthropic', 'api_key')})
        self.assertEqual(self.heard(), ('by OpenClaw', 'straight'))  # as with OpenAI's
        self.sent.clear()
        for change in (lambda: azure('gpt-6-luna'), lambda: azure('gpt-6-luna', 'gpt-transcribe', baseUrl='https://x.example/v1'),
                       lambda: (azure('gpt-6-luna', 'gpt-transcribe'), hearing.routes.CHECKED.pop('azure sound'))):
            change()
            self.assertEqual(self.heard(), ('by OpenClaw', 'by OpenClaw'))
        self.assertEqual(self.sent, [])

    def test_the_older_model_is_asked_under_its_deployment(self):
        self.openclaw('azure-openai/gpt-6-luna', providers={'azure-openai': {'api': 'azure-openai-responses', 'baseUrl': 'https://x.openai.azure.com/openai/v1',
                                                                             'apiKey': self.ref, 'models': [{'id': 'gpt-6-luna'}, {'id': 'gpt-4o-transcribe-global'}]}})
        self.assertEqual(hearing._address(hearing.by(self.config)),
                         'https://x.openai.azure.com/openai/deployments/gpt-4o-transcribe-global/audio/transcriptions?api-version=2025-03-01-preview')

    def test_a_clip_for_openai_never_moves_to_azure(self):
        azure = {'azure-openai': {'api': 'azure-openai-responses', 'baseUrl': 'https://x.openai.azure.com/openai/v1', 'apiKey': self.ref, 'models': [{'id': 'gpt-transcribe'}]}}
        hearing.routes.CHECKED.pop('openai sound')
        for name, more in {'a ChatGPT sign-in': {'profiles': {'a': ('openai', 'oauth')}}, 'a key': {'profiles': KEYS},
                           'an entry of their own': {'providers': {**azure, 'openai': {'api': 'openai-responses', 'baseUrl': 'https://x.example/v1', 'apiKey': self.ref}}}}.items():
            with self.subTest(name):
                self.openclaw('azure-openai/gpt-6-luna', **{'providers': azure, **more})
                self.assertEqual(self.heard(), ('by OpenClaw', 'by OpenClaw'))
        self.openclaw('azure-openai/gpt-6-luna', providers=azure)
        self.assertEqual(self.heard(), ('straight', 'straight'))
        self.setting(auth={'profiles': {'openai:me': {'provider': 'openai', 'mode': 'oauth'}}})
        self.assertEqual(self.heard(), ('by OpenClaw', 'by OpenClaw'))
        self.openclaw('azure-openai/gpt-6-luna', providers=azure)
        self.fails = TimeoutError()
        with self.assertRaisesRegex(Exception, 'Azure didn’t answer'):
            voice_input.openai_transcribe(self.config, self.folder / 'clips', b'\0\0' * 1600, 'nl', self.openclaw_asked)

    def test_azure_takes_all_of_it_once_openclaw_is_not_used(self):
        listed = [{'id': 'gpt-6-luna'}, {'id': 'gpt-transcribe'}]
        self.openclaw('openai/gpt-6-luna', profiles={'a': ('openai', 'oauth')}, providers={'azure-openai': {
            'api': 'azure-openai-responses', 'baseUrl': 'https://x.openai.azure.com/openai/v1', 'apiKey': self.ref, 'models': listed}})
        self.assertEqual(self.heard(), ('by OpenClaw', 'by OpenClaw'))
        self.config['openclaw_off'] = 'unused'
        self.assertEqual(self.heard(), ('straight', 'straight'))
        self.assertEqual({call.full_url for call in self.sent}, {'https://x.openai.azure.com/openai/v1/audio/transcriptions'})
        self.assertEqual(voice_notes.way(self.config, mock.Mock(side_effect=AssertionError)), 'openclaw')
        listed.pop()
        self.openclaw('openai/gpt-6-luna', providers={'azure-openai': {
            'api': 'azure-openai-responses', 'baseUrl': 'https://x.openai.azure.com/openai/v1', 'apiKey': self.ref, 'models': listed}})
        self.assertIsNone(voice_input.direct(self.config))  # none listed: the speech recognition here

    def test_a_clip_is_sent_once(self):
        self.openclaw('openai/gpt-6-luna', profiles=KEYS)
        app = VoiceApp.__new__(VoiceApp)
        app.config, app._voice_oa, app.store = self.config, mock.Mock(), mock.MagicMock()
        self.enterContext(mock.patch.object(VoiceApp, 'dictation', mock.Mock(root=self.folder)))
        app.dictation.ready.return_value = True
        app.dictation.transcribe.return_value = {'text': 'on this Machine'}
        for problem in (urllib.error.HTTPError('x', 401, 'x', {}, io.BytesIO()), urllib.error.HTTPError('x', 500, 'x', {}, io.BytesIO()), TimeoutError()):
            with self.subTest(problem):
                self.sent.clear()
                self.fails, app._voice_openai = problem, (float('inf'), True)
                self.assertIsNone(voice_notes.transcribe(self.config, self.note, self.openclaw_asked))
                self.assertEqual(len(self.sent), 1)
                self.assertEqual(app.voice_transcribe(b'\0\0' * 1600, 1, {'engine': 'auto', 'model': 'small', 'language': ''}), ({'text': 'on this Machine'}, 'local'))
                self.assertEqual(len(self.sent), 2)
        self.openclaw_asked.assert_not_called()
        app._voice_oa.transcribe.assert_not_called()


if __name__ == '__main__':
    import unittest
    unittest.main()
