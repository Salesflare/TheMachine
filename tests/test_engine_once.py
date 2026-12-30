"""One-shot calls in our own engine (machine/engine/kinds/once.py), and the program's host: what goes to the provider, what is
left to the other ways, what is never asked twice, and an engine that isn't there or keeps ending."""
import base64
import dataclasses
import json
import subprocess
import sys
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine.help import chat as help_chat  # noqa: E402
from machine.models import key as model_key  # noqa: E402
import model_service  # noqa: E402
from machine.ai import photo_reading  # noqa: E402
from machine.sources import whatsapp_images  # noqa: E402
from machine import claude_plan  # noqa: E402
from machine.engine import host, kinds, route  # noqa: E402
from machine.engine.kinds import once  # noqa: E402
from machine.models.direct import Down  # noqa: E402
import test_own_loop  # noqa: E402
from test_own_loop import FakeModel, says  # noqa: E402

PNG = base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==')


class OnceTest(test_own_loop.Base):
    def setUp(self):
        super().setUp()
        model_key._rests.clear()

    def app(self, fake, **config):
        return super().app(fake, **{'own_loop_kinds': ['once'], **config})

    def ask(self, fake, **more):
        self.config = self.app(fake).config
        return once.run(self.config, 'Which of these is urgent?', engine=self.engine, **more)

    def test_a_question_and_its_answer(self):
        used, fake = [], FakeModel([says('The second.')])
        self.assertEqual(self.ask(fake, usage=used, purpose='first_pass'), 'The second.')
        self.assertEqual(used, [{'provider': 'included', 'model': 'fake-model', 'input': 100, 'cached': 0, 'output': 5}])
        self.ask(FakeModel([says('Again.')]), purpose='first_pass')
        sent = fake.asked[0]
        self.assertEqual([i['content'][0]['text'] for i in sent['input']], ['Which of these is urgent?'])
        self.assertIn('included/fake-model', sent['instructions'])
        self.assertFalse(sent.get('tools'))
        self.assertFalse(sent['store'])
        self.assertNotIn('fake-key', sent['prompt_cache_key'])
        with self.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM runtime_items').fetchone()[0], 0)  # nothing is kept

    def test_included_ai_hears_what_it_is_for(self):
        """model_service names it; a turn without a name says nothing."""
        heard = []
        fake = FakeModel(*[lambda handler, body: heard.append(handler.headers.get('X-Machine-Purpose')) or [says('Yes.')]] * 3)
        config = self.app(fake).config
        with mock.patch.object(once.host, 'of', lambda config: self.engine):
            for purpose in ('first_pass', 'a_new_one', None):
                self.assertEqual(model_service.run(config, 'Which?', purpose=purpose), 'Yes.')
        self.assertEqual(heard, ['review', 'other', None])

    def test_what_is_left_to_the_other_ways(self):
        fake = FakeModel([says('x')])
        for more in ({'model': 'openai/gpt-6.2-sol'}, {'model': 'nobody/knows'}):
            with self.assertRaises(Down):
                self.ask(fake, **more)
        self.assertEqual(fake.asked, [])
        self.assertFalse(once.takes({**self.config, 'own_loop': False}))
        self.assertIsNone(kinds.of('once'))  # no request of the app's can start one as a run

    def test_a_turn_nothing_takes_without_openclaw_shows_in_the_log(self):
        config = {**self.app(FakeModel([])).config, 'openclaw_off': True}
        with self.assertLogs('personal-assistant', 'WARNING') as log, self.assertRaises(help_chat.Unavailable):
            model_service.run(config, 'A made-up secret', model='nobody/knows', thinking='low', purpose='first_pass')
        self.assertIn('one-shot refused', '\n'.join(log.output))
        self.assertIn('purpose=first_pass thinking=low left=engine:', log.output[0])
        self.assertNotIn('secret', log.output[0])

    def test_more_at_once_than_there_is_room_for(self):
        """OpenClaw takes it at once. Where that is off nobody else would, so it waits for a place, for half its time at most."""
        fake = FakeModel([says('Yes.')])
        config = self.app(fake).config
        with mock.patch.object(model_key, 'FREE', threading.BoundedSemaphore(1)):
            model_key.FREE.acquire()
            began = time.monotonic()
            with self.assertRaisesRegex(Down, '^busy$'):
                once.run(config, 'Which?', engine=self.engine, timeout=60)
            self.assertLess(time.monotonic() - began, 5)
            config['openclaw_off'] = True
            with self.assertRaisesRegex(Down, '^busy$'):
                once.run(config, 'Which?', engine=self.engine, timeout=0.2)
            threading.Timer(0.3, model_key.FREE.release).start()
            self.assertEqual(once.run(config, 'Which?', engine=self.engine, timeout=60), 'Yes.')
            self.assertTrue(model_key.FREE.acquire(blocking=False))  # given back
        self.assertEqual(len(fake.asked), 1)

    def test_a_picture(self):
        """To a model that is known to see; else nothing is sent and today's way reads it."""
        fake = FakeModel([says('A receipt.')])
        with self.assertRaisesRegex(Down, '^images$'):
            self.ask(fake, images=[(b'a photo', 'image/jpeg')])
        self.assertEqual(fake.asked, [])
        with mock.patch.object(once.models, 'takes_images', lambda config, ref: ref == 'included/fake-model'):
            self.assertEqual(self.ask(fake, images=[(b'a photo', 'image/jpeg')]), 'A receipt.')
        self.assertEqual([part.get('image_url') for part in fake.asked[0]['input'][0]['content']], [None, 'data:image/jpeg;base64,' + base64.b64encode(b'a photo').decode()])

    def test_a_look_on_the_web(self):
        """Only where a provider's own search was checked with real calls, and only when asked for."""
        fake = FakeModel([says('Found.')], [says('Yes.')])
        with self.assertRaisesRegex(Down, '^search$'):
            self.ask(fake, search=True)
        self.assertEqual(fake.asked, [])
        with mock.patch.dict(route.CHECKED, {'included search': 'a test'}):
            self.assertEqual(self.ask(fake, search=True), 'Found.')
            self.assertEqual(once.run(self.config, 'And?', engine=self.engine), 'Yes.')
        self.assertEqual([sent.get('tools') for sent in fake.asked], [[{'type': 'web_search'}], None])

    def photo(self, fake, model='included/fake-model', run=None, sees=True, **config):
        path = self.folder / 'photo.png'
        path.write_bytes(PNG)
        config, seen = {**self.app(fake).config, **config}, {}
        with mock.patch.object(host, 'of', lambda config: self.engine), mock.patch.object(once.models, 'takes_images', lambda config, ref: sees):
            return photo_reading.describe(config, path, model, run or mock.Mock(side_effect=AssertionError('OpenClaw asked')), seen), seen

    def test_a_photo(self):
        fake = FakeModel([says('Description: A made-up receipt.\nText: Total 7.40')])
        said, seen = self.photo(fake)
        self.assertEqual(said, ('A made-up receipt.', 'Total 7.40'))
        self.assertEqual(seen, {'provider': 'included', 'model': 'fake-model', 'tokens_in': 100, 'tokens_out': 5})
        words, picture = fake.asked[0]['input'][0]['content']
        self.assertEqual((words['text'], picture['image_url']), (whatsapp_images.PROMPT, 'data:image/png;base64,' + base64.b64encode(PNG).decode()))

    def test_a_photo_our_engine_does_not_take_goes_as_before(self):
        openclaw = lambda: mock.Mock(return_value=subprocess.CompletedProcess([], 0, json.dumps({'ok': True, 'outputs': [{'text': 'Description: By OpenClaw'}]}), ''))  # noqa: E731
        for script, more in (([], {'own_loop': False}), ([], {'model': None}), ([], {'model': 'openai/gpt-6'}), ([], {'sees': False})):
            run, fake = openclaw(), FakeModel(*script)
            self.assertEqual(self.photo(fake, run=run, **more)[0][0], 'By OpenClaw')
            self.assertEqual((run.call_count, len(fake.asked)), (1, len(script)))

    def test_a_photo_our_engine_got_no_answer_for_never_starts_openclaw(self):
        fake = FakeModel(503)
        self.assertIsNone(self.photo(fake)[0])  # its stand-in for `openclaw` fails when asked
        self.assertEqual(len(fake.asked), 1)

    def test_a_photo_goes_our_way_whatever_kinds_are_on(self):
        for more in ({'own_loop_kinds': ['preparation', 'review']}, {'own_loop': None}):
            fake = FakeModel([says('Description: A receipt.')])
            with self.assertLogs('personal-assistant', 'INFO') as said:
                self.assertEqual(self.photo(fake, **more)[0], ('A receipt.', ''))
            self.assertRegex('\n'.join(said.output), r'picture read purpose=photo way=engine status=ok seconds=\d')
            self.assertNotIn('receipt', '\n'.join(said.output))

    def test_a_photo_whose_answer_broke_off_is_not_asked_again(self):
        def half(handler, body):
            handler.send_response(200)
            handler.end_headers()
            handler.wfile.write(b'data: {"type":"response.output_text.delta","delta":"The sec"}\n\n')
        self.assertIsNone(self.photo(FakeModel(half))[0])

    def test_a_refusal_goes_on_elsewhere_and_a_limit_rests(self):
        fake = FakeModel(503, [says('x')])
        with self.assertRaises(Down):
            self.ask(fake)
        self.assertEqual(len(fake.asked), 1)  # not tried again here: OpenClaw has the other models
        fake = FakeModel(429, [says('x')])
        with self.assertRaises(Down):
            self.ask(fake)
        with self.assertRaises(Down) as down:
            once.run(self.config, 'Another', engine=self.engine)
        self.assertEqual((str(down.exception), len(fake.asked)), ('resting', 1))

    def test_a_key_that_may_not_have_the_newest_model_is_answered_by_the_one_before(self):
        fake = FakeModel(404, [says('Fine.')])
        self.config = self.app(fake).config
        there = once.way(self.config, None, None)
        newest, before = (dataclasses.replace(there, model=name, provider='anthropic') for name in ('claude-opus-5-6', 'claude-opus-5-5'))
        self.addCleanup(claude_plan.reset)
        used = []
        with mock.patch.object(once, 'way', return_value=newest), mock.patch.object(route, 'way_to', return_value=before), mock.patch.object(route.Route, 'checked', lambda way: True):
            self.assertEqual(once.run(self.config, 'Hi', engine=self.engine, usage=used), 'Fine.')
        self.assertEqual(([body['model'] for body in fake.asked], used[0]['model']), (['claude-opus-5-6', 'claude-opus-5-5'], 'claude-opus-5-5'))

    def test_an_answer_that_began_is_never_asked_for_again(self):
        def half(handler, body):
            handler.send_response(200)
            handler.end_headers()
            handler.wfile.write(b'data: {"type":"response.output_text.delta","delta":"The sec"}\n\n')
        fake = FakeModel(half, [says('x')])
        with self.assertRaises(help_chat.Unavailable):
            self.ask(fake)
        self.assertEqual(len(fake.asked), 1)

    def test_out_of_time(self):
        with self.assertRaises(help_chat.Unavailable) as error:
            self.ask(FakeModel(lambda handler, body: time.sleep(2)), timeout=0.5)
        self.assertEqual(error.exception.reason, 'late')

    def test_through_model_service(self):
        config = self.app(FakeModel([says('By the engine.')])).config
        with mock.patch.object(host, 'of', return_value=self.engine), self.assertLogs('personal-assistant', 'INFO') as log:
            self.assertEqual(model_service.run(config, 'hi', purpose='trip_extract'), 'By the engine.')
        self.assertIn('purpose=trip_extract status=ok way=engine model=included/fake-model input=100', '\n'.join(log.output))
        gone = host.Host([str(self.folder / 'none')])
        with mock.patch.object(host, 'of', return_value=gone), mock.patch.object(model_service, 'takes', return_value=False), \
                mock.patch.object(help_chat, 'openclaw_model_run', return_value='by OpenClaw'):
            self.assertEqual(model_service.run(config, 'hi'), 'by OpenClaw')  # the way back, by itself
            self.assertEqual(model_service.run({**config, 'own_loop': False}, 'hi'), 'by OpenClaw')

    def test_the_engine_ends_in_the_middle(self):
        engine = host.Host([self.program])
        self.addCleanup(engine.close)
        fake = FakeModel(lambda handler, body: time.sleep(2))
        config = self.app(fake).config
        threading.Timer(0.4, lambda: engine.proc.kill()).start()
        with self.assertRaises(help_chat.Unavailable):  # it may have been answered: never asked twice
            once.run(config, 'hi', engine=engine)


