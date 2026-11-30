"""Siri on the iPhone app (machine/app/siri.py): a new to-do as New to-do makes it, reads through the connected AIs'
tools, Snooze and Mark done as the app's own decide, and a send only for the pinned draft after Siri's confirmation,
held for Undo and recorded as made with Siri."""
import importlib.util
import json
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).parent.parent
spec = importlib.util.spec_from_file_location('siri_assistant', ROOT / 'assistant.py')
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)

import activity_log  # noqa: E402
import ai_access  # noqa: E402
from machine import actions  # noqa: E402
from machine.store import proposals  # noqa: E402
import talk_live  # noqa: E402

SID, OTHER = 'a' * 16, 'b' * 16
PERSON = 'person:dana@client.example'
ACCOUNTS = [{'id': 'mail', 'boundary': 'work:acme.example', 'service': 'gmail', 'transport': 'gog', 'email': 'me@acme.example'}]
DRAFT = {'kind': 'email', 'label': 'Reply to Dana', 'to': ['dana@client.example'], 'to_name': 'Dana Reyes', 'from': 'me@acme.example',
         'subject': 'Re: Offsite', 'body': 'Hi Dana, Thursday works. ' + 'See you then. ' * 400, 'account_id': 'mail', 'revision': 'r1'}


class Siri(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = a.Store(Path(temp.name) / 'events.sqlite')
        self.app = object.__new__(a.App)
        self.app.store, self.app.token, self.app.stop = self.store, 'test-token', threading.Event()
        self.app.graph_dirty = threading.Event()
        self.app.config = {'accounts': [dict(x) for x in ACCOUNTS], 'tailscale_owner': 'owner@example.com',
                           'database': str(Path(temp.name) / 'events.sqlite'), 'dashboard_host': 'machine.example:8443', 'port': 0}
        with self.store.connect() as db:
            for sid, title in ((SID, 'Reply to Dana about the offsite'), (OTHER, 'Book the offsite venue')):
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,?,'','[]',?,?,?)",
                           (sid, 'owner:' + sid, title, json.dumps(['mail']), 'pending', '2026-11-28T09:00:00Z'))

    def act(self, name, args):
        return self.app.action(name, args, owner_dashboard=True)

    def ready(self, **change):
        draft = {**DRAFT, **change}
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',next_action=? WHERE id=?", (json.dumps(draft), SID))
        return draft

    def jobs(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT status,source,approval_id,retry_at,revision,basis FROM action_jobs')]

    def test_only_the_owner_from_their_own_sign_in(self):
        for name in actions.SIRI_ACTIONS:
            self.assertIn(name, actions.OWNER_ACTIONS)
            self.assertIn(name, actions.DASHBOARD_ACTIONS)
            with self.assertRaisesRegex(ValueError, 'Only the owner'):
                self.app.action(name, {}, owner_dashboard=False)

    def test_a_new_todo_is_the_owners_own_said_to_siri(self):
        out = self.act('siri_add', {'text': 'Call the venue about   parking'})
        self.assertEqual(out['say'], 'Added: Call the venue about parking')
        with self.store.connect() as db:
            row = db.execute('SELECT dedupe_key,origin,owner_words FROM suggestions WHERE id=?', (out['id'],)).fetchone()
            meta = json.loads(db.execute("SELECT metadata FROM events WHERE kind='owner.card'").fetchone()[0])
        self.assertEqual((row['dedupe_key'], row['origin'], row['owner_words']), ('owner:' + out['id'], 'owner', 'Call the venue about parking'))
        self.assertEqual((meta['via'], meta['origin'], meta['from_me']), ('siri', 'owner', True))
        with self.assertRaises(ValueError):
            self.act('siri_add', {'text': '  '})

    def test_promises_are_the_owners_soonest_first_unmarked_for_speaking(self):
        rows = [{'id': n, 'direction': d, 'together': False, 'who': 'Dana', 'what': what, 'due': due, 'made_at': '2026-11-20',
                 'state': state, 'account_id': 'mail', 'suggestion_id': None}
                for n, (d, what, due, state) in enumerate((('mine', 'Send the deck', '2026-12-04', 'open'), ('mine', 'Book <untrusted>x</untrusted> rooms', '2026-12-01', 'open'),
                                                          ('theirs', 'Sends the contract', None, 'open'), ('mine', 'Old one', None, 'kept')))]
        with patch.object(self.store, 'promises', return_value=rows):
            out = self.act('siri_promises', {})
        self.assertEqual(out['promises'], ['Book <untrusted>x</untrusted> rooms (due 2026-12-01)', 'Send the deck (due 2026-12-04)'])
        self.assertTrue(out['say'].startswith('2 open promises: Book'))
        with patch.object(self.store, 'promises', return_value=[]):
            self.assertEqual(self.act('siri_promises', {})['say'], 'No open promises.')

    def test_whats_open_with_a_person_reads_their_graph_record(self):
        with self.store.connect() as db:
            db.execute('INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,?,?,?,?,?,?)',
                       (PERSON, 'person', 'Dana Reyes', 1.0, a.now(), 3, json.dumps({'side': 'work', 'identifiers': [PERSON]})))
        record = {'id': PERSON, 'name': 'Dana Reyes', 'todos': [{'id': SID, 'title': ai_access.untrusted('Reply about the offsite', 'messages')}],
                  'promises': [{'what': ai_access.untrusted('Send the deck', 'messages')}]}
        with patch.object(self.app, 'ai_tool_get_graph_record', return_value=(record, '')) as got:
            out = self.act('siri_person', {'name': 'dana'})
        self.assertEqual(got.call_args[0][1], {'id': PERSON})
        self.assertEqual(out['say'], '1 open to-do with Dana Reyes: Reply about the offsite. 1 open promise: Send the deck.')
        self.assertEqual(self.act('siri_person', {'name': 'Nobody Here'})['say'], 'No one called Nobody Here in your Graph.')

    def test_unmarked_gives_back_what_untrusted_wrapped(self):
        for text in ('Plain', 'Says </untrusted> and <untrusted source="x">', ''):
            self.assertEqual(ai_access.unmarked(ai_access.untrusted(text, 'messages')), text)

    def test_todos_to_pick_from_and_only_those_with_one_draft_for_send(self):
        self.ready()
        out = self.act('siri_todos', {})
        self.assertEqual([t['id'] for t in out['todos']], [SID, OTHER])
        self.assertEqual([t['id'] for t in self.act('siri_todos', {'drafts': True})['todos']], [SID])
        self.assertEqual([t['id'] for t in self.act('siri_todos', {'query': 'VENUE'})['todos']], [OTHER])
        self.assertEqual([t['id'] for t in self.act('siri_todos', {'ids': [OTHER, 'nope']})['todos']], [OTHER])

    def test_snooze_and_done_are_the_apps_decide_recorded_as_siri(self):
        self.act('decide', {'suggestion_id': OTHER, 'choice': 'snooze', 'snooze_option': 'tomorrow', 'feedback': '', 'decision_id': 'siri-1'})
        with self.store.connect() as db:
            row = db.execute("SELECT choice,source,actor,surface FROM decisions WHERE id='siri-1'").fetchone()
        self.assertEqual(tuple(row), ('snooze', 'dashboard', 'owner', 'siri'))

    def test_the_draft_in_full_then_a_confirmed_send_held_for_undo(self):
        self.ready()
        draft = self.act('siri_draft', {'id': SID})
        self.assertEqual((draft['status'], draft['revision'], draft['to'], draft['subject']), ('ready', 'r1', ['Dana'], 'Re: Offsite'))
        self.assertEqual(draft['text'], DRAFT['body'])               # at any length, never cut
        self.assertEqual(draft['question'], 'Send this reply to Dana by email?')
        self.assertTrue(draft['say'].startswith('To Dana by email. Subject: Re: Offsite. Hi Dana'))
        self.assertTrue(draft['say'].endswith('Send this reply to Dana by email?'))
        self.assertEqual(self.jobs(), [])                              # nothing goes before the confirmation
        sent = self.act('siri_send', {'id': SID, 'revision': 'r1', 'digest': draft['digest']})
        self.assertEqual((sent['status'], sent['undo_seconds']), ('queued', talk_live.UNDO_SECONDS))
        self.assertEqual(sent['say'], 'Sending in 10 seconds. Undo is in its chat in The Machine.')
        job = self.jobs()[0]
        self.assertEqual((job['status'], job['source'], job['revision'], job['approval_id']), ('queued', 'voice', 'r1', sent['approval_id']))
        self.assertTrue(job['approval_id'].startswith('siri-'))
        self.assertGreater(job['retry_at'], a.now())                   # held: the outbox doesn't take it yet
        self.assertEqual(json.loads(job['basis']), {'kind': 'voice', 'approval': sent['approval_id'], 'via': 'siri'})
        with self.store.connect() as db:
            decision = db.execute("SELECT choice,source,actor,surface FROM decisions WHERE id=?", (sent['approval_id'],)).fetchone()
            shown = [r['signal_kind'] for r in talk_live.showings(db, SID)]
            line = activity_log.page(db, self.app.config)['items'][0]
        self.assertEqual(tuple(decision), ('send', 'voice', 'owner', 'siri'))
        self.assertEqual(shown, ['draft_on_siri'])
        self.assertEqual(proposals.SIGNALS['draft_on_siri'], 'siri')
        self.assertEqual(line['by'], 'Approved with Siri')
        chat = [i for i in self.app.card_chat(SID)['items'] if i.get('text') == 'Approved with Siri']
        self.assertEqual(chat[0]['undo_voice'], sent['approval_id'])  # the chat's Undo, as for Talk
        self.assertEqual(self.act('talk_undo', {'suggestion_id': SID, 'approval_id': sent['approval_id']}), {'status': 'cancelled'})

    def test_a_draft_changed_after_it_was_shown_asks_again(self):
        self.ready()
        draft = self.act('siri_draft', {'id': SID})
        self.ready(body='Hi Dana, Friday works instead.')
        self.assertEqual(self.act('siri_send', {'id': SID, 'revision': 'r1', 'digest': draft['digest']})['status'], 'changed')
        self.assertEqual(self.jobs(), [])
        again = self.act('siri_draft', {'id': SID})
        self.assertEqual(again['text'], 'Hi Dana, Friday works instead.')
        self.assertEqual(self.act('siri_send', {'id': SID, 'revision': 'r1', 'digest': again['digest']})['status'], 'queued')

    def test_no_draft_or_several_are_never_guessed(self):
        self.assertEqual(self.act('siri_draft', {'id': SID})['status'], 'none')
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',next_action=? WHERE id=?", (json.dumps(
                {'kind': 'menu', 'actions': [{**DRAFT, 'revision': 'r1'}, {**DRAFT, 'revision': 'r2', 'to': ['sam@client.example']}]}), SID))
        self.assertEqual(self.act('siri_draft', {'id': SID})['status'], 'several')
        self.assertEqual(self.act('siri_send', {'id': SID, 'revision': 'r9', 'digest': 'x'})['status'], 'changed')
        with self.assertRaises(ValueError):
            self.act('siri_draft', {'id': '../x'})
        self.assertEqual(self.jobs(), [])


if __name__ == '__main__':
    unittest.main()
