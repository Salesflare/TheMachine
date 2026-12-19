"""Coding chats from other computers (docs/agents.md, Getting there from other computers): the plugin's uploader
(claude-plugin/uploader) reads with the Machine's own reader and sends through a connected AI's sign-in, only while
that connection's Upload coding chats is on. Synthetic sessions in a temporary home only."""
import datetime as dt
import importlib.util
import json
import os
from pathlib import Path
import sys
import urllib.parse
from unittest.mock import patch

from machine.owner_error import OwnerError
from test_ai_access import Base, HOST

ROOT = Path(__file__).resolve().parent.parent
UPLOADER = ROOT / 'claude-plugin' / 'uploader'
SID = '77777777-1111-4222-8333-444444444444'


def uploader(home):
    os.environ['THE_MACHINE_UPLOAD_HOME'] = str(home)
    try:
        spec = importlib.util.spec_from_file_location('coding_upload_under_test', UPLOADER / 'upload.py')
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    finally:
        os.environ.pop('THE_MACHINE_UPLOAD_HOME')
        sys.path.remove(str(UPLOADER))
    return module


def row(text, role='user', at=None, **extra):
    at = at or dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=2)
    return {'type': role, 'sessionId': SID, 'timestamp': at.isoformat(), 'isSidechain': False, 'cwd': '/work/project-example',
            'entrypoint': 'cli', 'userType': 'external', 'message': {'role': role, 'content': [{'type': 'text', 'text': text}]}, **extra}


