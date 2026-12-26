"""A picture and a document that `read` gave in a run: what the model gets, what is kept of it, and what a fold, a later run and a
run without one see."""
import base64
import contextlib
import dataclasses
import json
import sqlite3
import time
import unittest
import uuid
import zlib
from unittest import mock

from machine import chat_files
from machine import message_seal
import models
from machine.engine import runner
from machine.engine.tools import documents, file_work
import engine_program
from test_file_text import two_pages
import test_own_loop
from test_own_loop import FakeModel, calls, says

def png(wide=40, high=30):
    return b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR' + wide.to_bytes(4, 'big') + high.to_bytes(4, 'big') + b'made up picture ' * 400


def real(wide, high):
    """One that opens: a white picture."""
    part = lambda name, data: len(data).to_bytes(4, 'big') + name + data + zlib.crc32(name + data).to_bytes(4, 'big')  # noqa: E731
    return (b'\x89PNG\r\n\x1a\n' + part(b'IHDR', wide.to_bytes(4, 'big') + high.to_bytes(4, 'big') + b'\x08\x00\x00\x00\x00')
            + part(b'IDAT', zlib.compress((b'\0' + b'\xff' * wide) * high)) + part(b'IEND', b''))


PNG = png()
SENT = base64.b64encode(PNG).decode()
GONE = 'The picture is no longer here'


def reads(path, n=1):
    return {'type': 'function_call', 'call_id': f'read_{n}', 'name': 'read', 'arguments': json.dumps({'path': path})}


