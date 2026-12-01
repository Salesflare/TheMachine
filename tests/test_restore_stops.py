"""A restore stops safely (backup.restore): deleted data and revoked access never come back. A journal that is
incomplete, older than the snapshot, another Machine's or made with a key this snapshot doesn't have stops the restore
before anything is put in place, with the reason; one that fails half way takes back everything it had put in place.
What a journal names that the snapshot doesn't hold is skipped. Made-up data only, in a temporary folder (test_backup's
Machine)."""
import json
import unittest
from unittest import mock

import backup
from machine.app import graph_actions
from test_backup import LEE, NOW, Machine


class Stops(Machine):
    def setUp(self):
        super().setUp()
        self.key = self.setup_backup()['key']
        self.assertTrue(self.nightly()['ok'])
        self.after_the_snapshot()  # Lee deleted permanently, a mail deleted at its source, a connection removed
        self.assertTrue(backup.push_journal(self.config_path, NOW.replace(minute=5))['ok'])
        self.new = self.tmp / 'new'

    def sent(self, change):
        paths = [p for p in (self.repo / 'snaps').rglob('journal.json') if p.parent.name == 'journal']
        self.assertTrue(paths)
        for path in paths:
            found = json.loads(path.read_text())
            change(found)
            path.write_text(json.dumps(found))

    def assert_stopped(self, why):
        with self.assertRaisesRegex(backup.JournalError, why):
            self.restore(self.key)
        self.assertFalse(self.new_config.exists())  # nothing put in place
        self.assertFalse(self.new.exists() and any(p.is_file() for p in self.new.rglob('*')))

    def assert_lee_gone(self):
        _, store = self.restored()
        with store.connect() as db:
            self.assertIsNone(db.execute('SELECT 1 FROM graph_nodes WHERE id=?', (LEE,)).fetchone())
            self.assertIsNone(db.execute("SELECT 1 FROM events WHERE source_id='m1'").fetchone())

    def test_a_journal_without_its_key_for_what_was_deleted_stops(self):
        self.sent(lambda j: j.pop('salt'))
        self.assert_stopped('incomplete')

    def test_a_journal_missing_a_list_stops(self):
        self.sent(lambda j: j.pop('grants'))
        self.assert_stopped('incomplete')

    def test_a_cut_off_journal_stops(self):
        for path in [p for p in (self.repo / 'snaps').rglob('journal.json') if p.parent.name == 'journal']:
            path.write_text(path.read_text()[:60])
        self.assert_stopped('could not be read')

    def test_another_machines_journal_stops(self):
        self.assertTrue(self.nightly()['ok'])  # a snapshot made after this Machine's first deletion holds its key
        for path in (self.repo / 'snaps').rglob('journal.json'):
            path.write_text(json.dumps({**json.loads(path.read_text()), 'salt': 'ab' * 32}))
        self.assert_stopped('another Machine')

    def test_lists_made_with_another_key_stop(self):
        self.sent(lambda j: j['lists'].update(check='0' * 32))
        self.assert_stopped('another message key')

    def test_a_journal_older_than_its_snapshot_stops(self):
        for path in (self.repo / 'snaps').rglob('journal.json'):
            path.write_text(json.dumps({**json.loads(path.read_text()), 'at': '2025-01-01T00:00:00+00:00'}))
        self.assert_stopped('older than the snapshot')

    def test_the_owner_can_still_choose_a_restricted_restore(self):
        self.sent(lambda j: j.pop('salt'))
        done = self.restore(self.key, restricted=True)
        self.assertTrue(done['restricted'])
        self.assertEqual(done['applied']['people'], 0)

    def test_what_the_snapshot_does_not_hold_is_skipped(self):
        extra = {'target_kind': 'ai_connection', 'target_id': 'ai_gone', 'setting': 'level', 'change': 'changed', 'now': 'off', 'at': '', 'until': None}
        self.sent(lambda j: (j['facts'].append(99999), j['events'].append('f' * 64), j['grants'].append(extra)))
        done = self.restore(self.key)
        self.assertEqual((done['applied']['people'], done['applied']['facts'], done['applied']['events']), (1, 1, 1))
        self.assertEqual(done['restricted'], [])
        self.assert_lee_gone()

    def test_a_restore_that_fails_half_way_takes_back_all_it_put_in_place(self):
        with mock.patch.object(graph_actions, 'delete_person_everywhere', side_effect=OSError('disk full')):
            with self.assertRaisesRegex(backup.BackupError, 'taken out again'):
                self.restore(self.key)
        self.assertFalse(self.new_config.exists())
        self.assertFalse((self.new / 'workspace' / 'memory' / 'people.md').exists())  # Lee's line never stays behind
        self.assertEqual([p.name for p in (self.new / 'data').rglob('*') if p.is_file()] if (self.new / 'data').exists() else [], [])
        self.assertFalse(backup.folder(self.new / 'data' / 'events.sqlite').exists())
        done = self.restore(self.key)  # the next try starts clean and applies everything
        self.assertEqual(done['applied']['people'], 1)
        self.assert_lee_gone()


if __name__ == '__main__':
    unittest.main()
