"""A small turn's reply that can't be read is no answer (machine/model_reply.py): read, asked once more, and counted so a
broken model costs a few turns at most. What each job does with it is in its own test."""
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(Path(__file__).parent.parent))
import machine.main as machine_main  # noqa: E402
from machine import model_reply  # noqa: E402
from machine.help import chat as help_chat  # noqa: E402
from machine.model_reply import Unreadable  # noqa: E402


class ModelReply(unittest.TestCase):
    def test_read(self):
        for reply in ('{"a": [1]}', 'Sure:\n```json\n{"a": [1]}\n```', '{"a": [1]}\n{"a": [2]}', '{"a": [1]} Done {ok}.'):
            self.assertEqual(model_reply.read(reply), {'a': [1]})
        self.assertEqual(model_reply.read('{"text": "One\nTwo\ttabbed"}'), {'text': 'One\nTwo\ttabbed'})  # a line break left as it is
        for kind, reply in ((dict, None), (dict, 'No.'), (dict, '{"a": [1]'), (dict, '{"a": 1,}'), (list, ''), (list, '[1, 2'), (list, '[' * 100000)):
            with self.assertRaises(Unreadable):
                model_reply.read(reply, kind)

    def test_rows(self):
        self.assertEqual(model_reply.rows('[]', 'todo'), [])
        self.assertEqual(model_reply.rows('[{"todo": "x"}, 1]', 'todo'), [{'todo': 'x'}])
        for reply in ('[{"todo": "x"}, {"tod', '[1]', '{"todo": "x"}'):
            with self.assertRaises(Unreadable):
                model_reply.rows(reply, 'todo')

    def test_one_turn_when_it_reads_one_more_when_not(self):
        asked = []

        def turn(*replies):
            left = iter(replies)
            asked.clear()
            return lambda prompt: (asked.append(prompt), next(left))[1]
        self.assertEqual(model_reply.ask(turn('{}'), 'page', model_reply.read), {})
        self.assertEqual(asked, ['page'])
        self.assertEqual(model_reply.ask(turn('{', '{}'), 'page', model_reply.read), {})
        self.assertEqual(asked, ['page', 'page' + model_reply.AGAIN])
        with self.assertRaises(Unreadable):
            model_reply.ask(turn('{', '{', '{}'), 'page', model_reply.read)
        self.assertEqual(len(asked), 2)

    def test_waiting_rests_and_stops(self):
        app, clock = types.SimpleNamespace(), [1_000_000.0]
        with patch.object(model_reply.time, 'time', lambda: clock[0]):
            wait = model_reply.waiting(app, 'job')
            self.assertIs(model_reply.waiting(app, 'job'), wait)
            self.assertFalse(wait.resting())
            for n in range(1, model_reply.TRIES + 1):
                wait.missed(['a'])
                self.assertTrue(wait.resting())
                self.assertEqual(wait.spent('a'), n == model_reply.TRIES)
                clock[0] += model_reply.REST_SECONDS
                self.assertFalse(wait.resting())
            self.assertFalse(wait.spent('b') or model_reply.waiting(app, 'other').spent('a'))
            for _ in range(model_reply.PASSES_A_DAY - model_reply.TRIES):
                wait.missed(['b'])
                clock[0] += model_reply.REST_SECONDS
            self.assertTrue(wait.out() and wait.resting())
            clock[0] += model_reply.DAY
            self.assertFalse(wait.out() or wait.resting() or wait.spent('a'))

    def test_no_model_there_puts_the_items_behind_the_others_and_never_uses_up_the_day(self):
        app, clock = types.SimpleNamespace(), [1_000_000.0]
        with patch.object(model_reply.time, 'time', lambda: clock[0]):
            wait = model_reply.waiting(app, 'job')
            wait.failed(['a'], help_chat.Unavailable('busy', reason='busy'))
            self.assertFalse(wait.resting() or wait.spent('a'))
            for _ in range(model_reply.PASSES_A_DAY + 1):
                wait.failed(['a'], help_chat.Unavailable('away'))
                self.assertTrue(wait.resting() and wait.spent('a'))
                clock[0] += model_reply.REST_SECONDS
                self.assertFalse(wait.resting() or wait.spent('b'))
                self.assertTrue(wait.spent('a'))
                clock[0] += model_reply.AWAY_SECONDS
                self.assertFalse(wait.spent('a'))
            self.assertEqual((wait.today(), wait.tries('a')), (0, 0))
            for error in (help_chat.too_long(), ValueError()):  # it ran, or never can: a try
                wait.failed(['a'], error)
            self.assertEqual((wait.today(), wait.tries('a')), (2, 2))

    def test_a_check_that_ends_in_an_error_rests_and_lets_the_others_go_first(self):
        app = object.__new__(machine_main.App)
        app.config = {}
        for job, run, error in (('handled-check', lambda: app.handled_check_run([({'id': 'a'}, [])]), help_chat.too_long()),
                                ('handled-check', lambda: app.handled_check_run([({'id': 'a'}, [])]), help_chat.Unavailable('away')),
                                ('handled-check', lambda: app.handled_check_run([({'id': 'a'}, [])]), KeyError('x')),
                                ('promise-twins', lambda: app.promise_twin_run([({'id': 'a'}, {'id': 'b'})]), help_chat.too_long()),
                                ('promise-twins', lambda: app.promise_twin_run([({'id': 'a'}, {'id': 'b'})]), ValueError('x'))):
            with self.subTest(job=job, error=error):
                app.__dict__.pop('_unreadable', None)
                app.store = MagicMock()
                with patch.object(machine_main.App, 'handled_answers', side_effect=error), patch.object(machine_main.App, 'promise_twin_text', side_effect=error):
                    self.assertEqual(run(), 0)
                    wait = model_reply.waiting(app, job)
                    self.assertTrue(wait.resting())
                    self.assertTrue(wait.spent('a') or wait.tries('a') == 1)


if __name__ == '__main__':
    unittest.main()
