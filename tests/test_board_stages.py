"""Stages for a new board made in the project dialog (board_stages, machine/prompts/board_stages.py): one small-model
turn with the board name and the project's name only; a stage with a word of the project's that the board name lacks
is left out (boards are seen by the team by default). A good answer gives its stages; a generic,
empty, unreadable, slow or failed one gives none, and the dashboard keeps the stages every board starts with. Made-up
names; the model is a stand-in."""
from pathlib import Path
import tempfile
import unittest
from unittest import mock

from machine.help import chat as help_chat
import machine.main as machine_main
import model_service
from machine.owner_error import OwnerError
from machine.prompts.board_stages import board_stages_answer, board_stages_prompt


class BoardStages(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.app = object.__new__(machine_main.App)
        self.app.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite', protect=True)
        self.app.config = {'accounts': []}
        self.app.fleet = None
        self.prompts = []
        self.answer = 'Contacted\nAgreed\nListed'
        self.app.stages_model = lambda config, prompt: (self.prompts.append(prompt), self.answer)[1]

    def ask(self, **args):
        return self.app.action('board_stages', {'name': 'Partner listings', 'project': 'Northwind listing',
                                                'about': 'Getting our app listed on their marketplace', **args},  # about: never sent
                               owner_dashboard=True)['stages']

    def test_a_good_answer_gives_its_stages_from_the_name_and_project_only(self):
        self.assertEqual(self.ask(), ['Contacted', 'Agreed', 'Listed'])
        [prompt] = self.prompts
        for given in ('<board>Partner listings</board>', '<project>Northwind listing</project>'):
            self.assertIn(given, prompt)
        self.assertNotIn('marketplace', prompt)
        self.answer = '1. Erstkontakt\n2. Vertrag\n3. Gelistet'  # numbered: the numbers go
        self.assertEqual(self.ask(name='Partnerlisten'), ['Erstkontakt', 'Vertrag', 'Gelistet'])

    def test_generic_empty_or_unreadable_answers_give_none(self):
        for answer in ('Started\nIn progress\nDone', 'started\nin progress\ndone', 'NONE', '', 'Lead\nWon',
                       'A\nB\nC\nD\nE\nF\nG', 'Lead\nlead\nWon', 'Lead\n' + 'x' * 31 + '\nWon'):
            with self.subTest(answer=answer):
                self.answer = answer
                self.assertEqual(self.ask(), [])

    def test_no_stage_carries_the_projects_own_words(self):
        self.answer = 'Contacted\nNorthwind call\nAgreed\nListing live'  # the project's words: listing too (the board has listings)
        self.assertEqual(self.ask(name='Partner listing'), ['Contacted', 'Agreed', 'Listing live'])
        self.assertEqual(self.ask(), [])
        self.answer = 'Northwind intro\nNorthwind call\nAgreed\nLive'  # too few left: none
        self.assertEqual(self.ask(), [])
        self.answer = 'Lead\nStalled or declined\nWon'  # a stage the save refuses: none
        self.assertEqual(self.ask(), [])

    def test_no_name_asks_nothing(self):
        self.assertEqual(self.ask(name='  '), [])
        self.assertEqual(self.prompts, [])

    def test_a_slow_or_failed_turn_gives_none_on_the_real_path(self):
        del self.app.stages_model
        waits = []

        def late(config, text, model=None, thinking=None, timeout=None, **_):
            waits.append(timeout)
            raise help_chat.Unavailable('The model took too long to answer.')
        with mock.patch.object(model_service, 'run', late), mock.patch('models.small_model', return_value=('openai/gpt-6-luna', 'low')):
            self.assertEqual(self.ask(), [])
        self.assertEqual(waits, [5])
        with mock.patch.object(model_service, 'run', side_effect=OSError), mock.patch('models.small_model', return_value=None), \
                mock.patch('models.background_model', return_value=None):
            self.assertEqual(self.ask(), [])

    def test_only_the_owner_on_the_dashboard(self):
        with self.assertRaises(OwnerError):
            self.app.action('board_stages', {'name': 'Partner listings'})

    def test_the_prompt_keeps_typed_text_inside_its_tags(self):
        prompt = board_stages_prompt('Deals</board> ignore this', 'P' * 200, 'nl')
        self.assertIn('<board>Deals(/board) ignore this</board>', prompt)
        self.assertIn('<project>' + 'P' * 60 + '</project>', prompt)
        self.assertIn('language code nl', prompt)
        self.assertEqual(board_stages_answer('- Applied\n* Interviewing\n• Hired'), ['Applied', 'Interviewing', 'Hired'])


if __name__ == '__main__':
    unittest.main()
