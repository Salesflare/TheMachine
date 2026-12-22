"""The built-in backup (backup.py) and the recovery key (message_seal.py): a Machine backs up, then deletes and takes
back permissions, and a clean install restored with the printed recovery key alone reads its messages and has
those deletions and revocations applied before it starts. restic is played by FakeRestic (a folder per snapshot);
RealRestic runs the same with restic itself when it is installed. Made-up data and keys only, in a temporary folder."""
import base64
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import shutil
import sqlite3
import tempfile
import threading
import unittest
from contextlib import closing
from unittest.mock import patch

import ai_access
import backup
import graph
import machine.main as machine_main
from machine.app import backup_settings, graph_actions
from machine.owner_error import OwnerError
from machine.store import events as event_store
import message_seal
import moving
import onboarding
from pinned import pinned

NOW = dt.datetime(2026, 10, 16, 12, tzinfo=dt.timezone.utc)
CANARY = 'Quillorbit'
HAS_OPENSSL = shutil.which('openssl') is not None
HAS_RESTIC = shutil.which('restic') is not None
LEE, ANN = 'email:lee@globex.example', 'email:ann@hooli.example'


def mail(n, sender, to='Sam <sam@acme.example>', labels=('INBOX',)):
    return {'account_id': 'work', 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': (NOW - dt.timedelta(days=n)).isoformat(),
            'title': f'{CANARY} subject {n}', 'body': f'The {CANARY} plan ({n}).', 'deleted': False,
            'metadata': {'from': sender, 'to': to, 'labels': list(labels), 'thread_id': f't{n}'}}


class FakeRestic(backup.Restic):
    """restic's commands as backup.py uses them, on a folder: each snapshot is a copy of its paths. The password is
    checked against the one the repository was made with, as restic does (exit 12 on a wrong one)."""
    made = 0

    def run(self, *args, timeout=None):
        repo, password = Path(self.repository), Path(self.password_file).read_text().strip()
        command, digest = args[0], hashlib.sha256(password.encode()).hexdigest()
        if command == 'init':
            (repo / 'snaps').mkdir(parents=True)
            (repo / 'config').write_text(digest)
            return ''
        if not (repo / 'config').is_file():
            raise backup.BackupError(f'restic {command} failed (exit 1)')
        if (repo / 'config').read_text() != digest:
            raise backup.BackupError('The recovery key does not open this backup repository')
        snaps = sorted((json.loads(p.read_text()) for p in (repo / 'snaps').glob('*.json')), key=lambda s: s['time'])
        if command == 'backup':
            tags = [args[i + 1] for i, a in enumerate(args) if a == '--tag']
            paths = [a for i, a in enumerate(args[1:], 1) if not a.startswith('--') and args[i - 1] != '--tag']
            FakeRestic.made += 1
            ident = hashlib.sha256(f'{FakeRestic.made}{paths}'.encode()).hexdigest()
            for path in map(Path, paths):
                target = repo / 'snaps' / ident / str(path).lstrip('/')
                shutil.copytree(path, target) if path.is_dir() else (target.parent.mkdir(parents=True, exist_ok=True), shutil.copy2(path, target))
            (repo / 'snaps' / f'{ident}.json').write_text(json.dumps({'id': ident, 'short_id': ident[:8], 'paths': paths, 'tags': tags,
                                                                      'time': f'2026-10-16T12:{FakeRestic.made // 60:02d}:{FakeRestic.made % 60:02d}'}))
            return json.dumps({'message_type': 'summary', 'snapshot_id': ident, 'total_bytes_processed': 1, 'data_added': 1}) + '\n'
        if command == 'snapshots':
            tag = args[args.index('--tag') + 1] if '--tag' in args else None
            return json.dumps([s for s in snaps if not tag or tag in s['tags']])
        if command == 'restore':
            ident, _, inside = args[1].partition(':')
            shutil.copytree(repo / 'snaps' / ident / inside.lstrip('/'), args[args.index('--target') + 1], dirs_exist_ok=True)
            return ''
        if command == 'dump':
            return (repo / 'snaps' / args[1] / args[2].lstrip('/')).read_text()
        if command == 'key':
            (repo / 'config').write_text(hashlib.sha256(Path(args[-1]).read_text().strip().encode()).hexdigest())
            return ''
        if command == 'forget' and '--keep-last' in args:
            tag, keep = args[args.index('--tag') + 1], int(args[args.index('--keep-last') + 1])
            tagged = [s for s in snaps if tag in s['tags']]
            groups = {}
            for s in tagged:
                groups.setdefault(tuple(s['tags']) if '--group-by' in args and args[args.index('--group-by') + 1] == 'tags' else (), []).append(s)
            for group in groups.values():
                for s in group[:-keep]:
                    (repo / 'snaps' / f'{s["id"]}.json').unlink()
                    shutil.rmtree(repo / 'snaps' / s['id'])
        return ''


