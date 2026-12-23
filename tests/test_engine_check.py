"""The check of a provider with a few real calls (evals/own-loop/check_provider.py), here against a scripted one: what it
calls passed, and that a key is never shown."""
import contextlib
import importlib.util
import io
import json
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import test_own_loop  # noqa: E402
from test_own_loop import FakeModel, says  # noqa: E402

spec = importlib.util.spec_from_file_location('check_provider', ROOT / 'evals/own-loop/check_provider.py')
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)
KEY = 'a-made-up-key'


def call(n, name):
    return {'type': 'function_call', 'id': f'fc_{n}', 'call_id': f'call_{n}', 'name': name, 'arguments': json.dumps({'about': 'x'}), 'status': 'completed'}


BOTH, ANSWER = [call(1, 'mail'), call(2, 'events')], [says('Robin wants 12 chairs; the visit is Thursday.')]
PAGE = [says('1889, https://tower.example/history')]


class Check(test_own_loop.Base):
    def ran(self, *script, heard=('Hello',)):
        fake, folder, out, heard = FakeModel(*script), Path(tempfile.mkdtemp(dir=self.folder)), io.StringIO(), list(heard)
        self.addCleanup(fake.close)
        (folder / 'key').write_text(KEY + '\n')
        (folder / 'clip.wav').write_bytes(b'a clip')
        with mock.patch.dict(check.PROVIDERS, {'openai': ('responses', fake.route.base_url, ())}), \
                mock.patch.object(check.hearing, 'written', lambda way, data, kind: heard.pop(0)), contextlib.redirect_stdout(out):
            code = check.main(['openai', 'gpt-6-luna', '--key-file', str(folder / 'key'), '--clip', str(folder / 'clip.wav'), '--engine', self.program])
        self.assertNotIn(KEY, out.getvalue())
        return code, out.getvalue()

    def test_all_three_pass(self):
        code, said = self.ran(BOTH, ANSWER, PAGE, heard=('Hello', 'Hello'))
        self.assertEqual(code, 0)
        for entry in ("'openai': '", "'openai search': '", "'openai sound': '"):
            self.assertIn(entry, said)

    def test_only_what_passed_gets_a_line(self):
        code, said = self.ran([call(1, 'mail')], [call(2, 'events')], ANSWER, PAGE, heard=('Hello', ''))
        self.assertEqual(code, 1)
        self.assertIn('tools: not two calls at once', said)
        self.assertIn("'openai search': '", said)
        self.assertIn('sound: gpt-transcribe: nothing heard', said)
        self.assertNotIn("'openai': '", said)
        self.assertNotIn("'openai sound'", said)

    def test_a_refused_key(self):
        code, said = self.ran(401, 401, heard=('Hello', 'Hello'))
        self.assertEqual(code, 1)
        self.assertIn('tools: auth_failed', said)

    def plan(self, *script, signed=True, main='openai/gpt-6.2-sol'):
        fake, folder, out, asked = FakeModel(*script), Path(tempfile.mkdtemp(dir=self.folder)), io.StringIO(), []
        self.addCleanup(fake.close)
        (folder / 'openclaw.json').write_text(json.dumps({'agents': {'defaults': {'model': {'primary': main}, 'thinkingDefault': 'low'}}}))
        (folder / 'config.json').write_text(json.dumps({'openclaw_config': str(folder / 'openclaw.json')}))

        class Refused(Exception):
            pass

        def access(config, background, refused=None):
            asked.append(background)
            if not signed:
                raise Refused('signed_out')
            return KEY, 'client'
        own = types.SimpleNamespace(access=access, Refused=Refused)
        with mock.patch.dict(sys.modules, {'machine.credentials.own_chatgpt': own}), \
                mock.patch.dict(check.PROVIDERS, {'openai': ('responses', fake.route.base_url, ())}), contextlib.redirect_stdout(out):
            code = check.main(['chatgpt', '--config', str(folder / 'config.json'), '--engine', self.program])
        self.assertNotIn(KEY, out.getvalue())
        return code, out.getvalue(), fake.asked, asked

    def test_the_owners_chatgpt_plan(self):
        code, said, sent, asked = self.plan(BOTH, ANSWER, PAGE)
        self.assertEqual((code, asked), (0, [False]))  # a call they asked for, not work it does by itself
        self.assertIn('gpt-6.2-sol, thinking low', said)
        for line in ("'chatgpt': '", "'chatgpt search': '"):
            self.assertIn(line, said)
        self.assertEqual(len(sent), 3)
        self.assertIn('web_search', [t['type'] for t in sent.pop()['tools']])
        for body in sent:
            self.assertEqual((body['model'], body['reasoning'], body['store']), ('gpt-6.2-sol', {'effort': 'low'}, False))
            self.assertNotIn('max_output_tokens', body)  # the plan refuses it
            self.assertEqual([t['type'] for t in body['tools']], ['namespace'])

    def test_no_chatgpt_sign_in_or_another_main_model(self):
        for more in ({'signed': False}, {'main': 'anthropic/claude-x'}):
            code, said, sent, _ = self.plan(**more)
            self.assertEqual((code, sent), (1, []))
            self.assertIn('no ChatGPT sign-in', said)

    def test_a_plan_that_answers_wrong_gets_no_line(self):
        code, said, _, _ = self.plan([call(1, 'mail')], [call(2, 'events')], ANSWER, PAGE)
        self.assertEqual(code, 1)
        self.assertNotIn("'chatgpt': '", said)


if __name__ == '__main__':
    unittest.main()
