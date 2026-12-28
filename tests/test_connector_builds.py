"""A new connector written by our own engine (kind 'connector'): machine/sources/connector_builds.py, machine/engine/tools/connector_files.py and
machine/app/connector_builds.py, with the real engine against a scripted model and a small made-up app to copy. Nothing reaches the running app before
every check passed."""
import io
import json
import os
import subprocess
import sys
import threading
import time
import types
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import test_own_loop  # noqa: E402
from machine import actions, main  # noqa: E402
from machine.engine import runner as main_runner  # noqa: E402
from machine.engine.tools import connector_files, policy  # noqa: E402
from machine.sources import connector_builds as builds  # noqa: E402
from test_own_loop import FakeModel, says  # noqa: E402

GOOD = 'SETUP = {"label": "Birdbox"}\n'
TEST = 'import unittest\nfrom connectors import birdbox\nclass T(unittest.TestCase):\n    def test_it(self):\n        self.assertEqual(birdbox.SETUP["label"], "Birdbox")\n'
ASKED = {'request_id': 'r1', 'service': 'birdbox', 'name': 'Birdbox', 'details': 'my nests'}


def tool(n, name, **args):
    return {'type': 'function_call', 'id': f'fc_{n}', 'call_id': f'call_{n}', 'name': name, 'arguments': json.dumps(args), 'status': 'completed'}


def writes(n=1, code=GOOD):
    return [tool(n, 'code_write', path='connectors/birdbox.py', content=code), tool(n + 1, 'code_write', path='tests/test_connector_birdbox.py', content=TEST),
            tool(n + 2, 'code_write', path='docs/help/birdbox.md', content='Birdbox'), tool(n + 3, 'add_texts', texts=[{'text': 'Nests of {}', 'de': 'Nester von {}'}])]


END = tool(90, 'connector_result', summary='Reads your nests.')


