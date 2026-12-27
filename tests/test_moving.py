"""Export and import: what moves, what stays behind, and that keys only travel encrypted."""
import base64
import io
import math
import os
import json
import shutil
import subprocess
import sqlite3
import sys
import tarfile
import zipfile
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

from machine import message_seal
from machine.export import moving

HAS_OPENSSL = shutil.which('openssl') is not None


class Moving(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        patcher = patch.object(moving, 'own_connectors', return_value=[])
        patcher.start()
        self.addCleanup(patcher.stop)
        self.data = self.tmp / 'hosted/data'
        self.data.mkdir(parents=True)
        db = sqlite3.connect(self.data / 'events.sqlite')
        db.execute('CREATE TABLE events(id TEXT, title TEXT)')
        db.execute("INSERT INTO events VALUES ('e1', 'Example subject')")
        db.commit()
        db.close()
        for name, text in (('slack.env', 'SLACK_TOKEN=xoxb-example\n'), ('owner-token', 'owner-example'),
                           ('machine-token', 'hosted-example'), ('events-old.sqlite.bak', 'old copy'),
                           ('notes.txt', 'kept as data'), ('tailnet-proxy-key', 'caddy-example'), ('local-sessions.json', '{"digest": 1}')):
            (self.data / name).write_text(text)
        self.config = self.data / 'config.json'
        self.config.write_text(json.dumps({
            'database': str(self.data / 'events.sqlite'),
            'credentials': {'slack': str(self.data / 'slack.env'), 'google-broker': str(self.data / 'machine-token')},
            'google_broker': {'url': 'https://broker.example.test'}, 'manage_url': 'https://manage.example.test',
            'needs_you_file': str(self.data / 'needs-you.json'), 'enrichment': {'enabled': False, 'by': 'hosting'},
            'accounts': [{'id': 'work-gmail', 'service': 'gmail', 'transport': 'broker'},
                         {'id': 'slack', 'service': 'slack', 'transport': 'api', 'credential': 'slack'}]}))
        self.space = self.tmp / 'hosted/workspace'
        (self.space / 'memory').mkdir(parents=True)
        (self.space / 'tools/personal-assistant').mkdir(parents=True)
        (self.space / 'USER.md').write_text('About the owner\n')
        (self.space / 'memory/today.md').write_text('A note\n')
        (self.space / 'tools/personal-assistant/assistant.py').write_text('app code')
        self.claw = self.tmp / 'hosted/openclaw'
        (self.claw / 'credentials').mkdir(parents=True)
        (self.claw / 'openclaw.json').write_text(json.dumps({'channels': {'telegram': {'enabled': True, 'botToken': '123:example'}},
                                                             'commands': {'ownerAllowFrom': ['tg:1000']}}))
        (self.claw / 'credentials/relay.secret').write_text('relay-example')
        self.out = self.tmp / 'out'

    def export(self, passphrase=None, keys=False):
        path, manifest = moving.export(self.config, self.out, passphrase=passphrase, workspace=self.space,
                                       openclaw_home=self.claw, source='hosted', keys=keys)
        self.code = passphrase or manifest.get('code')
        return path, manifest

    def files(self, path):
        """{name: bytes} of an export, opened with its code or passphrase."""
        plain = self.tmp / 'opened.tar.gz'
        proc, stream, _ = moving._decrypted(path, self.code)
        plain.write_bytes(stream.read())
        moving._done(proc, stream)
        with tarfile.open(plain, 'r:gz') as archive:
            found = {m.name: archive.extractfile(m).read() for m in archive.getmembers() if m.isfile()}
        plain.unlink()
        return found

    def names(self, path):
        return set(self.files(path)), None

    def read(self, path, name):
        return self.files(path)[name].decode()

    def target(self):
        local = self.tmp / 'local'
        return local / 'data/config.json', local / 'workspace', local / 'openclaw'

    def test_without_a_passphrase_no_key_leaves(self):
        path, manifest = self.export()
        self.assertTrue(path.name.endswith('.tar.gz.enc'))  # always encrypted, with an export code made for it
        self.assertEqual(manifest['format'], 4)
        self.assertTrue(path.read_bytes().startswith(b'TMEX0004'))
        self.assertRegex(manifest['code'], rf'^([{moving.CODE}]{{4}}-){{8}}[{moving.CODE}]{{4}}$')
        self.assertGreaterEqual(len(manifest['code'].replace('-', '')) * math.log2(len(set(moving.CODE))), 160)
        self.assertNotIn(b'Example subject', path.read_bytes())
        names, _ = self.names(path)
        self.assertIn('data/events.sqlite', names)
        self.assertIn('data/notes.txt', names)
        self.assertIn('workspace/USER.md', names)
        self.assertIn('workspace/memory/today.md', names)
        self.assertFalse([n for n in names if n.startswith(('secrets/', 'workspace/tools'))])
        self.assertNotIn('data/events-old.sqlite.bak', names)
        blob = b''.join(self.files(path).values())
        self.assertNotIn(manifest['code'].encode(), blob)  # the code is never in the archive
        for secret in (b'xoxb-example', b'owner-example', b'hosted-example', b'123:example', b'relay-example', b'caddy-example'):
            self.assertNotIn(secret, blob)
        self.assertEqual(manifest['telegram'], {'enabled': True, 'owner_allow_from': ['tg:1000']})
        self.assertFalse(manifest['includes_keys'])
        self.assertTrue(any('sign in to Google again' in line for line in manifest['reconnect']))
        self.assertTrue(any(line.startswith('slack:') for line in manifest['reconnect']))
        self.assertIn('assistant import', self.read(path, 'README.txt'))

    @unittest.skipUnless(HAS_OPENSSL, 'openssl not installed')
    def test_obsidian_headless_own_store_never_leaves(self):
        # its sign-in, vault keys and sync state, even where XDG_CONFIG_HOME puts it in the data folder or the workspace,
        # also when XDG_CONFIG_HOME at setup isn't the one at export, or a copy of the store has another name
        elsewhere = self.tmp / 'other-config'
        for store, config_home in ((self.data / 'xdg' / 'obsidian-headless', self.data / 'xdg'),
                                   (self.space / '.config-here' / 'obsidian-headless', elsewhere),
                                   (self.data / 'Obsidian-Headless', elsewhere),
                                   (self.space / 'old-sync-copy', elsewhere)):
            (store / 'sync' / 'v1').mkdir(parents=True)
            (store / 'auth_token').write_text('ob-token-example')
            (store / 'sync' / 'v1' / 'config.json').write_text('{"encryptionKey": "ob-key-example", "encryptionSalt": "s"}')
            (store / 'sync' / 'v1' / 'state.db').write_bytes(b'ob-state-example')
            with patch.dict(os.environ, {'XDG_CONFIG_HOME': str(config_home)}), \
                    patch('machine.sources.obsidian_local.sys.platform', 'linux'):
                planned = moving.plan(self.config, self.space, self.claw)
                self.assertFalse([p for _, p, _ in planned if p.resolve().is_relative_to(store.resolve())], store)
                path, _ = self.export(keys=True, passphrase='a long passphrase for this test')
            blob = b''.join(self.files(path).values())
            for secret in (b'ob-token-example', b'ob-key-example', b'ob-state-example'):
                self.assertNotIn(secret, blob, store)
            self.assertIn(b'A note', blob)  # the rest of the workspace still comes
            shutil.rmtree(self.out, ignore_errors=True)
            shutil.rmtree(store)
        (self.space / 'sync' / 'notes').mkdir(parents=True)  # a config.json without keys is the owner's own file
        (self.space / 'sync' / 'notes' / 'config.json').write_text('{"theme": "dark"}')
        self.assertFalse(moving.ob_store_file(self.space / 'sync' / 'notes' / 'config.json'))

    @unittest.skipUnless(HAS_OPENSSL, 'openssl not installed')
    def test_browser_history_and_its_pairings_never_leave(self):
        import machine.main as machine_main
        from machine.sources import browser_history as bh
        from machine.runs import preparation_state
        database = self.data / 'events.sqlite'
        database.unlink()
        store = machine_main.Store(database)
        account = {'id': 'browser', 'service': 'browser', 'transport': 'extension', 'boundary': 'personal:browser'}
        config = json.loads(self.config.read_text())
        config['accounts'].append(account)
        self.config.write_text(json.dumps(config))
        device, token, _, _ = bh.pair(store, config, bh.new_code(store, 'browser'), 'Chrome')
        visit = {'id': 'o1', 'op': 'visit', 'url': 'https://www.example.com/hiking-trails', 'title': 'Hiking trails', 'at_ms': 1_796_040_000_000,
                 'transition': 'link'}
        for body in ([visit], [{**visit, 'url': 'https://www.example.com/waiting-room', 'at_ms': visit['at_ms'] + 1000}]):
            bh.accept(store, config, token, json.dumps({'ops': body + [{'id': 'o9', 'op': 'remove', 'url': 'https://www.example.com/gone', 'at_ms': 1}]}).encode(), bh.admit(store, config, token))
            if body[0]['url'].endswith('trails'):
                bh.sync(store, config, account)
        store.commit_page('slack', {}, [{'account_id': 'slack', 'source_id': 'm1', 'kind': 'slack.message', 'occurred_at': '2026-11-30T10:00:00+00:00',
                                         'title': 'Example subject', 'body': 'hello', 'metadata': {}, 'deleted': False}])
        at = '2026-11-30T10:00:00+00:00'
        message = 'Original prompt\n\nBrowser history context from an earlier version.'
        with store.connect() as db:
            preparation_state.same_start(db, {'job_id': 'two', 'message': 'Another prompt'}, at)
        transcript = self.claw / 'agents/main/sessions/fixture.jsonl'
        transcript.parent.mkdir(parents=True)
        entry = {'type': 'message', 'message': {'role': 'user', 'content': [{'type': 'text', 'text': message}]}}
        transcript.write_text(json.dumps(entry) + '\n')

        def copied():
            path, manifest = moving.export(self.config, self.out, workspace=self.space, openclaw_home=self.claw, source='hosted')
            self.code = manifest['code']
            files = self.files(path)
            data = files['data/events.sqlite']
            saved = json.loads(files['openclaw/agents/main/sessions/fixture.jsonl'])
            self.assertEqual(saved, entry)  # the owner's transcripts move intact, including historical context
            (self.tmp / 'copy.sqlite').write_bytes(data)
            with closing(sqlite3.connect(self.tmp / 'copy.sqlite')) as db:
                kinds = sorted(r[0] for r in db.execute('SELECT kind FROM events'))
                waiting = db.execute('SELECT (SELECT count(*) FROM browser_inbox)+(SELECT count(*) FROM browser_devices)'
                                     '+(SELECT count(*) FROM browser_forgotten)').fetchone()[0]
                self.assertEqual(db.execute('SELECT job_id FROM gateway_starts').fetchall(), [('two',)])
            return data, kinds, waiting, [x['what'] for x in manifest['not_exported']]

        data, kinds, waiting, left = copied()
        self.assertEqual((kinds, waiting), (['slack.message'], 0))
        self.assertNotIn(b'hiking', data.lower())
        self.assertNotIn(b'waiting-room', data)
        self.assertIn(moving.BROWSING, left)
        self.assertNotIn(token.encode(), data)
        with self.assertRaises(TypeError):
            moving.export(self.config, self.out, browsing=True)  # no way to take it along

    @unittest.skipUnless(HAS_OPENSSL, 'openssl not installed')
    def test_a_sealed_email_attachment_is_exported_opened(self):
        key = os.urandom(32)
        (self.data / message_seal.KEY_NAME).write_bytes(base64.b64encode(key) + b'\n')
        folder = self.space / 'data/assistant-attachments/job-1'
        folder.mkdir(parents=True)
        (folder / 'invoice.pdf').write_bytes(message_seal.Sealer(key).seal_bytes(b'%PDF invoice'))
        path, _ = self.export()
        self.assertEqual(self.read(path, 'workspace/data/assistant-attachments/job-1/invoice.pdf'), '%PDF invoice')
        self.assertNotIn(message_seal.KEY_NAME, ' '.join(self.names(path)[0]))

    def test_keys_kept_by_hand_stay_out_without_a_passphrase(self):
        (self.data / 'old/share/gogcli/keyring').mkdir(parents=True)
        (self.data / 'old/share/gogcli/keyring/_gogcli_key_v1_x').write_text('encrypted-example')
        (self.data / 'old/openclaw-before.json').write_text('{"gateway": {"auth": {"mode": "x"}}}')
        (self.data / 'answer.json').write_text('{"session_token": "abcdefghijklmnopqrstuvwxyz0123"}')
        (self.data / 'events.sqlite.bak-20261020').write_text('old copy')
        (self.data / 'events.pre-fix-20261020T101010Z.sqlite3').write_text('old copy')
        (self.space / 'memory/fine.md').write_text('A token is a small thing\n')
        path, _ = self.export()
        names, _ = self.names(path)
        self.assertFalse([n for n in names if 'keyring' in n or 'openclaw-before' in n or 'answer.json' in n or '.bak-' in n or '.pre-fix-' in n])
        self.assertIn('workspace/memory/fine.md', names)
        self.assertIn('data/notes.txt', names)

    def key_databases(self):
        """A linked Signal device's keys (signal-cli keeps them in a database) and a credential that is a database."""
        found = []
        for path in (self.data / 'signal/work/signal-keys/data/account.db', self.data / 'keyring/store.sqlite',
                     self.data / 'tokens.sqlite'):
            path.parent.mkdir(parents=True, exist_ok=True)
            db = sqlite3.connect(path)
            db.execute('CREATE TABLE identity(key TEXT)')
            db.execute("INSERT INTO identity VALUES ('identity-key-example')")
            db.commit()
            db.close()
            found.append(path)
        config = json.loads(self.config.read_text())
        config['credentials']['tokens'] = str(self.data / 'tokens.sqlite')
        self.config.write_text(json.dumps(config))
        return found

    def test_a_key_kept_in_a_database_is_a_key(self):
        found = self.key_databases()
        kinds = {path: kind for kind, path, _ in moving.plan(self.config, self.space, self.claw)}
        self.assertEqual([kinds[p] for p in found], ['secret', 'secret', 'secret'])
        self.assertEqual(kinds[self.data / 'events.sqlite'], 'db')

    def test_your_own_caddys_key_never_leaves_whichever_root_holds_it(self):
        # Also when a configured credential names it, so another root of the export would carry it
        config = json.loads(self.config.read_text())
        config['credentials']['caddy'] = str(self.data / 'tailnet-proxy-key')
        self.config.write_text(json.dumps(config))
        self.assertFalse([p for _, p, _ in moving.plan(self.config, self.space, self.claw) if p.name in ('tailnet-proxy-key', 'local-sessions.json')])

    @unittest.skipUnless(HAS_OPENSSL, 'openssl not installed')
    def test_a_key_database_leaves_only_with_the_keys(self):
        self.key_databases()
        path, _ = self.export()
        self.assertFalse([n for n in self.names(path)[0] if n.endswith(('account.db', 'store.sqlite', 'tokens.sqlite'))])
        self.assertNotIn(b'identity-key-example', b''.join(self.files(path).values()))
        path, _ = self.export('a long example passphrase', keys=True)
        self.assertIn('secrets/data/signal/work/signal-keys/data/account.db', self.names(path)[0])
        config_path, space, claw = self.target()
        moving.import_(path, config_path, passphrase='a long example passphrase', workspace=space, openclaw_home=claw)
        with closing(sqlite3.connect(config_path.parent / 'signal/work/signal-keys/data/account.db')) as db:
            self.assertEqual(db.execute('SELECT key FROM identity').fetchall(), [('identity-key-example',)])

    # (name, what it says, whether it is a key): by name whatever it says, by what it says whatever its name
    PEM = '-----BEGIN {} ' + 'PRIVATE KEY-----'  # split so secret scanners skip the fake header
    ENV_LINE = 'OPENAI_API_KEY' + '=' + 'abcdefghij' + '0123456789\n'  # split as PEM is
    FILLER = 'an ordinary line of a long log\n' * 90_000  # about 2.7 MB
    KEY_CASES = [
        ('.env', 'X=1\n', True), ('.env.local', 'X=1\n', True), ('.env.production', 'X=1\n', True),
        ('app.env.local', 'X=1\n', True), ('server.pem.old', 'X=1\n', True), ('tls.key.bak2', 'X=1\n', True),
        ('vault.sealed.prev', 'X=1\n', True), ('.pem', 'X=1\n', True), ('id_rsa', 'X=1\n', True), ('id_dsa', 'X=1\n', True),
        ('id_ecdsa', 'X=1\n', True), ('id_ed25519', 'X=1\n', True), ('.netrc', 'X=1\n', True), ('.pgpass', 'X=1\n', True),
        ('.git-credentials', 'X=1\n', True), ('.aws/credentials', 'X=1\n', True), ('.docker/config.json', '{}', True),
        ('.kube/config', 'X=1\n', True), ('me.pfx', 'X=1\n', True), ('me.ppk', 'X=1\n', True), ('store.jks', 'X=1\n', True),
        ('vault.kdbx', 'X=1\n', True), ('office.ovpn', 'X=1\n', True), ('id.pem.1', 'X=1\n', True), ('cert.p12.orig', 'X=1\n', True),
        ('pem.txt', PEM.format('OPENSSH') + '\nb3BlbnNzaA\n', True),
        ('rsa.md', 'Saved:\n' + PEM.format('RSA') + '\nMIIE\n', True),
        ('service.json', '{"private_key": "abcdefghijklmnopqrstuvwxyz0123"}', True),
        ('aws.ini', '[default]\naws_secret_access_key = abcdefghijklmnopqrstuvwxyz0123\n', True),
        ('netrc.txt', 'machine example.test login me password hunter2\n', True),
        ('login.txt', 'password s3cr3t!x\n', True),
        ('saved.txt', 'token: abcdefghijklmnopqrstuvwxyz0123\n', True),
        # transcripts and logs: only the forms nothing else takes (fake keys, prefixes split so secret scanners skip them)
        ('gh.jsonl', '{"text": "use ' + 'gh' + 'p_' + 'a1B2c3D4' * 4 + 'e5F6"}\n', True),
        ('ant.jsonl', '{"text": "key ' + 'sk-' + 'ant-' + 'api03-abcdefghij0123456789"}\n', True),
        ('slack.jsonl', '{"text": "' + 'xo' + 'xb-' + '1234567890-abcdefghij"}\n', True),
        ('aws.jsonl', '{"text": "' + 'AK' + 'IA' + 'ABCDEFGH23456789"}\n', True),
        ('notion.jsonl', '{"text": "' + 'nt' + 'n_' + 'abcdefghijklmnopqrstuvwxyz01"}\n', True),
        ('gitlab.jsonl', '{"text": "' + 'gl' + 'pat-' + 'abcdefghij0123456789"}\n', True),
        ('pem.jsonl', '{"text": "' + PEM.format('EC') + '\\nMHcC"}\n', True),
        ('env.jsonl', '{"text": "cat .env\\nSTRIPE_API_KEY=abcdefgh01234567\\n"}\n', True),
        ('json.jsonl', '{"text": "{\\"client_secret\\": \\"abcdefgh01234567\\"}"}\n', True),
        ('gho.jsonl', '{"text": "' + 'gh' + 'o_' + 'a1B2c3D4' * 4 + 'e5F6"}\n', True),
        ('ghs.jsonl', '{"text": "' + 'gh' + 's_' + 'a1B2c3D4' * 4 + 'e5F6"}\n', True),
        ('stripe.jsonl', '{"text": "' + 's' + 'k_live_' + 'abcdefghij0123456789"}\n', True),
        ('restricted.jsonl', '{"text": "' + 'r' + 'k_live_' + 'abcdefghij0123456789"}\n', True),
        ('google.jsonl', '{"text": "' + 'AI' + 'za' + 'Sy' + 'a1b2c3d4e5' * 3 + 'xyz"}\n', True),
        ('telegram.jsonl', '{"text": "bot ' + '123456789' + ':' + 'AA' + 'a1b2c3d4e5' * 3 + 'xyz"}\n', True),
        ('slack-app.jsonl', '{"text": "' + 'xa' + 'pp-' + '1-A0123456789-abcdefghij"}\n', True),
        ('hugging.jsonl', '{"text": "' + 'h' + 'f_' + 'abcdefghij' * 3 + 'ABCD"}\n', True),
        ('refresh.jsonl', '{"text": "{\\"refresh_token\\": \\"abcdefgh01234567\\"}"}\n', True),
        ('bot.jsonl', '{"botToken": "' + 'abcdefgh' + '01234567"}\n', True),
        ('camel.jsonl', '{"apiKey": "' + 'abcdefgh' + '01234567"}\n', True),
        ('yaml.log', 'config:\n  api_key: ' + 'abcdefgh' + '01234567\n', True),
        ('yaml.jsonl', '{"text": "cat app.yaml\\napi_key: ' + 'abcdefgh' + '01234567\\n"}\n', True),
        ('auth.jsonl', '{"text": "Authorization: Bearer abcdefghij0123456789abcd"}\n', True),
        ('big-end.log', FILLER + ENV_LINE, True), ('big-start.log', ENV_LINE + FILLER, True),
        ('README.md', '# Invoices\n\nRun it with make. It reads the inbox.\n', False),
        ('guide.md', 'Keep your private key safe and never share your password with anyone.\nPassword protected\n', False),
        ('environment.txt', 'X=1\n', False), ('big-plain.log', FILLER, False), ('chat-plain.jsonl', '{"text": "hello"}\n', False),
        ('my.key.notes.md', 'X=1\n', False), ('report.env.pdf', 'X=1\n', False),
        ('.env.example', 'API_KEY=\n', False), ('.env.sample', 'API_KEY=\n', False),
        ('mail.md', 'Unsubscribe: https://news.example.test/unsubscribe?list=7&token=abcdefghijklmnopqrstuvwxyz0123\n', False),
        ('unsubscribe.jsonl', '{"text": "https://news.example.test/u?token=abcdefghijklmnopqrstuvwxyz0123"}\n', False),
        ('code.jsonl', '{"text": "token = get_access_token()\\napi_key = settings.api_key_for_the_account_owner\\n"}\n', False),
        ('code.log', 'token: abcdefghijklmnopqrstuvwxyz0123 refreshed\n', False),
        # samples in coding transcripts: a value with no digit, or a placeholder
        ('compose.jsonl', '{"text": "environment:\\n  POSTGRES_PASSWORD=postgres\\n"}\n', False),
        ('readme.jsonl', '{"text": "cp .env.example .env\\nAPI_KEY=your_api_key_here\\nSECRET_KEY=changeme123\\n"}\n', False),
        ('template.jsonl', '{"text": "OPENAI_API_KEY=<your key>\\nGITHUB_TOKEN=${GITHUB_TOKEN}\\nAPI_TOKEN=xxxxxxxx1\\n"}\n', False),
        ('yaml-sample.log', 'api_key: your_api_key_here\napi_key: example-key-123456\n', False),
        ('paging.jsonl', '{"nextPageToken": "' + 'CAoQAA' + '0123456789abc", "pageToken": "' + 'CAoQAA' + '0123456789abc"}\n', False),
    ]

    def test_keys_by_name_and_by_what_they_say_in_every_folder(self):
        roots = {'data': self.data / 'cases', 'workspace': self.space / 'cases',
                 'skill': self.claw / 'agents/main/agent/workshop-skills/invoices'}
        for root in roots.values():
            for name, text, _ in self.KEY_CASES:
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_text(text)
        kinds = {path: kind for kind, path, _ in moving.plan(self.config, self.space, self.claw, home=self.tmp / 'home')}
        for where, root in roots.items():
            for name, _, secret in self.KEY_CASES:
                with self.subTest(where=where, name=name):
                    self.assertEqual(kinds.get(root / name), 'secret' if secret else 'file')

    @unittest.skipUnless(HAS_OPENSSL, 'openssl not installed')
    def test_a_keyless_export_lists_each_key_it_leaves_out(self):
        (self.data / '.env').write_text('X=1\n')
        _, manifest = self.export()
        left = {item['what'] for item in manifest['not_exported']}
        for name in ('data/.env', 'data/slack.env', 'data/owner-token', 'openclaw/openclaw.json', 'openclaw/credentials/relay.secret'):
            self.assertIn(name, left)
        self.assertNotIn('data/notes.txt', left)
        _, manifest = self.export('a long example passphrase', keys=True)
        self.assertNotIn('data/.env', {item['what'] for item in manifest['not_exported']})

    @unittest.skipUnless(HAS_OPENSSL, 'openssl not installed')
    def test_a_file_gone_or_unreadable_by_the_time_it_is_packed_does_not_fail_the_export(self):
        gone, closed = self.space / 'memory/page.html', self.space / 'memory/closed.md'
        gone.write_text('a page the agent rewrites\n')
        closed.write_text('left by a container\n')
        copy, real = moving.chat_mirrors.scrubbed_copy, open

        def slow_copy(*args):  # minutes on a large Machine
            gone.unlink(missing_ok=True)
            return copy(*args)

        def opened(path, *args, **extra):
            if str(path) == str(closed):
                raise PermissionError(13, 'Permission denied', str(path))
            return real(path, *args, **extra)
        with patch.object(moving.chat_mirrors, 'scrubbed_copy', slow_copy), patch.object(moving, 'open', opened, create=True):
            path, manifest = self.export()
        self.assertFalse(gone.exists())
        inside = self.files(path)
        self.assertIn('workspace/memory/today.md', inside)
        self.assertFalse({'workspace/memory/page.html', 'workspace/memory/closed.md'} & set(inside))
        left = {i['what']: i['why'] for i in manifest['not_exported']}
        self.assertEqual(left.get('workspace/memory/closed.md'), 'it could not be read on this computer')
        self.assertNotIn('workspace/memory/page.html', left)

    @unittest.skipIf(os.name == 'nt' or (hasattr(os, 'geteuid') and os.geteuid() == 0), 'permissions do not hold here')
    def test_a_folder_that_cannot_be_opened_is_named(self):
        closed = self.space / 'container'
        closed.mkdir()
        (closed / 'a.txt').write_text('x')
        closed.chmod(0)
        self.addCleanup(closed.chmod, 0o700)
        unreadable = []
        moving.plan(self.config, self.space, self.claw, unreadable=unreadable)
        self.assertEqual(unreadable, [str(closed)])

    def test_a_missing_database_or_config_still_fails(self):
        for kind, entry in (('db', 'data/a.sqlite'), ('secret', 'secrets/data/signal-keys/account.db'), ('file', 'config/config.json')):
            self.assertTrue(moving.reachable(kind, self.tmp / Path(entry).name, entry, []))  # reading it then raises

    def test_a_long_list_of_keys_left_out_ends_in_one_line(self):
        many = [f'secrets/data/keyring/k{i:03}' for i in range(moving.KEPT_BACK_LISTED + 5)]
        listed = [i['what'] for i in moving.not_exported({}, False, [], many) if i['what'].startswith(('data/', 'More keys'))]
        self.assertEqual(len(listed), moving.KEPT_BACK_LISTED + 1)
        self.assertEqual(listed[-1], 'More keys and tokens')
        last = moving.not_exported({}, False, [], many)[-1]
        self.assertEqual(last['count'], 5)  # the heading counts the files it stands for, not one line
        self.assertEqual(last['why'], moving.not_exported({}, False, [], many[:1])[-1]['why'])  # one reason, said once

    def test_keys_in_openclaw_and_home_files_are_keys(self):
        home = self.tmp / 'home'
        skill = self.claw / 'agents/main/agent/workshop-skills/invoices'
        skill.mkdir(parents=True)
        (skill / 'SKILL.md').write_text('Reads invoices\n')
        (skill / '.env').write_text('INVOICE_API_KEY=example-key-value-long-enough\n')
        (home / '.cache/the-machine/fixes').mkdir(parents=True)
        (home / '.cache/the-machine/fixes/answer.json').write_text('{"session_token": "abcdefghijklmnopqrstuvwxyz0123"}')
        (home / '.cache/the-machine/fixes/fix.md').write_text('A fix\n')
        found = {str(path.relative_to(self.tmp)): (kind, entry) for kind, path, entry in
                 moving.plan(self.config, self.space, self.claw, home=home)}
        self.assertEqual(found['hosted/openclaw/agents/main/agent/workshop-skills/invoices/.env'],
                         ('secret', 'secrets/openclaw/agents/main/agent/workshop-skills/invoices/.env'))
        self.assertEqual(found['home/.cache/the-machine/fixes/answer.json'],
                         ('secret', 'secrets/home/.cache/the-machine/fixes/answer.json'))
        self.assertEqual(found['hosted/openclaw/agents/main/agent/workshop-skills/invoices/SKILL.md'][0], 'file')
        self.assertEqual(found['home/.cache/the-machine/fixes/fix.md'][0], 'file')

    @unittest.skipUnless(HAS_OPENSSL, 'openssl not installed')
    def test_a_home_key_moves_back_to_its_place_with_the_keys(self):
        home, target_home = self.tmp / 'home', self.tmp / 'local/home'
        (home / '.cache/the-machine/fixes').mkdir(parents=True)
        (home / '.cache/the-machine/fixes/answer.json').write_text('{"session_token": "abcdefghijklmnopqrstuvwxyz0123"}')
        path, manifest = moving.export(self.config, self.out, workspace=self.space, openclaw_home=self.claw, source='hosted', home=home)
        self.code = manifest['code']
        self.assertNotIn(b'abcdefghijklmnopqrstuvwxyz0123', b''.join(self.files(path).values()))
        path.unlink()
        path, _ = moving.export(self.config, self.out, passphrase='a long example passphrase', workspace=self.space,
                                openclaw_home=self.claw, source='hosted', keys=True, home=home)
        config_path, space, claw = self.target()
        moving.import_(path, config_path, passphrase='a long example passphrase', workspace=space, openclaw_home=claw,
                       home=target_home)
        self.assertIn('abcdefghijklmnopqrstuvwxyz0123', (target_home / '.cache/the-machine/fixes/answer.json').read_text())

    @unittest.skipUnless(HAS_OPENSSL, 'openssl not installed')
    def test_the_copy_before_an_import_keeps_a_key_held_in_memory_off_the_disk(self):
        path, _ = self.export()
        config_path, space, claw = self.target()
        config_path.parent.mkdir(parents=True)
        os.chmod(config_path.parent, 0o755)  # a data folder others may list: its copy is private all the same
        config_path.write_text(json.dumps({'accounts': [{'id': 'mine'}]}))
        memory = self.tmp / 'run/message-content.key'  # where a host or the keyring puts the key at each start
        memory.parent.mkdir()
        memory.write_bytes(base64.b64encode(b'k' * 32) + b'\n')
        (config_path.parent / message_seal.KEY_NAME).symlink_to(memory)
        moving.import_(path, config_path, passphrase=self.code, workspace=space, openclaw_home=claw, force=True)
        keep, = config_path.parent.parent.glob('data.before-import-*')
        self.assertTrue((keep / message_seal.KEY_NAME).is_symlink())
        self.assertEqual(oct(keep.stat().st_mode & 0o777), '0o700')
        for found in keep.rglob('*'):
            if found.is_file() and not found.is_symlink():
                self.assertNotIn(b'a2tr', found.read_bytes())  # the key's bytes in no file of the copy

    def test_rebuildable_folders_stay_out_and_are_listed(self):
        for folder in ('.venvs/x/lib', 'project/node_modules/pkg', 'project/.git/objects', 'scripts/__pycache__'):
            (self.space / folder).mkdir(parents=True)
            (self.space / folder / 'blob').write_bytes(b'x' * 2000)
        (self.space / 'project/notes.md').write_text('mine\n')
        path, manifest = self.export()
        names, _ = self.names(path)
        self.assertIn('workspace/project/notes.md', names)
        self.assertFalse([n for n in names if any(p in n for p in ('.venvs', 'node_modules', '.git/', '__pycache__'))])
        self.assertEqual(set(manifest['left_out']) & {'.venvs', 'node_modules', '.git', '__pycache__'},
                         {'.venvs', 'node_modules', '.git', '__pycache__'})
        self.assertEqual(manifest['left_out']['node_modules'], 2000)
        self.assertIn('node_modules 2 KB', moving.left_out_text(manifest['left_out']))
        self.assertIn('node_modules', moving.estimate(self.config, workspace=self.space,
                                                      openclaw_home=self.claw)['left_out'])

    def test_the_database_copy_is_whole(self):
        path, _ = self.export()
        (self.tmp / 'check/data').mkdir(parents=True)
        (self.tmp / 'check/data/events.sqlite').write_bytes(self.files(path)['data/events.sqlite'])
        db = sqlite3.connect(self.tmp / 'check/data/events.sqlite')
        self.addCleanup(db.close)
        rows = db.execute('SELECT title FROM events').fetchall()
        self.assertEqual(rows, [('Example subject',)])

    def test_import_into_a_fresh_install(self):
        path, manifest = self.export()
        config_path, space, claw = self.target()
        with self.assertRaisesRegex(moving.MoveError, 'export code'):
            moving.import_(path, config_path, workspace=space, openclaw_home=claw)
        typed = manifest['code'].lower().replace('-', ' ')  # as someone may type it
        result = moving.import_(path, config_path, passphrase=typed, workspace=space, openclaw_home=claw)
        self.assertEqual([p.name for p in config_path.parent.parent.iterdir() if '.import-' in p.name], [])  # unpacked copy gone
        config = json.loads(config_path.read_text())
        data = str(config_path.parent)
        self.assertEqual(config['database'], data + '/events.sqlite')
        self.assertEqual(config['credentials'], {'slack': data + '/slack.env'})
        for key in ('google_broker', 'manage_url', 'needs_you_file'):
            self.assertNotIn(key, config)
        self.assertEqual(config['enrichment'], {'enabled': False})
        self.assertEqual(config['accounts'][0]['transport'], 'gog')
        self.assertEqual((space / 'USER.md').read_text(), 'About the owner\n')
        self.assertFalse((config_path.parent / 'slack.env').exists())
        self.assertFalse((claw / 'openclaw.json').exists())
        self.assertTrue(result['reconnect'])
        self.assertEqual(oct((config_path.parent / 'events.sqlite').stat().st_mode & 0o777), '0o600')

    @unittest.skipUnless(hasattr(os, 'symlink') and os.name == 'posix', 'needs symlinks')
    def test_paths_named_through_a_symlink_move_too(self):
        # macOS's temporary folders are /var/..., a symlink to /private/var/...: the config may name the data folder
        # and workspace resolved while the export is given them through the link, so both names move to the new place
        # (once only the given one did, and the new config kept the old Machine's database).
        real = (self.tmp / 'hosted').resolve()  # the config names the folders resolved, as the installer writes them
        self.config.write_text(self.config.read_text().replace(str(self.tmp / 'hosted'), str(real)))
        link = self.tmp / 'link'
        link.symlink_to(real)
        path, manifest = moving.export(link / 'data/config.json', self.out, passphrase='a long example passphrase',
                                       workspace=link / 'workspace', openclaw_home=self.claw, source='hosted')
        self.assertEqual((manifest['data_dir'], manifest['data_dir_real']), (str(link / 'data'), str(real / 'data')))
        self.assertEqual(manifest['workspace_dir_real'], str(real / 'workspace'))
        config_path, space, claw = self.target()
        moving.import_(path, config_path, passphrase='a long example passphrase', workspace=space, openclaw_home=claw)
        config = json.loads(config_path.read_text())
        self.assertEqual(config['database'], str(config_path.parent / 'events.sqlite'))
        self.assertEqual(config['credentials'], {'slack': str(config_path.parent / 'slack.env')})

    def test_an_existing_setup_is_not_overwritten_without_force(self):
        path, _ = self.export()
        code = self.code
        config_path, space, claw = self.target()
        config_path.parent.mkdir(parents=True)
        config_path.write_text(json.dumps({'accounts': [{'id': 'mine'}]}))
        (space).mkdir(parents=True)
        (space / 'USER.md').write_text('Local version\n')
        with self.assertRaisesRegex(moving.MoveError, 'already has connected sources'):
            moving.import_(path, config_path, passphrase=code, workspace=space, openclaw_home=claw)
        result = moving.import_(path, config_path, passphrase=code, workspace=space, openclaw_home=claw, force=True)
        self.assertEqual((space / 'USER.md').read_text(), 'Local version\n')
        self.assertEqual((space / 'USER.md.from-export').read_text(), 'About the owner\n')
        self.assertTrue(any('USER.md' in note for note in result['notes']))
        self.assertTrue(list(config_path.parent.parent.glob('data.before-import-*')))

    def test_an_archive_reaching_outside_is_refused(self):
        bad = self.tmp / 'bad.tar.gz'
        with tarfile.open(bad, 'w:gz') as archive:
            info = tarfile.TarInfo('../escape.txt')
            info.size = 2
            archive.addfile(info, io.BytesIO(b'hi'))
        config_path, space, claw = self.target()
        with self.assertRaisesRegex(moving.MoveError, 'outside'):
            moving.import_(bad, config_path, workspace=space, openclaw_home=claw)
        self.assertFalse((self.tmp / 'escape.txt').exists())

    def test_a_zip_reaching_outside_is_refused(self):
        config_path, space, claw = self.target()
        for name in ('../escape.txt', 'C:/escape.txt', 'data\\..\\..\\escape.txt'):
            bad = self.tmp / 'bad.zip'
            with zipfile.ZipFile(bad, 'w') as archive:
                archive.writestr('manifest.json', '{}')
                archive.writestr(name, 'hi')
            with self.assertRaisesRegex(moving.MoveError, 'outside'):
                moving.import_(bad, config_path, workspace=space, openclaw_home=claw)
        self.assertFalse((self.tmp / 'escape.txt').exists())

    def test_an_older_tar_gz_export_still_imports(self):
        path, _ = self.export()
        older = self.tmp / 'the-machine-export-2026-01-01.tar.gz'
        with tarfile.open(older, 'w:gz') as archive:
            for name, data in self.files(path).items():
                info = tarfile.TarInfo(name)
                info.size = len(data)
                archive.addfile(info, io.BytesIO(data))
        config_path, space, claw = self.target()
        moving.import_(older, config_path, workspace=space, openclaw_home=claw)
        self.assertEqual((space / 'USER.md').read_text(), 'About the owner\n')

    def legacy_export(self, zipped=False):
        """Use the old writer's public format, independent of the current encryption settings."""
        files = {'manifest.json': b'{"format": 3}', 'config/config.json': b'{}', 'workspace/USER.md': b'An older note\n'}
        plain = io.BytesIO()
        if zipped:
            with zipfile.ZipFile(plain, 'w') as archive:
                for name, data in files.items():
                    archive.writestr(name, data)
        else:
            with tarfile.open(fileobj=plain, mode='w:gz') as archive:
                for name, data in files.items():
                    info = tarfile.TarInfo(name)
                    info.size = len(data)
                    archive.addfile(info, io.BytesIO(data))
        code = 'ABCD-EFGH-JKMN-PQRS-TUVW'
        encrypted = subprocess.run(
            ['openssl', 'enc', '-aes-256-cbc', '-pbkdf2', '-iter', '600000', '-md', 'sha256', '-salt', '-pass', 'env:EXAMPLE_CODE'],
            input=plain.getvalue(), capture_output=True, check=True, env={**os.environ, 'EXAMPLE_CODE': code})
        target = self.tmp / ('older.zip.enc' if zipped else 'older.tar.gz.enc')
        target.write_bytes(encrypted.stdout)
        return target, code

    @unittest.skipUnless(HAS_OPENSSL, 'openssl not installed')
    def test_older_encrypted_tar_and_zip_still_import_with_the_shorter_code(self):
        for zipped in (False, True):
            with self.subTest(zipped=zipped):
                path, code = self.legacy_export(zipped)
                local = self.tmp / path.name.removesuffix('.enc')
                config_path, space = local / 'data/config.json', local / 'workspace'
                moving.import_(path, config_path, passphrase=code.lower().replace('-', ' '),
                               workspace=space, openclaw_home=local / 'openclaw')
                self.assertEqual((space / 'USER.md').read_bytes(), b'An older note\n')

    def test_modified_encrypted_exports_never_stage_or_replace_data(self):
        (self.data / 'file.bin').write_bytes(os.urandom((2 << 20) + 1))  # forces multiple encrypted records
        path, _ = self.export()
        raw = path.read_bytes()
        header, record = 24, (1 << 20) + 16
        self.assertGreater(len(raw), header + 2 * record)

        def flip(offset):
            return raw[:offset] + bytes([raw[offset] ^ 1]) + raw[offset + 1:]

        changes = {'version': flip(7), 'salt': flip(8), 'payload': flip(header + record + 10),
                   'tag': flip(len(raw) - 1), 'truncated': raw[:header + 2 * record], 'appended': raw + b'x',
                   'reordered': raw[:header] + raw[header + record:header + 2 * record] + raw[header:header + record] +
                   raw[header + 2 * record:]}
        target, space, claw = self.target()
        target.parent.mkdir(parents=True)
        original = b'{"accounts": [{"id": "existing"}]}\n'
        target.write_bytes(original)
        for damage, changed in changes.items():
            with self.subTest(damage=damage):
                path.write_bytes(changed)
                with self.assertRaises(moving.MoveError):
                    if damage == 'tag':
                        moving.stage(path, target, passphrase=self.code)
                    else:
                        moving.import_(path, target, passphrase=self.code, workspace=space, openclaw_home=claw, force=True)
                self.assertEqual(target.read_bytes(), original)
                self.assertFalse(space.exists())
                self.assertFalse(list(target.parent.parent.glob('.data.import-*')))

    def test_a_short_passphrase_is_refused(self):
        with self.assertRaisesRegex(moving.MoveError, 'at least'):
            self.export('short')

    @unittest.skipUnless(HAS_OPENSSL, 'openssl not installed')
    def test_a_passphrase_alone_leaves_the_keys_out(self):
        _, manifest = self.export('a long example passphrase')
        self.assertFalse(manifest['includes_keys'])
        self.assertFalse([n for n in manifest['files'] if n.startswith('secrets/')])

    def test_with_a_passphrase_keys_move_encrypted(self):
        path, manifest = self.export('a long example passphrase', keys=True)
        self.assertTrue(path.name.endswith('.tar.gz.enc'))
        self.assertEqual([p.name for p in self.out.iterdir()], [path.name])  # no plain archive or work folder left
        self.assertTrue(manifest['includes_keys'])
        self.assertNotIn('code', manifest)
        raw = path.read_bytes()
        self.assertNotIn(b'xoxb-example', raw)
        with self.assertRaises(tarfile.TarError):
            tarfile.open(path, 'r:gz').getnames()
        config_path, space, claw = self.target()
        with self.assertRaisesRegex(moving.MoveError, 'Wrong export code or passphrase'):
            moving.import_(path, config_path, passphrase='not the right one', workspace=space, openclaw_home=claw)
        moving.import_(path, config_path, passphrase='a long example passphrase', workspace=space, openclaw_home=claw)
        self.assertEqual((config_path.parent / 'slack.env').read_text(), 'SLACK_TOKEN=xoxb-example\n')
        self.assertEqual(oct((config_path.parent / 'slack.env').stat().st_mode & 0o777), '0o600')
        self.assertIn('123:example', (claw / 'openclaw.json').read_text())
        self.assertFalse((config_path.parent / 'machine-token').exists())
        self.assertFalse((config_path.parent / 'tailnet-proxy-key').exists())  # your own Caddy's key stays where it was
        self.assertFalse((config_path.parent / 'local-sessions.json').exists())  # and so do the browsers signed in there

    @unittest.skipUnless(HAS_OPENSSL, 'openssl not installed')
    def test_a_wrong_passphrase_that_decrypts_to_noise_is_still_a_wrong_passphrase(self):
        # The cipher has no integrity check: about 1 in 256 wrong passphrases get past the padding check.
        path, _ = self.legacy_export()
        config_path, space, claw = self.target()
        noisy = Path(tempfile.mkdtemp()) / 'noise'
        self.addCleanup(shutil.rmtree, noisy.parent)
        noisy.write_bytes(b'\x93\x07noise' * 40)

        def noise(archive_path, passphrase):
            return subprocess.Popen([sys.executable, '-c', 'import sys; sys.stdout.buffer.write(open(sys.argv[1], "rb").read())',
                                     str(noisy)], stdout=subprocess.PIPE)
        with patch.object(moving, '_openssl_reader', side_effect=noise), \
                self.assertRaisesRegex(moving.MoveError, 'Wrong export code or passphrase'):
            moving.import_(path, config_path, passphrase='not the right one', workspace=space, openclaw_home=claw)

    def test_no_plain_copy_is_left_when_packing_fails(self):
        with patch.object(moving, 'readme', side_effect=RuntimeError('disk full')):
            with self.assertRaises(RuntimeError):
                self.export()
        self.assertEqual(list(self.out.iterdir()), [])

    @unittest.skipUnless(HAS_OPENSSL, 'openssl not installed')
    def test_database_copies_stay_next_to_the_export_never_in_tmp(self):
        seen = []
        original = moving._open_messages
        def look(copy, path):
            seen.append((copy.parent.parent, oct(copy.parent.stat().st_mode & 0o777)))
            return original(copy, path)
        with patch.object(moving, '_open_messages', look):
            self.export()
        self.assertEqual(seen, [(self.out, '0o700')])

    def test_estimate_counts_without_writing(self):
        plain = moving.estimate(self.config, workspace=self.space, openclaw_home=self.claw)
        keys = moving.estimate(self.config, secrets=True, workspace=self.space, openclaw_home=self.claw)
        self.assertGreater(keys['files'], plain['files'])
        self.assertFalse(self.out.exists())


if __name__ == '__main__':
    unittest.main()
