"""The Inbox (machine/app/inbox.py): every mail and chat thread with its current to-do or promise, paged by the newest message's
time, with Waiting on me / Waiting on them, a channel and Work or Personal. Config can hide the tab and disable
api/inbox. Mail no person wrote, spam and a teammate's shared messages never show. A fake review drives the real
begin_analysis, suggest and finish_analysis; no model and nothing is sent. Every name and address is made up."""
import datetime as dt
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

from machine.graph import core as graph
import timeutil
from seams import flag_off, patch_everywhere

from machine.app import inbox, inbox_timeline
from machine import todo_states
from machine.store import inbox_threads, review, sent_echo
from pinned import pinned

spec = importlib.util.spec_from_file_location('inbox_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
NOW = dt.datetime(2026, 11, 9, 15, 11, tzinfo=dt.timezone.utc)
OWNER = 'owner@lumen.example'
ACCOUNTS = [{'id': 'work', 'service': 'gmail', 'boundary': 'work:Lumen', 'email': OWNER, 'transport': 'gog'}, {'id': 'home', 'service': 'whatsapp', 'boundary': 'personal'}]
counter = iter(range(1, 10**6))


def mail(sender, title, thread, minutes_ago=30, to=OWNER, labels=('INBOX',), **meta):
    n = next(counter)
    return {'account_id': 'work', 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': (NOW - dt.timedelta(minutes=minutes_ago)).isoformat(),
            'title': title, 'body': 'Body text.', 'deleted': False,
            'metadata': {'from': sender, 'to': to, 'labels': list(labels), 'message-id': f'<{n}@x.example>', 'thread_id': thread, **meta}}


def chat(text, chat_id, minutes_ago=30, kind='whatsapp.message', account='home', **meta):
    n = next(counter)
    return {'account_id': account, 'source_id': f'c{n}', 'kind': kind, 'occurred_at': (NOW - dt.timedelta(minutes=minutes_ago)).isoformat(),
            'title': 'Chat', 'body': text, 'deleted': False, 'metadata': {'chat_id': chat_id, **meta}}


# These reviews end without a word on each message: review_who_next has its own tests (test_review_no_todo.py)
setUpModule, tearDownModule = flag_off('review_who_next')


class Inbox(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = a.Store(Path(self.temp.name) / 'events.sqlite')
        clock = patch_everywhere(a, 'now', lambda: (timeutil.PINNED or NOW).isoformat())
        clock.start(); self.addCleanup(clock.stop)
        self.store.config = {'accounts': ACCOUNTS}

    def move(self, event, choice, **kwargs):
        app = inbox.InboxApp()
        app.config = self.store.config
        app.store = self.store
        app.after_decision = lambda *_: None
        app.owner_emails = lambda: [OWNER]
        return app.inbox_change('inbox_change', dict(event=event, choice=choice, **kwargs), True)

    def kinds(self, show='inbox', **kwargs):
        return [r['id'] for r in self.page(show=show, **kwargs)['items']]

    def todo(self, event, n=1):
        claim = self.store.begin_analysis(['work', 'home'], 120)
        made = self.store.suggest(f'todo:{event}:{n}', f'Review the item {n}', 'A response is needed.', [event], separate=True)
        self.store.finish_analysis(claim['analysis_id'], 'One to-do.', reviewed_ids=[event], no_todo=[])
        return made['id']

    def test_inbox_done_undo_and_todo_decisions_share_one_thread(self):
        with pinned(NOW):
            first, second = self.add(chat('Please check it', 'one'), chat('See you at the site', 'two'))
            todo = self.todo(first)
            self.assertEqual(self.page()['counts'], {'me': 1, 'them': 0, 'snoozed': 0})
            choice = self.move(first, 'done')
            self.move(second, 'done')
            self.assertEqual(self.kinds(), [])
            self.assertEqual(self.kinds('me'), [])
            self.assertCountEqual(self.kinds('done'), [first, second])
            self.assertCountEqual(self.kinds('all'), [first, second])
            with self.store.connect() as db:
                got = db.execute('SELECT status,completed_from FROM suggestions WHERE id=?', (todo,)).fetchone()
                self.assertEqual(tuple(got), ('completed', 'inbox'))
            self.move(first, 'undo', undo=choice['undo'])
            self.assertEqual(self.kinds('me'), [first])
            self.store.decide(todo, 'complete', '', 'todo-done', 'dashboard')
            self.assertEqual((self.kinds(), self.kinds('done')), ([first], [second]))  # a chat stays until marked done itself
            self.store.decide(todo, 'reopen', '', 'todo-reopen', 'dashboard')
            self.assertEqual(self.kinds('me'), [first])
            self.move(second, 'reopen')
            self.assertCountEqual(self.kinds(), [first, second])

    def test_the_last_todo_done_closes_an_email_conversation_and_never_a_chat(self):
        with pinned(NOW):
            letter, talk = self.add(mail('Quinn <quinn@example.com>', 'Updated estimate', 'estimate'), chat('Please check the order', 'one'))
            for event in (letter, talk):
                self.store.decide(self.todo(event), 'complete', '', f'done:{event}', 'telegram')
            self.assertEqual((self.kinds(), self.kinds('done')), ([talk], [letter]))

    def test_the_last_todo_done_leaves_an_email_no_check_has_read_yet(self):
        with pinned(NOW):
            for n, (minutes, stays) in enumerate(((5, True), (5, False))):
                asked, = self.add(mail('Quinn <quinn@example.com>', 'Updated estimate', f't{n}', 30))
                todo = self.todo(asked)
                newest, = self.add(mail('Quinn <quinn@example.com>', 'Re: Updated estimate', f't{n}', minutes) if stays else
                                   mail(OWNER, 'Re: Updated estimate', f't{n}', minutes, to='quinn@example.com', labels=('SENT',)))
                self.store.decide(todo, 'complete', '', f'done{n}', 'dashboard')
                self.assertEqual(newest in self.kinds(), stays)
                self.assertEqual(newest in self.kinds('done'), not stays)

    def test_chats_a_finished_todo_moved_to_done_come_back_once(self):
        with pinned(NOW):
            letter, talk, closed = self.add(mail('Quinn <quinn@example.com>', 'Updated estimate', 'estimate'),
                                            chat('Please check the order', 'one'), chat('See you there', 'two'))
            self.move(closed, 'done')
            with self.store.connect() as db:
                for event in (letter, talk):
                    row = db.execute('SELECT * FROM events WHERE id=?', (event,)).fetchone()
                    thread = inbox_threads.thread_id(inbox_threads._key(row, json.loads(row['metadata'])))
                    inbox.inbox_state.put(db, thread, row, 'done', None, NOW.isoformat(), 'todo', [])
            self.assertEqual(self.kinds(), [])
            for _ in range(2):
                with self.store.connect() as db:
                    inbox.inbox_state.end_todo_chats(db)
                self.assertEqual(self.kinds(), [talk])
                self.assertCountEqual(self.kinds('done'), [letter, closed])

    def test_inbox_moves_every_linked_todo_but_one_todo_done_leaves_other_work(self):
        with pinned(NOW):
            first, last = self.add(chat('Please check the order', 'one', 50), chat('And confirm the date', 'one', 25))
            one, two = self.todo(first), self.todo(last, n=2)
            self.assertNotEqual(one, two)
            self.store.decide(one, 'complete', '', 'one-done', 'dashboard')
            self.assertEqual(self.kinds('me'), [last])
            self.assertEqual(self.kinds('done'), [])
            self.store.decide(one, 'reopen', '', 'one-back', 'dashboard')
            snooze = self.move(last, 'snooze', snooze_option='2h')
            self.assertEqual(snooze['linked'], 2)
            with self.store.connect() as db:
                self.assertEqual([tuple(r) for r in db.execute('SELECT status,snoozed_until FROM suggestions')],
                                 [('snoozed', snooze['until'])] * 2)
            self.move(last, 'undo', undo=snooze['undo'])
            self.assertEqual(self.kinds('me'), [last])
            done = self.move(last, 'done')
            self.assertEqual(done['linked'], 2)
            with self.store.connect() as db:
                self.assertEqual([r[0] for r in db.execute('SELECT status FROM suggestions')], ['completed'] * 2)

    def test_linked_todos_match_only_the_account_and_thread_or_the_single_message(self):
        self.store.config['accounts'] = [ACCOUNTS[0], {**ACCOUNTS[0], 'id': 'home', 'email': 'second@example.com'}]
        with pinned(NOW):
            sender = 'sender@example.com'
            key = "team's order"
            older, latest, other_account, singleton, other_singleton = self.add(
                mail(sender, 'First message', key, 10),
                mail(sender, 'Second message', key, 5),
                {**mail(sender, 'Separate mailbox', key), 'account_id': 'home'},
                mail(sender, 'No thread', None),
                mail(sender, 'Another message without a thread', None),
            )
            evidence = [older, other_account, singleton, other_singleton]
            claim = self.store.begin_analysis(['work', 'home'], 120)
            todos = {event: self.store.suggest(f'mail:{event}', 'Check the message', 'A response is needed.',
                                              [event], separate=True)['id'] for event in evidence}
            self.store.finish_analysis(claim['analysis_id'], 'Saved to-dos.', reviewed_ids=evidence)
            with self.store.connect() as db:
                for event, expected in ((latest, todos[older]), (singleton, todos[singleton])):
                    row = db.execute('SELECT * FROM events WHERE id=?', (event,)).fetchone()
                    self.assertEqual([todo['id'] for todo in inbox_threads.linked(db, row, todo_states.OPEN)], [expected])

    def test_undo_done_restores_later_and_a_stale_row_cannot_close_a_reply(self):
        with pinned(NOW) as clock:
            first, = self.add(chat('Please check the order', 'one', 50))
            todo = self.todo(first)
            self.store.decide(todo, 'snooze', '', 'later', 'dashboard', snooze_option='2h')
            done = self.move(first, 'done')
            # a to-do's snooze never snoozed the conversation: Undo puts the to-do back under Later, the row in Inbox
            self.assertEqual(self.move(first, 'undo', undo=done['undo'])['status'], 'open')
            self.assertEqual(self.kinds('snoozed'), [])
            self.assertEqual(self.kinds(), [first])
            with self.store.connect() as db:
                self.assertEqual(db.execute('SELECT status FROM suggestions WHERE id=?', (todo,)).fetchone()[0], 'snoozed')
            self.store.decide(todo, 'complete', '', 'todo-done', 'dashboard')
            self.store.decide(todo, 'undo', '', 'todo-undo', 'dashboard')
            self.assertEqual(self.kinds('snoozed'), [])
            self.assertEqual(self.kinds(), [first])
            self.store.decide(todo, 'accept', '', 'todo-wake', 'dashboard')
            self.assertEqual(self.kinds('me'), [first])
            clock.move(minutes=3)
            reply, = self.add(chat('Here is a newer detail', 'one', -2))
            with self.assertRaisesRegex(ValueError, 'conversation has changed'):
                self.move(first, 'done')
            self.assertEqual(self.kinds('me', current=clock.at), [reply])

    def test_done_and_snooze_after_the_owners_own_reply(self):
        """An open conversation keeps the message it was opened on: a reply sent from it is newer, and no reason to refuse."""
        with pinned(NOW):
            for n, choice in enumerate(({'choice': 'done'}, {'choice': 'snooze', 'snooze_option': 'tomorrow'})):
                asked, = self.add(chat('Can you come?', f'c{n}', 9))
                said, = self.add(chat('Yes', f'c{n}', 5, from_me=True))
                self.assertTrue(self.move(asked, 'times')['choices'])
                self.move(asked, **choice)
                self.assertNotIn(said, self.kinds())
            asked, = self.add(chat('And Sam?', 'c3', 9))
            self.add(chat('Also', 'c3', 5, from_me=True), chat('Wait, not today', 'c3', 4))
            with self.assertRaisesRegex(ValueError, 'conversation has changed'):
                self.move(asked, 'done')

    def test_a_snoozed_conversation_whose_newest_message_is_deleted_stays_and_comes_back(self):
        with pinned(NOW) as clock:
            first, last = self.add(chat('Dinner on Friday?', 'one', 20), chat('Wrong chat, sorry', 'one', 10))
            alone, = self.add(chat('Oops', 'two', 10))
            for event in (last, alone):
                self.move(event, 'snooze', snooze_option='2h')
            self.delete(last, alone)
            self.assertEqual((self.kinds('snoozed'), self.page()['counts']['snoozed']), ([first], 1))
            clock.move(hours=3)
            self.assertEqual((self.kinds(current=clock.at), self.kinds('snoozed', current=clock.at)), ([first], []))

    def test_conversations_left_on_a_deleted_message_are_put_right_at_the_start(self):
        with pinned(NOW):
            first, last = self.add(chat('Dinner on Friday?', 'one', 20), chat('Wrong chat, sorry', 'one', 10))
            self.move(last, 'snooze', snooze_option='2h')
            with self.store.connect() as db:
                db.execute('UPDATE events SET deleted=1 WHERE id=?', (last,))
            self.assertEqual(self.kinds('snoozed'), [])
            with self.store.connect() as db:
                inbox.inbox_state.end_gone(db)
            self.assertEqual(self.kinds('snoozed'), [first])

    def delete(self, *events):
        """Deleted at the source, as a connector reports it."""
        with self.store.connect() as db:
            rows = [db.execute('SELECT account_id,source_id FROM events WHERE id=?', (e,)).fetchone() for e in events]
        for r in rows:
            self.store.commit_page(r['account_id'], {}, [self.store.tombstone(r['account_id'], r['source_id'])])

    def test_gmail_archive_finishing_after_undo_is_restored(self):
        with pinned(NOW):
            event, = self.add(mail('Quinn <quinn@example.com>', 'Updated estimate', 'estimate'))
            saved = self.move(event, 'done')
            move = self.move
            restored = []

            class Gmail:
                def inbox_move(self, account, thread, anchor, operation):
                    move(event, 'undo', undo=saved['undo'])
                    return 'archived'

                def inbox_restore(self, account, thread):
                    restored.append((account, thread))
                    return 'restored'

            from machine.app.workers import WorkersApp
            app = WorkersApp()
            app.config, app.store = self.store.config, self.store
            app.thread_snooze_step(Gmail())
            app.thread_snooze_step(Gmail())
            self.assertEqual(restored, [('work', 'estimate')])
            self.assertEqual(self.kinds(), [event])

    def test_an_inbox_choice_on_imap_or_outlook_mail_stays_in_the_machine_and_closes(self):
        # Only Gmail moves an Inbox choice. IMAP and Outlook mail reach the Inbox as gmail.message too: their move closes
        # at once, never asking Gmail's tools (no gog-password on a hosted Machine) or retrying forever.
        from machine.app.workers import WorkersApp
        import machine.config as machine_config
        for service, transport in (('imap', 'imap'), ('outlook', 'broker')):
            with self.subTest(service), pinned(NOW):
                self.store.config = {'credentials': {}, 'accounts': [{**ACCOUNTS[0], 'service': service, 'transport': transport}]}
                done, = self.add(mail('Quinn <quinn@example.com>', 'Updated estimate', 'done-' + service))
                later, = self.add(mail('Quinn <quinn@example.com>', 'Second estimate', 'later-' + service))
                self.move(done, 'done')
                self.move(later, 'snooze', snooze_option='2h')
                app = WorkersApp()
                app.config, app.store = self.store.config, self.store
                with self.assertNoLogs(machine_config.LOG, 'ERROR'):
                    app.thread_snooze_step(); app.thread_snooze_step()
                with self.store.connect() as db:
                    rows = db.execute('SELECT status,retry_at FROM thread_snoozes WHERE thread_id IN (?,?)',
                                      ('done-' + service, 'later-' + service)).fetchall()
                self.assertEqual([tuple(r) for r in rows], [('not_moved', None)] * 2)
                self.assertIn(done, self.kinds('done'))
                self.assertIn(later, self.kinds('snoozed'))

    def test_inbox_snooze_incoming_and_clock_wake(self):
        with pinned(NOW) as clock:
            first, second, newest = self.add(chat('Inspect the form', 'one', 800), chat('Here is the order', 'two', 80),
                                             chat('Recent message', 'three', 1))
            todo = self.todo(first)
            self.promised(second, direction='theirs', who='Jo Lake', what='send the receipt')
            choice = self.move(first, 'snooze', snooze_option='2h')
            self.move(second, 'snooze', snooze_option='tomorrow')
            self.assertEqual(self.kinds('snoozed'), [first, second])
            self.assertEqual(self.kinds(), [newest])
            self.assertEqual(self.kinds('me'), [])
            self.assertEqual(self.kinds('them'), [])
            self.assertEqual(self.page()['counts']['snoozed'], 2)
            self.move(first, 'undo', undo=choice['undo'])
            self.assertEqual(self.kinds('me'), [first])
            self.store.decide(todo, 'snooze', '', 'later', 'dashboard', snooze_option='2h')  # the to-do only
            self.assertEqual(self.kinds('snoozed'), [second])
            self.assertEqual(self.kinds(), [newest, first])
            self.assertEqual(self.kinds('me'), [])
            self.store.decide(todo, 'accept', '', 'earlier', 'dashboard')
            self.assertEqual(self.kinds('me'), [first])
            self.store.decide(todo, 'snooze', '', 'later-again', 'dashboard', snooze_option='2h')
            outgoing, = self.add(chat('A note from me', 'one', -1, from_me=True))
            self.assertEqual(self.kinds('snoozed'), [second])
            clock.move(hours=2, minutes=1)
            self.assertEqual(self.store.wake_snoozed(), 1)
            self.assertEqual(self.store.wake_snoozed(), 0)
            self.assertEqual(self.kinds(current=clock.at), [outgoing, newest])
            self.assertEqual(self.kinds('me', current=clock.at), [outgoing])
            self.move(outgoing, 'snooze', snooze_option='2h')
            incoming, = self.add(chat('One more detail', 'one', -130))
            self.assertEqual(self.kinds(current=clock.at), [incoming, newest])  # someone wrote: back in the Inbox
            self.assertNotIn(incoming, self.kinds('me', current=clock.at))  # its to-do stays under Later till its time
            with self.store.connect() as db:
                self.assertEqual(db.execute('SELECT status FROM suggestions WHERE id=?', (todo,)).fetchone()[0], 'snoozed')
            clock.move(minutes=30)
            self.move(incoming, 'done')
            reply, = self.add(chat('This also changed', 'one', -160))
            self.assertIn(reply, self.kinds(current=clock.at))
            self.assertNotIn(reply, self.kinds('me', current=clock.at))
            with self.store.connect() as db:
                self.assertEqual(db.execute('SELECT status FROM suggestions WHERE id=?', (todo,)).fetchone()[0], 'completed')

    def test_back_from_snooze_shows_the_time_it_came_back_and_reads_new_until_opened(self):
        with pinned(NOW) as clock:
            first, = self.add(chat('Inspect the form', 'one', 300))
            snoozed = self.move(first, 'snooze', snooze_option='2h')
            self.assertEqual(self.page()['counts']['snoozed'], 1)
            clock.move(hours=1)
            later, = self.add(chat('A newer message', 'two', -60))  # arrived while it was snoozed, before it came back
            clock.move(hours=1, minutes=5)
            got = self.page(current=clock.at)
            self.assertEqual([r['id'] for r in got['items']], [first, later])  # back at the top, by the time it came back
            back = got['items'][0]
            self.assertEqual((back['at'], back['snoozed_at'], back.get('unread')), (snoozed['until'], NOW.isoformat(), True))
            self.assertGreater(back['at'], got['items'][1]['at'])  # order and times agree
            self.assertEqual(got['counts']['snoozed'], 0)
            self.assertNotIn('snoozed_at', self.rows(show='all', current=clock.at)['Inspect the form'])  # All: by its message
            # the same row when it is looked up alone (a link, the open conversation's header)
            with self.store.connect() as db:
                alone = inbox.row_for_event(db, first, ACCOUNTS, [OWNER])
            self.assertEqual((alone['at'], alone['snoozed_at']), (back['at'], back['snoozed_at']))
            clock.move(days=2)  # no cut-off: it keeps where it came back until something newer happens in it
            self.assertEqual(self.kinds(current=clock.at), [first, later])
            self.move(first, 'seen')
            back = self.page(current=clock.at)['items'][0]
            self.assertEqual((back['id'], back['at']), (first, snoozed['until']))  # opened: read, its place kept
            self.assertNotIn('snoozed_at', back)
            self.assertNotIn('unread', back)
            clock.move(minutes=1)
            reply, = self.add({**chat('Here is the form', 'two'), 'occurred_at': clock.at.isoformat()})
            news, = self.add({**chat('One more detail', 'one'), 'occurred_at': (clock.at + dt.timedelta(seconds=1)).isoformat()})
            got = self.page(current=clock.at + dt.timedelta(seconds=1))['items']
            self.assertEqual([r['id'] for r in got], [news, reply])  # a new message: normal order by newest activity
            self.assertNotIn('snoozed_at', got[0])

    def test_a_todo_snooze_leaves_its_conversation_where_its_messages_put_it(self):
        with pinned(NOW) as clock:
            first, other = self.add(chat('Please check the order', 'one', 300), chat('Sounds good', 'two', 10))
            todo = self.todo(first)
            for source in ('dashboard', 'telegram', 'todoist'):  # To-dos, Telegram, a task app: the to-do only
                self.store.decide(todo, 'snooze', '', f'later-{source}', source, snooze_option='2h')
                self.assertEqual(self.kinds(), [other, first])
                self.assertEqual((self.kinds('me'), self.kinds('snoozed')), ([], []))
                self.assertEqual(self.page()['counts'], {'me': 0, 'them': 0, 'snoozed': 0})
                row = self.rows()['Please check the order']
                self.assertEqual((row['conversation_state'], row['state']), ('open', 'none'))
                self.assertTrue(row['todo_snoozed_until'] > NOW.isoformat())
                self.store.decide(todo, 'accept', '', f'wake-{source}', source)
                self.assertEqual(self.kinds('me'), [first])
            self.store.decide(todo, 'snooze', '', 'later', 'dashboard', snooze_option='2h')
            clock.move(hours=2, minutes=1)
            self.store.wake_snoozed()  # its to-do back: To do again, the row where its message is
            self.assertEqual(self.kinds('me', current=clock.at), [first])
            self.assertEqual(self.kinds(current=clock.at), [other, first])
            self.assertNotIn('snoozed_at', self.page(current=clock.at)['items'][1])

    def test_a_conversation_snoozed_in_the_inbox_comes_back_when_someone_else_writes(self):
        with pinned(NOW) as clock:
            first, other = self.add(chat('Please check the order', 'one', 300), chat('Sounds good', 'two', 10))
            todo = self.todo(first)
            snoozed = self.move(first, 'snooze', snooze_option='2h')
            self.assertEqual(self.kinds('snoozed'), [first])
            # the owner's own message, a reaction and an automated notice in it: still Snoozed
            mine, = self.add(chat('I will look later', 'one', 5, from_me=True))
            self.add(chat('👍', 'one', 4, reaction={'to': 'x', 'emoji': '👍'}), chat('Your code is 1234', 'one', 3, bot_id='B1'))
            self.assertEqual((self.kinds('snoozed'), self.kinds()), ([mine], [other]))
            self.assertEqual(self.page()['counts']['snoozed'], 1)
            clock.move(minutes=1)
            news, = self.add({**chat('Also, the date moved', 'one'), 'occurred_at': clock.at.isoformat()})
            got = self.page(current=clock.at)
            self.assertEqual([r['id'] for r in got['items']], [news, other])  # at the top, by its message
            row = got['items'][0]
            self.assertEqual((row['conversation_state'], row['unread']), ('open', True))
            self.assertEqual(row['todo_snoozed_until'], snoozed['until'])  # its to-do stays under Later
            self.assertNotIn('snoozed_until', row)
            self.assertEqual((self.kinds('snoozed', current=clock.at), got['counts']['snoozed']), ([], 0))
            self.assertEqual(self.kinds('me', current=clock.at), [])
            with self.store.connect() as db:
                self.assertEqual(db.execute('SELECT status FROM suggestions WHERE id=?', (todo,)).fetchone()[0], 'snoozed')
            self.move(news, 'seen')  # opened: no longer new, on every device
            self.assertNotIn('unread', self.page(current=clock.at)['items'][0])

    def test_to_do_snoozes_mirrored_before_stay_out_of_snoozed(self):
        with pinned(NOW) as clock:
            first, second = self.add(chat('Please check the order', 'one', 300), chat('Sounds good', 'two', 10))
            todo = self.todo(first)
            self.store.decide(todo, 'snooze', '', 'later', 'dashboard', snooze_option='2h')
            self.move(second, 'snooze', snooze_option='2h')
            with self.store.connect() as db:  # as the mirror once kept a to-do's snooze
                row = db.execute(f'SELECT {inbox_threads.COLUMNS} FROM events WHERE id=?', (first,)).fetchone()
                thread = inbox_threads.thread_id(inbox_threads._key(row, inbox_threads._meta(row)))
                inbox.inbox_state.put(db, thread, row, 'snoozed', (NOW + dt.timedelta(hours=2)).isoformat(), NOW.isoformat(), 'todo', ['later'])
            self.assertEqual(self.kinds('snoozed'), [first, second])
            with self.store.connect() as db:
                inbox.inbox_state.end_todo_snoozes(db)
            self.assertEqual(self.kinds('snoozed'), [second])  # the one snoozed in the Inbox stays
            self.assertEqual(self.kinds(), [first])
            self.assertEqual([m[0] for m in self.marks(first, clock)], ['snoozed'])  # its to-do's line, once

    def marks(self, event, clock):
        with self.store.connect() as db:
            return [(m['kind'], m['at'], m.get('until'), m.get('via')) for m in inbox_timeline.marks(db, event, clock.at.isoformat())]

    def test_an_opened_conversation_lists_what_the_owner_did_with_it_when_it_happened(self):
        with pinned(NOW) as clock:
            first, = self.add(chat('Inspect the form', 'one', 300))
            taken = self.move(first, 'snooze', snooze_option='2h')
            self.move(first, 'undo', undo=taken['undo'])  # taken back at once: neither line
            self.assertEqual(self.marks(first, clock), [])
            snoozed = self.move(first, 'snooze', snooze_option='2h')
            self.assertEqual(self.marks(first, clock), [('snoozed', NOW.isoformat(), snoozed['until'], None)])
            clock.move(hours=2, minutes=5)
            back = [('snoozed', NOW.isoformat(), snoozed['until'], None), ('back', snoozed['until'], None, None)]
            self.assertEqual(self.marks(first, clock), back)
            self.move(first, 'done')
            done_at = clock.at.isoformat()
            clock.move(minutes=5)
            self.move(first, 'reopen')
            self.assertEqual(self.marks(first, clock), [*back, ('done', done_at, None, None), ('reopened', clock.at.isoformat(), None, None)])
            clock.move(minutes=5)
            self.move(first, 'snooze', snooze_option='2h')
            clock.move(minutes=5)
            self.move(first, 'reopen')  # brought back before it ran out: Unsnoozed, never Back from snooze
            self.assertEqual([m[0] for m in self.marks(first, clock)][-2:], ['snoozed', 'unsnoozed'])
            other, = self.add(chat('Unrelated', 'two', 5))
            self.assertEqual(self.marks(other, clock), [])

    def test_conversation_lines_take_its_todos_decisions_from_every_surface_once(self):
        with pinned(NOW) as clock:
            first, = self.add(chat('Please check the order', 'one', 300))
            todo = self.todo(first)
            self.store.decide(todo, 'snooze', '', 'later', 'dashboard', snooze_option='2h')  # mirrored in the Inbox: one line
            lines = self.marks(first, clock)
            self.assertEqual([(m[0], m[3]) for m in lines], [('snoozed', None)])
            self.assertTrue(lines[0][2])
            clock.move(minutes=10)
            self.store.decide(todo, 'accept', '', 'wake', 'dashboard')
            clock.move(minutes=10)
            for n in range(3):  # a task app echoing one change: one line, in its own words
                self.store.decide(todo, 'complete', '', f'task-done:{n}', 'todoist')
                clock.move(seconds=5)
            clock.move(minutes=10)
            self.store.decide(todo, 'reopen', '', 'task-reopen:1', 'todoist')
            clock.move(minutes=10)
            self.store.decide(todo, 'complete', '', 'done-check:x', 'assistant')  # The Machine by itself: no line
            clock.move(minutes=10)
            self.store.decide(todo, 'reopen', '', 'back', 'dashboard')
            clock.move(minutes=10)
            self.store.decide(todo, 'reject', 'Handled elsewhere', 'gone', 'telegram')
            kinds = [(m[0], m[3]) for m in self.marks(first, clock)]
            self.assertEqual(kinds, [('snoozed', None), ('unsnoozed', None), ('done', 'Todoist'), ('reopened', 'Todoist'),
                                     ('not_needed', None)])  # reopened again after The Machine's own close: one line

    def test_synced_sent_reply_updates_a_snoozed_conversation_without_waking_it(self):
        with pinned(NOW) as clock:
            first, = self.add(chat('Please check the form', 'one', from_me=False))
            todo = self.todo(first)
            self.move(first, 'snooze', snooze_option='2h')
            action = {'kind': 'whatsapp', 'account_id': 'home', 'chat_id': 'one', 'body': 'I will check it.'}
            sent = sent_echo.keep(self.store, self.store.config, action,
                                  {'id': 'reply-job', 'suggestion_id': todo}, {'message_id': 'whatsapp:reply-id'})
            self.assertIsNotNone(sent)
            self.assertEqual(self.kinds('snoozed'), [sent])

            clock.move(seconds=2)
            synced = {**chat(action['body'], 'one', from_me=True, message_id='reply-id'), 'occurred_at': clock.at.isoformat()}
            self.assertEqual(self.add(synced), [sent])
            self.assertEqual(self.kinds('snoozed', current=clock.at), [sent])
            with self.store.connect() as db:
                indexed = db.execute('SELECT latest_id,latest_at FROM inbox_state WHERE ended_at IS NULL').fetchone()
                self.assertEqual(tuple(indexed), (sent, synced['occurred_at']))

            # A normal edit keeps the send link and leaves the next move to a new incoming message.
            self.assertEqual(self.add({**synced, 'body': 'I will check it this afternoon.'}), [sent])
            with self.store.connect() as db:
                self.assertEqual(db.execute('SELECT COUNT(*) FROM events WHERE account_id=?', ('home',)).fetchone()[0], 2)
                meta = db.execute('SELECT metadata FROM events WHERE id=?', (sent,)).fetchone()[0]
                self.assertEqual(json.loads(meta)['sent_job'], 'reply-job')
            self.assertEqual(self.kinds('snoozed', current=clock.at), [sent])
            clock.move(minutes=2)
            incoming, = self.add({**chat('Here is the new form', 'one', from_me=False), 'occurred_at': clock.at.isoformat()})
            self.assertEqual(self.kinds('snoozed', current=clock.at), [])
            self.assertEqual(self.kinds('me', current=clock.at), [])  # its to-do stays under Later
            row = self.page(current=clock.at)['items'][0]
            self.assertEqual((row['id'], row['unread'], row['conversation_state']), (incoming, True, 'open'))
            self.assertTrue(row['todo_snoozed_until'])

    def test_new_filters_page_by_distinct_thread_and_snooze_time(self):
        with pinned(NOW):
            events = self.add(*(chat(f'Plan {i}', f't{i}', i + 5) for i in range(20)))
            for i, event in enumerate(events):
                self.move(event, 'done' if i % 2 == 0 else 'snooze',
                          snoozed_until=(NOW + dt.timedelta(hours=40 - i)).isoformat())
            with unittest.mock.patch.object(inbox, 'PAGE', 3):
                for show, want in [('done', events[::2]), ('snoozed', list(reversed(events[1::2]))), ('all', events)]:
                    ids, cursor = [], ''
                    while cursor is not None:
                        got = self.page(show=show, cursor=cursor)
                        self.assertTrue(got['items'])
                        ids.extend(r['id'] for r in got['items'])
                        cursor = got['next']
                    self.assertEqual(ids, want)

    def add(self, *events):
        for e in events:
            self.store.commit_page(e['account_id'], {}, [e])
        with self.store.connect() as db:
            return [db.execute('SELECT id FROM events WHERE source_id=?', (e['source_id'],)).fetchone()[0] for e in events]

    def page(self, **args):
        with self.store.connect() as db:
            return inbox.page(db, ACCOUNTS, [OWNER], **{'current': NOW, **args})

    def rows(self, **args):
        return {r['what']: r for r in self.page(**args)['items']}

    def test_connections_that_hold_no_such_messages_are_not_walked(self):
        accounts = [{'id': s, 'service': s} for s in ('gmail', 'outlook', 'calendar', 'browser', 'slack', 'linkedin')] + [
            {'id': 'later', 'service': 'not_known_yet'}, {'id': 'bare'}]
        for channel, walked in (('', ['gmail', 'outlook', 'slack', 'linkedin']), ('email', ['gmail', 'outlook']), ('linkedin', ['linkedin'])):
            self.assertEqual(inbox.inbox_filters(accounts, channel, '')[0], [*walked, 'later', 'bare'], channel)
        # every kind the Inbox shows is still walked in the connection that brings it in
        for kind in inbox.KINDS:
            service = inbox.kinds_registry.KINDS[kind]['service']
            self.assertEqual(inbox.inbox_filters([{'id': 'one', 'service': service}], inbox.channel_of(kind) or '', '')[0], ['one'], kind)

    def test_each_thread_shows_once_with_what_came_of_it(self):
        asked, answered, late, todo, why, bare, news, spam, wa, fleet = self.add(
            mail('Mila Under <mila@north.example>', 'Pricing for our team', 'pricing', minutes_ago=50),
            mail(f'Owner <{OWNER}>', 'Re: Pricing for our team', 'pricing', minutes_ago=40, to='Mila Under <mila@north.example>', labels=('SENT',)),
            mail(f'Owner <{OWNER}>', 'Proposal', 'proposal', minutes_ago=60 * 24 * 5, to='Rae Fenn <rae@delta.example>', labels=('SENT',)),
            mail('Yara Oak <yara@salt.example>', 'Contract', 'contract', minutes_ago=20),
            mail('Robin Vale <robin@acme.example>', 'Re: Trial seats', 'seats', minutes_ago=10),
            mail('Sam Ridge <sam@ridge.example>', 'Hello', 'hello', minutes_ago=5),
            mail('Tools Weekly <news@digest.example>', 'This week in tools', 'news', labels=('INBOX', 'CATEGORY_PROMOTIONS')),
            mail('Prize Desk <win@prize.example>', 'You won', 'spam', labels=('SPAM',)),
            chat('Bringing snacks on Friday', 'g1', minutes_ago=15, sender_display='Ivo Lark'),
            chat('Shared by a teammate', 'f1', kind='fleet.message', account='work'))
        claim = self.store.begin_analysis(['work'], 120)  # the chat waits for the next check
        made = self.store.suggest('work:contract', 'Send Yara the signed contract', 'They sent the contract.', [todo])
        self.store.finish_analysis(claim['analysis_id'], 'One to-do.', no_todo=[
            {'event_id': why, 'why': 'Only cc’d, Robin is answering'}, {'event_id': bare, 'why': 'No action.'}])
        got = self.page()
        self.assertEqual([r['id'] for r in got['items']], [bare, why, wa, todo, answered, late])  # newest first, one per thread
        self.assertNotIn(asked, [r['id'] for r in got['items']])  # the thread shows by its newest message
        self.assertTrue({news, spam, fleet}.isdisjoint(r['id'] for r in got['items']))  # no person wrote it, spam, a teammate's
        self.assertIsNone(got['next'])
        self.assertEqual(got['channels'], [['email', 'Email'], ['whatsapp', 'WhatsApp']])
        rows = self.rows()
        self.assertEqual(rows['Re: Pricing for our team'], {**rows['Re: Pricing for our team'], 'state': 'answered', 'who': 'Mila Under', 'mine': True})
        # the owner wrote last five days ago: answered, and nobody owes anything for that alone
        self.assertEqual({k: rows['Proposal'].get(k) for k in ('state', 'waits', 'who', 'reply')}, {'state': 'answered', 'waits': None, 'who': 'Rae Fenn', 'reply': 'follow_up'})
        # every row a send can answer has its action, its to-do's too: Follow up where the owner wrote last
        self.assertEqual(rows['Re: Pricing for our team']['reply'], 'follow_up')
        self.assertEqual({k: rows['Contract'][k] for k in ('state', 'todo', 'title', 'reply', 'who')},
                         {'state': 'todo', 'todo': made['id'], 'title': 'Send Yara the signed contract', 'reply': 'reply', 'who': 'Yara Oak'})
        self.assertEqual({k: rows['Re: Trial seats'][k] for k in ('state', 'why', 'reply')}, {'state': 'none', 'why': 'Only cc’d, Robin is answering', 'reply': 'reply'})
        self.assertEqual({k: rows['Bringing snacks on Friday'][k] for k in ('mine', 'reply')}, {'mine': False, 'reply': 'reply'})  # Not checked yet
        self.assertNotIn('why', rows['Hello'])  # quality or nothing: a two-word label is no reason
        self.assertEqual({k: rows['Bringing snacks on Friday'][k] for k in ('state', 'who', 'channel')}, {'state': 'unchecked', 'who': 'Ivo Lark', 'channel': 'whatsapp'})

        # waiting on the owner: an open to-do of theirs; a check's no action, or a message no check has read, is not
        self.assertEqual([r['id'] for r in self.page(show='me')['items']], [todo])
        self.assertEqual(self.rows()['Contract']['waits'], ['me'])
        self.assertEqual([r['id'] for r in self.page(show='them')['items']], [])  # the owner's last word alone: nobody owes them
        self.assertEqual([r['id'] for r in self.page(channel='whatsapp')['items']], [wa])
        self.assertEqual([r['id'] for r in self.page(area='personal')['items']], [wa])
        self.assertNotIn('channels', self.page(cursor=f'{NOW.isoformat()}|999999'))  # only the first page lists them

    def test_only_a_current_to_do_labels_the_row(self):
        first, = self.add(mail('Yara Oak <yara@salt.example>', 'Invoice', 'inv', minutes_ago=50))
        claim = self.store.begin_analysis(['work'], 120)
        made = self.store.suggest('work:inv', 'Pay the invoice', 'The invoice is ready.', [first], when='2026-11-10')
        self.store.finish_analysis(claim['analysis_id'], 'One to-do.', no_todo=[])
        sid = made['id']
        self.assertEqual(self.rows()['Invoice']['todo'], sid)  # future notification, still in For you
        self.store.looks_handled(sid, 'The payment cleared', [first])
        self.assertNotIn('todo', self.rows()['Invoice'])
        me = self.page(show='me')
        self.assertEqual((me['items'], me['counts']['me']), ([], 0))
        with pinned('2026-11-11T12:00:00+00:00'):  # a day after its planned notification
            self.assertEqual(self.store.close_looks_done(), [sid])
        closed = self.rows()['Invoice']
        self.assertNotIn('todo', closed)
        self.assertNotIn('title', closed)
        self.store.decide(sid, 'undo', '', 'undo-invoice', 'dashboard')
        self.assertEqual(self.rows()['Invoice']['todo'], sid)
        self.store.decide(sid, 'complete', '', 'done-invoice', 'dashboard')
        self.assertNotIn('Invoice', self.rows())
        self.assertNotIn('todo', self.rows(show='done')['Invoice'])
        self.store.decide(sid, 'undo', '', 'undo-owner-done', 'dashboard')
        self.store.decide(sid, 'snooze', '', 'snooze-invoice', 'dashboard')  # the to-do only: the row stays, no To-do line
        self.assertNotIn('todo', self.rows()['Invoice'])
        self.assertIn('todo_snoozed_until', self.rows()['Invoice'])
        self.assertEqual(self.rows(show='snoozed'), {})
        self.store.decide(sid, 'reject', '', 'dismiss-invoice', 'dashboard')
        self.assertNotIn('todo', self.rows(show='all')['Invoice'])
        self.add(mail('Yara Oak <yara@salt.example>', 'Re: Invoice', 'inv', minutes_ago=5))
        self.assertEqual(self.rows()['Re: Invoice']['state'], 'unchecked')  # what came after has not been read yet

    def test_pages_walk_every_thread_once_and_stay_bounded(self):
        self.add(*[mail(f'P{i} <p{i}@x.example>', f'Note {i}', f't{i % 40}', minutes_ago=i) for i in range(120)])
        seen, cursor, pages = [], '0', 0
        while cursor is not None:
            got = self.page(cursor=cursor)
            self.assertLessEqual(len(got['items']), inbox.PAGE)
            seen += [r['what'] for r in got['items']]
            cursor, pages = got['next'], pages + 1
        self.assertEqual(seen, [f'Note {i}' for i in range(40)])  # each thread once, by its newest message
        self.assertEqual(pages, 2)
        with self.assertRaises(ValueError):
            self.page(cursor='nope')
        with self.assertRaises(ValueError):
            self.page(show='everyone')
        self.assertEqual(set(inbox.THREAD_SQL), {k for keys in inbox.check_now.THREAD_FIELDS.values() for k in keys})  # every thread key has its fixed SQL

    def test_an_automated_message_never_hides_the_conversation_under_it(self):
        person, = self.add(mail('Mila Under <mila@north.example>', 'Pricing', 'p', minutes_ago=100))
        self.add(mail('Tool <no-reply@tool.example>', 'Re: Pricing', 'p', minutes_ago=1))  # a notification on the thread
        self.add(*[mail(f'P{i} <p{i}@x.example>', f'Note {i}', f't{i}', minutes_ago=2 + i) for i in range(inbox.PAGE)])
        first = self.page()
        self.assertNotIn(person, [r['id'] for r in first['items']])  # 30 newer threads fill the first page
        self.assertEqual([r['id'] for r in self.page(cursor=first['next'])['items']], [person])  # the notification after the cursor is no row

    def test_a_busy_slack_channel_is_not_opened_whole(self):
        """A channel's row goes by one Slack thread: only the messages a to-do or a promise is about are opened to tell theirs."""
        *rest, asked, newest = self.add(*(
            chat(f'Note {n}', 'x', minutes_ago=200 - n, kind='slack.message', account='work', channel_id='C1', message_ts=f'{n}.0', thread_ts='7.0' if n > 118 else f'{n}.0',
                 user_id='U09RAEFENN', sender_display='Rae Fenn') for n in range(120, 0, -1)), chat(
            'Can you check the invoice?', 'x', minutes_ago=3, kind='slack.message', account='work', channel_id='C1', message_ts='130.0', user_id='U09RAEFENN'), chat(
            'Any news?', 'x', minutes_ago=2, kind='slack.message', account='work', channel_id='C1', message_ts='131.0', thread_ts='130.0', user_id='U09RAEFENN'))
        self.promised(asked, who='Rae Fenn', what='check the invoice')
        self.promised(rest[5], who='Rae Fenn', what='something on another thread')
        with unittest.mock.patch.object(inbox, 'slack_thread', wraps=inbox.slack_thread) as told:
            page = self.page()
        self.assertEqual([(r['id'], r['state'], r['title']) for r in page['items']], [(newest, 'promise', 'check the invoice')])
        self.assertEqual(page['counts']['them'], 1)
        self.assertLess(told.call_count, 20)  # each of the 122 messages was, for the row and again for the counts

    def test_a_slack_channels_row_goes_by_its_own_slack_thread(self):
        older, newer = self.add(
            chat('Can you check the invoice?', 'x', minutes_ago=30, kind='slack.message', account='work', channel_id='C1', message_ts='1.0', user_id='U09RAEFENN', sender_display='Rae Fenn'),
            chat('Lunch at noon?', 'x', minutes_ago=5, kind='slack.message', account='work', channel_id='C1', message_ts='2.0', user_id='U08IVOLARK', sender_display='Ivo Lark'))
        claim = self.store.begin_analysis(['work'], 120)
        self.store.suggest('work:inv', 'Check the invoice for Rae', 'They asked.', [older])
        self.store.finish_analysis(claim['analysis_id'], 'One to-do.', no_todo=[])
        row, = self.page()['items']
        self.assertEqual(row['id'], newer)
        self.assertEqual((row['state'], row['reply']), ('none', 'reply'))  # the other thread's to-do is not this one's
        self.add(chat('Checked, all fine', 'x', minutes_ago=1, kind='slack.message', account='work', channel_id='C1', message_ts='3.0', thread_ts='1.0', user_id='U09RAEFENN', sender_display='Rae Fenn'))
        self.assertEqual(self.page()['items'][0]['state'], 'todo')  # a reply in that thread is

    def test_the_owners_last_word_reads_as_theirs_with_follow_up_in_every_channel(self):
        # their own last message, in mail, a chat and a Slack DM: "mine" (the row's "You: ...") and Follow up to the
        # other person; a Slack DM's other person comes from its channel ("DM U..."), named as the DM is
        ACCOUNTS.append({'id': 'sl', 'service': 'slack', 'boundary': 'work:Lumen'})
        self.addCleanup(ACCOUNTS.pop)
        sent, wa, dm, post = self.add(
            mail(f'Owner <{OWNER}>', 'Quote', 'quote', minutes_ago=40, to='Mila Under <mila@north.example>', labels=('SENT',)),
            chat('ha yes, I thought about that', '3161@s.whatsapp.net', minutes_ago=30, from_me=True),
            chat('Sent it over', 'D1', minutes_ago=20, kind='slack.message', account='sl', channel_id='D1', channel_name='DM U09RAEFENN',
                 conversation_type='dm', message_ts='1.0', user_id='U0OWNER001'),
            chat('Shipped today', 'C1', minutes_ago=10, kind='slack.message', account='sl', channel_id='C1', channel_name='general',
                 message_ts='2.0', user_id='U0OWNER001'))
        with self.store.connect() as db:
            db.execute("INSERT INTO identity_names(identifier,name,checked_at) VALUES('slack:U09RAEFENN','Rae Fenn','2026-11-09')")
            got = {r['id']: r for r in inbox.page(db, ACCOUNTS, [OWNER], slack_ids=['U0OWNER001'], current=NOW)['items']}
        self.assertEqual({i: (got[i]['mine'], got[i]['reply']) for i in (sent, wa, dm, post)},
                         {sent: (True, 'follow_up'), wa: (True, 'follow_up'), dm: (True, 'follow_up'), post: (True, '')})  # a channel post names no one
        self.assertEqual((got[dm]['who'], got[post]['who']), ('Rae Fenn', '#general'))  # never "Unknown sender" or an id

    def test_a_row_never_says_its_senders_name_twice(self):
        # "Dana Fox  Dana Fox: Can I..." reads as "Dana Fox  Can I...", on any channel; a name that only starts the same is kept
        ACCOUNTS.append({'id': 'ic', 'service': 'intercom', 'boundary': 'work:Lumen'})
        self.addCleanup(ACCOUNTS.pop)
        ic, wa = self.add(
            {'account_id': 'ic', 'source_id': 'ic1', 'kind': 'intercom.conversation', 'occurred_at': (NOW - dt.timedelta(minutes=5)).isoformat(),
             'title': 'Billing question', 'body': 'Dana Fox: Can I change my plan mid-month?', 'deleted': False,
             'metadata': {'conversation_id': 'ic-1', 'contact_name': 'Dana Fox', 'from_name': 'Dana Fox', 'last_author_type': 'user'}},
            chat('ivo lark: bringing snacks', 'g2', sender_display='Ivo Lark'))
        got = {r['id']: (r['who'], r['what']) for r in self.page()['items']}
        self.assertEqual(got[ic], ('Dana Fox', 'Can I change my plan mid-month?'))
        self.assertEqual(got[wa], ('Ivo Lark', 'bringing snacks'))
        self.assertEqual(inbox.unnamed('Dana Foxworth: hi', 'Dana Fox'), 'Dana Foxworth: hi')
        self.assertEqual(inbox.unnamed('Dana Fox:', 'Dana Fox'), 'Dana Fox:')  # nothing after it: kept as it is

    def promised(self, event_id, direction='theirs', who='Kim Low', what='send the signed order form'):
        return self.store.promise({'direction': direction, 'event_id': event_id, 'who': who, 'what': what})

    def test_a_filter_fills_its_page_and_offers_more_only_when_more_match(self):
        # the one promised thread and the one to-do sit under 700 newer, checked threads: each filter's first page has
        # its row, never an empty page with Load more; a page of exactly PAGE rows has no next
        late, asks = self.add(mail('Rae Fenn <rae@delta.example>', 'Proposal', 'late', minutes_ago=60 * 24 * 9),
                              mail('Ivo Lark <ivo@delta.example>', 'Are you coming?', 'g9', minutes_ago=60 * 24 * 8))
        self.promised(late, who='Rae Fenn')
        claim = self.store.begin_analysis(['work'], 120)
        self.store.suggest('work:g9', 'Answer Ivo about Friday', 'They asked.', [asks])
        self.store.finish_analysis(claim['analysis_id'], 'One to-do.', no_todo=[])
        self.add(*[mail(f'P{i} <p{i}@x.example>', f'Note {i}', f'n{i}', minutes_ago=1 + i) for i in range(700)])
        with self.store.connect() as db:
            db.execute('UPDATE events SET analyzed_version=version')
        for show, want in (('them', [late]), ('me', [asks])):
            got = self.page(show=show)
            self.assertEqual(([r['id'] for r in got['items']], got['next']), (want, None))
        offers = self.add(*[mail('Kim Low <kim@delta.example>', f'Offer {i}', f'o{i}', minutes_ago=60 * 24 * 10 + i) for i in range(inbox.PAGE - 1)])
        for i, offer in enumerate(offers):
            self.promised(offer, what=f'send order form {i}')
        got = self.page(show='them')
        self.assertEqual((len(got['items']), got['next']), (inbox.PAGE, None))  # exactly a page: nothing more to load
        last, = self.add(mail('Kim Low <kim@delta.example>', 'Offer last', 'olast', minutes_ago=60 * 24 * 40))
        self.promised(last)
        first = self.page(show='them')
        rest = self.page(show='them', cursor=first['next'])
        self.assertEqual(([r['what'] for r in rest['items']], rest['next']), (['Offer last'], None))
        self.assertTrue(set(r['id'] for r in first['items']).isdisjoint(r['id'] for r in rest['items']))

    def test_a_filter_reads_only_the_threads_it_can_show(self):
        # Waiting on me / on them once walked every message to fill a page (seconds on a real history): the same
        # number of reads with 700 more threads around, and the open threads found by their thread key's index
        asks, = self.add(mail('Ivo Lark <ivo@delta.example>', 'Are you coming?', 'g9', minutes_ago=60 * 24 * 8))
        late, = self.add(chat('I will send the form', 'kim@s.whatsapp.net', minutes_ago=60 * 24 * 9))
        self.promised(late)
        claim = self.store.begin_analysis(['work', 'home'], 120)
        self.store.suggest('work:g9', 'Answer Ivo about Friday', 'They asked.', [asks])
        self.store.finish_analysis(claim['analysis_id'], 'One to-do.', no_todo=[])

        def reads(show):
            with self.store.connect() as db:
                said = []
                db.set_trace_callback(said.append)
                got = inbox.page(db, ACCOUNTS, [OWNER], current=NOW, show=show)
                db.set_trace_callback(None)
            return [r['id'] for r in got['items']], len(said)
        before = {show: reads(show) for show in ('me', 'them')}
        self.assertEqual((before['me'][0], before['them'][0]), ([asks], [late]))
        self.add(*[mail(f'P{i} <p{i}@x.example>', f'Note {i}', f'n{i}', minutes_ago=1 + i) for i in range(700)])
        self.add(*[chat(f'Hi {i}', f'{i}@s.whatsapp.net', minutes_ago=1 + i) for i in range(100)])
        self.assertEqual({show: reads(show) for show in ('me', 'them')}, before)
        with self.store.connect() as db:
            plan = ' '.join(str(tuple(r)) for r in db.execute('EXPLAIN QUERY PLAN ' + inbox.CANDIDATES, {
                'values': '["g9"]', 'ids': '[1]', 'accounts': '["work"]', 'kinds': '["gmail.message"]', 'at': None, 'id': 0}))
        self.assertNotIn('SCAN events', plan)  # every part by an index: the thread keys', the id

    def test_waiting_rows_read_as_all_rows(self):
        # Waiting on me / on them only filter: a row there is All's row, the newest message and, when a to-do came of
        # the thread, its current to-do or promise, in both tabs
        asked, owes, mine = self.add(
            mail(f'Owner <{OWNER}>', 'Signed form?', 'f1', minutes_ago=90, to='Sam Ridge <sam@ridge.example>', labels=('SENT',)),
            mail('Robin Moor <robin@moor.example>', 'Wednesday', 'k1', minutes_ago=60),
            chat('sure, I will add it this week', '3161@s.whatsapp.net', minutes_ago=30, from_me=True))
        claim = self.store.begin_analysis(['work', 'home'], 120)
        ask = self.store.suggest('work:f1', 'Get the signed form from Sam', 'Sam has it.', [asked])
        self.store.suggest('work:f1:asked', 'Get the signed form from Sam', 'Asked Sam.', [asked], card_id=ask['id'], match=True, waiting_on='Sam to send the signed form')
        todo = self.store.suggest('work:k1', 'Who picks up the kids on Wednesday?', 'They asked.', [owes])
        self.store.finish_analysis(claim['analysis_id'], 'Two to-dos.', no_todo=[])
        self.promised(mine, direction='mine', who='Sam Reed', what='add a Done button')
        every = {r['id']: r for r in self.page()['items']}
        me, them = self.page(show='me')['items'], self.page(show='them')['items']
        self.assertEqual(([r['id'] for r in me], [r['id'] for r in them]), ([mine, owes], [asked]))
        for row in (*me, *them):
            self.assertEqual(row, every[row['id']])
            self.assertNotIn('owed', row)
        self.assertEqual({k: every[owes][k] for k in ('what', 'mine', 'state', 'todo', 'title')},
                         {'what': 'Wednesday', 'mine': False, 'state': 'todo', 'todo': todo['id'], 'title': 'Who picks up the kids on Wednesday?'})
        self.assertEqual({k: every[asked][k] for k in ('what', 'mine', 'state', 'todo')}, {'what': 'Signed form?', 'mine': True, 'state': 'waiting', 'todo': ask['id']})
        # what was promised and by whom, to open the promise itself (never the bare word "Promise")
        self.assertEqual({k: every[mine][k] for k in ('what', 'mine', 'state', 'by', 'title')},
                         {'what': 'sure, I will add it this week', 'mine': True, 'state': 'promise', 'by': 'me', 'title': 'add a Done button'})
        self.assertIsInstance(every[mine]['promise'], int)
        self.assertNotIn('promiser', every[mine])
        self.assertNotIn('todo', every[mine])  # a promise with no to-do has no to-do link

    def test_their_promise_row_says_who_promised_what_and_when(self):
        theirs, asked, both = self.add(mail('Jo Lake <jo@lake.example>', 'Receipt', 'r1', minutes_ago=60),
                                       mail('Kim Low <kim@low.example>', 'Order form', 'o1', minutes_ago=30),
                                       mail(f'Owner <{OWNER}>', 'Re: Order form', 'o1', minutes_ago=20, to='Kim Low <kim@low.example>', labels=('SENT',)))
        later = self.store.promise({'direction': 'theirs', 'event_id': theirs, 'who': 'Jo Lake', 'what': 'send the receipt', 'due': '2026-12-20'})
        self.promised(asked, who='Kim Low', what='send the signed order form')
        self.promised(both, direction='mine', who='Kim Low', what='review the order form')
        every = {r['id']: r for r in self.page()['items']}
        self.assertEqual({k: every[theirs].get(k) for k in ('state', 'promise', 'by', 'promiser', 'title', 'due')},
                         {'state': 'promise', 'promise': later['id'], 'by': 'them', 'promiser': 'Jo Lake', 'title': 'send the receipt', 'due': '2026-12-20'})
        # the owner's own comes first: it is what waits on them
        self.assertEqual({k: every[both].get(k) for k in ('by', 'title', 'due')}, {'by': 'me', 'title': 'review the order form', 'due': None})

    def test_waiting_goes_by_what_is_owed_never_by_who_wrote_last(self):
        # rows shaped like an owner's real "Waiting on them" list before: their own last word everywhere, none owed
        ACCOUNTS.append({'id': 'sl', 'service': 'slack', 'boundary': 'work:Lumen'})
        self.addCleanup(ACCOUNTS.pop)
        days = 60 * 24 * 5
        unsub, noreply, notify, group, dm, channel, notice, asked, they_said, owes, mine, slept = self.add(
            mail(f'Owner <{OWNER}>', 'unsubscribe', 'u1', minutes_ago=days, to='unsubscribe-28e95d60bdcb@list.example', labels=('SENT',)),
            mail(f'Owner <{OWNER}>', 'Re: Your receipt', 'r1', minutes_ago=days, to='no-reply@shop.example', labels=('SENT',), **{'in-reply-to': '<r@x>'}),
            mail(f'Owner <{OWNER}>', 'Re: Build failed', 'b1', minutes_ago=days, to='do-not-reply@ci.example', cc='mailer-daemon@ci.example', labels=('SENT',)),
            chat('some good episodes', '120363@g.us', minutes_ago=days, chat_name='Podcast club', from_me=True),
            chat('machine empowered', 'D1', minutes_ago=days, kind='slack.message', account='sl', channel_id='D1', channel_name='DM U09RAEFENN',
                 conversation_type='dm', message_ts='1.0', user_id='U0OWNER001'),
            chat('yup we are telling them why', 'C1', minutes_ago=days, kind='slack.message', account='sl', channel_id='C1', channel_name='questions',
                 conversation_type='channel', message_ts='2.0', user_id='U0OWNER001'),
            mail(f'Owner <{OWNER}>', 'Security incident: our exposure', 'n1', minutes_ago=days, to='support@vendor.example', labels=('SENT',)),
            mail(f'Owner <{OWNER}>', 'Signed form?', 'f1', minutes_ago=days, to='Sam Ridge <sam@ridge.example>', labels=('SENT',)),
            mail('Saif Rahm <saif@vendor.example>', 'Re: Report', 'p1', minutes_ago=days),
            mail('Mila Under <mila@north.example>', 'Can you send the deck?', 'd1', minutes_ago=days),
            chat('sure, I will add it this week', '3161@s.whatsapp.net', minutes_ago=days, from_me=True),
            mail('Yara Oak <yara@salt.example>', 'Re: Signed form', 'f2', minutes_ago=days))
        claim = self.store.begin_analysis(['work'], 120)
        ask = self.store.suggest('work:f1', 'Get the signed form from Sam', 'Sam has it.', [asked])
        self.store.suggest('work:f1:asked', 'Get the signed form from Sam', 'Asked Sam for it.', [asked], card_id=ask['id'], match=True,
                           waiting_on='Sam to send the signed form')  # the owner did their part: Waiting on others
        deck = self.store.suggest('work:d1', 'Send Mila the deck', 'They asked for it.', [owes])
        later = self.store.suggest('work:f2', 'Get the signed form from Yara', 'Yara has it.', [slept])
        self.store.suggest('work:f2:asked', 'Get the signed form from Yara', 'Asked Yara.', [slept], card_id=later['id'], match=True, waiting_on='Yara to sign')
        self.store.finish_analysis(claim['analysis_id'], 'Three to-dos.', no_todo=[])
        self.store.decide(later['id'], 'snooze', '', 'later-1', 'dashboard')  # under Later, it comes back waiting on them
        theirs = self.promised(they_said, who='Saif Rahm', what='send the report password link separately')
        self.promised(mine, direction='mine', who='Sam Reed', what='add a Done button')
        with self.store.connect() as db:
            got = lambda show: [r['id'] for r in inbox.page(db, ACCOUNTS, [OWNER], slack_ids=['U0OWNER001'], current=NOW, show=show)['items']]
            every, them, me = got('all'), got('them'), got('me')
        self.assertTrue({unsub, noreply, notify}.isdisjoint(every))  # mail only to programs is no conversation
        shared, relayed = self.add(  # a shared address or a relay to a person: someone reads it, it stays
            mail(f'Owner <{OWNER}>', 'Why did you leave?', 's1', to='billing@client.example', labels=('SENT',)),
            mail(f'Owner <{OWNER}>', 'Re: Hey team!', 'i1', to='dana@client-5f50aee2.intercom-mail.com', labels=('SENT',)))
        self.assertLessEqual({shared, relayed}, {r['id'] for r in self.page()['items']})
        self.assertLessEqual({group, dm, channel, notice}, set(every))  # the owner's last word: in the Inbox, owed by nobody
        self.assertEqual(sorted(them), sorted([asked, they_said]))  # a Waiting on others to-do that's awake, and their promise
        self.assertNotIn(slept, them)
        self.assertEqual(sorted(me), sorted([owes, mine]))  # a For you to-do, the owner's own promise
        self.store.promise({'id': theirs['id'], 'status': 'kept', 'reason': 'They sent it'})
        self.assertNotIn(they_said, [r['id'] for r in self.page(show='them')['items']])  # kept: nothing owed any more
        self.store.decide(deck['id'], 'complete', '', 'done-1', 'dashboard')
        self.assertNotIn(owes, [r['id'] for r in self.page(show='me')['items']])  # done: nothing waits on the owner

    def later_scenario(self):
        """Four conversations: one whose to-do is under Later, one waiting on someone under Later, one with a For you
        to-do, one with the owner's promise and a to-do under Later. The Later ones were snoozed in a task app, so the
        Inbox never saw the choice. test_inbox_todo_view_dashboard.mjs draws it (dump_views)."""
        slept, waits, owes, both = self.add(
            mail('Niko Hale <niko@hale.example>', 'Try someone else?', 's1', minutes_ago=50),
            mail(f'Owner <{OWNER}>', 'Signed form?', 's2', minutes_ago=40, to='Sam Ridge <sam@ridge.example>', labels=('SENT',)),
            mail('Mila Under <mila@north.example>', 'Can you send the deck?', 's3', minutes_ago=30),
            chat('sure, I will add it this week', '3161@s.whatsapp.net', minutes_ago=20, from_me=True, chat_name='Sam Reed'))
        claim = self.store.begin_analysis(['work', 'home'], 120)
        later = self.store.suggest('work:s1', 'Follow up with the new contact', 'They stepped back.', [slept])
        ask = self.store.suggest('work:s2', 'Get the signed form from Sam', 'Sam has it.', [waits])
        self.store.suggest('work:s2:asked', 'Get the signed form from Sam', 'Asked Sam.', [waits], card_id=ask['id'], match=True, waiting_on='Sam to sign')
        deck = self.store.suggest('work:s3', 'Send Mila the deck', 'They asked for it.', [owes])
        chore = self.store.suggest('home:s4', 'Add the Done button', 'Promised it.', [both])
        self.store.finish_analysis(claim['analysis_id'], 'Four to-dos.', no_todo=[])
        until = (NOW + dt.timedelta(days=2)).isoformat()
        for sid in (later['id'], ask['id'], chore['id']):  # snoozed in a task app: the Inbox never saw the choice
            self.store.decide(sid, 'snooze', '', f'app-{sid}', 'todoist', snoozed_until=until)
        self.promised(both, direction='mine', who='Sam Reed', what='add a Done button')
        return slept, waits, owes, both, deck, until

    def test_a_conversation_whose_only_work_is_under_later_stays_where_its_messages_put_it(self):
        # a to-do under Later never counts toward To do nor leaves a To do row without its line, and never moves its
        # conversation to Snoozed: the row sits where its messages put it, saying until when its to-do is snoozed
        slept, waits, owes, both, deck, until = self.later_scenario()
        got = self.page()
        self.assertEqual([r['id'] for r in got['items']], [both, owes, waits, slept])  # all in Inbox, by their messages
        self.assertEqual(got['counts'], {'me': 2, 'them': 0, 'snoozed': 0})
        rows = {r['id']: r for r in got['items']}
        self.assertEqual({i: rows[i].get('todo_snoozed_until') for i in rows}, {slept: until, waits: until, both: until, owes: None})
        self.assertEqual(rows[both]['todo_snoozed_title'], 'Add the Done button')  # named: the promise above it is another thing
        self.assertEqual({i: rows[i]['conversation_state'] for i in rows}, dict.fromkeys(rows, 'open'))
        self.assertEqual(rows[waits]['state'], 'answered')  # the owner wrote last: in Inbox, not Waiting (nobody owes a step)
        self.assertEqual(rows[both]['who'], 'Sam Reed')
        me = self.page(show='me')['items']
        self.assertEqual([r['id'] for r in me], [both, owes])  # the count is the rows
        self.assertEqual({r['id']: r['state'] for r in me}, {both: 'promise', owes: 'todo'})  # each with its line
        self.assertEqual(self.page(show='them')['items'], [])
        self.assertEqual(self.page(show='snoozed')['items'], [])
        with self.assertRaisesRegex(ValueError, 'conversation has changed'):  # no conversation snooze to undo
            self.move(slept, 'reopen')
        self.assertEqual(self.page(show='them', current=NOW + dt.timedelta(days=3))['counts']['them'], 1)  # its wake time passed
        self.store.decide(deck['id'], 'complete', '', 'done-deck', 'dashboard')
        self.assertEqual(self.page()['counts']['me'], 1)

    def test_counts_are_the_rows_in_every_view(self):
        self.later_scenario()
        counts = self.page()['counts']
        for show in ('me', 'them', 'snoozed'):
            self.assertEqual(len(self.page(show=show)['items']), counts[show], show)

    def test_the_counts_read_no_more_for_more_conversations(self):
        # each read of its own for every conversation with a to-do: thousands of reads on a big mailbox, each of which
        # may wait for the other work in the process
        def reads():
            with self.store.connect() as db:
                said = []
                db.set_trace_callback(said.append)
                counts = inbox._counts(db, ['work', 'home'], list(inbox.KINDS), NOW, inbox._owes(db, NOW))
                db.set_trace_callback(None)
            return counts, len(said)

        def more(n):
            for i in range(n):
                asks, theirs = self.add(mail('Ivo Lark <ivo@delta.example>', 'Are you coming?', f'ask{next(counter)}', minutes_ago=50 + i),
                                        chat('I will send the form', f'{next(counter)}@s.whatsapp.net', minutes_ago=50 + i))
                self.todo(asks); self.promised(theirs, what=f'send form {theirs}')
        more(2)
        counts, before = reads()
        self.assertEqual(counts, {'me': 2, 'them': 2, 'snoozed': 0})
        more(10)
        self.assertEqual(reads(), ({'me': 12, 'them': 12, 'snoozed': 0}, before))

    def test_a_count_goes_by_the_newest_message_a_person_wrote_however_many_automated_ones_follow(self):
        asked, = self.add(mail('Ivo Lark <ivo@delta.example>', 'Are you coming?', 'long', minutes_ago=600))
        self.todo(asked)
        self.add(*[mail('no-reply@delta.example', f'Note {i}', 'long', minutes_ago=500 - i, **{'auto-submitted': 'auto-generated'}) for i in range(30)])
        got = self.page(show='me')
        self.assertEqual(([r['id'] for r in got['items']], got['counts']['me']), ([asked], 1))
        with self.store.connect() as db:
            anchor = db.execute('SELECT * FROM events WHERE id=?', (asked,)).fetchone()
            (row, _, key, ids), = inbox_threads.latest_of(db, [anchor]).values()
            self.assertEqual((row['id'], key), (inbox._latest(db, anchor)[0]['id'], inbox._latest(db, anchor)[2]))
            self.assertEqual(ids, [r['id'] for r in inbox._thread_id_query(db, anchor, ('thread_id', 'long'))])
            for sql in inbox_threads.MANY_THREAD_IDS.values():
                plan = ' '.join(str(tuple(r)) for r in db.execute('EXPLAIN QUERY PLAN ' + sql, ('["gmail.message"]', '[["work","long"]]')))
                self.assertNotIn('events_account_time', plan)
                self.assertIn('USING INDEX events_', plan)

    def test_a_threads_lookup_goes_by_its_own_index(self):
        # by account_id alone SQLite walked the account's every message for each row (a quarter second a thread at scale)
        sent, = self.add(mail('Mila Under <mila@north.example>', 'Hi', 'hi'))
        with self.store.connect() as db:
            row = db.execute('SELECT * FROM events WHERE id=?', (sent,)).fetchone()
            for (field, order), sql in inbox_threads.THREAD_QUERIES.items():
                inbox._thread_query(db, row, (field, 'x'), order=order).fetchall()
                plan = ' '.join(str(tuple(r)) for r in db.execute('EXPLAIN QUERY PLAN ' + sql, ('work', 'x', '["gmail.message"]', '', 0, 5)))
                self.assertNotIn('events_account_time', plan)
                self.assertIn('USING INDEX events_', plan)

    def test_a_group_is_titled_by_its_name_and_its_newest_words_by_who_wrote_them(self):
        ACCOUNTS.append({'id': 'sl', 'service': 'slack', 'boundary': 'work:Lumen'})
        self.addCleanup(ACCOUNTS.pop)
        group, channel, mine, wa = self.add(
            chat('Lunch? :tada:', 'G1', minutes_ago=30, kind='slack.message', account='sl', channel_id='G1', channel_name='mpdm-owner--rae--ivo--mila--kim-1',
                 conversation_type='group', message_ts='1.0', user_id='U09RAEFENN'),
            chat('Shipped today', 'C1', minutes_ago=20, kind='slack.message', account='sl', channel_id='C1', channel_name='general',
                 conversation_type='channel', message_ts='2.0', user_id='U08IVOLARK'),
            chat('On it', 'G2', minutes_ago=15, kind='slack.message', account='sl', channel_id='G2', channel_name='mpdm-owner--rae-1',
                 conversation_type='group', message_ts='3.0', user_id='U0OWNER001'),
            chat('See you there', '120363@g.us', minutes_ago=10, chat_name='Book club', sender_display='Ivo Lark'))
        with self.store.connect() as db:
            for user, name in (('U09RAEFENN', 'Rae Fenn'), ('U08IVOLARK', 'Ivo Lark'), ('U0OWNER001', 'Owner Person')):
                db.execute("INSERT INTO identity_names(identifier,name,checked_at) VALUES(?,?,'2026-11-09')", ('slack:' + user, name))
            got = {r['id']: (r['who'], r['what'], r['mine']) for r in inbox.page(db, ACCOUNTS, [OWNER], slack_ids=['U0OWNER001'], current=NOW)['items']}
        self.assertEqual(got[group], ('Rae, Ivo, Mila, +1', 'Rae: Lunch? :tada:', False))  # never the mpdm- slug, never the owner
        self.assertEqual(got[channel], ('#general', 'Ivo: Shipped today', False))
        self.assertEqual(got[mine], ('Rae', 'On it', True))  # the owner's own: "You: ..." on the dashboard
        self.assertEqual(got[wa], ('Book club', 'Ivo: See you there', False))
        self.assertIn('chatEmoji(r.what)', Path(__file__).parent.parent.joinpath('dashboard/inbox-view.js').read_text())  # :tada: as 🎉

    def test_every_conversation_shows_its_newest_words(self):
        # one row per kind: the preview is the newest message's own words; an Intercom conversation, stored as one row
        # with its turns, shows its newest turn, a teammate's led by their name and the owner's own as theirs
        for n, kind in enumerate(k for k in inbox.KINDS if k not in ('intercom.conversation',)):
            self.add({'account_id': 'home', 'source_id': f'k{n}', 'kind': kind, 'occurred_at': (NOW - dt.timedelta(minutes=n + 1)).isoformat(),
                      'title': 'Newest words', 'body': 'Newest words', 'deleted': False,
                      'metadata': {'chat_id': f'k{n}', 'thread_id': f'k{n}', 'channel_id': f'k{n}', 'from': 'Pat Doe <pat@x.example>', 'to': OWNER, 'sender_display': 'Pat Doe'}})
        rows = self.page()['items']
        self.assertEqual(len(rows), len(inbox.KINDS) - 1)  # every kind made its row
        self.assertEqual({r['kind'] for r in rows if not r['who'] or r['who'] == inbox.UNKNOWN_SENDER}, set())  # a known name titles it
        self.assertEqual({r['kind'] for r in rows if not r['what'].endswith('Newest words')}, set())

    def test_an_intercom_conversation_is_the_owners_when_their_admin_wrote_last(self):
        # stored as one row with its turns: the row shows the newest turn, a teammate's led by their name; who wrote
        # last goes by the admin id the connector keeps (the connected account's own admin, or an address of the
        # owner's on that admin), never by a name. An older row without it goes by its latest team reply.
        ACCOUNTS.append({'id': 'ic', 'service': 'intercom', 'boundary': 'work:Lumen', 'admin_id': '42', 'reply_admin_id': '42'})
        self.addCleanup(ACCOUNTS.pop)
        base = {'contact_name': 'Dana Fox', 'from_name': 'Dana Fox', 'from': 'dana@fox.example', 'contact_email': 'dana@fox.example',
                'author_roles': {'Dana Fox': 'customer', 'Sam Team': 'team', 'Owner Person': 'team'}, 'admin_emails': {'9': OWNER}}
        said = 'Can I change my plan?\n1796000000 · Sam Team · comment: Yes, from next month.\n1796000100 · Dana Fox · comment: Thanks!'
        cases = {  # conversation: (who wrote last and how it is stored, the preview, mine)
            'customer': ('Dana Fox', {'last_author_type': 'user'}, 'Thanks!', False),
            'teammate': ('Sam Team', {'last_author_type': 'admin', 'last_admin_id': '7'}, 'Sam: Glad to help.', False),
            'owner': ('Owner Person', {'last_author_type': 'admin', 'last_admin_id': '42'}, 'Glad to help.', True),
            'by address': ('Owner Person', {'last_author_type': 'admin', 'last_admin_id': '9'}, 'Glad to help.', True),
            'older row': ('Owner Person', {'last_author_type': 'admin', 'team_reply': {'admin_id': '42', 'at': 1796000200, 'name': 'Owner Person'}, 'customer_at': 1796000100}, 'Glad to help.', True),
            'older, customer after': ('Dana Fox', {'last_author_type': 'admin', 'team_reply': {'admin_id': '42', 'at': 1796000200, 'name': 'Owner Person'}, 'customer_at': 1796000300}, 'Thanks!', False)}
        ids = {}
        for n, (case, (by, facts, _, _)) in enumerate(cases.items()):
            body = said if by == 'Dana Fox' else said + f'\n1796000200 · {by} · comment: Glad to help.'
            ids[case], = self.add({'account_id': 'ic', 'source_id': f'ic{n}', 'kind': 'intercom.conversation', 'occurred_at': (NOW - dt.timedelta(days=5, minutes=n)).isoformat(),
                                   'title': 'Plan', 'body': body, 'deleted': False, 'metadata': {**base, 'conversation_id': f'ic-{n}', **facts}})
        got = {r['id']: r for r in self.page()['items']}
        self.assertEqual({case: (got[ids[case]]['who'], got[ids[case]]['what'], got[ids[case]]['mine']) for case in cases},
                         {case: ('Dana Fox', what, mine) for case, (_, _, what, mine) in cases.items()})
        owners = {ids[c] for c, (_, _, _, mine) in cases.items() if mine}
        self.assertEqual({got[i]['state'] for i in owners}, {'answered'})  # the owner's word, five days ago: owed by nobody
        self.assertEqual((self.page(show='them')['items'], self.page(show='me')['items']), ([], []))
        self.assertEqual(review.intercom_admin_ids([{'service': 'intercom', 'admin_id': '5', 'shared': True, 'reply_admin_id': '6'}]), {'6'})  # a teammate's shared token: not theirs

    def test_a_message_no_check_has_read_waits_on_nobody_yet(self):
        to_me, cc = self.add(mail('Mila Under <mila@north.example>', 'Quote', 'q'),
                             mail('Rae Fenn <rae@delta.example>', 'Status', 's', to='Kim Low <kim@delta.example>', cc=OWNER))
        self.assertEqual(self.page(show='me')['items'], [])  # the check decides, not who wrote last
        self.assertEqual({r['id'] for r in self.page()['items']}, {to_me, cc})

    def test_a_row_with_one_person_shows_their_photo_and_a_group_none(self):
        # the Graph's photo saved on this Machine (message_view.event_photos), as the reply window's head shows it
        pic = 'api/person-photo?p=' + 'b' * 32
        one, two, outside = self.add(mail('Mila Under <mila@north.example>', 'Photo', 'ph', minutes_ago=5),
                                     mail('Rae Fenn <rae@delta.example>', 'Two people', 'two', minutes_ago=6),
                                     chat('Outside photo', 'o1', minutes_ago=7, sender_display='Ivo Lark'))
        with self.store.connect() as db:
            graph.ensure(db)
            for node, photo in (('p:mila', pic), ('p:rae', pic), ('p:yara', pic), ('p:ivo', 'https://tracker.example/p.png')):
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,?)", (node, node, json.dumps({'profile': {'photo': photo}})))
            db.executemany('INSERT INTO graph_events(node_id,event_id,at,probable) VALUES(?,?,?,0)',
                           [('p:mila', one, ''), ('p:rae', two, ''), ('p:yara', two, ''), ('p:ivo', outside, '')])
        rows = self.rows()
        self.assertEqual(rows['Photo']['pic'], pic)
        self.assertNotIn('pic', rows['Two people'])  # two people: no one photo
        self.assertNotIn('pic', rows['Outside photo'])  # only a photo from outside: initials

    def test_a_chat_whose_newest_message_is_linked_to_a_project_only_still_shows_its_person(self):
        # the owner's own reply, newest, that the Graph tied to a project but to no person (a send kept before its synced
        # copy): the row shows who the chat is with, as the conversation's own messages do, never initials
        pic = 'api/person-photo?p=' + 'e' * 32
        theirs, mine = self.add(chat('Lunch Friday?', '3161@s.whatsapp.net', minutes_ago=9, sender_id='3161@s.whatsapp.net', sender_display='Sam Lee'),
                                chat('Friday works', '3161@s.whatsapp.net', minutes_ago=3, from_me=True))
        with self.store.connect() as db:
            graph.ensure(db)
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('p:sam','person','Sam Lee',1,1,?)", (json.dumps({'profile': {'photo': pic}}),))
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('project:1','project','Pilot',1,1,'{}')")
            db.executemany('INSERT INTO graph_events(node_id,event_id,at,probable) VALUES(?,?,?,0)', [('p:sam', theirs, ''), ('project:1', mine, '')])
        [row] = [r for r in self.page()['items'] if r['id'] == mine]
        self.assertEqual(row.get('pic'), pic)

    def test_a_conversation_the_team_opened_is_with_its_contact_not_the_teammate(self):
        # a real one's shape: a teammate's video message (automated, opened by the admin), the customer never wrote; the
        # connector named its contact from who it went to (contact_found). The Graph links it to the teammate (its first
        # author) and the contact: the row is the contact's, by name and photo, never the teammate's
        ACCOUNTS.append({'id': 'ic', 'service': 'intercom', 'boundary': 'work:Lumen'})
        self.addCleanup(ACCOUNTS.pop)
        pic, yuri_pic = 'api/person-photo?p=' + 'c' * 32, 'api/person-photo?p=' + 'd' * 32

        def opened(n, **contact):
            return {'account_id': 'ic', 'source_id': f'ic{n}', 'kind': 'intercom.conversation', 'occurred_at': (NOW - dt.timedelta(minutes=n)).isoformat(),
                    'title': 'Welcome', 'body': "Yuri Vale: Hey Fabiano! Here's a quick video I made for you", 'deleted': False,
                    'metadata': {'conversation_id': f'c{n}', 'from': 'yuri@team.example', 'from_name': 'Yuri Vale', 'delivered_as': 'automated',
                                 'author_roles': {'Yuri Vale': 'team'}, 'admin_emails': {'7': 'yuri@team.example'}, 'last_author_type': 'admin',
                                 'contact_ids': ['6b1032aa8a78a9e0942b1026'], 'contact_name': '', 'contact_email': '', **contact}}
        named, alone, nobody = self.add(opened(1, contact_name='Fabiano Rocha', contact_email='fabiano@client.example', contact_found='recipient'),
                                        opened(2, contact_name='Henrik Moll', contact_email='henrik@client.example', contact_found='recipient'),
                                        opened(3))
        with self.store.connect() as db:
            graph.ensure(db)
            for node, ident, photo in (('p:yuri', 'email:yuri@team.example', yuri_pic), ('p:fabiano', 'email:fabiano@client.example', pic)):
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,?)",
                           (node, node, json.dumps({'identifiers': [ident], 'profile': {'photo': photo}})))
            db.executemany('INSERT INTO graph_events(node_id,event_id,at,probable) VALUES(?,?,?,0)',
                           [('p:yuri', named, ''), ('p:fabiano', named, ''), ('p:yuri', alone, ''), ('p:yuri', nobody, '')])
        got = {r['id']: r for r in self.page()['items']}
        self.assertEqual((got[named]['who'], got[named].get('pic')), ('Fabiano Rocha', pic))  # their photo, not the teammate's
        self.assertEqual((got[alone]['who'], got[alone].get('pic')), ('Henrik Moll', None))  # the Graph has only the teammate: initials
        self.assertEqual((got[nobody]['who'], got[nobody].get('pic')), ('', None))  # no contact at all: Unknown sender, no teammate photo
        self.assertTrue(got[named]['what'].startswith('Yuri: Hey Fabiano'))

    def test_the_owners_own_note_reads_as_theirs_and_an_email_only_lead_by_their_address(self):
        # a real one's shape: a teammate opened it (a payment notice), its contact is a lead with only an address, and the owner's
        # newest turn is a note, which the conversation's last admin (replies only) leaves out: theirs by their admin's
        # name. A teammate's note is still theirs.
        ACCOUNTS.append({'id': 'ic', 'service': 'intercom', 'boundary': 'work:Lumen', 'admin_id': '42', 'reply_admin_id': '42',
                         'reply_admin_name': 'Owner Person'})
        self.addCleanup(ACCOUNTS.pop)

        def lead(n, by):
            return {'account_id': 'ic', 'source_id': f'ic{n}', 'kind': 'intercom.conversation', 'occurred_at': (NOW - dt.timedelta(minutes=n)).isoformat(),
                    'title': 'Payment', 'deleted': False,
                    'body': f"Your payment didn't go through.\n1796897006 · Development Team · close: \n1796898562 · {by} · note: sorry, that was me",
                    'metadata': {'conversation_id': f'c{n}', 'from': 'developer@team.example', 'from_name': 'Development Team', 'delivered_as': 'admin_initiated',
                                 'author_roles': {'Development Team': 'team', by: 'team'}, 'admin_emails': {'42': OWNER, '8': 'developer@team.example'},
                                 'last_author_type': 'admin', 'last_admin_id': '8', 'contact_ids': ['641d7474e348f9a1473929b4'],
                                 'contact_name': '', 'contact_email': 'lead@client.example', 'contact_found': 'recipient'}}
        own, theirs = self.add(lead(1, 'Owner Person'), lead(2, 'Sam Team'))
        got = {r['id']: r for r in self.page()['items']}
        self.assertEqual((got[own]['who'], got[own]['what'], got[own]['mine']), ('lead@client.example', 'sorry, that was me', True))  # "You: ..."
        self.assertEqual((got[theirs]['who'], got[theirs]['what'], got[theirs]['mine']), ('lead@client.example', 'Sam: sorry, that was me', False))
        self.assertNotIn('follow_up', (got[own]['reply'], got[theirs]['reply']))  # a note answers no one: never a Follow up
        self.assertEqual(review.intercom_admin_names([{'service': 'intercom', 'reply_admin_name': ' Owner  Person '}], ['Owner Person', None]), {'owner person'})

    def test_on_by_default_with_an_explicit_off_switch(self):
        for config in ({}, {'inbox': True}, {'inbox': None}, {'inbox': 0}):
            self.assertTrue(inbox.on(config), config)
        self.assertFalse(inbox.on({'inbox': False}))
        app = type('App', (inbox.InboxApp,), {'config': {'accounts': ACCOUNTS}, 'store': self.store, 'owner_emails': lambda self: [OWNER]})()
        event, = self.add(mail('Reader <reader@example.org>', 'Hi', 'hi'))
        row, = app.inbox_page({})['items']
        self.assertEqual((row['id'], row['what']), (event, 'Hi'))
        self.assertEqual(app.inbox_page({'event': str(event)}), {'row': row})
        app.config['inbox'] = False
        self.assertIsNone(app.inbox_page({}))
        self.assertIsNone(app.inbox_page({'event': str(event)}))
        source = Path(__file__).parent.parent.joinpath('machine/web/handler.py').read_text()
        self.assertIn("'/api/inbox': 'get_api_inbox'", source)  # a dashboard GET route: the owner's sign-in only

    def test_a_message_resolves_to_its_inbox_row_beyond_the_first_page(self):
        sender = 'Reader <reader@example.org>'
        old, newest, automated, excluded, foreign, deleted = self.add(
            mail(sender, 'First message', 't', minutes_ago=300),
            mail(sender, 'Follow-up', 't', minutes_ago=250),
            mail(sender, 'Spam', 't', minutes_ago=200, labels=('SPAM',)),
            mail(sender, 'Newsletter', 'other', labels=('CATEGORY_PROMOTIONS',)),
            {**mail(sender, 'Other account', 't'), 'account_id': 'disconnected'},
            {**mail(sender, 'Removed', 't'), 'deleted': True})
        self.add(*(mail(sender, f'Later {i}', f'later{i}', minutes_ago=i) for i in range(inbox.PAGE)))
        first = self.page()
        self.assertNotIn(newest, [r['id'] for r in first['items']])
        expected, = self.page(cursor=first['next'])['items']
        self.assertEqual(expected['id'], newest)
        with self.store.connect() as db:
            for event in (old, newest, automated):
                self.assertEqual(inbox.row_for_event(db, event, ACCOUNTS, [OWNER]), expected)
            for event in (excluded, foreign, deleted, 99999):
                self.assertIsNone(inbox.row_for_event(db, event, ACCOUNTS, [OWNER]))


