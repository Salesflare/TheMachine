"""Obsidian from a folder on the Machine (machine/sources/obsidian_local.py): a vault folder already on a self-hosted
Machine's computer, or one Obsidian Sync keeps current through Obsidian Headless. The desktop app's rules and plan(),
nothing written into the vault, an existing `ob` setup taken in place, and passwords never on a command line."""
import json
import os
from pathlib import Path
import tempfile
import time
import unittest
from unittest import mock

import machine.main as machine_main
import onboarding
from machine.sources import obsidian as ob
from machine.sources import obsidian_local as local
from sources import SourceError

LATER = time.time() + 600


class UI:
    """A setup's questions answered from a table (the part of the prompt -> the answer), what it says kept."""
    web = interactive = True

    def __init__(self, **answers):
        self.answers, self.lines, self.asked = answers, [], []

    def _get(self, prompt, default=''):
        self.asked.append(prompt)
        return next((v for k, v in self.answers.items() if k in prompt), default)

    def say(self, text=''):
        self.lines.append(text)

    ask = secret = _get

    def choose(self, prompt, options):
        self.asked.append(prompt)
        wanted = self._get(prompt)
        self.offered = [v for v, _ in options]
        if len(options) == 1:  # as onboarding.WebUI and UI: nothing to ask
            return options[0][0]
        return next(v for v, label in options if v == wanted or (isinstance(v, dict) and v.get('name') == wanted))


def vault(root):
    for folder in ('Projects', 'Private/Diary', '.obsidian', '.trash', 'Attachments'):
        (root / folder).mkdir(parents=True, exist_ok=True)
    for file, text in (('Plan.md', '- [ ] Call Avery'), ('Projects/Spring fair.md', '# Fair'), ('Private/Diary/Today.md', 'secret'),
                       ('.obsidian/workspace.md', 'x'), ('.trash/Old.md', 'old'), ('Attachments/photo.png', 'png'),
                       ('Projects/.hidden.md', 'x'), ('Projects/data.json', '{}')):
        (root / file).write_text(text)
    (root / 'Big.md').write_bytes(b'a' * (local.FILE_MAX + 1))
    return root


