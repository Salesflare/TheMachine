"""The Machine without OpenClaw: what keeps it on, turning it off and back, and that nothing starts it or waits for it while it
is off. Made-up settings and databases; the Gateway and the service are stand-ins."""
import contextlib
import datetime as dt
import io
import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import chat_model  # noqa: E402
from machine.help import chat as help_chat  # noqa: E402
import installer  # noqa: E402
import model_check  # noqa: E402
import model_fallback  # noqa: E402
import model_service  # noqa: E402
import models  # noqa: E402
import onboarding  # noqa: E402
import timeutil  # noqa: E402
from machine import talk_live  # noqa: E402
from machine import chatgpt_plan, openclaw_cli, openclaw_off, openclaw_switch, signin_search, telegram_cache, waiting_work  # noqa: E402
from machine.app import card_chat, preparation, start_message, talk  # noqa: E402
from machine.credentials import own_chatgpt  # noqa: E402
from machine.engine import account, host, kinds, own_move, release, runner, tools  # noqa: E402
from machine.engine.tools import browser_owner, browser_start, owner_settings, search  # noqa: E402
from machine.main import Store  # noqa: E402
from machine.search import recall_index  # noqa: E402

UNIT = 'openclaw-gateway.service'
KINDS = list(openclaw_switch.WORK)


def done(code=0, out=''):
    return subprocess.CompletedProcess([], code, out, '')


class Here(unittest.TestCase):
    def setUp(self):
        self.folder = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.settings = {'gateway': {'auth': {'token': 'made-up'}}, 'agents': {'defaults': {'model': 'included/gpt-6-luna'}}, 'browser': {'profiles': {'openclaw': {'cdpUrl': 'http://127.0.0.1:9222'}}},
                         'models': {'providers': {'included': {'baseUrl': 'https://ai.example.com/v1', 'api': 'openai-responses', 'apiKey': 'made-up',
                                                               'models': [{'id': 'gpt-6-luna'}]}}}}
        self.config = {'database': str(self.folder / 'assistant.sqlite'), 'openclaw_config': str(self.folder / 'openclaw.json'),
                       'openclaw_state': str(self.folder / 'state' / 'openclaw.sqlite'), 'own_loop': True, 'own_loop_browser': True, 'own_loop_kinds': KINDS, 'accounts': []}
        self.write_settings()
        (self.folder / 'skills-catalog.json').write_text('{"skills": []}')
        with contextlib.closing(sqlite3.connect(self.config['database'])) as db, db:
            db.execute('CREATE TABLE preparations(status TEXT,error TEXT,decision_id TEXT,created_at TEXT,started_at TEXT,updated_at TEXT,retry_at TEXT,provider_wait TEXT)')
            db.execute('CREATE TABLE review_runs(run_id TEXT,status TEXT,updated_at TEXT,error TEXT,started_at TEXT)')
            db.execute('CREATE TABLE talk_lines(at INTEGER)')
        self.engine_starts = self.enterContext(mock.patch.object(release, 'starts', return_value=True))

    def write_settings(self):
        Path(self.config['openclaw_config']).write_text(json.dumps(self.settings), encoding='utf-8')

    def sql(self, text, *values):
        with contextlib.closing(sqlite3.connect(self.config['database'])) as db, db:
            db.execute(text, values)

    def jobs(self, *rows):
        path = Path(self.config['openclaw_state'])
        path.parent.mkdir(exist_ok=True)
        with contextlib.closing(sqlite3.connect(path)) as db, db:
            db.execute('CREATE TABLE cron_jobs(store_key,job_id,name,description,enabled,agent_id,payload_kind,job_json,sort_order)')
            db.executemany("INSERT INTO cron_jobs VALUES('main',?,'A job',?,?,'main','agentTurn','{}',0)", rows)