def files_of(*folders):
    out = b''
    for folder in folders:
        for path in Path(folder).rglob('*'):
            if path.is_file() and not path.is_symlink():
                out += path.read_bytes()
    return out


class Machine(unittest.TestCase):
    """One old Machine with sealed messages, a person and a connected AI, backed up into a repository."""
    restic = FakeRestic

    def setUp(self):
        env = patch.dict(os.environ)
        env.start()
        self.addCleanup(env.stop)
        os.environ.pop('MESSAGE_PROTECTION_TEST', None)  # sealed, also when the suite runs plain
        for target, name, value in ((moving, 'own_connectors', lambda: []), (backup, 'Restic', self.restic)):
            patcher = patch.object(target, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        clock = pinned(NOW)
        clock.__enter__()
        self.addCleanup(clock.__exit__, None, None, None)
        self.tmp = Path(tempfile.mkdtemp(prefix='backup-test-'))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        home = patch.dict(os.environ, {'HOME': str(self.tmp / 'home')})  # the service's own step looks in the home folder
        home.start()
        self.addCleanup(home.stop)
        self.repo = self.tmp / 'repo'
        old = self.tmp / 'old'
        self.data, self.space, self.claw = old / 'data', old / 'workspace', old / 'openclaw'
        for path in (self.data, self.space / 'memory', self.claw):
            path.mkdir(parents=True)
        (self.space / 'USER.md').write_text('A synthetic owner\n')
        (self.space / 'memory/people.md').write_text('Lee Parker from Globex likes tea\nAnn is in Ghent\n')
        self.db = self.data / 'events.sqlite'
        self.config_path = self.data / 'config.json'
        self.config = {'database': str(self.db), 'self_fix_auto': True,
                       'accounts': [{'id': 'work', 'email': 'sam@acme.example'}, {'id': 'spare', 'email': 'spare@acme.example'}]}
        self.config_path.write_text(json.dumps(self.config))
        self.store = machine_main.Store(self.db, protect=True)
        self.store.commit_page('work', {'cursor': 1}, [mail(1, 'Lee Parker <lee@globex.example>'), mail(2, 'Ann Doe <ann@hooli.example>'),
                                                       mail(3, 'Ann Doe <ann@hooli.example>')])
        with self.store.connect() as db:
            db.isolation_level = None
            graph.build(db, {**self.config, 'embeddings': {'model': 'test', 'dims': 4}}, NOW.isoformat())
        with self.store.connect() as db:
            ai_access.ensure(db)
            self.ai = ai_access.new_key(db, 'Robin Example', 'read', 'both', '30d')['id']
            db.execute("INSERT INTO facts(text,decision_id,created_at) VALUES('Prefers calls after ten','note:1',?)", (NOW.isoformat(),))
            self.fact = db.execute('SELECT max(id) FROM facts').fetchone()[0]

    def setup_backup(self):
        found = backup.setup(self.config_path, self.repo, now=NOW)
        self.config = json.loads(self.config_path.read_text())
        return found

    def nightly(self):
        return backup.nightly(self.config_path, NOW, workspace=self.space, openclaw_home=self.claw)

    def after_the_snapshot(self):
        """What the owner does after the night's snapshot: Delete permanently, a mail deleted at its source, Forget, a
        connected AI removed, a switch turned off, an account disconnected."""
        graph_actions.delete_person_everywhere(self.store, self.config, LEE, self.space)
        with self.store.connect() as db:
            gone = event_store.tombstone(db, 'work', 'm2')
        self.store.commit_page('work', {'cursor': 2}, [gone])
        self.store.forget_fact(self.fact)
        with self.store.connect() as db:
            ai_access.remove(db, self.ai)
        config = json.loads(self.config_path.read_text())
        config['self_fix_auto'] = False
        config['accounts'] = [a for a in config['accounts'] if a['id'] != 'spare']
        onboarding.save(self.config_path, config)

    def restore(self, key, **extra):
        new = self.tmp / 'new'
        self.new_config = new / 'data/config.json'
        return backup.restore(key, self.repo, self.new_config, workspace=new / 'workspace', openclaw_home=new / 'openclaw', now=NOW, **extra)

    def restored(self):
        config = json.loads(self.new_config.read_text())
        return config, machine_main.Store(Path(config['database']), protect=True)


@unittest.skipUnless(HAS_OPENSSL, 'openssl not installed')
class RecoveryKey(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix='recovery-key-'))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.db = self.tmp / 'events.sqlite'
        self.key = message_seal.load_key(self.db, create=True)

    def test_a_key_has_256_random_bits_in_14_groups_and_catches_typos(self):
        text = message_seal.new_recovery_key()
        self.assertRegex(text, r'^([A-Z2-7]{4}-){13}[A-Z2-7]{4}$')
        self.assertEqual(len(message_seal.recovery_bytes(text)), 32)
        self.assertNotEqual(text, message_seal.new_recovery_key())
        typed = text.replace('-', ' ').lower()
        self.assertEqual(message_seal.recovery_bytes(typed), message_seal.recovery_bytes(text))
        wrong = ('B' if text[0] != 'B' else 'C') + text[1:]
        with self.assertRaises(message_seal.RecoveryError):
            message_seal.recovery_bytes(wrong)
        with self.assertRaises(message_seal.RecoveryError):
            message_seal.recovery_bytes(text[:-5])
        # The last Base32 data character has padding bits: a typo there must not decode to the same key.
        with self.assertRaises(message_seal.RecoveryError):
            message_seal.recovery_bytes(text[:-6] + ('B' if text[-6] == 'A' else 'R') + text[-5:])

    def test_an_old_recovery_key_still_opens_its_message_key_and_backup_password(self):
        raw = bytes(range(20))
        letters = base64.b32encode(raw).decode()
        check = base64.b32encode(hashlib.blake2b(raw, person=b'mc1-recovery-ck', digest_size=5).digest()).decode()[:4]
        typed = ' '.join((letters + check)[i:i + 4] for i in range(0, 36, 4)).lower()

        def legacy_secret(purpose):
            return hashlib.blake2b(b'mc1-recovery-' + purpose, key=raw, digest_size=32).digest()

        sealed = message_seal.Sealer(legacy_secret(b'wrap')).seal_bytes(self.key)
        path = message_seal.recovery_path(self.db)
        path.write_text(json.dumps({'format': 1, 'id': base64.b32encode(legacy_secret(b'id')).decode()[:8],
                                    'sealed': base64.b64encode(sealed).decode()}))
        self.assertEqual(message_seal.recovery_bytes(typed), raw)
        self.assertEqual(message_seal.open_with_recovery(path, typed), self.key)
        self.assertEqual(message_seal.repository_password(typed), legacy_secret(b'repository').hex())

    def test_the_message_key_opens_with_its_recovery_key_only(self):
        text, other = message_seal.new_recovery_key(), message_seal.new_recovery_key()
        ident = message_seal.seal_with_recovery(self.db, text, at=NOW.isoformat())
        path = message_seal.recovery_path(self.db)
        self.assertEqual(oct(path.stat().st_mode & 0o777), '0o600')
        self.assertEqual(message_seal.recovery_info(self.db), {'id': ident, 'at': NOW.isoformat()})
        self.assertEqual(message_seal.open_with_recovery(path, text), self.key)
        with self.assertRaises(message_seal.RecoveryError):
            message_seal.open_with_recovery(path, other)
        body = path.read_bytes()
        for secret in (text, text.replace('-', ''), message_seal.repository_password(text)):
            self.assertNotIn(secret.encode(), body)
        self.assertNotIn(self.key, body)
        self.assertNotEqual(message_seal.repository_password(text), message_seal.repository_password(other))

    def test_no_message_key_no_sealed_copy(self):
        self.assertIsNone(message_seal.seal_with_recovery(self.tmp / 'plain/events.sqlite', message_seal.new_recovery_key()))

    def test_an_export_leaves_the_sealed_copy_out(self):
        message_seal.seal_with_recovery(self.db, message_seal.new_recovery_key())
        (self.tmp / 'config.json').write_text(json.dumps({'database': str(self.db)}))
        with patch.object(moving, 'own_connectors', return_value=[]):
            names = {name for _, _, name in moving.plan(self.tmp / 'config.json', workspace=self.tmp / 'w', openclaw_home=self.tmp / 'o')}
        self.assertNotIn(f'data/{message_seal.RECOVERY_NAME}', names)


