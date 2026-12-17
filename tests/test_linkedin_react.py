"""The owner's dashboard reaction on a LinkedIn message: off by default, the exact request LinkedIn's own client
sends, the reply's checks and send log, never sent twice. No live calls."""
import contextlib
import importlib.util
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import next_actions
from machine import reaction_send

spec = importlib.util.spec_from_file_location('linkedin_inbox_react', Path(__file__).parent.parent / 'integrations' / 'linkedin_inbox.py')
reader = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reader)

ACCOUNT = {'id': 'li', 'service': 'linkedin', 'transport': 'linkedin-inbox'}
CONV = 'urn:li:msg_conversation:(urn:li:fsd_profile:ME,2-ABC==)'
MSG = 'urn:li:msg_message:(urn:li:fsd_profile:ME,2-M1==)'
ROW = {'kind': 'linkedin.message', 'body': 'Shall we meet on Tuesday?'}
META = {'conversation_id': CONV, 'message_id': MSG, 'from_me': False}
ON = {'linkedin_reactions': True}

FAKE_PAGE = r"""
const [params, script] = process.argv.slice(-2), P = JSON.parse(params), asked = [];
globalThis.location = {origin: 'https://www.linkedin.com', pathname: '/robots.txt'};
globalThis.document = {cookie: 'JSESSIONID="ajax:1"'};
globalThis.fetch = async (u, o = {}) => {
  asked.push({u, method: o.method || 'GET', headers: o.headers, body: o.body ?? null});
  if (u === '/voyager/api/me') return {ok: true, status: 200, json: async () => ({data: {'*miniProfile': 'urn:li:fs_miniProfile:' + P.me}})};
  return {ok: P.status < 300, status: P.status, headers: {get: () => ''}};
};
eval(script)().then(r => console.log(JSON.stringify({r, asked})));
"""


class Gate(unittest.TestCase):
    def test_on_by_default_and_only_for_a_message_in_its_own_mailbox(self):
        action = reaction_send.target(ROW, META, ACCOUNT)
        self.assertEqual((action['mode'], action['conversation_id'], action['message_id']), ('multiple', CONV, MSG))
        self.assertTrue(reaction_send.allowed({}, ACCOUNT))
        self.assertFalse(reaction_send.allowed({'linkedin_reactions': False}, ACCOUNT))
        self.assertTrue(reaction_send.allowed(ON, ACCOUNT))
        self.assertFalse(reaction_send.allowed({'linkedin_inbox': '/elsewhere/reader'}, ACCOUNT))  # no react command there
        for blocked in ({'message_id': 'urn:li:msg_message:(urn:li:fsd_profile:OTHER,2-M1==)'}, {'conversation_id': 'li-thread'},
                        {'message_id': ''}, {'sent_echo': True}):
            self.assertIsNone(reaction_send.target(ROW, {**META, **blocked}, ACCOUNT), blocked)
        with patch.object(next_actions.subprocess, 'run') as run:
            with self.assertRaisesRegex(ValueError, 'available'):
                reaction_send.dispatch({'linkedin_reactions': False}, ROW, ACCOUNT, action, {'id': 'j1'}, '👍', '')
            run.assert_not_called()

    def test_transport_runs_the_readers_react_command_once(self):
        action = reaction_send.target(ROW, META, ACCOUNT)
        sender = next_actions.LinkedInTransport({'accounts': [ACCOUNT]})
        done = lambda out: subprocess.CompletedProcess([], 0, json.dumps(out), '')
        with patch.object(next_actions.subprocess, 'run', return_value=done({'sent': 'sent', 'status': 200})) as run:
            self.assertEqual(reaction_send.dispatch({}, ROW, ACCOUNT, action, {'id': 'j1'}, '👍', ''), {'message_id': MSG})
            self.assertEqual(run.call_args.args[0][1:], ['react', '--conversation', CONV, '--message', MSG, '--emoji', '👍',
                                                         '--send-id', 'assistant-j1', '--yes'])
            sender.react(action, {'id': 'j2'}, '', '👍')
            self.assertEqual(run.call_args.args[0][7:9], ['👍', '--remove'])
        for out, result in (({'sent': 'busy'}, {'rejected': 'busy'}), ({'sent': 'not-sent', 'code': 'wrong-mailbox'}, {'rejected': 'wrong-mailbox'}),
                            ({'sent': 'failed', 'status': 403}, {'rejected': 403}), ({'sent': 'uncertain'}, {})):
            with patch.object(next_actions.subprocess, 'run', return_value=done(out)):
                self.assertEqual(sender.react(action, {'id': 'j3'}, '👍', ''), result, out)


