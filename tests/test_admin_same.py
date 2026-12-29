"""One order, one row, whoever mails (machine/admin/same.py): what ties two senders' rows, what never does, the question, and the
owner's word on it. Made-up mail and a stand-in model: no model call, no send."""
import json
import unittest

from machine.admin import papers, same
from tests import test_admin, test_admin_page

MARKET, SELLER = 'Marktplein <bestelling@marktplein.example>', 'Van Dam <info@vandam.example>'


class Same(unittest.TestCase):
    setUp, small, mail, step, ask, names = (getattr(test_admin_page.Page, k) for k in ('setUp', 'small', 'mail', 'step', 'ask', 'names'))
    verdict = None

    def model(self, prompt, *_):
        if '<<<PAIR' not in prompt:
            return test_admin.Admin.model(self, prompt)
        self.asked.append(prompt)
        n = prompt.count('<<<PAIR')
        return json.dumps({str(i + 1): {'is': self.verdict, 'marketplace': None} for i in range(n)})

    def read(self, rounds=10):
        for _ in range(rounds):
            self.step()

    def rows(self):
        return self.ask()['all']['rows']

    def bills(self):
        return self.ask('search', text='Van Dam')['rows']  # search finds them all, under Bills or under All

    def order(self, sender=MARKET, number='7741902386', name='Verla shampoo 6 x 250 ml', total='31.90', text='', on='2026-06-03', **more):
        shop = sender.split(' <')[0]
        return self.mail(f'Bestelling {number}', f'{shop}\n{number}\n{name} € {total.replace(".", ",")}\n{text}', {'role': 'order', 'supplier': shop, 'order': number, 'date': None, 'total': total, 'currency': 'EUR',
                         'items': [{'name': name, 'is': 'shampoo'}], **more}, sender=sender, on=on)

    def pairs(self):
        return [p for p in self.asked if '<<<PAIR' in p]

    def test_the_marketplaces_number_in_the_sellers_mail(self):
        self.order(text='Verkocht door Van Dam. 30 dagen', return_days=30, return_from='order')
        self.order(SELLER, 'DVD-88121', 'Verla sensitive shampoo 250ml 6-pack', text='Marktplein-bestelnummer 7741902386. 14 dagen', return_days=14, return_from='order')
        self.read()
        (row,) = self.rows()
        self.assertEqual((row['supplier'], row['senders'], row['number'], row['numbers']), ('Marktplein · Van Dam', ['Marktplein', 'Van Dam'], '7741902386', ['DVD-88121']))
        self.assertEqual((row['total'], row['return']['return_days'], len(row['papers'])), ('31.90', 30, 2), 'the marketplace\'s own term')
        self.assertEqual(self.pairs(), [])
        self.assertEqual(len(self.ask('search', text='DVD-88121')['rows']), 1)

    def test_two_orders_of_the_same_thing_stay_two(self):
        self.order(text='Verkocht door Van Dam')
        self.order(number='7741902399', text='Verkocht door Van Dam')
        self.order(SELLER, 'DVD-1', text='Marktplein 7741902386')
        self.order(SELLER, 'DVD-2', text='Marktplein 7741902399')
        self.read()
        self.assertEqual(sorted(sorted([r['number'], *r['numbers']]) for r in self.rows()), [['7741902386', 'DVD-1'], ['7741902399', 'DVD-2']])
        self.assertEqual(self.pairs(), [])

    def test_a_like_order_at_another_shop_is_asked_about_and_stays_two(self):
        self.verdict = 'two'
        self.order(text='Verkocht door Marktplein')
        self.order(SELLER, 'DVD-1')
        self.read()
        self.assertEqual((len(self.rows()), len(self.pairs())), (2, 1))
        self.read()
        self.assertEqual(len(self.pairs()), 1, 'once')

    def test_two_shops_that_do_not_name_each_other_need_the_word_twice(self):
        self.verdict = 'same'
        self.order()
        self.order(SELLER, 'DVD-1')
        self.read(14)
        self.assertEqual((len(self.rows()), len(self.pairs())), (1, 2))

    def test_another_amount_is_no_question(self):
        self.verdict = 'same'
        self.order(text='Verkocht door Van Dam')
        self.order(SELLER, 'DVD-1', total='35.00')
        self.read()
        self.assertEqual((len(self.rows()), self.pairs()), (2, []))

    def unsure(self):
        self.verdict = 'unsure'
        self.order()
        self.order(SELLER, 'DVD-1')
        self.read()
        one, two = self.rows()
        self.assertEqual((one['same']['id'], two['same']['id']), (two['id'], one['id']))
        return one, two

    def test_unsure_is_the_owners_to_say_yes(self):
        one, two = self.unsure()
        got = self.ask('same', id=one['id'], **{'with': two['id'], 'yes': True})
        (row,) = self.rows()
        self.assertNotIn('same', row)
        self.ask('undo', undo=got['undo'])
        self.assertEqual(len(self.rows()), 2)

    def test_and_no(self):
        one, two = self.unsure()
        got = self.ask('same', id=one['id'], **{'with': two['id'], 'yes': False})
        self.assertFalse(any('same' in r for r in self.rows()))
        self.read()
        self.assertEqual(len(self.rows()), 2)
        self.ask('undo', undo=got['undo'])
        self.assertTrue(all('same' in r for r in self.rows()))

    def test_the_owner_separates_and_it_stays_so(self):
        self.order(text='Verkocht door Van Dam')
        event = self.order(SELLER, 'DVD-88121', text='Marktplein 7741902386')
        self.read()
        self.ask('apart', id=self.rows()[0]['id'], event=event)
        self.read()
        self.assertEqual(len(self.rows()), 2)

    def test_the_rows_there_before_this_came_too(self):
        self.order(text='Verkocht door Van Dam')
        self.order(SELLER, 'DVD-88121', text='Marktplein 7741902386')
        self.app.admin_same = lambda: False
        self.read()
        self.assertEqual(len(self.rows()), 2)
        with self.store.connect() as db:
            db.execute("DELETE FROM admin_state WHERE name GLOB 'same*'")
        del self.app.admin_same
        self.read(2)
        self.assertEqual(len(self.rows()), 1)

    def test_payment_and_parcel_go_with_the_order(self):
        self.order(SELLER, 'DVD-9')
        self.mail('Betaling', 'Je hebt € 31,90 betaald aan Van Dam Retail BV', {'role': 'receipt', 'supplier': 'Van Dam Retail BV', 'total': '31.90', 'currency': 'EUR'}, sender='PayPal <service@paypal.com>', on='2026-06-03')
        self.mail('Je pakket', 'Een pakket van Van Dam: 3SKHNO123456789', {'role': 'parcel', 'parcels': [{'number': '3SKHNO123456789', 'state': 'out'}]}, sender='PostNL <noreply@postnl.nl>', on='2026-06-14')
        self.read()
        (row,) = self.rows()
        self.assertEqual((len(row['papers']), row['supplier'], row['parcels'][0]['state'], bool(row['paid'])), (3, 'Van Dam', 'out', True))
        self.assertEqual(len(self.ask()['way']['rows']), 1)

    def paid(self, total='31.90', currency='EUR', on='2026-06-03', text='Je hebt € 31,90 betaald aan Van Dam'):
        return self.mail('Betaling ' + on, text, {'role': 'receipt', 'supplier': 'Van Dam', 'total': total, 'currency': currency}, sender='PayPal <service@paypal.com>', on=on)

    def bill(self, on='2026-06-03'):
        return self.mail('Je bon ' + on, 'Van Dam. Betaald € 31,90', {'role': 'receipt', 'supplier': 'Van Dam', 'total': '31.90', 'currency': 'EUR'}, sender=SELLER, on=on)

    def test_the_shops_receipt_and_the_payment_services_are_one_purchase(self):
        self.bill()
        self.paid()
        self.read()
        self.assertEqual([len(r['papers']) for r in self.bills()], [2])
        self.assertEqual(self.rows(), [], 'nothing named: a bill, not among the purchases')

    def test_two_equal_purchases_never_become_one(self):
        for on in ('2026-06-03', '2026-06-04'):
            self.bill(on)
            self.paid(on=on)
        self.read()
        with self.store.connect() as db:
            shop = {r[0] for r in db.execute("SELECT id FROM events WHERE title LIKE 'Je bon%'")}
        self.assertTrue(all(len(shop & {p['event'] for p in r['papers']}) < 2 for r in self.bills()), self.bills())
        self.assertGreater(len(self.bills()), 1)

    def test_a_dollar_sign_and_its_code_are_one_amount(self):
        self.mail('Order DVD-9', 'Van Dam DVD-9 shampoo $24.00', {'role': 'order', 'supplier': 'Van Dam', 'order': 'DVD-9', 'total': '24.00', 'currency': '$', 'items': [{'name': 'Verla shampoo', 'is': 'shampoo'}]}, sender=SELLER, on='2026-06-03')
        self.paid('24.00', 'USD', text='You paid USD 24.00 to Van Dam')
        self.read()
        self.assertEqual([(r['total'], r['currency'], len(r['papers'])) for r in self.rows()], [('24.00', 'USD', 2)])

    def test_the_invoice_of_a_part_is_not_what_the_order_cost(self):
        self.mail('Bestelling DVD-9', 'Van Dam DVD-9 shampoo en zeep', {'role': 'order', 'supplier': 'Van Dam', 'order': 'DVD-9', 'items': [{'name': 'Shampoo'}, {'name': 'Zeep'}]}, sender=SELLER, on='2026-06-03')
        for number, total in (('2026-88121', '10.00'), ('2026-88122', '21.00')):
            self.mail('Factuur ' + number, f'Van Dam DVD-9 factuur {number} € {total}', {'role': 'invoice', 'supplier': 'Van Dam', 'order': 'DVD-9', 'invoice': number, 'total': total, 'currency': 'EUR'}, sender=SELLER, on='2026-06-05')
        self.read()
        (row,) = self.rows()
        self.assertEqual((row.get('total'), len(row['papers'])), (None, 3))

    def parcels(self, *said):
        self.order(SELLER, 'DVD-9')
        for n, (number, state) in enumerate(said):
            self.mail(f'Pakket {n}', f'Van Dam DVD-9 {number}', {'role': 'parcel', 'supplier': 'Van Dam', 'order': 'DVD-9', 'parcels': [{'number': number or None, 'state': state}]}, sender=SELLER, on=f'2026-06-0{4 + n}')
        self.read()
        (row,) = self.rows()
        return [(i.get('number'), i['state']) for i in row['parcels']]

    def test_a_message_without_a_number_makes_no_third_parcel(self):
        one, two = '3SKHNO123456789', '3SKHNO987654321'
        self.assertEqual(self.parcels((one, 'shipped'), (two, 'shipped'), ('', 'out')), [(one, 'shipped'), (two, 'shipped')])

    def test_and_is_of_the_one_still_on_its_way(self):
        one, two = '3SKHNO123456789', '3SKHNO987654321'
        self.assertEqual(self.parcels((one, 'delivered'), (two, 'shipped'), ('', 'delivered')), [(one, 'delivered'), (two, 'delivered')])

    def test_a_later_mail_never_takes_a_state_back(self):
        self.order(text='Verkocht door Van Dam')
        self.mail('Komt vandaag', 'Verla shampoo 6 x 250 ml, bestelling 7741902386, wordt vandaag bezorgd', {'role': 'parcel', 'supplier': 'Marktplein', 'order': '7741902386', 'parcels': [{'state': 'out'}]}, sender=MARKET, on='2026-06-04')
        self.mail('Verzonden', 'Marktplein 7741902386 is verzonden', {'role': 'parcel', 'supplier': 'Van Dam', 'order': '7741902386', 'parcels': [{'state': 'shipped'}]}, sender=SELLER, on='2026-06-04')
        self.read()
        (row,) = self.rows()
        self.assertEqual([p['state'] for p in row['parcels']], ['out'])

    def test_no_words_in_the_state_and_gone_with_the_mail(self):
        self.order(text='Verkocht door Van Dam')
        event = self.order(SELLER, 'DVD-88121', text='Marktplein 7741902386')
        self.read()
        with self.store.connect() as db:
            held = {n: v for n, v in db.execute("SELECT name,value FROM admin_state WHERE name GLOB 'same:*'")}
            self.assertTrue(held and all(n.replace(':', '')[4:].isdigit() and v.split()[0] == 'yes' for n, v in held.items()), held)
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (event,))
            same.sweep(db)
            self.assertEqual(same.known(db), {})
        self.read(2)
        self.assertEqual([r['supplier'] for r in self.rows()], ['Marktplein'])


