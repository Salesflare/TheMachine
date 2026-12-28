"""The pass over the facts on people's pages (machine/people/fact_sort.py, config people_facts_sorted): what goes where, which say the same or
contradict each other, account numbers, the owner's corrections, what it never touches, a reply it can't read, and Undo."""
import json
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
import timeutil
from machine.learning import history_notes, loop as learning_loop
from machine.owner_error import OwnerError
from machine.people import accounts, fact_pairs, fact_sort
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
        self.assertEqual(set(known.values()), {None})  # one plain list, also what was kept for them alone
        found = self.run_with({str(self.french): ['about', False], str(self.discount): ['about', False], str(self.friday): ['off', False], str(self.son): ['care', True],
                               str(self.mine): ['off', False], str(self.terms): ['write', False], str(self.loose): ['none', False], '999': ['off', True]})
        self.assertEqual(found, {'sorted': {'care': 1, 'about': 3, 'write': 1, 'account': 0, 'off': 1}, 'private': 1, 'not_private': 5, 'joined': 0, 'differ': 0})
        self.assertEqual(self.known(), {self.french: 'about', self.son: 'care', self.mine: 'about', self.discount: 'about', self.terms: 'write'})
        self.assertEqual((self.marks()[self.son], self.marks()[self.loose]), (('personal', None), (None, 1)))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM facts WHERE removed_at IS NULL').fetchone()[0], 7)  # none is gone
            self.assertEqual(store_facts.unread_private(db, 10), [])
            self.assertFalse(fact_sort.due(db))
            change = learning_loop.recent(db)[0]
        self.assertEqual(change['line'], [learning_loop.SORTED_LINE, 7])
        self.store.undo_learning(change['id'])
        self.assertEqual((set(self.known()), set(self.known().values()), self.marks()), (set(known), {'about'}, marks))  # on the page again, in one list

    def test_what_the_first_version_sorted_is_read_again(self):
        with self.store.connect() as db:
            db.execute("UPDATE fact_about SET part='rule' WHERE fact_id=?", (self.discount,))
            learning_loop.state_set(db, fact_sort.DONE, json.dumps({'at': '2026-10-01T00:00:00+00:00'}))
            self.assertTrue(fact_sort.due(db))
        self.run_with({str(self.discount): ['about', False]})
        self.assertIn('ten percent', self.prompts[0])
        self.assertEqual(self.known()[self.discount], 'about')
        self.assertNotIn('The parent company', self.prompts[0])  # what is on no page was read the first time

    def test_new_facts_are_sorted_a_day_later_beside_what_is_there(self):
        self.run_with({str(i): ['about', False] for i in (self.french, self.discount, self.friday, self.son, self.mine, self.terms)})
        new = self.fact('Kim speaks French at home.')
        with self.store.connect() as db:
            self.assertFalse(fact_sort.due(db))  # once a day at most
            learning_loop.state_set(db, fact_sort.DONE, json.dumps({'at': '2026-10-01T00:00:00+00:00'}))
            self.assertTrue(fact_sort.due(db))
        self.run_with({str(new): ['about', False], 'same': [[self.french, new]]})
        self.assertIn('"read":true', self.prompts[0])
        self.assertIn(new, self.known())
        self.assertNotIn(self.french, self.known())  # the newest stays

    def test_two_that_say_the_same_are_one_with_both_sources_and_the_owners_words_win(self):
        again = self.fact('Kim has a boy, Robin.', source='history:whatsapp', quote='my boy Robin', decision_id='history:2026-09-03:12')
        typed = self.fact('Kim has one son, called Robin.', by='owner')
        self.run_with({**{str(i): ['about', False] for i in (self.son, again, typed)}, 'same': [[self.son, again], [again, typed], [self.french, 999]]})
        known = {f['id']: f for f in self.app.graph_read({'node_id': KIM, 'lines': False})['open']['known']}
        self.assertEqual({self.son, again, typed} & set(known), {typed})
        self.assertEqual(known[typed]['also'], [{'source': 'history:whatsapp', 'quote': 'my boy Robin', 'said_on': '2026-09-03', 'event_id': 12}])
        with self.store.connect() as db:
            self.assertEqual(store_facts.stands(db, 'kim has a boy, Robin.'), typed)  # said again by any source: the owner's words stand
            change = learning_loop.recent(db)[0]
        self.store.undo_learning(change['id'])
        self.assertTrue({self.son, again, typed} <= set(self.known()))

    def test_a_double_left_out_never_takes_the_fact_off_the_page(self):
        again = self.fact('Kim gets a ten percent discount.')
        self.run_with({str(self.discount): ['about', False], str(again): ['off', False], 'same': [[self.discount, again]]})
        self.assertEqual(self.known().get(again), 'about')

    def test_two_that_contradict_show_the_owners_and_one_press_settles_it(self):
        mine, other = self.fact('Kim was born on May 4.', by='owner'), self.fact('Kim was born on May 14.')
        self.run_with({str(mine): ['about', False], str(other): ['about', False], 'differ': [[mine, other]]})
        page = lambda: {f['id']: f for f in self.app.graph_read({'node_id': KIM, 'lines': False})['open']['known']}  # noqa: E731
        self.assertNotIn(other, page())
        self.assertEqual(page()[mine]['differs'], {'id': other, 'text': 'Kim was born on May 14.'})
        self.assertNotIn(other, {f['id'] for f in self.store.facts()})  # no prompt gets both
        self.assertIn(other, {f['id'] for f in self.store.facts(full=True)})
        with self.assertRaises(OwnerError):
            self.app.fact_settle_action('fact_settle', {'shown': mine, 'other': other, 'keep': 'other'})  # the owner's press only
        self.app.fact_settle_action('fact_settle', {'shown': mine, 'other': other, 'keep': 'other'}, owner_dashboard=True)
        self.assertIn(other, page())
        self.assertNotIn(mine, page())
        with self.store.connect() as db:
            self.assertTrue(db.execute('SELECT kept_at FROM facts WHERE id=?', (other,)).fetchone()[0])
            self.assertEqual(store_facts.stands(db, 'Kim was born on May 4.'), other)

    def test_both_right_is_not_asked_again(self):
        a, b = self.fact('Kim lives in Ghent.'), self.fact('Kim lives in Porto.')
        self.run_with({str(a): ['about', False], str(b): ['about', False], 'differ': [[a, b]]})
        self.app.fact_settle_action('fact_settle', {'shown': b, 'other': a, 'keep': 'both'}, owner_dashboard=True)
        self.assertTrue({a, b} <= set(self.known()))
        with self.store.connect() as db:
            self.assertEqual(fact_pairs.add(db, [[a, b]]), [])

    def test_an_account_number_is_a_masked_detail_and_whole_in_no_prompt(self):
        iban = self.fact("Kim's account is BE68 5390 0754 7034.", scope='with:' + KIM, quote='BE68 5390 0754 7034 is mine')
        local = self.fact('Kim: account 021000021 1234567.')
        self.run_with({str(iban): ['account', True], str(local): ['account', True]})
        self.assertNotIn('5390', self.prompts[0])
        page = self.app.graph_read({'node_id': KIM, 'lines': False})
        self.assertFalse({iban, local} & {f['id'] for f in page['open']['known']})
        self.assertEqual({a['id']: a['masked'] for a in page['accounts']}, {iban: 'BE68 •••• 7034', local: '•••• 4567'})
        self.assertNotIn('5390', json.dumps(page))
        self.assertNotIn('5390', self.store.facts_text())
        self.assertNotIn('1234567', self.store.facts_text())
        self.assertNotIn('5390', json.dumps(self.app.graph_read({'node_id': KIM}), default=str))
        self.assertIn('5390', json.dumps([f['text'] for f in self.store.facts(paying=True)]))  # a bill to pay needs it
        self.assertNotIn('5390', json.dumps(self.store.edit_fact(iban, "Kim's own account is BE68 •••• 7034.")))  # edited as it was shown
        self.assertIn("Kim's own account is BE68 5390 0754 7034.", [f['text'] for f in self.store.facts(full=True)])
        with self.assertRaises(OwnerError):
            self.store.edit_fact(iban, "Kim's own account is BE68 •••• 9999.")
        self.assertEqual(accounts.of_facts([{'id': 1, 'text': 'Pay BE68 5390 0754 7034.'}], contact=False), ([{'id': 1, 'text': 'Pay BE68 •••• 7034.'}], []))  # a project
        with self.assertRaises(OwnerError):
            self.app.person_account_action('person_account', {'node_id': KIM, 'fact_id': iban})
        self.assertEqual(self.app.person_account_action('person_account', {'node_id': KIM, 'fact_id': iban}, owner_dashboard=True), {'value': 'BE68539007547034'})
        with self.assertRaises(OwnerError):
            self.app.person_account_action('person_account', {'node_id': KIM, 'fact_id': self.french}, owner_dashboard=True)

    def test_what_the_owner_corrected_never_comes_back(self):
        self.store.edit_fact(self.son, 'Kim has a daughter, Robin.')
        with self.store.connect() as db:
            self.assertIsNone(store_facts.history_fact(db, 'Kim has a son, Robin.', False, False, 1, '2026-12-01', 'my son Robin', 'personal', KIM))  # another source
            self.assertEqual(store_facts.save_learned(db, 'kim has a son, robin.', 'fact', 'fact', None, 'ai:1', 'ai:Helper', 'personal'), self.son)
            self.assertIsNone(store_facts.stands(db, 'Kim has a son, Robin.', '2999-01-01T00:00:00+00:00'))  # the owner's own newer word counts
            self.assertEqual([n['text'] for n in history_notes.corrected(db)], ['Kim has a son, Robin.'])  # and in other words: the notes' own check
        copy = self.fact('Kim has a son called Robin.')
        self.run_with({str(self.son): ['about', False], str(copy): ['about', False], 'same': [[self.son, copy]]})
        self.assertIn('"was":["Kim has a son, Robin."]', self.prompts[0])
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute("SELECT text FROM facts WHERE removed_at IS NULL AND text LIKE '%Robin%'")], ['Kim has a daughter, Robin.'])

    def test_a_fact_edited_while_it_was_read_stays_as_it_is_now(self):
        def answer(prompt):
            self.store.edit_fact(self.loose, 'Kim is seriously ill.')
            return json.dumps({str(self.loose): ['none', False], str(self.french): ['about', False]})
        self.app.fact_ties_run(answer, fact_sort)
        self.assertEqual((self.marks()[self.loose], self.marks()[self.french]), ((None, None), (None, 1)))

    def test_what_a_reply_gets_wrong_changes_nothing(self):
        known, marks = self.known(), self.marks()
        self.assertEqual(self.run_with('Sorry, no.'), {'error': 'bad_answer'})
        self.run_with({str(self.french): 'about', str(self.friday): ['gone', 'yes'], str(self.son): ['about'], 'same': [[1], 'x', [self.french, self.french]], 'differ': 4})
        self.assertEqual((self.known(), self.marks()), (known, marks))

    def test_a_model_reading_the_graph_never_gets_the_groups(self):
        self.run_with({str(self.terms): ['write', False]})
        self.assertFalse(any('part' in f for f in self.app.graph_read({'node_id': KIM})['open']['known']))
        self.assertIn('write', self.known().values())


if __name__ == '__main__':
    unittest.main()
