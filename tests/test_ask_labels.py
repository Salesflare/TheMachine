"""A person or organization named by what they are to the owner ("my landlord", "my bank"): the "What they are to you" label
they have on their page (machine/graph/labels.py), in Ask from search and in the lookups the chat, Do it, Talk, connected
AIs and Siri use. Several with one label are never narrowed to one by a guess. All names and messages here are made up."""
import json
import unittest

import test_graph as tg
import test_search_ask as ts

graph = tg.graph
from machine.search import ask as search_ask  # noqa: E402
from machine.graph import labels  # noqa: E402

RELATION = {'question': True, 'person': 'my landlord', 'called': 'relation', 'said_by': 'both', 'from': None, 'to': None, 'about': 'boiler check'}

INSERT = 'INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,?,?,?,?,?)'


def person(n, name, address, label, kind='person'):
    return (f'email:{address}' if kind == 'person' else f'org:{address}', kind, name, 1.0 / (n + 1), 1,
            json.dumps({'ids': [f'email:{address}'], 'identifiers': [f'email:{address}'], 'role': label, 'role_by': 'owner'}))


class AskLabels(unittest.TestCase):
    add, ask, graph = tg.Graph.add, ts.SearchAsk.ask, ts.PersonAndDays.graph

    def setUp(self):
        ts.SearchAsk.setUp(self)
        self.add(ts.work_mail(4, 'Noor Lind <noor@lind.example>', 'Heating', 'The boiler check is on Thursday at nine.'),
                 ts.work_mail(3, 'Shop News <news@shop.example>', 'Boiler tips', 'When does your landlord check the boiler?'),
                 ts.work_mail(6, 'Ira Moss <ira@moss.example>', 'Tax return', 'Please send the tax papers.'),
                 ts.work_mail(5, 'Bo Ek <bo@ek.example>', 'Year end', 'The year end numbers are ready.'),
                 ts.work_mail(5, 'Uma Fields <uma@bigbank.example>', 'Your loan', 'The loan is approved at 3 percent.'))
        self.graph()

    def label(self, node, role):
        with self.store.connect() as db:
            graph.set_role(db, node, role, 'owner', tg.NOW.isoformat())

    def test_a_relation_reads_that_persons_messages(self):
        self.label('email:noor@lind.example', 'Landlord')
        self.plan = {**RELATION, 'labels': ['Landlord']}
        self.reply = 'Noor Lind comes on Thursday at nine [1].'
        found = self.ask('when does my landlord check the boiler')
        self.assertIn('The list: Landlord.', self.plans[-1])
        self.assertNotIn('Noor', self.plans[-1])  # labels only, no names
        self.assertIn('boiler check is on Thursday', self.prompts[-1])
        self.assertIn('“my landlord” is Noor Lind', self.prompts[-1])
        self.assertIn('kept as “Landlord”', self.prompts[-1])  # the pick is read once more
        self.assertNotIn('Shop News', self.prompts[-1])  # a newsletter with the words is not from them
        self.assertEqual([s['from'] for s in found['sources']], ['Noor Lind'])

    def test_someones_own_name_is_no_relation(self):
        """The first turn may call a customer asked about by name what they are: that never asks which of all customers is meant."""
        for address in ('noor@lind.example', 'ira@moss.example', 'bo@ek.example', 'kim@initech.example'):
            self.label('email:' + address, 'Customer')
        for name in ('Noor Lind', 'Noor'):
            self.plan = {**RELATION, 'person': name, 'means': 'customer', 'labels': {'Customer': 'customer'}}
            found = self.ask(f'what is still open with {name}?')
            self.assertNotIn('Ask again with the name.', found['answer'])
            self.assertIn('boiler check is on Thursday', self.prompts[-1])
            self.assertNotIn('tax papers', self.prompts[-1])

    def test_unknown_never_says_nothing_is_from_them(self):
        self.plan = {**RELATION, 'labels': []}
        self.ask('when does my landlord check the boiler')
        self.assertIn('is not known here', self.prompts[-1])
        self.assertNotIn('found nothing from or with', self.prompts[-1])
        self.assertNotIn('"my landlord"', self.lookups[0][1] if self.lookups else '')

    def test_several_are_each_named_and_many_are_asked(self):
        self.label('email:ira@moss.example', 'Accountant')
        self.label('email:bo@ek.example', 'Boekhouder')
        self.plan = {**RELATION, 'person': 'my accountant', 'about': '', 'labels': ['Accountant', 'Boekhouder']}
        self.ask('what did my accountant say')
        self.assertIn('More than one here is “my accountant”', self.prompts[-1])
        self.assertIn('tax papers', self.prompts[-1])
        self.assertIn('year end numbers', self.prompts[-1])
        turns = len(self.prompts)
        for address in ('noor@lind.example', 'kim@initech.example'):
            self.label('email:' + address, 'Accountant')
        self.plan['labels'] = ['Accountant', 'Boekhouder']
        found = self.ask('what did my accountant say')
        self.assertIn('Ask again with the name.', found['answer'])
        self.assertIn('Ira Moss', found['answer'])
        self.assertEqual((found['messages'], len(self.prompts)), ([], turns))  # asked at once, no answer turn

    def strengths(self, **of):
        with self.store.connect() as db:
            for name, strength in of.items():
                self.assertEqual(db.execute("UPDATE graph_nodes SET strength=? WHERE name LIKE ?||' %'", (strength, name)).rowcount, 1)

    def test_the_closest_one_is_the_one_they_are_by_far_most_in_touch_with(self):
        """Only when the question asks for the closest one (the first turn's own reading) and one clearly is."""
        for address in ('ira@moss.example', 'bo@ek.example'):
            self.label('email:' + address, 'Friend')
        self.strengths(Ira=270, Bo=10)
        self.plan = {**RELATION, 'person': 'my best friend', 'about': '', 'labels': ['Friend'], 'closest': True}
        self.ask('where is my best friend')
        self.assertIn('Ira Moss is the one of 2 kept as “Friend” they are by far most in touch with', self.prompts[-1])
        self.assertIn('never state as a fact', self.prompts[-1])
        self.assertNotIn('that is certain', self.prompts[-1])
        self.assertIn('tax papers', self.prompts[-1])
        self.assertNotIn('year end numbers', self.prompts[-1])
        for case, plan, bo in (('nobody clearly is', {}, 100), ('my friend who moved', {'person': 'my friend', 'closest': False}, 10), ('a sister, two of them', {'person': 'my sister', 'closest': None}, 10),
                               ('not said', {'person': 'my friend', 'closest': 'yes'}, 10)):
            with self.subTest(case):
                self.strengths(Bo=bo)
                before, self.plan = self.plan, {**self.plan, **plan}
                self.ask('where is ' + self.plan['person'])
                self.plan = before
                self.assertIn('More than one here is', self.prompts[-1])
                self.assertIn('tax papers', self.prompts[-1])
                self.assertIn('year end numbers', self.prompts[-1])
                self.assertNotIn('most in touch with', self.prompts[-1])

    def test_the_closest_of_many_is_answered_and_not_asked_back(self):
        for address in ('ira@moss.example', 'bo@ek.example', 'noor@lind.example', 'kim@initech.example'):
            self.label('email:' + address, 'Friend')
        self.strengths(Ira=270, Bo=10, Noor=9, Kim=1)
        self.plan = {**RELATION, 'person': 'my best friend', 'about': '', 'labels': ['Friend'], 'closest': True}
        self.ask('where is my best friend')
        self.assertIn('Ira Moss is the one of 4', self.prompts[-1])
        self.strengths(Bo=100)
        self.assertIn('Ask again with the name.', self.ask('where is my best friend now')['answer'])

    def test_an_organization_reads_its_people(self):
        self.label('org:bigbank.example', 'Bank')
        self.plan = {**RELATION, 'person': 'my bank', 'about': 'loan', 'labels': ['Bank']}
        self.ask('what did my bank say about the loan')
        self.assertIn('approved at 3 percent', self.prompts[-1])
        self.assertIn('“my bank” is ', self.prompts[-1])
        self.assertNotIn('tax papers', self.prompts[-1])

    def test_only_the_area_in_view(self):
        self.label('email:noor@lind.example', 'Landlord')
        self.plan = {**RELATION, 'labels': ['Landlord']}
        self.ask('when does my landlord check the boiler', 'personal')
        self.assertNotIn('boiler check is on Thursday', ''.join(self.prompts))

    def test_the_lookups_by_name(self):
        self.label('email:noor@lind.example', 'Landlord')
        found = self.app.graph_read({'query': 'landlord'})
        self.assertEqual(found['found'][0]['name'], 'Noor Lind')
        self.assertNotIn('labels', found)
        self.assertEqual(self.app.graph_read({'query': 'huisbaas'})['labels'], ['Landlord'])  # the model that asked picks by meaning
        self.assertNotIn('labels', self.app.graph_read({'query': 'Kim'}))
        read = self.app.action('filter_messages', {'account_ids': ['work'], 'person': 'Landlord'})
        self.assertIn('boiler check is on Thursday', json.dumps(read['messages']))
        self.assertEqual(self.app.action('filter_messages', {'account_ids': ['work'], 'person': 'huisbaas'})['labels'], ['Landlord'])
        self.assertEqual(self.app.talk_machine_tool('search', {'kind': 'message', 'person': 'landlord'})['with']['name'], 'Noor Lind')
        self.label('email:ira@moss.example', 'Landlord')
        self.assertEqual({r['name'] for r in self.app.graph_read({'query': 'landlord'})['with_label']}, {'Noor Lind', 'Ira Moss'})
        said = self.app.talk_machine_tool('search', {'kind': 'message', 'person': 'landlord'})
        self.assertEqual((said['found'], len(said['with_label'])), ([], 2))


