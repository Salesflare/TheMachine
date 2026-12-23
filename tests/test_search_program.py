"""The search program (search-core/) is built, pinned and put in place the way our engine is, and the two never get in each
other's way: each has its own pin, folder and name."""
import gzip
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from machine.engine import release  # noqa: E402
from scripts import engine_pin  # noqa: E402

PROGRAM = b'#!/bin/sh\necho \'{"type": "ready", "protocol": 1}\'\n'


class SearchProgram(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)

    def test_a_release_with_another_search_program_is_not_cut(self):
        found = {'tag': 'search-x', 'source': 's', 'sha256': dict.fromkeys(release.TARGETS, 'x')}
        self.assertIn('search-core/ changed', engine_pin.check(found, 'another', release.SEARCH))
        self.assertEqual(engine_pin.check(found, 's', release.SEARCH), '')
        self.assertEqual(engine_pin.check({'tag': ''}, what=release.SEARCH), '')  # nothing shipped yet

    def test_a_build_that_says_the_processor_is_not_one_for_it_did_start(self):
        file = self.home / 'program'
        for said, wrong, installable in (('{"type": "ready", "protocol": 1}', False, True), ('{"type": "unfit", "reason": "avx2"}', False, False), ('nothing', True, False), ('[]', True, False)):
            file.write_text(f'#!/bin/sh\necho \'{said}\'\n')
            file.chmod(0o700)
            self.assertEqual((engine_pin.main(['--search', 'try', str(file)]), release.starts(file)), (wrong, installable), said)
        file.write_text('#!/bin/sh\necho \'{"type": "unfit"}\'\n')
        self.assertTrue(engine_pin.main(['try', str(file)]))  # the engine fits every processor it is built for

    def test_the_model_named_says_what_its_terms_ask(self):
        model = release.pin(release.SEARCH.pin)['model']
        self.assertIn('Gemma is provided under and subject to the Gemma Terms of Use found at gemma.ai/resources/terms', model['notice'])
        self.assertIn('changed', model['notice'])
        self.assertRegex(model['url'], r'^https://huggingface\.co/ggml-org/[^/]+/resolve/[0-9a-f]{40}/')  # one version, never the newest
        self.assertTrue(all(len(sums['sha256']) == 64 and sums['bytes'] for sums in (model, model['converted'])))

    def test_pinning_the_program_keeps_the_model(self):
        file, pin = self.home / 'program', self.home / 'pin.json'
        file.write_bytes(PROGRAM)
        pin.write_text(json.dumps({'tag': '', 'model': {'name': 'm'}}))
        for key in release.TARGETS:
            self.assertEqual(engine_pin.pack(file, key, self.home, release.SEARCH).name, f'the-machine-search-{key}.gz')
        engine_pin.write('search-x', self.home, pin, release.SEARCH)
        found = release.pin(pin)
        self.assertEqual((found['tag'], found['model'], found['source']), ('search-x', {'name': 'm'}, release.source(what=release.SEARCH)))
        self.assertNotEqual(found['source'], release.source())

    def test_it_comes_from_its_own_release_and_leaves_the_engine_alone(self):
        asked, digest = [], hashlib.sha256(PROGRAM).hexdigest()
        data = {'repository': 'a/b', 'tag': 'search-x', 'sha256': {'linux_arm64': digest}}
        old = [self.home / f'the-machine-{name}' for name in ('engine-1', 'engine-2', 'engine-3')]
        for file in old:
            file.write_text('x')
        put = release.install(self.home, data, 'linux_arm64', lambda url: asked.append(url) or gzip.compress(PROGRAM), what=release.SEARCH)
        self.assertEqual(asked, ['https://github.com/a/b/releases/download/search-x/the-machine-search-linux_arm64.gz'])
        self.assertEqual(put, self.home / f'the-machine-search-{digest[:16]}')
        self.assertTrue(all(file.exists() for file in old))


if __name__ == '__main__':
    unittest.main()
