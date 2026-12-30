"""The batched signal review (machine/app/batch_review.py, always on): what a review run does as an agent turn
still happens when it goes as batched calls, through the same actions. The model is a fake that answers fixed JSON."""
import datetime as dt
import importlib.util
import json
import sqlite3
from pathlib import Path
import tempfile
import time
import unittest
import unittest.mock

from machine.help import chat as help_chat
from machine import chatgpt_plan
from machine.runs import run_stamp
from machine.store import review_saves
from seams import flag_off, patch_everywhere
from machine.app import batch_review
from machine.prompts import batch_review as prompts
from machine.prompts.review import source_notes

spec = importlib.util.spec_from_file_location('review_batch_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)


# These reviews end without a word on each message: review_who_next has its own tests (test_review_no_todo.py)
setUpModule, tearDownModule = flag_off('review_who_next')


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
                           'review_worker': {'enabled': True, 'gap_seconds': 120, 'timeout_seconds': 1500, 'min_signals': 1},
                           'openclaw_workspace': self.temp.name}  # never this computer's USER.md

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

    def test_an_old_batch_setting_changes_nothing_and_runs_are_batched_without_it(self):
        for setting in (False, True, None):  # an old config.json's "batch": false or true, and none at all
            with self.subTest(batch=setting):
                self.app.__dict__.pop('_batch_agent_next', None)
                self.app.config['review_worker'].pop('batch', None)
                if setting is not None:
                    self.app.config['review_worker']['batch'] = setting
                self.assertTrue(self.app.batch_review_on())
        self.app.config['review_worker']['batch'] = False
        ids = self.commit(message('one', 'Hello', 'Just saying hi'))
        model = Model({'no_todo': [{'event_id': ids['one'], 'why': 'Just a hello'}]})
        result, runner = self.review(model, Runner('admitted'))
        self.assertEqual((result, runner.requests), ('ok', []))
        self.assertEqual(len(model.prompts), 1)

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

    def test_a_later_call_of_a_run_knows_the_to_dos_the_calls_before_it_made(self):
        """The calls of one run share the status read at its start: a mail in the first and the phone's notification of it in
        the second became two to-dos with the same title."""
        ids = self.commit(message('one', 'Choose your seats', 'Choose your seats before December 12.', sender='trips@rail.example'),
                          message('two', 'Seats', 'Your trip: choose before December 12', sender='phone@home.example'))
        first, second = [], []

        def answer(prompt):
            made = self.rows('SELECT id,title FROM suggestions')
            (second if made else first).append(prompt)
            seen = next(i for i in ids.values() if f'"id":{i},' in prompt[prompt.rindex('The batch ('):])
            return {'todos': [{'event_ids': [seen], 'title': 'Choose seats for the trip', 'body': 'Choose them before **December 12**.',
                               **({'card_id': made[0]['id']} if made else {})}]}
        with unittest.mock.patch.object(batch_review, 'BATCH_SIGNALS', 1):
            result, runner = self.review(Model(answer, answer))
        self.assertEqual((result, runner.requests, len(first), len(second)), ('ok', [], 1, 1))
        [card] = self.rows('SELECT id,event_ids FROM suggestions')
        self.assertEqual(sorted(json.loads(card['event_ids'])), sorted(ids.values()))
        self.assertNotIn(prompts.MADE_RULE, first[0])
        self.assertIn(prompts.MADE_RULE + json.dumps([{'id': card['id'], 'title': 'Choose seats for the trip'}], separators=(',', ':')), second[0])
        status = first[0].index("Status (the owner's to-dos)")
        self.assertEqual(first[0][:status], second[0][:status])  # what the calls share stays the same for the model's cache

    def test_a_later_call_knows_the_to_do_made_from_a_refused_promise(self):
        said = '[Lena] Recap: Robin sends Tobias the revised media plan by Friday.'
        ids = self.commit(*({**message(n, title, said, sender='lena@example.com'), 'kind': 'meeting.transcript'} for n, title in (('one', 'Media plan check-in'), ('two', 'Budget call'))))
        seen = []

        def answer(prompt):
            seen.append(prompt)
            event = next(i for i in ids.values() if f'"id":{i},' in prompt[prompt.rindex('The batch ('):])
            return ({'promises': [{'direction': 'mine', 'event_id': event, 'who': 'Tobias', 'what': 'Send the revised media plan', 'due': '2026-12-18'}]} if len(seen) == 1
                    else {'no_todo': [{'event_id': event, 'why': 'Same step'}]})
        with unittest.mock.patch.object(batch_review, 'BATCH_SIGNALS', 1):
            self.review(Model(answer, answer))
        [card] = self.rows('SELECT id,title FROM suggestions')
        self.assertEqual((len(seen), card['title']), (2, 'Send the revised media plan'))
        self.assertNotIn(prompts.MADE_RULE, seen[0])
        self.assertIn(prompts.MADE_RULE + json.dumps([{'id': card['id'], 'title': card['title']}], separators=(',', ':')), seen[1])

    def test_the_run_record_names_its_fixed_instructions_and_ends(self):
        ids = self.commit(message('one', 'Hello', 'Just saying hi'))
        self.review(Model({'no_todo': [{'event_id': ids['one'], 'why': 'Just a hello'}]}))
        run_id = self.run_id()
        named = self.rows("SELECT ref FROM run_inputs WHERE run_id=? AND kind='instructions'", run_id)
        self.assertEqual([r['ref'] for r in named], ['review.batch_instructions'])
        self.assertTrue(self.rows('SELECT 1 FROM runs WHERE id=?', run_id))

    def test_a_first_call_reads_a_few_facts_without_a_mark_once_a_day_while_there_are_any(self):
        with self.store.connect() as db:
            for n, text in enumerate(("Kim's parent company moved to Lyon.", 'Kim has two kids.', 'Kim sends invoices monthly.'), 1):
                db.execute("INSERT INTO facts(id,text,decision_id,created_at,kind) VALUES(?,?,'d',?,'fact')", (n, text, a.now()))
        ids = self.commit(message('one', 'Hello', 'Just saying hi'))
        said = {'1': False, '2': True, '9': True}  # 3 is left out, 9 was never asked
        model = Model({'no_todo': [{'event_id': ids['one'], 'why': 'Just a hello'}], 'private': said})
        self.assertEqual(self.review(model)[0], 'ok')
        self.assertIn('{"id":2,"text":"Kim has two kids."}', model.prompts[0].replace('": ', '":').replace(', "', ',"'))
        self.assertEqual([(r['id'], r['side'], r['not_private']) for r in self.rows('SELECT id,side,not_private FROM facts ORDER BY id')],
                         [(1, None, 1), (2, 'personal', None), (3, None, None)])
        with self.store.connect() as db:
            self.assertEqual(self.app.batch_unread_facts(), [])  # once a day
            db.execute("UPDATE learning_state SET value='2026-01-01T00:00:00+00:00' WHERE key='private_asked'")
        self.assertEqual([f['id'] for f in self.app.batch_unread_facts()], [3])  # and only what is left

    def test_each_call_reads_the_owners_user_md_as_an_agent_review_does(self):
        workspace = Path(self.temp.name) / 'workspace'
        workspace.mkdir()
        (workspace / 'USER.md').write_text('# About me\n\n## Leave alone\n- Newsletters from Example Weekly\n')
        self.app.config['openclaw_workspace'] = str(workspace)
        ids = self.commit(message('one', 'Hello', 'Just saying hi'))
        model = Model({'no_todo': [{'event_id': ids['one'], 'why': 'Just a hello'}]})
        self.review(model)
        prompt = model.prompts[0]
        self.assertIn('\n\n## About the owner (USER.md)\n# About me\n\n## Leave alone\n- Newsletters from Example Weekly', prompt)
        self.assertTrue(prompt.startswith(prompts.instructions() + '\n\n## About the owner'))  # after the fixed rules, before the rest: cached
        self.assertEqual(prompts.owner_context(''), '')
        self.assertEqual(prompts.owner_context('x' * 10, limit=4), '\n\n## About the owner (USER.md)\nxxxx\n[…shortened]')
        self.assertEqual([r['ref'] for r in self.rows("SELECT ref FROM run_inputs WHERE run_id=? AND kind='notes'", self.run_id())], ['USER.md'])

    def test_without_a_user_md_the_calls_go_without_it(self):
        ids = self.commit(message('one', 'Hello', 'Just saying hi'))
        model = Model({'no_todo': [{'event_id': ids['one'], 'why': 'Just a hello'}]})
        self.review(model)
        self.assertNotIn('About the owner', model.prompts[0])

    def spending(self, *replies):
        """model_service.run as the helper answers: each reply (text or an error) with what its call used (fake counts)."""
        replies = list(replies)

        def run(config, text, model, thinking, timeout=None, usage=None, purpose=None):
            reply, spent = replies.pop(0)
            if spent and usage is not None:
                usage.append(spent)
            if isinstance(reply, Exception):
                raise reply
            return reply
        self.app.batch_turn = None
        return unittest.mock.patch.object(batch_review.model_service, 'run', run)

    def attempts(self):
        return self.rows('SELECT attempt,provider,model,basis,fallback,tokens_in,tokens_out FROM run_attempts WHERE run_id=? ORDER BY attempt', self.run_id())

    def test_the_run_record_has_what_its_calls_used(self):
        ids = self.commit(message('one', 'Hello', 'Just saying hi'))
        fine = json.dumps({'no_todo': [{'event_id': ids['one'], 'why': 'Just a hello'}]})
        counted = {'provider': 'openai', 'model': 'gpt-fake', 'input': 3000, 'output': 40}
        with self.spending(('not json at all', counted), (fine, {**counted, 'input': 3100, 'output': 60})):  # asked again
            self.assertEqual(self.app.review_step(Runner()), 'ok')
        self.assertEqual(self.attempts(), [{'attempt': 1, 'provider': 'openai', 'model': 'gpt-fake', 'basis': 'reported',
                                            'fallback': None, 'tokens_in': 6100, 'tokens_out': 100}])

    def test_another_model_that_answered_is_a_fallback_attempt_with_its_own_counts(self):
        ids = self.commit(message('one', 'Hello', 'Just saying hi'))
        fine = json.dumps({'no_todo': [{'event_id': ids['one'], 'why': 'Just a hello'}]})
        with self.spending(('not json at all', {'provider': 'openai', 'model': 'gpt-fake', 'input': 3000, 'output': 40}),
                           (fine, {'provider': 'other', 'model': 'small-fake', 'input': 2000, 'output': 30})):
            self.assertEqual(self.app.review_step(Runner()), 'ok')
        self.assertEqual([(r['provider'], r['model'], r['fallback'], r['tokens_in'], r['tokens_out']) for r in self.attempts()],
                         [('openai', 'gpt-fake', None, 3000, 40), ('other', 'small-fake', 1, 2000, 30)])

    def test_a_failed_run_keeps_what_its_calls_used(self):
        self.commit(message('one', 'Hello', 'Just saying hi'))
        with self.spending(('not json at all', {'provider': 'openai', 'model': 'gpt-fake', 'input': 3000, 'output': 40}),
                           (help_chat.Unavailable('down'), None)):
            self.assertEqual(self.app.review_step(Runner()), 'error')
        self.assertEqual([(r['tokens_in'], r['tokens_out']) for r in self.attempts()], [(3000, 40)])

    def test_at_the_plans_limit_the_batch_stays_pending_and_no_agent_turn_follows(self):
        ids = self.commit(message('one', 'Hello', 'Just saying hi'))
        with self.spending((chatgpt_plan.at_limit(), None)):
            self.assertEqual(self.app.review_step(Runner()), 'error')
        self.assertEqual(self.rows('SELECT error FROM review_runs')[0]['error'], 'usage_limited')
        self.assertEqual(self.rows("SELECT kind FROM error_feed WHERE kind LIKE 'BatchReview.%'"), [])
        self.assertTrue(self.app.batch_review_on())  # the next one is batched too
        self.app.config['review_worker']['gap_seconds'] = 0
        fine = json.dumps({'no_todo': [{'event_id': ids['one'], 'why': 'Just a hello'}]})
        later = (dt.datetime.fromisoformat(a.now()) + dt.timedelta(minutes=30)).isoformat()
        with patch_everywhere(a, 'now', return_value=later), self.spending((fine, None)):
            with unittest.mock.patch.object(chatgpt_plan, 'pause', return_value={'window': 'limit', 'until': int(time.time()) + 3600, 'limited': True}):
                self.assertIsNone(self.app.review_step(Runner()))  # and none starts while the limit holds
            self.app.usage_limit = None  # its hour is over
            self.assertEqual(self.app.review_step(Runner()), 'ok')

    def test_calls_that_say_nothing_add_nothing(self):
        ids = self.commit(message('one', 'Hello', 'Just saying hi'))
        fine = json.dumps({'no_todo': [{'event_id': ids['one'], 'why': 'Just a hello'}]})
        with self.spending((fine, None)):  # the CLI's way: no counts
            self.assertEqual(self.app.review_step(Runner()), 'ok')
        self.assertEqual([(r['basis'], r['tokens_in'], r['tokens_out']) for r in self.attempts()], [('unknown', None, None)])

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

    def test_a_handled_entry_without_its_to_do_is_told_back_and_the_rest_is_applied(self):
        ids = self.commit(message('one', 'Order form', "Can you sign the order form? I'll send you the deck by Monday. Sam"))
        entry = {'reason': 'Sam confirmed it', 'event_ids': [ids['one']]}
        model = Model({'todos': [{'event_ids': [ids['one']], 'title': 'Sign the order form', 'body': 'Sam asks for a signature.'}], 'handled': [entry],
                       'promises': [{'direction': 'theirs', 'event_id': ids['one'], 'who': 'Sam', 'what': 'Send the deck', 'due': '2026-12-07'}]},
                      {'handled': []})
        result, runner = self.review(model)
        self.assertEqual((result, runner.requests), ('ok', []))
        self.assertIn('suggestion_id is missing', model.prompts[1])
        self.assertEqual((len(self.rows('SELECT id FROM suggestions')), len(self.rows('SELECT id FROM promises'))), (1, 1))
        self.assertEqual(self.rows('SELECT status FROM analyses')[0]['status'], 'complete')
        self.assertEqual(self.rows("SELECT kind FROM error_feed WHERE kind LIKE 'BatchReview.%'"), [])

    def test_a_handled_entry_says_who_is_next_and_only_nobody_closes(self):
        """The owner sent what was asked and asked something back: the answer said so in its reason, and the to-do was closed."""
        def case(n, **more):
            asked = self.commit(message(f'ask{n}', f'Measurements {n}', 'Can you send the measurements?'))[f'ask{n}']
            sid = self.store.suggest(f'send{n}', f'Send the measurements {n}', 'Sam needs them for a quote.', [asked])['id']
            with self.store.connect() as db:
                db.execute('UPDATE events SET analyzed_version=version')
            sent = self.commit(message(f'sent{n}', f'Re: Measurements {n}', 'Here they are. What would it cost?', at=a.now()))[f'sent{n}']
            entry = {'suggestion_id': sid, 'reason': 'Looks handled: sent Sam the measurements', 'event_ids': [sent], **more}
            told = self.app.batch_apply({'handled': [entry]}, {sent}, 'run', 'session')[0]
            row = self.rows('SELECT status,title,body,outcome,handled_hint FROM suggestions ORDER BY rowid')[-1]
            return told, row, json.loads(row['outcome'] or '{}')
        told, row, outcome = case(1, next='other', waiting_on='Sam to send a price')
        self.assertEqual((told, row['status'], row['handled_hint'], outcome['state'], outcome['waiting_on']), ([], 'prepared', None, 'waiting', 'Sam to send a price'))
        self.assertEqual((row['title'], row['body']), ('Send the measurements 1', 'Sent Sam the measurements'))
        told, row, outcome = case(2, next='owner')
        self.assertEqual((told, row['status'], row['handled_hint'], outcome), ([], 'pending', None, {}))
        for n, more in enumerate(({'next': 'nobody'}, {}, {'next': 'nobody', 'waiting_on': 'Sam'}), 3):  # {}: an answer without it, as before
            with self.subTest(more=more):
                told, row, outcome = case(n, **more)
                self.assertEqual((told, bool(row['handled_hint'])), ([], True))
        told, row, outcome = case(6, next='other')  # nobody named: told back, never closed
        self.assertIn('say waiting_on', told[0])
        self.assertEqual((row['status'], row['handled_hint']), ('pending', None))

    def test_with_the_flag_off_the_words_and_the_handling_are_as_before(self):
        from machine import feature_flags
        self.assertTrue(feature_flags.on({}, 'review_handled_next'))
        on, off = prompts.instructions(), prompts.instructions(False)
        self.assertEqual(on.replace(prompts.HANDLED_FIELDS, '').replace(prompts.HANDLED_NEXT, ''), off)
        self.app.config['review_handled_next'] = False
        asked = self.commit(message('ask', 'Plans', 'Can you send the plans?'))['ask']
        sid = self.store.suggest('plans', 'Send Sam the plans', 'Sam needs them.', [asked])['id']
        model = Model({'handled': [{'suggestion_id': sid, 'next': 'other', 'waiting_on': 'Sam to answer', 'reason': 'Looks handled: sent the plans', 'event_ids': [asked]}]})
        self.review(model)
        self.assertTrue(model.prompts[0].startswith(off))
        self.assertTrue(self.rows('SELECT handled_hint FROM suggestions')[0]['handled_hint'])

    def test_what_a_handled_to_do_waits_for_closes_it_when_it_arrives(self):
        """It waits under Waiting on others with the step and who; their answer is shown with it, and with nothing left it
        looks done and closes a day later by itself."""
        from machine.cards import waits_on_others
        first = self.commit(message('ask', 'Plans', 'Can you send the plans?', thread_id='plans'))['ask']
        sid = self.store.suggest('plans', 'Send Sam the plans', 'Sam needs them.', [first])['id']
        with self.store.connect() as db:
            db.execute('UPDATE events SET analyzed_version=version')
        self.app.config['review_worker']['gap_seconds'] = 0
        sent = self.commit(message('sent', 'Re: Plans', 'Attached. Do they work for you?', sender='owner@example.com', at=a.now(), thread_id='plans', label_ids=['SENT']))['sent']
        self.review(Model({'handled': [{'suggestion_id': sid, 'next': 'other', 'waiting_on': 'Sam to say if the plans work', 'reason': 'Looks handled: sent the plans', 'event_ids': [sent]}]}))
        row = self.rows('SELECT * FROM suggestions')[0]
        self.assertTrue(waits_on_others(dict(row)))
        later = (dt.datetime.fromisoformat(a.now()) + dt.timedelta(minutes=30)).isoformat()
        with patch_everywhere(a, 'now', return_value=later):
            answer = self.commit(message('answer', 'Re: Plans', 'They work, thanks!', at=later, thread_id='plans'))['answer']
            model = Model({'handled': [{'suggestion_id': sid, 'next': 'nobody', 'reason': 'Looks handled: Sam said the plans work', 'event_ids': [answer]}]})
            self.review(model)
            self.assertIn('Sam to say if the plans work', model.prompts[0])
        with patch_everywhere(a, 'now', return_value=(dt.datetime.fromisoformat(later) + dt.timedelta(hours=25)).isoformat()):
            self.assertEqual(self.store.close_looks_done(), [sid])
        self.assertEqual(self.rows('SELECT status FROM suggestions')[0]['status'], 'completed')

    def test_a_failed_payment_the_review_calls_handled_brings_the_to_do_back(self):
        """The last retry failed: filed as handled ("so the owner needs to follow up"), it could close the to-do that watched it."""
        stripe = {'kind': 'stripe.event', 'metadata': {'type': 'invoice.payment_failed', 'customer_id': 'cus_acme'}}  # one customer's payment, twice
        first = self.commit({**message('one', 'Payment failed: Acme', 'We try the card again on Tuesday.'), **stripe})['one']
        sid = self.store.suggest('watch', 'Watch the payment', 'They try again on Tuesday.', [first])['id']
        with self.store.connect() as db:
            db.execute('UPDATE events SET analyzed_version=version')  # reviewed before
        failed = {**message('two', 'Payment failed: Acme', 'No automatic retry scheduled.'), **stripe}
        ids = self.commit(failed)
        model = Model({'handled': [{'suggestion_id': sid, 'reason': 'Looks handled: the last try failed', 'event_ids': [ids['two']], 'plan_changed': True}]},
                      {'todos': [{'card_id': sid, 'event_ids': [ids['two']], 'title': 'Ask for a new card', 'body': 'The last try failed.'}]})
        self.assertEqual(self.review(model)[0], 'ok')
        self.assertIn('settles nothing', model.prompts[1])
        row = self.rows('SELECT status,title,handled_hint FROM suggestions')
        self.assertEqual([(r['status'], r['title'], r['handled_hint']) for r in row], [('pending', 'Ask for a new card', None)])

    def test_no_field_left_out_or_of_another_type_ends_the_run(self):
        event = self.commit(message('one', 'Order form', 'Can you sign the order form?'))['one']
        self.review(Model({'todos': [{'event_ids': [event], 'title': 'Sign the order form', 'body': 'Sam asks.'}]}))
        card = self.rows('SELECT id FROM suggestions')[0]['id']
        handled = {'suggestion_id': card, 'reason': 'Signed', 'event_ids': [event]}
        whole = (('todos', {'event_ids': [event], 'card_id': card, 'title': 'Sign it', 'body': 'Sam asks.'}),
                 ('handled', handled), ('handled', {**handled, 'next': 'other', 'waiting_on': 'Sam to answer'}), ('handled', {**handled, 'paid': True}), ('handled', {**handled, 'plan_changed': True}),
                 ('promises', {'direction': 'theirs', 'event_id': event, 'who': 'Sam', 'what': 'Send the deck', 'due': '2026-12-07'}),
                 ('promises', {'id': 1, 'status': 'kept', 'reason': 'Sent', 'event_ids': [event]}),
                 ('facts', {'text': 'Likes tea', 'decision_id': 'd1', 'quote': 'tea'}), ('facts', {'id': 1, 'ended': True, 'reason': 'Over', 'event_ids': [event]}),
                 ('handoffs_taken', {'ask_id': 'a1', 'event_id': event}), ('roles', {'event_id': event, 'role': 'client', 'quote': 'Can you sign'}))
        for kind, entry in whole:
            self.app.batch_apply({kind: [{}]}, {event}, 'run', 'session')
            for field in entry:
                for value in (None, '', 5, True, ['x'], {'a': 1}):  # None: left out
                    with self.subTest(kind=kind, field=field, value=value):
                        self.app.batch_apply({kind: [{**entry, field: value}]}, {event}, 'run', 'session')

    def test_promises_are_kept_with_the_run_that_read_them(self):
        ids = self.commit(message('one', 'Intro', "I'll send you the deck by Monday. Sam"))
        self.review(Model({'promises': [{'direction': 'theirs', 'event_id': ids['one'], 'who': 'Sam', 'what': 'Send the deck', 'due': '2026-12-07'}],
                           'no_todo': [{'event_id': ids['one'], 'why': 'Sam will send the deck'}]}))
        rows = self.rows('SELECT who,what,run_id FROM promises')
        self.assertEqual([(r['who'], r['what']) for r in rows], [('Sam', 'Send the deck')])
        self.assertEqual(rows[0]['run_id'], self.run_id())  # stamped as an agent turn's call is (machine/runs/run_stamp.py)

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

    def test_after_a_failure_one_agent_turn_runs_and_then_runs_are_batched_again(self):
        self.commit(message('one', 'Order form', 'Can you sign the order form?'))
        self.review(Model('no json here', 'still none'))
        self.assertFalse(self.app.batch_review_on())
        self.app.config['review_worker']['gap_seconds'] = 0
        later = dt.datetime.fromisoformat(a.now()) + dt.timedelta(hours=1)
        with patch_everywhere(a, 'now', return_value=later.isoformat()):
            result, runner = self.review(Model(), Runner('admitted'))  # the agent turn resumes the claim
        self.assertEqual((result, len(runner.requests)), ('admitted', 1))
        with patch_everywhere(a, 'now', return_value=(later + dt.timedelta(minutes=2)).isoformat()):
            result, runner = self.review(Model(), Runner('error'))  # and ends, here with an error and nothing finished
        self.assertEqual(runner.requests[0]['action'], 'status')
        self.assertFalse(self.app.batch_review_on())  # agent turns until one makes progress
        with patch_everywhere(a, 'now', return_value=(later + dt.timedelta(minutes=4)).isoformat()):
            result, runner = self.review(Model(), Runner('admitted'))
        with self.store.connect() as db:  # this agent turn finishes the claim (finish_analysis)
            db.execute("UPDATE analyses SET status='complete',owner_run=?", (self.run_id(),))
        with patch_everywhere(a, 'now', return_value=(later + dt.timedelta(minutes=6)).isoformat()):
            result, runner = self.review(Model(), Runner('ok'))
        self.assertTrue(self.app.batch_review_on())
        self.commit(message('two', 'Lunch', 'Lunch on Friday?', at=(later + dt.timedelta(minutes=3)).isoformat()))
        model = Model(lambda prompt: {'defer': []})
        with patch_everywhere(a, 'now', return_value=(later + dt.timedelta(hours=2)).isoformat()):
            result, runner = self.review(model, Runner())
        self.assertEqual((result, runner.requests), ('ok', []))
        self.assertEqual(len(model.prompts), 1)

    def test_a_first_looks_failed_run_stays_batched_with_smaller_calls_never_an_agent_turn(self):
        # 2026-12-12: the retry of a failed first-look batch ran as an agent turn for 12+ minutes, its calls growing to 105k tokens
        ids = self.commit(*[message(f'm{i}', f'Note {i}', f'Body {i}') for i in range(6)])
        self.app.store.first_look_run = lambda run_id, db=None: True
        sizes = []

        def answering(prompt):
            shown = [i for i in ids.values() if f'"id":{i},' in prompt.replace(' ', '')]
            sizes.append(len(shown))
            return {'no_todo': [{'event_id': i, 'why': 'Nothing to do'} for i in shown]}
        with unittest.mock.patch.object(batch_review, 'BATCH_SIGNALS', 4):
            self.review(Model('no json here', 'still none'))
            self.assertTrue(self.app.batch_review_on())  # no agent turn next
            self.assertEqual(self.rows("SELECT count(*) n FROM error_feed WHERE kind LIKE 'BatchReview.%'")[0]['n'], 1)
            self.app.config['review_worker']['gap_seconds'] = 0
            later = dt.datetime.fromisoformat(a.now()) + dt.timedelta(hours=1)
            with patch_everywhere(a, 'now', return_value=later.isoformat()):
                result, runner = self.review(Model(*[answering] * 3))
        self.assertEqual((result, runner.requests), ('ok', []))
        self.assertEqual(sizes, [2, 2, 2])  # half the messages per call after one failure
        self.assertEqual(self.rows('SELECT count(*) n FROM events WHERE analyzed_version<version')[0]['n'], 0)
        self.assertEqual(self.app.batch_size(), batch_review.BATCH_SIGNALS)  # back to full calls once a run ended ok

    def test_a_refund_is_asked_for_and_kept_on_its_promise(self):
        ids = self.commit(message('one', 'Your refund', 'We refunded EUR 42 for order A-1001. It reaches your account within 5-10 business days.',
                                  sender='help@shop.example'))
        from machine.todos import refunds
        due = refunds._day(self.rows('SELECT occurred_at FROM events')[0]['occurred_at'])
        for _ in range(10):  # the 10th business day after the message's day
            due += dt.timedelta(days=1)
            while due.weekday() >= 5:
                due += dt.timedelta(days=1)
        model = Model(lambda prompt: {'promises': [{'direction': 'theirs', 'event_id': ids['one'], 'who': 'Shop', 'what': 'Refund EUR 42 for order A-1001',
                                                    'due': due.isoformat(), 'refund': {'amount': '42', 'currency': 'EUR', 'ref': 'A-1001',
                                                                                    'contact': 'help@shop.example'}}],
                                      'no_todo': [{'event_id': ids['one'], 'why': 'Refund on its way'}]}, {}, {})
        self.review(model)
        self.assertEqual(len(model.prompts), 1, model.prompts[-1][-600:])
        self.assertIn('Refunds:', model.prompts[0])
        self.assertIn('"refund"', model.prompts[0])
        saved = self.rows('SELECT refund FROM promises')
        self.assertEqual(refunds.load(saved[0]['refund'])['ref'], 'A-1001')
        self.assertIn('paid:true', prompts.instructions())  # a refund in closes its chase to-do (looks_handled paid)

    def test_a_done_check_is_asked_for_and_saved_on_the_to_do(self):
        ids = self.commit(message('one', 'Listing', 'We will add you to our tools page at https://blog.example.org/tools next week.'))
        model = Model(lambda prompt: {'todos': [{'event_ids': [ids['one']], 'title': 'Check the listing on the tools page', 'body': 'They add you next week.',
                                                 'done_when': 'They listed the owner on the tools page',
                                                 'done_check': {'url': 'https://blog.example.org/tools', 'expect': ['Example']}}]})
        self.review(model)
        self.assertIn('"done_check"', model.prompts[0])
        self.assertIn('done_check with that url exactly as written', model.prompts[0])
        row = self.rows('SELECT * FROM suggestions')[0]
        self.assertIn('https://blog.example.org/tools', json.dumps(row))

    def test_a_promise_recapped_for_the_owner_in_a_meeting_becomes_a_to_do_when_the_store_refuses_it(self):
        """A teammate recaps the owner's promise in a call (the eval's mc4): the store only takes the owner's promises from
        messages they sent, so the answer's promise is refused. Its step becomes a to-do, nothing told back, the
        transcript reviewed: never reviewed with the promise lost."""
        recap = {**message('mc4', 'Transcript: media plan check-in',
                           '[Lena] Recap: Robin sends Tobias the revised media plan by Friday.', sender='lena@example.com'),
                 'kind': 'meeting.transcript'}
        ids = self.commit(recap)
        model = Model({'promises': [{'direction': 'mine', 'event_id': ids['mc4'], 'who': 'Tobias',
                                     'what': 'Send the revised media plan', 'due': '2026-12-18'}]})
        self.review(model)
        self.assertEqual(len(model.prompts), 1)  # settled: no follow-up call about the refusal
        self.assertEqual(self.rows('SELECT count(*) n FROM promises')[0]['n'], 0)
        todos = self.rows('SELECT title,body FROM suggestions')
        self.assertEqual([t['title'] for t in todos], ['Send the revised media plan'])
        self.assertIn('Tobias', todos[0]['body'])
        self.assertEqual(self.rows('SELECT count(*) n FROM events WHERE analyzed_version<version')[0]['n'], 0)
        # the shared rule is in the fixed, cached part, so a recap mailed without a meeting tag gets it too
        self.assertIn(prompts.MEETING_WORD, prompts.instructions())
        self.assertNotIn(prompts.MEETING_WORD, prompts.MEETING_RULE)
        self.assertIn(prompts.MEETING_WORD, source_notes(['calendar']))  # the agent review's copy, kept the same

    def test_meeting_notes_get_the_meeting_rule(self):
        notes = {**message('m1', 'Notes: weekly sync', 'Next steps: owner sends the proposal to Sam.'), 'kind': 'meeting.notes'}
        ids = self.commit(notes)
        model = Model(lambda prompt: {'no_todo': [{'event_id': ids['m1'], 'why': 'Notes read'}]})
        self.review(model)
        self.assertIn(prompts.MEETING_RULE, model.prompts[0])
        self.assertIn('meeting.transcript', prompts.MEETING_RULE)
        self.assertIn(prompts.MEETING_RULE, prompts.batch_prompt(['work'], [{'id': 1, 'kind': 'gmail.message', 'meeting': {'id': 'x'}}], {}, {}))
        self.assertNotIn(prompts.MEETING_RULE, prompts.batch_prompt(['work'], [{'id': 1, 'kind': 'gmail.message'}], {}, {}))

    def test_the_log_says_how_long_each_part_is_and_nothing_of_it(self):
        said = batch_review.part_sizes([{'id': 1, 'body': 'Dear Kim'}], {'open': 1}, {'senders': ['Kim'], 'analysis_id': 'x'},
                                       {'handled_next': True, 'plans': (), 'owner': 'About me', 'facts': '', 'first_look': False, 'unread': ()})
        self.assertEqual(said, f"instructions={len(prompts.instructions())} owner=8 status=10 senders=7 messages=28")

    def test_a_claims_calls_share_the_prefix_through_status_with_the_same_parts(self):
        """The meeting notes rule, the one rule that changes between a claim's calls, comes after the claim's context and
        status, so calls with and without it share the cached prefix up to there. The same parts as before, only that
        one moved: before, it came right after the list mail rule."""
        claim = {'projects': {'Launch': [1]}, 'senders': {'sam@example.org': {'name': 'Sam'}}, 'open_todos_here': [{'id': 's1'}]}
        status = {'open': [{'suggestion_id': 's1', 'title': 'Send the deck'}]}
        parts = dict(preferences='- kept', facts='- a fact', promises='- p1', notes='- a note', handoffs='- a handoff',
                     teammates='Teammates: Sam')
        meeting = [{'id': 1, 'kind': 'meeting.notes', 'body': 'Next steps'}]
        mail = [{'id': 2, 'kind': 'gmail.message', 'body': 'Hi'}]
        new = prompts.batch_prompt(['work'], meeting, status, claim, **parts)
        other = prompts.batch_prompt(['work'], mail, status, claim, **parts)
        self.assertNotIn(prompts.MEETING_RULE, other)
        list_rule = next(p for p in other.split('\n\n') if p.startswith('List mail'))
        before = other.replace(list_rule, list_rule + '\n\n' + prompts.MEETING_RULE, 1).replace(
            '\n\nThe batch (1 messages): ' + prompts.encoded(mail), '\n\nThe batch (1 messages): ' + prompts.encoded(meeting))
        self.assertEqual(sorted(new.split('\n\n')), sorted(before.split('\n\n')))  # the same parts, the same text
        self.assertNotEqual(new, before)
        self.assertEqual(len(new), len(before))
        at = {name: new.index(text) for name, text in (('status', '\n\nStatus (the owner'), ('meeting', prompts.MEETING_RULE),
                                                        ('batch', '\n\nThe batch ('), ('context', '\n\nContext for this batch'),
                                                        ('notes', '- a note'), ('teammates', 'Teammates: Sam'))}
        self.assertLess(at['notes'], at['teammates'])
        self.assertLess(at['teammates'], at['context'])
        self.assertLess(at['context'], at['status'])
        self.assertLess(at['status'], at['meeting'])
        self.assertLess(at['meeting'], at['batch'])
        shared = other[:other.index('\n\nThe batch (')]  # everything up to the batch, status included
        self.assertTrue(new.startswith(shared))
        first_look = prompts.batch_prompt(['work'], meeting, status, claim, first_look=True, **parts)
        self.assertLess(first_look.index('first look'), first_look.index('\n\nStatus (the owner'))
        self.assertLess(first_look.index('\n\nStatus (the owner'), first_look.index(prompts.MEETING_RULE))

    def test_a_role_a_message_shows_is_set_in_the_graph(self):
        from machine.graph import core as graph
        ids = self.commit(message('one', 'Your tax return', 'Here is your draft return.\n\nAnn Lee, accountant at Lee & Co', sender='Ann Lee <ann@lee.example>'))
        with self.store.connect() as db:
            graph.build(db, {'accounts': self.app.config['accounts'], 'embeddings': {'enabled': False}}, a.now())
        self.store.role_text = lambda run_id: ''  # people to find roles for go to the agent turn; this run has none
        model = Model(lambda prompt: {'roles': [{'event_id': ids['one'], 'role': 'accountant', 'quote': 'Ann Lee, accountant at Lee & Co'}],
                                      'no_todo': [{'event_id': ids['one'], 'why': 'Draft return to read'}]})
        result, runner = self.review(model)
        self.assertEqual((result, runner.requests), ('ok', []))
        self.assertIn('Roles:', model.prompts[0])
        with self.store.connect() as db:
            self.assertEqual(json.loads(graph.resolve(db, 'email:ann@lee.example')['info'])['role'], 'accountant')

    def test_signals_a_long_first_page_left_out_are_reviewed_in_the_same_run(self):
        ids = self.commit(message('one', 'A', 'first'), message('two', 'B', 'the one left out'))
        original = self.app.action

        def apply(name, args, owner_dashboard=False):
            got = original(name, args, owner_dashboard)
            if name == 'begin_analysis' and got.get('events'):  # as claim_reply.fit does when a page is too long
                moved = got['events'].pop()['id']
                got['left_out'] = f'Left out to keep this reply whole: signals [{moved}] of this page (read them with events, their account and event_ids, before finishing).'
            return got
        self.app.action = apply
        model = Model(lambda prompt: {'no_todo': [{'event_id': ids['one'], 'why': 'Nothing'}, {'event_id': ids['two'], 'why': 'Nothing'}]})
        self.review(model)
        self.assertIn('the one left out', model.prompts[0])
        self.assertEqual(self.rows('SELECT count(*) n FROM events WHERE analyzed_version<version')[0]['n'], 0)

    def test_calls_per_run_are_capped_and_the_rest_waits_for_the_next_run(self):
        ids = self.commit(message('one', 'A', 'a'), message('two', 'B', 'b'), message('three', 'C', 'c'))
        model = Model(*[lambda prompt: {}] * 3)
        with unittest.mock.patch.object(batch_review, 'chunks', lambda views, **k: [[v] for v in views]), \
                unittest.mock.patch.object(batch_review, 'MAX_CHUNKS', 2):
            result, _ = self.review(model)
        self.assertEqual((result, len(model.prompts)), ('ok', 2))
        left = self.rows('SELECT id,deferrals FROM events WHERE analyzed_version<version')
        self.assertEqual(len(left), 1)
        self.assertIn(left[0]['id'], ids.values())
        self.assertEqual(left[0]['deferrals'], 0)  # released, not deferred: no step toward being set aside, its place kept

    @staticmethod
    def clock(*times):
        """A run's clock: these readings in turn, then the last one for good."""
        left = list(times)
        return lambda: left.pop(0) if len(left) > 1 else left[0]

    def test_no_call_starts_after_the_runs_deadline(self):
        self.commit(message('one', 'A', 'a'), message('two', 'B', 'b'))
        model = Model(lambda prompt: {})
        # the deadline is set, the first call goes, then time is up
        with unittest.mock.patch.object(batch_review, 'chunks', lambda views, **k: [[v] for v in views]), \
                unittest.mock.patch.object(batch_review, 'clock', self.clock(0, 10, 10, 5000)):
            result, _ = self.review(model)
        self.assertEqual((result, len(model.prompts)), ('ok', 1))
        left = self.rows('SELECT deferrals FROM events WHERE analyzed_version<version')
        self.assertEqual([r['deferrals'] for r in left], [0])

    def test_no_re_ask_or_follow_up_starts_after_the_deadline(self):
        ids = self.commit(message('one', 'A', 'a'))
        model = Model('no json here')  # unreadable: the re-ask would come after the deadline
        with unittest.mock.patch.object(batch_review, 'clock', self.clock(0, 10, 10, 5000)):
            result, _ = self.review(model)
        self.assertEqual((result, len(model.prompts)), ('ok', 1))
        self.assertEqual(self.rows('SELECT deferrals FROM events WHERE analyzed_version<version'), [{'deferrals': 0}])
        self.commit(message('two', 'Order form', 'Can you sign the order form?'))
        calls = []
        original = self.app.action

        def apply(name, args, owner_dashboard=False):
            calls.append(name)
            if name == 'suggest':
                raise ValueError('Give a body')  # told back: a follow-up would come after the deadline
            return original(name, args, owner_dashboard)
        self.app.action = apply
        self.app.config['review_worker']['gap_seconds'] = 0
        model = Model(lambda prompt: {'todos': [{'event_ids': [ids['one']], 'title': 'Sign it'}]})
        later = (dt.datetime.fromisoformat(a.now()) + dt.timedelta(hours=1)).isoformat()
        with unittest.mock.patch.object(batch_review, 'clock', self.clock(0, 10, 10, 5000)), patch_everywhere(a, 'now', return_value=later):
            result, _ = self.review(model)
        self.assertEqual((result, len(model.prompts)), ('ok', 1))

    def test_each_call_ends_by_the_runs_deadline(self):
        ids = self.commit(message('one', 'A', 'a'))
        timeouts = []

        def run(config, text, model, thinking, timeout=None, usage=None, purpose=None):
            timeouts.append((timeout, purpose))  # one purpose for every call: one prompt cache key (model_direct.cache_key)
            return json.dumps({'no_todo': [{'event_id': ids['one'], 'why': 'Nothing'}]})
        self.app.batch_turn = None
        start = 1500 - batch_review.FINISH_RESERVE - 40  # 40 s of the run left when the call starts
        with unittest.mock.patch.object(batch_review.model_service, 'run', run), \
                unittest.mock.patch.object(batch_review, 'clock', self.clock(0, start)):
            self.assertEqual(self.app.review_step(Runner()), 'ok')
        self.assertEqual(timeouts, [(40, 'batch_review')])

    def test_a_call_that_ran_out_of_time_goes_again_in_halves(self):
        # 2026-12-12: a first look's 40 messages took 16k output tokens (20 took 1.9k), past the Gateway's ~2-minute wait:
        # the whole run failed, its answer thrown away, and the next run was a slower agent turn
        ids = self.commit(*[message(f'm{i}', f'Note {i}', f'Body {i}') for i in range(5)])
        asked = []

        def answering(prompt):
            shown = [i for i in ids.values() if f'"id":{i},' in prompt.replace(' ', '')]
            asked.append(shown)
            return json.dumps({'no_todo': [{'event_id': i, 'why': 'Nothing to do'} for i in shown]})
        for late in (help_chat.too_long(), help_chat.Unavailable('Help can’t reach your model right now.')):
            with self.subTest(error=late.args[0]):
                asked.clear()
                self.app.__dict__.pop('_batch_agent_next', None)
                self.app.config['review_worker']['gap_seconds'] = 0
                with self.store.connect() as db:
                    db.execute('UPDATE events SET version=version+1')
                replies = [late]

                def run(config, text, model, thinking, timeout=None, usage=None, purpose=None):
                    if replies:
                        asked.append('ran out of time')
                        raise replies.pop(0)
                    return answering(text)
                self.app.batch_turn = None
                # can't reach: told apart from a model that is down by its having taken the Gateway's whole wait
                with unittest.mock.patch.object(batch_review.model_service, 'run', run), \
                        unittest.mock.patch.object(batch_review, 'clock', self.clock(0, 1, 1, 1, 200)):
                    self.assertEqual(self.app.review_step(Runner()), 'ok')
                self.assertEqual(asked[0], 'ran out of time')
                self.assertEqual([len(x) for x in asked[1:]], [3, 2])  # two halves, each its own call
                self.assertEqual(sorted(i for x in asked[1:] for i in x), sorted(ids.values()))
                self.assertEqual(self.rows('SELECT count(*) n FROM events WHERE analyzed_version<version')[0]['n'], 0)
                self.assertEqual(self.rows("SELECT kind FROM error_feed WHERE kind LIKE 'BatchReview.%'"), [])
                self.assertTrue(self.app.batch_review_on())

    def test_a_model_that_is_down_is_never_split(self):
        self.commit(message('one', 'A', 'a'), message('two', 'B', 'b'))
        with self.spending((help_chat.Unavailable('down'), None)):  # said at once: not a matter of time
            self.assertEqual(self.app.review_step(Runner()), 'error')
        self.assertTrue(self.app.batch_review_on())  # no answer at all: the next run is short once more

    def test_one_message_out_of_time_still_fails_the_run(self):
        self.commit(message('one', 'A', 'a'), message('two', 'B', 'b'))
        with unittest.mock.patch.object(batch_review, 'chunks', lambda views, **k: [[v] for v in views]), \
                self.spending((help_chat.too_long(), None)):  # a single message: nothing left to split
            self.assertEqual(self.app.review_step(Runner()), 'error')
        self.assertEqual([r['kind'] for r in self.rows("SELECT kind FROM error_feed WHERE kind LIKE 'BatchReview.%'")],
                         ['BatchReview.TooSlow.turn'])

    def test_runs_that_need_lookups_go_to_the_agent_turn(self):
        for key in batch_review.AGENT_PARTS:
            self.assertFalse(batch_review.batch_fits({key: 'something'}), key)
        self.assertFalse(batch_review.batch_fits({}, ['note:d1']))  # drafts or notes offered to learn from
        self.assertTrue(batch_review.batch_fits({'preferences': 'x', 'facts': 'y', 'promises': 'z', 'notes': 'n'}))

    def test_a_long_user_md_leaves_room_for_messages_or_the_run_is_an_agent_turn(self):
        self.assertTrue(batch_review.batch_fits({}, (), 'x' * 40000))  # USER.md at its cap still fits
        self.assertFalse(batch_review.batch_fits({'facts': 'f' * 150000}, (), 'x' * 40000))  # too little room left for messages

    def test_every_call_stays_within_the_runners_limit_with_user_md(self):
        workspace = Path(self.temp.name) / 'big'
        workspace.mkdir()
        (workspace / 'USER.md').write_text('# About me\n' + 'Leave newsletters alone. ' * 2000)  # past the 40,000 cap
        self.app.config['openclaw_workspace'] = str(workspace)
        self.commit(*[message(f'm{i}', f'Long {i}', 'word ' * 600) for i in range(8)])
        model = Model(*[lambda prompt: {}] * 12)
        fixed = len(prompts.instructions()) + 40000  # a runner limit that leaves little room once USER.md is in
        with unittest.mock.patch.object(batch_review, 'PROMPT_CHARS', fixed + 16000), unittest.mock.patch.object(batch_review, 'MIN_ROOM', 2000):
            result, runner = self.review(model)
        self.assertEqual((result, runner.requests), ('ok', []))
        self.assertGreater(len(model.prompts), 1)  # the messages split over calls to leave room for USER.md
        self.assertTrue(all(len(p) <= fixed + 16000 for p in model.prompts))
        self.assertTrue(all('[…shortened]' in p for p in model.prompts))
        self.assertEqual(self.rows('SELECT count(*) n FROM events WHERE analyzed_version<version')[0]['n'], 0)

    def test_a_call_that_would_pass_the_limit_is_never_sent_and_an_agent_turn_takes_the_claim(self):
        self.commit(message('one', 'Long', 'word ' * 3000))
        model = Model()
        with unittest.mock.patch.object(batch_review, 'PROMPT_CHARS', len(prompts.instructions()) + 6000), \
                unittest.mock.patch.object(batch_review, 'MIN_ROOM', 1000):
            result, runner = self.review(model)
        self.assertEqual((result, model.prompts, runner.requests), ('error', [], []))
        self.assertEqual(self.rows('SELECT count(*) n FROM events WHERE analyzed_version<version')[0]['n'], 1)  # unreviewed, given back
    def test_a_long_body_is_read_whole_or_never_judged_on_part_of_it(self):
        ids = self.commit(message('one', 'One', 'a ' * 9000 + 'END-ONE'), message('two', 'Two', 'b ' * 9000 + 'END-TWO'))
        model = Model(lambda prompt: {})
        result, _ = self.review(model)
        self.assertEqual((result, len(model.prompts)), ('ok', 1))
        self.assertEqual(sum(('END-ONE' in model.prompts[0], 'END-TWO' in model.prompts[0])), 1)  # one read whole, in the room
        left = self.rows('SELECT id,deferrals FROM events WHERE analyzed_version<version')
        self.assertEqual(len(left), 1)  # the other, not read whole for want of room: released for the next run
        self.assertEqual(left[0]['deferrals'], 0)
        self.assertIn(left[0]['id'], ids.values())

    def test_a_body_too_long_to_read_whole_goes_to_an_agent_turn_in_the_same_run_with_no_failure(self):
        # 2026-12: the hand-over ended the run as runtime_error ("The last check failed."), reported it, rechecked the
        # AI and counted a failure on the claim; the agent turn only came with the next run
        self.commit(message('one', 'Long', 'word ' * 8000))
        model = Model()
        with self.assertLogs('personal-assistant', 'INFO') as logs:
            result, runner = self.review(model, Runner('admitted'))
        self.assertEqual((result, model.prompts, [r['action'] for r in runner.requests]), ('admitted', [], ['start']))
        self.assertIn('handed over to an agent turn in this run reason=body_unread', '\n'.join(logs.output))
        run_id = self.run_id()
        self.assertEqual(self.rows('SELECT status,error FROM review_runs'), [{'status': 'running', 'error': None}])
        # the claim stays this run's, for its agent turn to resume (Store.begin_analysis), with no failure counted
        self.assertEqual(self.rows('SELECT status,owner_run,failures FROM analyses'), [{'status': 'running', 'owner_run': run_id, 'failures': 0}])
        self.assertEqual(self.rows('SELECT kind FROM error_feed'), [])
        self.assertEqual(self.rows("SELECT ref FROM run_inputs WHERE run_id=? AND kind='instructions' AND ref='review.batch_instructions'", run_id), [])
        self.assertTrue(self.app.batch_review_on())  # nothing failed batched
        self.assertEqual(self.rows('SELECT count(*) n FROM events WHERE analyzed_version<version')[0]['n'], 1)

    LONG = 'START-OF-IT ' + 'word ' * 8000 + 'can you confirm the 14th END-OF-IT'

    def test_in_a_first_look_a_body_too_long_is_reviewed_by_itself_on_its_start_and_end_and_nothing_waits(self):
        # 2026-12-23, a new sign-up: a batch of 40 went to an agent turn, which took four minutes and never finished it
        ids = self.commit(message('long', 'Long note', self.LONG), message('short', 'Hello', 'Just saying hi'),
                          message('other', 'Hello again', 'Just saying hi again'))
        with unittest.mock.patch.object(self.store, 'first_look_run', return_value=True):
            model = Model(lambda prompt: {'no_todo': [{'event_id': ids[k], 'why': 'Just a hello'} for k in ('short', 'other')]},
                          lambda prompt: {'todos': [{'event_ids': [ids['long']], 'title': 'Confirm the 14th to Sam', 'body': 'Sam asks if the **14th** works. Only part of the message was read.'}]})
            with self.at(0):
                self.assertEqual(self.waiting(), 3)
                result, runner = self.review(model)
        self.assertEqual((result, runner.requests, len(model.prompts)), ('ok', [], 2))  # no agent turn, two calls
        self.assertIn('Just saying hi', model.prompts[0])
        self.assertNotIn('word word', model.prompts[0])  # it never holds the others up
        self.assertIn('START-OF-IT', model.prompts[1])
        self.assertIn('END-OF-IT', model.prompts[1])
        self.assertIn('Too long to show whole', model.prompts[1])
        self.assertLess(model.prompts[1].count('word '), 3100)  # its start and end, not all 8,000
        self.assertEqual([r['title'] for r in self.rows('SELECT title FROM suggestions')], ['Confirm the 14th to Sam'])
        # reviewed, none deferred, so the count of what waits is right and it is never claimed again
        self.assertEqual(self.rows('SELECT DISTINCT deferrals,analyzed_version<version waiting FROM events'), [{'deferrals': 0, 'waiting': 0}])
        with self.at(30):
            self.assertEqual(self.waiting(), 0)
            self.assertEqual(self.review(Model(), Runner())[0], None)
        self.assertEqual(self.rows("SELECT name,detail FROM milestones WHERE name LIKE 'first_look_batch:%'"), [{'name': 'first_look_batch:too_long', 'detail': '1'}])

    def waiting(self):
        with self.store.connect() as db:
            return self.app.review_waiting(db)[0]

    def at(self, minutes):
        """now() that many minutes from the first call's."""
        if not hasattr(self, 'start'):
            self.start = dt.datetime.fromisoformat(a.now())
        return patch_everywhere(a, 'now', return_value=(self.start + dt.timedelta(minutes=minutes)).isoformat())

    def test_an_agent_turn_that_ends_ok_without_finishing_is_reported_and_its_batch_is_not_handed_over_again(self):
        # 2026-12: an agent turn that couldn't reach its tools ended "Done." on a batch with a note too long to read
        # whole; the claim came back and was handed over again a minute later, about 35 times an hour, for hours
        ids = self.commit(message('long', 'Long note', 'word ' * 8000), message('short', 'Hello', 'Just saying hi'))
        self.app.config['openclaw_config'] = str(Path(self.temp.name) / 'none.json')  # never this computer's AI
        with self.at(0):
            result, runner = self.review(Model(), Runner('admitted'))
        self.assertEqual((result, [r['action'] for r in runner.requests]), ('admitted', ['start']))
        with self.at(1), self.assertLogs('personal-assistant', 'ERROR') as logs:
            result, runner = self.review(Model(), Runner('ok'))  # the agent turn ends ok, its claim unfinished
        self.assertEqual(result, 'ok')
        self.assertIn('review loop unfinished', '\n'.join(logs.output))
        self.assertEqual(self.rows('SELECT kind,message FROM error_feed'),
                         [{'kind': 'ReviewLoop.unfinished', 'message': 'review end ok, not closed: agent_body_unread ai_own finish_not_tried'}])
        self.assertEqual(self.rows('SELECT status,last_error,failures FROM analyses'),
                         [{'status': 'retryable', 'last_error': 'review_not_finished', 'failures': 1}])
        model = Model(lambda prompt: {'no_todo': [{'event_id': ids['short'], 'why': 'Just a hello'}]},
                      lambda prompt: {'no_todo': [{'event_id': ids['long'], 'why': 'Only words'}]})
        with self.at(3):
            result, runner = self.review(model)
        self.assertEqual((result, runner.requests), ('ok', []))  # batched, no agent turn again
        self.assertEqual(len(model.prompts), 2)
        self.assertNotIn('word word word', model.prompts[0])  # the long note never holds the short one up
        self.assertIn('Too long to show whole', model.prompts[1])  # it is reviewed by itself, on its start and end
        self.assertEqual(self.rows('SELECT status FROM analyses'), [{'status': 'complete'}])
        self.assertEqual(self.rows('SELECT source_id,deferrals,analyzed_version<version waiting FROM events ORDER BY source_id'),
                         [{'source_id': 'long', 'deferrals': 0, 'waiting': 0}, {'source_id': 'short', 'deferrals': 0, 'waiting': 0}])

    def test_the_report_says_why_it_was_an_agent_turn_and_what_refused_its_finish(self):
        from machine.app import review_loop
        self.commit(message('one', 'Hello', 'Just saying hi'))
        self.app.config['openclaw_config'] = str(Path(self.temp.name) / 'none.json')  # never this computer's AI
        self.app.store.slipped = lambda run_id: 'Possibly slipped mail'

        def turn(request):  # an agent turn whose finish names nothing of its batch, and that then stops
            host = {'_review_session': 'agent:main:assistant-review-signals-' + request['job_id'], '_review_run': request['job_id']}
            claim = self.app.action('begin_analysis', {'account_ids': ['work'], 'limit': 120, **host})
            with self.assertRaisesRegex(ValueError, 'must belong to this batch'):
                self.app.action('finish_analysis', {'analysis_id': claim['analysis_id'], 'reviewed_ids': [999], **host})
            return {'status': 'ok'}
        with self.assertLogs('personal-assistant', 'ERROR'):
            self.assertEqual(self.review(Model(), turn)[0], 'ok')
        self.assertEqual(self.rows('SELECT message FROM error_feed'), [{'message': 'review end ok, not closed: agent_slipped ai_own finish_not_in_batch'}])
        with self.store.connect() as db:
            db.execute('UPDATE review_runs SET agent_why=NULL')
            db.execute("UPDATE analyses SET refused='another-run finish_shape'")  # an earlier run's refusal of the same claim
            self.assertEqual(review_loop.cause(db, self.run_id()), 'agent_unknown finish_not_tried')

    def test_which_kind_of_ai_a_report_names(self):
        from machine.app import review_loop
        with unittest.mock.patch.object(review_loop.chatgpt_plan, 'takes', side_effect=lambda config, ref: ref == 'openai/gpt-6.2-sol'), \
                unittest.mock.patch.object(review_loop.models, 'oauth_configured', return_value=False), \
                unittest.mock.patch.object(review_loop.models, 'claude_plan_route', return_value=True):
            self.assertEqual([review_loop.ai({}, ref) for ref in ('included/gpt-6-luna', 'claude-cli/claude-opus-5-6', 'anthropic/claude-opus-5-6', 'openai/gpt-6.2-sol', 'ollama/local', None)],
                             ['ai_included', 'ai_claude_plan', 'ai_claude_plan', 'ai_chatgpt_plan', 'ai_own', 'ai_own'])

    def test_the_same_claim_resumed_again_backs_off_by_its_attempts(self):
        from machine.app import review_loop
        self.assertEqual([review_loop.resume_gap(n, {}) for n in (1, 2, 3, 138)], [60, 120, 240, 1800])
        self.commit(message('long', 'Long note', 'word ' * 8000))
        with self.at(0):
            self.review(Model(), Runner('admitted'))
        with self.at(1), self.assertLogs('personal-assistant', 'ERROR'):
            self.review(Model(), Runner('ok'))
        with self.store.connect() as db:
            db.execute('UPDATE analyses SET attempts=3')  # resumed twice before
        with self.at(4):  # 3 minutes after the last run: within its 4
            result, runner = self.review(Model(), Runner('admitted'))
        self.assertEqual((result, runner.requests, len(self.rows('SELECT 1 FROM review_runs'))), (None, [], 1))
        with self.at(6):
            result, runner = self.review(Model(lambda prompt: {}), Runner('admitted'))
        self.assertEqual((result, runner.requests), ('ok', []))
        self.assertEqual(len(self.rows('SELECT 1 FROM review_runs')), 2)

    def test_reviews_past_the_hourly_cap_wait_and_raise_an_error_once(self):
        from machine.app import review_loop
        self.commit(message('one', 'Hello', 'Just saying hi'))
        start = dt.datetime.fromisoformat(a.now())
        with self.store.connect() as db:
            for n in range(review_loop.RUNS_PER_HOUR):
                at = (start - dt.timedelta(minutes=50 - n * 2)).isoformat()
                db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,finished_at) VALUES(?,?,?,?,?)",
                           (f'{n:032x}', 'ok', at, at, at))
        with self.assertLogs('personal-assistant', 'ERROR') as logs:
            for minutes in (0, 5):
                with self.at(minutes):
                    result, runner = self.review(Model(), Runner('admitted'))
                self.assertEqual((result, runner.requests), (None, []))
        self.assertEqual(sum('review loop cap' in line for line in logs.output), 1)  # once an hour, not every tick
        self.assertEqual([(r['kind'], r['count']) for r in self.rows('SELECT kind,count FROM error_feed')], [('ReviewLoop.cap', 1)])
        self.assertEqual(len(self.rows('SELECT 1 FROM review_runs')), review_loop.RUNS_PER_HOUR)
        with self.at(45):  # the oldest of them past the hour: room again
            result, _ = self.review(Model(lambda prompt: {}))
        self.assertEqual(result, 'ok')

    def test_blocks_the_agent_prompt_leaves_out_for_its_limit_still_reach_the_batched_calls(self):
        ids = self.commit(message('one', 'Intro', "I'll send you the deck by Monday. Sam"))
        self.review(Model({'promises': [{'direction': 'theirs', 'event_id': ids['one'], 'who': 'Sam', 'what': 'Send the deck', 'due': '2026-12-07'}],
                           'no_todo': [{'event_id': ids['one'], 'why': 'Sam will send the deck'}]}))
        self.commit(message('two', 'Lunch', 'Lunch on Friday?'))
        self.app.review_squeeze = 0.02  # the agent prompt's limit leaves every block it can do without out
        model = Model(lambda prompt: {'no_todo': []})
        later = dt.datetime.fromisoformat(a.now()) + dt.timedelta(hours=1)
        with patch_everywhere(a, 'now', return_value=later.isoformat()), self.assertLogs('personal-assistant', 'INFO') as logs:
            result, _ = self.review(model)
        self.assertNotIn('left out', '\n'.join(logs.output))  # nothing was, for the model that answers
        self.assertEqual((result, len(model.prompts)), ('ok', 1))
        self.assertIn('Send the deck', model.prompts[0])  # the open promise, in the batched call's own budget
        self.assertIn('promise', {r['kind'] for r in self.rows('SELECT kind FROM memory_use WHERE run_id=?', self.run_id())})

    def test_batches_are_bounded_by_count_and_size(self):
        views = [{'id': i, 'body': 'x' * 10} for i in range(95)]
        self.assertEqual([len(c) for c in batch_review.chunks(views)], [40, 40, 15])
        big = [{'id': i, 'body': 'x' * 40000} for i in range(4)]
        self.assertEqual([len(c) for c in batch_review.chunks(big)], [2, 2])

    def test_a_long_project_name_is_cut_at_a_word(self):
        """Dutch and German names pass the 60 characters easily, and one refused the whole finish (seen December 2026)."""
        from machine.graph import core as graph
        long = 'Renovatie van de gezamenlijke boerderij in de Westhoek met de buren'
        short = 'Renovatie van de gezamenlijke boerderij in de Westhoek met'
        answers = batch_review.Answers()
        answers.add({'projects': {long: [1], ' Acme  VAT ': [2]}, 'stages': [{'event_id': 1, 'project': long, 'stage': 'Won'}, {'event_id': 2, 'stage': 'Won'}]}, {1, 2})
        self.assertEqual(answers.projects, {short: [1], 'Acme VAT': [2]})
        self.assertEqual([s.get('project') for s in answers.stages], [short, None])
        self.assertEqual(batch_review.project_name('x' * 80), 'x' * 60)
        self.assertEqual(batch_review.project_name('a' * 60), 'a' * 60)
        with self.store.connect() as db:
            self.assertTrue(graph.project_id(db, batch_review.project_name(long), '2026-12-25T10:00:00+00:00'))

    def test_a_first_look_sorts_what_it_read(self):
        self.assertIn('first look', prompts.batch_prompt(['work'], [], {}, {}, first_look=True))
        self.assertNotIn('first look', prompts.batch_prompt(['work'], [], {}, {}))
        answers = batch_review.Answers()
        answers.add({'read': {'people': [1, 2], 'newsletters': ['3', 'x']}, 'defer': [2]}, {1, 2, 3})
        args = answers.finish('an', [1, 2, 3], {'_review_session': 's'})
        self.assertEqual(args['read'], {'people': [1, 2], 'newsletters': [3]})
        self.assertEqual(args['reviewed_ids'], [1, 3])

    def test_an_answer_in_the_wrong_shape_is_told_back_and_ids_outside_the_batch_are_left_out(self):
        ids = self.commit(message('one', 'Order form', 'Can you sign the order form?'), message('two', 'B', 'b'), message('three', 'C', 'c'))
        sign = {'event_ids': [ids['one']], 'title': 'Sign the order form', 'body': 'Sam asks for a signature.'}
        model = Model({'todos': sign, 'handoffs_taken': 'x', 'facts': [None], 'roles': ['x'],  # one object, text, no objects
                       'no_todo': [{'event_id': str(ids['two']), 'why': 'Nothing'}, {'event_id': 999999, 'why': 'Not ours'}, 'junk'],
                       'defer': ['x', 999999, ids['three']], 'team': [{'event_id': 999999, 'share': 'client', 'line': 'Not ours'}],
                       'projects': {'P': 'not a list', 'Q': [999999]}, 'summary': ['not text']},  # stages: test_moves_or_team_lines_in_another_shape_...
                      {'todos': [sign]})
        result, runner = self.review(model)
        self.assertEqual((result, runner.requests, len(model.prompts)), ('ok', [], 2))
        for key in ('todos', 'handoffs_taken', 'facts', 'roles'):
            self.assertIn(f'- {key}: not applied', model.prompts[1])
        self.assertEqual([r['title'] for r in self.rows('SELECT title FROM suggestions')], ['Sign the order form'])
        self.assertEqual([r['source_id'] for r in self.rows('SELECT source_id FROM events WHERE analyzed_version<version')], ['three'])  # its defer kept
        self.assertEqual(self.rows('SELECT status FROM analyses')[0]['status'], 'complete')

    def test_a_wrong_shape_never_answered_again_leaves_its_message_deferred(self):
        ids = self.commit(message('one', 'Order form', 'Can you sign the order form?'), message('two', 'B', 'b'))
        model = Model({'todos': {'event_ids': [ids['one']], 'title': 'Sign the order form'}, 'no_todo': [{'event_id': ids['two'], 'why': 'Nothing'}]},
                      {}, {})
        result, _ = self.review(model)
        self.assertEqual(result, 'ok')
        left = self.rows('SELECT source_id,deferrals FROM events WHERE analyzed_version<version')
        self.assertEqual([(r['source_id'], r['deferrals']) for r in left], [('one', 1)])

    def test_one_to_do_refused_before_its_save_leaves_the_other_messages_reviewed(self):
        ids = self.commit(message('one', 'Order form', 'Can you sign the order form?'), message('two', 'Invoice', 'Please pay invoice 7 by Friday.'))
        sign = {'event_ids': [ids['one']], 'title': 'Sign the order form'}  # no body: refused before the save, every time
        model = Model({'todos': [sign, {'event_ids': [ids['two']], 'title': 'Pay invoice 7', 'body': 'Due Friday.'}]},
                      {'todos': [sign]}, {'todos': [sign]})
        result, runner = self.review(model)
        self.assertEqual((result, runner.requests, len(model.prompts)), ('ok', [], 1 + batch_review.FOLLOW_UPS))
        self.assertIn('suggest needs body', model.prompts[1])
        self.assertEqual([r['title'] for r in self.rows('SELECT title FROM suggestions')], ['Pay invoice 7'])
        left = self.rows('SELECT source_id,deferrals FROM events WHERE analyzed_version<version')
        self.assertEqual([(r['source_id'], r['deferrals']) for r in left], [('one', 1)])  # a later review tries it; the invoice is reviewed

    def test_a_no_todo_without_a_why_does_not_clear_a_refused_to_do(self):
        ids = self.commit(message('one', 'Order form', 'Can you sign the order form?'))
        model = Model({'todos': [{'event_ids': [ids['one']], 'title': 'Sign the order form'}]},
                      {'no_todo': [{'event_id': ids['one']}]}, {'no_todo': [{'event_id': ids['one'], 'why': ' '}]})
        result, _ = self.review(model)
        self.assertEqual(result, 'ok')
        self.assertEqual(self.rows('SELECT deferrals FROM events WHERE analyzed_version<version'), [{'deferrals': 1}])

    def test_a_save_that_failed_is_held_back_without_a_deferral(self):
        import sqlite3
        ids = self.commit(message('one', 'Order form', 'Can you sign the order form?'), message('two', 'Invoice', 'Please pay invoice 7 by Friday.'))
        original = self.app.action

        def apply(name, args, owner_dashboard=False):
            if name == 'suggest_save' and ids['one'] in args.get('event_ids', ()):
                raise sqlite3.OperationalError('database is locked')
            return original(name, args, owner_dashboard)
        self.app.action = apply
        sign = {'event_ids': [ids['one']], 'title': 'Sign the order form', 'body': 'Sam asks for a signature.'}
        model = Model({'todos': [sign, {'event_ids': [ids['two']], 'title': 'Pay invoice 7', 'body': 'Due Friday.'}]},
                      {'todos': [sign]}, {'todos': [sign]})
        result, _ = self.review(model)
        self.assertEqual(result, 'ok')
        self.assertEqual([r['title'] for r in self.rows('SELECT title FROM suggestions')], ['Pay invoice 7'])
        left = self.rows('SELECT source_id,deferrals FROM events WHERE analyzed_version<version')
        self.assertEqual([(r['source_id'], r['deferrals']) for r in left], [('one', 0)])  # never a step toward being set aside

    def test_a_wrong_extra_costs_itself_never_the_to_do(self):
        """After a few refusals the message was reviewed like any other, with no to-do. Whatever the follow-up says of it."""
        wrong = {'handoff_to': 'nobody@example.org', 'due': 'Friday', 'when': 'someday', 'waiting_on': 'Sam to send it', 'awaiting_event_id': 999, 'card_id': 'nope',
                 'based_on': 999, 'done_check': {'url': 'nowhere'}, 'done_when': 'y' * 900, 'expires_at': 'later', 'title': 'sign the form ' * 9, 'body': 'Sam asks for it. ' * 60}
        for field, value in wrong.items():
            for follow_up in ({}, {'no_todo': [{'event_id': 1, 'why': 'Sam needs the order form signed'}]}):
                with self.subTest(field=field, follow_up=bool(follow_up)):
                    self.setUp()
                    self.app.config['review_worker']['gap_seconds'] = 0
                    self.assertEqual(self.commit(message('one', 'Order form', 'Can you sign the order form?')), {'one': 1})
                    todo = {'event_ids': [1], 'title': 'Sign the order form', 'body': 'Sam asks for a signature.', 'done_when': 'Sam has the form', field: value}

                    def model(prompt):
                        return json.dumps(follow_up if 'Your answer: ' in prompt else {'todos': [todo]})
                    self.assertEqual(self.review(model)[0], 'ok')
                    if field != 'handoff_to':  # told back first, and never reviewed without its to-do
                        self.assertEqual(self.rows('SELECT id FROM events WHERE analyzed_version<version'), [{'id': 1}])
                        self.assertEqual(self.review(model)[0], 'ok')
                    [card] = self.rows('SELECT title,body FROM suggestions')
                    self.assertTrue(card['title'].lower().startswith('sign the') and len(card['title']) <= 90 and len(card['body']) <= 700)
                    self.assertEqual(self.rows('SELECT id FROM events WHERE analyzed_version<version'), [])

    def test_an_extra_put_right_after_it_was_told_back_is_kept(self):
        ids = self.commit(message('one', 'Order form', 'Can you sign the order form by December 4, 2026?'))
        todo = {'event_ids': [ids['one']], 'title': 'Sign the order form', 'body': 'Sam asks for a signature.'}
        self.review(Model({'todos': [{**todo, 'due': 'Friday'}]}, {'todos': [{**todo, 'due': '2026-12-04'}]}))
        self.assertEqual(self.rows('SELECT due FROM suggestions'), [{'due': '2026-12-04'}])

    def test_a_to_do_on_a_message_that_does_not_exist_leaves_the_unmentioned_ones_for_a_later_review(self):
        ids = self.commit(message('one', 'Order form', 'Can you sign the order form?'), message('two', 'Hello', 'Just saying hi'))
        model = Model({'todos': [{'event_ids': [4242], 'title': 'Sign the order form', 'body': 'Sam asks for it.'}], 'no_todo': [{'event_id': ids['two'], 'why': 'Just a hello'}]}, {}, {})
        self.review(model)
        self.assertEqual([r['source_id'] for r in self.rows('SELECT source_id FROM events WHERE analyzed_version<version')], ['one'])

    def test_someone_elses_conversation_stays_without_a_to_do(self):
        """A refusal about whose it is, or the same matter, is not an extra: it stays refused."""
        for words in ("That meeting is on someone else's calendar", 'Not saved yet. These open cards share'):
            with self.store.connect() as db:
                self.assertIsNone(review_saves.without(db, {'event_ids': [1], 'title': 'a', 'body': 'b', 'due': '2026-12-04'}, ValueError(words)))

    def test_a_bad_share_verdict_on_one_thread_leaves_the_others_finished(self):
        ids = self.commit(message('one', 'Launch', 'The launch moved to March'), message('two', 'Pricing', 'New price list attached'))
        model = Model(lambda prompt: {'no_todo': [{'event_id': ids['one'], 'why': 'News'}, {'event_id': ids['two'], 'why': 'News'}],
                                      'team': [{'event_id': ids['one'], 'share': 'team', 'line': 'Launch moved'},
                                               {'event_id': ids['two'], 'share': 'internal', 'line': 'New prices'}]})
        result, runner = self.review(model)
        self.assertEqual((result, runner.requests, len(model.prompts)), ('ok', [], 1))
        self.assertTrue(self.app.batch_review_on())
        judged = {r['event_id']: r['verdict'] for r in self.rows('SELECT event_id,verdict FROM share_threads')}
        self.assertEqual(judged, {ids['two']: 'internal'})  # the unreadable verdict is no verdict: that thread stays the owner's
        self.assertEqual(self.rows('SELECT count(*) n FROM events WHERE analyzed_version<version')[0]['n'], 0)

    def test_a_batch_never_shares_a_thread_the_owner_or_an_earlier_review_kept_private(self):
        from machine.shared_graph import core as shared_graph
        ids = self.commit(message('one', 'Diagnosis', 'Results from the clinic'), message('two', 'Contract', 'Signed contract attached'),
                          message('three', 'Family', 'Dinner on Sunday?'))
        with self.store.connect() as db:
            shared_graph.ensure(db)
            shared_graph.judge(db, [{'event_id': ids['one'], 'share': 'sensitive', 'line': ''},
                                    {'event_id': ids['three'], 'share': 'personal', 'line': ''}])
            shared_graph.set_hand(db, ids['two'], 'private')  # Only you, by hand
        model = Model(lambda prompt: {'no_todo': [{'event_id': i, 'why': 'Nothing'} for i in ids.values()],
                                      'team': [{'event_id': i, 'share': 'client', 'line': 'Client news'} for i in ids.values()]})
        result, _ = self.review(model)
        self.assertEqual(result, 'ok')
        rows = {r['event_id']: (r['verdict'], r['hand']) for r in self.rows('SELECT event_id,verdict,hand FROM share_threads')}
        self.assertEqual(rows[ids['one']][0], 'sensitive')
        self.assertEqual(rows[ids['three']][0], 'personal')
        self.assertEqual(rows[ids['two']][1], 'private')
        lines = {r['event_id'] for r in self.rows('SELECT event_id FROM share_lines')}
        self.assertFalse(lines & {ids['one'], ids['three']})

    def test_a_refused_finish_is_told_back_once_and_the_answer_to_it_finishes(self):
        ids = self.commit(message('one', 'Re: Proposal', 'Thanks, all clear'))
        original, finishes = self.app.action, []

        def apply(name, args, owner_dashboard=False):
            if name == 'finish_analysis':
                finishes.append(args)
                if len(finishes) == 1:
                    raise ValueError(f'Not finished yet. These replies have no open to-do: {ids["one"]} "Re: Proposal" (Deal)')
            return original(name, args, owner_dashboard)
        self.app.action = apply
        model = Model({}, {'replies': [{'event_id': ids['one'], 'why': 'A thanks'}]})
        result, runner = self.review(model)
        self.assertEqual((result, runner.requests, len(model.prompts)), ('ok', [], 2))
        self.assertIn('Not finished yet', model.prompts[1])
        self.assertIn('Thanks, all clear', model.prompts[1])  # the message it names goes with it
        self.assertEqual(finishes[-1]['replies'], [{'event_id': ids['one'], 'why': 'A thanks'}])
        self.assertEqual(self.rows('SELECT status FROM analyses')[0]['status'], 'complete')

    def test_a_finish_still_refused_hands_over_without_an_error_report(self):
        # the store refusing a review that left a step undone works as meant: the claim goes to an agent turn, logged,
        # never a BatchReview error report (2026-12: one hosted Machine's waiting to-do refusal showed as a fault)
        from machine.store.review import NotFinished
        ids = self.commit(message('one', 'Re: Proposal', 'Thanks, all clear'))
        original = self.app.action

        def apply(name, args, owner_dashboard=False):
            if name == 'finish_analysis':
                raise NotFinished(f'Not finished yet. These messages are with the people an open to-do waits on: event_ids [{ids["one"]}]')
            return original(name, args, owner_dashboard)
        self.app.action = apply
        model = Model({'no_todo': [{'event_id': ids['one'], 'why': 'A thanks'}]}, {'no_todo': [{'event_id': ids['one'], 'why': 'A thanks'}]})
        with self.assertLogs('personal-assistant', 'INFO') as logs:
            result, _ = self.review(model)
        self.assertEqual((result, len(model.prompts)), ('error', 2))  # told back once, then handed over
        self.assertIn('batch review handed over: finish still refused', '\n'.join(logs.output))
        self.assertEqual(self.rows('SELECT status FROM analyses')[0]['status'], 'retryable')
        self.assertFalse(self.app.batch_review_on())  # the next run is an agent turn, which resumes the claim
        self.assertEqual(self.rows("SELECT kind FROM error_feed WHERE kind LIKE 'BatchReview.%'"), [])

    def board(self):
        from machine.graph import core as graph
        with self.store.connect() as db:
            graph.board_row(db, 'Deals', ['Lead', 'Won'], 'owner', a.now())

    def moves(self):
        return self.rows('SELECT p.name,m.stage,m.event_id FROM project_moves m JOIN projects p ON p.id=m.project_id ORDER BY m.id')

    def test_a_refused_finish_leaves_no_move_made_and_the_retry_makes_it_once(self):
        # finish_analysis made the moves, then refused for a board reply (the move made the message one): with team
        # entries the Shared Graph's table setup (executescript) had committed them before the refusal
        self.board()
        ids = self.commit(message('one', 'Re: Order', 'Can we sign at 10% off?'))
        move = {'project': 'Order', 'board': 'Deals', 'stage': 'Lead', 'reason': 'They asked for terms', 'event_id': ids['one']}
        seen = []

        def retry(prompt):
            seen.append((self.moves(), self.rows('SELECT count(*) n FROM projects')[0]['n']))
            return {'replies': [{'event_id': ids['one'], 'why': 'Asked on a call'}]}
        model = Model({'no_todo': [{'event_id': ids['one'], 'why': 'Terms'}], 'stages': [move],
                       'team': [{'event_id': ids['one'], 'share': 'client', 'line': 'Sam asked for terms'}]}, retry)
        result, runner = self.review(model)
        self.assertEqual((result, runner.requests), ('ok', []))
        self.assertIn('Not finished yet', model.prompts[1])
        self.assertEqual(seen, [([], 0)])  # nothing of the refused finish stayed: no project, no move
        self.assertEqual(self.moves(), [{'name': 'Order', 'stage': 'Lead', 'event_id': ids['one']}])

    def test_a_move_on_a_board_the_owner_does_not_have_is_left_out_and_the_rest_is_saved(self):
        # a Trello message names Trello's own board: such a move refused the finish twice, and the run with it
        self.board()
        ids = self.commit(message('one', 'Order', 'They asked for terms'), message('two', 'Print the flyers', 'Action: addMemberToCard\nBoard: Launch'))
        moves = [{'project': 'Order', 'board': 'deals', 'stage': 'Lead', 'reason': 'They asked for terms', 'event_id': ids['one']},
                 {'project': 'Flyers', 'board': 'Launch', 'stage': 'To do', 'reason': 'Pia was added', 'event_id': ids['two']}]
        model = Model({'no_todo': [{'event_id': i, 'why': 'Nothing to do'} for i in ids.values()], 'stages': moves,
                       'replies': [{'event_id': ids['one'], 'why': 'Asked on a call'}]})
        result, runner = self.review(model)
        self.assertEqual((result, runner.requests, len(model.prompts)), ('ok', [], 1))
        self.assertEqual(self.moves(), [{'name': 'Order', 'stage': 'Lead', 'event_id': ids['one']}])
        self.assertEqual(self.rows('SELECT status FROM analyses')[0]['status'], 'complete')

    def test_a_refused_move_is_left_out_alone_and_the_rest_of_the_review_is_saved(self):
        # a project on no board, named without its condition: that one move refused the finish twice, and the whole run with it
        from machine.graph import core as graph
        for done in ({}, {'done': True}):
            with self.subTest(done=done):
                self.setUp()
                self.board()
                ids = self.commit(message('one', 'Order', 'They asked for terms'), message('two', 'Garden', 'The plants are in'))
                with self.store.connect() as db:
                    graph.label(db, [ids['two']], 'Garden', 'review', a.now())
                moves = [{'project': 'Garden', 'reason': 'The plants are in', 'event_id': ids['two'], **done},
                         {'project': 'Order', 'board': 'Deals', 'stage': 'Lead', 'reason': 'They asked for terms', 'event_id': ids['one']}]
                model = Model({'no_todo': [{'event_id': i, 'why': 'Nothing to do'} for i in ids.values()], 'stages': moves,
                               'replies': [{'event_id': ids['one'], 'why': 'Asked on a call'}]})
                with self.assertLogs('personal-assistant', 'INFO') as logs:
                    result, runner = self.review(model)
                self.assertEqual((result, runner.requests, len(model.prompts)), ('ok', [], 1))
                self.assertIn('batch review left out field=stages error=ValueError', '\n'.join(logs.output))
                self.assertEqual(self.moves(), [{'name': 'Order', 'stage': 'Lead', 'event_id': ids['one']}])
                self.assertEqual(self.rows('SELECT id FROM events WHERE analyzed_version<version'), [])

    def test_a_refused_project_label_is_left_out_alone_and_a_long_name_is_shortened(self):
        long = 'Renovatie van de gezamenlijke boerderij in de Westhoek met de buren'
        ids = self.commit(message('one', 'Boerderij', 'De offerte is binnen'), message('two', 'Garden', 'The plants are in'), message('three', 'Vat', 'Filed'))
        model = Model({'no_todo': [{'event_id': i, 'why': 'Nothing to do'} for i in ids.values()],
                       'projects': {long: [ids['one']], 'project:9999': [ids['two']], 'Acme VAT': [ids['three']]}})
        with self.assertLogs('personal-assistant', 'INFO') as logs:
            result, runner = self.review(model)
        said = '\n'.join(logs.output)
        self.assertEqual((result, runner.requests, len(model.prompts)), ('ok', [], 1))
        self.assertIn('batch review shortened field=project', said)
        self.assertIn('batch review left out field=project error=OwnerError', said)
        self.assertNotIn('Renovatie', said)
        self.assertEqual({r['name'] for r in self.rows('SELECT name FROM projects')}, {'Renovatie van de gezamenlijke boerderij in de Westhoek met', 'Acme VAT'})
        self.assertEqual(self.rows('SELECT id FROM events WHERE analyzed_version<version'), [])

    def test_moves_or_team_lines_in_another_shape_hand_the_claim_to_an_agent_turn(self):
        # the finish would mark the messages reviewed without them: the run fails instead, nothing is marked reviewed
        for answer, wrong in (({'stages': {'project': 'Order', 'stage': 'Won'}}, 'stages'), ({'team': 'client'}, 'team'),
                              ({'stages': [{'project': ['Order'], 'stage': 'Won', 'event_id': 0}]}, 'stages.project'),
                              ({'stages': [{'project': 'Order', 'stage': 'Won', 'event_id': []}]}, 'stages.event_id'),
                              ({'stages': [{'project': 'Order', 'stage': 'Won', 'event_id': '\u00b9'}]}, 'stages.event_id'),
                              ({'stages': [{'project': 'Order', 'stage': 'Won'}]}, 'stages.event_id'),
                              ({'stages': ['Order to Won']}, 'stages.entry'),
                              ({'team': [{'event_id': 0, 'share': {'verdict': 'client'}, 'line': 'Sam signed'}]}, 'team.share'),
                              ({'team': [{'event_id': True, 'share': 'client', 'line': 'Sam signed'}]}, 'team.event_id'),
                              ({'team': [{'event_id': 0, 'share': 'client', 'line': {'text': 'Sam signed'}}]}, 'team.line')):
            with self.subTest(answer=answer):
                self.setUp()
                ids = self.commit(message('one', 'Order', 'Order signed'))
                answer = json.loads(json.dumps(answer).replace(': 0', f": {ids['one']}"))
                result, _ = self.review(Model({**answer, 'no_todo': [{'event_id': ids['one'], 'why': 'Signed'}]}))
                self.assertEqual(result, 'error')
                self.assertFalse(self.app.batch_review_on())
                self.assertEqual(self.rows('SELECT status FROM analyses')[0]['status'], 'retryable')
                self.assertEqual(len(self.rows('SELECT id FROM events WHERE analyzed_version<version')), 1)
                feed = self.rows("SELECT kind,message FROM error_feed WHERE kind LIKE 'BatchReview.%'")
                self.assertEqual([r['kind'] for r in feed], [f'BatchReview.MalformedAnswer.{wrong}.add'])
                self.assertNotIn('Sam', json.dumps(feed))

    def test_no_moves_or_team_lines_in_any_empty_shape_is_no_reason_to_fail(self):
        # an empty object or text carries no move to lose, as an empty list doesn't (shaped reads all three as none)
        for answer in ({'stages': {}}, {'team': ''}, {'stages': '', 'team': {}}, {'stages': [], 'team': None}):
            with self.subTest(answer=answer):
                self.setUp()
                ids = self.commit(message('one', 'Order', 'Order signed'))
                result, runner = self.review(Model({**answer, 'no_todo': [{'event_id': ids['one'], 'why': 'Signed'}]}))
                self.assertEqual((result, runner.requests), ('ok', []))
                self.assertTrue(self.app.batch_review_on())
                self.assertEqual(self.rows('SELECT id FROM events WHERE analyzed_version<version'), [])
                self.assertEqual(self.rows("SELECT kind FROM error_feed WHERE kind LIKE 'BatchReview.%'"), [])

    def test_a_failed_run_reports_where_it_was_raised_never_what_it_said(self):
        ids = self.commit(message('one', 'Re: Order', 'Signed, see attached'))
        original = self.app.action

        def refuse_with_text():
            raise ValueError('Secret words from a message')

        def apply(name, args, owner_dashboard=False):
            if name == 'finish_analysis':
                refuse_with_text()
            return original(name, args, owner_dashboard)
        self.app.action = apply
        model = Model({'no_todo': [{'event_id': ids['one'], 'why': 'Signed'}]}, {})
        with self.assertLogs('personal-assistant', 'WARNING') as logs:
            result, _ = self.review(model)
        self.assertEqual(result, 'error')
        self.assertFalse(self.app.batch_review_on())
        line = [m for m in logs.output if 'batch review error=' in m][0]
        self.assertIn('error=ValueError at=tests/test_review_batch_calls.py:', line)
        self.assertIn(':refuse_with_text step=machine/app/batch_review.py:', line)
        self.assertTrue(line.endswith(':batch_review_claim'))
        feed = self.rows("SELECT kind,location,message FROM error_feed WHERE kind LIKE 'BatchReview.%'")
        self.assertEqual([(r['kind'], r['location'].rsplit(':', 1)[0]) for r in feed],
                         [('BatchReview.ValueError.batch_review_claim', 'tests/test_review_batch_calls.py:refuse_with_text')])
        everything = json.dumps([logs.output, self.rows('SELECT * FROM error_feed')])
        self.assertNotIn('Secret', everything)  # the error's message: never logged or reported

    def test_a_failed_run_hands_over_even_when_its_report_fails(self):
        with unittest.mock.patch.object(batch_review.LOG, 'warning', side_effect=RuntimeError('log down')), \
                unittest.mock.patch.object(self.store, 'connect', side_effect=RuntimeError('db down')):
            receipt = self.app.batch_failed(ValueError('x'))
        self.assertEqual(receipt['status'], 'error')
        self.assertFalse(self.app.batch_review_on())

    def test_a_runs_end_is_saved_before_its_record_log_and_report(self):
        # the run's record (run_stamp.failed), a log line or an error report that fails at the end of a run (review_step)
        # never leaves the run starting nor its claim running: both are saved first
        ids = self.commit(message('one', 'Re: Order', 'Signed, see attached'))
        original = self.app.action

        def apply(name, args, owner_dashboard=False):
            if name == 'finish_analysis':
                raise ValueError('refused')
            return original(name, args, owner_dashboard)
        self.app.action = apply
        model = Model({'no_todo': [{'event_id': ids['one'], 'why': 'Signed'}]}, {})
        import model_check
        from machine.store import review_split
        with unittest.mock.patch.object(batch_review.LOG, 'warning', side_effect=RuntimeError('log down')), \
                unittest.mock.patch.object(run_stamp, 'failed', side_effect=sqlite3.OperationalError('Secret stamp words')), \
                unittest.mock.patch.object(review_split, 'batch_failure', return_value=True), \
                unittest.mock.patch.object(model_check, 'answering', side_effect=sqlite3.OperationalError('Secret health words')):
            result, _ = self.review(model)
        self.assertEqual(result, 'error')
        self.assertEqual(self.rows('SELECT status FROM review_runs')[0]['status'], 'error')
        self.assertEqual(self.rows('SELECT status FROM analyses')[0]['status'], 'retryable')
        self.assertFalse(self.app.batch_review_on())
        feed = self.rows("SELECT kind,message,location FROM error_feed WHERE message='review end note failed'")
        self.assertEqual(sorted(r['kind'] for r in feed), ['OperationalError', 'RuntimeError'])  # by type only: the stamp, the log
        self.assertNotIn('Secret', json.dumps(self.rows('SELECT * FROM error_feed')))

    def test_batching_comes_back_only_after_an_agent_turn_made_progress(self):
        def claim(status):
            with self.store.connect() as db:
                db.execute("INSERT OR REPLACE INTO analyses(id,started_at,items,status,owner_run) VALUES('c1',?,'[]',?,'r1')", (a.now(), status))
        self.app._batch_agent_next = True
        claim('retryable')
        with self.store.connect() as db:
            self.app.review_agent_progress(db, 'r2')  # an agent turn that finished nothing: still agent turns
        self.assertFalse(self.app.batch_review_on())
        claim('complete')
        with self.store.connect() as db:
            self.app.review_agent_progress(db, 'r1')  # it finished the claim
        self.assertTrue(self.app.batch_review_on())

    def test_a_claim_that_failed_batched_twice_stays_with_agent_turns_until_done(self):
        self.app._batch_fails = {'c1': batch_review.BATCH_FAILS}
        self.assertFalse(self.app.batch_review_on())
        with self.store.connect() as db:
            db.execute("INSERT INTO analyses(id,started_at,items,status,owner_run) VALUES('c1',?,'[]','retryable','r1')", (a.now(),))
            self.app.review_agent_progress(db, 'r2')
        self.assertFalse(self.app.batch_review_on())  # nothing marked reviewed; the claim is still open
        with self.store.connect() as db:
            db.execute("UPDATE analyses SET status='complete',owner_run='r3' WHERE id='c1'")
            self.app.review_agent_progress(db, 'r3')
        self.assertTrue(self.app.batch_review_on())

    def test_a_failed_run_keeps_what_it_saved_and_hands_its_claim_to_an_agent_turn(self):
        ids = self.commit(message('one', 'Order form', 'Can you sign the order form?'))
        original = self.app.action

        def apply(name, args, owner_dashboard=False):
            if name == 'finish_analysis':
                raise ValueError('Analysis refused')  # and again after the re-ask: the run fails after its to-do was saved
            return original(name, args, owner_dashboard)
        self.app.action = apply
        todo = {'todos': [{'event_ids': [ids['one']], 'title': 'Sign the order form', 'body': 'Sam asks.'}]}
        result, _ = self.review(Model(todo, {}))
        self.assertEqual(result, 'error')
        self.assertEqual(self.rows('SELECT status FROM analyses')[0]['status'], 'retryable')
        self.assertEqual(len(self.rows('SELECT id FROM suggestions')), 1)
        self.assertFalse(self.app.batch_review_on())  # the next run is the agent's, which resumes the claim

    def failed_hands_over(self, result):
        """A batched run that failed: ended with an error, its claim back, the next run an agent turn, its type reported."""
        self.assertEqual(result, 'error')
        self.assertEqual(self.rows('SELECT status FROM review_runs')[0]['status'], 'error')
        self.assertFalse(self.app.batch_review_on())
        self.assertEqual([r['kind'].split('.')[:2] for r in self.rows("SELECT kind FROM error_feed WHERE kind LIKE 'BatchReview.%'")],
                         [['BatchReview', 'RuntimeError']])  # and the step that called it
        self.app.config['review_worker']['gap_seconds'] = 0
        later = dt.datetime.fromisoformat(a.now()) + dt.timedelta(hours=1)
        with patch_everywhere(a, 'now', return_value=later.isoformat()):
            result, runner = self.review(Model(), Runner('admitted'))  # the agent turn resumes the claim
        self.assertEqual((result, len(runner.requests)), ('admitted', 1))

    def test_any_error_from_the_model_call_hands_the_next_run_to_an_agent_turn(self):
        self.commit(message('one', 'Order form', 'Can you sign the order form?'))

        def broken(prompt):
            raise RuntimeError('a bug, or an error no list named')
        result, runner = self.review(broken)
        self.assertEqual(runner.requests, [])
        self.assertEqual(self.rows('SELECT status FROM analyses')[0]['status'], 'retryable')
        self.failed_hands_over(result)

    def test_any_error_in_the_setup_hands_the_next_run_to_an_agent_turn(self):
        self.commit(message('one', 'Order form', 'Can you sign the order form?'))
        model = Model()
        with unittest.mock.patch.object(batch_review.run_stamp, 'given', side_effect=RuntimeError('setup')):
            result, runner = self.review(model)
        self.assertEqual((runner.requests, model.prompts), ([], []))
        self.failed_hands_over(result)

    def test_an_ai_that_gave_no_answer_is_asked_the_short_way_once_more(self):
        no_answer = help_chat.Unavailable('x')
        self.app.batch_failed(no_answer)
        self.assertTrue(self.app.batch_review_on())  # nothing says the batch is at fault, and an agent turn costs many times as much
        self.app.batch_failed(no_answer)
        self.assertFalse(self.app.batch_review_on())  # twice in a row: perhaps it only refuses this way of asking
        for name in ('_batch_agent_next', '_batch_no_answer'):
            self.app.__dict__.pop(name, None)
        self.app.batch_failed(help_chat.Unavailable('x', reason='refused'))
        self.assertFalse(self.app.batch_review_on())

    def test_a_batched_run_lost_mid_run_hands_the_next_run_to_an_agent_turn(self):
        self.commit(message('one', 'Order form', 'Can you sign the order form?'))

        def stopped(prompt):
            raise KeyboardInterrupt  # the service stopped mid-run: nothing in it ends the run
        with self.assertRaises(KeyboardInterrupt):
            self.review(stopped)
        self.assertEqual(self.rows('SELECT status FROM review_runs')[0]['status'], 'starting')
        self.app.__dict__.pop('_batch_agent_next', None)  # a restarted service starts batched
        later = dt.datetime.fromisoformat(a.now()) + dt.timedelta(hours=1)
        with patch_everywhere(a, 'now', return_value=later.isoformat()):
            result, runner = self.review(Model(), Runner('lost'))  # the runner knows nothing of it: lost
        self.assertEqual((result, runner.requests[0]['action']), ('lost', 'stop'))
        self.assertFalse(self.app.batch_review_on())


if __name__ == '__main__':
    unittest.main()
