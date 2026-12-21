"""An approved conversation reply counts for the to-do whose source was opened. No live sends."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
from machine.store import outcomes, send_later
from machine.store.cards import return_waiting
from pinned import pinned
from test_message_reply import event

NOW = '2026-12-16T12:00:00+00:00'
MESSAGE = 'Does Friday work for the pilot?'


class Transport:
    def __init__(self, receipt):
        self.receipt = receipt

    def preflight(self, action):
        return None

    def send(self, action, job):
        return self.receipt

    def reconcile(self, action, job):
        return self.receipt


class ConversationTodoReply(unittest.TestCase):
    def setUp(self):
        folder = self.enterContext(tempfile.TemporaryDirectory())
        self.path = Path(folder) / 'events.sqlite'
        self.clock = self.enterContext(pinned(NOW))
        self.config = {'accounts': [
            {'id': 'li', 'service': 'linkedin', 'boundary': 'work:Example'},
            {'id': 'mail', 'service': 'gmail', 'email': 'owner@example.com', 'transport': 'gog', 'boundary': 'work:Example'},
        ], 'inbox': True}
        self.restart()
        at = '2026-12-15T10:00:00+00:00'
        self.store.commit_page('li', {}, [
            event('li', 'li-1', 'linkedin.message', at, 'Pilot', 'I can try it next week.',
                  conversation_id='pilot-chat', chat_name='Morgan Reed', from_me=False)])
        self.store.commit_page('mail', {}, [
            event('mail', 'mail-1', 'gmail.message', at, 'Pilot', 'I can try it next week.',
                  thread_id='pilot-thread', **{'message-id': '<one@example.org>', 'from': 'Morgan <morgan@example.org>'}),
            event('mail', 'mail-2', 'gmail.message', at, 'Other pilot', 'What is the price?',
                  thread_id='other-thread', **{'message-id': '<two@example.org>', 'from': 'Morgan <morgan@example.org>'})])
        with self.store.connect() as db:
            self.ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}

    def restart(self):
        self.store = machine_main.Store(self.path)
        self.store.accounts = self.config['accounts']
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config = self.store, self.config

    def row(self, sid):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())

    def chase(self, source, done_when=True):
        sid = self.store.suggest(source, 'Follow up on the pilot', 'The pilot feedback is still due.', [self.ids[source]])['id']
        with self.store.connect() as db:
            if done_when:
                outcomes.set_done_when(db, sid, 'Morgan shared feedback on the pilot', 'review')
                outcomes.wait_for_result(db, self.row(sid), 'Morgan', NOW)
            else:
                self.store.wait_on_others(db, self.row(sid), 'Follow up on the pilot', 'The pilot feedback is still due.',
                                          [self.ids[source]], ['mail'], [], None, None, [self.ids[source]], 'Morgan', '08:30')
        self.clock.move(days=8)
        with self.store.connect() as db:
            self.assertEqual(return_waiting(db), 1)
        self.assertEqual(json.loads(self.row(sid)['outcome'])['state'], 'still_waiting')
        return sid

    def reply(self, source, body=MESSAGE, **args):
        return self.app.action('message_reply_send', {'event': self.ids[source], 'subject': 'Re: Pilot', 'body': body, **args},
                               owner_dashboard=True)

    def approve(self, reply, **args):
        self.store.confirm_action(reply['suggestion_id'], reply['revision'], 'approved:' + reply['suggestion_id'], 'dashboard', **args)

    def where(self, reply):
        return self.app.action('message_reply_status', {'suggestion_id': reply['suggestion_id']}, owner_dashboard=True)

    def test_the_linkedin_nudge_returns_the_original_todo_to_waiting_once(self):
        sid = self.chase('li-1')
        draft = self.reply('li-1', reply_todo=sid)
        self.approve(draft)
        self.restart()
        receipt = 'urn:li:msg_message:sent-1'
        self.assertEqual(self.app.action_step(Transport({'message_id': receipt})), 'sent')
        row = self.row(sid)
        self.assertEqual(row['status'], 'prepared')
        waiting = json.loads(row['outcome'])
        self.assertEqual((waiting['state'], waiting['waiting_on'], waiting['until']),
                         ('waiting', 'Morgan', outcomes.until_for(row)))
        self.clock.move(hours=2)
        self.store.commit_page('li', {}, [
            event('li', 'li-synced', 'linkedin.message', (self.clock.at.isoformat()), 'Pilot', MESSAGE,
                  conversation_id='pilot-chat', chat_name='Morgan Reed', from_me=True, message_id=receipt)])
        self.assertEqual(json.loads(self.row(sid)['outcome']), waiting)
        with self.store.connect() as db:
            copies = db.execute("SELECT version,analyzed_version FROM events WHERE source_id='li-synced'").fetchall()
            self.assertEqual(len(copies), 1)
            self.assertEqual(copies[0]['version'], copies[0]['analyzed_version'])
            self.assertEqual([r['body'] for r in db.execute("SELECT body FROM events WHERE account_id='li'")].count(MESSAGE), 1)
        self.assertEqual(self.where(draft)['todo_state'], 'waiting')

    def test_email_reply_opened_from_inbox_uses_the_waiting_todo_in_that_thread(self):
        sid = self.chase('mail-1', done_when=False)
        self.store.commit_page('mail', {}, [
            event('mail', 'mail-3', 'gmail.message', self.clock.at.isoformat(), 'Pilot', 'I found the link.',
                  thread_id='pilot-thread', **{'message-id': '<three@example.org>', 'from': 'Morgan <morgan@example.org>'})])
        with self.store.connect() as db:
            self.ids['mail-3'] = db.execute("SELECT id FROM events WHERE source_id='mail-3'").fetchone()[0]
        draft = self.reply('mail-3')
        self.approve(draft)
        self.assertEqual(self.app.action_step(Transport({'message_id': 'gm-1'})), 'sent')
        self.assertEqual(json.loads(self.row(sid)['outcome'])['state'], 'waiting')
        self.assertEqual(self.where(draft)['todo_id'], sid)

    def test_inbox_reply_leaves_two_waits_on_the_same_thread_alone(self):
        first = self.chase('mail-1')
        second = self.store.suggest('other-wait', 'Wait for the pilot dates', 'The pilot dates are still due.',
                                    [self.ids['mail-1']], separate=True)['id']
        with self.store.connect() as db:
            outcomes.wait_for_result(db, self.row(second), 'Morgan', self.clock.at.isoformat())
        before = [self.row(sid) for sid in (first, second)]
        draft = self.reply('mail-1')
        self.approve(draft)
        self.app.action_step(Transport({'message_id': 'gm-ambiguous'}))
        self.assertNotIn('todo_id', self.where(draft))
        self.assertEqual([self.row(sid) for sid in (first, second)], before)

    def test_an_email_reply_settles_only_what_its_words_do(self):
        for closes in (False, True):
            with self.subTest(closes=closes):
                words = 'The price is 50 credits.' if closes else 'I will check the price later.'
                sid = self.store.suggest(f'price-{closes}', 'Tell Morgan the price', 'The price is still due.',
                                         [self.ids['mail-2']], separate=True)['id']
                self.clock.move(minutes=1)
                draft = self.reply('mail-2', words, reply_todo=sid)
                self.approve(draft)
                mid = f'<sent-{closes}@example.org>'
                self.app.action_step(Transport({'message_id': f'gm-{closes}', 'rfc_message_id': mid}))
                self.clock.move(seconds=30)
                self.assertEqual(self.where(draft)['todo_state'], 'checking', 'elapsed time does not decide the to-do')
                with self.store.connect() as db:
                    card = self.row(sid)
                    self.store.card_views(db, [card])
                self.assertEqual(card['conversation_reply']['todo_state'], 'checking')
                with self.store.connect() as db:
                    sent = next(r['id'] for r in db.execute("SELECT id,body FROM events WHERE account_id='mail'") if r['body'] == words)
                asked = []
                self.app.handled_check_model = lambda config, prompt: (asked.append(prompt), json.dumps([
                    {'todo': sid, 'state': 'done' if closes else 'open', 'event_id': sent, 'reason': 'Sent the price'}]))[1]
                self.assertEqual(self.app.handled_step(), int(closes))
                self.assertIn(words, asked[0])
                self.assertEqual(self.row(sid)['status'], 'completed' if closes else 'pending')
                self.assertEqual(self.where(draft)['todo_state'], 'done' if closes else 'open')
                if not closes:
                    self.store.decide(sid, 'complete', '', 'close-first', 'dashboard')
                else:
                    self.clock.move(minutes=1)
                    self.store.decide(sid, 'undo', '', 'undo-done', 'dashboard')
                    self.assertEqual(self.row(sid)['status'], 'pending')
                    self.clock.move(minutes=1)
                    self.store.commit_page('mail', {}, [
                        event('mail', 'price-sent', 'gmail.message', self.clock.at.isoformat(), 'Re: Pilot', words,
                              thread_id='other-thread', labels=['SENT'],
                              **{'message-id': mid, 'from': 'owner@example.com', 'to': 'morgan@example.org'})])
                    self.restart()
                    self.app.handled_check_model = lambda config, prompt: self.fail('the same message must not be judged again')
                    self.assertEqual(self.app.handled_step(), 0)
                    self.assertEqual(self.row(sid)['status'], 'pending')

    def test_a_scheduled_reply_counts_on_receipt(self):
        sid = self.chase('mail-1')
        draft = self.reply('mail-1', reply_todo=sid)
        later = (self.clock.at + dt.timedelta(hours=1)).isoformat()
        self.approve(draft, later=later)
        before = self.row(sid)
        self.assertIsNone(self.app.action_step(Transport({})))
        self.assertEqual(self.row(sid), before)
        self.clock.move(hours=1)
        self.app.send_later_check = lambda _row: []  # no provider calls during the fresh-read gate
        self.app.send_later_step()
        self.assertEqual(self.app.action_step(Transport({'message_id': 'gm-scheduled'})), 'sent')
        self.assertEqual(self.where(draft)['todo_state'], 'waiting')

    def test_a_typed_promise_keeps_the_work_on_the_existing_todo(self):
        sid = self.store.suggest('price', 'Tell Morgan the price', 'Check the sample and send the final price.',
                                 [self.ids['mail-2']])['id']
        self.clock.move(minutes=1)
        reply = self.reply('mail-2', 'I’ll send the final price on Friday.', reply_todo=sid)
        self.approve(reply)
        self.app.action_step(Transport({'message_id': 'gm-promise'}))
        self.app.handled_check_model = lambda _config, prompt: json.dumps([{
            'todo': sid, 'state': 'open', 'reason': 'The final price is still due.',
            'still_owed': {'what': 'send the final price', 'due': '2026-12-18'},
        }])
        self.assertEqual(self.app.handled_step(), 0)
        self.assertEqual(self.where(reply)['todo_reason'], 'The final price is still due.')
        self.assertEqual((self.row(sid)['status'], self.row(sid)['due']), ('pending', '2026-12-18'))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM promises WHERE suggestion_id=?', (sid,)).fetchone()[0], 1)

    def test_an_intercom_sync_does_not_turn_a_promise_into_an_answer(self):
        self.config['accounts'].append({'id': 'ic', 'service': 'intercom', 'reply_admin_id': '77',
                                        'reply_credential': 'test-reply', 'boundary': 'work:Example'})
        initial = {'conversation_id': '555', 'state': 'open', 'contact_name': 'Morgan Reed', 'last_author_type': 'user'}
        self.store.commit_page('ic', {}, [event('ic', '555', 'intercom.conversation', NOW, 'Pilot', 'What is the price?', **initial)])
        with self.store.connect() as db:
            self.ids['ic'] = db.execute("SELECT id FROM events WHERE account_id='ic'").fetchone()[0]
        sid = self.store.suggest('ic-price', 'Tell Morgan the price', 'The price is still due.', [self.ids['ic']])['id']
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',next_action=? WHERE id=?",
                       (json.dumps({'kind': 'intercom', 'conversation_id': '555', 'account_id': 'ic',
                                    'body': 'The price is 50 credits.'}), sid))
        self.clock.move(minutes=1)
        words = 'I will check the price later.'
        draft = self.reply('ic', words, reply_todo=sid)
        self.approve(draft)
        self.assertEqual(self.app.action_step(Transport({'message_id': 'intercom:555:9001'})), 'sent')
        sent_at = int(self.clock.at.timestamp())
        self.clock.move(minutes=1)
        synced = {**initial, 'last_author_type': 'admin', 'last_admin_id': '77',
                  'team_reply': {'at': sent_at, 'admin_id': '77', 'name': 'Owner', 'id': '9001'}}
        self.store.commit_page('ic', {}, [event('ic', '555', 'intercom.conversation', self.clock.at.isoformat(), 'Pilot',
                                               f'What is the price?\n{sent_at} · Owner · comment: {words}', **synced)])
        self.assertEqual(self.store.close_handled_intercom(), [])
        def judge(_config, prompt):
            self.assertIn(words, prompt)
            return json.dumps([{'todo': sid, 'state': 'open'}])
        self.app.handled_check_model = judge
        self.assertEqual(self.app.handled_step(), 0)
        self.assertEqual(self.where(draft)['todo_state'], 'open')
        self.assertEqual(self.row(sid)['status'], 'prepared')

    def test_wrong_or_closed_id_is_ignored_without_touching_the_other_todo(self):
        sid = self.chase('mail-1')
        wrong = self.store.suggest('wrong', 'Find the notes', 'The notes are missing.', [self.ids['mail-2']])['id']
        for candidate in (wrong, 'unknown', sid):
            if candidate == sid:
                self.store.decide(sid, 'complete', '', 'close', 'dashboard')
            before = self.row(sid)
            draft = self.reply('mail-1', reply_todo=candidate)
            self.store.confirm_action(draft['suggestion_id'], draft['revision'], candidate, 'dashboard')
            self.app.action_step(Transport({'message_id': f'gm-{candidate}'}))
            self.assertEqual(self.row(sid), before)
            self.assertNotIn('todo_id', self.where(draft))

    def test_failed_uncertain_and_canceled_sends_do_not_touch_the_original(self):
        sid = self.chase('li-1')
        before = self.row(sid)
        for state, receipt in [('cancelled', None), ('failed', {'rejected': 'test'}), ('uncertain', {})]:
            with self.subTest(state=state):
                draft = self.reply('li-1', reply_todo=sid)
                self.store.confirm_action(draft['suggestion_id'], draft['revision'], state, 'dashboard')
                if receipt is None:
                    with self.store.connect() as db:
                        job = db.execute('SELECT id FROM action_jobs WHERE suggestion_id=?', (draft['suggestion_id'],)).fetchone()[0]
                        self.assertEqual(send_later.cancel_job(db, job, state, self.clock.at.isoformat())['status'], state)
                    self.assertIsNone(self.app.action_step(Transport({})))
                else:
                    self.assertEqual(self.app.action_step(Transport(receipt)), state)
                self.assertEqual(self.row(sid), before)
        self.clock.move(minutes=5)
        self.app.action_step(Transport({'message_id': 'urn:li:msg_message:reconciled'}))
        self.assertEqual(json.loads(self.row(sid)['outcome'])['state'], 'waiting')

    def test_reopened_telegram_todo_and_its_old_anchor_share_the_reply(self):
        self.config['accounts'].append({'id': 'tg', 'service': 'telegram', 'boundary': 'personal:fixture'})
        meta = {'chat_id': '7001', 'chat_name': 'Morgan Reed', 'chat_kind': 'dm', 'from_me': False}
        def add(n, body, **bits):
            source = f'7001:{n}'
            self.store.commit_page('tg', {}, [event('tg', source, 'telegram.message', self.clock.at.isoformat(),
                                                   'Pilot', body, **{**meta, 'message_id': n, **bits})])
            with self.store.connect() as db:
                return db.execute('SELECT id FROM events WHERE source_id=?', (source,)).fetchone()[0]
        first = self.ids['tg-old'] = add(1, 'I can try the sample.')
        sid = self.store.suggest('pilot', 'Answer the pilot question', 'A reply is due.', [first])['id']
        self.store.decide(sid, 'complete', '', 'pilot-first-done', 'dashboard')
        self.clock.move(minutes=1)
        latest = add(2, 'Did the sample work?')
        self.assertTrue(self.store.suggest('pilot', 'Answer the pilot question', 'Tell them whether it worked.',
                                          [latest], card_id=sid, reopen=True, match=True)['reopened'])
        for n in range(3, 25):  # the sent reply will be outside the first page around the old source
            self.clock.move(seconds=1)
            add(n, 'Another pilot note.')
        draft = self.reply('tg-old', 'Yes, the sample worked.')  # an old window without a to-do ID
        self.approve(draft)
        def reopen(event_id):
            return self.app.action('message_reply', {'event': event_id}, owner_dashboard=True)
        self.assertEqual(reopen(latest)['recent'][0]['sid'], draft['suggestion_id'])
        self.clock.move(seconds=1)
        self.assertEqual(self.app.action_step(Transport({'message_id': 'telegram:7001:25'})), 'sent')
        self.assertEqual(self.where(draft)['todo_id'], sid)
        kept = reopen(first)['recent'][0]
        self.assertEqual(kept['body'], 'Yes, the sample worked.')
        # Telegram timestamps have whole seconds. Sync may move the reply behind the last cursor.
        self.clock.move(seconds=-1)
        synced = add(25, 'Yes, the sample worked.', from_me=True)
        self.assertEqual(synced, kept['event_id'])
        self.assertEqual([m['event_id'] for m in reopen(latest)['recent']], [synced])
        self.app.handled_check_model = lambda _config, prompt: json.dumps([
            {'todo': sid, 'state': 'done', 'event_id': synced, 'reason': 'Answered the pilot question'}])
        self.assertEqual(self.app.handled_step(), 1)
        self.assertEqual(self.where(draft)['todo_state'], 'done')
        self.clock.move(minutes=16)
        self.assertEqual([m['event_id'] for m in reopen(first)['recent']], [synced])


if __name__ == '__main__':
    unittest.main()
