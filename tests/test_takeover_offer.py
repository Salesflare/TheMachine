"""Work offered to take over (machine/routines/takeover_offer.py, machine/app/takeover.py): only what passed its test gets a to-do, no agent and no
conversation touches it, a no is for good, and a yes makes one routine that prepares and never sends. All made up, no model."""
import datetime as dt
import json
import unittest
from unittest import mock

import test_takeover as kinds
import test_takeover_replay as base
import machine.main as machine_main
import timeutil
from machine import apart, todo_kinds
from machine.app import takeover as takeover_app
from machine.owner_error import OwnerError
from machine.routines import asked, core as routines, finding_gate, takeover, takeover_offer as offer, triggers
from machine.store import findings

NOW = kinds.base.NOW
ACCOUNTS = [{**a, 'boundary': 'work:Hill Carpentry' if a['scope'] == 'work' else 'personal'} for a in kinds.ACCOUNTS]


def app(store, model):
    made = object.__new__(machine_main.App)
    made.store, made.fleet, made.takeover_model, made.takeover_main = store, None, model, model
    made.config = {**kinds.CONFIG, 'accounts': ACCOUNTS, 'findings': True, 'owner_name': 'Sam Hill'}
    made.background_pause = lambda job=None: None
    made.routines_owner_ids = lambda: set()
    return made


class Base(base.Base):
    def setUp(self):
        super().setUp()
        self.store.accounts = ACCOUNTS
        timeutil.pin(NOW)
        for target, name, value in ((apart, 'readable', lambda store: None), (findings, 'left', lambda *_: 1.0), (findings, 'spend', lambda *_, **__: 0.0)):
            patch = mock.patch.object(target, name, value)
            patch.start()
            self.addCleanup(patch.stop)
        with self.store.connect() as db:
            routines.ensure(db)
            db.execute("UPDATE work_kinds SET state='declined' WHERE id<>?", (self.kind,))  # sending the quotes itself: another kind of work
        self.app = self.with_model()

    def with_model(self, wrong=''):
        def model(prompt, used=None):
            return said(prompt, lambda reply: reply)
        said = base.Model(wrong)
        self.model = said
        return app(self.store, model)

    def one(self, sql, *args):
        with self.store.connect() as db:
            row = db.execute(sql, args).fetchone()
            return dict(row) if row else None

    def kept(self):
        return json.loads(self.one('SELECT procedure FROM work_kinds WHERE id=?', self.kind)['procedure'])

    def state(self):
        return self.one('SELECT state FROM work_kinds WHERE id=?', self.kind)['state']

    def offered(self):
        todo = self.app.takeover_next()
        self.assertTrue(todo)
        return todo

    def view(self, todo):
        with self.store.connect() as db:
            return offer.todo_view(db, todo)

    def start(self, todo, **more):
        return self.app.takeover_answer('takeover_start', {'id': todo, 'version': self.view(todo)['version'], **more}, True)


