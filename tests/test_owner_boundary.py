import ast
import base64
import http.client
import importlib.util
import json
import re
import hashlib
from pathlib import Path
import socket
import tempfile
import threading
import unittest
from unittest import mock
from unittest.mock import patch
import dashboard_parts
import login_import
from seams import patch_everywhere  # noqa: E402
import served  # noqa: E402
from machine.web import serving  # noqa: E402

spec = importlib.util.spec_from_file_location('owner_boundary_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)

TOKEN = 'test-token'


def action_sets(source):
    """[(line, name)] of the *_ACTIONS a module sets to a set, tuple or list (or to one put together), or adds to."""
    found = []
    for node in ast.parse(source).body:
        target = node.targets[0] if isinstance(node, ast.Assign) else getattr(node, 'target', None)
        if isinstance(target, ast.Name) and target.id.endswith('_ACTIONS') and getattr(node, 'value', None):
            value = node.value.args[0] if isinstance(node.value, ast.Call) and node.value.args else node.value
            if isinstance(node, ast.AugAssign) or isinstance(value, (ast.Set, ast.Tuple, ast.List, ast.SetComp, ast.BinOp)):
                found.append((node.lineno, target.id))
    return found


def without_control_plane(page):
    """The page without the action:'x' bodies the dashboard posts to the control plane on its own host (/_machine/*, cloud/web), not to
    this Machine: those of a call to a function that fetches a /_machine/ URL, or that passes its body on to one. Only
    a body written right in such a call counts; anything else stays an app action."""
    defs = {m[1]: m[2] for m in re.finditer(r"^(?:async )?function (\w+)\(([^\n]*(?:\n[ \t][^\n]*)*)", page, re.M)}
    calls = {name for name, text in defs.items() if "fetch('/_machine/" in text}
    while True:
        more = {name for name, text in defs.items() if name not in calls and any(re.search(rf"\b{c}\(", text) for c in calls)}
        if not more:
            break
        calls |= more
    if not calls:
        return page
    return re.sub(rf"\b((?:{'|'.join(sorted(calls))})\((?:'[a-z_]+',)?\{{)action:'[a-z_]+'", r"\1", page)


class OwnerBoundary(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = a.Store(Path(self.temp.name) / 'events.sqlite')
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message',
                                             'occurred_at': a.now(), 'title': 'Evidence', 'body': 'Body',
                                             'metadata': {}, 'deleted': False}])
        self.sid = self.store.suggest('task', 'Prepare', 'I can draft this.', [1])['id']
        self.app = object.__new__(a.App)
        self.app.store, self.app.token, self.app.stop = self.store, TOKEN, threading.Event()
        self.app.graph_dirty = threading.Event()
        self.app.owner_token = 'owner-key'
        self.app.config = {'accounts': [], 'tailscale_owner': 'owner@example.com',
                           'dashboard_host': 'machine.example:8443', 'port': 0, 'http_timeout': 1}

    def decisions(self):
        return self.store.snapshot([])['decisions']

    # Action layer

    def test_agent_style_decision_is_refused(self):
        for decision_id in ['agent-1', 'owner-chat-1', '']:
            with self.assertRaises(ValueError):
                self.app.action('decide', {'suggestion_id': self.sid, 'choice': 'accept',
                                           'decision_id': decision_id, 'source': 'telegram'})
        self.assertEqual(self.decisions(), [])

    def test_client_supplied_source_is_ignored(self):
        self.app.action('decide', {'suggestion_id': self.sid, 'choice': 'other', 'feedback': 'Shorter please',
                                   'decision_id': 'telegram:cb1', 'source': 'anything-else'})
        self.assertEqual(self.decisions()[0]['source'], 'telegram')

    def test_unverified_feedback_is_not_shown_as_owner_request(self):
        self.store.decide(self.sid, 'other', 'Injected instruction', 'legacy-agent', 'agent')
        card = next(s for s in self.store.snapshot([])['suggestions'] if s['id'] == self.sid)
        self.assertIsNone(card['latest_feedback'])
        self.store.decide(self.sid, 'other', 'Real owner text', 'telegram:cb2', 'telegram')
        card = next(s for s in self.store.snapshot([])['suggestions'] if s['id'] == self.sid)
        self.assertEqual(card['latest_feedback']['feedback'], 'Real owner text')

    # HTTP layer

    def test_complete_merge_diff_is_owner_only_and_bound_to_saved_revision(self):
        import test_self_fix as sf
        fixture=sf.Merge();fixture.setUp();self.addCleanup(fixture.doCleanups)
        clone=fixture.fix()
        (clone/'large.py').write_text('long_text='+repr('x'*70000)+'\n')
        sf.git(clone,'add','.');sf.git(clone,'commit','-qm','Large reviewed diff')
        action=fixture.action(clone)
        expected=sf.n.full_merge_diff(action).encode()
        self.store.decide(self.sid,'accept','','owner','dashboard');self.store.prepare(self.sid,'Fix ready.',next_action=action)
        port=self.serve();url='/api/merge-diff?id='+self.sid+'&revision='+action['revision']
        def get(path,headers):
            conn=http.client.HTTPConnection('127.0.0.1',port);conn.request('GET',path,headers=headers)
            response=conn.getresponse();data=response.read();conn.close();return response.status,data
        owner={'Host':'machine.example:8443','Tailscale-User-Login':'owner@example.com'}
        self.assertEqual(get(url,{'Authorization':'Bearer '+TOKEN})[0],403)
        self.assertEqual(get(url,owner),(200,expected))
        self.assertEqual(get(url.replace(action['revision'],'000000000000'),owner)[0],404)
        (clone/'large.py').write_text('newer=1\n');sf.git(clone,'commit','-qam','Clone branch moved')
        self.assertEqual(get(url,owner),(200,expected))


    def serve(self):
        return served.serve(self)  # workers stubbed, every thread joined before the folder goes

    def post(self, port, body, headers):
        conn = http.client.HTTPConnection('127.0.0.1', port, timeout=10)
        conn.request('POST', '/api/action', json.dumps(body), {'Content-Type': 'application/json', **headers})
        response = conn.getresponse()
        return response.status, response.read()

    def test_result_preview_requires_owner_and_task_link(self):
        reports=Path(self.temp.name)/'memory/assistant';reports.mkdir(parents=True)
        (reports/'261011-result.md').write_text('Exact private draft')
        with self.store.connect() as db:db.execute('UPDATE suggestions SET body=?',('memory/assistant/261011-result.md',))
        with patch_everywhere(a,'WORKSPACE',Path(self.temp.name)):
            port=self.serve()
            def get(path,headers):
                conn=http.client.HTTPConnection('127.0.0.1',port)
                conn.request('GET',path,headers=headers);r=conn.getresponse();body=r.read();conn.close();return r.status,body
            url='/api/result?id='+self.sid+'&file=memory/assistant/261011-result.md'
            self.assertEqual(get(url,{'Authorization':'Bearer '+TOKEN})[0],403)
            owner={'Host':'machine.example:8443','Tailscale-User-Login':'owner@example.com'}
            status,body=get(url,owner);self.assertEqual(status,200);self.assertEqual(json.loads(body)['text'],'Exact private draft')
            self.assertEqual(get('/api/result?id='+self.sid+'&file=secret.txt',owner)[0],404)

    def test_browser_view_is_owner_only_and_its_websocket_only_from_the_dashboard(self):
        web = Path(self.temp.name, 'web'); web.mkdir(); (web / 'vnc.html').write_text('<html>viewer</html>')
        self.app.config.update(browser_vnc=str(Path(self.temp.name, 'none.sock')), browser_novnc=str(web))
        port = self.serve()
        def get(path, headers):
            conn = http.client.HTTPConnection('127.0.0.1', port)
            conn.request('GET', path, headers=headers); r = conn.getresponse(); body = r.read(); conn.close(); return r.status, body
        owner = {'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com'}
        self.assertEqual(get('/browser/vnc.html', owner), (200, b'<html>viewer</html>'))
        conn = http.client.HTTPConnection('127.0.0.1', port); conn.request('GET', '/browser/vnc.html', headers=owner); r = conn.getresponse(); r.read(); conn.close()
        self.assertIn("frame-ancestors 'self'", r.getheader('Content-Security-Policy'))  # the dashboard's own pane only
        self.assertEqual(json.loads(get('/browser/mandatory.json', owner)[1]), {'path': '/browser/websockify'})  # none in this noVNC
        self.assertEqual(get('/browser/other.json', owner)[0], 404)
        (web / 'vnc.html').write_text('<html><head></head>viewer</html>'); (web / 'defaults.json').write_text('{"bell": "off"}'); (web / 'mandatory.json').write_text('{}')
        for short in ('/browser', '/browser/'):  # the short link: vnc.html itself, its files resolving under /browser/
            status, body = get(short, owner)
            self.assertEqual(status, 200); self.assertIn(b'<head><base href="/browser/">', body)
            self.assertEqual(get(short, {'Host': 'machine.example:8443', 'Tailscale-User-Login': 'other@example.com'})[0], 403)
            self.assertEqual(get(short, {'Authorization': 'Bearer ' + TOKEN})[0], 403)
            self.assertEqual(get(short, {})[0], 403)
        self.assertEqual(json.loads(get('/browser/defaults.json', owner)[1]), {'bell': 'off', 'autoconnect': True, 'reconnect': True, 'resize': 'off', 'view_clip': True, 'frame': 'window'})
        self.assertEqual(json.loads(get('/browser/mandatory.json', owner)[1]), {'path': '/browser/websockify'})
        self.assertEqual(get('/browser/defaults.json', {'Authorization': 'Bearer ' + TOKEN})[0], 403)
        self.assertEqual(get('/browserx', owner)[0], 404)
        with patch.object(a.browser_viewer, 'window_region', return_value={'x': 0.5, 'y': 0, 'w': 0.5, 'h': 1}):
            self.assertEqual(json.loads(get('/browser/region', owner)[1]), {'region': {'x': 0.5, 'y': 0, 'w': 0.5, 'h': 1}, 'focus': None})
            # a password export waits on the owner's master password: where it is, on the screen, for a phone to zoom to
            with patch.object(login_import, 'export_focus', return_value={'x': 0.5, 'y': 0.25, 'w': 0.5, 'h': 0.5}):
                self.assertEqual(json.loads(get('/browser/region', owner)[1])['focus'], {'x': 0.75, 'y': 0.25, 'w': 0.25, 'h': 0.5})
                self.assertEqual(json.loads(get('/browser/focus', owner)[1]), {'focus': {'x': 0.75, 'y': 0.25, 'w': 0.25, 'h': 0.5}})
            self.assertEqual(json.loads(get('/browser/focus', owner)[1]), {'focus': None})
            self.assertEqual(get('/browser/focus', {'Authorization': 'Bearer ' + TOKEN})[0], 403)
            self.assertEqual(get('/browser/region', {'Authorization': 'Bearer ' + TOKEN})[0], 403)
        self.assertEqual(get('/browser/vnc.html', {'Host': 'machine.example:8443', 'Tailscale-User-Login': 'other@example.com'})[0], 403)
        self.assertEqual(get('/browser/vnc.html', {'Authorization': 'Bearer ' + TOKEN})[0], 403)
        upgrade = {**owner, 'Upgrade': 'websocket', 'Connection': 'Upgrade', 'Sec-WebSocket-Key': base64.b64encode(b'the sample nonce').decode(), 'Sec-WebSocket-Version': '13'}
        self.assertEqual(get('/browser/websockify', {**upgrade, 'Origin': 'https://evil.example'})[0], 403)
        self.assertEqual(get('/browser/websockify', upgrade)[0], 403)  # no Origin at all
        self.assertEqual(get('/browser/websockify', {**upgrade, 'Origin': 'https://machine.example:8443'})[0], 502)  # owner, but no screen here
        self.assertEqual(get('/browser', {**upgrade, 'Origin': 'https://evil.example'})[0], 403)
        self.assertEqual(get('/browser', upgrade)[0], 403)
        self.app.config.pop('browser_vnc')
        self.assertEqual(get('/browser/vnc.html', owner)[0], 404)
        self.assertEqual(get('/browser', owner)[0], 404)

    def test_caddy_forwarded_peer_is_identified_by_tailscale_whois(self):
        port=self.serve()
        def get(headers):
            conn=http.client.HTTPConnection('127.0.0.1',port)
            conn.request('GET','/',headers=headers);r=conn.getresponse();r.read();conn.close();return r.status
        whois=lambda ip:{'100.1.1.1':'owner@example.com','100.2.2.2':'other@example.com'}.get(ip,'')
        caddy={'Host':'machine.example:8443','X-Tailnet-Proxy':'caddy-key'}
        with patch_everywhere(a,'tailnet_login',side_effect=whois), mock.patch.object(serving,'proxy_key',return_value='caddy-key'):
            self.assertEqual(get({**caddy,'X-Tailnet-Client':'100.1.1.1'}),200)
            self.assertEqual(get({**caddy,'X-Tailnet-Client':'100.2.2.2'}),403)
            # A forwarded peer's own claim of the owner login doesn't count.
            self.assertEqual(get({**caddy,'X-Tailnet-Client':'100.2.2.2','Tailscale-User-Login':'owner@example.com'}),403)
            self.assertEqual(get({**caddy,'Host':'elsewhere.example','X-Tailnet-Client':'100.1.1.1'}),403)
            # 0-RTT: Caddy sends the peer header empty and its own X-Forwarded-For.
            self.assertEqual(get({**caddy,'X-Tailnet-Client':'','X-Forwarded-For':'100.1.1.1'}),200)
            self.assertEqual(get({**caddy,'X-Tailnet-Client':'','X-Forwarded-For':'100.2.2.2'}),403)

    def test_a_peer_header_not_from_your_own_caddy_counts_for_nothing(self):
        # Tailscale Serve passes custom headers on: someone reaching it names the owner's address. Serve sets their own
        # login, or their real address last in X-Forwarded-For; with a key, only Caddy's X-Tailnet-Proxy counts.
        port=self.serve()
        def get(headers):
            conn=http.client.HTTPConnection('127.0.0.1',port)
            conn.request('GET','/',headers=headers);r=conn.getresponse();r.read();conn.close();return r.status
        whois=lambda ip:{'100.1.1.1':'owner@example.com','100.2.2.2':'other@example.com'}.get(ip,'')
        host={'Host':'machine.example:8443'}
        with patch_everywhere(a,'tailnet_login',side_effect=whois):
            for key in ('','caddy-key'):
                with mock.patch.object(serving,'proxy_key',return_value=key):
                    for proxy in ({},{'X-Tailnet-Proxy':''},{'X-Tailnet-Proxy':'wrong'}):
                        self.assertEqual(get({**host,**proxy,'X-Tailnet-Client':'100.1.1.1','X-Forwarded-For':'100.2.2.2'}),403)
                        self.assertEqual(get({**host,**proxy,'X-Tailnet-Client':'100.1.1.1','X-Forwarded-For':'100.1.1.1, 100.2.2.2'}),403)
                        self.assertEqual(get({**host,**proxy,'X-Tailnet-Client':'','X-Forwarded-For':'100.2.2.2'}),403)
                        self.assertEqual(get({**host,**proxy,'X-Tailnet-Client':'100.1.1.1','X-Forwarded-For':'100.1.1.1','Tailscale-User-Login':'other@example.com'}),403)
                        # The owner through Serve still gets in, whatever peer header rides along.
                        self.assertEqual(get({**host,**proxy,'X-Tailnet-Client':'100.2.2.2','X-Forwarded-For':'100.1.1.1','Tailscale-User-Login':'owner@example.com'}),200)
                    if key:  # once the key is there, Caddy without it counts for nothing
                        self.assertEqual(get({**host,'X-Tailnet-Client':'100.1.1.1','X-Forwarded-For':'100.1.1.1'}),403)

    def test_a_caddy_from_before_the_key_still_lets_the_owner_in(self):
        # An update never locks out a Caddy set up before tailnet-proxy-key: as Caddy sends it (no login, the same
        # address last in X-Forwarded-For) the peer still counts, and Needs you asks for the key.
        port=self.serve()
        def get(headers):
            conn=http.client.HTTPConnection('127.0.0.1',port)
            conn.request('GET','/',headers=headers);r=conn.getresponse();r.read();conn.close();return r.status
        whois=lambda ip:{'100.1.1.1':'owner@example.com'}.get(ip,'')
        serving.older_caddy['at']=0
        with patch_everywhere(a,'tailnet_login',side_effect=whois), mock.patch.object(serving,'proxy_key',return_value=''):
            self.assertEqual(get({'Host':'machine.example:8443','X-Tailnet-Client':'100.1.1.1','X-Forwarded-For':'100.1.1.1'}),200)
            self.assertEqual(get({'Host':'machine.example:8443','X-Tailnet-Client':'','X-Forwarded-For':'100.1.1.1'}),200)
            self.assertGreater(serving.older_caddy['at'],0)
            from machine.app import status
            with mock.patch.object(status,'main_model',return_value=None):
                self.assertIn('caddy-proxy-key',[i['id'] for i in status.needs_you({'accounts':[]})])
        serving.older_caddy['at']=0

    def test_an_empty_owner_lets_no_one_in(self):
        # Without tailscale_owner, a request with no login (Funnel, a tagged node, a failed whois, a local program)
        # must not count as the owner; real logins were refused already.
        self.app.config['tailscale_owner']=''
        port=self.serve()
        def get(headers):
            conn=http.client.HTTPConnection('127.0.0.1',port)
            conn.request('GET','/',headers={'Host':'machine.example:8443',**headers});r=conn.getresponse();r.read();conn.close();return r.status
        with patch_everywhere(a,'tailnet_login',return_value=''):
            for headers in ({},{'Tailscale-User-Login':''},{'X-Tailnet-Client':'100.9.9.9'},{'Tailscale-User-Login':'owner@example.com'}):
                with self.subTest(headers=headers):
                    self.assertEqual(get(headers),403)
        self.assertEqual(get({'Authorization':'Bearer '+TOKEN}),403)  # the service's token is no dashboard sign-in either

    def test_dashboard_base_is_root_on_its_own_host_and_assistant_on_aliases(self):
        config={'dashboard_host':'assistant.example.com','dashboard_path':'/','dashboard_aliases':['the-machine.ts.net']}
        self.assertEqual(a.dashboard_base(config,'assistant.example.com'),'/')
        self.assertEqual(a.dashboard_base(config,'the-machine.ts.net'),'/assistant/')

    def test_alias_answers_with_or_without_its_path_taken_off(self):
        # tailscale serve mounted at /assistant takes the path off; one mounted at / passes it on. The page on the alias
        # has <base href="/assistant/">, and the phone app may have saved either address: both answer, never a 404.
        self.app.config['dashboard_aliases']=['the-machine.example.ts.net:8443']
        port=self.serve()
        def get(path,host):
            conn=http.client.HTTPConnection('127.0.0.1',port)
            conn.request('GET',path,headers={'Host':host,'Tailscale-User-Login':'owner@example.com','Accept':'text/html'})
            response=conn.getresponse();response.read();conn.close();return response.status
        alias='the-machine.example.ts.net:8443'
        for path in ('/','/assistant','/assistant/','/assistant/?x=1','/manifest.webmanifest','/assistant/manifest.webmanifest'):
            with self.subTest(path=path):
                self.assertEqual(get(path,alias),200)
        self.assertEqual(get('/assistant/nothing-here',alias),404)  # only the prefix comes off
        self.assertEqual(get('/assistantx',alias),404)
        self.assertEqual(get('/assistant/','machine.example:8443'),404)  # the dashboard's own host: its own path only
        self.assertEqual(get('/assistant/','127.0.0.1'),403)  # a host that is no alias: its paths as before (here: no owner)
        # The dashboard's own host on a custom mount its proxy already took off: /api/session stays /api/session
        self.app.config['dashboard_path']='/api/'
        self.assertEqual(get('/api/session','machine.example:8443'),200)
        # An explicit null alias path: the default (dashboard_base), never a 500, not even for /health
        self.app.config['dashboard_alias_path']=None
        self.assertEqual(a.dashboard_base(self.app.config,alias),'/assistant/')
        for path in ('/health','/assistant/','/'):
            with self.subTest(path=path):
                self.assertEqual(get(path,alias),200)

    def test_full_approval_document_is_private_exact_escaped_and_immutable(self):
        detail=json.dumps({'tool':'edit','params':{'path':'AGENTS.md','newText':'<script>alert(1)</script>'+'x'*1000}})
        proposal_id=hashlib.sha256(detail.encode()).hexdigest()
        self.store.tool_approval_proposal(proposal_id,'Review edit',detail)
        self.store.tool_approval_proposal(proposal_id,'Review edit',detail)
        saved=self.app.action('tool_approval_proposal',{'id':proposal_id,'title':'Review edit','detail':detail})
        self.assertEqual(saved,{'id':proposal_id,'url':'https://machine.example:8443/approval?id='+proposal_id})
        with self.store.connect() as db:self.assertEqual(db.execute('SELECT count(*) FROM tool_approval_proposals').fetchone()[0],1)
        with self.assertRaises(ValueError):self.store.tool_approval_proposal(proposal_id,'Changed',detail+'changed')
        with self.assertRaises(ValueError):self.store.tool_approval_proposal('0'*64,'Huge','x'*55001)
        port=self.serve();url='/approval?id='+proposal_id
        def get(path,headers):
            conn=http.client.HTTPConnection('127.0.0.1',port)
            conn.request('GET',path,headers=headers);r=conn.getresponse();body=r.read();conn.close();return r.status,body
        self.assertEqual(get(url,{'Authorization':'Bearer '+TOKEN})[0],403)
        self.assertEqual(get(url,{'Host':'machine.example:8443','Tailscale-User-Login':'other@example.com'})[0],403)
        owner={'Host':'machine.example:8443','Tailscale-User-Login':'owner@example.com'}
        status,body=get(url,owner);self.assertEqual(status,200)
        self.assertIn(b'&lt;script&gt;',body);self.assertNotIn(b'<script>',body)
        self.assertIn(('x'*1000).encode(),body)
        self.assertEqual(get('/approval?id=../secret',owner)[0],404)
        self.assertEqual(self.decisions(),[])  # Reading a proposal never authorizes anything.

    def test_local_cli_cannot_record_owner_decisions_over_http(self):
        port = self.serve()
        status, _ = self.post(port, {'action': 'decide', 'args': {'suggestion_id': self.sid, 'choice': 'accept',
                                                                  'decision_id': 'telegram:forged'}},
                              {'Authorization': 'Bearer ' + TOKEN, 'X-Assistant-Client': 'local-cli'})
        self.assertEqual(status, 403)
        self.assertEqual(self.decisions(), [])
        status, _ = self.post(port, {'action': 'status', 'args': {}},
                              {'Authorization': 'Bearer ' + TOKEN, 'X-Assistant-Client': 'local-cli'})
        self.assertEqual(status, 200)  # reads still work for the agent/CLI

    def test_api_token_alone_cannot_decide_or_approve_a_send(self):
        # An agent that copies the API token (or calls without the CLI header) still cannot act as the owner.
        port = self.serve()
        for headers in ({'Authorization': 'Bearer ' + TOKEN}, {'Authorization': 'Bearer ' + TOKEN, 'X-Assistant-Owner': 'guess'}):
            for action, args in (('decide', {'suggestion_id': self.sid, 'choice': 'accept', 'decision_id': 'telegram:forged'}),
                                 ('confirm_action', {'suggestion_id': self.sid, 'revision': 'r', 'approval_id': 'telegram:forged'})):
                self.assertEqual(self.post(port, {'action': action, 'args': args}, headers)[0], 403)
        self.assertEqual(self.decisions(), [])
        status, _ = self.post(port, {'action': 'decide', 'args': {'suggestion_id': self.sid, 'choice': 'accept',
                                                                  'decision_id': 'telegram:cb-1'}},
                              {'Authorization': 'Bearer ' + TOKEN, 'X-Assistant-Owner': 'owner-key'})
        self.assertEqual(status, 200)  # the Gateway plugin's owner tap
        self.assertEqual(len(self.decisions()), 1)

    def test_the_dashboard_reaches_its_settings_actions(self):
        # Work hours and signatures are saved from Settings: the owner's dashboard gets through, a bare token doesn't.
        port = self.serve()
        csrf = a.hmac.new(self.app.token.encode(), self.app.config['tailscale_owner'].encode(), a.hashlib.sha256).hexdigest()
        owner = {'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com',
                 'Origin': 'https://machine.example:8443', 'X-CSRF-Token': csrf}
        for action in ('set_work_hours', 'set_signature', 'detect_signature'):
            status, body = self.post(port, {'action': action, 'args': {'account_id': 'nobody'}}, owner)
            self.assertNotEqual(status, 403, (action, body))
            self.assertEqual(self.post(port, {'action': action, 'args': {}}, {'Authorization': 'Bearer ' + TOKEN})[0], 403)

    def test_cancel_send_needs_owner_csrf_and_a_local_job(self):
        from machine.store import send_later
        with self.store.connect() as db:
            send_later.insert_job(db, 'local-job', self.sid, 'r1', {'kind': 'whatsapp', 'body': 'See you soon.'},
                                  'queued', a.now(), 'tap-1', 'dashboard', '{}')
        port = self.serve()
        request = {'action': 'cancel_send', 'args': {'job_id': 'local-job', 'approval_id': 'tap-1'}}
        owner = {'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com',
                 'Origin': 'https://machine.example:8443'}
        self.assertEqual(self.post(port, request, owner)[0], 403)
        self.assertEqual(self.post(port, request, {'Authorization': 'Bearer ' + TOKEN})[0], 403)
        owner['X-CSRF-Token'] = a.dashboard_csrf(self.app.token, 'owner@example.com')
        self.assertEqual(self.post(port, request, {**owner, 'Tailscale-User-Login': 'other@example.com'})[0], 403)
        missing = {**request, 'args': {**request['args'], 'job_id': 'job-on-another-machine'}}
        self.assertEqual(json.loads(self.post(port, missing, owner)[1]), {'status': 'too_late'})
        self.assertEqual(json.loads(self.post(port, request, owner)[1]), {'status': 'cancelled'})

    def test_the_action_lists_are_sorted_one_per_line(self):
        # One action per line, sorted: pull requests that add different actions merge without conflicts.
        problems, checked = [], 0
        for node in ast.parse((Path(a.__file__).parent / 'machine' / 'actions.py').read_text()).body:
            if not (isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id.endswith('_ACTIONS')):
                continue
            value = node.value.args[0] if isinstance(node.value, ast.Call) and node.value.args else node.value
            if not isinstance(value, (ast.Set, ast.Tuple)):
                continue
            checked += 1
            items = [ast.unparse(e) for e in value.elts]
            lines = [e.lineno for e in value.elts]
            stars = [i for i in items if i.startswith('*')]
            if items != sorted(stars) + sorted(i for i in items if not i.startswith('*')) or len(set(lines)) != len(lines):
                problems.append(node.targets[0].id)
        self.assertGreater(checked, 3, 'the *_ACTIONS sets')
        self.assertEqual(problems, [], 'one per line: spreads (*X) first, then the names, each sorted')

    def test_the_action_sets_live_only_in_machine_actions(self):
        # The security boundary stays in one reviewed file: a *_ACTIONS set, tuple or `|=` anywhere else (assistant.py
        # included) would escape the sorted-lists check above and the review that file gets.
        root = Path(a.__file__).parent
        # Lists named *_ACTIONS that are not about who may call an action
        other = {('preparation_state.py', 'FINISH_ACTIONS'),  # what a continuation may always save
                 ('talk_live.py', 'TODO_ACTIONS')}  # the to-do buttons Talk live can press, each still an owner action
        found, seen, checked = [], set(), 0
        for path in sorted(root.rglob('*.py')):
            name = path.relative_to(root).as_posix()
            if name == 'machine/actions.py' or name.startswith(('tests/', 'node_modules/', '.')) or '/node_modules/' in name:
                continue
            checked += 1
            sets = action_sets(path.read_text(encoding='utf-8'))
            seen |= {(name, target) for _, target in sets} & other
            found += [f'{name}:{line} {target}' for line, target in sets if (name, target) not in other]
        self.assertEqual(found, [], 'action sets belong in machine/actions.py, one name per line, sorted')
        self.assertGreater(checked, 250, 'the modules')
        self.assertEqual(seen, other)
        self.assertEqual(action_sets("A_ACTIONS = {'x'}\nB_ACTIONS = frozenset({'x'})\nB_ACTIONS |= EXTRA\nC_ACTIONS: set = {'x'}\n"
                                     "D_ACTIONS = A_ACTIONS | {'y'}\nNAMES = {'x'}\nE_ACTIONS = {'x': 'Reads'}\n"),
                         [(1, 'A_ACTIONS'), (2, 'B_ACTIONS'), (3, 'B_ACTIONS'), (4, 'C_ACTIONS'), (5, 'D_ACTIONS')])

    def test_every_action_the_dashboard_posts_gets_through(self):
        # A save the dashboard makes that the allowlist lacks fails with "Operation is not available here" (Region did).
        html = dashboard_parts.assemble(Path(__file__).parent.parent)
        posted = set(re.findall(r"action:'([a-z_]+)'", without_control_plane(html)))
        posted |= set(re.findall(r"\b(?:sharePost|sigPost|skillCall|fleetPost|agentPost|graphPost|crmUpload|signinPost|modelAction|micPost|exportCall)\('([a-z_]+)'", html))
        self.assertIn('set_locale', posted)
        self.assertEqual(sorted(posted - a.DASHBOARD_ACTIONS), [])
        page = ("async function cpCall(part,body){const r=await fetch('/_machine/'+part,{body:JSON.stringify(body)})}\n"
                "async function cpChange(part,body){await cpCall(part,body)}\n"
                "function appPost(body){return request('api/action',{body})}\n"
                "cpChange('security',{action:'rename'});cpCall('export',{action:'start'});appPost({action:'wipe_all'});"
                "cpCall('export',x);const y={action:'remove'}\n")
        self.assertEqual(set(re.findall(r"action:'([a-z_]+)'", without_control_plane(page))), {'wipe_all', 'remove'})  # an app action, or one not in the call, stays
        port = self.serve()
        csrf = a.hmac.new(self.app.token.encode(), self.app.config['tailscale_owner'].encode(), a.hashlib.sha256).hexdigest()
        owner = {'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com',
                 'Origin': 'https://machine.example:8443', 'X-CSRF-Token': csrf}
        status, body = self.post(port, {'action': 'set_locale', 'args': {'locale': 'en-GB'}}, owner)
        self.assertNotEqual(status, 403, body)  # through the real allowlist (no config file here: it says so instead)
        self.assertIn(b'be changed on this Machine', body)  # set_locale's own refusal, in plain words
        self.assertNotIn(b'not available here', body)
        change = {'action': 'inbox_change', 'args': {'choice': 'done', 'event': 9999}}
        status, _ = self.post(port, change, {**owner, 'X-CSRF-Token': 'invalid'})
        self.assertEqual(status, 403)
        status, body = self.post(port, change, owner)
        self.assertEqual(status, 400)
        self.assertIn(b'Conversation not found', body)

    def test_an_action_the_server_cant_read_says_what_to_do(self):
        # A Fleet card's Share once also sent a to-do decision without a to-do (decide, no suggestion_id): a KeyError the
        # dashboard showed as "Invalid request". Such a failure says what to do, and the log names the action.
        port = self.serve()
        csrf = a.hmac.new(self.app.token.encode(), self.app.config['tailscale_owner'].encode(), a.hashlib.sha256).hexdigest()
        owner = {'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com',
                 'Origin': 'https://machine.example:8443', 'X-CSRF-Token': csrf}
        with self.assertLogs(a.LOG, 'WARNING') as logs:
            status, body = self.post(port, {'action': 'decide', 'args': {'choice': 'yes', 'feedback': ''}}, owner)
        self.assertEqual(status, 400)
        self.assertEqual(json.loads(body)['error'], a.ACTION_FAILED)
        self.assertNotIn(b'Invalid request', body)
        self.assertIn('action=decide error=KeyError', '\n'.join(logs.output))
        self.assertEqual(self.decisions(), [])

    def test_dashboard_page_session_and_etag(self):
        # The page carries the device-cache scope but never the CSRF token (so it may go compressed); a repeat with its
        # ETag is a 304; api/session gives the token and scope to the page, and only to the owner.
        port = self.serve()
        owner = {'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com'}
        def get(path, headers):
            conn = http.client.HTTPConnection('127.0.0.1', port)
            conn.request('GET', path, headers=headers); r = conn.getresponse(); body = r.read(); conn.close(); return r, body
        r, page = get('/', owner)
        self.assertEqual(r.status, 200)
        csrf = a.dashboard_csrf(self.app.token, 'owner@example.com'); scope = a.dashboard_cache_scope(self.app.token, 'owner@example.com')
        self.assertIn(b"const csrf=''", page); self.assertNotIn(csrf.encode(), page); self.assertNotIn(b'__CSRF__', page)
        self.assertIn(("CACHE_SCOPE='" + scope + "'").encode(), page)
        self.assertNotIn(b'__CACHE_SCOPE__', page)
        self.assertRegex(scope, '^[0-9a-f]{32}$'); self.assertNotIn(scope, csrf)
        self.assertNotEqual(scope, a.dashboard_cache_scope(self.app.token, 'other@example.com'))
        etag = r.getheader('ETag'); self.assertTrue(etag)
        r, body = get('/', {**owner, 'If-None-Match': etag})
        self.assertEqual((r.status, body), (304, b''))
        r, body = get('/api/session', owner)
        self.assertEqual(r.status, 200); self.assertEqual(json.loads(body), {'csrf': csrf, 'cache_scope': scope, 'compact': 1})
        self.assertEqual(get('/api/session', {'Authorization': 'Bearer ' + TOKEN})[0].status, 403)

    def test_the_pages_script_is_a_file_kept_for_a_year_under_its_name(self):
        # The page's main script (1.6 MB) is a file named by its contents: the browser keeps it and its compiled code
        # between starts instead of parsing it in the page each time. It holds nothing per owner; a name from another
        # release gets this release's script, not kept; only the owner gets it. The same for the parts that load later.
        import gzip, re
        port = self.serve()
        owner = {'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com'}
        def get(path, headers):
            conn = http.client.HTTPConnection('127.0.0.1', port)
            conn.request('GET', path, headers=headers); r = conn.getresponse(); body = r.read(); conn.close(); return r, body
        page = get('/', owner)[1].decode()
        name = re.search(r'<script src="(app-[0-9a-f]{16}\.js)"></script></html>$', page)[1]
        self.assertNotIn('function render(', page)
        r, script = get('/' + name, owner)
        self.assertEqual((r.status, r.getheader('Cache-Control')), (200, 'private, max-age=31536000, immutable'))
        self.assertTrue(r.getheader('Content-Type').startswith('text/javascript'))
        self.assertIn(b'function render(', script)
        self.assertNotRegex(script, rb'__(CSRF|UI_VERSION|BASE|CACHE_SCOPE)__')  # nothing per page or request
        for secret in (a.dashboard_csrf(self.app.token, 'owner@example.com'), a.dashboard_cache_scope(self.app.token, 'owner@example.com')):
            self.assertNotIn(secret.encode(), script)
        r, packed = get('/' + name, {**owner, 'Accept-Encoding': 'gzip'})
        self.assertEqual((r.getheader('Content-Encoding'), gzip.decompress(packed)), ('gzip', script))
        r, other = get('/app-' + '0' * 16 + '.js', owner)
        self.assertEqual((r.status, r.getheader('Cache-Control'), other), (200, 'no-store', script))
        self.assertEqual(get('/' + name, {'Host': 'machine.example:8443'})[0].status, 403)
        # Each group of parts that loads when first needed (dashboard_parts.LAZY) is a file like it, named in the page
        lazy = json.loads(re.search(r'<script>self\.LAZY_FILES=(\{[^<]*\})</script><script src="app-', page)[1])
        self.assertEqual(sorted(lazy), sorted(dashboard_parts.LAZY))
        # The groups that draw over the to-dos (LAZY_EARLY) are fetched with the page: a preload link each, before it all
        early = re.findall(r'<link rel="preload" as="script" href="(lazy-[a-z]+-[0-9a-f]{16}\.js)" data-lazy="([a-z]+)">', page)
        self.assertEqual(early, [(lazy[group], group) for group in dashboard_parts.LAZY_EARLY])
        self.assertLess(page.index('<link rel="preload"'), page.index('<script>self.LAZY_FILES='))
        # All asked for from the page's head, the main script first, not only once the parser reaches the page's end
        head = page[:page.index('<title>')]
        self.assertTrue(head.endswith(f'<link rel="preload" as="script" href="{name}" fetchpriority="high">'
                                      + ''.join(f'<link rel="preload" as="script" href="{lazy[g]}" data-lazy="{g}">' for g in dashboard_parts.LAZY_EARLY)), head[-400:])
        self.assertEqual(page.count(f'href="{name}"'), 1)
        for group, file in lazy.items():
            r, part = get('/' + file, owner)
            self.assertEqual((r.status, r.getheader('Cache-Control')), (200, 'private, max-age=31536000, immutable'))
            self.assertTrue(r.getheader('Content-Type').startswith('text/javascript'))
            self.assertNotIn(part, script)
            self.assertNotRegex(part, rb'__(CSRF|UI_VERSION|BASE|CACHE_SCOPE)__')
            r, other = get(f'/lazy-{group}-' + '0' * 16 + '.js', owner)
            self.assertEqual((r.status, r.getheader('Cache-Control'), other), (200, 'no-store', part))
            self.assertEqual(get('/' + file, {'Host': 'machine.example:8443'})[0].status, 403)
        self.assertEqual(get('/lazy-nothing-' + '0' * 16 + '.js', owner)[0].status, 404)

    def test_the_robots_list_gets_plain_titles_without_changing_the_dashboard_source(self):
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET title=? WHERE id=?', ('Check ```DEMO_REF```', self.sid))
        port = self.serve()
        owner = {'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com'}
        def title(path):
            conn = http.client.HTTPConnection('127.0.0.1', port)
            conn.request('GET', path, headers=owner)
            response = conn.getresponse()
            self.assertEqual(response.status, 200)
            data = json.loads(response.read())
            conn.close()
            return next(row['title'] for row in data['suggestions'] if row['id'] == self.sid)
        self.assertEqual(title('/api/status?desk=' + 'a' * 32), 'Check DEMO_REF')
        self.assertEqual(title('/api/status'), 'Check ```DEMO_REF```')

    def test_a_fresh_page_assembles_and_compresses_its_files_once(self):
        # Speed (a fresh load asks for the page, its main script and 14 parts at once): the dashboard is assembled once
        # per release, not again for each file asked for, and each file is compressed once and kept, all of them, so
        # the next page's files come from what's kept. A changed source file is a new release: assembled again.
        import gzip, re
        from machine.web import serving
        port = self.serve()
        owner = {'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com', 'Accept-Encoding': 'gzip'}
        def get(path):
            conn = http.client.HTTPConnection('127.0.0.1', port)
            conn.request('GET', path, headers=owner); r = conn.getresponse(); body = r.read(); conn.close(); return r, body
        def load():
            page = gzip.decompress(get('/')[1]).decode()
            names = [re.search(r'<script src="(app-[0-9a-f]{16}\.js)"></script></html>$', page)[1],
                     *json.loads(re.search(r'<script>self\.LAZY_FILES=(\{[^<]*\})</script>', page)[1]).values()]
            for name in names:
                r, body = get('/' + name)
                self.assertEqual((r.status, r.getheader('Content-Encoding'), r.getheader('Vary')), (200, 'gzip', 'Accept-Encoding'), name)
            return names
        serving._DASHBOARD_FILES.clear()
        with patch.object(dashboard_parts, 'assemble_split', wraps=dashboard_parts.assemble_split) as assembled, \
                patch_everywhere(serving, 'compress_body', wraps=serving.compress_body) as packed:
            names = load()
            self.assertEqual(len(names), len(dashboard_parts.LAZY) + 1)
            self.assertEqual(assembled.call_count, 1)  # was once per file: 16 for a page and its 15 files
            self.assertEqual(packed.call_count, len(names) + 1)  # the page and each file, once
            load()
            self.assertEqual((assembled.call_count, packed.call_count), (1, len(names) + 1))  # was 16 and 32 again
            with patch.object(serving.dashboard_parts, 'files', return_value=[]):  # another release's sources
                get('/')
            self.assertEqual(assembled.call_count, 2)
        # The main script goes compressed to well under half its size, kept a year under its name
        r, body = get('/' + names[0])
        self.assertLess(len(body), len(gzip.decompress(body)) / 2)
        self.assertEqual(r.getheader('Cache-Control'), 'private, max-age=31536000, immutable')

    def test_brand_images_and_typefaces_are_kept_by_the_browser(self):
        # The robot's blink swaps its image every few seconds and each start asked for the typefaces again: they're
        # kept for a day now, then asked again with their ETag, a 304 while they're the same. Only for the owner.
        port = self.serve()
        owner = {'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com'}
        def get(path, headers=None):
            conn = http.client.HTTPConnection('127.0.0.1', port)
            conn.request('GET', path, headers={**owner, **(headers or {})}); r = conn.getresponse(); body = r.read(); conn.close(); return r, body
        for path in ('/brand/avatar.png', '/brand/avatar-blink.png', '/brand/favicon-32.png', '/brand/sleepy.webp', '/brand/sans.woff2', '/brand/sans-cyrillic.woff2', '/brand/serif.woff2'):
            r, body = get(path)
            self.assertEqual((r.status, r.getheader('Cache-Control')), (200, 'private, max-age=86400'), path)
            self.assertTrue(body)
            etag = r.getheader('ETag'); self.assertRegex(etag, r'^"[0-9a-f]{16}"$')
            r, empty = get(path, {'If-None-Match': etag})
            self.assertEqual((r.status, empty, r.getheader('ETag'), r.getheader('Cache-Control')), (304, b'', etag, 'private, max-age=86400'))
            self.assertEqual(get(path, {'If-None-Match': '"' + '0' * 16 + '"'})[0].status, 200)
            conn = http.client.HTTPConnection('127.0.0.1', port)
            conn.request('GET', path, headers={'Host': 'machine.example:8443'}); self.assertEqual(conn.getresponse().status, 403); conn.close()

    def test_compressed_answers(self):
        # The page and the other secret-free answers go compressed when the client takes it (best coding it accepts,
        # q=0 refused), with Vary and an ETag per coding that still gives a 304; api/session (the CSRF token) never.
        import gzip
        port = self.serve()
        owner = {'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com'}
        def get(path, headers):
            conn = http.client.HTTPConnection('127.0.0.1', port)
            conn.request('GET', path, headers={**owner, **headers}); r = conn.getresponse(); body = r.read(); conn.close(); return r, body
        plain_r, plain = get('/', {})
        self.assertIsNone(plain_r.getheader('Content-Encoding')); self.assertEqual(plain_r.getheader('Vary'), 'Accept-Encoding')
        self.assertEqual(int(plain_r.getheader('Content-Length')), len(plain))
        with patch_everywhere(a, '_brotli', None), patch_everywhere(a, '_zstd', None):
            r, body = get('/', {'Accept-Encoding': 'gzip, deflate, br'})
            self.assertEqual((r.status, r.getheader('Content-Encoding'), r.getheader('Vary')), (200, 'gzip', 'Accept-Encoding'))
            self.assertEqual(gzip.decompress(body), plain); self.assertLess(len(body), len(plain) / 3)
            self.assertEqual(r.getheader('ETag'), plain_r.getheader('ETag')[:-1] + '-gzip"')
            # The coded ETag (as a service worker keeps it) and the plain one both give a 304
            for tag in (r.getheader('ETag'), plain_r.getheader('ETag'), 'W/' + r.getheader('ETag') + ', "other"'):
                r304, empty = get('/', {'Accept-Encoding': 'gzip', 'If-None-Match': tag})
                self.assertEqual((r304.status, empty), (304, b''))
            self.assertEqual(get('/', {'Accept-Encoding': 'gzip;q=0, identity'})[0].getheader('Content-Encoding'), None)
            self.assertEqual(get('/', {'Accept-Encoding': '*'})[0].getheader('Content-Encoding'), 'gzip')
            r, body = get('/sw.js', {'Accept-Encoding': 'gzip'})
            self.assertEqual(r.getheader('Content-Encoding'), 'gzip'); self.assertIn(b'self.addEventListener', gzip.decompress(body))
            # The token's own answer, a refusal and a small answer go as they are
            r, body = get('/api/session', {'Accept-Encoding': 'gzip, br, zstd'})
            self.assertEqual(r.status, 200); self.assertIsNone(r.getheader('Content-Encoding')); self.assertIsNone(r.getheader('Vary'))
            self.assertEqual(json.loads(body)['csrf'], a.dashboard_csrf(self.app.token, 'owner@example.com'))
            conn = http.client.HTTPConnection('127.0.0.1', port)
            conn.request('GET', '/', headers={'Host': 'machine.example:8443', 'Accept-Encoding': 'gzip'}); r = conn.getresponse(); r.read(); conn.close()
            self.assertEqual((r.status, r.getheader('Content-Encoding')), (403, None))
        if a._zstd:
            r, body = get('/', {'Accept-Encoding': 'gzip, zstd'})
            self.assertEqual(r.getheader('Content-Encoding'), 'zstd'); self.assertEqual(a._zstd.decompress(body), plain)
            self.assertTrue(r.getheader('ETag').endswith('-zstd"'))

    def test_content_codings(self):
        with patch_everywhere(a, '_brotli', object()), patch_everywhere(a, '_zstd', object()):
            self.assertEqual(a.content_codings('gzip, deflate, br, zstd'), ['br', 'zstd', 'gzip'])
            self.assertEqual(a.content_codings('gzip;q=0.5, br;q=0'), ['gzip'])
            self.assertEqual(a.content_codings('*;q=0.1, zstd;q=0'), ['br', 'gzip'])
            self.assertEqual(a.content_codings(''), []); self.assertEqual(a.content_codings('identity'), [])
            self.assertEqual(a.content_codings('GZIP;Q=1'), ['gzip']); self.assertEqual(a.content_codings('gzip;q=x'), [])

    def test_dashboard_status_leaves_out_what_the_cards_never_read(self):
        status = {'analyses': [{'status': 'complete', 'checked_count': 3, 'items': '[1,2,3]', 'owner_session': 's', 'owner_run': 'r', 'summary': 'ok'},
                               {'status': 'running', 'items': '[1]', 'owner_run': 'r'},
                               {'status': 'complete', 'checked_count': None, 'items': '[1,2]'}],
                  'suggestions': [{'id': 'x', 'title': 'T', 'dedupe_key': 'k', 'closed_state': '{}', 'next_actions': []}],
                  'deliveries': [{'status': 'sent', 'suggestion_id': 'x', 'needs_edit': False, 'previous_message_ids': ['1'],
                                  'notification_message_id': '2', 'last_notified_at': 't', 'edit_retry_at': None, 'edit_failures': 0,
                                  'message_id': 'm', 'send_kind': 'email', 'reminder': 0}],
                  'promises': [{'id': 1, 'who': 'Sam', 'what': 'Send the deck', 'due': None, 'check_at': 't', 'made_at': 't', 'state': 'open',
                                'status': 'open', 'direction': 'mine', 'together': 0, 'suggestion_id': None, 'note': 'n', 'account_id': 'work',
                                'event_id': 4, 'created_at': 't', 'updated_at': 't', 'card_status': None}]}
        view = a.dashboard_status(status)
        self.assertEqual(view['analyses'], [{'status': 'complete', 'checked_count': 3, 'summary': 'ok'}, {'status': 'running', 'items': '[1]'},
                                            {'status': 'complete', 'checked_count': None, 'items': '[1,2]'}])
        self.assertEqual(view['suggestions'], [{'id': 'x', 'title': 'T', 'next_actions': []}])
        self.assertEqual(view['deliveries'], [{'status': 'sent', 'suggestion_id': 'x', 'needs_edit': False}])
        # a promise's row and its menu (todos-learned.js promisesList, calendar-view.js): who, what, when, where it stands
        self.assertEqual(view['promises'], [{'id': 1, 'who': 'Sam', 'what': 'Send the deck', 'due': None, 'check_at': 't', 'made_at': 't', 'state': 'open',
                                             'status': 'open', 'direction': 'mine', 'together': 0, 'suggestion_id': None}])
        self.assertIn('dedupe_key', status['suggestions'][0]); self.assertIn('items', status['analyses'][0])  # the action's own rows stay whole
        self.assertIn('note', status['promises'][0])
        self.assertNotIn('analyses', a.dashboard_status({'suggestions': []}))
        many = {'analyses': [{'id': str(n), 'status': 'complete', 'checked_count': 1, 'summary': 'ok'} for n in range(100)]}
        self.assertEqual([r['id'] for r in a.dashboard_status(many)['analyses']], [str(n) for n in range(20)])  # the newest 20
        self.assertEqual(len(many['analyses']), 100)

    def test_dashboard_status_sends_a_card_s_actions_once_and_only_the_sync_state_connections_reads(self):
        menu = {'kind': 'menu', 'actions': [{'kind': 'email', 'revision': 'r1', 'body': 'Hi'}]}
        slack = {'mode': 'incremental', 'watermark': '2026-11-08T08:00:00+00:00', 'after': '1.2',
                 'channels': [{'id': 'C1', 'name': 'general', 'threads': ['1.1', '1.2']}]}
        status = {'suggestions': [{'id': 'x', 'next_action': menu, 'next_actions': menu['actions']}, {'id': 'y', 'next_action': menu}],
                  'connectors': [{'id': 's', 'state': json.dumps(slack)}, {'id': 'p', 'state': '{"transport":"feed","reconciliation_error":"x","cursor":9}'},
                                 {'id': 'n', 'state': None}, {'id': 'b', 'state': 'not json'}]}
        view = a.dashboard_status(status)
        self.assertEqual(view['suggestions'], [{'id': 'x', 'next_actions': menu['actions']}, {'id': 'y', 'next_action': menu}])  # no next_actions: kept
        self.assertEqual([json.loads(c['state']) if c['state'] else c['state'] for c in view['connectors']],
                         [{'mode': 'incremental', 'watermark': '2026-11-08T08:00:00+00:00'}, {'transport': 'feed', 'reconciliation_error': 'x'}, None, {}])
        self.assertIn('next_action', status['suggestions'][0]); self.assertIn('channels', status['connectors'][0]['state'])  # the action's own rows stay whole

    def test_dashboard_status_sends_a_run_s_details_while_blocked_and_no_shared_learnings(self):
        """A run's technical details show only on a blocked to-do (todos-cards.js techPanel); the learnings shared with
        The Machine team are read from api/activity (settings-activity.js), the rest of team_learnings stays."""
        status = {'suggestions': [{'id': 'b', 'preparation_status': 'blocked', 'preparation_details': 'log'},
                                  {'id': 'd', 'preparation_status': 'done', 'preparation_details': 'log'}, {'id': 'n'}],
                  'team_learnings': {'offer': True, 'network': True, 'ask': None, 'votes_waiting': [], 'shared': [{'items': ['x']}],
                                     'last_shared': {'at': 't', 'count': 1}}}
        view = a.dashboard_status(status)
        self.assertEqual(view['suggestions'], [{'id': 'b', 'preparation_status': 'blocked', 'preparation_details': 'log'},
                                               {'id': 'd', 'preparation_status': 'done'}, {'id': 'n'}])
        self.assertEqual(view['team_learnings'], {'offer': True, 'network': True, 'ask': None, 'votes_waiting': []})
        self.assertIn('shared', status['team_learnings']); self.assertIn('preparation_details', status['suggestions'][1])
        self.assertNotIn('team_learnings', a.dashboard_status({}))

    def test_owner_key_is_created_private(self):
        config = {'credentials': {}, 'database': str(Path(self.temp.name) / 'events.sqlite')}
        key = a.owner_credential(config)
        path = Path(self.temp.name) / 'owner-token'
        self.assertEqual(len(key), 64)
        self.assertEqual(path.stat().st_mode & 0o777, 0o600)
        self.assertEqual(a.owner_credential(config), key)

    def test_non_ascii_authorization_is_rejected_cleanly(self):
        port = self.serve()
        sock = socket.create_connection(('127.0.0.1', port), timeout=10)
        sock.sendall('POST /api/action HTTP/1.1\r\nHost: x\r\nAuthorization: Bearer é\r\nContent-Length: 2\r\n\r\n{}'.encode('latin-1'))
        self.assertIn(b' 403 ', sock.recv(200))
        sock.close()

    def test_stalled_request_body_times_out(self):
        port = self.serve()
        sock = socket.create_connection(('127.0.0.1', port), timeout=30)
        sock.sendall(('POST /api/action HTTP/1.1\r\nHost: x\r\nAuthorization: Bearer ' + TOKEN +
                      '\r\nContent-Length: 100\r\n\r\n{').encode())
        with patch.object(a.App, 'action') as action:
            self.assertEqual(sock.recv(200), b'')  # server closes after its socket timeout
            action.assert_not_called()
        sock.close()

    def test_a_body_cut_short_or_unreadable_is_a_clean_answer(self):
        # A dashboard upload whose client went away mid-body reached json.loads cut off ("Unterminated string ...") and
        # the error reports as a bug. A short body is a client gone: closed, nothing run, nothing reported. A whole body
        # that isn't a JSON object is a sender's bug: a plain 400, and from the dashboard it is still reported.
        port = self.serve()
        csrf = a.dashboard_csrf(self.app.token, 'owner@example.com')
        owner = ('Host: machine.example:8443\r\nTailscale-User-Login: owner@example.com\r\n'
                 'Origin: https://machine.example:8443\r\nX-CSRF-Token: ' + csrf + '\r\n')
        with patch.object(a.App, 'action') as action, patch.object(type(self.store), 'record_error') as record:
            sock = socket.create_connection(('127.0.0.1', port), timeout=10)
            sock.sendall(('POST /api/action HTTP/1.1\r\n' + owner + 'X-Upload: chat-file\r\nContent-Length: 400\r\n\r\n'
                          '{"action": "chat_upload", "args": {"data": "QUJD').encode())
            sock.shutdown(socket.SHUT_WR)
            self.assertEqual(sock.recv(200), b'')
            sock.close()
            for body in (b'{"action": "notify_active", "args": {"x": "ab', b'[]', b'"notify_active"', b'\xff{}'):
                sock = socket.create_connection(('127.0.0.1', port), timeout=10)
                sock.sendall(('POST /api/action HTTP/1.1\r\n' + owner + f'Content-Length: {len(body)}\r\n'
                              'Connection: close\r\n\r\n').encode() + body)
                answer = b''
                while chunk := sock.recv(4096):
                    answer += chunk
                sock.close()
                self.assertIn(b' 400 ', answer.split(b'\r\n')[0], body)
                self.assertEqual(json.loads(answer.split(b'\r\n\r\n', 1)[1])['error'], a.ACTION_FAILED)
            action.assert_not_called()
        posts = [c.args[1] for c in record.call_args_list if c.args[4] == 'do_POST']  # this bare App's own start-up aside
        self.assertEqual(posts, ['UnreadableRequest'] * 4)


if __name__ == '__main__':
    unittest.main()
