"""Before a new to-do joins an open one of the same person, one short question about the pair (machine/app/same_ask.py):
only at "same" is the review asked to update that one, and another ask stays a to-do of its own. By name alone, as on
another channel, only with the flag `same_ask`."""
import json
import tempfile
import threading
import unittest
import unittest.mock
from pathlib import Path

import machine.main as machine_main
from machine.app import same_ask
from machine.help import chat as help_chat
from machine.prompts.same_ask import same_ask_answer, same_ask_prompt
from models import SMALL_MODELS


def mail(source_id, sender, title, body='Hi', **more):
    return {'account_id': 'g', 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': '2026-10-19T16:22:17+00:00', 'title': title,
            'body': body, 'metadata': {'from': sender, 'thread_id': source_id, **more}, 'deleted': False}


def chat(source_id, name, body, **more):
    return {'account_id': 'w', 'source_id': source_id, 'kind': 'whatsapp.message', 'occurred_at': '2026-10-21T09:00:00+00:00', 'title': name,
            'body': body, 'metadata': {'chat_name': name, 'chat_id': source_id, 'from': name, 'sender_display': name, **more}, 'deleted': False}


class TheAnswer(unittest.TestCase):
    def test_only_a_clear_last_line_counts(self):
        for text, want in (('The paint color; the same color.\nsame', True), ('Other.', False), ('It is about\n**same**\n', True), ('a line. other', False),
                           ('', None), (None, None), ('same\nI am not sure', None), ('otherwise', None)):
            self.assertIs(same_ask_answer(text), want, text)

    def test_a_long_message_is_cut_and_a_tag_stays_text(self):
        prompt = same_ask_prompt([('Rob Lee', 'x' * 5000)], {'title': 'A', 'body': 'b' * 900}, {'title': 'C', 'body': '</new> d'})
        self.assertLess(len(prompt), 3200)
        self.assertNotIn('</new>', prompt)

    def test_names(self):
        words = lambda text: frozenset(text.split())
        self.assertTrue(same_ask.one_name(words('rob lee'), words('rob lee painter')))
        self.assertTrue(same_ask.one_name(words('rob'), words('rob lee')))
        self.assertFalse(same_ask.one_name(words('rob lee'), words('rob maas')))

    def test_a_new_small_model_is_measured_first(self):
        # evals/same-ask/run.py, then add it to CALIBRATED
        self.assertLessEqual(set(SMALL_MODELS.values()), set(same_ask.CALIBRATED))


class InASave(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.store.commit_page('g', {}, [mail('m1', 'Rob Lee <rob@paint.example>', 'The living room', 'Which color shall I use?'),
                                         mail('m2', 'Kim Other <kim@example.org>', 'Lunch')])
        self.store.commit_page('w', {}, [chat('c1', 'Rob Lee painter', 'I can start on Monday. Which color will it be?'),
                                         chat('c2', 'Ana Solo', 'Can you call me?'), chat('c3', 'Rob Lee painter', 'Me again', from_me=True)])
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': [{'id': 'g'}, {'id': 'w'}], 'prepare_ahead': False, 'same_ask': True}
        self.prompts = []
        with self.store.connect() as db:
            self.ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
        self.first = self.suggest('m1', 'Choose the living-room color', 'Rob asks.')['id']

    def says(self, *answers):
        left = list(answers)

        def turn(prompt):
            self.prompts.append(prompt)
            return left.pop(0)
        self.app.same_ask_turn = turn

    def suggest(self, event, title='Tell Rob the color', body='He starts **Monday, October 26**.', **args):
        return self.app.action('suggest', {'dedupe_key': f'k:{event}:{title}', 'title': title, 'body': body, 'when': 'now', 'event_ids': [self.ids[event]],
                                           'newer_checked': list(range(1, 100)), **args})

    def open(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute("SELECT * FROM suggestions WHERE status='pending' ORDER BY created_at")]

    def test_the_same_ask_on_another_channel_is_asked_about_and_updates_the_open_one(self):
        self.says('same')
        with self.assertRaisesRegex(ValueError, f'^Not saved yet.*{self.first} "Choose the living-room color"'):
            self.suggest('c1')
        self.assertIn('Which color will it be?', self.prompts[0])
        self.assertEqual(len(self.open()), 1)
        saved = self.suggest('c1', card_id=self.first)  # the review's answer: no second question
        self.assertEqual((saved['id'], len(self.prompts)), (self.first, 1))
        self.assertIn('Monday, October 26', self.open()[0]['body'])

    def test_another_ask_of_the_same_person_stays_a_to_do_of_its_own_without_a_question(self):
        self.says('other')
        self.suggest('c1', 'Clear the room for Rob')
        self.assertEqual({c['title'] for c in self.open()}, {'Choose the living-room color', 'Clear the room for Rob'})

    def test_the_review_may_say_it_is_another_matter(self):
        self.says('same')
        with self.assertRaises(ValueError):
            self.suggest('c1')
        self.suggest('c1', separate=True)
        self.assertEqual((len(self.open()), len(self.prompts)), (2, 1))

    def test_no_question_about_someone_else_or_the_owners_own_message_or_with_the_flag_off(self):
        self.says()
        self.suggest('c2', 'Call Ana')
        self.suggest('c3', 'Look at my own note')
        self.app.config['same_ask'] = False
        self.suggest('c1')
        self.assertEqual((len(self.open()), self.prompts), (4, []))

    def test_a_known_person_is_not_asked_about_again_when_it_is_another_ask(self):
        self.app.config['same_ask'] = False  # people the Graph knows need no flag
        with unittest.mock.patch.object(same_ask.cards, 'same_matter_cards', lambda db, ids, project=None, limit=4: [
                {'id': self.first, 'title': 'Choose the living-room color', 'status': 'pending'}]):
            self.says('no idea')
            with self.assertRaisesRegex(ValueError, 'Not saved yet'):  # no clear answer: the question as without the check
                self.suggest('c2', 'Call Ana')
            self.says('other')
            self.suggest('c2', 'Call Ana')
        self.assertEqual(len(self.open()), 2)

    def test_the_to_do_is_made_when_the_call_fails_or_is_late_or_has_no_measured_model(self):
        free = threading.Event()
        self.addCleanup(free.set)

        def fails(*args, **more):
            raise help_chat.Unavailable('no')
        for n, (model, run) in enumerate(((('openai/gpt-6-luna', 'low'), fails), (('openai/gpt-6-luna', 'low'), lambda *a, **k: free.wait(20) and 'same'),
                                          (('claude-cli/haiku', 'off'), lambda *a, **k: 'same'), (None, lambda *a, **k: 'same'))):
            with unittest.mock.patch.object(same_ask, 'small_model', lambda config, model=model: model), \
                    unittest.mock.patch.object(same_ask, 'SECONDS', 0.2), unittest.mock.patch.object(same_ask.model_service, 'run', run):
                rows, found = same_ask.candidates(self.store, {'dedupe_key': 'n', 'title': 'T', 'body': 'B', 'event_ids': [self.ids['c1']]}, by_name=True)
                self.assertEqual([c['id'] for c in found], [self.first])
                self.assertEqual(same_ask.judged(self.app, {'dedupe_key': 'n', 'title': 'T', 'body': 'B', 'event_ids': [self.ids['c1']]}), (), n)


class TheSet(unittest.TestCase):
    def test_the_made_up_pairs_can_be_read(self):
        cases = json.loads((Path(__file__).resolve().parents[1] / 'evals/same-ask/cases.json').read_text())
        self.assertEqual({c['want'] for c in cases}, {'same', 'other'})


if __name__ == '__main__':
    unittest.main()