class ManyLabels(unittest.TestCase):
    """About 700 people and 300 organizations with a label, many nearly alike: every label stays in reach."""

    def setUp(self):
        tg.Graph.setUp(self)
        kinds = ['Accountant', 'Boekhouder', 'Customer', 'Investor', 'Supplier', 'Colleague', 'Lawyer', 'Friend']
        rows = [person(n, f'Person {n}', f'p{n}@x{n}.example', f'{kinds[n % 8]} at Firm{n}' if n % 3 else kinds[n % 8]) for n in range(690)]
        rows += [person(700 + n, f'Firm {n}', f'firm{n}.example', f'{kinds[n % 8]} in Town{n}', 'org') for n in range(300)]
        rows += [person(2000, 'Noor Lind', 'noor@lind.example', 'Landlord'), person(2003, 'Eva Roos', 'eva@roos.example', 'Partner'), person(2001, 'Ana Lind', 'ana@lind.example', 'Partner-manager'),
                 person(2002, 'Bigbank', 'bigbank.example', 'Bank', 'org')]
        with self.store.connect() as db:
            db.executemany(INSERT, rows)

    def test_every_label_is_in_reach_and_the_list_stays_short(self):
        with self.store.connect() as db:
            groups = labels.grouped(db, 'what does my landlord want')
            lines = [line for line, _ in groups]
            self.assertEqual(sum(len(records) for _, records in groups), 994)
            self.assertLess(sum(map(len, lines)), 600)
            pick = lambda label, question: [r['name'] for r in labels.picked(groups, [label], question)]
            self.assertEqual(pick('Landlord', 'what does my landlord want'), ['Noor Lind'])
            self.assertEqual(pick('Partner-manager', 'my partner manager'), ['Ana Lind'])  # no other way to say Partner
            self.assertEqual(pick('Bank', 'my bank'), ['Bigbank'])
            self.assertEqual(pick('Accountant', 'what did my accountant at Firm8 say'), ['Person 8'])
            self.assertGreater(len(pick('Accountant', 'what did my accountant say')), 3)  # asked, never guessed

    def test_past_the_limit_the_ones_the_question_names_stay(self):
        with self.store.connect() as db:
            db.executemany(INSERT, [person(n, f'Other {n}', f'o{n}@y.example', f'Word{n} person') for n in range(900)])
            lines = [line for line, _ in labels.grouped(db, 'word899 person')]
            self.assertLess(sum(len(x) + 6 for x in lines), labels.LIST_CHARS)
            self.assertIn('Word899 person', lines[:900])

    def test_the_plan_reads_labels_only_for_a_relation(self):
        read = search_ask.parse_plan('{"question": true, "person": "my landlord", "called": "relation", "means": "landlord", "labels": {"Huisbaas": "landlord", "": ""}}')
        self.assertEqual((read['relation'], read['labels']), (True, ['Huisbaas', 'landlord']))
        read = search_ask.parse_plan('{"question": true, "person": "Noor", "called": "name", "labels": ["Landlord"]}')
        self.assertEqual((read['relation'], read['labels']), (False, []))


if __name__ == '__main__':
    unittest.main()
