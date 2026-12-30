"""What still starts an `openclaw` command or asks its Gateway: a list that can't grow unseen (machine/openclaw_use.py), its count and
its line a day, and that our own way goes first while OpenClaw is on (machine/ours_first.py)."""
import ast
import datetime as dt
import functools
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import chat_model
import model_check
import model_fallback
import models
import timeutil
from machine import chatgpt_plan, openclaw_cli, openclaw_use, ours_first, signin_search
from machine.app.model_pacing import ModelPacingApp
from machine.app.talk import TalkApp
from machine.credentials import own_chatgpt
from machine.skills import core as skills
from machine.voice import voice_input, voice_notes

ROOT = Path(__file__).resolve().parents[1]
SKIP = {'tests', 'node_modules', 'docs', '.git', 'dist', 'build', 'scripts', 'site', 'evals', 'sandbox', 'target'}
# An argument list that starts `openclaw`, in the forms this app writes it
ARGV = re.compile(r"""\[\s*(?:str\([^\[\]]*?['"]openclaw['"][^\[\]]*?\)|['"]openclaw['"]|[\w.]*openclaw(?:\(\w*\))?(?: or ['"]openclaw['"])?|self\.binary|binary|command)\s*,\s*(?:['"][a-z]|\*)""")
HELPERS = {'android-notifications', 'chat-history-run', 'memory-recall-run', 'model-auth-run', 'model-run-service', 'openclaw-cron-off', 'preparation-run',
           'preparation-status-service', 'talk-live-run', 'telegram-message', 'change-prompt-run', 'voice-openai-run'}  # they talk to the Gateway
ASKS = re.compile(r"(?:%s)\.mjs|gateway_ask\.line\(|AUTH_HELPER\)" % '|'.join(sorted(HELPERS)))
OTHER = {  # the same form, another program
    'machine/knowledge/gbrain.py:call': 'gbrain', 'installer.py:resolve_tool': 'which', 'installer.py:tailscale_identity': 'tailscale',
    'machine/backup/core.py:run': 'restic',
    'onboarding.py:telegram_command': 'a helper for its callers',
    'machine/app/voice.py:dictation_openai': 'only names the program: voice_input.py starts it and asks it',
}
NAMED = {'machine/run_status.py:check', 'model_service.py:_turn', 'machine/voice/voice_input.py:transcribe', 'machine/voice/voice_input.py:_worker',
         'machine/engine/gateway_ask.py:usage'}  # counted where the question is asked, not where the program's name stands


def functions(source):
    """(name, its own lines without those of the functions in it, docstrings and comments)."""
    lines, inside = source.splitlines(), (ast.FunctionDef, ast.AsyncFunctionDef)
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, inside):
            inner = {n for each in ast.walk(node) if each is not node and isinstance(each, inside) for n in range(each.lineno, each.end_lineno + 1)}
            text = '\n'.join(lines[n - 1] for n in range(node.lineno, node.end_lineno + 1) if n not in inner)
            yield node.name, re.sub(r'#[^\n]*', '', re.sub(r'(?s)(\'\'\'|""").*?\1', '', text))


@functools.cache
def places():
    found = {}
    for path in sorted(ROOT.rglob('*.py')):
        rel = path.relative_to(ROOT)
        source = '' if SKIP.intersection(rel.parts[:-1]) else path.read_text(encoding='utf-8')
        if 'openclaw' in source.lower():
            for name, text in functions(source):
                if ARGV.search(text) or ASKS.search(text):
                    found[f'{rel.as_posix()}:{name}'] = text
    return found


