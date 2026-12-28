"""What the owner said about someone or a company still holds once two records are one: it was kept under an id that is no
record of its own any more (machine/people/fact_links.py now_ids, machine/graph/core.py join_edits)."""
import json
import unittest

import test_doubles
import test_people_around
import timeutil
from machine.app import review_facts
from machine.graph import core as graph, show as graph_show
from machine.learning import team_learnings
from machine.people import crm, fact_links, record_log
from machine.store import facts as fact_store

HOME, WORK = 'email:' + test_doubles.HOME, 'email:' + test_doubles.WORK


class AfterAMerge(unittest.TestCase):
    setUp, fresh, mail, build, build_, two, companies = (vars(test_doubles.Doubles)[n] for n in ('setUp', 'fresh', 'mail', 'build', 'build_', 'two', 'companies'))

    def merge(self):
        """The same person twice, joined: (the id that is left, the one that is gone)."""
        with self.store.connect() as db:
            graph.merge(db, HOME, WORK, True, timeutil.stamp(), 'owner')
        self.build()
        with self.store.connect() as db:
            left = {r[0] for r in db.execute('SELECT id FROM graph_nodes WHERE id IN (?,?)', (HOME, WORK))}
        self.assertEqual(len(left), 1)
        return left.pop(), None

    def gone(self):
        """The id a merge of the two takes away, found on a Machine of its own."""
        self.two()
        self.build()
        gone = ({HOME, WORK} - {self.merge()[0]}).pop()
        self.fresh()
        self.two()
        self.build()
        return gone

    def tell(self, node, text):
        return self.store.fact_add(node, text)['id']

    def test_a_personal_fact_stays_out_of_work_and_keeps_its_name(self):
        gone = self.gone()
        fact = self.tell(gone, 'Allergic to nuts and shellfish')
        accounts = self.config['accounts']
        self.merge()
        with self.store.connect() as db:
            db.execute("UPDATE graph_nodes SET info=json_set(info,'$.side','personal') WHERE kind='person'")
            f = {'id': fact, 'text': 'Allergic to nuts and shellfish', 'kind': 'fact', 'side': None, 'not_private': 1, 'suggestion_id': None}
            fact_store.with_about(db, [f])
            self.assertEqual([len(fact_store.area_facts(db, [dict(f)], area, accounts)) for area in ('work', 'personal')], [0, 1])
            self.assertEqual(fact_links.unnamed(f['text'], f['about'], fact_links.records(db, f['about'])), 'Ann Lee')

    def test_learning_the_review_and_the_page_still_know_whom_it_is_about(self):
        gone = self.gone()
        fact = self.tell(gone, 'Wants invoices as a PDF')
        left = self.merge()[0]
        self.assertEqual([f['about'] for f in self.store.learned() if f['id'] == fact], [[{'id': left, 'name': 'Ann Lee'}]])
        with self.store.connect() as db:
            on = [r[0] for r in db.execute('SELECT event_id FROM graph_events WHERE node_id=?', (left,))]
            self.assertEqual(review_facts.about_waiting(db, on), {fact})
            self.assertEqual([f['id'] for f in graph.open_between(db, left)['known']], [fact])
        # Not about them, from Learning: off their page too
        self.assertTrue(self.store.fact_unlink(fact, left)['general'])
        self.assertEqual([f['about'] for f in self.store.learned() if f['id'] == fact], [[]])

    def test_it_is_never_a_learning_about_no_one(self):
        gone = self.gone()
        self.tell(gone, 'Is going through a difficult time at home')
        self.merge()
        with self.store.connect() as db:
            self.assertEqual(team_learnings._rows(db, team_learnings._TAUGHT_FACTS[team_learnings._fact_form(db)], (10,)), [])

    def test_a_companys_facts_go_along_to_the_one_it_is_part_of(self):
        self.companies()
        alias, target = 'org:glx.example', 'org:globex.example'
        fact = self.tell(alias, 'Pays its invoices within 60 days')
        with self.store.connect() as db:
            crm.merge_orgs(db, alias, target)
        self.build()
        with self.store.connect() as db:
            self.assertEqual([f['id'] for f in graph.open_between(db, target)['known']], [fact])
            row = db.execute('SELECT * FROM graph_nodes WHERE id=?', (target,)).fetchone()
            self.assertIn(fact, [c.get('fact') for c in record_log.recent(db, row)])
        self.assertEqual([f['about'] for f in self.store.learned() if f['id'] == fact], [[{'id': target, 'name': 'Globex'}]])
        with self.store.connect() as db:  # split off: its own again
            crm.split_org(db, alias)
        self.build()
        with self.store.connect() as db:
            self.assertEqual([f['id'] for f in graph.open_between(db, alias)['known']], [fact])
            self.assertNotIn('known', graph.open_between(db, target))

    def test_the_numbers_and_notes_the_owner_wrote_on_both_stay(self):
        gone = self.gone()
        left = ({HOME, WORK} - {gone}).pop()
        with self.store.connect() as db:
            graph.person_edit(db, gone, {'phones': ['+32 9 000 00 01'], 'notes': 'Met at the fair', 'emails': []}, '2026-12-01T10:00:00+00:00')
            graph.person_edit(db, left, {'phones': ['+32 9 000 00 02'], 'notes': 'Likes short mails'}, '2026-12-02T10:00:00+00:00')
        self.merge()
        shown = lambda: json.loads(self.row(left)['info'])  # noqa: E731
        self.assertEqual({p['value'] for p in shown()['phones']}, {'+32 9 000 00 01', '+32 9 000 00 02'})
        self.assertNotIn(gone[6:], [e['value'] for e in shown()['emails']])  # taken off, and it stays off
        self.assertEqual(shown()['notes'], 'Met at the fair\n\nLikes short mails')
        with self.store.connect() as db:  # one taken off after the merge stays off
            graph.person_edit(db, left, {'phones': ['+32 9 000 00 02'], 'notes': 'Likes calls'}, '2026-12-03T10:00:00+00:00')
        self.build()
        self.assertEqual([p['value'] for p in shown()['phones']], ['+32 9 000 00 02'])
        self.assertEqual(shown()['notes'], 'Likes calls')

    def test_the_last_name_the_owner_gave_stays_and_an_empty_one_gives_theirs_back(self):
        for last in (HOME, WORK):  # whichever of the two it was given on
            self.fresh()
            self.two()
            self.build()
            with self.store.connect() as db:
                graph.rename(db, ({HOME, WORK} - {last}).pop(), 'Annie', '2026-12-01T10:00:00+00:00')
                graph.rename(db, last, 'Ann L. of Globex', '2026-12-02T10:00:00+00:00')
            left = self.merge()[0]
            self.assertEqual(self.row(left)['name'], 'Ann L. of Globex')
        with self.store.connect() as db:
            graph.rename(db, left, '', '2026-12-03T10:00:00+00:00')
        self.build()
        self.assertEqual(self.row(left)['name'], 'Ann Lee')

    def test_what_the_owner_called_a_company_wins_over_a_reviews_word_once_they_are_one(self):
        self.companies()
        alias, target = 'org:glx.example', 'org:globex.example'
        with self.store.connect() as db:
            graph.set_role(db, target, 'supplier', 'review', timeutil.stamp())
            graph.set_role(db, alias, 'customer', 'owner', timeutil.stamp())
            crm.merge_orgs(db, alias, target)
        self.build()
        role = lambda: [json.loads(self.row(target)['info']).get(k) for k in ('role', 'role_by')]  # noqa: E731
        self.assertEqual(role(), ['customer', 'owner'])
        with self.store.connect() as db:  # taken off on the one that is left: it doesn't come back from the other
            graph.set_role(db, target, '', 'owner', timeutil.stamp())
        self.build()
        self.assertIsNone(role()[0])

    def test_someone_the_owner_put_on_a_project_stays_on_it(self):
        gone = self.gone()
        with self.store.connect() as db:
            node = graph.save_project(db, {'name': 'Office move', 'people': [gone]}, timeutil.stamp())['node_id']
        self.build()
        on = lambda: [p['id'] for p in self.card(node)['people']]  # noqa: E731
        self.assertEqual(on(), [gone])
        left = self.merge()[0]
        self.assertEqual(on(), [left])
        with self.store.connect() as db:  # and after a change that shows at once, before the next build
            graph_show.show_projects(db, {}, [int(node.split(':')[1])], timeutil.stamp(), self.config)
        self.assertEqual(on(), [left])

    def card(self, node):
        with self.store.connect() as db:
            return graph.project_card(db, node)

    def row(self, node):
        with self.store.connect() as db:
            return db.execute('SELECT * FROM graph_nodes WHERE id=?', (node,)).fetchone()


if __name__ == '__main__':
    unittest.main()
