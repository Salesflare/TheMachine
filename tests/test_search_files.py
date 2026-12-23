"""Search by meaning without a server to set up (`meaning_search`, off): its program and model come in only with the flag, only
the ones the release names, in pieces that stop for other work, never onto a short disk; and the fill makes way for a review, a
Do it and a Graph build, with the last year first."""
import datetime as dt
import functools
import gzip
import hashlib
import io
import json
import os
import subprocess
import sys
import tempfile
import threading
import types
import unittest
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
import served
import timeutil
from machine.app import history, search_files
from machine.engine import release
from machine.search import local
from scripts import engine_pin

MODEL = os.urandom(search_files.PIECE * 3 + 5)
# Stands in for the program: `convert` turns the file around, else it says it is ready
PROGRAM = f'#!{sys.executable}\nimport sys\nif sys.argv[1:2] == ["convert"]: open(sys.argv[3], "wb").write(open(sys.argv[2], "rb").read()[::-1]); sys.exit()\nprint(\'{{"type": "ready", "protocol": 1}}\', flush=True)\nsys.stdin.read()\n'.encode()
ON = {'meaning_search': True}


def summed(content):
    return hashlib.sha256(content).hexdigest()


@unittest.skipIf(os.name == 'nt', 'on Windows The Machine runs in WSL')
class Files(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.config = {**ON, 'database': str(self.home / 'data' / 'events.sqlite')}
        self.asked = []
        self.pin()
        for patched in (patch.object(local, 'PIN', self.home / 'pin.json'), patch.object(release, 'computer', return_value='linux_amd64'),
                        patch.object(release, 'install', functools.partial(release.install, fetch=lambda url: gzip.compress(PROGRAM)))):
            patched.start(); self.addCleanup(patched.stop)

    def pin(self, model=MODEL, **more):
        named = model if isinstance(model, dict) else {'name': 'm-4bit', 'url': 'https://models.invalid/m', 'sha256': summed(model), 'bytes': len(model), 'converted': {'sha256': summed(model[::-1]), 'bytes': len(model)}, 'notice': 'Its terms'}
        (self.home / 'pin.json').write_text(json.dumps({'repository': 'r', 'tag': 'search-one', 'source': 's', 'sha256': {'linux_amd64': summed(PROGRAM)}, 'model': named} | more))

    def fetch(self, sent=MODEL, whole=False):
        def answer(url, start):
            self.asked.append(start)
            return (0, io.BytesIO(sent)) if whole else (start, io.BytesIO(sent[start:]))
        return answer

    def ready(self, hold=lambda: None, **more):
        return search_files.ready(self.config, hold, self.fetch(**more))

    def kept(self):
        folder = local.folder(self.config)
        return sorted(f.stem.split('-')[0] + f.suffix for f in folder.iterdir()) if folder.exists() else []

    def test_off_or_nothing_named_does_nothing(self):
        self.assertIsNone(local.settings({**self.config, 'meaning_search': False}))
        (self.home / 'pin.json').write_text('{"tag": "", "sha256": {}}')  # as it is until the first build is published
        self.assertFalse(self.ready())
        self.pin(sha256={})  # no program for this computer
        self.assertFalse(self.ready())
        self.assertEqual((self.kept(), self.asked), ([], []))

    def test_both_come_in_and_are_used(self):
        self.assertIsNone(local.settings(self.config))
        self.assertTrue(self.ready())
        found = local.settings(self.config)
        self.assertEqual((found['model'], found['dims']), ('m-4bit', 256))
        self.assertEqual(self.kept(), ['Gemma.txt', 'NOTICE.txt', 'checked.json', 'model', 'the'])  # what came in is gone
        self.assertEqual((Path(found['file']).with_name('NOTICE.txt')).read_text(), 'Its terms\n')
        self.assertIn('Gemma Terms of Use', (Path(found['file']).with_name('Gemma-Terms.txt')).read_text())
        self.assertEqual((Path(found['file']).read_bytes() == MODEL[::-1], Path(found['program']).read_bytes() == PROGRAM), (True, True))
        self.assertTrue(self.ready())
        self.assertEqual(self.asked, [0])
        self.assertIsNone(local.settings({**self.config, 'meaning_search': False}))

    def test_it_stops_for_other_work_and_goes_on_where_it_was(self):
        needed = iter([None, None, 'run'])
        self.assertFalse(self.ready(lambda: next(needed)))
        self.assertIsNone(local.settings(self.config))
        self.assertFalse(self.ready(lambda: 'review'))  # nothing is asked while it is needed
        self.assertTrue(self.ready())
        self.assertEqual(self.asked, [0, 2 * search_files.PIECE])

    def test_a_server_that_starts_over_and_one_that_stops_short(self):
        with self.assertRaises(OSError):
            self.ready(sent=MODEL[:1000])
        self.assertTrue(self.ready(whole=True))
        self.assertEqual(self.asked, [0, 1000])

    def test_another_file_or_a_longer_one_is_never_used(self):
        for sent in (bytes(len(MODEL)), MODEL + b'more'):
            with self.assertRaises(RuntimeError):
                self.ready(sent=sent)
            self.assertIsNone(local.settings(self.config))
            self.assertEqual(self.kept(), ['the'])

    def test_a_model_that_converts_into_something_else_is_never_used(self):
        named = json.loads((self.home / 'pin.json').read_text())['model']
        self.pin(model={**named, 'converted': {'sha256': 'x', 'bytes': 1}})
        with self.assertRaisesRegex(RuntimeError, 'made ready'):
            self.ready()
        self.assertEqual((self.kept(), local.settings(self.config)), (['the'], None))

    def test_a_short_disk_is_told_in_plain_words(self):
        with patch.object(search_files.shutil, 'disk_usage', return_value=types.SimpleNamespace(free=10 ** 9)), self.assertRaisesRegex(search_files.Short, 'there is 1.0 GB'):
            self.ready()
        self.assertEqual(self.asked, [])

    def test_an_update_uses_its_own_files_and_going_back_needs_no_download(self):
        self.assertTrue(self.ready())
        first = (self.home / 'pin.json').read_text()
        other = MODEL[1:]
        self.pin(other)
        self.assertIsNone(local.settings(self.config))
        self.assertTrue(self.ready(sent=other))
        self.assertEqual(Path(local.settings(self.config)['file']).read_bytes(), other[::-1])
        (self.home / 'pin.json').write_text(first)
        self.assertEqual(Path(local.settings(self.config)['file']).read_bytes(), MODEL[::-1])
        self.assertEqual(len(self.asked), 2)


class Pins(unittest.TestCase):
    def test_a_release_with_another_search_program_is_not_cut(self):
        found = {'tag': 'search-x', 'source': 's', 'sha256': dict.fromkeys(release.TARGETS, 'x')}
        self.assertIn('search-core/ changed', engine_pin.check(found, 'another', release.SEARCH))
        self.assertEqual(engine_pin.check(found, 's', release.SEARCH), '')

    def test_a_build_that_says_the_processor_is_not_one_for_it_did_start(self):
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / 'program'
            for said, wrong, installable in (('{"type": "ready", "protocol": 1}', False, True), ('{"type": "unfit", "reason": "avx2"}', False, False), ('nothing', True, False), ('[]', True, False)):
                file.write_text(f'#!/bin/sh\necho \'{said}\'\n')
                file.chmod(0o700)
                self.assertEqual((engine_pin.main(['--search', 'try', str(file)]), release.starts(file)), (wrong, installable), said)
            file.write_text('#!/bin/sh\necho \'{"type": "unfit"}\'\n')
            self.assertTrue(engine_pin.main(['try', str(file)]))  # the engine fits every processor it is built for

    def test_the_model_named_says_what_its_terms_ask(self):
        model = json.loads((Path(__file__).resolve().parent.parent / 'pins/search-pin.json').read_text())['model']
        self.assertIn('Gemma is provided under and subject to the Gemma Terms of Use found at gemma.ai/resources/terms', model['notice'])
        self.assertIn('changed', model['notice'])
        self.assertRegex(model['url'], r'^https://huggingface\.co/ggml-org/[^/]+/resolve/[0-9a-f]{40}/')  # one version, never the newest
        self.assertTrue(all(len(sums['sha256']) == 64 and sums['bytes'] for sums in (model, model['converted'])))

    def test_pinning_the_program_keeps_the_model(self):
        with tempfile.TemporaryDirectory() as folder:
            file, pin = Path(folder) / 'program', Path(folder) / 'pin.json'
            file.write_bytes(PROGRAM)
            pin.write_text(json.dumps({'tag': '', 'model': {'name': 'm'}}))
            for key in release.TARGETS:
                self.assertEqual(engine_pin.pack(file, key, folder, release.SEARCH).name, f'the-machine-search-{key}.gz')
            engine_pin.write('search-x', folder, pin, release.SEARCH)
            self.assertEqual((release.pin(pin)['tag'], release.pin(pin)['model']), ('search-x', {'name': 'm'}))


class MakesWay(unittest.TestCase):
    OWN = {'program': 'p', 'file': 'f', 'model': 'm', 'dims': 2}

    def setUp(self):
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.app = machine_main.App.__new__(machine_main.App)
        self.app.config, self.app.store, self.app.stop = {'accounts': [], 'database': str(self.store.path), **ON}, self.store, threading.Event()
        memory = patch.object(history, 'free_memory', return_value=True)
        self.memory = memory.start(); self.addCleanup(memory.stop)

    def passes(self, settings):
        with patch.object(history.embeddings, 'embed_pending', return_value=0) as asked, patch.object(self.app, 'warm_search_step'), \
                patch.object(self.store, 'embed_new_facts', return_value=0), patch.object(self.app, 'passage_step', return_value=300), \
                patch.object(self.app, 'history_embed_step', return_value=300):
            self.app.embed_pass(settings)
        return asked.called

    def test_for_a_review_a_do_it_a_graph_build_and_short_memory(self):
        self.assertTrue(self.passes(self.OWN))
        self.app.graph_builds = {1}
        self.assertEqual((self.app.computer_needed(), self.passes(self.OWN)), ('graph', False))
        self.assertTrue(self.passes({**self.OWN, 'program': None, 'url': 'http://127.0.0.1:9'}))  # a server's own turns stay as they were
        self.app.graph_builds = set()
        with patch.object(history.check_now, 'reviewing', return_value=True):
            self.assertEqual((self.app.computer_needed(), self.passes(self.OWN)), ('review', False))
        self.memory.return_value = False
        self.assertEqual((self.app.computer_needed(), self.passes(self.OWN)), ('memory', False))

    def test_a_graph_build_is_known_while_it_runs_and_after_it_failed(self):
        def build(*_):
            self.assertEqual(self.app.computer_needed(), 'graph')
            raise ValueError
        with patch.object(self.app, '_graph_build', build), self.assertRaises(ValueError):
            self.app.graph_build()
        self.assertIsNone(self.app.computer_needed())

    def test_the_last_year_comes_with_hardly_a_rest(self):
        for days, gap in ((30, history.OWN_GAP_SECONDS), (700, history.EMBED_GAP_SECONDS)):
            at = (dt.datetime.fromisoformat(timeutil.now()) - dt.timedelta(days=days)).isoformat()
            self.store.commit_page('work', None, [{'account_id': 'work', 'source_id': str(days), 'kind': 'gmail.message', 'occurred_at': at, 'title': 't', 'body': 'b',
                                                   'metadata': {'from': 'Ann <ann@example.com>'}, 'deleted': False}], record_sync=False, history=True)
            with patch.object(self.app, 'history_hold', return_value=None), patch.object(history.embeddings, 'embed_pending', return_value=4):
                self.assertEqual(self.app.history_embed_step(self.OWN), gap)
            with self.store.connect() as db:
                db.execute('DELETE FROM events')

    def test_without_the_flag_nothing_is_fetched_or_loaded(self):
        for config in ({}, {**ON, 'embeddings': {}}, {**ON, 'embeddings': {'enabled': False}}, {**ON, 'embeddings': {'url': 'http://127.0.0.1:9'}}):
            self.app.config = {'accounts': [], 'database': str(self.store.path), **config}
            self.assertIsNone(self.app.search_files_step(), config)
        said = subprocess.run([sys.executable, '-W', 'ignore', '-c', "import sys, assistant; print('machine.app.search_files' in sys.modules)"],
                              cwd=Path(__file__).resolve().parent.parent, capture_output=True, text=True, check=True).stdout
        self.assertEqual(said.strip(), 'False')

    def test_the_worker_starts_before_the_files_are_in(self):
        """Through the real start: the files come from the worker itself, so one that waits for them would never fetch any."""
        for config, starts in ((ON, True), ({}, False), ({**ON, 'embeddings': {'enabled': False}}, False), ({'embeddings': {'url': 'http://127.0.0.1:9'}}, True)):
            with self.subTest(config):
                self.start_once(config, starts)

    def start_once(self, config, starts):
        case = unittest.TestCase()
        temp = tempfile.TemporaryDirectory(); case.addCleanup(temp.cleanup)
        (Path(temp.name) / 'token').write_text('t' * 40)
        case.app = machine_main.App({'accounts': [], 'database': str(Path(temp.name) / 'events.sqlite'), 'port': 0,
                                     'credentials': {'api-token': str(Path(temp.name) / 'token')}, **config})
        began = threading.Event()
        try:
            served.serve(case, patches=[patch.object(machine_main.App, 'embedding_worker', lambda app: began.set())])
            self.assertEqual(began.wait(5 if starts else 0.5), starts)
        finally:
            case.doCleanups()

    def test_a_refused_file_waits_a_day_and_is_told_once(self):
        with patch.object(search_files, 'ready', side_effect=RuntimeError('not the one')) as asked, self.assertLogs('personal-assistant', 'INFO') as said:
            for _ in range(2):  # the whole pass, with nothing to make vectors with yet
                self.assertEqual(self.app.embed_pass(None), history.WAIT_SECONDS)
        self.assertEqual((asked.call_count, len(said.output)), (1, 1))


if __name__ == '__main__':
    unittest.main()
