"""The full export is the supported backup of a self-hosted Machine (Getting started, Later): it restores into
an empty folder and opens with its passphrase, and the messages, sealed at rest on both sides, read back the same.
Older copies of a database next to it (machine/export/inventory.py COPY_NAME, in every name form) are never exported
as live databases. Everything here is made up, in a temporary folder."""
import json
import os
from pathlib import Path
import shutil
import sqlite3
import tempfile
import unittest
from contextlib import closing
from unittest.mock import patch

import machine.main as machine_main
from machine import message_seal
from machine.export import moving
from machine.export import inventory

CANARY = 'Quillorbit'  # in every message's text; never readable in a sealed database or the archive
PASSPHRASE = 'a synthetic passphrase for tests'
HAS_OPENSSL = shutil.which('openssl') is not None


def event(i):
    return {'account_id': 'acct', 'source_id': f'gmail.message:{i}', 'kind': 'gmail.message',
            'occurred_at': f'2026-10-1{i}T09:00:00+00:00', 'title': f'{CANARY} subject {i}',
            'body': f'The {CANARY} contract is ready ({i}).', 'deleted': False,
            'metadata': {'thread_id': f't{i}', 'from': 'Pat <pat@example.com>', 'snippet': f'{CANARY} preview'}}


def files(path):
    return b''.join(p.read_bytes() for p in Path(path).parent.glob(Path(path).name + '*'))


def messages(store):
    return sorted((r['source_id'], r['title'], r['body']) for r in store.events(['acct'], limit=100))


def sqlite_file(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(path)) as db, db:
        db.execute('CREATE TABLE IF NOT EXISTS other(id)')
    return path


@unittest.skipUnless(HAS_OPENSSL, 'openssl not installed')
class Restore(unittest.TestCase):
    def setUp(self):
        patcher = patch.dict(os.environ)  # this test seals itself, also when the whole suite runs plain
        patcher.start()
        self.addCleanup(patcher.stop)
        os.environ.pop('MESSAGE_PROTECTION_TEST', None)
        connectors = patch.object(moving, 'own_connectors', return_value=[])
        connectors.start()
        self.addCleanup(connectors.stop)
        self.tmp = Path(tempfile.mkdtemp(prefix='export-restore-'))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        old = self.tmp / 'old'
        self.data = old / 'data'
        self.data.mkdir(parents=True)
        self.db = self.data / 'events.sqlite'
        store = machine_main.Store(self.db, protect=True)
        store.commit_page('acct', {'cursor': 1}, [event(i) for i in range(3)])
        self.before = messages(store)
        self.config = self.data / 'config.json'
        self.config.write_text(json.dumps({'database': str(self.db)}))
        self.space, self.claw = old / 'workspace', old / 'openclaw'
        self.space.mkdir()
        (self.space / 'USER.md').write_text('A synthetic owner\n')
        self.claw.mkdir()

    def export(self):
        archive, manifest = moving.export(self.config, self.tmp / 'out', passphrase=PASSPHRASE, keys=True,
                                          workspace=self.space, openclaw_home=self.claw, source='local')
        return archive, manifest

    def test_a_table_added_later_comes_along_whatever_its_name(self):
        odd = '"new ""notes"" {marks} {}; DROP TABLE events; --"'
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute(f'CREATE TABLE {odd}(note TEXT)')
            db.execute(f"INSERT INTO {odd} VALUES('kept')")
        archive, _ = self.export()
        new = self.tmp / 'new'
        moving.import_(archive, new / 'data/config.json', passphrase=PASSPHRASE, workspace=new / 'workspace', openclaw_home=new / 'openclaw')
        with closing(sqlite3.connect(new / 'data/events.sqlite')) as db:
            self.assertEqual(db.execute(f'SELECT note FROM {odd}').fetchall(), [('kept',)])

    def test_an_export_restores_into_an_empty_folder_and_reads_with_its_key(self):
        self.assertEqual(len(self.before), 3)
        self.assertNotIn(CANARY.encode(), files(self.db))  # sealed at rest before the export
        archive, _ = self.export()
        self.assertNotIn(CANARY.encode(), archive.read_bytes())
        new = self.tmp / 'new'
        config = new / 'data/config.json'
        with self.assertRaises(moving.MoveError):  # without its passphrase nothing opens and nothing is written
            moving.import_(archive, config, passphrase='not the passphrase at all', workspace=new / 'workspace',
                           openclaw_home=new / 'openclaw')
        self.assertFalse(config.exists())
        moving.import_(archive, config, passphrase=PASSPHRASE, workspace=new / 'workspace', openclaw_home=new / 'openclaw')
        restored = Path(json.loads(config.read_text())['database'])
        self.assertEqual(restored, new / 'data/events.sqlite')
        store = machine_main.Store(restored, protect=True)  # as the service opens it at its first start
        self.assertTrue(store.protected)
        self.assertEqual(messages(store), self.before)
        self.assertEqual(len(store.events(['acct'], query=CANARY.lower())), 3)  # the keyword index works again
        self.assertNotIn(CANARY.encode(), files(restored))  # sealed again, with this install's own key
        self.assertTrue(message_seal.key_path(restored).is_file())
        with closing(sqlite3.connect(restored)) as raw:
            self.assertEqual(raw.execute('SELECT DISTINCT typeof(title) FROM events').fetchall(), [('blob',)])
        self.assertEqual((new / 'workspace/USER.md').read_text(), 'A synthetic owner\n')

    def test_older_copies_in_every_name_form_are_not_exported_as_live_databases(self):
        copies = ['events.sqlite.bak-20261020', 'events.sqlite.before-merge', 'events.pre-fix-20261020T101010Z.sqlite3',
                  'events-before-port-20261116.sqlite', 'events-pre-fix-20261101.sqlite', 'events_before_x.sqlite',
                  'events.pre-fix.sqlite', 'backups-manual/before-port-x/events.sqlite', 'repair-backups/run/events.db']
        live = ['events-preview.sqlite', 'prepared.sqlite', 'telegram/home-telegram/telegram.sqlite']
        for name in copies + live:
            sqlite_file(self.data / name)
        for name in ('notes-before-trip.md', 'backups-manual/before-port-x/notes.md'):  # the owner's own files
            (self.data / name).write_text('mine\n')
        self.assertEqual([name for name, _ in inventory.databases(self.config)], ['events.sqlite', *sorted(live)])
        left_out = {}
        planned = {name for _, _, name in moving.plan(self.config, workspace=self.space, openclaw_home=self.claw, left_out=left_out)}
        for name in copies:
            self.assertNotIn(f'data/{name}', planned)
        for name in live + ['events.sqlite', 'notes-before-trip.md', 'backups-manual/before-port-x/notes.md']:
            self.assertIn(f'data/{name}', planned)
        self.assertGreater(left_out[moving.COPIES], 0)
        _, manifest = self.export()
        self.assertEqual(sorted({key.rsplit('/', 1)[0] for key in manifest['tables']}), sorted(['events.sqlite', *live]))

    def test_the_main_database_comes_whatever_its_name(self):
        main = self.data / 'events-before-move.sqlite'
        shutil.copyfile(self.db, main)
        self.config.write_text(json.dumps({'database': str(main)}))
        self.assertEqual(inventory.databases(self.config)[0][0], 'events-before-move.sqlite')
        self.assertIn('data/events-before-move.sqlite', {name for _, _, name in moving.plan(self.config, workspace=self.space, openclaw_home=self.claw)})


if __name__ == '__main__':
    unittest.main()
