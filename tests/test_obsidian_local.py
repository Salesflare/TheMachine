"""Obsidian from a folder on the Machine (machine/sources/obsidian_local.py): a vault folder already on a self-hosted
Machine's computer, or one Obsidian Sync keeps current through Obsidian Headless. The desktop app's rules and plan(),
nothing written into the vault, an existing `ob` setup taken in place, and passwords never on a command line."""
import contextlib
import json
import os
import sqlite3
from pathlib import Path
import tempfile
import threading
import time
import unittest
from unittest import mock

import machine.main as machine_main
import onboarding
from machine.sources import obsidian as ob
from machine.sources import obsidian_local as local
from machine.store import event_versions
from machine.sources.reading import SourceError
from seams import flag_off  # noqa: E402

LATER = time.time() + 600


# These reviews end without a word on each message: review_who_next has its own tests (test_review_no_todo.py)
setUpModule, tearDownModule = flag_off('review_who_next')


class UI:
    """A setup's questions answered from a table (the part of the prompt -> the answer), what it says kept."""
    web = interactive = True

    def __init__(self, **answers):
        self.answers, self.lines, self.asked = answers, [], []

    def _get(self, prompt, default='', always=False):
        self.asked.append(prompt)
        self.defaults = {**getattr(self, 'defaults', {}), prompt: (default, always)}
        return next((v for k, v in self.answers.items() if k in prompt), default)

    def say(self, text=''):
        self.lines.append(text)

    def yes(self, prompt, default=True):
        self.asked.append(prompt)
        return next((v for k, v in self.answers.items() if k != 'yes' and k in prompt), self.answers.get('yes', default))

    ask = secret = _get

    def choose(self, prompt, options):
        self.asked.append(prompt)
        wanted = self._get(prompt)
        self.offered = [v for v, _ in options]
        if len(options) == 1:  # as onboarding.WebUI and UI: nothing to ask
            return options[0][0]
        return next(v for v, label in options if v == wanted or (isinstance(v, dict) and v.get('name') == wanted))


