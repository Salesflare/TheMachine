"""Apps for connected AIs (ai_apps.py, docs/ai-connections.md, Apps): MCP resources on the server, the ui:// pages it
serves, and the _meta that links a tool to the page that draws it. Behind the ai_apps flag: with it off, nothing a
connected AI sees changes. The page is self-contained (no fetch, no outside URL, no token), its URI changes with
its content, and every result keeps its whole text for hosts that draw nothing."""
import hashlib
import json
import re
import unittest

import ai_access
import ai_apps
from test_ai_access import Base, HOST, LISTED

CHATGPT = 'https://chatgpt.com/connector_platform_oauth_redirect'
ADDRESS = 'https://' + HOST + '/mcp'  # the address the tests' requests come to (ai_app.ai_resources)
BUDGETS = json.loads((ai_apps.ROOT / 'dashboard' / 'budgets.json').read_text(encoding='utf-8'))


class Apps(Base):
    def signed_in_as(self, uri, level='draft'):
        _, client = self.register((uri,))
        from test_ai_access import pkce
        import urllib.parse
        verifier, challenge = pkce()
        form = {'client_id': client['client_id'], 'redirect_uri': uri, 'state': 'st', 'code_challenge': challenge,
                'scope': 'read', 'level': level, 'area': 'both', 'expiry': '30d', 'choice': 'connect'}
        code = urllib.parse.parse_qs(urllib.parse.urlsplit(self.app.ai_consent_post(form)).query)['code'][0]
        status, tokens = self.token({'grant_type': 'authorization_code', 'code': code, 'redirect_uri': uri,
                                     'client_id': client['client_id'], 'code_verifier': verifier})
        self.assertEqual(status, 200, tokens)
        return tokens['access_token']

    def rpc(self, bearer, method, params=None):
        return self.call(bearer, method, params)[2]

    def flag(self, value=True):
        self.app.config['ai_apps'] = value

    def test_off_nothing_changes(self):
        _, tokens = self.signed_in('draft')
        bearer = tokens['access_token']
        init = self.rpc(bearer, 'initialize', {'protocolVersion': '2025-06-18'})['result']
        self.assertNotIn('resources', init['capabilities'])
        tools = self.rpc(bearer, 'tools/list')['result']['tools']
        self.assertEqual([t['name'] for t in tools], LISTED)
        self.assertFalse([t['name'] for t in tools if '_meta' in t])
        for method in ai_access.RESOURCE_METHODS:
            self.assertEqual(self.rpc(bearer, method, {'uri': 'ui://the-machine/x'})['error']['code'], -32601)
        reply = self.rpc(bearer, 'tools/call', {'name': 'list_todos', 'arguments': {}})['result']
        self.assertNotIn('_meta', reply)
        self.flag(False)  # only true turns it on
        self.assertNotIn('resources', self.rpc(bearer, 'initialize', {})['result']['capabilities'])

    def test_on_tools_that_draw_an_app_link_to_it_and_nothing_else_changes(self):
        self.flag()
        _, tokens = self.signed_in('draft')
        bearer = tokens['access_token']
        self.assertEqual(self.rpc(bearer, 'initialize', {})['result']['capabilities']['resources'], {'listChanged': False})
        tools = {t['name']: t for t in self.rpc(bearer, 'tools/list')['result']['tools']}
        self.assertEqual(list(tools), LISTED)
        uri = ai_apps.built()['todos'][0]
        self.assertRegex(uri, r'^ui://the-machine/todos\.[0-9a-f]{8}\.html$')
        for name in ('list_todos', 'get_todo'):
            meta = tools[name]['_meta']
            self.assertEqual(meta['ui'], {'resourceUri': uri, 'visibility': ['model', 'app']})
            self.assertEqual(meta['openai/outputTemplate'], uri)  # ChatGPT's name for the same
            self.assertLessEqual(len(meta['openai/toolInvocation/invoking']), 64)
        self.assertEqual(sorted(n for n, t in tools.items() if '_meta' in t), sorted(ai_apps.APPS['todos']['tools']))
        # the result's text is whole, as without the flag: a host that draws nothing reads it
        error, listed = self.tool(bearer, 'list_todos')
        self.assertFalse(error)
        self.flag(False)
        self.assertEqual(self.tool(bearer, 'list_todos'), (False, listed))

    def test_resources_list_and_read_the_page(self):
        self.flag()
        _, tokens = self.signed_in('draft')
        bearer = tokens['access_token']
        listed = self.rpc(bearer, 'resources/list')['result']['resources']
        uri = ai_apps.built()['todos'][0]
        self.assertEqual([(r['uri'], r['mimeType']) for r in listed], [(uri, 'text/html;profile=mcp-app')])
        self.assertEqual(self.rpc(bearer, 'resources/templates/list')['result'], {'resourceTemplates': []})
        read = self.rpc(bearer, 'resources/read', {'uri': uri})['result']['contents']
        self.assertEqual(len(read), 1)
        self.assertEqual((read[0]['uri'], read[0]['mimeType']), (uri, ai_apps.MIME))
        self.assertTrue(read[0]['text'].startswith('<!DOCTYPE html>'))
        ui = read[0]['_meta']['ui']
        self.assertEqual(ui['csp'], {'connectDomains': [], 'resourceDomains': [], 'frameDomains': [], 'baseUriDomains': []})
        self.assertTrue(ui['prefersBorder'])
        # Claude serves the frame from a domain named after the address the AI used
        self.assertEqual(ui['domain'], hashlib.sha256(ADDRESS.encode()).hexdigest()[:32] + '.claudemcpcontent.com')
        for wrong in ('ui://the-machine/todos.00000000.html', 'skill://x', 'nothing', None):
            self.assertEqual(self.rpc(bearer, 'resources/read', {'uri': wrong})['error']['code'], ai_access.NOT_FOUND)
        self.assertEqual(self.activity()[-1]['tool'], 'connect')  # reading the page is nothing of the owner's: no line

    def test_chatgpt_gets_its_own_names_and_domain(self):
        self.flag()
        bearer = self.signed_in_as(CHATGPT)
        read = self.rpc(bearer, 'resources/read', {'uri': ai_apps.built()['todos'][0]})['result']['contents'][0]
        self.assertEqual(read['_meta']['ui']['domain'], ai_apps.CHATGPT_DOMAIN)
        self.assertEqual(read['_meta']['openai/widgetDomain'], ai_apps.CHATGPT_DOMAIN)
        self.assertEqual(read['_meta']['openai/widgetCSP'], {'connect_domains': [], 'resource_domains': [], 'redirect_domains': ['https://' + HOST]})
        self.assertTrue(read['_meta']['openai/widgetDescription'])

    def test_another_ai_gets_no_domain(self):
        self.flag()
        bearer = self.signed_in_as('https://agent.example/callback')
        read = self.rpc(bearer, 'resources/read', {'uri': ai_apps.built()['todos'][0]})['result']['contents'][0]
        self.assertNotIn('domain', read['_meta']['ui'])
        self.assertNotIn('openai/widgetCSP', read['_meta'])

    def test_refused_off_expired_and_over_the_rate(self):
        self.flag()
        client, tokens = self.signed_in('draft')
        bearer = tokens['access_token']
        with self.db() as db:
            db.execute("UPDATE ai_connections SET level='off'")
        reply = self.rpc(bearer, 'resources/read', {'uri': ai_apps.built()['todos'][0]})
        self.assertIn('This connection is off', reply['error']['message'])
        with self.db() as db:
            db.execute("UPDATE ai_connections SET level='read'")
        self.app.ai_limiter = ai_access.Limiter(per_minute=1)
        self.assertIn('result', self.rpc(bearer, 'resources/list'))
        self.assertIn('Too many calls', self.rpc(bearer, 'resources/list')['error']['message'])

    def test_mcp_2_discover_says_resources(self):
        self.flag()
        _, tokens = self.signed_in('draft')
        meta = {'_meta': {ai_access.META_VERSION: ai_access.MODERN[0]}}
        found = self.rpc(tokens['access_token'], 'server/discover', meta)['result']
        self.assertIn('resources', found['capabilities'])
        listed = self.rpc(tokens['access_token'], 'resources/list', meta)['result']
        self.assertEqual(listed['resultType'], 'complete')
        self.assertEqual(len(listed['resources']), 1)