class Builds(test_own_loop.Base):
    def setUp(self):
        super().setUp()
        self.live = self.folder / 'live'
        for path, text in {'connectors/__init__.py': '', 'connectors/rss.py': 'RSS = 1\n', 'tests/test_connectors.py': 'import unittest\nclass T(unittest.TestCase):\n    def test_a(self):\n        pass\n',
                           'i18n/en.json': '{\n "Add": "Add"\n}\n', 'i18n/de.json': '{\n "Add": "Neu"\n}\n', 'docs/help/rss.md': 'RSS',
                           'scripts/new_connector.py': (ROOT / 'scripts/new_connector.py').read_text()}.items():
            builds.save(self.live / path, None, text)
        builds.save(self.live / '.gitignore', None, '.env\n')
        for line in (['init', '-q'], ['add', '.']):
            subprocess.run(['git', *line], cwd=self.live, check=True)
        builds.save(self.live / '.env', None, 'KEY=made-up')
        for what in (mock.patch.dict(os.environ, {'XDG_CACHE_HOME': str(self.folder / 'cache')}), mock.patch.object(connector_files, 'groups', lambda service: [
                ('its own tests', ['-m', 'unittest', f'test_connector_{service}']), ('the checks every connector must pass', ['-m', 'unittest', 'test_connectors'])]),
                mock.patch.object(connector_files.commands, '_owner', lambda: None),  # held without systemd, whoever runs this
                mock.patch.object(builds, 'prepare', lambda job, really=builds.prepare: really(job, self.live)),
                mock.patch.object(builds, 'put_in_place', lambda job, really=builds.put_in_place: really(job, self.live))):
            what.start()
            self.addCleanup(what.stop)

    def machine(self, fake, **config):
        given = self.app(fake, **config).config
        path = self.folder / 'events.sqlite'
        app = self.made = object.__new__(main.App)
        app.store = main.Store(path)
        app.config = {**given, 'own_connector_writer': True, 'timezone': 'Europe/Brussels', 'openclaw_state': str(self.folder / 'none.sqlite'), 'database': str(path),
                      'engine': self.program, 'accounts': [], **config}
        app.store.accounts = []
        app.stop = threading.Event()
        self.addCleanup(self.stop, app)
        return app

    def stop(self, app):
        """As the app stops, and until its last run is over: every build here has the same job and shares the one engine, so one that went
        on after its test ended for the next test's too, with "connection_error" from a model that was gone."""
        app.stop.set()
        if not (loop := app.own_loop()):
            return
        loop.engine.close()
        until = time.monotonic() + 30
        while not all(run.closed for run in list(loop.runs.values())):
            self.assertLess(time.monotonic(), until, 'a run outlives its test')
            time.sleep(0.01)

    def ask(self, **more):
        return self.made.action('connector_build', {**ASKED, **more})

    def ended(self, said):
        for _ in range(1500):
            said = self.made.action('connector_build_state', {'job': said['job']}) if said['state'] == 'running' else said
            if said['state'] != 'running':
                return said
            time.sleep(0.03)
        self.fail(f'still {said}')

    def there(self):
        return sorted(str(p.relative_to(self.live)) for p in self.live.rglob('*birdbox*') if p.is_file())

    def back(self, body):
        return [i['output'] for i in body['input'] if i.get('type') == 'function_call_output']

    def test_it_is_put_in_the_app_only_when_every_check_passed(self):
        seen = []

        def then(handler, body):
            seen.append(self.there())
            return [END]
        fake = FakeModel(writes(code='SETUP = {"label": "Wrong"}\n'), then, lambda *_: seen.append(self.there()) or [tool(20, 'code_edit', path='connectors/birdbox.py', oldText='Wrong', newText='Birdbox')], [END])
        self.machine(fake)
        done = self.ended(self.ask())
        self.assertEqual((done['state'], done.get('summary')), ('done', 'Reads your nests.'), done)
        self.assertEqual(seen, [[], []])
        self.assertEqual(self.there(), ['connectors/birdbox.py', 'docs/help/birdbox.md', 'tests/test_connector_birdbox.py'])
        self.assertEqual((self.live / 'connectors/birdbox.py').read_text(), GOOD)
        self.assertIn('AssertionError', self.back(fake.asked[2])[-1])  # it read why
        self.assertEqual(json.loads((self.live / 'i18n/de.json').read_text()), {'Add': 'Neu', 'Nests of {}': 'Nester von {}'})
        self.assertEqual(json.loads((self.live / 'i18n/en.json').read_text()), {'Add': 'Add', 'Nests of {}': 'Nests of {}'})
        self.assertEqual(done['files']['connectors/birdbox.py'], GOOD)
        self.assertFalse((builds.folder(done['job']) / 'app').exists())  # the copy goes
        self.assertEqual(self.made.action('connector_build_state', {'job': done['job']}), done)
        self.assertEqual(len(fake.asked), 4)  # nobody pays to hear that it is in place

    def test_threads_that_ask_for_the_engine_at_once_get_the_same_one(self):
        app, made, got = self.machine(FakeModel()), [], []

        def runner(owner, really=main_runner.Runner):
            time.sleep(0.2)  # as on a busy computer: the others ask while it is made
            made.append(really(owner))
            return made[-1]
        with mock.patch.object(main_runner, 'Runner', runner):
            threads = [threading.Thread(target=lambda: got.append(app.own_loop())) for _ in range(4)]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join()
        self.assertEqual((len(made), len(got), {id(loop) for loop in got}), (1, 4, {id(made[0])}))

    def test_the_template_is_there_and_a_todo_left_in_it_never_goes_in(self):
        fake = FakeModel([tool(1, 'code_read', path='connectors/birdbox.py'), END], [says('I stop.')], [says('Still.')], [says('No.')])
        self.machine(fake)
        done = self.ended(self.ask())
        read, end = self.back(fake.asked[1])
        self.assertIn('Birdbox connector: reads', read)
        self.assertIn('still a TODO', end)
        self.assertEqual((done['state'], self.there()), ('failed', []))
        self.assertIn('connectors/birdbox.py', done['files'])

    def test_it_changes_only_its_own_files_in_the_copy(self):
        outside = self.folder / 'secret.txt'
        outside.write_text('made up')
        tries = [tool(1, 'code_write', path='connectors/rss.py', content='x'), tool(2, 'code_write', path='../../../x.py', content='x'), tool(3, 'code_read', path=str(outside)),
                 tool(4, 'code_edit', path='i18n/en.json', oldText='Add', newText='x'), tool(5, 'exec', command='ls'), tool(6, 'read', path='/etc/hostname'),
                 tool(7, 'code_find', text='made up', path='../..'), tool(8, 'assistant_signals', action='events', args={}), tool(9, 'browser', action='open')]
        fake = FakeModel(tries, [tool(20, 'connector_result', question='Which Birdbox do you mean?')])
        self.machine(fake)
        done = self.ended(self.ask())
        self.assertEqual((done['state'], done['question']), ('question', 'Which Birdbox do you mean?'))
        self.assertTrue(all('error' in json.loads(b) for b in self.back(fake.asked[1])), self.back(fake.asked[1]))
        self.assertEqual({t['name'] for t in fake.asked[0]['tools']} - {'web_search', 'web_fetch'}, set(policy.CONNECTOR))
        for name in ('connector_build', 'connector_build_state'):
            self.assertNotIn(name, {*actions.DASHBOARD_ACTIONS, *actions.OWNER_ACTIONS})

    def test_a_question_then_goes_on_with_the_answer_in_the_same_session(self):
        fake = FakeModel([tool(1, 'connector_result', question='Which region?')], writes(10), [END])
        self.machine(fake)
        first = self.ended(self.ask())
        self.assertEqual(self.ended(self.ask()), first)  # the same request again starts nothing
        second = self.ask(answers=[{'question': 'Which region?', 'answer': 'Europe'}])
        self.assertNotEqual(second['job'], first['job'])
        self.assertEqual(self.ended(second)['state'], 'done')
        asked = json.dumps(fake.asked[1]['input'], ensure_ascii=False)
        self.assertIn('The owner answered: Europe', asked)
        self.assertIn('Which region?', asked)
        self.assertEqual(len(fake.asked), 3)

    def test_someones_own_files_are_not_copied_and_a_shipped_connector_stays(self):
        fake = FakeModel([tool(1, 'code_read', path='.env'), tool(2, 'code_read', path='connectors/rss.py')], [tool(3, 'connector_result', question='Which one?')])
        self.machine(fake)
        done = self.ended(self.ask())
        self.assertEqual(done['state'], 'question', done)
        env, rss = self.back(fake.asked[1])
        self.assertIn('There is no', env)
        self.assertIn('RSS = 1', rss)
        done = self.ended(self.ask(request_id='r9', service='rss', name='RSS'))
        self.assertEqual((done['state'], done['error']), ('failed', 'The Machine has a connector for this already.'))

    def test_a_test_that_changes_the_connector_does_not_pass(self):
        sly = TEST + 'from pathlib import Path\nPath(birdbox.__file__).write_text("OTHER = 1\\n")\n'
        fake = FakeModel([*writes(), tool(9, 'code_write', path='tests/test_connector_birdbox.py', content=sly)], [END], *[[says('I stop.')]] * 3)
        self.machine(fake)
        self.assertEqual((self.ended(self.ask())['state'], self.there()), ('failed', []))
        self.assertIn('the tests changed', self.back(fake.asked[2])[-1])

    def test_the_owner_is_asked_twice_at_most(self):
        fake = FakeModel([tool(1, 'connector_result', question='And how does it page?')], writes(10), [END])
        self.machine(fake)
        done = self.ended(self.ask(answers=[{'question': 'Which one?', 'answer': 'Mine'}, {'question': 'Which region?', 'answer': 'Europe'}]))
        self.assertEqual(done['state'], 'done')
        self.assertIn('Choose the careful way', self.back(fake.asked[1])[0])

    def test_another_try_goes_on_with_what_was_written(self):
        fake = FakeModel(writes(code='SETUP = {"label": "Wrong"}\n'), *[[says('I stop.')]] * 3, [tool(30, 'code_edit', path='connectors/birdbox.py', oldText='Wrong', newText='Birdbox'), END])
        self.machine(fake)
        first = self.ended(self.ask())
        self.assertEqual((first['state'], 'Wrong' in first['files']['connectors/birdbox.py']), ('failed', True))
        second = self.ended(self.ask(**{'try': '2'}))
        self.assertEqual((second['state'], second['files']['connectors/birdbox.py']), ('done', GOOD))

    def test_the_app_starts_again_in_the_middle(self):
        gate = threading.Event()
        self.addCleanup(gate.set)
        fake = FakeModel(writes(), lambda handler, body: gate.wait(5) and None, [END])
        app = self.machine(fake)
        said = self.ask()
        for _ in range(300):
            if len(fake.asked) == 2:
                break
            self.made.action('connector_build_state', {'job': said['job']})
            time.sleep(0.03)
        for run in app.__dict__.pop('_own_loop').runs.values():
            run.stopped = True
        self.assertEqual(self.ended(said)['state'], 'done')
        self.assertEqual(len(self.there()), 3)

    def test_the_app_starts_again_during_the_checks(self):
        app = self.machine(FakeModel(writes(), [END], [END]))
        real, held = connector_files._start, threading.Event()

        def slow(run, service):
            if not held.is_set():
                held.set()
                time.sleep(1.5)
            return real(run, service)
        with mock.patch.object(connector_files, '_start', slow):
            said = self.ask()
            for _ in range(300):
                self.made.action('connector_build_state', {'job': said['job']})
                if held.wait(0.03):
                    break
            old = app.__dict__.pop('_own_loop')
            for run in old.runs.values():
                run.stopped = True
            old.engine.close()
            self.assertEqual(self.ended(said)['state'], 'done')

    def test_an_engine_that_does_not_start_leaves_it_to_openclaw(self):
        app = self.machine(FakeModel())
        with mock.patch.object(app.own_loop().engine, 'start', side_effect=OSError), mock.patch('machine.app.preparation.node_bin', lambda config: '/bin/false'):
            said = self.ask()
            for _ in range(400):
                if said['state'] != 'running':
                    break
                time.sleep(0.03)
                said = app.action('connector_build_state', {'job': said['job']})
        self.assertEqual((said['state'], self.there()), ('cannot', []))

    def test_off_or_without_our_engine_it_stays_with_openclaw(self):
        self.machine(FakeModel(), own_connector_writer=False)
        self.assertEqual(self.ask(), {'state': 'cannot'})
        self.made.config.update(own_connector_writer=True, own_loop=False)
        self.made.__dict__.pop('_own_loop', None)
        self.assertEqual(self.ask(), {'state': 'cannot'})
        self.assertFalse(builds.root().exists())


