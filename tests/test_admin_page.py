"""The Admin page (flag `admin`; machine/admin/page.py, lines.py, late.py): its three sections, the list and its search, a line
taken off and brought back, a currency the shop makes clear, and the one to-do of a parcel that is late. Made-up mail in a
sealed store and a stand-in model: no model call, no send."""
import datetime as dt
import json
import time
import unittest
from unittest import mock

import timeutil
from machine.actions import DASHBOARD_ACTIONS, OWNER_ACTIONS
from machine.admin import late, lines, page, papers, rows
from machine.app import admin as app_admin
from machine.owner_error import OwnerError
from machine.sources import gmail
from tests import test_admin

SHOP = test_admin.SHOP


class Page(unittest.TestCase):
    setUp, small, model, mail, step, read, buys, phone = (getattr(test_admin.Admin, k) for k in ('setUp', 'small', 'model', 'mail', 'step', 'read', 'buys', 'phone'))

    def ask(self, op='page', **args):
        return self.app.admin_action('admin_page', {'op': op, **args}, True)

    def at(self, day):
        clock = mock.patch.object(app_admin, 'now', lambda: f'{day}T09:00:00+00:00')
        clock.start()
        self.addCleanup(clock.stop)

    def order(self, name='Wool coat', number='FX-1001', shop='Fjordline', on='2026-06-10', total='189.00', currency='EUR', sign='€', **more):
        body = f"{shop}\nOrder {number}\n{name} {sign}{total}\nTotal {sign}{total}\nReturns within 30 days of the order. Expected on 12 June 2026"
        return self.mail(f'Order {number}', body, {'role': 'order', 'supplier': shop, 'order': number, 'date': on, 'total': total, 'currency': currency, 'items': [{'name': name}], **more},
                         sender=f"{shop} <shop@{more.pop('site', shop.lower() + '.example')}>", on=on)

    def way(self, number='FX-1001', shop='Fjordline', state='shipped', expected='2026-06-12', on='2026-06-10'):
        return self.mail('On its way', f'{shop} order {number} has shipped. Expected on 12 June 2026, or 25 June 2026.',
                         {'role': 'parcel', 'supplier': shop, 'order': number, 'parcels': [{'state': state, **({'expected': expected} if expected else {})}]}, sender=f'{shop} <shop@{shop.lower()}.example>', on=on)

    def came(self, number='FX-1001', shop='Fjordline'):
        return self.mail('Delivered', f'{shop} order {number} was delivered.', {'role': 'parcel', 'supplier': shop, 'order': number, 'parcels': [{'state': 'delivered'}]}, sender=f'{shop} <shop@{shop.lower()}.example>', on='2026-06-12')

    def names(self, part):
        return [r['items'][0]['name'] if r.get('items') else r['supplier'] for r in part['rows']]

    def todos(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute("SELECT * FROM suggestions WHERE dedupe_key GLOB 'admin-late:*' ORDER BY created_at")]

    # --- the page

    def test_what_is_coming_can_go_back_and_is_under_warranty(self):
        self.phone()
        self.order(return_days=30, return_from='order')
        self.way(expected='2026-06-25')
        self.read()
        got = self.ask()
        self.assertEqual(self.names(got['way']), ['Wool coat'])
        self.assertEqual([(r['return']['day'], r['return']['how']) for r in got['back']['rows']], [('2026-07-09', 'worked out')])  # the coat isn't there yet
        self.assertEqual([r['warranty']['day'] for r in got['all']['rows'] if r.get('warranty')], ['2028-06-09'])
        self.assertEqual(self.names(got['all']), ['Wool coat', 'Nova 9 telefoon'])
        self.assertNotIn('hide', json.dumps(got))

    def test_the_last_day_lasts_until_the_owners_midnight(self):
        self.order(return_days=30, return_from='order')
        self.came()
        self.read()
        clock = mock.patch.object(app_admin, 'now', lambda: '2026-07-11T02:00:00+00:00')  # 19:00 on July 10 in Los Angeles
        clock.start()
        self.addCleanup(clock.stop)
        with mock.patch.object(timeutil, 'LOCAL_TZ', timeutil.zone('America/Los_Angeles')):
            got = self.ask()
            self.assertEqual((got['today'], got['back']['n']), ('2026-07-10', 1))
        self.assertEqual(self.ask()['back']['n'], 0)

    def test_a_line_goes_from_its_section_only_and_comes_back(self):
        self.order(return_days=30, return_from='order')
        self.way(expected='2026-06-25')
        self.read()
        row = self.ask()['way']['rows'][0]['id']
        undo = self.ask('off', id=row, kind='way')['undo']
        got = self.ask()
        self.assertEqual((got['way']['n'], got['back']['n'], len(got['all']['rows'])), (0, 0, 1))
        self.order('Scarf', 'FX-1002')  # more mail of the shop: it is worked out again and stays away
        self.read()
        self.assertEqual(self.ask()['way']['n'], 0)
        self.assertTrue(self.ask('undo', undo=undo)['done'])
        self.assertEqual(self.ask()['way']['n'], 1)
        self.assertFalse(self.ask('undo', undo=undo)['done'])  # twice does nothing

    def test_not_right_under_all_purchases_takes_the_purchase_off_everywhere(self):
        self.order(return_days=30, return_from='order')
        self.way(expected='2026-06-25')
        self.read()
        undo = self.ask('off', id=self.ask()['all']['rows'][0]['id'], kind='all')['undo']
        got = self.ask()
        self.assertEqual((got['way']['n'], got['back']['n'], got['all']['rows']), (0, 0, []))
        self.assertEqual(self.ask('search', text='coat')['rows'], [])
        self.ask('undo', undo=undo)
        got = self.ask()
        self.assertEqual((got['way']['n'], got['back']['n'], len(got['all']['rows'])), (1, 0, 1))

    def test_what_is_not_sure_can_be_settled(self):
        self.order(return_days=30, return_from='delivery')
        self.mail('Invoice 9', 'Greenway Works\nInvoice 9\nTotal €310.00', {'role': 'invoice', 'supplier': 'Greenway Works', 'invoice': '9', 'total': '310.00', 'currency': 'EUR'},
                  sender='Greenway Works <x@greenway.example>', on='2026-06-11')
        self.read()
        self.assertEqual(self.ask()['back']['rows'], [])  # nothing says it came
        back = next(r for r in self.ask()['all']['rows'] if r.get('return'))
        self.assertNotIn('day', back['return'])
        self.ask('until', id=back['id'], field='return_by', day='2026-07-01')
        self.assertEqual(self.ask()['back']['rows'][0]['return'], {'day': '2026-07-01', 'how': 'owner'})
        invoice = next(r for r in self.ask()['all']['rows'] if r.get('unconfirmed'))
        self.ask('mine', id=invoice['id'])
        self.assertFalse(any(r.get('unconfirmed') for r in self.ask()['all']['rows']))
        for bad in ({'op': 'until', 'id': back['id'], 'field': 'return_by', 'day': 'soon'}, {'op': 'until', 'id': back['id'], 'field': 'total', 'day': '2026-07-01'},
                    {'op': 'off', 'id': back['id'], 'kind': 'x'}, {'op': 'drop'}):
            with self.assertRaises(ValueError):
                self.app.admin_action('admin_page', bad, True)

    def test_a_section_ends_by_itself(self):
        self.order(return_days=30, return_from='order')
        self.way(expected='2026-06-25')
        self.order('Scarf', 'FX-1002', return_days=30, return_from='order')
        self.came('FX-1002')
        self.read()
        self.at('2026-07-02')
        self.assertEqual((self.ask()['way']['n'], self.ask()['back']['n']), (1, 1))
        self.at('2026-07-03')  # more than a week past its day
        self.assertEqual((self.ask()['way']['n'], self.ask()['back']['n']), (0, 1))
        self.at('2026-07-12')  # a day past the return
        self.assertEqual((self.ask()['way']['n'], self.ask()['back']['n']), (0, 0))

    def test_a_deleted_mail_takes_its_lines_along(self):
        event = self.order(return_days=30, return_from='order')
        self.read()
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (event,))
            self.assertEqual(db.execute('SELECT count(*) FROM admin_lines').fetchone()[0], 0)
        self.assertEqual(self.ask()['back']['rows'], [])

    def test_search_finds_a_part_of_a_word_a_number_and_an_old_whole_word(self):
        self.phone()
        self.order()
        self.read()
        for text, found in (('tele', ['Nova 9 telefoon']), ('brightshop phone', ['Nova 9 telefoon']), ('356938', ['Nova 9 telefoon']), ('COAT', ['Wool coat']), ('FX-1001', ['Wool coat']), ('coat phone', []), (' ', [])):
            self.assertEqual(self.names(self.ask('search', text=text)), found, text)
        with mock.patch.object(page, 'RECENT', 0):
            self.assertEqual(self.names(self.ask('search', text='telefoon')), ['Nova 9 telefoon'])

    def test_the_files_of_a_message_open_from_the_line(self):
        event = self.mail('Order FX-1001', 'Order FX-1001\nWool coat €189.00', {'role': 'order', 'supplier': 'Brightshop', 'order': 'FX-1001', 'total': '189.00', 'currency': 'EUR'},
                          attachments=[{'name': 'label.png', 'type': 'image/png'}])  # as machine/sources/gmail.py keeps them: no part
        self.read()
        self.assertEqual(self.ask('files', id=self.ask()['all']['rows'][0]['id'])['files'], {event: [{'name': 'label.png'}]})

    def test_a_file_shows_for_mail_kept_as_gmail_keeps_it(self):
        payload = {'mimeType': 'multipart/mixed', 'parts': [{'mimeType': 'text/plain', 'body': {'size': 4}}, {'partId': '1', 'filename': 'factuur.pdf', 'mimeType': 'application/pdf', 'headers': [], 'body': {'attachmentId': 'x', 'size': 9}}]}
        held = gmail.attachment_names(payload)
        self.assertEqual([sorted(a) for a in held], [['name', 'type']], 'no word of where it is in the message')
        event = self.mail('Order FX-1001', 'Fjordline order FX-1001 Wool coat €189.00', {'role': 'order', 'supplier': 'Fjordline', 'order': 'FX-1001', 'total': '189.00', 'currency': 'EUR', 'items': [{'name': 'Wool coat'}]}, attachments=held)
        with mock.patch.object(papers, 'FILE_WAIT', -48):  # its text isn't waited for
            self.read()
        with self.store.connect() as db:
            self.assertEqual(page.files(db, self.buys()[0]['id']), {event: [{'name': 'factuur.pdf'}]})

    def test_how_far_the_first_reading_came(self):
        self.assertEqual(self.ask()['reading'], {'starts': True})
        with self.store.connect() as db:
            papers.state(db, 'top', '50'), papers.state(db, 'bottom', '20'), papers.state(db, 'began', test_admin.NOW)
            db.execute("INSERT INTO admin_queue(event_id,occurred_at,since,sure) VALUES(1,'2026-06-09T10:00:00+00:00','x',1)")
        self.assertEqual(self.ask()['reading'], {'to': '2026-06-09'})
        with self.store.connect() as db:
            papers.state(db, 'bottom', '1'), db.execute('DELETE FROM admin_queue')
        self.assertIsNone(self.ask()['reading'])

    def test_only_the_owners_dashboard_and_only_with_the_flag(self):
        self.assertTrue('admin_page' in OWNER_ACTIONS and 'admin_page' in DASHBOARD_ACTIONS)
        with self.assertRaises(OwnerError):
            self.app.admin_action('admin_page', {'op': 'page'}, False)
        self.app.config['admin'] = False
        with self.assertRaises(OwnerError):
            self.ask()

    def test_purchases_from_before_the_page_get_their_lines_once(self):
        self.order(return_days=30, return_from='order')
        self.came()
        self.read()
        with self.store.connect() as db:
            db.execute('DELETE FROM admin_lines')
            papers.state(db, lines.FILLED, '')
            self.assertFalse(lines.fill(db))
            self.assertEqual([tuple(r) for r in db.execute('SELECT section,until FROM admin_lines')], [('back', '2026-07-10')])
            db.execute('DELETE FROM admin_lines')
            lines.fill(db)
            self.assertEqual(db.execute('SELECT count(*) FROM admin_lines').fetchone()[0], 0)

    # --- a currency several countries write the same

    def test_the_shops_other_orders_or_its_country_say_which_dollar(self):
        self.order('Pens', 'PX-1001', 'Pinepaper', total='24.00', currency='USD', sign='$')
        self.order('Ink', 'PX-1002', 'Pinepaper', total='31.00', currency='CAD', sign='CA$', on='2026-06-11')
        self.order('Boots', 'BX-1001', 'Bramble', total='32.00', currency='USD', sign='$', on='2026-06-12', site='bramble.ca')
        self.order('Lamp', 'LX-1001', 'Lumen', total='12.00', currency='USD', sign='$', on='2026-06-13')
        self.read()
        self.assertEqual({r['items'][0]['name']: (r['currency'], r.get('currency_by')) for r in self.buys()},
                         {'Pens': ('CAD', 'shop'), 'Ink': ('CAD', None), 'Boots': ('$', None), 'Lamp': ('$', None)})
        with self.store.connect() as db:  # someone in Canada
            papers.state(db, 'own-currency', 'CAD')
            papers.sort_again(db)
        self.app.config['timezone'] = 'America/Toronto'
        self.read()
        self.assertEqual({r['items'][0]['name']: r['currency'] for r in self.buys()}['Boots'], 'CAD')

    # --- a parcel that is late

    def test_one_to_do_three_days_past_the_shops_own_day(self):
        self.order(), self.way()
        self.order('Bookshelf', 'HX-1001', 'Holm'), self.way('HX-1001', 'Holm')
        self.at('2026-06-14')
        self.read()
        self.assertEqual(self.todos(), [])
        self.at('2026-06-15')
        self.read()
        made = self.todos()
        self.assertEqual([t['title'] for t in made], ['Ask Fjordline where Wool coat is'])  # one, though two are late
        self.assertIn('Jun 12', made[0]['body'])
        self.read()
        self.assertEqual(len(self.todos()), 1)

    def test_none_when_the_shop_wrote_since_or_it_waits_to_be_picked_up(self):
        self.order(), self.way(), self.way(expected=None, state='delayed', on='2026-06-14')
        self.order('Lamp', 'NX-1001', 'Nordlys'), self.way('NX-1001', 'Nordlys', state='pickup')
        self.order('Old', 'OX-1001', 'Oldshop', on='2026-05-02'), self.way('OX-1001', 'Oldshop', expected='2026-06-01', on='2026-05-03')
        self.at('2026-06-20')
        self.read()
        self.assertEqual(self.todos(), [])

    def test_it_closes_by_itself_when_the_parcel_arrives(self):
        self.order(), self.way()
        self.at('2026-06-16')
        self.read()
        self.assertEqual([t['status'] for t in self.todos()], ['pending'])
        self.way(state='delivered', expected=None, on='2026-06-17')
        self.at('2026-06-17')
        self.read()
        self.assertEqual([t['status'] for t in self.todos()], ['completed'])

    def test_the_owners_word_that_it_came_closes_it_too(self):
        self.order(), self.way()
        self.at('2026-06-16')
        self.read()
        self.assertEqual([t['status'] for t in self.todos()], ['pending'])
        self.ask('arrived', id=self.ask()['way']['rows'][0]['id'])
        self.assertEqual([t['status'] for t in self.todos()], ['completed'])

    # --- however many there are

    def test_five_thousand_purchases_open_within_300_ms(self):
        day = dt.date(2026, 6, 20)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            for n in range(5000):
                on = (day - dt.timedelta(days=n // 5)).isoformat()
                row = {'supplier': f'Shop {n % 300}', 'number': f'N-{n}', 'bought_on': on, 'items': [{'name': f'Thing {n}', 'is': 'thing', 'qty': 1, 'price': '9.00'}], 'total': '9.00', 'currency': 'EUR',
                       'return': {'day': (day + dt.timedelta(days=n + 1)).isoformat(), 'how': 'owner', 'event': n + 1}, 'side': 'personal', 'side_by': 'mailbox',
                       'papers': [{'event': n + 1, 'role': 'order', 'at': on}]}
                rows._write(db, {'id': f'b:{n}', 'kind': 'purchase', 'row': row, 'text': json.dumps(row), 'events': {n + 1}})
            papers.state(db, lines.FILLED, 'done')
        for op, args in (('page', {}), ('search', {'text': 'thing 49'}), ('list', {'after': ['2025-01-01', 'x']}), ('section', {'kind': 'back'})):
            took = []
            for _ in range(5):
                began = time.perf_counter()
                self.ask(op, **args)
                took.append(time.perf_counter() - began)
            print(f'admin page {op}: {min(took) * 1000:.0f} ms', flush=True)
            self.assertLess(min(took), .3, op)
        with self.store.connect() as db:  # and by what it reads, not the clock: neither the list nor a section sorts or scans
            for sql in ("SELECT row_id FROM admin_lines WHERE section='back' AND until>='2026' ORDER BY until LIMIT 9", "SELECT id,bought_on FROM admin_buys WHERE bought_on<='2026' AND (bought_on<'2026' OR id<'x') ORDER BY bought_on DESC,id DESC LIMIT 9"):
                plan = ' '.join(r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql))
                self.assertIn('SEARCH', plan)
        got = self.ask('list')
        self.assertEqual((len(got['rows']), got['next'] is not None), (page.SHOWN, True))

    def test_the_list_goes_on_where_it_stopped(self):
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            for n in range(70):
                row = {'supplier': 'Shop', 'bought_on': f'2026-06-{1 + n % 3:02d}', 'papers': [{'event': n + 1, 'role': 'order', 'at': '2026-06-01'}], **({'only_parcel': True} if n % 7 == 0 else {})}
                rows._write(db, {'id': f'b:{n:02d}', 'kind': 'purchase', 'row': row, 'text': json.dumps(row), 'events': {n + 1}})
        seen, after = [], None
        while True:
            got = self.ask('list', after=after)
            seen += [r['id'] for r in got['rows']]
            after = got['next']
            if not after:
                break
        self.assertEqual((len(seen), len(set(seen))), (60, 60))


assert late.DAYS == 3

class Arrived(unittest.TestCase):
    setUp, small, mail, step, ask, names = (getattr(Page, k) for k in ('setUp', 'small', 'mail', 'step', 'ask', 'names'))
    model = test_admin.Admin.model

    def ship(self, number, expected):
        return self.mail(f'Shipped {number}', f'Lamp shop {number}: Desk lamp {number} is on its way, expected {expected}. 14 days to return it.',
                         {'role': 'parcel', 'supplier': 'Lamp shop', 'order': number, 'items': [{'name': 'Desk lamp ' + number}], 'parcels': [{'state': 'shipped', 'expected': expected}],
                          'return_days': 14, 'return_from': 'delivery'}, sender='Lamp shop <orders@lamp-shop.example>')

    def way(self):
        return {r['number']: r for r in self.ask()['way']['rows']}

    def test_one_tap_says_it_came_on_the_day_it_was_expected(self):
        today = self.ask()['today']
        early = (dt.date.fromisoformat(today) - dt.timedelta(days=3)).isoformat()
        self.ship('LS-10001', early)
        self.step()
        row = self.way()['LS-10001']
        got = self.ask('arrived', id=row['id'])
        self.assertEqual(self.way(), {})
        (back,) = self.ask()['back']['rows']
        self.assertEqual(back['parcels'][0]['delivered_on'], early)
        self.assertEqual(back['return']['day'], (dt.date.fromisoformat(early) + dt.timedelta(days=14)).isoformat())
        self.ask('undo', undo=got['undo'])
        self.assertIn('LS-10001', self.way())

    def test_one_that_probably_arrived_is_shown_and_goes_back_with_one_tap(self):
        today = dt.date.fromisoformat(self.ask()['today'])
        self.ship('LS-10009', (today - dt.timedelta(days=12)).isoformat())
        self.step()
        with self.store.connect() as db:  # the email that says it was sent is from before that day
            for r in db.execute('SELECT id,said FROM admin_buys').fetchall():
                row = json.loads(r['said'])
                row['parcels'][0]['at'] = row['papers'][0]['at'] = (today - dt.timedelta(days=15)).isoformat()
                db.execute('DELETE FROM admin_lines WHERE row_id=?', (r['id'],))
                lines.write(db, r['id'], row)
        page = self.ask()
        self.assertEqual((page['way']['n'], page['maybe']['n']), (0, 1))
        got = self.ask('waiting', id=page['maybe']['rows'][0]['id'])
        page = self.ask()
        self.assertEqual((page['way']['n'], page['maybe']['n'], page['way']['rows'][0]['waiting']), (1, 0, today.isoformat()))
        self.assertTrue(got['undo'])
        self.ask('arrived', id=page['way']['rows'][0]['id'])
        page = self.ask()
        self.assertEqual((page['way']['n'], page['maybe']['n']), (0, 0))

    def test_one_still_to_come_that_is_there_already_came_today(self):
        today = self.ask()['today']
        self.ship('LS-10002', (dt.date.fromisoformat(today) + dt.timedelta(days=4)).isoformat())
        self.step()
        self.ask('arrived', ids=[self.way()['LS-10002']['id']])
        self.assertEqual(self.ask()['back']['rows'][0]['parcels'][0]['delivered_on'], today)

    def test_one_sent_again_after_it_is_on_its_way(self):
        today = self.ask()['today']
        self.ship('LS-10006', today)
        self.step()
        self.ask('arrived', ids=[self.way()['LS-10006']['id']])
        later = (dt.date.fromisoformat(today) + dt.timedelta(days=1)).isoformat()
        self.mail('Shipped LS-10006', 'Lamp shop LS-10006 a new one is on its way, 3SNEW12345', {'role': 'parcel', 'supplier': 'Lamp shop', 'order': 'LS-10006',
                  'parcels': [{'state': 'shipped', 'number': '3SNEW12345'}]}, sender='Lamp shop <orders@lamp-shop.example>', on=later)
        self.step()
        self.assertIn('LS-10006', self.way())

    def test_several_at_once_and_one_undo_for_all(self):
        today = self.ask()['today']
        for n in ('LS-10003', 'LS-10004', 'LS-10005'):
            self.ship(n, today)
        self.step()
        got = self.ask('arrived', ids=[r['id'] for n, r in self.way().items() if n != 'LS-10005'])
        self.assertEqual(list(self.way()), ['LS-10005'])
        self.ask('undo', undo=got['undo'])
        self.assertEqual(len(self.way()), 3)
        self.assertEqual(self.ask('arrived', ids=['b:no-more']), {})

class ProbablyArrived(unittest.TestCase):
    """The last day a parcel is shown as on its way (lines.of)."""

    def lines(self, bought='2026-12-01', at='2026-12-03', more=None, **parcel):
        return dict(lines.of({'bought_on': bought, 'papers': [{'at': at}], 'parcels': [{**({'at': at} if parcel.get('state') else {}), **parcel}], **(more or {})}))

    def way(self, **given):
        return self.lines(**given).get('way')

    def test_then_it_stands_under_probably_arrived_for_a_month(self):
        self.assertEqual(self.lines(state='shipped', expected='2026-12-08'), {'way': '2026-12-15', 'maybe': '2027-01-14'})
        self.assertEqual(self.lines(state='shipped', expected='2026-12-08', more={'waiting': '2026-12-17'}), {'way': '2027-01-16', 'maybe': '2027-02-15'})
        self.assertEqual(self.lines(state='shipped', expected='2026-12-08', more={'hide': ['maybe']}), {})

    def test_a_week_after_its_day_it_probably_came(self):
        self.assertEqual(self.way(state='shipped', expected='2026-12-08'), '2026-12-15')
        self.assertEqual(self.way(state='out'), '2026-12-10')
        self.assertEqual(self.way(expected='2026-12-08'), '2026-12-15', 'promised in the order, never heard of again')

    def test_what_comes_the_same_day_is_done_that_day(self):
        self.assertEqual(self.way(expected='2026-12-01'), '2026-12-01')
        self.assertNotIn('maybe', self.lines(expected='2026-12-01'))
        self.assertEqual(self.way(expected='2026-12-02'), '2026-12-09', 'promised for the next day: it can slip like any other')

    def test_trouble_a_delay_and_no_day_keep_it_longer(self):
        self.assertEqual(self.way(state='problem', expected='2026-12-08'), '2027-04-02')
        self.assertEqual(self.way(state='delayed', at='2026-12-10', expected='2026-12-08'), '2027-01-09')
        self.assertEqual(self.way(state='delayed', at='2026-12-10', expected='2026-12-20'), '2026-12-27', 'delayed with a new day')
        self.assertEqual(self.way(state='shipped'), '2027-01-02')
        self.assertEqual(self.way(state='pickup', until='2026-12-12'), '2026-12-12')

    def test_news_after_its_day_brings_it_back(self):
        self.assertEqual(self.way(state='shipped', at='2026-12-20', expected='2026-12-08'), '2026-12-27')


class NextParcel(unittest.TestCase):
    """One that came says nothing about one that was sent later (rows.parcels)."""

    def states(self, *said):
        return [(i.get('number'), i.get('state'), i.get('expected')) for i in rows.parcels([{'at': f'2026-12-{day:02d}T09:00:00+00:00', 'event': n, 'parcels': [i]} for n, (day, i) in enumerate(said, 1)])]

    def test_a_delivery_isnt_of_a_parcel_sent_after_it(self):
        self.assertEqual(self.states((8, {'state': 'delivered'}), (13, {'number': 'LM66210433', 'state': 'shipped', 'expected': '2026-12-17'})),
                         [(None, 'delivered', None), ('LM66210433', 'shipped', '2026-12-17')])

    def test_the_rest_of_an_order_follows_later(self):
        self.assertEqual(self.states((8, {'state': 'delivered'}), (10, {'state': 'shipped'})), [(None, 'delivered', None), (None, 'shipped', None)])
        self.assertEqual(self.states((8, {'number': 'LM66210433', 'state': 'delivered'}), (10, {'expected': '2026-12-20'})), [('LM66210433', 'delivered', None), (None, None, '2026-12-20')])

    def two(self, *more):
        said = [{'at': '2026-12-09T09:00:00+00:00', 'event': 1, 'parcels': [{'state': 'shipped', 'expected': '2026-12-11'}, {'expected': '2026-12-26'}]}]
        return [(i.get('number'), i.get('state'), i.get('expected')) for i in rows.parcels(said + [{'at': f'2026-12-{day}T09:00:00+00:00', 'event': n, 'parcels': [i]} for n, (day, i) in enumerate(more, 2)])]

    def test_two_in_one_message_are_two(self):
        self.assertEqual(self.two((11, {'state': 'delivered'})), [(None, 'delivered', '2026-12-11'), (None, None, '2026-12-26')])
        self.assertEqual(self.two((11, {'state': 'delivered'}), (26, {'state': 'delivered'})), [(None, 'delivered', '2026-12-11'), (None, 'delivered', '2026-12-26')])
        self.assertEqual(sorted(self.two((10, {'number': 'LM66210433', 'state': 'out'}), (11, {'number': 'LM66210433', 'state': 'delivered'})), key=str),
                         [('LM66210433', 'delivered', '2026-12-11'), (None, None, '2026-12-26')])

    def test_one_parcel_stays_one(self):
        self.assertEqual(self.states((5, {'state': 'shipped', 'expected': '2026-12-08'}), (6, {'number': 'LM66210433', 'state': 'out'}), (6, {'state': 'delivered'}), (6, {'number': 'LM66210433', 'state': 'delivered'}),
                                     (9, {'expected': '2026-12-06'})), [('LM66210433', 'delivered', '2026-12-06')])


class WentBack(unittest.TestCase):
    setUp, small, mail, step, ask, names = (getattr(Page, k) for k in ('setUp', 'small', 'mail', 'step', 'ask', 'names'))
    model = test_admin.Admin.model

    def tell(self, title, role, parcel=None, **more):
        self.mail(f'{title}, order TT-7001', f'Order TT-7001: {title}. Total €40.00', {'role': role, 'supplier': 'Tea shop', 'order': 'TT-7001', **({'parcels': [parcel]} if parcel else {}), **more}, sender='Tea shop <orders@tea-shop.example>')
        self.step()
        return [(r['parcels'][0]['state'], r['parcels'][0].get('back')) for r in self.ask()['way']['rows']]

    def sent(self):
        self.tell('Thank you', 'order', total='40.00', currency='EUR', items=[{'name': 'Tea'}])
        self.assertEqual(self.tell('It is on its way', 'parcel', {'state': 'shipped'}), [('shipped', None)])

    def test_one_that_never_came_stays_until_another_is_sent(self):
        self.sent()
        self.assertEqual(self.tell('It came back to us', 'parcel', {'state': 'returned'}), [('problem', True)])
        self.assertEqual(self.tell('Sent again', 'parcel', {'state': 'shipped'}), [('shipped', None)])

    def test_or_until_the_money_is_back(self):
        self.sent()
        self.assertEqual(self.tell('It came back to us', 'parcel', {'state': 'returned'}), [('problem', True)])
        self.assertEqual(self.tell('Your refund', 'refund', total='40.00', currency='EUR'), [])

    def test_one_the_buyer_sent_back_is_done(self):
        self.sent()
        self.tell('Delivered', 'parcel', {'state': 'delivered'})
        self.assertEqual(self.tell('Your return arrived', 'parcel', {'state': 'returned'}), [])

    def test_with_a_return_that_was_asked_for_too(self):
        self.sent()
        self.tell('Your return label', 'return')
        self.assertEqual(self.tell('Your return arrived', 'parcel', {'state': 'returned'}), [])


class PaidBack(unittest.TestCase):
    def test_all_of_an_order_that_named_no_total(self):
        row = {'bought_on': '2026-12-01', 'papers': [{'at': '2026-12-03'}], 'items': [{'name': 'Lamp', 'price': '94.00'}, {'name': 'Bulb', 'price': '3.50', 'qty': '2'}], 'parcels': [{'state': 'shipped', 'at': '2026-12-03'}]}
        self.assertEqual(lines.coming({**row, 'refunds': [{'total': '101.00', 'currency': 'USD'}]}), [])
        self.assertTrue(lines.coming({**row, 'refunds': [{'total': '94.00', 'currency': 'USD'}]}))


if __name__ == '__main__':
    unittest.main()