class Dispatch(unittest.TestCase):
    """resources/list and resources/read go by scheme to whichever providers a connection has: skill:// plugs in
    next to ui:// with nothing here changing."""

    class Skills:
        scheme = 'skill'

        def resources(self):
            return [{'uri': 'skill://the-machine/today/SKILL.md', 'name': 'today', 'mimeType': 'text/markdown'}]

        def read(self, uri):
            return [{'uri': uri, 'mimeType': 'text/markdown', 'text': '# Today'}] if uri == 'skill://the-machine/today/SKILL.md' else None

    def test_by_scheme(self):
        providers = (ai_apps.Host('other', 'https://x.example/mcp'), self.Skills())
        limiter = ai_access.Limiter()
        connection = {'id': 'c1'}

        def ask(method, params=None):
            return ai_access._resources(1, connection, None, method, params or {}, limiter, providers)

        uris = [r['uri'] for r in ask('resources/list')['result']['resources']]
        self.assertEqual(uris, [ai_apps.built()['todos'][0], 'skill://the-machine/today/SKILL.md'])
        self.assertEqual(ask('resources/read', {'uri': 'skill://the-machine/today/SKILL.md'})['result']['contents'][0]['text'], '# Today')
        self.assertEqual(ask('resources/read', {'uri': 'skill://the-machine/other'})['error']['code'], ai_access.NOT_FOUND)
        self.assertIn('<main id="app"', ask('resources/read', {'uri': uris[0]})['result']['contents'][0]['text'])
        self.assertEqual(ai_access._capabilities(None, providers)['resources'], {'listChanged': False})
        self.assertNotIn('resources', ai_access._capabilities(None, ()))


