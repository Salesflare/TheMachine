"""web_search in our own engine: for the runs that have it in OpenClaw today and no others, by a provider the owner set up
or the model's own, each a request with nothing in it but the words of the search."""
import contextlib
import dataclasses
import json
import os
import sqlite3
import sys
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine.engine import host, route, tools  # noqa: E402
from machine.engine.route import Route  # noqa: E402
from machine.engine.tools import owner_settings, search  # noqa: E402
import engine_program  # noqa: E402
from test_engine_gate import Case, run_of  # noqa: E402
from test_own_loop import FakeModel, says  # noqa: E402

OPENAI = Route('https://api.openai.com/v1', 'k', 'gpt-6', 'openai')
CHATGPT = Route('https://api.openai.com/v1', 'k', 'gpt-6', 'openai', api='chatgpt')
AZURE = Route('https://made-up.openai.azure.com/openai/v1', 'k', 'gpt-6', 'openai')
MISTRAL = Route('https://api.mistral.ai/v1', 'k', 'large', 'mistral', api='mistral')
ANTHROPIC = Route('https://api.anthropic.com/v1', 'k', 'claude', 'anthropic', api='messages')
ON = {'tools': {'web': {'search': {'openaiCodex': {'enabled': True}}}}}
FOUND = json.dumps({'results': [{'title': 'Chairs', 'url': 'https://chairs.example/a?utm_source=x&id=4', 'text': 'Fourteen chairs cost 900 euros.', 'published': '2026-12-01'}]})


class Engine:
    def __init__(self, *lines):
        self.lines, self.started, self.sent = lines, [], []

    def start(self, run, told, hear):
        self.started.append(told)
        for line in self.lines:
            hear(line)

    def send(self, value):
        self.sent.append(value)


