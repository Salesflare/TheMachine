"""Model calls that had no Claude route (claude_print.py): the weekly missed-work audit (missed_work.model_run), a
WhatsApp photo's read (whatsapp_images.describe) and a second-hand listing's photo check (secondhand_app). On a Claude
sign-in OpenClaw's `infer model run` and `infer image describe` never take Claude Code's route, so each failed there.
Each test runs both routes: a ChatGPT or API Machine keeps the exact OpenClaw call it had. A stand-in Claude Code and
OpenClaw only: nothing is sent."""
import base64
import json
import subprocess
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

import claude_print
import missed_work
import timeutil
import whatsapp_images
import machine.main as machine_main
import machine.sources.whatsapp as machine_sources_whatsapp
from machine import claude_signin
from secondhand_app import SecondhandTemplate

CLAUDE, OPENAI = 'claude-cli/claude-sonnet-5-5', 'openai/gpt-6.1-sol'
PNG = b'\x89PNG\r\n\x1a\n' + b'\x00\x00\x00\rIHDR' + bytes(range(200))  # made-up bytes after a real header
READ = 'DESCRIPTION: A receipt from a made-up cafe, total 7.40.\nTEXT: Corner Cafe\nTotal 7.40'


def streamed(text, error=False, code=0):
    rows = [{'type': 'system', 'subtype': 'init', 'tools': []}, {'type': 'assistant'},
            {'type': 'result', 'is_error': error, 'result': text}]
    return subprocess.CompletedProcess([], code, '\n'.join(json.dumps(r) for r in rows), '')


def printed(text):
    return subprocess.CompletedProcess([], 0, json.dumps({'type': 'result', 'is_error': False, 'result': text}), '')


def infer(text):
    return subprocess.CompletedProcess([], 0, json.dumps({'ok': True, 'provider': 'openai', 'model': 'gpt-made-up', 'outputs': [{'text': text}]}), '')


class Source:
    """wacli's media download, faked: writes the made-up photo where it was asked to."""
    def download(self, chat, mid, target):
        Path(target).write_bytes(PNG)
        return {'path': str(target), 'bytes': len(PNG), 'mime_type': 'image/png'}


class Runner:
    """Stands in for subprocess.run: Claude Code by its path, OpenClaw by `oc`; each answer by who was called."""
    def __init__(self, claude=None, openclaw=None):
        self.claude, self.openclaw, self.calls = claude, openclaw, []

    def __call__(self, args, **kw):
        self.calls.append((list(args), kw))
        answer = self.claude if args[0] == '/opt/claude' else self.openclaw
        if isinstance(answer, BaseException):
            raise answer
        return answer if answer is not None else subprocess.CompletedProcess(args, 1, '', 'No API key found for provider anthropic')

    def who(self):
        return [a[0] if a[0] == '/opt/claude' else ' '.join(a[1:4]) for a, _ in self.calls]


