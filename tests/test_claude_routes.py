"""Model calls that had no Claude route (machine/models/claude_print.py): the weekly missed-work audit (missed_work.model_run), a
WhatsApp photo's read (photo_reading.describe) and a second-hand listing's photo check (machine.app.secondhand). On a Claude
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

import datetime as dt

from machine.models import claude_print
from machine.learning import missed_work
import model_check
import models
from machine import timeutil
from machine.ai import photo_reading
from machine.sources import whatsapp_images
import machine.main as machine_main
import machine.sources.whatsapp as machine_sources_whatsapp
from machine import claude_signin, openclaw_cli
from machine.store.first_look import note_model_check
from machine.app.secondhand import SecondhandTemplate
from seams import patch_everywhere

CLAUDE, OPENAI = 'claude-cli/claude-sonnet-5-5', 'openai/gpt-6.1-sol'
PNG = b'\x89PNG\r\n\x1a\n' + b'\x00\x00\x00\rIHDR' + bytes(range(200))  # made-up bytes after a real header
READ = 'DESCRIPTION: A receipt from a made-up cafe, total 7.40.\nTEXT: Corner Cafe\nTotal 7.40'


def streamed(text, error=False, code=0):
    rows = [{'type': 'system', 'subtype': 'init', 'tools': []}, {'type': 'assistant'},
            {'type': 'result', 'is_error': error, 'result': text}]
    return subprocess.CompletedProcess([], code, '\n'.join(json.dumps(r) for r in rows), '')


def printed(text):
    return subprocess.CompletedProcess([], 0, json.dumps({'type': 'result', 'is_error': False, 'result': text}), '')


def printed_error(text):
    return subprocess.CompletedProcess([], 1, json.dumps({'type': 'result', 'is_error': True, 'result': text}), '')


SIGNED_OUT = 'Not logged in · Please run /login'  # Claude Code's own words (claude_signin.SIGNED_OUT)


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
        claude_signin.reset(); self.addCleanup(claude_signin.reset)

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

    def test_the_audit_gets_no_answer_on_a_timeout_or_no_claude_code_and_a_sign_out_is_noted(self):
        for answer in (subprocess.TimeoutExpired('claude', missed_work.TIMEOUT), printed_error('Overloaded'), OSError('gone')):
            self.assertIsNone(missed_work.model_run(self.config(CLAUDE), 'p', None, Runner(claude=answer)))
        with mock.patch('shutil.which', return_value=None), mock.patch.object(Path, 'exists', return_value=False):
            self.assertIsNone(missed_work.model_run({**self.config(CLAUDE), 'claude': None}, 'p', None, Runner()))
        self.assertFalse(claude_signin.refusing())  # none of those is a sign-out
        with self.assertRaises(missed_work.SignedOut):
            missed_work.model_run(self.config(CLAUDE), 'p', None, Runner(claude=printed_error(SIGNED_OUT)))
        self.assertTrue(claude_signin.refusing())

    # --- a WhatsApp photo ---------------------------------------------------------------------------------------------

    def photo(self):
        path = Path(self.temp.name) / 'photo.png'
        path.write_bytes(PNG)
        return path

    def test_a_photo_is_read_through_claude_code_on_a_claude_model(self):
        run, seen = Runner(claude=streamed(READ)), {}
        self.assertEqual(photo_reading.describe(self.config(CLAUDE), self.photo(), CLAUDE, run, seen),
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
            self.assertEqual(photo_reading.describe(config, path, model, run)[0], 'A receipt from a made-up cafe, total 7.40.')
            self.assertEqual(run.calls, [(['oc', 'infer', 'image', 'describe', '--file', str(path), '--prompt', whatsapp_images.PROMPT,
                                           '--timeout-ms', '120000', '--json', *(['--model', model] if model else [])],
                                          {'capture_output': True, 'text': True, 'timeout': 180})])

    def test_a_photo_read_that_times_out_is_no_answer_and_a_sign_out_is_noted(self):
        for answer in (subprocess.TimeoutExpired('claude', 180), streamed('Overloaded', error=True, code=1)):
            self.assertIsNone(photo_reading.describe(self.config(CLAUDE), self.photo(), CLAUDE, Runner(claude=answer)))
        self.assertFalse(claude_signin.refusing())
        with self.assertRaises(photo_reading.SignedOut):
            photo_reading.describe(self.config(CLAUDE), self.photo(), CLAUDE, Runner(claude=streamed(SIGNED_OUT, error=True, code=1)))
        self.assertTrue(claude_signin.refusing())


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
        self.store.commit_page('wa', None, events, record_sync=False)
        with self.store.connect() as db:
            whatsapp_images.note(db, account, events, {events[0]['source_id']: raw}, timeutil.now())
        claude_signin.reset(); self.addCleanup(claude_signin.reset)
        # OpenClaw's main model, as its openclaw.json here says (main_model reads the real one under HOME otherwise)
        patcher = patch_everywhere(models, 'main_model', return_value=CLAUDE); patcher.start(); self.addCleanup(patcher.stop)

    def status(self):
        with self.store.connect() as db:
            return db.execute('SELECT status,tries,description FROM whatsapp_photos').fetchone()

    def test_the_worker_asks_the_small_model_on_claude_code_first(self):
        """The first pass's small model (models.small_model): Haiku through Claude Code on this route."""
        self.app.background_pause = lambda **kw: None
        run = Runner(claude=streamed(READ))
        self.assertEqual(self.app.whatsapp_photo_step(run), 1)
        self.assertEqual(run.who(), ['/opt/claude'])
        self.assertIn('haiku', run.calls[0][0])
        self.assertEqual(tuple(self.status()), ('read', 0, 'A receipt from a made-up cafe, total 7.40.'))
        self.assertEqual(list(Path(self.config['open_attachment_dir']).glob('wa-photo-*')), [])  # the readable copy went

    def test_a_timeout_counts_as_a_try_waits_and_stops_after_tries(self):
        """Every model in order (the small one, OpenClaw's routing, the main one), one try counted per read, the next
        read after its backoff, and none after TRIES: each read a failed `photo` run from when it started."""
        from pinned import pinned
        self.app.background_pause = lambda **kw: None
        with pinned('2026-11-04T10:00:00+00:00') as pin:
            for n in range(whatsapp_images.TRIES):
                run = Runner(claude=subprocess.TimeoutExpired('claude', 180))
                self.app.whatsapp_photo_step(run)
                self.assertEqual(run.who(), ['/opt/claude', 'infer image describe', '/opt/claude'])
                again = Runner(claude=subprocess.TimeoutExpired('claude', 180))
                self.app.whatsapp_photo_step(again)
                self.assertEqual(again.calls, [])  # waiting out its backoff
                pin.move(seconds=whatsapp_images.BACKOFF[min(n, len(whatsapp_images.BACKOFF) - 1)])
            self.assertEqual(tuple(self.status())[:2], ('unread', whatsapp_images.TRIES))
            late = Runner(claude=streamed(READ))
            pin.move(days=1)
            self.app.whatsapp_photo_step(late)
            self.assertEqual(late.calls, [])  # left as it was
        with self.store.connect() as db:
            runs = db.execute("SELECT r.status,a.fail_reason FROM runs r JOIN run_attempts a ON a.run_id=r.id AND a.attempt=1 WHERE r.kind='photo'").fetchall()
            tries = db.execute("SELECT a.asked_provider,a.asked_model,a.status,a.fail_reason FROM run_attempts a JOIN runs r ON a.run_id=r.id "
                               "WHERE r.kind='photo' ORDER BY r.started_at,a.attempt").fetchall()
        self.assertEqual([tuple(r) for r in runs], [('failed', 'no_answer')] * whatsapp_images.TRIES)
        self.assertEqual([tuple(r) for r in tries][:3], [('claude-cli', 'haiku', 'failed', 'no_answer'), ('default', 'default', 'failed', 'no_answer'),
                                                         (*CLAUDE.split('/'), 'failed', 'no_answer')])  # each model a try of its own
        self.assertEqual(len(tries), 3 * whatsapp_images.TRIES)

    def test_an_anthropic_main_pinned_to_claude_code_keeps_its_small_model_on_that_route(self):
        """`anthropic/*` pinned to Claude Code with an exact main: Haiku goes by the form that is pinned, never an
        `anthropic/haiku` that would leave Claude Code's route."""
        import chat_model
        import models
        config = json.loads(Path(self.config['openclaw_config']).read_text())
        exact = 'anthropic/claude-opus-5'
        config['agents']['defaults']['model'] = {'primary': exact}
        config['agents']['defaults']['models'] = {exact: {'agentRuntime': {'id': 'claude-cli'}}}
        Path(self.config['openclaw_config']).write_text(json.dumps(config))
        self.assertTrue(chat_model.claude_code(self.config, exact))
        self.assertFalse(chat_model.claude_code(self.config, 'anthropic/haiku'))
        self.assertEqual(models.small_model(self.config), ('claude-cli/haiku', 'off'))
        self.assertEqual(self.app.whatsapp_photo_models(), ['claude-cli/haiku', None, exact])

    # Claude Code signs out between two of the AI's checks: the last one passed, so #2253's hold (background_pause's
    # `signin` window) isn't on yet. Everything below is the real gate: no stand-in for background_pause, the hold or
    # the stored check; the AI's own probe alone is a stand-in.

    def check(self, ok):
        self.app.model_check_run(CLAUDE, True, lambda config, model: (ok, None if ok else SIGNED_OUT))

    def holds(self):
        return (self.app.background_pause(job='whatsapp_photos', signals=True) or {}).get('window') == 'signin'

    def rechecked(self):
        with self.store.connect() as db:
            return model_check.due(model_check.last(db), CLAUDE, model_check.sign_in_stamp(self.config),
                                   dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=1), True)

    def test_a_sign_out_found_by_a_photo_read_uses_no_try_and_holds_reads_until_signed_in(self):
        self.check(True)
        self.assertFalse(self.holds())
        self.app.whatsapp_photo_step(Runner(claude=streamed(SIGNED_OUT, error=True, code=1)))
        self.assertEqual(tuple(self.status())[:2], ('kept', 0))  # no try used: it is read once signed in again
        self.assertTrue(claude_signin.refusing())
        self.assertTrue(self.rechecked())  # the AI's check comes round soon, not in an hour
        self.check(False)  # and says the same
        self.assertTrue(self.holds())
        run = Runner(claude=streamed(READ))
        for _ in range(whatsapp_images.TRIES + 1):
            self.app.whatsapp_photo_step(run)
        self.assertEqual(run.calls, [])  # held: no model call, no try
        self.assertEqual(tuple(self.status())[:2], ('kept', 0))
        self.check(True)  # signed in again
        self.assertFalse(self.holds())
        self.app.whatsapp_photo_step(run)
        self.assertEqual(tuple(self.status())[:2], ('read', 0))

    def test_a_sign_out_found_by_the_audit_leaves_it_due_and_holds_it(self):
        self.check(True)
        self.app.owner_emails = lambda: set()
        self.app.background_at = 0
        self.store.first_magic_done = lambda db: True
        with self.store.connect() as db:
            audit = missed_work.begin(db)
        state = {'prompt': 'the audit prompt', 'population': 9, 'skipped': {}}
        fake = Path(self.temp.name) / 'claude'  # a faked Claude Code: signed out, in its own words
        fake.write_text('#!/bin/sh\ncat >/dev/null\necho \'{"type": "result", "is_error": true, "result": "Not logged in \\u00b7 Please run /login"}\'\nexit 1\n')
        fake.chmod(0o700)
        self.config['claude'] = str(fake)
        with mock.patch.object(missed_work, 'prepare', lambda *a, **k: state):
            self.assertEqual(self.app.missed_work_run(audit, {'model': lambda config: None}), {'error': missed_work.SIGNED_OUT})
        with self.store.connect() as db:
            self.assertTrue(missed_work.due(db))  # not this week's audit: it judged nothing
            self.assertEqual(db.execute('SELECT status,error FROM missed_audits').fetchone()[:], ('error', missed_work.SIGNED_OUT))  # kept
        self.assertTrue(claude_signin.refusing())
        self.assertTrue(self.rechecked())
        self.check(False)
        helpers = {'owned': None, 'bulk': None, 'model': lambda config: None}
        self.assertIsNone(self.app.missed_work_step(helpers))  # held
        self.assertIsNone(getattr(self.app, 'missed_work_thread', None))
        self.check(True)
        self.app.missed_work_run = lambda audit_id, helpers: None
        self.assertTrue(self.app.missed_work_step(helpers))  # signed in again: the week's audit starts
        self.app.missed_work_thread.join(5)
        with self.store.connect() as db:  # an audit that ran counts as this week's again
            missed_work.save(db, db.execute("SELECT id FROM missed_audits WHERE status='running'").fetchone()[0], {'error': 'no_answer'})
            self.assertFalse(missed_work.due(db))