class Search(Case):
    def setUp(self):
        super().setUp()
        for name in search.KEYS:
            os.environ.pop(name, None)
        search._found.clear()
        checked = mock.patch.dict(route.CHECKED, {'openai search': 'a test', 'anthropic search': 'a test'})
        checked.start()
        self.addCleanup(checked.stop)
        self.folder = Path(self.home, '.openclaw')
        self.folder.mkdir()
        self.rows = Path(self.home, 'runs.sqlite')
        with self.connect() as db:
            db.execute('CREATE TABLE runtime_calls(run_id,at,provider,model,effort,error,input,cached,output,first_ms,whole_ms)')

    @contextlib.contextmanager
    def connect(self):
        with contextlib.closing(sqlite3.connect(self.rows)) as db, db:
            yield db

    def settings(self, found, env=''):
        (self.folder / 'openclaw.json').write_text(json.dumps(found))
        (self.folder / '.env').write_text(env)

    def test_who_searches(self):
        brave = {'tools': {'web': {'search': {'provider': 'brave'}}}}
        key = {'plugins': {'entries': {'brave': {'config': {'webSearch': {'apiKey': 'x'}}}}}}
        for found, env, way, by in (
                ({}, '', None, ''), ({}, '', OPENAI, 'model'), ({}, '', AZURE, ''), ({}, '', CHATGPT, ''), ({}, '', ANTHROPIC, ''), ({}, '', MISTRAL, ''),
                (ON, '', CHATGPT, 'model'), (ON, '', AZURE, ''),
                (brave, '', OPENAI, 'provider'), (brave, '', CHATGPT, 'both'), (brave, '', MISTRAL, 'provider'), (key, '', AZURE, 'provider'), (key, '', OPENAI, 'model'),
                ({}, 'TAVILY_API_KEY=x', MISTRAL, 'provider'), ({'env': {'EXA_API_KEY': 'x'}}, '', CHATGPT, 'both'),
                ({'tools': {'web': {'search': {'enabled': False, 'provider': 'brave'}}}}, 'BRAVE_API_KEY=x', OPENAI, '')):
            self.settings(found, env)
            said = owner_settings.of({}, way)
            self.assertEqual(said.search, by, (found, env, way))
            self.assertEqual(said.off('web_search'), not by)
        self.settings({})
        with mock.patch.dict(route.CHECKED):
            del route.CHECKED['openai search']
            self.assertEqual(owner_settings.of({}, OPENAI).keeps(['web_search', 'read']), ["this provider's own search is not checked here"])
        self.settings({'tools': {'web': {'search': {'openaiCodex': {'enabled': True, 'allowedDomains': ['a.example']}}}}})
        self.assertTrue(owner_settings.of({}, CHATGPT).keeps(['web_search']))

    def test_one_setting_widens_it(self):
        self.settings({})
        for way, by in ((OPENAI, 'model'), (ANTHROPIC, 'model'), (AZURE, 'model'), (MISTRAL, ''), (None, '')):
            self.assertEqual(owner_settings.of({search.EVERYWHERE: True}, way).search, by)
        self.settings({'tools': {'web': {'search': {'enabled': False}}}})
        self.assertEqual(owner_settings.of({search.EVERYWHERE: True}, CHATGPT).search, '')

    def ask(self, engine, run=None, query='chairs price'):
        run = run or run_of(tools=('web_search',), way=OPENAI, asked=[], connect=self.connect)
        with mock.patch.object(host, 'of', lambda config: engine):
            return tools.call(run, 'c', 'web_search', json.dumps({'query': query}))

    def test_the_models_own(self):
        self.settings({})
        engine = Engine({'type': 'asked', 'usage': {'input': 9}}, {'type': 'done', 'status': 'ok', 'text': FOUND})
        said = self.ask(engine, run_of(tools=('web_search',), way=OPENAI, asked=[], connect=self.connect, told=('The card says walnut',)))
        self.assertEqual(said, '1. Chairs (2026-12-01)\nhttps://chairs.example/a?id=4\nFourteen chairs cost 900 euros.')
        told = engine.started[0]
        self.assertEqual((told['search'], told['tools'], told['items']), (True, [], []))
        self.assertIn('chairs price', told['message'])
        self.assertNotIn('walnut', json.dumps(told))
        self.assertEqual(self.ask(engine), said)  # kept
        self.assertEqual(len(engine.started), 1)
        self.assertIn('Nothing found', self.ask(Engine({'type': 'done', 'status': 'ok', 'text': '{"results": []}'}), query='b'))
        self.assertIn('could not be read', self.ask(Engine({'type': 'done', 'status': 'ok', 'text': 'I think so'}), query='c'))
        self.assertIn('usage_limited', self.ask(Engine({'type': 'done', 'status': 'error', 'error': 'usage_limited'}), query='d'))
        self.assertIn('Give query', self.ask(engine, query=' '))
        self.assertIn('too long', self.ask(engine, query='x' * 500))

    def test_it_thinks_little_however_much_the_run_does(self):
        self.settings({})
        for n, (way, effort, sent) in enumerate(((OPENAI, 'high', 'low'), (CHATGPT, 'medium', 'low'), (OPENAI, 'none', 'none'), (OPENAI, None, None), (ANTHROPIC, 'high', 'high'))):
            engine = Engine({'type': 'done', 'status': 'ok', 'text': FOUND})
            self.ask(engine, run_of(tools=('web_search',), way=dataclasses.replace(way, effort=effort), asked=[], connect=self.connect, switched=SimpleNamespace(search='model', off=lambda name: False)), query=f'chairs {n}')
            self.assertEqual(engine.started[0]['route']['effort'], sent, (way.api, effort))

    def test_through_the_real_engine(self):
        program = engine_program.built()
        if not program:
            self.skipTest('no Rust here')
        engine = host.Host([program])
        self.addCleanup(engine.close)
        fake = FakeModel([{'type': 'web_search_call', 'id': 'ws_1', 'status': 'completed', 'action': {'type': 'search'}}, says(FOUND)], 429)
        self.addCleanup(fake.close)
        way = Route(fake.route.base_url, 'k', 'gpt-6', 'openai')
        run = run_of(tools=('web_search',), way=way, asked=[], connect=self.connect, switched=SimpleNamespace(search='model', off=lambda name: False))
        there = mock.patch.object(Route, 'searches', lambda way: True)  # at the made-up address
        there.start()
        self.addCleanup(there.stop)
        self.assertIn('Fourteen chairs cost 900 euros.', self.ask(engine, run))
        self.assertEqual(fake.asked[0]['tools'], [{'type': 'web_search'}])
        self.assertIn('did not work', self.ask(engine, run, 'other words'))
        self.assertEqual(len(fake.asked), 2)
        self.assertEqual([a.get('error') for a in run.asked], [None, 'rate_limited'])
        with self.connect() as db:
            self.assertEqual(db.execute('SELECT run_id,model,input,output,error FROM runtime_calls').fetchall(),
                             [(run.job, 'gpt-6', 100, 5, None), (run.job, 'gpt-6', None, None, 'rate_limited')])
            db.execute('DROP TABLE runtime_calls')
        fake.script.append([says(FOUND)])
        self.assertIn('Fourteen', self.ask(engine, run, 'not counted'))

    def test_a_stop_ends_it(self):
        self.settings({})
        run, engine = run_of(tools=('web_search',), way=OPENAI, asked=[], connect=self.connect), Engine()
        engine.start = lambda *_: setattr(run, 'stopped', True)
        began = time.monotonic()
        self.ask(engine, run)
        self.assertEqual(engine.sent[0]['type'], 'stop')
        self.assertLess(time.monotonic() - began, 3)

    def provider(self, body, seconds=0):
        self.settings({'tools': {'web': {'search': {'provider': 'brave'}}}})
        command = Path(self.home, 'openclaw')
        command.write_text(f'#!{sys.executable}\nimport json, subprocess, sys, time\nopen({str(Path(self.home, "asked"))!r}, "w").write(json.dumps(sys.argv[1:]))\n'
                           + (f'subprocess.run(["sleep", "{seconds}"])\n' if seconds else '') + f'print({json.dumps(body)!r})\n')
        command.chmod(0o755)
        search._found.clear()
        return run_of(tools=('web_search',), way=MISTRAL, config={'openclaw': str(command)})

    def test_a_provider_the_owner_set_up(self):
        wrapped = '<<<EXTERNAL_UNTRUSTED_CONTENT id="1">>>\nSource: Web Search\n---\nWalnut chairs<<<END_EXTERNAL_UNTRUSTED_CONTENT id="1">>>'
        rows = [{'title': wrapped, 'url': 'https://a.example/x', 'snippet': 'Fourteen\nleft', 'published': '2026-11-02T10:00:00Z'}, {'title': 'no', 'url': 'file:///etc'}]
        said = self.ask(None, self.provider({'ok': True, 'outputs': [{'result': {'results': rows}}]}), '--limit chairs')
        self.assertEqual(said, '1. Walnut chairs (2026-11-02)\nhttps://a.example/x\nFourteen left')
        self.assertEqual(json.loads(Path(self.home, 'asked').read_text())[-1], '--query=--limit chairs')
        answer = {'content': 'They cost 900.', 'citations': [{'url': 'https://a.example/x'}, {'url': 'javascript:1'}]}
        self.assertEqual(self.ask(None, self.provider({'ok': True, 'outputs': [{'result': answer}]})), 'They cost 900.\n- https://a.example/x')
        self.assertIn('did not work', self.ask(None, self.provider({'ok': False})))
        self.assertIn('did not work', self.ask(None, self.provider([])))

    def test_the_models_own_goes_first_and_the_provider_when_it_fails(self):
        run = self.provider({'ok': True, 'outputs': [{'result': {'content': 'From the provider.'}}]})
        run = run_of(tools=('web_search',), way=CHATGPT, asked=[], connect=self.connect, config=run.config)
        with mock.patch.object(search, '_model', return_value='From the model.'):
            self.assertEqual(self.ask(None, run), 'From the model.')
        self.assertFalse(Path(self.home, 'asked').exists())
        search._found.clear()
        with mock.patch.object(search, '_model', side_effect=ValueError('no')):
            self.assertEqual(self.ask(None, run), 'From the provider.')

    def test_a_provider_that_hangs_is_ended_with_what_it_started(self):
        seconds = f'37.{os.getpid()}'  # its own number: CI's slots see each other's processes
        run, began = self.provider({}, seconds), time.monotonic()
        with mock.patch.object(search, 'SECONDS', 1):
            self.assertIn('no answer in 1 seconds', self.ask(None, run))
        self.assertLess(time.monotonic() - began, 10)
        self.assertFalse([p for p in Path('/proc').glob('[0-9]*/cmdline') if _reads(p) == f'sleep\0{seconds}\0'.encode()])

    def test_a_run_without_it(self):
        self.settings({})
        run = run_of(tools=('web_search', 'web_fetch'), way=AZURE)
        self.assertIn('You have: web_fetch.', self.ask(Engine(), run))
        self.assertEqual([t['name'] for t in tools.tools_for(run.kind, run.switched)], ['web_fetch'])

    def test_a_refused_address_names_a_way_the_run_has(self):
        self.settings({})
        for way, words in ((OPENAI, 'with web_search'), (AZURE, 'in the browser')):
            run = run_of('routine', tools=('web_search', 'web_fetch'), way=way)
            self.assertIn(words, tools.call(run, 'c', 'web_fetch', '{"url": "https://a.example/?q=secret"}'))


def _reads(path):
    try:
        return path.read_bytes()
    except OSError:
        return b''


if __name__ == '__main__':
    unittest.main()
