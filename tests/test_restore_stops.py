"""A restore stops safely (backup.restore): deleted data and revoked access never come back. A journal that is
incomplete, older than the snapshot, another Machine's or has lists no key it has opens stops the restore before
anything is put in place, with the reason; a journal sent after an earlier restore carries the key its lists need. One
that fails or is stopped half way takes back everything it had put in place; an install a crash left half restored is
refused, not deleted. What a journal names that the snapshot doesn't hold is skipped. Made-up data only, in a
temporary folder (test_backup's Machine)."""
import base64
import contextlib
import json
import shutil
import sys
import unittest
from pathlib import Path
from unittest import mock

import assistant
from machine.backup import core as backup
from machine import message_seal
from machine.chat_stores import signal_store
from machine.export import moving
import onboarding
import portable
from machine.app import graph_actions
from machine.export import home as home_export
from machine.store import schema_version
from seams import patch_everywhere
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

    def test_lists_no_key_opens_stop(self):
        self.sent(lambda j: j['lists'].update(check='0' * 32))
        self.assert_stopped("connections removed since can't be opened")
        done = self.restore(self.key, restricted=True)
        self.assertTrue(done['restricted'])
        self.assertEqual((done['applied']['people'], done['applied']['facts'], done['applied']['events']), (1, 1, 1))

    def test_a_journal_sent_after_an_earlier_restore(self):
        self.restore(self.key)  # the restored install has a message key of its own, which keys its journals' lists
        config = json.loads(self.new_config.read_text())
        config['accounts'] = []  # Work removed there, and an exclusion added; a journal goes out, no nightly
        config['excluded_email_subjects'] = ['^Out of office']
        onboarding.save(self.new_config, config)
        self.assertTrue(backup.push_journal(self.new_config, NOW.replace(minute=9))['ok'])
        third = self.tmp / 'third'
        done = backup.restore(self.key, self.repo, third / 'data/config.json', workspace=third / 'workspace',
                              openclaw_home=third / 'openclaw', now=NOW)
        config = json.loads((third / 'data/config.json').read_text())
        self.assertEqual(config['accounts'], [])
        self.assertIn('^Out of office', config['excluded_email_subjects'])
        self.assertEqual((done['restricted'], done['applied']['not_applied']), ([], []))

    def test_a_plain_key_planted_next_to_a_journal_stops(self):
        self.restore(self.key)
        config = json.loads(self.new_config.read_text())
        config['accounts'] = []
        onboarding.save(self.new_config, config)
        self.assertTrue(backup.push_journal(self.new_config, NOW.replace(minute=9))['ok'])
        # what a repository writer could do: the install's key (here the real one) in plain, with the public id
        plain = base64.b64encode(message_seal.load_key(Path(config['database']))).decode()
        for path in (self.repo / 'snaps').rglob(message_seal.RECOVERY_NAME):
            if path.parent.name == 'journal':
                path.write_text(json.dumps({**json.loads(path.read_text()), 'sealed': plain}))
        third = self.tmp / 'third'
        with self.assertRaisesRegex(backup.JournalError, "can't be opened"):
            backup.restore(self.key, self.repo, third / 'data/config.json', workspace=third / 'workspace',
                           openclaw_home=third / 'openclaw', now=NOW)

    def test_a_journal_an_older_version_sent_after_a_restore_says_so(self):
        self.restore(self.key)
        self.assertTrue(backup.push_journal(self.new_config, NOW.replace(minute=9))['ok'])
        for path in (self.repo / 'snaps').rglob(message_seal.RECOVERY_NAME):
            if path.parent.name == 'journal':
                path.unlink()
        third = self.tmp / 'third'
        with self.assertRaisesRegex(backup.JournalError, 'older version'):
            backup.restore(self.key, self.repo, third / 'data/config.json', workspace=third / 'workspace',
                           openclaw_home=third / 'openclaw', now=NOW)

    def test_a_malformed_entry_makes_the_journal_incomplete(self):
        self.sent(lambda j: j['facts'].append({'id': 1}))
        self.assert_stopped('incomplete')

    def test_a_snapshot_from_before_an_earlier_restore(self):
        first = self.repository().snapshots('nightly')[0]['id']
        self.restore(self.key)  # the restored install has a message key of its own, which keys its journals' lists
        self.assertTrue(backup.nightly(self.new_config, NOW, workspace=self.new / 'workspace', openclaw_home=self.new / 'openclaw')['ok'])
        third = self.tmp / 'third'
        done = backup.restore(self.key, self.repo, third / 'data/config.json', snapshot=first[:8], workspace=third / 'workspace',
                              openclaw_home=third / 'openclaw', now=NOW)
        self.assertEqual((done['applied']['people'], done['applied']['facts'], done['applied']['events']), (1, 1, 1))
        self.assertGreaterEqual(done['applied']['revoked'], 1)
        self.assertEqual(done['restricted'], [])
        self.assertNotIn('connections', done['applied']['not_applied'])  # the newest snapshot's key opens its lists
        self.new_config = third / 'data/config.json'
        self.assert_lee_gone()

    def repository(self):
        return backup.Restic(str(self.repo), backup.folder(self.db) / backup.PASSWORD_NAME)

    def test_a_journal_older_than_its_snapshot_stops(self):
        for path in (self.repo / 'snaps').rglob('journal.json'):
            path.write_text(json.dumps({**json.loads(path.read_text()), 'at': '2025-01-01T00:00:00+00:00'}))
        self.assert_stopped('older than the snapshot')

    def test_the_owner_can_still_choose_a_restricted_restore(self):
        self.sent(lambda j: j.pop('salt'))
        done = self.restore(self.key, restricted=True)
        self.assertTrue(done['restricted'])
        self.assertEqual(done['applied']['people'], 0)  # digests without their key can't be matched
        self.assertEqual(done['applied']['facts'], 1)  # what can be trusted still applies
        self.assertGreaterEqual(done['applied']['revoked'], 1)

    def test_what_the_snapshot_does_not_hold_is_skipped(self):
        extra = {'target_kind': 'ai_connection', 'target_id': 'ai_gone', 'setting': 'level', 'change': 'changed', 'now': 'off', 'at': '', 'until': None}
        self.sent(lambda j: (j['facts'].append(99999), j['events'].append('f' * 64), j['grants'].append(extra)))
        done = self.restore(self.key)
        self.assertEqual((done['applied']['people'], done['applied']['facts'], done['applied']['events']), (1, 1, 1))
        self.assertEqual(done['restricted'], [])
        self.assert_lee_gone()

    def assert_taken_back(self):
        self.assertFalse(self.new_config.exists())
        self.assertFalse((self.new / 'workspace' / 'memory' / 'people.md').exists())  # Lee's line never stays behind
        self.assertEqual([p.name for p in (self.new / 'data').rglob('*') if p.is_file()] if (self.new / 'data').exists() else [], [])
        self.assertFalse(backup.folder(self.new / 'data' / 'events.sqlite').exists())
        self.assertFalse((self.new / 'data' / backup.UNFINISHED).exists())
        done = self.restore(self.key)  # the next try starts clean and applies everything
        self.assertIsNone(backup.unfinished(self.new_config))
        self.assertEqual(done['applied']['people'], 1)
        self.assert_lee_gone()

    def test_a_restore_that_fails_half_way_takes_back_all_it_put_in_place(self):
        with mock.patch.object(graph_actions, 'delete_person_everywhere', side_effect=OSError('disk full')):
            with self.assertRaisesRegex(backup.BackupError, 'taken out again'):
                self.restore(self.key)
        self.assertFalse((self.new / 'workspace').exists())  # folders it made go too
        self.assertFalse((self.new / 'openclaw').exists())
        self.assert_taken_back()

    def test_ctrl_c_half_way_takes_back_all_it_put_in_place(self):
        with mock.patch.object(graph_actions, 'delete_person_everywhere', side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                self.restore(self.key)
        self.assert_taken_back()

    def test_an_install_a_crash_left_half_restored_is_refused_not_deleted(self):
        with mock.patch.object(graph_actions, 'delete_person_everywhere', side_effect=KeyboardInterrupt), \
                mock.patch.object(backup, '_take_back'), self.assertRaises(KeyboardInterrupt):
            self.restore(self.key)  # as if the power went: nothing taken back
        with mock.patch.object(sys, 'argv', ['assistant.py', '--config', str(self.new_config), 'serve']), \
                patch_everywhere(assistant, 'App') as app, self.assertRaisesRegex(SystemExit, 'stopped half way'):
            assistant.main()  # the computer starts again, and its service with it
        app.assert_not_called()
        moving._staged_dir(self.new_config).mkdir(parents=True, exist_ok=True)  # as if its opened export stayed
        (moving._staged_dir(self.new_config) / 'staged.json').write_text(json.dumps({'source': 'backup'}))
        with self.assertRaisesRegex(backup.BackupError, 'move that folder aside'):
            self.restore(self.key)
        self.assertTrue(self.new_config.exists())
        self.assertFalse(moving._staged_dir(self.new_config).exists())

    def test_a_chat_store_a_crash_left_in_the_workspace_is_named(self):
        store = self.space / 'signal'
        with contextlib.closing(signal_store.connect(store)):
            pass
        config = json.loads(self.config_path.read_text())
        config['accounts'].append({'id': 'sig', 'service': 'signal', 'store': str(store)})
        self.config_path.write_text(json.dumps(config))
        self.assertTrue(self.nightly()['ok'])
        shutil.copytree(store, self.new / 'workspace/signal')
        with self.assertRaisesRegex(moving.MoveError, 'its own Signal chats store in .*workspace/signal'):
            self.restore(self.key)
        self.assertFalse(self.new_config.exists())
        shutil.rmtree(self.new / 'workspace/signal')
        self.assertEqual(self.restore(self.key)['applied']['people'], 0)

    def test_what_a_killed_restore_had_opened_goes_at_the_next_one(self):
        self.new.mkdir()
        left, own = self.new / '.data.restore-killed', self.new / '.data.restore-with-own-files'
        for work in (left, own):
            (work / 'restored/export').mkdir(parents=True)
            (work / 'restored/export/events.sqlite').write_text('opened messages')
            (work / 'password').write_text('the repository password')
        (own / 'aside').mkdir()
        (own / 'aside/USER.md').write_text('mine')
        running = self.new / '.data.restore-running'
        running.mkdir()
        with open(running / backup.LOCK_NAME, 'w') as handle:
            portable.lock(handle, blocking=False)
            self.restore(self.key)
        self.assertEqual(sorted(p.name for p in self.new.glob('.data.restore-*')), [running.name, own.name])
        self.assertEqual([p.name for p in own.rglob('*') if p.is_file() and p.name != backup.LOCK_NAME], ['USER.md'])

    def test_a_backup_of_a_newer_version_is_refused_before_anything_is_put_in_place(self):
        with mock.patch.object(schema_version, 'SCHEMA_VERSION', schema_version.SCHEMA_VERSION - 1), \
                self.assertRaisesRegex(backup.BackupError, 'update The Machine first'):
            self.restore(self.key)
        self.assertFalse(self.new_config.exists())
        self.assertEqual(self.restore(self.key)['applied']['people'], 1)

    def test_the_owners_own_pending_export_stays_when_a_restore_is_refused(self):
        self.new_config = self.new / 'data/config.json'
        self.new_config.parent.mkdir(parents=True)
        self.new_config.write_text(json.dumps({'accounts': [{'id': 'work'}]}))
        moving._staged_dir(self.new_config).mkdir(parents=True)
        (moving._staged_dir(self.new_config) / 'staged.json').write_text(json.dumps({'source': 'local'}))
        with self.assertRaisesRegex(backup.BackupError, 'move that folder aside'):
            self.restore(self.key)
        self.assertTrue((moving._staged_dir(self.new_config) / 'staged.json').exists())

    def test_a_full_disk_before_the_import_leaves_no_opened_export(self):
        (self.new / 'data').mkdir(parents=True)
        real = backup.shutil.copytree

        def full(source, target, *args, **kw):  # only the copy of the clean install's data folder
            if Path(target).parts[-2:] == ('before', 'data'):
                raise OSError('disk full')
            return real(source, target, *args, **kw)
        with mock.patch.object(backup.shutil, 'copytree', side_effect=full), self.assertRaises(OSError):
            self.restore(self.key)
        self.assertFalse(moving._staged_dir(self.new_config).exists())
        self.assertFalse(self.new_config.exists())

    def test_a_failed_import_takes_its_opened_export_out_too(self):
        with mock.patch.object(moving, 'offline_target', side_effect=moving.MoveError('The service is running')), \
                self.assertRaises(moving.MoveError):
            self.restore(self.key)
        self.assertFalse(moving._staged_dir(self.new_config).exists())  # the export, opened, never stays
        real, calls = home_export.note_new, []

        def disk_full(path, placed):
            calls.append(path)
            if len(calls) == 2:
                raise OSError('disk full')
            real(path, placed)
        with mock.patch.object(home_export, 'note_new', side_effect=disk_full), self.assertRaises(backup.BackupError):
            self.restore(self.key)
        self.assertFalse(moving._staged_dir(self.new_config).exists())
        self.assert_taken_back()

    def test_a_take_back_that_fails_keeps_what_was_there_before(self):
        with mock.patch.object(graph_actions, 'delete_person_everywhere', side_effect=OSError('disk full')), \
                mock.patch.object(backup, '_take_back', side_effect=OSError('disk gone')), \
                self.assertRaisesRegex(backup.BackupError, 'kept in'):
            self.restore(self.key)
        self.assertTrue(list(self.tmp.glob('new/.data.restore-*')))  # not shredded: the owner puts it back from there

    def test_a_journal_entry_that_fails_says_so(self):
        with mock.patch.object(graph_actions, 'delete_person_everywhere', side_effect=ValueError('bad')), \
                mock.patch.object(backup, '_revoke', side_effect=TypeError('bad')):
            with self.assertRaisesRegex(backup.BackupError, 'applying its journal'):
                self.restore(self.key)

    def test_a_file_of_its_own_it_writes_over_comes_back(self):
        (self.new / 'workspace').mkdir(parents=True)
        (self.new / 'workspace' / 'USER.md').write_text('mine\n')
        (self.new / 'workspace' / 'USER.md.from-export').write_text('also mine\n')
        with mock.patch.object(graph_actions, 'delete_person_everywhere', side_effect=OSError('disk full')):
            with self.assertRaises(backup.BackupError):
                self.restore(self.key)
        self.assertEqual((self.new / 'workspace' / 'USER.md.from-export').read_text(), 'also mine\n')
        self.assertEqual(sorted(p.name for p in (self.new / 'workspace').iterdir()), ['USER.md', 'USER.md.from-export'])


if __name__ == '__main__':
    unittest.main()
