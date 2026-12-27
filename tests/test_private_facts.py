"""A fact about someone's private life stays Personal, also when they are a work contact and it was told on a Work to-do
(remember_fact private, facts.in_area): out of Work preparations and what a connected Work AI reads, and never on its
way to a team by itself. What leaves for a team also leaves out facts about a person from before that mark."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
from machine.learning import team_learnings as tl
import timeutil
from machine.private_life import reads_private
from machine.projects import about as project_about
from machine.prompts import batch_review
from machine.store import facts as store_facts, row_sides

KIM, DEAL = 'email:kim@client.example', 'project:1'
NOTE = 'Kim handles their billing. Her son Robin has been ill, so go easy on her this month'
PRIVATE, WORK = 'Kim\'s son Robin has been ill.', 'Kim handles billing at Client.'


class PrivateFacts(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite', protect=True)
        self.accounts = [{'id': 'work', 'service': 'gmail', 'email': 'owner@example.com', 'boundary': 'work:Example'},
                         {'id': 'home', 'service': 'whatsapp', 'boundary': 'personal:'}]
        self.store.accounts = self.accounts
        self.app = object.__new__(machine_main.App)
        self.app.store = self.store
        self.app.config = {'accounts': self.accounts}
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'deleted': False,
                                             'occurred_at': timeutil.now(), 'title': 'Invoice', 'body': 'Here it is', 'metadata': {'from': 'Kim <kim@client.example>'}}])
        with self.store.connect() as db:
            at = timeutil.now()
            for node, kind, name, info in ((KIM, 'person', 'Kim Client', {'side': 'work', 'identifiers': [KIM]}), (DEAL, 'project', 'Rollout', {})):
                db.execute('INSERT OR REPLACE INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,?,?,1,?,1,?)', (node, kind, name, at, json.dumps(info)))
            for todo, account in (('w1', 'work'), ('w2', 'work'), ('h1', 'home')):
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,'Reply to Kim','','[1]',?,'pending',?)",
                           (todo, todo, json.dumps([account]), at))
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('d1','w1','other',?,'dashboard',?)", (NOTE, at))
            tl.ensure(db)

    def told(self, text, quote, about=(KIM,), **more):
        """What a review saves from the owner's note on the Work to-do w1."""
        return self.app.action('remember_fact', {'text': text, 'decision_id': 'd1', 'quote': quote, 'about': list(about), **more})['id']

    def in_prompt(self, todo):
        return self.store.facts_for(todo, accounts=self.accounts)

    def learnings(self):
        with self.store.connect() as db:
            found = tl.evidence(db, None, None, self.accounts)
        return found['personal'], [r['text'] for r in found['rows'] if r['what'] == 'fact']

    def shared(self, fact_id):
        """The project's description as a teammate gets it, when it stands on this fact and its messages went."""
        with self.store.connect() as db:
            db.execute("INSERT OR IGNORE INTO projects(id,name,created_at) VALUES(1,'Rollout',?)", (timeutil.now(),))
            db.execute("UPDATE projects SET about='The rollout for Client.',about_by='machine',about_at=?,about_sources=? WHERE id=1",
                       (timeutil.now(), json.dumps([f'F{fact_id}'])))
            return project_about.shared(db, {'pid': 1}, {1: 'team'})

    def test_a_private_fact_about_a_work_contact_stays_personal(self):
        self.told(PRIVATE, 'Her son Robin has been ill', private=True)
        self.told(WORK, 'Kim handles their billing')
        work = self.in_prompt('w2')
        self.assertIn(WORK, work)
        self.assertNotIn(PRIVATE, work)
        self.assertIn(PRIVATE, self.in_prompt('h1'))  # kept, for what is Personal
        with self.store.connect() as db:
            rows = store_facts.with_about(db, [dict(r) for r in db.execute('SELECT * FROM facts ORDER BY id')])
            self.assertEqual([f['text'] for f in store_facts.area_facts(db, rows, 'work', self.accounts)], [WORK])
            self.assertEqual([row_sides.fact_side(db, f, self.accounts) for f in rows], ['personal', 'work'])

    def test_it_never_goes_to_a_team_by_itself(self):
        self.assertFalse(self.learnings()[0])
        private = self.told(PRIVATE, 'Her son Robin has been ill', about=(KIM, DEAL), private=True)
        personal, facts = self.learnings()
        self.assertTrue(personal)  # the note it came from is in there too: the owner is asked first
        self.assertNotIn(PRIVATE, facts)
        self.assertIsNone(self.shared(private))

    def test_a_fact_from_before_the_mark_never_leaves_when_it_is_about_a_person(self):
        """Nothing says whether an older fact is private, so one about a person stays: one about a project alone goes."""
        old = self.told(PRIVATE, 'Her son Robin has been ill', about=(KIM, DEAL))
        self.assertIsNone(self.shared(old))
        self.assertNotIn(PRIVATE, self.learnings()[1])
        project = self.told('The rollout is billed monthly.', 'Kim handles their billing', about=(DEAL,))
        self.assertEqual(self.shared(project), 'The rollout for Client.')
        self.assertIn('The rollout is billed monthly.', self.learnings()[1])

    def test_an_older_fact_that_reads_private_counts_as_personal_until_it_is_marked(self):
        old = self.told(PRIVATE, 'Her son Robin has been ill')
        self.told(WORK, 'Kim handles their billing')
        self.assertNotIn(PRIVATE, self.in_prompt('w2'))
        self.assertIn(WORK, self.in_prompt('w2'))
        self.assertIn(PRIVATE, self.in_prompt('h1'))
        with self.store.connect() as db:
            row = dict(db.execute('SELECT * FROM facts WHERE id=?', (old,)).fetchone())
            self.assertEqual((row['side'], row['written_side'], row_sides.fact_side(db, row, self.accounts)), (None, 'work', 'personal'))  # read so, never marked by it
            db.execute("UPDATE facts SET side='work' WHERE id=?", (old,))
        self.assertIn(PRIVATE, self.in_prompt('w2'))  # a mark decides

    def test_one_that_names_someone_the_graph_doesnt_know_never_goes_to_a_team(self):
        lee = 'Lee from the rollout is on parental leave: a baby came.'
        fact = self.told(lee, 'Her son Robin has been ill', about=(DEAL,))
        self.assertIsNone(self.shared(fact))
        personal, facts = self.learnings()
        self.assertTrue(personal)
        self.assertNotIn(lee, facts)

    def test_what_reads_as_private_life(self):
        for text in ("Pat's birthday is June 3.", 'Peter lives in Ghent.', 'Noor is pregnant.', 'Kim has two kids.', 'Zijn vrouw heet An.', 'Seine Tochter ist krank.',
                     'Kim is verhuisd.', '彼は結婚しています', '他的女儿十岁', 'Его жена врач', 'Ha comprato casa: si è sposato.'):
            self.assertTrue(reads_private(text), text)
        for text in ('Peter runs operations at Northwind.', 'Kim works from home on Fridays.', 'The hospitality team orders on Mondays.', 'Diagnostics are read weekly.',
                     'Marie wants invoices as PDF.', 'The home page is Kim’s.', "Kim's home page is slow.", 'El equipo nacional paga tarde.', 'Der Kunde möchte nicht anrufen.'):
            self.assertFalse(reads_private(text), text)

    def test_the_mark_stays_when_a_fact_is_condensed_or_said_again(self):
        side = lambda i: next(f['side'] for f in self.store.facts() if f['id'] == i)
        private, work = self.told(PRIVATE, 'Her son Robin has been ill', private=True), self.told(WORK, 'Kim handles their billing')
        merged = self.app.action('remember_fact', {'text': 'Kim handles billing; her son Robin has been ill.', 'replaces': [private, work]})['id']
        self.assertEqual(side(merged), 'personal')
        again = self.told('Kim lives in Lyon.', 'Kim handles their billing')
        self.assertIsNone(side(again))
        self.assertEqual(self.told('Kim lives in Lyon.', 'Kim handles their billing', private=True), again)
        self.assertEqual(side(again), 'personal')
        self.assertEqual(self.told('Kim lives in Lyon.', 'Kim handles their billing'), again)
        self.assertEqual(side(again), 'personal')  # said again without it: still private

    def test_the_review_is_asked_for_it(self):
        self.assertIn('private:true', batch_review.instructions())


if __name__ == '__main__':
    unittest.main()