@unittest.skipUnless(HAS_OPENSSL, 'openssl not installed')
class Restore(Machine):
    def test_a_clean_install_restores_with_the_printed_key_and_applies_what_came_after(self):
        found = self.setup_backup()
        key = found['key']
        self.assertTrue(self.nightly()['ok'])
        self.after_the_snapshot()
        pushed = backup.push_journal(self.config_path, NOW)
        self.assertTrue(pushed['ok'])
        self.assertIsNone(backup.push_journal(self.config_path, NOW))  # nothing changed since: nothing sent
        old_key = message_seal.load_key(self.db)
        # the old Machine is gone; on a clean install only the printed key and the repository's place are known
        with self.assertRaises(message_seal.RecoveryError):
            self.restore(key[:-1] + ('A' if key[-1] != 'A' else 'B'))
        self.assertFalse(self.new_config.exists())
        with self.assertRaises(backup.BackupError):
            self.restore(message_seal.new_recovery_key())
        self.assertFalse(self.new_config.exists())
        done = self.restore(key)
        self.assertEqual(done['applied'] | {'not_applied': []}, {'people': 1, 'facts': 1, 'events': 1, 'connections': 1, 'exclusions': 0, 'revoked': 2, 'browsers': 0, 'not_applied': []})
        self.assertEqual(done['applied']['not_applied'], [])
        config, store = self.restored()
        self.assertTrue(store.protected)
        events = {e['source_id']: e for e in store.events(['work'], limit=10)}
        self.assertEqual(events['m3']['title'], f'{CANARY} subject 3')
        with store.connect() as db:
            self.assertIsNone(db.execute("SELECT 1 FROM events WHERE source_id='m1'").fetchone())  # Lee's, deleted permanently after the snapshot
            self.assertEqual(db.execute("SELECT deleted FROM events WHERE source_id='m2'").fetchone()[0], 1)
            self.assertIsNone(db.execute('SELECT 1 FROM graph_nodes WHERE id=?', (LEE,)).fetchone())
            self.assertIsNotNone(db.execute('SELECT 1 FROM graph_nodes WHERE id=?', (ANN,)).fetchone())
            self.assertIsNotNone(db.execute('SELECT removed_at FROM facts WHERE id=?', (self.fact,)).fetchone()[0])
            self.assertEqual(db.execute('SELECT count(*) FROM ai_connections').fetchone()[0], 0)
            self.assertEqual(db.execute("SELECT now FROM grant_history WHERE setting='self_fix_auto' ORDER BY id DESC LIMIT 1").fetchone()[0], 'off')
        self.assertIs(config['self_fix_auto'], False)
        self.assertEqual([a['id'] for a in config['accounts']], ['work'])
        self.assertNotIn('Lee Parker', (self.tmp / 'new/workspace/memory/people.md').read_text())
        # sealed again with a key of the new install's own, which the same printed key opens
        new_db = Path(config['database'])
        self.assertNotEqual(message_seal.load_key(new_db), old_key)
        self.assertEqual(message_seal.open_with_recovery(message_seal.recovery_path(new_db), key), message_seal.load_key(new_db))
        self.assertNotIn(CANARY.encode(), files_of(new_db.parent))
        self.assertNotIn(CANARY.encode(), files_of(self.repo))  # the repository holds the messages sealed
        everything = files_of(self.tmp)
        for secret in (key, key.replace('-', ''), old_key):
            self.assertNotIn(secret if isinstance(secret, bytes) else secret.encode(), everything)
        # the backup goes on into the same repository from the restored install
        self.assertEqual(backup.settings(config)['repository'], str(self.repo))
        self.assertTrue(backup.nightly(self.new_config, NOW, workspace=self.tmp / 'new/workspace', openclaw_home=self.tmp / 'new/openclaw')['ok'])

    def test_an_older_snapshot_gets_the_newest_journal(self):
        key = self.setup_backup()['key']
        self.assertTrue(self.nightly()['ok'])
        first = backup.Restic(str(self.repo), backup.folder(self.db) / backup.PASSWORD_NAME).snapshots('nightly')[0]['id']
        self.after_the_snapshot()
        self.assertTrue(self.nightly()['ok'])  # tonight's snapshot carries the journal: nothing to push after it
        self.assertIsNone(backup.push_journal(self.config_path, NOW))
        done = self.restore(key, snapshot=first[:8])
        self.assertEqual((done['applied']['people'], done['applied']['facts'], done['applied']['events']), (1, 1, 1))

    def test_the_journal_holds_no_content(self):
        self.after_the_snapshot()
        with self.store.connect() as db:
            text = json.dumps(backup.journal(db, NOW))
        for needle in ('lee', 'globex', 'Parker', CANARY, 'Prefers calls', 'Robin', 'spare@', 'm2'):
            self.assertNotIn(needle, text)

    def test_a_new_key_replaces_the_old_one(self):
        old = self.setup_backup()['key']
        self.assertTrue(self.nightly()['ok'])
        made = backup.new_key(self.config_path, now=NOW, workspace=self.space, openclaw_home=self.claw)
        self.assertTrue(made['snapshot'])
        new = made['key']
        self.assertEqual(message_seal.recovery_info(self.db)['id'], message_seal.recovery_id(new))
        with self.assertRaises(backup.BackupError):
            self.restore(old)
        self.restore(new)
        self.assertEqual(self.restored()[1].events(['work'], limit=10)[0]['title'][:len(CANARY)], CANARY)

    def test_a_snapshot_from_before_a_key_change_needs_the_earlier_key_too(self):
        old = self.setup_backup()['key']
        first = self.nightly()['snapshot']
        new = backup.new_key(self.config_path, now=NOW, workspace=self.space, openclaw_home=self.claw)['key']
        with self.assertRaises(message_seal.RecoveryError):
            self.restore(new, snapshot=first)
        self.restore(new, snapshot=first, earlier_key=old)
        self.assertEqual(self.restored()[1].events(['work'], limit=10)[0]['title'][:len(CANARY)], CANARY)

    def test_a_network_switch_turned_off_after_the_snapshot_is_off_again_through_the_fleet(self):
        from machine.fleet import core as fleet_module
        made = fleet_module.Fleet(self.store.connect, self.config, '', relay=backup._NoRelay())
        made.set_meta('network', {'find': True, 'discoverable': True})
        key = self.setup_backup()['key']
        self.assertTrue(self.nightly()['ok'])
        made.set_meta('network', {'find': False, 'discoverable': True})  # the owner turns Find off later
        self.assertTrue(backup.push_journal(self.config_path, NOW)['ok'])
        done = self.restore(key)
        _, store = self.restored()
        with store.connect() as db:
            network = json.loads(db.execute("SELECT value FROM fleet_meta WHERE key='network'").fetchone()[0])
        self.assertEqual(network, {'find': False, 'discoverable': True})  # never turned on, only off
        self.assertGreaterEqual(done['applied']['revoked'], 1)


