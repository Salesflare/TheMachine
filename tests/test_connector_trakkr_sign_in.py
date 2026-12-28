"""Trakkr with its sign-in (connectors/trakkr.py, Tools and sign_in): a made-up Trakkr over real http on this computer. It signs
in on a page of its own and answers its MCP tools as Trakkr's documentation says: event-stream replies, each tool's endpoint JSON as
text, no output schema, a 401 that names its metadata. The brands and numbers are made up; nothing goes to Trakkr."""
import contextlib
import http.server
import json
import socket
from pathlib import Path
import sys
import tempfile
import threading
import time
import types
import unittest
import urllib.error
import urllib.parse
import urllib.request
from unittest import mock

import test_connector_trakkr as by_key
from machine.app.connect import ConnectApp
from machine.app.tool_sign_ins import ToolSignInsApp
from machine.credentials import own_chatgpt, tool_sign_in
from machine.credentials.vault import FileKey
import machine.main as machine_main
import machine.sources.connectors as connectors
from machine.sources import google_step, reading as sources
from machine.web.handler import make_handler
import onboarding

trakkr = connectors.load_connector('trakkr')  # the copy the app itself runs: another import would leave its address the real one
CONNECT = socket.socket.connect


def only_here(sock, address):
    """Nothing in this file ever reaches the real Trakkr."""
    if isinstance(address, tuple) and address[0] not in ('127.0.0.1', '::1'):
        raise AssertionError(f'a test tried to reach {address[0]}')
    return CONNECT(sock, address)


PATH_OF = {tool: path for path, tool in trakkr.TOOLS.items()}
KEY = 'sk_live_test_key'