class Secondhand(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.app = type('Template', (), {})()
        self.app.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        claude_signin.reset(); self.addCleanup(claude_signin.reset)

    def config(self, model):
        path = Path(self.temp.name) / 'openclaw.json'
        path.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': model}}}}))
        return {'openclaw': 'oc', 'claude': '/opt/claude', 'openclaw_config': str(path), 'database': str(Path(self.temp.name) / 'e.sqlite'),
                'open_attachment_dir': str(Path(self.temp.name) / 'open')}

    def ask(self, model, run):
        self.app.config = self.config(model)
        with mock.patch('subprocess.run', run), mock.patch.object(openclaw_cli, '_run', run):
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

    def test_a_listing_photo_that_times_out_or_is_refused_is_no_answer_and_a_sign_out_is_noted(self):
        for answer in (subprocess.TimeoutExpired('claude', 120), streamed('Overloaded', error=True, code=1)):
            self.assertIsNone(self.ask(CLAUDE, Runner(claude=answer)))
        self.assertFalse(claude_signin.refusing())
        with self.app.store.connect() as db:
            note_model_check(db, {'model': CLAUDE, 'ok': True, 'at': timeutil.now(), 'failed': 0})
        self.assertIsNone(self.ask(CLAUDE, Runner(claude=streamed(SIGNED_OUT, error=True, code=1))))
        self.assertTrue(claude_signin.refusing())
        with self.app.store.connect() as db:
            self.assertTrue(model_check.last(db)['recheck'])  # the AI's check comes round soon
        self.assertEqual(list(Path(self.temp.name, 'open').glob('*/listing.*')), [])  # the copy went each time


if __name__ == '__main__':
    unittest.main()