def ob_state(home, vault_id, paths, server=(), deleted=()):
    """ob's sync state for a vault, as ob 0.0.14 keeps it: local_files and server_files rows of JSON (made anew)."""
    db = home / 'sync' / vault_id / 'state.db'
    db.parent.mkdir(parents=True, exist_ok=True)
    db.unlink(missing_ok=True)
    with contextlib.closing(sqlite3.connect(db)) as conn:
        for table in ('local_files', 'server_files'):
            conn.execute(f'CREATE TABLE {table} (path TEXT PRIMARY KEY, data TEXT NOT NULL)')
        conn.executemany('INSERT INTO local_files VALUES (?, ?)', [(p, json.dumps({'path': p, 'folder': p.endswith('/')})) for p in paths])
        conn.executemany('INSERT INTO server_files VALUES (?, ?)', [(p, json.dumps({'path': p, 'deleted': p in deleted})) for p in [*server, *deleted]])
        conn.commit()
    return db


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
        self.ob_home = folder / 'ob-home'
        patch = mock.patch.object(local, 'ob_home', lambda: self.ob_home)
        patch.start()
        self.addCleanup(patch.stop)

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

    def read(self, **files):
        """Notes written (an hour old: at rest), one read of the folder, and what waits for the review: {title: row}."""
        for path, text in files.items():
            path = self.root / path
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
            os.utime(path, (time.time() - 1800,) * 2)
        local.sync(self.app.store, self.app.config, self.account)
        with self.app.store.connect() as db:
            return {r['title']: dict(r) for r in db.execute('SELECT * FROM events WHERE analyzed_version<version')}

    def test_a_programs_folder_in_the_vault_is_found_but_never_reviewed_by_itself(self):
        self.assertEqual(self.read(), {})  # the first full read is context
        (self.root / 'tools/app').mkdir(parents=True)
        (self.root / 'tools/app/package.json').write_text('{}')
        (self.root / 'Team/.git').mkdir(parents=True)
        waiting = self.read(**{'tools/app/docs/de/help.md': 'v1', 'tools/mine.md': 'mine', 'Team/plan.md': 'ours'})
        self.assertEqual(set(waiting), {'mine', 'plan'})  # beside the program, and a folder of notes kept in Git: the owner's
        self.assertEqual(set(self.read(**{'tools/app/docs/de/help.md': 'v2'})), {'mine', 'plan'})  # an update of the program
        with self.app.store.connect() as db:
            self.assertEqual(db.execute("SELECT version,body FROM events WHERE source_id=?", (ob.key_of('tools/app/docs/de/help.md'),)).fetchone()['body'], 'v2')
        (self.root / 'package.json').write_text('{}')  # the vault itself kept as a project
        self.assertIn('Plan', self.read(**{'Plan.md': '- [ ] Call Avery on Friday'}))

    def test_a_new_time_alone_brings_nothing_back(self):
        self.read()
        for file in self.root.rglob('*.md'):
            os.utime(file, (time.time() - 600,) * 2)
        local._HASHES.clear()  # as after a restart
        self.assertEqual(local.sync(self.app.store, self.app.config, self.account)['events'], 0)

    def review(self, run):
        """One review that answers every message whole: the view of the long note, or None."""
        store = self.app.store
        claim = store.begin_analysis(['obsidian'], 120, 's', run)
        view = next((v for v in claim['events'] if 'Log' in v['title']), None)
        again = store.analysis_page(claim['analysis_id'], 0)['events'] if view else []
        self.assertEqual([v['body'] for v in again if 'Log' in v['title']], [view['body']] if view else [])
        return claim, view

    def test_a_long_note_shows_what_changed_and_not_its_start_again(self):
        lines = [f'Line {n} of the log, long enough to fill the note well past what a review shows.' for n in range(60)]
        self.read(**{'Log.md': '\n'.join(lines)})
        lines[50:50] = ['- [ ] Send Avery the seating plan']
        old, lines[20] = lines[20], 'Line 20, written anew'
        self.read(**{'Log.md': '\n'.join(lines)})
        claim, view = self.review('a')
        for text in ('Send Avery the seating plan', 'written anew', 'Line 49 ', 'Line 50 ', '[…]', '<untrusted'):
            self.assertIn(text, view['body'])
        for text in (old, 'Line 0 ', 'Line 30 '):
            self.assertNotIn(text, view['body'])
        self.assertIn('changed_only', view)
        self.assertNotIn('body_clipped', view)  # a batched review can judge it: nothing is left unread
        self.app.store.finish_analysis(claim['analysis_id'], '', 's', 'a', reviewed_ids=[])  # put off: the next version still shows this change
        self.read(**{'Log.md': '\n'.join([*lines, 'One more line'])})
        claim, view = self.review('b')
        self.assertIn('seating plan', view['body'])
        self.assertIn('One more line', view['body'])
        self.app.store.finish_analysis(claim['analysis_id'], '', 's', 'b', reviewed_ids=[view['id']])
        self.read(**{'Log.md': '\n'.join(lines)})  # a line taken out
        self.assertIn('nothing new', self.review('c')[1]['body'])

    def test_comparing_a_note_of_thousands_of_like_lines_takes_no_time(self):
        """Compared inside a review's read: the square of 20,000 lines would hold it for minutes."""
        lines = [f'- [ ] item {n % 7}' for n in range(20000)]
        shuffled = sorted(lines[:2000])
        for before, after, shown in ((lines, [*lines[:9000], 'new', *lines[9000:]], 'item 4\nnew\n- [ ] item 5'),
                                     (lines, ['first', *lines[1:-1], 'last'], None),  # too much between them: the note's start, as before
                                     (lines[:2000], shuffled, None),
                                     ([str(n) for n in range(2000)], ['first', *map(str, range(1, 1999)), 'last'], 'first\n1\n[…]\n1998\nlast')):
            with contextlib.closing(sqlite3.connect(':memory:')) as db:
                db.execute('CREATE TABLE event_versions(event_id,version,body,state,deleted)')
                db.execute("INSERT INTO event_versions VALUES(1,1,?,'kept',0)", ('\n'.join(before),))
                started = time.monotonic()
                found = event_versions.changed_lines(db, {'id': 1, 'analyzed_version': 1, 'body': '\n'.join(after)})
                self.assertLess(time.monotonic() - started, 1)
            self.assertEqual(found, shown and ('- [ ] ' + shown if shown.startswith('item') else shown))

    def test_a_long_note_with_more_new_than_fits_or_never_seen_shows_its_start(self):
        self.read()
        self.read(**{'Log.md': 'Start\n' + 'word ' * 600})
        view = self.review('a')[1]
        self.assertTrue(view['body_clipped'])
        self.assertNotIn('changed_only', view)

    def test_a_partial_read_or_an_empty_folder_sends_no_deletes(self):
        local.sync(self.app.store, self.app.config, self.account)
        with mock.patch.object(local, 'scan', return_value=([], False)):
            local.sync(self.app.store, self.app.config, self.account)
        empty = self.root.parent / 'unmounted'
        empty.mkdir()  # a drive not mounted leaves its folder empty
        local.sync(self.app.store, self.app.config, {**self.account, 'path': str(empty)})
        self.assertEqual(len(self.known()), 2)
        with mock.patch.object(local, 'ob', return_value=(0, '')) as ran, self.assertRaises(SourceError) as raised:
            local.sync(self.app.store, self.app.config, {**self.account, 'transport': local.SYNC, 'path': str(empty)})
        self.assertEqual(str(raised.exception), 'obsidian_folder_missing')
        self.assertNotIn('sync', [c.args[1] for c in ran.call_args_list])  # a two-way one would delete what the folder lacks
        self.assertEqual(len(self.known()), 2)
        with mock.patch.object(local, 'ob', return_value=(0, json.dumps({'syncMode': 'pull-only'}))) as ran:
            # verified to only download: it always syncs, so the last note deleted in the vault goes here too
            local.sync(self.app.store, self.app.config, {**self.account, 'transport': local.SYNC, 'path': str(empty)})
        self.assertIn('sync', [c.args[1] for c in ran.call_args_list])
        for junk in ('.obsidian/app.json', '.DS_Store', 'Empty/Deeper/', 'photo.png', '.trash/Old.md'):
            if junk.endswith('/'):  # none of these is a note
                (empty / junk).mkdir(parents=True)
            else:
                (empty / junk).parent.mkdir(parents=True, exist_ok=True)
                (empty / junk).write_text('x')
        self.assertFalse(local.has_note(empty))
        adopted = {**self.account, 'id': 'obsidian-new', 'transport': local.SYNC, 'adopted': True, 'path': str(empty)}
        for mode in ('bidirectional', None):  # the owner's own setup that can upload, or whose mode ob can't say: never, also on its first read
            status = (0, json.dumps({'syncMode': mode})) if mode else (3, 'No sync configuration found')
            with mock.patch.object(local, 'ob', return_value=status) as ran, self.assertRaises(SourceError):
                local.sync(self.app.store, self.app.config, adopted)
            self.assertEqual([c.args[1] for c in ran.call_args_list], ['sync-status'])  # no ob sync
        with mock.patch.object(local, 'ob', return_value=(0, json.dumps({'syncMode': 'pull-only'}))) as ran:
            local.sync(self.app.store, self.app.config, adopted)  # downloads only: its notes come down
        self.assertIn('sync', [c.args[1] for c in ran.call_args_list])
        (empty / 'Empty' / 'Deeper' / 'One.md').write_text('a note')
        self.assertTrue(local.has_note(empty))

    def test_a_two_way_sync_never_runs_on_a_vault_restored_in_part(self):
        adopted = {**self.account, 'transport': local.SYNC, 'adopted': True, 'vault_id': 'v1'}
        mode = ['bidirectional']
        here = ['Plan.md', 'Projects/Spring fair.md', 'Private/Diary/Today.md', 'Big.md']  # the vault's 4 notes

        def run(config, *args, **kw):
            return (0, json.dumps({'syncMode': mode[0], 'excludedFolders': ['Ignored']})) if args[0] == 'sync-status' else (0, '')

        def attempt(ok, why):
            with mock.patch.object(local, 'ob', side_effect=run) as ran:
                if ok:
                    local.sync(self.app.store, self.app.config, adopted)
                else:
                    with self.assertRaises(SourceError) as raised:
                        local.sync(self.app.store, self.app.config, adopted)
                    self.assertEqual(raised.exception.category, 'obsidian_notes_missing', why)
            self.assertEqual('sync' in [c.args[1] for c in ran.call_args_list], ok, why)
        # its first sync: every file ob's state tracks must be in the folder, one by one
        for paths, server, deleted, ok, why in (
                (here + ['Gone.md'], [], [], False, 'one note missing'),
                (here + ['Scans/Invoice.pdf'], [], [], False, 'a PDF left out of a restore'),
                (here + ['.obsidian/app.json'], [], [], False, 'a settings file left out'),
                (here, ['photo.png'], [], False, 'an old sync stopped midway: dropped from local_files, still on the server list'),
                (here + ['Gone/'], ['Ignored/x.md'], ['Old.md'], True, 'all there: a folder, a left-out folder, deleted on the server'),):
            ob_state(self.ob_home, 'v1', paths, server, deleted)
            self.assertEqual(bool(self.known()), False)  # still its first sync
            attempt(ok, why)
        # later polls: deletes are the owner's; only many tracked files missing at once stops it
        for gone, ok in ((1, True), (4, True), (5, False)):  # over half of the tracked files: refused
            ob_state(self.ob_home, 'v1', here + [f'Gone/{i}.pdf' for i in range(gone)])
            attempt(ok, gone)
        self.assertEqual(local.missing_files(self.root, 'v1'), ([f'Gone/{i}.pdf' for i in range(5)], 9))
        self.assertEqual(local.missing_files(self.root, 'v1', ['Gone']), ([], 4))
        (self.ob_home / 'sync' / 'v1' / 'state.db').unlink()
        self.assertEqual(local.missing_files(self.root, 'v1'), ([], 0))  # no state yet: nothing to compare
        self.assertFalse(local.lacking(self.root, 'v1'))
        (self.ob_home / 'sync' / 'v1' / 'state.db').write_text('not a database')
        self.assertTrue(local.lacking(self.root, 'v1') and local.lacking(self.root, 'v1', first=False))  # not read: refused
        self.assertTrue(local.lacking(self.root, '../x', first=False))
        mode[0] = 'pull-only'  # downloads only: nothing goes up, no check
        attempt(True, 'pull-only')
        big = self.root.parent / 'Big'
        big.mkdir()
        for i in range(100):
            (big / f'{i}.png').write_text('x')
        ob_state(self.ob_home, 'v2', [f'{i}.png' for i in range(151)])
        self.assertTrue(local.lacking(big, 'v2', first=False))  # 51 missing: over 50
        ob_state(self.ob_home, 'v2', [f'{i}.png' for i in range(150)])  # 50 of 150 missing: not half, 50 at most
        self.assertFalse(local.lacking(big, 'v2', first=False))
        self.assertTrue(local.lacking(big, 'v2'))  # but before a first sync, any is too many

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
        self.ob_home = self.folder / 'ob-home'
        patch = mock.patch.object(local, 'ob_home', lambda: self.ob_home)
        patch.start()
        self.addCleanup(patch.stop)

    def saved(self):
        return json.loads(self.config_path.read_text())['accounts']

    def test_a_folder_here_in_place_with_its_folders_left_out(self):
        ui = UI(How='folder', **{'Vault folder': str(self.root), 'leave out': 'Private, Projects/Old'})
        made = onboarding.connect(self.config_path, 'obsidian', ui)
        self.assertEqual((made['transport'], made['path'], made['skip'], made['boundary']),
                         (local.FOLDER, str(self.root.resolve()), ['Private', 'Projects/Old'], 'personal:me'))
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

    def fake_ob(self, have=None, logged_in=False, here=None):
        calls = []

        def run(config, *args, stdin='', timeout=120, install=True):
            calls.append((args, stdin))
            if args[0] == 'sync-list-local':
                return 0, json.dumps({'vaults': [{'id': k, 'path': v, 'host': 'sync.example'} for k, v in (here or {}).items()]})
            if args[0] == 'sync-status':
                return (0, json.dumps(have)) if have else (3, 'No sync configuration found')
            if args[0] == 'sync-list-remote':
                return (0, json.dumps({'vaults': [{'id': 'abc123', 'name': 'Life'}]})) if logged_in or any(c[0][0] == 'login' for c in calls) else (2, 'No account logged in')
            return 0, ''
        return calls, run

    def test_an_existing_ob_folder_is_taken_in_place_without_a_new_sign_in(self):
        calls, run = self.fake_ob(have={'vaultName': 'Workspace', 'vaultPath': str(self.root)}, here={'abc123': str(self.root)})
        ui = UI(How='sync', yes=True)  # the folder question takes the sync already here as its answer
        with mock.patch.object(local, 'ob', run), mock.patch.object(local, 'ob_cli'), mock.patch.object(local, 'running_syncs', return_value=[]):
            made = onboarding.connect(self.config_path, 'obsidian', ui)
        self.assertEqual(ui.defaults[next(p for p in ui.defaults if p.startswith('Vault folder'))], (str(self.root), True))
        self.assertEqual((made['transport'], made['path'], made['display_name']), (local.SYNC, str(self.root), 'Workspace'))
        self.assertTrue(made['adopted'])
        self.assertEqual(made['vault_id'], 'abc123')
        self.assertNotIn('managed', made)
        self.assertEqual(made['poll_seconds'], local.SYNC_SECONDS)
        self.assertTrue(any('takes over that sync' in line for line in ui.lines))
        self.assertEqual([c[0][0] for c in calls], ['sync-list-local', 'sync-status', 'sync-list-local'])  # no login, no setup, no move, its mode kept
        with mock.patch.object(local, 'ob') as ran:  # Disconnect leaves the owner's own setup alone
            local.unlink(json.loads(self.config_path.read_text()), made)
        ran.assert_not_called()

    def test_a_symlinked_vault_keeps_obs_own_folder_and_an_empty_one_is_never_taken(self):
        link = self.folder / 'Link'
        link.symlink_to(self.root)
        calls, run = self.fake_ob(have={'vaultName': 'Workspace', 'vaultPath': str(link)}, here={'abc123': str(link)})
        with mock.patch.object(local, 'ob', run), mock.patch.object(local, 'ob_cli'), mock.patch.object(local, 'running_syncs', return_value=[]):
            made = onboarding.connect(self.config_path, 'obsidian', UI(How='sync', yes=True))
        self.assertEqual(made['path'], str(link))  # ob's calls name the folder as ob has it
        with self.assertRaises(onboarding.SetupError):  # the same folder by its real path: connected already
            onboarding.connect(self.config_path, 'obsidian', UI(How='folder', **{'Vault folder': str(self.root)}))
        bare = self.folder / 'Unmounted'
        (bare / '.obsidian').mkdir(parents=True)  # a two-way setup whose folder has no notes: its first sync could delete them all
        calls, run = self.fake_ob(have={'vaultName': 'Other', 'vaultPath': str(bare)}, here={'x9': str(bare)})
        with mock.patch.object(local, 'ob', run), mock.patch.object(local, 'ob_cli'), mock.patch.object(local, 'take_over') as took, \
                self.assertRaisesRegex(onboarding.SetupError, 'lacks notes'):
            onboarding.connect(self.config_path, 'obsidian', UI(How='sync', **{'Vault folder': str(bare)}))
        took.assert_not_called()

    def test_a_takeover_checks_what_obs_state_knows_and_asks_everything_first(self):
        calls, run = self.fake_ob(have={'vaultName': 'Workspace', 'vaultPath': str(self.root), 'syncMode': 'bidirectional'},
                                  here={'abc123': str(self.root)})
        ob_state(self.ob_home, 'abc123', [f'N{i}.md' for i in range(20)])  # it had 20 notes; 4 are here
        with mock.patch.object(local, 'ob', run), mock.patch.object(local, 'ob_cli'), mock.patch.object(local, 'take_over') as took, \
                self.assertRaisesRegex(onboarding.SetupError, 'lacks notes'):
            onboarding.connect(self.config_path, 'obsidian', UI(How='sync', yes=True))
        took.assert_not_called()
        ob_state(self.ob_home, 'abc123', [])
        (self.ob_home / 'sync' / 'abc123' / 'state.db').unlink()

        class Left(Exception):
            pass
        ui = UI(How='sync', yes=True)
        ui.ask = lambda prompt, default='', always=False: (_ for _ in ()).throw(Left()) if 'leave out' in prompt else UI._get(ui, prompt, default, always)
        with mock.patch.object(local, 'ob', run), mock.patch.object(local, 'ob_cli'), mock.patch.object(local, 'take_over') as took, \
                self.assertRaises(Left):
            onboarding.connect(self.config_path, 'obsidian', ui)  # left at the leave-out question: the old sync untouched
        took.assert_not_called()
        calls, run = self.fake_ob(logged_in=True)
        ui = UI(How='sync', Which='Life', **{'Vault folder': str(self.folder / 'New')})
        ui.ask = lambda prompt, default='', always=False: (_ for _ in ()).throw(Left()) if 'leave out' in prompt else UI._get(ui, prompt, default, always)
        with mock.patch.object(local, 'ob', run), mock.patch.object(local, 'ob_cli'), self.assertRaises(Left):
            onboarding.connect(self.config_path, 'obsidian', ui)  # nothing set up
        self.assertFalse({'sync-setup', 'sync-config'} & {c[0][0] for c in calls})
        self.assertFalse((self.folder / 'New').exists())
        self.assertEqual(self.saved(), [])

    def test_setups_wait_for_each_other(self):
        # the last list, sync-setup and the mode change of one setup run whole before the next setup's last list
        order = []
        with local.setup_lock():
            worker = threading.Thread(target=lambda: (local.setup_lock().__enter__(), order.append('second')))
            worker.start()
            worker.join(0.3)
            order.append('first done')
        worker.join(5)
        self.assertEqual(order, ['first done', 'second'])

    def test_a_folder_inside_another_sync_or_holding_one_is_refused(self):
        # a two-way sync of Work, and Work/Personal given: one sync's files would be the other's
        work = self.folder / 'Work'
        vault(work / 'Personal')
        for given, here, have in ((work / 'Inner', {'w1': str(work)}, None),  # a new setup inside it
                                  (self.folder / 'New', {'w1': str(self.folder / 'New' / 'Old')}, None),  # one holding it
                                  (work / 'Personal', {'w1': str(work), 'p2': str(work / 'Personal')}, {'vaultName': 'Personal'})):  # a takeover
            calls, run = self.fake_ob(logged_in=True, here=here, have=have)
            with mock.patch.object(local, 'ob', run), mock.patch.object(local, 'ob_cli'), mock.patch.object(local, 'take_over') as took, \
                    self.assertRaisesRegex(onboarding.SetupError, 'overlaps another'):
                onboarding.connect(self.config_path, 'obsidian', UI(How='sync', Which='Life', **{'Vault folder': str(given)}))
            took.assert_not_called()
            self.assertFalse({'login', 'sync-setup', 'sync-config'} & {c[0][0] for c in calls})
        # listed again right before sync-setup: one made meanwhile around the folder is refused too
        calls, run = self.fake_ob(logged_in=True)
        listed = iter([{}, {'w1': self.folder}])
        with mock.patch.object(local, 'ob', run), mock.patch.object(local, 'ob_cli'), mock.patch.object(local, 'local_setups', lambda c: next(listed)), \
                self.assertRaisesRegex(onboarding.SetupError, 'overlaps another'):
            onboarding.connect(self.config_path, 'obsidian', UI(How='sync', Which='Life', **{'Vault folder': str(self.folder / 'Fresh')}))
        self.assertNotIn('sync-setup', [c[0][0] for c in calls])
        with self.assertRaises(RuntimeError):
            local.apart(work, {'a': work})
        local.apart(work, {'a': work}, own='a')  # only the vault taken over is left out
        with self.assertRaises(RuntimeError):
            local.apart(work, {'a': work, 'b': work / 'Personal'}, own='a')
        local.apart(work, {'a': self.folder / 'Workshop'})  # a name that starts the same isn't inside
        self.assertTrue((self.ob_home / 'machine-setup.lock').exists())  # the last check ran under the setup lock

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
        self.assertEqual(Path(made['path']).resolve(), (self.folder / 'data' / 'obsidian' / 'abc123').resolve())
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

    def test_a_vault_set_up_here_already_is_never_set_up_again_in_another_folder(self):
        # The owner's own two-way sync of this vault in one folder, and a new empty folder given for it: ob keeps one
        # setup per vault, so a sync-setup there would move that sync's folder and mode, and share its sync state
        theirs = self.folder / 'Workspace'
        theirs.mkdir()
        for hosted in (False, True):
            calls, run = self.fake_ob(logged_in=True, here={'abc123': str(theirs)})
            config = json.loads(self.config_path.read_text())
            self.config_path.write_text(json.dumps({**config, 'manage_url': 'https://app.example' if hosted else ''}))
            ui = UI(How='sync', Which='Life', **{'Vault folder': str(self.folder / 'New')})
            with mock.patch.object(local, 'ob', run), mock.patch.object(local, 'ob_cli'), self.assertRaises(onboarding.SetupError) as raised:
                onboarding.connect(self.config_path, 'obsidian', ui)
            self.assertIn('already syncs to another folder', str(raised.exception))
            self.assertFalse({'sync-setup', 'sync-config'} & {c[0][0] for c in calls})
            self.assertEqual(self.saved(), [])
        # a folder another vault's setup has, or one whose own setup couldn't be read (sync-status failed): refused too
        managed = self.folder / 'data' / 'obsidian' / 'abc123'
        for hosted, here in ((True, {'other9': str(managed)}), (True, {'abc123': str(managed)}), (False, {'abc123': str(self.folder / 'New')})):
            calls, run = self.fake_ob(logged_in=True, here=here)
            config = json.loads(self.config_path.read_text())
            self.config_path.write_text(json.dumps({**config, 'manage_url': 'https://app.example' if hosted else ''}))
            with mock.patch.object(local, 'ob', run), mock.patch.object(local, 'ob_cli'), self.assertRaises(onboarding.SetupError) as raised:
                onboarding.connect(self.config_path, 'obsidian', UI(How='sync', Which='Life', **{'Vault folder': str(self.folder / 'New')}))
            self.assertIn('overlaps another', str(raised.exception))
            self.assertFalse({'sync-setup', 'sync-config'} & {c[0][0] for c in calls})

    def test_the_last_check_runs_after_the_password(self):
        # set up meanwhile (another sync, or files put in the folder) while the password was asked: never set up over it
        new = self.folder / 'New'
        for meanwhile in ('a setup', 'files'):
            calls, run = self.fake_ob(logged_in=True)
            order = []
            listed = lambda config: order.append('listed') or ({'abc123': self.folder / 'Elsewhere'} if meanwhile == 'a setup' and 'password' in order else {})  # noqa: E731
            ui = UI(How='sync', Which='Life', **{'Vault folder': str(new)})

            def secret(prompt, default='', always=False):
                order.append('password')
                if meanwhile == 'files':
                    new.mkdir(exist_ok=True)
                    (new / 'note.md').write_text('x')
                return ''
            ui.secret = secret
            with mock.patch.object(local, 'ob', run), mock.patch.object(local, 'ob_cli'), mock.patch.object(local, 'local_setups', listed), \
                    self.assertRaises(onboarding.SetupError):
                onboarding.connect(self.config_path, 'obsidian', ui)
            self.assertEqual(order[-2:], ['password', 'listed'])
            self.assertFalse({'sync-setup', 'sync-config'} & {c[0][0] for c in calls}, meanwhile)

    def test_no_new_setup_when_ob_cant_list_its_syncs(self):
        calls, run = self.fake_ob(logged_in=True)
        failing = lambda config, *args, **kw: (1, 'broken') if args[0] == 'sync-list-local' else run(config, *args, **kw)  # noqa: E731
        with mock.patch.object(local, 'ob', failing), mock.patch.object(local, 'ob_cli'), self.assertRaises(onboarding.SetupError):
            onboarding.connect(self.config_path, 'obsidian', UI(How='sync', Which='Life', **{'Vault folder': str(self.folder / 'New')}))
        self.assertNotIn('sync-setup', [c[0][0] for c in calls])

    def test_the_folder_question_shows_after_the_form_too(self):
        # + Add's form answers what it asks; the folder is never taken from its default without being shown
        ui = onboarding.WebUI()
        ui.prefill({'You already have': 'add another Obsidian account'})
        self.assertEqual(ui.ask('Folders to leave out', 'x'), 'x')
        got = []
        worker = threading.Thread(target=lambda: got.append(ui.ask('Vault folder on this computer', '/home/me/vault', always=True)))
        worker.start()
        for _ in range(200):
            if ui.view()['question']:
                break
            time.sleep(0.01)
        question = ui.view()['question']
        self.assertEqual((question['kind'], question['default']), ('ask', '/home/me/vault'))
        ui.answer(question['id'], '/home/me/other')
        worker.join(5)
        self.assertEqual(got, ['/home/me/other'])

    def test_the_owner_stops_the_old_sync_and_it_is_checked(self):
        unit = 'obsidian-headless-sync.service'
        with mock.patch('machine.setup.service.disable_now') as off, mock.patch.object(local, 'running_syncs', side_effect=[[(41, unit), (42, None)], []]):
            ui = UI(yes=True)
            local.take_over(ui, self.root)
        off.assert_not_called()  # never a whole unit turned off by the Machine
        self.assertTrue(any(unit in line for line in ui.lines) and any('process 42' in line for line in ui.lines))
        for ui, running, locked in ((UI(), [], False),  # not confirmed
                                    (UI(yes=True), [(41, unit)], False),  # still running
                                    (UI(yes=True), [], True)):  # no process seen, but ob's lock is held
            lock = self.root / '.obsidian' / '.sync.lock'
            if locked:
                lock.mkdir()
            with mock.patch.object(local, 'running_syncs', return_value=running), self.assertRaises(RuntimeError):
                local.take_over(ui, self.root)
            if locked:
                old = time.time() - 60  # a lock left over by a sync that ended: not held
                os.utime(lock, (old, old))
                with mock.patch.object(local, 'running_syncs', return_value=[]):
                    local.take_over(UI(yes=True), self.root)
        # ob's lock sits in the vault's own settings folder, as its sync-status says
        calls, run = self.fake_ob(have={'vaultName': 'Workspace', 'vaultPath': str(self.root), 'configDir': '.settings'},
                                  here={'abc123': str(self.root)})
        (self.root / '.settings' / '.sync.lock').mkdir(parents=True)
        with mock.patch.object(local, 'ob', run), mock.patch.object(local, 'ob_cli'), mock.patch.object(local, 'running_syncs', return_value=[]), \
                self.assertRaisesRegex(onboarding.SetupError, 'still runs'):
            onboarding.connect(self.config_path, 'obsidian', UI(How='sync', yes=True))

    def test_a_running_ob_sync_is_found_by_its_folder_and_its_unit(self):
        proc = self.folder / 'proc'
        cli = '/home/me/.local/lib/node_modules/obsidian-headless/cli.js'
        cg = '0::/user.slice/user-1000.slice/user@1000.service/app.slice/{}\n'
        for pid, args, cwd, cgroup in (
                (41, ['node', cli, 'sync', '--path', str(self.root), '--continuous'], '/', cg.format('obsidian-headless-sync.service')),
                (42, ['ob', 'sync', '--continuous'], str(self.root), '0::/user.slice/user-1000.slice/session-2.scope\n'),  # a terminal, its folder by cwd
                (43, ['node', cli, 'sync', '--path', 'Notes'], str(self.folder), cg.format('machine.service')),  # this Machine's own
                (44, ['node', cli, 'sync', '--path', str(self.folder)], '/', cg.format('other.service')),  # another folder
                (45, ['vim', 'sync', str(self.root)], '/', cg.format('editor.service')),
                (46, ['node', './cli.js', 'sync', '--path', str(self.root)], str(Path(cli).parent), cg.format('ob2.service')),  # from its package
                (47, ['ob', 'sync-status', '--path', self.root.name], str(self.root.parent), cg.format('status.service')),  # not a sync
                (48, ['ob', 'sync', f'--path={self.root}'], '/', cg.format('eq.service')),
                (49, ['ob', 'sync', '--path', str(self.folder)], str(self.root), cg.format('elsewhere.service')),  # its --path, not its cwd
                (50, ['node', '--max-old-space-size=4096', '-r', '/x/pre.js', cli, 'sync', str(self.root)], str(self.root), cg.format('flags.service')),  # node's flags first
                (51, ['/usr/bin/node', '/home/me/.local/bin/ob', 'sync', '--path', str(self.root)], '/', cg.format('bin.service')),
                (52, ['python3', cli, 'sync', '--path', str(self.root)], '/', cg.format('py.service'))):  # not node
            (proc / str(pid)).mkdir(parents=True)
            (proc / str(pid) / 'cmdline').write_bytes(b'\0'.join(a.encode() for a in args) + b'\0')
            (proc / str(pid) / 'cwd').symlink_to(cwd)
            (proc / str(pid) / 'cgroup').write_text(cgroup)
        (proc / str(os.getpid())).mkdir()
        (proc / str(os.getpid()) / 'cgroup').write_text(cg.format('machine.service'))
        self.assertEqual(sorted(local.running_syncs(self.root, proc)), [(41, 'obsidian-headless-sync.service'), (42, None), (46, 'ob2.service'), (48, 'eq.service'), (50, 'flags.service'), (51, 'bin.service')])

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
