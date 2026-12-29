"""Archive the email when its last to-do is marked done (archive_on_done): the question, its counting, what keeps a
conversation in the inbox (when asking, at the yes and right before the move), the moves in stand-ins for Gmail and
Outlook, and Undo. No real mailbox; every name and address is made up."""
import datetime as dt
import json
import unittest
from unittest.mock import patch

import next_actions
import test_inbox
import test_ms_graph
from machine.app.archive_on_done import ArchiveOnDoneApp
from machine.owner_error import OwnerError
from machine.sending import mail_archive
from machine.sources import reading
from machine.store import archive_on_done as rules
from pinned import pinned
from seams import flag_off
from test_inbox import NOW, OWNER, mail

setUpModule, tearDownModule = flag_off('review_who_next')
QUINN = 'Quinn <quinn@example.com>'


class Gmail:
    """A Gmail mailbox behind next_actions.ThreadSnooze's calls. fail: how the next writes go: 'before' or 'after' they land."""

    def __init__(self, config):
        self.config, self.credential = config, None
        self.modify, self.threads, self.writes, self.fail, self.on_read = True, {}, [], [], None

    def account(self, account_id):
        return next(a for a in self.config['accounts'] if a['id'] == account_id)

    def allowed(self, account):
        return self.modify

    def hold(self, *events):
        for e in events:
            at = int(dt.datetime.fromisoformat(e['occurred_at']).timestamp() * 1000)
            self.threads.setdefault(e['metadata']['thread_id'], []).append(
                {'id': e['source_id'], 'internalDate': str(at), 'labelIds': list(e['metadata']['labels']), 'historyId': '1'})

    def thread(self, account, thread_id):
        found = json.loads(json.dumps({'messages': self.threads[thread_id]}))
        if self.on_read:
            self.on_read()
        return found

    def write(self, account, method, params, body):
        assert method == 'gmail.users.messages.modify', 'one message at a time, never the whole thread'
        self.writes.append((params['id'], body))
        how = self.fail.pop(0) if self.fail else None
        if how != 'before':
            message = next(m for t in self.threads.values() for m in t if m['id'] == params['id'])
            message['labelIds'] = [x for x in message['labelIds'] if x not in body.get('removeLabelIds', ())] + body.get('addLabelIds', [])
            message['historyId'] = str(int(message['historyId']) + 1)
        if how:
            raise RuntimeError(f'{method} failed')

    def inbox(self, thread_id):
        return [m['id'] for m in self.threads[thread_id] if 'INBOX' in m['labelIds']]


class App(ArchiveOnDoneApp):
    def __init__(self, store):
        self.store, self.config = store, store.config


class Base(unittest.TestCase):
    add, todo, promised = test_inbox.Inbox.add, test_inbox.Inbox.todo, test_inbox.Inbox.promised

    def setUp(self):
        test_inbox.Inbox.setUp(self)
        self.store.config = {'accounts': test_inbox.ACCOUNTS, 'archive_on_done': True}
        self.box, self.app = Gmail(self.store.config), App(self.store)
        clock = pinned(NOW)
        self.clock = clock.__enter__()
        self.addCleanup(clock.__exit__, None, None, None)
        self.app.archive_step(self.box)  # the first look at what the accounts allow

    def letter(self, thread, *labels, minutes=30, sender=QUINN):
        event = mail(sender, 'Updated estimate', thread, minutes, labels=labels or ('INBOX',))
        self.box.hold(event)
        return self.add(event)[0]

    def finish(self, todo, source='dashboard'):
        return self.store.decide(todo, 'complete', '', f'done-{todo}', source).get('archive')

    def answer(self, said, how='yes'):
        return self.app.archive_action('archive_answer', {'decision_id': said['ask'], 'said': how}, True)

    def rows(self, thread=None):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT * FROM mail_archives WHERE :t IS NULL OR thread_id=:t ORDER BY rowid', {'t': thread})]

    def status(self, thread):
        return self.rows(thread)[-1]['status']

    def run_sql(self, sql, *args):
        with self.store.connect() as db:
            db.execute(sql, args)