class Page(unittest.TestCase):
    """Each assembled page: one document, nothing fetched, no outside address, no data written as markup."""

    def test_self_contained_and_in_budget(self):
        for name, (uri, page) in ai_apps.built().items():
            with self.subTest(app=name):
                size = len(page.encode('utf-8'))
                self.assertLessEqual(size, BUDGETS['apps'][name], f'The {name} app is {size} bytes, over its budget in dashboard/budgets.json')
                self.assertLessEqual(BUDGETS['apps'][name], ai_apps.SIZE_MAX)
                self.assertEqual(page.count('<script'), 1)
                self.assertEqual(page.count('<style'), 1)
                self.assertNotRegex(page, r'(?i)<(link|img|iframe|object|embed|base)\b')
                self.assertNotRegex(page, r'(?i)(src|href|action)\s*=|url\(\s*["\']?(?!data:)[a-z]|@import')
                self.assertNotRegex(page, r'https?://')
                self.assertNotRegex(page, r'\bfetch\(|XMLHttpRequest|WebSocket|EventSource|sendBeacon|importScripts')
                self.assertNotRegex(page, r'\.innerHTML\s*=|outerHTML\s*=|insertAdjacentHTML|document\.write|\beval\(|new Function')
                self.assertNotRegex(page, r'document\.cookie|localStorage|sessionStorage|indexedDB')
                self.assertEqual(sorted(set(self.apps_listed())), sorted(ai_apps.APPS))

    def apps_listed(self):
        return list(BUDGETS['apps'])

    def test_its_uri_follows_its_content(self):
        uri, page = ai_apps.built()['todos']
        self.assertEqual(uri, f'ui://the-machine/todos.{hashlib.sha256(page.encode()).hexdigest()[:8]}.html')
        saved = dict(ai_apps._BUILT)
        self.addCleanup(lambda: (ai_apps._BUILT.clear(), ai_apps._BUILT.update(saved)))
        ai_apps._BUILT.clear()
        original = ai_apps._read
        self.addCleanup(setattr, ai_apps, '_read', original)
        ai_apps._read = lambda part: original(part) + ('\n' if part == 'apps/app.css' else '')
        self.assertNotEqual(ai_apps.built()['todos'][0], uri)

    def test_the_dashboards_design_tokens_as_they_are(self):
        page = ai_apps.built()['todos'][1]
        tokens = (ai_apps.ROOT / 'dashboard' / 'base-tokens.css').read_text(encoding='utf-8')
        block = re.search(r'/\* design-tokens:start.*?\*/\n(.*?)/\* design-tokens:end \*/', tokens, re.S).group(1)
        self.assertIn(block, page)
        self.assertNotIn('@font-face', page)

    def test_a_part_that_would_end_its_element_is_refused(self):
        original = ai_apps._read
        self.addCleanup(setattr, ai_apps, '_read', original)
        ai_apps._read = lambda part: 'a</SCRIPT>b'
        with self.assertRaises(RuntimeError):
            ai_apps._page('x', {'title': 'x', 'parts': ('apps/x.js',), 'tools': ()})


if __name__ == '__main__':
    unittest.main()
