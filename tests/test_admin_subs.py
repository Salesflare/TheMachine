"""Subscriptions and contracts on the Admin page (flag `admin`; machine/admin/subs.py): one list out of the contracts read from
mail and what the Subscriptions routine confirmed, each once; Keep and Cancel as one decision with the routine's to-do; and
the routine asking about contracts without a model. Made-up mail and stand-in models: no model call, no send."""
import datetime as dt
import json
import time
import unittest
from unittest import mock

import machine.main as machine_main
from machine.admin import papers, rows, subs
from machine.app import admin as app_admin
from machine.owner_error import OwnerError
from machine.routines import subscriptions
from tests import test_admin, test_subscriptions

TODAY = test_subscriptions.TODAY


def on(n):
    return (TODAY + dt.timedelta(days=n)).isoformat()


class Subs(unittest.TestCase):
    act, todos, view, add, routine_model = (getattr(test_subscriptions.Subs, k) for k in ('act', 'todos', 'view', 'add', 'model'))
    small, model, mail, step, read, contracts = (getattr(test_admin.Admin, k) for k in ('small', 'model', 'mail', 'step', 'read', 'contracts'))

    def setUp(self):
        test_admin.Admin.setUp(self)
        self.store.accounts = self.app.config['accounts']
        self.app.config.update(timezone='Europe/Brussels')
        clock = mock.patch.object(app_admin, 'now', lambda: f'{TODAY}T09:00:00+00:00')
        clock.start(); self.addCleanup(clock.stop)
        for name, value in (('routines_now', lambda s: dt.datetime.now()), ('routine_spawn', lambda s, target, run_id: target(run_id))):
            p = mock.patch.object(machine_main.App, name, value); p.start(); self.addCleanup(p.stop)
        self.lie, self.calls = None, []
        self.app.subs_model = self.confirm

    def confirm(self, prompt):
        self.calls.append(prompt)
        asked, self.asked = self.asked, []
        try:
            return self.routine_model(prompt)
        finally:
            self.asked = asked

    def ask(self, op='page', **args):
        return self.app.admin_action('admin_page', {'op': op, **args}, True)

    def subs(self):
        return self.ask()['subs']

    def paid(self, days, supplier='Nimbus', plan='Pro', total='9.00', role='receipt', **said):
        """A payment as the reader reads it, in no language the routine knows."""
        return self.mail('Betaling', f'{supplier} {plan} € {total} klant 4471 maand jaar 12,00 {" ".join(str(v) for v in said.values())}',
                         {'role': role, 'about': 'subscription', 'supplier': supplier, 'plan': plan, 'total': total, 'currency': 'EUR', **said},
                         sender=f'{supplier} <billing@{supplier.lower()}.example>', on=on(-days))

    def receipts(self, name='Notely', *days, total='$12.00'):
        """Receipts the routine finds by itself; the reader makes nothing of them."""
        return [self.mail(f'Your {name} receipt', f'{name} Team plan\nTotal: {total}\nPaid by card', sender=f'{name} Billing <billing@{name.lower()}.example>', on=on(-d)) for d in days or (75, 45, 15)]

    def test_the_tab_opens_as_a_receipt_once(self):
        """Flag `reveals` (machine/store/reveals.py, admin): with the page, until it was seen."""
        for n, name in enumerate(('Nimbus', 'Streamly', 'Tunely', 'Papyra', 'Gridly')):
            for days in (70, 40, 10):
                self.paid(days, supplier=name, total=f'{n + 5}.00', period='month')
        self.read()
        self.assertNotIn('reveal', self.ask())
        self.app.config['reveals'] = True
        page = self.ask()
        found, (group,) = page['reveal'], [g for g in page['subs']['groups'] if g['n']]
        self.assertEqual((found['payer'], len(found['rows']), found['more'], found['rest']), (group['id'], 5, 0, 0))
        self.assertEqual(found['steps'][-1], group['past'] if group.get('past') else group['yearly'])
        self.assertEqual([next(r['price'] for r in page['subs']['rows'] if r['id'] == i) for i in found['rows']], ['9.00', '8.00', '7.00', '6.00', '5.00'])
        seen = self.app.template(machine_main.App.TEMPLATE_ACTIONS['reveal_seen'].KEYS[0]).reveal_seen_action
        self.assertEqual(seen('reveal_seen', {'admin': True}, True), {'seen': True})
        self.assertNotIn('reveal', self.ask())

    # --- one list

    def test_a_contract_shows_its_price_next_charge_and_what_it_costs_a_year(self):
        for days in (70, 40, 10):
            self.paid(days, period='month')
        self.read()
        got = self.subs()
        row, = got['rows']
        self.assertEqual((row['name'], row['price'], row['period'], got['n'], [(g['currency'], g['yearly']) for g in got['groups'] if g['yearly']]), ('Nimbus Pro', '9.00', 'month', 1, [('EUR', '108.00')]))
        self.assertGreater(row['next']['day'], TODAY.isoformat())
        self.assertEqual(len(row['charges']), 3)

    def test_a_dollar_sign_is_the_dollar_its_other_mail_names(self):
        """The invoice says "$", the receipt "USD": one payment, one currency."""
        for days in (40, 10):
            for role, sign, currency in (('invoice', '$12.00', '$'), ('receipt', 'USD 12.00', 'USD')):
                self.mail('Betaling', f'Nimbus Pro {sign}', {'role': role, 'about': 'subscription', 'supplier': 'Nimbus', 'plan': 'Pro', 'total': '12.00', 'currency': currency, 'period': 'month'},
                          sender='Nimbus <billing@nimbus.example>', on=on(-days))
        self.read()
        got = self.subs()
        row, = got['rows']
        self.assertEqual((len(row['charges']), row['currency'], [(g['currency'], g['yearly']) for g in got['groups'] if g['yearly']]), (2, 'USD', [('USD', '144.00')]))

    def test_a_payment_the_payment_service_confirms_too_is_one(self):
        for days in (40, 10):
            self.paid(days, period='month', invoice=f'N-88{days}')
            self.mail('Ontvangstbewijs', f'Nimbus Pro € 9,00 transactie 77120{days}', {'role': 'receipt', 'about': 'subscription', 'supplier': 'Nimbus', 'plan': 'Pro', 'total': '9.00', 'currency': 'EUR', 'invoice': f'77120{days}'},
                      sender='PayPal <service@paypal.com>', on=on(1 - days))
        self.read()
        row, = self.subs()['rows']
        self.assertEqual(len(row['charges']), 2)

    def test_a_trial_that_was_paid_for_is_a_plan(self):
        self.mail('Proef', f'Nimbus Pro proef tot {on(-40)}', {'role': 'contract', 'about': 'subscription', 'supplier': 'Nimbus', 'plan': 'Pro', 'trial': True, 'ends': on(-40)},
                  sender='Nimbus <billing@nimbus.example>', on=on(-54))
        self.paid(40, period='month'); self.paid(10, period='month')
        self.read()
        got = self.subs()
        row, = got['rows']
        self.assertEqual((row.get('trial'), row.get('ends'), [(g['currency'], g['yearly']) for g in got['groups'] if g['yearly']]), (None, None, [('EUR', '108.00')]))

    def test_a_contract_that_goes_on_after_its_end_stays_on_the_list(self):
        self.mail('Contract', f'Nimbus Pro contract tot {on(-100)}', {'role': 'contract', 'about': 'subscription', 'supplier': 'Nimbus', 'plan': 'Pro', 'ends': on(-100)},
                  sender='Nimbus <billing@nimbus.example>', on=on(-120))
        self.paid(80, period='month')  # the last bill
        self.read()
        self.assertEqual(self.subs()['n'], 0)
        self.paid(40, period='month'); self.paid(10, period='month')
        self.read()
        self.assertEqual([r['name'] for r in self.subs()['rows']], ['Nimbus Pro'])

    def test_what_the_routine_confirms_is_on_the_list_and_steps_aside_for_the_contract(self):
        self.receipts()
        self.add()
        row, = self.subs()['rows']
        self.assertEqual((row['id'][:2], row['name'], row['price'], row['currency'], row['period']), ('r:', 'Notely Billing', '12.00', 'USD', 'month'))
        for days in (74, 44, 14):  # the reader gets to its mail
            self.paid(days, 'Notely', 'Team', '12.00', period='month')
        self.read()
        row, = self.subs()['rows']
        self.assertEqual((row['id'][:2], row['name']), ('c:', 'Notely Team'))

    def test_a_receipt_read_as_a_purchase_leaves_the_routines_row(self):
        mails = self.receipts()
        for event in mails:
            self.says[event] = [{'role': 'receipt', 'about': 'purchase', 'supplier': 'Notely', 'total': '12.00', 'currency': '$'}]
        self.add()
        self.read()
        with self.store.connect() as db:
            self.assertTrue(db.execute('SELECT count(*) FROM admin_buys').fetchone()[0])
        self.assertEqual([r['name'] for r in self.subs()['rows']], ['Notely Billing'])

    def test_what_the_routine_found_before_admin_was_there_is_on_it_too(self):
        self.app.config['admin'] = False
        self.receipts()
        self.add()
        self.assertEqual(len(self.todos()), 1)
        self.app.config['admin'] = True
        self.assertEqual(self.subs()['n'], 0)
        self.step()
        self.assertEqual([r['name'] for r in self.subs()['rows']], ['Notely Billing'])

    def test_the_routines_own_look_keeps_its_rows_up_to_date(self):
        self.receipts('Notely', 58, 28)
        self.add()
        self.assertEqual(self.subs()['rows'][0]['price'], '12.00')
        self.ask('choose', id=self.subs()['rows'][0]['id'], choice='keep')
        self.receipts('Notely', 2, total='$15.00')
        self.app.template('subscriptions').subs_found(soon=True)
        row, = self.subs()['rows']
        self.assertEqual((row['price'], row['before']['price'], row['before']['rose'], row['choice']), ('15.00', '12.00', True, 'keep'))
        self.assertGreater(row['next']['day'], on(20))

    def test_a_deleted_mail_takes_the_routines_row_along(self):
        *_, last = self.receipts()
        self.add()
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (last,))
        self.assertEqual(self.subs()['n'], 0)

    def test_ended_ones_leave_and_a_canceled_one_stays_until_its_end(self):
        self.paid(200, period='month')  # nothing since
        self.mail('Opgezegd', f'Opgezegd: Skyline van € 9,00, tot {on(20)}', {'role': 'canceled', 'about': 'subscription', 'supplier': 'Skyline', 'ends': on(20)}, sender='Skyline <hi@skyline.example>', on=on(-1))
        self.read()
        self.assertEqual([(r['name'], r['canceled']) for r in self.subs()['rows']], [('Skyline', True)])

    def test_a_utility_is_on_it_without_keep_or_cancel(self):
        self.mail('Voorschot', 'Wattly klant 771200 voorschot € 95,00 per maand', {'role': 'invoice', 'about': 'utility', 'utility': 'electricity', 'supplier': 'Wattly', 'customer': '771200',
                  'total': '95.00', 'currency': 'EUR', 'advance': True, 'period': 'month'}, sender='Wattly <facturen@wattly.example>', on=on(-3))
        self.read()
        row, = self.subs()['rows']
        self.assertEqual((row['kind'], row['utility']), ('utility', 'electricity'))
        with self.assertRaises(ValueError):
            self.ask('choose', id=row['id'], choice='cancel')
        self.assertEqual(self.app.template('subscriptions').subs_found(), [])

    # --- the owner's word

    def test_not_right_takes_it_off_for_good_and_undo_brings_it_back(self):
        self.receipts()
        self.add()
        for days in (70, 40, 10):
            self.paid(days, period='month')
        self.read()
        mine = {r['id'][:2]: r['id'] for r in self.subs()['rows']}
        self.assertEqual(set(mine), {'r:', 'c:'})
        undo = {k: self.ask('off', id=i, kind='subs')['undo'] for k, i in mine.items()}
        self.assertEqual(self.subs()['n'], 0)
        self.assertEqual(self.app.template('subscriptions').subs_found(), [])  # and nobody asks about it
        self.paid(1, period='month')
        self.read()
        self.assertEqual(self.subs()['n'], 0)
        for k, i in mine.items():
            self.ask('undo', undo=undo[k])  # all the page sends (puOff in dashboard/admin.js)
        self.assertEqual(self.subs()['n'], 2)

    def test_keep_on_the_page_is_kept_for_the_routine_and_its_open_to_do(self):
        self.receipts()
        self.add()
        todo, = self.todos()
        self.ask('choose', id=self.subs()['rows'][0]['id'], choice='keep')
        self.assertEqual([r['choice'] for r in self.view(todo['id'])[1]['subs']['rows']], ['keep'])
        self.assertEqual(self.app.template('subscriptions').subs_found(), [])
        self.assertEqual(self.subs()['rows'][0]['choice'], 'keep')
        self.ask('choose', id=self.subs()['rows'][0]['id'], choice='')
        self.assertNotIn('choice', self.subs()['rows'][0])
        self.assertEqual(len(self.app.template('subscriptions').subs_found()), 1)

    def test_cancel_only_hands_over_a_draft(self):
        self.paid(40, period='month'); self.paid(10, period='month')
        self.read()
        row, = self.subs()['rows']
        got = self.ask('choose', id=row['id'], choice='cancel')
        self.assertEqual((got['draft']['to'], got['draft']['subject']), ('billing@nimbus.example', 'Cancel my Nimbus Pro subscription'))
        self.assertEqual(self.subs()['rows'][0]['choice'], 'cancel')

    def test_only_the_owner_with_the_flag(self):
        with self.assertRaises(OwnerError):
            self.app.admin_action('admin_page', {'op': 'choose', 'id': 'c:1', 'choice': 'keep'}, False)
        with self.assertRaises(ValueError):
            self.ask('choose', id='c:nothing', choice='keep')

    # --- the routine

    def test_the_routine_asks_about_a_contract_without_a_model(self):
        self.paid(40, period='month'); self.paid(10, period='month')
        self.read()
        self.add()
        self.assertEqual(self.calls, [])
        todo, = self.todos()
        row, = self.view(todo['id'])[1]['subs']['rows']
        self.assertEqual((row['name'], row['amount'], row['period']), ('Nimbus Pro', '9.00', 'month'))
        self.act('subs_pick', suggestion_id=todo['id'], item=0, choice='keep')
        self.read(2)
        self.assertEqual(self.subs()['rows'][0]['choice'], 'keep')
        self.assertEqual(self.app.template('subscriptions').subs_found(), [])

    def test_two_plans_at_one_company_are_two_decisions(self):
        for days in (40, 10):
            self.paid(days, 'Skyline', 'Solo', '9.00', period='month', customer='4471')
            self.paid(days, 'Skyline', 'Family', '20.00', period='month', customer='9902')
        self.read()
        self.assertEqual(len(self.subs()['rows']), 2)
        solo = next(r for r in self.subs()['rows'] if r['plan'] == 'Solo')
        self.ask('choose', id=solo['id'], choice='keep')
        self.assertEqual({r['plan']: r.get('choice') for r in self.subs()['rows']}, {'Solo': 'keep', 'Family': None})
        self.assertEqual([c['name'] for c in self.app.template('subscriptions').subs_found()], ['Skyline Family'])

    def test_a_price_that_goes_up_is_asked_about_again(self):
        self.paid(40, period='month'); self.paid(10, period='month')
        self.read()
        self.ask('choose', id=self.subs()['rows'][0]['id'], choice='keep')
        self.mail('Nieuwe prijs', f'Nimbus Pro klant 4471 kost vanaf {on(12)} € 11,00 per maand', {'role': 'notice', 'about': 'subscription', 'supplier': 'Nimbus', 'plan': 'Pro', 'new_price': '11.00',
                  'new_from': on(12), 'currency': 'EUR', 'period': 'month'}, sender='Nimbus <billing@nimbus.example>', on=on(-1))
        self.read()
        self.assertEqual(self.subs()['rows'][0]['change']['price'], '11.00')
        found, = self.app.template('subscriptions').subs_found()
        self.assertEqual((found['amount'], found['change']['kind'], found['change']['from']), ('11.00', 'up', '9.00'))

    def test_without_the_flag_the_routine_is_as_it_was(self):
        self.app.config['admin'] = False
        self.receipts()
        self.add()
        self.assertEqual((len(self.calls), len(self.todos()), self.contracts()), (1, 1, []))

    def test_ask_counts_each_once(self):
        self.receipts()
        self.add()
        for days in (74, 44, 14):
            self.paid(days, 'Notely', 'Team', '12.00', period='month')
        self.read()
        from machine.admin import find
        with self.store.connect() as db:
            found, total = find.search(db, {'kind': 'subscription', 'words': []}, set)
        self.assertEqual((len(found), total['contracts']), (1, 1))

    def test_the_list_is_quick_with_many(self):
        row = {'supplier': 'Nimbus', 'price': '9.00', 'currency': 'EUR', 'period': 'month', 'next': {'day': on(9), 'how': 'worked out'}, 'side': 'personal', 'charges': [{'on': on(-20), 'total': '9.00', 'currency': 'EUR', 'event': 1}] * 40,
               'yearly': {'total': '108.00', 'currency': 'EUR', 'how': 'worked out'}, 'papers': [{'event': 1, 'role': 'receipt', 'at': on(-20)}] * 40}
        with self.store.connect() as db:
            db.executemany("INSERT INTO admin_contracts(id,kind,next_on,said) VALUES(?,'subscription',?,?)", [(f'c:{n}', on(9), json.dumps({**row, 'supplier': f'Nimbus {n}'})) for n in range(subs.READ)])
            began = time.monotonic()
            got = subs.section(db, TODAY.isoformat(), 50)
        self.assertEqual((len(got['rows']), got['n']), (50, subs.READ))
        self.assertLess(time.monotonic() - began, 1.5)


if __name__ == '__main__':
    unittest.main()
