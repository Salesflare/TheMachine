"""A bill with another bank account than its sender gave before says so on the to-do and its payment step
(machine/search/new_account.py): only then, never with the number, and it holds nothing back. Published example IBANs."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import machine.main as machine_main
from machine.search import new_account

OLD, NEW, THIRD = 'BE68 5390 0754 7034', 'GB82 WEST 1234 5698 7654 32', 'DE89 3704 0044 0532 0130 00'
SAID = 'is not the one'


def mail(source_id, at, account, sender='Harbor Tents <billing@harbor.example>', **meta):
    return {'account_id': 'g', 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': f'2026-{at}T09:00:00+00:00', 'title': f'Invoice {source_id}',
            'body': f'Your invoice is ready.\nPlease pay 200 euro to {account}.\nThank you.' if account else 'Your invoice is ready.',
            'metadata': {'from': sender, 'to': 'robin@larkspur.example', 'thread_id': source_id, **meta}, 'deleted': False}


class NewAccount(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': [{'id': 'g', 'service': 'gmail', 'email': 'robin@larkspur.example'}], 'prepare_ahead': False}
        self.store.accounts, self.store.config = self.app.config['accounts'], self.app.config

    def line(self, *messages, bills=None, together=False):
        """The line for the last of these messages. bills: the ones whose to-do is a bill (all). together: one to-do for them all."""
        self.store.commit_page('g', {}, list(messages))
        with self.store.connect() as db:
            ids = {m['source_id']: db.execute('SELECT id FROM events WHERE source_id=?', (m['source_id'],)).fetchone()[0] for m in messages}
            todos = {'all': list(ids.values())} if together else {source: [i] for source, i in ids.items()}
            for source, its in todos.items():
                sid = f'todo-{source}'
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at,status) VALUES(?,?,'Pay it','200 euro',?,'[]','2026-10-01','pending')", (sid, sid, json.dumps(its)))
                if bills is None or source in bills:
                    self.store.set_bill(db, sid, '{"payee":"Harbor Tents"}')
        with self.store.connect() as db:
            return new_account.line(db, sid, {'robin@larkspur.example'})

    def test_another_account_than_before_is_said_without_the_number(self):
        for sender in ('Harbor Tents <billing@harbor.example>', 'Pia Lund <pia@mail.harbor.example>'):
            with self.subTest(sender):
                self.setUp()
                said = self.line(mail('one', '09-01', OLD), mail('two', '10-01', NEW, sender))
                self.assertIn(SAID, said)
                self.assertNotIn('1234', said)

    def test_what_says_nothing(self):
        free = 'Pia Lund <pia.lund@gmail.com>'
        for name, messages in (
                ('no earlier account', (mail('one', '09-01', ''), mail('two', '10-01', NEW))),
                ('the same one', (mail('one', '09-01', OLD), mail('two', '10-01', OLD.replace(' ', '')))),
                ('someone else gave another', (mail('one', '09-01', OLD, 'Kim <kim@elsewhere.example>'), mail('two', '10-01', NEW))),
                ('another person at the same mail provider', (mail('one', '09-01', OLD, 'Tom <tom@gmail.com>'), mail('two', '10-01', NEW, free))),
                ('the owner wrote it', (mail('one', '09-01', OLD), mail('two', '10-01', NEW, 'Robin <robin@larkspur.example>', labels=['SENT']))),
                ('a later bill, not an earlier one', (mail('later', '11-01', OLD), mail('two', '10-01', NEW))),
                ('a sender with many accounts', (mail('one', '08-01', OLD), mail('b', '08-02', THIRD), mail('c', '08-03', 'NL91 ABNA 0417 1643 00'), mail('two', '10-01', NEW))),
                ('two of their own, in turn', (mail('one', '08-01', OLD), mail('b', '09-01', THIRD), mail('c', '09-15', OLD), mail('two', '10-01', THIRD))),
                ('the one before is the owner\'s own, as they wrote it', (mail('mine', '07-01', OLD, 'Robin <robin@larkspur.example>', labels=['SENT']),
                                                                         mail('one', '09-01', OLD), mail('two', '10-01', NEW))),
                ('and so is the one on this', (mail('mine', '07-01', NEW, 'Robin <robin@larkspur.example>', labels=['SENT']),
                                               mail('one', '09-01', OLD), mail('two', '10-01', NEW))),
                ('the one before, others gave too', (mail('bank', '07-01', OLD, 'Bank <info@bank.example>'), mail('one', '09-01', OLD), mail('two', '10-01', NEW))),
                ('no number that checks out', (mail('one', '09-01', OLD), mail('two', '10-01', 'BE68 5390 0754 7035')))):
            with self.subTest(name):
                self.setUp()
                self.assertEqual(self.line(*messages), '')

    def test_a_debit_notice_counts_on_neither_side(self):
        """It names the owner's own account. The review never marks it as a bill to pay by hand."""
        self.assertEqual(self.line(mail('one', '09-01', OLD), mail('debit', '10-01', NEW), bills=('one',)), '')
        self.setUp()
        self.assertEqual(self.line(mail('debit', '09-01', OLD), mail('two', '10-01', NEW), bills=('two',)), '')

    def test_a_change_of_account_on_the_same_to_do_is_said_and_a_dismissed_one_is_no_example(self):
        self.assertIn(SAID, self.line(mail('one', '09-01', OLD), mail('two', '10-01', NEW), together=True))
        self.setUp()
        self.line(mail('fraud', '09-01', NEW))
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='rejected'")
        self.assertEqual(self.line(mail('two', '10-01', OLD)), '')

    def test_it_reads_the_bills_by_their_index_never_the_mailbox(self):
        with self.store.connect() as db:
            plan = ' '.join(r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + new_account.BILLS, ('2024', '2026', 'x', 5)))
            named = ' '.join(r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + new_account.NAMES_IT, ('x', 5, '2026')))
            its = ' '.join(r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + new_account.ITS_MAIL, ('[1]',)))
        self.assertIn('INDEX suggestions_bills', plan)
        for found in (plan, named, its):
            self.assertIn('INTEGER PRIMARY KEY (rowid=?)', found)
            self.assertNotIn('SCAN e ', found + ' ')

    def test_with_the_messages_sealed_too(self):
        self.store.message_protection(True)
        self.assertIn(SAID, self.line(mail('one', '09-01', OLD), mail('two', '10-01', NEW)))
        self.setUp()
        self.store.message_protection(True)
        self.assertEqual(self.line(mail('mine', '07-01', OLD.replace(' ', ''), 'Robin <robin@larkspur.example>', labels=['SENT']),
                                   mail('one', '09-01', OLD), mail('two', '10-01', NEW)), '')

    def test_the_to_do_and_its_payment_step_say_it_and_nothing_is_held(self):
        self.store.commit_page('g', {}, [mail('one', '09-01', OLD), mail('two', '10-01', NEW)])
        bill = {'payee': 'Harbor Tents', 'amount': '200 euro'}
        self.app.action('suggest', {'title': 'Pay Harbor Tents in September', 'body': '200 euro.', 'event_ids': [1], 'bill': bill, 'newer_checked': [1, 2]})
        sid = self.app.action('suggest', {'title': 'Pay Harbor Tents', 'body': '200 euro for the tent.', 'event_ids': [2], 'bill': bill, 'newer_checked': [1, 2]})['id']
        with self.store.connect() as db:
            body = db.execute('SELECT body FROM suggestions WHERE id=?', (sid,)).fetchone()[0]
        self.assertEqual((body.count(SAID), body.endswith('200 euro for the tent.')), (1, True))
        self.store.decide(sid, 'accept', '', 'd1', 'dashboard')
        self.app.action('prepare', {'suggestion_id': sid, 'body': 'Ready to pay 200 euro.', 'checked': True, 'next_actions': [
            {'kind': 'finish', 'label': 'Pay Harbor Tents', 'instructions': 'Approve the transfer.', 'preview': '200 euro to Harbor Tents'}]})
        with self.store.connect() as db:
            row = db.execute('SELECT status,body,next_action FROM suggestions WHERE id=?', (sid,)).fetchone()
        self.assertEqual((row['status'], row['body'].count(SAID)), ('prepared', 1))
        action = json.loads(row['next_action'])
        with mock.patch.object(new_account, 'line', side_effect=ValueError('no such day')):  # the check fails, the save doesn't
            self.app.action('prepare', {'suggestion_id': sid, 'body': 'Still ready.', 'checked': True, 'drop_draft': False})
        step = action['actions'][0] if action.get('kind') == 'menu' else action
        self.assertEqual((step['preview'].count(SAID), step['label']), (1, 'Pay Harbor Tents'))


if __name__ == '__main__':
    unittest.main()
