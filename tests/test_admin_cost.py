"""Admin on a key the owner pays by use (machine/admin/cost.py): by itself only on a small model that is cheap and good enough, else after their yes."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import model_service
from machine.admin import cost, papers
from machine.engine import trial_price
from machine.help import chat as help_chat
from tests import test_admin

NOW = test_admin.NOW


class Which(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'openclaw.json'
        self.config = {'openclaw_config': str(self.path)}

    def main(self, model, allowed=None, providers=None, profiles=None):
        self.path.write_text(json.dumps({'agents': {'defaults': {'model': model, **({'models': allowed} if allowed else {})}}, **({'models': {'providers': providers}} if providers else {}),
                                         **({'auth': {'profiles': profiles}} if profiles else {})}))

    def test_what_reads_by_itself(self):
        haiku, luna = ('anthropic/claude-haiku-5-5', 'off'), ('openai/gpt-6-luna', 'low')
        at_home = {'desk': {'baseUrl': 'http://192.168.1.20:8080/v1', 'models': []}}
        for model, more, want in (
                ('anthropic/claude-opus-5-6', {}, haiku), ('anthropic/claude-opus-5-6', {'allowed': {'anthropic/claude-opus-5-6': {}}}, None),
                ('openai/gpt-6.2-sol', {}, luna), ('claude-cli/claude-opus-5-6', {}, ('claude-cli/haiku', 'off')), ('included/gpt-6-luna', {}, ('included/gpt-6-luna', 'low')),
                ('openrouter/anthropic/claude-sonnet-5.6', {}, ('openrouter/anthropic/claude-haiku-5.5', 'off')), ('openrouter/openai/gpt-6.2-sol', {}, ('openrouter/openai/gpt-6-luna', 'low')),
                ('openrouter/z-ai/glm-5.3-flash', {}, None), ('google/gemini-3.5-flash-lite', {}, None), ('mistral/mistral-5-large', {}, None),
                ('ollama/qwen4', {}, (None, None)), ('desk/qwen4', {'providers': at_home}, (None, None)), ('google/gemini-4-helium', {'profiles': {'a': {'provider': 'google', 'mode': 'oauth'}}}, (None, None))):
            with self.subTest(model=model, more=more):
                self.main(model, **more)
                self.assertEqual(cost.reader(self.config, []), want)

    def test_a_yes_holds_for_that_model_and_one_call_the_owner_wants_goes(self):
        self.main('mistral/mistral-5-large')
        self.assertEqual(cost.reader(self.config, [], agreed='mistral/mistral-5-large'), (None, None))
        self.assertIsNone(cost.reader(self.config, [], agreed='mistral/mistral-5-small'))
        self.assertEqual(cost.reader(self.config, [], asked=True), (None, None))
        self.main('anthropic/claude-opus-5-6')
        self.assertIsNone(cost.reader(self.config, [], dear='anthropic/claude-haiku-5-5'))
        self.path.unlink()
        self.assertIsNone(cost.reader(self.config, []), 'no model known: nothing goes')

    def test_what_it_would_cost(self):
        for model, more, want in (('anthropic/claude-opus-5-6', {}, {'first': 42, 'month': 4}), ('openrouter/anthropic/claude-sonnet-5.6', {}, {'first': 32, 'month': 3}), ('acme/new-model', {}, {}),
                                  ('acme/priced', {'providers': {'acme': {'models': [{'id': 'priced', 'cost': {'input': 1, 'output': 3}}]}}}, {'first': 7, 'month': 1})):
            with self.subTest(model=model):
                self.main(model, **more)
                self.assertEqual(cost.offer(self.config, papers.TOKENS_ALL, trial_price.PRICES), want)
        self.assertEqual(cost.offer(self.config, 0, trial_price.PRICES), {'over': True, 'first': 1, 'month': 1})


class Asks(unittest.TestCase):
    small, model, mail, step, read, state, buys = (getattr(test_admin.Admin, k) for k in ('small', 'model', 'mail', 'step', 'read', 'state', 'buys'))

    def setUp(self):
        test_admin.Admin.setUp(self)
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'openclaw.json'
        self.app.config['openclaw_config'] = str(self.path)
        self.on('mistral/mistral-5-large')
        self.answers, self.ways, self.used = self.app.admin_model, [], []
        del self.app.admin_model, self.app.admin_small
        patch = mock.patch.object(model_service, 'run', self.run_)
        patch.start()
        self.addCleanup(patch.stop)

    def on(self, model):
        self.path.write_text(json.dumps({'agents': {'defaults': {'model': model}}}))

    def run_(self, config, text, model=None, thinking=None, usage=None, **_):
        self.ways.append(model)
        usage.extend(self.used)
        return self.answers(text) if '<<<MAIL' in text else self.small(text)

    def order(self):
        self.mail('Order 77 confirmed', 'Order 77\nTotal €40.00', {'role': 'order', 'supplier': 'Brightshop', 'order': '77', 'date': '2026-06-02', 'total': '40.00', 'currency': 'EUR'})

    def page(self):
        return self.app.admin_action('admin_page', {'op': 'page'}, owner_dashboard=True)

    def test_nothing_goes_before_the_owner_starts_it(self):
        self.order()
        self.read()
        self.assertEqual((self.ways, self.buys()), ([], []))
        got = self.page()
        self.assertEqual((got['offer'], got['reading']), ({'first': 18, 'month': 2}, None))
        self.app.admin_action('admin_page', {'op': 'start'}, owner_dashboard=True)
        self.assertNotIn('offer', self.page())
        self.read()
        self.assertEqual((len(self.buys()), set(self.ways)), (1, {None}))
        self.on('mistral/mistral-6-large')  # another main model: asked again, for new mail too
        many = len(self.ways)
        self.order()
        self.read()
        self.assertEqual(len(self.ways), many)
        self.assertIn('offer', self.page())

    def test_another_model_that_answers_for_the_small_one_stops_it(self):
        self.on('anthropic/claude-opus-5-6')
        self.used = [{'provider': 'anthropic', 'model': 'claude-opus-5-6', 'input': 10, 'output': 5}]
        self.order()
        self.read()
        self.assertEqual(self.ways, ['anthropic/claude-haiku-5-5'])
        self.assertIn('offer', self.page())
        with self.assertRaises(help_chat.Unavailable):
            self.app.admin_ask('x')

    def test_and_with_haiku_it_goes_on(self):
        self.on('anthropic/claude-opus-5-6')
        self.used = [{'provider': 'anthropic', 'model': 'claude-haiku-5-5-20261001', 'input': 10, 'output': 5}]
        self.order()
        self.read()
        self.assertEqual((len(self.buys()), set(self.ways)), (1, {'anthropic/claude-haiku-5-5'}))


if __name__ == '__main__':
    unittest.main()
