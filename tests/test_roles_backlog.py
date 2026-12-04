"""Roles off the review path: a review asks only about people on open cards with no role (they matter now), so its roles
part no longer keeps a run from going as batched calls; the rest (the strongest people, organizations, roles that may be
out of date, where people work) goes to a roles run a few times a day (App.roles_backlog_step), with the same text and
the same graph path, each asked again after 30 days at most."""
import datetime as dt
import time
import unittest
from unittest.mock import patch

from pinned import pinned
import run_stamp
import test_graph as tg
from machine.app.batch_review import batch_fits
import machine.prompts.review as machine_prompts_review
from machine.store.profile import PROFILE_SESSION_PREFIX
import machine.store.review as machine_store_review


class Runner:
    def __init__(self, *results):
        self.results, self.requests = list(results), []

    def __call__(self, request):
        self.requests.append(request)
        return {'status': self.results.pop(0)}


class RolesBacklog(unittest.TestCase):
    add, build, node, ids = tg.Graph.add, tg.Graph.build, tg.Graph.node, tg.Graph.ids

    def setUp(self):
        tg.Graph.setUp(self)
        self.app.config = {**tg.CONFIG, 'review_worker': {'enabled': True}}
        self.app.background_at = 0  # the last background turn long ago: a gap is free
        self.app.background_pause = lambda **k: None  # usage lets background work go
        kim = tg.mail(2, 'Kim Bell <kim@client.com>', 'sam@acme.com')
        pat = tg.mail(3, 'Pat Doe <pat@globex.com>', 'sam@acme.com')
        pat['body'] = 'Best, Pat Doe, accountant at Globex'
        ann = tg.mail(4, 'Ann Lee <ann@initech.com>', 'sam@acme.com')
        self.add(kim, pat, ann)
        self.build()
        self.kim, self.pat, self.ann = self.ids([kim['source_id'], pat['source_id'], ann['source_id']])
        with self.store.connect() as db:
            db.execute("UPDATE graph_nodes SET strength=1 WHERE kind IN ('person','org')")
            db.execute("INSERT INTO milestones(name,at,detail) VALUES('first_card_shown',?,'{}')", (tg.NOW.isoformat(),))  # the first look is done
        self.store.suggest('k', 'Answer Kim', 'Kim asked.', [self.kim])  # Kim is on an open card

    def asked(self, run_id):
        with self.store.connect() as db:
            return {r[0] for r in db.execute('SELECT identifier FROM graph_role_asks WHERE run_id=?', (run_id,))}

    def step(self, hours=0):
        """roles_backlog_step at NOW + hours; its run id, or None."""
        with pinned(tg.NOW + dt.timedelta(hours=hours)):
            self.app.roles_backlog_at = 0
            got = self.app.roles_backlog_step()
        return (got or {}).get('run_id')

    def end(self, run_id, status):
        with self.store.connect() as db:
            db.execute('UPDATE profile_runs SET status=?,finished_at=? WHERE run_id=?', (status, tg.NOW.isoformat(), run_id))

    def test_people_on_open_cards_still_make_roles_due_in_a_review_and_the_backlog_does_not(self):
        text = self.store.role_text('r1')
        self.assertIn('Kim Bell (node_id email:kim@client.com;', text)
        self.assertIn(' on an open card', text)
        self.assertFalse(batch_fits({'roles': text}))  # urgent: the review goes to the agent turn, as before
        for other in ('pat@globex.com', 'ann@initech.com', 'Organizations with no role yet', 'Where they work', 'may be out of date'):
            self.assertNotIn(other, text)
        self.assertEqual(self.asked('r1'), {'email:kim@client.com'})
        # Kim asked: the next review has no roles part, and with nothing else to look up it goes as batched calls
        text = self.store.role_text('r2')
        self.assertEqual(text, '')
        self.assertTrue(batch_fits({'roles': text}))
        prompt = machine_prompts_review.review_prompt('r', ['work'], roles='- Kim')
        self.assertIn(machine_prompts_review.ROLES_STEP + '\n- Kim', prompt)  # the review's text, as it was

    def test_the_roles_run_asks_the_rest_and_applies_through_the_graph_path(self):
        with self.store.connect() as db:  # the owner's word on Ann, and a lookalike sender: neither is asked
            machine_store_review.graph.set_role(db, 'email:ann@initech.com', 'friend', 'owner', tg.NOW.isoformat())
            db.execute("UPDATE graph_nodes SET info=json_set(info,'$.lookalike',json('{\"from\":\"kim@client.com\",\"domain\":\"clients.com\"}')) WHERE id='email:kim@client.com'")
        run_id = self.step()
        self.assertTrue(run_id)
        with self.store.connect() as db:
            row = db.execute('SELECT status,kind,auto FROM profile_runs WHERE run_id=?', (run_id,)).fetchone()
        self.assertEqual(tuple(row), ('starting', 'roles_backlog', 1))
        self.assertIn('email:pat@globex.com', self.asked(run_id))
        self.assertTrue({'email:ann@initech.com', 'email:kim@client.com'}.isdisjoint(self.asked(run_id)))
        runner = Runner('admitted', 'ok')
        self.app.profile_step(runner)  # its turn, as The Machine's own turns go
        message = runner.requests[0]['message']
        self.assertEqual((runner.requests[0]['job_id'], runner.requests[0]['action']), (run_id, 'start'))
        self.assertIn(f'roles run {run_id}', message)
        self.assertIn(machine_prompts_review.ROLES_STEP, message)  # the same text a review gets
        self.assertIn('- Pat Doe (node_id email:pat@globex.com;', message)
        self.assertIn('Organizations with no role yet', message)
        self.assertTrue(message.endswith('End with exactly NO_REPLY.'))
        # What it says goes through the graph action as a review's does: the message and quote checked, stamped with the run
        session = PROFILE_SESSION_PREFIX + run_id

        def graph(**args):
            args.update(_session=session, _run=run_id)
            with run_stamp.bound(args):
                return self.app.action('graph', args)
        with self.assertRaisesRegex(ValueError, 'lookalike'):  # first: a graph rebuild after a change clears the mark set by hand here
            graph(node_id='email:kim@client.com', role='customer', event_id=self.kim, quote='Hello')
        with self.assertRaisesRegex(ValueError, 'words copied'):
            graph(node_id='email:pat@globex.com', role='accountant', event_id=self.pat, quote='head of finance')
        graph(node_id='email:pat@globex.com', role='accountant', event_id=self.pat, quote='accountant at Globex')
        graph(node_id='email:ann@initech.com', role='customer', event_id=self.ann, quote='Hello')  # the owner's word stays
        with self.store.connect() as db:
            roles = {r['identifier']: dict(r) for r in db.execute('SELECT * FROM person_roles')}
        self.assertEqual({k: roles['email:pat@globex.com'][k] for k in ('role', 'source', 'event_id', 'quote', 'run_id')},
                         {'role': 'accountant', 'source': 'agent', 'event_id': self.pat, 'quote': 'accountant at Globex', 'run_id': run_id})
        self.assertEqual((roles['email:ann@initech.com']['role'], roles['email:ann@initech.com']['source']), ('friend', 'owner'))
        self.app.profile_step(runner)
        status = self.app.action('profile_status', {'run_id': run_id})
        self.assertEqual(status['status'], 'ok')  # done without a draft, as a roles run is
        page = self.store.profile_evidence(1, session)  # what it was asked, kept with the run
        self.assertEqual(page['pages'], 1)
        self.assertIn(page['roles'], message)

    def test_each_is_asked_again_after_30_days_at_most_and_a_failed_run_gives_them_back(self):
        first = self.step()
        self.assertIn('email:pat@globex.com', self.asked(first))
        self.end(first, 'error')  # it failed: the next run asks again
        self.assertIsNone(self.step(hours=1))  # not due yet: after one that wasn't full, six hours
        second = self.step(hours=7)
        self.assertIn('email:pat@globex.com', self.asked(second))
        self.end(second, 'ok')
        third = self.step(hours=14)
        self.assertNotIn('email:pat@globex.com', self.asked(third or 'none'))  # asked, and done
        self.assertNotIn('pat@globex.com', self.store.role_text('r1'))  # nor does a review ask about them
        if third:
            self.end(third, 'ok')
        later = self.step(hours=24 * 31)
        self.assertIn('email:pat@globex.com', self.asked(later))  # a month on, asked again

    def test_it_goes_a_few_times_a_day_at_low_priority_and_never_two_at_once(self):
        self.app.background_at = time.time()  # a background turn just went: other work goes first
        self.assertIsNone(self.step())
        self.app.background_at = 0
        held = {'window': '5h', 'until': None, 'limited': False}
        with patch.object(self.app, 'background_pause', lambda **k: held):
            self.assertIsNone(self.step())  # usage holds background work
        with self.store.connect() as db:
            db.execute("INSERT INTO profile_runs(run_id,status,started_at,updated_at,kind,auto) VALUES('other','running',?,?,'voices',1)",
                       (tg.NOW.isoformat(), tg.NOW.isoformat()))
        self.assertIsNone(self.step())  # one profile turn at a time
        self.end('other', 'ok')
        self.app.config = {**tg.CONFIG, 'review_worker': {'enabled': False}}
        self.assertIsNone(self.step())  # only while reviews are on
        self.app.config = {**tg.CONFIG, 'review_worker': {'enabled': True}}
        with patch.dict(machine_store_review.ROLE_BACKLOG, people=1):
            first = self.step()
            self.assertEqual(len([i for i in self.asked(first) if not i.startswith('org:')]), 1)
            self.end(first, 'ok')
            soon = self.step(hours=1.5)  # it came back full: the next goes after an hour, not six
            self.assertTrue(soon)
            self.end(soon, 'ok')
            self.assertIsNone(self.step(hours=2))  # an hour after it at the soonest
        with self.store.connect() as db:
            db.execute("UPDATE graph_nodes SET info=json_set(info,'$.role','x') WHERE kind IN ('person','org')")  # nobody left to ask
        self.app.roles_backlog_at = 0
        with pinned(tg.NOW + dt.timedelta(hours=20)):
            self.assertEqual(self.app.roles_backlog_step(), {'asked': 0})
            self.assertIsNone(self.app.roles_backlog_step())  # looked again only after ROLES_BACKLOG_CHECK_SECONDS


if __name__ == '__main__':
    unittest.main()