@unittest.skipUnless(shutil.which('node'), 'node is not installed')
class Request(unittest.TestCase):
    def page(self, me='ME', status=200, **params):
        script = reader.REACT_JS.replace('__PARAMS__', json.dumps({'conversation': CONV, 'message': MSG, 'emoji': '👍', 'remove': False, **params}))
        out = subprocess.run(['node', '-e', FAKE_PAGE, '--', json.dumps({'me': me, 'status': status}), script],
                             capture_output=True, text=True, timeout=60)
        self.assertEqual(out.returncode, 0, out.stderr)
        got = json.loads(out.stdout)
        return got['r'], got['asked']

    def test_the_request_linkedins_own_client_sends(self):
        result, asked = self.page()
        self.assertEqual(result, {'sent': 'sent', 'status': 200})
        me, post = asked
        self.assertEqual(me['u'], '/voyager/api/me')
        self.assertEqual((post['u'], post['method']), ('/voyager/api/voyagerMessagingDashMessengerMessages?action=reactWithEmoji', 'POST'))
        self.assertEqual(post['headers'], {'csrf-token': 'ajax:1', 'x-restli-protocol-version': '2.0.0', 'accept': 'application/json',
                                           'content-type': 'text/plain;charset=UTF-8'})
        self.assertEqual(json.loads(post['body']), {'messageUrn': MSG, 'emoji': '👍'})
        _, asked = self.page(remove=True)
        self.assertTrue(asked[1]['u'].endswith('?action=unreactWithEmoji'))

    def test_another_signed_in_account_or_a_refusal_writes_nothing_more(self):
        result, asked = self.page(me='SOMEONE')
        self.assertEqual((result, len(asked)), ({'error': 'wrong-mailbox'}, 1))
        self.assertEqual(self.page(status=403)[0], {'sent': 'failed', 'status': 403})
        self.assertEqual(self.page(status=502)[0], {'sent': 'uncertain', 'status': 502})


class Reader(unittest.TestCase):
    def setUp(self):
        folder = self.enterContext(tempfile.TemporaryDirectory())
        self.log = Path(folder) / 'sends.jsonl'
        self.enterContext(patch.object(reader, 'SENDS_LOG', self.log))
        self.enterContext(patch.dict(os.environ, {'LINKEDIN_INBOX_DRY_RUN': ''}))
        self.tab = self.enterContext(patch.object(reader, 'reply_tab', side_effect=lambda timing: contextlib.nullcontext(('tab', None))))
        self.evaluate = self.enterContext(patch.object(reader, 'evaluate', return_value={'sent': 'sent', 'status': 200}))

    def react(self, *extra, token='assistant-j1'):
        args = reader.argparse.Namespace(conversation=CONV, message=MSG, emoji='👍', remove=False, token=token, yes=True)
        for k, v in extra:
            setattr(args, k, v)
        with patch('builtins.print') as out:
            reader.cmd_react(args)
        return json.loads(out.call_args.args[0])

    def test_logged_before_and_after_and_never_sent_twice(self):
        self.assertEqual(self.react(), {'sent': 'sent', 'status': 200})
        self.assertEqual(self.react(), {'sent': 'sent'})
        self.evaluate.assert_called_once()
        entries = [json.loads(line) for line in self.log.read_text().splitlines()]
        self.assertEqual([(e['kind'], e['result'], e['emoji'], e['to']['message']) for e in entries],
                         [('reaction', 'intent', '👍', MSG), ('reaction', 'sent', '👍', MSG)])
        self.evaluate.return_value = {'error': 'wrong-mailbox'}
        self.assertEqual(self.react(token='assistant-j2'), {'sent': 'not-sent', 'code': 'wrong-mailbox'})

    def test_refuses_a_message_from_another_mailbox_and_a_dry_run_writes_nothing(self):
        with self.assertRaises(reader.Fail):
            self.react(('message', 'urn:li:msg_message:(urn:li:fsd_profile:OTHER,2-M1==)'))
        with self.assertRaises(reader.Fail):
            self.react(('yes', False))
        with patch.dict(os.environ, {'LINKEDIN_INBOX_DRY_RUN': '1'}):
            self.assertEqual(self.react(), {'sent': 'dry-run'})
        self.evaluate.assert_not_called()
        self.tab.assert_not_called()


if __name__ == '__main__':
    unittest.main()
