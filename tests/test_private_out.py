"""The one-time look at notes kept from the owner's own messages before private matters were left out (machine/learning/private_out.py): what the
model calls private is set aside with one line and Undo, never with contents in a log or a state row; what the owner kept or
edited stays, a reply that isn't the JSON asked changes nothing, and connected AIs and the team no longer get it."""
import json
import re
import tempfile
import unittest
from pathlib import Path

from machine.learning import ai_learnings
from machine.learning import loop as learning_loop
from machine.learning import private_out
import machine.main as machine_main
from machine.store.facts import history_fact

CONFIG = {'accounts': [{'id': 'work', 'email': 'sam@acme.example', 'boundary': 'work:acme'}], 'owner_name': 'Sam Owner'}


class PrivateOut(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.store.config = CONFIG
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config = self.store, CONFIG
        self.n = 0
        self.salary = self.note('Ann earns 4,200 a month.', 'Ann earns 4,200 a month')
        self.rate = self.note('Your rate is 95 an hour.', 'our rate is 95 an hour')
        self.code = self.note('The alarm code is 4471.', 'the alarm code is 4471')

    def note(self, text, quote):
        self.n += 1
        with self.store.connect() as db:
            return history_fact(db, text, False, False, 9000 + self.n, '2026-10-01', quote, 'work', None, 'history:whatsapp')

    def current(self):
        with self.store.connect() as db:
            return {r['id'] for r in db.execute('SELECT id FROM facts WHERE removed_at IS NULL')}

    def says(self, *private):
        def ask(prompt):
            self.prompts.append(prompt)
            return json.dumps({n: 'private' if int(n) in private else 'keep' for n in re.findall(r'"id": (\d+)', prompt)})
        self.prompts = []
        return ask

    def changes(self):
        with self.store.connect() as db:
            return [c for c in learning_loop.recent(db) if c['kind'] == 'private']

    def test_what_is_private_goes_once_with_one_line_and_undo(self):
        self.assertEqual(self.app.fact_ties_run(self.says(self.salary, self.code), private_out), {'removed': 2})
        self.assertEqual(self.current(), {self.rate})
        [change] = self.changes()
        self.assertEqual(change['line'], ['Removed {} notes that were too private', 2])
        with self.store.connect() as db:
            self.assertFalse(private_out.due(db))
            kept = ' '.join(str(v) for t in ('learning_state', 'learning_changes') for r in db.execute(f'SELECT * FROM {t}') for v in tuple(r))
            self.assertNotIn('4,200', kept)
            self.assertNotIn('4471', kept)
            learning_loop.undo(db, change['id'])
        self.assertEqual(self.current(), {self.salary, self.rate, self.code})

    def test_connected_ais_no_longer_get_them(self):
        with self.store.connect() as db:
            self.assertIn('4,200', json.dumps(ai_learnings.learnings(db, CONFIG['accounts'], 'work', lambda text, origin: text), default=str))
        self.app.fact_ties_run(self.says(self.salary), private_out)
        with self.store.connect() as db:
            self.assertNotIn('4,200', json.dumps(ai_learnings.learnings(db, CONFIG['accounts'], 'work', lambda text, origin: text), default=str))

    def test_a_note_the_owner_kept_is_not_even_read(self):
        with self.store.connect() as db:
            db.execute('UPDATE facts SET kept_at=? WHERE id=?', ('2026-12-01', self.salary))
        self.assertEqual(self.app.fact_ties_run(self.says(self.salary, self.code), private_out), {'removed': 1})
        self.assertNotIn('4,200', ''.join(self.prompts))
        self.assertEqual(self.current(), {self.salary, self.rate})

    def test_a_reply_that_is_not_the_json_asked_changes_nothing_and_stops_after_three(self):
        for _ in range(private_out.TRIES):
            with self.store.connect() as db:
                self.assertTrue(private_out.due(db))
            self.app.fact_ties_run(lambda prompt: '{"1": "maybe"}', private_out)
        with self.store.connect() as db:
            self.assertFalse(private_out.due(db))
        self.assertEqual((self.current(), self.changes()), ({self.salary, self.rate, self.code}, []))


if __name__ == '__main__':
    unittest.main()