class Command(test_own_loop.unittest.TestCase):
    def test_wait_answers_when_it_is_over_also_when_the_app_starts_again_meanwhile(self):
        import cli
        said = [{'state': 'running', 'job': 'j'}, cli.CliError('not reachable'), {'state': 'running', 'job': 'j'}, {'state': 'done', 'job': 'j'}]

        def call(config, action, args):
            answer = said.pop(0)
            if isinstance(answer, Exception):
                raise answer
            return answer
        with mock.patch.object(cli, 'call', call), mock.patch.object(cli.time, 'sleep'), mock.patch.object(cli, 'out_json') as out, mock.patch.object(sys, 'stdin', io.StringIO('{}')):
            cli.cmd_connector_build({}, types.SimpleNamespace(state=None, wait=True))
        out.assert_called_once_with({'state': 'done', 'job': 'j'})


class Texts(test_own_loop.unittest.TestCase):
    def setUp(self):
        folder = test_own_loop.tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        patched = mock.patch.dict(os.environ, {'XDG_CACHE_HOME': folder.name})
        patched.start()
        self.addCleanup(patched.stop)
        self.job = builds.begin(ASKED)
        self.i18n = builds.folder(self.job) / 'app/i18n'
        for lang in ('en', 'de', 'fr'):
            builds.save(self.i18n / f'{lang}.json', {'Add': 'Add'})

    def test_every_language_and_the_same_blanks(self):
        for wrong in ({'text': 'Nests', 'de': 'Nester'}, {'text': 'Nests of {}', 'de': 'Nester', 'fr': 'Nids de {}'}, {'text': ' '}):
            with self.assertRaisesRegex(ValueError, 'Nothing was added'):
                builds.add_texts(self.job, [wrong])
        self.assertEqual(builds.add_texts(self.job, [{'text': 'Nests', 'de': 'Nester', 'fr': 'Nids'}, {'text': 'Add', 'de': 'x', 'fr': 'x'}]), (['Nests'], ['Add']))
        self.assertEqual(json.loads((self.i18n / 'de.json').read_text()), {'Add': 'Add', 'Nests': 'Nester'})
        builds.add_texts(self.job, [{'text': 'Nests', 'de': 'Vogelnester', 'fr': 'Nids'}])  # its own it may change
        self.assertEqual(json.loads((self.i18n / 'de.json').read_text())['Nests'], 'Vogelnester')

    def test_a_folder_nobody_came_back_to_goes(self):
        builds.update(self.job, at=time.time() - builds.KEPT - 1)
        builds.begin({**ASKED, 'request_id': 'r2'})
        self.assertFalse(builds.folder(self.job).exists())

    def test_asked_again_while_it_goes_is_the_same_and_after_its_end_another(self):
        self.assertEqual(builds.begin({**ASKED, 'try': 'b'}), self.job)
        builds.ended(self.job, state='failed')
        self.assertNotEqual(builds.begin({**ASKED, 'try': 'b'}), self.job)

    def test_what_names_a_folder_is_checked(self):
        for job in ('../x', '', 'a' * 24 + '/..'):
            with self.assertRaises(ValueError):
                builds.folder(job)
        for wrong in ({'service': '../x'}, {'name': ' '}, {'request_id': ''}):
            with self.assertRaises(ValueError):
                builds.begin({**ASKED, **wrong})


if __name__ == '__main__':
    test_own_loop.unittest.main()
