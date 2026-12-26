"""Do it shows its draft before Slack has read the conversations with its people (machine/app/draft_first.py): what came in
then changes the draft in place, or only a short line once the owner has it in hand, and a to-do that is done already looks
done instead of closing under them. A draft made ahead waits as before. Made-up names, no live calls."""
import datetime as dt
import json
import unittest

import test_handled_elsewhere as elsewhere
from machine import timeutil
from machine.app import handled_check
from machine.prompts import draft_since
from machine import model_reply
from seams import patch_everywhere

MAIL = {'id': 'work-mail', 'email': 'riley@studio.example', 'service': 'gmail', 'transport': 'gog', 'boundary': 'work:Studio', 'actions_enabled': True}
BODY = 'Hi Sam,\n\nAna is off tomorrow. Can you cover chat?\n\nThanks,\n\nRiley'
NEW = 'Hi Sam,\n\nAna is off tomorrow and Thursday. Can you cover chat both days?\n\nThanks,\n\nRiley'


class DraftFirst(unittest.TestCase):
    # that file's fixture, not its tests: Sam, Ana and the group DM Slack hasn't read for hours
    state, commit, slack_reads, event, app, running, row, HANDOFF = (
        vars(elsewhere.HandledElsewhere)[k] for k in ('state', 'commit', 'slack_reads', 'event', 'app', 'running', 'row', 'HANDOFF'))

    def setUp(self):
        elsewhere.HandledElsewhere.setUp(self)
        self.clock.stop()
        self.at = dt.datetime.fromisoformat(elsewhere.MONDAY)

        def tick():
            self.at += dt.timedelta(milliseconds=5)
            return self.at.isoformat()
        self.clock = patch_everywhere(timeutil, 'now', side_effect=tick)
        self.clock.start()

    def team_app(self):
        app = elsewhere.HandledElsewhere.team_app(self)
        del app.config['draft_before_slack']  # on unless it is false
        app.config['accounts'] = [elsewhere.SLACK, MAIL]
        return app

    def answering(self, app, **said):
        """The one turn answers this; what it was asked is kept."""
        self.asks = []

        def turn(text):
            self.asks.append(text)
            return json.dumps({'reason': 'Ana wrote she is off on Thursday too', **said})
        app.draft_since_model = turn

    def shown(self, app=None, actions=None):
        """Do it pressed, and its draft saved while Slack still reads."""
        app = app or self.team_app()
        sid, job = self.running(app)
        saved = self.save(app, sid, job, actions)
        self.assertEqual(saved['status'], 'prepared')
        return app, sid, job

    def save(self, app, sid, job, actions=None):
        return app.action('prepare', {'suggestion_id': sid, 'job_id': job, 'body': 'The email to Sam is ready.', 'outcome': 'needs_you', 'needs': 'check the draft and send it',
                                      'next_actions': actions or [{'kind': 'email', 'label': 'Send', 'to': ['sam@studio.example'], 'account_id': 'work-mail', 'subject': 'Chat tomorrow', 'body': BODY}]})

    def todo(self, sid):
        with self.store.connect() as db:
            row = dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())
        row['draft'] = json.loads(row['next_action'])
        row['draft'] = (row['draft'].get('actions') or [row['draft']])[0]
        return row

    def view(self, sid):
        return next(c for c in self.store.snapshot([], connectors=False)['suggestions'] if c['id'] == sid)

    def lines(self, app, sid, kind='event'):
        with self.store.connect() as db:
            owner, results = app.card_chat_service(db, sid)
        return [i['text'] for i in owner if i['kind'] == kind], [r for rows in results.values() for r in rows]

    def test_the_draft_shows_at_once_with_one_quiet_line_until_slack_has_read(self):
        app, sid, job = self.shown()
        self.answering(app, state='stands')
        self.assertEqual(self.todo(sid)['status'], 'prepared')
        self.assertEqual(self.view(sid)['checking'], 'Still checking Slack')
        self.assertEqual(app.draft_checks(), ['checking'])  # Slack hasn't read them yet: no turn
        self.commit([], trio_scan=elsewhere.time.time())  # read, nothing new
        self.assertEqual(app.draft_checks(), ['nothing'])
        self.assertEqual((self.asks, 'checking' in self.view(sid)), ([], False))
        self.assertEqual(self.todo(sid)['draft']['body'], BODY)
        self.assertEqual(app.draft_checks(), [])

    def test_what_slack_brings_changes_the_draft_in_place(self):
        app, sid, job = self.shown()
        yes = self.slack_reads()
        self.answering(app, state='changes', event_id=yes, draft=NEW)
        before = self.todo(sid)['draft']['revision']
        self.assertEqual(app.draft_checks(), ['changed'])
        todo = self.todo(sid)
        self.assertEqual((todo['status'], todo['draft']['body'], todo['draft']['to']), ('prepared', NEW, ['sam@studio.example']))
        self.assertNotEqual(todo['draft']['revision'], before)
        self.assertIn('Yes, of course I can.', self.asks[0])
        self.assertEqual(self.row(sid, job)['held_end'], 'shown:changed')
        replies = self.lines(app, sid)[1]
        self.assertEqual(replies[-1]['text'], 'Updated the draft: Ana wrote she is off on Thursday too')
        self.assertEqual(replies[-1]['drafts'][0]['body'], NEW)
        with self.assertRaises(ValueError):  # the text they no longer see never goes out
            self.store.confirm_action(sid, before, 'tap', 'dashboard')

    def test_a_message_that_changes_nothing_leaves_it_and_says_nothing(self):
        app, sid, _ = self.shown()
        yes = self.slack_reads()
        for answer in ({'state': 'stands'}, {'state': 'changes', 'event_id': yes + 99, 'draft': NEW}):  # names no message it was shown
            self.answering(app, **answer)
            self.assertEqual(app.draft_checks(), ['stands'] if answer['state'] == 'stands' else [])
        self.assertEqual((self.todo(sid)['draft']['body'], self.lines(app, sid)[0]), (BODY, ['Do it']))

    def in_hand(self, take):
        app, sid, job = self.shown()
        take(app, sid)
        now = self.todo(sid)
        yes = self.slack_reads()
        self.answering(app, state='changes', event_id=yes, draft=NEW)
        self.assertEqual(app.draft_checks(), ['told'])
        after = self.todo(sid)
        self.assertEqual((after['next_action'], after['status'], after['body']), (now['next_action'], now['status'], now['body']))
        self.assertIn('New since this draft: Ana wrote she is off on Thursday too', self.lines(app, sid)[0])
        return app, sid

    def test_one_they_have_open_to_send_stays_as_it_is(self):
        def take(app, sid):
            self.assertEqual(app.action('draft_touched', {'id': sid}, owner_dashboard=True), {'kept': True})
            self.assertEqual(self.view(sid)['checking'], 'Still checking Slack')
        self.in_hand(take)
        with self.assertRaisesRegex(ValueError, 'dashboard'):
            self.team_app().action('draft_touched', {'id': 'd' * 16})

    def test_one_they_edited_stays_as_it_is(self):
        self.in_hand(lambda app, sid: self.store.revise_draft(sid, self.todo(sid)['draft']['revision'], 'dashboard', None, BODY + '\n\nPS: lunch?'))

    def test_sending_never_waits_for_the_check_and_one_on_its_way_stays(self):
        self.in_hand(lambda app, sid: self.store.confirm_action(sid, self.todo(sid)['draft']['revision'], 'tap', 'dashboard'))

    def test_one_taken_in_hand_during_the_turn_stays(self):
        app, sid, _ = self.shown()
        yes = self.slack_reads()

        def turn(text):
            app.action('draft_touched', {'id': sid}, owner_dashboard=True)
            return json.dumps({'state': 'changes', 'event_id': yes, 'reason': 'Ana is off on Thursday too', 'draft': NEW})
        app.draft_since_model = turn
        self.assertEqual(app.draft_checks(), ['told'])
        self.assertEqual(self.todo(sid)['draft']['body'], BODY)

    def looks_done(self, take):
        app, sid, _ = self.shown()
        take(app, sid)
        yes = self.slack_reads()
        self.answering(app, state='done', event_id=yes, reason='Sam said yes in the group chat')
        self.assertEqual(app.draft_checks(), ['looks_done'])
        todo = self.todo(sid)
        self.assertEqual((todo['status'], json.loads(todo['handled_hint'])['reason'], todo['draft']['body']), ('prepared', 'Sam said yes in the group chat', BODY))
        self.store.decide(sid, 'not_done', '', 'no', 'dashboard')
        self.assertEqual((self.todo(sid)['status'], self.todo(sid)['handled_hint']), ('prepared', None))

    def test_done_already_looks_done_and_never_closes(self):
        self.looks_done(lambda app, sid: None)

    def test_done_already_while_they_have_it_open_looks_done_too(self):
        self.looks_done(lambda app, sid: app.action('draft_touched', {'id': sid}, owner_dashboard=True))

    def test_the_later_check_of_open_to_dos_waits_for_it_and_never_closes_it_either(self):
        app, sid, _ = self.shown()
        yes = self.slack_reads()
        app.handled_check_model = lambda config, text: json.dumps([{'todo': sid, 'state': 'done', 'event_id': yes, 'reason': 'Sam said yes in the group chat'}])
        app.handled_step()
        self.assertIsNone(self.todo(sid)['handled_hint'])
        with self.store.connect() as db:
            db.execute("UPDATE preparation_runs SET held_end='shown:unjudged'")
        self.at += dt.timedelta(hours=1)
        self.commit([elsewhere.message(elsewhere.TRIO, 'U0SAM00001', '2026-11-09T11:00:00+00:00', 'All set, I have it.')], trio_scan=elsewhere.time.time())
        yes = self.event('U0SAM00001', elsewhere.TRIO, latest=True)
        app.handled_step()
        self.assertEqual((self.todo(sid)['status'], bool(self.todo(sid)['handled_hint'])), ('prepared', True))

    def test_a_draft_made_ahead_and_the_switch_off_wait_as_before(self):
        for key, change in (('ahead', "UPDATE suggestions SET early=1"), ('machine', "UPDATE decisions SET source='assistant'"), ('off', None)):
            with self.subTest(key):
                app = self.team_app()
                sid, job = self.running(app, key)
                if change:
                    with self.store.connect() as db:
                        db.execute(change)
                else:
                    app.config['draft_before_slack'] = False
                self.assertEqual(self.save(app, sid, job)['status'], 'held')
                self.assertEqual(self.todo_status(sid), 'accepted')
                self.assertEqual(app.draft_checks(), [])

    def todo_status(self, sid):
        with self.store.connect() as db:
            return db.execute('SELECT status FROM suggestions WHERE id=?', (sid,)).fetchone()[0]

    def test_what_is_here_already_is_still_read_before_it_shows(self):
        app = self.team_app()
        sid, job = self.running(app)
        self.commit([elsewhere.message(elsewhere.DM, 'U0ANA00001', '2026-11-09T09:20:00+00:00', 'Thursday too.')])
        with self.assertRaisesRegex(ValueError, 'Before this goes to the owner, read what came after'):
            self.save(app, sid, job)
        self.assertEqual(self.save(app, sid, job)['status'], 'prepared')
        self.assertEqual(self.view(sid)['checking'], 'Still checking Slack')

    def test_reads_that_never_come_end_it_and_a_newer_run_or_a_close_replaces_it(self):
        app, sid, _ = self.shown()
        self.answering(app, state='stands')
        self.at += dt.timedelta(seconds=handled_check.HOLD_SECONDS + 5)
        app._handled_waits = {k: v - handled_check.HOLD_SECONDS - 5 for k, v in app._handled_waits.items()}
        self.assertEqual(app.draft_checks(), ['nothing'])
        with self.store.connect() as db:
            db.execute("UPDATE preparation_runs SET held_end='shown'")
        self.store.decide(sid, 'other', 'Shorter please', 'change', 'dashboard')
        self.assertEqual(app.draft_checks(), ['replaced'])
        self.assertNotIn('checking', self.view(sid))

    def test_a_handoff_shows_too_and_only_gets_the_line(self):
        app, sid, _ = self.shown(actions=self.HANDOFF)
        yes = self.slack_reads()
        self.answering(app, state='changes', event_id=yes, draft=NEW)
        self.assertEqual(app.draft_checks(), ['told'])
        self.assertNotIn('whole draft again', self.asks[0])
        self.assertEqual(self.todo(sid)['draft']['body'], self.HANDOFF[0]['body'])

    def test_no_answer_leaves_the_draft_and_no_turn_now_waits(self):
        app, sid, _ = self.shown()
        self.slack_reads()
        self.assertEqual(app.draft_checks(), ['checking'])  # no model here: later
        app.draft_since_model = lambda text: 'no idea'
        self.assertEqual(app.draft_checks(), ['unjudged'])
        self.assertEqual(self.todo(sid)['draft']['body'], BODY)

    def test_an_answer_without_a_reason_or_state(self):
        self.assertEqual(draft_since.parse('{"state":"done","event_id":4,"reason":""}', {4})[0], 'stands')
        with self.assertRaises(model_reply.Unreadable):
            draft_since.parse('{"state":"maybe"}', {4})


if __name__ == '__main__':
    unittest.main()