class TheList(unittest.TestCase):
    def test_every_place_is_on_it_with_its_reason(self):
        found = places()
        self.assertEqual(sorted(set(found) - set(openclaw_use.CALLERS) - set(OTHER)), [],
                         'can our own engine or sign-in do this first? Then so; and put what is left in machine/openclaw_use.py CALLERS with its reason')
        self.assertEqual(sorted(set(openclaw_use.CALLERS) - set(found) - NAMED), [], 'gone from the code: take it off the list')
        self.assertEqual(sorted(set(OTHER) - set(found)), [])
        for name, (state, why) in openclaw_use.CALLERS.items():
            self.assertIn(state, (openclaw_use.FIRST, openclaw_use.STAYS, openclaw_use.THEIRS), name)
            self.assertGreater(len(why), 3, name)

    def test_every_helper_that_asks_the_gateway_is_known(self):
        asks = {path.stem for path in (ROOT / 'helpers').glob('*.mjs') if re.search(r"openclaw/plugin-sdk|gateway-runtime|callGateway|OPENCLAW_GATEWAY", path.read_text(encoding='utf-8'))}
        self.assertEqual(sorted(asks - HELPERS - {'push-send', 'openclaw-root'}), [])

    def test_helpers_are_counted_where_they_start(self):
        for name, text in places().items():
            if name in openclaw_use.CALLERS and re.search(r"(?:%s)\.mjs'" % '|'.join(HELPERS), text) and 'openclaw_cli' not in text:
                with self.subTest(name):
                    self.assertIn('openclaw_use.note(', text)


