"""Projects that may fit a board and project organizations to check, off the review path: a review gets fits only while
a board was just saved (the owner is looking at it), never the project organizations, so neither keeps a run from going
as batched calls. The rest goes to the backlog run a few times a day (App.roles_backlog_step), with the review's text,
the same limits and the same apply path (graph_board_reviews.fit_answer, project_org_checks.org_check_answer)."""
import datetime as dt
import json
import unittest

from pinned import pinned
import graph_board_reviews
import project_org_checks
import test_graph as tg
import test_project_org_checks as tpoc
from test_graph import NOW, graph
from test_roles_backlog import Runner
from machine.app.batch_review import batch_fits
import machine.prompts.review as machine_prompts_review
from machine.store.profile import PROFILE_SESSION_PREFIX

LATER = NOW + dt.timedelta(hours=2)  # the board was saved at NOW: no longer just saved


class BacklogFits(unittest.TestCase):
    add, build = tg.Boards.add, tg.Boards.build
    STAGES = tg.Boards.STAGES
    project, row = tpoc.ProjectOrgChecks.project, tpoc.ProjectOrgChecks.row

    def setUp(self):
        tg.Boards.setUp(self)
        self.app.config = {**tg.CONFIG, 'review_worker': {'enabled': True}}
        self.app.background_pause = lambda **k: None
        self.internet, self.trial = tpoc.ProjectOrgChecks.two(self)  # two open projects on no board, each with an organization filled in from Pat
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at,detail) VALUES('first_card_shown',?,'{}')", (NOW.isoformat(),))
            db.execute('UPDATE events SET analyzed_version=version')  # reviewed: no review is due
            db.execute("UPDATE graph_nodes SET info=json_set(info,'$.role','x') WHERE kind IN ('person','org')")  # no roles due: fits and organizations alone

    def asked_fits(self, run_id):
        with self.store.connect() as db:
            return {r[0] for r in db.execute("SELECT project_id FROM board_fits WHERE run_id=? AND fit='asked'", (run_id,))}

    def checks(self, run_id):
        with self.store.connect() as db:
            project_org_checks.ensure(db)
            return {r[0] for r in db.execute('SELECT project_id FROM project_org_checks WHERE run_id=?', (run_id,))}

    def step(self, at=LATER, admitted='admitted'):
        """roles_backlog_step at this time, its turn answered with admitted; its run id, or None."""
        self.runner = Runner(admitted)
        with pinned(at):
            self.app.roles_backlog_at = self.app.background_at = 0
            return (self.app.roles_backlog_step(self.runner) or {}).get('run_id')

    def end(self, run_id, status):
        with self.store.connect() as db:
            db.execute('UPDATE profile_runs SET status=?,finished_at=? WHERE run_id=?', (status, LATER.isoformat(), run_id))

    def test_a_review_gets_fits_only_for_a_board_just_saved_and_never_project_organizations(self):
        with pinned(LATER):
            fits = self.store.fit_text('r1', fresh=True)  # as the review builds its parts
        self.assertEqual((fits, self.asked_fits('r1')), ('', set()))
        self.assertTrue(batch_fits({'fitting': fits}))  # with nothing else to look up it goes as batched calls
        with pinned(NOW + dt.timedelta(minutes=10)):  # the owner just saved the board and waits for its maybes: urgent
            fits = self.store.fit_text('r2', fresh=True)
        self.assertIn(f'Home internet (project:{self.internet})', fits)
        self.assertEqual(self.asked_fits('r2'), {self.internet, self.trial})
        self.assertFalse(batch_fits({'fitting': fits}))  # the agent turn, as before
        prompt = machine_prompts_review.review_prompt('r2', ['work'], fitting=fits)
        self.assertIn('Projects that may fit a board, before the signal review (separate from the batch). '
                      + machine_prompts_review.fit_step('finish_analysis', 'finish_analysis') + '\n' + fits, prompt)
        self.assertEqual(self.checks('r1') | self.checks('r2'), set())  # no review asks about project organizations now

    def test_the_backlog_run_asks_the_rest_and_applies_them_through_the_same_path(self):
        run_id = self.step()
        self.assertTrue(run_id)
        self.assertEqual(self.asked_fits(run_id), {self.internet, self.trial})
        self.assertEqual(self.checks(run_id), {self.internet, self.trial})
        message = self.runner.requests[0]['message']
        self.assertIn(f'backlog run {run_id}', message)
        self.assertIn('Projects that may fit a board. ' + machine_prompts_review.fit_step('save_profile profile', 'save_profile'), message)
        self.assertIn('Project organizations to check. ' + machine_prompts_review.org_check_step('save_profile profile', 'save_profile'), message)
        self.assertIn(f'- Home internet (project:{self.internet}): ', message)
        self.assertIn('Boards: Listings (', message)
        self.assertNotIn(machine_prompts_review.ROLES_STEP, message)  # nobody to name: no roles block
        session = PROFILE_SESSION_PREFIX + run_id
        save = lambda profile: self.app.action('save_profile', {'profile': profile, '_profile_session': session})
        no = {'project': f'project:{self.internet}', 'board': 'Listings', 'fit': 'no', 'why': 'A home matter'}
        with self.assertRaisesRegex(ValueError, 'save_profile profile fits'):  # refused until each one is answered, as a review's finish is
            save({'fits': [no]})
        with self.store.connect() as db:  # one that fits is placed with graph, as a review does
            event = db.execute('SELECT event_id FROM event_projects WHERE project_id=? ORDER BY event_id DESC LIMIT 1', (self.trial,)).fetchone()[0]
            graph.set_stage(db, f'project:{self.trial}', 'Contacted', 'agent', LATER.isoformat(), board='Listings', reason='Pat asked for a trial', event_id=event)
        with self.assertRaisesRegex(ValueError, 'answer Home internet'):
            save({'fits': [no]})
        self.assertEqual(self.row(self.internet), {'org': 'bigcorp.example', 'org_by': 'backfill'})  # nothing applied from a refused answer
        said = save({'fits': [no], 'orgs': [{'project': f'project:{self.internet}', 'org': 'drop'}, {'project': f'project:{self.trial}', 'org': 'keep'}]})
        self.assertEqual(said, {'saved': True, 'fits': 2, 'orgs_dropped': 1})
        self.assertEqual(self.row(self.internet), {'org': None, 'org_by': 'review'})
        self.assertEqual(self.row(self.trial)['org_by'], 'review')
        with self.store.connect() as db:
            fits = {r['project_id']: (r['fit'], r['state']) for r in db.execute('SELECT * FROM board_fits')}
            self.assertEqual(fits, {self.internet: ('no', 'open'), self.trial: ('yes', 'added')})
            self.assertEqual(db.execute('SELECT verdict FROM project_org_checks WHERE project_id=?', (self.internet,)).fetchone()[0], 'drop')  # logged for undo
        with pinned(LATER):
            self.app.profile_step(Runner('ok'))  # followed as The Machine's own turns are
            self.assertEqual(self.app.action('profile_status', {'run_id': run_id})['status'], 'ok')
        self.assertEqual(self.store.profile_evidence(1, session)['fitting'].split('\n')[0][:7], 'Boards:')  # what it was asked, kept with the run
        self.assertIsNone(self.step(LATER + dt.timedelta(hours=7)))  # each asked once: nothing left

    def test_one_a_running_run_was_given_stays_with_it_and_a_failed_run_gives_it_back(self):
        run_id = self.step()
        with self.store.connect() as db:  # the owner saves the board again while the run goes
            db.execute("UPDATE boards SET about='Partners we list with, and trials',updated_at=?", (LATER.isoformat(),))
        with pinned(LATER):
            self.assertEqual(self.store.fit_text('r1', fresh=True), '')  # the backlog run has them
            self.end(run_id, 'error')
            self.assertIn('Home internet', self.store.fit_text('r1', fresh=True))  # it failed: the next one asks again
        self.assertEqual(self.asked_fits('r1'), {self.internet, self.trial})

    def test_a_turn_that_does_not_start_spends_nothing(self):
        self.assertIsNone(self.step(admitted='unavailable'))
        with self.store.connect() as db:
            self.assertIsNone(db.execute("SELECT 1 FROM board_fits WHERE fit='asked'").fetchone())
            self.assertEqual(db.execute('SELECT max(tries) FROM project_org_checks').fetchone()[0], 0)  # no try spent
        run_id = self.step(LATER + dt.timedelta(minutes=30))  # tried again later, everything still due
        self.assertEqual((self.asked_fits(run_id), self.checks(run_id)), ({self.internet, self.trial},) * 2)

    def test_it_goes_for_organizations_alone_and_takes_older_runs_as_they_were(self):
        with self.store.connect() as db:  # a run row from before this change: roles only
            db.execute("INSERT INTO profile_runs(run_id,status,started_at,updated_at,evidence,kind,auto) VALUES('old','ok',?,?,?,'roles_backlog',1)",
                       (LATER.isoformat(), LATER.isoformat(), json.dumps({'role_asks': '- Kim (node_id email:kim@client.com)', 'full': False})))
        page = self.store.profile_evidence(1, PROFILE_SESSION_PREFIX + 'old')
        self.assertEqual((page['fitting'], page['orgs']), ('', ''))
        message = machine_prompts_review.roles_backlog_prompt('old', page['roles'], page['fitting'], page['orgs'])
        self.assertIn(machine_prompts_review.ROLES_STEP + '\n- Kim', message)
        self.assertNotIn('save_profile', message)
        with self.store.connect() as db:
            db.execute("UPDATE boards SET about=''")  # no board says what belongs on it: organizations alone
        self.assertIsNone(self.step())  # six hours after the last one at the soonest
        run_id = self.step(LATER + dt.timedelta(hours=7))
        self.assertEqual((self.asked_fits(run_id), self.checks(run_id)), (set(), {self.internet, self.trial}))
        with self.store.connect() as db:
            evidence = json.loads(db.execute('SELECT evidence FROM profile_runs WHERE run_id=?', (run_id,)).fetchone()[0])
        self.assertEqual((evidence['role_asks'], evidence['fit_asks'], evidence['full']), ('', '', False))
        self.assertEqual((graph_board_reviews.FIT_BATCH, project_org_checks.BATCH), (40, 20))  # the review's limits, unchanged


if __name__ == '__main__':
    unittest.main()
