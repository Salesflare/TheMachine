"""The Machine from the owner's own OpenClaw (docs/ai-connections.md, From OpenClaw): our own runs never connect to it, and a key
made for it is a connection like any other."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from machine import ai_access, own_address
from machine.engine.tools import mcp_settings
from tests import test_ai_access

HERE = {'dashboard_host': 'machine.net.ts.net:8443', 'dashboard_aliases': ['other.ts.net'], 'port': 8787}


def ours(url, name='mine', config=HERE):
    return own_address.ours(config, {'url': url}, name)


class Address(unittest.TestCase):
    def test_this_machine_by_every_address(self):
        for url in ('http://127.0.0.1:8787/mcp', 'http://localhost:8787/mcp', 'http://[::1]:8787/mcp', 'https://machine.net.ts.net:8443/mcp',
                    'https://OTHER.ts.net/assistant/mcp', 'https://mcp.themachine.computer/mcp', 'https://pat.mcp.themachine.computer/mcp'):
            self.assertTrue(ours(url), url)
        self.assertTrue(own_address.ours(HERE, {'command': 'x'}, 'the-machine'))

    def test_this_computer_however_it_is_written(self):
        for host in ('0x7f000001', '2130706433', '127.1', '127.0.0.2', '0.0.0.0', '[::]', '[::ffff:127.0.0.1]', '[::ffff:7f00:1]', 'LOCALHOST.', 'us.localhost'):
            self.assertTrue(ours(f'http://{host}:8787/mcp'), host)
            self.assertFalse(ours(f'http://{host}:3000/mcp'), host)
        for host in ('10.0.0.5', '[::ffff:10.0.0.5]', 'face', '0x7f.example'):
            self.assertFalse(ours(f'http://{host}:8787/mcp'), host)

    def test_an_address_openclaw_fills_in(self):
        with tempfile.TemporaryDirectory() as folder, mock.patch.dict('os.environ', {'OPENCLAW_STATE_DIR': folder, 'MADE_UP_PORT': '8787'}):
            Path(folder, '.env').write_text('export MADE_UP_HOST="127.0.0.1"\n')
            for url in ('http://${MADE_UP_HOST}:${MADE_UP_PORT}/mcp', 'http://${MADE_UP_NONE:-localhost}:8787/mcp'):
                self.assertTrue(ours(url), url)
            self.assertFalse(ours('https://${MADE_UP_NONE}/mcp'))

    def test_a_plugin_brings_one_along(self):
        with tempfile.TemporaryDirectory() as folder:
            for name, said in (('a', '{"mcpServers": {"us": {"url": "https://mcp.themachine.computer/mcp"}, "odd": 1}}'), ('b', 'no json'), ('c', '[]')):
                Path(folder, 'extensions', name).mkdir(parents=True)
                Path(folder, 'extensions', name, '.mcp.json').write_text(said)
            self.assertEqual(own_address.from_plugins(Path(folder)), {'us': {'url': 'https://mcp.themachine.computer/mcp'}})

    def test_nothing_else(self):
        for url in ('http://127.0.0.1:3000/mcp', 'https://machine.net.ts.net/mcp', 'https://mcp.linear.app/mcp', 'https://notmcp.themachine.computer.example/mcp', 'http://[', '', None):
            self.assertFalse(ours(url), url)

    def test_another_machine_of_the_account_is_not_this_one(self):
        with mock.patch.object(own_address, 'known', {'name': 'pat', 'other': False}):
            self.assertTrue(ours('https://pat.mcp.themachine.computer/mcp'))
            self.assertFalse(ours('https://sam.mcp.themachine.computer/mcp'))
        with mock.patch.object(own_address, 'known', {'name': 'pat', 'other': True}):  # the address is their hosted Machine's
            self.assertFalse(ours('https://mcp.themachine.computer/mcp') or ours('https://pat.mcp.themachine.computer/mcp'))
        hosted = {'manage_url': 'https://x.example', 'dashboard_host': 'pat.themachine.computer'}
        self.assertTrue(ours('https://pat.mcp.themachine.computer/mcp', config=hosted))
        self.assertFalse(ours('https://sam.mcp.themachine.computer/mcp', config=hosted))

    def test_our_engine_does_not_see_it(self):
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / 'openclaw.json'
            file.write_text(json.dumps({'mcp': {'servers': {'the-machine': {'url': 'https://x.example/mcp'}, 'us': {'url': 'http://127.0.0.1:8787/mcp'},
                                                            'linear': {'url': 'https://mcp.linear.app/mcp'}}}}))
            self.assertEqual(list(mcp_settings.servers({**HERE, 'openclaw_config': str(file)})), ['linear'])


class Key(test_ai_access.Base):
    def test_a_key_for_openclaw_has_the_choices_and_the_limits_of_any_connection(self):
        with self.db() as db:
            made = ai_access.new_key(db, 'OpenClaw', 'read', 'both', '7d', messages=True)
            found = ai_access.connections(db)
        self.assertEqual([(c['name'], c['level'], c['messages']) for c in found], [('OpenClaw', 'read', True)])
        self.assertFalse(self.tool(made['key'], 'list_todos')[0])
        self.assertTrue(self.tool(made['key'], 'create_todo', text='Call Sam')[0])  # Read stays Read
        with self.db() as db:
            ai_access.remove(db, made['id'])
        self.assertEqual(self.call(made['key'], 'ping')[0], 401)

    def test_the_address_on_this_computer_only_where_an_openclaw_is(self):
        folder = Path(self.temp.name)
        with mock.patch.object(Path, 'home', return_value=folder), mock.patch.object(self.app, 'config', {'openclaw': 'never', 'port': 8787}):
            for never in (True, False):
                with mock.patch('machine.openclaw_off.never', return_value=never), mock.patch.dict('os.environ', {'OPENCLAW_STATE_DIR': str(folder / '.openclaw')}):
                    self.assertIsNone(self.app.ai_openclaw())
                    (folder / '.openclaw').mkdir(exist_ok=True)
                    (folder / '.openclaw/openclaw.json').write_text('{}')
                    self.assertEqual(self.app.ai_openclaw(), {'local': 'http://127.0.0.1:8787/mcp', 'own': ''})
                    with mock.patch.dict(self.app.config, {'dashboard_host': 'machine.net.ts.net'}):
                        self.assertEqual(self.app.ai_openclaw()['own'], 'https://machine.net.ts.net/mcp')
                    (folder / '.openclaw/openclaw.json').unlink()

    def test_a_key_for_this_computer_works_only_there(self):
        body = json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': 'ping'}).encode()

        def asked(key, host, **more):
            return self.app.ai_http('POST', '/mcp', {'Authorization': 'Bearer ' + key, 'Host': host, **more}, body, host)[0]
        with self.db() as db:
            here = ai_access.new_key(db, 'OpenClaw', 'read', 'both', '7d', here_only=True)['key']
            any_key = ai_access.new_key(db, 'Script', 'read', 'both', '7d')['key']
        for host in ('127.0.0.1:8787', 'localhost:8787', '[::1]:8787', '127.0.0.1'):
            self.assertEqual(asked(here, host), 200, host)
        for host, more in ((test_ai_access.HOST, {}), ('127.0.0.1.example', {}), ('', {}), ('127.0.0.1:8787', {'Origin': 'http://127.0.0.1:8787'}),
                           ('127.0.0.1:8787', {'X-Forwarded-For': '100.64.0.9'}), ('127.0.0.1:8787', {'Tailscale-User-Login': 'pat@example.com'})):
            self.assertEqual(asked(here, host, **more), 401, (host, more))
        self.assertEqual(asked(any_key, test_ai_access.HOST), 200)  # a key made under Settings works as before

    def test_who_asks_reads_openclaw(self):
        self.assertEqual(ai_access.human_name('OpenClaw MCP'), 'OpenClaw')
