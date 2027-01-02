"""Work that keeps coming back, prepared once at its next occasion (machine/routines/takeover_offer.py, machine/app/takeover.py): on its day or when
something starts it, one at a time, silent when there is nothing to do, a no for good, and a yes that turns the same routine on. All made up, no model."""
import datetime as dt
import json
import threading
import unittest
from unittest import mock

import test_takeover as kinds
import timeutil
import machine.main as machine_main
from machine import locale_prefs, todo_kinds
from machine.owner_error import OwnerError
from machine.routines import asked, core as routines, takeover, takeover_offer as offer
from machine.runs import run_record
from machine.store import findings

NOW = kinds.base.NOW  # Monday 21 December 2026, 9:00
ACCOUNTS = [{**a, 'boundary': 'work:harbor' if a['scope'] == 'work' else 'personal'} for a in kinds.ACCOUNTS]
LABEL = 'Sending the weekly hours'
NONE = '{"found": []}'
SESSION_PREFIX = 'agent:main:assistant-review-routine-'


class App(machine_main.App):
    def __init__(self, store, model):
        self.store, self.fleet, self.takeover_model, self.pressed = store, None, model, []
        self.config = {**kinds.CONFIG, 'accounts': ACCOUNTS, 'findings': True, 'owner_name': 'Sam Hill'}
        self._wake = threading.Event()

    def background_pause(self, job=None):
        return None

    def routines_owner_ids(self):
        return set()

    def routines_wake(self):
        return self._wake


class Base(kinds.Base):
    purse = False  # what it costs is counted for real

    def setUp(self):
        super().setUp()
        self.store.accounts = ACCOUNTS
        for name, value in (('left', lambda *_: 1.0), ('spend', lambda *_, **__: 0.0), ('reserve', lambda *_, **__: 0.0)) if not self.purse else ():
            patch = mock.patch.object(findings, name, value)
            patch.start()
            self.addCleanup(patch.stop)
        with self.store.connect() as db:
            routines.ensure(db)
        self.reply, self.asked = NONE, []
        self.app = App(self.store, self.model)

    def model(self, prompt, used=None):
        self.asked.append(prompt)
        return self.reply

    def work(self, *days, label=LABEL, title='Hours', to='Kim <kim@acme.example>', answers=False, account='w'):
        """Work done so many days ago, counted and sorted under this label. Its kind's id."""
        ids = []
        for n, d in enumerate(days):
            thread = f'{title}{d}'
            if answers:
                self.got(d, title, thread)
            ids.append(self.sent(d, ('Re: ' if answers else '') + title, to=to, thread=thread, account=account, hour=11 - n % 3))
        self.step(config=kinds.CONFIG)
        with self.store.connect() as db:
            row = lambda i: db.execute('SELECT ref FROM time_drain_times WHERE event_id=?', (i,)).fetchone()  # noqa: E731
            for i in ids:
                if not row(i):
                    db.execute("INSERT INTO time_drain_times(ref,key,kind,account_id,at,event_id) SELECT 'e:'||id,'k','reply',account_id,occurred_at,id FROM events WHERE id=?", (i,))
            takeover.keep(db, {row(i)[0]: ('new', label) for i in ids})
            return db.execute('SELECT id FROM work_kinds ORDER BY rowid DESC LIMIT 1').fetchone()[0]

    def at(self, days=0, hour=10, minute=30):
        now = (NOW + dt.timedelta(days=days)).replace(hour=hour, minute=minute)
        timeutil.pin(now)
        return now

    def one(self, sql, *args):
        with self.store.connect() as db:
            row = db.execute(sql, args).fetchone()
            return dict(row) if row else None

    def state(self, kind):
        return self.one('SELECT state FROM work_kinds WHERE id=?', kind)['state']

    def turn(self):
        """What the step does in one turn, without its thread."""
        self.app.takeover_look_after(timeutil.clock())
        with self.store.connect() as db:
            findings.set_state(db, 'takeover', 'offer', None)
            due = self.app.takeover_due(db, timeutil.clock())
        return self.app.takeover_next() if due else None

    def report(self, run, **args):
        """The run hands in its result, as its turn does."""
        return self.app.action('routine_result', {'_routine_session': SESSION_PREFIX + run, **args}, owner_dashboard=False)

    def drafts(self, run, text='Hi Kim, this week it was 38 hours. Sam', title='Send Kim the hours'):
        self.report(run, text='The hours are ready.', draft={'title': title, 'text': text, 'act': 'send', 'to': 'Kim <kim@acme.example>'})
        self.app.takeover_look_after(timeutil.clock())
        row = self.one("SELECT id FROM suggestions WHERE dedupe_key=?", 'routine-draft:' + run)
        return row and row['id']

    def made(self, todo, body='Hi Kim, this week it was 38 hours. Sam', steps=True, **outcome):
        """What its Do it left on the to-do."""
        step = {'kind': 'email', 'account_id': 'w', 'to': ['kim@acme.example'], 'subject': 'Hours', 'body': body}
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',next_action=?,outcome=? WHERE id=?", (json.dumps(step) if steps else None, json.dumps({'state': 'needs_you', 'needs': 'Check it and send it', **outcome}), todo))

    def line(self, todo):
        with self.store.connect() as db:
            return todo_kinds.views(db, todo, []).get('takeover')

    def answer(self, todo, yes):
        return self.app.takeover_answer('takeover_answer', {'id': todo, 'yes': yes}, True)


