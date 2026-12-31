"""Other people's papers stay out of Admin (machine/admin/whose.py): an accountant's clients and a company's own sales. Made-up companies."""
import unittest

from tests import test_admin

CLIENTS = ('Harbor Bakery Ltd', 'Delta Garage Ltd', 'Mira Salon Ltd', 'Smith Gardens Ltd', 'East Cafe Ltd')


class Whose(unittest.TestCase):
    small, model, mail, step, read, state, buys, setUp = (getattr(test_admin.Admin, k) for k in ('small', 'model', 'mail', 'step', 'read', 'state', 'buys', 'setUp'))

    def bill(self, billed, supplier, n):
        return self.mail(f'Invoice {n} from {supplier}', f'{supplier}\nInvoice {n}\nTo: {billed}\nTotal €{n}.00', {'role': 'invoice', 'supplier': supplier, 'invoice': str(n), 'date': '2026-06-02', 'total': f'{n}.00', 'currency': 'EUR',
                         'billed': billed, 'company': True}, sender=f'{supplier} <billing@{supplier.split()[0].lower()}.example>', account='work')

    def suppliers(self):
        return sorted({b['supplier'] for b in self.buys()})

    def test_clients_bills_stay_out_and_the_owners_come_back(self):
        for n, client in enumerate(CLIENTS[:4]):
            self.bill(client, 'Volt Energy', 100 + n)
            self.bill(client, 'Paper Mill', 200 + n)
        self.read()
        self.assertEqual(self.suppliers(), ['Paper Mill', 'Volt Energy'], 'a few unknown companies can all be the owner\'s')
        self.bill(CLIENTS[4], 'Volt Energy', 104)
        self.bill(CLIENTS[4], 'Paper Mill', 204)
        for n in range(6):  # the legal name behind the owner's own
            self.bill('Bright Holding Ltd', f'Tool{n} Software', 300 + n)
        self.read()
        self.assertEqual(self.suppliers(), [f'Tool{n} Software' for n in range(6)])

    def test_a_sale_of_the_owners_company_is_no_purchase(self):
        firm = self.app.admin_firms()[0]
        self.mail('Order 77 received', 'Order 77 of Pat Buyer\nTotal €40.00', {'role': 'order', 'supplier': firm['name'], 'order': '77', 'date': '2026-06-02', 'total': '40.00', 'currency': 'EUR'}, account='work')
        self.mail('Your order 78', 'Order 78\nTotal €41.00', {'role': 'order', 'supplier': 'Brightshop', 'order': '78', 'date': '2026-06-02', 'total': '41.00', 'currency': 'EUR'}, account='work')
        self.read()
        self.assertEqual(self.suppliers(), ['Brightshop'])


if __name__ == '__main__':
    unittest.main()
