"""The Machine's own sign-in to a tool server: a stand-in server that signs people in, over real http on this computer."""
import base64
import hashlib
import http.server
import json
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine import openclaw_off, openclaw_switch  # noqa: E402
from machine.app.tool_sign_ins import ToolSignInsApp  # noqa: E402
from machine.credentials import own_chatgpt, tool_sign_in  # noqa: E402
from machine.credentials.vault import FileKey  # noqa: E402
from machine.engine.tools import mcp_client, mcp_settings  # noqa: E402
from machine.owner_error import OwnerError  # noqa: E402
from machine.web.handler import make_handler  # noqa: E402


class Server(http.server.BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def say(self, status, answer, **head):
        data = json.dumps(answer).encode()
        self.send_response(status)
        for name, value in ({'Content-Length': str(len(data))} | {k.replace('_', '-'): v for k, v in head.items()}).items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        test, base = self.server.test, f'http://127.0.0.1:{self.server.server_port}'
        self.say(200, test.pages[self.path](base)) if self.path in test.pages else self.say(404, {})

    def do_POST(self):
        test, base = self.server.test, f'http://127.0.0.1:{self.server.server_port}'
        raw = self.rfile.read(int(self.headers['Content-Length'])).decode()
        if self.path == '/mcp':
            return self.say(401, {}, WWW_Authenticate=f'Bearer resource_metadata="{base}/about"')
        if self.path == '/register':
            test.registered.append(json.loads(raw))
            if test.no_web and test.registered[-1]['application_type'] == 'web':
                return self.say(400, {'error': 'invalid_redirect_uri'})
            return self.say(201, {'client_id': 'made-1', 'token_endpoint_auth_method': 'none'})
        form = dict(urllib.parse.parse_qsl(raw))
        test.asked.append(form)
        self.say(*test.answers.pop(0))


class ToolSignIn(unittest.TestCase):
    def setUp(self):
        self.folder = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.registered, self.asked, self.answers, self.no_web = [], [], [], False
        self.pages = {'/about': lambda b: {'resource': b + '/mcp', 'authorization_servers': [b], 'scopes_supported': ['read', 'write']},
                      '/.well-known/oauth-authorization-server': lambda b: {'issuer': b, 'authorization_endpoint': b + '/allow', 'token_endpoint': b + '/token',
                                                                            'registration_endpoint': b + '/register', 'code_challenge_methods_supported': ['S256']}}
        server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Server)
        server.test = self
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        self.url = f'http://127.0.0.1:{server.server_port}/mcp'
        settings = self.folder / 'openclaw.json'
        settings.write_text(json.dumps({'mcp': {'servers': {'crm': {'url': self.url, 'auth': 'oauth'}, 'own': {'command': 'x'}}}}))
        self.config = {'openclaw_off': 'unused', 'openclaw_config': str(settings), 'credential_broker_dir': str(self.folder / 'vault'), 'credential_broker_key': str(self.folder / 'key')}
        self.enterContext(mock.patch.dict(own_chatgpt._vaults, clear=True))
        self.enterContext(mock.patch.object(own_chatgpt, 'choose_key', lambda base, path: FileKey(path)))

    def pair(self, access, renew='r1', **more):
        return 200, {'access_token': access, 'refresh_token': renew, 'token_type': 'Bearer', 'expires_in': 3600, **more}

    def sign_in(self, access='a1', **more):
        attempt = tool_sign_in.Attempt(self.config, 'crm', self.url, **more)
        self.addCleanup(attempt.end)
        self.answers.append(self.pair(access))
        asked = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(attempt.url).query))
        return attempt, asked

    def test_the_whole_way_with_the_browser_on_this_computer(self):
        attempt, asked = self.sign_in()
        self.assertEqual((asked['client_id'], asked['scope'], asked['resource'], asked['code_challenge_method']), ('made-1', 'read write', self.url, 'S256'))
        self.assertEqual(self.registered[0]['redirect_uris'], [asked['redirect_uri']])
        with self.assertRaises(urllib.error.HTTPError):  # another page's answer is not this one's
            urllib.request.urlopen(asked['redirect_uri'] + '?code=c&state=wrong', timeout=5)
        page = urllib.request.urlopen(asked['redirect_uri'] + '?code=c1&state=' + asked['state'], timeout=5)
        self.assertIn('signed in', page.read().decode())
        self.assertNotIn('c1', page.url)
        self.assertEqual(attempt.outcome, 'signed_in')
        form = self.asked[0]
        self.assertEqual(base64.urlsafe_b64encode(hashlib.sha256(form['code_verifier'].encode()).digest()).decode().rstrip('='), asked['code_challenge'])
        self.assertEqual((form['code'], form['resource'], form['redirect_uri']), ('c1', self.url, asked['redirect_uri']))
        self.assertEqual(tool_sign_in.access(self.config, 'crm', self.url), 'a1')
        with self.assertRaises(tool_sign_in.Refused):  # the same name at another address gets nothing
            tool_sign_in.access(self.config, 'crm', 'https://other.example/mcp')

    def test_it_is_renewed_once_before_its_end_and_when_the_server_turns_it_down(self):
        attempt, asked = self.sign_in()
        self.assertTrue(attempt.answered(f'code=c&state={asked["state"]}'))
        self.answers.append(self.pair('a2', 'r2'))
        self.assertEqual(tool_sign_in.access(self.config, 'crm', self.url, rejected='a1'), 'a2')
        self.assertEqual((self.asked[-1]['grant_type'], self.asked[-1]['refresh_token']), ('refresh_token', 'r1'))
        self.assertEqual(tool_sign_in.access(self.config, 'crm', self.url, rejected='a1'), 'a2')  # another call that still had the old one
        self.assertEqual(len(self.asked), 2)
        later = lambda: tool_sign_in.time.time() + 3590  # noqa: E731
        self.answers += [(503, {}), self.pair('a3', 'r3')]
        for _ in range(2):  # it isn't asked again at every call
            with self.assertRaisesRegex(tool_sign_in.Refused, 'unreachable'):
                tool_sign_in.access(self.config, 'crm', self.url, now=later)
        self.assertEqual(len(self.asked), 3)
        self.assertEqual(tool_sign_in.access(self.config, 'crm', self.url, now=lambda: later() + tool_sign_in.AGAIN + 1), 'a3')
        self.answers.append((401, {}))  # a gate in between, not the server's own word: the sign-in stays
        with self.assertRaisesRegex(tool_sign_in.Refused, 'refused'):
            tool_sign_in.access(self.config, 'crm', self.url, rejected='a3')
        self.assertEqual(tool_sign_in.status(self.config, {'crm': self.url}), {'crm': 'ok'})
        self.answers.append((400, {'error': 'invalid_grant'}))
        with self.assertRaisesRegex(tool_sign_in.Refused, 'ended'):
            tool_sign_in.access(self.config, 'crm', self.url, rejected='a3', now=lambda: tool_sign_in.time.time() + tool_sign_in.AGAIN + 1)
        self.assertEqual(tool_sign_in.status(self.config, {'crm': self.url}), {'crm': 'ended'})

    def test_a_registration_that_is_kept_is_used_again(self):
        first, again = (self.sign_in(away=True, heard=True, keep='client:crm')[1] for _ in range(2))
        self.assertEqual((first['client_id'], first['redirect_uri'], len(self.registered)), (again['client_id'], again['redirect_uri'], 1))
        self.assertEqual(self.sign_in(away=True, home='https://machine.example/tool-sign-in', keep='client:crm')[1]['redirect_uri'], 'https://machine.example/tool-sign-in')
        self.assertEqual(len(self.registered), 2)  # another address to come back to
        self.no_web = True
        tool_sign_in.forget(self.config, 'client:crm')
        with self.assertLogs('personal-assistant', 'INFO') as logs:
            here = self.sign_in(away=True, heard=True, keep='client:crm')[1]['redirect_uri']
            for _ in range(2):  # never this computer's address instead, also with a registration for it
                with self.assertRaisesRegex(tool_sign_in.Refused, 'no_return'):
                    self.sign_in(away=True, home='https://machine.example/tool-sign-in', keep='client:crm')
        self.assertTrue(here.startswith('http://127.0.0.1:'))
        with self.assertRaisesRegex(tool_sign_in.Refused, 'no_return'):
            self.sign_in(away=True)
        self.assertEqual(len(self.registered), 5)
        self.assertIn('back=dashboard status=400 error=invalid_redirect_uri', logs.output[0])
        self.assertNotIn('machine.example', ' '.join(logs.output))
        self.no_web = False  # it only refused for a while
        self.assertEqual(self.sign_in(away=True, home='https://machine.example/tool-sign-in', keep='client:crm')[1]['redirect_uri'], 'https://machine.example/tool-sign-in')

    def test_a_server_that_points_elsewhere_or_offers_nothing_is_refused(self):
        about, ways = self.pages['/about'], self.pages['/.well-known/oauth-authorization-server']
        for page, change, why in (('/about', lambda b: {**about(b), 'resource': 'https://other.example/mcp'}, 'address'),
                                  ('/about', lambda b: {**about(b), 'authorization_servers': ['http://other.example']}, 'address'),
                                  ('/.well-known/oauth-authorization-server', lambda b: {**ways(b), 'token_endpoint': 'http://other.example/token'}, 'not_offered'),
                                  ('/.well-known/oauth-authorization-server', lambda b: {**ways(b), 'issuer': 'https://other.example'}, 'address'),
                                  ('/.well-known/oauth-authorization-server', lambda b: {**ways(b), 'code_challenge_methods_supported': ['plain']}, 'not_offered'),
                                  ('/.well-known/oauth-authorization-server', lambda b: {k: v for k, v in ways(b).items() if k != 'registration_endpoint'}, 'no_registration')):
            with self.subTest(why), mock.patch.dict(self.pages, {page: change}), self.assertRaisesRegex(tool_sign_in.Refused, why):
                tool_sign_in.Attempt(self.config, 'crm', self.url)

    def test_a_sign_in_under_a_path_of_the_same_site_that_renews_only_when_asked(self):
        about, ways = self.pages['/about'], self.pages['/.well-known/oauth-authorization-server']
        with mock.patch.dict(self.pages, {'/about': lambda b: {**about(b), 'scopes_supported': ['openid', 'offline_access']},
                                          '/.well-known/oauth-authorization-server': lambda b: {**ways(b), 'issuer': b + '/oidc', 'authorization_response_iss_parameter_supported': True}}):
            for iss, outcome in (('', 'refused'), ('https://other.example/oidc', 'refused'), (self.url[:-4] + '/oidc', 'signed_in')):
                with self.subTest(iss):
                    attempt, asked = self.sign_in()
                    self.assertEqual((asked['prompt'], asked['scope']), ('consent', 'openid offline_access'))
                    attempt.answered(urllib.parse.urlencode({'code': 'c', 'state': asked['state'], **({'iss': iss} if iss else {})}))
                    self.assertEqual(attempt.outcome, outcome)
        self.assertEqual(self.registered[0]['application_type'], 'native')

    def test_a_client_made_for_openclaw_is_used_only_where_new_ones_are_not_taken(self):
        given = {'clientId': 'theirs', 'clientSecret': 'theirs-only'}
        attempt, asked = self.sign_in(given=given)
        attempt.answered(f'code=c&state={asked["state"]}')
        self.assertEqual((asked['client_id'], 'client_secret' in self.asked[-1]), ('made-1', False))
        ways = self.pages['/.well-known/oauth-authorization-server']
        with mock.patch.dict(self.pages, {'/.well-known/oauth-authorization-server': lambda b: {k: v for k, v in ways(b).items() if k != 'registration_endpoint'}}):
            self.assertEqual(self.sign_in(given=given)[1]['client_id'], 'theirs')

    def test_the_engine_uses_it_and_never_openclaws(self):
        given = {'url': self.url, 'auth': 'oauth'}
        with mock.patch.object(mcp_settings, 'kept_key', side_effect=AssertionError('OpenClaw’s')), mock.patch.object(mcp_settings, 'renew', side_effect=AssertionError('OpenClaw’s')):
            sign = mcp_settings.signer(self.config, 'crm', given)
            with self.assertRaisesRegex(mcp_client.SignIn, 'Connections'):
                sign()
            attempt, asked = self.sign_in()
            attempt.answered(f'code=c&state={asked["state"]}')
            self.assertEqual(sign(), 'a1')

    def test_the_tools_page_comes_back_to_the_dashboard(self):
        app = ToolSignInsApp()
        app.connect_came_back = lambda query: False  # no setup under + Add waits for it
        app.config = {**self.config, 'dashboard_host': 'machine.example', 'dashboard_path': '/assistant'}
        act = lambda **args: app.tool_sign_in_action('tool_sign_in', args, owner_dashboard=True)  # noqa: E731
        asked = lambda started: dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(started['url']).query))  # noqa: E731
        started = act(do='sign_in', server='crm', away=True, origin='https://machine.example')
        self.assertEqual(asked(started)['redirect_uri'], 'https://machine.example/assistant/tool-sign-in')
        self.answers.append(self.pair('a1'))
        sent = []
        page = SimpleNamespace(send_response=sent.append, send_header=lambda k, v: sent.append((k, v)), end_headers=lambda: None)
        make_handler(app).get_tool_sign_in(page, urllib.parse.urlsplit(f'/tool-sign-in?code=c9&state={asked(started)["state"]}'))
        self.assertEqual(sent[:2], [303, ('Location', './#connections=signins')])
        self.assertEqual((self.asked[-1]['redirect_uri'], app.tool_sign_ins_view()[0]['state']), ('https://machine.example/assistant/tool-sign-in', 'ok'))
        make_handler(app).get_tool_sign_in(page, urllib.parse.urlsplit('/tool-sign-in?code=c9&state=wrong'))  # late, or not ours: only back to the list
        with self.assertRaisesRegex(OwnerError, 'can’t come back to this address'):
            act(do='sign_in', server='crm', away=True, origin='https://other.example')
        app.config.update(dashboard_aliases=['Alias.example:8443'], dashboard_alias_path='/assistant/')  # open at its other address
        other = act(do='sign_in', server='crm', away=True, origin='https://alias.example:8443')
        self.assertEqual(asked(other)['redirect_uri'], 'https://alias.example:8443/assistant/tool-sign-in')
        self.no_web = True  # a tool that takes only an app's own address
        with self.assertRaisesRegex(OwnerError, 'can’t come back to this address'):
            act(do='sign_in', server='crm', away=True, origin='https://machine.example')
        act(do='cancel')

    def test_before_the_switch_and_it_is_still_there_after(self):
        path = self.folder / 'config.json'
        path.write_text(json.dumps({**self.config, 'openclaw_off': None, 'dashboard_host': 'machine.example'}))
        self.assertEqual(openclaw_switch.sign_ins(path), ('https://machine.example/#connections=signins', ['crm']))
        before = json.loads(path.read_text())
        self.assertEqual((before['openclaw_want'], openclaw_off.on(before), openclaw_off.followed(before)), ('unused', False, False))
        app = ToolSignInsApp()
        app.config = self.config = before
        self.assertTrue(app.tool_sign_ins_view()[0]['works'])
        attempt, asked = self.sign_in()
        attempt.answered(f'code=c&state={asked["state"]}')
        with mock.patch.object(mcp_settings, 'kept_key', return_value='openclaws'):
            self.assertNotEqual(mcp_settings.signer(before, 'crm', {'url': self.url, 'auth': 'oauth'})(), 'a1')  # OpenClaw's until the switch
        self.assertEqual(openclaw_switch.sign_ins(path)[1], [])
        self.assertEqual(mcp_settings.signer({**before, 'openclaw_off': 'unused'}, 'crm', {'url': self.url, 'auth': 'oauth'})(), 'a1')

    def test_the_dashboards_part(self):
        app = ToolSignInsApp()
        app.config = self.config
        act = lambda **args: app.tool_sign_in_action('tool_sign_in', args, owner_dashboard=True)  # noqa: E731
        with self.assertRaises(ValueError):
            app.tool_sign_in_action('tool_sign_in', {'do': 'sign_in', 'server': 'crm'})
        self.assertEqual([(x['name'], x['state']) for x in app.tool_sign_ins_view()], [('crm', 'none')])
        self.answers.append(self.pair('a1'))
        started = act(do='sign_in', server='crm')
        self.assertTrue(started['tool_sign_ins'][0]['waiting'])
        state = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(started['url']).query))['state']
        with self.assertRaises(OwnerError):
            app.tool_sign_in_answer('code=c&state=other')
        with self.assertRaises(ValueError):  # nobody pastes an address
            act(do='answer', address=f'http://127.0.0.1:23456/auth/callback?code=c&state={state}')
        app.tool_sign_in_answer(f'code=c&state={state}')
        done = app.tool_sign_ins_view()[0]
        self.assertEqual((done['state'], done['waiting'], done['problem']), ('ok', False, None))
        self.assertNotIn('a1', json.dumps(done))
        self.assertEqual(act(do='sign_out', server='crm')['tool_sign_ins'][0]['state'], 'none')
        with self.assertRaises(OwnerError):
            act(do='sign_in', server='own')
        app.config = {**self.config, 'openclaw_off': None, 'openclaw_want': 'off'}  # before a hosted Machine switches
        self.assertEqual([(x['state'], x['works']) for x in app.tool_sign_ins_view()], [('none', True)])
        app.config = {**self.config, 'openclaw_off': None}  # OpenClaw has its own then
        self.assertIsNone(app.tool_sign_ins_view())


if __name__ == '__main__':
    unittest.main()
