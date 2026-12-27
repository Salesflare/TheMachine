"""Everyone on Opus 5.5 goes to 5.6 once, when it answers here, however they are signed in (machine/upkeep/newer_opus.py)."""
import contextlib
import importlib
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import types
import unittest
from unittest import mock

import chat_model
import model_fallback
from machine import claude_plan, openclaw_cli
from machine.app.card_chat import save_hours
from machine.engine import route as routes, trial
from machine.models import claude_print
from machine.upkeep import newer_opus

DAY = newer_opus.DAY
WAYS = {'claude-cli/claude-opus-5-5': 'claude-cli/claude-opus-5-6', 'anthropic/claude-opus-5-5': 'anthropic/claude-opus-5-6',
        'openrouter/anthropic/claude-opus-5.5': 'openrouter/anthropic/claude-opus-5.6', 'anthropic/claude-opus-5-5@work': 'anthropic/claude-opus-5-6@work'}


class NewerOpus(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.enterContext(mock.patch.dict(os.environ, HOME=folder.name, USERPROFILE=folder.name))
        self.addCleanup(claude_plan.reset)
        claude_plan.reset()
        self.enterContext(mock.patch.object(newer_opus.openclaw_gateway, 'starting', return_value=False))
        self.enterContext(mock.patch.object(routes, 'untried', return_value=None))
        self.signed = self.enterContext(mock.patch.object(newer_opus.model_check, 'sign_in_stamp', return_value='1'))
        self.turn = self.enterContext(mock.patch.object(model_fallback, 'turn', return_value=(True, {}, '')))
        self.db, self.settings_at, self.config_path = self.folder / 'db.sqlite', self.folder / 'openclaw.json', self.folder / 'config.json'
        with self.connect() as db:
            chat_model.initialize(db)
        self.commands, self.known, self.now = [], set(WAYS.values()), 1_800_000_000

    @contextlib.contextmanager
    def connect(self):
        with contextlib.closing(sqlite3.connect(self.db)) as db, db:
            yield db

    def machine(self, main, fallbacks=(), off=False, **more):
        defaults = {'model': {'primary': main, 'fallbacks': list(fallbacks)}, 'thinkingDefault': 'low', **more.pop('defaults', {})}
        self.settings_at.write_text(json.dumps({'agents': {'defaults': defaults}, 'kept': {'as': 'it was'}}))
        config = {'openclaw': 'fake-openclaw', 'openclaw_config': str(self.settings_at), 'openclaw_state': str(self.folder / 'state/openclaw.sqlite'),
                  **({'openclaw_off': 'never'} if off else {}), **more}
        self.config_path.write_text(json.dumps(config))
        self.app = types.SimpleNamespace(config=config, config_path=self.config_path, store=types.SimpleNamespace(path=self.db, connect=self.connect))

    policy = False

    def openclaw(self, args, **kwargs):
        self.commands.append(args[1:4])
        self.assertEqual(kwargs['env']['OPENCLAW_CONFIG_PATH'], str(self.settings_at))
        if args[1:4] == ['models', 'list', '--all']:
            return subprocess.CompletedProcess(args, 0, json.dumps({'models': [{'key': ref, 'available': False} for ref in self.known]}))
        self.assertEqual(args[1:4], ['config', 'set', '--batch-json'])
        found = json.loads(self.settings_at.read_text())
        for one in json.loads(args[4]):
            path, _, name = one['path'].partition('[')
            at = found['agents']['defaults']
            if self.policy and 'modelPolicy' not in at:
                at['modelPolicy'] = {'allow': list(at['models'])}  # as 2026.11.33 does at its first write
            if path == 'agents.defaults.modelPolicy.allow':
                at['modelPolicy']['allow'] = one['value']
            elif name:
                self.assertEqual(path, 'agents.defaults.models')
                at['models'][json.loads(name[:-1])] = one['value']
            else:
                self.assertEqual(path, 'agents.defaults.model')
                at['model'] = one['value']
        self.settings_at.write_text(json.dumps(found))
        return subprocess.CompletedProcess(args, 0, '')

    def step(self, later=0):
        self.now += later
        return newer_opus.step(self.app, save_hours, self.openclaw, self.now)

    def defaults(self):
        return json.loads(self.settings_at.read_text())['agents']['defaults']

    def main(self):
        return model_fallback.configured(self.app.config)

    def test_each_way_of_signing_in_with_openclaw_and_without(self):
        for off in (False, True):
            for old, new in WAYS.items():
                with self.subTest(old, off=off):
                    (self.folder / newer_opus.STATE).unlink(missing_ok=True)
                    self.commands.clear()
                    self.machine(old, ['openai/gpt-6.1-sol'], off)
                    self.assertTrue(self.step())
                    self.assertEqual(self.main(), (new, ['openai/gpt-6.1-sol']))
                    self.assertEqual((self.defaults()['thinkingDefault'], json.loads(self.settings_at.read_text())['kept']), ('low', {'as': 'it was'}))
                    self.assertEqual(self.turn.call_args[0][1], new.partition('@')[0])  # that one was asked, not the main model
                    self.assertEqual(bool(self.commands), not off)

    def test_every_place_a_model_is_picked(self):
        old, new = 'claude-cli/claude-opus-5-5', 'claude-cli/claude-opus-5-6'
        self.machine('openai/gpt-6.2-sol', ['anthropic/claude-opus-5-5', 'google/gemini-3-pro'], job_models={'drafts': old}, chat_model={'model': old, 'thinking': 'high'})
        with self.connect() as db:
            chat_model.set_card(db, 'a' * 16, {'model': old, 'thinking': 'max'}, 'x')
            chat_model.set_card(db, 'b' * 16, {'model': 'claude-cli/claude-sonnet-5-5'}, 'x')
        self.assertTrue(self.step())
        self.assertEqual(self.main(), ('openai/gpt-6.2-sol', ['anthropic/claude-opus-5-6', 'google/gemini-3-pro']))
        for config in (self.app.config, json.loads(self.config_path.read_text())):
            self.assertEqual((config['job_models'], config['chat_model']), ({'drafts': new}, {'model': new, 'thinking': 'high'}))
        with self.connect() as db:
            self.assertEqual([chat_model.card_choice(db, c * 16).get('model') for c in 'ab'], [new, 'claude-cli/claude-sonnet-5-5'])
            self.assertEqual(chat_model.card_choice(db, 'a' * 16)['thinking'], 'max')

    def test_once(self):
        old = 'claude-cli/claude-opus-5-5'
        for off in (False, True):
            with self.subTest(off=off):
                (self.folder / newer_opus.STATE).unlink(missing_ok=True)
                self.machine(old, off=off)
                self.assertTrue(self.step())
                self.machine(old, off=off)  # picked again
                self.turn.reset_mock()
                self.assertFalse(self.step(3 * DAY))
                self.assertEqual((self.main()[0], self.turn.called), (old, False))

    def test_somebody_on_another_model_who_picks_it_later_keeps_it(self):
        self.machine('openai/gpt-6.2-sol')
        self.assertFalse(self.step())
        self.machine('claude-cli/claude-opus-5-5')
        self.assertFalse(self.step(DAY))
        for main in ('included/gpt-6-luna', ''):  # theirs may come back, or their first sign-in is still to come
            (self.folder / newer_opus.STATE).unlink()
            self.machine(main)
            self.step()
            self.machine('claude-cli/claude-opus-5-5')
            self.assertTrue(self.step(DAY))

    def test_where_it_is_not_there_the_old_one_stays_until_it_is(self):
        old, new = 'claude-cli/claude-opus-5-5', 'claude-cli/claude-opus-5-6'
        for off in (False, True):
            with self.subTest(off=off):
                (self.folder / newer_opus.STATE).unlink(missing_ok=True)
                self.machine(old, off=off)
                self.turn.return_value = (False, {'error': {'message': 'no'}}, '')
                self.turn.reset_mock()
                self.assertEqual([self.step(), self.step(DAY / 2), self.main()[0], self.turn.call_count], [False, False, old, 1])
                self.assertFalse(self.step(DAY))
                self.assertEqual(self.turn.call_count, 2)
                self.turn.return_value = (True, {}, '')
                self.signed.return_value = str(self.now)  # signed in again
                self.assertTrue(self.step(newer_opus.SOON))
                self.assertEqual(self.main()[0], new)

    def test_somebody_whose_sign_in_ended_moves_when_it_works_again(self):
        """Weeks later, after a restart and an update, also when Included AI did the work in between."""
        home, new_code = self.folder / '.claude', self.folder / 'VERSION'
        home.mkdir()
        for old in ('claude-cli/claude-opus-5-5', 'anthropic/claude-opus-5-5'):
            for off in (False, True):
                for between in (None, 'included/gpt-6-luna'):
                    with self.subTest(old, off=off, between=between), mock.patch.object(newer_opus.model_check, 'sign_in_stamp', STAMP):
                        (self.folder / newer_opus.STATE).unlink(missing_ok=True)
                        (home / '.credentials.json').write_text('{}')
                        start = lambda main: self.machine(main, off=off, defaults={'models': {old: {'agentRuntime': {'id': 'claude-cli'}}}})  # noqa: E731
                        start(old)
                        self.turn.return_value = (False, {'error': {'message': 'OAuth token has expired'}}, '')
                        self.assertEqual([self.step(), self.main()[0]], [False, old])
                        self.assertEqual(newer_opus._load(self.folder)['left'], [old])  # still to do
                        for _ in range(3):
                            self.assertFalse(self.step(7 * DAY))
                        if between:
                            start(between)
                            self.assertFalse(self.step(DAY))
                        new_code.write_text(f'{self.now}')
                        importlib.reload(newer_opus)  # started again, on newer code
                        with mock.patch.object(newer_opus.model_check, 'sign_in_stamp', STAMP):
                            start(old)
                            self.assertFalse(self.step(newer_opus.SOON))
                            (home / '.credentials.json').write_text('{"signed in": "again"}')
                            os.utime(home / '.credentials.json', (self.now, self.now))
                            self.turn.return_value = (True, {}, '')
                            self.assertTrue(self.step(newer_opus.SOON))  # the same hour, not a day later
                            self.assertEqual(self.main()[0], old[:-1] + '6')

    def test_an_answer_of_another_model_is_not_its_own(self):
        """The plan's next model answers for one it lacks (claude_plan.there)."""
        self.machine('claude-cli/claude-opus-5-5', off=True)
        self.turn.side_effect = lambda *_: claude_plan.lacks('claude-opus-5-6') or (True, {}, '')
        self.assertFalse(self.step())
        self.assertEqual(self.main()[0], 'claude-cli/claude-opus-5-5')

    def test_an_openclaw_that_does_not_know_it(self):
        self.known = set()
        self.machine('anthropic/claude-opus-5-5')
        self.assertFalse(self.step())
        self.assertEqual((self.main()[0], self.turn.called), ('anthropic/claude-opus-5-5', False))
        (self.folder / newer_opus.STATE).unlink()
        self.machine('claude-cli/claude-opus-5-5')  # the `claude` program knows it: OpenClaw passes the name on
        self.assertTrue(self.step())

    def test_the_owners_list_of_allowed_models(self):
        pinned = {'agentRuntime': {'id': 'claude-cli'}}
        for off in (False, True):
            (self.folder / newer_opus.STATE).unlink(missing_ok=True)
            self.machine('anthropic/claude-opus-5-5', off=off, defaults={'models': {'anthropic/claude-opus-5-5': {**pinned, 'alias': 'opus'}}})
            self.assertTrue(self.step())
            self.assertEqual(self.turn.call_args[0][1], 'claude-cli/claude-opus-5-6')  # the program, not a key
            self.assertEqual(self.defaults()['models'], {'anthropic/claude-opus-5-5': {**pinned, 'alias': 'opus'}, 'anthropic/claude-opus-5-6': pinned})

    def test_the_list_that_a_newer_openclaw_keeps_apart(self):
        self.policy = True
        self.machine('claude-cli/claude-opus-5-5', defaults={'models': {'claude-cli/claude-opus-5-5': {}}})
        self.assertTrue(self.step())
        self.assertEqual(self.defaults()['modelPolicy']['allow'], ['claude-cli/claude-opus-5-5', 'claude-cli/claude-opus-5-6'])

    def test_what_was_both_is_there_once(self):
        self.machine('claude-cli/claude-opus-5-5', ['claude-cli/claude-opus-5-6', 'openai/gpt-6.1-sol'])
        self.assertTrue(self.step())
        self.assertEqual(self.main(), ('claude-cli/claude-opus-5-6', ['openai/gpt-6.1-sol']))

    def test_not_while_openclaw_is_busy(self):
        self.machine('claude-cli/claude-opus-5-5')
        for name, value in (('starting', True), ('busy', openclaw_cli.SlotBusy('openclaw', 1))):
            with self.subTest(name), mock.patch.object(newer_opus.openclaw_gateway, 'starting', return_value=name == 'starting'), \
                    mock.patch.object(self, 'openclaw', self.openclaw if name == 'starting' else mock.Mock(side_effect=value)):
                self.assertFalse(self.step())
        with mock.patch.object(model_fallback, 'turn', side_effect=openclaw_cli.SlotBusy('openclaw', 1)):
            self.assertFalse(self.step())
        self.assertFalse((self.folder / newer_opus.STATE).exists())  # it doesn't count as a look
        self.assertTrue(self.step())

    def test_one_that_none_of_us_checked_does_its_trial_first(self):
        old = 'openrouter/anthropic/claude-opus-5.5'
        for code, moved in (('dear', False), (None, True)):
            (self.folder / newer_opus.STATE).unlink(missing_ok=True)
            self.machine(old, off=True)
            with self.subTest(code), mock.patch.object(routes, 'untried', return_value='its way'), mock.patch.object(trial, 'run', return_value=code) as tried:
                self.assertEqual(self.step(), moved)
                self.assertEqual(tried.call_args[1], {'by_itself': True})

    def test_the_question_on_one_model_alone(self):
        """For the hosted agent too: the next model's answer is no yes for the one that was asked about."""
        config = {**self.config_for_claude(), 'openclaw_off': 'never'}
        gone = {'type': 'result', 'is_error': True, 'api_error_type': 'invalid_request_error',
                'result': 'API Error: 400 In order to access this model, your organization or workspace must have data retention enabled.'}
        asked = []

        def call(args, **_):
            asked.append(args[args.index('--model') + 1])
            new = asked[-1] == 'claude-opus-5-6'
            return types.SimpleNamespace(returncode=int(new), stderr='', stdout=json.dumps(gone if new else {'type': 'result', 'is_error': False, 'result': 'OK'}))
        with mock.patch.object(claude_print.subprocess, 'run', call):
            ok, data, _ = REAL_TURN(config, 'claude-cli/claude-opus-5-6', call)
            self.assertEqual((ok, 'does not exist' in data['error']['message'], asked), (False, True, ['claude-opus-5-6', 'claude-opus-5-5']))
            self.assertTrue(REAL_TURN(config, 'claude-cli/claude-opus-5-5', call)[0])
            self.machine('claude-cli/claude-opus-5-6')  # as the main model: 5.5 does the work, except the work that is OpenClaw's
            self.assertTrue(REAL_TURN(config, None, call)[0])
            self.assertFalse(REAL_TURN({**config, 'openclaw_off': False}, None, call)[0])

    def config_for_claude(self):
        program = self.folder / 'claude'
        program.write_text('')
        program.chmod(0o755)
        self.machine('claude-cli/claude-opus-5-5')
        return {**self.app.config, 'claude': str(program)}


REAL_TURN, STAMP = model_fallback.turn, newer_opus.model_check.sign_in_stamp

if __name__ == '__main__':
    unittest.main()
