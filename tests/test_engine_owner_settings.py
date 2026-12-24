"""What the owner switched off in OpenClaw is off in our own engine too, and a setting we don't follow keeps the run there."""
import json
import os
import sqlite3
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine.engine import tools  # noqa: E402
from machine.engine.kinds import KINDS  # noqa: E402
from machine.engine.tools import hand_over, mcp_settings, memory, owner_settings  # noqa: E402
from test_engine_gate import Case, run_of  # noqa: E402

ALL = ('assistant_signals', 'read', 'ls', 'write', 'edit', 'exec', 'process', 'web_fetch', 'web_search', 'memory_search', 'browser', 'linear__issues')
FILES, SHELL, WEB = {'read', 'ls', 'write', 'edit'}, {'exec', 'process'}, {'web_fetch', 'web_search'}


class OwnerSettings(Case):
    def of(self, found, openclaw='/nowhere/openclaw', browser=True):
        folder = Path(self.home, '.openclaw')
        folder.mkdir(exist_ok=True)
        (folder / '.env').write_text('BRAVE_API_KEY=made-up\n')  # web_search is there only with someone to do it: test_engine_search.py
        (folder / 'openclaw.json').write_text(found if isinstance(found, str) else json.dumps(found))
        return owner_settings.of({'openclaw': openclaw, 'own_loop_browser': browser})

    def off(self, found):
        said = self.of(found)
        self.assertEqual(said.keeps(ALL), ['assistant_signals is off'] if said.off('assistant_signals') else [], found)
        return {n for n in ALL if said.off(n)}

    def test_what_is_off(self):
        for found, off in (
                ({}, set()), ({'tools': {'profile': 'full'}}, set()),
                ({'tools': {'web': {'fetch': {'enabled': False}}}}, {'web_fetch'}),
                ({'tools': {'web': {'search': {'enabled': False}, 'fetch': {'enabled': True, 'maxChars': 5000}}}}, {'web_search'}),
                ({'browser': {'enabled': False}}, {'browser'}),
                ({'memory': {'search': {'enabled': False}}}, {'memory_search'}),
                ({'tools': {'deny': ['Web_*', 'bash']}}, WEB | {'exec'}),
                ({'tools': {'deny': ['group:fs']}}, FILES),
                ({'tools': {'deny': ['write']}}, {'write'}),
                ({'tools': {'deny': ['linear__*']}}, {'linear__issues'}),
                ({'tools': {'deny': ['bundle-mcp']}}, {'linear__issues'}),
                ({'tools': {'deny': ['group:plugins']}}, {'linear__issues', 'assistant_signals'}),
                ({'tools': {'deny': ['*']}}, set(ALL)),
                ({'tools': {'allow': ['assistant_signals', 'read']}}, set(ALL) - {'assistant_signals', 'read', 'ls'}),
                ({'tools': {'allow': ['*'], 'deny': ['read']}}, {'read', 'ls'}),  # deny wins
                ({'tools': {'profile': 'coding'}}, {'assistant_signals', 'browser'}),
                ({'tools': {'profile': 'coding', 'alsoAllow': ['personal-assistant-bridge', 'browser']}}, set()),
                ({'tools': {'profile': 'coding'}, 'agents': {'entries': {'main': {'tools': {'profile': 'full'}}}}}, set()),
                ({'agents': {'entries': {'main': {'tools': {'deny': ['exec']}}, 'other': {'tools': {'deny': ['read']}}}}}, {'exec'}),
                ({'agents': {'list': [{'id': 'main', 'tools': {'deny': ['process']}}]}}, {'process'}),
                ({'tools': {'exec': {'mode': 'full', 'timeoutSeconds': 60}, 'loopDetection': {'enabled': False}, 'codeMode': 'auto'}}, set())):
            self.assertEqual(self.off(found), off, found)

    def test_a_gateway_we_can_never_ask_keeps_the_browser_there(self):
        """Who has control of the browser is the Gateway's to say: without a way in, a run could not click at all."""
        told = {'token': 'made-up'}
        with mock.patch.dict(os.environ):
            for name in ('OPENCLAW_GATEWAY_TOKEN', 'OPENCLAW_GATEWAY_PASSWORD', 'OPENCLAW_GATEWAY_URL'):
                os.environ.pop(name, None)
            for gateway, setting in (
                    ({'auth': told}, None), ({'auth': {'mode': 'token', **told}, 'bind': 'lan', 'mode': 'local'}, None), ({'auth': {'password': 'made-up'}}, None),
                    ({'auth': {'mode': 'none'}}, None), ({'auth': told, 'tls': {'enabled': False}}, None),
                    ({'auth': {'token': {'source': 'exec', 'provider': 'vault', 'id': 'x'}}}, 'gateway.auth.token'), ({'auth': {'token': '${SOME_TOKEN}'}}, 'gateway.auth.token'),
                    ({'auth': {'mode': 'password', **told}}, 'gateway.auth.password'), ({}, 'gateway.auth.token'), ({'auth': {'mode': 'trusted-proxy'}}, 'gateway.auth.mode'),
                    ({'auth': told, 'tls': {'enabled': True}}, 'gateway.tls'), ({'auth': told, 'mode': 'remote'}, 'gateway.mode'), ({'$include': 'x.json'}, 'gateway')):
                with self.subTest(gateway):
                    said = self.of({'gateway': gateway}, sys.executable)
                    self.assertEqual(said.keeps(('assistant_signals', 'browser')), [setting] if setting else [])
                    self.assertEqual(said.keeps(('assistant_signals', 'exec')), [])
            far = {'gateway': {'mode': 'remote'}}
            self.assertEqual(self.of({**far, 'browser': {'enabled': False}}, sys.executable).keeps(ALL), [])  # off anyway
            self.assertEqual(self.of(far).keeps(ALL), [])  # no OpenClaw here
            os.environ['OPENCLAW_GATEWAY_TOKEN'] = 'made-up'
            self.assertEqual(self.of({}, sys.executable).keeps(ALL), [])

    def test_a_setting_we_do_not_follow_keeps_the_run_there(self):
        for found, about in (
                ({'tools': {'exec': {'mode': 'ask'}}}, SHELL), ({'tools': {'exec': {'host': 'node'}}}, SHELL), ({'tools': {'exec': {'newLimit': 1}}}, SHELL),
                ({'tools': {'fs': {'workspaceOnly': True}}}, FILES), ({'tools': {'web': {'fetch': {'headers': {'X-A': 'b'}}}}}, {'web_fetch'}),
                *((found, set(ALL)) for found in (
                    '{// a comment\n}', '[]', {'$include': './more.json'}, {'tools': 'none'}, {'tools': {'deny': 'exec'}}, {'tools': {'profile': 'new'}},
                    {'tools': {'byProvider': {'openai': {'deny': ['exec']}}}}, {'tools': {'toolsBySender': {'*': {'deny': ['exec']}}}}, {'tools': {'gatewayPolicy': {'allow': []}}},
                    {'tools': {'somethingLater': {'on': True}}}, {'agents': {'defaults': {'sandbox': {'mode': 'all'}}}},
                    {'agents': {'defaults': {'sandbox': {'mode': 'off'}}, 'entries': {'main': {'sandbox': {'mode': 'non-main'}}}}},
                    {'tools': {'profile': 'coding', 'alsoAllow': ['browser']}, 'agents': {'entries': {'main': {'tools': {'alsoAllow': ['tts']}}}}}))):
            said = self.of(found)
            self.assertEqual({n for n in ALL if said.keeps([n])}, about, found)
            self.assertTrue(all(map(said.off, about)), found)

    def test_the_limits_for_pages(self):
        for found, kept in (({}, {}), ({'maxRedirects': 0, 'maxResponseBytes': 50_000, 'timeoutSeconds': 5}, {'maxRedirects': 0, 'maxResponseBytes': 50_000, 'timeoutSeconds': 5}),
                            ({'maxChars': 5000}, {})):
            said = self.of({'tools': {'web': {'fetch': found}}})
            self.assertEqual((said.fetch, said.keeps(['web_fetch'])), (kept, []), found)
        self.assertEqual(self.of({'tools': {'web': {'fetch': {'maxRedirects': 1}}}, 'agents': {'entries': {'main': {'tools': {'web': {'fetch': {'maxRedirects': 2}}}}}}}).fetch, {'maxRedirects': 2})
        for wrong in ({'maxRedirects': 'x'}, {'maxResponseBytes': True}, {'timeoutSeconds': 0}):  # not a limit we can keep to
            said = self.of({'tools': {'web': {'fetch': wrong}}})
            self.assertTrue(said.keeps(['web_fetch']) and said.off('web_fetch') and not said.keeps(['exec']), wrong)

    def test_our_browser_waits_for_its_own_switch(self):
        """own_loop_browser is off: a to-do that needs a browser is handed to OpenClaw, a routine runs there whole, and a review is ours."""
        for on in (None, False, 'yes'):
            said = self.of({'gateway': {'auth': {'token': 'made-up'}}}, sys.executable, on)
            do = {t['name']: t['description'] for t in tools.tools_for(KINDS['preparation'], said)}
            self.assertEqual(do['browser'], hand_over.STAND_IN['description'], on)
            self.assertNotIn('work in a browser', do['hand_over'])  # its own tool hands it over
            self.assertEqual([said.keeps(KINDS[kind].tools) for kind in ('preparation', 'review', 'profile', 'routine')], [[], [], [], [owner_settings.NO_BROWSER]])
            self.assertEqual(self.of({'gateway': {'auth': {'token': 'made-up'}}}, browser=on).keeps(KINDS['preparation'].tools), [])  # nobody to hand it to: told so at its first call
        self.assertIn('browser', {t['name'] for t in tools.tools_for(KINDS['preparation'], self.of({'gateway': {'auth': {'token': 'made-up'}}}, sys.executable))})

    def test_everything_reads_the_same_settings(self):
        """The file may be named in the app's settings, in the environment, or lie in OpenClaw's state folder."""
        self.of({})  # the usual place, with everything on
        off = json.dumps({'memory': {'search': {'enabled': False}}, 'mcp': {'servers': {'notes': {'url': 'x'}}}})
        there = Path(self.home, 'elsewhere')
        there.mkdir()
        (there / 'openclaw.json').write_text(off)
        for config, more in (({'openclaw_config': str(there / 'openclaw.json')}, {}), ({}, {'OPENCLAW_CONFIG_PATH': str(there / 'openclaw.json')}),
                             ({}, {'OPENCLAW_STATE_DIR': str(there)}), ({'openclaw_state': str(there / 'state/openclaw.sqlite')}, {})):
            with mock.patch.dict(os.environ, more):
                said = owner_settings.of(config)
                self.assertTrue(said.off('memory_search') and said.off('memory_get'), (config, more))
                self.assertFalse(memory.reach(config)[0])
                self.assertEqual((said.tool_servers, list(mcp_settings.settings(config, 'mcp', 'servers'))), (['notes'], ['notes']))
        self.assertTrue(memory.reach({})[0])

    def test_the_tool_servers_that_are_on(self):
        self.assertEqual(self.of({'mcp': {'servers': {'notes': {'url': 'x'}, 'linear': {'enabled': True}, 'old': {'enabled': False}}}}).tool_servers, ['linear', 'notes'])
        for found in ({}, {'mcp': {}}, '{'):
            self.assertEqual(self.of(found).tool_servers, [])

    def test_approvals_for_commands(self):
        folder = Path(self.home, '.openclaw/state')
        folder.mkdir(parents=True)

        def kept(raw):
            (folder / 'openclaw.sqlite').unlink(missing_ok=True)
            db = sqlite3.connect(folder / 'openclaw.sqlite')
            if raw is not None:
                db.execute('CREATE TABLE exec_approvals_config(config_key TEXT, raw_json TEXT)')
                db.execute("INSERT INTO exec_approvals_config VALUES('x',?)", (raw,))
            db.commit()
            db.close()
            return bool(self.of({}).keeps(['exec']))
        for raw, keeps in ((None, False), ('{"version":1}', False), ('{"version":1,"defaults":{"security":"full","ask":"off"}}', False), ('{"version":1,"defaults":{"ask":"always"}}', True),
                           ('{"version":1,"agents":{"main":{"security":"allowlist"}}}', True), ('{"version":1,"agents":{"other":{"security":"deny"}}}', False), ('{', True),
                           ('{"version":1,"socket":{"path":"x"},"defaults":{},"agents":{"main":{"allowlist":[{"pattern":"rg","id":"a","source":"allow-always","lastUsedAt":1}]}}}', False),
                           # OpenClaw itself refuses these, until its Doctor has been there
                           ('{"version":1,"agents":{"default":{"ask":"always"}}}', True), ('{"version":1,"agents":{"default":{}}}', True), ('{"defaults":{}}', True), ('{"version":2}', True),
                           ('{"version":1,"defaults":{"security":"new"}}', True), ('{"version":1,"agents":[]}', True), ('[]', True), ('null', True),
                           ('{"version":1,"agents":{"other":{"allowlist":["rg"]}}}', True), ('{"version":1,"agents":{"main":{"allowlist":[{"pattern":"rg","id":"a","commandText":"rg x"}]}}}', True)):
            self.assertEqual(kept(raw), keeps, raw)
        kept('{"version":1,"agents":{"default":{"ask":"always"}}}')
        self.assertTrue(self.of({}).off('exec'))  # what the look before each command asks
        for old in ('{}', '{"version": 1, "defaults": {"security": "full"}}'):  # not moved over yet: OpenClaw starts none then
            Path(self.home, '.openclaw/exec-approvals.json').write_text(old)
            self.assertTrue(kept(None))
            self.assertFalse(kept('{"version":1}'))  # what is there already counts
        (folder / 'openclaw.sqlite').unlink()
        self.assertTrue(self.of({}).keeps(['exec']))
        Path(self.home, '.openclaw/exec-approvals.json').unlink()
        (folder / 'openclaw.sqlite').write_bytes(b'no database at all' * 100)
        said = self.of({})
        self.assertTrue(said.off('exec'))
        self.assertFalse(said.off('read'))

    def test_a_run_has_it_neither_in_its_list_nor_by_name(self):
        said = self.of({'tools': {'deny': ['read']}})
        run = run_of(tools=('assistant_signals', 'read', 'ls', 'exec'))
        self.assertEqual({t['name'] for t in tools.tools_for(run.kind, said)}, {'assistant_signals', 'exec'})
        self.assertIn('There is no tool read. You have: assistant_signals, exec.', tools.call(run, 'c', 'read', '{"path": "a"}'))
        self.of({})  # changed while it runs: the next run's
        self.assertIn('There is no tool read', tools.call(run, 'c', 'read', '{"path": "a"}'))
        self.assertNotIn('There is no tool read', tools.call(run_of(tools=('read',)), 'c', 'read', '{"path": "a"}'))

    def test_a_tool_found_by_search_is_off_under_its_own_name(self):
        done = []
        servers = SimpleNamespace(has=lambda name: '__' in name, looks=lambda *_: True, do=lambda run, name, params: done.append(name) or 'done', tools=lambda *_: [],
                                  unwrapped=lambda name, given: (json.loads(given)['name'], '{}') if name == 'tool_call' else (name, given))
        self.of({'tools': {'deny': ['linear__delete*']}})
        with mock.patch.object(tools, 'MODULES', [servers]):
            for name in ('linear__delete_issue', 'linear__issues'):
                said = tools.call(run_of(tools=('linear__*',)), 'c', 'tool_call', json.dumps({'name': name}))
                self.assertEqual('There is no tool' in said, name == 'linear__delete_issue', said)
        self.assertEqual(done, ['linear__issues'])


if __name__ == '__main__':
    os.umask(0o077)
    unittest.main()