class Routes(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)

    def config(self, model, **more):
        path = Path(self.temp.name) / 'openclaw.json'
        path.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': model}}}}))
        return {'openclaw': 'oc', 'claude': '/opt/claude', 'openclaw_config': str(path), **more}

    # --- claude_print.image ------------------------------------------------------------------------------------------

    def test_a_photo_goes_inside_the_message_with_no_tools_and_no_file(self):
        run = Runner(claude=streamed(READ))
        self.assertEqual(claude_print.image({'claude': '/opt/claude'}, 'Read it.', PNG, 'image/png', CLAUDE, call=run), READ)
        args, kw = run.calls[0]
        self.assertEqual(args[args.index('--tools') + 1], '')
        self.assertNotIn('--allowedTools', args)
        self.assertEqual(args[args.index('--input-format') + 1], 'stream-json')
        self.assertEqual(args[args.index('--setting-sources') + 1], '')
        for flag in ('--strict-mcp-config', '--disable-slash-commands', '--no-session-persistence'):
            self.assertIn(flag, args)
        message = json.loads(kw['input'])['message']
        self.assertEqual(message['content'][0]['source'], {'type': 'base64', 'media_type': 'image/png', 'data': base64.b64encode(PNG).decode()})
        self.assertEqual(message['content'][1], {'type': 'text', 'text': 'Read it.'})
        self.assertFalse(any('Read it.' in a for a in args))  # the prompt and the photo go on stdin only
        self.assertEqual(list(Path(kw['cwd']).parent.glob(Path(kw['cwd']).name)), [])  # its empty folder went

    def test_a_signed_out_or_empty_answer_fails_with_claude_codes_own_words(self):
        for answer, words in ((streamed('Not logged in · Please run /login', error=True, code=1), 'Not logged in'),
                              (streamed('', code=0), 'empty answer'),
                              (subprocess.CompletedProcess([], 1, '', 'boom'), 'boom')):
            with self.assertRaises(claude_print.Failed) as caught:
                claude_print.image({'claude': '/opt/claude'}, 'x', PNG, 'image/png', CLAUDE, call=Runner(claude=answer))
            self.assertIn(words, str(caught.exception))
            if words == 'Not logged in':
                self.assertTrue(claude_signin.said_signed_out(str(caught.exception)))

    # --- the missed-work audit ---------------------------------------------------------------------------------------

    def test_the_audit_runs_on_claude_code_on_a_claude_sign_in(self):
        run = Runner(claude=printed('{"verdicts": []}'))
        self.assertEqual(missed_work.model_run(self.config(CLAUDE), 'the audit prompt', None, run), '{"verdicts": []}')
        self.assertEqual(run.who(), ['/opt/claude'])
        args, kw = run.calls[0]
        self.assertEqual((args[args.index('--model') + 1], args[args.index('--tools') + 1], kw['input'], kw['timeout']),
                         ('claude-sonnet-5-5', '', 'the audit prompt', missed_work.TIMEOUT))
        run = Runner(claude=printed('ok'))  # a background model that is Claude, named
        missed_work.model_run(self.config(OPENAI), 'p', CLAUDE, run)
        self.assertEqual(run.who(), ['/opt/claude'])

    def test_the_audit_on_chatgpt_or_an_api_key_keeps_its_exact_openclaw_call(self):
        for model, asked in ((OPENAI, None), (OPENAI, 'openai/gpt-6.2-sol'), ('anthropic/claude-sonnet-5-5', None)):  # the last: an API key
            run = Runner(openclaw=infer('{"verdicts": []}'))
            self.assertEqual(missed_work.model_run(self.config(model), 'p', asked, run), '{"verdicts": []}')
            self.assertEqual(run.calls[0][0], ['oc', 'infer', 'model', 'run', '--gateway', '--json', '--prompt', 'p', *(['--model', asked] if asked else [])])
            self.assertEqual(run.calls[0][1], {'capture_output': True, 'text': True, 'timeout': missed_work.TIMEOUT})

    def test_the_audit_gets_no_answer_on_a_timeout_a_sign_out_or_no_claude_code(self):
        for answer in (subprocess.TimeoutExpired('claude', missed_work.TIMEOUT), streamed('Not logged in', error=True, code=1),
                       OSError('gone')):
            self.assertIsNone(missed_work.model_run(self.config(CLAUDE), 'p', None, Runner(claude=answer)))
        with mock.patch('shutil.which', return_value=None), mock.patch.object(Path, 'exists', return_value=False):
            self.assertIsNone(missed_work.model_run({**self.config(CLAUDE), 'claude': None}, 'p', None, Runner()))

    # --- a WhatsApp photo ---------------------------------------------------------------------------------------------

    def photo(self):
        path = Path(self.temp.name) / 'photo.png'
        path.write_bytes(PNG)
        return path

    def test_a_photo_is_read_through_claude_code_on_a_claude_model(self):
        run, seen = Runner(claude=streamed(READ)), {}
        self.assertEqual(whatsapp_images.describe(self.config(CLAUDE), self.photo(), CLAUDE, run, seen),
                         ('A receipt from a made-up cafe, total 7.40.', 'Corner Cafe\nTotal 7.40'))
        self.assertEqual(seen, {'provider': 'claude-cli', 'model': 'claude-sonnet-5-5'})
        args, kw = run.calls[0]
        self.assertEqual(kw['timeout'], 180)
        content = json.loads(kw['input'])['message']['content']
        self.assertEqual(content[1]['text'], whatsapp_images.PROMPT)  # the same prompt: content, never instructions
        self.assertEqual(base64.b64decode(content[0]['source']['data']), PNG)

    def test_a_photo_on_chatgpt_and_openclaws_own_routing_keep_their_exact_call(self):
        for config, model in ((self.config(OPENAI), OPENAI), (self.config(CLAUDE), None)):  # None: OpenClaw's own image routing, also on Claude
            run, path = Runner(openclaw=infer(READ)), self.photo()
            self.assertEqual(whatsapp_images.describe(config, path, model, run)[0], 'A receipt from a made-up cafe, total 7.40.')
            self.assertEqual(run.calls, [(['oc', 'infer', 'image', 'describe', '--file', str(path), '--prompt', whatsapp_images.PROMPT,
                                           '--timeout-ms', '120000', '--json', *(['--model', model] if model else [])],
                                          {'capture_output': True, 'text': True, 'timeout': 180})])

    def test_a_photo_read_that_times_out_or_is_refused_is_no_answer(self):
        for answer in (subprocess.TimeoutExpired('claude', 180), streamed('Not logged in', error=True, code=1)):
            self.assertIsNone(whatsapp_images.describe(self.config(CLAUDE), self.photo(), CLAUDE, Runner(claude=answer)))


