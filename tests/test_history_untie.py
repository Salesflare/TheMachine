"""The one-time pass that moves notes about the owner off the pages of the people they told them to (history_untie.py):
only current notes from the owner's own messages kept with one record by that pass reach the model, only a plain
"owner" makes one the owner's own (in its area, words and side kept), a reply that is not the JSON asked writes
nothing, and one entry under Learning, Changes puts them back."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

from seams import patch_everywhere

import history_untie  # noqa: E402
import machine.main as machine_main
import timeutil
from machine.store.facts import history_fact

NOW = dt.datetime(2026, 10, 16, 12, tzinfo=dt.timezone.utc)
CONFIG = {'accounts': [{'id': 'work', 'email': 'sam@acme.example', 'boundary': 'work:acme'}], 'owner_name': 'Sam Owner'}
WALTER, GLOBEX = 'email:walter@client.example', 'org:globex.example'


class HistoryUntie(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.store.config = CONFIG
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config = self.store, CONFIG
        started = patch_everywhere(timeutil, 'now', lambda: NOW.isoformat())
        started.start()
        self.addCleanup(started.stop)
        with self.store.connect() as db:
            for node, name, kind in ((WALTER, 'Walter Client', 'person'), (GLOBEX, 'Globex', 'org')):
                db.execute('INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,?,?,1,0,?)', (node, kind, name, '{}'))
        self.n = 0

    def note(self, text, quote, node=WALTER):
        self.n += 1
        with self.store.connect() as db:
            return history_fact(db, text, False, False, 9000 + self.n, '2026-10-01', quote, 'work', node, 'history:whatsapp')

    def current(self):
        with self.store.connect() as db:
            return {r['id']: r['merged_into'] for r in db.execute('SELECT id,merged_into FROM facts WHERE removed_at IS NULL')}

    def test_only_notes_about_the_owner_become_theirs_and_undo_puts_them_back(self):
        product = self.note('Your product is open source.', 'our product is open source')
        daughter = self.note('Your daughter loves counting games.', 'my daughter loves counting games', GLOBEX)
        rate = self.note('Walter Client pays 90 an hour.', 'for you the rate stays at 90 an hour')
        price = self.note('A site visit costs 40 euros.', 'a site visit is 40 euros')  # told to them, no name: still theirs
        edited = self.note('Your shop is closed on Mondays.', 'the shop is closed on Mondays')
        untied = self.note('Your crew never works after dark.', 'our crew never works after dark')
        general = self.note('You invoice on the first working day.', 'we invoice on the first working day', None)  # everyone's: never asked
        self.store.edit_fact(edited, 'Your shop is closed on Mondays, all year.')  # the owner's words: stays as it is
        self.store.fact_unlink(untied, WALTER)  # the owner said it isn't about them: stays as it is
        prompts = []

        def ask(prompt):
            prompts.append(prompt)
            asked = json.loads(prompt[prompt.index('['):])
            self.assertEqual({a['id'] for a in asked}, {product, daughter, rate, price})
            self.assertEqual({a['id']: a['kept_with'] for a in asked}[daughter], 'Globex')
            self.assertIn('our product is open source', prompt)  # the owner's own words go with each note
            return json.dumps({str(product): 'owner', str(daughter): ' Owner ', str(rate): 'them', str(price): 'not sure',
                               str(edited): 'owner', str(general): 'owner'})

        with self.store.connect() as db:
            self.assertTrue(history_untie.due(db))
        self.assertEqual(self.app.fact_ties_run(ask, history_untie), {'moved': 2})
        self.assertEqual(len(prompts), 1)
        self.assertEqual(set(self.current()), {product, daughter, rate, price, edited, untied, general})  # nothing removed
        self.assertEqual((self.scope(product), self.scope(daughter), self.scope(rate)), ('area', 'area', 'with:' + WALTER))
        self.assertEqual(self.on_pages(), {rate, price, edited})  # the owner's own are off the pages, in Learning, Facts
        with self.store.connect() as db:
            self.assertFalse(history_untie.due(db))  # once
        change = self.store.snapshot([])['learning_changes'][0]
        self.assertEqual((change['kind'], change['line']), ('aside', [history_untie_line(), 2]))
        self.store.undo_learning(change['id'])
        self.assertEqual((self.scope(product), self.scope(daughter)), ('with:' + WALTER, 'with:' + GLOBEX))
        self.assertEqual(self.on_pages(), {rate, price, edited, product, daughter})

    def scope(self, fact_id):
        with self.store.connect() as db:
            return db.execute('SELECT scope FROM facts WHERE id=?', (fact_id,)).fetchone()[0]

    def on_pages(self):
        with self.store.connect() as db:
            return {r[0] for r in db.execute(
                'SELECT a.fact_id FROM fact_about a JOIN facts f ON f.id=a.fact_id WHERE f.removed_at IS NULL AND a.removed_at IS NULL')}

    def test_a_reply_that_is_not_the_json_asked_writes_nothing_and_is_tried_a_few_times(self):
        product = self.note('Your product is open source.', 'our product is open source')
        for n in range(history_untie.TRIES):
            with self.store.connect() as db:
                self.assertTrue(history_untie.due(db))
            self.assertEqual(self.app.fact_ties_run(lambda prompt: 'I am not sure.', history_untie), {'error': 'bad_answer'})
        with self.store.connect() as db:
            self.assertFalse(history_untie.due(db))
        self.assertIn(product, self.current())

    def test_with_no_such_note_it_is_done_without_a_turn(self):
        self.note('You invoice on the first working day.', 'we invoice on the first working day', None)
        self.assertEqual(self.app.fact_ties_run(lambda prompt: self.fail('no turn'), history_untie), {'moved': 0})
        with self.store.connect() as db:
            self.assertFalse(history_untie.due(db))


def history_untie_line():
    import learning_loop
    return learning_loop.ASIDE_LINE


if __name__ == '__main__':
    unittest.main()