class Asking(Base):
    def test_off_nothing_changes(self):
        self.store.config['archive_on_done'] = False
        self.assertIsNone(self.finish(self.todo(self.letter('t'))))
        with self.store.connect() as db:
            self.assertEqual([tuple(r) for r in db.execute('SELECT thread_id,status,operation FROM thread_snoozes')], [('t', 'queued', 'done')])
        self.assertEqual(self.rows(), [])
        self.assertIsNone(self.app.archive_when())
        with self.assertRaises(OwnerError):
            self.app.archive_action('archive_setting', {'when': 'always'}, True)

    def test_a_yes_archives_and_undo_brings_both_back(self):
        todo = self.todo(self.letter('t'))
        said = self.finish(todo)
        self.assertEqual(said, {'ask': f'done-{todo}'})
        self.app.archive_step(self.box)
        self.assertEqual((len(self.box.inbox('t')), self.box.writes), (1, []))  # nothing moves without the answer
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM thread_snoozes').fetchone()[0], 0)  # not the silent way either
        self.assertEqual(self.answer(said), {'archived': 1, 'offer': False})
        self.assertEqual(self.answer(said), {'archived': 0, 'offer': False})  # a second press counts for nothing
        self.app.archive_step(self.box)
        self.assertEqual((self.box.inbox('t'), self.status('t')), ([], 'archived'))
        self.store.decide(todo, 'undo', '', 'undo', 'dashboard')
        self.app.archive_step(self.box)
        self.assertEqual((len(self.box.inbox('t')), self.status('t')), (1, 'restored'))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM suggestions WHERE id=?', (todo,)).fetchone()[0], 'pending')

    def test_only_the_owner_answers(self):
        for name in ('archive_answer', 'archive_setting', 'archive_told'):
            with self.assertRaises(OwnerError):
                self.app.archive_action(name, {'when': 'always'}, False)

    def test_two_yeses_offer_always_once(self):
        offers = [self.answer(self.finish(self.todo(self.letter(f't{n}'))))['offer'] for n in range(4)]
        self.assertEqual(offers, [False, True, False, False])
        self.app.archive_action('archive_setting', {'when': 'always'}, True)
        self.assertEqual(self.app.archive_when(), 'always')
        self.assertEqual(self.finish(self.todo(self.letter('tg')), 'telegram'), {'always': True})
        self.app.archive_action('archive_setting', {'when': 'never'}, True)
        self.assertIsNone(self.finish(self.todo(self.letter('no'))))
        self.assertEqual(self.rows('no'), [])

    def test_two_noes_in_a_row_are_quiet_for_30_days(self):
        def ask(n):
            return self.finish(self.todo(self.letter(f'n{n}')))
        self.answer(ask(0), 'no')
        self.answer(ask(1))
        self.answer(ask(2), 'no')  # a yes between them: not in a row
        self.answer(ask(3), 'no')
        self.assertIsNone(ask(4))
        self.clock.move(days=29)
        self.assertIsNone(ask(5))
        self.clock.move(days=2)
        self.assertTrue(ask(6))

    def test_a_question_whose_time_ran_out_is_no_answer(self):
        def ask(n):
            return self.finish(self.todo(self.letter(f'i{n}')))
        for n in range(4):
            self.answer(ask(n), 'ignored')
        self.answer(ask(4), 'no')  # one no, and the ignored ones start again
        for n in range(5, 10):
            self.answer(ask(n), 'ignored')
        self.assertIsNone(ask(10))
        self.clock.move(days=31)
        self.assertTrue(ask(11))

    def test_telegram_asks_nothing_and_an_unseen_question_lapses(self):
        self.assertIsNone(self.finish(self.todo(self.letter('tg')), 'telegram'))
        said = self.finish(self.todo(self.letter('late')))
        with self.store.connect() as db:
            rules.lapse(db, (NOW + dt.timedelta(days=2)).isoformat())
        self.assertEqual((self.status('late'), self.answer(said)['archived']), ('lapsed', 0))

    def test_not_offered_where_it_cannot_work(self):
        self.assertIsNone(self.finish(self.todo(self.letter('out', 'UNREAD'))))  # out of the inbox already
        self.box.modify, self.app.__dict__['_archive_looked'] = False, None
        self.app.archive_step(self.box)
        self.assertIsNone(self.app.archive_when())
        self.assertIsNone(self.finish(self.todo(self.letter('t'))))
        self.store.config['accounts'] = [{**test_inbox.ACCOUNTS[0], 'service': 'imap', 'transport': 'imap'}]
        self.assertFalse(mail_archive.can_move(self.store.config['accounts'][0]))
        self.app.archive_step(self.box)
        self.assertIsNone(self.app.archive_when())


