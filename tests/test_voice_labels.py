"""Voice labels (machine/voice/voice_labels.py, machine/voice/voice_labels_worker.py; an owner-only experiment on top of Listen all day): the
owner's profile comes only from their own Voice input clips, stays a private file next to the database and goes with
one press; a Listen all day chunk is split into turns, each turn transcribed on its own, and the transcript and notes
prompt say who said what. Other voices live only in the piece's memory. No model runs here: the worker's pipe is a
stand-in, and its pure turn logic is tested on its own."""
import base64
import datetime as dt
import importlib.util
import json
import os
from pathlib import Path
import tempfile
import threading
import unittest

ROOT = Path(__file__).parent.parent
spec = importlib.util.spec_from_file_location('voice_labels_assistant', ROOT / 'assistant.py')
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)

from machine.briefings import writer as meeting_writer  # noqa: E402
from machine.voice import voice_input  # noqa: E402
from machine.voice import voice_labels  # noqa: E402
from machine.voice import voice_labels_worker as worker  # noqa: E402
from machine import actions  # noqa: E402
from pinned import pinned  # noqa: E402
from seams import patch_everywhere  # noqa: E402

NOW = dt.datetime(2026, 12, 7, 14, 30, tzinfo=dt.timezone.utc)
CAL = {'id': 'cal', 'boundary': 'work:acme.example', 'service': 'calendar', 'email': 'owner@acme.example'}


def wav_b64(seconds):
    frames = b'\x00\x01' * int(voice_input.RATE * seconds)
    return base64.b64encode(voice_input.wav_bytes(frames)).decode('ascii')


class FakeWorker:
    """machine/voice/voice_labels_worker.py's side of the pipe: ready, then one answer per request, from `answer(head)`."""

    def __init__(self, answer):
        self.answer, self.asked = answer, []
        self.stdin = self.stdout = self
        self._lines = [json.dumps({'ready': True}).encode() + b'\n']
        self._buffer = b''

    def write(self, data):
        self._buffer += data
        while b'\n' in self._buffer:
            line, _, rest = self._buffer.partition(b'\n')
            head = json.loads(line)
            if len(rest) < head['bytes']:
                return len(data)
            self._buffer = rest[head['bytes']:]
            self.asked.append(head)
            self._lines.append(json.dumps(self.answer(head)).encode() + b'\n')
        return len(data)

    def flush(self):
        pass

    def readline(self):
        return self._lines.pop(0) if self._lines else b''

    def poll(self):
        return None

    def close(self):
        pass

    def wait(self, timeout=None):
        return 0

    def kill(self):
        pass


class Prepared:
    """A Voice input whose virtualenv is there with today's packages, in a temporary folder."""

    def __init__(self, root):
        self.root = Path(root)
        self.env = self.root / 'env'
        python = voice_input.python_in(self.env)
        python.parent.mkdir(parents=True)
        python.write_text('')
        self.ready_file().write_text(json.dumps({'packages': voice_input.requirements_key(), 'models': []}))
        self.prepared = []

    def ready_file(self):
        return self.root / 'ready.json'

    def prepare(self, model, whisper=False):
        self.prepared.append(model)


class TurnLogicTest(unittest.TestCase):
    def test_short_turns_fold_into_their_neighbor_and_lone_windows_take_their_neighbors_voice(self):
        self.assertEqual(worker.Labeler.smooth(['you', 0, 'you', 'you', 0, 0]), ['you', 'you', 'you', 'you', 0, 0])
        turns = worker.Labeler.fold([[0.0, 4.0, 'you'], [4.0, 4.5, 0], [4.5, 9.0, 'you'], [9.5, 13.0, 0]])
        self.assertEqual(turns, [[0.0, 9.0, 'you'], [9.5, 13.0, 0]])

    def test_labels_read_you_then_speaker_two_and_on(self):
        self.assertEqual([voice_labels.speaker(w) for w in ('you', 0, 1)], ['You', 'Speaker 2', 'Speaker 3'])


class ProfileTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.voice = Prepared(self.temp.name)
        self.labels = voice_labels.VoiceLabels(self.voice, popen=self.popen)
        self.labels.model_path.parent.mkdir(parents=True)
        self.labels.model_path.write_bytes(b'')
        os.truncate(self.labels.model_path, voice_labels.MODEL['size'])
        self.started = []

    def popen(self, command, **kw):
        self.started.append((command, kw))
        self.fake = FakeWorker(lambda head: {'embedding': [0.6, 0.8]} if head['op'] == 'embed' else
                               {'turns': [[0.0, 3.0, 'you'], [3.2, 6.0, 0]], 'others': [[1.0, 0.0]]})
        return self.fake

    def test_the_profile_is_learned_from_the_owners_clips_kept_private_and_deleted_with_one_press(self):
        frames = b'\x00\x01' * voice_input.RATE * 2   # 2 s: too short to say much about a voice
        self.assertFalse(self.labels.learn(frames))
        self.assertIsNone(self.labels.profile())
        for _ in range(3):
            self.assertTrue(self.labels.learn(b'\x00\x01' * voice_input.RATE * 8))
        kept = self.labels.profile()
        self.assertEqual((kept['clips'], kept['seconds'], kept['vector']), (3, 24.0, [0.6, 0.8]))
        self.assertEqual(self.labels.profile_path.stat().st_mode & 0o777, 0o600)
        self.assertEqual(self.labels.view(), {'clips': 3, 'seconds': 24, 'labels': True})
        command, kw = self.started[0]
        self.assertTrue(command[-3].endswith('machine/voice/voice_labels_worker.py'))
        self.assertEqual(command[-1], str(voice_labels.THREADS))
        if os.name != 'nt':
            self.assertIn('nice', command[0])          # below the Machine's own work
        self.labels.forget()
        self.assertIsNone(self.labels.profile())
        self.assertEqual(self.labels.view(), {'clips': 0, 'seconds': 0, 'labels': False})

    def test_nothing_is_labeled_without_enough_of_the_owners_voice(self):
        frames = b'\x00\x01' * voice_input.RATE * 10
        self.assertIsNone(self.labels.turns(frames, []))
        self.labels.learn(b'\x00\x01' * voice_input.RATE * 8)   # 8 s: under PROFILE_SECONDS
        self.assertIsNone(self.labels.turns(frames, []))
        self.labels.learn(b'\x00\x01' * voice_input.RATE * 15)
        turns, others = self.labels.turns(frames, [])
        self.assertEqual((turns, others), ([[0.0, 3.0, 'you'], [3.2, 6.0, 0]], [[1.0, 0.0]]))
        self.assertEqual(self.fake.asked[-1]['owner'], [0.6, 0.8])

    def test_without_voice_inputs_packages_voice_input_gets_them_ready_first(self):
        self.voice.ready_file().write_text(json.dumps({'packages': 'older', 'models': []}))
        self.assertFalse(self.labels.learn(b'\x00\x01' * voice_input.RATE * 8))
        self.assertEqual(self.voice.prepared, ['base'])
        self.assertEqual(self.started, [])


class ListenLabelsTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = a.Store(Path(self.temp.name) / 'events.sqlite')
        self.app = object.__new__(a.App)
        self.app.store = self.store
        self.app.stop = threading.Event()
        self.app.graph_dirty = threading.Event()
        self.app.config = {'accounts': [dict(CAL)], 'database': str(Path(self.temp.name) / 'events.sqlite'),
                           'wear_listen_all_day': True}
        tz = patch_everywhere(a, 'local_tz', return_value=dt.timezone.utc)
        tz.start()
        self.addCleanup(tz.stop)
        self.enterContext(pinned(NOW))
        self.heard = []
        self.app.wear_transcriber = lambda frames, seconds, lang: (self.heard.append(round(seconds, 1)),
                                                                   {'text': f'part {len(self.heard)}', 'language': 'en'})[1]
        self.asked = []

        class Labels:
            def turns(inner, frames, others):
                self.asked.append(list(others))
                return [[0.0, 4.0, 'you'], [5.0, 9.0, len(others)]], [*others, [0.1, 0.2]]
        self.app._voice_labels = Labels()

    def act(self, name, args):
        return self.app.action(name, args, owner_dashboard=True)

    def finish(self, session):
        self.app.notes_model = lambda config, prompt: (self.prompts.append(prompt), '{"summary": "Talked."}')[1]
        self.prompts = []
        self.act('wear_meeting_finish', {'session_id': session, 'started_at': '2026-12-07T12:00:00+00:00',
                                         'ended_at': '2026-12-07T12:05:00+00:00'})
        thread = getattr(self.app, '_wear_notes_thread', None)
        thread and thread.join(10)
        with self.store.connect() as db:
            return db.execute(f"SELECT body FROM events WHERE source_id='wear:{session}:transcript'").fetchone()['body']

    def test_each_turn_is_transcribed_on_its_own_and_the_notes_know_who_said_what(self):
        self.app.config['listen_voice_labels'] = True
        session = 'listen_0123456789abcdef'
        for seq in (0, 1):
            self.assertTrue(self.act('wear_meeting_chunk', {'session_id': session, 'seq': seq, 'data': wav_b64(10.0)})['ok'])
        self.assertEqual(self.heard, [4.5, 5.5, 4.5, 5.5])   # cut halfway through the pause between the turns
        self.assertEqual(self.asked, [[], [[0.1, 0.2]]])     # the piece's other voices carry to its next chunk
        body = self.finish(session)
        self.assertEqual(body, '[00:00] You: part 1\n\n[00:04] Speaker 2: part 2\n\n[00:10] You: part 3\n\n[00:14] Speaker 3: part 4')
        self.assertIn('"You" is', self.prompts[-1])
        self.assertNotIn(session, self.app._wear_sessions()[1])   # the other voices went with the piece

    def test_off_the_chunks_are_transcribed_whole_as_before(self):
        session = 'listen_fedcba9876543210'
        self.act('wear_meeting_chunk', {'session_id': session, 'seq': 0, 'data': wav_b64(10.0)})
        self.assertEqual((self.heard, self.asked), ([10.0], []))
        self.assertEqual(self.finish(session), '[00:00] part 1')
        self.assertNotIn('Speakers were told apart by voice', self.prompts[-1])

    def test_a_recording_the_owner_started_is_never_labeled(self):
        self.app.config['listen_voice_labels'] = True
        self.act('wear_meeting_chunk', {'session_id': 'wear_0123456789abcdef', 'seq': 0, 'data': wav_b64(10.0)})
        self.assertEqual((self.heard, self.asked), ([10.0], []))

    def test_settings_shows_the_profile_only_with_the_experiment_on_and_delete_is_the_owners(self):
        self.assertIn('voice_forget', actions.OWNER_ACTIONS)
        prefs = {'engine': 'auto', 'model': 'small', 'language': '', 'talk_voice': 'cedar'}
        self.app._voice_openai = (float('inf'), True)
        self.assertNotIn('your_voice', self.app.voice_view(prefs))
        self.app.config['listen_voice_labels'] = True
        self.app._voice_labels = voice_labels.VoiceLabels(Prepared(Path(self.temp.name) / 'voice'))
        self.assertEqual(self.app.voice_view(prefs)['your_voice'], {'clips': 0, 'seconds': 0, 'labels': False})


class NotesPromptTest(unittest.TestCase):
    def test_a_labeled_transcript_is_told_apart_from_an_unlabeled_one(self):
        self.assertTrue(meeting_writer.VOICES.search('[00:00] You: hi\n\n[00:04] Speaker 2: hello'))
        self.assertFalse(meeting_writer.VOICES.search('[00:00] hi, you: there'))
        base = {'title': 'Conversation', 'start': '2026-12-07', 'recorded_by': 'Sam Owner', 'heard': True}
        self.assertIn('"You" is Sam Owner', meeting_writer._recorder({**base, 'voices': True}))
        self.assertNotIn('"You"', meeting_writer._recorder(base))


if __name__ == '__main__':
    unittest.main()
