"""One message that asks for two things: a review answer's two to-dos stay two, and an update of one still lands on it."""
import json
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
from machine.store import cards


def mail(source_id, thread, body, title='Garden party'):
    return {'account_id': 'g', 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': '2026-10-19T16:22:17+00:00', 'title': title,
            'body': body, 'metadata': {'from': 'Pia Lund <pia@harbor.example>', 'thread_id': thread}, 'deleted': False}


ASKS = 'Could you send me the signed contract, and pay the deposit for the tent before Friday?'


class TwoAsks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.store.commit_page('g', {}, [mail('m1', 't1', ASKS), mail('m2', 't1', 'The deposit is 200 euro, and the contract needs both pages.')])
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': [{'id': 'g', 'service': 'gmail', 'email': 'robin@larkspur.example'}], 'prepare_ahead': False}

    def answer(self, *titles, event=1, **extra):
        todos = [{'event_ids': [event], 'title': t, 'body': f'About: {t}.', 'newer_checked': [1, 2], **extra} for t in titles]
        return self.app.batch_apply({'todos': todos}, {event}, 'fixture', 'agent:main:assistant-review-signals-fixture')

    def cards(self):
        with self.store.connect() as db:
            return {r['title']: r['id'] for r in db.execute('SELECT id,title FROM suggestions ORDER BY created_at')}

    def test_two_asks_of_one_message_become_two_to_dos(self):
        self.assertEqual(self.answer('Send Pia the signed contract', 'Pay the deposit for the tent')[2], set())
        self.assertEqual(set(self.cards()), {'Send Pia the signed contract', 'Pay the deposit for the tent'})

    def test_the_same_ask_in_better_words_is_one(self):
        for second in ('Send Pia the signed contract before Friday', 'Email Pia the signed contract', 'send Pia the signed contract'):
            with self.subTest(second):
                self.setUp()
                self.answer('Send Pia the signed contract', second)
                self.assertEqual(len(self.cards()), 1)

    def test_a_second_review_of_the_message_or_a_later_one_updates_each(self):
        self.answer('Send Pia the signed contract', 'Pay the deposit for the tent')
        first = self.cards()
        self.answer('Pay the tent deposit', 'Send the signed contract to Pia')
        again = self.cards()
        self.assertEqual(set(again.values()), set(first.values()))
        self.assertEqual(again['Pay the tent deposit'], first['Pay the deposit for the tent'])
        self.answer('Pay the deposit of 200 euro for the tent', event=2)  # a later message about one of them
        last = self.cards()
        self.assertEqual(last['Pay the deposit of 200 euro for the tent'], first['Pay the deposit for the tent'])
        self.assertEqual(last['Send the signed contract to Pia'], first['Send Pia the signed contract'])

    def test_a_done_to_do_of_the_conversation_never_swallows_the_second_ask(self):
        self.answer('Confirm the date with Pia')
        self.store.decide(self.cards()['Confirm the date with Pia'], 'complete', '', 'd1', 'dashboard')
        self.app.action('suggest', {'title': 'Send Pia the signed contract', 'body': 'She asks for it.', 'event_ids': [1], 'newer_checked': [2], 'separate': True})
        self.answer('Send Pia the signed contract', 'Pay the deposit for the tent', event=2)
        self.assertEqual(set(self.cards()), {'Confirm the date with Pia', 'Send Pia the signed contract', 'Pay the deposit for the tent'})

    def test_the_model_cannot_pass_what_was_taken(self):
        self.answer('Send Pia the signed contract')
        self.answer('Send Pia both pages of the contract', _taken={next(iter(self.cards().values())): 'Something else'})
        self.assertEqual(len(self.cards()), 1)

    def test_told_apart_by_what_the_message_names_in_any_language(self):
        said = 'Kun je het contract terugsturen en de factuur betalen?'
        self.assertTrue(cards.other_ask('Contract terugsturen naar Pia', 'Factuur betalen voor Pia', said))
        self.assertFalse(cards.other_ask('Contract terugsturen', 'Contract terugsturen naar Pia', said))
        self.assertFalse(cards.other_ask('Stuur Pia het contract', 'Mail Pia het contract', said))


if __name__ == '__main__':
    unittest.main()