class Outstanding(Base):
    """What keeps a conversation in the inbox, tried at each of the three moments."""

    def another_todo(self, event):
        return self.store.suggest(f'more:{event}', 'Send the drawings too', 'Asked in the same email.', [event], separate=True)['id']

    def snoozed_todo(self, event):
        self.store.decide(self.another_todo(event), 'snooze', '', f'later-{event}', 'dashboard', snooze_option='tomorrow')

    def promise(self, event):
        self.promised(event, direction='theirs', who='Quinn', what='send the receipt')

    def job(self, status):
        def make(event):
            self.run_sql('INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id) '
                         "VALUES(?,'other',?,?,?,?,?,'a','dashboard','m')", f'job-{status}-{event}', f'r{event}',
                         json.dumps({'kind': 'email', 'account_id': 'work', 'thread_id': f't{event}'}), status, NOW.isoformat(), NOW.isoformat())
        return make

    def scheduled(self, event):
        with self.store.connect() as db:
            columns = {r[1]: r[2] for r in db.execute('PRAGMA table_info(scheduled_sends)') if r[3] or r[5]}
            values = {**{c: 0 if 'INT' in kind else 'x' for c, kind in columns.items()}, 'id': f's{event}', 'state': 'waiting',
                      'payload': json.dumps({'account_id': 'work', 'thread_id': f't{event}'})}
            db.execute(f"INSERT INTO scheduled_sends({','.join(values)}) VALUES({','.join('?' * len(values))})", tuple(values.values()))

    def newer(self, event):
        self.letter(f't{event}', 'INBOX', 'UNREAD', minutes=1)

    CASES = {'todo': another_todo, 'snoozed': snoozed_todo, 'promise': promise, 'scheduled': scheduled, 'newer': newer}

    def cases(self):
        yield from ((name, lambda e, make=make: make(self, e)) for name, make in self.CASES.items())
        yield from ((status, self.job(status)) for status in ('queued', 'sending', 'uncertain'))

    def conversation(self):
        """A conversation named after its message, with a to-do."""
        event = self.letter('new')
        self.box.threads[f't{event}'] = self.box.threads.pop('new')
        self.run_sql("UPDATE events SET metadata=json_set(metadata,'$.thread_id',?) WHERE id=?", f't{event}', event)
        return event, self.todo(event)

    def test_never_asked(self):
        for name, make in self.cases():
            with self.subTest(name):
                event, todo = self.conversation()
                make(event)
                self.assertIsNone(self.finish(todo))

    def test_refused_at_the_yes(self):
        for name, make in self.cases():
            with self.subTest(name):
                event, todo = self.conversation()
                said = self.finish(todo)
                make(event)
                self.assertEqual(self.answer(said)['archived'], 0)
                self.app.archive_step(self.box)
                self.assertEqual((self.box.writes, len(self.box.inbox(f't{event}')) >= 1), ([], True))

    def test_refused_right_before_the_move(self):
        for name, make in self.cases():
            with self.subTest(name):
                event, todo = self.conversation()
                self.assertEqual(self.answer(self.finish(todo))['archived'], 1)
                self.box.on_read = lambda: (setattr(self.box, 'on_read', None), make(event))  # it comes up while the mailbox is read
                self.app.archive_step(self.box)
                self.assertEqual(self.box.writes, [])
                self.assertEqual(self.status(f't{event}'), 'taken_back' if name == 'newer' else 'kept')  # someone writing ends the Done itself

    def test_the_mailbox_itself_has_the_last_word(self):
        at = str(int(NOW.timestamp() * 1000))
        for labels in (['INBOX', 'UNREAD'], ['INBOX'], ['DRAFT']):  # unread; read there, but not here yet; a reply being written
            with self.subTest(labels):
                event, todo = self.conversation()
                self.answer(self.finish(todo))
                self.box.threads[f't{event}'].append({'id': f'unknown{event}', 'historyId': '1', 'internalDate': at, 'labelIds': labels})
                self.app.archive_step(self.box)
                self.assertEqual((self.box.writes, self.status(f't{event}')), ([], 'kept'))

    def test_a_late_refusal_is_said_once(self):
        event, todo = self.conversation()
        self.answer(self.finish(todo))
        self.assertIsNone(self.app.archive_stays())
        self.newer(event)  # ends the Done itself
        said = self.app.archive_stays()
        self.assertEqual((said['suggestion_id'], self.status(f't{event}')), (todo, 'taken_back'))
        self.app.archive_action('archive_told', {'id': said['id']}, True)
        event, todo = self.conversation()
        self.answer(self.finish(todo))
        self.promise(event)
        self.app.archive_step(self.box)
        said = self.app.archive_stays()
        self.assertEqual(said['suggestion_id'], todo)
        self.assertEqual([self.app.archive_action('archive_told', {'id': said['id']}, True)['say'] for _ in range(2)], [True, False])
        self.assertIsNone(self.app.archive_stays())

    def test_a_newer_message_that_was_read_and_checked_is_no_reason(self):
        event, todo = self.conversation()
        self.letter(f't{event}', minutes=1)
        self.run_sql('UPDATE events SET analyzed_version=version')
        self.answer(self.finish(todo))
        self.app.archive_step(self.box)
        self.assertEqual(self.box.inbox(f't{event}'), [])

    def test_a_message_that_comes_in_during_the_move_stays(self):
        event, todo = self.conversation()
        self.answer(self.finish(todo))
        write = self.box.write

        def meanwhile(*args):
            self.box.threads[f't{event}'].append({'id': 'just-in', 'historyId': '1', 'internalDate': '9' * 13, 'labelIds': ['INBOX', 'UNREAD']})
            write(*args)
        self.box.write = meanwhile
        self.app.archive_step(self.box)
        self.assertEqual(self.box.inbox(f't{event}'), ['just-in'])


