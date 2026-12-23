"""A clip written down by the owner's own provider (machine/engine/hearing.py): the form it gets, and who is asked."""
import email
import io
import json
import sys
import urllib.error
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine.engine import hearing  # noqa: E402
from test_engine_route import KEY, Settings  # noqa: E402


class Hearing(Settings):
    def setUp(self):
        super().setUp()
        self.openclaw('openai/gpt-6-luna', profiles={'a': ('openai', 'api_key')})
        self.assertIsNone(hearing.by(self.config))  # until a real clip was tried
        self.enterContext(mock.patch.dict(hearing.routes.CHECKED, {'openai sound': 'a test', 'mistral sound': 'a test'}))

    def test_who_hears(self):
        self.openclaw('anthropic/claude-opus-5-6', profiles={'a': ('anthropic', 'api_key')})
        self.assertIsNone(hearing.by(self.config))
        self.openclaw('anthropic/claude-opus-5-6', profiles={'a': ('mistral', 'api_key')})
        self.assertEqual(hearing.by(self.config).provider, 'mistral')
        self.openclaw('openai/gpt-6-luna')
        self.plan(background=True, fresh=True)
        self.assertIsNone(hearing.by(self.config))

    def test_azure_with_a_model_the_owner_listed(self):
        def entry(model, name='azure-openai', address='https://x.openai.azure.com/openai/v1'):
            self.openclaw(name + '/gpt-6-luna', providers={name: {'api': 'azure-openai-responses' if name != 'included' else 'openai-responses', 'baseUrl': address,
                                                                  'apiKey': self.ref, 'models': [{'id': 'gpt-6-luna'}, {'id': model}]}})
            return hearing.by(self.config)
        way, calls = entry('gpt-transcribe'), []
        self.assertEqual(hearing.written(way, b'x', opener=lambda call, timeout: calls.append(call) or io.BytesIO(b'{"text": "Hallo"}')), 'Hallo')
        self.assertEqual((way.model, calls[0].get_header('Api-key'), calls[0].get_header('Authorization')), ('gpt-transcribe', 'file-key', None))
        self.assertIsNone(entry('gpt-6.1-terra'))
        self.assertIsNone(entry('gpt-transcribe', address='https://x.example/v1'))
        self.assertIsNone(entry('gpt-transcribe', 'included', 'https://x.example/ai/v1'))

    def test_the_clip_goes_as_a_form(self):
        self.openclaw('openai/gpt-6-luna', profiles={'a': ('openai', 'api_key')})
        calls, clip = [], bytes(range(256)) * 4

        def opener(call, timeout):
            calls.append(call)
            return io.BytesIO(json.dumps({'text': ' Zoë belt. '}).encode())
        self.assertEqual(hearing.written(hearing.by(self.config), clip, 'ogg', 'nl', opener=opener), 'Zoë belt.')
        [call] = calls
        self.assertEqual((call.full_url, call.get_header('Authorization')), ('https://api.openai.com/v1/audio/transcriptions', 'Bearer ' + KEY + 'openai'))
        form = email.message_from_bytes(b'Content-Type: ' + call.get_header('Content-type').encode() + b'\r\n\r\n' + call.data)
        parts = {p.get_param('name', header='content-disposition'): p.get_payload(decode=True) for p in form.get_payload()}
        self.assertEqual(parts, {'model': b'gpt-transcribe', 'language': b'nl', 'file': clip})

    def test_no_words_of_the_providers(self):
        self.openclaw('openai/gpt-6-luna', profiles={'a': ('openai', 'api_key')})

        def opener(call, timeout):
            raise urllib.error.HTTPError(call.full_url, 429, 'PRIVATE', {}, io.BytesIO(b'PRIVATE'))
        with self.assertLogs('personal-assistant', 'INFO') as log, self.assertRaisesRegex(hearing.Failed, '^rate_limited$'):
            hearing.written(hearing.by(self.config), b'x', opener=opener)
        self.assertNotIn('PRIVATE', ' '.join(log.output))
        with self.assertRaisesRegex(hearing.Failed, 'clip'):
            hearing.written(hearing.by(self.config), b'', opener=self.fail)