class Came(unittest.TestCase):
    """What came, or was sent again, by messages that say little (made-up shops and parcel companies)."""
    setUp, small, mail, step, ask = (getattr(test_admin_page.Page, k) for k in ('setUp', 'small', 'mail', 'step', 'ask'))
    model = test_admin.Admin.model

    def told(self, title, on, sender, **said):
        said = {'role': 'parcel', **said}
        return self.mail(title, f'{title} {json.dumps(said)}', said, sender=sender, on=on)

    def bought(self, number='LS-10001', shop='Lampa', thing='Desk lamp oak', carrier=None):
        at = f'{shop} <orders@{shop.lower()}.example>'
        self.told(f'Order {number}', '2026-06-10', at, role='order', supplier=shop, order=number, items=[{'name': thing}], total='40.00', currency='EUR')
        self.told(f'Shipped {number}', '2026-06-11', at, supplier=shop, order=number, carrier=carrier, parcels=[{'state': 'shipped', 'expected': '2026-06-13'}])

    def delivered(self, company='Kirjepost', on='2026-06-13', number='KP7712345678'):
        self.told(f'Delivered {number}', on, f'{company} <info@{company.lower()}.example>', carrier=company, parcels=[{'state': 'delivered', 'number': number}])

    def rows(self):
        for _ in range(4):
            self.step()
        return {r['number']: [(i.get('number'), i.get('state')) for i in r.get('parcels', ())] for r in self.ask()['all']['rows']}

    def test_the_parcel_company_says_it_came_by_its_number(self):
        self.bought(number='LS-10001', carrier='Kirjepost')
        self.told('Tracking LS-10001', '2026-06-12', 'Lampa <orders@lampa.example>', supplier='Lampa', order='LS-10001', parcels=[{'state': 'shipped', 'number': 'KP7712345678'}])
        self.delivered()
        self.assertEqual(self.rows()['LS-10001'], [('KP7712345678', 'delivered')])

    def test_and_without_a_number_when_only_one_waits_for_that_company(self):
        self.bought(carrier='Kirjepost')
        self.delivered()
        self.assertIn('delivered', [s for _, s in self.rows()['LS-10001']])

    def test_not_when_two_wait_for_it(self):
        self.bought(carrier='Kirjepost'), self.bought('NX-20002', 'Nordlys', 'Wool coat', carrier='Kirjepost')
        self.delivered()
        self.assertNotIn('delivered', [s for r in self.rows().values() for _, s in r])

    def test_not_from_another_company_nor_long_after(self):
        self.bought(carrier='Kirjepost')
        self.delivered('Fastbud')
        self.delivered(on='2026-06-19', number='KP9912345678')
        self.assertNotIn('delivered', [s for r in self.rows().values() for _, s in r])

    CABLE = [{'name': 'USB C cable braided 2 m 100 W'}]

    def market(self, title, on, **said):
        return self.told(title, on, 'Farmarket <transaction@notice.farmarket.example>', supplier='Farmarket', items=self.CABLE, **said)

    def test_one_thing_that_went_wrong_and_was_sent_again_is_one_row(self):
        self.market('Problem', '2026-06-13', order='8100110011', parcels=[{'state': 'problem', 'number': 'LP00100200CN'}])
        self.market('Sent again', '2026-06-17', parcels=[{'state': 'shipped', 'number': 'LP00900800CN'}])
        self.assertEqual(self.rows(), {'8100110011': [('LP00100200CN', 'problem'), ('LP00900800CN', 'shipped')]})

    def test_the_same_thing_in_two_orders_is_two_rows(self):
        self.market('Shipped', '2026-06-13', order='8100110011', parcels=[{'state': 'shipped', 'number': 'LP00100200CN'}])
        self.market('Problem', '2026-06-17', order='8100220022', parcels=[{'state': 'problem', 'number': 'LP00900800CN'}])
        self.assertEqual(len(self.rows()), 2)

if __name__ == '__main__':
    unittest.main()