class Unclear(Base):
    def begin(self, *fail):
        self.letter('t', minutes=40, sender=OWNER)
        todo = self.todo(self.letter('t'))
        self.answer(self.finish(todo))
        self.box.fail = list(fail)
        self.app.archive_step(self.box)
        return todo

    def again(self):
        self.app.archive_step(self.box)  # not before its time
        writes = len(self.box.writes)
        self.clock.move(minutes=2)
        self.app.archive_step(self.box)
        return len(self.box.writes) - writes

    def test_one_that_did_land_is_only_looked_at(self):
        todo = self.begin(None, 'after')
        self.assertEqual((self.status('t'), self.again(), self.status('t')), ('moving', 0, 'archived'))
        self.store.decide(todo, 'undo', '', 'undo', 'dashboard')
        self.app.archive_step(self.box)
        self.assertEqual(len(self.box.inbox('t')), 2)

    def test_one_that_did_not_moves_only_what_is_left(self):
        self.begin(None, 'before')
        self.assertEqual((len(self.box.inbox('t')), self.again(), self.status('t')), (1, 1, 'archived'))
        self.assertEqual(self.box.inbox('t'), [])

    def test_one_with_a_new_message_since_comes_back(self):
        self.begin('after')
        self.letter('t', 'INBOX', 'UNREAD', minutes=-1)
        self.clock.move(minutes=2)
        self.app.archive_step(self.box)
        self.app.archive_step(self.box)
        self.assertEqual((self.status('t'), len(self.box.inbox('t'))), ('restored', 3))

    def test_one_the_owner_put_back_stays(self):
        self.begin('after')  # the first landed, its answer didn't come back; the second never went
        message = self.box.threads['t'][0]
        message['labelIds'], message['historyId'] = ['INBOX'], '3'
        self.assertEqual((self.again(), self.status('t')), (0, 'restore'))
        self.app.archive_step(self.box)
        self.assertEqual((len(self.box.inbox('t')), self.status('t'), self.app.archive_stays()), (2, 'restored', None))

    def test_one_that_cannot_be_told_stays(self):
        self.begin('before')
        for message in self.box.threads['t']:
            del message['historyId']
        self.assertEqual((self.again(), len(self.box.inbox('t'))), (0, 2))

    def test_undo_while_unclear_brings_it_back(self):
        todo = self.begin('after')
        self.store.decide(todo, 'undo', '', 'undo', 'dashboard')
        self.app.archive_step(self.box)
        self.assertEqual((self.status('t'), len(self.box.inbox('t'))), ('restored', 2))

    def test_undo_during_the_move_wins(self):
        todo = self.todo(self.letter('t'))
        self.answer(self.finish(todo))
        write = self.box.write

        def meanwhile(*args):
            self.box.write = write
            self.store.decide(todo, 'undo', '', 'undo', 'dashboard')
            write(*args)
        self.box.write = meanwhile
        self.app.archive_step(self.box)
        self.assertEqual((self.box.inbox('t'), self.status('t')), ([], 'restore'))
        self.app.archive_step(self.box)
        self.assertEqual((len(self.box.inbox('t')), self.status('t')), (1, 'restored'))

    def test_it_gives_up_and_undo_leaves_what_the_owner_moved(self):
        todo = self.begin(*['before'] * 9)
        for _ in range(9):
            self.clock.move(hours=2)
            self.app.archive_step(self.box)
        self.assertEqual((self.status('t'), len(self.box.writes)), ('failed', rules.TRIES))
        self.box.fail = []
        self.box.threads['t'][0]['labelIds'] = ['TRASH']
        self.store.decide(todo, 'reopen', '', 'reopen', 'dashboard')
        self.app.archive_step(self.box)
        self.assertEqual((self.status('t'), self.box.threads['t'][0]['labelIds']), ('restored', ['TRASH']))