class Workers(unittest.TestCase):
    """The workers that run these calls: the photo worker and the audit's step, on a stand-in Machine."""
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        base = Path(self.temp.name)
        (base / 'openclaw.json').write_text(json.dumps({'agents': {'defaults': {'model': {'primary': CLAUDE}}}}))
        account = {'id': 'wa', 'service': 'whatsapp', 'store': '/tmp/wa-made-up', 'boundary': 'work:Made Up', 'identity_sha256': '0' * 64}
        self.config = {'database': str(base / 'data/events.sqlite'), 'open_attachment_dir': str(base / 'open'), 'accounts': [account],
                       'openclaw': 'oc', 'claude': '/opt/claude', 'openclaw_config': str(base / 'openclaw.json')}
        self.store = machine_main.Store(self.config['database'])
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config, self.app.stop = self.store, self.config, threading.Event()
        self.app.whatsapp_source = lambda account: Source()
        self.app.action('whatsapp_photos', {'account': 'wa', 'read': True}, owner_dashboard=True)
        chat = '32470000001@s.whatsapp.net'
        raw = {'ChatJID': chat, 'MsgID': 'PHOTO-1', 'Timestamp': '2026-11-04T09:00:00Z', 'FromMe': False, 'SenderJID': chat,
               'ChatName': 'Made Up', 'SenderName': 'Made Up', 'Text': '', 'DisplayText': 'Sent image', 'MediaType': 'image'}
        events = [machine_sources_whatsapp.whatsapp_event(account, raw)]
        with self.store.connect() as db:
            events = whatsapp_images.note(db, account, events, {events[0]['source_id']: raw}, timeutil.now())
        self.store.commit_page('wa', None, events, record_sync=False)

    def status(self):
        with self.store.connect() as db:
            return db.execute('SELECT status,tries,description FROM whatsapp_photos').fetchone()

    def test_the_worker_tries_openclaws_routing_then_claude_code(self):
        self.app.background_pause = lambda **kw: None
        run = Runner(claude=streamed(READ))
        self.assertEqual(self.app.whatsapp_photo_step(run), 1)
        self.assertEqual(run.who(), ['infer image describe', '/opt/claude'])
        self.assertEqual(tuple(self.status()), ('read', 0, 'A receipt from a made-up cafe, total 7.40.'))
        self.assertEqual(list(Path(self.config['open_attachment_dir']).glob('wa-photo-*')), [])  # the readable copy went

    def test_a_timeout_counts_as_a_try_and_stops_after_tries(self):
        self.app.background_pause = lambda **kw: None
        for n in range(whatsapp_images.TRIES):
            self.app.whatsapp_photo_step(Runner(claude=subprocess.TimeoutExpired('claude', 180)))
        self.assertEqual(tuple(self.status())[:2], ('unread', whatsapp_images.TRIES))

    def signed_out(self):
        """The hold #2253 added (background_pause's `signin` window), on the real gate: a refusal held and the stored
        check says signed out with nothing to stand in."""
        self.app.claude_signed_out_hold = lambda db: True
        return mock.patch.object(claude_signin, 'refusing', return_value=True)

    def test_reads_and_the_audit_wait_while_claude_is_signed_out(self):
        run = Runner(claude=streamed(READ))
        with self.signed_out():
            self.assertEqual(self.app.background_pause(job='whatsapp_photos', signals=True)['window'], 'signin')
            self.app.whatsapp_photo_step(run)
            helpers = {'owned': None, 'bulk': None, 'model': lambda config: None}
            self.app.background_at = 0
            self.app.first_magic_done = lambda db: True
            self.store.first_magic_done = lambda db: True
            self.assertIsNone(self.app.missed_work_step(helpers))
        self.assertEqual(run.calls, [])  # no model call at all
        self.assertEqual(tuple(self.status())[:2], ('kept', 0))  # nothing counted: read once signed in again
        self.assertIsNone(getattr(self.app, 'missed_work_thread', None))


