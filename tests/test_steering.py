"""What the owner says while a to-do's run works goes into that run (`steering`, machine/store/steering.py), in our own engine with a
scripted model: read before its next question, nothing changed or saved while it waits, never lost at the run's end, nothing done twice."""
import json
import subprocess
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

import test_unread_words
from machine.runs import preparation_state
from machine import chat_files, talk_live
from machine.app import handled_check
from machine.app import preparation as app_preparation
from machine.chat import unseen_draft
from machine.engine.tools import browser
from machine.runs import run_record
from machine.store import decision_rows, steering, whats_new
from timeutil import now
from test_own_loop import calls, says

FIRST, SECOND = test_unread_words.FIRST, test_unread_words.SECOND
NOT_SEEN = 'the owner has not seen this draft before their latest message'


class Steered(test_unread_words.UnreadWords):
    test_without_the_record_of_runs_it_is_as_before = test_a_look_that_fails_ends_the_run_as_before = test_not_when_there_is_no_step_left = None
    test_over_a_restart_it_counts_as_told = test_the_words_that_invite_it_are_only_openclaws = test_what_waits_for_a_result = None
    test_the_next_run_is_told_both_in_order_and_later_ones_neither = test_one_message_is_told_as_before = None
    test_an_answer_keeps_its_question_and_a_long_row_of_messages_is_cut_with_a_word = test_words_a_later_save_dealt_with_are_not_brought_up_again = None
    flag = None  # not in config.json: on by itself, with an AI that was tried (steering.TRIED)

    def started(self, store):
        store.config['steering'] = self.flag
        if self.flag is None:
            del store.config['steering']
        tried = mock.patch.object(steering, 'TRIED', (*steering.TRIED, 'fake-model'))
        tried.start()
        self.addCleanup(tried.stop)
        app = super().started(store)
        app.own_loop().engine.deaths.clear()  # one engine for all tests here, and three killed in a row send work to OpenClaw
        return app

    def todo(self, *steps):
        """The model's first answer waits until the app has the run down as working: before that a message starts a new one, as today."""
        self.sent = []

        def first(handler, body):
            for _ in range(500):
                if self.now(self.on)[0] == 'running':
                    break
                time.sleep(0.02)
            return steps[0](handler, body) if callable(steps[0]) else steps[0]
        return super().todo(*([first, *steps[1:]] if steps else ()))

    def look(self, n, *said, press=True):
        """A step that looks something up, while which the owner writes; press: the worker hears of it before the answer is in."""
        def step(handler, body):
            if said:
                self.says_now(*said)
                if press:
                    self.on.own_loop().tell_runs()
            return [calls('events', n, ids=[1], account_ids=['all'])]
        return step

    def works(self):
        """A run that is surely in the middle of its work: its model says nothing until go() or the test's end."""
        asked, over = threading.Event(), threading.Event()
        self.addCleanup(over.set)

        def thinks(handler, body):
            asked.set()
            over.wait(20)
            return [says('x')]
        app = self.todo(self.look(1), thinks)
        self.steps(app, asked.is_set)
        return app, over.set

    def questions(self):
        """The run's own questions to the model; the app asks one without tools in between, or last (a check of a saved answer)."""
        return [asked for asked in self.fake.asked if asked.get('tools')]

    def heard(self):
        """Per question to the model: the owner's words in it, in order."""
        out = []
        for asked in self.questions():
            text = json.dumps(asked['input'], ensure_ascii=False)
            out.append([w for _, w in sorted((text.index(w), w) for w in dict.fromkeys(self.sent) if w in text)])
        return out

    def results(self):
        return [i['output'] for i in self.questions()[-1]['input'] if i.get('type') == 'function_call_output']

    def runs(self):
        with self.on.store.connect() as db:
            return [r[0] for r in db.execute('SELECT status FROM preparation_runs ORDER BY rowid')]

    def steers(self):
        with self.on.store.connect() as db:
            return [found['steer'] for _, found in sorted(steering.states(db, self.on.config, self.sid).items())]

    def to_the_end(self, app):
        self.steps(app, lambda: app.settle_ended() or self.now(app)[0] == 'done' and not {'running', 'starting'} & set(self.runs()))


