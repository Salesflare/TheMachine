"""Where names begin and who has a label (machine/graph/name_starts.py): kept between questions, and never an old answer."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from machine.app.search_ask import SearchAskApp
from machine.graph import core as graph, name_starts
from machine.main import Store


class NameStarts(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.store = Store(Path(folder.name) / 'x.sqlite')
        with self.store.connect() as db:
            graph.ensure(db)
        for n, (kind, name, role) in enumerate([('org', 'Café Noir', 'caterer'), ('org', 'Globex', ''), ('project', 'Globex pilot', ''), ('person', 'Globex Smith', 'dentist')]):
            self.add(f'n{n}', kind, name, role, n)

    def add(self, node, kind, name, role, strength):
        with self.store.connect() as db:
            db.execute('INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,?,?,?,0,?)', (node, kind, name, strength, json.dumps({'role': role} if role else {})))

    def names(self, *words):
        with self.store.connect() as db:
            return [r['name'] for r in name_starts.beginning(db, words)]

    def labels(self, *kinds):
        with self.store.connect() as db:
            return [(r['name'], r['role']) for r in name_starts.labeled(db, kinds or ('person', 'org'))]

    def test_names_by_their_first_word_strongest_first(self):
        self.assertEqual(self.names('globex', 'cafe'), ['Globex pilot', 'Globex', 'Café Noir'])
        self.assertEqual(self.names('pilot', 'smith'), [], 'a later word, or a person')
        self.assertEqual(self.names(), [])

    def test_a_change_counts_at_once(self):
        self.assertEqual((self.names('initech'), self.labels()), ([], [('Globex Smith', 'dentist'), ('Café Noir', 'caterer')]))
        self.add('n9', 'org', 'Initech', 'client', 9)
        self.assertEqual((self.names('initech'), self.labels('org')), (['Initech'], [('Initech', 'client'), ('Café Noir', 'caterer')]))
        with self.store.connect() as db:
            db.execute("UPDATE graph_nodes SET strength=99 WHERE id='n0'")  # not counted as a change, and still in the order
            db.execute("UPDATE graph_nodes SET name='Hooli' WHERE id='n9'")
        self.assertEqual((self.names('initech'), self.names('hooli'), self.labels('org')[0][0]), ([], ['Hooli'], 'Café Noir'))
        with self.store.connect() as db:
            db.execute("DELETE FROM graph_nodes WHERE id='n9'")
            db.execute("DELETE FROM graph_nodes WHERE id='n1'")
        with self.store.connect() as db:
            db.isolation_level = None
            db.execute('VACUUM')  # which may give the rows other numbers
        self.assertEqual(self.names('globex', 'cafe', 'hooli'), ['Café Noir', 'Globex pilot'])

    def test_people_as_the_whole_list_gives_them(self):
        """The same people as a look through every one, for each name, part of a name and address there is."""
        import random
        pick, first, last = random.Random(7), ['Ann', 'Anna', 'Jörg', 'Jo-Ann', 'Мария', '佐藤', "D'Arcy", 'Dr. Lee', 'An+na', 'Ann2Lee', 'Bo_Lee', 'Lee, Ann (Acme)', 'Ann Bell | Acme', 'ann.lee@acme.example'], ['Peeters', 'de Vos', 'O’Neil', 'Lee', 'Иванова', '健', '']
        with self.store.connect() as db:
            for n in range(300):
                name = f'{pick.choice(first)} {pick.choice(last)}'.strip()
                node = pick.choice([f'email:ann.lee{n}@acme.example', f'wa:{n}', f'email:{pick.choice(["jo.peeters", "info"])}@b{n}.example'])
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,?,0,?)",
                           (node, pick.choice([name, name, node]), pick.random(), json.dumps({'ids': [f'email:Other{n}@acme.example'], 'lookalike': n % 7 == 0})))
        app, asked = SearchAskApp(), [*first, *last, 'Ann Lee', 'lee ann', 'Jorg de Vos', 'peet', 'ann.lee4@acme.example', 'OTHER9@acme.example', 'jo peeters', 'nobody', 'a', 'x', '.']
        with self.store.connect() as db:
            for name in asked:
                quick = app.search_ask_people(db, name)
                with patch.object(name_starts, 'people', return_value=None):
                    every = app.search_ask_people(db, name)
                self.assertEqual([(r['id'], r['info'], w, i) for r, w, i in quick], [(r['id'], r['info'], w, i) for r, w, i in every], name)
            self.assertTrue(app.search_ask_people(db, 'Ann Lee') and app.search_ask_people(db, 'other9@acme.example'))

    def test_the_whole_list_is_read_once(self):
        asked = []
        for _ in range(3):
            with self.store.connect() as db:
                db.set_trace_callback(asked.append)
                name_starts.beginning(db, ['globex'])
                name_starts.labeled(db, ['org'])
                name_starts.people(db, ['globex'], [], lambda name, node: set(name_starts.words(name)))
        self.assertEqual((asked.count(name_starts.NAMES), asked.count(name_starts.LABELED), asked.count(name_starts.PEOPLE)), (1, 1, 1))


if __name__ == '__main__':
    unittest.main()