class OutlookTodo(Base):
    """Mark done on an Outlook conversation's to-do asks with the same checks. The mailbox's own calls: Outlook, below."""

    def setUp(self):
        account = {**test_inbox.ACCOUNTS[0], 'service': 'outlook'}
        for p in (patch.object(test_inbox, 'ACCOUNTS', [account, *test_inbox.ACCOUNTS[1:]]),
                  patch.object(mail_archive, 'box', lambda mover, account_id: mail_archive.GmailBox(mover, mover.account(account_id)))):
            p.start(); self.addCleanup(p.stop)
        super().setUp()

    def letter(self, thread, *labels, minutes=30, sender=QUINN):
        event = {**mail(sender, 'Updated estimate', thread, minutes, labels=labels or ('INBOX',)), 'kind': 'outlook.message'}
        self.box.hold(event)
        return self.add(event)[0]

    def test_it_asks_moves_and_comes_back(self):
        todo = self.todo(self.letter('t'))
        self.assertEqual(self.answer(self.finish(todo)), {'archived': 1, 'offer': False})
        self.app.archive_step(self.box)
        self.assertEqual((self.box.inbox('t'), self.status('t')), ([], 'archived'))
        self.store.decide(todo, 'undo', '', 'undo', 'dashboard')
        self.app.archive_step(self.box)
        self.assertEqual((len(self.box.inbox('t')), self.status('t')), (1, 'restored'))

    def test_always_goes_without_a_question_and_never_with_something_open(self):
        self.app.archive_action('archive_setting', {'when': 'always'}, True)
        self.assertEqual(self.finish(self.todo(self.letter('t'))), {'always': True})
        event = self.letter('open')
        first = self.todo(event)
        self.store.suggest('second', 'Call Quinn', 'About the estimate.', [event], when='now')
        self.assertIsNone(self.finish(first))
        self.assertEqual([r['thread_id'] for r in self.rows()], ['t'])

    def test_a_read_only_mailbox_and_the_flag_off_ask_nothing(self):
        self.store.config['archive_on_done'] = False
        self.assertIsNone(self.finish(self.todo(self.letter('t'))))
        self.store.config['archive_on_done'] = True
        self.run_sql("UPDATE archive_prefs SET value='[]' WHERE key='accounts'")
        self.assertIsNone(self.finish(self.todo(self.letter('u'))))
        self.assertEqual((self.rows(), self.box.writes), ([], []))