class Needs(Here):
    def one(self, part):
        said = openclaw_switch.needs(self.config)
        self.assertEqual(len(said), 1, said)
        self.assertIn(part, said[0])

    def test_nothing(self):
        self.assertEqual(openclaw_switch.needs(self.config), [])

    def test_the_engine_is_off(self):
        self.config['own_loop'] = False
        self.one('own engine is off')

    def test_each_kind_of_work_is_named(self):
        for name, words in openclaw_switch.WORK.items():
            with self.subTest(name):
                self.config['own_loop_kinds'] = [k for k in KINDS if k != name]
                self.one(words)

    def test_our_browser_is_not_switched_on(self):
        self.config['own_loop_browser'] = False
        self.assertEqual(openclaw_switch.needs(self.config), ['The Machine’s own engine doesn’t work in a browser yet (own_loop_browser).'])

    def test_a_kind_that_is_not_built(self):
        with mock.patch.dict(kinds.KINDS):
            del kinds.KINDS['skills']
            self.one('Find my skills')

    def test_a_model_our_engine_does_not_have(self):
        self.config['chat_model'] = {'model': 'someone/their-model'}
        self.one('someone/their-model')

    def test_a_model_picked_in_an_open_to_do(self):
        self.sql('CREATE TABLE suggestions(id TEXT,status TEXT)')
        self.sql('CREATE TABLE chat_models(suggestion_id TEXT,model TEXT)')
        for number, status in (('a', 'prepared'), ('b', 'completed')):
            self.sql('INSERT INTO suggestions VALUES(?,?)', number, status)
            self.sql('INSERT INTO chat_models VALUES(?,?)', number, f'someone/{status}')
        self.one('someone/prepared')

    def test_a_to_do_that_our_engine_gave_to_openclaw(self):
        self.sql('CREATE TABLE suggestions(id TEXT,status TEXT)')
        self.sql('CREATE TABLE preparation_runs(suggestion_id TEXT,job_id TEXT)')
        self.sql('CREATE TABLE runtime_runs(id TEXT,error TEXT)')
        self.sql('CREATE TABLE runtime_calls(run_id TEXT,tool TEXT)')
        for to_do, status, error in (('a', 'prepared', 'handed_over'), ('b', 'completed', 'handed_over'), ('c', 'prepared', None)):
            self.sql('INSERT INTO suggestions VALUES(?,?)', to_do, status)
            self.sql('INSERT INTO preparation_runs VALUES(?,?)', to_do, 'job-' + to_do)
            self.sql('INSERT INTO runtime_runs VALUES(?,?)', 'job-' + to_do, error)
        self.one('1 open to-do needs something only OpenClaw has')
        for now in (None, True, 'lean'):  # a lean Gateway runs no to-dos either, from whichever state it is asked
            self.assertIn('1 open to-do needs', ' '.join(openclaw_switch.needs({**self.config, 'openclaw_off': now}, lean=True)))
        self.assertIn('In the last 30 days: 1.', ' '.join(openclaw_switch.less(self.config)))
        self.sql("INSERT INTO runtime_calls VALUES('job-a','browser')")  # it only went there for a browser, which our engine has now
        self.assertEqual(openclaw_switch.needs(self.config), [])
        self.sql("INSERT INTO runtime_calls VALUES('job-a','hand_over')")  # and later for something else
        self.one('1 open to-do needs something only OpenClaw has')
        self.sql("UPDATE suggestions SET status='completed'")
        self.assertEqual(openclaw_switch.needs(self.config), [])

    def test_an_engine_that_does_not_start_here(self):
        self.engine_starts.return_value = False
        self.one('doesn’t start on this computer')

    def test_chats_only_openclaw_has_are_counted(self):
        self.sql('CREATE TABLE preparation_runs(suggestion_id TEXT,job_id TEXT)')
        self.sql('CREATE TABLE runs(id TEXT,steps TEXT)')
        self.sql("INSERT INTO runs VALUES('j1','[]')")
        for to_do, job in (('a', 'j1'), ('b', 'j2'), ('b', 'j3')):
            self.sql('INSERT INTO preparation_runs VALUES(?,?)', to_do, job)
        self.assertIn('1 to-do chat from before', openclaw_switch.less(self.config)[0])

    def test_an_openclaw_setting_our_engine_does_not_follow(self):
        self.settings['agents']['defaults']['sandbox'] = {'mode': 'all'}
        self.write_settings()
        self.one('sandbox.mode')

    def test_limits_on_addresses_that_our_browser_does_not_follow(self):
        self.settings['browser']['ssrfPolicy'] = {'hostnameAllowlist': ['example.com']}
        self.write_settings()
        with mock.patch('shutil.which', return_value='/x/openclaw'):  # with an OpenClaw that could take a to-do over
            self.one('browser.ssrfPolicy.hostnameAllowlist')

    def test_a_setting_that_only_goes_unnoticed_while_openclaw_can_take_over(self):
        held = owner_settings.Settings()
        held.openclaw = True
        with mock.patch.object(owner_settings, 'of', return_value=held), \
                mock.patch.object(owner_settings.Settings, 'keeps', lambda settings, names: [] if settings.openclaw else ['browser.ssrfPolicy.mode']):
            self.one('browser.ssrfPolicy.mode')
        with mock.patch.object(owner_settings, 'of', return_value=held), mock.patch.object(owner_settings.Settings, 'keeps', lambda settings, names: ['gateway.tls']):
            self.assertEqual(openclaw_switch.needs(self.config), [])  # only how a Gateway is reached that is gone then
            self.assertIn('gateway.tls', ' '.join(openclaw_switch.needs(self.config, lean=True)))

    def test_their_own_jobs_but_not_the_ones_of_a_plugin_or_switched_off(self):
        self.jobs(('a', '[managed-by=memory]', 1), ('b', '', 0))
        self.assertEqual(openclaw_switch.needs(self.config), [])
        Path(self.config['openclaw_state']).unlink()
        self.jobs(('a', 'every morning', 1), ('b', '', 1))
        self.one('jobs of your own: A job.')

    def test_a_job_that_a_to_do_made_points_to_its_suggestion(self):
        self.jobs(('a', '', 1), ('gone', '', 0))
        self.sql('CREATE TABLE routines(origin TEXT,state TEXT,todo TEXT)')
        self.sql("INSERT INTO routines VALUES('openclaw:a','suggested','t'),('openclaw:gone','suggested','t')")
        self.one('that to-dos made: A job. Add them in The Machine under Routines > Suggested')
        self.sql("UPDATE routines SET state='skipped'")  # dismissed: not offered again
        self.one('jobs of your own: A job. Turn off there')
        self.sql("UPDATE routines SET state='suggested',todo=NULL")  # one they made themselves: adding it leaves the job on
        self.one('jobs of your own')

    def test_both_kinds_of_jobs_are_said_apart(self):
        self.jobs(('a', '', 1), ('b', '', 1))
        self.sql('CREATE TABLE routines(origin TEXT,state TEXT,todo TEXT)')
        self.sql("INSERT INTO routines VALUES('openclaw:a','suggested','t')")
        said = openclaw_switch.needs(self.config)
        self.assertEqual(['that to-dos made' in said[0], 'of your own' in said[1], len(said)], [True, True, 2])

    def test_a_browser_we_can_start_ourselves(self):
        self.settings['browser'] = {}
        self.write_settings()
        with mock.patch.object(browser_start, 'can', return_value=True):
            self.assertEqual(openclaw_switch.needs(self.config), [])
            self.assertIn('starts the browser', ' '.join(openclaw_switch.needs(self.config, lean=True)))  # that Gateway could start it too
            self.assertIn('hangs', ' '.join(openclaw_switch.less(self.config)))  # and nobody starts one that hangs again
            self.config['accounts'] = [{'id': 'l', 'service': 'linkedin', 'browser_profile': 'second'}]
            self.one('LinkedIn is read in')  # a profile of its own, which only OpenClaw starts
        with mock.patch.object(browser_start, 'can', return_value=False):
            self.config['accounts'] = []
            self.one('starts the browser')
            for there, said in ((None, True), ('/usr/bin/chromium', False)):  # what would solve it, only when that is what's missing
                with mock.patch.object(browser_start, 'chrome', return_value=there):
                    self.assertEqual('There is no Google Chrome' in ' '.join(openclaw_switch.needs(self.config)), said)

    def test_what_cannot_be_read_counts(self):
        path = Path(self.config['openclaw_state'])
        path.parent.mkdir()
        path.write_text('not a database')
        self.assertIn('OpenClaw’s own jobs could not be read', ' '.join(openclaw_switch.needs(self.config)))

    def test_chats_phone_browser_and_gbrain(self):
        self.settings['channels'] = {'telegram': {'enabled': True}, 'signal': {'enabled': False}}
        self.write_settings()
        self.one('telegram.')
        with mock.patch.object(openclaw_switch, 'own_bot', return_value=True):  # the app talks to the bot itself then
            self.assertEqual(openclaw_switch.needs(self.config), [])
        self.settings['channels'] = {}
        self.write_settings()
        self.config['accounts'] = [{'service': 'android', 'node_id': 'n1'}]
        self.one('phone')
        self.config['accounts'] = [{'service': 'android', 'transport': 'app'}, {'service': 'linkedin'}]
        self.assertEqual(openclaw_switch.needs(self.config), [])  # the browser has an address of its own here
        self.settings['browser'] = {}
        self.can = self.enterContext(mock.patch.object(browser_start, 'can', return_value=False))  # no Chrome that we could start
        self.write_settings()
        self.one('that LinkedIn is read in')
        self.config['accounts'] = []
        self.one('starts the browser')  # runs need it too: never a to-do that finds no browser later
        self.settings['browser'] = {'profiles': {'openclaw': {'cdpUrl': 'http://127.0.0.1:9222'}}}
        self.write_settings()
        self.config['gbrain'] = {'on': True}
        self.one('GBrain')

    def test_other_agents_and_a_search_provider_are_named(self):
        whole = dict(self.settings)
        for more, words in (({'agents': {**whole['agents'], 'entries': {'main': {}, 'garden': {}}}}, 'agents of your own: garden.'),
                            ({'agents': {**whole['agents'], 'list': [{'id': 'main'}, {'id': 'garden'}]}}, 'garden'),
                            ({'tools': {'web': {'search': {'provider': 'brave'}}}}, 'search provider')):
            with self.subTest(words):
                self.settings = {**whole, **more}
                self.write_settings()
                self.one(words)

    def test_what_does_less_is_said_and_depends_on_this_machine(self):
        with mock.patch.object(openclaw_switch.models, 'included', return_value=True):
            few = openclaw_switch.less(self.config)
        with mock.patch.object(chatgpt_plan, 'takes', return_value=True), mock.patch.object(openclaw_switch.models, 'included', return_value=False):
            many = ' '.join(openclaw_switch.less({**self.config, 'manage_url': 'https://example.com', 'accounts': [{'service': 'whatsapp'}]}))
        self.assertNotIn('ChatGPT', ' '.join(few))
        for words in ('ChatGPT plan is used', 'family members', 'voice notes', 'connector', 'Skills page'):
            self.assertIn(words, many)
        self.assertNotIn('without web searches', many)  # OpenAI looks on the web over The Machine's own sign-in

    def test_a_hosted_machine_hears_what_talk_can_do_there(self):
        hosted = {**self.config, 'manage_url': 'https://box.example/_manage', 'google_broker': {'url': 'https://cloud.example/x'}}
        self.assertIn('Talk doesn’t work, also not on a watch.', ' '.join(openclaw_switch.less(hosted)))
        said = ' '.join(openclaw_switch.less({**hosted, 'talk_live_hosted': True}))
        self.assertNotIn('Talk doesn’t work', said)
        self.assertIn('Talk on a watch works once', said)

    def test_who_answers_the_family_on_a_chatgpt_plan_is_said(self):
        with mock.patch.object(chatgpt_plan, 'takes', return_value=True), mock.patch('machine.engine.route.for_others', side_effect=['mine/big', None]):
            self.assertIn('answered with mine/big', ' '.join(openclaw_switch.less(self.config)))
            self.assertIn('no draft answer', ' '.join(openclaw_switch.less(self.config)))

    def test_lean_does_less_in_all_the_same_but_the_plans_usage(self):
        with mock.patch.object(chatgpt_plan, 'takes', return_value=True):
            off, lean = openclaw_switch.less(self.config), openclaw_switch.less(self.config, lean=True)
        self.assertEqual([words for words in off if words not in lean], ['How much of your ChatGPT plan is used is no longer shown. The Machine still waits when it is used up.'])
        self.assertEqual([words for words in lean if words not in off], [])

    def test_a_search_for_a_meeting_asks_no_openclaw(self):
        self.assertFalse(signin_search.provider_set_up({**self.config, 'openclaw_off': True}, run=None))

    def test_talk_used_lately_and_work_going_on(self):
        day = lambda ago: int((timeutil.clock().timestamp() - ago * 86400) * 1000)  # noqa: E731 - milliseconds, as talk_live.py keeps them
        self.sql(f'INSERT INTO talk_lines VALUES({day(31)})')
        self.assertEqual(openclaw_switch.needs(self.config), [])  # long ago
        self.sql(f'INSERT INTO talk_lines VALUES({day(29)})')
        self.one('Talk')
        self.sql('DELETE FROM talk_lines')
        self.sql("INSERT INTO review_runs(run_id,status,updated_at) VALUES('one','recovering','2999-01-01T00:00:00+00:00')")
        self.one('going on')