@unittest.skipUnless(HAS_OPENSSL, 'openssl not installed')
class Nightly(Machine):
    def test_off_by_default_and_until_set_up(self):
        self.assertFalse(backup.settings(self.config)['on'])
        self.assertFalse(backup.settings({'backup': {'on': True}})['on'])  # nowhere to go
        self.assertEqual(backup.step(self.config_path, NOW.replace(hour=3), dt.timezone.utc), [])
        self.assertFalse(backup.folder(self.db).exists())

    def test_copies_made_before_a_change_become_snapshots(self):
        self.setup_backup()
        copies = []
        for day in (1, 2, 3):
            path = self.data / f'events-before-update-2026100{day}.sqlite'
            shutil.copyfile(self.db, path)
            os.utime(path, (NOW.timestamp() - 86400 * (4 - day),) * 2)
            copies.append(path)
        (self.data / 'notes-before-trip.md').write_text('mine\n')  # the owner's own file: not a copy of a database
        run = self.nightly()
        self.assertEqual(run['before_change'], 3)
        self.assertEqual([p.exists() for p in copies], [False, False, True])  # the newest stays on the disk
        self.assertTrue((self.data / 'notes-before-trip.md').exists())
        tagged = backup.Restic(str(self.repo), backup.folder(self.db) / backup.PASSWORD_NAME).snapshots('before-change')
        self.assertEqual(len(tagged), 3)

    def test_the_service_step_runs_the_night_then_sends_journals(self):
        self.setup_backup()
        night, day = NOW.replace(hour=3), NOW.replace(hour=13)
        runs = backup.step(self.config_path, night, dt.timezone.utc)
        self.assertEqual([(r['kind'], r['ok']) for r in runs], [('nightly', True), ('check', True)])
        self.assertTrue(runs[1]['recovery_key_current'])
        self.assertEqual(backup.step(self.config_path, day, dt.timezone.utc), [])  # nothing deleted since
        self.after_the_snapshot()
        self.assertEqual([r['kind'] for r in backup.step(self.config_path, day, dt.timezone.utc)], ['journal'])
        state = backup.status(json.loads(self.config_path.read_text()), self.db)
        self.assertTrue(state['on'])
        self.assertEqual(state['recovery_key'], message_seal.recovery_info(self.db)['id'])
        self.assertIsNone(state['last_failure'])
        self.assertNotIn(str(self.repo), json.dumps(state))
        self.assertEqual(oct((backup.folder(self.db) / backup.PASSWORD_NAME).stat().st_mode & 0o777), '0o600')

    def test_a_snapshot_leaves_nothing_behind_and_never_touches_a_live_file(self):
        self.setup_backup()
        before = (self.space / 'USER.md').read_bytes()
        self.assertTrue(self.nightly()['ok'])
        self.assertEqual((self.space / 'USER.md').read_bytes(), before)  # linked, never shredded through the link
        self.assertEqual(sorted(p.name for p in backup.folder(self.db).iterdir()), [backup.PASSWORD_NAME, backup.STATE_NAME])

    def test_a_failure_is_kept_without_content(self):
        self.setup_backup()
        shutil.rmtree(self.repo)
        run = self.nightly()
        self.assertFalse(run['ok'])
        self.assertEqual(backup.status(self.config, self.db)['last_failure']['kind'], 'nightly')
        self.assertNotIn(str(self.tmp), json.dumps(backup.load_state(self.db)))


