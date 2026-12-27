"""What the one-shot turns that go straight to a provider share (machine/models/direct.py)."""
import http.client
import io
import json
import re
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from machine.help import chat as help_chat  # noqa: E402
from machine.models import direct as model_direct  # noqa: E402

DELTA = {'type': 'response.output_text.delta', 'delta': 'Half'}


def read(*events, **kwargs):
    stream = io.BytesIO(b''.join(b'data: ' + json.dumps(e).encode() + b'\n\n' for e in events))
    return model_direct.finish(kwargs.pop('stream', stream), time.monotonic() + 5, ('openai', 'gpt-fake'), **kwargs)


class Answers(unittest.TestCase):
    def test_part_of_an_answer_is_never_an_answer(self):
        for end in ([], [{'type': 'response.incomplete'}], [{'type': 'response.failed'}], [{'type': 'error'}]):
            with self.assertRaises(help_chat.Unavailable):
                read(DELTA, *end)
        for kind in ('response.incomplete', 'response.failed', 'error'):  # nothing of it came: another way may take the turn
            with self.assertRaisesRegex(model_direct.Down, 'refused_'):
                read({'type': kind})

        class Broken(io.BytesIO):
            def __iter__(self):
                yield b'data: ' + json.dumps(DELTA).encode() + b'\n'
                raise http.client.IncompleteRead(b'', 10)
        with self.assertRaises(help_chat.Unavailable):
            read(stream=Broken())
        self.assertEqual(read({**DELTA, 'delta': 'Whole'}, {'type': 'response.done', 'response': {}}), 'Whole')

    def test_what_the_turn_used(self):
        used = []
        usage = {'input_tokens': 9500, 'input_tokens_details': {'cached_tokens': 8000}, 'output_tokens': 120}
        read(DELTA, {'type': 'response.completed', 'response': {'usage': usage}}, usage=used)
        read(DELTA, {'type': 'response.completed', 'response': {}}, usage=used)  # says nothing: nothing added
        self.assertEqual(used, [{'provider': 'openai', 'model': 'gpt-fake', 'input': 1500, 'cached': 8000, 'output': 120}])

    def test_one_cache_key_per_purpose_on_this_machine(self):
        key = model_direct.cache_key('a-machine', 'batch_review', 'openai/gpt-fake')
        self.assertRegex(key, r'^the-machine-[0-9a-f]{32}$')
        self.assertEqual(model_direct.cache_key('a-machine', 'batch_review', 'openai/gpt-fake'), key)
        for other in (('another', 'batch_review', 'openai/gpt-fake'), ('a-machine', 'first_pass', 'openai/gpt-fake'),
                      ('a-machine', None, 'openai/gpt-fake'), ('a-machine', 'batch_review', 'openai/gpt-other')):
            self.assertNotEqual(model_direct.cache_key(*other), key)


class Settings(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / 'openclaw.json'
        self.config = {'openclaw_config': str(self.path)}

    def level(self, asked=None, **found):
        self.path.write_text(json.dumps({'agents': found}))
        return model_direct.level(self.config, 'openai/gpt-fake', asked)

    def test_the_level_openclaw_would_use(self):
        self.assertEqual(self.level(), 'medium')
        self.assertEqual(self.level(defaults={'thinkingDefault': 'high'}), 'high')
        self.assertEqual(self.level('low', defaults={'thinkingDefault': 'high'}), 'low')  # the turn's own first
        self.assertEqual(self.level(defaults={'thinkingDefault': 'high', 'models': {'openai/gpt-fake': {'params': {'thinking': False}}}}), 'off')
        self.assertEqual(self.level(defaults={'thinkingDefault': 'low'}, list=[{'id': 'main', 'thinkingDefault': 'xhigh'}]), 'xhigh')
        self.assertEqual(self.level('ultrathink'), 'high')

    def test_an_openai_key_is_not_the_chatgpt_sign_in(self):
        for found, key in (({}, False), ({'agents': {'defaults': {'models': {'openai/gpt-fake': {'authRequirement': 'api-key'}}}}}, True),
                           ({'models': {'providers': {'openai': {'api': 'openai-responses'}}}}, True),
                           ({'models': {'providers': {'openai': {'baseUrl': 'https://api.openai.com/v1'}}}}, True)):
            self.path.write_text(json.dumps(found))
            self.assertEqual(model_direct.api_key_route(self.config, ('openai', 'gpt-fake')), key)


class OurOwnName(unittest.TestCase):
    def test_no_call_of_ours_says_it_is_another_app(self):
        """Our calls carry The Machine's name. A call on OpenClaw's sign-in is OpenClaw's to make, in its own process."""
        other = re.compile(r"""originator['"]?\s*[:,]\s*['"](openclaw|codex)|user-agent['"]?\s*[:,]\s*f?['"](openclaw|codex)|running inside OpenClaw""", re.I)
        files = subprocess.run(['git', 'ls-files', '*.py', '*.mjs', '*.ts', '*.rs'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
        said = [name for name in files if not name.startswith(('tests/', 'evals/')) and other.search((ROOT / name).read_text(encoding='utf-8', errors='replace'))]
        self.assertGreater(len(files), 100)
        self.assertEqual(said, [])


if __name__ == '__main__':
    unittest.main()
