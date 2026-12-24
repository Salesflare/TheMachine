"""The one question before a review with tools ends (machine/store/review_second_look.py): messages it left without an answer are
asked about once, together, and the next finish is taken as it is."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

from machine import feature_flags, main
from machine.prompts import review as prompts
from machine.store import review_saves, review_second_look, review_whys, runtime_items
from machine.store.review import NotFinished

SESSION, RUN = 'agent:main:assistant-review-signals-a', 'a'


class NoTodo(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.store = main.Store(Path(folder.name) / 'events.sqlite')
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': main.now(), 'title': f'Matter {n}',
                                             'body': 'Can you sign the form by Friday?', 'metadata': {'from': 'sam@example.com', 'thread_id': f't{n}'}, 'deleted': False} for n in range(3)])
        self.store.config = {'review_who_next': True}
        claim = self.store.begin_analysis(['work'], 120, SESSION, RUN)
        self.claim, self.ids = claim['analysis_id'], sorted(e['id'] for e in claim['events'])

    def finish(self, *lines, **more):
        return self.store.finish_analysis(self.claim, 'Reviewed', SESSION, RUN, **{'reviewed_ids': self.ids, 'no_todo': list(lines), **more})

    def asked(self, *lines, **more):
        with self.assertRaises(NotFinished) as asked:
            self.finish(*lines, **more)
        return str(asked.exception)

    def fine(self, *but):
        return [self.line(n, 'nobody') for n in range(3) if n not in but]

    def unread(self):
        with self.store.connect() as db:
            return [r[0] for r in db.execute('SELECT id FROM events WHERE analyzed_version<version ORDER BY id')]

    def whys(self):
        with self.store.connect() as db:
            return review_whys.read(db.execute('SELECT whys FROM analyses WHERE id=?', (self.claim,)).fetchone()[0])

    def mail(self, source, thread, **meta):
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': source, 'kind': 'gmail.message', 'occurred_at': main.now(), 'title': f'About {source}', 'body': 'It is here.',
                                             'metadata': {'from': 'sam@example.com', 'thread_id': thread, **meta}, 'deleted': False}])

    def next_batch(self):
        claim = self.store.begin_analysis(['work'], 120, SESSION, 'b')
        return claim['analysis_id'], sorted(e['id'] for e in claim['events'])

    def line(self, n, who=None):
        return {'event_id': self.ids[n], 'why': f'Reason {n}', **({'next': who} if who else {})}

    def card(self, n, key='k'):
        return self.store.suggest(key, 'Sign the form', 'Sam asks for it.', [self.ids[n]], 'digest', '08:30')['id']

    def test_the_owner_next_is_asked_about_once_all_together(self):
        with self.assertRaises(NotFinished) as asked:
            self.finish(self.line(0, 'owner'), self.line(1, 'Owner'), self.line(2, 'nobody'))
        self.assertIn('Reason 0', str(asked.exception))
        self.assertIn('Reason 1', str(asked.exception))
        self.assertNotIn('Reason 2', str(asked.exception))
        self.assertEqual(self.finish(self.line(0, 'owner'), self.line(1, 'owner'), self.line(2, 'nobody'))['status'], 'complete')  # said twice, it is meant

    def test_one_the_question_did_not_name_is_asked_about_too_and_then_never_again(self):
        # A question names a dozen at most; the request further down got "the owner acts next" and no to-do (2026-12-24)
        for n in range(14):
            self.mail(f'more-{n}', f'more-{n}')
        self.finish(*self.fine())
        claim, ids = self.next_batch()
        with self.assertRaises(NotFinished) as asked:
            self.end(claim, ids[:1], (ids[0], 'nobody'))
        self.assertNotIn(f'{ids[-1]} "', str(asked.exception))
        every = [(ids[0], 'nobody'), (ids[1], 'owner'), *((i, 'nobody') for i in ids[2:-1]), (ids[-1], 'owner')]
        with self.assertRaises(NotFinished) as asked:
            self.end(claim, ids, *every)
        self.assertIn(f'Reason {ids[-1]}', str(asked.exception))
        self.assertNotIn(f'Reason {ids[1]}"', str(asked.exception))  # named the first time: said now, it is meant
        self.assertEqual(self.end(claim, ids, *every)['status'], 'complete')

    def others(self):
        """Message 0 has a to-do; Ada asks the same thing in the same words. (that to-do, the review of Ada's: its claim, her message and one more)"""
        card = self.card(0)
        self.finish(*self.fine(0))
        for name in ('ada', 'ben'):
            self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': name, 'kind': 'gmail.message', 'occurred_at': main.now(), 'title': f'From {name}', 'body': 'Can you sign the form by Friday?',
                                                 'metadata': {'from': f'{name.title()} Reed <{name}@{name}reed.example>', 'thread_id': name}, 'deleted': False}])
        claim, (ada, ben) = self.next_batch()
        return card, claim, ada, ben

    def end(self, claim, ids, *lines):
        return self.store.finish_analysis(claim, 'Reviewed', SESSION, 'b', ids, no_todo=[{'event_id': i, 'why': f'Reason {i}', 'next': who} for i, who in lines])

    def test_a_to_do_about_someone_else_covers_nobody_elses_request(self):
        card, claim, ada, ben = self.others()
        with self.assertRaises(NotFinished) as asked:
            self.end(claim, [ada, ben], (ada, card), (ben, 'nobody'))
        self.assertIn(f'your line names to-do {card} "Sign the form"', str(asked.exception))
        self.assertIn('From ada', str(asked.exception))
        self.assertNotIn('From ben', str(asked.exception))
        self.assertEqual(self.end(claim, [ada, ben], (ada, 'nobody'), (ben, 'nobody'))['status'], 'complete')

    def test_it_is_asked_also_after_the_first_question_and_then_never_again(self):
        card, claim, ada, ben = self.others()
        with self.assertRaisesRegex(NotFinished, 'the owner acts next'):
            self.end(claim, [ada], (ada, 'owner'))
        with self.assertRaisesRegex(NotFinished, 'about someone else'):
            self.end(claim, [ada], (ada, card))
        self.assertEqual(self.end(claim, [ada], (ada, card))['status'], 'complete')
        self.assertEqual(self.unread(), [ben])  # left without a word both times: the next review gets it

    def test_what_was_said_before_both_questions_is_kept(self):
        card, claim, ada, ben = self.others()
        with self.assertRaises(NotFinished):
            self.end(claim, [ada, ben], (ada, 'owner'), (ben, 'other'))
        with self.assertRaises(NotFinished):
            self.end(claim, [ada], (ada, card))
        self.end(claim, [ada], (ada, 'nobody'))
        self.assertEqual(self.unread(), [])
        with self.store.connect() as db:
            self.assertEqual(set(review_whys.read(db.execute('SELECT whys FROM analyses WHERE id=?', (claim,)).fetchone()[0])), {ada, ben})

    def test_lines_that_stand(self):
        card = self.card(1)
        self.store.decide(card, 'snooze', '', 'later', 'dashboard', snoozed_until=(dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=4)).isoformat())
        self.assertEqual(self.finish(self.line(0, 'other'), self.line(1, 'owner'), self.line(2, card))['status'], 'complete')  # 1 is on a to-do; 2 names one, snoozed

    def test_a_line_without_next_is_taken_as_before(self):
        self.assertEqual(self.finish(self.line(0), self.line(1), self.line(2), 'odd', {'event_id': 'x', 'next': 'owner'})['status'], 'complete')

    def test_a_to_do_that_is_closed_or_made_up_covers_nothing(self):
        card = self.card(1)
        self.store.decide(card, 'complete', '', 'done', 'dashboard')
        with self.assertRaises(NotFinished) as asked:
            self.finish(self.line(0, card), self.line(2, 'the form to-do'))
        self.assertIn('Reason 0', str(asked.exception))
        self.assertIn('Reason 2', str(asked.exception))

    def test_a_message_left_out_is_asked_about_and_then_comes_back(self):
        self.card(0)
        said = self.asked(self.line(1, 'nobody'), reviewed_ids=self.ids[1:2])
        self.assertIn('left out of reviewed_ids', said)
        self.assertIn(f'{self.ids[0]} "Matter 0"', said)  # also the one with a to-do: seven such messages came back once more (2026-12-23)
        self.assertIn(f'{self.ids[2]} "Matter 2"', said)
        self.assertNotIn(f'{self.ids[1]} "Matter 1"', said)
        self.finish(self.line(1, 'nobody'), reviewed_ids=self.ids[:2])
        self.assertEqual(self.unread(), self.ids[2:])  # still left out: a later review has it

    def test_what_was_judged_before_the_question_stays_judged(self):
        self.asked(self.line(0, 'nobody'), self.line(1, 'nobody'), reviewed_ids=self.ids[:2])
        self.finish(self.line(2, 'nobody'), reviewed_ids=self.ids[2:])  # only what it was asked about, as in 2 of 96 reviews (2026-12-23)
        self.assertEqual(self.unread(), [])
        self.assertEqual(self.whys(), {i: {'no_todo': f'Reason {n}'} for n, i in enumerate(self.ids)})

    def test_the_last_word_on_a_message_counts(self):
        self.asked(self.line(0, 'nobody'), self.line(1, 'nobody'), replies=[{'event_id': self.ids[1], 'why': 'A thanks'}])
        self.card(0)
        self.finish({'event_id': self.ids[1], 'why': 'Settled'}, self.line(2))
        self.assertEqual(self.whys(), {self.ids[1]: {'no_todo': 'Settled', 'no_reply': 'A thanks'}, self.ids[2]: {'no_todo': 'Reason 2'}})

    def test_a_line_of_its_own_is_a_judgment(self):
        self.assertEqual(self.finish(*self.fine(), reviewed_ids=self.ids[:2])['status'], 'complete')
        self.assertEqual(self.unread(), [])

    def test_what_it_was_asked_about_and_left_again_comes_back(self):
        self.asked(self.line(0, 'nobody'), self.line(1, 'owner'), reviewed_ids=self.ids[:2])
        self.finish(reviewed_ids=[])
        self.assertEqual(self.unread(), self.ids[1:])
        claim, batch = self.next_batch()
        self.assertEqual(batch, self.ids[1:])  # the next review really gets them, and can finish them
        self.store.finish_analysis(claim, 'Reviewed', SESSION, 'b', reviewed_ids=batch, no_todo=[self.line(1, 'nobody'), self.line(2, 'nobody')])
        self.assertEqual(self.unread(), [])

    def test_every_message_named_leaves_nothing_unread(self):
        self.asked(reviewed_ids=[])
        self.finish(*self.fine())
        self.assertEqual(self.unread(), [])

    def test_a_message_with_no_word_about_it_is_asked_about(self):
        said = self.asked(self.line(0, 'nobody'), self.line(1, 'other'), reviewed_ids=None)
        self.assertIn('nothing saved and no line about it', said)
        self.assertIn('Matter 2', said)
        self.assertNotIn('Matter 0', said)
        self.assertIn('Nothing to do is as good an answer', said)
        self.assertEqual(self.finish(self.line(0, 'nobody'))['status'], 'complete')

    def test_their_promise_is_no_answer_when_the_owner_acts_first(self):
        # "Send me your IBAN, then I'll pay it back" got their promise and no to-do (2026-12-24)
        self.ours(RUN)
        self.store.promise({'direction': 'theirs', 'event_id': self.ids[0], 'who': 'Sam Lee', 'what': 'pay back the deposit'})
        with self.assertRaisesRegex(NotFinished, "Reason 0.*next: owner; only the other person's promise is saved"):
            self.finish(self.line(0, 'owner'), *self.fine(0))
        self.assertEqual(self.finish(self.line(0, 'owner'), *self.fine(0))['status'], 'complete')

    def test_their_promise_stands_when_they_act_next(self):
        self.store.promise({'direction': 'theirs', 'event_id': self.ids[0], 'who': 'Sam Lee', 'what': 'pay back the deposit'})
        self.assertEqual(self.finish(self.line(0, 'other'), *self.fine(0))['status'], 'complete')

    def test_a_promise_is_an_answer(self):
        self.store.promise({'direction': 'theirs', 'event_id': self.ids[2], 'who': 'Sam', 'what': 'send the form'})
        self.assertEqual(self.finish(*self.fine(2))['status'], 'complete')

    def test_what_machines_send_needs_no_word(self):
        self.asked(*self.fine(2))
        self.finish(*self.fine())
        self.mail('news', 'n1', list_unsubscribe=True)
        claim, ids = self.next_batch()
        self.assertEqual(self.store.finish_analysis(claim, 'Reviewed', SESSION, 'b', ids, no_todo=[])['status'], 'complete')

    def test_a_failed_save_is_asked_about_and_another_answer_settles_it(self):
        with self.store.connect() as db:
            review_saves.failed(db, [self.ids[2]], 'card_id must be an existing card')
        self.assertIn('saving a to-do for it failed', self.asked(*self.fine(2)))
        self.assertNotIn('not_saved', self.finish(*self.fine()))
        self.assertEqual(self.unread(), [])

    def test_a_failed_save_with_no_answer_comes_back(self):
        with self.store.connect() as db:
            review_saves.failed(db, [self.ids[2]], 'card_id must be an existing card')
        self.asked(*self.fine(2))
        self.assertEqual(self.finish(*self.fine(2))['not_saved'], [self.ids[2]])
        self.assertEqual(self.unread(), [self.ids[2]])

    def later(self, *lines, labels=('INBOX',), card=None):
        """A newer message in the thread of an open to-do, and the finish of the review that gets it."""
        card = card or self.card(0)
        self.finish(*self.fine(0))
        self.mail('m9', 't0', labels=list(labels))
        claim, ids = self.next_batch()
        return self.store.finish_analysis(claim, 'Reviewed', SESSION, 'b', ids, no_todo=[{'event_id': ids[0], 'why': 'It arrived', 'next': n or card} for n in lines])

    def test_an_open_to_do_of_the_same_mail_thread_is_asked_about(self):
        with self.assertRaises(NotFinished) as asked:
            self.later('nobody')
        self.assertIn('Sign the form', str(asked.exception))
        self.assertIn('looks_handled when it is over', str(asked.exception))

    def ours(self, run):
        """This review runs in our own engine, not in OpenClaw."""
        with self.store.connect() as db:
            runtime_items.open_run(db, run, run, 'review', 'azure', 'gpt-6-luna', main.now(), True, None)

    def covered(self, body):
        """A to-do of message 0, and a review that puts a newer message with this body down to it. (that to-do, its claim, the message)"""
        card = self.store.suggest('gutter', 'Tell Bo whether to replace the gutter', 'The quote is 1.480 euro, in zinc.', [self.ids[0]], 'digest', '08:30')['id']
        self.finish(*self.fine(0))
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'newer', 'kind': 'gmail.message', 'occurred_at': main.now(), 'title': 'Gutter', 'body': body,
                                             'metadata': {'from': 'sam@example.com', 'thread_id': 'other'}, 'deleted': False}])
        claim, (newer,) = self.next_batch()
        self.ours('b')
        return card, claim, newer

    def test_a_to_do_that_lacks_what_the_message_says_is_asked_about_once(self):
        card, claim, newer = self.covered('From 1 December it is 1.610 euro instead of 1.480. Say yes in time.\n\nOn Tuesday Sam wrote:\n> 777 euro')
        with self.assertRaises(NotFinished) as asked:
            self.end(claim, [newer], (newer, card))
        self.assertIn(f'to-do {card} "Tell Bo whether to replace the gutter" lacks 1/12, 1610\n', str(asked.exception))  # not the quoted 777
        self.assertEqual(self.end(claim, [newer], (newer, card))['status'], 'complete')  # it says it covers it: taken

    def test_openclaw_is_asked_neither(self):
        card, claim, newer = self.covered('It is 1.610 euro now.')
        with self.store.connect() as db:
            runtime_items.forget_run(db, 'b')
        self.assertEqual(self.end(claim, [newer], (newer, card))['status'], 'complete')
        self.store.promise({'direction': 'theirs', 'event_id': newer, 'who': 'Sam Lee', 'what': 'replace the gutter'})
        with self.store.connect() as db:
            lines = [{'event_id': newer, 'why': 'Quote', 'next': 'owner'}]
            self.assertEqual((review_second_look.owner_next(db, {newer}, lines), list(review_second_look.owner_next(db, {newer}, lines, ours=True))), ({}, [newer]))

    def test_a_reminder_with_nothing_new_is_not(self):
        card, claim, newer = self.covered('Did you decide on the € 1,480 yet?')
        self.assertEqual(self.end(claim, [newer], (newer, card))['status'], 'complete')

    def test_a_to_do_updated_with_the_message_is_not(self):
        card, claim, newer = self.covered('It is 1.610 euro now.')
        self.assertEqual(self.store.suggest('gutter:price', 'Tell Bo whether to replace the gutter', 'It is 1.610 euro now.', [newer], 'digest', '08:30', card_id=card, match=True)['id'], card)
        self.assertEqual(self.end(claim, [newer], (newer, card))['status'], 'complete')

    def test_the_to_do_that_already_says_it(self):
        self.assertEqual(self.later(None)['status'], 'complete')

    def test_not_once_the_owner_wrote(self):
        with self.assertRaises(NotFinished):
            self.later(None, labels=('SENT',))

    def test_a_to_do_that_is_done_asks_nothing(self):
        card = self.card(0)
        self.store.decide(card, 'complete', '', 'done', 'dashboard')
        self.assertEqual(self.later('nobody', card=card)['status'], 'complete')

    def reminded(self):
        """An open to-do, and a review that marks it done on Sam's plain reminder. (the to-do, the review, the reminder)"""
        card = self.card(0)
        self.finish(*self.fine(0))
        self.mail('again', 't0')
        claim, (event,) = self.next_batch()
        self.store.looks_handled(card, 'Sam asked for it again', [event])
        return card, claim, event

    def mark(self, card):
        with self.store.connect() as db:
            return db.execute('SELECT handled_hint FROM suggestions WHERE id=?', (card,)).fetchone()[0]

    def test_a_to_do_marked_done_on_a_message_it_covers_is_asked_about_and_opens_again(self):
        # A plain reminder closed the to-do it was about; its own line said that to-do covers it
        for who in (None, 'owner'):
            with self.subTest(next=who or 'the to-do'):
                self.setUp()
                card, claim, event = self.reminded()
                with self.assertRaises(NotFinished) as asked:
                    self.end(claim, [event], (event, who or card))
                self.assertIn(f'to-do {card} "Sign the form"', str(asked.exception))
                self.assertIn('you marked a to-do as done', str(asked.exception))
                self.assertTrue(self.mark(card))  # nothing changes before it answered
                self.assertEqual(self.end(claim, [event], (event, who or card))['status'], 'complete')
                self.assertIsNone(self.mark(card))

    def test_one_that_is_over_stays_marked(self):
        card, claim, event = self.reminded()
        with self.assertRaises(NotFinished):
            self.end(claim, [event], (event, card))
        self.assertEqual(self.end(claim, [event], (event, 'nobody'))['status'], 'complete')
        self.assertTrue(self.mark(card))

    def test_no_word_the_second_time_leaves_the_mark(self):
        card, claim, event = self.reminded()
        with self.assertRaises(NotFinished):
            self.end(claim, [event], (event, card))
        self.assertEqual(self.end(claim, [event])['status'], 'complete')
        self.assertTrue(self.mark(card))

    def test_a_finish_that_says_it_is_over_is_not_asked(self):
        card, claim, event = self.reminded()
        self.assertEqual(self.end(claim, [event], (event, 'nobody'))['status'], 'complete')
        self.assertTrue(self.mark(card))

    def test_a_message_put_on_the_to_do_and_then_taken_as_done_is_asked_about(self):
        card = self.card(0)
        self.finish(*self.fine(0))
        self.mail('again', 't0')
        claim, (event,) = self.next_batch()
        self.store.suggest('k', 'Sign the form today', 'Sam asks again.', [event], 'digest', '08:30', card_id=card, match=True)
        self.store.looks_handled(card, 'Sam asked for it again', [event])
        with self.assertRaisesRegex(NotFinished, 'you also put the message on it'):
            self.end(claim, [event])
        self.assertEqual(self.end(claim, [event], (event, card))['status'], 'complete')
        self.assertIsNone(self.mark(card))

    def test_a_mark_of_an_earlier_review_is_left_alone(self):
        card, claim, event = self.reminded()
        self.end(claim, [event], (event, 'nobody'))
        self.mail('third', 't0')
        claim, (event,) = self.next_batch()
        try:
            self.end(claim, [event], (event, card))
        except NotFinished as asked:
            self.assertNotIn('you marked a to-do', str(asked))
            self.end(claim, [event], (event, card))
        self.assertTrue(self.mark(card))

    def test_a_batched_run_is_never_asked(self):
        self.assertEqual(self.finish(self.line(0, 'owner'), reviewed_ids=[], released_ids=[])['status'], 'complete')

    def test_why_it_asked_is_kept(self):
        self.asked(self.line(0, 'owner'), self.line(1, 'nobody'))
        with self.store.connect() as db:
            items = {i['id']: i['asked_next'] for i in json.loads(db.execute('SELECT items FROM analyses WHERE id=?', (self.claim,)).fetchone()[0])}
        self.assertEqual(items, {self.ids[0]: 'owner_next', self.ids[1]: True, self.ids[2]: 'no_answer'})

    def test_another_run_never_uses_up_the_question(self):
        with self.assertRaises(ValueError):
            self.store.finish_analysis(self.claim, 'Reviewed', 'another', 'b', self.ids, no_todo=[self.line(0, 'owner')])
        with self.assertRaises(NotFinished):
            self.finish(self.line(0, 'owner'))

    def test_the_thread_is_read_by_its_own_index(self):
        # By account or time it read years of mail for every conversation of the review, with the database held for over a minute
        plans = []
        with self.store.connect() as db:
            class Asked:
                def execute(self, sql, args=()):
                    plans.append([r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql, args)])
                    return db.execute(sql, args)
            card = self.card(0)
            row = db.execute('SELECT id,account_id,kind,title,?1 occurred_at,metadata FROM events WHERE id=?2', ('2999-01-01', self.ids[0])).fetchone()
            self.assertEqual(review_second_look._untouched(Asked(), row), (card, 'Sign the form'))
        self.assertIn('events_thread_id', plans[0][0])

    def test_off_nothing_is_asked(self):
        self.assertTrue(feature_flags.on({}, 'review_who_next'))  # on for everyone since 2026-12-24, false turns it off
        for config in ({'review_who_next': 'yes'}, {'review_who_next': False}):
            self.store.config = config
            with self.store.connect() as db:
                kept = db.execute('SELECT items FROM analyses WHERE id=?', (self.claim,)).fetchone()[0]
            self.assertNotIn('asked_next', kept)
        self.assertEqual(self.finish(self.line(0, 'owner'), reviewed_ids=self.ids[:1])['status'], 'complete')
        self.assertEqual(self.unread(), self.ids[1:])  # as before: left out is put off
        for said in (prompts.instructions(), prompts.review_prompt('r', ['work'])):
            self.assertIn('([{"event_id", "why"}])', said)
            self.assertNotIn('who acts next on it', said)
            self.assertNotIn('decide for each email thread or chat', said)

    def test_a_run_is_stamped_with_the_wording_it_got(self):
        from machine.runs import run_stamp
        for who_next in (False, True):
            self.assertEqual(run_stamp.fixed_parts('review', prompts.review_prompt('r', ['work'], who_next=who_next))[0], ('review.instructions', prompts.instructions(who_next)))

    def test_the_prompt_asks_it(self):
        said = prompts.instructions(who_next=True)
        self.assertIn('([{"event_id", "why", "next"}])', said)
        self.assertIn('decide for each email thread or chat', said)
        self.assertNotIn('NEXT_', said)


if __name__ == '__main__':
    unittest.main()
