"""What a run is told while it works stays word for word when its session gets too long and is folded into the model's own notes
(engine/src/run.rs fold). The model is a script."""
import json
import unittest
import uuid

import test_own_loop
from machine.engine import route
from test_own_loop import calls, says

FIRST, SECOND = 'Only include people who can start before March.', 'I already contacted Steven.'


class Folded(test_own_loop.Base):
    def test_a_session_that_gets_too_long_keeps_their_words(self):
        """Folded twice: what the owner said early in the run is there word for word, in order, before the last steps."""
        def tells(n, *said):
            def step(handler, body):
                for words in said:
                    self.engine.send({'type': 'tell', 'run': self.job, 'text': words})
                return [calls('events', n, query=f'step {n} ' + 'x' * 3000)]
            return step
        full = lambda b: 30_000 if len(fake.asked) in (6, 9) else 300  # noqa: E731
        fake = test_own_loop.FakeModel(*[tells(n, *([FIRST, SECOND] if n == 1 else [])) for n in range(1, 7)], [says('Notes one.')],
                                       *[tells(n) for n in range(7, 9)], [says('Notes two.')], [says('Saved.')], tokens=full)
        result = self.go(fake)
        self.assertEqual((result.status, result.folds), ('ok', 2))
        texts = [i['content'][0]['text'] if i['type'] == 'message' else i['type'] for i in fake.asked[-1]['input']]
        self.assertEqual((texts[0], texts[1].split('\n\n')[-1], texts[2:5]), ('Do it', 'Notes two.', [FIRST, SECOND, 'function_call']))

    LONG = 'x ' * 45_000  # 30,000 by our own estimate; the window is 40,000, so past 28,000 is folded

    def second(self, counted, *then, model='fake-model'):
        """A run in a session with LONG in it, where the model counted this many tokens: what the second run was asked first."""
        thought = {'type': 'reasoning', 'id': 'r1', 'summary': [], 'encrypted_content': 'z' * 400_000}
        self.go(test_own_loop.FakeModel([thought, says('Read it.')], tokens=counted), text='Read this.')
        with self.connect() as db:
            for ident, item in db.execute('SELECT id,item FROM runtime_items').fetchall():
                item = json.loads(item)
                item.update({'by': model} if 'by' in item else {'text': self.LONG})
                db.execute('UPDATE runtime_items SET item=? WHERE id=?', (json.dumps(item), ident))
        fake = test_own_loop.FakeModel(*then, [says('Saved.')], tokens=200)
        return self.go(fake, text='And now?', job=uuid.uuid4().hex), fake

    def test_what_the_model_counted_goes_before_our_estimate(self):
        """An estimate of the whole session folded one that had plenty of room, 44 seconds before the first word."""
        result, fake = self.second(12_000)
        self.assertEqual((result.status, result.folds, len(fake.asked)), ('ok', 0, 1))

    def test_a_session_past_the_line_is_folded_and_the_log_says_so(self):
        with self.assertLogs('personal-assistant', 'INFO') as log:
            result, fake = self.second(29_000, [says('Notes.')])
        self.assertEqual((result.status, result.folds), ('ok', 1))
        line, = [line for line in log.output if 'folded a session' in line]
        self.assertRegex(line, r'seconds=\d+\.\d before=290\d\d after=\d{2,5} window=40000')

    def test_another_models_count_is_not_gone_by(self):
        self.assertEqual(self.second(12_000, [says('Notes.')], model='another')[0].folds, 1)

    def test_too_long_for_the_provider_is_folded_whatever_was_counted(self):
        full = (400, json.dumps({'error': {'code': 'context_length_exceeded', 'message': 'too long'}}))
        self.assertEqual(self.second(12_000, full, [says('Notes.')])[0].folds, 1)


class LargeStep(test_own_loop.Base):
    """Answers of tools in one step that together are larger than what the model takes: the last step is never folded away, and the run ended there."""
    FULL = (400, json.dumps({'error': {'code': 'context_length_exceeded', 'message': 'too long'}}))
    LEFT_OUT = 'characters left out here'

    def outputs(self, body):
        return [i['output'] for i in body['input'] if i['type'] == 'function_call_output']

    def test_a_step_larger_than_the_context_is_cut(self):
        self.answers['events'] = {'text': 'x ' * 29_000}  # three of them are 58,000 by our estimate, of a window of 40,000
        fake = test_own_loop.FakeModel([calls('events', n) for n in (1, 2, 3)], [says('Notes.')], [says('Saved.')])
        result = self.go(fake)
        self.assertEqual((result.status, result.folds), ('ok', 1))
        outputs = self.outputs(fake.asked[-1])
        self.assertEqual(len(outputs), 3)
        self.assertLess(len(''.join(outputs)), 33_000)
        self.assertTrue(all(self.LEFT_OUT in one for one in outputs))

    def test_still_too_long_after_a_fold_is_cut_further(self):
        """The model counts more than we do: other writing takes more tokens."""
        self.answers['events'] = {'text': 'x ' * 25_000}
        fake = test_own_loop.FakeModel([calls('events', 1)], self.FULL, [says('Notes.')], self.FULL, [says('Saved.')])
        result = self.go(fake)
        self.assertEqual((result.status, result.folds), ('ok', 1))
        self.assertNotIn(self.LEFT_OUT, self.outputs(fake.asked[3])[0])
        self.assertIn(self.LEFT_OUT, self.outputs(fake.asked[4])[0])
        self.assertLess(len(self.outputs(fake.asked[4])[0]), 9_000)

    def test_that_never_goes_on_for_ever(self):
        self.answers['events'] = {'text': 'x ' * 25_000}
        fake = test_own_loop.FakeModel([calls('events', 1)], self.FULL, [says('Notes.')], self.FULL, self.FULL)
        result = self.go(fake)
        self.assertEqual((result.status, result.error, len(fake.asked)), ('error', 'context_overflow', 5))


class Room(unittest.TestCase):
    def test_what_a_model_takes_is_what_the_settings_say(self):
        def of(model='gpt-x', cap=None, **listed):
            found = {'agents': {'defaults': {'contextTokens': cap} if cap else {}}, 'models': {'providers': {'openai': {'models': [{'id': 'gpt-x', **listed}]}}}}
            return route.room({}, found, 'openai', model)
        self.assertEqual(of(contextWindow=1_050_000, contextTokens=500_000), 500_000)
        self.assertEqual(of(contextWindow=1_050_000), 1_050_000)
        self.assertEqual(of(contextWindow=1_050_000, cap=300_000), 300_000)
        self.assertEqual((of(), of(model='gpt-y', contextWindow=9), of(cap=90_000)), (route.WINDOW, route.WINDOW, 90_000))
        self.assertEqual(route.room({}, {}, 'openai', 'gpt-x', 32_000), 32_000)


if __name__ == '__main__':
    unittest.main()
