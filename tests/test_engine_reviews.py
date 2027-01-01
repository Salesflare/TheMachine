"""A review of new signals in our own engine, through the app's own step (App.review_step) with a scripted model: what it is
told, what it may do, how it ends, goes on after a restart, and when it is OpenClaw's."""
import dataclasses
import datetime as dt
import json
import time
import types
import unittest
import unittest.mock

import timeutil
import test_own_loop
from machine import main
from machine.app import review as review_app
from machine.engine import finish, kinds, runner, sessions
from machine.engine.kinds import once, rules
from machine.store import runtime_items
from machine.store.review import REVIEW_SESSION_PREFIX
from test_own_loop import FakeModel, calls, says
from seams import flag_off  # noqa: E402

START = {'kind': 'review', 'action': 'start', 'message': 'Review'}


def claimed(body):
    """The answer to begin_analysis in what the model is sent."""
    return next(json.loads(i['output']) for i in body['input'] if i['type'] == 'function_call_output' and 'analysis_id' in i['output'])


# These reviews end without a word on each message: review_who_next has its own tests (test_review_no_todo.py)
setUpModule, tearDownModule = flag_off('review_who_next')


class Reviews(test_own_loop.Base):
    def machine(self, fake, **config):
        """The real app with one new mail, its next review an agent run."""
        given = self.app(fake, **{'own_loop_kinds': ['review'], **config}).config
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
        with self.assertLogs('personal-assistant', 'INFO') as log:
            self.assertEqual(self.review(app), 'ok')
        self.assertIn('engine run ended kind=review status=ok ', '\n'.join(log.output))  # how the journal shows who reviewed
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
        self.addCleanup(setattr, timeutil, 'LOCAL_TZ', timeutil.LOCAL_TZ)
        timeutil.set_timezone('America/Los_Angeles')
        self.review(app)
        sent = fake.asked[0]
        told = json.dumps(sent, ensure_ascii=False)
        self.assertIn('## Reviewing signals', told)
        self.assertIn('Robin likes short mails.', told)
        self.assertRegex(told, r'Today is \w+ [\d-]{10} \((PST|PDT)\)\.')  # the owner's day, not the computer's
        self.assertNotIn('## Skills', told)
        for title in rules.NOT_FOR_REVIEWS:
            self.assertNotIn(f'\\n## {title}\\n', told)
        self.assertEqual({tool['name'] for tool in sent['tools']}, {'assistant_signals', 'memory_search', 'memory_get', 'read', 'ls'})
        # the same words first in every review, so the provider's cache holds them
        again = runner.instructions(app.config, dt.datetime(2026, 12, 9, 10, tzinfo=dt.timezone.utc), kinds.KINDS['review'])
        self.assertEqual(again, runner.instructions(app.config, dt.datetime(2026, 12, 9, 18, tzinfo=dt.timezone.utc), kinds.KINDS['review']))

    def full(self, app):
        """A review with a full profile: about the lengths a year of use gives. {block: its first word}"""
        blocks = {'history': 3500, 'promises': 4000, 'facts': 4000, 'batch_facts': 2000}
        memory = types.SimpleNamespace(text=lambda name, *a: f'Full{name} ' + 'word ' * (blocks[name] // 5) if name in blocks else '', drop=lambda name: None, rows=lambda: [])
        for one in (unittest.mock.patch.object(review_app, 'recall', lambda *a: memory),
                    unittest.mock.patch.object(main.Store, 'notes_to_learn', lambda store: 'Fullnotes ' + 'word ' * 320),
                    unittest.mock.patch.object(review_app, 'source_notes', lambda services: '\n\nFullsources ' + 'word ' * 7000)):  # with room to spare
            one.start()
            self.addCleanup(one.stop)
        return ['Full' + name for name in (*blocks, 'notes', 'sources')]

    def on(self, model, window):
        path = self.folder / 'openclaw.json'
        given = json.loads(path.read_text())
        given['agents']['defaults']['model']['primary'] = 'included/' + model
        given['models']['providers']['included']['models'] = [{'id': model, **({'contextWindow': window} if window else {})}]
        path.write_text(json.dumps(given))

    def test_a_full_profile_reaches_every_model_whole(self):
        """2026-12: most reviews here ran without the open promises and what the owner did with recent to-dos: they were cut to what OpenClaw's runner takes."""
        app = self.machine(FakeModel())
        full, sent = self.full(app), []
        for model, window in (('gpt-6.2-luna', 200_000), ('gpt-6.2-terra', 200_000), ('gpt-6.2-sol', 200_000), ('gpt-6.2-sol', 1_050_000), ('gpt-6.2-sol', None)):
            self.on(model, window)
            with self.subTest(model=model, window=window), app.store.connect() as db, self.assertNoLogs('personal-assistant', 'WARNING'):
                db.execute('DELETE FROM review_runs')
                db.commit()
                app.review_step(lambda request: sent.append(request['message']) or {'status': 'admitted'})
                self.assertGreater(len(sent[-1]), review_app.PROMPT_LIMIT)
                self.assertEqual([name for name in full if name not in sent[-1]], [])

    def test_the_model_gets_it_whole(self):
        fake = FakeModel([says('Done.')])
        app = self.machine(fake)
        full = self.full(app)
        self.on('gpt-6.2-luna', 200_000)
        self.review(app)
        told = json.dumps(fake.asked[0], ensure_ascii=False)
        self.assertEqual([name for name in full if name not in told], [])

    def test_a_start_too_long_for_openclaw_is_made_again_when_our_engine_cannot_take_it(self):
        app = self.machine(FakeModel())
        self.full(app)
        self.on('gpt-6.2-luna', 200_000)
        loop, sent = app.own_loop(), []
        with unittest.mock.patch.object(loop, 'handle', return_value=None), \
                unittest.mock.patch('machine.app.preparation.run_status.check', lambda config, payload, program: sent.append(payload) or {'status': 'admitted'}):
            app.status_helper = True
            self.assertEqual(app.review_step(app.preparation_gateway), 'unavailable')
            self.assertEqual(sent, [])  # its runner would refuse it for good
            with app.store.connect() as db:
                db.execute("UPDATE review_runs SET retry_at=NULL,updated_at='2026-01-01'")  # a minute later
            with self.assertLogs('personal-assistant', 'WARNING') as log:
                self.assertEqual(app.review_step(app.preparation_gateway), 'admitted')
        self.assertLessEqual(len(sent[0]['message']), review_app.PROMPT_LIMIT)
        self.assertIn('review prompt over limit=60000: left out ', '\n'.join(log.output))
        self.assertIn('sources chars=', '\n'.join(log.output))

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
        self.assertFalse(ask(own_loop_kinds=None))  # not named: OpenClaw's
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
        self.assertFalse(once.takes(config, 'included/fake-model'))  # without the setting: the to-do runs only
        self.assertTrue(runner.Runner(self.app(fake), self.engine).takes(start))
        some = {**config, 'own_loop_kinds': ['review']}
        self.assertFalse(once.takes(some, 'included/fake-model'))
        for named, purpose, ours in ((['batch_review'], 'batch_review', True), (['batch_review'], 'first_pass', False), (['batch_review'], None, False), (['once'], 'first_pass', True), (['once'], 'batch_review', False), (None, 'first_pass', False), (None, None, False), (None, 'batch_review', False),
                                     (['review'], 'review', False), (['no_such_kind'], 'batch_review', False), ([], 'batch_review', False), ('review', 'batch_review', False)):
            with self.subTest(named=named, purpose=purpose):
                self.assertEqual(once.takes({**config, 'own_loop_kinds': named}, 'included/fake-model', purpose), ours)
        self.assertFalse(runner.Runner(self.app(fake, own_loop_kinds=['review']), self.engine).takes(start))
        self.assertTrue(runner.Runner(self.app(fake, own_loop_kinds=['preparation']), self.engine).takes(start))

    def finishes(self, handler, body, **args):
        return [calls('finish_analysis', 9, **{'analysis_id': claimed(body)['analysis_id'], 'summary': 'Nothing', 'reviewed_ids': [], **args})]

    def asked_open(self, fake):
        """How often the model was sent the words on what is open."""
        begins = kinds.REVIEW_OPEN.split('{', 1)[0]
        return [json.dumps(body['input'], ensure_ascii=False).count(begins) for body in fake.asked]

    BEGIN = [calls('begin_analysis', 1, account_ids=['work'], limit=120)]

    def test_it_stops_without_a_finish(self):
        """Told once what is still open, in the same run; then it finishes."""
        fake = FakeModel(self.BEGIN, [says('Done.')], self.finishes)
        app = self.machine(fake)
        self.assertEqual(self.review(app), 'ok')
        self.assertEqual(self.asked_open(fake), [0, 0, 1])
        event = self.rows(app, 'SELECT id FROM events')[0][0]
        self.assertIn(f'these event ids: {event}.', json.dumps(fake.asked[-1]['input'], ensure_ascii=False))
        self.assertEqual(self.rows(app, 'SELECT status FROM analyses'), [('complete',)])
        self.assertEqual(self.rows(app, 'SELECT status,error,resumed FROM runtime_runs'), [('ok', '', 0)])

    def test_its_only_finish_was_refused(self):
        fake = FakeModel(self.BEGIN, lambda handler, body: self.finishes(handler, body, reviewed_ids=[999999]), [says('Done.')], self.finishes)
        app = self.machine(fake)
        self.assertEqual(self.review(app), 'ok')
        self.assertEqual(self.asked_open(fake), [0, 0, 0, 1])
        self.assertEqual(self.rows(app, 'SELECT status FROM analyses'), [('complete',)])

    def test_a_message_left_out_is_asked_about_in_the_same_run(self):
        """The app's one question before a review ends (review_second_look): answered, nothing stays unread; unanswered, it comes back."""
        for judged, unread in ((True, 0), (False, 1)):
            with self.subTest(judged=judged):
                fake = FakeModel(self.BEGIN, self.finishes, lambda handler, body: self.finishes(handler, body, reviewed_ids=[1] if judged else []))
                app = self.machine(fake, review_who_next=True)
                app.store.config = app.config
                self.assertEqual(self.review(app), 'ok')
                self.assertEqual([json.dumps(body['input']).count('left out of reviewed_ids') for body in fake.asked], [0, 0, 1])
                self.assertEqual(self.rows(app, 'SELECT count(*) FROM events WHERE analyzed_version<version'), [(unread,)])

    def test_it_stops_every_time(self):
        """Failed, with its own code: the claim goes back, nothing in it is reviewed, and the next review is OpenClaw's."""
        fake = FakeModel(self.BEGIN, [says('Done.')], [says('Done.')], [says('Done.')])
        app = self.machine(fake)
        self.assertEqual(self.review(app), 'error')
        self.assertEqual(self.asked_open(fake), [0, 0, 1, 2])
        self.assertEqual(self.rows(app, 'SELECT deferrals FROM events'), [(0,)])  # nobody judged it, so it isn't set aside for that either
        self.assertEqual(self.rows(app, 'SELECT status,error FROM runtime_runs'), [('error', 'review_not_finished')])
        self.assertEqual(self.rows(app, 'SELECT status,error FROM review_runs'), [('error', 'review_not_finished')])
        self.assertEqual(self.rows(app, 'SELECT status,last_error FROM analyses'), [('retryable', 'review_not_finished')])
        self.assertEqual(self.rows(app, 'SELECT count(*) FROM events WHERE analyzed_version<version'), [(1,)])
        self.assertFalse(runner.Runner(app, self.engine).takes({**START, 'job_id': 'next'}))
        self.assertEqual(self.reported(app), ['agent_batch_failed ai_included finish_not_tried'])

    def reported(self, app):
        return [message.partition(': ')[2] for message, in self.rows(app, "SELECT message FROM error_feed WHERE kind='review_not_finished'")]

    def test_every_finish_is_refused(self):
        """It says it is done after each refusal: never a review that went well with its batch open."""
        wrong = lambda handler, body: self.finishes(handler, body, reviewed_ids=[999999])
        fake = FakeModel(self.BEGIN, wrong, [says('Done.')], wrong, [says('Done.')], wrong, [says('Done.')])
        app = self.machine(fake)
        self.assertEqual(self.review(app), 'error')
        self.assertEqual(self.asked_open(fake), [0, 0, 0, 1, 1, 2, 2])
        self.assertEqual(self.rows(app, 'SELECT status,last_error FROM analyses'), [('retryable', 'review_not_finished')])
        self.assertEqual(self.rows(app, 'SELECT count(*) FROM events WHERE analyzed_version<version'), [(1,)])
        self.assertEqual(self.reported(app), ['agent_batch_failed ai_included finish_not_in_batch'])

    def test_nothing_is_said_after_a_clean_end(self):
        for script in ((self.BEGIN, self.finishes), ([says('Nothing new.')],)):  # finished; or it never claimed any
            with self.subTest(calls=len(script)):
                fake = FakeModel(*script)
                self.assertEqual(self.review(self.machine(fake)), 'ok')
                self.assertEqual(self.asked_open(fake), [0] * len(script))

    def test_no_rounds_left(self):
        """The step it is told in is one of its own: a review that used them all has failed."""
        short = dataclasses.replace(kinds.KINDS['review'], rounds=2)
        with unittest.mock.patch.dict(kinds.KINDS, review=short):
            fake = FakeModel(self.BEGIN, [says('Done.')])
            app = self.machine(fake)
            self.assertEqual(self.review(app), 'error')
        self.assertEqual(self.asked_open(fake), [0, 0])

    def after_a_restart(self, *said):
        """A review whose app ended after these items of it: how it ends in the app that comes after, and its model."""
        fake = FakeModel(self.finishes)
        app = self.machine(fake)
        app.preparation_gateway = lambda request: {'status': 'admitted'}
        app.review_step(app.preparation_gateway)
        job = self.rows(app, 'SELECT run_id FROM review_runs')[0][0]
        claim = app.store.begin_analysis(['work'], 120, REVIEW_SESSION_PREFIX + job, job)
        ours = runner.Runner(app)
        self.addCleanup(ours.engine.close)
        with app.store.connect() as db:
            runtime_items.open_run(db, job, job, 'review', None, None, main.now(), True)
            words = finish.left_open(kinds.KINDS['review'], db, job)
        message = lambda role, text: {'type': 'message', 'role': role, 'text': text or words}
        runtime_items.Record(app.store.connect, job, job, main.now).add([
            message('user', 'Review'), {'type': 'call', 'id': 'call_1', 'name': 'assistant_signals', 'arguments': calls('begin_analysis', 1, account_ids=['work'])['arguments']},
            {'type': 'result', 'call': 'call_1', 'output': json.dumps(claim)}, *(message(*one) for one in said)])
        for _ in range(400):
            got = ours.handle({'kind': 'review', 'action': 'status', 'job_id': job})
            if got['status'] != 'pending':
                break
            time.sleep(0.02)
        return got, fake

    def check_restart(self, said, status, asked):
        got, fake = self.after_a_restart(*said)
        self.assertEqual((got['status'], len(fake.asked)), (status, asked))
        self.assertEqual(got.get('error'), 'review_not_finished' if status == 'error' else None)

    def test_a_restart_before_it_was_told(self):
        self.check_restart([('assistant', 'Done.')], 'ok', 1)

    def test_a_restart_after_it_was_told(self):
        self.check_restart([('assistant', 'Done.'), ('user', '')], 'ok', 1)

    def test_a_restart_after_it_stopped_again(self):
        self.check_restart([('assistant', 'Done.'), ('user', ''), ('assistant', 'Done.')], 'ok', 1)

    def test_a_restart_after_the_last_time(self):
        self.check_restart([('assistant', 'Done.'), ('user', ''), ('assistant', 'Done.'), ('user', ''), ('assistant', 'Done.')], 'error', 0)

    def test_it_is_told_as_often_as_in_openclaw(self):
        plugin = (test_own_loop.ROOT / 'openclaw-plugin/review-recovery.ts').read_text()
        said = plugin.split("idempotencyKey:'assistant-review-finish', maxAttempts:", 1)[1]
        self.assertEqual(int(said.split('}', 1)[0]), kinds.TOLD)

    def test_which_kinds_must_end(self):
        self.assertEqual({name: kind.told for name, kind in kinds.KINDS.items() if kind.must_end}, {'review': kinds.TOLD, 'preparation': 1, 'page': 1, 'pagemaker': 1, 'connector': 2, 'finding': 1})
        self.assertTrue(all(kind.ends_with for kind in kinds.KINDS.values() if kind.must_end))

    def test_stopped_for_its_time(self):
        fake = FakeModel(lambda handler, body: time.sleep(5))
        app = self.machine(fake)
        self.assertEqual(app.review_step(app.preparation_gateway), 'admitted')
        job = self.rows(app, 'SELECT run_id FROM review_runs')[0][0]
        self.assertEqual(app.preparation_gateway({'kind': 'review', 'job_id': job, 'action': 'stop'})['status'], 'timed_out')


if __name__ == '__main__':
    unittest.main()
