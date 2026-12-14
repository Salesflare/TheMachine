"""Standalone owner API: exact identity, immutable drafts, one confirmation and receipt-only recovery."""
import contextlib
import copy
import importlib.util
import io
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace

import linkedin_initial as initial
from machine.app.linkedin_initial import LinkedInInitialApp
from machine.actions import DASHBOARD_ACTIONS, OWNER_ACTIONS
from machine.owner_error import OwnerError

OWNER, MEMBER = 'urn:li:fsd_profile:OWNER', 'urn:li:fsd_profile:ADA'
CONVERSATION = 'urn:li:msg_conversation:(' + OWNER + ',C1)'
ACCOUNT = {'id': 'li', 'service': 'linkedin', 'transport': 'linkedin-inbox'}
CONFIG = {'accounts': [ACCOUNT]}


class Reader:
    def __init__(self, connected=False):
        self.calls = []
        self.found = {'complete': True, 'owner': OWNER, 'profile': {'slug': 'ada-example', 'member': MEMBER,
            'name': 'Ada Example', 'first': 'Ada', 'headline': 'CEO at Example', 'relationship': 'connected' if connected else None},
            'conversation': CONVERSATION if connected else None, 'messages': []}
        self.receipt = {'state': 'sent', 'token': 'job-one', 'owner': OWNER, 'member': MEMBER, 'body': 'Hi Ada, happy to connect!',
                        'profile': 'ada-example', 'status': 201, 'invitation': 'urn:li:invitation:ONE',
                        'conversation': CONVERSATION if connected else None,
                        'message': 'urn:li:msg_message:ONE' if connected else None}
        self.write_error = None

    def __call__(self, *args):
        self.calls.append(args)
        if args[0] == 'initial-context':
            return 0, copy.deepcopy(self.found), ''
        if args[0] == 'initial-status':
            return 0, copy.deepcopy(self.receipt), ''
        if self.write_error:
            raise self.write_error
        return 0, {'sent': 'sent'}, ''

    def writes(self):
        return [c for c in self.calls if '--yes' in c]