class Outlook(test_ms_graph.Base):
    """archive and restore on an Outlook conversation, through Graph's own calls."""

    def setUp(self):
        super().setUp()
        self.fake.folders['archive'] = 'f-archive'
        self.fake.granted |= {'Mail.ReadWrite'}
        for mid, folder, day in (('in1', test_ms_graph.INBOX, 1), ('mine', test_ms_graph.SENT, 2), ('in2', test_ms_graph.INBOX, 3), ('old', 'f-other', 1)):
            self.fake.add(mid, folder, f'2026-10-0{day}T08:00:00Z', f'2026-10-0{day}T08:00:00Z', conversation='conv-9')
        mover = next_actions.ThreadSnooze(self.config, reading.credential, None)
        self.mailbox = mail_archive.box(mover, 'acme-outlook')

    def where(self):
        return {m: self.fake.messages[m]['parentFolderId'] for m in ('in1', 'mine', 'in2', 'old')}

    def test_moves_the_inbox_messages_to_archive_and_back(self):
        # Graph takes a well-known folder's name as the destination; the stand-in keeps what it was given
        before, kept = self.where(), []
        self.assertTrue(self.mailbox.allowed())
        said = mail_archive.archive(self.mailbox, 'conv-9', lambda messages: None, lambda marks: kept.extend(marks) or True)
        self.assertEqual((said, sorted(kept)), ('archived', ['in1', 'in2']))
        self.assertEqual({k: v.removeprefix('f-') for k, v in self.where().items()},
                         {'in1': 'archive', 'in2': 'archive', 'mine': before['mine'].removeprefix('f-'), 'old': 'other'})
        for m in ('in1', 'in2'):
            self.fake.messages[m]['parentFolderId'] = 'f-archive'
        self.assertEqual(mail_archive.archive(self.mailbox, 'conv-9', lambda _: None, self.fail), 'not_in_inbox')
        self.fake.messages['in2']['parentFolderId'] = 'f-trash'  # deleted by the owner since: it stays there
        mail_archive.restore(self.mailbox, 'conv-9', set(kept))
        self.assertIn(self.fake.messages['in1']['parentFolderId'], ('inbox', test_ms_graph.INBOX))
        self.assertEqual(self.fake.messages['in2']['parentFolderId'], 'f-trash')

    def test_a_reason_or_no_leave_moves_nothing(self):
        before = self.where()
        self.assertEqual(mail_archive.archive(self.mailbox, 'conv-9', lambda _: 'todo', self.fail), 'todo')
        self.assertEqual(mail_archive.archive(self.mailbox, 'conv-9', lambda _: None, lambda ids: False), 'stopped')
        self.assertEqual(self.where(), before)


if __name__ == '__main__':
    unittest.main()
