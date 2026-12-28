"""One job move told once (machine/people/job_news.py), whichever of LinkedIn's connections, its Catch Up page, its mails and
LeadDelta sees it, in whatever order. Every person here is made up."""
import importlib.util
import itertools
import json
import tempfile
import unittest
from pathlib import Path

from machine.graph import core as graph
from machine.people import crm, job_news
from machine.sources import detail_sources, enrichment

spec = importlib.util.spec_from_file_location('job_news_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)

ADA, ADA_WA = 'email:ada@globex.example', 'wa:00000000031'
NOW = '2026-11-20T12:00:00+00:00'
CTO = {'title': 'CTO', 'company': 'Initech'}


def on(day, month=11):
    return f'2026-{month:02d}-{day:02d}T09:00:00+00:00'


class JobNewsTests(unittest.TestCase):
    def setUp(self):
        self.fresh()

    def fresh(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = a.Store(Path(temp.name) / 'events.sqlite')
        with self.store.connect() as db:
            graph.ensure(db)
            crm.ensure(db)
            enrichment.fact_tables(db)
            detail_sources.ensure(db)
            enrichment.set_pref(db, 'detail_sources', 'on')
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person','Ada Quill',1,1,?)",
                       (ADA, json.dumps({'identifiers': [ADA, ADA_WA], 'profile': {}})))

    def moved(self, new, at, route, node=ADA, **more):
        with self.store.connect() as db:
            return job_news.moved(db, node, new, at, route, now=NOW, **more)

    def lines(self):
        with self.store.connect() as db:
            return [json.loads(r[0]) for r in db.execute("SELECT new FROM record_changes WHERE field='job' ORDER BY at,id")]

    def facts(self):
        with self.store.connect() as db:
            return {f: v[0] for f, v in (enrichment.people_facts(db, ('title', 'company'), [ADA]).get(ADA) or {}).items()}

    def says(self, source, day, rank=enrichment.STATED, **fields):
        with self.store.connect() as db:
            enrichment.offer_facts(db, [([ADA], fields, rank)], source, day)

    def test_every_order_of_the_four_routes_is_one_line(self):
        ways = {'connections': {'title': 'CTO', 'company': 'Initech Europe'}, 'leaddelta': {'title': 'Cto', 'company': 'Initech Inc.'},
                'catch_up': {}, 'mail': {'title': 'Chief Technology Officer', 'company': 'Initech'}}
        for order in itertools.permutations(ways):
            self.fresh()
            got = [self.moved(ways[route], on(8 + n), route) for n, route in enumerate(order)]
            self.assertEqual(got, ['new', 'same', 'same', 'same'], order)
            (line,) = self.lines()
            self.assertEqual([r['route'] for r in line['routes']], list(order))
            self.assertIn('Initech', line['company'])

    def test_that_they_moved_is_completed_by_the_route_that_knows_where_to(self):
        self.assertEqual(self.moved({}, on(10), 'catch_up'), 'new')
        self.assertEqual(self.moved(CTO, on(12), 'mail', event=7), 'same')
        (line,) = self.lines()
        self.assertEqual((line['title'], line['company']), ('CTO', 'Initech'))
        with self.store.connect() as db:
            told = job_news.told(db, ADA_WA)
            shown = crm.changes(db, graph.resolve(db, ADA))
        self.assertEqual((told['at'], [r['route'] for r in told['routes']]), (on(10), ['catch_up', 'mail']))
        self.assertNotIn('routes', shown[0]['new'])

    def test_an_imported_list_counts_only_until_linkedin_says_where_to(self):
        self.moved({}, on(10), 'catch_up')
        self.moved({'title': 'Tech lead', 'company': 'Initech'}, on(12), 'leaddelta')
        self.assertEqual([self.lines()[0][k] for k in ('title', 'via')], ['Tech lead', 'LeadDelta'])
        self.moved(CTO, on(13), 'mail')
        self.assertEqual([self.lines()[0][k] for k in ('title', 'via')], ['CTO', 'LinkedIn'])

    def test_another_company_or_the_next_title_at_the_same_route_is_a_new_move(self):
        self.moved(CTO, on(8), 'connections')
        self.assertEqual(self.moved({'title': 'CTO', 'company': 'Hooli'}, on(12), 'mail'), 'new')
        self.assertEqual(self.moved({'title': 'CEO', 'company': 'Hooli'}, on(15), 'mail'), 'new')
        self.assertEqual(len(self.lines()), 3)

    def test_after_sixty_days_it_is_another_move_unless_all_of_it_is_the_same(self):
        self.moved(CTO, on(1, 8), 'connections')
        self.assertEqual(self.moved({'title': 'cto', 'company': 'Initech'}, on(12), 'leaddelta'), 'same')
        self.assertEqual(self.moved({}, on(12), 'catch_up'), 'new')

    def test_an_old_one_is_no_news_but_its_details_are_kept(self):
        self.assertEqual(self.moved(CTO, on(1), 'mail'), 'older')
        self.assertEqual(self.facts(), {'title': 'CTO', 'company': 'Initech'})

    def test_a_move_counts_over_what_two_older_sources_say(self):
        self.says('linkedin', on(1, 9), title='Engineer', company='Globex')
        self.says('slack', on(2, 9), title='Engineer', company='Globex')
        self.moved(CTO, on(12), 'catch_up')
        self.assertEqual(self.facts(), {'title': 'CTO', 'company': 'Initech'})
        with self.store.connect() as db:
            (row,) = db.execute("SELECT old FROM record_changes WHERE field='job'").fetchall()
        self.assertEqual(json.loads(row[0]), {'title': 'Engineer', 'company': 'Globex'})

    def test_an_older_item_never_beats_a_newer_source(self):
        self.says('linkedin', on(15), title='CEO', company='Hooli')
        self.assertEqual(self.moved(CTO, on(10), 'mail'), 'new')
        self.assertEqual(self.facts(), {'title': 'CEO', 'company': 'Hooli'})
        with self.store.connect() as db:
            (row,) = db.execute("SELECT old FROM record_changes WHERE field='job'").fetchall()
        self.assertIsNone(row[0])

    def test_an_old_contact_imported_later_does_not_count_as_newer(self):
        self.says('google', on(15), rank=enrichment.RECORD, title='Intern', company='Globex')
        self.moved(CTO, on(10), 'mail')
        self.assertEqual(self.facts(), {'title': 'CTO', 'company': 'Initech'})

    def test_items_read_newest_first_end_the_same_as_oldest_first(self):
        items = [({'title': 'Engineer', 'company': 'Globex'}, on(1, 5)), ({'title': 'Lead', 'company': 'Globex'}, on(1, 8)), (CTO, on(12))]
        for order in itertools.permutations(items):
            self.fresh()
            for n, (new, at) in enumerate(order):
                self.moved(new, at, 'mail', event=n + 1)
            self.assertEqual(self.facts(), {'title': 'CTO', 'company': 'Initech'}, order)
            self.assertEqual([x['title'] for x in self.lines()], ['Engineer', 'Lead', 'CTO'])

    def test_a_deleted_message_takes_its_line_unless_another_route_said_it_too(self):
        self.moved(CTO, on(8), 'mail', event=7)
        self.moved({'title': 'CTO', 'company': 'Hooli'}, on(12), 'mail', event=8)
        self.moved({}, on(13), 'catch_up')
        with self.store.connect() as db:
            self.assertEqual(job_news.forget(db, [7, 8]), 2)
        (line,) = self.lines()
        self.assertEqual([r['route'] for r in line['routes']], ['catch_up'])
        self.assertNotIn('Hooli', json.dumps(line))

    def test_a_line_from_before_routes_were_kept(self):
        with self.store.connect() as db:
            crm.change(db, ADA, 'job', None, json.dumps({**CTO, 'via': 'LinkedIn'}), on(8))
        self.assertEqual(self.moved(CTO, on(10), 'catch_up'), 'same')
        self.assertEqual([r['route'] for r in self.lines()[0]['routes']], ['connections', 'catch_up'])

    def test_nobody_we_know_and_the_callers_own_transaction(self):
        self.assertIsNone(self.moved(CTO, on(10), 'mail', node='email:nobody@x.example'))
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            crm.change(db, ADA, 'job', None, json.dumps({'title': 'Baker', 'company': 'Umbrella', 'via': 'LinkedIn'}), on(1, 3))
            self.assertEqual(job_news.moved(db, ADA, CTO, on(10), 'mail', now=NOW), 'new')
            self.assertTrue(db.in_transaction)
            db.rollback()
        self.assertEqual((self.lines(), self.facts()), ([], {}))


if __name__ == '__main__':
    unittest.main()
