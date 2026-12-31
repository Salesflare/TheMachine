"""What the owner says, written down on Azure through the control plane (machine/voice/cloud_voice.py): only after their yes, cut at the
pauses with nothing lost, and this Machine does it itself whenever that fails. A made-up control plane and made-up sound."""
import array
import io
import json
import math
import sys
import types
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine import openclaw_cli  # noqa: E402
from machine.app.voice import VoiceApp  # noqa: E402
from machine.voice import cloud_voice, left_out, pauses, voice_input, voice_notes  # noqa: E402

RATE = pauses.RATE
CONFIG = {'manage_url': 'https://app.example/m', 'google_broker': {'url': 'https://app.example/broker'}, 'openclaw_off': 'unused'}


def tone(seconds, loud=6000):
    return array.array('h', [int(loud * math.sin(n / 9)) for n in range(int(seconds * RATE))]).tobytes()


def quiet(seconds, noise=0):
    return array.array('h', [(n * 7919 % (2 * noise + 1)) - noise for n in range(int(seconds * RATE))]).tobytes()


class Cloud(unittest.TestCase):
    def setUp(self):
        cloud_voice._known.clear()
        self.config, self.sent, self.says = dict(CONFIG), [], {'agreed': True, 'left': 600, 'minutes': 300}
        self.text = lambda number: {'text': f'part {number}'}
        for patched in (mock.patch.object(cloud_voice.NO_REDIRECTS, 'open', self.answer), mock.patch.object(cloud_voice.sources, 'credential', return_value='made-up')):
            self.enterContext(patched)

    def answer(self, call, timeout):
        self.sent.append(call)
        if call.get_header('Content-type').startswith('audio/'):
            found = self.text(len([c for c in self.sent if c.get_header('Content-type').startswith('audio/')]))
        else:
            do = json.loads(call.data)['do']
            if do != 'state':
                self.says = {**self.says, 'agreed': do == 'agree'}
            found = self.says
        if isinstance(found, Exception):
            raise found
        return io.BytesIO(json.dumps(found).encode())

    def refuse(self, status, code):
        return urllib.error.HTTPError('u', status, 'm', {}, io.BytesIO(json.dumps({'error': {'code': code, 'message': 'PRIVATE'}}).encode()))

    def clips(self):
        return [c for c in self.sent if c.get_header('Content-type') == 'audio/wav']

    def app(self, openai=False, local=True):
        app = VoiceApp.__new__(VoiceApp)
        voice = mock.Mock()
        voice.ready.return_value, voice.status.return_value = local, {'state': 'ready' if local else 'missing'}
        voice.transcribe.return_value, voice.check.return_value = {'text': 'here', 'language': 'nl'}, None
        app.config, app._voice, app._voice_openai, app.store = self.config, voice, (float('inf'), openai), mock.MagicMock()
        return app

    PREFS = {'engine': 'auto', 'model': 'small', 'language': '', 'talk_voice': 'cedar'}


class Joined(unittest.TestCase):
    def test_the_texts_come_back_in_order_and_one_failure_fails_all(self):
        sound = tone(3) + quiet(.6) + tone(4) + quiet(.6) + tone(5)
        self.assertEqual(pauses.joined(sound, lambda piece: f' {len(piece) // 2 // RATE} '), '3 4 5')
        with self.assertRaises(OSError):
            pauses.joined(sound, mock.Mock(side_effect=['a', OSError(), 'c']))