class Initial(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / 'jobs.sqlite'
        self.reader = Reader()
        self.args = {'token': 'job-one', 'account': 'li', 'owner': OWNER, 'profile': 'ada-example',
                     'body': self.reader.receipt['body']}

    @contextlib.contextmanager
    def connect(self):
        db = sqlite3.connect(self.path)
        try:
            db.row_factory = sqlite3.Row
            with db:
                yield db
        finally:
            db.close()

    def prepare(self, **args):
        return initial.prepare(self.connect, CONFIG, self.args | args, self.reader)

    def confirm(self, draft):
        return initial.confirm(self.connect, CONFIG, {'token': draft['token'], 'revision': draft['revision']}, self.reader)

    def test_invitation_prepares_without_sending_then_confirms_once(self):
        draft = self.prepare()
        self.assertEqual(draft['state'], 'prepared')
        self.assertEqual(self.reader.writes(), [])
        result = self.confirm(draft)
        self.assertEqual(result['state'], 'sent')
        self.assertEqual(result['receipt']['invitation'], 'urn:li:invitation:ONE')
        self.assertEqual(self.reader.writes()[0], ('invite', '--profile', 'ada-example', '--note', self.args['body'],
            '--expected-owner', OWNER, '--expected-recipient', MEMBER, '--initial-profile', 'ada-example',
            '--expected-history', initial.context_hash(self.reader.found), '--send-id', 'job-one', '--yes', '--json'))
        self.confirm(draft)
        self.assertEqual(len(self.reader.writes()), 1)

    def test_connected_initial_uses_exact_existing_thread(self):
        self.reader = Reader(connected=True)
        result = self.confirm(self.prepare())
        self.assertEqual(result['kind'], 'message')
        self.assertEqual(self.reader.writes()[0][:3], ('send', '--conversation', CONVERSATION))
        self.assertEqual(result['receipt']['message'], 'urn:li:msg_message:ONE')

    def test_same_draft_is_idempotent_and_changed_body_is_refused(self):
        draft = self.prepare()
        self.assertEqual(self.prepare(), draft)
        with self.assertRaises(OwnerError):
            self.prepare(body='A different text')
        self.assertEqual(len(self.reader.calls), 1)

    def test_new_token_cannot_replace_a_pending_or_uncertain_job(self):
        draft = self.prepare()
        self.reader.receipt['state'] = 'uncertain'
        self.confirm(draft)
        with self.assertRaises(OwnerError):
            self.prepare(token='replacement')
        self.assertEqual(len(self.reader.writes()), 1)

    def test_timeout_keeps_attempt_for_status_only(self):
        draft = self.prepare()
        self.reader.write_error = TimeoutError('lost response')
        self.reader.receipt['state'] = 'uncertain'
        self.assertEqual(self.confirm(draft)['state'], 'uncertain')
        self.assertEqual(self.confirm(draft)['state'], 'uncertain')
        self.assertEqual(len(self.reader.writes()), 1)
        self.reader.receipt['state'] = 'sent'
        self.assertEqual(initial.status(self.connect, CONFIG, draft['token'], self.reader)['state'], 'sent')
        self.assertEqual(len(self.reader.writes()), 1)

    def test_receipt_needs_exact_owner_recipient_body_and_token(self):
        for key in ('owner', 'member', 'body', 'token', 'profile'):
            with self.subTest(key=key), self.connect() as db:
                db.execute('DROP TABLE IF EXISTS linkedin_initial_jobs')
            draft = self.prepare()
            original = self.reader.receipt[key]
            self.reader.receipt[key] = 'different'
            self.assertEqual(self.confirm(draft)['state'], 'uncertain')
            self.reader.receipt[key] = original

    def test_connected_or_skipped_is_not_a_sent_receipt(self):
        for state in ('connected', 'skipped', 'sending', 'dry-run'):
            self.reader.receipt['state'] = state
            draft = self.prepare()
            self.assertNotEqual(self.confirm(draft)['state'], 'sent')

    def test_new_reply_between_prepare_and_confirm_prevents_write(self):
        draft = self.prepare()
        self.reader.found['messages'] = [{'urn': 'urn:li:msg_message:REPLY', 'text': 'No thanks', 'fromMe': False, 'at': 1}]
        with self.assertRaises(OwnerError):
            self.confirm(draft)
        self.assertEqual(self.reader.writes(), [])
        with self.connect() as db:
            self.assertEqual(initial.load(db, draft['token'])['confirm_started'], 0)

    def test_changed_revision_prevents_any_read_or_send(self):
        draft = self.prepare()
        with self.assertRaises(OwnerError):
            initial.confirm(self.connect, CONFIG, {'token': draft['token'], 'revision': 'wrong'}, self.reader)
        self.assertEqual(len(self.reader.calls), 1)

    def test_incomplete_or_wrong_owner_history_never_prepares(self):
        for key, value in (('complete', False), ('owner', 'other'), ('messages', None)):
            with self.subTest(key=key):
                previous = self.reader.found[key]
                self.reader.found[key] = value
                with self.assertRaises(OwnerError):
                    self.prepare()
                self.reader.found[key] = previous

    def test_pending_invitation_never_prepares(self):
        self.reader.found['profile']['relationship'] = 'invited'
        with self.assertRaises(OwnerError):
            self.prepare()

    def test_connected_without_existing_thread_is_held(self):
        self.reader.found['profile']['relationship'] = 'connected'
        with self.assertRaises(OwnerError):
            self.prepare()

    def test_note_limit_and_normalization_are_exact(self):
        for body in ('x' * 201, 'Hi\nAda', ' hi', 'hi ', ''):
            with self.subTest(body=body), self.assertRaises(OwnerError):
                self.prepare(body=body)

    def test_actions_off_or_wrong_account_never_reads(self):
        for config in ({'accounts': [ACCOUNT | {'actions': False}]}, {'accounts': []}):
            with self.assertRaises(OwnerError):
                initial.prepare(self.connect, config, self.args, self.reader)
        self.assertEqual(self.reader.calls, [])

    def test_owner_only_actions_registered_and_reject_agents(self):
        app = LinkedInInitialApp()
        for name in app.ACTIONS:
            self.assertIn(name, OWNER_ACTIONS)
            self.assertIn(name, DASHBOARD_ACTIONS)
            with self.assertRaises(OwnerError):
                app.linkedin_initial_action(name, {}, False)

    def test_intent_is_committed_before_the_only_write(self):
        reader = self.reader
        def checking(*args):
            if '--yes' in args:
                with self.connect() as db:
                    row = initial.load(db, 'job-one')
                    self.assertEqual(row['confirm_started'], 1)
                    self.assertEqual(row['state'], 'uncertain')
            return reader(*args)
        draft = self.prepare()
        with patch.object(initial.linkedin_welcome, 'Reader', return_value=checking):
            initial.confirm(self.connect, CONFIG, {'token': 'job-one', 'revision': draft['revision']})


class NativeReceipt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec = importlib.util.spec_from_file_location('initial_native', Path('integrations/linkedin_inbox.py'))
        cls.native = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.native)

    def status(self, entries):
        with patch.object(self.native, 'send_entries', return_value=(entries, False)), contextlib.redirect_stdout(io.StringIO()) as out:
            self.native.cmd_initial_status(SimpleNamespace(token='one'))
        return json.loads(out.getvalue())

    def intent(self):
        return {'token': 'one', 'kind': 'invite', 'result': 'intent', 'text': 'Hi Ada', 'at': '2026-12-01T10:00:00Z',
                'to': {'owner': OWNER, 'member': MEMBER, 'slug': 'ada-example'}}

    def test_success_has_exact_native_receipt(self):
        intent = self.intent()
        done = intent | {'result': 'sent', 'status': 201, 'invitation': 'urn:li:invitation:ONE'}
        result = self.status([intent, done])
        self.assertEqual(result['state'], 'sent')
        self.assertEqual((result['owner'], result['member'], result['body'], result['invitation']),
                         (OWNER, MEMBER, 'Hi Ada', 'urn:li:invitation:ONE'))

    def test_changed_body_or_identity_does_not_verify(self):
        intent = self.intent()
        for bad in ({'text': 'Other'}, {'to': intent['to'] | {'owner': 'other'}}, {'to': intent['to'] | {'member': 'other'}}, {'status': 500}):
            self.assertEqual(self.status([intent, intent | {'result': 'sent', 'status': 201} | bad])['state'], 'uncertain')

    def test_connected_or_pending_does_not_verify_uncertain_invitation(self):
        with patch.object(self.native, 'run', side_effect=AssertionError('No connection inference allowed')):
            self.assertEqual(self.status([self.intent()])['state'], 'uncertain')

    def test_same_lease_history_change_prevents_intent(self):
        args = SimpleNamespace(expected_history='old', initial_profile='ada-example', expected_owner=OWNER)
        with patch.object(self.native, 'evaluate_when_ready', return_value=Reader().found), patch.object(self.native, 'load_ids', return_value={}):
            self.assertFalse(self.native.initial_check('owned-tab', args))


if __name__ == '__main__':
    unittest.main()
