"""What a review in one go leaves in doubt (setting review_one_go_doubt, Store.one_go_doubt): asked about once with those messages alone,
or left to a review with lookups. Off, nothing changes. The model is a fake that answers fixed JSON."""
import json
import unittest

from machine.prompts import batch_review as prompts
import test_review_batch_calls as calls
from test_review_batch_calls import Model, message

SAID = 'Measurements sent'


class OneGoDoubt(unittest.TestCase):
    setUp, commit, review, rows = (vars(calls.BatchedReview)[k] for k in ('setUp', 'commit', 'review', 'rows'))

    def sent(self, how=None):
        """An open to-do, then the owner's own mail in its thread that does their part, and a newsletter."""
        self.app.config['review_one_go_doubt'] = how
        first = self.commit(message('ask', 'Windows', 'Can you send me the sizes?'))['ask']
        self.card = self.store.suggest('k', 'Send Sam the sizes', 'Sam needs them for a quote.', [first], 'digest', '08:30')['id']
        with self.store.connect() as db:
            db.execute('UPDATE events SET analyzed_version=version')
        ids = self.commit(message('mine', 'Windows', 'Here are the sizes. What would it cost?', sender='owner@example.com', thread_id='t-ask', labels=['SENT']),
                          message('news', 'Weekly digest', 'Top stories', sender='news@example.com', list=True))
        return ids, {'no_todo': [{'event_id': ids['mine'], 'why': SAID}, {'event_id': ids['news'], 'why': 'Newsletter'}]}

    def outcome(self):
        return json.loads(self.rows('SELECT outcome FROM suggestions WHERE id=?', self.card)[0]['outcome'] or '{}')

    def test_off_nothing_is_asked_and_the_prompt_is_the_same(self):
        _, answer = self.sent()
        model = Model(answer)
        self.assertEqual(self.review(model)[0], 'ok')
        self.assertEqual(len(model.prompts), 1)
        self.assertNotIn(prompts.NO_TODO_NEXT, model.prompts[0])
        self.assertTrue(model.prompts[0].startswith(prompts.instructions()))
        self.assertEqual(self.outcome(), {})

    def test_ask_asks_once_about_that_message_alone(self):
        ids, answer = self.sent('ask')
        waits = {'todos': [{'event_ids': [ids['mine']], 'card_id': self.card, 'title': 'Send Sam the sizes', 'body': 'You sent them and asked the price.', 'waiting_on': 'Sam to send the price'}]}
        model = Model(answer, waits)
        self.assertEqual(self.review(model)[0], 'ok')
        self.assertEqual(len(model.prompts), 2)
        self.assertIn(prompts.NO_TODO_NEXT, model.prompts[0])
        self.assertIn('One look back.', model.prompts[1])
        self.assertIn(f'to-do {self.card} "Send Sam the sizes"', model.prompts[1])
        self.assertNotIn('Top stories', model.prompts[1])
        self.assertEqual(self.outcome()['waiting_on'], 'Sam to send the price')
        self.assertEqual(self.rows('SELECT count(*) n FROM events WHERE analyzed_version<version')[0]['n'], 0)
        asked = {i['id']: i['asked_next'] for i in json.loads(self.rows("SELECT items FROM analyses WHERE status='complete'")[0]['items'])}
        self.assertEqual(asked, {ids['mine']: 'open_todo', ids['news']: True})

    def test_said_again_it_stays_and_a_question_that_fails_costs_nothing(self):
        for second in ({'no_todo': [{'event_id': 0, 'why': SAID, 'next': 'nobody'}]}, 'not json', 'not json'):
            with self.subTest(second=second):
                self.setUp()
                _, answer = self.sent('ask')
                self.assertEqual(self.review(Model(answer, second, second))[0], 'ok')
                self.assertEqual(self.outcome(), {})
                self.assertEqual(self.rows('SELECT count(*) n FROM events WHERE analyzed_version<version')[0]['n'], 0)

    def test_a_line_that_names_the_to_do_is_an_answer(self):
        ids, _ = self.sent('ask')
        with self.store.connect() as db:
            db.execute('UPDATE events SET analyzed_version=version')
        again = self.commit(message('nudge', 'Windows', 'Still need the sizes, thanks', thread_id='t-ask'))['nudge']
        model = Model({'no_todo': [{'event_id': again, 'why': 'Already on your list', 'next': self.card}]})
        self.assertEqual(self.review(model)[0], 'ok')
        self.assertEqual(len(model.prompts), 1)

    def test_lookups_leaves_that_message_to_a_review_with_lookups(self):
        ids, answer = self.sent('lookups')
        model = Model(answer)
        self.assertEqual(self.review(model)[0], 'ok')
        self.assertEqual(len(model.prompts), 1)
        self.assertEqual([r['id'] for r in self.rows('SELECT id FROM events WHERE analyzed_version<version')], [ids['mine']])
        self.assertFalse(self.app.batch_review_on())  # the next run is one with lookups


if __name__ == '__main__':
    unittest.main()
