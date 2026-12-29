"""What the owner adds to a purchase on the Admin page (machine/admin/own.py). Made-up mail; nothing leaves the test."""
import base64
import unittest

from machine import chat_files
from machine.admin import own, papers
from tests import test_admin, test_admin_page

PDF = base64.b64encode(b'%PDF-1.4 a warranty').decode()
DRAFT = 'a' * 16


class Own(unittest.TestCase):
    setUp, small, model, mail, step, read, order, way, ask, at, names = (getattr(test_admin_page.Page, k) for k in
                                                                         ('setUp', 'small', 'model', 'mail', 'step', 'read', 'order', 'way', 'ask', 'at', 'names'))

    def row(self, n=0):
        return self.ask()['all']['rows'][n]

    def upload(self, name='Warranty.pdf', data=PDF):
        with self.store.connect() as db:
            return chat_files.save(db, self.app.config, 'new:' + DRAFT, name, data, test_admin.NOW)['id']

    def kept(self):
        return sorted(p.name for p in chat_files.folder(self.app.config).glob('cf_*'))

    def test_a_warranty_a_serial_number_and_a_file(self):
        self.order()
        self.read()
        row, file = self.row()['id'], self.upload()
        undo = self.ask('details', id=row, warranty='2028-06-10', serial='SN 4471-A', n=0, draft=DRAFT, file=file)['undo']
        got = self.ask()['all']['rows'][0]
        self.assertEqual((got['warranty'], got['items'][0]['serial'], got['files']), ({'day': '2028-06-10', 'how': 'owner'}, 'SN 4471-A', [{'id': file, 'name': 'Warranty.pdf'}]))
        self.assertEqual(len(self.ask('search', text='4471')['rows']), 1)
        self.order('Scarf', 'FX-1002')  # it holds when the shop's mail is worked out again
        self.read()
        self.assertEqual(next(r for r in self.ask()['all']['rows'] if r['id'] == row)['files'][0]['id'], file)
        self.assertEqual(self.ask('details', id=row, warranty='2028-06-10', serial='SN 4471-A', n=0), {})  # nothing new
        self.assertTrue(self.ask('undo', undo=undo)['done'])
        self.assertNotIn('warranty', next(r for r in self.ask()['all']['rows'] if r['id'] == row))

    def test_a_file_goes_a_day_after_nothing_names_it(self):
        self.order()
        self.read()
        row, file = self.row()['id'], self.upload()
        self.ask('details', id=row, draft=DRAFT, file=file)
        undo = self.ask('unfile', id=row, file=file)['undo']
        self.assertNotIn('files', self.row())
        self.ask('undo', undo=undo)
        self.assertEqual(self.row()['files'][0]['id'], file)
        with self.store.connect() as db:
            self.assertEqual(own.sweep(db, self.app.config), 0)
        self.assertEqual(self.kept(), [file])
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1')
        with self.store.connect() as db:
            self.assertEqual(own.sweep(db, self.app.config), 1)
        self.assertEqual(self.kept(), [])

    def test_what_makes_no_sense_is_refused(self):
        self.order()
        self.read()
        row = self.row()['id']
        for bad in ({'warranty': '2020-01-01'}, {'warranty': '2999-01-01'}, {'warranty': 'soon'}, {'draft': DRAFT, 'file': 'cf_' + '0' * 20}, {'draft': '../x', 'file': 'x'}):
            with self.subTest(bad), self.assertRaises((ValueError, RuntimeError)):
                self.ask('details', id=row, **bad)
        for op in ({'op': 'join', 'with': row}, {'op': 'unfile', 'file': 'x'}, {'op': 'apart', 'event': 999999}, {'op': 'apart'}):
            with self.subTest(op), self.assertRaises(ValueError):
                self.ask(op.pop('op'), id=row, **op)

    def test_a_parcel_that_arrived_starts_the_return_days(self):
        self.order(return_days=30, return_from='delivery')
        self.way(expected='2026-06-25')
        self.read()
        got = self.ask()
        self.assertEqual((got['way']['n'], got['back']['rows']), (1, []))
        undo = self.ask('arrived', id=got['way']['rows'][0]['id'])['undo']
        got = self.ask()
        self.assertEqual((got['way']['n'], got['back']['rows'][0]['return']['day'], got['all']['rows'][0]['parcels'][0]['state']), (0, '2026-07-20', 'delivered'))
        self.ask('undo', undo=undo)
        self.assertEqual(self.ask()['way']['n'], 1)

    def test_a_stray_parcel_goes_with_its_purchase_and_back(self):
        self.order()
        self.order('Scarf', 'FX-1002', on='2026-06-09')
        self.mail('Your parcel', 'Parcel 05225678901234 is on its way. Expected on 25 June 2026.', {'role': 'parcel', 'parcels': [{'number': '05225678901234', 'state': 'shipped', 'expected': '2026-06-25'}]},
                  sender='DPD <info@dpd.be>', on='2026-06-11')
        self.read()
        stray = self.ask()['way']['rows'][0]
        self.assertTrue(stray['loose'])
        near = self.ask('near', id=stray['id'])['rows']
        self.assertEqual([r['items'][0]['name'] for r in near], ['Wool coat', 'Scarf'])
        undo = self.ask('join', id=stray['id'], **{'with': near[0]['id']})['undo']
        way = self.ask()['way']
        self.assertEqual((way['n'], self.names(way), way['rows'][0]['parcels'][0]['number']), (1, ['Wool coat'], '05225678901234'))
        self.assertNotIn('loose', way['rows'][0])
        self.ask('undo', undo=undo)
        got = self.ask()
        self.assertTrue(got['way']['rows'][0]['loose'])
        self.assertEqual(sorted(self.names(got['all'])), ['Scarf', 'Wool coat'])  # neither purchase is lost

    def test_a_deleted_email_leaves_the_purchase_it_was_put_with(self):
        self.order()
        stray = self.mail('Your parcel', 'Parcel 05225678901234 is on its way.', {'role': 'parcel', 'parcels': [{'number': '05225678901234', 'state': 'shipped'}]}, sender='DPD <info@dpd.be>', on='2026-06-11')
        self.read()
        row = self.ask()['way']['rows'][0]
        self.ask('join', id=row['id'], **{'with': self.ask('near', id=row['id'])['rows'][0]['id']})
        self.read()  # nothing is left to work out
        with self.store.connect() as db:
            db.execute('DELETE FROM events WHERE id=?', (stray,))
        self.read()
        self.assertEqual(self.names(self.ask()['all']), ['Wool coat'])

    def test_an_update_replaces_the_triggers_version_31_made(self):
        def held(db):
            return dict(db.execute("SELECT name,sql FROM sqlite_master WHERE type='trigger' AND name IN ('admin_event_gone','admin_event_deleted')").fetchall())
        with self.store.connect() as db:
            now = held(db)
            db.execute('DROP TRIGGER admin_event_gone')
            db.execute('CREATE TRIGGER admin_event_gone AFTER DELETE ON events BEGIN DELETE FROM admin_papers WHERE event_id=old.id; END')
            papers.ensure(db)
            self.assertEqual(held(db), now)

    def test_an_email_that_is_about_something_else_stands_apart(self):
        self.order()
        parcel = self.way(expected='2026-06-25')
        self.read()
        row = self.ask()['way']['rows'][0]
        undo = self.ask('apart', id=row['id'], event=parcel)['undo']
        coat = next(r for r in self.ask()['all']['rows'] if r.get('items'))
        self.assertEqual([p['event'] for p in coat['papers']], [e for e in (p['event'] for p in row['papers']) if e != parcel])
        self.ask('undo', undo=undo)
        self.assertEqual(len(self.ask()['way']['rows'][0]['papers']), 2)


if __name__ == '__main__':
    unittest.main()
