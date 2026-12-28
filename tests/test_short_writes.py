"""A write reads and works out what it needs before it takes the write lock: everyone else's write waits for it. Each place that once
read a whole table under it is measured here on a store with thousands more rows, in SQLite's own steps (tests/growth/holds.py), never
by the clock. tests/test_growth.py does the same for every page, tool and background step."""
import json
import sys
import unittest
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent / 'growth')]
import holds
import test_connector_leaddelta as td
import test_graph as tg
import test_linkedin_connections as tl
import test_roles_backlog as tr
from machine.people import leaddelta, linkedin_connections
from machine.store import core, facts

MORE, GROWS = 3000, 3000  # more rows; one step for each of them under the lock is too many


class ShortWrites(unittest.TestCase):
    def grows(self, call, more):
        """The longest write of call() holds the lock for about as many steps once more() filled the store."""
        found = []
        for before in (lambda: None, more):
            before()
            held = []
            with holds.watched(held.append, 20):
                call()
            self.assertTrue(held, 'it wrote')
            found.append(max(held, key=lambda hold: hold.steps))
        self.assertLess(found[1].steps - found[0].steps, GROWS, f'{found[0].steps:,} steps under the write lock, and with {MORE:,} more rows {found[1].steps:,}: '
                        f'{found[1].holder}, most of them in {found[1].worst}')

    @staticmethod
    def people(store):
        with store.connect() as db:
            db.executemany("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,?,1,'{}')",
                           [(f'email:p{n}@many.example', f'Person {n}', .2 if n else 1) for n in range(MORE)])  # one of them close enough to ask about

    def test_who_a_roles_run_asks_about_is_found_first(self):
        case = tr.RolesBacklog('setUp')
        case.setUp()
        self.addCleanup(case.doCleanups)
        hours = iter((0, 48))

        def run():
            started = case.step(next(hours))
            self.assertTrue(started)
            case.end(started, 'complete')
        self.grows(run, lambda: self.people(case.store))

    def test_a_message_taken_out_is_looked_up_in_the_reviews(self):
        case = tg.Graph('setUp')
        case.setUp()
        self.addCleanup(case.doCleanups)
        mails = [tg.mail(n, 'Kim Bell <kim@client.com>', 'sam@acme.com') for n in (2, 3)]
        case.add(*mails)
        with case.store.connect() as db:
            account = db.execute('SELECT account_id FROM events WHERE source_id=?', (mails[0]['source_id'],)).fetchone()[0]
        left = iter(mails)

        def reviews():
            with case.store.connect() as db:
                db.executemany("INSERT INTO analyses(id,items,status,started_at) VALUES(?,?,'complete',?)",
                               [(f'r{n}', json.dumps([{'id': 10_000 + n, 'version': 1}]), tg.NOW.isoformat()) for n in range(MORE)])

        def taken_out():
            with case.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                self.assertEqual(core.exclude_sources(db, account, [next(left)['source_id']]), 1)
        self.grows(taken_out, reviews)

    def test_a_page_of_connections_is_matched_against_people_read_first(self):
        case = tl.LinkedInConnections('setUp')
        case.setUp()
        self.addCleanup(case.doCleanups)
        now = iter(('2026-11-09T10:00:00+00:00', '2026-11-20T10:00:00+00:00'))
        read = tl.Reader([[tl.conn('Ada Quill', 'Head of Ops at Globex')]])
        self.grows(lambda: self.assertEqual(linkedin_connections.step(case.store.connect, {}, tl.ACCOUNT, read, next(now)).get('seen'), 1),
                   lambda: self.people(case.store))

    def test_a_projects_organization_is_worked_out_before_it_is_written(self):
        case = tg.Graph('setUp')
        case.setUp()
        self.addCleanup(case.doCleanups)

        def projects():
            with case.store.connect() as db:
                db.executemany('INSERT INTO projects(name,created_at) VALUES(?,?)', [(f'Project {n}', tg.NOW.isoformat()) for n in range(MORE)])
        case.add(tg.mail(2, 'Kim Bell <kim@client.com>', 'sam@acme.com'))
        self.grows(case.build, projects)

    def test_facts_are_put_on_pages_one_person_at_a_time(self):
        case = tl.LinkedInConnections('setUp')
        case.setUp()
        self.addCleanup(case.doCleanups)
        with case.store.connect() as db:
            ids = [db.execute('INSERT INTO facts(text,decision_id,created_at) VALUES(?,?,?)', (f'Fact {n}', f'd{n}', tl.NOW)).lastrowid for n in range(5)]
            db.executemany("INSERT INTO fact_about(fact_id,node_id,by,created_at) VALUES(?,'email:ada@globex.example','review',?)", [(i, tl.NOW) for i in ids])

        def put():
            with case.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                facts.sorted_facts(db, [[i, 'them', None] for i in ids], {})
        self.grows(put, lambda: self.people(case.store))

    def test_connections_of_leaddelta_are_matched_some_at_a_time(self):
        case = td.LeadDeltaTests('setUp')
        case.setUp()
        self.addCleanup(case.doCleanups)

        def listed(start, end):
            with case.store.connect() as db:
                for n in range(start, end):
                    case.node(db, f'email:c{n}@many.example', f'Contact {n}')
                leaddelta.keep(db, 'leaddelta', [{'id': f'c{n}', 'name': f'Contact {n}', 'emails': [f'c{n}@many.example'], 'phones': [],
                                                  'title': 'Engineer', 'company': 'Globex', 'location': 'Ghent'} for n in range(start, end)], td.NOW)
        listed(0, 60)
        self.grows(lambda: leaddelta.match(case.store.connect, td.NOW), lambda: listed(60, MORE))


if __name__ == '__main__':
    unittest.main()