class Offered(Base):
    def test_a_test_that_went_well_becomes_one_to_do_that_says_what_came_out(self):
        todo = self.offered()
        card = self.one('SELECT title,body,status,origin,event_ids FROM suggestions WHERE id=?', todo)
        self.assertEqual((card['title'], card['status'], card['origin']), ('Prepare your follow-ups on quotes?', 'pending', 'machine'))
        self.assertIn('I tried 7 earlier ones: all were like yours.', card['body'])
        self.assertIn('times in 8 weeks.', card['body'])
        self.assertIn('You approve each one before it goes.', card['body'])
        self.assertEqual(self.state(), 'offered')
        self.assertIsNone(self.app.takeover_next())
        self.assertEqual(self.one("SELECT count(*) n FROM suggestions WHERE dedupe_key LIKE 'takeover:%'")['n'], 1)
        signal = json.loads(card['event_ids'])
        self.assertEqual([self.one('SELECT kind FROM events WHERE id=?', i)['kind'] for i in signal], ['takeover.offer'])  # no talk of theirs reads onto it

    def test_a_test_that_went_badly_says_nothing_and_rests(self):
        self.app = self.with_model('writes')
        self.assertIsNone(self.app.takeover_next())
        self.assertEqual((self.state(), self.one("SELECT count(*) n FROM suggestions WHERE dedupe_key LIKE 'takeover:%'")['n']), ('rests', 0))
        with self.store.connect() as db:
            self.assertIsNone(offer.candidate(db, (NOW + dt.timedelta(days=20)).isoformat()))

    def test_what_came_out_otherwise_is_told_in_a_few_words(self):
        line = lambda *what, asked='': offer.result_line({'asked': asked, 'result': {'of': 8, 'same': 8 - len(what), 'monthly': False},  # noqa: E731
                                                          'examples': [{'verdict': {'same': False, 'what': w}} for w in what]})
        self.assertEqual(line('would_write'), 'I tried 8 earlier ones: 7 were like yours, once you waited.')
        self.assertEqual(line('words', 'words'), 'I tried 8 earlier ones: 6 were like yours, twice with other words.')
        self.assertEqual(line('day', 'would_wait'), 'I tried 8 earlier ones: 6 were like yours, 2 were different.')
        self.assertEqual(line('would_wait', asked='Shorter'), 'With your change, 7 of 8 earlier ones were like yours, once I waited.')

    def test_a_small_change_is_said_as_one(self):
        kept = {'result': {'of': 3, 'same': 3, 'small': 1, 'monthly': False}, 'examples': [{'verdict': {'same': True, 'what': ''}}] * 3}
        self.assertEqual(offer.result_line(kept), 'I tried 3 earlier ones. Right as they were: 2. After a small change from you: 1.')
        kept['result'].update(of=4)
        kept['examples'] = [*kept['examples'], {'verdict': {'same': False, 'what': 'words'}}]
        self.assertEqual(offer.result_line(kept), 'I tried 4 earlier ones. Right as they were: 2. After a small change from you: 1. The others: once with other words.')

    def test_two_tests_a_week_at_most(self):
        with self.store.connect() as db:
            for _ in range(offer.TESTS_A_WEEK):
                self.assertTrue(offer.may_test(db, NOW))
                offer.tested(db, NOW)
            self.assertFalse(offer.may_test(db, NOW))
            self.assertTrue(offer.may_test(db, NOW + dt.timedelta(days=8)))

    def test_no_agent_works_on_it_and_it_never_buzzes(self):
        todo = self.offered()
        with self.store.connect() as db:
            self.assertTrue(todo_kinds.quiet(db, todo))
            with self.assertRaises(OwnerError):
                todo_kinds.hands_off(db, todo)
        with self.assertRaises(OwnerError):
            self.store.decide(todo, 'accept', '', 'x', 'dashboard')


class Gate(Base):
    """A passed test stands in for a reason, for as long as it says something (finding_gate.py)."""

    def found(self):
        with mock.patch.object(finding_gate, 'passes', return_value={'ok': False}):
            self.assertIsNone(self.app.takeover_next())
        return self.one("SELECT id FROM findings WHERE maker='takeover'")['id']

    def reason(self, finding):
        out = finding_gate.passes(self.app, finding)
        return out['ok'], out['reason']

    def test_it_passes_without_a_model(self):
        found, asked = self.found(), len(self.model.asked)
        self.assertEqual(self.reason(found), (True, None))
        self.assertEqual(len(self.model.asked), asked)

    def test_a_test_of_two_weeks_ago_says_nothing_any_more(self):
        found = self.found()
        timeutil.pin(NOW + dt.timedelta(days=offer.VALID_DAYS, hours=1))
        self.assertEqual(self.reason(found), (False, 'not_tested'))

    def test_other_instructions_need_a_test_of_their_own(self):
        found, kept = self.found(), self.kept()
        with self.store.connect() as db:
            offer.keep(db, self.kind, {**kept, 'asked': 'Always mention the price.'})
        self.assertEqual(self.reason(found), (False, 'not_tested'))

    def test_another_makers_finding_still_needs_its_reason(self):
        found = self.found()
        with self.store.connect() as db:
            db.execute("UPDATE findings SET maker='look_further' WHERE id=?", (found,))
        self.assertEqual(self.reason(found), (False, 'no_reason'))


