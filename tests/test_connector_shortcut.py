"""Shortcut tests: all HTTP and credential reads are canned; no live service calls."""
import copy
import json
import os
from pathlib import Path
import tempfile
import types
import unittest
import urllib.error
import urllib.parse
from unittest.mock import Mock, patch

from connectors import shortcut
from test_connectors import FOR_ONBOARDING, Response
import machine.main as machine_main
import machine.sources.connectors as machine_sources_connectors
from machine.sources import reading as sources

NOW = '2026-10-20T12:00:00+00:00'
ACCOUNT = {**shortcut.SETUP['account'], 'workspace': 'example-workspace'}
MEMBER = {'id': 'member-fixture', 'workspace2': {'id': 'workspace-fixture', 'url_slug': 'example-workspace'}}
NEXT = '/api/v3/search/stories?query=moved%3A2026-10-13..%2A&next=fixture-page-2'


def story(number=1):
    return {'id': number, 'name': 'Example task', 'description': '<p>Check the release</p>',
            'workflow_state_id': 30, 'owner_ids': ['member-fixture'], 'requested_by_id': 'requester-fixture',
            'deadline': '2026-10-23T12:00:00Z', 'blocked': True, 'completed': False}


def history(number=1, old=10, new=20, date='2026-10-18T12:00:00Z'):
    return {'id': f'history-fixture-{number}', 'changed_at': date, 'member_id': 'member-fixture',
            'actor_name': 'Example member', 'actions': [
                {'id': 1, 'entity_type': 'story', 'action': 'update', 'name': 'Example task',
                 'changes': {'workflow_state_id': {'old': old, 'new': new}}}],
            'references': [{'id': 10, 'entity_type': 'workflow-state', 'name': 'Ready'},
                           {'id': 20, 'entity_type': 'workflow-state', 'name': 'Review'},
                           {'id': 30, 'entity_type': 'workflow-state', 'name': 'Done'}]}


class ShortcutTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        self.credential = Mock(return_value='fixture-token')
        self.helpers = types.SimpleNamespace(SourceError=sources.SourceError, now=lambda: NOW, Skips=machine_sources_connectors.CONNECTOR_HELPERS.Skips,
                                             iso=machine_sources_connectors.CONNECTOR_HELPERS.iso, credential=self.credential)
        self.member = copy.deepcopy(MEMBER)
        self.pages = [{'data': [story()], 'next': None, 'total': 1}]
        self.histories = {1: [history()]}
        self.requests = []
        self.auth = ('Shortcut-token', 'fixture-token')
        self.refreshes, self.refreshed = [], []
        self.http = patch('urllib.request.OpenerDirector.open', side_effect=self.respond).start()
        self.addCleanup(patch.stopall)

    def respond(self, request, timeout):
        self.assertEqual(timeout, 30)
        if request.full_url == shortcut.OAUTH_TOKEN:  # Sign in with Shortcut's refresh: a form POST, no secret
            self.assertEqual(request.get_method(), 'POST')
            self.assertIsNone(request.get_header('Authorization'))
            self.refreshes.append(dict(urllib.parse.parse_qsl(request.data.decode())))
            answer = self.refreshed.pop(0)
            if isinstance(answer, Exception):
                raise answer
            return Response(json.dumps(answer).encode())
        self.assertEqual(request.get_method(), 'GET')
        self.assertIsNone(request.data)
        parts = urllib.parse.urlsplit(request.full_url)
        self.assertEqual(parts.scheme, 'https')
        self.assertEqual(parts.netloc, 'api.app.shortcut.com')
        self.assertEqual(request.get_header(self.auth[0]), self.auth[1])
        self.assertNotIn('Shortcut-token' if self.auth[0] == 'Authorization' else 'Authorization', request.headers)
        self.assertNotIn(self.auth[1].split()[-1], request.full_url)
        self.requests.append((parts.path, urllib.parse.parse_qs(parts.query)))
        if parts.path == '/api/v3/member':
            result = self.member
        elif parts.path == '/api/v3/search/stories':
            result = self.pages.pop(0)
        else:
            self.assertRegex(parts.path, r'^/api/v3/stories/\d+/history$')
            result = self.histories[int(parts.path.split('/')[4])]
        if isinstance(result, Exception):
            raise result
        return Response(result if isinstance(result, bytes) else json.dumps(result).encode())

    def sync(self):
        return shortcut.sync(self.store, {}, ACCOUNT, self.helpers)

    def rows(self):
        with self.store.connect() as db:
            return [dict(row) for row in db.execute('SELECT * FROM events ORDER BY occurred_at,source_id')]

    def test_moves_have_before_after_and_action_context(self):
        noise = history(3)
        noise['actions'][0]['changes'] = {'name': {'old': 'Before', 'new': 'After'}}
        same = history(4, old=20, new=20)
        self.histories[1] = [history(2, old=20, new=30, date='2026-10-19T12:00:00Z'), history(), noise, same,
                             history(5, date='2026-10-01T00:00:00Z'), history(6, date='2026-10-21T00:00:00Z')]
        result = self.sync()
        self.assertEqual(result, {'mode': 'incremental', 'events': 2, 'read': 1, 'more': False, 'skipped': 0})
        rows = self.rows()
        self.assertEqual(len(rows), 2)
        first = rows[0]
        self.assertEqual(first['kind'], 'shortcut.move')
        self.assertEqual(first['occurred_at'], '2026-10-18T12:00:00+00:00')
        self.assertEqual(first['title'], 'Example task')
        self.assertIn('Moved: Ready → Review', first['body'])
        self.assertIn("Whose story: the owner's. A step this move leaves is theirs to do", first['body'])
        self.assertIn('Check the release', first['body'])
        self.assertIn('Deadline: 2026-10-23', first['body'])
        self.assertIn('may be newer', first['body'])
        meta = json.loads(first['metadata'])
        self.assertEqual(meta['source_url'], 'https://app.shortcut.com/example-workspace/story/1')
        self.assertEqual(meta['previous_state_id'], 10)
        self.assertEqual(meta['state_id'], 20)
        self.assertTrue(meta['from_me'])
        self.assertFalse(first['deleted'])
        self.assertEqual(self.requests[1][1]['query'], ['moved:2026-10-13..*'])
        self.credential.assert_called_once_with({}, 'shortcut')

    def test_replay_and_changed_context_use_stable_ids(self):
        self.histories[1] = [history(date='2026-10-19T12:00:00Z')]
        self.sync()
        self.pages = [{'data': [story()], 'next': None, 'total': 1}]
        self.sync()
        self.assertEqual(len(self.rows()), 1)
        self.assertEqual(self.rows()[0]['version'], 1)
        changed = story()
        changed['description'] = 'Updated context'
        self.pages = [{'data': [changed], 'next': None, 'total': 1}]
        self.sync()
        self.assertEqual(self.rows()[0]['version'], 2)
        self.assertEqual(self.requests[-2][1]['query'], ['moved:2026-10-19..*'])

    def test_checkpoint_page_resume_and_failed_page_are_atomic(self):
        with patch.object(shortcut, 'PAGES', 1):
            self.pages = [{'data': [story()], 'next': NEXT, 'total': 2}]
            self.assertTrue(self.sync()['more'])
            checkpoint = self.store.checkpoint(ACCOUNT['id'])
            self.assertEqual(checkpoint['catchup']['cursor'], NEXT)
            self.assertFalse(checkpoint['coverage_complete'])
            self.pages = [urllib.error.URLError('private error text')]
            with self.assertRaisesRegex(sources.SourceError, '^shortcut_network$'):
                self.sync()
            self.assertEqual(self.store.checkpoint(ACCOUNT['id']), checkpoint)
            second = history(2)
            second['actions'][0]['id'] = 2
            self.histories[2] = [second]
            self.pages = [{'data': [story(2)], 'next': None, 'total': 2}]
            self.assertFalse(self.sync()['more'])
            self.assertEqual(self.requests[-2][1]['next'], ['fixture-page-2'])
            self.assertEqual(len(self.rows()), 2)
            self.assertNotIn('catchup', self.store.checkpoint(ACCOUNT['id']))
            self.assertTrue(self.store.checkpoint(ACCOUNT['id'])['coverage_complete'])

    def test_expired_cursor_restarts_bounded_bootstrap_window(self):
        self.store.commit_page(ACCOUNT['id'], {'catchup': {'since': '2020-01-01T00:00:00+00:00',
                                                        'until': NOW, 'cursor': NEXT}}, [])
        self.pages = [urllib.error.HTTPError('unused', 422, 'private', {}, None),
                      {'data': [story()], 'next': None, 'total': 1}]
        self.sync()
        self.assertEqual(self.requests[-2][1]['query'], ['moved:2026-10-13..*'])
        self.assertEqual(len(self.rows()), 1)

    def test_setup_is_read_only_and_checks_workspace_identity(self):
        shortcut.check({}, ACCOUNT, self.helpers)
        self.assertEqual([path for path, _ in self.requests], ['/api/v3/member'])
        self.assertIsNone(self.store.checkpoint(ACCOUNT['id']))
        self.assertEqual(self.rows(), [])
        self.member['workspace2']['url_slug'] = 'other-workspace'
        with self.assertRaisesRegex(sources.SourceError, '^account_identity_mismatch$'):
            self.sync()
        self.assertEqual(self.rows(), [])
        self.assertEqual(shortcut.Source({}, {**ACCOUNT, 'workspace': 'https://app.shortcut.com/example-workspace/stories'}, self.helpers).workspace,
                         'example-workspace')

    def test_safe_http_errors_and_retry_after(self):
        for status in (401, 403, 404, 429, 500):
            with self.subTest(status=status):
                self.pages = [urllib.error.HTTPError('unused', status, 'private token', {'Retry-After': '120'}, None)]
                with self.assertRaises(sources.SourceError) as caught:
                    self.sync()
                self.assertEqual(str(caught.exception), f'shortcut_http:HTTP_{status}')
                self.assertEqual(caught.exception.retry_after, 120)
                self.assertIsNone(self.store.checkpoint(ACCOUNT['id']))
        self.pages = [urllib.error.HTTPError('unused', 429, 'private', {}, None)]
        with self.assertRaises(sources.SourceError) as caught:
            self.sync()
        self.assertEqual(caught.exception.retry_after, 60)

    def test_a_story_deleted_since_the_search_is_skipped(self):
        self.pages = [{'data': [story(2), story()], 'next': None, 'total': 2}]
        self.histories[2] = urllib.error.HTTPError('unused', 404, 'gone', {}, None)
        result = self.sync()
        self.assertEqual((result['events'], result['skipped']), (1, 1))
        state = self.store.checkpoint(ACCOUNT['id'])
        self.assertEqual((state['since'], state['skipped_rows']), (NOW, {'shortcut_http_404': 1}))

    def test_malformed_payloads_never_commit(self):
        for response, label in ((b'not json', 'shortcut_invalid_json'), ([], 'shortcut_invalid_page'),
                                ({'data': {}, 'total': 1}, 'shortcut_invalid_page'),
                                ({'data': [], 'total': 1001}, 'shortcut_search_limit'),
                                ({'data': [{'id': '../member'}], 'total': 1}, 'shortcut_invalid_story'),
                                ({'data': [], 'total': 1, 'next': NEXT}, 'shortcut_invalid_cursor')):
            with self.subTest(label=label):
                self.pages = [response]
                with self.assertRaisesRegex(sources.SourceError, '^' + label + '$'):
                    self.sync()
                self.assertIsNone(self.store.checkpoint(ACCOUNT['id']))
        for payload, label in (({}, 'shortcut_invalid_history'), ([{}], 'shortcut_invalid_history'),
                               ([history(date='invalid')], 'shortcut_invalid_timestamp')):
            with self.subTest(label=label):
                self.pages = [{'data': [story()], 'total': 1}]
                self.histories[1] = payload
                with self.assertRaisesRegex(sources.SourceError, '^' + label + '$'):
                    self.sync()
                self.assertEqual(self.rows(), [])

    def test_cursor_validation_cycles_and_endpoint_allowlist(self):
        for value in ('https://example.invalid/api/v3/search/stories?next=x', '//example.invalid/x',
                      '/api/v3/member?next=x', '/api/v3/search/stories?next=x#fragment', 3):
            with self.subTest(value=value):
                self.pages = [{'data': [story()], 'total': 2, 'next': value}]
                with self.assertRaisesRegex(sources.SourceError, '^shortcut_invalid_cursor$'):
                    self.sync()
        source = shortcut.Source({}, ACCOUNT, self.helpers)
        for path in ('https://example.invalid/', '/api/v3/stories/1', '/api/v3/../member', '/api/v3/member#x'):
            with self.subTest(path=path), self.assertRaisesRegex(sources.SourceError, '^shortcut_path_not_allowed$'):
                source.get(path)
        self.pages = [{'data': [story()], 'total': 2, 'next': NEXT},
                      {'data': [story()], 'total': 2, 'next': NEXT}]
        with self.assertRaisesRegex(sources.SourceError, '^shortcut_invalid_cursor$'):
            self.sync()
        self.assertEqual(len(self.rows()), 1)  # Only the successful first page was committed.
        self.assertFalse(self.store.checkpoint(ACCOUNT['id'])['coverage_complete'])

    def test_credentials_workspace_and_redirect_protection(self):
        for value in ('https://example.invalid/workspace', '../member', 'bad slug', 3):
            with self.subTest(value=value), self.assertRaisesRegex(sources.SourceError, '^shortcut_invalid_workspace$'):
                shortcut.Source({}, {**ACCOUNT, 'workspace': value}, self.helpers)
        for value in ('', 'bad\nheader', 'token with spaces'):
            self.credential.return_value = value
            with self.subTest(value=value), self.assertRaisesRegex(sources.SourceError, '^shortcut_credential_unavailable$'):
                shortcut.Source({}, ACCOUNT, self.helpers)
        self.assertEqual(self.requests, [])
        self.assertIsNone(shortcut.NoRedirect().redirect_request(None, None, 302, '', {}, 'https://example.invalid'))

    def test_plain_text_bounds_and_missing_reference_fallback(self):
        item = story()
        item['description'] = 'verification code: 123456\npassword=example\n' + 'x' * 45000
        self.histories[1][0]['actions'][0]['name'] = '<b>' + 'n' * 1200 + '</b>'
        self.histories[1][0]['references'] = []
        self.pages = [{'data': [item], 'total': 1}]
        self.sync()
        row = self.rows()[0]
        self.assertEqual(len(row['title']), 1000)
        self.assertEqual(len(row['body']), 40000)
        self.assertNotIn('<b>', row['title'])
        self.assertNotIn('123456', row['body'])
        self.assertNotIn('password=example', row['body'])
        self.assertIn('Moved: 10 → 20', row['body'])

    def test_empty_window_advances_and_setup_metadata(self):
        self.pages = [{'data': [], 'total': 0}]
        self.assertFalse(self.sync()['more'])
        self.assertEqual(self.store.checkpoint(ACCOUNT['id'])['since'], NOW)
        # One step: only the token. Its own member check says which workspace it is.
        self.assertNotIn('ask', shortcut.SETUP)
        self.assertEqual(shortcut.SETUP['token_url'], 'https://app.shortcut.com/settings/account/api-tokens')
        self.assertIn(shortcut.SETUP['token_url'], shortcut.SETUP['note'])
        self.assertNotIn('—', shortcut.SETUP['note'])

    def test_a_new_account_takes_the_workspace_and_names_from_the_token(self):
        self.member.update(name='Example Member', mention_name='example')
        self.member['workspace2']['name'] = 'Example Workspace'
        account = {**shortcut.SETUP['account']}
        shortcut.check({}, account, self.helpers)
        self.assertEqual((account['workspace'], account['workspace_name'], account['member_name']),
                         ('example-workspace', 'Example Workspace', 'Example Member'))
        self.assertNotIn('fixture-token', json.dumps(account))
        # Saved: a token from another workspace is refused, never switched to
        self.member['workspace2']['url_slug'] = 'other-workspace'
        with self.assertRaisesRegex(sources.SourceError, '^account_identity_mismatch$'):
            shortcut.check({}, account, self.helpers)
        self.assertEqual(account['workspace'], 'example-workspace')
        for slug in (None, '', '../x', 'bad slug'):
            self.member['workspace2']['url_slug'] = slug
            with self.subTest(slug=slug), self.assertRaisesRegex(sources.SourceError, '^shortcut_invalid_member$'):
                shortcut.check({}, {**shortcut.SETUP['account']}, self.helpers)

    def connect(self, token):
        import onboarding
        folder = Path(self.temp.name)
        config_path = folder / 'config.json'
        config_path.write_text(json.dumps({'database': str(folder / 'db.sqlite'), 'accounts': [], 'credentials': {}}))

        class UI(onboarding.UI):
            interactive, explains = True, False
            def __init__(self):
                self.said, self.asked = [], []
            def say(self, text=''):
                self.said.append(str(text))
            def ask(self, prompt, default=''):
                self.asked.append(prompt)
                return 'work:Example' if 'part of your life' in prompt.lower() else default
            def secret(self, prompt):
                return token if prompt.startswith('Shortcut API token') else ''
            def yes(self, prompt, default=True):
                return default
            def choose(self, prompt, options):
                self.asked.append(prompt)
                return options[0][0]

        ui = UI()
        return onboarding, config_path, ui, lambda: onboarding.connect(config_path, 'shortcut', ui, restart=False)

    def test_connect_asks_only_for_the_token_and_keeps_it_private(self):
        self.member.update(name='Example Member')
        self.member['workspace2']['name'] = 'Example Workspace'
        onboarding, config_path, ui, run = self.connect('fixture-token')
        with patch.object(onboarding, 'assistant', return_value=FOR_ONBOARDING):
            account = run()
        self.assertFalse([q for q in ui.asked if 'workspace' in q.lower()])
        self.assertEqual((account['workspace'], account['member_name']), ('example-workspace', 'Example Member'))
        self.assertNotIn('fixture-token', config_path.read_text())
        self.assertNotIn('fixture-token', '\n'.join(ui.said))
        form = onboarding.web_form({'accounts': []}, 'shortcut')
        self.assertEqual((form['ask'], form['secret'], form['token_url']),
                         ([], 'Shortcut API token', 'https://app.shortcut.com/settings/account/api-tokens'))

    def signed_in(self, expires_at=0, refresh='fixture-refresh-1'):
        """A sign-in from Sign in with Shortcut in a real private credential file, as the control plane hands it over."""
        path = Path(self.temp.name) / 'shortcut.env'
        grant = {'client_id': 'fixture-client', 'access_token': 'fixture-access-1', 'expires_at': expires_at,
                 **({'refresh_token': refresh} if refresh else {})}
        path.write_text(json.dumps(grant, separators=(',', ':')) + '\n')
        path.chmod(0o600)
        self.credential.side_effect = lambda config, name: path.read_text().strip()
        self.auth = ('Authorization', 'Bearer fixture-access-1')
        return {'credentials': {'shortcut': str(path)}}, path

    def test_a_sign_in_reads_with_its_access_token_as_bearer(self):
        config, path = self.signed_in(expires_at=4102444800)  # far ahead: no refresh
        shortcut.check(config, {**shortcut.SETUP['account']}, self.helpers)
        self.assertEqual([p for p, _ in self.requests], ['/api/v3/member'])
        self.assertEqual(self.refreshes, [])

    def test_a_sign_in_about_to_run_out_is_refreshed_and_kept_privately(self):
        config, path = self.signed_in(expires_at=1)
        self.refreshed = [{'access_token': 'fixture-access-2', 'refresh_token': 'fixture-refresh-2', 'expires_in': 3600}]
        self.auth = ('Authorization', 'Bearer fixture-access-2')
        shortcut.check(config, {**shortcut.SETUP['account']}, self.helpers)
        self.assertEqual(self.refreshes, [{'grant_type': 'refresh_token', 'refresh_token': 'fixture-refresh-1', 'client_id': 'fixture-client'}])
        kept = json.loads(path.read_text())
        self.assertEqual((kept['access_token'], kept['refresh_token'], kept['client_id']), ('fixture-access-2', 'fixture-refresh-2', 'fixture-client'))
        self.assertGreater(kept['expires_at'], 1)
        if os.name != 'nt':  # POSIX modes are not Windows ACLs; Windows runs the service inside WSL2
            self.assertEqual(path.stat().st_mode & 0o777, 0o600)
        self.assertEqual(sorted(p.name for p in path.parent.iterdir() if p.name.startswith('.shortcut')), [])  # no temp file left

    def test_shortcuts_opaque_tokens_and_its_own_expiry_field_are_taken(self):
        """Shortcut's own answer shape: opaque tokens (here with ':' and '!') and access_token_expires_at, no expires_in."""
        config, path = self.signed_in(expires_at=1)
        grant = {**json.loads(path.read_text()), 'access_token': 'sc:oat!fixture-access-1' + 'x' * 900}
        path.write_text(json.dumps(grant, separators=(',', ':')) + '\n')
        self.assertEqual(shortcut.signin(path.read_text().strip())['access_token'], grant['access_token'])
        self.refreshed = [{'access_token': 'sc:oat!fixture-access-2', 'refresh_token': 'sc:ort!fixture-refresh-2',
                           'access_token_expires_at': '2030-01-01T00:00:00Z', 'workspace2_slug': 'acme', 'token_type': 'Bearer'}]
        self.auth = ('Authorization', 'Bearer sc:oat!fixture-access-2')
        shortcut.check(config, {**shortcut.SETUP['account']}, self.helpers)
        kept = json.loads(path.read_text())
        self.assertEqual((kept['access_token'], kept['refresh_token'], kept['expires_at']),
                         ('sc:oat!fixture-access-2', 'sc:ort!fixture-refresh-2', 1893456000))
        self.assertIsNone(shortcut.signin(json.dumps({**kept, 'access_token': 'has a space'})))

    def test_a_turned_down_sign_in_refreshes_once_then_asks_to_sign_in_again(self):
        config, path = self.signed_in(expires_at=4102444800)
        calls = []
        respond = self.respond

        def refused_once(request, timeout):
            if request.full_url.endswith('/api/v3/member') and not calls:
                calls.append(1)
                raise urllib.error.HTTPError('unused', 401, 'fixture-access-1', {}, None)
            return respond(request, timeout)
        self.http.side_effect = refused_once
        self.refreshed = [{'access_token': 'fixture-access-2', 'expires_in': 3600}]
        self.auth = ('Authorization', 'Bearer fixture-access-2')
        shortcut.check(config, {**shortcut.SETUP['account']}, self.helpers)
        self.assertEqual(json.loads(path.read_text())['refresh_token'], 'fixture-refresh-1')  # not rotated: kept as it was
        # turned down again after a refresh, or a refresh refused: sign in again, never the token in the error
        self.http.side_effect = lambda request, timeout: (_ for _ in ()).throw(urllib.error.HTTPError('unused', 401, 'x', {}, None)) \
            if request.full_url != shortcut.OAUTH_TOKEN else respond(request, timeout)
        self.refreshed = [{'access_token': 'fixture-access-3', 'expires_in': 3600}]
        with self.assertRaisesRegex(sources.SourceError, '^shortcut_signin_expired:HTTP_401$'):
            shortcut.check(config, {**shortcut.SETUP['account']}, self.helpers)
        self.signed_in(expires_at=1)
        self.refreshed = [urllib.error.HTTPError('unused', 400, 'invalid_grant', {}, None)]
        with self.assertRaisesRegex(sources.SourceError, '^shortcut_signin_expired:HTTP_400$'):
            shortcut.check(config, {**shortcut.SETUP['account']}, self.helpers)
        self.signed_in(expires_at=1, refresh='')
        with self.assertRaisesRegex(sources.SourceError, '^shortcut_signin_expired$'):
            shortcut.check(config, {**shortcut.SETUP['account']}, self.helpers)

    def test_a_malformed_sign_in_is_no_credential(self):
        for value in ('{"client_id":"fixture-client"}', '{"client_id":"a b","access_token":"fixture-access"}', '{not json',
                      '{"client_id":"fixture-client","access_token":"fixture-access","expires_at":"soon"}', '[]'):
            self.credential.return_value = value
            with self.subTest(value=value), self.assertRaisesRegex(sources.SourceError, '^shortcut_credential_unavailable$'):
                shortcut.Source({}, ACCOUNT, self.helpers)

    def test_shortcut_signs_in_through_the_control_plane_with_a_token_as_the_fallback(self):
        from machine import services
        from machine.fleet import core as fleet
        import onboarding
        self.assertEqual(services.field('signin')['shortcut'], 'shortcut')
        self.assertIn('shortcut', fleet.SIGNIN_SOURCES)
        self.assertIn('shortcut', onboarding.DELIVERED)
        self.assertIn('shortcut', machine_sources_connectors.HOSTED_SIGNINS)
        self.assertNotIn('shortcut', machine_sources_connectors.SIGNIN_ONLY)  # the pasted token stays
        self.assertEqual((shortcut.SETUP['account_page'], shortcut.SETUP['secret']), ('source-shortcut', 'Shortcut API token'))
        self.assertNotIn('no_oauth', shortcut.SETUP)

    def test_a_refused_token_says_so_in_plain_words(self):
        self.member = urllib.error.HTTPError('unused', 401, 'fixture-token refused', {}, None)
        onboarding, _, ui, run = self.connect('fixture-token')
        with patch.object(onboarding, 'assistant', return_value=FOR_ONBOARDING), self.assertRaises(onboarding.SetupError) as caught:
            run()
        self.assertEqual((caught.exception.message, caught.exception.fix),
                         ('Shortcut didn’t accept that token', 'copy it again from Shortcut and paste it here'))
        self.assertNotIn('fixture-token', caught.exception.message + caught.exception.fix + '\n'.join(ui.said))


if __name__ == '__main__':
    unittest.main()
