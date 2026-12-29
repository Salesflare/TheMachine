"""Admin's second look at mail read before (machine/admin/second.py): what it asks about, what it adds and never changes, its
budget and its end. Made-up mail and stand-in models: no model call, no send."""
import json
import re
import time
import unittest
from unittest import mock

from machine.admin import documents, papers, second
from tests import test_admin

GIFT = {'role': 'notice', 'about': 'voucher', 'supplier': 'Lantaarn', 'contract': 'LNT-4471', 'total': '50.00', 'currency': 'EUR', 'ends': '2028-03-03'}


class Second(unittest.TestCase):
    small, model, mail, step, read, contracts = (getattr(test_admin.Admin, k) for k in ('small', 'model', 'mail', 'step', 'read', 'contracts'))

    def setUp(self):
        test_admin.Admin.setUp(self)
        self.app.admin_gives_way = lambda since: None
        self.app.admin_waits = lambda: None
        p = mock.patch('machine.app.admin_second.now', lambda: test_admin.NOW); p.start(); self.addCleanup(p.stop)
        for name, value in (('active', lambda: False), ('last_seen', lambda: 0)):
            p = mock.patch(f'machine.notify.{name}', value); p.start(); self.addCleanup(p.stop)

    def state(self, name):
        with self.store.connect() as db:
            return papers.state(db, name)

    def before(self):
        """Mail an earlier version read: of the gift card it kept nothing, of the insurance only what it cost."""
        gift = self.mail('Je cadeaubon', 'Waarde € 50,00. Code LNT-4471. Geldig tot 3 maart 2028.', sender='Lantaarn <winkel@lantaarn.example>', on='2026-03-03')
        self.mail('Factuur', 'Polis AT-771820, € 612,40 per jaar', {'role': 'invoice', 'about': 'subscription', 'supplier': 'Atlas', 'contract': 'AT-771820', 'total': '612.40', 'currency': 'EUR', 'period': 'year', 'date': '2026-01-12'},
                  sender='Atlas <klant@atlas.example>', on='2026-01-12')
        terms = self.mail('Voorwaarden', 'Polis AT-771820, € 700,00. Loopt tot 31 januari 2027, opzeggen twee maanden vooraf.', sender='Atlas <klant@atlas.example>', on='2026-02-01')
        self.mail('Nieuwsbrief', 'Referentie 88120-4: alles over lampen', sender='Lampen <news@lampen.example>', on='2026-03-05')
        self.read()
        with self.store.connect() as db:
            db.execute("UPDATE admin_state SET value='1' WHERE name='bottom'")
            papers.state(db, 'near', 'done')
            papers.forget(db, 'second')
            second.begin(db, '2026-06-21T00:00:00+00:00')
        self.says[gift] = [GIFT]
        self.says[terms] = [{'role': 'contract', 'about': 'subscription', 'supplier': 'Atlas', 'contract': 'AT-771820', 'total': '700.00', 'currency': 'EUR', 'period': 'year', 'ends': '2027-01-31',
                             'notice': {'months': 2, 'says': 'twee maanden'}, 'renews': True}]
        self.asked.clear(), self.questions.clear()
        return gift, terms

    def small(self, prompt):
        self.questions.append(prompt)
        return json.dumps({'yes': [int(n) for n in re.findall(r'(?m)^(\d+)\. ', prompt)]})

    def round(self):
        self.app._admin_thread = None
        if not self.app.admin_second():
            return False
        self.app._admin_thread.join()
        return True

    def test_it_adds_and_changes_nothing_that_was_there(self):
        self.before()
        (was,) = self.contracts()
        for _ in range(8):
            self.round()
        self.assertEqual(self.state('second'), 'done')
        self.assertEqual((len(self.questions), len(self.asked)), (1, 1))
        self.assertNotIn('Nieuwsbrief', self.questions[0], 'no day ahead in it')
        rows = {r.get('supplier'): r for r in self.contracts()}
        now = rows['Atlas']
        self.assertEqual({k: now[k] for k in was if k not in ("papers", "of")}, {k: v for k, v in was.items() if k not in ("papers", "of")})
        self.assertEqual((now['price'], now['ends'], now['notice_by'], now['renews']), ('612.40', '2027-01-31', '2026-11-30', True))
        with self.store.connect() as db:
            self.assertEqual([x['name'] for x in documents.section(db, '2026-06-20', 9)['rows']], ['Lantaarn'])
            self.assertEqual(db.execute("SELECT count(*) FROM admin_state WHERE name GLOB 'second-line:*' OR name GLOB 'second-read:*' OR name='second-ask'").fetchone()[0], 0)
        self.assertFalse(self.round(), 'never twice')

    def test_it_waits_for_a_quiet_moment_and_can_be_stopped(self):
        self.before()
        with mock.patch('machine.notify.last_seen', time.time):
            self.assertFalse(self.round())
        self.app.config[second.CONFIG] = False
        self.assertFalse(self.round())
        self.app.config.pop(second.CONFIG)
        self.app.admin_gives_way = lambda since: 1
        self.assertFalse(self.round())

    def test_no_word_of_a_message_is_kept_in_the_state(self):
        self.before()
        self.app.admin_small = lambda prompt: 'no answer'
        self.round()
        with self.store.connect() as db:
            held = ' '.join(r[0] for r in db.execute('SELECT value FROM admin_state'))
        self.assertIn('"tries": 1', held)
        self.assertNotIn('cadeaubon', held)
        for _ in range(6):
            self.round()
        self.assertEqual(self.state('second'), 'done', 'asked twice, then left')

    def test_it_ends_with_its_budget(self):
        self.before()
        with self.store.connect() as db:
            papers.state(db, 'second-used', second.TOKENS - 10)
        self.round()
        self.assertEqual((self.state('second'), self.questions), ('done', []))

    def test_a_machine_that_reads_with_this_version_first_has_none(self):
        self.step()
        self.assertEqual(self.state('second'), 'done')

    def test_a_day_ahead(self):
        for text in ('Geldig tot 31 mei 2028', 'valid until 31 December 2026', '有効期限：2027年5月31日', 'bis 31.12.2026'):
            self.assertTrue(second.ahead(text, '2026-06-01'), text)
        for text in ('© 2026 Acme', 'sinds 2019', 'reference 20269912'):
            self.assertFalse(second.ahead(text, '2026-06-01'), text)


if __name__ == '__main__':
    unittest.main()
