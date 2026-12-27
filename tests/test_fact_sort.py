"""The one-time pass over the facts kept before (machine/people/fact_sort.py, config people_facts_sorted): what goes where on a
person's page and whether each is about private life, what it never touches, a reply it can't read, and Undo."""
import json
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
import timeutil
from machine.learning import loop as learning_loop
from machine.people import fact_sort
from machine.store import facts as store_facts

KIM = 'email:kim@client.example'
CONFIG = {'accounts': [{'id': 'work', 'service': 'gmail', 'email': 'sam@home.example', 'boundary': 'work:Home'}], 'owner_name': 'Sam Owner', 'people_relations': True}


class FactSort(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite', protect=True)
        self.store.accounts, self.store.config = CONFIG['accounts'], CONFIG
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config, self.app.fleet = self.store, CONFIG, None
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person','Kim Client',2,1,?)", (KIM, json.dumps({'side': 'work'})))
        self.french, self.discount, self.friday, self.son = (self.fact(t) for t in (
            'Kim prefers French.', 'You give Kim ten percent off.', 'Send Kim the deck on Friday.', 'Kim has a son, Robin.'))
        self.mine = self.fact('Call Kim after lunch.', by='owner')
        self.terms = self.fact('For Kim the rate stays the same.', scope='with:' + KIM, side='work')
        self.loose = self.fact("The parent company moved.", about=None)

    def fact(self, text, about=KIM, by='review', **more):
        with self.store.connect() as db:
            row = {'text': text, 'decision_id': 'd', 'created_at': timeutil.now(), 'kind': 'fact', **more}
            fact_id = db.execute(f"INSERT INTO facts({','.join(row)}) VALUES({','.join('?' * len(row))})", tuple(row.values())).lastrowid
            if about:
                store_facts.link_fact(db, fact_id, [about], by)
        return fact_id

    def known(self):
        return {f['id']: f.get('part') for f in self.app.graph_read({'node_id': KIM, 'lines': False})['open']['known']}

    def marks(self):
        with self.store.connect() as db:
            return {r['id']: (r['side'], r['not_private']) for r in db.execute('SELECT id,side,not_private FROM facts')}

    def run_with(self, answer):
        self.prompts = []

        def ask(prompt):
            self.prompts.append(prompt)
            return answer if isinstance(answer, str) else json.dumps(answer)
        return self.app.fact_ties_run(ask, fact_sort)

    def test_each_goes_where_it_belongs_and_undo_puts_everything_back(self):
        known, marks = self.known(), self.marks()
        self.assertEqual({i for i, part in known.items() if part}, {self.terms})  # an arrangement from the owner's messages: by plain code
        found = self.run_with({str(self.french): ['them', False], str(self.discount): ['rule', False], str(self.friday): ['once', False], str(self.son): ['them', True],
                               str(self.mine): ['once', False], str(self.loose): ['none', False], '999': ['once', True]})
        self.assertEqual(found, {'sorted': {'them': 3, 'rule': 1, 'once': 1}, 'private': 1, 'not_private': 5})
        self.assertNotIn('the rate stays', self.prompts[0])
        self.assertEqual(self.known(), {self.french: 'them', self.son: 'them', self.mine: 'them', self.discount: 'rule', self.terms: 'rule'})
        self.assertEqual((self.marks()[self.son], self.marks()[self.loose]), (('personal', None), (None, 1)))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM facts WHERE removed_at IS NULL').fetchone()[0], 7)  # none is gone
            self.assertEqual(store_facts.unread_private(db, 10), [])
            self.assertFalse(fact_sort.due(db))
            change = learning_loop.recent(db)[0]
        self.assertEqual(change['line'], [learning_loop.SORTED_LINE, 6])
        self.store.undo_learning(change['id'])
        self.assertEqual((self.known(), self.marks()), (known, marks))

    def test_a_fact_edited_while_it_was_read_stays_as_it_is_now(self):
        def answer(prompt):
            self.store.edit_fact(self.loose, 'Kim is seriously ill.')
            return json.dumps({str(self.loose): ['none', False], str(self.french): ['them', False]})
        self.app.fact_ties_run(answer, fact_sort)
        self.assertEqual((self.marks()[self.loose], self.marks()[self.french]), ((None, None), (None, 1)))

    def test_what_a_reply_gets_wrong_changes_nothing(self):
        known, marks = self.known(), self.marks()
        self.assertEqual(self.run_with('Sorry, no.'), {'error': 'bad_answer'})
        self.run_with({str(self.french): 'them', str(self.friday): ['gone', 'yes'], str(self.son): ['them']})
        self.assertEqual((self.known(), self.marks()), (known, marks))

    def test_a_model_reading_the_graph_never_gets_the_groups(self):
        self.run_with({str(self.discount): ['rule', False]})
        self.assertFalse(any('part' in f for f in self.app.graph_read({'node_id': KIM})['open']['known']))
        self.app.config = {**CONFIG, 'people_relations': False}
        self.assertFalse(any(self.known().values()))  # nor the page while the flag is off


if __name__ == '__main__':
    unittest.main()
