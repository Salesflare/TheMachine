"""Replay the Claude MCP exchange through the real cloud shared proxy, with loopback TLS and a synthetic Machine.

Set THE_MACHINE_CLOUD to a checkout of the cloud repo to run; the app's independent HTTP tests run in OSS CI.
"""
import hashlib
import json
import os
import sys
import unittest
from http import HTTPStatus
from pathlib import Path

from machine import ai_access
from test_ai_access import MODERN_META, Base


@unittest.skipUnless(os.environ.get('THE_MACHINE_CLOUD'), 'needs a checkout of the cloud proxy')
class Exchange(Base):
    def test_claude_loads_the_app_and_uses_undo_over_the_shared_address(self):
        root = Path(os.environ['THE_MACHINE_CLOUD']).resolve()
        sys.dont_write_bytecode = True
        sys.path[1:1] = [str(root), str(root / 'tests')]
        from test_mcp_shared import Proxy

        proxy = Proxy()
        self.addCleanup(proxy.doCleanups)
        self.app.config['ai_apps'] = True
        self.app.config['ai_skills_mcp'] = True
        self.app.config['database'] = str(Path(self.temp.name) / 'events.sqlite')
        callback = ai_access.OFFICIAL_CALLBACK + 'claude'
        client, verifier, code, _ = self.connect(level='draft', area='work', uri=callback)
        status, grant = self.token({'grant_type': 'authorization_code', 'code': code, 'redirect_uri': callback,
                                    'client_id': client['client_id'], 'code_verifier': verifier})
        self.assertEqual(status, 200)
        bearer = grant['access_token']
        self.app.ai_mcp_host = lambda: 'anne.mcp.example.test'
        with self.db() as db:
            db.execute('UPDATE suggestions SET title=?,body=?,urgent=1 WHERE id=?',
                       ('Check the evacuation route', 'Keep the **north exit** clear during the drill.', self.work_card))
        seen = []

        def machine(tls):
            with tls, tls.makefile('rb') as request:
                line = request.readline().decode().split()
                headers = {}
                for line_in in iter(request.readline, b'\r\n'):
                    if not line_in:
                        return
                    name, value = line_in.decode().split(':', 1)
                    headers[name] = value.strip()
                seen.append(headers)
                body = request.read(int(headers['Content-Length']))
                status, out, payload = self.app.ai_http(line[0], line[1], headers, body, headers['Host'])
                out['Content-Length'] = len(payload)
                out['Connection'] = 'close'
                head = f'HTTP/1.1 {status} {HTTPStatus(status).phrase}\r\n' + ''.join(f'{k}: {v}\r\n' for k, v in out.items())
                tls.sendall((head + '\r\n').encode() + payload)

        proxy.machine_serve = machine
        proxy.setUp()

        def rpc(method, params=None, modern=True):
            args = dict(params or {})
            extra = 'X-Forwarded-Host: spoof.example\r\n'
            if modern:
                args['_meta'] = {**MODERN_META, 'io.modelcontextprotocol/clientInfo': {'name': 'claude', 'version': '1'}}
                extra += f'MCP-Protocol-Version: 2026-07-28\r\nMcp-Method: {method}\r\n'
                if method == 'tools/call':
                    extra += f"Mcp-Name: {args['name']}\r\n"
            raw = proxy.post(f'Bearer tms1.{proxy.route}.{bearer}',
                             json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': method, 'params': args}).encode(), extra=extra)
            head, _, body = raw.partition(b'\r\n\r\n')
            self.assertTrue(head.startswith(b'HTTP/1.1 200 OK'), head)
            self.assertEqual(seen[-1]['Host'], 'anne.mcp.example.test')
            self.assertNotIn('X-Forwarded-Host', seen[-1])
            reply = json.loads(body)
            self.assertNotIn('error', reply)
            return reply['result']

        for method in ('server/discover', 'tools/list', 'prompts/list', 'resources/list', 'resources/templates/list', 'skills/list'):
            result = rpc(method)
            self.assertEqual((result['resultType'], result['ttlMs'], result['cacheScope']), ('complete', 0, 'private'))
        uri = next(t['_meta']['ui']['resourceUri'] for t in rpc('tools/list')['tools'] if t['name'] == 'list_todos')
        read = rpc('resources/read', {'uri': uri})
        [content] = read['contents']
        domain = hashlib.sha256(b'https://mcp.themachine.computer/mcp').hexdigest()[:32] + '.claudemcpcontent.com'
        self.assertEqual(content['_meta']['ui']['domain'], domain)
        self.assertIn('<main id="app"', content['text'])
        self.assertEqual((read['ttlMs'], read['cacheScope']), (0, 'private'))
        self.assertEqual(rpc('resources/read', {'uri': uri}, modern=False), {'contents': [content]})

        def call(name, **args):
            result = rpc('tools/call', {'name': name, 'arguments': args})
            self.assertFalse(result['isError'], result['content'])
            return result

        listed = call('list_todos', area='work')
        [row] = listed['structuredContent']['todos']
        self.assertEqual(row['id'], self.work_card)
        detail = call('get_todo', id=row['id'])
        press = detail['_meta']['the-machine/app']['todos'][row['id']]['press']
        call('dismiss_todo', id=row['id'], press=press)
        self.assertEqual(call('undo_change', id=row['id'], press=press)['structuredContent']['status'], 'needs you')
        if target := os.environ.get('AI_APPS_PROXY_FIXTURE'):
            for result in (listed, detail):
                for card in result['_meta']['the-machine/app']['todos'].values():
                    card.pop('press', None)
            Path(target).write_text(json.dumps({'page': content['text'], 'listed': listed, 'detail': detail}), encoding='utf-8')
