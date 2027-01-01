"""What became of work taken over (machine/routines/takeover_follow.py) and the one thing that ends it (takeover_fix.py): three of five not needed pauses it
and asks once, sixty days unused too, and a fix is an ordinary to-do that is checked again eight weeks later. All made up, no model."""
import datetime as dt
import json
import re
import tempfile
import unittest

import test_takeover_offer as base
import timeutil
from machine.owner_error import OwnerError
from machine.routines import core as routines, takeover_fix as fix, takeover_follow as follow, takeover_offer as offer
from machine.skills import core as skills
from machine.store import action_outcomes

NOW = base.NOW


class Base(base.Base):
    def setUp(self):
        super().setUp()
        self.addCleanup(timeutil.pin, None)
        self.todo = self.offered()
        self.routine = self.start(self.todo)['routine']

    def at(self, days):
        timeutil.pin(NOW + dt.timedelta(days=days))

    def draft(self, n, what=None):
        """A to-do one of its runs made, and what the owner did with it."""
        with self.store.connect() as db:
            source = db.execute('SELECT id FROM events WHERE deleted=0 LIMIT 1 OFFSET ?', (n,)).fetchone()[0]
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
            self.assertEqual(offer.todo_view(db, asked[0]['id']), {'id': self.kind, 'state': 'on', 'ask': True, 'board': False})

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
        self.assertEqual((self.routine_state(), self.state()), ('stopped', 'declined'))
        self.store.decide(todo, 'undo', '', 'undo-stop', 'dashboard')
        self.assertEqual((self.routine_state(), self.state(), self.asks()[0]['status']), ('paused', 'on', 'pending'))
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
            found = follow.report(db, timeutil.clock(), base.kinds.base.TZ)
        self.assertEqual(found[0]['uses'], {'sent': 1, 'changed': 1, 'not_needed': 3})
        self.assertEqual((found[0]['state'], found[0]['by_hand']), ('paused', 0))
        self.assertGreater(found[0]['before'], 5)
        self.assertRegex(follow.lines(found)[1], r'paused: 1 sent as prepared, 1 sent after changes, 3 not needed\. By hand: \d+ times in 8 weeks before, 0 since')

    def test_it_is_still_followed_when_what_was_learned_is_gone(self):
        with self.store.connect() as db:
            db.execute('UPDATE work_kinds SET procedure=NULL,label=NULL WHERE id=?', (self.kind,))
        self.assertEqual(len(self.paused()), 1)
        self.go_on('on')
        self.assertEqual(self.routine_state(), 'on')


class Found(unittest.TestCase):
    """takeover_fix.look: one names it, the other counts what it answers."""

    FOUND = {'how': 'answer', 'acted': [{'at': f'2026-11-{n + 10}', 'talk': [{'mine': False, 'subject': 'Invoice', 'text': f'What is your tax number? {n}'}],
                                         'did': {'text': 'It is BE 0123.'}} for n in range(8)]}

    def ask(self, first, second):
        self.asked = []

        def ask(prompt, parse):
            self.asked.append(prompt)
            return parse(json.dumps(first if '"fix"' in prompt else second))
        return ask

    def look(self, answered, found=None, **more):
        first = {'fix': True, 'title': 'Put your tax number on your invoices', 'step': 'I write the line for you to add.', **more}
        second = {'messages': [{'n': n, 'is': 'answered' if n <= answered else 'more'} for n in range(1, 9)]}
        return fix.look(found or self.FOUND, 'Giving the tax number', self.ask(first, second), 'English')

    def test_most_of_them_have_to_be_answered_whole(self):
        self.assertEqual(self.look(7), {'title': 'Put your tax number on your invoices', 'step': 'I write the line for you to add.', 'ends': 7, 'of': 8})
        self.assertNotIn('BE 0123', self.asked[1])  # the second doesn't see what was answered
        self.assertIsNone(self.look(5))
        self.assertIsNone(self.look(8, fix=False))
        self.assertEqual(len(self.asked), 1)

    def test_not_for_what_they_start_themselves_nor_a_few(self):
        self.assertIsNone(self.look(8, {**self.FOUND, 'how': 'chase'}))
        self.assertIsNone(self.look(8, {**self.FOUND, 'acted': self.FOUND['acted'][:4]}))