class Asked(Cloud):
    def test_only_a_hosted_machine_whose_control_plane_offers_it(self):
        self.assertTrue(cloud_voice.ready(self.config))
        self.assertEqual({c.full_url for c in self.sent}, {'https://app.example/ai/v1/voice'})
        self.sent.clear()
        for config in ({}, {**CONFIG, 'manage_url': ''}, {**CONFIG, 'google_broker': {'url': 'http://app.example'}}, {**CONFIG, 'google_broker': {}}):
            self.assertIsNone(cloud_voice.state(config))
        self.assertEqual(self.sent, [])
        cloud_voice._known.clear()
        self.says = self.refuse(404, '')
        self.assertFalse(cloud_voice.ready(self.config) or cloud_voice.ready(self.config))
        self.assertEqual(len(self.sent), 1)  # kept a while

    def test_the_question_comes_only_where_this_machine_would_do_it(self):
        self.says['agreed'] = False
        app = self.app()
        view = app.voice_view(self.PREFS)
        self.assertEqual((view['ask'], view['in_use'], view['use']), (cloud_voice.CONSENT, 'local', 'local'))
        for prefs, openai in (({**self.PREFS, 'engine': 'local'}, False), (self.PREFS, True), (self.PREFS, None)):
            self.assertNotIn('ask', self.app(openai).voice_view(prefs))
        self.says['left'] = 0
        cloud_voice._known.clear()
        self.assertNotIn('ask', app.voice_view(self.PREFS))

    def test_a_yes_goes_to_the_control_plane_and_a_no_keeps_it_here(self):
        self.says['agreed'] = False
        app = self.app()
        with mock.patch.object(voice_input, 'prefs', return_value=self.PREFS):
            view = app.voice_action('voice_agree', {'yes': True})
            self.assertEqual((view['in_use'], view['use'], 'ask' in view), ('azure', 'azure', False))
            with mock.patch.object(voice_input, 'set_prefs', return_value={**self.PREFS, 'engine': 'local'}) as kept:
                view = app.voice_action('voice_agree', {'yes': False})
            self.assertEqual((kept.call_args.args[1], view['in_use']), ({'engine': 'local'}, 'local'))
        self.assertFalse(self.says['agreed'])


class Clips(Cloud):
    def test_the_pieces_go_with_the_language_and_their_text_comes_back(self):
        app, sound = self.app(), tone(3) + quiet(.6) + tone(4)
        self.assertEqual(app.voice_transcribe(sound, 7.6, {**self.PREFS, 'language': 'nl'})[1], 'azure')
        self.assertEqual({c.get_header('X-language') for c in self.clips()}, {'nl'})
        self.assertEqual(len(self.clips()), 2)
        self.assertEqual(cloud_voice.state(self.config)['left'], 592)
        app._voice.transcribe.assert_not_called()

    def test_this_machine_does_it_when_azure_cannot(self):
        for error in (self.refuse(502, 'upstream_unavailable'), self.refuse(429, 'voice_used_up'), TimeoutError()):
            with self.subTest(error):
                self.text = lambda number, error=error: error
                self.assertEqual(self.app().voice_transcribe(tone(3), 3, self.PREFS), ({'text': 'here', 'language': 'nl'}, 'local'))

    def test_nothing_goes_out_before_a_yes_or_with_on_this_machine(self):
        self.says['agreed'] = False
        self.assertEqual(self.app().voice_transcribe(tone(3), 3, self.PREFS)[1], 'local')
        self.says['agreed'] = True
        cloud_voice._known.clear()
        self.assertEqual(self.app().voice_transcribe(tone(3), 3, {**self.PREFS, 'engine': 'local'})[1], 'local')
        self.assertEqual(self.app().voice_transcribe(tone(3), 3, self.PREFS, away=False)[1], 'local')  # Listen all day: other people too
        self.assertEqual(self.clips(), [])

    def test_a_refusal_never_shows_the_providers_words(self):
        self.text = lambda number: self.refuse(502, 'upstream_unavailable')
        with self.assertLogs('personal-assistant') as logs, self.assertRaises(cloud_voice.Failed) as failed:
            cloud_voice.written(self.config, tone(3))
        self.assertNotIn('PRIVATE', str(failed.exception) + str(logs.output))