class Upload(Base):
    def setUp(self):
        super().setUp()
        self.app.config['coding_chats'] = {'claude': True}
        self.home = Path(self.temp.name) / 'laptop'
        self.up = uploader(self.home / '.the-machine')
        _, tokens = self.signed_in('read')
        self.bearer = tokens['access_token']
        with self.db() as db:
            self.cid = db.execute('SELECT id FROM ai_connections').fetchone()[0]
        self.transcript = self.home / '.claude' / 'projects' / 'example' / (SID + '.jsonl')
        self.transcript.parent.mkdir(parents=True)

    def write(self, *rows):
        with self.transcript.open('ab') as stream:
            stream.writelines(json.dumps(r).encode() + b'\n' for r in rows)

    def grant(self, on=True):
        self.app.ai_dashboard_action('ai_change', {'id': self.cid, 'coding_upload': on}, True)

    def http(self, url, data=None, headers=None, form=False):
        """The uploader's requests, into this Machine's own handler."""
        body = urllib.parse.urlencode(data).encode() if form else json.dumps(data).encode()
        status, out, raw = self.app.ai_http('POST', urllib.parse.urlsplit(url).path, headers or {}, body, HOST)
        return status, json.loads(raw) if raw else None, out

    def round(self):
        signin = {'address': 'https://' + HOST + '/mcp', 'access_token': self.bearer, 'expires_at': 2e9}
        state = self.up.load(self.up.STATE, {})
        with patch.object(self.up, 'fetch', self.http), patch.object(self.up, 'claude_dirs', lambda state: [self.home / '.claude']):
            self.up.round_(signin, state)
        return self.up.load(self.up.STATE, {})

    def notes(self):
        return self.store.events(['coding-claude'])

    def test_the_uploader_reads_with_the_machines_own_reader(self):
        for name in ('coding_chat_reader.py', 'journal_scrub.py'):
            source = ROOT / 'machine' / 'sources' / name if name.startswith('coding') else ROOT / name
            self.assertEqual((UPLOADER / name).read_bytes(), source.read_bytes(), f'copy {source} to {UPLOADER}')

    def test_off_until_the_owner_turns_it_on_for_that_connection(self):
        listed = lambda: [t['name'] for t in self.call(self.bearer, 'tools/list')[2]['result']['tools']]
        self.assertNotIn('upload_coding_chat', listed())
        self.assertFalse(self.app.ai_dashboard_action('ai_connections', {}, True)['connections'][0]['coding_upload'])
        self.write(row('Keep the panel shaded.'), row('Done.', 'assistant'))
        waiting, = self.round()['files'].values()
        self.assertNotIn('cursor', waiting, 'refused: the cursor stays for later')
        self.assertIn('retry_at', waiting)
        self.up.save(self.up.STATE, {})
        self.assertEqual(self.notes(), [])
        self.assertIn('Upload coding chats is off', self.activity()[-1]['detail'])
        self.grant()
        self.assertIn('upload_coding_chat', listed())
        tool, = [t for t in self.call(self.bearer, 'tools/list')[2]['result']['tools'] if t['name'] == 'upload_coding_chat']
        self.assertFalse(tool['annotations']['readOnlyHint'])
        self.assertTrue(self.app.ai_dashboard_action('ai_connections', {}, True)['coding'])
        with self.assertRaises(OwnerError):  # only the owner's own dashboard turns it on
            self.app.ai_dashboard_action('ai_change', {'id': self.cid, 'coding_upload': False}, False)
        self.assertIn('upload_coding_chat', listed())
        self.grant(False)
        self.assertNotIn('upload_coding_chat', listed())
        self.assertIn('Upload coding chats: off', self.activity()[-1]['detail'])

    def test_a_quiet_chat_becomes_a_private_note_and_the_cursor_moves_on_the_ack(self):
        self.grant()
        self.write(row('Keep the panel shaded. token=sk-abcdefabcdefabcdefabcdef'),
                   row('[Pasted text #1] a quoted chat', isPasted=True), row('Panel is ready.', 'assistant'))
        with patch.object(self.up, 'send', return_value=None):
            self.assertNotIn('cursor', next(iter(self.round().get('files', {}).values()), {}), 'unreachable: nothing moves')
        state = self.round()
        note, = self.notes()
        self.assertIn('Keep the panel shaded.', note['body'])
        self.assertNotIn('sk-abcdef', note['body'])
        self.assertNotIn('quoted chat', note['body'])
        cursor = next(iter(state['files'].values()))['cursor']
        self.assertEqual(cursor['wire_pos'], self.transcript.stat().st_size)
        self.assertEqual(self.activity()[-1]['tool'], 'upload_coding_chat')
        with patch.object(self.up, 'send', side_effect=AssertionError('nothing new to send')):
            self.round()

    def test_the_intake_checks_each_record_and_its_order(self):
        self.grant()
        self.write(row('Ship the fix first.'), row('Shipped.', 'assistant'))
        reader = self.up.reader
        st = self.transcript.stat()
        _, record, _, _ = reader.read_file('claude', self.transcript, st, SID, {}, 0, reader.PASS_BYTES)
        error, said = self.tool(self.bearer, 'upload_coding_chat', record={**record, 'turns': [[1, record['start'], 'system', 'x']]})
        self.assertTrue(error)
        self.assertIn('coding_chat_record', said)
        self.assertEqual(self.tool(self.bearer, 'upload_coding_chat', record={**record, 'base_position': 5})[1],
                         {'outcome': 'out_of_order', 'position': 0})
        self.assertEqual(self.tool(self.bearer, 'upload_coding_chat', record=record)[1], {'outcome': 'stored', 'position': st.st_size})
        self.assertEqual(self.tool(self.bearer, 'upload_coding_chat', record=record)[1]['outcome'], 'replay')
        self.app.config['coding_chats'] = {}
        self.assertEqual(self.tool(self.bearer, 'upload_coding_chat', record=record)[1]['outcome'], 'off')

    def test_a_long_record_fits_one_request(self):
        record = {'version': 1, 'tool': 'claude', 'session_id': SID, 'position': 10, 'base_position': 0, 'start': 'x', 'last': 'x',
                  'title': '', 'project': 'p', 'shortened': False, 'complete': True,
                  'turns': [[i + 1, 'x', 'owner', 'é' * 9000] for i in range(24)]}
        fitted = self.up.fit(record)
        self.assertLessEqual(len(json.dumps(fitted, ensure_ascii=False).encode()), self.up.BODY_MAX)
        self.assertTrue(fitted['shortened'])
        self.assertEqual(fitted['turns'][-1][0], 24, 'the newest turns stay')

    def test_codex_hook_is_added_once(self):
        codex = self.home / '.codex'
        with patch.dict(os.environ, {'CODEX_HOME': str(codex)}):
            self.up.codex()
            self.up.codex()
        stops = json.loads((codex / 'hooks.json').read_text())['hooks']['Stop']
        self.assertEqual(len(stops), 1)
        self.assertIn('hook codex', stops[0]['hooks'][0]['command'])
        self.assertTrue((self.home / '.the-machine' / 'uploader' / 'coding_chat_reader.py').exists())

    def test_the_plugin_hook_runs_nothing_before_sign_in(self):
        hooks = json.loads((ROOT / 'claude-plugin' / 'hooks' / 'hooks.json').read_text())['hooks']
        self.assertEqual(set(hooks), {'Stop', 'SessionEnd'})
        self.assertTrue(all(h['async'] for event in hooks.values() for m in event for h in m['hooks']))
        self.assertIn('coding-upload.json', (UPLOADER / 'hook.sh').read_text())
        with patch.object(self.up.subprocess, 'Popen', side_effect=AssertionError('not signed in')):
            self.up.hook('claude')
