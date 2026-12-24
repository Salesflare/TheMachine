"""A review that fills in `company` with a name that isn't one of the owner's companies, often the sender's. With none or one
set up the to-do or promise is saved as if it was left out; with two or more it is refused with the names there are. Offline."""
import json
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
from machine import todo_areas

HOME = {'id': 'home-mail', 'service': 'gmail', 'transport': 'gog', 'email': 'robin@mail.example', 'boundary': 'personal:me'}
PLAIN = {'id': 'mail', 'service': 'gmail', 'transport': 'gog', 'email': 'robin@acme.example'}  # no company set
ACME = {**PLAIN, 'boundary': 'work:Acme'}
SIDE = {'id': 'side-mail', 'service': 'gmail', 'transport': 'gog', 'email': 'robin@side.example', 'boundary': 'work:Side'}
NONE, ONE, TWO = [HOME, PLAIN], [HOME, ACME], [HOME, ACME, SIDE]
AT = machine_main.now()  # one time for every save: a promise keeps its message's
OWN = {'id', 'dedupe_key', 'created_at', 'updated_at', 'first_at', 'last_at'}


class CompanyName(unittest.TestCase):
    def saved(self, accounts, account, action, **said):
        """(the answer, how the to-do or promise was saved) on a fresh Machine with one mail in this account."""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        app = object.__new__(machine_main.App)
        app.store = store = machine_main.Store(Path(folder.name) / 'e.sqlite')
        app.config = store.config = {'accounts': accounts, 'prepare_ahead': False, 'database': str(Path(folder.name) / 'e.sqlite')}
        store.accounts = accounts
        store.commit_page(account, {}, [{'account_id': account, 'source_id': 'm1', 'kind': 'gmail.message', 'occurred_at': AT, 'title': 'Offer',
                                         'body': 'Can you send the offer?', 'metadata': {'from': 'Ann <ann@vendor.example>', 'thread_id': 't1'}, 'deleted': False}])
        args = {'suggest': {'dedupe_key': 'offer', 'title': 'Send Ann the offer', 'body': 'Ann asked for it.', 'event_ids': [1]},
                'promise': {'direction': 'theirs', 'event_id': 1, 'who': 'Ann', 'what': 'sign the offer'}}[action]
        answer = app.action(action, {**args, **said})
        with store.connect() as db:
            rows = [dict(r) for r in db.execute(f"SELECT * FROM {'suggestions' if action == 'suggest' else 'promises'}")]
            if action == 'suggest':
                store.card_views(db, rows)
        self.assertEqual(len(rows), 1)
        return answer, {k: v for k, v in rows[0].items() if k not in OWN and not k.endswith('_at')}

    def same_as_left_out(self, accounts, account, **said):
        for action in ('suggest', 'promise'):
            with self.subTest(action=action, account=account, **said):
                _, without = self.saved(accounts, account, action, **said)
                answer, row = self.saved(accounts, account, action, company='Vendor', **said)
                self.assertEqual(row, without)  # its accounts, area and Work or Personal, which sharing follows, and everything else
                self.assertIn('Ignored', answer['company'])
                self.assertIn('no need to save it again', answer['company'])
                yield action, row, answer

    def test_no_company_set(self):
        for _, _, answer in self.same_as_left_out(NONE, 'mail'):
            self.assertIn('none set up', answer['company'])

    def test_one_company_set(self):
        for action, row, answer in self.same_as_left_out(ONE, 'mail'):
            self.assertIn('work:Acme', answer['company'])
            if action == 'suggest':
                self.assertEqual((json.loads(row['account_ids']), row['scope']), (['mail'], 'work'))

    def test_nothing_personal_lands_in_a_company(self):
        for accounts in (NONE, ONE):
            for account, said in (('home-mail', {}), ('mail', {'personal': True}), ('home-mail', {'personal': True})):
                for action, row, _ in self.same_as_left_out(accounts, account, **said):
                    if action == 'suggest':
                        self.assertEqual(todo_areas.current(row['account_ids'], accounts), 'personal')
                        self.assertEqual(row['scope'], 'personal')
                    self.assertNotIn('work:', str(row['area']))

    def test_two_companies_set(self):
        for action in ('suggest', 'promise'):
            with self.assertRaises(ValueError) as refused:
                self.saved(TWO, 'mail', action, company='Vendor')
            self.assertEqual(str(refused.exception), "company: leave it out; this is only for the owner's own companies: work:Acme, work:Side")

    def test_one_of_the_owners_goes_there_as_before(self):
        for accounts, company, ids in ((ONE, 'work:Acme', ['mail']), (TWO, 'work:Side', ['side-mail'])):
            answer, row = self.saved(accounts, 'mail', 'suggest', company=company)
            self.assertEqual((json.loads(row['account_ids']), row['area']), (ids, company))
            self.assertNotIn('company', answer)
            answer, row = self.saved(accounts, 'mail', 'promise', company=company)
            self.assertEqual(row['area'], company)
            self.assertNotIn('company', answer)


if __name__ == '__main__':
    unittest.main()