class Answered(Base):
    def test_not_interested_is_for_good(self):
        todo = self.offered()
        self.store.decide(todo, 'reject', '', 'no', 'dashboard')
        self.assertEqual(self.state(), 'declined')
        with self.store.connect() as db:
            self.assertIsNone(offer.candidate(db, (NOW + dt.timedelta(days=1)).isoformat()))

    def test_only_the_owner_on_their_dashboard(self):
        todo = self.offered()
        for name in ('takeover_start', 'takeover_examples', 'takeover_change'):
            with self.assertRaises(OwnerError):
                self.app.takeover_answer(name, {'id': todo, 'version': self.view(todo)['version'], 'text': 'Shorter please'}, False)
        self.assertEqual(self.one('SELECT count(*) n FROM routines')['n'], 0)

    def test_the_yes_makes_one_routine_that_prepares_and_never_sends(self):
        todo = self.offered()
        with self.assertRaises(OwnerError):
            self.start(todo, version='of another day')
        made = self.start(todo)
        row = self.one('SELECT * FROM routines WHERE id=?', made['routine'])
        self.assertEqual((json.loads(row['rule'])['unit'], row['state'], row['work']), ('weekday', 'on', 1))
        self.assertIn('Never send it yourself.', row['instructions'])
        self.assertIn('Ask if the quote is clear.', row['instructions'])
        self.assertEqual((self.state(), self.one('SELECT status FROM suggestions WHERE id=?', todo)['status']), ('on', 'completed'))
        self.assertEqual(self.start(todo), made)  # pressed twice
        self.assertEqual(self.one('SELECT count(*) n FROM routines')['n'], 1)

    def test_a_run_writes_to_the_same_people_again_but_never_the_same_draft(self):
        made = self.start(self.offered())
        with self.store.connect() as db:
            self.assertEqual(asked.origin_lines(db, made['routine']), '')  # its offer is no matter it already wrote about
            run = routines.begin(db, made['routine'], '2026-12-22', NOW.isoformat())
        todo = self.store.suggest(f'routine-draft:{run}', 'Email P1 about the roof', 'Hi P1, is the quote clear?', [self.refs['sent'][0]])['id']
        with self.store.connect() as db:
            self.assertIn('waits for the owner: Email P1 about the roof', asked.origin_lines(db, made['routine']))
        self.store.decide(todo, 'reject', '', 'no', 'dashboard')
        with self.store.connect() as db:
            self.assertIn('the owner didn’t want this one: Email P1', asked.origin_lines(db, made['routine']))

    def test_an_undo_of_the_yes_ends_its_routine(self):
        todo = self.offered()
        made = self.start(todo)
        with self.store.connect() as db:
            offer.moved(db, todo, 'pending')
        self.assertEqual((self.state(), self.one('SELECT state FROM routines WHERE id=?', made['routine'])['state']), ('offered', 'stopped'))

    def test_the_examples_show_both_and_go_with_their_messages(self):
        todo = self.offered()
        seen = self.app.takeover_answer('takeover_examples', {'id': todo}, True)['examples']
        self.assertEqual(len(seen), 7)
        wrote = next(x for x in seen if x['yours'])
        self.assertIn('is the quote clear?', wrote['yours']['text'])
        self.assertEqual((wrote['mine']['text'], wrote['same'], wrote['came']['mine']), ('Is the quote clear?', True, True))
        waited = next(x for x in seen if not x['yours'])
        self.assertEqual((waited['mine'], waited['why'], waited['same']), (None, 'They named a moment.', True))
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (wrote['event_id'],))
        self.assertTrue(self.view(todo)['gone'])
        with self.assertRaises(OwnerError):
            self.app.takeover_answer('takeover_examples', {'id': todo}, True)