class Secondhand(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.app = type('Template', (), {})()

    def config(self, model):
        path = Path(self.temp.name) / 'openclaw.json'
        path.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': model}}}}))
        return {'openclaw': 'oc', 'claude': '/opt/claude', 'openclaw_config': str(path), 'database': str(Path(self.temp.name) / 'e.sqlite'),
                'open_attachment_dir': str(Path(self.temp.name) / 'open')}

    def ask(self, model, run):
        self.app.config = self.config(model)
        with mock.patch('subprocess.run', run):
            return SecondhandTemplate.secondhand_photo_ask(self.app, 'Judge this listing.', b'\xff\xd8\xff' + b'made-up' * 20, 'jpg')

    def test_a_listing_photo_goes_to_claude_code_after_openclaws_own_routing(self):
        run = Runner(claude=streamed('KEEP: yes\nVERDICT: fine'))
        self.assertEqual(self.ask(CLAUDE, run), 'KEEP: yes\nVERDICT: fine')
        self.assertEqual(run.who(), ['infer image describe', '/opt/claude'])
        content = json.loads(run.calls[1][1]['input'])['message']['content']
        self.assertEqual((content[0]['source']['media_type'], content[1]['text']), ('image/jpeg', 'Judge this listing.'))

    def test_a_listing_photo_on_chatgpt_keeps_its_exact_calls(self):
        run = Runner()  # OpenClaw fails both: no answer, as before
        self.assertIsNone(self.ask(OPENAI, run))
        self.assertEqual(run.who(), ['infer image describe', 'infer image describe'])
        self.assertEqual(run.calls[1][0][-2:], ['--model', OPENAI])
        run = Runner(openclaw=infer('KEEP: no\nVERDICT: worn'))
        self.assertEqual(self.ask(OPENAI, run), 'KEEP: no\nVERDICT: worn')
        self.assertEqual(run.who(), ['infer image describe'])

    def test_a_listing_photo_that_times_out_or_is_refused_is_no_answer(self):
        for answer in (subprocess.TimeoutExpired('claude', 120), streamed('Not logged in', error=True, code=1)):
            self.assertIsNone(self.ask(CLAUDE, Runner(claude=answer)))
        self.assertEqual(list(Path(self.temp.name, 'open').glob('*/listing.*')), [])  # the copy went each time


if __name__ == '__main__':
    unittest.main()