class Counted(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        for name in ('file',):
            patch = mock.patch.object(openclaw_use, name, None)
            patch.start()
            self.addCleanup(patch.stop)
        patch = mock.patch.dict('os.environ')
        patch.start()
        self.addCleanup(patch.stop)
        openclaw_use.start({'database': str(self.folder / 'events.sqlite')})

    def lines(self):
        return openclaw_use.file.read_text().splitlines()

    def test_a_command_counts_by_who_started_it_and_never_with_its_words(self):
        fake = self.folder / 'openclaw'
        fake.write_text(f'#!{sys.executable}\nprint("{{}}")\n')
        fake.chmod(0o755)
        openclaw_cli.run([str(fake), 'skills', 'info', 'private words'], capture_output=True)
        with mock.patch.object(model_fallback.openclaw_gateway, 'wait', return_value=0):
            model_fallback.probe({'openclaw': str(fake)}, 'openai/secret-model')
        self.assertEqual(len(self.lines()), 2)
        self.assertTrue(self.lines()[1].endswith(' model_fallback.py:turn'))
        self.assertNotIn('private', openclaw_use.file.read_text())
        self.assertNotIn('secret', openclaw_use.file.read_text())
        subprocess_only = openclaw_cli.run_any([sys.executable, '-c', ''], capture_output=True)
        self.assertEqual((subprocess_only.returncode, len(self.lines())), (0, 2))

    def test_nothing_counts_while_openclaw_is_off(self):
        with mock.patch.object(openclaw_cli, 'closed', True), self.assertRaises(FileNotFoundError):
            openclaw_cli.run(['openclaw', 'models', 'status'])
        self.assertFalse(openclaw_use.file.exists())

    def test_one_line_a_day_also_a_zero(self):
        old, older, today = (str(timeutil.today() - dt.timedelta(days=n)) for n in (1, 2, 0))
        openclaw_use.file.write_text(f'{older} -\n{old} -\n{old} models.py:_read_model_ready\n{old} models.py:_read_model_ready\n{old} integrations/x_inbox.py:oc\n{today} model_check.py:call\n')
        with self.assertLogs('personal-assistant', 'INFO') as said:
            openclaw_use.daily()
        self.assertEqual([r.getMessage() for r in said.records], [f'openclaw use day={older} total=0',
                         f'openclaw use day={old} total=3 models.py:_read_model_ready=2 integrations/x_inbox.py:oc=1'])
        self.assertEqual(self.lines(), [f'{today} model_check.py:call', f'{today} -'])
        with self.assertNoLogs('personal-assistant', 'INFO'):
            openclaw_use.daily()
        self.assertEqual(len(self.lines()), 2)

    def test_a_full_disk_or_no_start_is_never_in_the_way(self):
        openclaw_use.file = self.folder / 'gone' / 'x.log'
        openclaw_use.note()
        openclaw_use.file = None
        openclaw_use.note()
        openclaw_use.daily()


class OursFirst(unittest.TestCase):
    """OpenClaw is on, and our own engine does the reviews."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.settings = {'agents': {'defaults': {'model': {'primary': 'azure/gpt-6-luna'}, 'models': {'azure/gpt-6-luna': {}}}},
                         'models': {'providers': {'azure': {'baseUrl': 'https://made-up.openai.azure.com/openai/v1', 'api': 'openai-responses', 'apiKey': 'sk-made-up',
                                                             'models': [{'id': 'gpt-6-luna', 'reasoning': True}]}}}}
        self.save()
        self.config = {'openclaw_config': str(self.folder / 'openclaw.json'), 'openclaw_state': str(self.folder / 'state/openclaw.sqlite'), 'database': str(self.folder / 'events.sqlite'),
                       'own_loop': True, 'own_loop_kinds': ['preparation', 'once', 'review', 'batch_review']}
        for at, name in ((openclaw_cli, '_run'), (subprocess, 'run')):
            patch = mock.patch.object(at, name, side_effect=AssertionError('nobody asks OpenClaw'))
            patch.start()
            self.addCleanup(patch.stop)

    def save(self):
        (self.folder / 'openclaw.json').write_text(json.dumps(self.settings))

    def test_which_machines_do_their_own_work(self):
        self.assertTrue(ours_first.works(self.config, 'azure/gpt-6-luna'))
        self.assertTrue(ours_first.chats(self.config))
        for change in ({'own_loop': False}, {'own_loop_kinds': None}, {'own_loop_kinds': ['once']}):
            self.assertFalse(ours_first.works({**self.config, **change}, 'azure/gpt-6-luna'), change)
        self.assertFalse(ours_first.works(self.config, 'elsewhere/model'))
        self.settings['agents']['defaults']['models']['elsewhere/model'] = {}
        self.save()
        self.assertFalse(ours_first.chats(self.config))  # the picker would lose it

    def test_the_check_goes_our_way_and_to_openclaw_only_when_ours_fails(self):
        with mock.patch('machine.engine.account.check', return_value=(True, None)):
            self.assertEqual(model_check.probe(self.config), (True, None))
        answer = mock.Mock(returncode=1, stdout='{"error": {"message": "Unauthorized"}}', stderr='')
        with mock.patch('machine.engine.account.check', return_value=(False, 'x')), mock.patch.object(openclaw_cli, '_run', return_value=answer) as asked, \
                mock.patch.object(model_fallback.openclaw_gateway, 'wait', return_value=0):
            self.assertEqual(model_check.probe(self.config), (False, 'Unauthorized'))
        self.assertEqual(asked.call_count, 1)

    def test_what_is_asked_before_work_starts(self):
        models._model_ready.clear()
        self.assertTrue(models.model_ready(self.config))
        self.assertEqual(model_check.warm_up(self.config), (True, 0.0))
        rows = {'models': [{'provider': 'azure', 'id': 'gpt-6-luna', 'name': 'Sol', 'available': True, 'thinkingLevels': [{'id': 'low'}, {'id': 'high'}]}]}
        with mock.patch('machine.engine.account.listing', return_value=rows):
            self.assertEqual([m['ref'] for m in chat_model.read_catalog(self.config)], ['azure/gpt-6-luna'])
            # one model of theirs: OpenClaw is asked about that one alone, once until something changes there
            self.settings['agents']['defaults']['models']['elsewhere/model'] = {}
            self.save()
            chat_model._theirs.clear()
            self.addCleanup(chat_model._theirs.clear)
            theirs = {'models': [{'provider': p, 'id': m, 'name': m, 'available': True, 'thinkingLevels': [{'id': 'low'}, {'id': 'high'}]} for p, m in (('azure', 'gpt-6-luna'), ('elsewhere', 'model'), ('other', 'unasked'))]}
            with mock.patch.object(openclaw_cli, '_run', return_value=mock.Mock(returncode=0, stdout=json.dumps(theirs))) as asked:
                for _ in range(3):
                    self.assertEqual([m['ref'] for m in chat_model.read_catalog(self.config)], ['azure/gpt-6-luna', 'elsewhere/model'])
                first = asked.call_count
                self.settings['wizard'] = {}
                self.save()
                chat_model.read_catalog(self.config)
                self.assertEqual(asked.call_count, 2 * first)
            self.settings['agents']['defaults']['models'].pop('elsewhere/model')
            self.save()
        app = mock.Mock(config=self.config)
        self.assertIsNone(ModelPacingApp.plan_usage(app))  # a key has no plan

    def test_a_plan_kept_in_openclaw_is_asked_over_a_connection_first(self):
        app = mock.Mock(config=self.config)
        with mock.patch('machine.credentials.openclaw_side.profile_routes', return_value=[['openai', 'oauth', 1]]), \
                mock.patch('machine.engine.gateway_ask.usage', return_value={'providers': []}):
            self.assertEqual(ModelPacingApp.plan_usage(app), {'providers': []})

    def test_talk_looks_in_our_own_notes_and_in_openclaw_only_when_they_have_nothing(self):
        app = mock.Mock(config=self.config)
        ask = {'query': 'boat', 'max_results': 3}
        with mock.patch('machine.engine.tools.memory.found', return_value={'results': [{'source': 'memory', 'snippet': 'the boat'}]}):
            self.assertEqual(TalkApp.memory_search(app, ask)['results'][0]['text'], 'the boat')
        done = mock.Mock(stdout='{"results": [{"text": "from Telegram"}]}')
        with mock.patch('machine.engine.tools.memory.found', return_value={'results': []}), mock.patch.object(subprocess, 'run', return_value=done):
            self.assertEqual(TalkApp.memory_search(app, ask)['results'][0]['text'], 'from Telegram')

    def test_a_search_provider_is_read_from_the_settings(self):
        with mock.patch.dict('os.environ', clear=True):
            self.assertIs(signin_search.provider_set_up(self.config), False)
            self.settings['tools'] = {'web': {'search': {'provider': 'brave'}}}
            self.save()
            self.assertIs(signin_search.provider_set_up(self.config), True)
            self.settings['$include'] = './more.json'
            self.save()
            with self.assertRaises(AssertionError):  # we can't read all of it: OpenClaw is asked
                signin_search.provider_set_up(self.config)

    def test_voice_is_asked_again_only_after_a_change(self):
        config = {**self.config, 'own_loop': False}
        self.settings['models'] = {}
        self.save()
        voice_input._providers.clear()
        self.addCleanup(voice_input._providers.clear)
        run = mock.Mock(return_value=mock.Mock(stdout='[{"id": "openai", "configured": true}]'))
        self.enterContext(mock.patch.object(voice_input.openclaw_cli, 'try_run', run))
        for _ in range(3):
            self.assertTrue(voice_input.openai_ready(config, run))
            self.assertTrue(voice_notes.ready(config, run))
        self.assertEqual(run.call_count, 1)
        self.settings['wizard'] = {}
        self.save()
        self.assertTrue(voice_input.openai_ready(config, run))
        self.assertEqual(run.call_count, 2)
        run.side_effect = OSError
        voice_input._providers.clear()
        self.assertFalse(voice_input.openai_ready(config, run))
        self.assertFalse(voice_input.openai_ready(config, run))
        self.assertEqual(run.call_count, 4)  # an answer that didn't come is no answer

    def test_the_skills_are_asked_again_only_after_a_change(self):
        run, clock = mock.Mock(return_value=mock.Mock(returncode=0, stdout='{"skills": [{"name": "a"}]}', stderr='')), mock.Mock(return_value=1000.0)
        catalog = skills.Catalog(self.config, run=run, clock=clock)
        catalog.load(wait=False)
        for hour in range(1, 6):
            clock.return_value = 1000.0 + 3600 * hour
            catalog.load(wait=False)
            catalog.installed()
        self.assertEqual((run.call_count, catalog.at), (1, 1000.0 + 5 * 3600))
        self.assertEqual(skills.Catalog(self.config, run=run, clock=clock).load(wait=False), [{'name': 'a'}])  # nor after a restart
        self.assertEqual(run.call_count, 1)
        new = self.folder / 'skills' / 'mine'
        new.mkdir(parents=True)
        with mock.patch('machine.credentials.openclaw_side.state_dir', return_value=self.folder):
            catalog.load(wait=False)
        self.assertEqual(run.call_count, 2)
        catalog.load()  # the owner pressed refresh
        self.assertEqual(run.call_count, 3)
        clock.return_value += 25 * 3600
        catalog.load(wait=False)
        self.assertEqual(run.call_count, 4)

    def test_a_chatgpt_sign_in_counts_only_with_its_yes_for_the_machines_own_work(self):
        with mock.patch.object(chatgpt_plan, 'takes', return_value=True):
            for view, works in (({'plan': 'plus', 'background': True}, True), ({'plan': 'plus', 'background': False}, False), ({}, False)):
                with mock.patch.object(own_chatgpt, 'status', return_value=view):
                    self.assertIs(ours_first.works(self.config, 'openai/gpt-6.2-sol'), works)


if __name__ == '__main__':
    unittest.main()