class HostTest(unittest.TestCase):
    def host(self, script):
        found = host.Host([sys.executable, '-c', 'import sys, json\n' + script])
        self.addCleanup(found.close)
        return found

    def test_one_that_keeps_ending_is_left_alone(self):
        found = self.host('sys.exit(1)')
        begun = time.monotonic()
        for _ in range(5):
            with self.assertRaises(RuntimeError):
                found.start('r', {}, lambda said: None)
        self.assertEqual(len(found.deaths), host.DEATHS)
        self.assertLess(time.monotonic() - begun, 10)  # known as soon as it ends, not after READY
        found.deaths = [at - host.WITHIN for at in found.deaths]
        with self.assertRaises(RuntimeError):
            found.start('r', {}, lambda said: None)
        self.assertEqual(len(found.deaths), 1)  # tried again after a while

    def test_another_protocol_is_not_used(self):
        found = self.host('print(json.dumps({"type": "ready", "protocol": 99}), flush=True)\nsys.stdin.read()')
        with self.assertRaises(RuntimeError), self.assertLogs('personal-assistant', 'ERROR'):
            found.start('r', {}, lambda said: None)

    def test_a_line_that_is_none_is_passed_over(self):
        heard = []
        found = self.host('print("noise", flush=True)\nprint(json.dumps({"type": "ready", "protocol": 1}), flush=True)\n'
                          'for line in sys.stdin:\n  said = json.loads(line)\n  if said["type"] == "start": print("{", flush=True); print(json.dumps({"type": "done", "run": "r", "status": "ok"}), flush=True)')
        found.start('r', {}, heard.append)
        until = time.monotonic() + 5
        while not heard and time.monotonic() < until:
            time.sleep(0.01)
        self.assertEqual([said['status'] for said in heard], ['ok'])


if __name__ == '__main__':
    unittest.main()