class Unused(Here):
    """OpenClaw left to the owner: only what The Machine itself gets from it counts."""

    def needed(self):
        return openclaw_switch.needs(self.config, unused=True)

    def test_what_is_the_owners_own_is_no_reason(self):
        self.jobs(('j1', None, 1))
        self.settings.update(channels={'telegram': {'enabled': True, 'botToken': '1:made-up'}, 'slack': {'enabled': True}}, mcp={'servers': {'crm': {'url': 'https://crm.example.com/mcp', 'auth': 'oauth'}}})
        self.settings['agents']['list'] = [{'id': 'main'}, {'id': 'theirs'}]
        self.write_settings()
        self.config['telegram_owner'] = '77'
        self.assertEqual(len(openclaw_switch.needs(self.config)), 3)
        self.assertEqual(self.needed(), [])
        less = ' '.join(openclaw_switch.less(self.config, unused=True))
        self.assertIn('To-dos can’t use crm until you sign in', less)
        self.assertIn('a button that opens them here', less)
        self.settings['channels']['telegram']['proxy'] = 'http://proxy.example'  # a token that only OpenClaw can use
        self.write_settings()
        self.assertIn('no longer come in Telegram', ' '.join(openclaw_switch.less(self.config, unused=True)))
        self.assertIn('a bot of its own', ' '.join(openclaw_switch.less(self.config, unused=True)))
        telegram_cache.own_file(self.config).write_text(json.dumps({'token': '2:our-own'}))
        self.addCleanup(telegram_cache.own_file(self.config).unlink)
        self.assertNotIn('Telegram', ' '.join(openclaw_switch.less(self.config, unused=True)))
        chat = 'You can’t chat with OpenClaw in Telegram. The Machine’s own bot answers you as before.'
        self.assertNotIn(chat, openclaw_switch.less(self.config))  # OpenClaw has no bot to read
        del self.settings['channels']['telegram']['proxy']
        self.write_settings()
        for lean in (False, True):
            said = openclaw_switch.less(self.config, lean=lean)
            self.assertIn(chat, said)
            self.assertFalse([s for s in said if 'your assistant in Telegram' in s])

    def test_what_the_machine_gets_from_it_is(self):
        self.config.update(gbrain={'on': True}, accounts=[{'service': 'android', 'node_id': 'n1'}], own_loop_kinds=['preparation'])
        said = ' '.join(self.needed())
        for words in ('GBrain', 'Android phone', 'sorting new messages'):
            self.assertIn(words, said)

    def test_a_night_in_which_we_switched_their_jobs_off(self):
        with mock.patch.object(openclaw_switch.memory_rebuild, 'holding', return_value={'until': 1}):
            self.assertIn('rebuilding its memory', ' '.join(self.needed()))

    def test_short_questions_on_a_plan_are_no_reason_and_beside_another_ai_they_are(self):
        plan, other = (SimpleNamespace(api=api, kind=lambda: 'chatgpt', provider='openai', searches=lambda: True) for api in ('chatgpt', 'responses'))
        self.config['own_loop_kinds'] = [k for k in KINDS if k not in ('once', 'batch_review')]
        for ways, reason in (([plan, plan], False), ([plan, other], True), ([plan, None], True)):
            with self.subTest(ways), mock.patch.object(openclaw_switch, 'used_models', return_value=['openai/a', 'openai/b']), \
                    mock.patch('machine.engine.route.route', side_effect=ways), mock.patch.object(openclaw_switch, 'kept_from', return_value=[]):
                found = openclaw_switch.engine(self.config)
                self.assertEqual('sorting new messages' in ' '.join(found), reason)
                self.assertEqual(all(isinstance(words, openclaw_switch.Stopped) for words in found), None in ways or not reason, found)  # with a plan that ended it is only about the AI

    def test_a_plan_alone_is_enough_once_it_may_be_used_for_the_machines_own_work(self):
        self.config['own_loop_kinds'] = [k for k in KINDS if k not in ('once', 'batch_review')]
        for api, yes, reasons in (('chatgpt', True, 0), ('chatgpt', False, 1), ('claude', False, 0)):
            way = SimpleNamespace(api=api, kind=lambda api=api: api, provider='openai' if api == 'chatgpt' else 'claude-cli', searches=lambda: True)
            for lean, unused in ((False, False), (True, False), (False, True)):
                with self.subTest(api=api, yes=yes, lean=lean, unused=unused), mock.patch.object(openclaw_switch, 'used_models', return_value=['a/b']), \
                        mock.patch('machine.engine.route.route', return_value=way), mock.patch.object(openclaw_switch, 'kept_from', return_value=[]), \
                        mock.patch.object(openclaw_switch.own_chatgpt, 'status', return_value={'plan': True, 'background': yes}):
                    found = openclaw_switch.engine(self.config, lean, unused)
                    self.assertEqual(len(found), reasons, found)
                    self.assertEqual('work it does by itself' in ' '.join(found), bool(reasons))

    def test_each_model_in_use_answers_on_the_new_sign_in_first(self):
        way = SimpleNamespace(api='chatgpt', kind=lambda: 'chatgpt', provider='openai', searches=lambda: True)
        said = {'plan': True, 'background': True, 'models': {'a': True}}
        def prove(config, names, ask):
            said['models'].update(dict.fromkeys(names, self.answer))
        with mock.patch.object(openclaw_switch, 'used_models', return_value=['openai/a', 'openai/b']), mock.patch.object(chatgpt_plan, 'takes', return_value=True), \
                mock.patch('machine.engine.route.route', return_value=way), mock.patch('machine.engine.route.untried', return_value=None), mock.patch.object(openclaw_switch, 'kept_from', return_value=[]), \
                mock.patch.object(own_chatgpt, 'status', return_value=said), mock.patch.object(own_chatgpt, 'prove', side_effect=prove) as proved:
            reasons = lambda **more: ' '.join(openclaw_switch.engine(self.config, **more))  # noqa: E731
            self.assertIn('openai/b hasn’t answered', reasons())
            self.assertEqual(reasons(untried=False), '')  # so that proves() asks
            for self.answer, words in ((None, 'openai/b hasn’t answered'), (False, 'doesn’t have openai/b'), (True, '')):
                self.assertEqual(openclaw_switch.proves(self.config), [])
                self.assertEqual(proved.call_args.args[1], ['b'])
                self.assertIn(words, reasons()) if words else self.assertEqual(reasons(), '')
            self.config['openclaw_off'] = True
            said['models'] = {'a': True}
            self.assertEqual(openclaw_switch.unanswered(self.config), {})  # a new model alone brings nothing back
            said['models'] = {'a': True, 'b': False}
            self.assertEqual(openclaw_switch.unanswered(self.config), {'openai/b': False})

    def test_family_questions_keep_openclaw(self):
        db = sqlite3.connect(self.config['database'])
        self.addCleanup(db.close)
        db.execute('CREATE TABLE IF NOT EXISTS fleet_in(id TEXT PRIMARY KEY,kind TEXT,at TEXT)')
        columns = [row[1] for row in db.execute('PRAGMA table_info(fleet_in)')]
        put = lambda key, kind, days: db.execute(f"INSERT INTO fleet_in({','.join(columns)}) VALUES({','.join('?' * len(columns))})", [  # noqa: E731
            {'id': key, 'kind': kind, 'at': (timeutil.clock() - dt.timedelta(days=days)).isoformat()}.get(c, '') for c in columns]) and db.commit()
        with mock.patch.object(openclaw_switch, 'used_models', return_value=['openai/a']), mock.patch.object(chatgpt_plan, 'takes', return_value=True) as takes:
            put('1', 'question', 91)
            put('2', 'day', 1)
            self.assertFalse(openclaw_switch.family_asks(self.config))
            put('3', 'question', 80)
            self.assertTrue(openclaw_switch.family_asks(self.config))
            takes.return_value = False  # another AI drafts them
            self.assertFalse(openclaw_switch.family_asks(self.config))

    def test_a_search_provider_there_gives_way_to_the_models_own(self):
        self.settings['tools'] = {'web': {'search': {'provider': 'brave'}}}
        for searches in (True, False):
            way = SimpleNamespace(api='chatgpt', provider='openai', base_url='', searches=lambda: searches, kind=lambda: 'chatgpt')
            found = [search.by({**self.config, 'openclaw_off': off}, self.settings, {}, way) for off in (False, True, 'unused')]
            self.assertEqual(found, ['both', 'model', 'model'] if searches else ['provider', '', ''])  # both: theirs when the model's own fails

    def test_the_browser_starts_beside_a_gateway_that_runs(self):
        where = browser_start.Place('http://127.0.0.1:9', self.folder / 'profile', chrome='/bin/false')
        with mock.patch.object(browser_start.openclaw_gateway, 'gone', return_value=False), mock.patch.object(browser_start, 'answers', return_value=False), \
                mock.patch.object(browser_start, 'begin') as begun, mock.patch.object(browser_start, 'wait', return_value=True):
            with self.assertRaises(browser_start.Unsure):
                browser_start.ready(where, config={'openclaw_off': True})
            self.assertTrue(browser_start.ready(where, config={'openclaw_off': 'unused'}))
        self.assertEqual(begun.call_count, 1)
        self.assertFalse(browser_owner.here({'openclaw_off': 'unused'}))


