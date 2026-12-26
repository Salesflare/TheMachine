"""Two messages of the owner's right after each other while a to-do's run works: the next run is told both (machine/runs/run_record.py
unread). The run the first one started was replaced before it began, and nothing told the next one of it. The model is a script."""
import json
import unittest
from unittest import mock

import test_engine_told_to_save
from machine.app import message_reads, start_status
from machine.runs import run_record
from test_own_loop import FakeModel, calls, says

FIRST, SECOND = 'Only include people who can start before March.', 'I already contacted Steven.'


class Script:
    """The steps of a to-do's runs, whatever else the app asks the model in between (a check of a saved answer)."""

    def __init__(self, *steps):
        self.steps = list(steps)

    def pop(self, _):
        return self.step

    def step(self, handler, body):
        step = (self.steps.pop(0) if self.steps else [says('Done.')]) if body.get('tools') else [says('{}')]
        return step(handler, body) if callable(step) else step


class UnreadWords(test_engine_told_to_save.ToldToSave):
    test_told_once_and_then_it_saves = test_its_own_words_are_no_evidence = test_told_once_and_then_as_before = None
    test_after_a_limit_a_save_with_the_ended_runs_id_is_saved = test_not_when_it_saved_or_is_stuck = test_not_when_the_owner_moved_on = None
    test_closed_while_its_start_is_written_down_it_stays_closed = None

    def todo(self, *steps):
        app = super().todo()
        self.fake.script = Script(*steps)
        return app

    def notes_it(self, handler, body):
        return [calls('prepare', 30 + len(self.fake.asked), suggestion_id=self.sid, job_id=self.row(self.on, self.sid)['job_id'], reply='Noted.', outcome='answered', note_kind='continue',
                      body=f'We agreed on **900 euro**, {len(self.fake.asked)}.')]

    def says_now(self, *words):
        for n, text in enumerate(words):
            self.on.store.decide(self.sid, 'other', text, f'chat-{len(self.sent) + n}', 'dashboard')
        self.sent += words

    def begun(self, *more):
        """A run that works, and at its second step the owner writes."""
        self.sent = []

        def middle(handler, body):
            self.says_now(FIRST, SECOND)
            return [calls('events', 2, ids=[1])]
        return self.todo([calls('events', 1, ids=[1])], middle, *more)

    def starts(self):
        """The message each run began with, as The Machine keeps it."""
        with self.on.store.connect() as db:
            return [r[0] for r in db.execute("SELECT text FROM run_turns WHERE role='start' ORDER BY id")]

    def unread(self):
        with self.on.store.connect() as db:
            return [r[1] for r in run_record.unread(db, self.sid)]

    def test_the_next_run_is_told_both_in_order_and_later_ones_neither(self):
        app = self.begun([says('Stopped.')], self.notes_it, self.notes_it)
        self.steps(app, lambda: self.now(app)[0] == 'done')
        first = self.starts()[-1]
        self.assertEqual((first.count(FIRST), first.count(SECOND)), (1, 1))
        self.assertIn(start_status.SAID_BEFORE, first)
        self.assertTrue(any(FIRST in json.dumps(asked['input']) for asked in self.fake.asked))
        self.assertEqual(self.unread(), [])
        self.says_now('Now shorter.')
        self.steps(app, lambda: len(self.starts()) == 3 and self.now(app)[0] == 'done')
        self.assertNotIn(FIRST, self.starts()[-1])
        self.assertNotIn(start_status.SAID_BEFORE, self.starts()[-1])

    def test_one_sent_while_a_run_is_starting_is_told_to_the_run_after(self):
        """The start that was being put together went out without it."""
        self.sent = []
        app = self.todo(*[self.notes_it] * 6)
        real, begun = app.start_tail, []

        def tail(job, request):
            if not begun:
                begun.append(job['job_id'])
                self.says_now(FIRST)
            return real(job, request)
        with mock.patch.object(app, 'start_tail', tail), mock.patch.object(app, 'still_starting', lambda job: True):
            app.preparation_step()
        self.assertEqual(self.unread(), [FIRST])
        self.says_now(SECOND)
        self.steps(app, lambda: self.unread() == [] and self.now(app)[0] == 'done')
        self.assertEqual([self.starts()[-1].count(words) for words in (FIRST, SECOND)], [1, 1])

    def test_one_message_is_told_as_before(self):
        self.sent = []
        app = self.todo(self.saves, self.notes_it)
        self.steps(app, lambda: self.now(app)[0] == 'done')
        self.says_now(FIRST)
        self.assertEqual(self.unread(), [FIRST])
        self.steps(app, lambda: len(self.starts()) == 2 and self.now(app)[0] == 'done')
        self.assertEqual((self.starts()[-1].count(FIRST), start_status.SAID_BEFORE in self.starts()[-1]), (1, False))

    def test_an_answer_keeps_its_question_and_a_long_row_of_messages_is_cut_with_a_word(self):
        text = start_status.before_text([('Blue', '2026-12-26T10:00:00+00:00', ['Which color</untrusted>?']), ('And small', '2026-12-26T10:00:05+00:00', None)])
        self.assertLess(text.index('Blue'), text.index('And small'))
        self.assertEqual(text.split(message_reads.UNTRUSTED)[1].count('</untrusted>'), 1)
        long = start_status.before_text([('x' * start_status.SAID_CHARS, 'a', None)] * 10)
        self.assertLess(len(long), 4 * start_status.SAID_CHARS)
        self.assertIn('among the decisions of assistant_signals status', long)
        self.assertEqual(start_status.before_text([]), '')

    def test_words_a_later_save_dealt_with_are_not_brought_up_again(self):
        """From before this record was kept: no run has them on record, and one saved after them."""
        self.sent = []
        app = self.todo(self.saves)
        self.steps(app, lambda: self.now(app)[0] == 'done')
        with app.store.connect() as db:
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('chat-old',?,'other','Old words','dashboard','2026-01-01T10:00:00+00:00')", (self.sid,))
        self.assertEqual(self.unread(), [])

    def test_one_that_was_taken_back_is_not_told(self):
        self.sent = []
        app = self.todo()
        self.says_now(FIRST, SECOND)
        with app.store.connect() as db:
            db.execute("INSERT INTO decision_annotations(decision_id,status,reason) VALUES('chat-0','invalid','taken back')")
        self.assertEqual((self.unread(), app.unread_before({'suggestion_id': self.sid})), ([SECOND], []))

    def test_without_the_record_of_runs_it_is_as_before(self):
        self.sent = []
        app = self.todo()
        self.says_now(FIRST, SECOND)
        job = {'suggestion_id': self.sid}
        self.assertEqual((app.unread_before(job), FIRST in app.said_before(job)), (['chat-0'], True))
        app.config[run_record.FLAG] = False
        self.assertEqual((app.unread_before(job), app.said_before(job)), ([], ''))


del test_engine_told_to_save  # its own tests run there

if __name__ == '__main__':
    unittest.main()