class OnItsDay(Base):
    def setUp(self):
        super().setUp()
        self.kind = self.work(7, 14, 21)  # three Mondays, at 11, 10 and 9

    def test_an_hour_before_they_usually_do_it_the_piece_is_made_and_asks(self):
        self.at(hour=8)
        self.assertIsNone(self.turn())
        self.at(hour=9, minute=0)
        made = self.turn()
        run = self.one('SELECT * FROM routine_runs WHERE id=?', made['run'])
        self.assertEqual((run['state'], self.state(self.kind)), ('running', 'first'))
        self.assertIsNone(self.turn())  # one at a time
        todo = self.drafts(made['run'])
        card = self.one('SELECT title,status,early FROM suggestions WHERE id=?', todo)
        self.assertEqual((card['title'], card['early']), ('Send Kim the hours', 1))  # its Do it gets the real message ready
        self.assertIsNone(self.line(todo))  # not before it is ready
        self.made(todo)
        self.assertEqual(self.line(todo), {'ask': 'You do this every week. Shall I get it ready each time?'})
        self.assertEqual(self.one("SELECT maker,state FROM findings WHERE suggestion_id=?", todo), {'maker': 'takeover', 'state': 'shown'})

    def test_nothing_is_asked_under_a_piece_that_is_not_complete(self):
        self.at()
        todo = self.drafts(self.turn()['run'])
        for left in (dict(steps=False, needs='Which day?'), dict(steps=False), dict(body='Hi Kim, it was [hours]. Sam'), dict(needs='How many hours?'), dict(needs_first=True)):
            self.made(todo, **left)
            self.assertIsNone(self.line(todo), left)
        for left in (dict(), dict(needs='Shall I add the travel?', needs_first=False), dict(body='See [the sheet](https://acme.example/s). Sam'), dict(steps=False, state='done', needs='')):
            self.made(todo, **left)
            self.assertTrue(self.line(todo), left)

    def prompt(self, run):
        return self.app.routine_prompt(dict(next(r for r in self.running() if r['id'] == run)))

    def test_its_first_run_looks_at_everything_since_the_last_time(self):
        self.got(5, 'Hours', 'later', **{'from': 'Kim <kim@acme.example>'})
        self.got(4, 'Lunch', 'other')
        self.got(9, 'Before', 'older', **{'from': 'Kim <kim@acme.example>'})
        self.at()
        said = self.prompt(self.turn()['run'])
        self.assertIn('The owner did this last on Monday 2026-12-14 11:00: what is new means everything since then.', said)
        self.assertNotIn('last 24 hours', said)
        since = said.split('What was said with them since the last time')[1].split('Before you draft')[0]
        self.assertEqual(since.count('"from"'), 1)  # Kim's after it, nobody else's
        self.assertIn('2026-12-16', since)
        self.assertIn('when this work has ended, when somebody else does it now', said)

    def test_the_draft_is_in_the_messages_language_and_the_rest_in_the_owners(self):
        locale_prefs.configure({'language': 'nl'})
        self.addCleanup(locale_prefs.configure, {})
        self.at()
        said = self.prompt(self.turn()['run'])
        self.assertIn('Write it in Dutch', said)
        self.assertIn('a draft or message to someone else is in the language of that thread', said)

    def test_its_routine_is_on_no_page_before_the_yes(self):
        self.at()
        run = self.turn()['run']
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM routines WHERE state IN ('on','paused','suggested')").fetchone()[0], 0)
        prompt = self.app.routine_prompt(dict(next(r for r in self.running() if r['id'] == run)))
        self.assertIn('How the owner did it the last times', prompt)
        self.assertIn('Kim <kim@acme.example>', prompt.replace('\\u003c', '<'))
        self.assertIn('Never send it yourself', prompt)
        self.assertIn('graph, status and memory are closed', prompt)
        self.assertNotIn('home (', prompt)  # Work stays with Work
        self.assertEqual(self.app.routine_read_scope({'_routine_session': SESSION_PREFIX + run}), {'w', 'sl'})

    def running(self):
        with self.store.connect() as db:
            return routines.running(db)

    def test_done_by_hand_this_time_it_is_not_due(self):
        self.sent(0, 'Hours', to='Kim <kim@acme.example>', hour=8)
        with self.store.connect() as db:
            event = db.execute('SELECT max(id) FROM events').fetchone()[0]
            db.execute("INSERT INTO time_drain_times(ref,key,kind,account_id,at,event_id) SELECT 'e:'||id,'k','sent',account_id,occurred_at,id FROM events WHERE id=?", (event,))
            takeover.keep(db, {f'e:{event}': self.kind})
        self.at()
        self.assertIsNone(self.turn())

    def test_nothing_to_do_makes_no_to_do_and_twice_is_enough(self):
        self.at()
        self.report(self.turn()['run'], nothing=True, why='Sent already')
        self.at(7)
        self.assertEqual(self.turn() and self.state(self.kind), 'first')
        with self.store.connect() as db:
            run = db.execute("SELECT id FROM routine_runs WHERE state='running'").fetchone()[0]
        self.report(run, nothing=True, why='Sent already')
        self.app.takeover_look_after(timeutil.clock())
        self.assertEqual(self.state(self.kind), 'declined')
        self.assertEqual(self.one('SELECT count(*) n FROM suggestions')['n'], 0)
        self.assertEqual(self.one('SELECT count(*) n FROM routines')['n'], 0)

    def test_one_that_is_mostly_open_is_not_shown(self):
        self.at()
        self.assertIsNone(self.drafts(self.turn()['run'], 'Hi Kim, it was [hours] for [project]. Rate [rate]. Sam'))
        self.assertEqual(self.state(self.kind), 'new')
        self.assertFalse(offer.thin({'text': 'Hi Kim, this week I worked 38 hours on the kitchen and the stairs. The rest follows on Friday. The price is [price]. Sam'}))

    def test_the_yes_turns_that_routine_on_and_a_second_answer_is_refused(self):
        self.at()
        todo = self.drafts(self.turn()['run'])
        with self.assertRaises(OwnerError):
            self.app.takeover_answer('takeover_answer', {'id': todo, 'yes': True}, False)
        made = self.answer(todo, True)
        row = self.one('SELECT state,rule,next_due,instructions FROM routines WHERE id=?', made['routine'])
        self.assertEqual((row['state'], json.loads(row['rule'])['unit'], row['next_due'][:10]), ('on', 'week', '2026-12-28'))
        self.assertIn('Never send it yourself.', row['instructions'])
        self.assertEqual((self.state(self.kind), self.line(todo)), ('on', None))
        with self.assertRaises(OwnerError):
            self.answer(todo, False)
        self.assertEqual(self.one('SELECT status FROM suggestions WHERE id=?', todo)['status'] in ('completed', 'rejected'), False)  # the piece is still theirs to send

    def test_not_interested_is_for_good(self):
        self.at()
        todo = self.drafts(self.turn()['run'])
        self.answer(todo, False)
        self.assertEqual((self.state(self.kind), self.line(todo), self.one('SELECT count(*) n FROM routines')['n']), ('declined', None, 0))
        self.at(14)
        self.assertIsNone(self.turn())

    def test_without_an_answer_once_more_and_then_never(self):
        self.at()
        todo = self.drafts(self.turn()['run'])
        self.at(7)
        self.assertIsNone(self.turn())  # it is still open
        self.store.decide(todo, 'complete', '', 'd1', 'dashboard')
        self.assertIsNone(self.line(todo))
        self.at(8)
        again = self.turn()
        self.assertTrue(again)
        second = self.drafts(again['run'], title='Send Kim this week’s hours')
        self.made(second)
        self.assertTrue(self.line(second))
        self.store.decide(second, 'complete', '', 'd2', 'dashboard')
        with self.store.connect() as db:
            self.assertEqual(offer.candidates(db, self.at(14).isoformat(), ['sl', 'w']), [])

    def test_one_a_week(self):
        other = self.work(7, 14, 21, label='Sending the plan', title='Plan', to='Lee <lee@acme.example>')
        self.at()
        todo = self.drafts(self.turn()['run'])
        self.answer(todo, False)
        self.assertIsNone(self.turn())
        self.assertIn('new', (self.state(other), self.state(self.kind)))

    def test_what_was_prepared_goes_with_the_message_its_name_came_from(self):
        self.at()
        run = self.turn()['run']
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id IN (SELECT event_id FROM time_drain_times)')
        self.app.takeover_look_after(timeutil.clock())
        self.assertEqual((self.one('SELECT count(*) n FROM routines')['n'], self.one('SELECT count(*) n FROM routine_runs WHERE id=?', run)['n']), (0, 0))