class IntoTheRun(Steered):
    def test_it_is_read_before_the_next_question_in_the_same_run(self):
        app = self.todo(self.look(1), self.look(2, FIRST, SECOND), self.notes_it)
        self.to_the_end(app)
        self.assertEqual(self.heard(), [[], [], [FIRST, SECOND]])
        self.assertEqual((self.runs(), self.steers()), (['ok'], ['read', 'read']))
        self.assertEqual(json.dumps(self.questions()[-1]['input'], ensure_ascii=False).count(steering.SAYS), 2)
        with app.store.connect() as db:
            self.assertEqual(db.execute('SELECT decision_id FROM preparations').fetchone()[0], 'chat-1')

    def test_nothing_is_saved_over_the_head_of_one_that_waits(self):
        def saves_blind(handler, body):
            self.says_now(FIRST)
            return self.notes_it(handler, body)
        app = self.todo(saves_blind, self.notes_it)
        self.to_the_end(app)
        self.assertEqual(self.heard(), [[], [FIRST]])
        self.assertIn(steering.READ_FIRST, self.results()[0])
        self.assertEqual((self.runs(), self.steers()), (['ok'], ['read']))

    def test_the_save_itself_looks_too(self):
        """The message lands between the gate's yes and the save."""
        app = self.todo(self.notes_it, self.notes_it)
        real, said = app.store.prepare, []

        def prepare(*args, **more):
            if not said:
                said.append(1)
                self.says_now(FIRST)
            return real(*args, **more)
        with mock.patch.object(app.store, 'prepare', prepare):
            self.to_the_end(app)
        self.assertEqual((self.heard(), self.runs(), self.steers()), ([[], [FIRST]], ['ok'], ['read']))

    def test_looking_up_goes_on_and_changing_does_not(self):
        app, go = self.works()
        with app.store.connect() as db:
            job = db.execute('SELECT job_id FROM preparations').fetchone()[0]
            self.assertEqual([steering.refusal(db, job, *how) for how in ((True, False), (False, True))], ['', ''])
        self.says_now(FIRST)
        with app.store.connect() as db:
            self.assertEqual([steering.refusal(db, job, *how) for how in ((True, True), (True, False), (False, True))], ['', steering.READ_FIRST, steering.END_TURN])
        go()

    def test_one_that_was_taken_back_holds_nothing(self):
        app, go = self.works()
        self.says_now(FIRST)
        with app.store.connect() as db:
            job = db.execute('SELECT job_id FROM preparations').fetchone()[0]
            self.assertEqual(steering.refusal(db, job, True, False), steering.READ_FIRST)
            db.execute("INSERT INTO decision_annotations(decision_id,status,reason) VALUES('chat-0','taken_back','x')")
            self.assertEqual((steering.waiting(db, job), steering.refusal(db, job, True, False)), ([], ''))
        go()

    def test_as_the_run_ends_it_goes_on_by_itself(self):
        def last(handler, body):
            self.says_now(FIRST)
            return [says('I have nothing to save.')]
        app = self.todo(self.look(1), last, self.notes_it, self.notes_it)
        self.to_the_end(app)
        self.assertEqual(self.heard()[-1], [FIRST])
        self.assertNotIn('queued', self.runs())
        self.assertEqual(run_record_unread(app, self.sid), [])
        self.assertEqual(sum(self.count_saves()), 1)

    def count_saves(self):
        with self.on.store.connect() as db:
            return [json.loads(r[0]).get('action') == 'prepare' for r in db.execute('SELECT params FROM preparation_calls WHERE error IS NULL')]

    def test_told_too_late_for_the_engine_the_session_goes_on(self):
        """The worker doesn't tell the engine at all: the run ends, and the to-do goes on with the message in its session."""
        app = self.todo(self.look(1), self.look(2, FIRST, press=False), [says('Nothing to save.')], [says('Still nothing.')], self.notes_it)
        with mock.patch.object(type(app.own_loop()), 'not_told', lambda *a: []):
            self.steps(app, lambda: len(self.runs()) == 2)
        self.to_the_end(app)
        self.assertEqual(self.runs(), ['ok', 'ok'])
        self.assertEqual(self.heard()[-1], [FIRST])
        self.assertIn('Nothing to save.', json.dumps(self.questions()[-1]['input']))  # the same session
        self.assertEqual(run_record_unread(app, self.sid), [])

    def test_five_in_a_row_are_read_in_order_each_once(self):
        words = [f'Correction number {n}.' for n in range(1, 6)]
        app = self.todo(self.look(1), self.look(2, *words[:2]), self.look(3, words[2], press=False), self.look(4, *words[3:]), self.notes_it)
        self.to_the_end(app)
        self.assertEqual(self.heard()[-1], words)
        last = json.dumps(self.questions()[-1]['input'])
        self.assertEqual([last.count(w) for w in words], [1] * 5)
        self.assertEqual((self.runs(), self.steers()), (['ok'], ['read'] * 5))

    def goes_down(self, whole, on=True):
        """While the model thinks and a message waits, the engine is killed, or the whole app: then nothing of the old one goes on."""
        said, over = threading.Event(), threading.Event()
        self.addCleanup(over.set)

        def down(handler, body):
            self.says_now(FIRST)
            said.set()
            over.wait(20)
            return [says('Nobody hears this.')]
        app = self.todo(self.look(1), down, *[self.notes_it] * 3)
        self.steps(app, said.is_set)
        old = app.own_loop()
        if whole:
            old.hear = lambda *_: None
            self.flag = on
            self.on = app = self.started(app.store)
        old.engine.proc.kill()
        over.set()
        self.to_the_end(app)
        self.assertEqual((self.runs(), self.steers()), (['ok'], ['read'] if on else []))  # the same run, which went on
        self.assertEqual([json.dumps(asked['input']).count(FIRST) for asked in self.questions()], [0, 0, 1])
        self.assertEqual((sum(self.count_saves()), run_record_unread(app, self.sid)), (1, []))

    def test_the_engine_dies_with_one_waiting(self):
        self.goes_down(whole=False)

    def test_the_app_restarts_with_one_waiting(self):
        self.goes_down(whole=True)

    def test_the_app_restarts_with_one_waiting_and_steering_off(self):
        """The run taken up again could not save, as a message waited, and was never told of it: it ended with a line about that."""
        self.goes_down(whole=True, on=False)

    def test_asked_with_it_and_down_before_that_was_written(self):
        """The words are in the kept transcript, the note that they were read isn't: the run taken up again has them once."""
        said, over = threading.Event(), threading.Event()
        self.addCleanup(over.set)

        def down(handler, body):
            handler.begins()
            for _ in range(500):
                if self.kept()[0]:
                    break
                time.sleep(0.02)
            said.set()
            over.wait(20)
            return [says('Nobody hears this.')]
        app = self.todo(self.look(1, FIRST), down, *[self.notes_it] * 3)
        with mock.patch.object(type(app.own_loop()), 'read_now', lambda *_: None):
            self.steps(app, said.is_set)
        self.assertEqual(self.steers(), ['waiting'])
        app.own_loop().engine.proc.kill()
        over.set()
        self.to_the_end(app)
        self.assertEqual(json.dumps(self.questions()[-1]['input']).count(FIRST), 1)
        self.assertEqual((self.runs(), self.steers(), sum(self.count_saves())), (['ok'], ['read'], 1))

    def test_down_in_a_step_nobody_knows_the_end_of(self):
        """A click that may have ordered something, their word right after it, and the app gone before the click's answer was kept:
        the owner looks first, nothing is clicked again, and the next run has their word and knows of that step."""
        ordered, down = [], threading.Event()

        def browse(run, name, params):
            ordered.append(params['ref'])
            self.says_now(FIRST)
            down.set()
            gone.wait(20)
            raise SystemExit  # its thread ends with the app
        gone = threading.Event()
        self.addCleanup(gone.set)
        order = {'type': 'function_call', 'id': 'fc_1', 'call_id': 'call_1', 'name': 'browser', 'arguments': json.dumps({'action': 'click', 'ref': 'e1'})}
        with mock.patch.object(browser, 'do', browse):
            app = self.todo([order], *[self.notes_it] * 3)
            self.steps(app, down.is_set)
            file = Path(app.config['openclaw_config'])
            file.write_text(file.read_text().replace('40000', '200000'))  # Try again brings the whole start once more: room for both
            old = app.own_loop()
            old.hear = lambda *_: None
            self.on = app = self.started(app.store)
            old.engine.proc.kill()
            self.steps(app, lambda: self.now(app)[0] not in ('running', 'starting'))
            gone.set()
        self.assertEqual((self.now(app)[0], len(self.questions()), run_record_unread(app, self.sid)[0][1]), ('blocked', 1, FIRST))
        with app.store.connect() as db:
            self.assertIn('cut off in the middle of its last step', db.execute('SELECT reason FROM preparations').fetchone()[0])
        app.store.decide(self.sid, 'retry', '', 'again-1', 'owner')  # they looked, and tap Try again
        self.to_the_end(app)
        last = json.dumps(self.questions()[-1]['input'])
        self.assertEqual((ordered, run_record_unread(app, self.sid)), (['e1'], []))
        self.assertIn(FIRST, last.rsplit('latest_feedback, the owner', 1)[1][:400])
        self.assertIn('Interrupted before its result was known. Check what is there now', last)

    def test_a_run_on_luna_stops_and_begins_again(self):
        """It forgets what it had read before (steering.hears): the message starts a new run, and the page shows it that way."""
        shown = []

        def luna(handler, body):
            with self.on.store.connect() as db:
                db.execute("UPDATE runtime_runs SET model='gpt-6-luna'")
            shown.append(self.on.action('card_chat', {'suggestion_id': self.sid}).get('steering'))
            self.says_now(FIRST)
            return self.notes_it(handler, body)
        app = self.todo(luna, self.notes_it)
        self.to_the_end(app)
        self.assertEqual((self.heard()[-1], len(self.runs()), self.runs()[-1], shown), ([FIRST], 2, 'ok', [None]))
        self.assertTrue(app.action('card_chat', {'suggestion_id': self.sid})['steering'])  # the new one runs on another model

    def test_an_ai_not_tried_yet_begins_again_unless_it_is_asked_for(self):
        for flag, runs in ((None, 2), (True, 1)):
            with self.subTest(flag):
                self.tearDown()
                self.setUp()
                shown, heard = [], []

                def other(handler, body):
                    with self.on.store.connect() as db:
                        shown.append(steering.hears(db, self.on.config, self.row(self.on, self.sid)['job_id']))
                    heard.extend(run.hears for run in self.on.own_loop().runs.values())
                    self.says_now(FIRST)
                    return self.notes_it(handler, body)
                with mock.patch.object(type(self), 'flag', flag):
                    app = self.todo(other, *[self.notes_it] * 2)
                with mock.patch.object(steering, 'TRIED', ('gpt-6.2-sol',)):
                    self.to_the_end(app)
                self.assertEqual((shown, heard, self.heard()[-1], len(self.runs()), self.runs()[-1]), ([bool(flag)], [bool(flag)], [FIRST], runs, 'ok'))

    def test_which_runs_hear_by_themselves(self):
        app, _ = self.works()
        job = self.row(app, self.sid)['job_id']
        with app.store.connect() as db:
            for model, ours, wants in (('gpt-6.1-terra', True, (True, True, False)), ('gpt-6.2-sol', True, (True, True, False)), ('gpt-6-luna', True, (False, False, False)),
                                       ('claude-opus-5-6', True, (False, True, False)), ('gpt-6.2-sol', False, (False, True, False))):
                db.execute('UPDATE runtime_runs SET id=?,model=?', (job if ours else 'another', model))
                db.execute("UPDATE run_attempts SET asked_model=?", (model,))
                for config, want in zip(({}, {'steering': True}, {'steering': False}), wants):
                    self.assertEqual(steering.hears(db, {**app.config, **config}, job), want, (model, ours, config))

    def test_the_notice_goes_to_who_has_it(self):
        entry = next(e for e in whats_new.ENTRIES if e['id'] == 'add-while-i-work')
        self.assertEqual((entry['model'], [whats_new.applies([entry], model=m, config={}) != [] for m in ('openai/gpt-6.2-sol', 'included/gpt-6.1-terra', 'openai/gpt-6-luna', 'claude-cli/opus')]),
                         (steering.TRIED[:2], [True, True, False, False]))

    def flips(self, on):
        self.on.config['steering'] = self.on.store.config['steering'] = on

    def test_switched_off_while_a_message_waits(self):
        """It went into this run, so this run or the one after it has it: nothing is saved over its head."""
        def saves_blind(handler, body):
            self.says_now(FIRST)
            self.flips(False)
            return self.notes_it(handler, body)
        app = self.todo(saves_blind, *[self.notes_it] * 2)
        self.to_the_end(app)
        self.assertEqual((self.heard()[-1], run_record_unread(app, self.sid), sum(self.count_saves())), ([FIRST], [], 1))
        self.assertIn(steering.READ_FIRST, self.results()[0])

    def test_switched_off_and_its_run_ends_with_words_only(self):
        def ends(handler, body):
            self.says_now(FIRST)
            self.flips(False)
            return [says('I am done.')]
        app = self.todo(ends, *[self.notes_it] * 3)
        with mock.patch.object(type(app.own_loop()), 'steer', lambda *_: None):  # as when it ends in the same moment
            self.to_the_end(app)
        self.assertEqual((self.heard()[-1], run_record_unread(app, self.sid), sum(self.count_saves())), ([FIRST], [], 1))

    def as_without_it(self, change='', flag=False, record=True, unasked=None, *, stays=False):
        """A run works, something is changed, the owner writes: the gate, the save and the end of that run do what they do without steering."""
        self.tearDown()
        self.setUp()
        with mock.patch.object(type(self), 'flag', flag):
            app = self.todo(self.look(1), [says('x')])
        self.steps(app, lambda: self.runs() == ['running'] and self.now(app)[0] == 'running')
        app.config['own_transcript'] = app.store.config['own_transcript'] = record
        with app.store.connect() as db:
            job = db.execute('SELECT job_id FROM preparations').fetchone()[0]
            if change:
                db.execute(change)
            if unasked:
                decision_rows.write(db, 'said-1', self.sid, 'other', FIRST, 'dashboard', unasked, who=decision_rows.AS_NAMED)
        if not unasked:
            self.says_now(FIRST)
        with app.store.connect() as db:
            self.assertEqual(db.execute('SELECT job_id=? FROM preparations', (job,)).fetchone()[0], stays)
            self.assertEqual(db.execute("SELECT count(*) FROM run_inputs WHERE kind='said_in'").fetchone()[0], 0)
            self.assertEqual([steering.refusal(db, job, *how) for how in ((True, False), (False, True))], ['', ''])
            steering.before_save(db, job)
            self.assertFalse(steering.carry_on(db, self.sid, job, lambda *_: self.fail('nothing goes on'), now()))
        answers = []
        for n, how in enumerate((steering.refusal, None)):
            with app.store.connect() as db:
                answers.append(preparation_state.tool_intent(db, {'job_id': job, 'call_id': f'c{n}', 'tool': 'web_fetch', 'params': {}, 'steering': how}, now()))
        self.assertEqual(*answers)
        self.assertEqual(bool(answers[0].get('active')) and not answers[0].get('refused'), stays)

    def test_without_a_message_that_went_in_nothing_is_asked_more(self):
        """Only what was written down as said into a run holds it, never what its times or its to-do suggest."""
        for flag in (False, True):
            for case in ({'change': "UPDATE preparations SET action_id='a1'"}, {'change': 'UPDATE suggestions SET early=1'},
                         {'change': "UPDATE preparation_runs SET held='{}'"}, {'change': "UPDATE preparation_runs SET slack_resume_at='2099-01-01'"},
                         {'record': False}, {'change': "UPDATE preparation_runs SET started_at='2000-01-01T00:00:00+00:00'", 'unasked': now(), 'stays': True},
                         {'unasked': '2099-01-01T00:00:00+00:00', 'stays': True}, *([{}] if not flag else [])):
                with self.subTest(case, flag=flag):
                    self.as_without_it(flag=flag, **case)

    def test_what_went_in_is_not_counted_as_given(self):
        app = self.todo(self.look(1, FIRST), self.notes_it)
        self.to_the_end(app)
        with app.store.connect() as db:
            job = db.execute('SELECT job_id FROM preparations').fetchone()[0]
            self.assertEqual([r['ref'] for r in run_record.input_rows(db, job) if r['kind'] == 'said_in'], ['decision:chat-0'])
            self.assertNotIn('said_in', [r['kind'] for r in run_record.inputs(db, job)])

    def test_switched_on_while_a_run_works_that_began_without_it(self):
        """It can't be told, so it does nothing more and the same session goes on with the message, as on OpenClaw."""
        def saves_blind(handler, body):
            self.flips(True)
            self.says_now(FIRST)
            return self.notes_it(handler, body)
        with mock.patch.object(type(self), 'flag', False):
            app = self.todo(saves_blind, lambda *_: [says('Ended.')], *[self.notes_it] * 2)
            self.to_the_end(app)
        self.assertEqual((self.heard(), run_record_unread(app, self.sid), sum(self.count_saves())), ([[], [], [FIRST]], [], 1))
        self.assertIn(steering.END_TURN, self.results()[0])

    def test_two_files_of_the_same_name(self):
        """Each message's files are put down when the run hears it: the second quote.pdf doesn't replace the first."""
        app = self.todo(self.notes_it)
        with app.store.connect() as db:
            for n in (0, 1):
                chat_files.save_bytes(db, app.config, self.sid, 'quote.pdf', b'%PDF-1.4 number ' + str(n).encode(), now())
                db.execute('UPDATE chat_files SET decision_id=? WHERE decision_id IS NULL', (f'chat-{n}',))
        lines = [app.message_files(f'chat-{n}', 'j1') for n in (0, 1, 0)]
        paths = [line.split('- ', 1)[1].split(' (application')[0] for line in lines]
        self.assertEqual([Path(p).read_bytes()[-1:] for p in paths], [b'0', b'1', b'0'])
        self.assertEqual(paths[0], paths[2])  # the same one again: no copy

    def stop_is_down(self):
        """The owner's Stop as the app writes it, before anything tells the run."""
        self.assertTrue(self.on.store.stop_chat(self.sid, self.row(self.on, self.sid)['job_id'], ''))

    def stopped(self, app, asked, steers):
        """It ended there: its model was asked nothing after Stop. The next run has both messages."""
        self.steps(app, lambda: self.now(app)[:2] == ('blocked', 'stopped') and 'running' not in self.runs())
        self.assertEqual((len(self.questions()), self.steers()), (asked, steers))
        self.says_now(SECOND)
        self.to_the_end(app)
        self.assertEqual(set(self.heard()[-1]), {FIRST, SECOND})
        self.assertEqual(run_record_unread(app, self.sid), [])
        self.assertEqual(sum(self.count_saves()), 1)

    def test_stop_keeps_it_for_the_next_run(self):
        """The engine has the message already and would take it into its next question; Stop is down before that."""
        def stops(handler, body):
            self.says_now(FIRST)
            self.on.own_loop().tell_runs()
            self.stop_is_down()
            return [calls('events', 2, ids=[1], account_ids=['all'])]
        app = self.todo(self.look(1), stops, *[self.notes_it] * 4)
        self.stopped(app, 2, ['waiting'])

    def test_stop_right_after_it_was_read(self):
        written = threading.Event()

        def stops(handler, body):
            handler.begins()
            self.assertTrue(written.wait(20))
            self.stop_is_down()
            return [calls('events', 3, ids=[1], account_ids=['all'])]
        app = self.todo(self.look(1), self.look(2, FIRST), stops, *[self.notes_it] * 4)
        real = app.own_loop().has_read
        with mock.patch.object(app.own_loop(), 'has_read', lambda *args: (real(*args), written.set())):
            self.stopped(app, 3, ['read'])

    def test_stop_between_the_engines_taking_it_and_our_writing_that_down(self):
        app = self.todo(self.look(1), self.look(2, FIRST), self.look(3), *[self.notes_it] * 4)
        real = app.own_loop().read_now

        def read_now(run, items):
            if FIRST in json.dumps(items) and not steps:
                steps.append(1)
                self.stop_is_down()
            return real(run, items)
        steps = []
        with mock.patch.object(app.own_loop(), 'read_now', read_now):
            self.steps(app, lambda: self.now(app)[:2] == ('blocked', 'stopped') and 'running' not in self.runs())
        self.assertEqual(self.steers(), ['waiting'])  # not down as read by a run that did nothing with it
        self.says_now(SECOND)
        self.to_the_end(app)
        self.assertEqual((set(self.heard()[-1]), run_record_unread(app, self.sid)), ({FIRST, SECOND}, []))

    def test_the_stop_button_ends_it_without_waiting_for_the_worker(self):
        ended = []

        def stops(handler, body):
            loop = self.on.own_loop()
            run = loop.runs[self.row(self.on, self.sid)['job_id']]
            self.assertTrue(self.on.chat_stop(self.sid)['stopped'])
            ended.append((run.over.wait(10), run.done and run.done['status']))
            return [calls('events', 2, ids=[1], account_ids=['all'])]
        app = self.todo(self.look(1), stops, *[self.notes_it] * 2)
        self.steps(app, lambda: ended and self.now(app)[:2] == ('blocked', 'stopped') and 'running' not in self.runs())
        self.assertEqual((ended, len(self.questions())), ([(True, 'aborted')], 2))

    def test_a_look_at_the_run_never_writes_over_a_stop(self):
        """The worker asks how the run is, hears that it works, and Stop comes before it has written that down: the mark that it was
        stopped went, and the run was left to end by itself."""
        app, go = self.works()
        real, tried = app_preparation.preparation_state.held, []

        def held(db, job):
            if not tried:  # the worker has read that it runs; Stop is pressed on another thread, and waits its turn
                tried.append(threading.Thread(target=self.stop_is_down))
                tried[0].start()
                tried[0].join(0.5)
            return real(db, job)
        with mock.patch.object(app_preparation.preparation_state, 'held', held):
            app.preparation_step(app.preparation_gateway)
        tried[0].join(20)
        with app.store.connect() as db:
            self.assertEqual(tuple(db.execute('SELECT status,error FROM preparations').fetchone()), ('blocked', 'stopped'))
        go()

    def test_two_on_a_to_do_that_rests_wait_for_nothing(self):
        app = self.todo(self.notes_it, self.notes_it)
        self.to_the_end(app)
        self.says_now(FIRST, SECOND)
        self.assertEqual(self.steers(), [])
        self.to_the_end(app)
        self.assertEqual((set(self.heard()[-1]), self.steers()), ({FIRST, SECOND}, []))

    def test_the_chat_says_which_it_read_and_where(self):
        seen = []

        def middle(handler, body):
            self.says_now(FIRST)
            seen.append(self.chat())
            self.on.own_loop().tell_runs()
            return [calls('events', 2, ids=[1], account_ids=['all'])]
        app = self.todo(self.look(1), middle, self.notes_it)
        self.to_the_end(app)
        before, after = seen[0], self.chat()
        self.assertEqual((before['steer'], 'read_at' in before, after['steer'], after['at']), ('waiting', False, 'read', before['at']))
        self.assertGreater(after['read_at'], after['at'])

    def test_the_open_chat_follows_the_run_without_openclaw(self):
        """As the page asks it, with the last cursor: its step, the message and that it was read, and the end, from our own record alone."""
        seen = []

        def asks():
            found = self.on.card_chat(self.sid, seen[-1]['cursor'] if seen else None)
            items = found['items'] if 'items' in found else seen[-1]['items']
            seen.append({**found, 'items': items, 'whole': 'items' in found, 'you': [i.get('steer') for i in items if i['kind'] == 'you']})

        def middle(handler, body):
            asks()
            with mock.patch.object(run_record, 'chat_messages', side_effect=AssertionError('nothing is new, so the conversation is not read again')):
                asks()
            self.says_now(FIRST)
            asks()
            self.on.own_loop().tell_runs()
            return [calls('events', 2, ids=[1], account_ids=['all'])]

        def last(handler, body):
            handler.begins()
            for _ in range(200):
                asks()
                if seen[-1]['you'] == ['read']:
                    break
                time.sleep(0.02)
            return self.notes_it(handler, body)
        app = self.todo(self.look(1), middle, last)
        app.config['openclaw_off'] = True
        self.to_the_end(app)
        going = list(seen)
        asks()
        self.assertFalse([s for s in seen if s.get('unavailable')])
        self.assertEqual([s['whole'] for s in going[:3]], [True, False, True])
        self.assertEqual([s['you'] for s in (going[0], going[1], going[2], going[-1])], [[], [], ['waiting'], ['read']])
        self.assertTrue(all(s['active'] and s['step']['title'] for s in going))
        self.assertEqual((seen[-1]['active'], seen[-1]['whole'], [i['kind'] for i in seen[-1]['items']][-2:]), (False, True, ['you', 'reply']))

    def chat(self):
        with self.on.store.connect() as db:
            owner, _ = self.on.card_chat_service(db, self.sid)
        return next(i for i in owner if i.get('text') == FIRST)

    def test_send_it_goes_by_the_draft_as_it_stood_when_they_wrote_it(self):
        """The check of a send is today's (chat.unseen_draft): it goes by the newest message the run has read."""
        why = {}

        def can(at):
            with self.on.store.connect() as db:
                why[at] = unseen_draft(db, self.sid, 'r1', db.execute('SELECT job_id FROM preparations').fetchone()[0])

        def drafted(handler, body):
            with self.on.store.connect() as db:
                db.execute('UPDATE suggestions SET next_action=? WHERE id=?', (json.dumps({'kind': 'email', 'revision': 'r1', 'to': ['a@example.com'], 'body': 'Hi'}), self.sid))
                db.execute("INSERT INTO draft_saves(suggestion_id,revision,saved_at) VALUES(?,'r1',?)", (self.sid, now()))
            can('before a word')
            self.says_now('Send it.')
            can('unread')
            self.on.own_loop().tell_runs()
            return [calls('events', 1, ids=[1], account_ids=['all'])]

        def read(handler, body):
            handler.begins()
            for _ in range(200):  # the app writes it down beside the answer; a call of the model's comes after it either way
                if self.steers() == ['read']:
                    break
                time.sleep(0.01)
            can('read')
            with self.on.store.connect() as db:
                db.execute("UPDATE draft_saves SET saved_at=? WHERE revision='r1'", (now(),))
            can('changed since')
            return self.notes_it(handler, body)
        app = self.todo(drafted, read)
        self.to_the_end(app)
        self.assertEqual({at: no or '' for at, no in why.items()}, {'before a word': NOT_SEEN, 'unread': NOT_SEEN, 'read': '', 'changed since': NOT_SEEN})

    def test_a_run_that_began_without_a_note_gets_the_rules_for_one_once(self):
        app = self.todo(self.look(1), self.look(2, FIRST, SECOND), self.look(3, 'And shorter.'), self.notes_it, self.notes_it)
        self.to_the_end(app)
        rules = app_preparation.NOTE_RULES
        self.assertEqual([json.dumps(asked['input']).count(rules) for asked in self.questions()], [0, 0, 1, 1])
        self.says_now('And in Dutch.')  # its next run's start has them, as today
        self.to_the_end(app)
        self.assertIn(rules, self.starts()[-1])

    def test_it_comes_with_its_id(self):
        self.assertIn('decision_id: chat-1\n' + FIRST, steering.words('chat-1', FIRST))

    def test_one_said_in_talk_is_answered_for_the_voice(self):
        self.assertIn(talk_live.RELAY_NOTE, steering.words('chat-talk-1', FIRST))
        self.assertNotIn(talk_live.RELAY_NOTE, steering.words('chat-1', FIRST))

    def test_a_correction_during_browser_work(self):
        """The step under way finishes and keeps its answer; the next click of that same answer isn't made; looking goes on."""
        done = []

        def browse(run, name, params):
            done.append(params.get('ref') or params['action'])
            if len(done) == 1:
                self.says_now(FIRST)
            return 'ok ' + done[-1]
        step = lambda n, **args: {'type': 'function_call', 'id': f'fc_{n}', 'call_id': f'call_{n}', 'name': 'browser', 'arguments': json.dumps(args)}  # noqa: E731
        with mock.patch.object(browser, 'do', browse):
            app = self.todo([step(1, action='click', ref='e1'), step(2, action='click', ref='e2'), step(3, action='snapshot')], [step(4, action='click', ref='e2')], self.notes_it)
            self.to_the_end(app)
        self.assertEqual(done, ['e1', 'snapshot', 'e2'])
        self.assertEqual(self.heard(), [[], [FIRST], [FIRST]])
        self.assertIn('ok e1', self.results()[0])
        self.assertIn(steering.READ_FIRST, self.results()[1])

    def test_what_was_done_outside_is_done_once(self):
        """A click that orders something, the owner's word right after it, and the engine killed before the model hears either."""
        ordered, said, over = [], threading.Event(), threading.Event()
        self.addCleanup(over.set)

        def browse(run, name, params):
            ordered.append(params['ref'])
            self.says_now(FIRST)
            return 'ordered, number 17'

        def down(handler, body):
            said.set()
            over.wait(20)
            return [says('Nobody hears this.')]
        order = {'type': 'function_call', 'id': 'fc_1', 'call_id': 'call_1', 'name': 'browser', 'arguments': json.dumps({'action': 'click', 'ref': 'e1'})}
        with mock.patch.object(browser, 'do', browse):
            app = self.todo([order], down, self.notes_it)
            self.steps(app, said.is_set)
            app.own_loop().engine.proc.kill()
            over.set()
            self.to_the_end(app)
        last = json.dumps(self.questions()[-1]['input'])
        self.assertEqual((ordered, last.count('ordered, number 17'), last.count(FIRST)), (['e1'], 1, 1))
        self.assertEqual((self.runs(), sum(self.count_saves()), run_record_unread(app, self.sid)), (['ok'], 1, []))

    def test_a_provider_that_fails_with_one_waiting(self):
        """The question is asked again; the words are heard once, and there is one save."""
        def busy(handler, body):
            self.says_now(FIRST)
            self.on.own_loop().tell_runs()
            return 503
        app = self.todo(self.look(1), busy, self.look(2), self.notes_it, self.notes_it)
        self.to_the_end(app)
        self.assertEqual(json.dumps(self.questions()[-1]['input']).count(FIRST), 1)
        self.assertEqual((self.runs(), self.steers(), sum(self.count_saves())), (['ok'], ['read'], 1))

    def kept(self):
        """How often the first message is in the session, and in the to-do's own record of what was said."""
        with self.on.store.connect() as db:
            return (sum(FIRST in r[0] for r in db.execute('SELECT item FROM runtime_items WHERE folded<>1')),
                    db.execute("SELECT count(*) FROM run_turns WHERE role='owner' AND decision_id='chat-0'").fetchone()[0])

    def test_a_question_that_fails_once_with_it_in(self):
        """Asked again with the same words in it: read once, and there once."""
        seen = []

        def fails(handler, body):
            seen.append((self.steers(), self.kept()[0]))
            return 503
        app = self.todo(self.look(1), self.look(2, FIRST), fails, self.notes_it)
        self.to_the_end(app)
        self.assertEqual(self.heard(), [[], [], [FIRST], [FIRST]])
        self.assertEqual(seen, [(['waiting'], 0)])  # nobody has read it yet
        self.assertEqual([json.dumps(q['input'], ensure_ascii=False).count(FIRST) for q in self.questions()], [0, 0, 1, 1])
        self.assertEqual((self.runs(), self.steers(), self.kept(), sum(self.count_saves())), (['ok'], ['read'], (1, 1), 1))

    def test_a_question_that_fails_for_good_with_it_in(self):
        """No answer to it ever began: the message is not read, and the to-do goes on with it in a run of its own."""
        app = self.todo(self.look(1), self.look(2, FIRST), *[(400, '{"error": {"message": "no"}}')], self.notes_it)
        self.steps(app, lambda: self.runs()[0] not in ('running', 'starting'))
        self.assertEqual((self.runs()[0], self.heard()[2], self.kept()[0]), ('error', [FIRST], 0))
        self.to_the_end(app)
        self.assertEqual(self.heard()[-1], [FIRST])
        self.assertEqual(json.dumps(self.questions()[-1]['input'], ensure_ascii=False).count(FIRST), 1)
        self.assertEqual((self.runs(), run_record_unread(app, self.sid), sum(self.count_saves())), (['error', 'ok'], [], 1))

    def test_a_session_too_long_for_the_question_it_is_in(self):
        """That question fails, the session is folded without it, and it is read with the next: word for word and once."""
        def folds(handler, body):
            self.assertNotIn(FIRST, json.dumps(body['input'], ensure_ascii=False))
            self.assertEqual((self.steers(), self.kept()[0]), (['waiting'], 0))
            return [says('Looked at two mails.')]
        app = self.todo(self.look(1), self.look(2, FIRST), (400, '{"error": {"code": "context_length_exceeded", "message": "too long"}}'), folds, self.notes_it)
        self.to_the_end(app)
        self.assertEqual(json.dumps(self.questions()[-1]['input'], ensure_ascii=False).count(FIRST), 1)
        self.assertIn('Looked at two mails.', json.dumps(self.questions()[-1]['input']))
        self.assertEqual((self.runs(), self.steers(), self.kept(), sum(self.count_saves())), (['ok'], ['read'], (1, 1), 1))

    def test_what_went_out_meanwhile_is_said(self):
        app = self.todo(self.look(1), self.look(2, FIRST), self.notes_it)
        with mock.patch.object(steering, 'gone_out', lambda db, job: ['email to sam@example.com']):
            self.to_the_end(app)
        self.assertIn('Already out, and not to be taken back', json.dumps(self.questions()[-1]['input']))


