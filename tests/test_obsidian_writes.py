"""Writes to Obsidian notes after the owner's OK (obsidian_writes.py, machine/sending/doc_writes.py): off until Can do things is turned
on, an edit only to a note of the to-do and only onto the version approved, a new note in the vault's The Machine
folder, the desktop app handed exactly the approved text, and the outcome read from what the app sends back; a folder
on the Machine and Obsidian Sync written by the Machine's own read, Sync only when it uploads."""
import hashlib
import json
import os
from pathlib import Path
import tempfile
import time
import unittest
from unittest import mock

from machine import abilities
from machine.sending import doc_writes
import machine.main as machine_main
import obsidian_writes
from machine.sources import connectors
from machine.owner_error import OwnerError
from machine.sources import obsidian as ob
from machine.sources import obsidian_local as local

NOW_MS = int(time.time() * 1000)
PLAN = '# Plan\n- [ ] Call Avery\n- [ ] Book the hall\n'


def note(path, text):
    return {'op': 'note', 'path': path, 'mtime_ms': NOW_MS - 60_000, 'text': text, 'hash': hashlib.sha256(text.encode()).hexdigest()[:16]}


class Writes(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite3', protect=True)
        self.account = {'id': 'obsidian', 'service': 'obsidian', 'transport': 'obsidian-desktop', 'boundary': 'personal:obsidian',
                        'connection': 'a' * 32}
        self.config = {'database': str(self.store.path), 'accounts': [self.account]}
        obsidian_writes._STORES[str(self.store.path)] = self.store
        self.addCleanup(obsidian_writes._STORES.clear)
        self.send(note('Plan.md', PLAN))
        self.docs = connectors.load_connector('docs')
        self.transport = doc_writes.DocWriteTransport(self.config, self.docs, connectors.CONNECTOR_HELPERS)

    def send(self, *ops):
        """What the desktop app sends: the notes as they are in the vault."""
        with self.store.connect() as db:
            events, changes, state = ob.plan(db, self.account, None, [ob._op(o, NOW_MS) for o in ops], 'Notes', False, NOW_MS)
        self.store.commit_page('obsidian', state, events, after=lambda db, rules, left: ob.write_manifest(db, 'obsidian', changes))

    def approved(self, value):
        """The draft as validate takes it (the to-do's own note), then the transport's preflight."""
        context = doc_writes.context(self.config, self.docs, connectors.CONNECTOR_HELPERS,
                                     {'Plan.md': {'account_id': 'obsidian', 'doc_title': 'Plan', 'provider': 'obsidian'}}, value,
                                     {'boundaries': ['personal:obsidian'], 'emails': []})
        action = doc_writes.validate(value, context)
        self.transport.preflight(action)
        return action

    def test_off_until_the_owner_turns_it_on(self):
        self.assertFalse(abilities.actions_on(self.account))  # a vault from before, and a new one: off
        self.assertEqual(obsidian_writes.writes_on(self.config, self.account), set())
        self.assertEqual(doc_writes.targets(self.config, self.docs, connectors.CONNECTOR_HELPERS), {})
        self.assertEqual(abilities.check(self.account, {'signals': True, 'actions': True}), {'signals': None, 'actions': True})
        self.assertEqual(abilities.switchable(self.account), ['actions'])  # its writes are read back by its sync: signals stay on
        with self.assertRaises(abilities.OwnerError):
            abilities.check(self.account, {'signals': False, 'actions': True})
        self.account['actions'] = True
        self.assertEqual(obsidian_writes.writes_on(self.config, self.account), {'create', 'edit'})
        self.assertEqual(doc_writes.targets(self.config, self.docs, connectors.CONNECTOR_HELPERS)['obsidian']['provider'], 'obsidian')
        self.assertEqual(abilities.check(self.account, {'signals': True, 'actions': False})['actions'], False)
        for transport, adopted, on in (('obsidian-folder', False, True), ('obsidian-sync', True, True), ('obsidian-sync', False, False)):
            self.assertEqual(abilities.actions_on({**self.account, 'transport': transport, 'adopted': adopted, 'actions': True}), on)
        shared = {**self.account, 'shared': True}
        self.assertEqual(obsidian_writes.writes_on(self.config, shared), set())

    def test_an_edit_lands_once_on_the_version_approved(self):
        self.account['actions'] = True
        action = self.approved({'kind': 'doc_write', 'op': 'edit', 'file_id': 'Plan.md',
                                'changes': [{'find': '- [ ] Call Avery', 'replace': '- [x] Call Avery'}, {'append': 'Hall booked for May'}]})
        self.assertEqual((action['provider'], action['doc_title'], doc_writes.label(action)), ('obsidian', 'Plan', 'Save changes'))
        self.assertEqual(self.transport.send(action, {}), {})  # it waits for the desktop app
        self.assertEqual(doc_writes.unclear(action), obsidian_writes.WAITING)
        job = self.queue(action)
        (write,) = obsidian_writes.pending(self.store, self.config, self.account)
        self.assertEqual(write['text'], '# Plan\n- [x] Call Avery\n- [ ] Book the hall\n\nHall booked for May\n')
        self.assertEqual((write['id'], write['path'], write['base']), (job, 'Plan.md', action['version']))
        self.assertEqual(self.transport.reconcile(action, {}), {})  # not written yet
        self.send(note('Plan.md', write['text']))  # the app wrote it and sent it back
        self.assertEqual(self.transport.reconcile(action, {}), {'message_id': 'docwrite:Plan.md'})
        self.assertEqual(obsidian_writes.pending(self.store, self.config, self.account), [])  # never handed out again

    def test_a_note_changed_first_is_left_and_says_so(self):
        self.account['actions'] = True
        action = self.approved({'kind': 'doc_write', 'op': 'edit', 'file_id': 'Plan.md', 'changes': [{'append': 'More'}]})
        self.queue(action)
        self.send(note('Plan.md', PLAN + 'typed meanwhile\n'))  # the owner changed it before the app wrote
        self.assertEqual(obsidian_writes.pending(self.store, self.config, self.account), [])
        self.assertEqual(self.transport.reconcile(action, {}), {'rejected': 409})
        self.assertIn('changed since this was drafted', doc_writes.failed(action, 409))

    def test_a_new_note_goes_in_its_folder_after_the_ok(self):
        self.account['actions'] = True
        action = self.approved({'kind': 'doc_write', 'op': 'create', 'account_id': 'obsidian', 'title': 'Agenda: May/June',
                                'body': '# Agenda\nHall\n- Chairs'})
        self.assertEqual((doc_writes.label(action), doc_writes.done(action)), ('Create note', 'Created “Agenda: May/June” in Obsidian'))
        self.assertTrue(doc_writes.preview(action).startswith('New note in Obsidian'))
        self.queue(action)
        (write,) = obsidian_writes.pending(self.store, self.config, self.account)
        self.assertEqual((write['path'], write['base'], write['text']), ('The Machine/Agenda- May-June.md', None, '# Agenda\n\nHall\n\n- Chairs\n'))
        self.send(note(write['path'], 'someone else\n'))  # a note of that name was there first: never overwritten
        self.assertEqual(self.transport.reconcile(action, {}), {'rejected': 409})

    def test_another_vault_picked_since_never_gets_the_write(self):
        self.account['actions'] = True
        action = self.approved({'kind': 'doc_write', 'op': 'create', 'account_id': 'obsidian', 'title': 'Agenda', 'body': 'Hall'})
        self.queue(action)
        self.account['connection'] = 'b' * 32  # the same account id, another vault
        self.assertEqual(obsidian_writes.pending(self.store, self.config, self.account), [])
        self.assertEqual(self.transport.reconcile(action, {}), {'rejected': 404})

    def test_the_base_is_the_version_approved(self):
        self.account['actions'] = True
        action = self.approved({'kind': 'doc_write', 'op': 'edit', 'file_id': 'Plan.md', 'changes': [{'append': 'More'}]})
        self.send(note('Plan.md', PLAN + 'typed meanwhile\n'))  # synced after the OK, before the send
        with self.assertRaises(connectors.SourceError):
            obsidian_writes.Writer(self.config, self.account, connectors.CONNECTOR_HELPERS).proof(action)

    def test_turned_off_after_the_ok_nothing_is_handed_out(self):
        self.account['actions'] = True
        self.queue(self.approved({'kind': 'doc_write', 'op': 'edit', 'file_id': 'Plan.md', 'changes': [{'append': 'More'}]}))
        self.account['actions'] = False
        self.assertEqual(obsidian_writes.pending(self.store, self.config, self.account), [])

    def test_a_note_the_machine_has_cut_or_a_note_not_of_the_to_do_is_never_edited(self):
        self.account['actions'] = True
        self.send(note('Long.md', 'x' * (ob.TEXT_MAX + 10)))
        with self.assertRaises(connectors.SourceError):
            obsidian_writes.Writer(self.config, self.account, connectors.CONNECTOR_HELPERS).snapshot('Long.md')
        with self.assertRaises(ValueError):
            self.approved({'kind': 'doc_write', 'op': 'edit', 'file_id': 'Other.md', 'changes': [{'append': 'x'}]})

    def test_the_to_dos_own_notes_are_its_files(self):
        with self.store.connect() as db:
            event = db.execute('SELECT id FROM events WHERE account_id=?', ('obsidian',)).fetchone()[0]
            files = connectors.doc_write_files(db, json.dumps([event]))
        self.assertEqual(files, {'Plan.md': {'account_id': 'obsidian', 'doc_title': 'Plan', 'provider': 'obsidian'}})

    def queue(self, action):
        """The approved write as action_runs leaves it while its outcome is open."""
        with self.store.connect() as db:
            job = 'job-' + str(db.execute('SELECT COUNT(*) FROM action_jobs').fetchone()[0])
            row = {r[1]: 0 if 'INT' in r[2].upper() else '' for r in db.execute('PRAGMA table_info(action_jobs)') if r[3] and r[4] is None}
            row.update(id=job, suggestion_id='s-' + job, status='uncertain', payload=json.dumps(action), created_at='2026-12-05T10:00:00+00:00')
            db.execute(f"INSERT INTO action_jobs({','.join(row)}) VALUES({','.join('?' * len(row))})", list(row.values()))
        return job


class Here(unittest.TestCase):
    """A folder on the Machine, and Obsidian Sync: the Machine's own read writes what the owner approved."""
    approved, queue = Writes.approved, Writes.queue

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / 'Notes'
        self.root.mkdir()
        (self.root / 'Plan.md').write_text(PLAN)
        old = time.time() - 3600
        os.utime(self.root / 'Plan.md', (old, old))
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite3', protect=True)
        self.account = {**ob.new_account({}, 'Notes', local.FOLDER), 'path': str(self.root), 'actions': True}
        self.config = {'database': str(self.store.path), 'accounts': [self.account]}
        obsidian_writes._STORES[str(self.store.path)] = self.store
        self.addCleanup(obsidian_writes._STORES.clear)
        local._HASHES.clear()
        self.read()
        self.docs = connectors.load_connector('docs')
        self.transport = doc_writes.DocWriteTransport(self.config, self.docs, connectors.CONNECTOR_HELPERS)

    def read(self):
        return local.sync(self.store, self.config, self.account)

    def test_a_folder_gets_the_edit_and_the_new_note_at_the_next_read(self):
        edit = self.approved({'kind': 'doc_write', 'op': 'edit', 'file_id': 'Plan.md', 'changes': [{'find': '- [ ] Call Avery', 'replace': '- [x] Call Avery'}]})
        made = self.approved({'kind': 'doc_write', 'op': 'create', 'account_id': 'obsidian', 'title': 'Agenda', 'body': 'Hall'})
        self.assertEqual(doc_writes.unclear(edit), obsidian_writes.WAITING_HERE)
        self.queue(edit)
        self.queue(made)
        (self.root / 'Plan.md').chmod(0o600)
        self.read()
        self.assertEqual((self.root / 'Plan.md').read_text(), PLAN.replace('- [ ] Call Avery', '- [x] Call Avery'))
        self.assertEqual((self.root / 'Plan.md').stat().st_mode & 0o777, 0o600)  # as it was
        self.assertEqual((self.root / 'The Machine/Agenda.md').read_text(), 'Hall\n')
        self.assertEqual(self.transport.reconcile(edit, {}), {'message_id': 'docwrite:Plan.md'})  # read back at once
        self.assertEqual(self.transport.reconcile(made, {}), {'message_id': 'docwrite:The Machine/Agenda.md'})
        self.assertFalse([f for f in self.root.rglob('.*')])  # no temp file left

    def test_a_note_changed_first_or_a_file_in_the_way_is_left(self):
        edit = self.approved({'kind': 'doc_write', 'op': 'edit', 'file_id': 'Plan.md', 'changes': [{'append': 'More'}]})
        made = self.approved({'kind': 'doc_write', 'op': 'create', 'account_id': 'obsidian', 'title': 'Agenda', 'body': 'Hall'})
        self.queue(edit)
        self.queue(made)
        (self.root / 'Plan.md').write_text(PLAN + 'typed meanwhile\n')
        (self.root / 'The Machine').mkdir()
        (self.root / 'The Machine/Agenda.md').write_text('mine\n')
        old = time.time() - 3600
        for file in (self.root / 'Plan.md', self.root / 'The Machine/Agenda.md'):
            os.utime(file, (old, old))
        self.read()
        self.assertEqual((self.root / 'Plan.md').read_text(), PLAN + 'typed meanwhile\n')
        self.assertEqual((self.root / 'The Machine/Agenda.md').read_text(), 'mine\n')
        self.assertEqual(self.transport.reconcile(edit, {}), {'rejected': 409})
        self.assertEqual(self.transport.reconcile(made, {}), {'rejected': 409})

    def test_only_inside_its_folder_and_never_through_a_link(self):
        outside = self.root.parent / 'Outside'
        outside.mkdir()
        os.symlink(outside, self.root / 'The Machine')
        text = 'x\n'
        item = {'path': 'The Machine/Agenda.md', 'base': None, 'text': text, 'hash': obsidian_writes.hash_of(text)}
        self.assertFalse(obsidian_writes.write_file(self.root, item))
        for path in ('Plan.md', 'Projects/New.md', 'The Machine/../Plan.md', '../Outside/x.md', '.obsidian/x.md'):
            self.assertFalse(obsidian_writes.write_file(self.root, {**item, 'path': path}), path)
        self.assertEqual(list(outside.iterdir()), [])
        self.assertEqual((self.root / 'Plan.md').read_text(), PLAN)

    def sync_account(self, mode, adopted=False):
        self.account.update(transport=local.SYNC, adopted=adopted, **({'vault_id': 'v1'} if adopted else {}))
        home = self.root.parent / 'ob-home'  # ob's own store: none yet, so no notes known to compare
        patch = mock.patch.object(local, 'ob_home', lambda: home)
        patch.start()
        self.addCleanup(patch.stop)
        calls = []

        def run(config, *args, stdin='', timeout=120, install=True):
            calls.append(args)
            if args[0] == 'sync-status':
                return 0, json.dumps({'syncMode': mode[0]})
            if args[0] == 'sync-config':
                mode[0] = args[-1]
            return 0, ''
        return calls, run

    def test_only_the_owners_own_sync_that_uploads_is_written_and_sent_up(self):
        mode = ['bidirectional']
        calls, run = self.sync_account(mode, adopted=True)
        with mock.patch.object(local, 'ob', run):
            edit = self.approved({'kind': 'doc_write', 'op': 'edit', 'file_id': 'Plan.md', 'changes': [{'append': 'More'}]})
            self.queue(edit)
            del calls[:]
            self.read()
        self.assertIn('More', (self.root / 'Plan.md').read_text())
        self.assertEqual([c[0] for c in calls], ['sync-status', 'sync', 'sync-status', 'sync'])  # two-way, pull, it uploads, the write sent up
        self.assertEqual(self.transport.reconcile(edit, {}), {'message_id': 'docwrite:Plan.md'})

    def test_a_sync_the_machine_set_up_only_downloads_and_has_no_can_do_things(self):
        mode = ['bidirectional']
        calls, run = self.sync_account(mode)  # even one that uploads: its local copy is the Machine's alone
        self.assertEqual(abilities.capable(self.account), {'signals'})
        self.assertEqual(obsidian_writes.writes_on(self.config, self.account), set())
        with mock.patch.object(local, 'ob', run):
            self.read()
        self.assertNotIn('sync-config', [c[0] for c in calls])  # the Machine never changes a mode

    def test_a_download_only_sync_of_the_owners_is_never_written_or_changed(self):
        mode = ['pull-only']
        calls, run = self.sync_account(mode, adopted=True)
        with mock.patch.object(local, 'ob', run):
            with self.assertRaises(OwnerError) as said:
                self.approved({'kind': 'doc_write', 'op': 'edit', 'file_id': 'Plan.md', 'changes': [{'append': 'More'}]})
            self.assertEqual(str(said.exception), obsidian_writes.DOWNLOAD_ONLY)
            mode[0] = 'bidirectional'
            edit = self.approved({'kind': 'doc_write', 'op': 'edit', 'file_id': 'Plan.md', 'changes': [{'append': 'More'}]})
            self.queue(edit)
            mode[0] = 'mirror-remote'  # set back to download only since: left
            self.read()
        self.assertEqual((self.root / 'Plan.md').read_text(), PLAN)
        self.assertNotIn('sync-config', [c[0] for c in calls])

    def test_no_write_into_an_empty_folder_or_one_left_out(self):
        made = self.approved({'kind': 'doc_write', 'op': 'create', 'account_id': 'obsidian', 'title': 'Agenda', 'body': 'Hall'})
        self.queue(made)
        empty = self.root.parent / 'unmounted'
        empty.mkdir()  # a drive not mounted leaves its folder empty
        self.assertEqual(obsidian_writes.write_here(self.store, self.config, self.account, empty), [])
        self.assertEqual(list(empty.iterdir()), [])
        self.account['skip'] = ['The Machine']  # never read back: it would wait forever
        self.read()
        self.assertFalse((self.root / 'The Machine').exists())

if __name__ == '__main__':
    unittest.main()
