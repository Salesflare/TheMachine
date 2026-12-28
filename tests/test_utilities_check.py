"""Utilities check, the routine template (flag `admin`; machine/admin/utilities.py, machine/app/utilities.py): which contract is due, at most
once a year and once per new price, no model, one to-do whose own run is told how to compare and never to switch. Made-up mail."""
import datetime as dt
import unittest

import timeutil
from machine.admin import utilities
from machine.routines import core as routines
from machine.routines import templates as routine_templates
from tests import test_admin, test_admin_subs

TODAY = test_admin_subs.TODAY
on = test_admin_subs.on


class Check(unittest.TestCase):
    act, todos = (getattr(test_admin_subs.Subs, k) for k in ('act', 'todos'))
    small, model, mail, step, read, contracts, ask, confirm = (getattr(test_admin_subs.Subs, k) for k in ('small', 'model', 'mail', 'step', 'read', 'contracts', 'ask', 'confirm'))
    setUp = test_admin_subs.Subs.setUp

    def bill(self, days, supplier='Wattly', utility='electricity', **said):
        words = ' '.join(str(v) for v in said.values())
        return self.mail('Factuur', f'{supplier} klant 771200 voorschot € 95,00 per maand {words}', {'role': 'invoice', 'about': 'utility', 'utility': utility, 'supplier': supplier, 'customer': '771200',
                         'total': '95.00', 'currency': 'EUR', 'advance': True, 'period': 'month', **said}, sender=f'{supplier} <facturen@{supplier.lower()}.example>', on=on(-days))

    def due(self, day=None):
        with self.store.connect() as db:
            return [(x['row']['supplier'], x['why'], x['day']) for x in utilities.due(db, day or TODAY.isoformat())]

    def run_it(self):
        """Add it, which runs it once now: its to-dos."""
        self.act('routine_template', key='utilities')
        self.app.routines_step()
        with self.store.connect() as db:
            return [dict(r) for r in db.execute("SELECT * FROM suggestions WHERE dedupe_key LIKE 'admin-check:%' ORDER BY created_at")]

    def test_only_with_admin_on(self):
        self.assertIn('utilities', [t['key'] for t in self.app.routines_view()['templates']])
        self.app.config['admin'] = False
        self.assertNotIn('utilities', [t['key'] for t in self.app.routines_view()['templates']])

    def test_due_when_it_ends_soon_or_the_last_day_to_cancel_is_near(self):
        self.bill(3, ends=on(80), notice_by=on(50))
        self.bill(3, 'Netly', 'internet', ends=on(200))
        self.read(2)
        self.assertEqual(self.due(), [('Wattly', 'notice', on(50))])

    def test_a_contract_without_an_end_waits_until_it_is_old_enough(self):
        self.bill(33); self.bill(3)
        self.read(2)
        self.assertEqual(self.due(), [])
        self.bill(330)
        self.read(2)
        self.assertEqual(self.due(), [('Wattly', 'year', None)])

    def test_water_a_subscription_and_one_taken_off_are_never_due(self):
        self.bill(330, 'Aqua', 'water'); self.bill(3, 'Aqua', 'water')
        self.bill(3, ends=on(20))
        self.read(3)
        self.assertEqual([x[0] for x in self.due()], ['Wattly'])
        self.ask('off', id=self.ask()['subs']['rows'][0]['id'], kind='subs')
        self.assertEqual(self.due(), [])

    def test_one_quiet_to_do_without_a_model_then_not_again_for_a_year(self):
        self.bill(3, ends=on(40))
        self.read(2)
        self.asked = []
        todo, = self.run_it()
        self.assertEqual((todo['title'], self.asked, self.calls), ('Check if Wattly is still a good deal', [], []))
        self.assertIn('The contract ends on', todo['body'])
        self.assertIn('about €1,140 a year', todo['body'])
        self.assertEqual(self.due(), [])  # it is open
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='completed'")
        self.assertEqual((self.due(), self.due(on(30))), ([], []))

    def test_a_new_price_is_checked_once_more(self):
        self.bill(3, ends=on(40))
        self.read(2)
        self.run_it()
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='completed'")
        self.mail('Nieuw tarief', f'Wattly klant 771200 vanaf {on(25)} € 120,00 per maand', {'role': 'notice', 'about': 'utility', 'utility': 'electricity', 'supplier': 'Wattly', 'customer': '771200',
                  'new_price': '120.00', 'new_from': on(25), 'currency': 'EUR'}, sender='Wattly <facturen@wattly.example>', on=on(-1))
        self.read(2)
        self.assertEqual(self.due(), [('Wattly', 'price', on(25))])
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            utilities.checked(db, utilities.due(db, TODAY.isoformat())[0]['row'], TODAY.isoformat())
        self.assertEqual(self.due(), [])

    def test_one_the_owner_did_not_want_never_comes_back(self):
        self.bill(330); self.bill(3)
        self.read(2)
        self.run_it()
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='rejected'")
        self.assertEqual((self.due(), self.due(on(400))), ([], []))

    def test_nothing_due_is_nothing_new(self):
        self.assertEqual(self.run_it(), [])
        with self.store.connect() as db:
            self.assertEqual([r['state'] for r in db.execute('SELECT state FROM routine_runs')], ['nothing'])

    def test_its_run_is_told_the_rules_and_the_facts_and_no_other_is(self):
        self.bill(3, ends=on(40), meter='541448860001234567')
        self.read(2)
        todo, = self.run_it()
        lines = self.app.template('utilities').utilities_lines({'suggestion_id': todo['id']})
        for part in ('Never sign up, switch, cancel', 'official', '"supplier": "Wattly"', '541448860001234567', on(40)):
            self.assertIn(part, lines)
        other = self.store.suggest('x', 'Call Sam', 'Call Sam back', [1], 'now')
        self.assertEqual(self.app.template('utilities').utilities_lines({'suggestion_id': other['id']}), '')
        self.app.config['admin'] = False
        self.assertEqual(self.app.template('utilities').utilities_lines({'suggestion_id': todo['id']}), '')

    def test_edited_words_stay_with_its_own_code_and_reach_the_run(self):
        self.assertEqual(routine_templates.bound('template:utilities'), 'utilities')
        self.bill(3, ends=on(40))
        self.read(2)
        todo, = self.run_it()
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            rid = routine_templates.live(db, 'utilities')['id']
            routines.change_instructions(db, rid, 'Only green energy, please.', self.app.routines_stamp())
        self.assertIn('Only green energy, please.', self.app.template('utilities').utilities_lines({'suggestion_id': todo['id']}))

    def test_a_deleted_bill_leaves_no_facts(self):
        self.bill(3, ends=on(40))
        self.read(2)
        todo, = self.run_it()
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1')
        lines = self.app.template('utilities').utilities_lines({'suggestion_id': todo['id']})
        self.assertNotIn('Wattly', lines)
        self.assertIn('are gone', lines)


if __name__ == '__main__':
    unittest.main()
