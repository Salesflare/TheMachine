"""The one question before a review with tools ends (machine/store/review_second_look.py): messages it left without an answer are
asked about once, together; the next finish is taken as it is, but for new lines that say the owner is next."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

from machine import main
from machine.prompts import review as prompts
from machine.store import review_saves, review_whys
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
        again = self.asked(self.line(0, 'owner'), self.line(1, 'owner'), self.line(2, 'owner'))  # only the line that is new
        self.assertIn('Reason 2', again)
        self.assertNotIn('Reason 0', again)
        self.assertEqual(self.finish(self.line(0, 'owner'), self.line(1, 'owner'), self.line(2, 'owner'))['status'], 'complete')  # never a loop

    def test_an_answer_that_says_the_owner_is_next_is_asked_about_once_more(self):
        self.asked(self.line(0, 'nobody'))  # 1 and 2 have no line
        again = self.asked(self.line(1, 'owner'), self.line(2, 'other'), reviewed_ids=self.ids[1:])
        self.assertIn(f'{self.ids[1]} "Reason 1"', again)
        self.assertNotIn('Reason 2', again)
        self.card(1)
        self.finish(reviewed_ids=self.ids[1:2])  # what it said before both questions stands
        self.assertEqual(self.unread(), [])
        self.assertEqual(self.whys(), {self.ids[0]: {'no_todo': 'Reason 0'}, self.ids[2]: {'no_todo': 'Reason 2'}})

    def test_lines_given_with_a_page_need_no_repeat(self):
        self.store.page_lines(self.claim, [self.line(0, 'nobody'), self.line(1, 'owner'), {'event_id': 999, 'why': 'not of this batch'}])
        said = self.asked(self.line(2, 'nobody'), reviewed_ids=None)
        self.assertNotIn('Matter 0', said)
        self.assertIn('Matter 1', said)  # it said the owner acts next: no answer yet
        self.card(1)
        self.finish(reviewed_ids=self.ids[1:2])
        self.assertEqual(self.unread(), [])
        self.assertEqual(self.whys(), {self.ids[0]: {'no_todo': 'Reason 0'}, self.ids[2]: {'no_todo': 'Reason 2'}})

    def test_a_later_word_or_a_to_do_replaces_a_pages_line(self):
        self.store.page_lines(self.claim, self.fine())
        self.card(0)
        self.finish({'event_id': self.ids[1], 'why': 'Settled since', 'next': 'nobody'})
        self.assertEqual(self.whys(), {self.ids[1]: {'no_todo': 'Settled since'}, self.ids[2]: {'no_todo': 'Reason 2'}})

    def test_one_it_leaves_after_the_last_question_comes_back(self):
        self.asked(self.line(0, 'nobody'), self.line(2, 'nobody'))
        self.asked(self.line(1, 'owner'))
        self.finish(reviewed_ids=[])
        self.assertEqual(self.unread(), self.ids[1:2])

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

    def test_the_to_do_that_already_says_it(self):
        self.assertEqual(self.later(None)['status'], 'complete')

    def test_not_once_the_owner_wrote(self):
        with self.assertRaises(NotFinished):
            self.later(None, labels=('SENT',))

    def test_a_to_do_that_is_done_asks_nothing(self):
        card = self.card(0)
        self.store.decide(card, 'complete', '', 'done', 'dashboard')
        self.assertEqual(self.later('nobody', card=card)['status'], 'complete')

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

    def test_off_nothing_is_asked(self):
        for config in ({}, {'review_who_next': False}, {'review_who_next': 'yes'}):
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
        import run_stamp
        for who_next in (False, True):
            self.assertEqual(run_stamp.fixed_parts('review', prompts.review_prompt('r', ['work'], who_next=who_next))[0], ('review.instructions', prompts.instructions(who_next)))

    def test_the_prompt_asks_it(self):
        said = prompts.instructions(who_next=True)
        self.assertIn('([{"event_id", "why", "next"}])', said)
        self.assertIn('decide for each email thread or chat', said)
        self.assertNotIn('NEXT_', said)


if __name__ == '__main__':
    unittest.main()
