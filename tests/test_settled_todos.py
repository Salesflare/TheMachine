"""A new to-do that says itself nothing is left to do is not made (machine/app/settled.py): one short question about an
answer's new to-dos together, and on any doubt or failure they are all made."""
import threading
import unittest
import unittest.mock

from machine.help import chat as help_chat
from machine.app import settled
from machine.prompts.settled import settled_answer, settled_prompt
from models import SMALL_MODELS
from test_review_batch_calls import BatchedReview, Model, message

DONE = {'title': 'Check the certificate', 'body': 'It was **renewed** after all, so nothing is left. It failed at first.'}
OPEN = {'title': 'Sign the contract', 'body': 'Sam asks you to sign it.'}


class App:
    def __init__(self, turn=None):
        self.config = {}
        if turn:
            self.settled_turn = turn


def answer(*todos, **more):
    return {'todos': [{'event_ids': [n], **t} for n, t in enumerate(todos, 1)], **more}


class TheCheck(unittest.TestCase):
    def test_only_a_line_for_each_to_do_in_order_counts(self):
        self.assertEqual(settled_answer('1. open\n2: Settled\n', 2), {1})
        for unclear in ('', None, 'settled', '2 settled', '1 settled', '1 open\n1 settled', '2 settled\n1 open', '1 open\n2 settled\n3 settled',
                        '1 open\n2 settled, I think', 'Here they are:\n1 open\n2 settled'):
            self.assertEqual(settled_answer(unclear, 2), set(), unclear)

    def test_it_reads_titles_and_texts_only(self):
        prompt = settled_prompt([{**OPEN, 'event_ids': [77], 'org': 'Globex', 'body': 'Line one\nline two ' + 'x' * 900}])
        self.assertIn('1. Sign the contract | Line one line two x', prompt)
        self.assertNotIn('77', prompt)
        self.assertNotIn('Globex', prompt)
        self.assertLess(len(prompt), 1500)

    def test_a_settled_one_becomes_a_no_to_do_line_in_its_own_words(self):
        got = settled.without_settled(App(lambda prompt: '1 settled\n2 open'), answer(DONE, OPEN, summary='Two'))
        self.assertEqual([t['title'] for t in got['todos']], ['Sign the contract'])
        self.assertEqual(got['no_todo'], [{'event_id': 1, 'why': 'It was renewed after all, so nothing is left.'}])
        self.assertEqual(got['summary'], 'Two')
        self.assertLessEqual(len(settled.why({'title': 'x', 'body': 'word ' * 90})), settled.WHY_MAX + 1)

    def test_no_question_without_a_new_to_do(self):
        def never(prompt):
            raise AssertionError('asked')
        for one in ({}, {'todos': []}, {'todos': {'title': 'x'}}, {'todos': ['x']}, answer({**DONE, 'card_id': 'abc'}), answer({'title': 'Reply to Ana', 'body': ''}), answer(DONE, no_todo='none')):
            self.assertIs(settled.without_settled(App(never), one), one)

    def test_every_to_do_stays_when_the_call_fails_or_is_late_or_has_no_measured_model(self):
        one, free = answer(DONE), threading.Event()
        self.addCleanup(free.set)

        def fails(*args, **more):
            raise help_chat.Unavailable('no')
        for model, run in ((('openai/gpt-6-luna', 'low'), fails), (('openai/gpt-6-luna', 'low'), lambda *a, **k: free.wait(20) and '1 settled'),
                           (('claude-cli/haiku', 'off'), lambda *a, **k: '1 settled'), (None, lambda *a, **k: '1 settled')):
            with unittest.mock.patch.object(settled, 'small_model', lambda config, model=model: model), \
                    unittest.mock.patch.object(settled, 'SECONDS', 0.2), unittest.mock.patch.object(settled.model_service, 'run', run):
                self.assertIs(settled.without_settled(App(), one), one)
        with unittest.mock.patch.object(settled, 'small_model', lambda config: ('openai/gpt-6-luna', 'low')), \
                unittest.mock.patch.object(settled.model_service, 'run', lambda *a, **k: '1 settled'):
            self.assertEqual(settled.without_settled(App(), one)['todos'], [])

    def test_a_new_small_model_is_measured_first(self):
        # evals/nothing-left/check.py, then add it to CALIBRATED
        self.assertLessEqual(set(SMALL_MODELS.values()), set(settled.CALIBRATED))


class InAReview(BatchedReview):
    def test_a_review_makes_the_open_one_only_and_ends_reviewed(self):
        ids = self.commit(message('one', 'Certificate', 'It could not be renewed'), message('two', 'Certificate', 'Renewed after all'),
                          message('three', 'Contract', 'Can you sign it?'))
        asked = []
        self.app.settled_turn = lambda prompt: asked.append(prompt) or '1 settled\n2 open'
        model = Model({'todos': [{**DONE, 'event_ids': [ids['one'], ids['two']]}, {**OPEN, 'event_ids': [ids['three']]}]})
        result, runner = self.review(model)
        self.assertEqual((result, runner.requests, len(model.prompts), len(asked)), ('ok', [], 1, 1))
        self.assertEqual([r['title'] for r in self.rows('SELECT title FROM suggestions')], ['Sign the contract'])
        self.assertEqual(self.rows('SELECT count(*) n FROM events WHERE analyzed_version<version')[0]['n'], 0)


for name in [n for n in dir(BatchedReview) if n.startswith('test_')]:  # its helpers only: its own tests run in their file
    setattr(InAReview, name, None)
del BatchedReview

if __name__ == '__main__':
    unittest.main()
