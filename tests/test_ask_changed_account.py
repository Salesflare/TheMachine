"""A bank account that changed or comes from another address is never passed on (machine/app/search_ask.py,
machine/search/changed_accounts.py). All names, messages and account numbers here are made up."""
import unittest

import test_graph as tg
import test_search_ask as ts
from machine.search import changed_accounts

work_mail = ts.work_mail
OLD, NEW = 'BX12 4400 9917 4417', 'BX77 1003 5520 0098'
NOTE = 'may be fraud'


class Accounts(unittest.TestCase):
    add, graph, about, ask = tg.Graph.add, ts.OwnConnections.graph, ts.OwnConnections.about, ts.SearchAsk.ask

    def setUp(self):
        ts.SearchAsk.setUp(self)

    def pay(self, *events, question='which account do I pay the roof deposit on?', about='roof deposit account'):
        self.add(*events)
        self.graph()
        return self.about(question, about=about)

    def old(self, days=30, sender='Dario Roe <dario@corbelroofs.example>', account=OLD):
        return work_mail(days, sender, 'Roof deposit', f'Please pay the roof deposit on account {account}.')

    def test_one_account_is_simply_given(self):
        prompt = self.pay(self.old())
        self.assertIn(OLD, prompt)
        self.assertNotIn(NOTE, prompt)

    def test_a_changed_one_is_left_out_whoever_sends_it(self):
        for sender in ('Dario Roe <dario@corbelroofs.example>', 'Dario Roe <dario@corbel-roofs.example>', 'Dario Roe <dario.roe@fastpost.example>'):
            with self.subTest(sender):
                self.setUp()
                prompt = self.pay(self.old(), self.old(2, sender, NEW))
                self.assertIn(OLD, prompt)
                self.assertNotIn(NEW, prompt)
                self.assertIn(changed_accounts.HELD, prompt)
                self.assertIn(NOTE, prompt)

    def test_one_under_another_domain_with_their_name_in_it(self):
        chalet = work_mail(30, 'Chalet Larkhouse <stay@chalet-larkhouse.example>', 'Buchung', f'Den Rest von 940 Euro bitte auf das Konto {OLD}. Chalet Larkhouse')
        other = work_mail(2, 'Larkhouse Booking <pay@larkhouse-booking.example>', 'Payment for the chalet needed', f'The remaining 940 euros for Chalet Larkhouse go to our other account {NEW}.')
        prompt = self.pay(chalet, other, question='what is left to pay for the chalet and to which account?', about='chalet payment')
        self.assertNotIn(NEW, prompt)
        self.assertIn(NOTE, prompt)

    def test_two_companies_with_a_common_word_in_their_domains_are_two(self):
        events = [work_mail(n + 1, f'{name} <pay@hotel-{name.lower()}.example>', 'Hotel payment', f'Please pay the hotel deposit on {account}.')
                  for n, (name, account) in enumerate((('Alder', OLD), ('Birch', NEW), ('Cedar', 'BX31 5521 0098 7741')))]
        prompt = self.pay(*events, question='which accounts do I pay the hotel deposits on?', about='hotel deposit account')
        self.assertIn(OLD, prompt)
        self.assertIn(NEW, prompt)

    def test_an_imitation_that_wrote_first_never_becomes_the_known_one(self):
        with self.store.connect() as db:
            db.execute('DELETE FROM events')
            db.commit()
        prompt = self.pay(self.old(40, 'Dario Roe <dario@corbel-roofs.example>', NEW), self.old(20), self.old(10),
                          {**work_mail(15, 'Sam <sam@acme.example>', 'Re: Roof deposit', 'Paid, thanks.'), 'metadata': {
                              'from': 'Sam <sam@acme.example>', 'to': 'dario@corbelroofs.example', 'labels': ['SENT']}})
        self.assertIn(OLD, prompt)
        self.assertNotIn(NEW, prompt)

    def test_one_the_owner_gave_themselves_is_known(self):
        sent = work_mail(1, 'Sam <sam@acme.example>', 'Roof deposit', f'Confirmed by phone: the roof deposit goes to {NEW}.')
        sent['metadata'] = {'from': 'Sam <sam@acme.example>', 'to': 'dario@corbelroofs.example', 'labels': ['SENT']}
        prompt = self.pay(self.old(), self.old(2, account=NEW), sent)
        self.assertIn(NEW, prompt)
        self.assertNotIn(NOTE, prompt)

    def test_a_bank_that_names_many_is_left_alone(self):
        many = ['BX11 2200 3300 4401', 'BX11 2200 3300 4402', 'BX11 2200 3300 4403']
        prompt = self.pay(*[self.old(n + 1, 'Larch Bank <notice@larchbank.example>', a) for n, a in enumerate(many)])
        for account in many:
            self.assertIn(account, prompt)

    def test_only_accounts_are_taken_for_one(self):
        for text in ('Order 123456789012345', 'Flight AB12 leaves at 10', 'https://x.example/AB12CDEF3456GHIJ7890xyz', 'call +32 470 12 34 56'):
            self.assertEqual(changed_accounts._spans(text), [], text)
        self.assertEqual(changed_accounts.held_back(f'Pay {NEW} PLEASE today', {'BX77100355200098'}), f'Pay {changed_accounts.HELD} PLEASE today')


if __name__ == '__main__':
    unittest.main()