class Notes(Cloud):
    def test_a_voice_note_goes_there_after_a_yes_and_else_stays_here(self):
        voice = types.SimpleNamespace(ready=lambda model: True)
        run = mock.Mock(side_effect=AssertionError('an openclaw command'))
        with mock.patch.object(voice_notes, 'pcm', return_value=tone(3) + quiet(.6) + tone(4)), mock.patch.object(voice_notes, 'opens', return_value=True), \
                mock.patch.object(voice_input, 'direct', return_value=None), mock.patch.object(voice_notes, 'ready', return_value=False), \
                mock.patch.object(voice_notes.models, 'included', return_value=False):
            self.assertEqual(voice_notes.way(self.config, run, voice), 'azure')
            seen = {}
            self.assertEqual(sorted(voice_notes.azure(self.config, 'note.ogg', seen).split()), ['1', '2', 'part', 'part'])
            self.assertEqual(seen['provider'], 'azure')
            self.text = lambda number: self.refuse(429, 'voice_used_up')
            self.says['left'] = 0
            with self.assertRaises(openclaw_cli.SlotBusy):
                voice_notes.azure(self.config, 'note.ogg')
            self.assertEqual(voice_notes.way(self.config, run, voice), 'local')

    def test_when_azure_does_not_answer_the_model_here_writes_the_note_down(self):
        voice = types.SimpleNamespace(ready=lambda model: True, check=lambda: None)
        with mock.patch.object(voice_notes, 'pcm', return_value=tone(3)), mock.patch.object(voice_notes, 'opens', return_value=True), \
                mock.patch.object(voice_notes, 'here', return_value='here') as here:
            for refused in (OSError(), self.refuse(502, 'upstream_unavailable'), self.refuse(429, 'voice_used_up')):
                self.text = lambda number, refused=refused: refused
                self.assertEqual(voice_notes.azure(self.config, 'note.ogg', voice=voice), 'here')
            self.assertEqual(here.call_count, 3)
            voice.ready = lambda model: False
            self.text = lambda number: OSError()
            self.assertIsNone(voice_notes.azure(self.config, 'note.ogg', voice=voice))

    def test_on_included_ai_a_note_goes_in_pieces_too(self):
        calls = []

        def call(request, timeout):
            calls.append(request)
            return io.BytesIO(json.dumps({'text': 'x', 'model': 'm'}).encode())
        with mock.patch.object(voice_notes, 'pcm', return_value=tone(3) + quiet(.6) + tone(4)), mock.patch.object(voice_notes.sources, 'credential', return_value='made-up'):
            self.assertEqual(voice_notes.included(self.config, 'note.ogg', call=call), 'x x')
        self.assertEqual([c.get_header('Content-type') for c in calls], ['audio/wav'] * 2)


def words(text, each=.5):
    return [[word, n * each, (n + 1) * each - .1, False] for n, word in enumerate(text.split())]