class Trakkr(http.server.BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'

    def log_message(self, *_):
        pass

    def say(self, status, raw=b'', kind='application/json', **head):
        self.send_response(status)
        for name, value in {'Content-Type': kind, 'Content-Length': str(len(raw)), **{k.replace('_', '-'): v for k, v in head.items()}}.items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(raw)

    def json(self, status, answer, **head):
        self.say(status, json.dumps(answer).encode(), **head)

    def do_GET(self):
        test, base = self.server.test, self.server.base
        pages = {'/.well-known/oauth-protected-resource/mcp': {'resource': base + '/mcp', 'authorization_servers': [base], 'scopes_supported': ['trakkr:mcp']},
                 '/.well-known/oauth-authorization-server': {
                     'issuer': base, 'authorization_endpoint': base + '/mcp/oauth/authorize', 'token_endpoint': base + '/mcp/oauth/token',
                     'registration_endpoint': base + '/mcp/oauth/register', 'revocation_endpoint': base + '/mcp/oauth/revoke',
                     'grant_types_supported': ['authorization_code', 'refresh_token'], 'code_challenge_methods_supported': ['S256'],
                     'token_endpoint_auth_methods_supported': ['none', 'client_secret_post', 'client_secret_basic'], 'scopes_supported': ['trakkr:mcp', 'offline_access']}}
        self.json(200, {**pages[self.path], **{k: v for k, v in test.elsewhere.items() if k in pages[self.path]}}) if self.path in pages else self.json(404, {})

    def do_DELETE(self):
        self.say(405)

    def do_POST(self):
        test, base = self.server.test, self.server.base
        raw = self.rfile.read(int(self.headers['Content-Length'])).decode()
        if self.path == '/mcp':
            return self.mcp(test, json.loads(raw))
        if self.path == '/mcp/oauth/register':
            test.registered.append(json.loads(raw))
            return self.json(200, {'client_id': f'client-{len(test.registered)}', 'client_id_issued_at': 1, 'token_endpoint_auth_method': 'none', 'redirect_uris': test.registered[-1]['redirect_uris']})
        form = dict(urllib.parse.parse_qsl(raw))
        with test.lock:
            test.asked.append(form)
            if form['grant_type'] == 'refresh_token':
                if form['refresh_token'] != test.renews:  # each works once
                    return self.json(400, {'error': 'invalid_grant'})
            elif test.refuses:
                return self.json(*test.refuses.pop(0))
            test.number += 1
            test.access, test.renews = f'access-{test.number}', f'renew-{test.number}'
            return self.json(200, {'access_token': test.access, 'refresh_token': test.renews, 'token_type': 'Bearer', 'expires_in': test.lasts})

    def mcp(self, test, said):
        if self.headers.get('Authorization') != f'Bearer {test.access}':
            return self.json(401, {'error': 'invalid_token'}, WWW_Authenticate=f'Bearer error="invalid_token", resource_metadata="{self.server.base}/.well-known/oauth-protected-resource/mcp"')
        if 'id' not in said:
            return self.say(202)
        if said['method'] == 'initialize':
            result = {'protocolVersion': '2025-06-18', 'capabilities': {'tools': {}}, 'serverInfo': {'name': 'Trakkr', 'version': '1'}}
        elif said['method'] == 'tools/list':
            result = {'tools': [{'name': n, 'inputSchema': {'type': 'object'}} for n in test.tools]}
        else:
            if test.busy:
                status, head = test.busy.pop(0)
                return self.json(status, {'error': 'mcp_rate_limited'}, **head)
            result = test.answer(said['params']['name'], said['params']['arguments'])
        self.say(200, f'event: message\ndata: {json.dumps({"jsonrpc": "2.0", "id": said["id"], "result": result})}\n\n'.encode(), 'text/event-stream')


class Page:
    """The dashboard's setup as onboarding.WebUI gives it to a step, with the form filled in, and an owner who does `press` on
    Trakkr's page each time it is asked."""

    def __init__(self, secrets=None, answers=None, press=None, home=''):
        self.ui, self.asked = onboarding.WebUI(wait=2), []
        self.ui.home, self.ui.here, self.press = home, not home, press or self.allow
        if answers is not False:
            self.ui.prefill(answers or {'part of your life': 'work:Example', 'company': 'work:Example', 'You already have': 'add another Trakkr account'}, secrets)
        real = self.ui._ask

        def ask(kind, prompt, default='', options=None):
            page = (self.ui.extra or {}).get('google')
            if page:
                self.asked.append(page)
                threading.Thread(target=self.go, args=(page,), daemon=True).start()
            return real(kind, prompt, default, options)
        self.ui._ask = ask

    def go(self, page):
        while not self.ui.view()['question']:
            time.sleep(0.01)
        self.press(self, page, dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(page['url']).query)))

    def allow(self, _, page, asked):
        """On the Machine's own computer: the browser goes back to 127.0.0.1."""
        self.said = urllib.request.urlopen(asked['redirect_uri'] + '?' + urllib.parse.urlencode({'code': 'c', 'state': asked['state']}), timeout=5).read().decode()

    def paste(self, text):
        self.ui.answer(self.ui.view()['question']['id'], text)