class NotIntoTheRun(Steered):
    def takes(self, change=''):
        app, go = self.works()
        self.addCleanup(go)
        with app.store.connect() as db:
            if change:
                db.execute(change)
            return [bool(steering.takes(db, {**app.config, **more}, self.sid, *who)) for more, who in (
                ({}, ('chat-9', 'dashboard', 0)), ({}, ('chat-9', 'dashboard', 1)), ({}, ('d', 'ai:1', 0)), ({}, ('handoff-checkin:1', 'dashboard', 0)),
                ({'steering': False}, ('chat-9', 'dashboard', 0)), ({'own_transcript': False}, ('chat-9', 'dashboard', 0)))]

    def test_only_a_run_that_works_and_was_asked_for(self):
        self.assertEqual(self.takes(), [True, False, False, False, False, False])
        for change in ("UPDATE preparations SET action_id='a1'", "UPDATE preparations SET status='starting'", "UPDATE preparation_runs SET held='{}'",
                       "UPDATE preparation_runs SET slack_resume_at='x'", "UPDATE preparation_runs SET finished_at='x'", "UPDATE preparation_runs SET saved_at='x'"):
            with self.subTest(change):
                self.tearDown()
                self.setUp()
                self.assertFalse(any(self.takes(change)))


class AtTheLastMoment(Steered):
    """A save ends the run without another question to the model, also one held until Slack has read the conversation. What the owner
    says right then is never lost: before it is kept the save is refused and the run reads it, after that a new run begins with it."""

    def held(self, *steps):
        app = self.todo(*steps)
        app.config['draft_before_slack'] = False
        app.handled_gate = lambda *a, **k: handled_check.Hold('Jonas', ['a group chat'])
        return app

    def is_held(self):
        with self.on.store.connect() as db:
            return [bool(r[0]) for r in db.execute('SELECT held FROM preparation_runs ORDER BY rowid')]

    def test_a_held_save_is_its_last_step(self):
        app = self.held(self.notes_it)
        self.steps(app, lambda: self.is_held() == [True] and app.own_loop().runs[self.row(app, self.sid)['job_id']].over.is_set())
        for _ in range(3):
            app.preparation_step(app.preparation_gateway)
        self.assertEqual((len(self.questions()), self.is_held(), self.now(app)[0]), (1, [True], 'running'))

    def test_just_before_it_is_held(self):
        app = self.held(self.notes_it, self.notes_it)
        real, said = preparation_state.hold_save, []

        def hold(*args):
            if not said:
                said.append(1)
                self.says_now(FIRST)
            return real(*args)
        with mock.patch.object(preparation_state, 'hold_save', hold):
            self.to_the_end(app)
        self.assertEqual((self.heard(), self.runs(), self.steers(), self.is_held()), ([[], [FIRST]], ['ok'], ['read'], [False]))
        self.assertIn(steering.READ_FIRST, self.results()[0])

    def right_after(self, app, owner, name):
        """The message lands when the save is in and the engine hasn't heard so yet."""
        real, said = getattr(owner, name), []

        def saves(*args, **more):
            done = real(*args, **more)
            if not said:
                said.append(1)
                self.says_now(FIRST)
            return done
        with mock.patch.object(owner, name, saves):
            self.steps(app, lambda: len(self.runs()) == 2)
            self.to_the_end(app)
        self.assertEqual((self.heard()[0], self.heard()[-1]), ([], [FIRST]))
        self.assertEqual((run_record_unread(app, self.sid), self.now(app)[0], self.is_held()[-1]), ([], 'done', False))

    def test_right_after_it_is_held(self):
        app = self.held(self.notes_it, self.notes_it)
        self.right_after(app, app, 'hold_save')

    def test_right_after_it_is_saved(self):
        app = self.todo(self.notes_it, self.notes_it)
        self.right_after(app, app.store, 'prepare')