class Switch(Here):
    def setUp(self):
        super().setUp()
        self.path = self.folder / 'config.json'
        self.path.write_text(json.dumps(self.config))
        self.enterContext(mock.patch.object(openclaw_cli, 'closed', False))
        self.ran, self.fails, self.gateway, self.app, self.sessions, self.enabled = [], (), 'active', True, [[]], True
        gateway = openclaw_switch.openclaw_gateway
        self.units = self.enterContext(mock.patch.object(gateway, 'units', return_value=[UNIT]))
        self.enterContext(mock.patch.object(gateway, 'show', lambda run=None, name=None: {'ActiveState': self.gateway}))
        self.enterContext(mock.patch.object(openclaw_switch.service, 'restart', self.restart))
        self.enterContext(mock.patch.object(openclaw_switch.service, 'active', lambda run=None: self.app))
        self.enterContext(mock.patch.object(account, 'check', return_value=(True, None)))  # the question each key is asked (test_own_move.py)

    def flag(self):
        return json.loads(self.path.read_text()).get('openclaw_off')

    def restart(self, unit, run):
        self.ran.append(('app', self.flag()))
        return done(int(('app', self.flag()) in self.fails))

    def run_it(self, args, **_):
        """systemctl and the Gateway's own answer about what runs in it (None: it doesn't say)."""
        if 'sessions.list' in args:
            found = self.sessions.pop(0) if len(self.sessions) > 1 else self.sessions[0]
            return done(1) if found is None else done(out=json.dumps({'sessions': [{'key': k} for k in found]}))
        if 'is-enabled' in args:
            return done(out='enabled\n' if self.enabled else 'disabled\n')
        self.ran.append(tuple(args[1:] if 'validate' in args else args[2:]))
        if args[2] in self.fails:
            return done(1)
        self.gateway = {'start': 'active', 'restart': 'active', 'stop': 'inactive'}.get(args[2], self.gateway)
        return done()

    def off(self, **more):
        openclaw_switch.off(self.path, self.run_it, **{'agreed': True, 'sleep': lambda s: None, **more})

    def back(self, **more):
        openclaw_switch.back(self.path, self.run_it, **{'answers': lambda: True, 'sleep': lambda s: None, **more})

    def lean(self, **more):
        with mock.patch.object(openclaw_switch.openclaw_lean, 'settings', lambda found: {**found, 'cron': {'enabled': False}, 'plugins': {'allow': ['openai']}}):
            openclaw_switch.lean(self.path, self.run_it, **{'agreed': True, 'sleep': lambda s: None, 'within': 0, 'answers': lambda: True, **more})

    def unused(self, **more):
        openclaw_switch.unused(self.path, self.run_it, **{'agreed': True, 'sleep': lambda s: None, **more})

    def test_unused_takes_only_our_part_out_and_back_puts_it_in(self):
        self.sql('CREATE TABLE suggestions(id TEXT,status TEXT)')
        self.sql('CREATE TABLE deliveries(suggestion_id TEXT,message_id TEXT,updated_at TEXT,needs_edit INTEGER DEFAULT 0)')
        for name, status, message, at in (('a', 'prepared', '5', '2020'), ('b', 'completed', '6', '2999'), ('c', 'completed', '7', '2020'), ('d', 'prepared', 'web-1', '2999')):
            self.sql('INSERT INTO suggestions VALUES(?,?)', name, status)
            self.sql('INSERT INTO deliveries(suggestion_id,message_id,updated_at) VALUES(?,?,?)', name, message, at)
        self.units.return_value = []  # and without a service that we know
        before = Path(self.config['openclaw_config']).read_bytes()
        with mock.patch('shutil.which', return_value='/x/openclaw'):
            self.unused()
            self.assertEqual(self.ran, [('app', 'unused'), ('install', '--link', '--force', '--accept-capabilities', str(Path(self.config['database']).with_name('openclaw-keep'))), ('enable', 'the-machine-keep'),
                                        ('disable', 'personal-assistant-bridge')])
            self.unused()
            self.assertEqual(len(self.ran), 4)
            for other in (self.off, self.lean):
                self.refused(other, 'openclaw back')
            self.assertTrue(openclaw_switch.state(self.path, self.run_it)['unused'])
            self.assertIn('yours alone', openclaw_switch.after_update(self.path, self.run_it))
            with contextlib.closing(sqlite3.connect(self.config['database'])) as db:
                self.assertEqual([r[0] for r in db.execute('SELECT suggestion_id FROM deliveries WHERE needs_edit=1 ORDER BY 1')], ['a', 'b'])
            self.ran.clear()
            self.back()
        self.assertEqual([r[0] for r in self.ran], ['install', 'enable', 'app'])
        self.as_it_was()
        self.assertEqual(Path(self.config['openclaw_config']).read_bytes(), before)

    def test_unused_that_fails_leaves_all_as_it_was(self):
        self.refused(self.unused, 'Something', check=lambda config: ['Something'])
        self.refused(self.unused, '--yes', agreed=False)
        with mock.patch('shutil.which', return_value='/x/openclaw'):
            for fails, words in ((('disable',), 'did not let go'), ((('app', 'unused'),), 'did not start again')):
                self.fails = fails
                self.refused(self.unused, words)
                self.as_it_was()
        self.fails = ()
        self.off()
        self.refused(self.unused, 'openclaw back')

    def test_unused_that_was_cut_off_is_finished_or_undone(self):
        with mock.patch('shutil.which', return_value='/x/openclaw'):
            for then in (self.unused, self.back):
                with mock.patch.object(openclaw_switch, 'command', side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
                    self.unused()
                self.assertEqual(openclaw_switch.state(self.path, self.run_it)['unfinished'], 'unused')
                then()
                self.assertIsNone(openclaw_switch.state(self.path, self.run_it)['unfinished'])
                self.back()
                self.as_it_was()
            self.unused()
            self.fails = ('enable',)
            self.refused(self.back, 'did not take')
            self.assertEqual(self.flag(), 'unused')
            self.fails = ()
            self.back()
            self.as_it_was()

    def test_unused_without_an_openclaw_program(self):
        with mock.patch('shutil.which', return_value=None):
            self.unused()
        self.assertEqual(self.ran, [('app', 'unused')])

    def refused(self, call, words, **more):
        with self.assertRaises(openclaw_switch.Refused) as refused:
            call(**more)
        self.assertIn(words, ' '.join(refused.exception.reasons))
        return refused.exception.reasons

    def as_it_was(self):
        self.assertEqual((self.flag(), self.gateway, openclaw_switch.kept(self.path)), (None, 'active', {}))
        self.assertEqual(json.loads(self.path.read_text()), self.config)

    def test_off_and_back(self):
        self.off()
        self.assertEqual(self.ran, [('app', True), ('disable', UNIT), ('stop', UNIT)])
        self.assertTrue(openclaw_switch.kept(self.path)['done'])
        self.ran.clear()
        self.off()
        self.assertEqual(self.ran, [])
        self.back()
        self.assertEqual(self.ran, [('enable', UNIT), ('start', UNIT), ('app', None)])
        self.as_it_was()

    def test_the_unit_it_stopped_starts_again_the_way_it_did_before(self):
        self.enabled = False
        self.off()
        self.units.return_value = ['another-openclaw-gateway.service', UNIT]  # one more since then
        self.back()
        self.assertEqual([r for r in self.ran if r[0] != 'app'], [('stop', UNIT), ('start', UNIT)])

    def test_from_lean_to_off_says_only_what_is_new(self):
        self.enterContext(mock.patch.object(chatgpt_plan, 'takes', return_value=True))
        self.assertNotIn('plan is used', ' '.join(self.refused(self.lean, '--yes', agreed=False)))
        self.lean()
        self.assertEqual(self.refused(self.off, 'plan is used', agreed=False)[1:],
                         ['How much of your ChatGPT plan is used is no longer shown. The Machine still waits when it is used up.'])

    def test_refused_while_needed_changes_nothing(self):
        self.assertEqual(self.refused(self.off, 'Something', check=lambda config: ['Something needs it.']), ['Something needs it.'])
        self.units.return_value = [UNIT, 'openclaw-gateway-two.service']
        self.refused(self.off, 'openclaw-gateway-two.service, ' + UNIT)
        self.units.return_value = []
        self.refused(self.off, 'background service')
        self.assertEqual(self.ran, [])
        self.as_it_was()

    def test_what_does_less_is_said_before_anything_changes(self):
        self.assertEqual(self.refused(self.off, '--yes', agreed=False)[1:], openclaw_switch.less(self.config))
        self.sessions = [None]
        self.assertIn(openclaw_switch.UNSAID, self.refused(self.off, '--yes', agreed=False))
        self.assertEqual(self.ran, [])

    def test_a_chat_in_openclaw_itself_is_never_cut_off(self):
        self.sessions = [['agent:main:main']]
        self.refused(self.off, 'still working')
        self.assertEqual(self.ran, [])
        self.sessions = [[], ['agent:main:main']]  # it began while the app started again
        self.refused(self.off, 'still working')
        self.as_it_was()

    def test_a_step_that_fails_puts_it_all_back(self):
        for fails, words in ((('disable',), 'could not be stopped'), ((('app', True),), 'did not start again')):
            with self.subTest(words):
                self.fails = fails
                self.refused(self.off, words)
                self.as_it_was()

    def test_one_that_was_cut_off_is_finished_by_the_next(self):
        with mock.patch.object(openclaw_switch, 'gateway', side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
            self.off()
        self.assertEqual((self.flag(), self.gateway), (True, 'active'))
        self.assertEqual(openclaw_switch.state(self.path, self.run_it)['unfinished'], 'off')
        self.off(check=lambda config: ['Not asked again.'])
        self.assertEqual((self.gateway, openclaw_switch.state(self.path, self.run_it)['unfinished']), ('inactive', None))
        self.fails = (('app', None),)
        self.refused(self.back, 'did not start')
        self.assertEqual(openclaw_switch.state(self.path, self.run_it)['unfinished'], 'back')
        self.fails = ()
        self.back()
        self.as_it_was()

    def test_back_waits_until_the_gateway_answers(self):
        self.off()
        self.refused(self.back, 'doesn’t answer yet', answers=lambda: False, within=0)
        self.assertTrue(self.flag())
        self.off()  # and off again after that
        self.assertEqual(self.gateway, 'inactive')

    def test_the_apps_own_reader_of_the_bot_stops_before_the_gateway_starts(self):
        self.off()
        self.ran.clear()
        with mock.patch.object(openclaw_switch, 'own_bot', return_value=True), mock.patch.object(openclaw_switch.service, 'stop', lambda run: self.ran.append('stop')), \
                mock.patch.object(openclaw_switch.service, 'start', lambda run: self.ran.append('start')):
            self.back()
        self.assertEqual(self.ran, ['stop', ('enable', UNIT), ('start', UNIT), 'start', ('app', None)])

    def own_browser(self):
        """A computer of the owner's own, where OpenClaw starts the browser."""
        self.settings['browser'] = {}
        self.write_settings()
        self.enterContext(mock.patch.object(browser_start, 'can', return_value=True))
        self.enterContext(mock.patch.object(openclaw_switch.service, 'stop', lambda run: self.ran.append('stop')))
        self.enterContext(mock.patch.object(openclaw_switch.service, 'start', lambda run: self.ran.append('start')))

    def test_our_browser_closes_before_the_gateway_starts(self):
        self.own_browser()
        self.off()
        self.ran.clear()
        with mock.patch.object(browser_start, 'let_go', side_effect=lambda where: self.ran.append('closed') or True):
            self.back()
        self.assertEqual(self.ran, ['stop', 'closed', ('enable', UNIT), ('start', UNIT), 'start', ('app', None)])

    def test_a_browser_that_does_not_close_keeps_openclaw_off(self):
        self.own_browser()
        self.off()
        self.ran.clear()
        with mock.patch.object(browser_start, 'let_go', return_value=False):
            self.refused(self.back, 'didn’t close')
        self.assertEqual((self.ran, self.flag(), self.gateway), (['stop', 'start'], True, 'inactive'))

    def openclaw(self):
        return Path(self.config['openclaw_config'])

    def test_lean_and_back_leaves_openclaws_file_as_it_was(self):
        text = '// mine\n' + json.dumps({**self.settings, 'channels': {'telegram': {'enabled': True, 'botToken': 'made-up'}}})
        self.openclaw().write_text(text)
        self.lean(check=lambda config: [])
        self.assertEqual(self.ran, [('app', 'lean'), ('config', 'validate'), ('enable', UNIT), ('restart', UNIT)])
        given = json.loads(self.openclaw().read_text())
        self.assertEqual((given['cron'], given['channels']['telegram']), ({'enabled': False}, {'enabled': False, 'botToken': 'made-up'}))
        self.back()
        self.assertEqual((self.openclaw().read_text(), self.flag()), (text, None))
        self.assertEqual(sorted(p.name for p in self.folder.glob('openclaw.json*')), ['openclaw.json'])

    def test_each_plugin_is_on_or_off_again_as_it_was(self):
        entries = {'said-nothing': {'config': {'a': 1}}, 'was-on': {'enabled': True}, 'was-off': {'enabled': False}, 'browser': {'enabled': True}}
        self.settings['plugins'] = {'entries': entries}
        self.write_settings()
        for changed in (False, True):  # the file as lean wrote it, and one that was changed since
            with self.subTest(changed=changed):
                openclaw_switch.lean(self.path, self.run_it, agreed=True, sleep=lambda s: None, within=0, answers=lambda: True)
                now = json.loads(self.openclaw().read_text())
                self.assertEqual([now['plugins']['entries'][name]['enabled'] for name in entries], [False, False, False, True])
                if changed:
                    self.openclaw().write_text(json.dumps({**now, 'mine': 1}))
                self.back()
                self.assertEqual(json.loads(self.openclaw().read_text())['plugins'], {'entries': entries})

    def test_what_was_changed_while_lean_stays(self):
        self.settings['cron'] = {'enabled': True, 'retention': 3}
        self.write_settings()
        self.lean()
        now = json.loads(self.openclaw().read_text())
        now['agents']['defaults']['model'] = 'included/another'
        now['plugins']['allow'] = ['openai', 'mine']
        self.openclaw().write_text(json.dumps(now))
        self.off()
        self.assertEqual(self.gateway, 'inactive')
        found = json.loads(self.openclaw().read_text())
        self.assertEqual((found['cron'], found['plugins'], found['agents']['defaults']['model'], self.flag()),
                         ({'enabled': True, 'retention': 3}, {'allow': ['openai', 'mine']}, 'included/another', True))

    def test_lean_that_openclaw_refuses_or_that_does_not_answer_puts_it_all_back(self):
        before = self.openclaw().read_text()
        for fails, answers, words in ((('validate',), True, 'doesn’t accept'), ((), False, 'doesn’t answer yet')):
            self.fails = fails
            self.refused(self.lean, words, answers=lambda: answers)
            self.assertEqual((self.openclaw().read_text(), self.ran[-2:]), (before, [('restart', UNIT), ('app', None)]))
            self.as_it_was()

    def test_lean_from_off_and_a_failure_goes_back_to_off(self):
        self.off()
        self.fails = ('validate',)
        self.refused(self.lean, 'doesn’t accept')
        self.assertEqual((self.flag(), self.gateway, openclaw_switch.kept(self.path)['to']), (True, 'inactive', 'off'))
        self.fails = ()
        self.lean()
        self.assertEqual((self.flag(), self.gateway), ('lean', 'active'))

    def test_a_lean_that_was_cut_off_is_finished_and_back_still_has_the_first_settings(self):
        before = self.openclaw().read_text()
        with mock.patch.object(openclaw_switch, 'begin', side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
            self.lean()
        self.assertEqual(openclaw_switch.state(self.path, self.run_it)['unfinished'], 'lean')
        self.lean()
        self.back()
        self.assertEqual(self.openclaw().read_text(), before)
        self.as_it_was()

    def test_lean_takes_the_sign_in_that_goes_through_openclaw(self):
        needs = openclaw_switch.needs(self.config)
        self.assertEqual(needs, [])
        with mock.patch('machine.engine.route.route', return_value=SimpleNamespace(kind=lambda: 'openclaw')), \
                mock.patch.object(owner_settings, 'of', return_value=SimpleNamespace(keeps=lambda tools: (), search='')):
            self.assertIn('with your sign-in', ' '.join(openclaw_switch.needs(self.config)))
            self.assertEqual(openclaw_switch.needs(self.config, lean=True), [])
            self.assertTrue(openclaw_switch.state(self.path, self.run_it)['can_lean'])
        self.assertFalse(openclaw_switch.state(self.path, self.run_it)['can_lean'])

    def test_lean_waits_for_a_run_before_it_ends(self):
        self.lean()
        self.sql("INSERT INTO review_runs(run_id,status,updated_at) VALUES('one','running','2999-01-01T00:00:00+00:00')")
        self.refused(self.back, 'Work is going on')
        self.assertEqual(self.flag(), 'lean')
        self.sql("UPDATE review_runs SET updated_at='2020-01-01T00:00:00+00:00'")  # cut off long ago: it holds nothing back
        self.back()
        self.assertFalse(self.flag())

    def test_an_app_update_starts_a_lean_gateway_again_only_for_new_files_of_ours(self):
        self.lean()
        self.ran.clear()
        self.assertIn('left as it is', openclaw_switch.after_update(self.path, self.run_it))
        self.assertEqual(self.ran, [])
        with mock.patch.object(openclaw_switch.bridge_wait, 'files', lambda root: 'new'), mock.patch.object(openclaw_switch.openclaw_gateway, 'accepts', return_value=True):
            self.assertIn('started again', openclaw_switch.after_update(self.path, self.run_it))
            self.assertEqual(self.ran, [('enable', UNIT), ('restart', UNIT)])
            self.assertIn('left as it is', openclaw_switch.after_update(self.path, self.run_it))

    def follow(self, want, **more):
        with mock.patch.object(openclaw_switch.openclaw_lean, 'settings', lambda found: {**found, 'cron': {'enabled': False}}):
            return openclaw_switch.follow(self.path, want, self.run_it, **{'answers': lambda: True, 'sleep': lambda s: None, 'within': 0, **more})

    def ai(self, name):
        """The owner's AI now: 'key' (our engine does it), 'plan' (only with OpenClaw's ChatGPT sign-in) or 'none' (it can't)."""
        way = {'key': SimpleNamespace(kind=lambda: 'included'), 'plan': SimpleNamespace(kind=lambda: 'openclaw'), 'none': None}[name]
        self.enterContext(mock.patch('machine.engine.route.route', return_value=way))
        self.enterContext(mock.patch.object(owner_settings, 'of', lambda *a: SimpleNamespace(keeps=lambda tools: (), search='')))

    def needed(self):
        """Something else than the AI needs OpenClaw since."""
        self.enterContext(mock.patch.object(openclaw_switch, 'own_use', lambda config, lean=False: ['A job of yours runs there.']))

    def test_told_off_it_goes_off_and_back_when_told_so(self):
        found = self.follow('off')
        self.assertEqual((found['is'], found['why'], found['changed'], found['gateway']), ('off', [], True, 'inactive'))
        self.assertEqual(json.loads(self.path.read_text())['openclaw_want'], 'off')
        self.ran.clear()
        self.assertFalse(self.follow('off')['changed'])
        self.assertEqual(self.ran, [])  # asked again and again: nothing starts anew
        self.assertEqual(self.follow('on')['is'], 'on')
        self.as_it_was()

    def test_an_ai_that_stops_working_never_brings_openclaw_back_once_it_is_off(self):
        self.follow('off')
        self.ran.clear()
        for ai in ('none', 'plan', 'key'):
            self.ai(ai)
            found = self.follow('off')
            self.assertEqual((found['is'], found['why'], self.gateway, self.ran), ('off', [], 'inactive', []))
        self.path.write_text(json.dumps({**json.loads(self.path.read_text()), 'own_loop': False}))  # our own way back
        self.assertEqual((self.follow('off')['is'], self.gateway), ('on', 'active'))

    def test_before_it_is_off_the_ai_says_how_far_it_goes(self):
        for ai, is_, gateway in (('plan', 'lean', 'active'), ('none', 'on', 'active'), ('plan', 'lean', 'active'), ('none', 'on', 'active'), ('key', 'off', 'inactive')):
            with self.subTest(ai):
                self.ai(ai)
                found = self.follow('off')
                self.assertEqual((found['is'], self.gateway, bool(found['why'])), (is_, gateway, is_ != 'off'), found)

    def test_with_a_chatgpt_sign_in_of_our_own_to_come_it_never_goes_lean(self):
        self.path.write_text(json.dumps({**json.loads(self.path.read_text()), 'chatgpt_own_moves': True}))
        self.ai('plan')  # only OpenClaw's
        found = self.follow('off')
        self.assertEqual((found['is'], self.gateway, bool(found['why']), found['chatgpt_ready']), ('on', 'active', True, False))
        self.ai('key')
        self.assertEqual(self.follow('off')['is'], 'off')
        self.ai('none')  # it ended
        self.assertEqual((self.follow('off')['is'], self.gateway), ('off', 'inactive'))

    def test_it_stays_on_while_family_asks_this_machine(self):
        with mock.patch.object(openclaw_switch, 'family_asks', return_value=True):
            found = self.follow('off')
            self.assertEqual((found['is'], found['why'], self.gateway), ('on', [openclaw_switch.FAMILY], 'active'))
        self.assertEqual(self.follow('off')['is'], 'off')

    def test_a_gateway_that_just_came_back_gets_a_moment_before_lean_counts_as_refused(self):
        self.follow('off')
        self.ai('plan')
        self.enterContext(mock.patch.object(openclaw_switch, 'own_use', lambda config, lean=False: [] if lean else ['A job of yours runs there.']))
        whole, answers = openclaw_switch.engine, [['not yet'], ['not yet']]
        with mock.patch.object(openclaw_switch, 'engine', lambda config, lean=False, unused=False, untried=True: answers.pop(0) if lean and answers else whole(config, lean)):
            self.assertEqual(self.follow('off')['is'], 'lean')

    def test_what_cannot_be_off_stays_on_and_says_why(self):
        self.ai('none')
        found = self.follow('off')
        self.assertEqual((found['is'], found['changed'], found['undone'], self.ran), ('on', False, False, []))
        self.assertIn('can’t use', ' '.join(found['why']))

    def test_a_look_says_what_would_keep_it_on_and_changes_nothing(self):
        found = self.follow('on', act=False)
        self.assertEqual((found['is'], found['needs'], self.ran), ('on', [], []))
        with mock.patch.object(openclaw_switch, 'family_asks', return_value=True), mock.patch.object(openclaw_switch, 'signed_in_there', return_value=['Notes']):
            said = self.follow('on', act=False)['needs']
        self.assertEqual(said, ['The owner first signs in to these for The Machine, under Connections, Sign-ins: Notes.', openclaw_switch.FAMILY])
        del self.config['own_loop']  # not on our engine yet: still what would be left once it is
        self.assertEqual(self.follow('on', act=False)['needs'], [])
        self.config['own_loop'] = True
        self.assertNotIn('needs', self.follow('off'))
        self.assertNotIn('needs', self.follow('off', act=False))

    def test_a_moment_without_an_answer_changes_nothing(self):
        self.follow('off')
        with mock.patch.object(openclaw_switch, 'engine', side_effect=[['not now'], []]):
            self.assertEqual(self.follow('off')['is'], 'off')

    def test_a_try_that_failed_is_told_apart_and_leaves_openclaw_on(self):
        self.fails = ('stop',)
        found = self.follow('off')
        self.assertEqual((found['is'], found['undone'], found['changed']), ('on', True, False))

    def test_work_that_waits_for_openclaw_does_not_keep_it_away(self):
        self.follow('off')
        self.needed()
        self.sql("INSERT INTO preparations(status,created_at) VALUES('running','2026-01-01T00:00:00+00:00')")
        self.assertEqual(self.follow('off')['is'], 'off')  # a run that goes on ends first
        self.sql("UPDATE preparations SET status='starting',error='openclaw_unavailable'")
        self.sql("INSERT INTO review_runs VALUES('one','recovering','2999-01-01T00:00:00+00:00','openclaw_unavailable','2026-01-01T00:00:00+00:00')")
        self.assertEqual(self.follow('off')['is'], 'on')

    def test_forced_back_does_not_wait_for_what_runs(self):
        self.follow('off')
        self.sql("INSERT INTO preparations(status) VALUES('running')")
        self.assertEqual(self.follow('on')['is'], 'off')
        self.assertEqual(self.follow('on', force=True)['is'], 'on')

    def test_a_gateway_somebody_started_stops_again(self):
        self.follow('off')
        self.gateway = 'active'
        self.assertEqual((self.follow('off')['gateway'], self.gateway), ('inactive', 'inactive'))

    def test_a_switch_cut_off_halfway_is_finished_first(self):
        with mock.patch.object(openclaw_switch, 'gateway', side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
            self.follow('off')
        self.assertEqual((self.follow('off')['is'], self.gateway), ('off', 'inactive'))
        with mock.patch.object(openclaw_switch, 'begin', side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
            self.follow('on')
        self.assertEqual((self.follow('on')['is'], self.gateway), ('on', 'active'))

    def test_a_gateway_that_does_not_start_is_left_when_nothing_needs_it(self):
        self.follow('off')
        found = self.follow('on', answers=lambda: False)  # for a new AI, say
        self.assertEqual((found['is'], found['unfinished']), ('off', 'back'))
        self.assertIn('doesn’t answer yet', found['why'][0])
        self.ran.clear()
        found = self.follow('off', answers=lambda: False)
        self.assertEqual((found['is'], found['unfinished'], found['why'], self.gateway), ('off', None, [], 'inactive'))
        self.assertNotIn('app', [ran[0] for ran in self.ran])  # it works on meanwhile
        self.ran.clear()
        self.assertEqual((self.follow('off')['is'], self.ran), ('off', []))
        self.assertEqual(self.follow('on')['is'], 'on')
        self.as_it_was()

    def test_a_gateway_that_does_not_start_is_tried_again_while_work_needs_it(self):
        self.follow('off')
        self.needed()
        stops = self.enterContext(mock.patch.object(openclaw_switch.service, 'stop', return_value=done()))
        self.enterContext(mock.patch.object(openclaw_switch.service, 'start', return_value=done()))
        self.enterContext(mock.patch.object(openclaw_switch, 'own_bot', return_value=True))
        self.enterContext(mock.patch.object(openclaw_switch, 'browser_closed', return_value=True))
        for _ in range(3):
            found = self.follow('off', answers=lambda: False)
            self.assertEqual((found['is'], found['unfinished']), ('off', 'back'))
        self.assertEqual(stops.call_count, 1)  # The Machine itself isn't stopped again and again for it
        self.assertEqual(self.follow('off')['is'], 'on')

    def test_someone_new_who_picks_chatgpt_signs_in_after_openclaw_went_off(self):
        """No AI yet: OpenClaw goes off only where the hosting service says that their ChatGPT sign-in comes next, and it stays off."""
        del self.settings['agents'], self.settings['models']
        self.write_settings()
        self.assertEqual([self.follow('off')[k] for k in ('is', 'why')], ['on', ['No AI is chosen yet.']])
        self.path.write_text(json.dumps({**json.loads(self.path.read_text()), 'chatgpt_own_moves': True, 'manage_url': 'https://cloud.example.com'}))
        self.assertEqual([self.follow('off')[k] for k in ('is', 'why')], ['off', []])
        self.path.write_text(json.dumps({k: v for k, v in json.loads(self.path.read_text()).items() if k != 'chatgpt_own_moves'}))
        self.assertEqual(self.follow('off')['is'], 'off')
        config = json.loads(self.path.read_text())
        self.assertTrue(openclaw_off.can_choose(config))
        own_move.along(str(self.path), config)  # what the agent does before the sign-in: nothing to take along
        self.assertEqual((openclaw_off.ours(config), models.openclaw_model(config), self.follow('off')['is']), (True, None, 'off'))

    def test_a_new_model_is_tried_before_openclaw_would_come_back_for_it(self):
        self.follow('off')
        self.ran.clear()
        tried = []
        with mock.patch.object(openclaw_switch, 'proves', side_effect=lambda config: tried.append(1) or []), \
                mock.patch.object(openclaw_switch, 'engine', lambda *a: [] if tried else ['hasn’t tried it yet']):
            self.assertEqual(self.follow('off')['is'], 'off')
        self.assertEqual(self.ran, [])

    def test_back_from_unused_waits_for_a_gateway_that_runs(self):
        self.path.write_text(json.dumps({**self.config, 'openclaw_off': 'unused'}))
        with mock.patch.object(openclaw_switch.openclaw_gateway, 'running', return_value=False), self.assertRaisesRegex(openclaw_switch.Refused, 'isn’t running'):
            self.back()
        self.assertEqual((self.flag(), self.ran), ('unused', []))

    def test_the_bridge_goes_out_of_the_openclaw_whose_settings_we_read(self):
        run = mock.Mock()
        openclaw_switch.command({'openclaw_config': '/x/own.json', 'openclaw_state': '/x/state/openclaw.sqlite'}, run, 'plugins', 'disable', 'b')
        env = run.call_args.kwargs['env']
        self.assertEqual((env['OPENCLAW_CONFIG_PATH'], env['OPENCLAW_STATE_DIR']), ('/x/own.json', '/x'))
        openclaw_switch.command({}, run, 'plugins', 'disable', 'b')
        self.assertNotIn('env', run.call_args.kwargs)

    def test_jobs_that_a_rebuild_has_yet_to_switch_on_hold_it_up(self):
        with mock.patch.object(openclaw_switch.memory_rebuild, 'holding', return_value=None), \
                mock.patch.object(openclaw_switch.memory_rebuild, 'read_state', return_value={'closed': 1, 'jobs': ['a']}):
            self.assertIn('rebuilding its memory', openclaw_switch.rebuilding(self.config)[0])

    def test_an_openclaw_the_owner_keeps_is_never_followed(self):
        config = {**self.config, 'openclaw_off': 'unused'}
        self.path.write_text(json.dumps(config))
        for want in ('off', 'lean', 'on'):
            found = self.follow(want)
            self.assertEqual((found['is'], found['changed'], self.ran, json.loads(self.path.read_text())), ('unused', False, [], config))
            self.assertIn('for themselves', found['why'][0])

    def test_a_machine_that_never_had_openclaw_has_nothing_to_switch(self):
        config = {**self.config, 'openclaw_off': 'never', 'openclaw_want': 'off'}
        self.path.write_text(json.dumps(config))
        self.assertEqual([self.follow(want)['is'] for want in ('off', 'lean', 'on')], ['never'] * 3)
        for switch in (self.off, self.lean, self.unused, self.back):
            with self.assertRaisesRegex(openclaw_switch.Refused, 'never on this Machine'):
                switch()
        self.assertEqual((self.ran, json.loads(self.path.read_text())), ([], config))
        found = openclaw_switch.state(self.path, self.run_it)
        self.assertEqual((found['never'], found['off'], found['needs'], found['less']), (True, False, [], []))
        self.assertFalse(openclaw_off.followed(config))
        self.assertFalse(openclaw_off.followed({**config, 'openclaw_off': 'unused'}))

    def test_told_off_it_waits_until_the_owners_tools_have_a_sign_in_of_ours(self):
        self.settings['mcp'] = {'servers': {'notes': {'url': 'https://mcp.example.com', 'auth': 'oauth'}}}
        self.write_settings()
        found = self.follow('off')
        self.assertEqual((found['is'], self.ran), ('on', []))
        self.assertIn('notes', found['why'][0])
        with mock.patch.object(openclaw_switch.tool_sign_in, 'status', return_value={'notes': 'ok'}):
            self.assertEqual(self.follow('off')['is'], 'off')

    def test_only_a_look_changes_nothing(self):
        self.assertEqual((self.follow('off', act=False)['is'], self.ran, json.loads(self.path.read_text())), ('on', [], self.config))

    def test_off_it_asks_openclaw_nothing_until_it_goes_back(self):
        gate = openclaw_switch.openclaw_cli
        self.addCleanup(setattr, gate, 'closed', gate.closed)
        self.follow('off')
        self.ran.clear()
        for act in (False, True):  # the look every few minutes
            gate.closed = False
            self.follow('off', act=act)
            self.assertTrue(gate.closed)
        self.assertEqual([ran for ran in self.ran if any(Path(str(word)).name == 'openclaw' for word in ran)], [])
        self.assertEqual(self.follow('on')['is'], 'on')
        self.assertFalse(gate.closed)


class Waiting(Here):
    NOW = dt.datetime(2026, 12, 24, 12, tzinfo=dt.timezone.utc)

    def oldest(self):
        return waiting_work.oldest(self.config, self.NOW)

    def test_a_to_do_nobody_can_start(self):
        self.assertIsNone(self.oldest())
        at = '2026-12-24T11:%s:00+00:00'
        self.sql('CREATE TABLE decisions(id TEXT,choice TEXT)')
        self.sql("INSERT INTO decisions VALUES('mine','accept'),('ahead','prepare_ahead')")
        add = lambda **row: self.sql(f"INSERT INTO preparations({','.join(row)}) VALUES({','.join('?' * len(row))})", *row.values())  # noqa: E731
        add(status='queued', decision_id='ahead', created_at=at % 10, updated_at=at % 10)  # prepared ahead: it has time
        add(status='queued', decision_id='mine', created_at=at % 11, updated_at=at % 11, error='usage_limited', retry_at='2026-12-24T15:00:00+00:00')
        add(status='blocked', error='runtime_timeout', updated_at=at % 12)
        self.assertIsNone(self.oldest())
        add(status='starting', error='openclaw_unavailable', created_at=at % 40, updated_at=at % 59)
        self.assertEqual(self.oldest(), {'what': 'to-do', 'since': at % 40, 'count': 1})
        add(status='blocked', error='engine_cannot', created_at=at % 10, updated_at=at % 30)
        add(status='queued', decision_id='mine', created_at=at % 20, updated_at=at % 20)
        self.assertEqual(self.oldest(), {'what': 'to-do', 'since': at % 20, 'count': 3})
        add(status='running', created_at=at % 50, updated_at=at % 50)  # it is being worked through: the queued one has its turn next
        self.assertEqual(self.oldest()['since'], at % 30)

    def test_a_review_that_cannot_start_and_one_that_never_comes(self):
        self.sql("INSERT INTO review_runs VALUES('one','recovering','2026-12-24T11:59:00+00:00','openclaw_unavailable','2026-12-24T11:00:00+00:00')")
        self.assertEqual(self.oldest()['what'], 'review')
        self.sql('DELETE FROM review_runs')
        self.sql('CREATE TABLE events(id TEXT)')
        self.sql('CREATE TABLE milestones(name TEXT,at TEXT,detail TEXT)')
        self.config['review_worker'] = {'enabled': True}
        due = dt.datetime(2026, 12, 24, 11, 30, tzinfo=dt.timezone.utc)
        said = {'window': None, 'until': None, 'since': None, 'checked_at': '2026-12-24T11:55:00+00:00'}
        with mock.patch('machine.store.review_wait.hold', return_value=due), mock.patch('machine.store.review_pause.report', side_effect=lambda db: said):
            self.assertEqual(self.oldest(), {'what': 'review', 'since': due.isoformat(), 'count': 1})
            for said in ({**said, 'window': 'limit'}, {**said, 'checked_at': '2026-12-24T09:00:00+00:00'}, None):
                self.assertIsNone(self.oldest(), said)

    def test_with_protected_messages_a_review_is_late_only_after_the_longer_wait(self):
        # Read here without the key, a newsletter looked like a person's message, and its review late after 15 minutes
        self.sql('CREATE TABLE events(id INTEGER,kind TEXT,title TEXT,metadata TEXT,deleted INTEGER,ingested_at TEXT,analyzed_version INTEGER,version INTEGER,'
                 'deferrals INTEGER,account_id TEXT)')
        self.sql('CREATE TABLE milestones(name TEXT,at TEXT,detail TEXT)')
        self.config.update(review_worker={'enabled': True}, accounts=[{'id': 'mail', 'service': 'gmail'}])
        said = {'window': None, 'until': None, 'since': None, 'checked_at': '2026-12-24T11:55:00+00:00'}
        news, person = json.dumps({'from': 'News <news@example.com>', 'list_id': 'news'}), json.dumps({'from': 'Ann <ann@example.com>'})

        def since(metadata):
            self.sql('DELETE FROM events')
            self.sql("INSERT INTO events VALUES(1,'gmail.message','Hello',?,0,'2026-12-24T11:00:00+00:00',0,1,0,'mail')", metadata)
            with mock.patch('machine.store.review_pause.report', return_value=said):
                return (self.oldest() or {}).get('since')
        self.assertEqual((since(person), since(news)), ('2026-12-24T11:15:00+00:00', '2026-12-24T11:45:00+00:00'))
        self.sql('CREATE TRIGGER mc_test AFTER DELETE ON milestones BEGIN SELECT 1; END')  # what a protected database has
        self.assertEqual(since(json.dumps({'from': 'sealed'})), '2026-12-24T11:45:00+00:00')

    def test_a_routine_that_waits_by_design_does_not_count(self):
        self.sql('CREATE TABLE IF NOT EXISTS milestones(name TEXT PRIMARY KEY,at TEXT,detail TEXT)')
        self.sql('CREATE TABLE IF NOT EXISTS routine_runs(id TEXT,state TEXT,started_at TEXT,finished_at TEXT,admitted_at TEXT,retry_at TEXT,error TEXT)')
        due, said = '2026-12-24T11:%s:00+00:00', lambda at, **more: (at, json.dumps(more))
        self.sql("INSERT INTO routine_runs(id,state,started_at) VALUES('a','running',?)", due % 10)
        self.assertEqual(self.oldest(), {'what': 'routine', 'since': due % 10, 'count': 1})
        self.sql("INSERT INTO milestones VALUES('routine_pause','','')")
        for window in ('5h', 'limit', 'busy', 'gap'):
            self.sql("UPDATE milestones SET at=?,detail=? WHERE name='routine_pause'", *said(due % 50, window=window))
            self.assertIsNone(self.oldest(), window)
        self.sql("UPDATE milestones SET at=?,detail=? WHERE name='routine_pause'", *said(due % 50, window=None, free_since=due % 40))
        self.assertEqual(self.oldest()['since'], due % 40)  # counted from when it could go
        self.sql("UPDATE milestones SET at=?,detail=? WHERE name='routine_pause'", *said(due % 30, window='5h'))  # the worker stopped looking
        self.assertEqual(self.oldest()['since'], due % 10)

    def test_a_database_that_cannot_be_read_says_so(self):
        self.assertEqual(waiting_work.oldest({'database': str(self.folder / 'gone' / 'x')})['what'], 'unread')


class WhileOff(Here):
    def setUp(self):
        super().setUp()
        self.config[openclaw_off.FLAG] = True
        self.enterContext(mock.patch.object(openclaw_cli, 'closed', True))
        self.started = self.enterContext(mock.patch.object(openclaw_cli.subprocess, 'run', side_effect=AssertionError('something was started')))
        models._model_ready.clear()

    def test_the_engine_from_before_works_on_when_the_new_one_could_not_be_fetched(self):
        folder = release.folder(self.config)
        folder.mkdir()
        (folder / 'the-machine-engine-before').write_text('made up')
        with mock.patch.object(release, 'named', return_value=folder / 'the-machine-engine-new'):
            self.assertEqual(host.program(self.config).name, 'the-machine-engine-before')
            self.assertEqual(host.program({**self.config, 'openclaw_off': False}).name, 'the-machine-engine-new')
        self.assertTrue(release.still(host.program(self.config), print))
        self.engine_starts.return_value = False
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertFalse(release.still(host.program(self.config), print))

    def test_the_picker_offers_only_what_a_run_can_use(self):
        rows = [{'provider': 'included', 'id': 'gpt-6-luna', 'available': True}, {'provider': 'someone', 'id': 'their-model', 'available': True}]
        with mock.patch.object(account, 'listing', return_value={'models': rows}):
            self.assertEqual([m['ref'] for m in chat_model.read_catalog(self.config)], ['included/gpt-6-luna'])

    def test_no_openclaw_command_starts(self):
        for run in (openclaw_cli.run, openclaw_cli.try_run, openclaw_cli.run_any):
            with self.assertRaises(OSError):
                run(['/home/x/.local/bin/openclaw', 'models', 'status'], timeout=5)

    def test_the_skills_list_stays_as_last_read(self):
        from machine.skills import core
        catalog = core.Catalog(self.config, run=mock.Mock(side_effect=AssertionError('asked OpenClaw')))
        with mock.patch.object(openclaw_cli, 'closed', True), self.assertNoLogs('personal-assistant', 'WARNING'):
            catalog.raw, catalog.at = [], 1.0  # read long ago
            found = catalog.view([], wait=False)
        self.assertEqual((found['error'], found['checked_at'], 'updating' in found), ('', '1970-01-01T00:00:01+00:00', False))

    def test_a_one_shot_call_ends_instead_of_going_to_openclaw(self):
        self.config['own_loop'] = False  # so that none of our ways takes it
        with mock.patch.object(model_service, 'service', side_effect=AssertionError('the Gateway helper')), self.assertRaises(help_chat.Unavailable):
            model_service.run(self.config, 'Which day is it?')

    def test_the_check_whether_the_ai_works_asks_our_engine(self):
        with mock.patch.object(account, 'check', return_value=(False, 'Usage limit reached.')) as asked:
            self.assertEqual(model_check.probe(self.config), (False, 'Usage limit reached.'))
        asked.assert_called_once_with(self.config, 'included/gpt-6-luna')
        with mock.patch.object(account, 'check', return_value=(True, None)):
            self.assertEqual(model_check.probe(self.config), (True, None))
            self.assertTrue(model_fallback.probe(self.config, 'included/gpt-6-luna'))
        self.assertTrue(model_check.warm_up(self.config)[0])

    def test_the_check_on_a_chatgpt_plan_goes_the_plans_own_way(self):
        with mock.patch.object(chatgpt_plan, 'takes', return_value=True), mock.patch.object(chatgpt_plan, 'run', return_value='OK') as asked:
            with mock.patch.object(own_chatgpt, 'access', return_value=('made-up', 'client')):
                self.assertEqual(model_check.probe(self.config, 'openai/gpt-6.1-sol'), (True, None))
            self.assertIn('model_check', asked.call_args.args)
            self.assertFalse(asked.call_args.args[-1])  # by itself: never as the owner's own question
            asked.reset_mock()
            with mock.patch.object(own_chatgpt, 'access', side_effect=own_chatgpt.Refused('no_background')):
                found = model_check.probe(self.config, 'openai/gpt-6.1-sol')
            self.assertTrue(model_check.unreached({'ok': found[0], 'error': found[1]}))
            asked.assert_not_called()
            for ended, config, words in ((True, self.config, True), (False, self.config, False), (True, {**self.config, 'openclaw_off': 'lean'}, False)):
                with mock.patch.object(own_chatgpt, 'access', side_effect=own_chatgpt.Refused('signed_out')), mock.patch.object(own_chatgpt, 'status', return_value={'ended': ended}), \
                        mock.patch('model_service.run', side_effect=help_chat.Unavailable('Not now.')):
                    ok, error = model_check.probe(config, 'openai/gpt-6.1-sol')
                found = {'model': 'openai/gpt-6.1-sol', 'ok': ok, 'error': error}
                self.assertEqual(model_check.oauth_signed_out(config, found, 'openai/gpt-6.1-sol'), 'chatgpt' if words else None)
        self.assertIn('model_check', chatgpt_plan.OWN)

    def test_whether_a_model_can_run_is_read_from_the_settings(self):
        with mock.patch.object(models, 'main_model', return_value='included/gpt-6-luna'):
            self.assertTrue(models.model_ready(self.config))
        models._model_ready.clear()
        with mock.patch.object(models, 'main_model', return_value='someone/their-model'):
            self.assertFalse(models.model_ready(self.config))

    def test_the_model_list_comes_from_the_providers(self):
        with mock.patch.object(account, 'listing', return_value={'models': [account.row('included', 'gpt-6-luna', 'Luna')]}):
            self.assertEqual([m['ref'] for m in chat_model.read_catalog(self.config)], ['included/gpt-6-luna'])

    def test_talk_searches_our_own_index(self):
        store = Store(self.folder / 'full.sqlite')
        workspace = self.folder / 'workspace'
        workspace.mkdir()
        (workspace / 'MEMORY.md').write_text('The oak chairs go to the shop in Ghent.')
        self.config['openclaw_workspace'] = str(workspace)
        while recall_index.step(store.connect, workspace, False):
            pass
        app = SimpleNamespace(config=self.config, store=store)
        found = talk.TalkApp.memory_search(app, {'query': 'oak chairs', 'max_results': 5})
        self.assertEqual([(r['source'], r['at']) for r in found['results']], [('memory', None)])
        self.assertIn('Ghent', found['results'][0]['text'])

    def test_talk_live_and_an_older_chat_say_it_is_not_there(self):
        self.assertEqual(talk_live.Talk(self.config, runner=self.started).helper({}, {})['error'], 'unavailable')
        self.assertEqual(card_chat.CardChatApp.card_chat_gateway(SimpleNamespace(config=self.config), {}), {'error': 'unavailable'})

    def test_an_app_update_leaves_openclaw_alone(self):
        paths = SimpleNamespace(data=self.folder / 'data', config=self.folder / 'config.json', workspace=self.folder)
        steps = {name: mock.patch.object(installer, name) for name in ('install_node_packages', 'install_plugin', 'quiet_openclaw', 'gateway_keep_retrying', 'memory_rules', 'say')}
        with mock.patch.object(installer.engine_release, 'installed') as engine, contextlib.ExitStack() as all_steps:
            made = {name: all_steps.enter_context(step) for name, step in steps.items()}
            for off in (True, False):
                paths.config.write_text(json.dumps({'openclaw_off': off}))
                self.assertTrue(installer.prepare({'node': 'node'}, paths, False, True, False))
                self.assertEqual((engine.call_count, made['install_plugin'].called, made['quiet_openclaw'].called), (1, False, False) if off else (2, True, True))

    def test_doctor_says_so_and_asks_openclaw_nothing(self):
        asked = []

        def run(args, **_):
            asked.append(args)
            return done(1)
        with contextlib.redirect_stdout(io.StringIO()):
            path = self.folder / 'config.json'
            path.write_text(json.dumps(self.config))
            with mock.patch.object(openclaw_cli.subprocess, 'run', run):
                checks = onboarding.doctor(str(path))
        self.assertIn('OpenClaw is off', str(checks))
        self.assertEqual([a for a in asked if 'plugins' in a], [])


    def test_nothing_on_the_dashboard_or_in_the_doctor_asks_for_an_openclaw_command(self):
        from machine.app import status
        from machine.delivery import telegram_bot
        for off in (True, 'lean', 'unused', 'never'):
            self.config[openclaw_off.FLAG] = off
            item = status.oauth_signin_item('claude', '', self.config)
            self.assertEqual((item['url'], item['action']), ('#settings/model', 'Sign in again'))
            self.assertEqual(openclaw_off.offers(self.config, 'gateway'), off == 'lean')
        self.assertIn('openclaw models', status.oauth_signin_item('claude', '', {**self.config, openclaw_off.FLAG: False})['action'])
        self.config.update({openclaw_off.FLAG: True, 'telegram_owner': '123'})
        path = self.folder / 'config.json'
        for reads, mark in ((True, '✓'), (False, '✗')):
            path.write_text(json.dumps(self.config))
            with contextlib.redirect_stdout(io.StringIO()), mock.patch.object(openclaw_cli.subprocess, 'run', return_value=done(1)), \
                    mock.patch.object(telegram_bot, 'reads', return_value=reads):
                checks = onboarding.doctor(str(path))
            self.assertEqual([m for m, text, _ in checks if text.startswith('Telegram')], [mark])
            self.assertNotIn('openclaw pairing', str(checks))

    def test_a_browser_setting_added_while_off_keeps_only_the_browser_shut(self):
        """The to-do runs, since it may need no browser. A call to the browser opens nothing, and names the setting we don't follow."""
        ours = runner.Runner(SimpleNamespace(config=self.config, store=self.store()), engine=object())
        start = {'action': 'start', 'job_id': 'j1', 'provider': 'included', 'model': 'gpt-6-luna', 'kind': 'preparation'}
        self.settings['browser']['ssrfPolicy'] = {'hostnameAllowlist': ['example.com']}
        self.write_settings()
        with mock.patch('shutil.which', return_value='/x/openclaw'), \
                mock.patch.object(openclaw_switch.openclaw_gateway, 'running', return_value=False), \
                mock.patch.object(browser_start, 'ready', side_effect=AssertionError('no browser')):
            self.assertTrue(ours.takes(start))
            run = SimpleNamespace(kind=kinds.KINDS['preparation'], config=self.config, way=None)
            for call in ({'action': 'open', 'url': 'https://other.example/'}, {'action': 'open', 'url': 'https://example.com/', 'notes': 'Nothing yet.'}):
                said = json.loads(tools.call(run, 'c1', 'browser', json.dumps(call)))['error']
                self.assertIn('browser.ssrfPolicy.hostnameAllowlist', said)
                self.assertIn('nothing was opened', said)
            # a setting about what every to-do needs does end the run, with its reason
            self.settings['agents']['defaults']['sandbox'] = {'mode': 'all'}
            self.write_settings()
            self.assertFalse(ours.takes(start))
            found = preparation.PreparationApp.without_openclaw(None, ours, start)
        self.assertEqual((found['status'], found['error']), ('error', 'engine_cannot'))

    def store(self):
        return SimpleNamespace(connect=lambda: contextlib.closing(sqlite3.connect(self.config['database'])))

    def test_the_next_run_after_a_failed_one_is_ours_too(self):
        app = SimpleNamespace(config=self.config, store=None)
        ours = runner.Runner(app, engine=object())
        self.assertTrue(ours.reviews({}))
        self.assertFalse(ours.better_there({'session_job_id': 'a', 'job_id': 'b'}))


class Loop:
    """Our engine's side of preparation_gateway: takes what `taken` says."""

    def __init__(self, taken):
        self.taken = taken

    def takes(self, request):
        return self.taken(request)


class RunsNobodyTakes(unittest.TestCase):
    def receipt(self, request, taken):
        return preparation.PreparationApp.without_openclaw(None, Loop(taken), {'job_id': 'j1', **request})

    def test_a_start_says_at_once_that_it_cannot_be_done(self):
        found = self.receipt({'action': 'start'}, lambda r: False)
        self.assertEqual((found['status'], found['error']), ('error', 'engine_cannot'))
        self.assertIn(found['error'], start_message.REFUSED_REASON)

    def test_an_engine_that_was_away_is_tried_again(self):
        self.assertEqual(self.receipt({'action': 'start'}, lambda r: True)['status'], 'unavailable')

    def test_an_ai_we_cannot_use_waits_where_openclaw_comes_back_by_itself(self):
        loop = Loop(lambda r: False)
        for want, way, status in (('off', None, 'unavailable'), ('off', object(), 'error'), (None, None, 'error')):
            loop.route = lambda request, way=way: way
            app = SimpleNamespace(config={'own_loop': True, 'openclaw_off': True, 'openclaw_want': want})
            self.assertEqual(preparation.PreparationApp.without_openclaw(app, loop, {'job_id': 'j1', 'action': 'start'})['status'], status, (want, way))

    def test_a_run_nobody_knows_is_over(self):
        self.assertEqual(self.receipt({'action': 'status'}, lambda r: False)['status'], 'lost')


if __name__ == '__main__':
    unittest.main()