class LeftOut(unittest.TestCase):
    SAID = 'Zeg tegen Wouter dat het later wordt. Het totaal kwam uit op vierduizend euro. Reserveer een tafel voor vijf.'

    def put_back(self, text, heard=SAID, ask=None):
        asked = []

        def again(sound):
            asked.append(len(sound) / 32000)
            return ask or 'Het totaal kwam uit op 4000 euro.'
        return left_out.filled(b'\0\0' * 16000 * 20, text, words(heard), again), asked

    def test_a_sentence_left_out_is_asked_again_and_put_where_it_was_said(self):
        for left, place in (('Zeg tegen Wouter dat het later wordt. Reserveer een tafel voor vijf.', 'wordt. Het totaal kwam uit op 4000 euro. Reserveer'),
                            ('Zeg tegen Wouter dat het later wordt.', 'wordt. Het totaal kwam uit op 4000 euro.')):
            text, asked = self.put_back(left, self.SAID if 'vijf' in left else self.SAID.split(' Reserveer')[0])
            self.assertIn(place, text)
            self.assertEqual(len(asked), 1)
            self.assertLess(asked[0], 4.5)  # that stretch, not the clip

    def test_at_the_start_and_for_a_whole_clip(self):
        text, _ = self.put_back('Reserveer een tafel voor vijf.', self.SAID.split('. ', 1)[1])
        self.assertEqual(text, 'Het totaal kwam uit op 4000 euro. Reserveer een tafel voor vijf.')
        self.assertEqual(self.put_back('', 'Het totaal kwam uit op vierduizend euro.')[0], 'Het totaal kwam uit op 4000 euro.')

    def test_when_it_is_left_out_again_the_words_heard_here_stand_there(self):
        for answer in (' ', 'Uh.'):
            text, _ = self.put_back('Zeg tegen Wouter dat het later wordt. Reserveer een tafel voor vijf.', ask=answer)
            self.assertIn('wordt. Het totaal kwam uit op vierduizend euro. Reserveer', text)

    def test_other_words_and_numbers_are_no_gap(self):
        for text, heard in ((self.SAID.replace('vierduizend', '4.000'), self.SAID), (self.SAID, self.SAID.replace('Wouter', 'wou ter').replace('tafel', 'tavel')),
                            ('Bel me om 14:30.', 'bel me om half drie'), ('', ''), (self.SAID, '')):
            self.assertEqual(self.put_back(text, heard), (text, []))

    def test_words_of_the_text_next_to_a_gap_are_never_lost(self):
        heard = 'Zeg tegen Wouter dat het later wordt. Het totaal kwam uit op vierduizend euro. Trog de laaste plek reserveer een tafel voor vijf.'
        text, _ = self.put_back('Zeg tegen Wouter dat het later wordt. Vooral graag reserveer een tafel voor vijf.', heard)
        self.assertEqual(text, 'Zeg tegen Wouter dat het later wordt. Het totaal kwam uit op 4000 euro. Vooral graag reserveer een tafel voor vijf.')

    def test_signs_without_spaces(self):
        whole = '明天早上请给牙医打电话。会议改到下午三点。请把收据发给我。'
        heard = [[sign, n * .2, n * .2 + .2, True] for n, sign in enumerate(whole)]
        text = left_out.filled(b'\0\0' * 16000 * 8, '明天早上请给牙医打电话。请把收据发给我。', heard, lambda sound: '会议改到下午三点。')
        self.assertEqual(text.replace(' ', ''), whole)

    def test_silence_is_never_sent_so_no_word_is_made_up_for_it(self):
        ask, nothing = mock.Mock(return_value='will'), lambda sound: {'words': []}
        for sound in (quiet(2), quiet(2, 300), quiet(1, 300) + tone(.05) + quiet(1, 300)):  # the last with a click in it
            self.assertEqual(left_out.written(sound, ask, nothing), '')
        ask.assert_not_called()
        for sound, hear in ((quiet(1, 300) + tone(.3) + quiet(1, 300), nothing),  # a short word: the small model alone misses most of them
                            (quiet(2, 300), lambda sound: {'words': words('zacht gezegd')}), (quiet(2, 300), lambda sound: None), (quiet(2), None)):
            self.assertEqual(left_out.written(sound, mock.Mock(return_value='ja'), hear)[:2], 'ja')
        self.assertEqual(left_out.written(tone(1), lambda sound: '""', nothing), '')

    def test_without_the_small_model_it_goes_in_pieces_and_an_error_goes_on(self):
        asked = []
        self.assertEqual(left_out.written(tone(1), lambda sound: asked.append(sound) or 'x'), 'x')
        self.assertEqual(left_out.written(tone(1), lambda sound: 'x', mock.Mock(side_effect=OSError)), 'x')
        self.assertEqual(left_out.written(tone(1), lambda sound: 'dag', lambda sound: {'words': words('dag')}), 'dag')
        with self.assertRaises(ValueError):
            left_out.written(tone(1), mock.Mock(side_effect=ValueError), lambda sound: None)


if __name__ == '__main__':
    unittest.main()
