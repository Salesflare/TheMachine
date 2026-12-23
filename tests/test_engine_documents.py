"""A picture and a document that `read` gave in a run: what the model gets, what is kept of it, and what a fold, a later run and a
run without one see."""
import base64
import json
import unittest
from unittest import mock

import message_seal
import models
from machine.engine import runner
from machine.engine.tools import documents, file_work
from test_file_text import two_pages
import test_own_loop
from test_own_loop import FakeModel, calls, says

PNG = b'\x89PNG\r\n\x1a\n' + b'made up picture ' * 400
SENT = base64.b64encode(PNG).decode()
GONE = 'The picture is no longer here'


def reads(path, n=1):
    return {'type': 'function_call', 'call_id': f'read_{n}', 'name': 'read', 'arguments': json.dumps({'path': path})}


class Whole(test_own_loop.Base):
    engine_run = test_own_loop.LoopTest.engine_run

    def setUp(self):
        super().setUp()
        (self.folder / 'photo.png').write_bytes(PNG)
        (self.folder / 'invoice.pdf').write_bytes(two_pages())
        sees = mock.patch.object(models, 'takes_images', lambda config, ref: True)
        sees.start()
        self.addCleanup(sees.stop)

    def kept(self):
        with self.connect() as db:
            return '\n'.join(row[0] for row in db.execute('SELECT item FROM runtime_items ORDER BY id'))

    def test_only_the_run_that_read_it_has_the_picture(self):
        first, second = FakeModel([reads('photo.png')], [calls('events', 2)], [says('A lamp.')]), FakeModel([says('Again.')])
        self.assertEqual(self.go(first).status, 'ok')
        self.assertEqual([SENT in json.dumps(body) for body in first.asked], [False, True, True])
        self.assertEqual(first.asked[2]['input'][:len(first.asked[1]['input'])], first.asked[1]['input'])  # for the prompt cache
        kept = self.kept()
        self.assertNotIn(SENT[:60], kept)
        self.assertNotIn('made up picture', kept)
        self.assertIn('photo.png (png) is with this answer', kept)
        self.go(second, 'What was on it?', 'c' * 32)
        sent = json.dumps(second.asked[0])
        self.assertEqual((SENT in sent, GONE in sent, 'photo.png' in sent), (False, True, True))

    def test_after_a_fold_it_is_out_of_view(self):
        """And one picture alone, however many bytes, is no reason to fold."""
        fake = FakeModel([reads('photo.png')], [calls('events', 2)], [says('A lamp, asked for by Dana.')], [says('Saved.')],
                         tokens=lambda body: 30_000 if len(body['input']) == 3 and 'tool_choice' not in body else 300)
        result = self.go(fake)
        self.assertEqual((result.status, result.folds), ('ok', 1))
        after = json.dumps(fake.asked[-1])
        self.assertEqual((SENT in after, GONE in after), (False, True))
        (self.folder / 'photo.png').write_bytes(PNG + b'x' * 3_000_000)
        self.assertEqual(self.go(FakeModel([reads('photo.png')], [says('A lamp.')]), job='d' * 32).folds, 0)

    def attached(self, fake, data=PNG, sees=True):
        """A start with a picture the owner added to it; None: not for this engine."""
        runs = runner.Runner(self.app(fake), self.engine)
        start = {'action': 'start', 'job_id': self.job, 'session_job_id': self.job, 'message': 'What is this? (also in this message as an image)',
                 'attachments': [{'type': 'image', 'mimeType': 'image/png', 'fileName': 'photo.png', 'content': base64.b64encode(data).decode()}]}
        with mock.patch.object(models, 'takes_images', lambda config, ref: sees):
            if not runs.takes(start):
                return None
            runs.handle(start)
            return self.wait(runs)

    def test_a_picture_that_came_with_the_start(self):
        """The model has it in every call of its run; it isn't kept, and the session's next run is told so."""
        first, second = FakeModel([calls('events', 1)], [says('A lamp.')]), FakeModel([says('Again.')])
        self.assertEqual(self.attached(first)['status'], 'ok')
        self.assertEqual([SENT in json.dumps(body) for body in first.asked], [True, True])
        self.assertEqual([part['type'] for part in first.asked[0]['input'][-1]['content']], ['input_text', 'input_image'])
        self.assertNotIn(SENT[:60], self.kept())
        self.go(second, 'And now?', 'c' * 32)
        sent = json.dumps(second.asked[0])
        self.assertEqual((SENT in sent, GONE in sent, 'What is this?' in sent), (False, True, True))

    def test_a_picture_this_model_cant_be_shown(self):
        self.assertIsNone(self.attached(FakeModel(), sees=False))
        self.assertIsNone(self.attached(FakeModel(), data=PNG + b'x' * documents.PICTURE))

    def test_a_next_model_that_cant_see_it_is_told_so(self):
        for api in ('responses', 'messages', 'completions', 'ollama'):
            with self.subTest(api=api):
                fake = FakeModel([says('No.')])
                self.engine_run(fake, route={**fake.route.told(), 'api': api, 'pictures': False}, images=['data:image/png;base64,' + SENT])
                sent = json.dumps(fake.asked[0])
                self.assertEqual((SENT in sent, "You can't be shown the picture here" in sent), (False, True))

    def test_without_a_picture_nothing_differs(self):
        bodies = []
        for sees in (True, False):
            fake = FakeModel([reads('invoice.pdf')], [says('Paid.')])
            with mock.patch.object(documents, 'sees', lambda config, way, sees=sees: sees):
                self.go(fake, job=('e' if sees else 'f') * 32)
            bodies.append([{k: v for k, v in body.items() if k != 'input'} for body in fake.asked] + [fake.asked[1]['input'][-1]])
        self.assertEqual(*bodies)
        self.assertIsInstance(bodies[0][-1]['output'], str)
        self.assertIn('Invoice 4471', bodies[0][-1]['output'])

    def test_what_is_kept_is_sealed(self):
        self.assertIn('item', message_seal.DERIVED['runtime_items'])
        self.assertLessEqual({'params', 'result', 'error'}, set(message_seal.DERIVED['preparation_calls']))

    def test_the_first_bytes_say_what_it_is(self):
        self.assertEqual([file_work._kind('x', head) for head in (b'%PDF-1.7', b'RIFF0000WAVE', b'RIFF0000WEBP', b'GIF89a', b'PK\x03\x04')], ['pdf', None, 'webp', 'gif', None])


if __name__ == '__main__':
    unittest.main()
