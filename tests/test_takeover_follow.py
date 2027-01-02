"""What became of work that is prepared each time (machine/routines/takeover_follow.py): three of five not needed pauses it and asks once, sixty days
unused too. All made up, no model."""
import unittest

import test_takeover_offer as base
import timeutil
from machine.owner_error import OwnerError
from machine.routines import core as routines, takeover_follow as follow, takeover_offer as offer
from machine.store import action_outcomes



class Base(base.Base):
    def setUp(self):
        super().setUp()
        self.kind = self.work(7, 14, 21)
        self.at()
        self.routine = self.answer(self.drafts(self.turn()['run']), True)['routine']

    def draft(self, n, what=None):
        """A to-do one of its runs made, and what the owner did with it."""
        source = self.sent(30, f'Plans {n}')
        with self.store.connect() as db:
            db.execute("INSERT INTO routine_runs(id,routine_id,period,version,state,started_at) VALUES(?,?,?,1,'ready',?)", (f'r{n}', self.routine, f'p{n}', timeutil.stamp()))
        made = self.store.suggest(f'routine-draft:r{n}', f'Write to P{n}', 'Hi', [source], separate=True)['id']
        if what == 'not_needed':
            self.store.decide(made, 'reject', '', f'd{n}', 'dashboard')
        elif what in ('sent_as_written', 'sent_after_edit'):
            with self.store.connect() as db:
                action_outcomes.write(db, f'delivery:{n}', 'action_job', f'j{n}', what, 'rule:test', 'proven', suggestion_id=made)
        elif what == 'by_hand':
            self.store.decide(made, 'complete', '', f'd{n}', 'dashboard')
        return made

    def look(self):
        self.app.takeover_look_after(timeutil.clock())

    def routine_state(self):
        return self.one('SELECT state FROM routines WHERE id=?', self.routine)['state']

    def asks(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute("SELECT id,title,body,status FROM suggestions WHERE dedupe_key LIKE 'takeover:ask:%' ORDER BY created_at")]

    def go_on(self, what, text=None):
        return self.app.takeover_go_on('takeover_follow', {'id': self.asks()[-1]['id'], 'what': what, 'text': text}, True)

    def paused(self):
        for n, what in enumerate(('sent_as_written', 'not_needed', 'not_needed', 'sent_after_edit', 'not_needed')):
            self.at(1 + n)
            self.draft(n, what)
        self.at(8)
        self.look()
        return self.asks()


class Followed(Base):
    def test_three_of_the_last_five_not_needed_pauses_it_and_asks_once(self):
        asked = self.paused()
        self.assertEqual((self.routine_state(), len(asked), asked[0]['status']), ('paused', 1, 'pending'))
        self.assertEqual(asked[0]['body'], 'You didn’t need 3 of the last 5, so I paused it.')
        self.at(9)
        self.look()
        self.assertEqual(len(self.asks()), 1)
        with self.store.connect() as db:
            self.assertEqual(offer.ask_view(db, asked[0]['id']), {'id': self.kind, 'state': 'on', 'paused': True})

    def test_two_noes_or_none_say_nothing(self):
        for n, what in enumerate(('not_needed', 'sent_as_written', 'by_hand', 'not_needed', None)):
            self.at(1 + n)
            self.draft(n, what)
        self.at(8)
        self.look()
        self.assertEqual((self.routine_state(), self.asks()), ('on', []))

    def test_unused_for_sixty_days_and_used_lately(self):
        self.at(50)
        self.draft(1, 'sent_as_written')
        self.at(61)
        self.look()
        self.assertEqual(self.routine_state(), 'on')
        self.at(112)
        self.look()
        self.assertEqual((self.routine_state(), self.asks()[0]['body']), ('paused', 'You didn’t use it for 60 days, so I paused it.'))

    def test_a_change_goes_first_and_it_goes_on(self):
        self.paused()
        self.go_on('change', 'Only for quotes above 2000 euros.')
        row = self.one('SELECT instructions,state FROM routines WHERE id=?', self.routine)
        self.assertEqual(row['state'], 'on')
        self.assertTrue(row['instructions'].startswith('What I asked: Only for quotes above 2000 euros.'))
        self.assertIn('Never send it yourself.', row['instructions'])
        self.assertEqual(self.asks()[0]['status'], 'completed')
        self.at(9)
        self.look()
        self.assertEqual(self.routine_state(), 'on')  # the noes before the change don't count any more

    def test_a_long_one_keeps_its_last_lines(self):
        long = follow._with('What I asked: ' + 'x ' * 250, 'Learned. ' * 190 + offer.leave())
        self.assertLessEqual(len(long), routines.INSTRUCTIONS_MAX)
        self.assertTrue(long.endswith(offer.leave()))

    def test_stop_is_for_good_and_its_undo_brings_the_question_back(self):
        todo = self.paused()[0]['id']
        self.go_on('stop')
        self.assertEqual((self.routine_state(), self.state(self.kind)), ('stopped', 'declined'))
        self.store.decide(todo, 'undo', '', 'undo-stop', 'dashboard')
        self.assertEqual((self.routine_state(), self.state(self.kind), self.asks()[0]['status']), ('paused', 'on', 'pending'))
        self.go_on('on')
        self.assertEqual(self.routine_state(), 'on')

    def test_only_the_owner_on_their_dashboard(self):
        todo = self.paused()[0]['id']
        for name in ('stop', 'on', 'change'):
            with self.assertRaises(OwnerError):
                self.app.takeover_go_on('takeover_follow', {'id': todo, 'what': name}, False)
        with self.assertRaises(OwnerError):
            self.go_on('change', '')

    def test_drains_says_what_became_of_it(self):
        self.paused()
        with self.store.connect() as db:
            found = follow.report(db, timeutil.clock(), base.kinds.base.TZ, ['sl', 'w'])
        self.assertEqual(found[0]['uses'], {'sent': 1, 'changed': 1, 'not_needed': 3, 'waiting': 1})  # waiting: the first piece
        self.assertEqual((found[0]['state'], found[0]['by_hand']), ('paused', 0))
        self.assertEqual(found[0]['before'], 3)
        self.assertRegex(follow.lines(found)[1], r'paused: 1 sent as prepared, 1 sent after changes, 3 not needed, 1 waiting\. By hand: \d+ times in 8 weeks before, 0 since')

    def test_it_is_still_followed_when_what_was_kept_on_it_is_gone(self):
        with self.store.connect() as db:
            db.execute('UPDATE work_kinds SET procedure=NULL,label=NULL WHERE id=?', (self.kind,))
        self.assertEqual(len(self.paused()), 1)
        self.go_on('on')
        self.assertEqual(self.routine_state(), 'on')


if __name__ == '__main__':
    unittest.main()
