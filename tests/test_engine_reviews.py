"""A review of new signals in our own engine, through the app's own step (App.review_step) with a scripted model: what it is
told, what it may do, how it ends, goes on after a restart, and when it is OpenClaw's."""
import datetime as dt
import json
import time
import types
import unittest

import test_own_loop
from machine import main
from machine.engine import finish, kinds, runner, sessions
from machine.engine.kinds import once, rules
from machine.store import runtime_items
from machine.store.review import REVIEW_SESSION_PREFIX
from test_own_loop import FakeModel, calls, says

START = {'kind': 'review', 'action': 'start', 'message': 'Review'}


def claimed(body):
    """The answer to begin_analysis in what the model is sent."""
    return next(json.loads(i['output']) for i in body['input'] if i['type'] == 'function_call_output' and 'analysis_id' in i['output'])


class Reviews(test_own_loop.Base):
    def machine(self, fake, **config):
        """The real app with one new mail, its next review an agent run."""
        given = self.app(fake, **config).config
        app = object.__new__(main.App)
        app.store = main.Store(self.folder / 'events.sqlite')
        app.config = {**given, 'accounts': [{'id': 'work', 'kind': 'gmail'}], 'database': str(self.folder / 'events.sqlite'), 'engine': self.program,
                      'review_worker': {'enabled': True, 'gap_seconds': 0, 'timeout_seconds': 1500, 'min_signals': 1}}
        app.batch_review_on = lambda: False
        app.quick_first_review = lambda db: 0
        app.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': main.now(), 'title': 'Chairs',
                                            'body': 'Dana asks for fourteen chairs', 'metadata': {}, 'deleted': False}])
        self.addCleanup(lambda: app.own_loop() and app.own_loop().engine.close())
        return app

    def review(self, app, until=('ok', 'error', 'lost', 'timed_out')):
        for _ in range(600):
            said = app.review_step(app.preparation_gateway)
            if said in until:
                return said
            time.sleep(0.02)
        self.fail(f'still {said}')

    def rows(self, app, query, *args):
        with app.store.connect() as db:
            return [tuple(row) for row in db.execute(query, args)]

    def test_a_whole_review(self):
        event = {}

        def suggests(handler, body):
            event['id'] = claimed(body)['events'][0]['id'] if 'events' in claimed(body) else 1
            return [calls('suggest', 2, dedupe_key='chairs', title='Order the chairs', body='Dana needs fourteen.', event_ids=[event['id']])]
        fake = FakeModel([calls('begin_analysis', 1, account_ids=['work'], limit=120)], suggests,
                         lambda handler, body: [calls('finish_analysis', 3, analysis_id=claimed(body)['analysis_id'], summary='One to-do', reviewed_ids=[event['id']])])
        app = self.machine(fake)
        self.assertEqual(self.review(app), 'ok')
        self.assertEqual(len(fake.asked), 3)  # the save ended it: no call more to hear that it was saved
        self.assertEqual(self.rows(app, 'SELECT title FROM suggestions'), [('Order the chairs',)])
        self.assertEqual(self.rows(app, 'SELECT status,owner_session FROM analyses'), [('complete', REVIEW_SESSION_PREFIX + self.rows(app, 'SELECT run_id FROM review_runs')[0][0])])
        self.assertEqual(self.rows(app, 'SELECT count(*) FROM events WHERE analyzed_version<version'), [(0,)])
        self.assertEqual(self.rows(app, "SELECT kind,status FROM runtime_runs"), [('review', 'ok')])
        # its model and tokens are in The Machine's own record, as for a review by OpenClaw
        self.assertEqual(self.rows(app, "SELECT a.provider,a.model,a.tokens_in,a.tokens_out,r.status FROM run_attempts a JOIN runs r ON r.id=a.run_id WHERE r.kind='review'"),
                         [('included', 'fake-model', 300, 15, 'ok')])
        self.assertEqual(self.rows(app, 'SELECT count(*) FROM preparation_calls'), [(0,)])

    def test_what_it_is_told(self):
        fake = FakeModel([says('Done.')])
        app = self.machine(fake)
        self.review(app)
        sent = fake.asked[0]
        told = json.dumps(sent, ensure_ascii=False)
        self.assertIn('## Reviewing signals', told)
        self.assertIn('Robin likes short mails.', told)
        self.assertNotIn('## Skills', told)
        for title in rules.NOT_FOR_REVIEWS:
            self.assertNotIn(f'\\n## {title}\\n', told)
        self.assertEqual({tool['name'] for tool in sent['tools']}, {'assistant_signals', 'memory_search', 'memory_get', 'read', 'ls'})
        # the same words first in every review, so the provider's cache holds them
        again = runner.instructions(app.config, dt.datetime(2026, 12, 9, 10, tzinfo=dt.timezone.utc), kinds.KINDS['review'])
        self.assertEqual(again, runner.instructions(app.config, dt.datetime(2026, 12, 9, 18, tzinfo=dt.timezone.utc), kinds.KINDS['review']))

    def test_the_parts_of_agents_md_are_the_plugins(self):
        plugin = (test_own_loop.ROOT / 'openclaw-plugin/review-recovery.ts').read_text()
        named = plugin.split('export const NOT_FOR_REVIEWS = ', 1)[1].split(';', 1)[0].replace("'", '"')
        self.assertEqual(tuple(json.loads(named)), rules.NOT_FOR_REVIEWS)
        text = 'Top\n\n## Reviewing signals\nA\n### Sub\nB\n\n## Operations\nC\n### Sub\nD\n\n## Lessons\nE'
        self.assertEqual(rules.for_reviews(text), 'Top\n\n## Reviewing signals\nA\n### Sub\nB\n\n## Lessons\nE')

    def test_a_finish_that_could_not_save_everything_is_read(self):
        kind, asked = kinds.KINDS['review'], json.dumps({'action': 'finish_analysis'})
        for answer, ends in (({'status': 'complete'}, True), ({'status': 'complete', 'stages': []}, True), ({'status': 'complete', 'not_saved': [1], 'note': 'x'}, False),
                             ({'error': 'Reviewed IDs must belong to this batch'}, False)):
            self.assertEqual(finish.ends(kind, asked, json.dumps(answer)), ends, answer)
        self.assertIsNone(finish.ends(kind, json.dumps({'action': 'suggest'}), '{"id": "x"}'))

    def test_what_a_cut_off_call_reads(self):
        app = self.machine(FakeModel())
        with app.store.connect() as db:
            call = lambda action: {'id': 'call_1', 'name': 'assistant_signals', 'arguments': json.dumps({'action': action})}
            self.assertEqual(sessions.reviewed(db, 'job', call('suggest')), sessions.UNSURE)
            self.assertEqual(sessions.reviewed(db, 'job', call('finish_analysis')), sessions.NOT_DONE)
            claim = app.store.begin_analysis(['work'], 120, REVIEW_SESSION_PREFIX + 'job', 'job')
            app.store.finish_analysis(claim['analysis_id'], 'Reviewed', REVIEW_SESSION_PREFIX + 'job', 'job')
            self.assertEqual(sessions.reviewed(db, 'job', call('finish_analysis')), 'saved')

    def test_the_app_ended_in_the_middle(self):
        """Cut off in a save: the app that comes after goes on with the same review, with the same claim, once."""
        def finishes(handler, body):
            return [calls('finish_analysis', 3, analysis_id=claimed(body)['analysis_id'], summary='Nothing', reviewed_ids=[])]
        fake = FakeModel(finishes)
        app = self.machine(fake)
        app.preparation_gateway = lambda request: {'status': 'admitted'}
        self.assertEqual(app.review_step(app.preparation_gateway), 'admitted')
        job = self.rows(app, 'SELECT run_id FROM review_runs')[0][0]
        session = REVIEW_SESSION_PREFIX + job
        claim = app.store.begin_analysis(['work'], 120, session, job)
        ours = runner.Runner(app)
        self.addCleanup(ours.engine.close)
        with app.store.connect() as db:
            runtime_items.open_run(db, job, job, 'review', None, None, main.now(), True)
        kept = runtime_items.Record(app.store.connect, job, job, main.now)
        begun = calls('begin_analysis', 1, account_ids=['work'])
        kept.add([{'type': 'message', 'role': 'user', 'text': 'Review'},
                  {'type': 'call', 'id': 'call_1', 'name': 'assistant_signals', 'arguments': begun['arguments']}, {'type': 'result', 'call': 'call_1', 'output': json.dumps(claim)},
                  {'type': 'call', 'id': 'call_2', 'name': 'assistant_signals', 'arguments': json.dumps({'action': 'suggest', 'args': {'dedupe_key': 'chairs'}})}])
        for _ in range(400):
            said = ours.handle({'kind': 'review', 'action': 'status', 'job_id': job})
            if said['status'] != 'pending':
                break
            time.sleep(0.02)
        self.assertEqual(said['status'], 'ok')
        self.assertIn('same dedupe_key', json.dumps(fake.asked[0]['input']))
        self.assertEqual(self.rows(app, 'SELECT status FROM analyses'), [('complete',)])
        self.assertEqual(self.rows(app, 'SELECT resumed FROM runtime_runs'), [(1,)])

    def test_its_working_copy_goes_after_a_day(self):
        connect = self.machine(FakeModel()).store.connect
        now = dt.datetime(2026, 12, 10, 10, tzinfo=dt.timezone.utc)
        for job, kind, hours in (('old', 'review', 30), ('new', 'review', 20), ('todo', 'preparation', 30)):
            at = (now - dt.timedelta(hours=hours)).isoformat()
            with connect() as db:
                runtime_items.open_run(db, job, job, kind, None, None, at)
            runtime_items.Record(connect, job, job, lambda at=at: at).add([{'type': 'message', 'role': 'user', 'text': 'About chairs'}])
        self.assertEqual(runtime_items.prune(connect, now, ('done',)), 1)
        with connect() as db:
            self.assertEqual({row[0] for row in db.execute('SELECT session FROM runtime_items')}, {'new', 'todo'})
            self.assertEqual(db.execute('SELECT count(*) FROM runtime_runs').fetchone()[0], 3)  # that it ran stays

    def test_when_it_is_openclaws(self):
        app = self.machine(FakeModel())
        ask = lambda **config: runner.Runner(self.like(app, config), self.engine).takes({**START, 'job_id': self.job})
        self.assertTrue(ask())
        self.assertFalse(ask(own_loop=False))
        self.assertFalse(ask(gbrain={'on': True, 'consent_at': '2026-11-04'}))
        self.assertTrue(ask(own_loop_kinds=['review', 'once']))
        self.assertFalse(ask(own_loop_kinds=['once']))
        # after one of ours that failed, one goes to OpenClaw; after that one, ours again
        with app.store.connect() as db:
            runtime_items.open_run(db, 'ours', 'ours', 'review', None, None, main.now(), True)
            db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,finished_at) VALUES('ours','error','2026-12-01','2026-12-01','2026-12-01')")
        self.assertFalse(ask())
        with app.store.connect() as db:
            db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,finished_at) VALUES('theirs','error','2026-12-02','2026-12-02','2026-12-02')")
        self.assertTrue(ask())

    def like(self, app, config):
        return types.SimpleNamespace(config={**app.config, **config}, store=app.store, action=app.action)

    def test_only_some_kinds(self):
        fake = FakeModel()
        config = self.app(fake).config
        start = {'action': 'start', 'job_id': self.job, 'message': 'Do it'}
        self.assertTrue(once.takes(config, 'included/fake-model'))
        some = {**config, 'own_loop_kinds': ['review']}
        self.assertFalse(once.takes(some, 'included/fake-model'))
        for named, purpose, ours in ((['batch_review'], 'batch_review', True), (['batch_review'], 'first_pass', False), (['batch_review'], None, False), (['once'], 'first_pass', True),
                                     (['review'], 'review', False), (['no_such_kind'], 'batch_review', False), ([], 'batch_review', False), ('review', 'batch_review', False)):
            with self.subTest(named=named, purpose=purpose):
                self.assertEqual(once.takes({**config, 'own_loop_kinds': named}, 'included/fake-model', purpose), ours)
        self.assertFalse(runner.Runner(self.app(fake, own_loop_kinds=['review']), self.engine).takes(start))
        self.assertTrue(runner.Runner(self.app(fake, own_loop_kinds=['preparation']), self.engine).takes(start))

    def test_stopped_for_its_time(self):
        fake = FakeModel(lambda handler, body: time.sleep(5))
        app = self.machine(fake)
        self.assertEqual(app.review_step(app.preparation_gateway), 'admitted')
        job = self.rows(app, 'SELECT run_id FROM review_runs')[0][0]
        self.assertEqual(app.preparation_gateway({'kind': 'review', 'job_id': job, 'action': 'stop'})['status'], 'timed_out')


if __name__ == '__main__':
    unittest.main()
