"""A review's "no to-do" lines say who acts next (finish_analysis no_todo, next): one that says the owner does is asked about
once, together with the others, and the next finish is taken as it is."""
import datetime as dt
import tempfile
import unittest
from pathlib import Path

from machine import main
from machine.prompts import review as prompts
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

    def finish(self, *lines):
        return self.store.finish_analysis(self.claim, 'Reviewed', SESSION, RUN, self.ids, no_todo=list(lines))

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
        self.assertEqual(self.finish(self.line(0, 'owner'), self.line(1, 'owner'), self.line(2, 'owner'))['status'], 'complete')  # never a loop

    def test_lines_that_stand(self):
        card = self.card(1)
        self.store.decide(card, 'snooze', '', 'later', 'dashboard', snoozed_until=(dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=4)).isoformat())
        self.assertEqual(self.finish(self.line(0, 'other'), self.line(1, 'owner'), self.line(2, card))['status'], 'complete')  # 1 is on a to-do; 2 names one, snoozed

    def test_a_line_without_next_is_taken_as_before(self):
        self.assertEqual(self.finish(self.line(0), self.line(1), 'odd', {'event_id': 'x', 'next': 'owner'})['status'], 'complete')

    def test_a_to_do_that_is_closed_or_made_up_covers_nothing(self):
        card = self.card(1)
        self.store.decide(card, 'complete', '', 'done', 'dashboard')
        with self.assertRaises(NotFinished) as asked:
            self.finish(self.line(0, card), self.line(2, 'the form to-do'))
        self.assertIn('Reason 0', str(asked.exception))
        self.assertIn('Reason 2', str(asked.exception))

    def test_another_run_never_uses_up_the_question(self):
        with self.assertRaises(ValueError):
            self.store.finish_analysis(self.claim, 'Reviewed', 'another', 'b', self.ids, no_todo=[self.line(0, 'owner')])
        with self.assertRaises(NotFinished):
            self.finish(self.line(0, 'owner'))

    def test_off_nothing_is_asked(self):
        for config in ({}, {'review_who_next': False}, {'review_who_next': 'yes'}):
            self.store.config = config
            self.assertIsNone(self.store.ask_no_todo(self.claim, SESSION, RUN, [self.line(0, 'owner')]))
        self.assertEqual(self.finish(self.line(0, 'owner'))['status'], 'complete')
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
