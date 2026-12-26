"""Coding chats from other computers (docs/agents.md, Getting there from other computers): the plugin's uploader
(claude-plugin/uploader) reads with the Machine's own reader and its policy, and sends through its own upload-only
sign-in, only while that connection's Upload coding chats is on. What it sends is for recall only. Synthetic sessions
in a temporary home only."""
import datetime as dt
import importlib.util
import io
import json
import re
import os
from pathlib import Path
import sys
import time
import urllib.parse
from contextlib import redirect_stdout
from unittest.mock import patch

from machine.owner_error import OwnerError
from machine.sources import coding_chats
from test_ai_access import Base, CLAUDE, HOST, ISSUER, pkce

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


def row(text, role='user', sid=SID, cwd='/work/project-example', **extra):
    at = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=2)
    return {'type': role, 'sessionId': sid, 'timestamp': at.isoformat(), 'isSidechain': False, 'cwd': cwd,
            'entrypoint': 'cli', 'userType': 'external', 'message': {'role': role, 'content': [{'type': 'text', 'text': text}]}, **extra}


class Upload(Base):
    def setUp(self):
        super().setUp()
        self.app.config['coding_chats'] = {'claude': True}
        self.home = Path(self.temp.name) / 'laptop'
        self.up = uploader(self.home / '.the-machine')
        self.tokens = self.uploader_signed_in()
        self.bearer = self.tokens['access_token']
        with self.db() as db:
            self.cid = db.execute('SELECT id FROM ai_connections').fetchone()[0]
        self.sent = []

    def uploader_signed_in(self):
        """The uploader's own sign-in, as upload.py sign-in asks for it: scope coding_upload."""
        _, client = self.register((CLAUDE,))
        verifier, challenge = pkce()
        back = self.app.ai_consent_post({'client_id': client['client_id'], 'redirect_uri': CLAUDE, 'state': 'st', 'code_challenge': challenge,
                                         'scope': 'coding_upload', 'level': 'read', 'area': 'both', 'expiry': '30d', 'messages': 'on',
                                         'choice': 'connect'})
        code = urllib.parse.parse_qs(urllib.parse.urlsplit(back).query)['code'][0]
        status, tokens = self.token({'grant_type': 'authorization_code', 'code': code, 'redirect_uri': CLAUDE,
                                     'client_id': client['client_id'], 'code_verifier': verifier})
        self.assertEqual(status, 200, tokens)
        self.client_id = client['client_id']
        return tokens

    def write(self, *rows, sid=SID):
        path = self.home / '.claude' / 'projects' / 'example' / (sid + '.jsonl')
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open('ab') as stream:
            stream.writelines(json.dumps(r).encode() + b'\n' for r in rows)
        return path

    def grant(self, on=True):
        self.app.ai_dashboard_action('ai_change', {'id': self.cid, 'coding_upload': on}, True)

    def http(self, url, data=None, headers=None, form=False):
        """The uploader's requests, into this Machine's own handler."""
        body = urllib.parse.urlencode(data).encode() if form else json.dumps(data).encode()
        self.sent.append((urllib.parse.urlsplit(url).path, body))
        status, out, raw = self.app.ai_http('POST', urllib.parse.urlsplit(url).path, headers or {}, body, HOST)
        return status, json.loads(raw) if raw else None, out

    def signin(self, **over):
        return {'address': 'https://' + HOST + '/mcp', 'resource': ISSUER + '/mcp', 'token_endpoint': 'https://' + HOST + '/oauth/token',
                'client_id': self.client_id, 'access_token': self.bearer, 'refresh_token': self.tokens['refresh_token'],
                'expires_at': 2e9, **over}

    def round(self, signin=None, now=None):
        state = self.up.load(self.up.STATE, {})
        with patch.object(self.up, 'fetch', self.http), patch.object(self.up, 'claude_dirs', lambda state: [self.home / '.claude']):
            self.up.round_(signin or self.signin(), state, now)
        return self.up.load(self.up.STATE, {})

    def notes(self):
        return self.store.events(['coding-claude'])

    def listed(self, bearer=None):
        return [t['name'] for t in self.call(bearer or self.bearer, 'tools/list')[2]['result']['tools']]

    def test_the_uploader_reads_with_the_machines_own_reader(self):
        # the two stand side by side on the owner's computer, without the package: only its import and its LAYER differ
        for source in ('machine/sources/coding_chat_reader.py', 'machine/journal_scrub.py'):
            text = (ROOT / source).read_text(encoding='utf-8').replace('from machine import journal_scrub\n', 'import journal_scrub\n')
            text = re.sub(r'^LAYER = .*\n\n', '', text, flags=re.M)
            self.assertEqual((UPLOADER / Path(source).name).read_text(encoding='utf-8'), text, f'copy {source} to {UPLOADER}')

    def test_its_sign_in_only_uploads_and_asks_for_nothing_else(self):
        status, page = self.app.ai_consent_page(urllib.parse.urlencode({
            'response_type': 'code', 'client_id': self.client_id, 'redirect_uri': CLAUDE, 'state': 's', 'scope': 'coding_upload',
            'code_challenge': pkce()[1], 'code_challenge_method': 'S256', 'resource': ISSUER + '/mcp'}), 'csrf')
        self.assertEqual(status, 200)
        self.assertIn('can’t read anything', page)
        self.assertNotIn('name="messages"', page)
        self.assertNotIn('value="draft"', page)
        self.assertEqual(self.tokens['scope'], 'coding_upload')
        connection, = self.app.ai_dashboard_action('ai_connections', {}, True)['connections']
        self.assertTrue(connection['upload_only'])
        self.assertFalse(connection['messages'], 'never Messages, whatever the form said')
        self.assertFalse(connection['coding_upload'], 'off until the owner turns it on')
        self.assertEqual(self.listed(), [])
        self.grant()
        self.assertEqual(self.listed(), ['upload_coding_chat'])
        error, said = self.tool(self.bearer, 'list_todos')
        self.assertTrue(error)
        self.assertIn('only uploads coding chats', said)
        self.app.ai_dashboard_action('ai_change', {'id': self.cid, 'level': 'draft', 'messages': True}, True)
        self.assertEqual(self.listed(), ['upload_coding_chat'], 'no access level adds anything to it')
        self.assertTrue(self.tool(self.bearer, 'search_messages', query='x')[0])

    def test_off_until_the_owner_turns_it_on_and_never_for_another_ai(self):
        self.write(row('Keep the panel shaded.'), row('Done.', 'assistant'))
        state = self.round()
        self.assertEqual(state.get('files', {}), {}, 'refused before anything was read')
        self.assertGreater(state['paused_until'], 0, 'asks again in an hour, not at every turn')
        self.assertEqual(self.notes(), [])
        self.assertIn('Upload coding chats is off', self.activity()[-1]['detail'])
        self.assertEqual(self.round(), state, 'paused: no call at all')
        with self.assertRaises(OwnerError):  # only the owner's own dashboard turns it on
            self.app.ai_dashboard_action('ai_change', {'id': self.cid, 'coding_upload': True}, False)
        self.grant()
        self.assertIn('Upload coding chats: on', self.activity()[-1]['detail'])
        _, other = self.signed_in('read')
        with self.db() as db:
            other_id = db.execute('SELECT id FROM ai_connections WHERE id!=?', (self.cid,)).fetchone()[0]
        self.app.ai_dashboard_action('ai_change', {'id': other_id, 'coding_upload': True}, True)
        self.assertNotIn('upload_coding_chat', self.listed(other['access_token']))
        self.assertTrue(self.tool(other['access_token'], 'upload_coding_chat')[0], 'an ordinary connected AI never uploads')

    def test_a_quiet_chat_becomes_a_private_note_for_recall_only(self):
        self.grant()
        path = self.write(row('Keep the panel shaded, I will send the report on Friday. token=sk-abcdefabcdefabcdefabcdef'),
                          row('[Pasted text #1] a quoted chat', isPasted=True), row('Panel is ready.', 'assistant'))
        with patch.object(self.up, 'send', return_value=None):
            self.assertEqual(self.round().get('files', {}), {}, 'unreachable: nothing moves')
        state = self.round()
        note, = self.notes()
        self.assertIn('Keep the panel shaded', note['body'])
        self.assertNotIn('sk-abcdef', note['body'])
        self.assertNotIn('quoted chat', note['body'])
        self.assertTrue(note['metadata']['coding_remote'])
        self.assertFalse(coding_chats.owner_quote(note['metadata'], 'I will send the report on Friday'),
                         'its roles are the uploader’s word: never evidence of a promise or finished work')
        self.assertTrue(coding_chats.owner_quote({**note['metadata'], 'coding_remote': False}, 'I will send the report on Friday'))
        self.assertIn('Uploaded chat (unverified): Keep the panel shaded', note['body'])
        self.assertNotIn('Owner:', note['body'], 'whose words they are is the uploader’s word')
        self.assertEqual(self.store.begin_analysis(['coding-claude'])['events'], [], 'never in automatic review: recall and search only')
        with self.db() as db:
            db.execute('UPDATE events SET analyzed_version=0 WHERE id=?', (note['id'],))  # a store fix offering everything again
        self.assertEqual(self.store.begin_analysis(['coding-claude'])['events'], [])
        look = {'account_ids': ['coding-claude'], 'query': 'panel shaded'}
        self.assertEqual([e['id'] for e in self.app.action('events', look)['events']], [note['id']], 'the owner’s own search finds it')
        self.assertEqual(self.app.action('events', {**look, '_review_read': True})['events'], [], 'a review’s lookup never does')
        self.assertEqual(self.app.action('events', {**look, 'event_ids': [note['id']], 'query': '', '_review_read': True})['events'], [])
        cursor = next(iter(state['files'].values()))['cursor']
        self.assertEqual(cursor['wire_pos'], path.stat().st_size)
        self.assertEqual(self.activity()[-1]['tool'], 'upload_coding_chat')
        with patch.object(self.up, 'send', side_effect=AssertionError('nothing new to send')):
            self.round()

    def test_what_the_machine_leaves_out_never_leaves_the_computer(self):
        self.grant()
        self.app.config['coding_chats'] = {'claude': True, 'leave_out': ['secret-project']}
        self.write(row('The vault code is in the drawer.', cwd='/work/secret-project/api'), row('Noted.', 'assistant'))
        job = '88888888-1111-4222-8333-444444444444'
        with self.db() as db:
            db.execute('CREATE TABLE IF NOT EXISTS agent_jobs(id TEXT, session_id TEXT, tool TEXT, updated_at TEXT)')
            db.execute('INSERT INTO agent_jobs VALUES(?,?,?,?)', ('j1', job, 'claude', dt.datetime.now(dt.timezone.utc).isoformat()))
        self.write(row('Fix the failing test.', sid=job), row('Fixed.', 'assistant', sid=job), sid=job)
        self.round()
        self.assertEqual(self.notes(), [])
        self.assertFalse([b for _, b in self.sent if b'vault code' in b or b'failing test' in b])
        self.assertTrue(self.sent, 'it asked for the policy')

    def test_a_reader_turned_off_or_an_erased_chat_is_never_read_or_sent(self):
        self.grant()
        self.write(row('Order the blue tiles for the hall.'), row('Ordered.', 'assistant'))
        self.app.config['coding_chats'] = {'codex': True}  # Claude Code chats off on the Machine
        self.round()
        self.assertEqual(self.notes(), [])
        self.assertFalse([b for _, b in self.sent if b'blue tiles' in b])
        self.assertTrue(self.sent, 'it asked for the policy')
        self.app.config['coding_chats'] = {}
        self.assertFalse(self.app.ai_view_now()['coding'], 'no reader on: no Upload coding chats switch')
        self.app.config['coding_chats'] = {'claude': True}
        self.assertTrue(self.app.ai_view_now()['coding'])
        with self.store.connect() as db:
            self.store.exclude_sources(db, 'coding-claude', [SID])  # the owner erased this chat on the Machine
        self.round()
        self.assertEqual(self.notes(), [])
        self.assertFalse([b for _, b in self.sent if b'blue tiles' in b])
        other = '77777779-1111-4222-8333-444444444444'
        self.write(row('Book the plumber for Tuesday.', sid=other), row('Booked.', 'assistant', sid=other), sid=other)
        self.round()
        self.assertEqual([n['source_id'] for n in self.notes()], [other], 'other chats still go')

    def test_chats_cleared_while_one_waits_for_quiet_are_not_sent(self):
        self.grant()
        self.write(row('Paint the fence green this weekend.'), row('Noted.', 'assistant'))
        state = self.round(now=time.time() - 2 * 3600 + 60)  # the owner was still typing then
        self.assertTrue(next(iter(state['files'].values()))['cursor'].get('inflight'))
        self.store.clear_coding_chats('coding-claude')
        self.sent.clear()
        self.round()
        self.assertEqual(self.notes(), [])
        self.assertFalse([b for _, b in self.sent if b'fence green' in b])

    def test_a_sign_in_of_the_other_kind_ends_the_earlier_ones(self):
        self.grant()
        verifier, challenge = pkce()
        self.app.ai_consent_post({'client_id': self.client_id, 'redirect_uri': CLAUDE, 'state': 'st', 'code_challenge': challenge,
                                  'level': 'read', 'area': 'both', 'expiry': '30d', 'choice': 'connect'})  # the same client, ordinary access
        self.assertEqual(self.call(self.bearer, 'tools/list')[0], 401, 'the uploader’s sign-in never gains wider access')
        status, _ = self.token({'grant_type': 'refresh_token', 'refresh_token': self.tokens['refresh_token'], 'client_id': self.client_id})
        self.assertNotEqual(status, 200)

    def test_one_sign_in_for_the_whole_run_after_it_expired(self):
        self.grant()
        for i in range(3):
            sid = f'7777777{i}-1111-4222-8333-444444444444'
            self.write(row(f'Plan step {i} for the panel.', sid=sid), row('Ok.', 'assistant', sid=sid), sid=sid)
        self.up.save(self.up.SIGNIN, self.signin(expires_at=0))
        self.round(self.up.load(self.up.SIGNIN))
        self.assertEqual(len(self.notes()), 3)
        self.assertEqual(sum(1 for where, _ in self.sent if where == '/oauth/token'), 1, 'refreshed once, then that sign-in')
        self.assertFalse(self.up.load(self.up.SIGNIN).get('signed_out'))

    def test_the_intake_checks_each_record_and_its_order(self):
        self.grant()
        path = self.write(row('Ship the fix first.'), row('Shipped.', 'assistant'))
        reader = self.up.reader
        st = path.stat()
        _, record, _, _ = reader.read_file('claude', path, st, SID, {}, 0, reader.PASS_BYTES)
        error, said = self.tool(self.bearer, 'upload_coding_chat', record={**record, 'turns': [[1, record['start'], 'system', 'x']]})
        self.assertTrue(error)
        self.assertIn('coding_chat_record', said)
        answer = self.tool(self.bearer, 'upload_coding_chat', record={**record, 'base_position': 5})[1]
        self.assertEqual((answer['outcome'], answer['position']), ('out_of_order', 0))
        self.assertEqual(self.tool(self.bearer, 'upload_coding_chat', record=record)[1]['position'], st.st_size)
        self.assertEqual(self.tool(self.bearer, 'upload_coding_chat', record=record)[1]['outcome'], 'replay')
        self.assertEqual(set(self.tool(self.bearer, 'upload_coding_chat')[1]), {'policy'})
        self.app.config['coding_chats'] = {}
        self.assertEqual(self.tool(self.bearer, 'upload_coding_chat', record=record)[1]['outcome'], 'off')

    def test_a_record_fits_one_request_with_its_labels_scrubbed(self):
        record = {'version': 1, 'tool': 'claude', 'session_id': SID, 'position': 10, 'base_position': 0, 'start': 'x', 'last': 'x',
                  'title': 'Rotate token=sk-abcdefabcdefabcdefabcdef', 'project': 'p', 'shortened': False, 'complete': True,
                  'turns': [[i + 1, 'x', 'owner', 'é' * 9000] for i in range(24)]}
        fitted = self.up.fit(record)
        self.assertLessEqual(len(json.dumps(fitted, ensure_ascii=False).encode()), self.up.BODY_MAX)
        self.assertTrue(fitted['shortened'])
        self.assertEqual(fitted['turns'][-1][0], 24, 'the newest turns stay')
        self.assertNotIn('sk-abcdef', fitted['title'])

    def test_status_says_what_waits(self):
        self.up.save(self.up.SIGNIN, self.signin())
        self.up.save(self.up.STATE, {'files': {'a': {'retry_at': 2e9, 'why': 'daily_limit'}, 'b': {'cursor': {'pos': 1}}}})
        out = io.StringIO()
        with redirect_stdout(out):
            self.up.status()
        self.assertIn('Waiting to send: 1', out.getvalue())
        self.assertIn('daily_limit', out.getvalue())

    def test_codex_hook_is_added_once(self):
        codex = self.home / '.codex'
        with patch.dict(os.environ, {'CODEX_HOME': str(codex)}), redirect_stdout(io.StringIO()):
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

    def test_it_only_asks_a_machine_over_https_or_on_this_computer(self):
        with patch.object(self.up.OPENER, 'open', side_effect=AssertionError('asked')):
            for url in ('file:///etc/passwd', 'ftp://machine.example/mcp', 'http://machine.example/mcp', 'gopher://x', '', None):
                with self.assertRaises(SystemExit, msg=url):
                    self.up.fetch(url)
        for url in ('https://machine.example/mcp', 'http://127.0.0.1:8080/mcp', 'http://localhost/mcp'):
            self.assertEqual(self.up.checked(url), url)
        with self.assertRaises(SystemExit):  # a redirect to a refused address is not followed
            self.up.Redirects().redirect_request(None, None, 302, 'Found', {}, 'http://machine.example/token')
