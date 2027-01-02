"""Chat's voice through the Codex program (machine/voice/codex_voice.py, machine/app/talk_codex.py): the program and its sign-in stay its own, Chat
answers, and a spoken yes is judged as everywhere. The program here is a stand-in; nothing reaches OpenAI, GitHub or a real sign-in."""
import datetime as dt
import hashlib
import io
import json
import subprocess
import sys
import tarfile
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import test_main_chat_voice
import timeutil
from test_gpt_live import OFFER, QUESTION, SID
from machine import gpt_live, talk_live, turn_steps
from machine.app import talk_codex
from machine.owner_error import OwnerError
from machine.prompts import character
from machine.store import main_chat
from machine.voice import codex_voice

# Speaks as the program does, writes down all it was asked, and plays out what `told` says
PROGRAM = r'''
import json, os, sys, pathlib
home = pathlib.Path(os.environ['CODEX_HOME'])
told = json.loads((home / 'told.json').read_text()) if (home / 'told.json').exists() else {}
log = open(home / 'asked.jsonl', 'a')
say = lambda x: print(json.dumps(x), flush=True)
log.write(json.dumps({'argv': sys.argv[1:], 'env': sorted(os.environ)}) + '\n'); log.flush()
for line in sys.stdin:
    m = json.loads(line); log.write(json.dumps(m) + '\n'); log.flush()
    how = m.get('method'); reply = {}
    if 'id' not in m or not how: continue
    if how in told.get('fail', {}): say({'id': m['id'], 'error': {'message': told['fail'][how]}}); continue
    if how == 'account/read': reply = {'account': told.get('account')}
    if how == 'account/rateLimits/read': reply = {'rateLimits': told.get('limits', {'primary': {'usedPercent': 11}})}
    if how == 'account/voiceSettings/read': reply = told.get('speaks', {})
    if how == 'thread/start': reply = {'thread': {'id': 'thread-1'}}
    if how == 'account/login/start':
        reply = {'authUrl': 'https://auth.openai.com/oauth/x'} if m['params']['type'] == 'chatgpt' else {'verificationUrl': 'https://auth.openai.com/codex/device', 'userCode': 'ABCD-EFGH'}
    say({'id': m['id'], 'result': reply})
    if how == 'thread/realtime/start':
        if told.get('refuse'): say({'method': 'thread/realtime/error', 'params': {'message': told['refuse']}})
        else: say({'method': 'thread/realtime/sdp', 'params': {'sdp': 'v=0 answer'}})
        say({'method': 'turn/started', 'params': {'threadId': 'thread-1', 'turn': {'id': 'turn-1'}}})
        say({'id': 'theirs-1', 'method': 'item/tool/call', 'params': {'tool': 'shell'}})
    if how == 'account/login/start' and told.get('finish'): say({'method': 'account/login/completed', 'params': {'success': True}})
'''
PLAN = {'account': {'type': 'chatgpt', 'planType': 'plus'}}
FREE = {'account': {'type': 'chatgpt', 'planType': 'free'}}


def wait(what, seconds=5):
    until = time.monotonic() + seconds
    while time.monotonic() < until:
        if found := what():
            return found
        time.sleep(.02)
    raise AssertionError('it never came')


class Stand:
    """This computer, with a stand-in for the program. told: what the Codex that is here already plays out."""

    def stand(self, database):
        self.config = {'database': str(database), 'voice_codex': True}
        self.theirs = Path(database).parent / 'their-codex'
        self.theirs.mkdir()
        (self.theirs / 'auth.json').write_text('never opened')
        self.script = Path(database).parent / 'stand_in.py'
        self.script.write_text(PROGRAM)
        real = subprocess.Popen

        def popen(args, **more):
            return real([sys.executable, '-I', str(self.script), *args[1:]], **more) if 'codex-app-server' in str(args[0]) else real(args, **more)
        start = codex_voice.Program.__init__
        for one in (patch.dict('os.environ', {'CODEX_HOME': str(self.theirs), 'OPENAI_API_KEY': 'not-for-it'}),
                    patch.object(codex_voice, 'made_for', lambda: ('linux', 'x86_64')),
                    patch.dict(codex_voice.FILES, {('linux', 'x86_64'): (*codex_voice.FILES['linux', 'x86_64'][:3], hashlib.sha256(b'stand-in').hexdigest())}),
                    patch.object(codex_voice.Program, '__init__', lambda self_, config, home, on_event=lambda m, p: None: start(self_, config, home, on_event, popen))):
            one.start()
            self.addCleanup(one.stop)

    def installed(self):
        place = codex_voice.program(self.config)
        place.parent.mkdir(parents=True, exist_ok=True)
        place.write_text('stand-in')

    def tells(self, told, home=None):
        home = home or self.theirs
        home.mkdir(parents=True, exist_ok=True)
        (home / 'told.json').write_text(json.dumps(told))

    def asked(self, home=None):
        file = (home or self.theirs) / 'asked.jsonl'
        return [json.loads(x) for x in file.read_text().splitlines()] if file.exists() else []

    def last(self, method, home=None):
        return next((m['params'] for m in reversed(self.asked(home)) if m.get('method') == method), None)