class Scan(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = vault(Path(temp.name) / 'Notes')

    def test_the_desktop_apps_rules(self):
        paths = [f[0] for f in local.scan(self.root, local.left_out(' Private/ , ../x'), LATER)[0]]
        self.assertEqual(paths, ['Plan.md', 'Projects/Spring fair.md'])
        found, whole = local.scan(self.root, (), LATER)
        self.assertTrue(whole)
        self.assertIn('Private/Diary/Today.md', [f[0] for f in found])
        self.assertTrue(all(f[4] for f in local.scan(self.root)[0]))  # just written: read once they rest
        self.assertEqual(local.left_out('a/b/\n\\c\\d\n\n./x\na/../b'), ['a/b', 'c/d'])
        vault_rs = (Path(__file__).resolve().parent.parent / 'desktop/src/vault.rs').read_text()
        for name, value in (('FILE_MAX: u64', local.FILE_MAX), ('DEPTH_MAX: usize', local.DEPTH_MAX), ('PATH_MAX: usize', local.PATH_MAX)):
            self.assertIn(f'const {name} = {value:_}' if value > 9999 else f'const {name} = {value}', vault_rs)

    def test_a_link_out_of_the_vault_is_never_followed(self):
        outside = self.root.parent / 'outside'
        outside.mkdir()
        (outside / 'Keys.md').write_text('secret')
        os.symlink(outside, self.root / 'Linked')
        os.symlink(outside / 'Keys.md', self.root / 'Keys.md')
        self.assertFalse([f for f in local.scan(self.root, (), LATER)[0] if 'Keys' in f[0] or f[0].startswith('Linked')])


class Reads(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        folder = Path(temp.name)
        self.root = vault(folder / 'Notes')
        old = time.time() - 3600
        for file in self.root.rglob('*'):
            os.utime(file, (old, old))
        self.config_path = folder / 'config.json'
        self.account = {**ob.new_account({}, 'Notes', local.FOLDER), 'path': str(self.root), 'skip': ['Private']}
        self.config_path.write_text(json.dumps({'accounts': [self.account]}))
        self.app = object.__new__(machine_main.App)
        self.app.config, self.app.config_path = json.loads(self.config_path.read_text()), self.config_path
        self.app.config_stamp = self.config_path.stat().st_mtime_ns
        self.app.store = machine_main.Store(folder / 'events.sqlite3', protect=True)
        local._HASHES.clear()

    def known(self):
        with self.app.store.connect() as db:
            return dict(db.execute('SELECT key,hash FROM obsidian_notes WHERE account_id=?', ('obsidian',)).fetchall())

    def test_notes_come_in_once_and_deletes_follow_and_nothing_is_written(self):
        before = {p: p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        first = local.sync(self.app.store, self.app.config, self.account)
        self.assertEqual(first['events'], 2)
        self.assertEqual(set(self.known()), {ob.key_of('Plan.md'), ob.key_of('Projects/Spring fair.md')})
        self.assertEqual(local.sync(self.app.store, self.app.config, self.account)['events'], 0)  # nothing changed
        (self.root / 'Plan.md').unlink()
        self.assertEqual(local.sync(self.app.store, self.app.config, self.account)['events'], 1)
        self.assertEqual(set(self.known()), {ob.key_of('Projects/Spring fair.md')})
        after = {p: p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        self.assertEqual(after, {p: b for p, b in before.items() if p.name != 'Plan.md'})  # read only

    def test_a_partial_read_or_an_empty_folder_sends_no_deletes(self):
        local.sync(self.app.store, self.app.config, self.account)
        with mock.patch.object(local, 'scan', return_value=([], False)):
            local.sync(self.app.store, self.app.config, self.account)
        empty = self.root.parent / 'unmounted'
        empty.mkdir()  # a drive not mounted leaves its folder empty
        local.sync(self.app.store, self.app.config, {**self.account, 'path': str(empty)})
        self.assertEqual(len(self.known()), 2)

    def test_a_missing_folder_is_an_error_not_an_empty_vault(self):
        local.sync(self.app.store, self.app.config, self.account)
        with self.assertRaises(SourceError):
            local.sync(self.app.store, self.app.config, {**self.account, 'path': str(self.root / 'gone')})
        self.assertEqual(len(self.known()), 2)

    def test_disconnect_removes_the_notes_never_the_files(self):
        local.sync(self.app.store, self.app.config, self.account)
        self.app.connect_action('connect_remove', {'account': 'obsidian'})
        self.assertEqual(self.known(), {})
        self.assertTrue((self.root / 'Plan.md').exists())

    def test_sync_reads_after_one_ob_sync_and_says_why_it_stopped(self):
        account = {**self.account, 'transport': local.SYNC}
        with mock.patch.object(local, 'ob', return_value=(0, '')) as ran:
            local.sync(self.app.store, self.app.config, account)
        self.assertEqual(ran.call_args[0][1:], ('sync', '--path', str(self.root)))
        for out, code in (('Another sync instance is already running for this vault.', 'obsidian_sync_busy'),
                          ('No account logged in. Run "ob login" first.', 'obsidian_signed_out')):
            with mock.patch.object(local, 'ob', return_value=(1, out)), self.assertRaises(SourceError) as raised:
                local.sync(self.app.store, self.app.config, account)
            self.assertEqual(raised.exception.category, code)


class Setup(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.root = vault(self.folder / 'Notes')
        self.config_path = self.folder / 'config.json'
        self.config_path.write_text(json.dumps({'database': str(self.folder / 'data' / 'events.sqlite3'), 'accounts': []}))
        patch = mock.patch.object(onboarding, 'restart_and_sync')
        patch.start()
        self.addCleanup(patch.stop)

    def saved(self):
        return json.loads(self.config_path.read_text())['accounts']

    def test_a_folder_here_in_place_with_its_folders_left_out(self):
        ui = UI(How='folder', **{'Vault folder': str(self.root), 'leave out': 'Private, Projects/Old'})
        made = onboarding.connect(self.config_path, 'obsidian', ui)
        self.assertEqual((made['transport'], made['path'], made['skip'], made['boundary']),
                         (local.FOLDER, str(self.root.resolve()), ['Private', 'Projects/Old'], 'personal:obsidian'))
        self.assertTrue(any('advises against two syncs' in line for line in ui.lines))
        with self.assertRaises(onboarding.SetupError):  # the same folder twice
            onboarding.connect(self.config_path, 'obsidian', UI(How='folder', **{'Vault folder': str(self.root)}))
        self.assertEqual(len(self.saved()), 1)

    def test_a_hosted_machine_offers_no_folder_and_the_desktop_way_says_where(self):
        config = json.loads(self.config_path.read_text())
        self.config_path.write_text(json.dumps({**config, 'manage_url': 'https://app.example'}))
        ui = UI(How='desktop')
        ui.web = False  # the terminal: + Add's page shows the desktop app's steps itself
        with self.assertRaises(onboarding.SetupError):
            onboarding.connect(self.config_path, 'obsidian', ui)
        self.assertEqual(ui.offered, ['desktop', 'sync'])
        ui = UI()
        with mock.patch.object(local, 'sync_setup', side_effect=RuntimeError('stop here')), self.assertRaises(onboarding.SetupError):
            onboarding.connect(self.config_path, 'obsidian', ui)
        self.assertEqual(ui.offered, ['sync'])

    def fake_ob(self, have=None, logged_in=False):
        calls = []

        def run(config, *args, stdin='', timeout=120, install=True):
            calls.append((args, stdin))
            if args[0] == 'sync-status':
                return (0, json.dumps(have)) if have else (3, 'No sync configuration found')
            if args[0] == 'sync-list-remote':
                return (0, json.dumps({'vaults': [{'id': 'abc123', 'name': 'Life'}]})) if logged_in or any(c[0][0] == 'login' for c in calls) else (2, 'No account logged in')
            return 0, ''
        return calls, run

    def test_an_existing_ob_folder_is_taken_in_place_without_a_new_sign_in(self):
        calls, run = self.fake_ob(have={'vaultName': 'Workspace', 'vaultPath': str(self.root)})
        ui = UI(How='sync', **{'Vault folder': str(self.root)})
        with mock.patch.object(local, 'ob', run), mock.patch.object(local, 'ob_cli'):
            made = onboarding.connect(self.config_path, 'obsidian', ui)
        self.assertEqual((made['transport'], made['path'], made['display_name']), (local.SYNC, str(self.root.resolve()), 'Workspace'))
        self.assertTrue(made['adopted'])
        self.assertNotIn('managed', made)
        self.assertTrue(any('stop that other sync first' in line for line in ui.lines))
        self.assertEqual([c[0][0] for c in calls], ['sync-status'])  # no login, no setup, no move, its mode kept
        with mock.patch.object(local, 'ob') as ran:  # Disconnect leaves the owner's own setup alone
            local.unlink(json.loads(self.config_path.read_text()), made)
        ran.assert_not_called()

    def test_a_new_sync_on_a_folder_with_files_is_refused(self):
        calls, run = self.fake_ob(logged_in=True)
        with mock.patch.object(local, 'ob', run), mock.patch.object(local, 'ob_cli'), self.assertRaises(onboarding.SetupError):
            onboarding.connect(self.config_path, 'obsidian', UI(How='sync', **{'Vault folder': str(self.root)}))
        self.assertNotIn('sync-setup', [c[0][0] for c in calls])  # pull-only never replaces the owner's files
        self.assertEqual(self.saved(), [])

    def test_a_new_sync_signs_in_with_secrets_on_stdin_only(self):
        calls, run = self.fake_ob()
        config = json.loads(self.config_path.read_text())
        self.config_path.write_text(json.dumps({**config, 'manage_url': 'https://app.example'}))
        ui = UI(**{'How': 'sync', 'email': 'owner@example.com', 'Obsidian password': 'pw-1', 'Two-factor': '123456', 'Which': 'Life',
                   'encryption': 'e2e-2'})
        with mock.patch.object(local, 'ob', run), mock.patch.object(local, 'ob_cli'):
            made = onboarding.connect(self.config_path, 'obsidian', ui)
        self.assertTrue(made['managed'])
        self.assertEqual(Path(made['path']), (self.folder / 'data' / 'obsidian' / 'abc123').resolve())
        for args, stdin in calls:
            self.assertFalse({'pw-1', 'e2e-2'} & set(args))
        self.assertEqual([stdin for args, stdin in calls if args[0] in ('login', 'sync-setup')], ['pw-1', 'e2e-2'])
        self.assertEqual(calls[-1][0][-2:], ('--mode', 'pull-only'))
        self.assertNotIn('pw-1', json.dumps(self.saved()))
        with mock.patch.object(local, 'ob', run), mock.patch.object(local, 'ob_cli'), self.assertRaises(onboarding.SetupError):
            onboarding.connect(self.config_path, 'obsidian', UI(How='sync', Which='Life'))  # the same vault twice
        ui = UI()  # Reconnect keeps the account: a sign-in again, nothing new
        with mock.patch.object(local, 'ob', run), mock.patch.object(local, 'ob_cli'):
            self.assertEqual(onboarding.connect(self.config_path, 'obsidian', ui, account_id=made['id'])['id'], made['id'])
        self.assertEqual(len(self.saved()), 1)
        self.assertEqual(ui.asked, [])  # signed in still: nothing asked

    def test_unlink_removes_only_a_folder_the_machine_made(self):
        config = json.loads(self.config_path.read_text())
        managed = self.folder / 'data' / 'obsidian' / 'abc123'
        managed.mkdir(parents=True)
        with mock.patch.object(local, 'ob', return_value=(0, '')) as ran:
            local.unlink(config, {'transport': local.SYNC, 'path': str(self.root), 'managed': True})  # not under data/obsidian
            local.unlink(config, {'transport': local.FOLDER, 'path': str(self.root)})
            local.unlink(config, {'transport': local.SYNC, 'path': str(managed), 'managed': True})
        self.assertTrue((self.root / 'Plan.md').exists())
        self.assertFalse(managed.exists())
        self.assertEqual(ran.call_count, 2)  # never for a folder ob doesn't sync


if __name__ == '__main__':
    unittest.main()
