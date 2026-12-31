"""Voice without OpenClaw on a self-hosted Machine (`voice_own`, machine/voice/own_voice.py): the owner's own Azure resource after their yes, their
own OpenAI key, else the model here. Made-up keys and sound, a made-up answer from Azure."""
import contextlib
import io
import json
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine.app.voice import VoiceApp  # noqa: E402
from machine.app.whatsapp_images import WhatsAppImagesApp  # noqa: E402
from machine.app.workers import LIVE_ENGINE  # noqa: E402
from machine.engine import hearing, route  # noqa: E402
from machine.models import key as model_key  # noqa: E402
from machine.owner_error import OwnerError  # noqa: E402
from machine.voice import cloud_voice, own_voice, pauses, tiny, voice_input, voice_notes  # noqa: E402
from test_cloud_voice import quiet, tone  # noqa: E402

AUTO = {'engine': 'auto', 'model': 'small', 'language': '', 'talk_voice': 'cedar'}
KEY = 'made-up-key'


def left_over(ask, frames):
    """As left_out.filled: a stretch that isn't answered again never costs the text."""
    try:
        return ask(frames)
    except Exception:  # noqa: BLE001
        return ''


class Own(unittest.TestCase):
    def setUp(self):
        cloud_voice._missed.clear()
        self.box = Path(self.enterContext(tempfile.TemporaryDirectory()))
        key = self.box / 'talk.key'
        key.write_text(KEY)
        key.chmod(0o600)
        self.config = {'database': str(self.box / 'events.sqlite'), 'voice_own': True, 'voice_own_model': 'gpt-4o-transcribe-mine', 'openclaw': '/nowhere/openclaw',
                       'openclaw_config': str(self.box / 'openclaw.json'),
                       'talk_gpt_live': {'key_file': str(key), 'url': 'https://mine.openai.azure.com/openai/v1/live/sessions', 'header': 'api-key'}}
        self.sent, self.says = [], 'made-up words'
        self.openclaw = mock.Mock(side_effect=AssertionError('OpenClaw was asked'))
        for patched in (mock.patch.object(model_key, '_open', self.answer), mock.patch.object(voice_input.openclaw_cli, 'run', self.openclaw),
                        mock.patch.object(voice_input.openclaw_cli, 'try_run', self.openclaw)):
            self.enterContext(patched)

    def answer(self, call, timeout=None):
        self.sent.append(call)
        if isinstance(self.says, Exception):
            raise self.says
        return io.BytesIO(json.dumps({'text': self.says}).encode())

    def app(self, openai=None):
        app = VoiceApp.__new__(VoiceApp)
        voice = mock.Mock()
        voice.ready.return_value, voice.status.return_value = True, {'state': 'ready'}
        voice.transcribe.return_value, voice.check.return_value = {'text': 'here', 'language': 'nl'}, None
        voice.root = self.box / 'voice'
        app.config, app._voice, app.store = self.config, voice, mock.MagicMock()
        app._voice_openai = None if openai is None else (float('inf'), openai)
        return app

    def agree(self, yes=True):
        cloud_voice.agree(self.config, yes)

    def openai_key(self):
        self.config['talk_gpt_live'] = {'key_file': self.config['talk_gpt_live']['key_file']}

    def test_nothing_goes_to_azure_before_the_yes_and_the_question_comes_once(self):
        view = self.app().voice_view(AUTO)
        self.assertEqual((view['ask'], view['in_use']), (cloud_voice.CONSENT, 'local'))
        self.assertEqual(self.app().voice_transcribe(tone(1), 1, AUTO)[1], 'local')
        with self.assertRaises(cloud_voice.Failed):
            cloud_voice.written(self.config, tone(1))
        self.assertEqual(self.sent, [])
        view = self.app().voice_agree(True, AUTO) and self.app().voice_view(AUTO)
        self.assertNotIn('ask', view)
        self.assertEqual((view['in_use'], view['azure']), ('azure', {'agreed': True, 'own': True, 'missed': False}))

    def test_a_clip_goes_to_the_owners_resource_with_the_key_in_its_header_only(self):
        self.agree()
        for openai in (None, True, False):  # whatever was known of OpenClaw
            self.assertEqual(self.app(openai).voice_transcribe(tone(1), 1, {**AUTO, 'language': 'nl'}), ({'text': 'made-up words', 'language': 'nl'}, 'azure'))
        call = self.sent[0]
        self.assertEqual(call.full_url, 'https://mine.openai.azure.com/openai/deployments/gpt-4o-transcribe-mine/audio/transcriptions?api-version=2025-04-01-preview')
        self.assertEqual((call.get_header('Api-key'), call.get_header('Authorization')), (KEY, None))
        self.assertNotIn(KEY.encode(), call.data)
        self.openclaw.assert_not_called()

    def test_this_machine_does_it_when_azure_does_not_and_settings_says_so(self):
        self.agree()
        self.says = urllib.error.HTTPError('u', 401, 'm', {}, io.BytesIO(b'PRIVATE'))
        with self.assertLogs('personal-assistant') as logs:
            self.assertEqual(self.app().voice_transcribe(tone(1), 1, AUTO), ({'text': 'here', 'language': 'nl'}, 'local'))
        self.assertNotIn('PRIVATE', str(logs.output))
        self.assertTrue(self.app().voice_view(AUTO)['azure']['missed'])
        self.says = 'back'
        self.app().voice_transcribe(tone(1), 1, AUTO)
        self.assertFalse(self.app().voice_view(AUTO)['azure']['missed'])

    def test_what_is_said_is_never_in_the_log(self):
        self.agree()
        with self.assertLogs('personal-assistant') as logs:
            self.app().voice_transcribe(tone(1), 1, AUTO)
            voice_input.LOG.info('one line')
        self.assertNotIn('made-up words', str(logs.output))

    def test_a_yes_taken_back_or_for_another_resource_counts_no_more(self):
        self.agree()
        self.config['talk_gpt_live']['url'] = 'https://other.openai.azure.com/openai/v1/live/sessions'
        self.assertFalse(cloud_voice.ready(self.config))
        self.agree()
        self.assertTrue(cloud_voice.ready(self.config))
        self.agree(False)
        self.assertFalse(cloud_voice.ready(self.config))
        self.assertEqual(self.app().voice_transcribe(tone(1), 1, {**AUTO, 'engine': 'local'})[1], 'local')
        self.assertEqual(self.sent, [])

    def test_other_people_in_a_meeting_never_go_to_azure(self):
        self.agree()
        self.assertEqual(self.app().voice_transcribe(tone(1), 1, AUTO, away=False)[1], 'local')
        self.assertEqual(self.sent, [])

    def test_an_openai_key_of_their_own_is_used_directly(self):
        self.openai_key()
        self.assertTrue(voice_input.openai_ready(self.config))
        self.assertEqual(self.app().voice_transcribe(tone(1), 1, AUTO), ({'text': 'made-up words', 'language': None}, 'openai'))
        self.assertEqual((self.sent[0].full_url, self.sent[0].get_header('Authorization')), ('https://api.openai.com/v1/audio/transcriptions', 'Bearer ' + KEY))
        self.assertNotIn('ask', self.app().voice_view(AUTO))
        self.assertEqual(voice_notes.way(self.config), 'openclaw')  # its name for "straight there"

    def test_without_any_key_only_this_machine(self):
        del self.config['talk_gpt_live']
        for openai in (None, True, False):
            view = self.app(openai).voice_view(AUTO)
            self.assertEqual((view['in_use'], 'azure' in view, 'ask' in view), ('local', False, False))
            self.assertEqual(self.app(openai).voice_transcribe(tone(1), 1, {**AUTO, 'engine': 'openai'})[1], 'local')
        self.assertFalse(voice_input.openai_ready(self.config))
        self.openclaw.assert_not_called()

    def test_a_key_others_can_read_or_another_address_is_not_used(self):
        for url in ('http://mine.openai.azure.com/x', 'https://mine.openai.azure.com.example/x', 'https://gateway.example/x'):
            self.config['talk_gpt_live']['url'] = url
            self.assertIsNone(own_voice._way(self.config), url)
        self.config['talk_gpt_live']['url'] = 'https://mine.openai.azure.com/x'
        self.assertNotIn(KEY, repr(own_voice.azure(self.config)))
        (self.box / 'talk.key').chmod(0o644)
        self.assertIsNone(own_voice.azure(self.config))

    def test_voice_notes_never_wait_for_openclaw(self):
        with mock.patch.object(voice_notes, 'opens', return_value=True), mock.patch.object(voice_notes, 'pcm', return_value=tone(1)):
            voice = self.app()._voice
            self.assertEqual(voice_notes.way(self.config, voice=voice), 'local')
            self.agree()
            self.assertEqual(voice_notes.way(self.config, voice=voice), 'azure')
            self.assertEqual(voice_notes.azure(self.config, 'note.ogg', voice=voice), 'made-up words')
            self.agree(False)  # within the ten minutes `way` is kept
            self.assertEqual(voice_notes.azure(self.config, 'note.ogg', voice=voice), 'here')
        with self.assertRaises(voice_notes.NotNow):  # `way` said OpenClaw just before the flag went on
            voice_notes.transcribe(self.config, 'note.ogg')
        self.openclaw.assert_not_called()

    def picks(self, app, *engines):
        """The owner's choice as each look finds it, the last one from then on."""
        said = list(engines)
        app.voice_away = lambda: (said.pop(0) if len(said) > 1 else said[0]) != 'local'
        return app

    def test_an_opt_out_stops_a_long_clip_and_this_machine_does_it_whole(self):
        long = b''.join(tone(3) + quiet(.6) for _ in range(6))  # without the model here it goes cut at its pauses
        with mock.patch.object(pauses, 'AT_ONCE', 1):
            self.agree()
            self.assertEqual(self.picks(self.app(), 'auto', 'auto', 'local').voice_transcribe(long, 20, AUTO), ({'text': 'here', 'language': 'nl'}, 'local'))
            self.assertEqual(len(self.sent), 2)
            answer = self.answer
            with mock.patch.object(model_key, '_open', lambda call, timeout=None: (own_voice.forget(self.config), answer(call))[1]):  # the yes taken back meanwhile
                self.assertEqual(self.app().voice_transcribe(long, 20, AUTO)[1], 'local')
            self.assertEqual(len(self.sent), 3)
            self.openai_key()
            self.assertEqual(self.picks(self.app(), 'auto', 'local').voice_transcribe(long, 20, AUTO)[1], 'local')
            self.assertEqual(len(self.sent), 4)

    def test_an_opt_out_before_a_stretch_is_asked_again_counts_for_the_whole_clip(self):
        said = iter([True, False])
        with mock.patch.object(own_voice.left_out, 'written', lambda frames, ask, hear: ask(frames) + left_over(ask, frames)), self.assertRaises(own_voice.Stopped):
            own_voice.written(tone(1), lambda piece: 'text', None, lambda: next(said))

    def test_on_this_machine_takes_the_yes_back_also_while_the_flag_is_off(self):
        self.agree()
        self.config['voice_own'] = False
        app = self.app(False)
        app.talk_view = lambda check=False: {}
        with mock.patch.object(voice_input, 'set_prefs', return_value={**AUTO, 'engine': 'local'}):
            app.voice_action('voice_prefs', {'engine': 'local'})
        self.config['voice_own'] = True
        self.assertFalse(cloud_voice.ready(self.config))

    def test_voice_notes_stay_here_with_on_this_machine_picked(self):
        self.agree()
        app = self.picks(self.app(), 'local')
        app._wa_voice_ready = (float('inf'), 'azure')  # as found before the choice
        with mock.patch.object(voice_notes, 'opens', return_value=True), mock.patch.object(voice_notes, 'pcm', return_value=tone(1)):
            self.assertEqual(WhatsAppImagesApp.whatsapp_voice_ready(app), 'local')
            self.assertEqual(voice_notes.azure(self.config, 'n', voice=app._voice, allowed=app.voice_away), 'here')
            self.openai_key()
            self.assertEqual(voice_notes.transcribe(self.config, 'n', voice=app._voice, allowed=app.voice_away), 'here')
            with self.assertRaises(voice_notes.NotNow):
                voice_notes.transcribe(self.config, 'n', allowed=app.voice_away)
        self.assertEqual(self.sent, [])

    def test_no_route_ends_at_openclaw(self):
        gateway = route.Route('http://127.0.0.1:18789' + route.THROUGH, 'k', 'gpt-transcribe', 'openai')
        self.assertEqual(gateway.kind(), 'openclaw')
        with mock.patch.object(route, 'way_to', return_value=gateway), mock.patch.object(hearing, '_azure', return_value=None), \
                mock.patch.dict(route.CHECKED, {'openai sound': 'made up'}):
            self.assertIsNone(hearing.by(self.config))
            self.assertIs(hearing.by({**self.config, 'voice_own': False}), gateway)
        app = self.app(True)
        app._voice_oa = mock.Mock()
        for local in (True, False):  # the key goes between the choice of the engine and the upload
            app._voice.ready.return_value = local
            with mock.patch.object(voice_input, 'in_use', return_value='openai'), mock.patch.object(voice_input, 'direct', return_value=None), \
                    contextlib.nullcontext() if local else self.assertRaises(OwnerError):
                self.assertEqual(app.voice_transcribe(tone(1), 1, {**AUTO, 'engine': 'openai'})[1], 'local')
        app._voice_oa.transcribe.assert_not_called()
        self.openclaw.assert_not_called()

    def test_only_a_self_hosted_machine_has_it(self):
        self.agree()
        hosted = {**self.config, 'manage_url': 'https://app.example/m'}
        self.assertFalse(own_voice.on(hosted) or own_voice.ready(hosted))
        self.assertIsNone(own_voice.azure(hosted))
        with mock.patch.object(tiny, 'able', return_value=True):
            self.assertFalse(tiny.on(hosted))

    def test_off_by_default_and_taken_without_a_restart(self):
        self.agree()
        del self.config['voice_own']
        self.assertIsNone(own_voice.azure(self.config))
        self.assertIsNone(cloud_voice.state(self.config))
        self.assertLessEqual({'voice_own', 'voice_own_model'}, set(LIVE_ENGINE))
        with mock.patch.object(tiny, 'able', return_value=True):
            self.assertFalse(tiny.on(self.config))
            self.assertTrue(tiny.on({**self.config, 'voice_own': True}))
            self.assertFalse(tiny.on({**self.config, 'voice_own': True, 'voice_tiny': False}))

    def test_a_yes_that_could_not_be_kept_is_no_yes(self):
        with mock.patch.object(own_voice, 'agree', side_effect=OSError), self.assertRaises(OwnerError):
            self.app().voice_agree(True, AUTO)
        with contextlib.suppress(FileNotFoundError):
            self.assertFalse(own_voice.ready(self.config))


if __name__ == '__main__':
    unittest.main()
