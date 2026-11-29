"""The batched signal review (review_worker batch, machine/app/batch_review.py): what a review run does as an agent turn
still happens when it goes as batched calls, through the same actions. The model is a fake that answers fixed JSON."""
import datetime as dt
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

import run_stamp
from seams import patch_everywhere
from machine.app import batch_review
from machine.prompts import batch_review as prompts

spec = importlib.util.spec_from_file_location('review_batch_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)


class Runner:
    """The Gateway's runner: an agent turn. Tests that go batched must never reach it."""

    def __init__(self, *results):
        self.results, self.requests = list(results), []

    def __call__(self, request):
        self.requests.append(request)
        return {'status': self.results.pop(0)}


class Model:
    """The batched calls' model: each call takes the next answer (a dict, or text as it came)."""

    def __init__(self, *answers):
        self.answers, self.prompts = list(answers), []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        answer = self.answers.pop(0)
        answer = answer(prompt) if callable(answer) else answer
        return answer if isinstance(answer, str) else json.dumps(answer)


def message(source, title, body, sender='sam@example.com', at=None, account='work', **meta):
    return {'account_id': account, 'source_id': source, 'kind': 'gmail.message', 'occurred_at': at or a.now(), 'title': title, 'body': body,
            'metadata': {'from': sender, 'to': 'owner@example.com', 'thread_id': 't-' + source, **meta}, 'deleted': False}


class BatchedReview(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = a.Store(Path(self.temp.name) / 'events.sqlite')
        self.app = object.__new__(a.App)
        self.app.store = self.store
        self.app.quick_first_review = lambda db: 0
        self.app.config = {'accounts': [{'id': 'work', 'service': 'gmail', 'email': 'owner@example.com', 'boundary': 'work:Acme'},
                                        {'id': 'home', 'service': 'gmail', 'email': 'owner@home.example', 'boundary': 'personal'}],
                           'review_worker': {'enabled': True, 'gap_seconds': 120, 'timeout_seconds': 1500, 'min_signals': 1, 'batch': True}}

    def commit(self, *messages):
        self.store.commit_page('work', {}, list(messages))
        with self.store.connect() as db:
            return {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}

    def review(self, model, runner=None):
        self.app.batch_turn = model
        runner = runner or Runner()
        result = self.app.review_step(runner)
        return result, runner

    def rows(self, sql, *args):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute(sql, args)]

    def run_id(self):
        return self.rows('SELECT run_id FROM review_runs ORDER BY started_at DESC LIMIT 1')[0]['run_id']

    def test_flag_off_is_the_agent_turn_unchanged(self):
        self.app.config['review_worker']['batch'] = False
        self.commit(message('one', 'Contract', 'Can you sign the order form by Friday?'))
        model = Model()
        result, runner = self.review(model, Runner('admitted'))
        self.assertEqual(result, 'admitted')
        self.assertEqual(len(runner.requests), 1)
        self.assertEqual(model.prompts, [])

    def test_a_to_do_is_made_through_suggest_and_the_run_ends_reviewed_without_an_agent_turn(self):
        ids = self.commit(message('one', 'Order form', 'Can you sign the order form by Friday? Thanks, Sam'),
                          message('two', 'Weekly digest', 'Top stories this week', sender='news@example.com', list=True))
        model = Model(lambda prompt: {'todos': [{'event_ids': [ids['one']], 'title': 'Sign the order form for Sam',
                                                 'body': 'Sam asks you to sign the order form by **Friday**.', 'prepare_ahead': True}],
                                      'no_todo': [{'event_id': ids['two'], 'why': 'Newsletter'}], 'summary': 'One order form to sign.'})
        result, runner = self.review(model)
        self.assertEqual(result, 'ok')
        self.assertEqual(runner.requests, [])  # no agent turn
        self.assertEqual(len(model.prompts), 1)
        self.assertEqual([r['title'] for r in self.rows('SELECT title FROM suggestions')], ['Sign the order form for Sam'])
        self.assertEqual(self.rows('SELECT status FROM suggestions')[0]['status'], 'accepted')  # prepare_ahead: its draft is made ahead
        run = self.rows('SELECT status,error FROM review_runs')[0]
        self.assertEqual((run['status'], run['error']), ('ok', None))
        self.assertEqual(self.rows("SELECT count(*) n FROM events WHERE analyzed_version<version")[0]['n'], 0)
        claim = self.rows('SELECT status FROM analyses')[0]
        self.assertEqual(claim['status'], 'complete')

    def test_the_run_record_names_its_fixed_instructions_and_ends(self):
        ids = self.commit(message('one', 'Hello', 'Just saying hi'))
        self.review(Model({'no_todo': [{'event_id': ids['one'], 'why': 'Just a hello'}]}))
        run_id = self.run_id()
        named = self.rows("SELECT ref FROM run_inputs WHERE run_id=? AND kind='instructions'", run_id)
        self.assertEqual([r['ref'] for r in named], ['review.batch_instructions'])
        self.assertTrue(self.rows('SELECT 1 FROM runs WHERE id=?', run_id))

    def test_same_matter_updates_the_open_to_do_never_a_second_one(self):
        ids = self.commit(message('one', 'Order form', 'Can you sign the order form by Friday?'))
        self.review(Model({'todos': [{'event_ids': [ids['one']], 'title': 'Sign the order form', 'body': 'Sam asks for a signature.'}]}))
        card = self.rows('SELECT id FROM suggestions')[0]['id']
        self.app.config['review_worker']['gap_seconds'] = 0
        ids = self.commit(message('three', 'Re: Order form', 'Friendly reminder about the order form', at=a.now()))
        seen = []

        def answer(prompt):
            seen.append(card in prompt)
            return {'todos': [{'event_ids': [ids['three']], 'card_id': card, 'title': 'Sign the order form', 'body': 'Sam reminded you.'}]}
        with patch_everywhere(a, 'now',return_value=(dt.datetime.fromisoformat(a.now()) + dt.timedelta(minutes=30)).isoformat()):
            self.review(Model(answer))
        self.assertEqual(seen, [True])  # the open to-do was in its status
        self.assertEqual(len(self.rows('SELECT id FROM suggestions')), 1)
        self.assertIn(ids['three'], json.loads(self.rows('SELECT event_ids FROM suggestions')[0]['event_ids']))

    def test_a_refused_to_do_is_told_back_and_answered_again(self):
        ids = self.commit(message('one', 'Order form', 'Can you sign the order form?'))
        calls = []

        def apply(name, args, owner_dashboard=False):
            calls.append(name)
            if name == 'suggest' and len([c for c in calls if c == 'suggest']) == 1:
                raise ValueError('Give a body')
            return original(name, args, owner_dashboard)
        original = self.app.action
        self.app.action = apply
        model = Model({'todos': [{'event_ids': [ids['one']], 'title': 'Sign the order form'}]},
                      {'todos': [{'event_ids': [ids['one']], 'title': 'Sign the order form', 'body': 'Sam asks for a signature.'}]})
        result, runner = self.review(model)
        self.assertEqual(result, 'ok')
        self.assertEqual(len(model.prompts), 2)
        self.assertIn('Give a body', model.prompts[1])
        self.assertEqual(len(self.rows('SELECT id FROM suggestions')), 1)

    def test_promises_are_kept_with_the_run_that_read_them(self):
        ids = self.commit(message('one', 'Intro', "I'll send you the deck by Monday. Sam"))
        self.review(Model({'promises': [{'direction': 'theirs', 'event_id': ids['one'], 'who': 'Sam', 'what': 'Send the deck', 'due': '2026-12-07'}],
                           'no_todo': [{'event_id': ids['one'], 'why': 'Sam will send the deck'}]}))
        rows = self.rows('SELECT who,what,run_id FROM promises')
        self.assertEqual([(r['who'], r['what']) for r in rows], [('Sam', 'Send the deck')])
        self.assertEqual(rows[0]['run_id'], self.run_id())  # stamped as an agent turn's call is (run_stamp.py)

    def test_every_answer_goes_through_the_actions_under_the_runs_stamp(self):
        ids = self.commit(message('one', 'Order form', 'Can you sign the order form?'))
        bound = []
        original = self.app.action

        def apply(name, args, owner_dashboard=False):
            with self.store.connect() as db:
                bound.append((name, run_stamp.current(db)))
            return original(name, args, owner_dashboard)
        self.app.action = apply
        self.review(Model({'todos': [{'event_ids': [ids['one']], 'title': 'Sign the order form', 'body': 'Sam asks.'}],
                           'handled': [{'suggestion_id': 'nope', 'reason': 'Signed', 'event_ids': [ids['one']]}],
                           'facts': [{'id': 999999, 'ended': True, 'reason': 'Moved', 'event_ids': [ids['one']]}],
                           'handoffs_taken': [{'ask_id': 'x', 'event_id': ids['one']}]}, {}, {}))
        run = self.run_id()
        stamped = {name for name, at in bound if at == run}
        self.assertTrue({'suggest', 'looks_handled', 'remember_fact', 'handoff_on_it'} <= stamped, bound)
        self.assertEqual([n for n, _ in bound if n in ('begin_analysis', 'finish_analysis')], ['begin_analysis', 'finish_analysis'])

    def test_a_learning_from_a_note_is_saved_from_the_answer(self):
        calls = []
        original = self.app.action

        def apply(name, args, owner_dashboard=False):
            calls.append((name, dict(args)))
            return {'ok': True} if name == 'remember_fact' else original(name, args, owner_dashboard)
        self.app.action = apply
        ids = self.commit(message('one', 'Hello', 'Hi'))
        self.store.notes_to_learn = lambda: '- Not needed: "Reply to the vendor". They wrote: "never reply to cold vendors" (decision_id d1)'
        model = Model({'facts': [{'text': 'Cold vendor pitches need no reply', 'decision_id': 'd1', 'quote': 'never reply to cold vendors', 'kind': 'rule'}],
                       'no_todo': [{'event_id': ids['one'], 'why': 'Just a hello'}]})
        self.review(model)
        self.assertIn('never reply to cold vendors', model.prompts[0])
        facts = [args for name, args in calls if name == 'remember_fact']
        self.assertEqual(facts, [{'text': 'Cold vendor pitches need no reply', 'decision_id': 'd1', 'quote': 'never reply to cold vendors', 'kind': 'rule'}])

    def test_work_fleet_sharing_goes_with_finish_as_an_agent_turns_does(self):
        calls = []
        original = self.app.action

        def apply(name, args, owner_dashboard=False):
            calls.append((name, dict(args)))
            return original(name, args, owner_dashboard)
        self.app.action = apply
        ids = self.commit(message('one', 'Launch', 'The launch moved to March'))
        self.review(Model({'no_todo': [{'event_id': ids['one'], 'why': 'News for the team'}],
                           'team': [{'event_id': ids['one'], 'share': 'internal', 'line': 'The launch moved to March'}],
                           'projects': {'Launch': [ids['one']]}}))
        finish = [args for name, args in calls if name == 'finish_analysis'][0]
        self.assertEqual(finish['team'], [{'event_id': ids['one'], 'share': 'internal', 'line': 'The launch moved to March'}])
        self.assertEqual(finish['projects'], {'Launch': [ids['one']]})
        self.assertTrue(finish['_review_session'].startswith(a.REVIEW_SESSION_PREFIX))

    def test_deferred_messages_stay_unreviewed(self):
        ids = self.commit(message('one', 'A', 'a'), message('two', 'B', 'b'))
        self.review(Model({'no_todo': [{'event_id': ids['one'], 'why': 'Nothing to do'}], 'defer': [ids['two']]}))
        left = self.rows('SELECT source_id FROM events WHERE analyzed_version<version')
        self.assertEqual([r['source_id'] for r in left], ['two'])

    def test_a_model_that_never_answers_gives_the_claim_back_and_the_next_run_is_an_agent_turn(self):
        self.commit(message('one', 'Order form', 'Can you sign the order form?'))
        result, runner = self.review(Model('no json here', 'still none'))
        self.assertEqual(result, 'error')
        self.assertEqual(runner.requests, [])
        self.assertEqual(self.rows('SELECT status FROM analyses')[0]['status'], 'retryable')
        self.assertFalse(self.app.batch_review_on())  # the next one is the agent's
        self.assertEqual(self.rows("SELECT count(*) n FROM events WHERE analyzed_version<version")[0]['n'], 1)

    def test_runs_that_need_lookups_go_to_the_agent_turn(self):
        for key in batch_review.AGENT_PARTS:
            self.assertFalse(batch_review.batch_fits({key: 'something'}), key)
        self.assertFalse(batch_review.batch_fits({}, ['note:d1']))  # drafts or notes offered to learn from
        self.assertTrue(batch_review.batch_fits({'preferences': 'x', 'facts': 'y', 'promises': 'z', 'notes': 'n'}))

    def test_batches_are_bounded_by_count_and_size(self):
        views = [{'id': i, 'body': 'x' * 10} for i in range(95)]
        self.assertEqual([len(c) for c in batch_review.chunks(views)], [40, 40, 15])
        big = [{'id': i, 'body': 'x' * 40000} for i in range(4)]
        self.assertEqual([len(c) for c in batch_review.chunks(big)], [2, 2])

    def test_a_first_look_sorts_what_it_read(self):
        self.assertIn('first look', prompts.batch_prompt(['work'], [], {}, {}, first_look=True))
        self.assertNotIn('first look', prompts.batch_prompt(['work'], [], {}, {}))
        answers = batch_review.Answers()
        answers.add({'read': {'people': [1, 2], 'newsletters': ['3', 'x']}, 'defer': [2]}, {1, 2, 3})
        args = answers.finish('an', [1, 2, 3], {'_review_session': 's'})
        self.assertEqual(args['read'], {'people': [1, 2], 'newsletters': [3]})
        self.assertEqual(args['reviewed_ids'], [1, 3])


if __name__ == '__main__':
    unittest.main()
