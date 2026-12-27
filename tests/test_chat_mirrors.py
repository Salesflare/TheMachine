"""Chat mirrors on the move (machine/export/chat_mirrors.py): after an export with keys or a backup's restore onto a fresh install, a
Telegram and a Signal store read back with the new Machine's own key (their sealed values and the Telegram session),
and a Signal store in the workspace goes through the SQLite copy with what its WAL still holds. Made-up data only, in
a temporary folder (test_backup's Machine)."""
import contextlib
import json
import re
import shutil
import sqlite3
import sys
import unittest
from pathlib import Path
from unittest import mock

from machine.export import chat_mirrors
from machine import message_seal
from machine.export import moving
from machine.chat_stores import signal_store as ss
from machine.chat_stores import telegram_store as ts

from test_backup import HAS_OPENSSL, NOW, Machine

AT = NOW.isoformat()
PASSPHRASE = 'a synthetic passphrase for tests'
REACTIONS = [['🎉', 2, True]]


@unittest.skipUnless(HAS_OPENSSL, 'openssl not installed')
class Mirrors(Machine):
    def setUp(self):
        super().setUp()
        self.tg, self.sig = self.data / 'tg', self.space / 'signal'  # a Signal store in the workspace
        self.config['accounts'] += [{'id': 'tg', 'service': 'telegram', 'store': str(self.tg)},
                                    {'id': 'sig', 'service': 'signal', 'store': str(self.sig)}]
        self.config_path.write_text(json.dumps(self.config))
        seal = ts.sealer(self.tg, self.db)
        with contextlib.closing(ts.connect(self.tg)) as tg, tg:
            tg.execute("INSERT INTO chats(id,kind,name,updated_at) VALUES('71','user',?,?)", (seal.seal('Ivy North'), AT))
            tg.execute("INSERT INTO outbox(id,op,chat_id,text,created_at) VALUES('a1','send','71',?,?)", (seal.seal('See you at ten'), AT))
            tg.execute("INSERT INTO messages(chat_id,msg_id,from_me,occurred_at,reactions) VALUES('71',1,0,?,?)",
                       (AT, seal.seal(json.dumps(REACTIONS))))
        ts.save_session(self.tg, seal, 'a synthetic session string')
        sealed = ss.sealer(self.sig, self.db)
        with contextlib.closing(ss.connect(self.sig)) as db, db:
            db.execute("INSERT INTO signal_chats(id,kind,name,updated_at) VALUES('c1','person',?,?)", (sealed.seal('Kai Moss'), AT))
        self.old_key = message_seal.load_key(self.db)

    def hold_open(self):
        """The Signal mirror still running: its newest chat only in the WAL, never checkpointed."""
        db = ss.connect(self.sig)
        self.addCleanup(db.close)
        db.execute('PRAGMA wal_autocheckpoint=0')
        with db:
            db.execute("INSERT INTO signal_chats(id,kind,name,updated_at) VALUES('c2','person',?,?)",
                       (ss.sealer(self.sig, self.db).seal('Lou Park'), AT))
        self.assertGreater((self.sig / (ss.DB_NAME + '-wal')).stat().st_size, 0)

    def read_back(self, config):
        """(Telegram chat names, its session, Signal chat names) as the new Machine's own key opens them."""
        database = Path(config['database'])
        key = message_seal.load_key(database)
        self.assertTrue(key)
        self.assertNotEqual(key, self.old_key)  # a key of its own, never the old Machine's
        stores = {a['id']: Path(a['store']) for a in config['accounts'] if a.get('store')}
        seal = ts.sealer(stores['tg'], database, create=False)
        with contextlib.closing(ts.connect(stores['tg'])) as tg:
            names = [seal.open(bytes(r[0])) for r in tg.execute('SELECT name FROM chats ORDER BY id')]
            reactions, = tg.execute('SELECT reactions FROM messages').fetchone()
            self.assertEqual(json.loads(seal.open(reactions)), REACTIONS)
        session = ts.load_session(stores['tg'], seal)
        sealed = ss.sealer(stores['sig'], database, create=False)
        with contextlib.closing(ss.connect(stores['sig'])) as db:
            people = [sealed.open(bytes(r[0])) for r in db.execute('SELECT name FROM signal_chats ORDER BY id')]
        return names, session, people

    def export_with_keys(self):
        archive, _ = moving.export(self.config_path, self.tmp / 'out', passphrase=PASSPHRASE, keys=True, workspace=self.space,
                                   openclaw_home=self.claw, source='local')
        return archive

    def import_(self, archive):
        new = self.tmp / 'new'
        return moving.import_(archive, new / 'data/config.json', passphrase=PASSPHRASE, workspace=new / 'workspace',
                              openclaw_home=new / 'openclaw')

    def test_each_mirror_is_sealed_and_held_before_it_is_put_in_place(self):
        archive, new, seen = self.export_with_keys(), self.tmp / 'new', {}
        copy = moving._atomic_copy

        def watch(source, target, mode=0o600):
            if source.name == ts.DB_NAME:  # what is about to go live: already this Machine's, its send held
                seal = message_seal.Sealer(ts.derive(message_seal.load_key(new / 'data/events.sqlite')))
                with contextlib.closing(sqlite3.connect(source)) as db:
                    seen['name'] = seal.open(bytes(db.execute('SELECT name FROM chats').fetchone()[0]))
                    seen['send'] = db.execute('SELECT status FROM outbox').fetchone()[0]
            return copy(source, target, mode)
        with mock.patch.object(moving, '_atomic_copy', watch):
            done = self.import_(archive)
        self.assertEqual(seen, {'name': 'Ivy North', 'send': 'held'})
        self.assertEqual(done['held'].get('telegram'), 1)

    def test_an_import_that_fails_half_way_takes_back_what_it_put_in_place(self):
        archive, new = self.export_with_keys(), self.tmp / 'new'
        (new / 'data').mkdir(parents=True)
        (new / 'data/notes.md').write_text('mine\n')
        with mock.patch.object(moving, '_place', side_effect=OSError('disk full')), self.assertRaises(OSError):
            self.import_(archive)
        self.assertEqual((new / 'data/notes.md').read_text(), 'mine\n')
        self.assertFalse((new / 'data' / message_seal.KEY_NAME).exists())  # the key made for it went with the rest
        self.assertFalse((new / 'data/tg').exists())
        self.assertFalse((new / 'data/config.json').exists())
        self.assertFalse((new / 'workspace').exists())

    def test_with_protection_on_an_import_without_the_message_key_stops_and_changes_nothing(self):
        archive, new = self.export_with_keys(), self.tmp / 'new'
        with mock.patch.object(message_seal, 'load_key', side_effect=message_seal.SealError('the keyring is locked')), \
                self.assertRaisesRegex(moving.MoveError, 'message key'):
            self.import_(archive)
        self.assertFalse((new / 'data/tg').exists())
        self.assertFalse((new / 'data/config.json').exists())
        self.assertFalse((new / 'workspace').exists())

    def test_an_import_keeps_no_move_key_on_the_disk_while_it_unpacks(self):
        archive, seen = self.export_with_keys(), {}
        settle = chat_mirrors.settle_tree

        def look(tree, found, destination):  # the moment the move's keys are in use: what is on the disk then
            keys = [k.encode() for folder in found.values() for k in folder.values()]
            files = [p for p in Path(tree).parent.rglob('*') if p.is_file()]
            seen['keys'] = len(keys)
            seen['on disk'] = [p.name for p in files if any(k in p.read_bytes() for k in keys)]
            seen['names'] = {p.name for p in files} & {'manifest.json', moving.DECRYPTED_NAME, 'export.tar.gz'}
            return settle(tree, found, destination)
        with mock.patch.object(chat_mirrors, 'settle_tree', look):
            self.import_(archive)
        self.assertEqual(seen, {'keys': 2, 'on disk': [], 'names': set()})

    def test_an_import_onto_a_signal_store_already_in_the_workspace_stops_and_changes_nothing(self):
        archive, new = self.export_with_keys(), self.tmp / 'new'
        mine = new / 'workspace/signal'
        with contextlib.closing(ss.connect(mine)) as db, db:
            db.execute("INSERT INTO signal_chats(id,kind,name,updated_at) VALUES('c9','person','Max Rowe',?)", (AT,))
        before = sorted(p.name for p in mine.iterdir())
        with self.assertRaisesRegex(moving.MoveError, 'already has its own Signal chats store'):
            self.import_(archive)
        self.assertEqual(sorted(p.name for p in mine.iterdir()), before)
        self.assertFalse((new / 'data/config.json').exists())
        self.assertFalse((new / 'data/message-content.key').exists())  # stopped before it made a key too

    def test_a_take_back_whose_copy_fails_leaves_the_folder_and_its_copy_as_they_are(self):
        data, before = self.tmp / 'live', self.tmp / 'before'
        for folder, text in ((data, 'half imported\n'), (before, 'mine\n')):
            folder.mkdir()
            (folder / 'notes.md').write_text(text)
        with mock.patch.object(moving.shutil, 'copytree', side_effect=OSError('disk full')), self.assertRaises(OSError):
            moving.take_back(data, before, {})
        self.assertEqual(((data / 'notes.md').read_text(), (before / 'notes.md').read_text()), ('half imported\n', 'mine\n'))
        moving.take_back(data, before, {})
        self.assertEqual(sorted(p.name for p in self.tmp.iterdir() if p.name.startswith(('live', '.live'))), ['live'])
        self.assertEqual((data / 'notes.md').read_text(), 'mine\n')

    def test_an_import_that_cannot_take_back_keeps_what_was_there_before(self):
        archive, new = self.export_with_keys(), self.tmp / 'new'
        (new / 'data').mkdir(parents=True)
        (new / 'data/notes.md').write_text('mine\n')
        with mock.patch.object(moving, '_place', side_effect=OSError('disk full')), \
                mock.patch.object(moving, 'take_back', side_effect=OSError('disk gone')), \
                self.assertRaisesRegex(moving.MoveError, 'What was there before is kept in (.+): put it back') as stopped:
            self.import_(archive)
        kept = Path(re.search('kept in (.+): put it back', str(stopped.exception)).group(1))
        self.assertEqual((kept / 'before/notes.md').read_text(), 'mine\n')

    def test_a_staged_upload_keeps_no_move_key_on_the_disk(self):
        archive, new, keys = self.export_with_keys(), self.tmp / 'new', []
        settle = chat_mirrors.settle_tree

        def keep(tree, found, destination):
            keys.extend(k for folder in found.values() for k in folder.values())
            return settle(tree, found, destination)
        config_path = new / 'data/config.json'
        with mock.patch.object(chat_mirrors, 'settle_tree', keep):
            moving.stage(archive, config_path, PASSPHRASE)
        self.assertTrue(keys)
        self.assertFalse((new / 'data' / message_seal.KEY_NAME).exists())  # made for the upload, live only once it is applied
        staged = moving._staged_dir(config_path)
        self.assertNotIn('mirror_keys', json.loads((staged / 'export/manifest.json').read_text()))
        for path in (p for p in staged.rglob('*') if p.is_file()):
            self.assertFalse(any(k.encode() in path.read_bytes() for k in keys), path)
        moving.apply_staged(config_path, workspace=new / 'workspace', openclaw_home=new / 'openclaw')
        config = json.loads(config_path.read_text())
        self.assertEqual(self.read_back(config), (['Ivy North'], 'a synthetic session string', ['Kai Moss']))

    def test_a_discarded_upload_leaves_no_key_behind(self):
        archive, config_path = self.export_with_keys(), self.tmp / 'new/data/config.json'
        moving.stage(archive, config_path, PASSPHRASE)
        moving.discard_staged(config_path)
        self.assertFalse((config_path.parent / message_seal.KEY_NAME).exists())

    def test_an_upload_applied_after_this_machines_key_changed_stops_and_changes_nothing(self):
        archive, new = self.export_with_keys(), self.tmp / 'new'
        config_path = new / 'data/config.json'
        moving.stage(archive, config_path, PASSPHRASE)
        message_seal.load_key(new / 'data/events.sqlite', create=True)  # a start in between made a key of its own
        with self.assertRaisesRegex(moving.MoveError, 'changed after the export was uploaded'):
            moving.apply_staged(config_path, workspace=new / 'workspace', openclaw_home=new / 'openclaw')
        self.assertFalse((new / 'data/tg').exists())
        self.assertFalse(config_path.exists())

    def test_a_workspace_inside_the_data_folder_points_the_account_at_where_its_store_went(self):
        inside = self.data / 'ws'
        inside.mkdir()
        shutil.move(self.sig, inside / 'signal')
        self.config['accounts'] = [a if a['id'] != 'sig' else {**a, 'store': str(inside / 'signal')} for a in self.config['accounts']]
        self.config_path.write_text(json.dumps(self.config))
        archive, _ = moving.export(self.config_path, self.tmp / 'out', passphrase=PASSPHRASE, keys=True, workspace=inside,
                                   openclaw_home=self.claw, source='local')
        new = self.tmp / 'new'
        self.import_(archive)
        config = json.loads((new / 'data/config.json').read_text())
        [store] = [a['store'] for a in config['accounts'] if a['id'] == 'sig']
        self.assertEqual(Path(store), new / 'workspace/signal')
        self.assertTrue((new / 'workspace/signal' / ss.DB_NAME).is_file())
        self.assertEqual(self.read_back(config), (['Ivy North'], 'a synthetic session string', ['Kai Moss']))

    def test_an_older_machine_refuses_an_export_with_mirror_keys(self):
        archive = self.export_with_keys()
        with mock.patch.object(moving, 'FORMAT', 2), self.assertRaisesRegex(moving.MoveError, 'newer than this install'):
            self.import_(archive)

    def test_an_older_export_imports_everything_but_the_chats_it_cannot_open(self):
        with mock.patch.object(moving, '_mirror_sealer', return_value=None):  # as before mirror_keys: sealed as they were
            archive = self.export_with_keys()
        new = self.tmp / 'new'
        done = self.import_(archive)
        self.assertEqual([n.split(':')[0] for n in done['notes'] if 'were left out' in n],
                         ['the chats from Telegram were left out', 'the chats from Signal were left out'])
        self.assertFalse((new / 'data/tg' / ts.DB_NAME).exists() or (new / 'data/tg' / ts.SESSION_NAME).exists())
        self.assertFalse((new / 'workspace/signal' / ss.DB_NAME).exists())
        self.assertTrue((new / 'data/events.sqlite').is_file() and (new / 'workspace/USER.md').is_file())

    def test_a_restore_keeps_the_backups_mirror_keys_off_the_disk(self):
        key = self.setup_backup()['key']
        self.assertTrue(self.nightly()['ok'])
        apply, seen = moving.apply_staged, {}

        def check(config_path, **kw):
            staged, keys = moving._staged_dir(config_path), kw.get('mirror_keys') or {}
            seen['keys'] = [k for folder in keys.values() for k in folder.values()]
            seen['in manifest'] = 'mirror_keys' in json.loads((staged / 'export/manifest.json').read_text())
            seen['on disk'] = [str(p) for p in staged.rglob('*') if p.is_file() and any(k.encode() in p.read_bytes() for k in seen['keys'])]
            return apply(config_path, **kw)
        with mock.patch.object(moving, 'apply_staged', check):
            self.restore(key)
        self.assertEqual((len(seen['keys']), seen['in manifest'], seen['on disk']), (2, False, []))
        config, _ = self.restored()
        self.assertEqual(self.read_back(config), (['Ivy North'], 'a synthetic session string', ['Kai Moss']))

    def test_an_export_with_keys_reads_back_on_a_fresh_install(self):
        self.hold_open()
        out = self.tmp / 'out'
        archive, manifest = moving.export(self.config_path, out, passphrase=PASSPHRASE, keys=True, workspace=self.space,
                                          openclaw_home=self.claw, source='local')
        self.assertNotIn('mirror_keys', manifest)  # the move's keys stay inside the encrypted archive
        new = self.tmp / 'new'
        moving.import_(archive, new / 'data/config.json', passphrase=PASSPHRASE, workspace=new / 'workspace',
                       openclaw_home=new / 'openclaw')
        config = json.loads((new / 'data/config.json').read_text())
        self.assertEqual(self.read_back(config), (['Ivy North'], 'a synthetic session string', ['Kai Moss', 'Lou Park']))

    def test_a_backup_and_an_export_open_a_live_database_only_through_sqlite(self):
        """Linux drops every lock a program has on a file as soon as it closes that file once: another program closing the
        database then deletes the -wal this one still writes to, and those writes are gone without an error."""
        self.hold_open()
        database = Path(json.loads(self.config_path.read_text())['database'])
        live = {str(path) + end for path in (database.resolve(), (self.sig / ss.DB_NAME).resolve()) for end in ('', '-wal', '-shm')}
        opened, watching = [], [True]

        def hook(event, args):  # never sees what SQLite itself opens; can't be taken off, so it is told when to stop
            if watching and event == 'open' and isinstance(args[0], (str, Path)) and str(Path(args[0]).resolve()) in live:
                opened.append(str(args[0]))
        sys.addaudithook(hook)
        self.addCleanup(watching.clear)
        with open(database, 'rb'):
            self.assertEqual(len(opened), 1)  # the hook works
        opened.clear()
        self.setup_backup()
        self.assertTrue(self.nightly()['ok'])
        moving.export(self.config_path, self.tmp / 'out', workspace=self.space, openclaw_home=self.claw)
        chat_mirrors.is_mirror_db(database)
        self.assertEqual(opened, [])

    def test_a_restore_onto_a_fresh_install_reads_back(self):
        self.hold_open()
        key = self.setup_backup()['key']
        self.assertTrue(self.nightly()['ok'])
        self.restore(key)
        config, _ = self.restored()
        self.assertEqual(self.read_back(config), (['Ivy North'], 'a synthetic session string', ['Kai Moss', 'Lou Park']))

    def test_a_signal_store_in_the_workspace_is_a_mirror_copied_through_sqlite(self):
        kinds = {path.resolve(): kind for kind, path, _ in moving.plan(self.config_path, self.space, self.claw)}
        self.assertEqual(kinds[(self.sig / ss.DB_NAME).resolve()], 'store-db')
        self.assertIs(chat_mirrors.store_of(self.sig / ss.DB_NAME), ss)
        copy = self.tmp / 'copy.sqlite'
        with contextlib.closing(sqlite3.connect(self.tmp / 'renamed.sqlite')) as other:  # by its tables, whatever its name
            with contextlib.closing(sqlite3.connect(self.sig / ss.DB_NAME)) as source:
                source.backup(other)
        self.assertIs(chat_mirrors.store_of(self.tmp / 'renamed.sqlite'), ss)
        chat_mirrors.scrubbed_copy(self.sig / ss.DB_NAME, copy)
        self.assertIsNone(chat_mirrors.store_of(self.tmp / 'nothing.sqlite'))


class SealedQueries(unittest.TestCase):
    def test_every_blob_column_of_a_store_is_carried_across(self):
        for module in chat_mirrors.STORES:
            with contextlib.closing(sqlite3.connect(':memory:')) as db:
                db.executescript(module.SCHEMA)
                blobs = {(table, column) for (table,) in db.execute("SELECT name FROM sqlite_master WHERE type='table'")
                         for column, kind in db.execute('SELECT name,type FROM pragma_table_info(?)', (table,)) if kind.upper() == 'BLOB'}
            covered = {re.match(r'UPDATE (\w+) SET (\w+)=\? WHERE rowid=\?$', write).groups() for _, write in module.SEALED_SQL}
            self.assertEqual(blobs, covered, module.__name__)


if __name__ == '__main__':
    unittest.main()
