"""What someone wrote about "the roofer", passed on with who wrote it and when while nobody knows who the roofer is
(machine/search/passed_on.py, machine/app/search_ask.py search_ask_naming). All of it is made up."""
import unittest

from machine.search import passed_on
import test_graph as tg
from test_search_ask import PersonAndDays, SearchAsk, home_chat, work_mail

UNKNOWN = 'I do not know yet who the roofer is.'


class AskPassesOn(unittest.TestCase):
    add, graph, ask = tg.Graph.add, PersonAndDays.graph, SearchAsk.ask

    def setUp(self):
        SearchAsk.setUp(self)
        shop = work_mail(5, 'Shop News <news@shop.example>', 'Roof week', 'Every roofer loves these offers. Unsubscribe here.')
        shop['metadata']['list_unsubscribe'] = True
        self.add(home_chat(3, 'Tilda Moor', 'The roofer is not coming before March.'), home_chat(2.99, 'Tilda Moor', 'He takes the old tiles along then.'),
                 home_chat(9, 'Tilda Moor', 'My knee is a lot better.'), work_mail(4, 'Otto Finn <otto@finn.example>', 'Results', 'The doctor says your blood pressure is fine.'),
                 shop)
        self.graph()
        self.plan = {**self.plan, 'person': 'the roofer', 'called': 'relation', 'about': 'coming', 'signs': ['roofer', 'roofing']}

    def number(self, part):
        """The number of the message with these words in what the turn read."""
        before = self.prompts[-1].split(part)[0]
        return int(before.rsplit('\n[', 1)[1].split(']')[0])

    def said(self, part, line, question='when does the roofer come?', base=UNKNOWN + ' [0]\nWHO 0 | Who is your roofer? | roofer'):
        """The answer when the turn adds this SAID line for the message with these words."""
        self.reply = base
        self.ask(question)
        self.reply = f'{base.splitlines()[0]}\nSAID {self.number(part)} | {line}\n' + '\n'.join(base.splitlines()[1:])
        return self.ask(question)

    def test_it_says_who_wrote_it_and_when_and_that_nobody_knows_who_that_is(self):
        day = (tg.NOW - tg.dt.timedelta(days=3)).day
        found = self.said('not coming before March', f'no | Tilda wrote on the {day}th that the roofer is not coming before March.')
        self.assertEqual(found['answer'], f'Tilda wrote on the {day}th that the roofer is not coming before March. {UNKNOWN}')
        self.assertEqual(len(found['sources']), 1)
        self.assertIn('may speak of “the roofer”', self.prompts[-1])

    def test_who_and_when_are_put_there_when_the_turn_leaves_them_out(self):
        day = (tg.NOW - tg.dt.timedelta(days=3)).strftime('%Y-%m-%d')
        self.assertTrue(self.said('not coming before March', 'no | The roofer comes in March.')['answer'].startswith(f'Tilda Moor, {day}: The roofer comes'))

    def test_the_line_right_beside_it_counts_too(self):
        self.assertIn('old tiles', self.said('takes the old tiles', 'no | Tilda Moor wrote that he takes the old tiles along.')['answer'])

    def test_only_a_message_that_names_them_or_stands_beside_one(self):
        self.plan['about'] = 'knee'
        self.assertEqual(self.said('My knee is', 'no | Tilda wrote that her knee is better.')['answer'], UNKNOWN)

    def test_health_or_money_only_from_what_the_owner_wrote(self):
        self.plan = {**self.plan, 'person': 'my doctor', 'about': 'blood pressure', 'signs': ['doctor', 'gp']}
        for kind in ('yes', '', 'maybe', 'yes, health'):
            self.assertEqual(self.said('blood pressure is fine', f'{kind} | Otto wrote that it is fine.')['answer'], UNKNOWN, kind)
        mine = work_mail(1, 'Sam <sam@acme.example>', 'Thursday', 'I see the doctor on Thursday about the blood pressure.')
        mine['metadata'].update(to='otto@finn.example', labels=['SENT'])
        self.add(mine)
        self.graph()
        self.assertIn('see the doctor on Thursday', self.said('I see the doctor', 'yes | You see the doctor on Thursday.')['answer'])

    def test_bulk_mail_is_no_one_speaking_of_them(self):
        self.ask('when does the roofer come?')
        line = next(x for x in self.prompts[-1].splitlines() if 'may speak of' in x)
        if 'loves these offers' in self.prompts[-1]:
            self.assertNotIn(str(self.number('loves these offers')), line.split(' may speak')[0])

    def test_never_beside_another_answer(self):
        found = self.said('not coming before March', 'no | Tilda wrote that he comes in March.', base='Probably Tilda Moor: in March [1].\nWHO A | Who is your roofer? | roofer')
        self.assertEqual(found['answer'], 'Probably Tilda Moor: in March.')

    def test_a_word_for_them_in_another_language(self):
        self.add(work_mail(2, 'Otto Finn <otto@finn.example>', 'Greta', 'De tuinman zegt dat Greta de rozen mag snoeien.'))
        self.graph()
        self.plan = {**self.plan, 'person': 'the gardener', 'about': 'Greta', 'signs': ['gardener', 'gardening']}
        self.assertIn('the roses', self.said('De tuinman zegt', 'no | Otto Finn wrote that the gardener lets Greta prune the roses.', 'what did the gardener say about Greta?')['answer'])

    def test_nothing_found_is_nothing_to_pass_on(self):
        self.plan = {**self.plan, 'person': 'the gardener', 'about': 'zinnias', 'signs': ['gardener']}
        self.reply = 'I do not know yet who that is. [0]'
        self.ask('when does the gardener bring the zinnias?')
        self.assertFalse(any('SAID' in p for p in self.prompts))

    def test_a_line_no_one_may_pass_on_is_never_shown(self):
        source = [{'id': 1, 'from': 'Dad', 'at': '2026-11-02T10:00:00+00:00'}]
        for line in ('SAID 2 | no | x', 'SAID 1 | no | ' + 'x' * 400, '**SAID 1** | yes | Dad wrote it on the 2nd.', 'SAID: Dad wrote it'):
            self.assertEqual(passed_on.take('Unknown.\n' + line, source, {'naming': [1]}), ('Unknown.', '', 0), line)
        self.assertEqual(passed_on.take('Unknown.\nSAID 1 | no | Dad wrote on the 2nd: March.', source, None)[1:], ('', 0))


if __name__ == '__main__':
    unittest.main()
