"""The settings for an OpenClaw that only keeps the ChatGPT sign-in (machine/openclaw_lean.py). In a real OpenClaw: LEAN=1
with tests/test_engine_through_openclaw.py."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from machine import openclaw_lean as lean  # noqa: E402


class Lean(unittest.TestCase):
    def test_settings_switch_the_rest_off_and_keep_the_sign_in(self):
        now = {'auth': {'profiles': {'openai:a': {'mode': 'oauth'}}}, 'models': {'providers': {}}, 'agents': {'defaults': {'model': {'primary': 'openai/m'}}},
               'gateway': {'port': 18789, 'auth': {'mode': 'token'}}, 'browser': {'profiles': {'machine': {}}},
               'plugins': {'entries': {'personal-assistant-bridge': {'enabled': True, 'config': {'a': 1}}, 'openai': {'enabled': True}}, 'load': {'paths': ['/whole']}, 'installs': {'x': 1}}}
        before = copy.deepcopy(now)
        made = lean.settings(now, '/app')
        self.assertEqual(now, before)
        self.assertEqual((made['auth'], made['models'], made['agents']['defaults']['model']), (now['auth'], now['models'], {'primary': 'openai/m'}))
        self.assertEqual(made['gateway'], {**now['gateway'], 'controlUi': {'enabled': False}})
        self.assertEqual(made['browser'], now['browser'])  # our engine reads it
        self.assertEqual((made['cron'], made['agents']), ({'enabled': False}, now['agents']))
        self.assertEqual((made['plugins']['allow'], made['plugins']['load']['paths'], made['plugins']['installs']), ([lean.PLUGIN, 'openai'], ['/app/openclaw-plugin/route'], {'x': 1}))
        # one that is on by name is loaded whatever `allow` says
        self.assertEqual(made['plugins']['entries'], {'personal-assistant-bridge': {'enabled': False, 'config': {'a': 1}}, 'openai': {'enabled': True}, lean.PLUGIN: {'enabled': True}})
        self.assertEqual(lean.settings(made, '/app'), made)  # twice is once
        shown = {'plugins': {'entries': {'browser': {'enabled': True}}}}
        self.assertEqual(lean.settings(shown, '/app')['plugins']['entries']['browser'], {'enabled': True})  # the owner's Browser panel stays
        made['cron']['enabled'] = True
        self.assertFalse(lean.OFF['cron']['enabled'])

    def test_the_small_plugin_is_what_the_settings_name(self):
        here = ROOT / 'openclaw-plugin/route'
        manifest, package = (json.loads((here / name).read_text()) for name in ('openclaw.plugin.json', 'package.json'))
        whole = json.loads((here.parent / 'package.json').read_text())
        self.assertEqual((manifest['id'], package['openclaw'], package['peerDependencies']), (lean.PLUGIN, whole['openclaw'], whole['peerDependencies']))
        self.assertIn(f"id: '{lean.PLUGIN}'", (here / 'index.ts').read_text())


if __name__ == '__main__':
    unittest.main()
