"""A Machine with an experiment waiting for its owner goes through everything that opens or seals its database: a sealed
backup put back, a full export and a move, message protection off and on, and a new key. The words stay, what waited is
withdrawn where time went by elsewhere, and afterwards the database refuses other words as before. The real code of each,
on made-up data (test_backup.Machine)."""
import json
from pathlib import Path
import sqlite3
import unittest

from machine.routines import goals
import machine.main as machine_main
from machine import message_seal
from machine.export import moving
import test_backup
from machine.experiments import ledger
from machine.owner_error import OwnerError
from test_experiments_gate import DESIGN


@unittest.skipUnless(test_backup.HAS_OPENSSL, 'openssl not installed')
class Kept(test_backup.Machine):
    def setUp(self):
        super().setUp()
        self.config = {**json.loads(self.config_path.read_text()), 'goal_experiments': True}
        self.config['accounts'] = [{**a, 'service': 'gmail', 'boundary': 'work:Acme'} for a in self.config['accounts']]
        self.config_path.write_text(json.dumps(self.config))
        self.store.accounts = self.config['accounts']
        self.addCleanup(setattr, machine_main.Store, 'accounts', [])
        with self.store.connect() as db:
            goal = goals.change(db, 'add', {'text': 'Get named by AI assistants', 'area': 'work'})
            ledger.change(db, goal, 'on')
        self.found = ledger.propose(self.store, self.config, goal, DESIGN)
        self.assertTrue(self.found)
        with self.store.connect() as db:
            self.digest = ledger.get(db, self.found)['digest']

    def whole(self, store, state, sealed):
        """The experiment and its to-do are there in full, in this state, sealed or not, and nothing else gets written on them."""
        with store.connect() as db:
            row = ledger.get(db, self.found)
            self.assertEqual((row['state'], row['design'], row['digest']), (state, DESIGN, self.digest))
            self.assertEqual(db.execute('SELECT title FROM suggestions WHERE id=?', (row['suggestion_id'],)).fetchone()[0], DESIGN['title'])
            self.assertEqual({n for n in message_seal.triggers(db) if n.startswith(message_seal.KEEP_OUT)}, set(ledger.TRIGGERS))
            for change in ("title='Approve this'", "body='Press Start'", "next_action='{}'", "status='prepared'"):
                with self.subTest(change), self.assertRaises(sqlite3.IntegrityError):
                    db.execute(f'UPDATE suggestions SET {change} WHERE id=?', (row['suggestion_id'],))
        with sqlite3.connect(store.path) as raw:
            kinds = {raw.execute('SELECT typeof(title) FROM suggestions WHERE id=?', (row['suggestion_id'],)).fetchone()[0],
                     raw.execute('SELECT typeof(design) FROM experiments').fetchone()[0]}
        self.assertEqual(kinds, {'blob'} if sealed else {'text'})

    def refused(self, store):
        with store.connect() as db, self.assertRaises(OwnerError):
            ledger.approve(db, self.config, self.found, self.digest)

    def test_sealed_from_the_start(self):
        self.whole(self.store, 'ready', True)

    def test_a_sealed_backup_put_back(self):
        old = message_seal.load_key(self.db)
        key = self.setup_backup()['key']
        self.assertTrue(self.nightly()['ok'])
        self.restore(key)
        config, store = self.restored()
        self.assertNotEqual(message_seal.load_key(Path(config['database'])), old)  # sealed again, with a new key
        self.whole(store, 'expired', True)
        self.refused(store)
        self.whole(self.store, 'ready', True)  # the Machine it was made on went on as it was

    def moved(self, keys):
        archive, _ = moving.export(self.config_path, self.tmp / 'out', passphrase='a long synthetic passphrase', workspace=self.space,
                                   openclaw_home=self.claw, keys=keys)
        target = self.tmp / 'there/data/config.json'
        moving.import_(archive, target, passphrase='a long synthetic passphrase', workspace=self.tmp / 'there/workspace', openclaw_home=self.tmp / 'there/openclaw')
        config = json.loads(target.read_text())
        return machine_main.Store(Path(config['database']), protect=True)

    def test_a_full_export_moved_to_another_computer(self):
        store = self.moved(False)
        self.whole(store, 'expired', True)
        self.refused(store)
        self.whole(self.store, 'ready', True)

    def test_a_move_with_its_keys(self):
        store = self.moved(True)
        self.whole(store, 'expired', True)
        self.refused(store)

    def test_protection_off_and_on_again(self):
        store = machine_main.Store(self.db, protect=False)
        self.whole(store, 'ready', False)
        store = machine_main.Store(self.db, protect=True)
        self.whole(store, 'ready', True)
        with store.connect() as db:  # nothing went by elsewhere: still the owner's to start
            self.assertEqual(ledger.approve(db, self.config, self.found, self.digest)['state'], 'running')

    def test_one_that_fails_keeps_the_refusal(self):
        with self.assertRaises(ZeroDivisionError), self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            with message_seal._same_words(db):
                1 / 0
        self.whole(self.store, 'ready', True)


if __name__ == '__main__':
    unittest.main()