class InOpenClaw(Steered):
    flag = True

    def test_by_itself_a_message_begins_it_again(self):
        with mock.patch.object(type(self), 'flag', None):
            app = self.todo()
        app.config['own_loop'] = False
        done = lambda command, input, **_: subprocess.CompletedProcess(command, 0, json.dumps({'run_id': json.loads(input)['job_id'], 'status': 'admitted'}), '')  # noqa: E731
        with mock.patch.object(app_preparation.subprocess, 'run', done):
            app.preparation_step()
            job = self.row(app, self.sid)['job_id']
            self.says_now(FIRST)
        with app.store.connect() as db:
            now_, status = db.execute('SELECT job_id,status FROM preparations').fetchone()
        self.assertEqual((now_ != job, status, self.steers()), (True, 'queued', []))

    def test_its_turn_ends_and_the_session_goes_on_with_it(self):
        """OpenClaw can't be told while it works: no step of any kind is done any more, and the next run in that session has the words."""
        app = self.todo()
        app.config['own_loop'] = False
        starts, ends = [], {}

        def openclaw(command, input, **_):
            asked = json.loads(input)
            if asked['action'] == 'start':
                starts.append(asked)
            said = 'admitted' if asked['action'] == 'start' else ends.get(asked['job_id'], 'pending')
            return subprocess.CompletedProcess(command, 0, json.dumps({'run_id': asked['job_id'], 'status': said}), '')
        patched = mock.patch.object(app_preparation.subprocess, 'run', openclaw)
        patched.start()
        self.addCleanup(patched.stop)
        app.preparation_step()
        job = starts[0]['job_id']
        intent = lambda n: app.action('preparation_tool_intent', {'job_id': job, 'call_id': f'c{n}', 'tool': 'web_fetch', 'params': {}})  # noqa: E731
        self.assertTrue(intent(1).get('active'))
        self.says_now(FIRST)
        app.preparation_step()
        self.assertEqual((len(starts), self.runs(), self.steers()), (1, ['running'], ['waiting']))
        self.assertIn(steering.END_TURN, json.dumps(intent(2)))
        ends[job] = 'ok'
        app.preparation_step()
        app.preparation_step()
        self.assertEqual((len(starts), starts[1]['session_job_id'], starts[1]['message'].count(FIRST)), (2, starts[0]['session_job_id'], 1))
        self.assertEqual((run_record_unread(app, self.sid), self.now(app)[2:]), ([], (0, 0)))  # and no retry used


class Off(Steered):
    flag = False

    def test_off_it_is_today(self):
        app = self.todo(self.look(1), self.look(2, FIRST, SECOND), [says('Stopped.')], self.notes_it)
        self.to_the_end(app)
        self.assertEqual((len(self.runs()), self.steers()), (2, []))
        self.assertEqual(self.chat_keys() & {'steer', 'read_at'}, set())

    def chat_keys(self):
        with self.on.store.connect() as db:
            return {k for i in self.on.card_chat_service(db, self.sid)[0] for k in i}


def run_record_unread(app, sid):
    with app.store.connect() as db:
        return run_record.unread(db, sid)


del test_unread_words  # its own tests run there

if __name__ == '__main__':
    unittest.main()
