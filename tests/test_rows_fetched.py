"""A page's ids come from the database in one row. SQLite's module gives the other threads a turn at every row it hands over, so
beside a sync or a review each row waits for up to a millisecond: a close contact's page read some 25,000 of them."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
from machine.graph import core as graph
from machine.graph import doc_links, labels
from machine.store import done_tally
from machine.todos import clear_pace, still_needed

AT = '2026-10-%02dT%02d:00:00+00:00'


class RowsFetched(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite', protect=True)

    def fill(self, count):
        self.store.commit_page('acct', {}, [{'account_id': 'acct', 'source_id': f'm{i}', 'kind': 'calendar.event' if i % 5 == 0 else 'gmail.message',
                                             'occurred_at': AT % (i % 28 + 1, i % 24), 'title': f'Subject {i}', 'body': 'zebra', 'deleted': False,
                                             'metadata': {'thread_id': f't{i}', 'from': 'Pat <pat@example.com>'}} for i in range(count)])
        with self.store.connect() as db:
            graph.ensure(db)
            db.execute('DELETE FROM graph_events'); db.execute('DELETE FROM graph_nodes')
            db.executemany("INSERT INTO graph_nodes(id,kind,name,signals,strength,info) VALUES(?,'person',?,1,?,?)",
                           [('email:pat@example.com', 'Pat', 9, json.dumps({'role': 'Accountant'}))]
                           + [(f'email:p{i}@example.com', f'Person {i}', 1, json.dumps({'role': ''} if i % 2 else {})) for i in range(count)])
            for i, at in db.execute('SELECT id,occurred_at FROM events').fetchall():
                db.execute('INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,?,1)', ('email:pat@example.com', i, at, i % 7 == 0))

    def fetched(self, call):
        """(what it gives, the rows handed over for it)."""
        with self.store.connect() as db:
            made, count = db.row_factory, [0]

            def row(cursor, values):
                count[0] += 1
                return made(cursor, values) if made else values
            db.row_factory = row
            real = db.cursor

            def cursor(*args, **kwargs):
                found = real(*args, **kwargs)

                class Plain:  # a cursor for values as stored: counted too
                    row_factory = None

                    def execute(self, sql, parameters=()):
                        found.row_factory = lambda _, values: (count.__setitem__(0, count[0] + 1), values)[1]
                        return found.execute(sql, parameters)
                return Plain()
            db.cursor = cursor
            try:
                return call(db), count[0]
            finally:
                del db.cursor

    def test_a_contact_with_four_times_the_messages_costs_no_more_rows(self):
        seen = {}
        for count in (100, 400):
            self.fill(count)
            with self.store.connect() as db:
                ids = {r[0] for r in db.execute('SELECT id FROM events')}
            calls = {'documents': lambda db: doc_links._ids(db, 'email:pat@example.com'),
                     'messages': lambda db: graph.timeline(db, 'email:pat@example.com', only_events='messages'),
                     'labels': lambda db: labels.exact(db, 'accountant'),
                     'pace': clear_pace.seconds}
            got = {name: self.fetched(call) for name, call in calls.items()}
            self.assertEqual(set(got['documents'][0]), ids)
            self.assertEqual(got['labels'][0], [{'id': 'email:pat@example.com', 'kind': 'person', 'name': 'Pat'}])
            self.assertGreater(len(got['messages'][0]), count // 2)
            seen[count] = {name: rows for name, (_, rows) in got.items()}
        self.assertEqual(seen[100], seen[400])

    def test_the_to_do_list_reads_who_its_to_dos_are_about_and_the_done_ones_in_a_few_rows(self):
        """A list build fetched 62,059 rows on a large Machine, and took 18.5 s for 1.4 s of its own work."""
        seen = {}
        for count in (100, 400):
            self.fill(count)
            with self.store.connect() as db:
                ids = [r[0] for r in db.execute('SELECT id FROM events ORDER BY id')]
                strengths = [r[0] for r in db.execute("SELECT strength FROM graph_nodes WHERE id='email:pat@example.com'")]
                db.executemany("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at,closed_decision_id) VALUES(?,?,'T','B','[]','[\"acct\"]','completed',?,?)",
                               [(f'd{count}-{i}', f'd{count}-{i}', AT % (i % 28 + 1, i % 24), f'x{count}-{i}') for i in range(count)])
                db.executemany("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at,actor) VALUES(?,?,'complete','','dashboard',?,'owner')",
                               [(f'x{count}-{i}', f'd{count}-{i}', AT % (i % 28 + 1, i % 24)) for i in range(count)])
            card = {'id': 'one', 'title': 'Reply to Pat', 'body': '', 'awaiting': None, 'created_at': AT % (1, 1), 'event_ids': json.dumps(ids)}
            calls = {'people': lambda db: graph.card_people(db, ids, card=card, rows={}), 'done': lambda db: self.store.done_rows(db),
                     'tally': lambda db: done_tally.owner_dones(db, '2026-01-01'), 'touched': lambda db: still_needed.last_touch(db, [card], dt.timezone.utc)}
            got = {name: self.fetched(call) for name, call in calls.items()}
            self.assertEqual([(p['id'], p['name'], p['role']) for p in got['people'][0][0]], [('email:pat@example.com', 'Pat', 'Accountant')])
            self.assertEqual(got['people'][0][1], round(strengths[0], 3))
            done = got['done'][0]
            self.assertEqual({r['id'] for r in done if r['id'].startswith(f'd{count}-')}, {f'd{count}-{i}' for i in range(count)})
            self.assertEqual([r['closed_at'] for r in done], sorted((r['closed_at'] for r in done), reverse=True))
            with self.store.connect() as db:  # the same as with their titles, read row by row
                self.assertEqual([(r['id'], r['closed_at'], r['scope']) for r in done], [(r['id'], r['closed_at'], r['scope']) for r in self.store.done_rows(db, titles=True)])
            self.assertGreaterEqual(len(got['tally'][0]), count)
            self.assertEqual(got['touched'][0]['one'].isoformat()[:10], '2026-10-28')
            seen[count] = {name: rows for name, (_, rows) in got.items()}
        self.assertEqual({k: v for k, v in seen[100].items() if k != 'tally'}, {k: v for k, v in seen[400].items() if k != 'tally'})
        self.assertLess(seen[400]['tally'] - seen[100]['tally'], 5)


if __name__ == '__main__':
    unittest.main()