class SignedIn(unittest.TestCase):
    def setUp(self):
        self.dir = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.registered, self.asked, self.refuses, self.busy, self.calls = [], [], [], [], []
        self.access, self.renews, self.number, self.lasts, self.lock = '', '', 0, 3600, threading.Lock()
        self.tools, self.elsewhere = [*PATH_OF, 'delete_brand', 'create_prompt'], {}
        self.change = lambda tool, args, answer: answer
        server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Trakkr)
        server.handle_error = lambda *_: None  # a connection the client closed
        server.test, server.base, server.daemon_threads = self, f'http://127.0.0.1:{server.server_port}', True
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        self.config = {'accounts': [], 'credentials': {}, 'database': str(self.dir / 'events.sqlite'), 'credential_broker_dir': str(self.dir / 'vault'),
                       'credential_broker_key': str(self.dir / 'key')}
        self.path = self.dir / 'config.json'
        self.path.write_text(json.dumps(self.config))
        self.store = machine_main.Store(self.dir / 'events.sqlite')
        self.helpers = types.SimpleNamespace(**{**vars(connectors.CONNECTOR_HELPERS), 'now': lambda: by_key.NOW})
        self.enterContext(mock.patch.dict(own_chatgpt._vaults, clear=True))
        self.enterContext(mock.patch.object(socket.socket, 'connect', only_here))
        self.enterContext(mock.patch.object(socket, 'getaddrinfo', side_effect=self.here(socket.getaddrinfo)))
        for thing, name, value in ((own_chatgpt, 'choose_key', lambda base, path: FileKey(path)), (trakkr, 'MCP', server.base + '/mcp'),
                                   (trakkr, 'HOSTS', ('127.0.0.1',)), (trakkr, 'PACE', 0)):
            self.enterContext(mock.patch.object(thing, name, value))
        # the numbers of the test with a key, asked and answered as its API
        self.rest = by_key.TrakkrTests()
        self.rest.brands = [{'id': by_key.BRAND, 'name': 'Example Tools', 'active': True, 'role': 'owner'}]
        self.rest.now, self.rest.scanned_today, self.rest.ignores_prompt = by_key.NOW, False, False

    @staticmethod
    def here(real):
        def look(host, *args, **more):
            if host not in ('127.0.0.1', '::1', 'localhost'):
                raise AssertionError(f'a test looked up {host}')
            return real(host, *args, **more)
        return look

    def test_the_app_runs_the_copy_these_tests_point_here(self):
        self.assertIs(onboarding.plugin('trakkr'), trakkr)
        with self.assertRaisesRegex(AssertionError, 'looked up'):
            socket.create_connection(('api.trakkr.ai', 443), timeout=1)

    def answer(self, tool, args):
        self.calls.append((tool, args))
        answer = self.change(tool, args, self.rest.answer(PATH_OF[tool], {k: str(v) for k, v in args.items()}))
        return answer if 'content' in answer else {'content': [{'type': 'text', 'text': json.dumps(answer)}]}

    def connect(self, page=None, **more):
        page = page or Page()
        account = onboarding.connect(self.path, 'trakkr', page.ui, restart=False, **more)
        return account, page

    def saved(self):
        return json.loads(self.path.read_text())

    def sync(self):
        config = self.saved()
        account = next(a for a in config['accounts'] if a['service'] == 'trakkr')
        return trakkr.sync(self.store, config, account, self.helpers)

    def rows(self):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute('SELECT account_id,source_id,kind,title,body FROM events ORDER BY 1,2')]

    def kept(self):
        return {k: v for k, v in tool_sign_in._records(own_chatgpt.vault(self.config)).items() if k.startswith(trakkr.KEPT)}

    def fails(self, category):
        with self.assertRaises(sources.SourceError) as caught:
            self.sync()
        self.assertEqual(caught.exception.category, category)
        return caught.exception

    def test_signing_in_and_the_same_messages_as_with_a_key(self):
        account, page = self.connect()
        [shown] = page.asked
        asked = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(shown['url']).query))
        self.assertEqual((shown['name'], shown['home'], shown['here'], shown['why']), ('Trakkr', False, True, ''))
        self.assertEqual((asked['scope'], asked['resource'], asked['code_challenge_method'], asked['prompt']), ('trakkr:mcp offline_access', trakkr.MCP, 'S256', 'consent'))
        self.assertIn('Go back to The Machine', page.said)
        self.assertEqual((account['id'], account['boundary']), ('trakkr', 'work:Example'))
        pointer = Path(self.saved()['credentials']['trakkr'])
        self.assertEqual(json.loads(pointer.read_text()), {'sign_in': next(iter(self.kept()))})
        self.assertEqual(self.sync()['events'], 31)
        signed_in = self.rows()
        self.assertEqual({t for t, _ in self.calls} - set(PATH_OF), set())
        self.assertEqual({a['response_format'] for t, a in self.calls if t in ('get_competitors', 'get_citations')}, {'detailed'})
        with self.store.connect() as db:
            db.execute('DELETE FROM events')
            db.execute('DELETE FROM checkpoints')
        pointer.write_text(KEY)
        with mock.patch('urllib.request.OpenerDirector.open', side_effect=lambda request, timeout: by_key.Response(json.dumps(self.rest.answer(
                urllib.parse.urlsplit(request.full_url).path.strip('/'), dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(request.full_url).query)))).encode())):
            self.sync()
        self.assertEqual(self.rows(), signed_in)

    def test_an_account_with_a_key_goes_on_without_doubles(self):
        (self.dir / 'trakkr.env').write_text(KEY)
        old = {**trakkr.SETUP['account'], 'boundary': 'work:Before'}
        self.config.update(accounts=[old], credentials={'trakkr': str(self.dir / 'trakkr.env')})
        self.path.write_text(json.dumps(self.config))
        self.store.commit_page('trakkr', {'through': '2026-11-14'}, [
            {'account_id': 'trakkr', 'source_id': 'trend:' + trakkr.key(by_key.BRAND), 'kind': 'trakkr.trend', 'occurred_at': '2026-11-14T00:00:00+00:00',
             'title': 'Before', 'body': 'Before', 'metadata': {}, 'deleted': False, 'reviewed': True}])
        self.connect()  # + Add, as someone new to it
        [account] = self.saved()['accounts']
        self.assertEqual((account['id'], account['boundary']), ('trakkr', 'work:Before'))
        self.sync()
        rows = self.rows()
        self.assertEqual({r[0] for r in rows}, {'trakkr'})
        self.assertEqual(len([r for r in rows if r[2] == 'trakkr.trend']), 1)
        self.assertEqual(len(self.kept()), 1)
        with self.subTest('another brand is another connection'):
            self.rest.brands = [{'id': 'another', 'name': 'Other Example', 'active': True}]
            self.connect()
            self.assertEqual(len(self.saved()['accounts']), 2)
            self.assertEqual(len(self.kept()), 2)  # each its own

    def test_reconnect_asks_only_whoever_has_a_key_and_a_refused_one_changes_nothing(self):
        (self.dir / 'trakkr.env').write_text(KEY)
        self.config.update(accounts=[{**trakkr.SETUP['account'], 'boundary': 'work:Example'}], credentials={'trakkr': str(self.dir / 'trakkr.env')})
        self.path.write_text(json.dumps(self.config))
        page = Page(answers=False)
        with mock.patch.object(page.ui, 'choose', return_value=False) as asked:
            self.rest.brands = []
            with self.assertRaisesRegex(onboarding.SetupError, 'tracks no brand yet'):
                self.connect(page, account_id='trakkr')
            self.assertEqual((self.dir / 'trakkr.env').read_text(), KEY)
            self.rest.brands = [{'id': by_key.BRAND, 'name': 'Example Tools'}]
            self.connect(page, account_id='trakkr')
            self.assertEqual([label for _, label in asked.call_args.args[1]], ['Sign in with Trakkr', 'Use an API key instead'])
            asked.reset_mock()
            self.connect(page, account_id='trakkr')
            asked.assert_not_called()
        self.assertEqual(len(self.saved()['accounts']), 1)
        self.connect(Page(), account_id='trakkr')
        self.assertEqual(len(self.kept()), 1)  # the ones before are gone
        self.assertEqual(len(self.registered), 1)  # known there once, however often it signs in

    def test_a_key_typed_in_the_form_or_on_a_page_that_only_takes_one_is_the_way(self):
        for ui in (Page({'Trakkr API key': KEY}).ui, onboarding.AnswersUI({}, {'Trakkr API key': KEY}), onboarding.UI(False)):
            self.assertFalse(trakkr.sign_in(self.config, dict(trakkr.SETUP['account']), ui))
        self.assertEqual(self.registered, [])

    def test_it_never_starts_where_the_page_can_not_come_back_by_itself(self):
        for why in ('another address', 'the port is taken', 'refused'):
            page = Page(home='https://machine.example/tool-sign-in' if why == 'refused' else '')
            page.ui.here = why == 'the port is taken'
            real = tool_sign_in.register

            def no(ways, redirect, opener=None, hosts=()):
                if redirect.startswith('https:'):
                    raise tool_sign_in.Refused('no_registration')
                return real(ways, redirect, opener, hosts)
            with self.subTest(why), mock.patch.object(tool_sign_in, 'register', no), \
                    mock.patch.object(google_step.http.server.ThreadingHTTPServer, '__init__', side_effect=OSError) if why == 'the port is taken' else contextlib.nullcontext(), \
                    self.assertRaisesRegex(onboarding.SetupError, 'can’t come back to this address') as caught:
                self.connect(page)
            self.assertIn('computer your Machine runs on', caught.exception.fix)
            self.assertEqual((page.asked, self.saved()['accounts'], self.kept()), ([], [], {}))

    def test_what_goes_wrong_asks_again(self):
        turns = iter([lambda page, asked: page.paste('https://trakkr.ai/settings'),
                      lambda page, asked: page.paste(asked['redirect_uri'] + '?error=access_denied&state=' + asked['state']),
                      lambda page, asked: page.paste(asked['redirect_uri'] + '?code=c&state=' + asked['state']),
                      lambda page, asked: page.paste(asked['redirect_uri'] + '?code=c&state=' + asked['state'])])
        self.refuses = [(401, {'error': 'invalid_client'})]
        with self.assertLogs('personal-assistant', 'INFO') as logs:
            _, page = self.connect(Page(press=lambda page, _, asked: next(turns)(page, asked)))
        self.assertEqual([p['why'] for p in page.asked], ['', 'address', 'denied', 'failed'])
        self.assertIn('grant=authorization_code status=401 error=invalid_client', ' '.join(logs.output))
        self.assertEqual(len(self.registered), 2)  # Trakkr didn't know it any more
        self.assertEqual(self.sync()['events'], 31)

    def test_on_a_hosted_machine_the_page_comes_back_to_the_dashboard(self):
        app = types.SimpleNamespace(config=self.config, connect_sessions={}, _tool_attempt=None)
        app.connect_came_back = lambda query: ConnectApp.connect_came_back(app, query)
        app.tool_sign_in_answer = lambda query: ToolSignInsApp.tool_sign_in_answer(app, query)
        sent, home = [], 'https://machine.example/tool-sign-in'
        browser = types.SimpleNamespace(send_response=sent.append, send_header=lambda k, v: sent.append((k, v)), end_headers=lambda: None)

        def press(page, shown, asked):
            self.assertEqual((asked['redirect_uri'], shown['home']), (home, True))
            app.connect_sessions['s'] = {'ui': page.ui, 'state': 'running'}
            for state in ('wrong', asked['state']):
                make_handler(app).get_tool_sign_in(browser, urllib.parse.urlsplit(f'/tool-sign-in?code=c&state={state}'))
        account, _ = self.connect(Page(press=press, home=home))
        self.assertEqual([v for k, v in (s for s in sent if isinstance(s, tuple)) if k == 'Location'], ['./#connections=signins', './#connections=add'])
        self.assertEqual(self.registered[0]['redirect_uris'], [home])
        self.assertEqual(self.sync()['events'], 31)

    def test_stopped_or_out_of_reach_nothing_is_left(self):
        page = Page(press=lambda page, shown, asked: page.ui.cancel())
        with self.assertRaisesRegex(onboarding.SetupError, 'Stopped'):
            self.connect(page)
        with mock.patch.object(tool_sign_in, 'found', side_effect=tool_sign_in.Refused('unreachable')), self.assertRaisesRegex(onboarding.SetupError, 'didn’t answer'):
            self.connect()
        with mock.patch.object(tool_sign_in, 'found', side_effect=tool_sign_in.Refused('not_offered')), self.assertRaisesRegex(onboarding.SetupError, 'didn’t sign this Machine in'):
            self.connect()
        self.assertEqual((self.saved()['accounts'], self.kept()), ([], {}))

    def test_it_is_renewed_after_a_restart_and_once_for_two_at_a_time(self):
        self.lasts = 10  # always near its end
        self.connect()
        own_chatgpt._vaults.clear()  # a restart: only what is on disk
        self.lasts = 3600
        name, got, before = next(iter(self.kept())), [], len(self.asked)
        both = [threading.Thread(target=lambda: got.append(tool_sign_in.access(self.config, name, trakkr.MCP))) for _ in range(2)]
        for one in both:
            one.start()
        for one in both:
            one.join()
        self.assertEqual((got, len(self.asked) - before), ([self.access] * 2, 1))
        self.access = 'revoked-meanwhile'  # turned down before its end: once more with a new one
        self.assertEqual(self.sync()['events'], 31)

    def test_a_sign_in_that_ended_says_to_sign_in_again(self):
        self.connect()
        self.access = self.renews = 'gone'
        error = self.fails('trakkr_signin_expired')
        self.assertTrue(sources.signin_ended(error))
        self.assertEqual(onboarding.hint(str(error), {'service': 'trakkr'}) or trakkr.SETUP['hints'][str(error)], 'Trakkr asks you to sign in again')
        self.fails('trakkr_signin_expired')
        self.connect(account_id='trakkr')
        self.assertEqual(self.sync()['events'], 31)

    def test_only_reading_tools_and_only_its_five(self):
        self.assertEqual(set(trakkr.TOOLS), set(trakkr.PATHS))
        self.connect()
        config = self.saved()
        source, before = trakkr.Source(config, config['accounts'][0], self.helpers), len(self.calls)
        for path, params in (('delete_brand', {}), ('list_brands', {}), ('get-scores', {'view': 'unknown'}), ('get-brands', {'view': 'x'})):
            with self.subTest(path), self.assertRaisesRegex(sources.SourceError, 'trakkr_path_not_allowed'):
                source.get(path, **params)
        self.assertEqual(len(self.calls), before)

    def test_an_answer_in_another_shape_is_refused_and_nothing_is_stored(self):
        self.connect()
        text = lambda words: {'content': [{'type': 'text', 'text': words}]}  # noqa: E731
        point = {'date': '2026-11-15', 'visibility': 42.3, 'presence': 61}
        for change in (text('Your visibility is 42.3 of 100, up 3 points.'), text('```json\n{"time_series": []}\n```'), {'content': []}, {'series': [point]},
                       {'time_series': [{**point, 'visibility': '42.3'}]}, {'time_series': [{**point, 'visibility': 4230}]}, {'time_series': [{**point, 'visibility': True}]},
                       {'time_series': [{**point, 'date': '15 November'}]}, {'time_series': [{'date': '2026-11-15'}]}, {'time_series': {'2026-11-15': point}},
                       {'time_series': [{**point, 'mentions': 'eighteen'}]}):
            self.change = lambda tool, args, answer: change if args.get('view') == 'time_series' else answer  # noqa: B023
            with self.subTest(str(change)[:60]):
                self.fails('trakkr_format_changed')
        self.assertEqual(self.rows(), [])
        self.change = lambda tool, args, answer: {'content': [{'type': 'text', 'text': 'Shown as a card.'}], 'structuredContent': answer}
        self.assertEqual(self.sync()['events'], 31)

    def test_what_the_plan_does_not_have_is_left_out(self):
        self.connect()
        self.tools = ['list_brands', 'get_visibility_scores']
        self.assertEqual(self.sync()['events'], 31)
        trend = next(r for r in self.rows() if r[2] == 'trakkr.trend')
        self.assertIn('Visibility score by day', trend[4])
        self.assertNotIn('Competitors', trend[4])
        self.tools = [*PATH_OF]
        self.change = lambda tool, args, answer: {'isError': True, 'content': [{'type': 'text', 'text': 'Not on your plan'}]} if tool == 'get_citations' else answer
        with self.assertLogs('personal-assistant', 'WARNING') as logs:
            self.sync()
        self.assertNotIn('plan', ' '.join(logs.output).replace('personal-assistant', ''))
        self.tools = ['get_citations']
        self.fails('trakkr_format_changed')

    def test_a_limit_waits_as_trakkr_says(self):
        self.connect()
        self.busy = [(429, {'Retry_After': '12'})]
        error = self.fails('trakkr_http')
        self.assertEqual((error.status, error.retry_after, sources.transient(error)), (429, 12, True))
        self.busy = [(429, {})]
        self.assertEqual(self.fails('trakkr_http').retry_after, 60)
        self.change = lambda tool, args, answer: {'isError': True, 'content': [{'type': 'text', 'text': '429 rate_limit_exceeded'}]}
        self.assertEqual(self.fails('trakkr_http').retry_after, 60)
        self.busy = [(503, {})]
        self.assertTrue(sources.transient(self.fails('trakkr_http')))

    def test_calls_keep_a_calm_pace(self):
        self.connect()
        with mock.patch.object(trakkr, 'PACE', 0.2), mock.patch.object(trakkr.time, 'sleep') as slept:
            self.sync()
        self.assertGreater(sum(c.args[0] > 0.1 for c in slept.call_args_list), 3)

    def brands(self, *ids):
        self.rest.brands = [{'id': i, 'name': f'Example {i[:3]}', 'active': True} for i in ids]

    def pointer(self):
        return json.loads(Path(self.saved()['credentials']['trakkr']).read_text())['sign_in']

    def test_signing_in_only_goes_to_trakkrs_own_hosts(self):
        for url, ok in (('https://trakkr.ai/a', True), ('https://api.trakkr.ai/mcp', True), ('https://API.Trakkr.ai/mcp', True), ('http://trakkr.ai/a', False),
                        ('https://trakkr.ai.example/a', False), ('https://nottrakkr.ai/a', False), ('https://trakkr.ai@evil.example/a', False),
                        ('https://evil.example\\.trakkr.ai/a', False), ('http://127.0.0.1/a', False), ('https://evil.example/trakkr.ai', False)):
            with self.subTest(url):
                self.assertEqual(tool_sign_in.safe(url, ('trakkr.ai',)), ok)
        for named in ('authorization_endpoint', 'token_endpoint', 'registration_endpoint', 'authorization_servers'):
            there = 'https://elsewhere.example/x'
            self.elsewhere = {named: [there] if named == 'authorization_servers' else there}
            with self.subTest(named), self.assertRaisesRegex(onboarding.SetupError, 'didn’t sign this Machine in'):
                self.connect()  # looking elsewhere.example up would fail the test
        self.assertEqual((self.registered, self.asked, self.saved()['accounts'], self.kept()), ([], [], [], {}))
        self.assertEqual(tool_sign_in.found(trakkr.MCP)['issuer'] if not self.elsewhere.clear() else '', trakkr.MCP.removesuffix('/mcp'))  # as before without hosts

    def test_a_saved_renewal_address_is_checked_again(self):
        self.lasts = 10  # near its end
        self.connect()
        store, name = own_chatgpt.vault(self.config), self.pointer()
        tool_sign_in._save(store, name, {**self.kept()[name], 'token': 'https://elsewhere.example/token'})
        before = len(self.asked)
        self.fails('trakkr_signin_expired')
        self.assertEqual(len(self.asked), before)

    def test_another_workspace_never_takes_a_connections_place(self):
        self.brands('one', 'two')
        self.connect()
        before, name = self.saved(), self.pointer()
        self.brands('three', 'four')
        with self.assertRaises(onboarding.SetupError) as caught:
            self.connect(account_id='trakkr')
        self.assertEqual((caught.exception.message, caught.exception.fix), ('That’s another Trakkr workspace', 'add it as its own connection'))
        self.assertEqual((self.saved(), self.pointer(), [*self.kept()]), (before, name, [name]))  # the refused sign-in is gone too
        with self.subTest('its first brand is no id: one in common is enough'):
            self.brands('zero', 'two')
            self.connect(account_id='trakkr')
            self.assertNotEqual(self.pointer(), name)
        with self.subTest('nobody can tell while the messages can not be read'), mock.patch.object(onboarding.left_accounts, 'asked', return_value=None), \
                self.assertRaisesRegex(onboarding.SetupError, 'couldn’t save the sign-in'):
            self.connect(account_id='trakkr')

    def test_adding_a_workspace_with_a_brand_that_is_read_here_renews_that_connection(self):
        self.brands('one', 'two')
        first, _ = self.connect()
        name = self.pointer()
        self.brands('zero', 'two', 'three')
        again, _ = self.connect()
        self.assertEqual((again['id'], again['boundary'], len(self.saved()['accounts'])), (first['id'], first['boundary'], 1))
        self.assertEqual([*self.kept()], [self.pointer()])
        self.assertNotEqual(self.pointer(), name)
        self.brands('four')
        other, _ = self.connect()
        self.assertEqual((other['id'] != 'trakkr', len(self.saved()['accounts']), len(self.kept())), (True, 2, 2))
        with self.subTest('disconnected and added again, it goes on under its own id'):
            onboarding.disconnect(self.path, 'trakkr')
            self.brands('two')
            self.assertEqual(self.connect()[0]['id'], 'trakkr')

    def test_the_sign_in_before_goes_only_once_the_new_one_is_saved(self):
        self.connect()
        name, seen, save = self.pointer(), [], onboarding.save

        def saving(*args, **more):
            seen.append(name in self.kept())
            return save(*args, **more)
        with mock.patch.object(onboarding, 'save', saving):
            self.connect(account_id='trakkr')
        self.assertEqual((seen, [*self.kept()]), ([True], [self.pointer()]))
        with self.subTest('it can not go now: connected all the same, and the next setup removes it'):
            with mock.patch.object(tool_sign_in, 'tidy', side_effect=OSError), self.assertLogs('personal-assistant', 'WARNING'):
                self.connect(account_id='trakkr')
            self.assertEqual(len(self.kept()), 2)
        with self.subTest('a file that can not be read now is no unused sign-in'):
            with mock.patch.object(trakkr.Path, 'read_text', side_effect=PermissionError), self.assertLogs('personal-assistant', 'WARNING'):
                trakkr.tidy(json.loads(self.path.read_bytes()))
            self.assertEqual(len(self.kept()), 2)
        trakkr.tidy(self.saved())
        self.assertEqual([*self.kept()], [self.pointer()])

    def test_a_sign_in_that_can_not_be_removed_stays_connected_and_says_so(self):
        self.connect()
        before, name = self.saved(), self.pointer()
        with mock.patch.object(tool_sign_in, 'forget', side_effect=OSError), self.assertLogs('personal-assistant', 'WARNING'), \
                self.assertRaisesRegex(onboarding.SetupError, 'Trakkr is still connected'):
            onboarding.disconnect(self.path, 'trakkr')
        self.assertEqual((self.saved(), self.pointer(), [*self.kept()]), (before, name, [name]))
        onboarding.disconnect(self.path, 'trakkr')
        self.assertEqual((self.saved()['accounts'], self.kept()), ([], {}))

    def test_only_what_was_checked_of_an_answer_is_passed_on_in_a_bounded_size(self):
        self.connect()
        config, long = self.saved(), 'x' * 5000
        source = trakkr.Source(config, config['accounts'][0], self.helpers)
        self.addCleanup(source.close)
        for path, params, row, kept in (
                ('get-brands', {}, {'id': 'b', 'name': long, 'website': 'javascript:alert(1)', 'secret': 'x'}, {'id': 'b', 'name': long[:trakkr.LONG], 'active': None, 'website': None}),
                ('get-brands', {}, {'id': 'b', 'name': 'B', 'website': 'example.org', 'active': True}, {'id': 'b', 'name': 'B', 'active': True, 'website': 'example.org'}),
                ('get-citations', {'view': 'list'}, {'url': 'javascript:alert(1)', 'prompts': [long, 7], 'competitors': 'Rival', 'note': 'x'},
                 {'url': None, 'domain': None, 'prompts': [long[:trakkr.LONG]], 'competitors': [], 'mentions_brand': None}),
                ('get-citations', {'view': 'list'}, {'url': 'https://example.org/' + long}, {'url': None, 'domain': None, 'prompts': [], 'competitors': [], 'mentions_brand': None}),
                ('get-citations', {'view': 'list'}, {'url': 'https://example.org/a', 'domain': 'example.org'},
                 {'url': 'https://example.org/a', 'domain': 'example.org', 'prompts': [], 'competitors': [], 'mentions_brand': None})):
            rows = trakkr.SHAPES[path, params.get('view')][0]
            self.change = lambda tool, args, answer: {rows: [row], 'about': long}  # noqa: B023
            with self.subTest(str(row)[:60]):
                self.assertEqual(source.get(path, **params, **({'brand_id': by_key.BRAND} if params else {})), {rows: [kept]})
        for row in ({'id': long, 'name': 'B'}, {'id': 'b', 'name': 'B', 'active': 'no'}):
            self.change = lambda tool, args, answer: {'brands': [row]}  # noqa: B023
            with self.subTest(str(row)[:40]), self.assertRaisesRegex(sources.SourceError, 'trakkr_format_changed'):
                source.get('get-brands')

    def test_disconnect_forgets_the_sign_in(self):
        self.connect()
        place = Path(self.saved()['credentials']['trakkr'])
        onboarding.disconnect(self.path, 'trakkr')
        self.assertEqual((self.kept(), place.exists()), ({}, False))
        self.sync_after = self.connect()[0]
        self.assertEqual(self.sync_after['id'], 'trakkr')


if __name__ == '__main__':
    sys.exit(unittest.main())