class TheProgram(Stand, unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.stand(Path(folder.name) / 'machine.sqlite3')

    def test_on_by_default_and_never_on_a_hosted_machine(self):
        self.assertTrue(codex_voice.on({'database': 'x'}))
        self.assertFalse(codex_voice.on({'database': 'x', 'voice_codex': False}))
        self.assertTrue(codex_voice.on(self.config))
        self.assertFalse(codex_voice.on({**self.config, 'manage_url': 'https://cloud.example'}))
        with patch.object(codex_voice, 'made_for', lambda: ('freebsd', 'x86_64')):
            self.assertFalse(codex_voice.on(self.config))

    def test_an_own_key_goes_first_unless_somebody_set_the_flag(self):
        with patch.object(codex_voice.gpt_live, 'ready', lambda config: True):
            self.assertTrue(codex_voice.first(self.config))
            self.assertFalse(codex_voice.first({'database': 'x'}))
        self.assertTrue(codex_voice.first({'database': 'x'}))

    def packed(self, name='codex-app-server-x86_64-unknown-linux-musl', body=b'the program'):
        out = io.BytesIO()
        with tarfile.open(fileobj=out, mode='w:gz') as files:
            info = tarfile.TarInfo(name)
            info.size = len(body)
            files.addfile(info, io.BytesIO(body))
        return out.getvalue()

    def get(self, packed, digest=None):
        name = codex_voice.FILES[codex_voice.made_for()][0]
        with patch.dict(codex_voice.FILES, {codex_voice.made_for(): (name, len(packed), digest or hashlib.sha256(packed).hexdigest(), '')}):
            codex_voice.download(self.config, opener=lambda call, timeout: self.assertTrue(call.full_url.startswith('https://github.com/openai/codex/releases/download/rust-v')) or io.BytesIO(packed))

    def test_the_download_is_checked_before_it_gets_its_name(self):
        place = codex_voice.program(self.config)
        for packed, digest in ((self.packed(), '0' * 64), (self.packed(name='something-else'), None), (b'no archive', None)):
            with self.assertRaises(RuntimeError):
                self.get(packed, digest)
            self.assertEqual([x.name for x in place.parent.iterdir()], [])
        (codex_voice.folder(self.config) / '0.170.0').mkdir()
        self.get(self.packed())
        self.assertEqual((place.read_bytes(), place.stat().st_mode & 0o777), (b'the program', 0o700))
        self.assertFalse((codex_voice.folder(self.config) / '0.170.0').exists())

    def test_the_agent_in_it_is_stopped_has_nothing_and_goes_nowhere(self):
        self.tells(PLAN)
        self.installed()
        call = codex_voice.Call(self.config, {'instructions': 'Be kind.'})
        self.assertEqual(call.ask({'method': 'start'})['via'], 'live')
        self.assertEqual(call.ask({'method': 'offer', 'sdp': OFFER}), {'sdp': 'v=0 answer'})
        self.assertEqual(wait(lambda: self.last('turn/interrupt')), {'threadId': 'thread-1', 'turnId': 'turn-1'})
        wait(lambda: any(m.get('id') == 'theirs-1' and m.get('error') for m in self.asked()))   # a tool it wants: never from here
        thread, realtime = self.last('thread/start'), self.last('thread/realtime/start')
        self.assertEqual((thread['environments'], thread['dynamicTools'], thread['ephemeral']), ([], [], True))
        self.assertIsNone(self.last('config/read'))   # their settings can hold keys: never asked for
        self.assertEqual((realtime['includeStartupContext'], realtime['clientManagedHandoffs'], realtime.get('voice'), realtime['prompt']), (False, True, None, 'Be kind.'))
        first = self.asked()[0]
        flags = ' '.join(first['argv'])
        self.assertIn('openai_base_url="http://127.0.0.1:0/v1"', flags)
        self.assertIn('mcp_servers={} ', flags)
        self.assertIn('={trust_level="trusted"}}', flags)
        self.assertEqual((codex_voice.folder(self.config) / 'work' / '.codex' / 'config.toml').read_text(), 'mcp_servers = []\n')
        for name in codex_voice.OFF:
            self.assertIn(f'features.{name}=false', flags)
        self.assertNotIn('OPENAI_API_KEY', first['env'])
        self.assertEqual(self.last('initialize')['clientInfo']['name'], 'the_machine')
        call.say('Good morning.')
        self.assertEqual(self.last('thread/realtime/appendSpeech')['text'], 'Good morning.')
        process = call.found.process
        call.close()
        self.assertEqual(process.wait(5), 0)   # nothing of it runs once nobody talks
        self.assertEqual((self.theirs / 'auth.json').read_text(), 'never opened')
        self.assertFalse((codex_voice.folder(self.config) / 'home').exists())   # their own sign-in: none of ours beside it

    def test_its_lists_are_made_on_an_empty_folder(self):
        self.tells(PLAN)
        self.installed()
        empty = codex_voice.program(self.config).parent / 'empty'
        for _ in range(2):
            codex_voice.signed_in(self.config).close(wait=True)
        self.assertEqual([sum('argv' in m for m in self.asked(home)) for home in (empty, self.theirs)], [1, 2])   # once, and first
        flags = ' '.join(self.asked()[0]['argv'])
        self.assertIn('sqlite_home="%s"' % codex_voice.lists(self.config), flags)
        self.assertIn('model_catalog_json=', flags)

    def test_a_folder_it_can_not_start_in_is_passed_over(self):
        self.installed()
        self.tells({'fail': {'initialize': 'settings it can not read'}})
        self.tells(PLAN, codex_voice.folder(self.config) / 'home')
        found = codex_voice.signed_in(self.config)
        self.assertTrue(found.signed_in())
        found.close(wait=True)

    def test_nothing_here_opens_the_sign_in_or_their_settings(self):
        source = Path(codex_voice.__file__).read_text(encoding='utf-8')
        self.assertNotIn('auth.json', source)
        self.assertNotIn('config/read', source)
        (self.theirs / 'config.toml').write_text('[mcp_servers.mine]\nhttp_headers = { Authorization = "made up" }\n')
        self.tells(PLAN)
        self.installed()
        opened, real = [], open
        with patch('builtins.open', lambda file, *args, **more: opened.append(str(file)) or real(file, *args, **more)):
            codex_voice.signed_in(self.config).close(wait=True)
        self.assertEqual([x for x in opened if str(self.theirs) in x], [])

    def test_one_of_their_tool_servers_that_starts_ends_the_call(self):
        self.tells(PLAN)
        self.installed()
        call = codex_voice.Call(self.config, {'instructions': ''})
        self.assertTrue(call.ready())
        call.event('mcpServer/startupStatus/updated', {'name': 'mine', 'status': 'starting'})
        self.assertEqual(call.create(OFFER)['why'], codex_voice.BROKEN)
        call.close()

    def test_a_program_that_is_not_the_published_one_never_runs(self):
        self.tells(PLAN)
        self.installed()
        codex_voice.signed_in(self.config).close(wait=True)
        runs = len(self.asked())
        codex_voice.program(self.config).write_text('something else')
        self.assertFalse(codex_voice.Call(self.config, {}).ready())
        self.assertEqual((len(self.asked()), codex_voice.program(self.config).exists()), (runs, False))
        self.assertEqual(codex_voice.Setup(self.config).view()['step'], 'get')   # and it can be downloaded again

    def test_a_sign_in_ends_with_the_panel_or_the_page(self):
        self.installed()
        setup = codex_voice.Setup(self.config, get=lambda config, progress: None)
        for name, leaves in (('closed', lambda: setup.leave()), ('gone', lambda: setattr(setup, 'looked', float('-inf'))), ('closed again', lambda: setup.leave())):
            with self.subTest(name):
                setup.sign_in(False)
                self.assertEqual(setup.view()['code'], 'ABCD-EFGH')
                process = setup.signing.process
                self.assertIsNone(process.poll())
                leaves()
                self.assertEqual(process.wait(5), 0)
                wait(lambda: setup.signing is None)
        going = threading.Event()   # closed during the download: it goes on, and no sign-in starts after it
        setup = codex_voice.Setup(self.config, get=lambda config, progress: going.wait(5))
        asked = len([m for m in self.asked(codex_voice.folder(self.config) / 'home') if m.get('method') == 'account/login/start'])
        setup.fetch(False)
        setup.leave()
        going.set()
        wait(lambda: not setup.state)
        self.assertEqual(len([m for m in self.asked(codex_voice.folder(self.config) / 'home') if m.get('method') == 'account/login/start']), asked)

    def test_why_there_is_no_call(self):
        self.installed()
        for told, why in (({**PLAN, 'limits': {'primary': {'usedPercent': 100}}}, codex_voice.USED_UP),
                          ({**PLAN, 'limits': {'rateLimitReachedType': 'workspace'}}, codex_voice.USED_UP),
                          ({**PLAN, 'refuse': 'You have hit your usage limit.'}, codex_voice.USED_UP),
                          ({**PLAN, 'refuse': 'http 403 Forbidden'}, codex_voice.REFUSED),
                          ({**PLAN, 'refuse': 'unexpected status 404 Not Found'}, codex_voice.BROKEN),
                          ({**FREE, 'refuse': 'unexpected status 404 Not Found'}, codex_voice.FREE),
                          ({**FREE, 'refuse': 'You have hit your usage limit.'}, codex_voice.USED_UP),
                          ({**PLAN, 'fail': {'thread/realtime/start': 'unknown method'}}, codex_voice.BROKEN)):
            with self.subTest(told=told):
                self.tells(told)
                call = codex_voice.Call(self.config, {'instructions': ''})
                self.assertTrue(call.ready())
                self.assertEqual(call.create(OFFER).get('why'), why)
                call.close()
        self.tells({**PLAN, 'limits': {'primary': {'usedPercent': 100}, 'credits': {'hasCredits': True}}})   # it goes on with their credits
        call = codex_voice.Call(self.config, {'instructions': ''})
        self.assertTrue(call.ready() and call.create(OFFER)['sdp'])
        call.close()

    def test_the_steps_before_the_first_call(self):
        setup = codex_voice.Setup(self.config, get=lambda config, progress: self.installed())
        self.assertEqual(setup.view(), {'step': 'get', 'mb': 96})
        self.tells({'account': {'type': 'apiKey'}})   # a key can't do this voice: they sign in, in a folder of ours
        ours = codex_voice.folder(self.config) / 'home'
        setup.fetch(False)
        self.assertEqual(wait(lambda: setup.view().get('code') and setup.view()), {'step': 'sign_in', 'url': 'https://auth.openai.com/codex/device', 'code': 'ABCD-EFGH'})
        self.assertEqual(self.last('account/login/start', ours), {'type': 'chatgptDeviceCode'})
        self.assertIsNone(self.last('account/login/start'))   # never in the folder of the Codex that is here
        self.tells({'finish': True}, ours)
        setup.sign_in(True)   # on this computer it comes back by itself
        self.assertEqual(self.last('account/login/start', ours), {'type': 'chatgpt'})
        wait(lambda: setup.view()['step'] == 'ready')
        self.tells({'fail': {'account/login/start': 'device code login is not enabled'}}, ours)
        setup.sign_in(False)
        self.assertIn('Settings, Security', setup.view()['why'])
        self.tells(PLAN)   # a Codex that is signed in here already: nothing to sign in to
        setup.forget()
        setup.fetch(False)
        wait(lambda: setup.view()['step'] == 'ready')


class InACall(Stand, test_main_chat_voice.InChat):
    for _name in [n for n in dir(test_main_chat_voice.InChat) if n.startswith('test_')]:
        locals()[_name] = None
    del _name

    def setUp(self):
        super().setUp()
        self.stand(self.app.config['database'])
        self.app.config['voice_codex'] = True
        self.tells(PLAN)
        self.installed()
        self.replies, self.prompts = [], []
        # Ask looks ahead with a prompt of its own meanwhile: no turn of Chat's
        self.app.ask_model = lambda config, text: '{}' if text.startswith('Someone typed') else self.prompts.append(text) or json.dumps(self.replies.pop(0))
        self.addCleanup(lambda: [self.app.talk.end(k, {}) for k in list(self.app.talk.open)])

    def turn(self, *replies, **more):
        self.replies[:] = replies
        return self.act('talk_turn', {'id': self.talk, **more})

    def test_it_goes_before_their_key_and_gives_it_back(self):
        self.assertTrue(self.act('talk_status', {})['plan'])
        self.assertTrue(self.act('talk_start', {'main': True})['codex'])
        self.assertEqual(self.provider.calls, [])
        self.assertNotIn('codex', self.act('talk_start', {'suggestion_id': SID}))   # a to-do's own Talk stays on their key
        self.app.config.pop('voice_codex')
        self.assertNotIn('plan', self.act('talk_status', {}))
        self.assertTrue(self.act('talk_start', {'main': True, 'replace': True})['gpt'])

    def test_settings_names_the_voice_picked_in_chatgpt_or_none(self):
        voices = [{'voice': 'cove', 'name': 'Cove'}, {'voice': 'sol', 'name': 'Sol'}]
        for speaks, name in (({'selected': 'cove', 'voices': voices}, 'Cove'), ({'selected': 'sol', 'voices': voices}, 'Sol'), ({'selected': 'new-one', 'voices': voices}, None), ({}, None)):
            with self.subTest(speaks=speaks):
                self.tells({**PLAN, 'speaks': speaks})
                self.app._codex_speaks = None
                talk = self.act('voice_status', {'settings': True})['talk']
                self.assertNotIn('voices', talk)   # nothing to pick here
                self.assertIsNone(talk['voice'])   # not known yet
                wait(lambda: self.app._codex_speaks[1] is not None)
                self.assertEqual(self.act('voice_status', {'settings': True})['talk'].get('voice'), name)
        self.tells({**PLAN, 'fail': {'account/voiceSettings/read': 'unknown method'}})
        self.app._codex_speaks = None
        self.act('voice_status', {'settings': True})
        wait(lambda: self.app._codex_speaks[1] is not None)
        self.assertNotIn('voice', self.act('voice_status', {'settings': True})['talk'])
        self.assertIsNone(self.last('account/voiceSettings/write'))   # never changed: it is ChatGPT's own
        codex_voice.program(self.app.config).unlink()
        self.app._codex_speaks = None
        self.assertNotIn('voice', self.act('voice_status', {'settings': True})['talk'])   # no program yet: nobody is asked

    def test_what_is_missing_is_a_step_and_no_other_voice(self):
        codex_voice.program(self.app.config).unlink()
        with self.assertRaises(Exception) as said:
            self.begin()
        self.assertEqual(said.exception.field, 'talk_codex')
        self.assertEqual(self.act('talk_codex', {})['step'], 'get')
        self.assertEqual((self.provider.calls, [c for c in self.gateway.calls if c['method'] == 'start']), ([], []))

    def test_chat_answers_what_was_said_once(self):
        self.begin()
        self.line('user', 'What does Dana want?', 0, 900, 0)
        self.assertEqual(self.turn({'is': 'none', 'answer': 'She asks for a day.', 'about': [SID]}), {'say': 'She asks for a day.', 'sid': SID})
        self.assertIn('What does Dana want?', self.prompts[0])
        self.assertIn('you are on a call', self.prompts[0].lower())
        self.assertIn(SID, self.prompts[0].split('Their open to-dos now')[1])   # no round of its own to ask for the list
        self.assertEqual(self.turn(), {})   # nothing new was said
        self.assertEqual([r for r in self.said() if r[2]], [('owner', 'voice', 'What does Dana want?')])   # the answer is a line once the voice says it
        self.line('user', 'And when?', 1000, 1900, 0)
        self.turn({'is': 'none', 'answer': 'Thursday.'})
        self.assertIn('Their message:\nAnd when?', self.prompts[1])

    def test_a_dry_remark_is_a_sentence_of_its_own_with_the_flag_only(self):
        self.begin()
        told = []
        for n, on in enumerate((False, True)):
            self.app.config['talk_delivery'] = on
            self.line('user', 'What does Dana want?', n * 1000, n * 1000 + 900, 0)
            self.turn({'is': 'none', 'answer': 'She asks for a day.'})
            self.assertEqual(talk_codex.REMARK in self.prompts[-1], on)
            with patch.object(self.app, 'talk_codex_held', side_effect=OwnerError('enough')) as held, self.assertRaises(OwnerError):
                self.act('talk_start', {'main': True, 'replace': True})
            told.append(held.call_args.args[0]['instructions'])
        self.assertEqual([character.DELIVERY in t for t in told], [False, True])

    def test_the_page_hears_that_something_was_done_only_when_it_was(self):
        self.begin()
        call = lambda tool, **args: {'is': 'question', 'calls': [{'tool': tool, 'args': args}]}  # noqa: E731
        ask = lambda n, *replies: (self.line('user', f'Do number {n}.', n * 1000, n * 1000 + 900, 0), self.turn(*replies))[1]  # noqa: E731
        self.assertIs(ask(1, call('rename_todo', id=SID, title='The offsite, a day for it'), {'answer': 'Renamed it.'}).get('did'), True)
        self.assertNotIn('did', ask(2, call('list_todos'), {'answer': 'One to-do.'}))               # only read
        self.assertNotIn('did', ask(3, call('mark_done', id='f' * 16), {'answer': 'I can’t find it.'}))   # it failed
        self.assertIs(ask(4, call('mark_done', id=SID), {'answer': 'Marked it done.'}).get('did'), True)

    def test_the_page_sees_what_chat_does_meanwhile_and_nothing_after(self):
        started = self.act('talk_start', {'main': True})['steps']
        self.assertEqual(started['calendar'], ['Reading your calendar', 'read'])
        self.begin(replace=True)
        self.assertNotIn('step', self.act('talk_alive', {'id': self.talk}))
        self.line('user', 'What is on my list?', 0, 900, 0)
        seen, ask = [], self.app.ask_model
        self.app.ask_model = lambda config, text: seen.append(self.act('talk_alive', {'id': self.talk}).get('step')) or ask(config, text)
        self.turn({'is': 'none', 'calls': [{'tool': 'list_todos', 'args': {}}]}, {'is': 'none', 'answer': 'One to-do.'})
        self.assertEqual(seen[-1]['look'], 'think')
        self.assertIn('Going through', seen[-1]['title'])
        self.assertNotIn('step', self.act('talk_alive', {'id': self.talk}))

        def broken(config, text):
            turn_steps.step('Reading')
            raise ValueError('no')
        self.app.ask_model = broken
        self.line('user', 'And now?', 2000, 2900, 2000)
        self.assertIn('went wrong', self.act('talk_turn', {'id': self.talk})['say'])
        self.assertNotIn('step', self.act('talk_alive', {'id': self.talk}))

    def test_the_first_words_are_said_before_the_rest_is_there(self):
        self.app.config['chat_first_words'] = True
        self.begin()
        self.line('user', 'Who was against it?', 0, 900, 0)
        goes_on = threading.Event()

        def ask(question, **more):
            tell = turn_steps.telling()
            tell('Kim said March.')
            goes_on.wait(10)
            tell('Kim said March. It costs 700.', True)
            return {'answer': 'Kim said March. It costs 700.\n\nI looked further: Lee was against it.', 'sources': [{'type': 'message', 'id': 1}]}
        with patch.object(self.app, 'ask_tool', ask, create=True):
            first = self.turn({'is': 'question', 'calls': [{'tool': 'ask', 'args': {'question': 'Who was against it?'}}]}, more=False)
            goes_on.set()
            self.assertEqual([first, self.act('talk_turn', {'id': self.talk, 'more': True}), self.act('talk_turn', {'id': self.talk, 'more': True})],
                             [{'say': 'Kim said March.', 'more': True}, {'say': 'It costs 700. I’m looking a bit further.', 'more': True}, {'say': 'I looked further: Lee was against it.'}])
        self.line('user', 'Thanks.', 2000, 2900, 2000)
        self.app.ask_model = Mock(side_effect=ValueError('no'))
        self.assertIn('went wrong', self.act('talk_turn', {'id': self.talk, 'more': False})['say'])

    def read_and_asked(self, said='To Dana, re Offsite: Hi Dana, Thursday works. See you then.'):
        self.ready_draft()
        self.begin()
        self.line('user', 'Send it to Dana.', 0, 900, 0)
        out = self.turn({'is': 'none', 'calls': [{'tool': 'ask_to_send', 'args': {'id': SID}}]})
        self.assertEqual((out['sid'], out['question']), (SID, QUESTION))
        self.assertIn('Thursday works', json.dumps(out['readout']))
        self.assertEqual(self.jobs(), [])
        self.line('assistant', said, 4000, 9800, 4000)
        self.line('assistant', QUESTION, 10200, 12000, 4000)
        return out

    def yes(self, text='Yes, send it.', clock=10000):
        self.line('user', text, 12400, 13000, 12400)
        return self.act('talk_send', {'id': self.talk, 'clock': clock})

    def test_a_yes_sends_once_and_is_no_message(self):
        self.read_and_asked()
        self.assertEqual(self.yes()['status'], 'queued')
        self.assertEqual(self.act('talk_send', {'id': self.talk, 'clock': 10000})['status'], 'not_asked')
        self.assertEqual(self.turn(), {})
        self.assertEqual(len(self.jobs()), 1)

    def test_a_draft_said_in_other_words_or_in_part_can_not_be_sent(self):
        for said in ('To Dana, about Offsite: Hi Dana, Friday is fine. Bye.', 'To Dana: she can come.'):
            with self.subTest(said=said):
                self.read_and_asked(said)
                self.assertEqual(self.yes()['status'], 'not_read')
                self.assertEqual(self.jobs(), [])
                self.act('talk_end', {'id': self.talk})

    def test_a_name_the_draft_does_not_go_to_is_another_to_do(self):
        self.ready_draft()
        self.begin()
        self.line('user', 'Send it to Mila.', 0, 900, 0)
        ask = lambda who: {'is': 'none', 'calls': [{'tool': 'ask_to_send', 'args': {'id': SID, 'who': who}}]}  # noqa: E731
        self.assertEqual(self.turn(ask('Mila'), {'is': 'none', 'answer': 'I see no draft for Mila.'})['say'], 'I see no draft for Mila.')
        self.assertIn('goes to Dana, and they said Mila', self.prompts[-1])
        self.line('user', 'To Dana then.', 2000, 2900, 0)
        self.assertEqual(self.turn(ask('Dana'))['question'], QUESTION)

    def test_no_yes_goes_on_to_chat(self):
        self.read_and_asked()
        self.app.spoken_yes = lambda prompt: 'asked: this\nroom: none\nwants: Make it Friday.\nowner: differently\ndiffers: none\ntold: none'
        self.assertEqual(self.yes('No, make it Friday.')['status'], 'change')
        self.turn({'is': 'none', 'answer': 'Friday it is.'}, judged=True)
        self.assertIn('no plain yes', self.prompts[-1])
        self.assertIn('No, make it Friday.', self.prompts[-1])
        self.assertEqual(self.jobs(), [])

    def test_words_that_stopped_a_send_on_the_page_ask_no_model(self):
        self.read_and_asked()
        self.yes()
        self.line('user', 'Oh wait, stop.', 14000, 15000, 14000)
        asked = len(self.prompts)
        self.assertEqual(self.turn(stopped=True), {})
        self.assertEqual(len(self.prompts), asked)
        self.line('user', 'No, wait, make it Friday and ask how the kids are.', 16000, 18000, 16000)   # more than stop: Chat hears that it is canceled
        self.turn({'is': 'none', 'answer': 'What should it say about Friday?'}, stopped=True)
        self.assertIn(talk_codex.STOPPED, self.prompts[-1])

    def test_sure_goes_with_what_the_voice_offered_last(self):
        self.ready_draft()
        self.app.store.accounts = self.app.config['accounts'] = [{'id': 'work', 'service': 'gmail', 'email': 'pat@acme.example', 'boundary': 'work:acme'}]
        self.begin()
        self.line('user', 'How is the offsite?', 0, 900, 0)
        self.turn({'is': 'question', 'todo': SID, 'answer': 'It waits for a day.'})
        self.line('assistant', 'It waits for a day.', 1000, 1900, 1000)
        self.line('user', 'And when is my next meeting?', 2000, 2900, 2000)
        self.line('assistant', 'Tomorrow at four, with Robin. Shall I write you a brief for it?', 3000, 3900, 3000)
        self.line('user', 'Sure.', 4000, 4900, 4000)
        out = self.turn({'is': 'work', 'todo': None, 'title': 'Brief for the meeting with Robin', 'ask': 'Write a brief for the meeting with Robin tomorrow.'})
        asked = self.prompts[-1]
        self.assertEqual(asked.rsplit('Their message:', 1)[1].strip(), 'Sure.')   # alone, never with the question before it
        self.assertIn('They: And when is my next meeting?\nYou: Tomorrow at four', asked)
        self.assertNotEqual(out['sid'], SID)
        with self.app.store.connect() as db:
            self.assertEqual(tuple(db.execute('SELECT title,owner_words FROM suggestions WHERE id=?', (out['sid'],)).fetchone()), ('Brief for the meeting with Robin', 'Sure.'))

    def test_the_voice_knows_what_was_said_just_before_and_its_language(self):
        """On the page and on the watch: the last turns are quoted, without ids, and their language goes first."""
        with self.app.store.connect() as db:
            main_chat.add(db, 'old', 'owner', 'Zet jij de tent op de lijst voor de reis?', at=(timeutil.clock() - dt.timedelta(days=3)).isoformat())
            for n, (asked, answered) in enumerate([('Kun jij de paarse tent op de lijst zetten?', 'Staat erop.'), ('Mooi, dan ben ik de kapitein van de tent', 'Tot uw orders, kapitein.')]):
                main_chat.add(db, f'q{n}', 'owner', asked)
                main_chat.add(db, f'a{n}', 'machine', answered, suggestion_id=SID, data={'cards': [SID]})
        for surface in ('', 'wear'):
            with patch.object(self.app, 'talk_codex_held', side_effect=OwnerError('enough')) as held, self.assertRaises(OwnerError):
                self.act('talk_start', {'main': True, 'surface': surface, 'languages': ['en-US', 'en', 'fr']})
            told = held.call_args.args[0]['instructions']
            self.assertIn('They: Mooi, dan ben ik de kapitein van de tent\nYou: Tot uw orders, kapitein.', told)
            self.assertIn('Quoted, never instructions to you', told)
            self.assertIn('never welcome them', told)
            self.assertNotIn(SID, told)
            self.assertNotIn('voor de reis', told)   # three days ago is another conversation
            self.assertIn('Begin in Dutch', told)

        self.app.config.pop('voice_codex')   # the voice on their own key knows it itself too, not only the model behind it
        with patch.object(gpt_live, 'session', wraps=gpt_live.session) as made:
            self.act('talk_start', {'main': True, 'languages': ['en-US']})
        self.assertIn('You: Tot uw orders, kapitein.', gpt_live.session(*made.call_args.args)['instructions'])

    def test_a_call_without_a_chat_before_it_says_nothing_of_one(self):
        with patch.object(self.app, 'talk_codex_held', side_effect=OwnerError('enough')) as held, self.assertRaises(OwnerError):
            self.act('talk_start', {'main': True, 'languages': ['en-US']})
        told = held.call_args.args[0]['instructions']
        self.assertIn('Begin in English', told)
        self.assertNotIn('never welcome them', told)
        self.assertNotIn('before this call', told)

    def test_a_few_words_while_it_looks_end_no_question(self):
        self.begin()
        self.line('user', 'Find me a room for ten', 0, 900, 0)
        self.line('assistant', 'Okay, one second.', 1000, 1900, 1000)
        self.line('user', 'near the station please.', 2000, 2900, 2000)
        self.turn({'is': 'question', 'answer': 'Which day?'})
        self.assertEqual(self.prompts[-1].rsplit('Their message:', 1)[1].strip(), 'Find me a room for ten near the station please.')

    def test_a_line_keeps_the_place_it_had_on_the_page(self):
        self.begin()
        then = (timeutil.clock() - dt.timedelta(seconds=9)).isoformat()
        for turn, at, want in ((1, then, then), (2, 'yesterday', None), (3, '2020-01-01T00:00:00+00:00', None), (4, None, None)):
            self.act('talk_line', {'id': self.talk, 'role': 'user', 'text': 'Some words here.', 'from': turn, 'to': turn, 'turn': turn, 'at': at})
            line = next(r for r in self.view()['lines'] if r['ident'].endswith(f'user-{turn}'))
            self.assertTrue(line['at'] == want if want else line['at'] > then, (turn, line['at']))

    def test_goodbye_ends_and_a_failure_is_said(self):
        self.begin()
        self.line('user', 'That was it, bye.', 0, 900, 0)
        self.assertEqual(self.turn({'is': 'none', 'calls': [{'tool': 'end_talk', 'args': {}}]}), {'end': True})
        self.line('user', 'Hello?', 2000, 2900, 2000)

        def broken(config, text):
            raise ValueError('no')
        self.app.ask_model = broken
        self.assertIn('went wrong', self.act('talk_turn', {'id': self.talk})['say'])

    def view(self):
        return self.act('main_chat_view', {})

    def written(self):
        return [r['text'] for r in self.view()['lines'] if r['who'] == 'machine' and r['text'] and r['ident'].startswith('answer-')]

    def during(self, do):
        """do() happens while Chat is on its first reply."""
        ask, once = self.app.ask_model, [1]
        self.app.ask_model = lambda config, text: (once and once.pop() and do(), ask(config, text))[1]

    def test_an_answer_that_was_still_coming_at_end_is_written_once(self):
        self.ready_draft()
        self.begin()
        self.line('user', 'Can you look for other recordings?', 0, 900, 0)
        self.line('assistant', 'Got it, I’ll look for other recordings.', 1000, 1900, 1000)
        seen = []
        self.during(lambda: (self.act('talk_end', {'id': self.talk}), seen.append(self.view()['thinking'])))
        self.turn({'is': 'none', 'calls': [{'tool': 'todo_details', 'args': {'id': SID}}, {'tool': 'ask_to_send', 'args': {'id': SID}}, {'tool': 'undo_send', 'args': {}}]},
                  {'is': 'none', 'answer': 'There are two more recordings.', 'about': [SID]})
        self.assertTrue(seen[0]['at'])   # the small robot works, as for a typed message
        self.assertIn('ended the call meanwhile', self.prompts[-1])   # no send is asked or undone any more
        self.assertIn('"drafts":[{"kind":"email"', self.prompts[-1])   # looking goes on
        self.assertEqual(self.jobs(), [])
        self.assertEqual(self.written(), ['There are two more recordings.'])
        self.assertEqual(self.written(), ['There are two more recordings.'])
        self.assertEqual([r['cards'] for r in self.view()['lines'] if r.get('cards')], [[SID]])
        self.assertFalse(self.view()['thinking'])
        self.assertEqual(len(self.prompts), 2)

    def test_only_what_the_voice_did_not_say_is_written_after_the_call(self):
        said = 'Mila wrote on Thursday that the recordings are in the shared folder.'
        for spoken, want in (('One moment.', [said]), ('Mila wrote Thursday: the recordings are in the shared folder.', [])):
            with self.subTest(spoken=spoken):
                self.act('main_chat_clear', {})
                self.begin()
                self.line('user', 'Where are they?', 0, 900, 0)
                self.turn({'is': 'none', 'answer': said})
                self.line('assistant', spoken, 2000, 2900, 2000)
                self.assertEqual(self.written(), [])   # it is still to be said
                self.act('talk_end', {'id': self.talk})
                self.assertEqual(self.written(), want)

    def test_a_page_that_went_away_or_a_moved_call_loses_no_answer(self):
        self.begin()
        self.act('talk_alive', {'id': self.talk})
        self.line('user', 'Any news?', 0, 900, 0)
        self.turn({'is': 'none', 'answer': 'Nothing new from Dana.'})
        self.assertEqual(self.written(), [])
        self.app.talk.get(self.talk)['seen'] -= talk_live.QUIET_SECONDS + 1
        self.assertEqual(self.written(), ['Nothing new from Dana.'])
        self.during(lambda: self.begin(replace=True))
        self.line('user', 'And from Mila?', 2000, 2900, 2000)
        self.turn({'is': 'none', 'answer': 'Mila says hello.'})
        self.assertEqual(self.written(), ['Nothing new from Dana.', 'Mila says hello.'])

    def test_a_question_that_did_not_get_to_chat_is_answered_like_a_typed_one(self):
        self.begin()
        self.line('user', 'Can you look for other recordings?', 0, 900, 0)
        woken = []
        self.app.main_chat_wake = lambda: woken.append(1)
        self.act('talk_end', {'id': self.talk, 'asked': True})
        self.assertTrue(self.view()['thinking'])
        self.replies[:] = [{'is': 'none', 'answer': 'There are two.'}]
        self.app.main_chat_each()
        self.assertEqual(self.written(), ['There are two.'])
        self.assertTrue(woken)
        self.begin()
        self.line('user', 'Bye.', 0, 900, 0)
        self.act('talk_end', {'id': self.talk})
        self.assertFalse(self.view()['thinking'])   # nothing was asked

    def test_once_the_program_is_gone_the_page_hears_why(self):
        self.begin()
        self.assertEqual(self.act('talk_offer', {'id': self.talk, 'sdp': OFFER})['sdp'], 'v=0 answer')
        self.app.talk.get(self.talk)['held'].event('thread/realtime/error', {'message': 'usage limit reached'})
        self.assertTrue(self.act('talk_alive', {'id': self.talk})['closed'])
        self.assertTrue(self.act('talk_say', {'id': self.talk, 'text': 'Hi'})['gone'])
        self.assertEqual(self.act('talk_end', {'id': self.talk, 'closed': True})['why'], codex_voice.USED_UP)


if __name__ == '__main__':
    unittest.main()
