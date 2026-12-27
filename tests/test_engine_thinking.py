"""Our own engine asks each kind of model to think as much as OpenClaw does with the same settings
(machine/engine/thinking.py). fixtures/openclaw_thinking.json is what one OpenClaw version really sent, with made-up settings,
to a stand-in for the provider: per model what it sent for each thinkingDefault, '' for none set. A newer OpenClaw: record it again."""
import json
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine.models import direct as model_direct  # noqa: E402
from machine.engine import route as routes  # noqa: E402
from machine.engine import thinking  # noqa: E402
from machine.engine.kinds import once  # noqa: E402
import test_engine_providers as engine  # noqa: E402
import test_engine_route as settings  # noqa: E402

RECORDED = json.loads((ROOT / 'tests/fixtures/openclaw_thinking.json').read_text())
SPEAKS = {'responses': engine.Responses, 'messages': engine.Messages, 'completions': engine.Completions, 'gemini': engine.Gemini,
          'mistral': engine.Mistral, 'openrouter': engine.OpenRouter, 'ollama': engine.Ollama}


OURS = {('claude-opus-5-6', name): 'medium' for name in ('', 'adaptive')}  # Anthropic's own when nobody set one; that OpenClaw sends high


def expected(theirs, one, name):
    said = level(theirs, one['model'])
    return OURS.get((one['model'], name), said) if one['reasoning'] else said


def level(sent, model):
    """What a request says of thinking, however its provider writes that; None: nothing."""
    if 'think' in sent:
        return sent['think']
    if 'thinking' in sent:
        kind = sent['thinking']['type']
        if kind == 'disabled' and '4-5' in model:
            return None  # the same there: those only think when told to
        return sent['thinking'].get('budget_tokens') or (kind if kind != 'adaptive' else sent.get('output_config', {}).get('effort'))
    google = sent.get('thinkingConfig', {}).get('thinkingLevel', '').lower()
    return google or sent.get('reasoning_effort') or (sent.get('reasoning') or {}).get('effort')


