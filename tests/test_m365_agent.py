"""The Microsoft 365 Copilot agent (microsoft-365-agent/: a declarative agent whose one action is the official MCP
address, listed in Microsoft's Agent Store). It stays true to the server: every tool its instructions name exists, the
address is the official one, and the package passes the Store's file checks (scripts/m365_package.py)."""
import importlib.util
import json
from pathlib import Path
import re
import tempfile
import unittest
import zipfile

from machine import ai_access

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = ROOT / 'microsoft-365-agent' / 'package'
SHARED_ADDRESS = 'https://mcp.themachine.computer/mcp'  # as test_ai_skill.py
spec = importlib.util.spec_from_file_location('m365_package', ROOT / 'scripts' / 'm365_package.py')
m365_package = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m365_package)


class Agent(unittest.TestCase):
    def setUp(self):
        self.agent = json.loads((PACKAGE / 'declarativeAgent.json').read_text(encoding='utf-8'))
        self.plugin = json.loads((PACKAGE / 'ai-plugin.json').read_text(encoding='utf-8'))

    def test_it_passes_the_store_file_checks(self):
        self.assertEqual(m365_package.problems(), [])

    def test_its_instructions_name_only_tools_the_server_has(self):
        named = set(re.findall(r'\b[a-z]+(?:_[a-z]+)+\b', self.agent['instructions']))
        self.assertTrue(named)
        self.assertEqual(named - set(ai_access.TOOLS), set())

    def test_its_one_action_is_the_official_address_with_sign_in(self):
        [runtime] = self.plugin['runtimes']
        self.assertEqual((runtime['type'], runtime['spec']['url']), ('RemoteMCPServer', SHARED_ADDRESS))
        self.assertEqual(runtime['auth'], {'type': 'OAuthPluginVault', 'reference_id': m365_package.AUTH})

    def test_the_zip_has_the_files_at_the_top_and_the_auth_id_filled_in(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = m365_package.pack(Path(tmp) / 'a.zip', 'cfg_ABC123xyz')
            again = m365_package.pack(Path(tmp) / 'b.zip', 'cfg_ABC123xyz')
            self.assertEqual(first.read_bytes(), again.read_bytes())
            with zipfile.ZipFile(first) as box:
                self.assertEqual(box.namelist(), list(m365_package.FILES))
                plugin = json.loads(box.read('ai-plugin.json'))
            self.assertEqual(plugin['runtimes'][0]['auth']['reference_id'], 'cfg_ABC123xyz')
            with self.assertRaises(SystemExit):
                m365_package.pack(Path(tmp) / 'c.zip', '')

    def test_a_url_or_a_short_starter_list_fails_the_checks(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for name in m365_package.FILES:
                (folder / name).write_bytes((PACKAGE / name).read_bytes())
            agent = dict(self.agent, conversation_starters=self.agent['conversation_starters'][:2],
                         instructions=self.agent['instructions'] + ' See https://example.com.')
            (folder / 'declarativeAgent.json').write_text(json.dumps(agent), encoding='utf-8')
            found = m365_package.problems(folder)
            self.assertIn('the agent needs 3 to 12 conversation starters', found)
            self.assertTrue(any('https://' in p for p in found))

    def test_a_brand_name_we_dont_own_in_the_description_fails_the_checks(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for name in m365_package.FILES:
                (folder / name).write_bytes((PACKAGE / name).read_bytes())
            app = json.loads((PACKAGE / 'manifest.json').read_text(encoding='utf-8'))
            app['description']['full'] += ' Works with Slack too.'
            (folder / 'manifest.json').write_text(json.dumps(app), encoding='utf-8')
            self.assertIn("brand name not ours in the app description: 'Slack'", m365_package.problems(folder))


if __name__ == '__main__':
    unittest.main()
