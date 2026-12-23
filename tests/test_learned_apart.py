"""The dashboard's status only counts what was learned and names it by a mark; Learning asks for it (api/learned) when
the mark is another. So the mark has to change with everything Learning shows of it, and nothing may be missing there."""
import json
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
from machine.web.serving import dashboard_status, facts_mark


class LearnedApart(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'l.sqlite')
        with self.store.connect() as db:
            for n in range(4):
                db.execute("INSERT INTO facts(decision_id,text,created_at,kind) VALUES(?,?,?,?)", (f'd{n}', f'Likes tea {n}', f'2026-06-0{n + 1}T00:00:00+00:00', 'draft' if n == 3 else 'fact'))

    def shown(self):
        full = self.store.snapshot([])
        page = dashboard_status(full)
        self.assertNotIn('facts', page)
        self.assertEqual(page['facts_count'], len(full['facts']))
        self.assertEqual(self.store.learned(), full['facts'])  # what Learning asks for is what the status carried
        self.assertEqual(page['facts_mark'], facts_mark(self.store.learned()))
        return page['facts_mark']

    def test_the_mark_is_another_after_every_change_and_the_same_without_one(self):
        first = self.shown()
        self.assertEqual(first, self.shown())
        self.assertEqual(first, facts_mark(json.loads(json.dumps(self.store.learned()))))
        seen = {first}
        for change in ("UPDATE facts SET text='Likes coffee' WHERE id=2",
                       "UPDATE facts SET valid_until='2027-01-01' WHERE id=2",
                       "UPDATE facts SET kept_at='2026-07-01' WHERE id=1",
                       "UPDATE facts SET removed_at='2026-07-01T00:00:00+00:00',merged_into='fact:2' WHERE id=3",
                       "INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('n9','person','Robin',1,1,'{}')|INSERT INTO fact_about(fact_id,node_id,by,created_at) VALUES(1,'n9','me','2026-07-01')",
                       "UPDATE graph_nodes SET name='Robin Field' WHERE id='n9'",
                       "INSERT INTO facts(decision_id,text,created_at,kind) VALUES('d9','Likes juice','2026-06-09T00:00:00+00:00','fact')"):
            with self.store.connect() as db:
                for sql in change.split('|'):
                    db.execute(sql)
            mark = self.shown()
            self.assertNotIn(mark, seen, change)
            seen.add(mark)

    def test_the_command_line_still_gets_them_all(self):
        self.assertEqual(len(self.store.snapshot([])['facts']), 4)


if __name__ == '__main__':
    unittest.main()
