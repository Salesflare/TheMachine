"""The draft written when the owner opens a to-do that waits for a reply (machine/app/draft_on_open.py): only then, once per
state of the to-do, in one model turn and never as a full run, joined by Do it, and without a trace when it isn't
possible. Offline: made-up messages, a stand-in model."""
import datetime as dt
import json
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

from machine.help import chat as help_chat
import machine.main as machine_main
from machine import timeutil
from machine.app import draft_on_open
from machine.delivery import deliver
from machine.owner_error import OwnerError
from machine.store import ahead_budget, ahead_hold, open_drafts
from test_one_turn import ACCOUNTS, draft, mail


class DraftOnOpen(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        self.config = {'accounts': ACCOUNTS, 'database': str(Path(temp.name) / 'e.sqlite'), 'owner_name': 'Robin Hale',
                       'openclaw_workspace': temp.name, 'one_turn_replies': True, 'draft_on_open': True}
        self.asked, self.reply, self.gateway = [], draft(), []
        self.start()
        with self.store.connect() as db:
            db.execute("INSERT OR IGNORE INTO milestones(name,at) VALUES('first_card_shown',?)", (timeutil.now(),))
            db.execute("INSERT OR IGNORE INTO milestones(name,at) VALUES('first_ahead_started',?)", (timeutil.now(),))

    def start(self):
        """The service starts (again) on what is on disk."""
        self.store = machine_main.Store(Path(self.config['database']))
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = self.config
        self.store.accounts, self.store.config = ACCOUNTS, self.config
        self.app.one_turn_model = self.model
        for name, value in (('ahead_pause', None), ('background_pause', None)):
            patch = mock.patch.object(self.app, name, return_value=value, create=True); patch.start(); self.addCleanup(patch.stop)

    def model(self, text):
        self.asked.append(text)
        return self.reply() if callable(self.reply) else self.reply

    def todo(self, n=1, **meta):
        self.store.commit_page('work-mail', {}, [mail(f'm{n}', f'th-{n}', **meta)])
        with self.store.connect() as db:
            event = db.execute('SELECT max(id) FROM events').fetchone()[0]
        return self.app.action('suggest', {'dedupe_key': f'quote-{n}', 'title': f'Tell Tobias quote {n} came in', 'body': 'Tobias asks whether it arrived.',
                                           'event_ids': [event], 'separate': True})['id']

    def open(self, sid, **args):
        return self.app.action('draft_on_open', {'id': sid, **args}, owner_dashboard=True).get('started', False)

    def step(self):
        self.app.preparation_step(lambda request: self.gateway.append(request) or {'status': 'admitted'})

    def starts(self):
        return [r for r in self.gateway if r.get('message')]

    def press(self, sid, decision='click-1'):
        self.store.decide(sid, 'accept', '', decision, 'dashboard')

    def row(self, sid):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())

    def one(self, sql, *args):
        with self.store.connect() as db:
            return db.execute(sql, args).fetchone()

    def test_opening_writes_the_draft_and_sends_nothing(self):
        sid = self.todo()
        self.assertTrue(self.open(sid))
        self.step()
        todo = self.row(sid)
        self.assertEqual((todo['status'], todo['early'], len(self.asked), self.starts()), ('prepared', 1, 1, []))
        self.assertIn('Yes, it came in fine.', todo['next_action'])
        self.assertEqual(self.one('SELECT count(*) FROM action_jobs')[0], 0)  # nothing queued to go out

    def test_the_model_is_asked_exactly_what_a_do_it_asks(self):
        sid = self.todo()
        self.open(sid); self.step()
        with self.store.connect() as db:  # the same to-do, pressed instead
            db.execute("UPDATE suggestions SET status='pending',early=0,next_action=NULL,outcome=NULL,body='Tobias asks whether it arrived.' WHERE id=?", (sid,))
            for table in ('preparations', 'preparation_runs', 'preparation_calls', 'decisions'):
                db.execute(f'DELETE FROM {table}')
        self.press(sid); self.step()
        self.assertEqual(*(t.split('\n') for t in self.asked))

    def test_it_is_no_press_of_theirs_and_no_notification(self):
        sid = self.todo()
        with self.store.connect() as db:
            db.execute("UPDATE deliveries SET status='sent',message_id='web-1' WHERE suggestion_id=?", (sid,))
        self.open(sid)
        with self.assertLogs(level='INFO') as log:
            self.step()
        self.assertIn('asked=opened', next(x for x in log.output if 'preparation run timing' in x))
        self.assertEqual([tuple(r) for r in [self.one("SELECT choice,source FROM decisions WHERE suggestion_id=?", sid)]], [('prepare_ahead', 'assistant')])
        with self.store.connect() as db:
            row = dict(db.execute(deliver.CLAIM_ROW, (sid,)).fetchone())
            self.assertEqual(deliver.delivery_disposition(db, row, self.config, True)[0], 'quiet')
            made = (dt.datetime.fromisoformat(timeutil.now()) - dt.timedelta(days=3)).isoformat()
            db.execute("UPDATE decisions SET created_at=?", (made,))
            with mock.patch.object(ahead_budget, 'SEEN', 1):  # nor a draft ahead that went unused
                self.assertIsNone(ahead_budget.share(db, 'gmail.message'))

    def test_once_per_state_and_again_after_a_new_message(self):
        sid = self.todo()
        self.reply = 'MORE: whether Friday is free'
        self.assertTrue(self.open(sid))
        self.step()
        self.assertFalse(self.open(sid))
        self.start()  # also after a restart
        self.assertFalse(self.open(sid))
        self.assertEqual(len(self.asked), 1)
        with self.store.connect() as db:  # its message changed (or another joined it)
            db.execute("UPDATE events SET version=version+1 WHERE id IN (SELECT value FROM json_each((SELECT event_ids FROM suggestions WHERE id=?)))", (sid,))
        self.assertTrue(self.open(sid))

    def test_a_failed_try_is_not_the_to_dos_one_try(self):
        def down():
            raise help_chat.Unavailable('no')
        sid = self.todo()
        for reply in ('words only', down):
            self.reply = reply
            self.assertTrue(self.open(sid)); self.step()
            self.assertEqual(self.row(sid)['status'], 'pending')
        self.reply = draft()
        self.assertTrue(self.open(sid)); self.step()
        self.assertEqual((self.row(sid)['status'], len(self.asked)), ('prepared', 3))

    def test_failed_tries_end(self):
        sid, self.reply = self.todo(), 'words only'
        for n in range(open_drafts.TRIES):
            self.assertTrue(self.open(sid), n); self.step()
        self.assertFalse(self.open(sid))
        self.start()
        self.assertFalse(self.open(sid))  # also after a restart
        self.assertEqual(len(self.asked), open_drafts.TRIES)
        other = self.todo(2)  # a failed one, then the turn's own answer: that was its try
        self.assertTrue(self.open(other)); self.step()
        self.reply = 'MORE: a calendar'
        self.assertTrue(self.open(other)); self.step()
        self.assertFalse(self.open(other))

    def test_one_that_found_no_place_in_time_may_start_later(self):
        sid = self.todo()
        self.open(sid)
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET created_at='2026-01-01T00:00:00+00:00' WHERE suggestion_id=?", (sid,))
        self.step()
        self.assertTrue(self.open(sid)); self.step()
        self.assertEqual(self.row(sid)['status'], 'prepared')

    def test_included_ai_counts_it_as_the_turn_it_is(self):
        current = dt.datetime.fromisoformat(timeutil.now())
        budget = {'used': 1.0, 'drafts_used': 0.0, 'cap': 10.0, 'resets_at': current.timestamp() + 20 * 86400, 'used_up': False, 'at': timeutil.now()}
        with mock.patch.object(self.app, 'drafts_included', return_value=True):
            self.app.included_budget_seen = (0, budget)
            room = self.app.included_per_day()
            for n in range(1, 4):  # more than the drafts model's one every few days
                sid = self.todo(n)
                self.reply = draft(reply_to=n)
                self.assertTrue(self.open(sid), n); self.step()
                self.assertEqual(self.row(sid)['status'], 'prepared')
            self.assertEqual(self.app.included_per_day(), room)  # and it takes nothing from those
            sid = self.todo(4)
            for change in ({'used_up': True}, {'used': 9.995}, {'resets_at': 0}):
                self.app.included_budget_seen = (0, {**budget, **change})
                self.assertFalse(self.open(sid), change)
            self.app.included_budget_seen = (0, None)
            self.assertFalse(self.open(sid))

    def test_the_line_says_writing_the_draft_from_the_start(self):
        sid, said = self.todo(), []
        chat = lambda: self.app.card_chat(sid)  # noqa: E731
        with mock.patch.object(self.app, 'card_chat_gateway', create=True, side_effect=AssertionError('asked the Gateway')), \
                mock.patch.object(self.app, 'ready_soon', create=True):
            def writing():
                said.extend((chat()['step']['title'], self.app.preparation_progress(sid)['steps'][0]['title']))
                return draft()
            self.reply = writing
            self.open(sid)
            self.assertTrue(chat()['opened'])  # the page keeps Do it, also before its list has caught up
            said.append(chat()['step']['title'])  # before its run has begun
            self.step()
        self.assertEqual(said, ['Writing the draft'] * 3)

    def test_not_possible_leaves_the_to_do_as_it_was(self):
        def down():
            raise help_chat.Unavailable('no')
        for n, reply in enumerate(('MORE: a calendar', 'DONE\nIt was answered already.', 'words only', down, draft(reply_to=99)), 1):
            with self.subTest(n):
                sid = self.todo(n)
                before = self.row(sid)
                self.reply = reply
                self.assertTrue(self.open(sid))
                self.step(); self.step()
                self.assertEqual(self.row(sid), before)
                self.assertIsNone(self.one('SELECT 1 FROM preparations WHERE suggestion_id=?', sid))
                self.assertEqual(self.starts(), [])
        self.reply = draft(reply_to=5)  # and Do it works as always
        self.press(sid); self.step()
        self.assertEqual((self.row(sid)['status'], self.row(sid)['early']), ('prepared', 0))

    def during(self, act):
        """`act` on the to-do from another thread while its draft is being written."""
        def reply():
            thread = threading.Thread(target=act); thread.start(); thread.join(20)
            return self.after
        return reply

    def test_do_it_meanwhile_joins_the_draft(self):
        sid, self.after = self.todo(), draft()
        self.reply = self.during(lambda: self.press(sid))
        self.open(sid); self.step(); self.step()
        self.assertEqual((self.row(sid)['status'], self.row(sid)['early'], len(self.asked), self.starts()), ('prepared', 0, 1, []))

    def test_do_it_meanwhile_gets_the_full_run_when_the_turn_cant(self):
        sid, self.after = self.todo(), 'MORE: a calendar'
        self.reply = self.during(lambda: self.press(sid))
        self.open(sid); self.step(); self.step()
        self.assertEqual((len(self.asked), len(self.starts())), (1, 1))  # not asked a second time
        self.assertEqual(self.one('SELECT decision_id FROM preparations WHERE suggestion_id=?', sid)[0], 'click-1')
        self.assertEqual(json.loads(self.one('SELECT basis FROM preparation_runs WHERE job_id=?', self.starts()[0]['job_id'])[0])['kind'], 'doit')

    def test_what_they_do_instead_wins(self):
        for n, choice in enumerate(('complete', 'reject', 'snooze'), 1):
            with self.subTest(choice):
                sid, self.after = self.todo(n), draft()
                self.reply = self.during(lambda: self.store.decide(sid, choice, '', f'c-{n}', 'dashboard'))
                self.open(sid); self.step(); self.step()
                self.assertEqual(self.row(sid)['status'], {'complete': 'completed', 'reject': 'rejected', 'snooze': 'snoozed'}[choice])
                self.assertIsNone(self.row(sid)['next_action'])
        self.assertEqual(self.starts(), [])

    def test_a_do_it_on_another_to_do_does_not_stop_it(self):
        sid, other, self.after = self.todo(1), self.todo(2), draft()
        self.reply = self.during(lambda: self.press(other))
        self.open(sid); self.step()
        self.assertEqual(self.row(sid)['status'], 'prepared')

    def test_a_stopped_or_waiting_one_goes_back(self):
        sid = self.todo()
        self.open(sid)
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='blocked',error='stopped' WHERE suggestion_id=?", (sid,))
        self.step()
        self.assertEqual(self.row(sid)['status'], 'pending')
        other = self.todo(2)
        self.open(other)
        with self.store.connect() as db:  # no place came free in time
            db.execute("UPDATE preparations SET created_at='2026-01-01T00:00:00+00:00' WHERE suggestion_id=?", (other,))
        self.step()
        self.assertEqual((self.row(other)['status'], self.asked), ('pending', []))

    def test_a_restart_while_it_is_written_carries_on(self):
        sid = self.todo()
        self.open(sid)
        with mock.patch.object(self.app, 'run_preparations'):
            self.step()  # admitted, and the service stopped there
        self.start()
        self.step()
        self.assertEqual((self.row(sid)['status'], self.starts()), ('prepared', []))

    def test_only_the_owner_on_their_dashboard_starts_one(self):
        sid = self.todo()
        with self.assertRaises(OwnerError):
            self.app.action('draft_on_open', {'id': sid})
        self.assertFalse(self.open(sid, automated=True))
        self.app.action('todo_ready', {'ids': [sid], 'opened': True}, owner_dashboard=True)  # a pointer on the button, the list
        self.app.action('card_chat', {'suggestion_id': sid}, owner_dashboard=True)  # a read of the chat
        self.assertEqual(self.row(sid)['status'], 'pending')
        self.assertTrue(self.open(sid))
        self.assertFalse(self.open(sid))  # a second tab
        self.assertEqual(self.one("SELECT count(*) FROM decisions WHERE suggestion_id=?", sid)[0], 1)

    def test_what_keeps_it_from_starting(self):
        sid = self.todo()
        for key in ('draft_on_open', 'one_turn_replies'):
            self.config[key] = False
            self.assertEqual(self.app.action('draft_on_open', {'id': sid}, owner_dashboard=True), {'on': False})
            self.config[key] = True
        with mock.patch.object(draft_on_open.follow_ups, 'careful', return_value=True):
            self.assertFalse(self.open(sid))
        with mock.patch.object(self.app, 'ahead_pause', return_value={'window': 'week'}):  # usage held back
            self.assertFalse(self.open(sid))
        self.config['prepare_ahead'] = False
        self.assertFalse(self.open(sid))
        del self.config['prepare_ahead']
        self.config['preparation_concurrency'] = 0  # no place for it now
        self.assertFalse(self.open(sid))
        del self.config['preparation_concurrency']
        with mock.patch.object(open_drafts, 'DAILY', 0):
            self.assertFalse(self.open(sid))
        self.config['prepare_ahead_per_day'] = 1  # a day's room of one
        self.assertTrue(self.open(sid))
        other = self.todo(2)
        self.assertFalse(self.open(other))

    def test_what_does_not_wait_for_a_reply_gets_none(self):
        files = self.todo(1, attachments=[{'filename': 'quote.pdf'}])
        own = self.todo(2, **{'from': 'Robin Hale <robin@larkspur.example>', 'to': 'Tobias Brandt <tobias@fjordline.example>'})
        looks_done, owner_step, drafted, stuck = (self.todo(n) for n in range(3, 7))
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET handled_hint='{}' WHERE id=?", (looks_done,))
            db.execute('UPDATE suggestions SET owner_step=1 WHERE id=?', (owner_step,))
            db.execute("UPDATE suggestions SET next_action='[]' WHERE id=?", (drafted,))
        self.press(stuck)
        for sid in (files, own, looks_done, owner_step, drafted, stuck, 'f' * 16, '', None):
            with self.subTest(sid):
                self.assertFalse(self.open(sid))

    def test_the_page_is_told(self):
        sid = self.todo()
        shown = lambda: self.store.card_snapshot(sid)['suggestions'][0]  # noqa: E731
        self.open(sid)
        self.assertTrue(shown()['preparation_opened'])
        self.step()
        self.assertFalse(shown()['preparation_opened'])
        self.assertTrue(open_drafts.PREFIX.startswith(ahead_hold.DECISION))


if __name__ == '__main__':
    unittest.main()
