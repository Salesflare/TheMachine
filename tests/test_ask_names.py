"""A question that names a child, a company or a project (which no one writes as) is answered from the messages that name it, and a
bank account that changed or comes from another address is never passed on (machine/app/search_ask.py,
machine/search/changed_accounts.py). All names, messages and account numbers here are made up."""
import unittest
from unittest import mock

import test_graph as tg
import test_search_ask as ts
from machine.search import ask as search_ask, changed_accounts

work_mail, home_chat = ts.work_mail, ts.home_chat
OLD, NEW = 'BX12 4400 9917 4417', 'BX77 1003 5520 0098'
NOTE = 'may be fraud'


class Names(unittest.TestCase):
    add, graph, about, ask = tg.Graph.add, ts.OwnConnections.graph, ts.OwnConnections.about, ts.SearchAsk.ask

    def setUp(self):
        ts.SearchAsk.setUp(self)
        self.add(work_mail(3, 'Kestrel Primary <office@kestrel.example>', 'Timetable', 'From this week Mila’s group swims on Thursday.'),
                 work_mail(4, 'Kim Vale <kim@initech.example>', 'Oriel', 'Oriel goes live on February 3.'))
        self.graph()

    def test_a_name_no_one_writes_as_is_looked_for_as_a_word(self):
        prompt = self.about('what day does Mila swim?', person='Mila', about='swimming')
        self.assertIn('swims on Thursday', prompt)
        self.assertIn('messages below name Mila', prompt)
        self.assertNotIn('found nothing from or with', prompt)

    def test_a_question_in_another_language_finds_it_by_the_words_of_the_first_turn(self):
        prompt = self.about('welke dag zwemt Mila?', person='Mila', about='zwemmen', words=['swims', 'group'])
        self.assertIn('swims on Thursday', prompt)

    def test_what_only_the_question_as_typed_finds_has_places_of_its_own(self):
        """Nothing the subject found gives way for it, also where only a few messages go in."""
        row = lambda n: {'id': n, 'kind': 'whatsapp.message', 'title': str(n), 'body': f'Message {n}.', 'metadata': {}, 'occurred_at': '2026-11-02T10:00:00Z'}
        found = {'swimming': [row(n) for n in range(16)], 'when does she swim?': [row(n) for n in range(30, 39)]}
        with mock.patch.object(self.app, 'search_ask_rows', side_effect=lambda q, *a, **k: found.get(q, [])):
            rows = self.app.search_ask_typed('when does she swim?', {'about': 'swimming', 'words': ['pool']}, None, found['swimming'])
            self.assertEqual(self.app.search_ask_typed('when does she swim?', {}, None, found['swimming']), found['swimming'])
        self.assertEqual([r['id'] for r in rows], [*range(16), 30, 31, 32, 33])
        self.assertEqual([s['id'] for s in search_ask.sources(rows)], [*range(8), 30, 31, 32, 33])

    def test_a_project_taken_for_what_someone_is_to_them(self):
        prompt = self.about('when does Oriel go live?', person='Oriel', called='relation', about='go live', signs=['oriel'])
        self.assertIn('February 3', prompt)
        self.assertIn('“Oriel” plainly is a company, a project', prompt)

    def test_nothing_about_the_name_is_still_said_simply(self):
        prompt = self.about('what did Zephyr say about the pilot?', person='Zephyr', about='pilot')
        self.assertIn('say only that you found nothing from or with Zephyr', prompt)
        self.assertNotIn('messages below name', prompt)

    def test_someone_known_is_still_read_as_that_person(self):
        prompt = self.about('what about the pilot with Kim Vale?', person='Kim Vale', about='pilot')
        self.assertNotIn('messages below name', prompt)
        self.assertNotIn('plane', prompt)  # another's message that has the word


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

    def test_a_notice_of_a_change_with_nothing_before_it(self):
        """There is no earlier account to compare with, so the turn judges what its sender says of it, in any language."""
        prompt = self.pay(work_mail(2, 'Dario Roe <dario@corbelroofs.example>', 'Roof deposit', f'Ons rekeningnummer is gewijzigd: betaal het voorschot voortaan op {NEW}.'))
        line = next((x for x in prompt.splitlines() if 'nothing here confirms it' in x), '')
        number = prompt[:prompt.index('Ons rekeningnummer')].rsplit('[', 1)[1].split(']')[0]
        self.assertIn(f'in message {number} is the only one known', line)
        self.assertIn('never give that number', line)
        self.assertIn('ordinary invoice, give it like any fact', line)

    def test_with_an_earlier_one_only_the_new_one_is_doubted(self):
        self.assertNotIn('nothing here confirms it', self.pay(self.old(), self.old(2, account=NEW), self.old(1, account=NEW)))
        self.setUp()
        self.assertNotIn('nothing here confirms it', self.about('did kim mail about the pilot?', about='pilot'), 'no account, no line')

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


class Days(unittest.TestCase):
    add, graph, about, ask = tg.Graph.add, ts.OwnConnections.graph, ts.OwnConnections.about, ts.SearchAsk.ask

    def setUp(self):
        ts.SearchAsk.setUp(self)
        self.app.config = {**ts.CONFIG, 'chat_stretches': True}

    def test_what_a_chat_adds_keeps_to_the_days_asked_about(self):
        """The extra search for the words stays within them; what was said right around a hit, past midnight, is marked."""
        said = [ts.home_chat(5, 'Robin Hart', 'The outage ends at 16:00 they say.'), ts.home_chat(5, 'Robin Hart', 'Still dark here, candles it is.'), ts.home_chat(2, 'Robin Hart', 'New outage, it ends Friday.')]
        said[0]['occurred_at'], said[1]['occurred_at'] = '2026-10-11T19:00:00+00:00', '2026-10-12T00:30:00+00:00'
        self.add(*said)
        self.graph()
        prompt = self.about('when did the outage end?', about='outage ends', words=['outage'], **{'from': '2026-10-11', 'to': '2026-10-11'})
        self.assertIn('ends at 16:00', prompt)
        self.assertNotIn('ends Friday', prompt)
        self.assertRegex(prompt, r'beside another time from [^\n]*\n<<<Still dark')
        self.assertNotRegex(prompt, r'another time from [^\n]*\n<<<The outage ends at 16')
        self.assertIn('from outside those days', prompt)


if __name__ == '__main__':
    unittest.main()
