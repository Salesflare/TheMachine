"""What a to-do's run in our own engine can do besides reading: make a file and attach it, run a command, look on the web,
use the owner's tool servers. The model is a script; the app, its gate and the files and commands are real."""
import json
import re
import sys
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import next_actions  # noqa: E402
import test_engine_restart  # noqa: E402
import test_engine_told_to_save  # noqa: E402
from machine import config as machine_config  # noqa: E402
from machine.engine import kinds, runner, tools  # noqa: E402
from machine.engine.tools import commands, owner_settings  # noqa: E402
from seams import patch_everywhere  # noqa: E402
from test_own_loop import Base, FakeModel, calls, says  # noqa: E402


def uses(name, n, **params):
    return {**calls('events', n), 'name': name, 'arguments': json.dumps(params)}


def output(body, n):
    return next(i['output'] for i in body['input'] if i['type'] == 'function_call_output' and i['call_id'] == f'call_{n}')


class MakesAFile(test_engine_told_to_save.ToldToSave):
    for name in [n for n in dir(test_engine_told_to_save.ToldToSave) if n.startswith('test_')]:
        locals()[name] = None
    del name

    def test_a_file_it_writes_is_attached(self):
        """The letter itself, in the folder its start names, on the draft."""
        def writes(handler, body):
            text = json.dumps(body['input'], ensure_ascii=False)
            folder = re.search(r'Attachments folder: ([^\\"\n]+?/)(?:\\n|")', text)[1]
            self.assertTrue(folder.startswith(str(self.folder)), folder)
            self.path = folder.replace('<job_id>', self.row(self.on, self.sid)['job_id']) + 'Reference.txt'
            return [uses('write', 1, path=self.path, content='To whom it may concern\n')]

        def saves(handler, body):
            self.assertIn('Made', output(body, 1))
            draft = {'kind': 'email', 'label': 'Send', 'account_id': 'work-gmail', 'to': ['jonas@halvorsen.example'], 'subject': 'Your letter', 'body': 'The letter is attached.', 'attachments': [self.path]}
            return [calls('prepare', 2, suggestion_id=self.sid, job_id=self.row(self.on, self.sid)['job_id'], body='The letter is ready.', outcome='needs_you', needs='Check the draft and send it', next_actions=[draft])]
        with patch_everywhere(machine_config, 'WORKSPACE', self.folder), mock.patch.multiple(
                next_actions, ATTACHMENT_SOURCES=(str(self.folder / 'data/assistant-attachments'),), ATTACHMENT_STORE=str(self.folder / 'kept')):
            app = self.todo(writes, saves)
            row = self.over(app)
        self.assertEqual((row['status'], row['retries_spent']), ('done', 0), json.dumps(self.fake.asked[-1]['input'][-3:])[:1500])
        self.assertTrue(Path(self.path).is_file())
        with app.store.connect() as db:
            kept = db.execute('SELECT next_action FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0]
        self.assertIn('Reference.txt', kept)


class Told(Base):
    def test_its_start_names_what_it_has(self):
        fake = FakeModel([says('Saved.')])
        self.go(fake, must_end='')
        body = fake.asked[0]
        # no web_search: nobody searches the web on this Machine (tools/search.py `by`)
        self.assertEqual([t['name'] for t in body['tools'] if t['name'] != 'hand_over'], [  # that one only where OpenClaw is, as on the computer of this test or not
            'assistant_signals', 'memory_search', 'memory_get', 'read', 'ls', 'write', 'edit', 'exec', 'process', 'web_fetch'])
        told = json.dumps(body, ensure_ascii=False)
        self.assertIn('There is no browser,', told)
        self.assertNotIn('no browser, shell', told)

    def test_the_owners_servers_are_offered_and_their_tools_are_its(self):
        kind, switched = kinds.KINDS['preparation'], owner_settings.Settings()
        switched.tool_servers = ['GBrain']
        self.assertEqual([t['name'] for t in tools.tools_for(kind, switched)][-2:], ['tool_search', 'tool_call'])
        self.assertTrue(tools._named(kind, 'gbrain__search'))
        self.assertFalse(tools._named(kind, 'browser'))


class Commands(Base):
    def going(self):
        return [one for one in commands.running() if one.job == self.job]

    def until(self, what, seconds=20):
        end = time.monotonic() + seconds
        while not what():
            self.assertLess(time.monotonic(), end, 'never came')
            time.sleep(0.02)

    def test_a_stop_ends_its_command(self):
        mark = self.folder / 'late'
        runs = runner.Runner(self.app(FakeModel([uses('exec', 1, command=f'sleep 6; touch {mark}')])), self.engine)
        runs.handle({'action': 'start', 'job_id': self.job, 'session_job_id': self.job, 'message': 'Do it'})
        self.until(self.going)
        runs.handle({'action': 'stop', 'job_id': self.job})
        self.until(lambda: not self.going())
        self.assertNotEqual(self.wait(runs)['status'], 'pending')
        time.sleep(6.5)
        self.assertFalse(mark.exists())


class AppKilledInACommand(test_engine_restart.AppKilled):
    test_the_app_is_killed = test_a_step_nobody_knows_the_end_of = None

    def test_a_command_is_never_done_twice_without_looking(self):
        """Killed while a command works: nobody knows how far it came, so it isn't run again by itself."""
        def answer(handler, body):
            if any(i['type'] == 'function_call' for i in body['input']):
                return [says('Saved.')]
            return [uses('exec', 1, command=f'echo once >> {self.folder}/ran; sleep 5')]
        fake = FakeModel(*[answer] * 5)
        self.app(fake)
        store = self.begin('')
        child = self.child()
        end = time.monotonic() + 20
        while not (self.folder / 'ran').exists():
            self.assertLess(time.monotonic(), end, 'the command never ran')
            time.sleep(0.02)
        child.kill()
        child.communicate()
        self.child().communicate(timeout=40)
        with store.connect() as db:
            found = dict(db.execute('SELECT status,reason,retry_at FROM preparations').fetchone())
        self.assertEqual((self.folder / 'ran').read_text(), 'once\n')
        self.assertEqual((found['status'], found['retry_at']), ('blocked', None), found)
        self.assertIn('Check it before you tap Try again', found['reason'])


del Base
if __name__ == '__main__':
    unittest.main()
