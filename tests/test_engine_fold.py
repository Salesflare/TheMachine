"""What a run is told while it works stays word for word when its session gets too long and is folded into the model's own notes
(engine/src/run.rs fold). The model is a script."""
import unittest

import test_own_loop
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


if __name__ == '__main__':
    unittest.main()
