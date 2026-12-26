import json
from pathlib import Path
import tempfile
import unittest

from machine.main import App, Store
from machine.store import proposals
import next_actions
from machine.timeutil import now


class ResponseOptions(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.store = Store(Path(directory.name) / 'store.db')
        self.config = {'accounts': [{'id': 'work', 'service': 'gmail', 'transport': 'gog', 'email': 'owner@example.com'}]}
        self.app = object.__new__(App)
        self.app.store, self.app.config = self.store, self.config
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'msg', 'kind': 'gmail.message',
            'occurred_at': now(), 'title': 'Room options', 'body': 'Thursday is open.', 'metadata': {}, 'deleted': False}])
        self.sid = self.store.suggest('room', 'Reply about the room', 'The library offered Thursday.', [1])['id']
        self.store.decide(self.sid, 'accept', '', 'accept', 'dashboard')
        self.options = {'alternative': {'label': 'Hold out for Saturday', 'body': 'Could we wait for Saturday instead?',
            'reason': 'The reading group leader is only available on Saturday.'},
            'change_pills': [{'text': 'Ask about the Saturday waitlist', 'reason': 'The group leader usually takes Saturday.'}]}

    def save(self, **extra):
        return self.app.action('prepare', {'suggestion_id': self.sid, 'body': 'The library reply is ready.',
            'next_action': {'kind': 'email', 'account_id': 'work', 'to': ['library@example.com'],
                            'subject': 'Reading group', 'body': 'Please hold the room on Thursday.'},
            'outcome': 'needs_you', 'needs': 'Check the draft and send it', **extra})

    def card(self):
        return next(r for r in self.store.snapshot(self.config['accounts'], connectors=False)['suggestions'] if r['id'] == self.sid)

    def test_preparation_reload_and_select_one_draft(self):
        self.save(response_options=self.options)
        draft, = self.card()['next_actions']
        self.assertEqual(draft['response_options']['change_pills'], self.options['change_pills'])
        other = draft['response_options']['alternative']
        self.assertEqual(other['body'], self.options['alternative']['body'])
        old = draft['revision']
        self.assertIsNone(next_actions.selected(draft, other['revision']))  # preview is not an executable action
        args = {'suggestion_id': self.sid, 'revision': old, 'alternative': other['revision']}
        with self.assertRaises(ValueError):
            self.app.action('revise_draft', args)
        with self.assertRaises(ValueError):
            self.app.action('revise_draft', {**args, 'alternative': 'stale'}, owner_dashboard=True)
        saved = self.app.action('revise_draft', args, owner_dashboard=True)
        current, = self.card()['next_actions']
        self.assertEqual(current['revision'], other['revision'])
        self.assertEqual((current['to'], current['subject'], saved['body']), (draft['to'], draft['subject'], other['body']))
        self.assertNotIn('response_options', current)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM action_jobs').fetchone()[0], 0)
            history = proposals.history(db, self.sid)
            self.assertEqual(history[-2]['next_action']['response_options']['alternative'], other)
            self.assertEqual(history[-1]['made_by'], 'selected_alternative')
            self.assertEqual(db.execute('SELECT source FROM draft_edits').fetchone()[0], 'alternative')
        self.assertFalse(self.store.behaviour()['edits'])
        with self.assertRaises(ValueError):
            self.store.confirm_action(self.sid, old, 'old-approval', 'dashboard')

    def test_default_still_saves_and_optional_metadata_cannot_add_a_send(self):
        self.save()
        original, = self.card()['next_actions']
        self.assertNotIn('response_options', original)
        malformed = {'alternative': {**self.options['alternative'], 'subject': 'New\nBcc: bad'},
                     'change_pills': [self.options['change_pills'][0]] * 3 + [{'text': 'Fourth pill', 'reason': 'Extra'}]}
        self.save(response_options=malformed)
        draft, = self.card()['next_actions']
        self.assertEqual(draft['revision'], original['revision'])
        self.assertNotIn('alternative', draft['response_options'])
        self.assertEqual(draft['response_options']['change_pills'], self.options['change_pills'])
        self.store.confirm_action(self.sid, original['revision'], 'approval', 'dashboard')  # queues only, no worker
        with self.store.connect() as db:
            payload = json.loads(db.execute('SELECT payload FROM action_jobs').fetchone()[0])
        self.assertNotIn('response_options', payload)
        self.assertEqual(payload['body'], original['body'])
