"""Siri on the iPhone app (machine/app/siri.py): a new to-do as New to-do makes it, reads through the connected AIs'
tools, Snooze and Mark done as the app's own decide, and a send only for the pinned draft after Siri's confirmation,
held for Undo and recorded as made with Siri."""
import datetime as dt
import importlib.util
import json
import tempfile
import threading
import unittest
import zoneinfo
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).parent.parent
spec = importlib.util.spec_from_file_location('siri_assistant', ROOT / 'assistant.py')
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)

from machine.runs import activity_log  # noqa: E402
from machine import ai_access  # noqa: E402
from machine import actions  # noqa: E402
from machine.store import proposals  # noqa: E402
from machine import talk_live  # noqa: E402
import timeutil  # noqa: E402
from seams import patch_everywhere  # noqa: E402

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

    def test_ask_runs_the_connectors_tools_and_never_sends(self):
        prompts = []

        def model(_config, text):
            prompts.append(text)
            if 'Round 1' not in text:
                return '{"calls": [{"tool": "list_todos", "args": {}}, {"tool": "send_draft", "args": {"id": "' + SID + '"}}]}'
            return '{"answer": "Two: reply to Dana, and book the venue."}'

        self.app.ask_model = model
        self.app.ask_tool = lambda question, **_more: {'error': 'Not here'}  # Ask itself: tests/test_owner_ask.py
        self.ready()
        out = self.act('siri_ask', {'text': "What's on my to-do list?", 'via': 'android'})
        self.assertEqual(out, {'say': 'Two: reply to Dana, and book the venue.'})
        self.assertIn('asking you on the Android assistant', prompts[0])
        self.assertIn('Reply to Dana about the offsite', prompts[1])
        self.assertIn('send_draft: {"error":"No tool send_draft here"}', prompts[1])
        self.assertEqual(self.jobs(), [])  # nothing sent, nothing queued
        with self.assertRaises(ValueError):
            self.act('siri_ask', {'text': ' '})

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

    def test_slack_whatsapp_and_doc_drafts_are_sent_with_siri_too(self):
        for kind, draft, question in (
                ('slack', {'kind': 'slack', 'label': 'Reply', 'to': ['Robin'], 'body': 'On it.', 'account_id': 'mail', 'revision': 's1'},
                 'Send this Slack message to Robin?'),
                ('whatsapp', {'kind': 'whatsapp', 'label': 'Reply', 'to': ['Robin'], 'body': 'On it.', 'account_id': 'mail', 'revision': 'w1'},
                 'Send this WhatsApp message to Robin?'),
                ('doc_write', {'kind': 'doc_write', 'label': 'Plan', 'op': 'create', 'title': 'Plan', 'body': 'Goals', 'account_id': 'mail',
                               'revision': 'd1'}, 'Create this doc?')):
            with self.subTest(kind):
                with self.store.connect() as db:
                    db.execute("UPDATE suggestions SET status='prepared',next_action=? WHERE id=?", (json.dumps(draft), OTHER))
                self.assertIn(OTHER, [t['id'] for t in self.act('siri_todos', {'drafts': True})['todos']])
                got = self.act('siri_draft', {'id': OTHER})
                self.assertEqual((got['status'], got['question']), ('ready', question))
                self.assertTrue(got['say'].endswith(question))

    def test_cc_bcc_and_attachments_are_shown_and_said(self):
        self.ready(cc=['sam@client.example'], bcc=['me@acme.example'], attachments=[{'name': 'offsite.pdf', 'sha256': 'x'}])
        draft = self.act('siri_draft', {'id': SID})
        self.assertEqual((draft['cc'], draft['bcc'], draft['attachments']), (['sam@client.example'], ['me@acme.example'], ['offsite.pdf']))
        self.assertIn('Cc: sam@client.example. Bcc: me@acme.example. Subject: Re: Offsite.', draft['say'])
        self.assertIn('Attachments: offsite.pdf. Send this email to Dana?', draft['say'])

    def test_everyone_is_named_or_counted(self):
        crowd = [f'person{n}@club.example' for n in range(30)]
        self.ready(cc=crowd)
        draft = self.act('siri_draft', {'id': 'a' * 16})
        self.assertEqual(draft['cc'], crowd)
        self.assertIn('person4@club.example and 25 more', draft['say'])

    def test_snooze_and_done_are_the_apps_decide_recorded_as_siri(self):
        self.act('decide', {'suggestion_id': OTHER, 'choice': 'snooze', 'snooze_option': 'tomorrow', 'feedback': '', 'decision_id': 'siri-1'})
        with self.store.connect() as db:
            row = db.execute("SELECT choice,source,actor,surface FROM decisions WHERE id='siri-1'").fetchone()
        self.assertEqual(tuple(row), ('snooze', 'dashboard', 'owner', 'siri'))

    def test_tomorrow_in_words_is_tomorrow_and_the_day_is_said(self):
        zone = zoneinfo.ZoneInfo('Europe/Brussels')
        at = lambda day, hour, minute=0: dt.datetime(2027, 1, day, hour, minute, tzinfo=zone).astimezone(dt.timezone.utc).isoformat()  # noqa: E731
        # Jan 8 2027 is a Friday. In words tomorrow goes by the clock, also at 01:30 on Saturday; a button's day starts at 03:00
        for n, (when, said, day, name) in enumerate(((at(8, 21), 'tomorrow', 9, 'Sat'), (at(9, 15), 'tomorrow', 10, 'Sun'), (at(10, 15), 'tomorrow', 11, 'Mon'),
                                                     (at(9, 1, 30), 'tomorrow', 10, 'Sun'), (at(9, 1, 30), '3d', 12, 'Tue'), (at(7, 15), '3d', 10, 'Sun'), (at(9, 15), '1w', 16, 'Sat'))):
            for words in ({'decision_id': 'siri-w%d' % n}, {'decision_id': 'android-w%d' % n}, {'decision_id': 'talk-w%d' % n, 'snooze_said': True}, {'decision_id': 'tap-w%d' % n}):
                with self.subTest(when=when, words=words), patch.object(self.app, 'is_work_suggestion', return_value=True), patch_everywhere(timeutil, 'now', return_value=when):
                    with self.store.connect() as db:
                        db.execute("UPDATE suggestions SET status='pending',snoozed_until=NULL WHERE id=?", (OTHER,))
                    out = self.act('decide', {'suggestion_id': OTHER, 'choice': 'snooze', 'snooze_option': said, 'feedback': '', **words})
                    landed = dt.datetime.fromisoformat(out['snoozed_until']).astimezone(zone)
                    if words['decision_id'].startswith('tap'):   # a button shows its day, and waits for a work day
                        self.assertLess(landed.weekday(), 5)
                        self.assertNotIn('say', out)
                    else:
                        self.assertEqual(landed.day, day)
                        self.assertIn(name, out['say'])

    def test_the_draft_in_full_then_a_confirmed_send_held_for_undo(self):
        self.ready()
        draft = self.act('siri_draft', {'id': SID})
        self.assertEqual((draft['status'], draft['to'], draft['subject'], draft['how']), ('ready', ['Dana'], 'Re: Offsite', 'by email'))
        self.assertRegex(draft['confirm'], r'^siri-[a-f0-9]{32}$')
        self.assertNotIn('digest', draft)                              # the pin stays on the Machine
        self.assertEqual(draft['text'], DRAFT['body'])               # at any length, never cut
        self.assertEqual(draft['question'], 'Send this email to Dana?')
        self.assertTrue(draft['say'].startswith('To Dana by email. Subject: Re: Offsite. Hi Dana'))
        self.assertTrue(draft['say'].endswith('Send this email to Dana?'))
        self.assertEqual(self.jobs(), [])                              # nothing goes before the confirmation
        sent = self.act('siri_send', {'id': SID, 'confirm': draft['confirm']})
        self.assertEqual((sent['status'], sent['undo_seconds'], sent['approval_id']), ('queued', talk_live.UNDO_SECONDS, draft['confirm']))
        self.assertEqual(sent['say'], 'Sending in 10 seconds. Undo is in its chat in The Machine.')
        job = self.jobs()[0]
        self.assertEqual((job['status'], job['source'], job['revision'], job['approval_id']), ('queued', 'voice', 'r1', draft['confirm']))
        self.assertGreater(job['retry_at'], a.now())                   # held: the outbox doesn't take it yet
        self.assertEqual(json.loads(job['basis']), {'kind': 'voice', 'approval': draft['confirm'], 'via': 'siri'})
        with self.store.connect() as db:
            decision = db.execute("SELECT choice,source,actor,surface FROM decisions WHERE id=?", (draft['confirm'],)).fetchone()
            shown = [(r['revision'], r['signal_kind']) for r in talk_live.showings(db, SID)]
            line = activity_log.page(db, self.app.config)['items'][0]
        self.assertEqual(tuple(decision), ('send', 'voice', 'owner', 'siri'))
        self.assertEqual(shown, [('r1', 'draft_on_siri')])
        self.assertEqual(proposals.SIGNALS['draft_on_siri'], 'siri')
        self.assertEqual(line['by'], 'Approved with Siri')
        chat = [i for i in self.app.card_chat(SID)['items'] if i.get('text') == 'Approved with Siri']
        self.assertEqual(chat[0]['undo_voice'], sent['approval_id'])  # the chat's Undo, as for Talk
        self.assertEqual(self.act('talk_undo', {'suggestion_id': SID, 'approval_id': sent['approval_id']}), {'status': 'cancelled'})

    def test_the_android_assistant_is_recorded_as_such_and_proves_no_showing(self):
        added = self.act('siri_add', {'text': 'Call the venue', 'via': 'android'})
        with self.store.connect() as db:
            meta = json.loads(db.execute("SELECT metadata FROM events WHERE kind='owner.card'").fetchone()[0])
        self.assertEqual(meta['via'], 'android')
        self.assertTrue(added['id'])
        self.act('decide', {'suggestion_id': OTHER, 'choice': 'complete', 'feedback': '', 'decision_id': 'android-1'})
        self.ready()
        draft = self.act('siri_draft', {'id': SID, 'via': 'android'})
        self.assertRegex(draft['confirm'], r'^android-[a-f0-9]{32}$')
        self.assertEqual(self.jobs(), [])                              # nothing goes before the confirmation
        sent = self.act('siri_send', {'id': SID, 'confirm': draft['confirm'], 'via': 'siri'})  # the handout decides, not this
        self.assertEqual(sent['status'], 'queued')
        job = self.jobs()[0]
        self.assertEqual(json.loads(job['basis']), {'kind': 'voice', 'approval': draft['confirm'], 'via': 'android'})
        with self.store.connect() as db:
            rows = {r['id']: tuple(r)[1:] for r in db.execute('SELECT id,choice,source,actor,surface FROM decisions')}
            shown = talk_live.showings(db, SID)
            line = activity_log.page(db, self.app.config)['items'][0]
        self.assertEqual(rows['android-1'], ('complete', 'dashboard', 'owner', 'android'))
        self.assertEqual(rows[draft['confirm']], ('send', 'voice', 'owner', 'android'))
        self.assertEqual(shown, [])     # handed to a model, not shown to anyone: the showing stays unknown
        self.assertEqual(line['by'], 'Approved with the Android assistant')
        chat = [i for i in self.app.card_chat(SID)['items'] if i.get('text') == 'Approved with the Android assistant']
        self.assertEqual(chat[0]['undo_voice'], sent['approval_id'])
        self.assertTrue(self.act('talk_undo', {'suggestion_id': SID, 'approval_id': sent['approval_id']}))  # the phone's Undo
        self.assertEqual(self.jobs()[0]['status'], 'cancelled')
        # Anything else in via is Siri, as an older app that sends none
        self.assertRegex(self.act('siri_draft', {'id': SID, 'via': 'other'})['confirm'], r'^siri-')

    def test_a_replayed_send_after_undo_stays_undone(self):
        self.ready()
        draft = self.act('siri_draft', {'id': SID})
        sent = self.act('siri_send', {'id': SID, 'confirm': draft['confirm']})
        self.act('talk_undo', {'suggestion_id': SID, 'approval_id': sent['approval_id']})
        again = self.act('siri_send', {'id': SID, 'confirm': draft['confirm']})
        self.assertEqual(again['status'], 'duplicate')
        self.assertEqual([(j['status'], j['approval_id']) for j in self.jobs()], [('cancelled', draft['confirm'])])
        self.app.siri_asked[draft['confirm']]['used'] = False         # even past this Machine's own record of the yes:
        self.assertEqual(self.act('siri_send', {'id': SID, 'confirm': draft['confirm']})['status'], 'duplicate')
        self.assertEqual([j['status'] for j in self.jobs()], ['cancelled'])  # the same approval id is never sent again

    def test_a_new_yes_after_undo_says_it_is_sending(self):
        self.ready()
        first = self.act('siri_draft', {'id': SID})
        self.act('siri_send', {'id': SID, 'confirm': first['confirm']})
        self.act('talk_undo', {'suggestion_id': SID, 'approval_id': first['confirm']})
        second = self.act('siri_draft', {'id': SID})
        said = self.act('siri_send', {'id': SID, 'confirm': second['confirm']})
        self.assertEqual((said['status'], said.get('approval_id')), ('queued', second['confirm']))  # not "already answered" over a send
        self.assertEqual([(j['status'], j['approval_id']) for j in self.jobs()], [('queued', second['confirm'])])

    def test_a_confirmation_counts_once(self):
        self.ready()
        draft = self.act('siri_draft', {'id': SID})
        self.assertEqual(self.act('siri_send', {'id': SID, 'confirm': draft['confirm']})['status'], 'queued')
        self.assertEqual(self.act('siri_send', {'id': SID, 'confirm': draft['confirm']})['status'], 'duplicate')
        self.assertEqual(len(self.jobs()), 1)

    def test_an_old_confirmation_asks_again(self):
        self.ready()
        draft = self.act('siri_draft', {'id': SID})
        self.app.siri_asked[draft['confirm']]['at'] -= talk_live.ASK_SECONDS + 1
        self.assertEqual(self.act('siri_send', {'id': SID, 'confirm': draft['confirm']})['status'], 'changed')
        self.assertEqual(self.jobs(), [])
        fresh = self.act('siri_draft', {'id': SID})
        self.assertEqual(self.act('siri_send', {'id': SID, 'confirm': fresh['confirm']})['status'], 'queued')

    def test_a_wrong_confirmation_or_to_do_sends_nothing(self):
        self.ready()
        draft = self.act('siri_draft', {'id': SID})
        for args in ({'id': SID, 'confirm': 'siri-' + 'c' * 32}, {'id': SID, 'confirm': 'voice:x'}, {'id': SID},
                     {'id': OTHER, 'confirm': draft['confirm']}):
            self.assertEqual(self.act('siri_send', args)['status'], 'changed', args)
        self.assertEqual(self.jobs(), [])
        self.assertEqual(self.act('siri_send', {'id': SID, 'confirm': draft['confirm']})['status'], 'queued')  # not spent by those

    def test_a_draft_changed_after_it_was_shown_asks_again(self):
        self.ready()
        draft = self.act('siri_draft', {'id': SID})
        self.ready(body='Hi Dana, Friday works instead.')
        self.assertEqual(self.act('siri_send', {'id': SID, 'confirm': draft['confirm']})['status'], 'changed')
        self.assertEqual(self.jobs(), [])
        again = self.act('siri_draft', {'id': SID})
        self.assertEqual(again['text'], 'Hi Dana, Friday works instead.')
        self.assertEqual(self.act('siri_send', {'id': SID, 'confirm': again['confirm']})['status'], 'queued')

    def test_can_do_things_off_is_refused_with_its_reason_not_asked_again(self):
        self.ready()
        draft = self.act('siri_draft', {'id': SID})
        why = '“Send emails you approve” is off for Work mail. Turn it on under Connections first.'
        with patch('machine.abilities.refuse', return_value=why):
            out = self.act('siri_send', {'id': SID, 'confirm': draft['confirm']})
        self.assertEqual(out, {'status': 'refused', 'say': why})
        self.assertEqual(self.jobs(), [])

    def test_no_draft_or_several_are_never_guessed(self):
        self.assertEqual(self.act('siri_draft', {'id': SID})['status'], 'none')
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',next_action=? WHERE id=?", (json.dumps(
                {'kind': 'menu', 'actions': [{**DRAFT, 'revision': 'r1'}, {**DRAFT, 'revision': 'r2', 'to': ['sam@client.example']}]}), SID))
        self.assertEqual(self.act('siri_draft', {'id': SID})['status'], 'several')
        self.assertEqual(self.act('siri_send', {'id': SID, 'confirm': 'siri-' + 'd' * 32})['status'], 'changed')
        with self.assertRaises(ValueError):
            self.act('siri_draft', {'id': '../x'})
        self.assertEqual(self.jobs(), [])


if __name__ == '__main__':
    unittest.main()
