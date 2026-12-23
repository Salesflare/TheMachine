"""The dashboard's status carries the newest deliveries and a count; the older ones come a page at a time, each once
(Store.deliveries_page). The command line's status keeps them all."""
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
from machine.store import views


class DeliveriesPage(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'd.sqlite')
        with self.store.connect() as db:
            for n in range(80):  # three at each moment: a page can end between them
                self.add(db, n)

    def add(self, db, n):
        db.execute("INSERT INTO suggestions(id,title,body,event_ids,account_ids,status,created_at,dedupe_key) VALUES(?,?,'','[]','[]','completed','2026-06-01T00:00:00+00:00',?)",
                   (f's{n}', f'Card {n}', f's{n}'))
        db.execute("INSERT INTO deliveries(suggestion_id,status,updated_at) VALUES(?,'sent',?)", (f's{n}', f'2026-06-01T00:{n // 3:02d}:00+00:00'))

    def test_every_delivery_comes_once_in_order_also_with_new_ones_meanwhile(self):
        whole = [d['suggestion_id'] for d in self.store.snapshot([])['deliveries']]
        self.assertEqual((len(whole), whole[0], whole[-1]), (80, 's79', 's0'))
        status = self.store.snapshot([], newest=True)
        self.assertEqual(([d['suggestion_id'] for d in status['deliveries']], status['deliveries_count']), (whole[:views.DELIVERIES_SHOWN], 80))
        self.assertEqual((status['deliveries'][0]['title'], set(status['deliveries'][0])),
                         ('Card 79', {'suggestion_id', 'status', 'updated_at', 'error', 'needs_edit', 'title'}))
        found, cursor = [], status['deliveries_next']
        while cursor:
            with self.store.connect() as db:
                self.add(db, 100 + len(found))
            page = self.store.deliveries_page(cursor)
            found, cursor = found + [d['suggestion_id'] for d in page['deliveries']], page['deliveries_next']
        self.assertEqual(found, whole[views.DELIVERIES_SHOWN:])

    def test_exactly_a_page_has_no_next_one_and_a_wrong_cursor_is_refused(self):
        with self.store.connect() as db:
            db.execute('DELETE FROM deliveries WHERE rowid>?', (views.DELIVERIES_SHOWN,))
        self.assertIsNone(self.store.snapshot([], newest=True)['deliveries_next'])
        with self.assertRaises(ValueError):
            self.store.deliveries_page("2026|1 OR 1")


if __name__ == '__main__':
    unittest.main()