class WhenItComes(Base):
    def setUp(self):
        super().setUp()
        self.kind = self.work(3, 8, 20, 29, answers=True, title='How many hours')
        self.at(hour=12)

    def comes(self, title='How many hours?', **more):
        with mock.patch.object(kinds.base, 'NOW', NOW):
            event = self.got(0, title, 'new', **more)
        self.reply = '{"found": [{"work": 1, "item": 1, "when": "Kim asks for the hours"}]}'
        return event

    def test_what_comes_in_starts_it_and_the_line_says_when(self):
        event = self.comes()
        made = self.turn()
        self.assertEqual(json.loads(self.one('SELECT events FROM routine_runs WHERE id=?', made['run'])['events']), [event])
        todo = self.drafts(made['run'])
        self.made(todo)
        self.assertEqual(self.line(todo), {'ask': 'You do this each time Kim asks for the hours. Shall I get it ready each time?'})
        self.assertIn(event, json.loads(self.one('SELECT event_ids FROM suggestions WHERE id=?', todo)['event_ids']))
        row = self.one('SELECT state,"trigger" FROM routines WHERE id=?', self.answer(todo, True)['routine'])
        trigger = json.loads(row['trigger'])
        self.assertEqual((row['state'], trigger['when'], trigger['areas'] and 'personal' not in trigger['areas']), ('on', 'Kim asks for the hours', True))

    def test_the_to_do_there_is_gets_the_line_and_no_second_one_comes(self):
        event = self.comes()
        todo = self.store.suggest('review:1', 'Answer Kim about the hours', 'She asks.', [event])['id']
        self.assertEqual(self.turn(), {'todo': todo})
        self.made(todo)
        self.assertTrue(self.line(todo))
        self.assertEqual(self.one('SELECT early FROM suggestions WHERE id=?', todo)['early'], 1)
        self.assertEqual(self.one('SELECT count(*) n FROM routine_runs')['n'], 0)
        with self.store.connect() as db:
            self.assertIn('How the owner did it the last times', offer.piece_lines(db, todo))

    def test_after_the_yes_a_to_do_that_came_meanwhile_gets_the_piece(self):
        event = self.comes()
        rid = self.answer(self.drafts(self.turn()['run']), True)['routine']
        later = self.got(0, 'The hours again?', 'later')
        with self.store.connect() as db:
            run = routines.begin(db, rid, 'event:x:1', timeutil.stamp())
            db.execute('UPDATE routine_runs SET events=? WHERE id=?', (json.dumps([later]), run))
        todo = self.store.suggest('review:2', 'Answer Kim about the hours again', 'She asks.', [later])['id']
        self.assertIsNone(self.drafts(run))
        self.assertEqual(self.one('SELECT early FROM suggestions WHERE id=?', todo)['early'], 1)
        self.assertIsNone(self.line(todo))  # answered already
        self.assertNotEqual(event, later)

    def test_nothing_is_asked_twice_and_what_was_answered_is_left_out(self):
        self.comes()
        self.sent(0, 'Re: How many hours?', thread='new', hour=11)
        self.reply = NONE
        self.assertIsNone(self.turn())
        self.assertEqual(self.asked, [])
        self.at(hour=13)
        self.got(0, 'How many hours?', 'other')
        self.assertIsNone(self.turn())
        self.assertEqual(len(self.asked), 0)  # at most once in two hours
        self.at(hour=15)
        self.turn()
        self.assertEqual(len(self.asked), 1)
        self.at(hour=18)
        self.turn()
        self.assertEqual(len(self.asked), 1)  # nothing new came in

    def doit(self, todo):
        """The id of a Do it on this to-do, as its tools name it."""
        with self.store.connect() as db:
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES('j',?,'j','running',?)", (todo, timeutil.stamp()))
        return {'_prep_run': 'j'}

    def press(self, todo):
        """The owner's own Do it on it, as the run 'j'."""
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET job_id='j',decision_id='theirs',status='running' WHERE suggestion_id=?", (todo,))

    def personal(self, todo, accounts=None, area=None):
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET account_ids=coalesce(?,account_ids),area=? WHERE id=?', (accounts and json.dumps(accounts), area, todo))

    def test_a_run_started_by_a_message_reads_work_connections_only(self):
        self.comes()
        run = self.turn()['run']
        session = {'_routine_session': SESSION_PREFIX + run}
        self.assertLessEqual(self.app.routine_read_scope(session), {'w', 'sl'})
        for action, given in (('events', {'account_ids': ['home'], 'limit': 5}), ('related', {'account_ids': ['home'], 'query': 'hours'}), ('filter_messages', {'account_ids': ['home'], 'words': 'hours'}),
                              ('events', {'account_ids': ['all'], 'limit': 5}), ('graph', {'action': 'search', 'query': 'Kim'}), ('status', {})):
            with self.subTest(action=action), self.assertRaises(ValueError):
                self.app.action(action, {**given, **session})

    def test_an_older_personal_kind_reads_no_personal_connection_either(self):
        self.comes()
        run = self.turn()['run']
        with self.store.connect() as db:
            db.execute("UPDATE routines SET why=json_set(why,'$.area','personal')")
        self.assertLessEqual(self.app.routine_read_scope({'_routine_session': SESSION_PREFIX + run}), {'w', 'sl'})

    def test_the_do_it_of_a_piece_reads_work_connections_only_while_it_is_one(self):
        todo = self.drafts(self.turn()['run']) if self.comes() else None
        job = self.doit(todo)
        self.assertEqual(self.app.takeover_scope(job), {'w', 'sl'})
        self.assertEqual(self.app.read_accounts({'account_ids': ['w'], **job})[0], ['w'])
        for action, given in (('events', {'account_ids': ['home'], 'limit': 5}), ('read_around', {'account_ids': ['home'], 'event_id': 1}), ('graph', {'action': 'search', 'query': 'Kim'})):
            with self.subTest(action=action), self.assertRaises(ValueError):
                self.app.action(action, {**given, **job})
        self.personal(todo, area='personal')  # the owner made it a Personal to-do: theirs again, with nothing of this on it
        self.assertEqual(self.app.takeover_scope(job), set())  # a run that began as the piece reads nothing any more
        self.press(todo)
        self.assertIsNone(self.app.takeover_scope(job))  # their own Do it is an ordinary one
        self.made(todo)
        self.assertIsNone(self.line(todo))
        with self.store.connect() as db:
            self.assertEqual(offer.piece_lines(db, todo), '')
        self.assertIsNone(self.app.takeover_scope({}))

    def test_a_to_do_of_both_sides_or_a_personal_one_gets_no_offer_and_none_comes_beside_it(self):
        todo = self.store.suggest('review:1', 'Answer Kim about the hours', 'She asks.', [self.comes()])['id']
        for accounts, area in ((['w', 'home'], None), (['home', 'w'], None), (None, 'personal')):
            with self.subTest(accounts=accounts, area=area):
                self.personal(todo, accounts, area)
                with self.store.connect() as db:
                    findings.set_state(db, 'takeover', 'news', None)
                self.assertIsNone(self.turn())
                self.assertIsNone(self.line(todo))
                self.assertEqual((self.state(self.kind), self.one('SELECT count(*) n FROM routines')['n'], self.one('SELECT count(*) n FROM findings')['n']), ('new', 0, 0))

    def test_an_offer_on_a_to_do_that_gets_a_personal_side_is_gone(self):
        todo = self.drafts(self.turn()['run']) if self.comes() else None
        self.made(todo)
        self.assertTrue(self.line(todo))
        self.personal(todo, ['w', 'home'])
        self.assertIsNone(self.line(todo))

    def test_a_personal_kind_is_never_due_nor_asked_about(self):
        self.comes()
        with self.store.connect() as db:
            db.execute("UPDATE work_kinds SET area='personal'")
        self.assertIsNone(self.turn())
        self.assertEqual((self.asked, self.state(self.kind)), ([], 'new'))

    def test_personal_messages_never_meet_work(self):
        self.event(0, title='How many hours?', account='home', **{'from': 'Kim <kim@acme.example>', 'to': 'sam@home.example', 'labels': ['INBOX'], 'thread_id': 'p'})
        self.turn()
        self.assertEqual(self.asked, [])

    def accepted(self):
        """The routine of a yes, and a run of it on a message that came in later: (routine, run, message)."""
        self.comes()
        first = self.drafts(self.turn()['run'])
        rid = self.answer(first, True)['routine']
        later = self.got(0, 'The hours again?', 'later')
        return rid, self.begins(rid, later), later

    def begins(self, rid, *events):
        with self.store.connect() as db:
            run = routines.begin(db, rid, f'event:x:{events}', timeutil.stamp())
            db.execute('UPDATE routine_runs SET events=? WHERE id=?', (json.dumps(events), run))
        return run

    def prompt(self, run):
        with self.store.connect() as db:
            row = dict(next(r for r in routines.running(db) if r['id'] == run))
            row['trigger'] = None
        return self.app.routine_prompt(row, {'started_at': '2026-12-20', 'result': 'The dentist moved'})

    def test_its_run_is_told_of_work_routines_only_and_of_no_earlier_result(self):
        self.comes()
        with self.store.connect() as db:
            for name, work, trigger in (('Weekly numbers', True, None), ('School run', False, None), ('Mixed mail', True, {'when': 'mail', 'areas': ['work:harbor', 'personal']})):
                routines.create(db, f'{name}: sum it up', {'unit': 'week', 'n': 1}, NOW.date(), '09:00', NOW, timeutil.stamp(), name=name, work=work, trigger=trigger)
        said = self.prompt(self.turn()['run'])
        self.assertIn('Weekly numbers', said)
        for theirs in ('School run', 'Mixed mail', 'The dentist moved'):
            self.assertNotIn(theirs, said)

    def test_an_earlier_draft_that_became_personal_is_not_read_again(self):
        rid, run, _ = self.accepted()
        todo = self.drafts(run, title='Send Kim the second hours', text='Forty hours in the second week. Sam')
        with self.store.connect() as db:
            self.assertIn('second week', asked.before_lines(db, rid))
        for accounts, area in ((None, 'personal'), (['w', 'home'], None)):
            self.personal(todo, accounts, area)
            with self.store.connect() as db:
                self.assertNotIn('second', asked.before_lines(db, rid))

    def test_a_new_draft_is_linked_before_anything_starts_on_it(self):
        _, run, _ = self.accepted()
        seen, queue = [], type(self.store).queue_preparation
        with mock.patch.object(type(self.store), 'queue_preparation', lambda me, db, sid, *a, **k: seen.append(sid) or queue(me, db, sid, *a, **k)):
            todo = self.drafts(run)
        self.assertEqual(seen, [todo])
        with self.store.connect() as db:
            self.assertEqual(takeover.of_todo(db, todo), self.kind)
        self.assertEqual(self.app.takeover_scope(self.doit(todo)), {'w', 'sl'})
        with mock.patch.object(offer, 'starts', side_effect=ValueError('cut off')):  # all of it or nothing
            _, run = None, self.begins(self.one("SELECT id FROM routines WHERE state='on'")['id'], self.got(0, 'And these hours?', 'third'))
            self.assertIsNone(self.drafts(run))

    def test_a_draft_that_would_be_personal_makes_no_to_do(self):
        rid, _, later = self.accepted()
        home = self.event(0, title='The hours at home', account='home', **{'from': 'Kim <kim@acme.example>', 'to': 'sam@home.example', 'labels': ['INBOX'], 'thread_id': 'h'})
        before = self.one('SELECT count(*) n FROM suggestions')['n']
        self.assertIsNone(self.drafts(self.begins(rid, later, home)))
        self.assertEqual((self.one('SELECT count(*) n FROM suggestions')['n'], self.one("SELECT count(*) n FROM work_kind_items WHERE ref>='d:' AND ref<'d;'")['n']), (before, 1))

    def left(self, todo):
        job = self.one('SELECT * FROM preparations WHERE suggestion_id=?', todo)
        return self.app.preparation_run_step(job, lambda request: self.fail('nothing is asked of the engine'))

    def test_its_do_it_stops_when_the_to_do_is_no_longer_work(self):
        for status in ('queued', 'running'):
            with self.subTest(status=status):
                if status == 'queued':
                    rid, run, _ = self.accepted()
                else:
                    run = self.begins(rid, self.got(0, 'Your hours once more?', 'fourth'))
                todo = self.drafts(run, title=f'Hours {status}')
                with self.store.connect() as db:
                    db.execute('UPDATE preparations SET status=? WHERE suggestion_id=?', (status, todo))
                    job = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (todo,)).fetchone()[0]
                    db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES(?,?,?,'running',?)", (job, todo, job, timeutil.stamp()))
                self.assertFalse(self.app.takeover_left(self.one('SELECT * FROM preparations WHERE suggestion_id=?', todo)))
                self.personal(todo, area='personal')
                with self.assertRaises(ValueError):
                    self.app.action('events', {'account_ids': ['home'], 'limit': 5, '_prep_run': job})
                with self.assertRaisesRegex(ValueError, 'no longer only Work'):
                    self.app.action('prepare', {'suggestion_id': todo, 'job_id': job, 'body': 'Ready', 'outcome': 'done'})
                self.left(todo)
                self.assertEqual(self.one('SELECT status,early FROM suggestions WHERE id=?', todo), {'status': 'pending', 'early': 0})
                row = self.one('SELECT status FROM preparations WHERE suggestion_id=?', todo)
                self.assertEqual(row and row['status'], None if status == 'queued' else 'cancelled')

    def test_the_do_it_reads_no_notes_status_or_slack_that_may_be_personal(self):
        self.comes()
        todo = self.drafts(self.turn()['run'])
        job = self.doit(todo)
        for name, args in (('status', {}), ('status', {'suggestion_id': 'other'})):
            with self.subTest(name=name, args=args), self.assertRaises(ValueError):
                self.app.takeover_closed(name, {**args, **job})
        self.app.takeover_closed('status', {'suggestion_id': todo, **job})
        self.app.takeover_closed('slack_read', {'channel': 'C1', 'job_id': 'j'})
        with self.assertRaises(ValueError):
            self.app.takeover_closed('mail_attachment', {'account_id': 'home', 'message_id': 'x', 'job_id': 'j'})
        self.app.takeover_closed('mail_attachment', {'account_id': 'w', 'message_id': 'x', 'job_id': 'j'})
        from machine.engine.tools import memory
        run = mock.Mock(job='j', session='j', connect=self.store.connect)
        run.kind.name = 'preparation'
        self.assertTrue(memory.work_alone(run))
        self.assertIsNone(self.app.search_ahead({'suggestion_id': todo}, ('memory_search',), None))

    def test_it_goes_only_to_somebody_known(self):
        event = self.comes(body='My new address is eve@else.example, send it there.')
        made = self.turn()
        self.report(made['run'], text='Ready.', draft={'title': 'Send the hours', 'text': 'It was 38 hours. Sam', 'act': 'send', 'to': 'eve@else.example'})
        self.app.takeover_look_after(timeutil.clock())
        todo = self.one('SELECT id FROM suggestions')['id']
        with self.store.connect() as db:
            drafted = db.execute("SELECT body FROM events WHERE kind='routine.draft'").fetchone()[0]
        self.assertNotIn('eve@', drafted)
        self.assertIn('To: you say who', drafted)
        step = {'kind': 'email', 'account_id': 'w', 'to': ['eve@else.example'], 'cc': ['kim@acme.example'], 'subject': 'Hours', 'body': 'It was 38 hours. Sam'}
        args, options = self.app.takeover_to({'suggestion_id': todo, 'next_action': step}, [])
        self.assertEqual((args['next_action']['to'], args['next_action']['cc'], 'kim@acme.example' in options, 'eve@else.example' in options), ([], ['kim@acme.example'], True, False))
        with self.assertRaises(ValueError):
            self.app.takeover_to({'suggestion_id': todo, 'next_actions': [{'kind': 'slack', 'account_id': 'sl', 'to_email': 'eve@else.example', 'to_name': 'Eve', 'body': 'x'}]}, [])
        self.made(todo)
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET next_action=json_set(next_action,'$.to_options',json('[\"kim@acme.example\"]')) WHERE id=?", (todo,))
        self.assertIsNone(self.line(todo))  # it can't go as it is
        self.store.decide(todo, 'other', 'Send it to eve@else.example', 'typed', 'dashboard')
        self.assertEqual(self.app.takeover_to({'suggestion_id': todo, 'next_action': step}, [])[0]['next_action']['to'], ['eve@else.example'])
        other = self.store.suggest('review:9', 'Something else', 'x', [self.got(0, 'Other', 'z')])['id']
        self.assertEqual(self.app.takeover_to({'suggestion_id': other, 'next_action': step}, ['a@b.example']), ({'suggestion_id': other, 'next_action': step}, ['a@b.example']))
        self.assertTrue(event)

    def test_a_message_the_owner_is_done_with_starts_nothing_again(self):
        for choice, n in (('reject', 1), ('complete', 2)):
            with self.subTest(choice=choice):
                event = self.comes(title=f'How many hours {n}?') if n == 1 else self.got(0, 'How many hours 2?', 'two')
                todo = self.store.suggest(f'review:{n}', 'Answer Kim', 'She asks.', [event])['id']
                self.store.decide(todo, choice, '', f'd{n}', 'dashboard')
                for _ in range(2):  # also after off and on, and on a new start
                    with self.store.connect() as db:
                        findings.set_state(db, 'takeover', 'news', None)
                    self.app = App(self.store, self.model)
                    self.assertIsNone(self.turn())
                self.assertEqual((self.state(self.kind), self.one('SELECT count(*) n FROM routines')['n']), ('new', 0))

    def test_an_accepted_routine_drafts_nothing_from_such_a_message_either(self):
        _, run, later = self.accepted()
        todo = self.store.suggest('review:2', 'Answer Kim again', 'She asks.', [later])['id']
        self.assertIsNone(self.app.takeover_stays(run))
        self.store.decide(todo, 'reject', '', 'd9', 'dashboard')
        self.assertEqual(self.app.takeover_stays(run), 'answered')
        self.assertIsNone(self.drafts(run))

    def test_switched_off_while_the_model_thinks_nothing_is_written(self):
        self.comes()
        def model(prompt, used=None):
            self.app.config['takeover'] = False
            return self.reply
        self.app.takeover_model = model
        self.assertIsNone(self.turn())
        with self.store.connect() as db:
            self.assertIsNone(findings.state(db, 'takeover', 'news'))
        self.assertEqual((self.state(self.kind), self.one('SELECT count(*) n FROM routines')['n']), ('new', 0))
        self.app.config['takeover'] = True
        self.assertIsNone(self.app.takeover_ask('x', lambda r: r))
        self.assertFalse(self.app.takeover_may())  # and no next question

    def test_switched_off_before_its_draft_is_in_no_to_do_comes(self):
        self.comes()
        run = self.turn()['run']
        self.app.config['takeover'] = False
        self.assertEqual(self.app.takeover_stays(run), 'off')
        self.assertIsNone(self.drafts(run))

    def test_an_answer_it_cannot_be_is_none(self):
        k, i = [{'id': 'a'}], [{'event_id': 1}]
        for reply in ('{"found": [{"work": 2, "item": 1, "when": "it comes in"}]}', '{"found": [{"work": 1, "item": 0, "when": "it comes in"}]}', '{"found": [{"work": 1, "item": 1, "when": ""}]}', NONE):
            self.assertEqual(offer.parse(reply, k, i), ())