def chat(test, app, words='What is on this?'):
    """The owner's message with a picture, all the way: kept as the app keeps it, given to the run as the app does. Its receipt; None: OpenClaw's."""
    config = {**app.config, 'database': str(test.folder / 'chat/events.sqlite')}
    (test.folder / 'chat').mkdir()
    with contextlib.closing(sqlite3.connect(config['database'])) as db, db:
        db.row_factory = sqlite3.Row
        db.execute('CREATE TABLE suggestions(id)')
        db.execute('CREATE TABLE todo_private_notes(id,suggestion_id,withdrawn_at)')
        db.execute("INSERT INTO suggestions VALUES('s1')")
        chat_files.initialize(db)
        chat_files.save_bytes(db, config, 's1', 'photo.png', PNG, '2026-12-24T09:00:00+00:00')
        db.execute("UPDATE chat_files SET decision_id='d1'")
        images, lines = chat_files.for_run(db, config, 'd1', test.job, 's1')
    test.assertEqual(len(images), 1)
    runs, start = runner.Runner(app, test.engine), {'action': 'start', 'job_id': test.job, 'session_job_id': test.job, 'message': words + lines, 'attachments': images, 'background': False}
    if not runs.takes(start):
        return None
    runs.handle(start)
    return test.wait(runs)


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

    def attached(self, fake, data=PNG, sees=True, **config):
        """A start with a picture the owner added to it; None: not for this engine."""
        app = self.app(fake)
        app.config.update(config)
        runs = runner.Runner(app, self.engine)
        start = {'action': 'start', 'job_id': self.job, 'session_job_id': self.job, 'message': 'What is this? (also in this message as an image)',
                 'attachments': [{'type': 'image', 'mimeType': 'image/png', 'fileName': 'photo.png', 'content': base64.b64encode(data).decode()}]}
        with mock.patch.object(models, 'takes_images', lambda config, ref: sees):
            if not runs.takes(start):
                return None
            runs.handle(start)
            self.last, receipt = runs.runs[self.job], self.wait(runs)
            return receipt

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
        for data in (b'\x89PNG made up', b'\x89PNG made up' + b'x' * documents.PICTURE):  # can't be made smaller either
            self.assertIsNone(self.attached(FakeModel(), data=data))
        fake = FakeModel([says('Too big.')])  # with OpenClaw off it runs here all the same, and the model hears of it
        self.assertEqual(self.attached(fake, data=b'\x89PNG made up', openclaw_off=True)['status'], 'ok')
        sent = json.dumps(fake.asked[0])
        self.assertEqual(('input_image' in sent, 'Too big to be shown to you: photo.png' in sent), (False, True))

    def test_a_picture_too_big_for_a_provider_is_made_smaller(self):
        """Too many bytes, or too high (a screenshot of a whole page): what came with the start, and what the run opens."""
        ours = mock.patch.object(documents.host, 'program', lambda config: engine_program.built())
        ours.start()
        self.addCleanup(ours.stop)
        for data in (real(300, 200) + b'x' * documents.PICTURE, real(1200, documents.SIDE + 1)):
            fake, self.job = FakeModel([says('A lamp.')]), uuid.uuid4().hex
            self.assertEqual(self.attached(fake, data=data)['status'], 'ok')
            sent = fake.asked[0]['input'][-1]['content'][1]['image_url']
            self.assertEqual(sent[:23], 'data:image/jpeg;base64,')
            made = base64.b64decode(sent[23:])
            self.assertTrue(len(made) <= documents.PICTURE and max(documents.sides(made)) <= 2048)
            (self.folder / 'photo.png').write_bytes(data)
            fake = FakeModel([reads('photo.png')], [says('A lamp.')])
            self.assertEqual(self.go(fake, job=uuid.uuid4().hex).status, 'ok')
            self.assertIn('data:image/jpeg;base64,', json.dumps(fake.asked[1]))
        self.job = uuid.uuid4().hex
        with mock.patch.object(documents.host, 'program', lambda config: '/bin/cat'):  # an engine from before: OpenClaw's, as it was
            self.assertIsNone(self.attached(FakeModel(), data=data))

    def test_a_model_without_eyes_gets_the_words_while_openclaw_is_off(self):
        fake = FakeModel([says('No picture here.')])
        self.assertEqual(self.attached(fake, sees=False, openclaw_off=True)['status'], 'ok')
        sent = json.dumps(fake.asked[0])
        self.assertEqual(('input_image' in sent, 'What is this?' in sent, runner.BLIND.format('photo.png') in fake.asked[0]['input'][-1]['content'][0]['text']), (False, True, True))
        self.assertNotIn("shown the picture here", sent)  # once is enough

    def test_a_chat_on_a_chatgpt_sign_in_of_our_own(self):
        """Its model is shown the picture. A Spark model isn't: OpenClaw's while that is there, and without it the model hears so and the picture stays here."""
        fake = FakeModel([says('A lamp.')])
        app = self.app(fake)
        way = dataclasses.replace(fake.route, api='chatgpt', provider='openai', client='made-up')
        self.assertTrue(documents.sees(app.config, way))
        with mock.patch.object(runner, 'route', lambda *a, **k: way):
            self.assertEqual(chat(self, app)['status'], 'ok')
        self.assertIn(SENT[:60], json.dumps(fake.asked[0]))
        (self.folder / 'chat').rename(self.folder / 'seen')
        self.job = 'd' * 32
        fake = FakeModel([says("I can't see it.")])
        app = self.app(fake)
        way = dataclasses.replace(fake.route, api='chatgpt', provider='openai', client='made-up', model='gpt-5.3-codex-spark')
        with mock.patch.object(runner, 'route', lambda *a, **k: way):
            self.assertIsNone(chat(self, app))
            (self.folder / 'chat').rename(self.folder / 'before')
            app.config['openclaw_off'] = True
            self.assertEqual(chat(self, app)['status'], 'ok')
        sent = json.dumps(fake.asked[0])
        self.assertEqual((len(fake.asked), SENT[:60] in sent, runner.BLIND.format('photo.png')[:60] in fake.asked[0]['input'][-1]['content'][0]['text']), (1, False, True))

    def test_the_sides_of_each_kind(self):
        jpeg = b'\xff\xd8\xff\xe0\x00\x04ab\xff\xc2\x00\x11\x08' + (900).to_bytes(2, 'big') + (700).to_bytes(2, 'big') + b'\x00' * 9
        webp = lambda kind, rest: b'RIFF\x00\x00\x00\x00WEBP' + kind + rest + b'\x00' * 9  # noqa: E731
        both = (700 - 1 | (900 - 1) << 14).to_bytes(4, 'little')
        for data in (png(700, 900), jpeg, b'GIF89a' + (700).to_bytes(2, 'little') + (900).to_bytes(2, 'little'),
                     webp(b'VP8X', b'\x00' * 8 + (699).to_bytes(3, 'little') + (899).to_bytes(3, 'little')), webp(b'VP8L', b'\x00' * 4 + b'\x2f' + both),
                     webp(b'VP8 ', b'\x00' * 10 + (700).to_bytes(2, 'little') + (900).to_bytes(2, 'little'))):
            self.assertEqual(documents.sides(data), (700, 900), data[:16])
        self.assertIsNone(documents.sides(b'\xff\xd8\xff'))

    def test_an_engine_that_ended_in_the_middle_gets_it_again(self):
        """And a run that is over holds no pictures any more."""
        def ends(handler, body):  # once its start is kept: before that the app asks the whole start again
            until = time.monotonic() + 20
            while 'What is this?' not in self.kept() and time.monotonic() < until:
                time.sleep(0.02)
            self.engine.proc.kill()
        fake = FakeModel(ends, [says('A lamp.')])
        self.assertEqual(self.attached(fake)['status'], 'ok')
        self.assertEqual([SENT in json.dumps(body) for body in fake.asked], [True, True])
        self.assertIn(runner.PICTURES_AGAIN.strip(), json.dumps(fake.asked[1]))
        self.assertEqual(self.last.attached, ())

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
