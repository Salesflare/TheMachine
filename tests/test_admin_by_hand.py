"""A purchase the owner adds by hand, and facts they put right (machine/admin/by_hand.py). Made-up; no model call, no send."""
import base64
import json
import time
import unittest

from machine import chat_files
from machine.admin import by_hand, own, papers, rows
from tests import test_admin, test_admin_page

DRAFT = 'b' * 16
FORM = {'name': 'Tent', 'supplier': 'Kampeerhuis', 'total': '1.249,50', 'currency': 'EUR', 'day': '2024-05-04', 'side': 'personal'}


class ByHand(unittest.TestCase):
    setUp, small, model, mail, step, read, order, way, ask, at, names = (getattr(test_admin_page.Page, k) for k in
                                                                         ('setUp', 'small', 'model', 'mail', 'step', 'read', 'order', 'way', 'ask', 'at', 'names'))

    def rows(self):
        return self.ask()['all']['rows']

    def upload(self):
        with self.store.connect() as db:
            return chat_files.save(db, self.app.config, 'new:' + DRAFT, 'Bon.pdf', base64.b64encode(b'%PDF-1.4 a receipt').decode(), test_admin.NOW)['id']

    def test_typed_found_and_taken_out_again(self):
        got = self.ask('new', **FORM)
        (row,) = self.rows()
        self.assertEqual((row['items'][0]['name'], row['supplier'], row['total'], row['bought_on'], row['paid']['on'], row['side']), ('Tent', 'Kampeerhuis', '1249.50', '2024-05-04', '2024-05-04', 'personal'))
        self.assertLess(row['papers'][0]['event'], 0)
        self.assertEqual(len(self.ask('search', text='tent')['rows']), 1)
        self.assertEqual(self.ask('files', id=row['id'])['files'], {})
        self.assertTrue(self.ask('undo', undo=got['undo'])['done'])
        self.assertEqual(self.rows(), [])
        self.ask('new', **FORM)
        self.assertLess(self.rows()[0]['papers'][0]['event'], row['papers'][0]['event'], 'an id is never used twice')

    def test_work_is_work(self):
        self.ask('new', **{**FORM, 'side': 'work'})
        self.assertEqual(self.rows()[0]['side'], 'work')

    def test_a_receipt_fills_the_form_with_what_it_says_only(self):
        file = self.upload()
        self.app.admin_words = lambda name, data: 'Kampeerhuis\nTent Fjell 2   249,00\nTotaal € 249,00\n4 mei 2024\n2 jaar garantie'
        self.app.admin_model = lambda prompt: json.dumps({'1': [{'role': 'receipt', 'about': 'purchase', 'supplier': 'Kampeerhuis', 'total': '249.00', 'currency': 'EUR', 'date': '2024-05-04', 'order': 'ZZ-999',
                                                                'items': [{'name': 'Tent Fjell 2'}], 'warranty_months': 24, 'warranty_from': 'order'}]})
        got = self.ask('receipt', draft=DRAFT, file=file)
        for _ in range(100):
            if not got.get('looking'):
                break
            time.sleep(.02)
            got = self.ask('receipt', draft=DRAFT, file=file, wait=True)
        self.assertEqual(got['form'], {'supplier': 'Kampeerhuis', 'total': '249.00', 'currency': 'EUR', 'date': '2024-05-04', 'name': 'Tent Fjell 2', 'more': 0})
        self.assertEqual(self.rows(), [], 'nothing before they save')
        self.ask('new', draft=DRAFT, file=file, name='Tent Fjell 2', supplier='Kampeerhuis', total='249.00', currency='EUR', day='2024-05-04', side='personal')
        (row,) = self.rows()
        self.assertEqual((row['files'][0]['id'], row['warranty']['day'], row.get('number')), (file, '2026-05-04', None))
        self.ask('off', kind='all', id=row['id'])
        with self.store.connect() as db:
            own.sweep(db, self.app.config)
            self.assertEqual([db.execute(f'SELECT count(*) FROM {t}').fetchone()[0] for t in ('admin_papers', 'admin_said', 'chat_files')], [0, 0, 0])

    def test_one_that_cannot_be_read_stays_with_the_form(self):
        file = self.upload()
        self.app.admin_words = lambda name, data: (_ for _ in ()).throw(ValueError('blurred'))
        got = self.ask('receipt', draft=DRAFT, file=file)
        for _ in range(100):
            if not got.get('looking'):
                break
            time.sleep(.02)
            got = self.ask('receipt', draft=DRAFT, file=file, wait=True)
        self.assertEqual(got, {'missing': 'read'})
        self.ask('new', draft=DRAFT, file=file, **FORM)
        self.assertEqual(self.rows()[0]['files'][0]['id'], file)

    def test_a_correction_stays_and_can_be_undone(self):
        self.order()
        self.read()
        row = self.rows()[0]
        got = self.ask('correct', id=row['id'], name='Winter boots', supplier=row['supplier'], total='12,50', currency='EUR', day='2026-06-01', side='work')
        self.assertEqual({k: self.rows()[0][k] for k in ('total', 'currency', 'bought_on', 'side', 'side_by')}, {'total': '12.50', 'currency': 'EUR', 'bought_on': '2026-06-01', 'side': 'work', 'side_by': 'owner'})
        self.order('Scarf', 'FX-1002')
        self.read()
        now = next(r for r in self.rows() if r['id'] == row['id'])
        self.assertEqual((now['items'][0]['name'], now['total']), ('Winter boots', '12.50'))
        self.assertEqual(self.ask('correct', id=row['id'], name='Winter boots', total='12.50', currency='EUR', day='2026-06-01', side='work'), {}, 'nothing new')
        self.ask('undo', undo=got['undo'])
        self.assertEqual(next(r for r in self.rows() if r['id'] == row['id'])['total'], row['total'])

    def test_a_contract_too_and_its_year(self):
        self.mail('Factuur', 'Atlas polis AT-771820 € 10,00 per maand', {'role': 'receipt', 'about': 'subscription', 'supplier': 'Atlas', 'contract': 'AT-771820', 'total': '10.00', 'currency': 'EUR', 'period': 'month', 'date': '2026-06-10'},
                  sender='Atlas <klant@atlas.example>', on='2026-06-10')
        self.read()
        row = self.ask()['subs']['rows'][0]
        self.ask('correct', id=row['id'], supplier='Atlas Verzekert', total='15', currency='EUR', day='2027-01-31')
        now = self.ask()['subs']['rows'][0]
        self.assertEqual((now['supplier'], now['price'], now['yearly']['total'], now['ends']), ('Atlas Verzekert', '15.00', '180.00', '2027-01-31'))

    def test_amounts_as_typed(self):
        self.assertEqual([by_hand.amount(x) for x in ('1.249,50', '1,249.50', '1249', '1.249', '12,5', '')], ['1249.50', '1249.50', '1249.00', '1249.00', '12.50', None])
        for bad in ('abc', '-5', '0'):
            with self.assertRaises(ValueError):
                by_hand.amount(bad)

    def test_it_is_found_again_under_another_key(self):
        self.ask('new', **FORM)
        with self.store.connect() as db:
            papers.reword(db, getattr(db, 'sealer', None))
        while rows.settle(self.store, self.app.config['accounts'], '2026-06-20'):
            pass
        self.assertEqual([r['supplier'] for r in self.rows()], ['Kampeerhuis'])


if __name__ == '__main__':
    unittest.main()