class Skill(base.Base):
    """How they do it, as a skill next to the routine (takeover_offer.skills)."""

    def setUp(self):
        super().setUp()
        self.addCleanup(timeutil.pin, None)
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        with self.store.connect() as db:
            skills.ensure(db)
        self.app.skills = skills.Skills(self.store.connect, self.folder.name)
        self.todo = self.offered()
        self.start(self.todo)
        self.app.takeover_skills()

    def skill(self):
        return self.one('SELECT id,name,description,body,status,origin,version,input_event_ids FROM skills')

    def test_a_yes_keeps_how_they_do_it_and_nothing_twice(self):
        made = self.skill()
        self.assertEqual((made['name'], made['status'], made['origin'], made['version']), ('Following up on a quote', 'on', 'learned', 1))
        for part in ('When:', 'Never send it yourself'):
            self.assertIn(part, made['body'])
        self.assertTrue(json.loads(made['input_event_ids']))
        self.app.takeover_skills()
        self.assertEqual(self.skill(), made)

    def test_it_goes_with_the_work_and_with_a_message_it_was_learned_from(self):
        with self.store.connect() as db:
            event = db.execute("SELECT ref FROM work_kind_items WHERE substr(ref,1,2)='l:'").fetchone()[0].split(':')[1]
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (event,))
        self.app.takeover_skills()
        self.assertIsNone(self.skill())

    def test_stopping_takes_it_away_and_one_they_changed_stays(self):
        made = self.skill()
        self.app.skills.save(made['id'], made['name'], made['description'], made['body'] + '\nAnd call them.')
        with self.store.connect() as db:
            db.execute("UPDATE work_kinds SET state='declined' WHERE id=?", (self.kind,))
        self.app.takeover_skills()
        self.assertEqual(self.skill()['origin'], 'mine')

    def test_one_they_deleted_is_not_made_again(self):
        self.app.skills.delete(self.skill()['id'])
        self.app.takeover_skills()
        self.assertIsNone(self.skill())

    def test_personal_work_makes_none(self):
        with self.store.connect() as db:
            db.execute("UPDATE work_kinds SET area='personal' WHERE id=?", (self.kind,))
        self.app.takeover_skills()
        self.assertIsNone(self.skill())


class Ends(base.Base):
    def setUp(self):
        super().setUp()
        self.addCleanup(timeutil.pin, None)
        found = {'title': 'Put your tax number on your quotes', 'step': 'I write the line for you to add.', 'ends': 7, 'of': 8}
        patch = base.mock.patch.object(fix, 'look', return_value=found)
        patch.start()
        self.addCleanup(patch.stop)

    def test_it_comes_first_as_an_ordinary_to_do_and_a_no_leaves_preparing(self):
        todo = self.app.takeover_next()
        card = self.one('SELECT title,body,dedupe_key,origin FROM suggestions WHERE id=?', todo)
        self.assertEqual((card['title'], card['dedupe_key'], self.state()), ('Put your tax number on your quotes', 'takeover-fix:' + self.kind, 'fix'))
        self.assertIn('This would have answered 7 of the last 8 beforehand.', card['body'])
        self.assertNotEqual(card['origin'], 'machine')
        with self.store.connect() as db:
            self.assertIsNone(offer.todo_view(db, todo))  # Do it is its own
        self.store.decide(todo, 'reject', '', 'no', 'dashboard')
        self.app.takeover_look_after(timeutil.clock())
        self.assertEqual(self.state(), 'tested')
        timeutil.pin(NOW + dt.timedelta(days=8))
        again = self.app.takeover_next()
        self.assertTrue(self.one('SELECT dedupe_key FROM suggestions WHERE id=?', again)['dedupe_key'].startswith('takeover:'))

    def test_done_it_is_looked_at_again_after_eight_weeks(self):
        todo = self.app.takeover_next()
        self.store.decide(todo, 'complete', '', 'done', 'dashboard')
        self.app.takeover_look_after(timeutil.clock())
        self.assertEqual(self.state(), 'fixed')
        self.assertIsNone(self.app.takeover_next())
        later = NOW + dt.timedelta(days=60)
        for comes_back, state in ((False, 'fixed'), (True, 'tested')):
            with self.store.connect() as db, base.mock.patch.object(fix, '_still', return_value=comes_back):
                fix.settle(db, later)
            self.assertEqual(self.state(), state)


if __name__ == '__main__':
    unittest.main()