class Changed(Base):
    def change(self, todo, text='Never the same person twice.'):
        with mock.patch.object(takeover_app.threading, 'Thread', side_effect=lambda target, args, **_: mock.Mock(start=lambda: target(*args))):
            return self.app.takeover_answer('takeover_change', {'id': todo, 'text': text}, True)

    def test_the_examples_are_made_again_with_what_they_asked(self):
        todo = self.offered()
        before, asked = self.view(todo)['version'], len(self.model.asked)
        self.change(todo)
        again = self.model.asked[asked:]
        self.assertFalse([p for p in again if 'Learn how one person' in p])
        self.assertTrue(all('They asked since, and this goes first: Never the same person twice.' in p for p in again if 'You prepare' in p))
        view = self.view(todo)
        self.assertEqual((view['asked'], view['state']), ('Never the same person twice.', 'offered'))
        self.assertNotEqual(view['version'], before)
        self.assertIn('With your change, all 7 earlier ones were like yours.', self.one('SELECT body FROM suggestions WHERE id=?', todo)['body'])
        with self.assertRaises(OwnerError):
            self.start(todo, version=before)
        self.assertIn('What I asked: Never the same person twice.', self.one('SELECT instructions FROM routines WHERE id=?', self.start(todo)['routine'])['instructions'])

    def test_the_dashboard_hears_that_a_change_is_tried(self):
        todo = self.offered()

        def told():
            with self.store.connect() as db:
                rows = [dict(r) for r in db.execute('SELECT * FROM suggestions WHERE id=?', (todo,))]
                self.store.card_views(db, rows, listed=True)
                return rows[0]['takeover']
        self.assertNotIn('trying', told())
        with mock.patch.object(takeover_app.threading, 'Thread'):
            self.app.takeover_answer('takeover_change', {'id': todo, 'text': 'Shorter please'}, True)
        self.assertEqual(told()['trying'], 'Shorter please')

    def test_one_that_could_not_be_tried_leaves_what_there_was(self):
        todo = self.offered()
        before = self.view(todo)
        with mock.patch.object(self.app, 'takeover_test', side_effect=ValueError):
            self.change(todo)
        view = self.view(todo)
        self.assertEqual((view['version'], view['failed'], view['asked']), (before['version'], 'Never the same person twice.', ''))

    def test_no_yes_while_it_is_being_tried(self):
        todo = self.offered()
        with mock.patch.object(takeover_app.threading, 'Thread'):
            self.app.takeover_answer('takeover_change', {'id': todo, 'text': 'Shorter please'}, True)
        with self.assertRaises(OwnerError):
            self.start(todo)
        timeutil.pin(NOW + dt.timedelta(minutes=offer.TRYING_MINUTES + 1))  # cut off by a restart
        self.assertEqual(self.view(todo)['failed'], 'Shorter please')