class Thinking(settings.Settings, engine.Providers):
    def setUp(self):
        engine.Providers.setUp(self)
        settings.Settings.setUp(self)

    def set(self, one, **defaults):
        """The owner's settings for this model: with a key OpenClaw keeps, or as an entry of their own."""
        ref = f"{one['provider']}/{one['model']}"
        if one['provider'] in routes.PROVIDERS and one['provider'] != 'ollama':
            self.openclaw(ref, profiles={'p:key': (one['provider'], 'api_key')})
        else:
            listed = {'id': one['model'], **({'reasoning': True} if one['reasoning'] else {})}
            self.openclaw(ref, providers={one['provider']: {'api': one['api'], 'baseUrl': 'https://models.example.com/v1', 'apiKey': 'k' * 20, 'models': [listed]}})
        path = self.folder / 'openclaw.json'
        found = json.loads(path.read_text())
        found['agents']['defaults'].update(defaults)
        path.write_text(json.dumps(found))

    def sent(self, way, most):
        self.provider.script.append(SPEAKS[way.api]().answer('Hi'))
        self.run_of({**way.told(), 'base_url': self.provider.url}, max_output=most)
        return self.provider.asked.pop()

    def test_as_much_as_openclaw(self):
        self.provider = self.server()  # one for all: stopping each would take half a second
        for one in RECORDED['models']:
            efforts = {}
            for name, theirs in one['sent'].items():
                with self.subTest(model=f"{one['provider']}/{one['model']}", reasoning=one['reasoning'], level=name):
                    self.set(one, **({'thinkingDefault': name} if name else {}))
                    way = routes.way_to(self.config)
                    self.assertEqual(level(self.sent(way, one['max_tokens']), one['model']), expected(theirs, one, name))
                    efforts[name] = way.effort
            self.set(one, thinkingDefault='high')  # and the same when a start asks for it
            self.assertEqual({name: routes.way_to(self.config, asked=name).effort for name in efforts if name}, {name: effort for name, effort in efforts.items() if name})

    def test_a_one_shot_that_asks_for_off_gets_off(self):
        """On each kind of route, whatever the owner set for everything else; one that asks for nothing gets the owner's level."""
        self.provider = self.server()
        for one in RECORDED['models']:
            with self.subTest(model=f"{one['provider']}/{one['model']}", reasoning=one['reasoning']), mock.patch.object(routes.Route, 'checked', lambda way: True):
                self.set(one, thinkingDefault='high')
                off = once.way(self.config, None, 'off')
                self.assertEqual(level(self.sent(off, one['max_tokens']), one['model']), level(one['sent']['off'], one['model']))
                self.assertEqual(once.way(self.config, None, None).effort, routes.way_to(self.config).effort)

    def test_a_one_shot_that_asks_for_a_level_gets_it(self):
        """Every provider and level: sent as OpenClaw sent it, left out where the provider takes none, and never refused."""
        self.provider = self.server()
        for one in RECORDED['models']:
            self.set(one)
            for name, theirs in one['sent'].items():
                with self.subTest(model=f"{one['provider']}/{one['model']}", reasoning=one['reasoning'], level=name), mock.patch.object(routes.Route, 'checked', lambda way: True):
                    way = once.way(self.config, None, name or None)
                    self.assertEqual(level(self.sent(way, one['max_tokens']), one['model']), expected(theirs, one, name))

    def test_a_one_shot_with_a_level_only_openclaw_can_place(self):
        """OpenClaw's while it is there; without it the turn goes with no level said."""
        for provider, model in (('anthropic', 'claude-opus-5-6'), ('google', 'gemini-3.8-flash')):
            with self.subTest(provider=provider):
                self.set({'provider': provider, 'model': model})
                with self.assertRaisesRegex(model_direct.Down, '^route$'):
                    once.way(self.config, None, 'ultra')
                for off in (True, 'lean'):
                    self.assertIsNone(once.way({**self.config, 'openclaw_off': off}, None, 'ultra').effort)
                with mock.patch.object(routes.Route, 'checked', lambda way: False), self.assertRaisesRegex(model_direct.Down, '^route$'):
                    once.way({**self.config, 'openclaw_off': True}, None, 'ultra')

    def test_the_included_ai_gets_what_it_got(self):
        """OpenClaw names no level there and the proxy sets its own on every call."""
        self.assertEqual({thinking.effort(self.config, 'included', 'gpt-6-luna', asked, 'responses', {}) for asked in (None, 'off', 'high')}, {'none'})

    def test_a_level_only_openclaw_can_place_leaves_the_run_there(self):
        one = {'provider': 'anthropic', 'model': 'claude-opus-5-6'}
        self.set(one)
        self.assertEqual(routes.route(self.config).effort, 'medium')
        self.assertIsNone(routes.route(self.config, asked='ultra'))
        self.set(one, thinkingDefault='ultra')
        self.assertIsNone(routes.route(self.config))
        self.assertEqual(routes.route(self.config, asked='low').effort, 'low')
        self.assertTrue(routes.way_to(self.config))  # the model list still has it

    def test_the_level_asked_for_stays_after_a_change_of_model(self):
        self.openclaw('anthropic/claude-haiku-5-5', ['anthropic/claude-opus-5-6'], profiles={'p:key': ('anthropic', 'api_key')})
        first = routes.route(self.config, asked='low')
        self.assertEqual(routes.after(self.config, [first], 'provider_error', False, 'low').effort, 'low')
        self.assertEqual(routes.after(self.config, [first], 'provider_error', False).effort, 'medium')

    def test_an_entry_with_its_own_list_of_levels(self):
        listed = {'id': 'm', 'reasoning': True, 'compat': {'supportedReasoningEfforts': ['low', 'xhigh']}}
        self.assertEqual(thinking.effort(self.config, 'mine', 'm', None, 'responses', listed), thinking.ELSEWHERE)


for name in [name for name in dir(engine.Providers) if name.startswith('test_')]:
    setattr(Thinking, name, None)  # they run in their own file

if __name__ == '__main__':
    unittest.main()
