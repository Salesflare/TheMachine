"""The built-in backup (machine/backup/core.py) and the recovery key (machine/message_seal.py): a Machine backs up, then deletes and takes
back permissions, and a clean install restored with the printed recovery key alone reads its messages and has
those deletions and revocations applied before it starts. restic is played by FakeRestic (a folder per snapshot);
RealRestic runs the same with restic itself when it is installed. Made-up data and keys only, in a temporary folder."""
import base64
import datetime as dt
import errno
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from contextlib import closing
from unittest.mock import patch

from machine import ai_access
from machine.backup import apart, core as backup
from machine.graph import core as graph
import machine.main as machine_main
from machine import backup_watch
from machine.app import backup_settings, graph_actions
from machine.owner_error import OwnerError
from machine.store import events as event_store
from machine import message_seal
from machine.export import moving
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
    """restic's commands as machine/backup/core.py uses them, on a folder: each snapshot is a copy of its paths. The password is
    checked against the one the repository was made with, as restic does (exit 12 on a wrong one). A `lock` file in the
    repository is one a killed restic left: what needs the repository alone exits 11 until unlock."""
    made = 0
    broken = None  # the exit code every backup ends with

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
        if command == 'unlock':
            (repo / 'lock').unlink(missing_ok=True)
            return ''
        if command in ('forget', 'check', 'prune') and (repo / 'lock').exists():
            raise backup.BackupError(f'restic {command} failed (exit 11)')
        if command == 'backup' and self.broken:
            raise backup.BackupError(f'restic backup failed (exit {self.broken})')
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
        self.in_a_program = apart.run  # what a test patches has to be here; the ones that are about the program itself put it back
        for target, name, value in ((moving, 'own_connectors', lambda: []), (backup, 'Restic', self.restic), (apart, 'run', lambda work, *given: json.loads(json.dumps(backup.APART[work](*given))))):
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

    def made_by_the_program_and_restored(self):
        key = self.setup_backup()['key']
        with patch.object(apart, 'run', self.in_a_program), patch.dict(os.environ, {'HOME': str(self.tmp / 'home')}):
            self.assertTrue(self.nightly()['ok'])
        self.restore(key)
        with self.restored()[1].connect() as db, self.store.connect() as old:
            asked = 'SELECT source_id,title,body FROM events ORDER BY source_id'
            self.assertEqual([tuple(r) for r in db.execute(asked)], [tuple(r) for r in old.execute(asked)])
        self.assertEqual((self.tmp / 'new/workspace/USER.md').read_bytes(), (self.space / 'USER.md').read_bytes())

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
        self.assertEqual(done['applied'] | {'not_applied': []}, {'data_gone': 0, 'people': 1, 'facts': 1, 'events': 1, 'connections': 1, 'exclusions': 0, 'revoked': 2, 'browsers': 0, 'not_applied': []})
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

    def test_the_journal_finds_deleted_messages_by_their_index(self):
        """It runs every ten minutes: without the index each one read every message there is."""
        asked = []
        with self.store.connect() as db:
            db.set_trace_callback(asked.append)
            backup.journal(db, NOW)
            db.set_trace_callback(None)
            plans = [' '.join(r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql)) for sql in asked if 'FROM events' in sql]
        self.assertTrue(plans and all('COVERING INDEX events_deleted' in plan for plan in plans), plans)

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
        self.assertEqual(sorted(p.name for p in backup.folder(self.db).iterdir()), [backup.PASSWORD_NAME, backup.LOCK_NAME, backup.STATE_NAME])

    def test_a_failure_is_kept_without_content(self):
        self.setup_backup()
        shutil.rmtree(self.repo)
        run = self.nightly()
        self.assertFalse(run['ok'])
        self.assertEqual(backup.status(self.config, self.db)['last_failure']['kind'], 'nightly')
        self.assertNotIn(str(self.tmp), json.dumps(backup.load_state(self.db)))

    def step(self, when):
        return [(r['kind'], r['ok']) for r in backup.step(self.config_path, when, dt.timezone.utc)]

    def snapshots(self):
        return backup.Restic(str(self.repo), backup.folder(self.db) / backup.PASSWORD_NAME).snapshots('nightly')

    def test_a_lock_a_killed_restic_left_goes_before_the_next_run(self):
        self.setup_backup()
        (self.repo / 'lock').write_text('left by a power cut')
        self.assertEqual(self.step(NOW.replace(hour=3)), [('nightly', True), ('check', True)])
        self.assertFalse((self.repo / 'lock').exists())
        self.assertIsNone(backup.status(self.config, self.db)['last_failure'])

    def test_no_lock_is_touched_while_a_run_of_ours_is_busy(self):
        self.setup_backup()
        order = []
        real = FakeRestic.run

        def run(restic, *args, **extra):
            order.append((args[0], 'start'))
            if args[0] == 'backup':
                time.sleep(.2)
            try:
                return real(restic, *args, **extra)
            finally:
                order.append((args[0], 'end'))
        with patch.object(FakeRestic, 'run', run):
            other = threading.Thread(target=backup.check, args=(self.config_path, NOW))
            first = threading.Thread(target=self.nightly)
            first.start()
            while ('backup', 'start') not in order:
                time.sleep(.01)
            other.start()
            first.join()
            other.join()
        steps = [name for name, state in order if state == 'start']
        self.assertEqual([order[i] for i in range(0, len(order), 2)], [(n, 'start') for n in steps])  # never two at once
        self.assertEqual([order[i][0] for i in range(1, len(order), 2)], steps)
        self.assertEqual(steps[:2], ['unlock', 'backup'])
        self.assertEqual(steps.index('unlock', 1), steps.index('prune') + 1)  # the check's, after the night's last step

    def test_a_clean_up_that_fails_neither_hides_the_snapshot_nor_repeats_it(self):
        self.setup_backup()
        with patch.object(FakeRestic, 'forget', side_effect=backup.BackupError('restic forget failed (exit 11)')):
            self.assertEqual(self.step(NOW.replace(hour=3)), [('nightly', True), ('check', True)])
            self.assertEqual(self.step(NOW.replace(hour=3, minute=10)), [])
        state = backup.status(self.config, self.db)
        self.assertEqual((state['nightly']['ok'], state['last_failure']['kind']), (True, 'clean-up'))
        self.assertEqual(len(self.snapshots()), 1)

    def test_a_failed_night_waits_hours_and_longer_each_time(self):
        self.setup_backup()
        start, tries = NOW.replace(hour=3), []
        with patch.object(FakeRestic, 'broken', 1):
            for minutes in range(0, 5 * 24 * 60, 10):
                if self.step(start + dt.timedelta(minutes=minutes)):
                    tries.append(minutes // 60)
        # 03:00 and 05:00 the first night, then once a night; after 3 days without one also by day, 12 hours apart
        self.assertEqual(tries, [0, 2, 24, 48, 72, 84, 96, 108])
        self.assertEqual(self.step(start + dt.timedelta(days=5)), [('nightly', True), ('check', True)])
        self.assertEqual(backup.load_state(self.db)['failed'], {})

    def test_three_days_without_a_backup_bring_one_to_do_and_the_next_backup_closes_it(self):
        self.setup_backup()
        start = NOW.replace(hour=3)
        made = lambda when: self.store.backup_card('work', backup_watch.check(True, backup.load_state(self.db), when))

        def cards():
            with self.store.connect() as db:
                rows = [tuple(r) for r in db.execute('SELECT title,body,status FROM suggestions')]  # sealed: compared once read
            return [r for r in rows if r[0] == 'Your backup needs a look']
        self.assertFalse(made(start))  # nothing known yet
        self.step(start)
        with patch.object(FakeRestic, 'broken', 1):
            days = []
            for hours in range(24, 9 * 24):
                when = start + dt.timedelta(hours=hours)
                self.step(when)
                if made(when):
                    days.append(hours / 24)
        self.assertEqual(len(days), 1)
        self.assertGreaterEqual(days[0], 3)
        self.assertLess(days[0], 4)
        [(_, body, status)] = cards()
        self.assertEqual(status, 'pending')
        self.assertIn('the disk may be full or unplugged', body)
        self.assertNotIn('exit', body)
        self.assertEqual(self.step(start + dt.timedelta(days=10)), [('nightly', True)])  # the monthly check ran on day 0
        self.assertFalse(made(start + dt.timedelta(days=10)))
        self.assertEqual([c[2] for c in cards()], ['completed'])
        self.assertEqual(self.step(start + dt.timedelta(days=backup.CHECK_DAYS)), [('nightly', True), ('check', True)])  # not put off

    def test_a_computer_that_was_only_off_brings_no_to_do(self):
        self.setup_backup()
        self.step(NOW.replace(hour=3))
        with patch.object(FakeRestic, 'broken', 1):
            self.step(NOW.replace(hour=3) + dt.timedelta(days=1))
        self.assertIsNone(backup_watch.check(True, backup.load_state(self.db), NOW + dt.timedelta(days=20)))
        self.assertEqual(backup_watch.check(False, {}, NOW), {'status': 'off'})

    def test_a_file_gone_since_it_was_listed_is_skipped_and_an_unreadable_one_is_named(self):
        self.setup_backup()
        gone, closed = self.space / 'memory/page.html', self.space / 'memory/closed.md'
        gone.write_text('a page the agent rewrites\n')
        closed.write_text('left by a container\n')
        listed = moving.plan(self.config_path, self.space, self.claw)
        gone.unlink()
        real = open

        def opened(path, *args, **extra):
            if str(path) == str(closed):
                raise PermissionError(13, 'Permission denied', str(path))
            return real(path, *args, **extra)
        with patch.object(moving, 'plan', lambda *a, **k: listed), patch.object(moving, 'open', opened, create=True):
            run = self.nightly()
        self.assertEqual((run['ok'], run['unreadable']), (True, 1))
        [snapshot] = self.snapshots()
        inside = self.repo / 'snaps' / snapshot['id'] / snapshot['paths'][0].lstrip('/')
        self.assertEqual(json.loads((inside / 'meta/backup.json').read_text())['unreadable'], ['workspace/memory/closed.md'])
        self.assertTrue((inside / 'export/workspace/USER.md').is_file())
        self.assertNotIn('closed', json.dumps(backup.load_state(self.db)))  # the state names no file

    def test_a_file_that_goes_while_it_is_packed_is_skipped_too(self):
        self.setup_backup()
        gone = self.space / 'memory/page.html'
        reachable, real_link = moving.reachable, os.link

        def seen(kind, path, entry, unreadable):  # there when it is looked at, gone right after
            found = reachable(kind, path, entry, unreadable)
            if path == gone:
                gone.unlink()
            return found

        def link(source, target, **extra):  # the workspace on another file system
            if str(source).startswith(str(self.space)):
                raise OSError(errno.EXDEV, 'Invalid cross-device link')
            return real_link(source, target, **extra)
        for name, links in (('linked', real_link), ('copied', link)):
            gone.write_text('a page the agent rewrites\n')
            with self.subTest(name), patch.object(moving, 'reachable', seen), patch.object(backup.os, 'link', links):
                run = self.nightly()
                self.assertTrue(run['ok'], run.get('error'))
                inside = self.inside(self.snapshots()[-1])
                self.assertEqual([p for p in inside.rglob('page.html')], [])
                self.assertTrue(list(inside.rglob('USER.md')))

    def inside(self, snapshot):
        return self.repo / 'snaps' / snapshot['id'] / snapshot['paths'][0].lstrip('/')

    def test_a_copy_made_before_a_change_that_goes_while_they_are_listed_is_skipped(self):
        import retention
        self.setup_backup()
        gone = self.data / 'events-before-update-20261001.sqlite'
        with patch.object(retention, 'backup_copies', lambda *a, **k: [gone]):
            run = self.nightly()
        self.assertTrue(run['ok'], run.get('error'))
        self.assertEqual(run['before_change'], 0)

    def other_file_system(self):
        """The workspace on another file system than the backup's folder: no hard links from it."""
        real, space = os.link, str(self.space)

        def link(source, target, **extra):
            if str(source).startswith(space):
                raise OSError(errno.EXDEV, 'Invalid cross-device link')
            return real(source, target, **extra)
        return patch.object(backup.os, 'link', link)

    def test_a_sparse_file_on_another_file_system_is_staged_with_its_holes(self):
        self.setup_backup()
        big = self.space / 'disk.img'
        big.write_bytes(b'')
        os.truncate(big, 1 << 30)
        place, staged = backup.folder(self.db) / 'snapshot', {}
        real = FakeRestic.backup

        def look(restic, paths, tags, cwd=None):  # looked at, not copied into the made-up repository
            copy = place / 'copies/workspace/disk.img'
            found = copy.stat()
            staged.update(size=found.st_size, blocks=found.st_blocks)
            copy.unlink()
            return real(restic, paths, tags, cwd)
        with self.other_file_system(), patch.object(FakeRestic, 'backup', look):
            run = self.nightly()
        self.assertTrue(run['ok'], run.get('error'))
        self.assertEqual(staged['size'], 1 << 30)
        self.assertLess(staged['blocks'] * 512, 1 << 20)

    def test_what_does_not_fit_on_the_disk_stops_before_anything_is_copied(self):
        self.setup_backup()
        disk = shutil.disk_usage(self.tmp)._replace(free=1 << 20)
        with patch.object(backup.shutil, 'disk_usage', return_value=disk), patch.object(backup, '_farm_entry') as copied:
            run = self.nightly()
        copied.assert_not_called()
        self.assertFalse(run['ok'])
        self.assertRegex(run['needs'], r'^1\.[12] GB$')
        self.assertEqual(run['error'], f'Not enough free disk space for this backup. It needs about {run["needs"]} free.')
        self.assertFalse((backup.folder(self.db) / 'snapshot').exists())
        failure = backup.status(self.config, self.db)['last_failure']
        self.assertEqual((failure['error'], failure['needs']), (run['error'], run['needs']))
        found = {'status': 'needs', 'key': 'x', 'error': run['error'], 'needs': run['needs']}
        self.assertIn(run['error'], backup_watch.card(found)[1])

    def test_a_repository_on_the_same_disk_needs_room_to_grow_too(self):
        self.setup_backup()
        self.assertTrue(self.nightly()['ok'])
        state = backup.load_state(self.db)
        state['nightly']['stored'] = 10 << 30
        (backup.folder(self.db) / backup.STATE_NAME).write_text(json.dumps(state))
        disk = shutil.disk_usage(self.tmp)._replace(free=9 << 30)
        pruned = []
        with patch.object(backup.shutil, 'disk_usage', return_value=disk), patch.object(backup, '_farm_entry') as copied, \
                patch.object(FakeRestic, 'prune', lambda restic, repack=None: pruned.append(repack)):
            run = self.nightly()
        copied.assert_not_called()
        self.assertEqual((run['ok'], run['needs']), (False, '12.1 GB'))
        self.assertEqual(pruned, ['0'])  # room for the next try, without writing anything
        elsewhere = {**self.config, 'backup': {'on': True, 'repository': 'sftp:sam@nas.example:/backup'}}
        with patch.object(backup.shutil, 'disk_usage', return_value=disk):
            backup._room(elsewhere, self.db, [], self.tmp)  # not on this computer: only the copies count

    def test_a_disk_that_fills_up_while_it_copies_stops_the_run_and_its_copies_go(self):
        self.setup_backup()
        real, asked = shutil.disk_usage(self.tmp), []

        def usage(path):
            asked.append(path)
            return real._replace(free=1 << 40 if len(asked) < 4 else 1 << 20)
        with patch.object(backup.shutil, 'disk_usage', usage):
            run = self.nightly()
        self.assertEqual((run['ok'], 'needs' in run, len(asked)), (False, True, 4))
        self.assertFalse((backup.folder(self.db) / 'snapshot').exists())
        self.assertEqual(self.snapshots(), [])

    def test_a_restart_while_the_copies_are_cleared_does_not_lose_the_night(self):
        self.setup_backup()
        night = NOW.replace(hour=3)
        with patch.object(backup, '_clear', side_effect=SystemExit), self.assertRaises(SystemExit):
            backup.nightly(self.config_path, night, workspace=self.space, openclaw_home=self.claw)
        self.assertTrue(backup.load_state(self.db)['nightly']['ok'])
        self.assertTrue(backup.clear_leftover(self.config))
        self.assertEqual(self.step(night + dt.timedelta(minutes=10)), [])  # not a second one the same night
        self.assertEqual(len(self.snapshots()), 1)

    def test_a_large_database_goes_in_as_pieces_and_a_spot_changed_changes_one_piece(self):
        original = os.urandom(backup.PIECE * 2001 + 77)
        for changed in (False, True):
            path = self.tmp / f'copies-{changed}' / 'data/events.sqlite'
            path.parent.mkdir(parents=True)
            path.write_bytes(original[:50] + bytes([original[50] ^ 1]) + original[51:] if changed else original)
            self.assertEqual(backup._cut(path), len(original))
            self.assertFalse(path.exists())
        first, second = ({p.relative_to(root): p.read_bytes() for p in root.rglob('*') if p.is_file()}
                         for root in (self.tmp / 'copies-False', self.tmp / 'copies-True'))
        self.assertEqual(len(first), 2002)
        self.assertEqual([str(p) for p in first if first[p] != second[p]], ['data/events.sqlite.pieces/000000/000'])
        backup._join(self.tmp / 'copies-False', {'data/events.sqlite': len(original)})
        self.assertEqual([p.name for p in path.parents[2].joinpath('copies-False/data').iterdir()], ['events.sqlite'])
        self.assertEqual((self.tmp / 'copies-False/data/events.sqlite').read_bytes(), original)
        next((self.tmp / 'copies-True').rglob('001')).unlink()
        with self.assertRaisesRegex(backup.BackupError, 'not complete'):
            backup._join(self.tmp / 'copies-True', {'data/events.sqlite': len(original)})

    def test_the_service_only_waits_while_a_snapshot_is_put_together(self):
        """Every file searched for keys, copied, cut and shredded: done in the service, every page waits beside it."""
        def here(*_):
            raise AssertionError('in the service itself')
        self.setup_backup()
        live = (self.space / 'USER.md').read_bytes()
        with patch.object(backup, 'CUT_FROM', 1):
            self.assertTrue(self.nightly()['ok'])
        there = self.contents()
        with patch.object(apart, 'run', self.in_a_program), patch.dict(backup.APART, lay_out=here, clear=here), \
                patch.object(backup, '_clear_here', here), patch.object(moving, 'plan', here):
            self.assertTrue(self.nightly()['ok'])
        self.assertFalse((backup.folder(self.db) / 'snapshot').exists())
        self.assertEqual((self.space / 'USER.md').read_bytes(), live)
        self.assertEqual({p for p in self.contents() if 'copies/' not in p}, {p for p in there if 'copies/' not in p})  # small ones aren't cut in the second

    def contents(self):
        """The files of the newest snapshot, by name."""
        newest = max((p for p in (self.repo / 'snaps').iterdir() if p.is_dir()), key=lambda p: p.stat().st_mtime_ns)
        return {p.relative_to(newest).as_posix() for p in newest.rglob('*') if p.is_file()}

    def test_what_fails_in_the_program_is_noted_as_before(self):
        self.setup_backup()
        with patch.object(apart, 'run', self.in_a_program):
            for answer, error, needs in (({'needs': '45.2 GB'}, str(backup.NoRoom('45.2 GB')), '45.2 GB'), ({'backup_error': 'Told'}, 'Told', None),
                                         ({'error': 'FileNotFoundError'}, 'FileNotFoundError', None), (None, 'stopped (3)', None)):
                program = f'import os, sys; sys.stdin.buffer.readline(); print({json.dumps(answer)!r} if {answer!r} else ""); sys.stdout.flush(); os._exit({0 if answer else 3})'
                with self.subTest(error), self.program(program):
                    run = self.nightly()
                self.assertEqual((run['ok'], run['error'], run.get('needs')), (False, error, needs))
                self.assertFalse((backup.folder(self.db) / 'snapshot').exists())
            self.assertEqual(self.snapshots(), [])
            self.assertTrue(self.nightly()['ok'])

    def program(self, code):
        """The snapshot's program replaced by `code`."""
        real = subprocess.Popen
        return patch.object(apart.subprocess, 'Popen', lambda line, **more: real([sys.executable, '-c', code] if 'machine.backup.apart' in line else line, **more))

    def test_killed_half_way_is_a_failed_night_never_half_a_snapshot(self):
        """The kernel out of memory, with some copies made: nothing goes into the repository."""
        self.setup_backup()
        half = ("import json, os, signal, sys; from pathlib import Path; from machine.backup import core; "
                "given = json.loads(sys.stdin.buffer.readline()); given[0] == 'lay_out' or os._exit(3); "
                "core._lay_out(*given[1:]); assert any(Path(given[2], 'copies').rglob('*.sqlite')); print(json.dumps({'done': {}}), flush=True); os.kill(os.getpid(), signal.SIGKILL)")
        with patch.object(apart, 'run', self.in_a_program), self.program(half):
            run = self.nightly()
        self.assertEqual((run['ok'], run['error']), (False, 'stopped (-9)'))
        self.assertEqual(self.snapshots(), [])
        self.assertFalse((backup.folder(self.db) / 'snapshot').exists())

    def test_the_program_is_told_where_things_are_and_nothing_secret(self):
        self.setup_backup()
        real, started = subprocess.Popen, []

        def popen(line, **more):
            started.append((line, more['env']))
            return real(line, **more)
        with patch.dict(os.environ, {'SOME_API_KEY': CANARY, 'RESTIC_PASSWORD': CANARY}), patch.object(apart, 'run', self.in_a_program), \
                patch.object(apart.subprocess, 'Popen', popen):
            self.assertTrue(self.nightly()['ok'])
        self.assertEqual(len(started), 2)
        for line, env in started:
            self.assertEqual(line, [sys.executable, '-m', 'machine.backup.apart'])
            self.assertEqual((env['HOME'], CANARY in str(env)), (os.environ['HOME'], False))
            self.assertLessEqual(set(env), apart.PLACES)

    @unittest.skipUnless(sys.platform == 'linux', 'Linux: its own memory ceiling')
    def test_past_its_own_memory_the_night_fails(self):
        self.setup_backup()
        greedy = ("from machine.backup import apart, core; core.APART['lay_out'] = lambda *given: len(bytearray(1 << 30)); "
                  "apart.os.sysconf = lambda name: 1; apart.main()")
        with patch.object(apart, 'run', self.in_a_program), self.program(greedy):
            run = self.nightly()
        self.assertEqual((run['ok'], run['error'], self.snapshots()), (False, 'MemoryError', []))

    def test_a_backup_made_by_the_program_restores(self):
        self.made_by_the_program_and_restored()

    def test_only_an_export_has_somebody_waiting(self):
        for work, lowest, nice in (('lay_out', 1, 0), ('clear', 1, 0), ('export', 0, 1)):
            with self.subTest(work), patch.object(apart, 'sys') as system, patch.object(apart, '_limit'), patch.object(apart.threading, 'Thread'), \
                    patch.object(apart.child_oom, 'raise_score'), patch.object(apart.child_oom, 'lowest_priority') as low, \
                    patch.object(os, 'nice', create=True) as behind, patch.object(os, '_exit'), patch.dict(backup.APART, {work: lambda: 1}):
                system.stdin.buffer.readline.return_value = json.dumps([work]).encode()
                apart.main()
                self.assertEqual((low.call_count, behind.call_count), (lowest, nice))
                system.stdout.write.assert_called_once_with('{"done": 1}')

    def test_where_no_program_can_start_the_service_does_it(self):
        self.setup_backup()
        with patch.object(apart, 'run', self.in_a_program), patch.object(apart.subprocess, 'Popen', side_effect=OSError):
            self.assertTrue(self.nightly()['ok'])
        self.assertEqual(len(self.snapshots()), 1)

    def test_the_program_ends_with_the_service(self):
        still_going = "import time; from machine.backup import apart, core; core.APART['clear'] = lambda place: time.sleep(60); apart.main()"
        child = subprocess.Popen([sys.executable, '-c', still_going], stdin=subprocess.PIPE, cwd=Path(backup.__file__).parents[2])
        self.addCleanup(child.kill)
        child.stdin.write(b'["clear", "x"]\n')
        child.stdin.flush()
        with self.assertRaises(subprocess.TimeoutExpired):
            child.wait(2)
        child.stdin.close()
        self.assertEqual(child.wait(10), 1)

    def test_old_data_is_pruned_once_a_week(self):
        self.setup_backup()
        pruned = []
        with patch.object(FakeRestic, 'prune', lambda restic, repack=None: pruned.append(day)):
            for day in range(15):
                self.assertEqual(self.step(NOW.replace(hour=3) + dt.timedelta(days=day))[0], ('nightly', True))
        self.assertEqual(pruned, [0, 7, 14])

    def test_the_check_restores_only_what_it_reads(self):
        self.setup_backup()
        self.assertTrue(self.nightly()['ok'])
        restored, real = [], FakeRestic.restore

        def restore(restic, snapshot, target, include=None):
            restored.append((snapshot.rpartition('/snapshot/')[2], include))
            return real(restic, snapshot, target, include)
        with patch.object(FakeRestic, 'restore', restore):
            self.assertTrue(backup.check(self.config_path, NOW)['ok'])
            self.assertEqual(restored, [('meta', None), ('copies/data', '/events.sqlite')])
            disk = shutil.disk_usage(self.tmp)._replace(free=1 << 20)
            with patch.object(backup.shutil, 'disk_usage', return_value=disk):
                self.assertIn('Not enough free disk space', backup.check(self.config_path, NOW)['error'])
        self.assertEqual(len(restored), 3)  # the database wasn't brought back

    def test_only_what_is_really_written_counts_toward_the_room_it_needs(self):
        other = self.space / 'disk.img'
        other.write_bytes(b'')
        os.truncate(other, 1 << 40)
        full = self.space / 'full.bin'
        full.write_bytes(b'x' * (1 << 20))
        items = [('file', other, 'workspace/disk.img'), ('file', full, 'workspace/full.bin')]
        self.assertEqual(backup.to_copy(items, self.tmp), 0)  # linked: nothing is written
        self.assertEqual(backup.to_copy([('db', full, 'data/full.sqlite')], self.tmp), 1 << 20)  # a database is always copied
        if Path('/dev').is_dir():  # another file system: the holes cost nothing
            self.assertGreaterEqual(backup.to_copy(items, '/dev'), 1 << 20)
            self.assertLess(backup.to_copy(items, '/dev'), 2 << 20)

    def leftover(self):
        """What a run killed half way leaves: links to live files, copies and meta."""
        place = backup.folder(self.db) / 'snapshot'
        for name in ('export/workspace', 'copies/data', 'meta'):
            (place / name).mkdir(parents=True)
        os.link(self.space / 'USER.md', place / 'export/workspace/USER.md')
        shutil.copyfile(self.db, place / 'copies/data/events.sqlite')
        (place / 'meta/journal.json').write_text('{}')
        return place

    def test_what_a_killed_run_left_goes_at_the_next_start_and_live_files_stay(self):
        self.setup_backup()
        place, before = self.leftover(), (self.space / 'USER.md').read_bytes()
        checked = place.with_name('check-abc') / 'copies'
        checked.mkdir(parents=True)
        self.assertTrue(backup.clear_leftover(self.config))
        self.assertFalse(place.exists() or checked.parent.exists())
        self.assertEqual((self.space / 'USER.md').read_bytes(), before)
        self.assertEqual((self.space / 'USER.md').stat().st_nlink, 1)
        self.assertFalse(backup.clear_leftover(self.config))  # nothing left
        self.assertFalse(backup.clear_leftover({}))  # never raises

    def test_a_backup_that_runs_is_never_cleared_away(self):
        self.setup_backup()
        place = self.leftover()
        with backup._alone(self.db, backup.restic_for(self.db, self.config)):
            self.assertFalse(backup.clear_leftover(self.config))
            self.assertTrue((place / 'copies/data/events.sqlite').is_file())
        self.assertTrue(backup.clear_leftover(self.config))

    def test_two_keys_with_one_name_never_write_over_each_other(self):
        first, second, target = self.space / 'a.token', self.space / 'b.token', self.tmp / 'farm/token'
        first.write_text('first')
        second.write_text('second')
        self.assertFalse(backup._farm_entry(first, target))
        self.assertTrue(backup._farm_entry(second, target))
        self.assertEqual((first.read_text(), target.read_text()), ('first', 'second'))

    def test_a_missing_database_still_fails(self):
        self.setup_backup()
        extra = self.data / 'extra.sqlite'
        with closing(sqlite3.connect(extra)) as db:
            db.execute('CREATE TABLE t(a)')
        listed = moving.plan(self.config_path, self.space, self.claw)
        extra.unlink()
        with patch.object(moving, 'plan', lambda *a, **k: listed):
            self.assertFalse(self.nightly()['ok'])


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

    def test_it_names_the_command_that_installs_restic_here(self):
        from machine.app import backup_settings
        self.assertEqual(backup_settings.install_command('darwin'), 'brew install restic')
        self.assertEqual(backup_settings.install_command('win32'), 'winget install restic.restic')
        for found, said in (('pacman', 'sudo pacman -S restic'), ('apt', 'sudo apt install restic'), (None, '')):
            with patch.object(backup_settings.shutil, 'which', side_effect=lambda tool, found=found: tool == found):
                self.assertEqual(backup_settings.install_command('linux'), said)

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


@unittest.skipUnless(HAS_OPENSSL, 'openssl not installed')
class Pieces(Restore):
    """The whole restore again, with every database in pieces."""
    def setUp(self):
        super().setUp()
        cut = patch.object(backup, 'CUT_FROM', 1)
        cut.start()
        self.addCleanup(cut.stop)

    def test_the_check_reads_a_database_in_pieces(self):
        self.setup_backup()
        self.assertTrue(self.nightly()['ok'])
        self.assertTrue(list(self.repo.rglob('events.sqlite.pieces')))
        self.assertFalse(list(self.repo.rglob('events.sqlite')))
        self.assertEqual(backup.check(self.config_path, NOW)['messages'], 3)


@unittest.skipUnless(HAS_OPENSSL and HAS_RESTIC or os.environ.get('THE_MACHINE_NEEDS_RESTIC'), 'openssl or restic not installed')  # CI has both
class RealRestic(Machine):
    """The same restore with restic itself: a real repository, encrypted with the password the key derives."""
    restic = backup.Restic

    def setUp(self):
        super().setUp()
        os.environ['RESTIC_CACHE_DIR'] = str(self.tmp / 'cache')
        cut = patch.object(backup, 'CUT_FROM', 1)  # databases in pieces, as large ones go in
        cut.start()
        self.addCleanup(cut.stop)

    def test_a_backup_made_by_the_program_restores_with_restic(self):
        self.made_by_the_program_and_restored()

    def test_restore_with_restic(self):
        key = self.setup_backup()['key']
        self.assertTrue(self.nightly()['ok'])
        self.after_the_snapshot()
        self.assertTrue(backup.push_journal(self.config_path, NOW)['ok'])
        done = self.restore(key)
        self.assertEqual({k: v for k, v in done['applied'].items() if v}, {'people': 1, 'facts': 1, 'events': 1, 'connections': 1, 'revoked': 2})
        _, store = self.restored()
        self.assertEqual({e['source_id'] for e in store.events(['work'], limit=10)} & {'m1', 'm3'}, {'m3'})
        self.assertNotIn(CANARY.encode(), files_of(self.repo))
        self.assertTrue(backup.check(self.config_path, NOW)['ok'])

    def test_a_restic_killed_half_way_does_not_stop_the_next_nights(self):
        self.setup_backup()
        self.assertTrue(self.nightly()['ok'])
        restic = backup.restic_for(self.db, self.config)
        big = self.tmp / 'big'
        big.write_bytes(os.urandom(64 * 1024 * 1024))
        proc = subprocess.Popen(['restic', '--limit-upload', '512', 'backup', str(big)], env=restic.env(), stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL)
        def locked():  # restic writes a lock under a '-tmp-' name first, which holds nobody back
            return any('-tmp-' not in p.name for p in (self.repo / 'locks').iterdir())
        for _ in range(600):
            if locked():
                break
            time.sleep(.05)
        proc.send_signal(signal.SIGKILL)
        proc.wait()
        self.assertTrue(locked())
        with self.assertRaises(backup.BackupError):
            restic.forget('nightly', '--keep-last', '9')
        night = NOW.replace(hour=3) + dt.timedelta(days=2)
        runs = backup.step(self.config_path, night, dt.timezone.utc)
        self.assertEqual([(r['kind'], r['ok'], r.get('error')) for r in runs], [('nightly', True, None), ('check', True, None)])
        self.assertEqual(backup.step(self.config_path, night + dt.timedelta(minutes=10), dt.timezone.utc), [])
        self.assertEqual(list((self.repo / 'locks').iterdir()), [])


if __name__ == '__main__':
    unittest.main()