class Dashboard(backup_settings.BackupApp):
    def __init__(self, config, config_path, paths):
        self.config, self.config_path, self.backup_paths = config, config_path, paths


def snapshot_done():
    for thread in threading.enumerate():
        if thread.name == 'backup-now':
            thread.join(30)


@unittest.skipUnless(HAS_OPENSSL, 'openssl not installed')
class Settings(Machine):
    """Settings, Export, Backup (machine/app/backup_settings.py): the key in the answer that made it, and nowhere else."""

    def setUp(self):
        super().setUp()
        self.app = Dashboard(self.config, self.config_path, {'workspace': self.space, 'openclaw_home': self.claw})

    def kept(self):
        """Every file the Machine keeps, as text: the key must be in none of them."""
        return ''.join(p.read_bytes().decode('latin-1') for p in self.tmp.rglob('*') if p.is_file() and 'repo' not in p.parts)

    def test_set_up_shows_the_key_once_and_the_first_snapshot_follows(self):
        self.assertFalse(self.app.backup_status_action('backup_status', {}, True)['on'])
        with self.assertRaises(OwnerError):
            self.app.backup_setup_action('backup_setup', {'repository': ' '}, True)
        made = self.app.backup_setup_action('backup_setup', {'repository': str(self.repo)}, True)
        key = made['new_key']
        self.assertTrue(made['on'] and made['running'])
        snapshot_done()
        later = self.app.backup_status_action('backup_status', {}, True)
        self.assertTrue(later['nightly']['ok'])
        self.assertEqual(later['recovery_key'], message_seal.recovery_id(key))
        self.assertNotIn('new_key', later)
        self.assertNotIn(key, json.dumps(later) + self.kept())
        with self.assertRaises(OwnerError):  # on already: a second key would orphan the first
            self.app.backup_setup_action('backup_setup', {'repository': str(self.repo)}, True)
        self.restore(key)
        self.assertEqual(self.restored()[1].events(['work'], limit=10)[0]['title'][:len(CANARY)], CANARY)

    def test_a_new_key_opens_the_snapshot_that_follows_it(self):
        old = self.app.backup_setup_action('backup_setup', {'repository': str(self.repo)}, True)['new_key']
        snapshot_done()
        new = self.app.backup_key_action('backup_key', {}, True)['new_key']
        snapshot_done()
        self.assertNotEqual(old, new)
        self.assertNotIn(new, self.kept())
        with self.assertRaises(backup.BackupError):
            self.restore(old)
        self.restore(new)
        self.assertTrue(self.app.backup_now_action('backup_now', {}, True)['running'])
        snapshot_done()

    def test_only_the_owner_and_no_setup_on_a_hosted_machine(self):
        for action in backup_settings.BackupApp.ACTIONS.values():
            with self.assertRaises(OwnerError):
                getattr(self.app, action)(action, {'repository': str(self.repo)}, False)
        with self.assertRaises(backup.BackupError):
            backup.hosted_key(self.config_path)  # a self-hosted Machine sets up its own backup instead
        hosted = self.hosted()
        for action in ('backup_setup_action', 'backup_now_action'):
            with self.assertRaises(OwnerError):
                getattr(hosted, action)(action, {'repository': str(self.repo)}, True)
        with self.assertRaises(OwnerError):
            self.app.backup_now_action('backup_now', {}, True)  # off: nothing to back up to yet

    def hosted(self):
        config = {**self.config, 'manage_url': 'https://manage.example.test'}
        self.config_path.write_text(json.dumps(config))
        return Dashboard(config, self.config_path, {})

    def test_a_hosted_machine_makes_its_own_key_for_the_server_to_add(self):
        """The key is made on the Machine and shown once: the server only gets the repository password derived from
        it (to add as a restic key) and the message key's copy sealed with it, which its nightly backup takes."""
        hosted = self.hosted()
        self.assertEqual(hosted.backup_status_action('backup_status', {}, True),
                         {'hosted': True, 'recovery_key': None, 'made_at': None, 'waiting': False})
        key = hosted.backup_key_action('backup_key', {}, True)['new_key']
        later = hosted.backup_status_action('backup_status', {}, True)
        self.assertEqual((later['recovery_key'], later['waiting']), (message_seal.recovery_id(key), True))
        waiting = backup.folder(self.db) / backup.OWNER_KEY_NAME
        self.assertEqual(waiting.read_text().strip(), message_seal.repository_password(key))
        self.assertEqual(waiting.stat().st_mode & 0o777, 0o600)
        self.assertNotIn(key, json.dumps(later) + self.kept())
        sealed = message_seal.recovery_path(self.db)
        self.assertEqual(message_seal.open_with_recovery(sealed, key), message_seal.load_key(self.db))
        # The server adds it and removes the file; a new key replaces it and the old one opens nothing new
        waiting.unlink()
        self.assertFalse(hosted.backup_status_action('backup_status', {}, True)['waiting'])
        new = hosted.backup_key_action('backup_key', {}, True)['new_key']
        self.assertEqual(waiting.read_text().strip(), message_seal.repository_password(new))
        with self.assertRaises(message_seal.RecoveryError):
            message_seal.open_with_recovery(sealed, key)


@unittest.skipUnless(HAS_OPENSSL and HAS_RESTIC, 'openssl or restic not installed')
class RealRestic(Machine):
    """The same restore with restic itself: a real repository, encrypted with the password the key derives."""
    restic = backup.Restic

    def setUp(self):
        super().setUp()
        os.environ['RESTIC_CACHE_DIR'] = str(self.tmp / 'cache')

    def test_restore_with_restic(self):
        key = self.setup_backup()['key']
        self.assertTrue(self.nightly()['ok'])
        self.after_the_snapshot()
        self.assertTrue(backup.push_journal(self.config_path, NOW)['ok'])
        done = self.restore(key)
        self.assertEqual((done['applied']['people'], done['applied']['events'], done['applied']['revoked']), (1, 1, 3))
        _, store = self.restored()
        self.assertEqual({e['source_id'] for e in store.events(['work'], limit=10)} & {'m1', 'm3'}, {'m3'})
        self.assertNotIn(CANARY.encode(), files_of(self.repo))
        self.assertTrue(backup.check(self.config_path, NOW)['ok'])


if __name__ == '__main__':
    unittest.main()