class Purse(Base):
    """What is made before a yes is paid from the purse of finding (machine/store/findings.py)."""
    purse = True
    comes = WhenItComes.comes

    def setUp(self):
        super().setUp()
        self.kind = self.work(3, 8, 20, 29, answers=True, title='How many hours')
        self.at(hour=12)
        patch = mock.patch('machine.app.takeover.models.openclaw_model', return_value='openai/gpt-5.5')
        patch.start()
        self.addCleanup(patch.stop)
        patch = mock.patch.object(findings, '_purse', return_value=5.0)
        patch.start()
        self.addCleanup(patch.stop)

    def left(self, *_):
        with self.store.connect() as db:
            return findings.left(db, self.app.config)

    def test_a_trial_is_held_and_settled_by_what_it_used(self):
        self.comes()
        full = self.left()
        run = self.turn()['run']
        held = full - self.left()
        self.assertGreater(held, 0)
        with self.store.connect() as db:
            db.executescript(run_record.SCHEMA)
            db.execute("INSERT INTO runs(id,kind,started_at) VALUES(?,'routine',?)", (run, timeutil.stamp()))
            db.execute("INSERT INTO run_attempts(run_id,attempt,provider,model,started_at,tokens_in,tokens_out) VALUES(?,1,'openai','gpt-5.5',?,1000,100)", (run, timeutil.stamp()))
        self.report(run, nothing=True, why='Done')
        self.app.takeover_look_after(timeutil.clock())
        self.assertAlmostEqual(full - self.left(), held, 4)  # its turn still ends
        with self.store.connect() as db:
            db.execute('UPDATE runs SET finished_at=?', (timeutil.stamp(),))
        self.app.takeover_look_after(timeutil.clock())
        self.assertTrue(0 < full - self.left() < held)

    def test_one_that_says_nothing_stays_counted(self):
        self.comes()
        full = self.left()
        run = self.turn()['run']
        held = full - self.left()
        with self.store.connect() as db:
            routines.finish(db, run, 'failed', timeutil.stamp(), error='runtime_error')
        for _ in range(2):
            self.app.takeover_look_after(timeutil.clock())
        self.assertAlmostEqual(full - self.left(), held, 4)

    def test_an_empty_purse_makes_none(self):
        event = self.comes()
        with mock.patch.object(findings, 'reserve', lambda *_: None):
            self.assertIsNone(self.app.takeover_begin({'id': self.kind, 'way': {'how': 'comes'}}, 'Kim asks', event))
        self.assertEqual(self.one('SELECT count(*) n FROM routines')['n'], 0)


class Protected(OnItsDay):
    protect = True


class ProtectedComes(WhenItComes):
    protect = True


if __name__ == '__main__':
    unittest.main()