def dump_views():
    """later_scenario's Inbox views as api/inbox answers them, from the real page(): {show: page}, for
    test_inbox_todo_view_dashboard.mjs. Plus one conversation snoozed in the Inbox and one snoozed there that someone
    wrote in since (back on top, new, its to-do still under Later). All names and messages are made up."""
    case = Inbox('test_counts_are_the_rows_in_every_view')
    setUpModule()  # called from the dashboard test, not by unittest
    case.setUp()
    try:
        case.later_scenario()
        with pinned(NOW - dt.timedelta(hours=3)):
            quiet, back = case.add(mail('Ines Park <ines@park.example>', 'Venue options', 's5', minutes_ago=200),
                                   mail('Tom Reyes <tom@reyes.example>', 'Contract draft', 's6', minutes_ago=190))
            case.todo(back)
            case.move(quiet, 'snooze', snoozed_until=(NOW + dt.timedelta(days=1)).isoformat())
            case.move(back, 'snooze', snoozed_until=(NOW + dt.timedelta(days=3)).isoformat())
        case.add(mail('Tom Reyes <tom@reyes.example>', 'Re: Contract draft', 's6', minutes_ago=5))
        return {show: case.page(show=show) for show in ('inbox', 'me', 'them', 'snoozed', 'all')}
    finally:
        case.doCleanups()


if __name__ == '__main__':
    unittest.main()
