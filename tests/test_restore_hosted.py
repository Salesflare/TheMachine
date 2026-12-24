"""A hosted Machine's restore honors the journal (backup.hosted_journal, backup.apply_hosted): the server's agent puts
the newest nightly snapshot back in place, then the app applies the newest journal sent after it, as a self-hosted
restore does. What was deleted or taken back after the snapshot stays gone, and a journal it can't trust stops it
unless the restore is restricted. Made-up data only, in a temporary folder (test_backup's Machine)."""
import json
import shutil

from machine.backup import core as backup
from machine import main as machine_main
from test_backup import LEE, NOW, Machine

MADE_AT = NOW.isoformat(timespec='seconds')


class Hosted(Machine):
    def setUp(self):
        super().setUp()
        self.snapshot = self.tmp / 'snapshot'
        shutil.copytree(self.data, self.snapshot)  # the night's snapshot of the home folder, as the agent makes it
        self.after_the_snapshot()  # Lee deleted permanently, a mail deleted at its source, a connection removed
        self.place = self.tmp / 'journal'
        self.sent = backup.hosted_journal(self.config_path, self.place, now=NOW.replace(minute=5))

    def put_back(self, later, **extra):
        """The server lost: the agent restores the newest nightly snapshot in place, then the app applies the newest
        journal in the repository."""
        shutil.rmtree(self.data)
        shutil.copytree(self.snapshot, self.data)
        return backup.apply_hosted(self.config_path, later, MADE_AT, workspace=self.space, **extra)

    def journal(self, change=None):
        found = json.loads((self.place / 'journal.json').read_text())
        if change:
            change(found)
        return json.dumps(found)

    def held(self):
        config = json.loads(self.config_path.read_text())
        store = machine_main.Store(self.db, protect=True)
        with store.connect() as db:
            return {'lee': db.execute('SELECT 1 FROM graph_nodes WHERE id=?', (LEE,)).fetchone() is not None,
                    'm1': db.execute("SELECT 1 FROM events WHERE source_id='m1'").fetchone() is not None,
                    'm2': db.execute("SELECT deleted FROM events WHERE source_id='m2'").fetchone()[0] == 0,
                    'fact': db.execute('SELECT removed_at FROM facts WHERE id=?', (self.fact,)).fetchone()[0] is None,
                    'ai': db.execute("SELECT 1 FROM ai_connections WHERE id=? AND level!='off'", (self.ai,)).fetchone() is not None,
                    'spare': any(a.get('id') == 'spare' for a in config['accounts'])}

    def test_what_went_after_the_snapshot_stays_gone(self):
        self.assertEqual(len(self.sent['digest']), 64)
        done = self.put_back(self.journal())
        self.assertEqual(self.held(), dict.fromkeys(('lee', 'm1', 'm2', 'fact', 'ai', 'spare'), False))
        self.assertEqual((done['applied']['people'], done['applied']['facts'], done['applied']['events']), (1, 1, 1))
        self.assertEqual(done['applied']['connections'], 1)
        self.assertGreaterEqual(done['applied']['revoked'], 1)
        self.assertEqual((done['restricted'], done['why']), (0, None))

    def test_an_unchanged_journal_is_not_written_again(self):
        (self.place / 'journal.json').unlink()
        self.assertEqual(backup.hosted_journal(self.config_path, self.place, self.sent['digest'], now=NOW.replace(minute=9)), {})
        self.assertFalse((self.place / 'journal.json').exists())
        self.assertEqual(set(backup.hosted_journal(self.config_path, self.place, 'an older digest')), {'digest', 'at'})
        self.assertTrue((self.place / 'journal.json').exists())

    def test_without_a_journal_the_snapshot_comes_back_as_it_was(self):
        done = self.put_back(None)  # nothing sent since the snapshot: an older agent, or nothing changed
        self.assertEqual(self.held(), dict.fromkeys(('lee', 'm1', 'm2', 'fact', 'ai', 'spare'), True))
        self.assertEqual((done['journal_at'], done['restricted']), (None, 0))

    def test_a_journal_it_cant_trust_stops_before_anything_is_applied(self):
        for later, why in ((self.journal()[:60], 'could not be read'), (self.journal(lambda j: j.pop('grants')), 'incomplete'),
                           (self.journal(lambda j: j.update(format=backup.FORMAT + 1)), 'newer version'),
                           (self.journal(lambda j: j.update(at='')), 'incomplete|older than the snapshot')):
            with self.subTest(why), self.assertRaisesRegex(backup.JournalError, why):
                self.put_back(later)
            self.assertEqual(self.held(), dict.fromkeys(('lee', 'm1', 'm2', 'fact', 'ai', 'spare'), True))

    def test_a_journal_from_before_the_snapshot_changes_nothing(self):
        old = lambda j: j.update(at='2026-10-15T12:00:00+00:00')  # nothing changed since
        for later in (self.journal(old), self.journal(lambda j: (old(j), j.pop('grants')))):  # an incomplete one too
            done = self.put_back(later)
            self.assertEqual(self.held(), dict.fromkeys(('lee', 'm1', 'm2', 'fact', 'ai', 'spare'), True))
            self.assertEqual((done['journal_at'], done['why'], done['restricted']), (None, None, 0))

    def test_another_machines_journal_stops(self):
        shutil.rmtree(self.snapshot)
        shutil.copytree(self.data, self.snapshot)  # a snapshot made after this Machine's first deletion holds its key
        with self.assertRaisesRegex(backup.JournalError, 'another Machine'):
            self.put_back(self.journal(lambda j: j.update(salt='ab' * 32)))

    def test_a_restricted_restore_applies_what_can_be_trusted(self):
        done = self.put_back(self.journal(lambda j: j.pop('grants')), restricted=True)
        held = self.held()
        self.assertEqual((held['lee'], held['m2'], held['fact'], held['ai']), (False, False, False, False))
        self.assertEqual(done['why'], 'it is incomplete')
        self.assertTrue(done['restricted'])

    def test_the_journal_holds_no_content_and_lists_only_keyed(self):
        text = self.journal()
        for plain in ('Quillorbit', 'lee@globex.example', 'spare@acme.example', 'Robin Example', 'Prefers calls'):
            self.assertNotIn(plain, text)
        self.assertEqual(oct((self.place / 'journal.json').stat().st_mode & 0o777), '0o600')