class Becomes(Base):
    def plan(self, how, when='', monthly=False):
        kept = {'how': how, 'learned': {'offer': {'when': when, 'if': ''}}, 'result': {'monthly': monthly}}
        with self.store.connect() as db:
            return offer.plan(db, self.kind, kept, ACCOUNTS, NOW.replace(tzinfo=None), 'work')

    def test_what_comes_in_starts_an_answer_in_its_own_area_only(self):
        made = self.plan('answer', 'a customer asks for our tax number')['trigger']
        self.assertEqual((made['when'], made['words'], made['judge'], made['from']), ('a customer asks for our tax number', 'Whenever a customer asks for our tax number', True, 'others'))
        self.assertEqual({a['id'] for a in triggers.accounts_for(made, ACCOUNTS)}, {a['id'] for a in ACCOUNTS if a['scope'] == 'work'})

    def test_a_report_comes_before_they_usually_write_it(self):
        made = self.plan('new')
        self.assertEqual(made['rule']['unit'], 'week')
        self.assertEqual(self.plan('new', monthly=True)['rule']['unit'], 'month')
        for gap, ago, weeks, ahead in ((7, 3, 1, 4), (7, 7, 1, 0), (21, 3, 3, 18), (14, 20, 2, 8)):  # the next one keeps to their own rhythm
            with self.subTest(gap=gap, ago=ago):
                with self.store.connect() as db:
                    refs = [r[0] for r in db.execute("SELECT ref FROM work_kind_items WHERE kind_id=? AND substr(ref,1,2)='e:' ORDER BY ref", (self.kind,))]
                    for n, ref in enumerate(refs):
                        db.execute('UPDATE time_drain_times SET at=? WHERE ref=?', ((NOW - dt.timedelta(days=ago + gap * n)).isoformat(timespec='seconds'), ref))
                made = self.plan('new')
                self.assertEqual((made['rule'], (made['anchor'] - NOW.date()).days), ({'unit': 'week', 'n': weeks}, ahead))

    def test_a_board_with_these_gets_its_own_follow_ups(self):
        with self.store.connect() as db, mock.patch.object(offer, 'board', return_value={'id': 7, 'name': 'Sales', 'on': False}), \
                mock.patch.object(offer.follow_ups, 'rule', return_value=None), mock.patch.object(offer.follow_ups, 'save') as save:
            kept = {'how': 'chase', 'examples': [{'did': 1, 'waited': 7.1}, {'did': None, 'waited': None}, {'did': 2, 'waited': 8}]}
            made = offer.start(db, {'id': self.kind, 'state': 'offered', 'area': 'work', 'label': 'Quotes'}, kept, 't', [], NOW.replace(tzinfo=None), 'x')
        self.assertEqual(made, {'board': 7})
        scope, ref, settings = save.call_args.args[1:4]
        self.assertEqual((scope, ref, settings['on'], settings['auto'], settings['days']), ('board', 7, True, False, 8))

    def test_what_a_routine_does_already_is_not_offered(self):
        made = base.replay.learned(json.dumps({'already': 2}), [])
        self.assertEqual(made, {'already': 2})

    def test_what_they_still_fill_in_is_said_on_the_offer_and_to_the_run(self):
        learned = {**{p: [] for p in ('when', 'what', 'words', 'not')}, 'missing': [{'says': 'The price.', 'from': [1]}], 'offer': {'title': 'Prepare your prices?', 'usually': 'Short.', 'fills': 'the price'}}
        kept = {'learned': learned, 'asked': '', 'result': {'of': 8, 'same': 8, 'monthly': False}, 'examples': []}
        self.assertIn('You still fill in: the price. You approve', offer.words({'every': 'week', 'times': 9}, kept)['step'])
        text = offer.instructions('Prices', kept)
        self.assertIn('What changes each time: the price.', text)
        self.assertIn('Never make it up.', text)
        for fills in ('', None):
            kept['learned'] = {**learned, 'offer': {**learned['offer'], 'fills': fills}}
            self.assertNotIn('fill in', offer.words({'every': 'week', 'times': 9}, kept)['step'] + offer.instructions('Prices', kept))

    def test_instructions_fit_a_routine(self):
        lines = [{'says': 'x' * 290, 'from': [1]}] * 5
        text = offer.instructions('Quotes', {'learned': {p: lines for p in ('when', 'what', 'words', 'not')}, 'asked': 'Short.'})
        self.assertLessEqual(len(text), routines.INSTRUCTIONS_MAX)
        self.assertTrue(text.endswith('do nothing.') and 'What I asked: Short.' in text)


del base.Base, base.Honest, base.Told
if __name__ == '__main__':
    unittest.main()
