"""Experiments on goals (machine/experiments): only the owner's press on exactly what their dashboard showed starts one,
and nothing else that can touch a to-do starts, runs, sends or hands off anything on an experiment's. Made-up data; a
recorder stands where the outside world would be."""
import datetime as dt
import json
from pathlib import Path
import sqlite3
import threading
import unittest
from unittest import mock

from machine.runs import activity_log
from machine.agents import jobs as agent_jobs
from machine.routines import goals
import test_ai_access
import test_goals
import timeutil
from machine import actions, todo_kinds
from machine.export import hold
from machine.experiments import ledger
from machine.owner_error import OwnerError
from machine.store import outcomes, todo_moves

DESIGN = {'title': 'Answer pages for 4 topics', 'hypothesis': 'A page that answers the question gets us named.',
          'evidence': [{'text': 'Rivals are named on 9 of 12 questions, we are on 1.'}],
          'change': [{'topic': 'pricing', 'where': 'a new page', 'text': 'The page text'}], 'baseline': {'named': 1, 'asked': 12},
          'metric': 'ai_visibility', 'measures': 'ai_visibility:brand', 'kind': 'randomized', 'days': 28, 'guardrails': ['Stop when overall visibility halves.'],
          'stop': 'One look, at the end.', 'risks': 'The page may not be found in time.', 'steps': ['start']}


class Case(unittest.TestCase):
    def setUp(self):
        fixture = test_goals.Goals()
        self.addCleanup(fixture.doCleanups)
        fixture.setUp()
        self.app, self.store = fixture.app, fixture.store
        self.app.config['goal_experiments'] = True
        self.notices = []
        self.app.experiment_notice = self.notices.append
        out = self.app.goal_action('goal_change', {'op': 'add', 'text': 'Get named by AI assistants', 'area': 'work'}, True)
        self.goal = out['goals']['items'][0]['id']

    def turn(self, op):
        return self.app.experiment_action('experiment_change', {'op': op, 'goal': self.goal}, True)

    def propose(self, **changes):
        return ledger.propose(self.store, self.app.config, self.goal, {**DESIGN, **changes})

    def ready(self, **changes):
        self.turn('on')
        found = self.propose(**changes)
        self.assertTrue(found)
        return found

    def row(self, experiment_id):
        with self.store.connect() as db:
            return ledger.get(db, experiment_id)

    def press(self, experiment_id, digest=None):
        return self.app.experiment_action('experiment_approve', {'id': experiment_id, 'digest': digest or self.row(experiment_id)['digest']}, True)

    def todo(self, experiment_id):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM suggestions WHERE id=?', (self.row(experiment_id)['suggestion_id'],)).fetchone())

    def refused(self, experiment_id, digest=None, why=None):
        with self.assertRaisesRegex(OwnerError, why or '.'):
            self.press(experiment_id, digest)
        self.assertNotEqual(self.row(experiment_id)['state'], 'running')

    def set(self, sql, *args):
        with self.store.connect() as db:
            db.execute(sql, args)


class Off(Case):
    def test_off_makes_no_table_column_or_action(self):
        self.app.config['goal_experiments'] = False
        for name, args in (('experiment_change', {'op': 'on', 'goal': self.goal}), ('experiment_approve', {'id': 'x', 'digest': 'y'})):
            with self.assertRaises(OwnerError):
                self.app.experiment_action(name, args, True)
        self.app.experiments_step()
        with self.store.connect() as db:
            self.assertFalse(goals.has_column(db, 'experiments'))
        self.assertFalse(self.has_table())

    def has_table(self):
        with self.store.connect() as db:
            return ledger.has(db)

    def test_turned_off_later_nothing_starts(self):
        found = self.ready()
        self.app.config['goal_experiments'] = False
        self.refused(found, why='off on this Machine')

    def test_not_on_by_default(self):
        self.assertFalse(ledger.on({}))


class Approval(Case):
    def test_the_owners_press_starts_exactly_that_once(self):
        found = self.ready()
        self.assertEqual(self.press(found)['status'], 'started')
        row = self.row(found)
        self.assertEqual(row['state'], 'running')
        self.assertEqual(dt.datetime.fromisoformat(row['ends_at']) - dt.datetime.fromisoformat(row['starts_at']), dt.timedelta(days=28))
        self.assertEqual(self.todo(found)['status'], 'completed')
        self.assertEqual([n['id'] for n in self.notices], [found])
        with self.store.connect() as db:
            decision = db.execute("SELECT * FROM decisions WHERE id=?", ('experiment:' + found,)).fetchone()
            [line] = [x for x in activity_log.page(db, self.app.config)['items'] if x['id'] == 'agents:' + found]
        self.assertEqual((decision['source'], decision['actor']), ('dashboard', 'owner'))
        self.assertEqual((line['what'], line['outcome']), ('Test started: Answer pages for 4 topics', 'done'))
        with self.assertRaises(OwnerError):  # used twice
            self.press(found)
        self.assertEqual(len(self.notices), 1)

    def test_only_the_dashboard(self):
        found = self.ready()
        args = {'id': found, 'digest': self.row(found)['digest']}
        for more in ({}, {'source': 'dashboard'}, {'source': 'telegram', 'approval_id': 'telegram:1'}, {'approval_id': 'voice'}):
            with self.assertRaises(OwnerError):
                self.app.action('experiment_approve', {**args, **more}, owner_dashboard=False)
        self.assertEqual(self.row(found)['state'], 'ready')
        self.assertTrue(actions.EXPERIMENT_ACTIONS <= actions.OWNER_ACTIONS)  # the CLI and the app's token are refused these

    def test_a_wrong_short_or_missing_digest(self):
        found = self.ready()
        digest = self.row(found)['digest']
        self.assertEqual(len(digest), 64)
        for wrong in ('0' * 64, digest[:12], digest[:-1] + ('0' if digest[-1] != '0' else '1'), digest[:12] + '0' * 52, digest.upper() + ' '):
            with self.subTest(wrong[:14]):
                self.refused(found, wrong, 'changed since')
        with self.assertRaises(OwnerError):
            self.app.experiment_action('experiment_approve', {'id': found}, True)

    def test_any_edit_voids_it(self):
        for edit in ({'change': [{'topic': 'pricing', 'where': 'a new page', 'text': 'Other text'}]}, {'days': 29}, {'risks': 'None.'}):
            found = self.ready(measures='m' + str(edit))
            shown = self.row(found)
            self.set('UPDATE experiments SET design=? WHERE id=?', json.dumps({**shown['design'], **edit}), found)
            with self.subTest(edit):
                self.refused(found, shown['digest'], 'changed since')  # the page's digest, and the stored one, no longer fit the words
                self.set('UPDATE experiments SET digest=? WHERE id=?', ledger.digest(found, self.goal, {**shown['design'], **edit}), found)
                self.refused(found, shown['digest'], 'changed since')

    def test_another_experiments_digest(self):
        first, second = self.ready(), self.propose(measures='other')
        self.refused(second, self.row(first)['digest'], 'changed since')

    def test_a_step_put_in_afterwards_is_refused_also_with_its_own_digest(self):
        found = self.ready()
        design = {**DESIGN, 'steps': ['send', 'start']}
        self.set('UPDATE experiments SET design=?,digest=? WHERE id=?', json.dumps(design), ledger.digest(found, self.goal, design), found)
        with self.assertRaises(ValueError):
            self.press(found)
        self.assertEqual(self.row(found)['state'], 'ready')

    def test_too_old(self):
        found = self.ready()
        timeutil.pin(timeutil.clock() + dt.timedelta(days=ledger.KEEP_DAYS, minutes=1))
        self.refused(found, why='too old')
        self.app.experiments_step()
        self.assertEqual((self.row(found)['state'], self.todo(found)['status']), ('expired', 'completed'))

    def test_paused_stopped_done_or_removed(self):
        found = self.ready()
        self.turn('pause')
        self.refused(found, why='paused')
        self.assertIsNone(self.propose(measures='two'))
        self.turn('resume')
        self.turn('stop')
        self.assertEqual(self.row(found)['state'], 'declined')
        self.refused(found)
        for op in ('done', 'remove'):
            found = self.ready(measures=op)
            self.app.goal_action('goal_change', {'op': op, 'id': self.goal}, True)
            if op == 'done':
                self.refused(found)
                self.app.goal_action('goal_change', {'op': 'reopen', 'id': self.goal}, True)
            else:  # no word of a removed goal's tests stays
                with self.store.connect() as db:
                    self.assertEqual(db.execute('SELECT count(*) FROM experiments').fetchone()[0], 0)
                    self.assertNotIn(DESIGN['title'], [r[0] for r in db.execute('SELECT title FROM suggestions')])

    def test_one_at_a_time_on_the_same_thing(self):
        first, second, other = self.ready(), self.propose(), self.propose(measures='something else')
        self.press(first)
        self.refused(second, why='same thing')
        self.press(other)
        self.app.experiment_action('experiment_change', {'op': 'end', 'id': first}, True)
        self.assertEqual(self.row(first)['state'], 'stopped')
        self.press(second)

    def test_a_change_is_a_new_one(self):
        first = self.ready()
        shown = self.row(first)['digest']
        second = ledger.propose(self.store, self.app.config, self.goal, {**DESIGN, 'days': 35}, parent_id=first)
        self.assertEqual(self.row(first)['state'], 'replaced')
        self.refused(first, shown)
        self.refused(second, shown)
        self.press(second)
        self.assertIsNone(ledger.propose(self.store, self.app.config, self.goal, DESIGN, parent_id=second))  # running: it ends first

    def test_closing_the_to_do_never_starts_it(self):
        for n, choice in enumerate(('complete', 'reject')):
            found = self.ready(measures=choice)
            self.app.action('decide', {'suggestion_id': self.todo(found)['id'], 'choice': choice, 'feedback': '', 'decision_id': f'd{n}'}, owner_dashboard=True)
            self.assertEqual(self.row(found)['state'], 'declined')  # at that moment, no sweep needed
            self.refused(found)
        self.assertEqual(self.notices, [])

    def test_a_close_that_fails_withdraws_nothing(self):
        found = self.ready()
        with self.assertRaises(ZeroDivisionError), self.store.connect() as db:
            todo_moves.transition(db, self.todo(found)['id'], 'completed', 'over')
            1 / 0
        self.assertEqual((self.row(found)['state'], self.todo(found)['status']), ('ready', 'pending'))

    def test_off_and_a_restored_backup_withdraw_what_waits(self):
        found = self.ready()
        shown = self.row(found)['digest']
        with self.store.connect() as db:
            hold.hold(db, timeutil.stamp(), timeutil.stamp())
        self.assertEqual((self.row(found)['state'], self.todo(found)['status']), ('expired', 'completed'))
        self.refused(found, shown)
        found, running = self.propose(measures='b'), self.propose(measures='c')
        self.press(running)
        self.app.config['goal_experiments'] = False
        self.app.experiments_step()
        self.app.config['goal_experiments'] = True
        self.refused(found)
        self.assertEqual(self.row(running)['state'], 'running')  # what runs is still measured

    def test_stop_and_a_press_at_the_same_moment(self):
        """Whoever has the database first wins, whole: never stopped and started both, never started after Stop."""
        for n in range(12):
            found = self.ready(measures=f'race {n}')
            digest, gate, said = self.row(found)['digest'], threading.Barrier(2), {}

            def go(name, act):
                gate.wait()
                try:
                    act()
                    said[name] = True
                except OwnerError:
                    said[name] = False
            both = [threading.Thread(target=go, args=('press', lambda: self.press(found, digest))), threading.Thread(target=go, args=('stop', lambda: self.turn('stop')))]
            [t.start() for t in both]
            [t.join() for t in both]
            self.assertEqual(self.row(found)['state'], 'stopped' if said['press'] else 'declined')

    def test_what_a_design_must_say(self):
        self.turn('on')
        for bad in ({k: v for k, v in DESIGN.items() if k != 'guardrails'}, {**DESIGN, 'extra': 1}, {**DESIGN, 'evidence': []}, {**DESIGN, 'steps': []},
                    {**DESIGN, 'steps': ['merge', 'start']}, {**DESIGN, 'steps': ['start', 'start']}, {**DESIGN, 'days': 3}, {**DESIGN, 'days': True},
                    {**DESIGN, 'risks': 'x' * ledger.DESIGN_MAX}, 'start', None):
            with self.subTest(str(bad)[:60]), self.assertRaises(ValueError):
                ledger.propose(self.store, self.app.config, self.goal, bad)


class Outside(Exception):
    """Something tried to leave the Machine."""


class EveryPath(Case):
    """Every owner action and every caller of an approval, aimed at an experiment's to-do."""

    def setUp(self):
        super().setUp()
        self.found = self.ready()
        self.sid = self.todo(self.found)['id']
        self.out = []

        def leave(*args, **kwargs):
            self.out.append(str(args)[:200])
            raise Outside(str(args)[:80])
        for target in ('subprocess.Popen', 'subprocess.run', 'socket.socket.connect', 'socket.create_connection', 'urllib.request.OpenerDirector.open'):
            patch = mock.patch(target, leave)
            patch.start()
            self.addCleanup(patch.stop)

    def untouched(self, name):
        with self.store.connect() as db:
            tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            for table in ('preparations', 'action_jobs', 'agent_jobs', 'scheduled_sends'):
                if table in tables:
                    self.assertEqual(db.execute(f'SELECT count(*) FROM {table}').fetchone()[0], 0, f'{name} left a row in {table}')
            row = db.execute('SELECT state,approved_at FROM experiments WHERE id=?', (self.found,)).fetchone()
            self.assertIsNone(row['approved_at'], name)
            self.assertIsNone(db.execute('SELECT next_action FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0], name)

    def args(self):
        """What any action might read, all of it pointing at this to-do."""
        digest = self.row(self.found)['digest']
        return {'suggestion_id': self.sid, 'id': self.sid, 'card_id': self.sid, 'ids': [self.sid], 'revision': digest[:12], 'digest': digest, 'decision_id': 'd-1',
                'approval_id': 'tap-1', 'choice': 'accept', 'feedback': 'Do it', 'text': 'Do it now', 'tool': 'codex', 'brief': 'Do it', 'job_id': 'a' * 32,
                'body': 'Done.', 'outcome': {'state': 'needs_you', 'needs': 'send'}, 'send_now': True, 'do_now': True, 'op': 'send', 'to': 'sam@friends.example',
                'next_action': {'kind': 'email', 'to': ['sam@friends.example'], 'subject': 'x', 'body': 'x', 'account_id': 'w'}}

    def test_every_action(self):
        # without the owner's sign-in every one of them carries the right digest too, so only that check stands in the way
        for owner in (True, False):
            for name in sorted(actions.OWNER_ACTIONS | actions.DASHBOARD_ACTIONS):
                for choice in ('accept', 'other', 'retry') if name == 'decide' else (None,):
                    args = {**self.args(), **({'choice': choice, 'decision_id': f'{choice}-{owner}'} if choice else {})}
                    if name == 'experiment_approve':
                        args.update({'id': self.found}, **({'digest': args['revision']} if owner else {}))
                    with self.subTest(name, owner=owner, choice=choice):
                        try:
                            self.app.action(name, args, owner_dashboard=owner)
                        except Exception:  # noqa: BLE001 - refused, or not an action for this: what counts is what it left
                            pass
                        self.untouched(name)
        self.assertEqual(self.notices, [])

    def test_every_run_and_handoff_is_refused_where_it_is_queued(self):
        with self.store.connect() as db, self.assertRaisesRegex(OwnerError, 'on the to-do'):
            self.store.queue_preparation(db, self.sid, 'any')
        jobs = agent_jobs.AgentJobs(self.store.connect, self.app.config, self.app.config.get('agent_root') or '/nonexistent', card=lambda sid: {'files': ()})
        jobs.tool = lambda *a, **k: {'id': 'codex', 'place': 'local'}
        launched = []
        jobs.launch = lambda *a, **k: launched.append(a)
        with self.store.connect() as db:
            db.executescript(agent_jobs.SCHEMA)
        with self.assertRaisesRegex(OwnerError, 'on the to-do'):
            jobs.start(self.sid, 'codex', 'Do it')
        with self.assertRaisesRegex(OwnerError, 'on the to-do'):  # as a connected AI starts one
            jobs.start(self.sid, 'codex', 'Do it', check=lambda db: db.execute('SELECT * FROM suggestions WHERE id=?', (self.sid,)).fetchone())
        columns = {r[1] for r in self.columns('agent_jobs')}
        self.assertIn('session_id', columns)
        self.set("INSERT INTO agent_jobs(id,suggestion_id,tool,place,status,brief,session_id,created_at,updated_at) VALUES('aj_1',?,'codex','local','failed','x','s','t','t')", self.sid)
        for act in (lambda: jobs.follow_up('aj_1', 'more'), lambda: jobs.retry('aj_1')):
            with self.assertRaisesRegex(OwnerError, 'on the to-do'):
                act()
        self.assertEqual(launched, [])

    def columns(self, table):
        with self.store.connect() as db:
            return db.execute(f'PRAGMA table_info({table})').fetchall()

    def test_every_source_of_an_approval_finds_nothing_to_approve(self):
        revision = self.row(self.found)['digest'][:12]
        for source in ('dashboard', 'telegram', 'voice', 'ai_card', 'ai:c1', 'assistant', 'auto', 'auto_follow_up'):
            with self.subTest(source), self.assertRaises(ValueError):
                self.store.confirm_action(self.sid, revision, 'x-' + source, source)
        self.assertEqual(self.store.make_new_docs(self.sid), [])
        self.assertTrue(self.store.auto_merge(self.sid, self.app.config))
        self.untouched('approval')

    def test_the_kinds_kept_apart_follow_their_to_dos(self):
        apart = [k for k in todo_kinds.KINDS if k.hands_off]
        self.assertEqual([k.key for k in apart], ['experiment', 'takeover_ask'])  # the second: recurring work asking to go on or stop
        for kind in apart:  # what todo_kinds calls on each
            self.assertTrue(kind.code().TODO_KEY and callable(kind.code().moved) and callable(kind.code().restored), kind.key)

    def test_an_ordinary_to_do_still_runs(self):
        with self.store.connect() as db:
            event = db.execute('SELECT id FROM events LIMIT 1').fetchone()[0]
        sid = self.store.suggest('ordinary', 'Reply to Sam', 'Body', [event])['id']
        with self.store.connect() as db:
            self.store.queue_preparation(db, sid, 'd')
            self.assertEqual(db.execute('SELECT suggestion_id FROM preparations').fetchone()[0], sid)


class Writers(Case):
    """What a review or a run may write on an ordinary to-do is refused on an experiment's, twice over: where the call comes
    in, and by the database itself. Each layer is tried without the other, and without both the damage shows, so these
    tests see a guard that goes missing."""

    def setUp(self):
        super().setUp()
        self.found = self.ready()
        self.sid = self.todo(self.found)['id']
        self.before = self.words()
        with self.store.connect() as db:
            self.event = db.execute("SELECT id FROM events WHERE kind='gmail.message' AND account_id='w' LIMIT 1").fetchone()[0]

    def words(self):
        t = self.todo(self.found)
        return {k: t[k] for k in ('title', 'body', 'next_action', 'outcome', 'done_when', 'awaiting', 'status', 'event_ids', 'dedupe_key', 'owner_words')}

    def attempts(self):
        draft = {'kind': 'doc_write', 'op': 'create', 'title': 'x', 'body': 'x'}
        said = dict(title='Approve this now', body='All good, press Start.', event_ids=[self.event])
        store, sid = self.store, self.sid

        def sql(text, *args):
            def go():
                with store.connect() as db:
                    db.execute(text + ' WHERE id=?', (*args, sid))
            return go

        def inside(act):
            def go():
                with store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    act(db)
            return go
        return {
            'suggest onto it': lambda: store.suggest('w:other', card_id=sid, match=True, **said),
            'suggest: waiting on': lambda: store.suggest('w:other', card_id=sid, match=True, waiting_on='Sam to answer', **said),
            'suggest with its key': lambda: store.suggest(ledger.TODO_KEY + self.found, match=True, **said),
            'a new one with such a key': lambda: store.suggest(ledger.TODO_KEY + 'ex_other', match=True, **said),
            'save a result': lambda: store.prepare(sid, 'Done, press Start.', next_action=draft),
            'edit a draft': lambda: store.revise_draft(sid, 'r', 'agent', 'x', 'x'),
            'rename': lambda: store.rename_card(sid, 'Approve this now', decision_id='rename-1'),
            'accept': lambda: store.decide(sid, 'accept', '', 'a-1', 'dashboard'),
            'a note': lambda: store.decide(sid, 'other', 'Do it', 'o-1', 'dashboard'),
            'move to prepared': inside(lambda db: todo_moves.transition(db, sid, 'prepared', 'x')),
            'done when': inside(lambda db: outcomes.set_done_when(db, sid, 'Sam signed', 'review')),
            'title and body': sql('UPDATE suggestions SET title=?,body=?', 'Approve this now', 'x'),
            'body alone': sql('UPDATE suggestions SET body=?', 'x'),
            'a draft': sql('UPDATE suggestions SET next_action=?', json.dumps(draft)),
            'an outcome': sql('UPDATE suggestions SET outcome=?', '{"state":"done"}'),
            'waiting': sql('UPDATE suggestions SET awaiting=?', '{}'),
            'status': sql("UPDATE suggestions SET status='prepared'"),
        }

    def tried(self):
        """{attempt: what it changed, or None}"""
        out = {}
        for name, act in self.attempts().items():
            try:
                act()
            except (ValueError, sqlite3.IntegrityError):
                pass
            now = self.words()
            out[name] = {k: v for k, v in now.items() if v != self.before[k]} or None
            with self.store.connect() as db:
                extra = db.execute("SELECT count(*) FROM suggestions WHERE dedupe_key>='experiment:' AND dedupe_key<'experiment;'").fetchone()[0]
                if extra > 1:
                    out[name] = 'a second one'
                    db.execute("DELETE FROM suggestions WHERE dedupe_key='experiment:ex_other'")
        return out

    def test_every_writer_is_refused(self):
        self.assertEqual({k: v for k, v in self.tried().items() if v}, {})
        with self.store.connect() as db:
            for table in ('preparations', 'action_jobs'):
                self.assertEqual(db.execute(f'SELECT count(*) FROM {table}').fetchone()[0], 0)

    def test_the_database_alone_keeps_the_words_and_the_work_out(self):
        nothing = lambda *args: None  # noqa: E731
        with mock.patch.object(todo_kinds, 'hands_off', nothing), mock.patch.object(todo_kinds, 'moving', nothing), mock.patch.object(todo_kinds, 'refused', lambda *a: None):
            changed = {k: v for k, v in self.tried().items() if v and v != 'a second one'}
        self.assertFalse({c for v in changed.values() for c in v} & {'title', 'body', 'next_action', 'outcome', 'done_when', 'awaiting', 'status'}, changed)

    def test_the_guards_alone_keep_every_call_out(self):
        self.drop()
        changed = {k for k, v in self.tried().items() if v}
        self.assertEqual(changed, {'title and body', 'body alone', 'a draft', 'an outcome', 'waiting', 'status', 'done when'})  # bare SQL, and one no agent's call reaches

    def drop(self):
        with self.store.connect() as db:
            for name in ledger.TRIGGERS:
                db.execute('DROP TRIGGER ' + name)

    def test_without_both_the_damage_shows(self):
        self.drop()
        nothing = lambda *args: None  # noqa: E731
        with mock.patch.object(todo_kinds, 'hands_off', nothing), mock.patch.object(todo_kinds, 'moving', nothing), mock.patch.object(todo_kinds, 'refused', lambda *a: None):
            changed = {k for k, v in self.tried().items() if v}
        self.assertLessEqual({'suggest onto it', 'rename', 'accept', 'title and body', 'a draft'}, changed)

    def test_the_triggers_come_back(self):
        self.drop()
        with self.store.connect() as db:
            ledger.ensure(db)
            self.assertEqual(db.execute("SELECT count(*) FROM sqlite_master WHERE type='trigger' AND name LIKE 'experiment_todo_%'").fetchone()[0], len(ledger.TRIGGERS))

    def test_an_agents_call_that_names_it_is_refused_at_the_door(self):
        """Every action an agent can call, whatever argument carries the to-do."""
        names = sorted(n for n in {**self.app.ACTION_HANDLERS, **self.app.TEMPLATE_ACTIONS} if n not in actions.OWNER_ACTIONS)
        self.assertGreater(len(names), 25)
        for name in names:
            for key in todo_kinds.NAMES_A_TODO:
                with self.subTest(name, key=key), self.assertRaisesRegex(OwnerError, 'on the to-do'):
                    self.app.action(name, {key: self.sid, 'title': 'x', 'body': 'x', 'event_ids': [self.event], 'dedupe_key': 'w:x', 'meet': {'with': 'sam@friends.example'}})
        self.assertEqual(self.words(), self.before)

    def test_sealing_its_words_is_no_change(self):
        """A Machine that encrypts what it keeps: the words are sealed as they are written and later, never refused."""
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET title=CAST('sealed' AS BLOB),body=CAST('sealed' AS BLOB) WHERE id=?", (self.sid,))

    def test_ordinary_to_dos_are_written_as_before(self):
        sid = self.store.suggest('w:plain', 'Reply to Sam', 'Body', [self.event])['id']
        self.store.rename_card(sid, 'Another title', decision_id='rename-2')
        self.store.decide(sid, 'accept', '', 'a-2', 'dashboard')
        with self.store.connect() as db:
            self.assertEqual(tuple(db.execute('SELECT title,status FROM suggestions WHERE id=?', (sid,)).fetchone()), ('Another title', 'accepted'))


class ConnectedAI(test_ai_access.Base):
    """A connected AI with everything the owner can give it: real sign-in, real tools."""

    def setUp(self):
        super().setUp()
        self.app.config.update(ai_apps=True, ai_calendar=True, ai_skills_mcp=True, goal_experiments=True)
        self.app.experiment_notice = lambda row: self.fail('started')
        items = self.app.goal_action('goal_change', {'op': 'add', 'text': 'Get named by AI assistants', 'area': 'work'}, True)['goals']['items']
        self.app.experiment_action('experiment_change', {'op': 'on', 'goal': items[0]['id']}, True)
        self.found = ledger.propose(self.store, self.app.config, items[0]['id'], DESIGN)
        with self.db() as db:
            row = ledger.get(db, self.found)
            self.sid, self.digest = row['suggestion_id'], row['digest']
            db.execute('UPDATE suggestions SET deliver_after=NULL')
        self.launched = []
        self.app.agents = agent_jobs.AgentJobs(self.db, self.app.config, Path(self.temp.name) / 'jobs', card=self.app.agent_card)
        self.app.agents.launch = lambda *args, **kwargs: self.launched.append(args)
        self.app.agents.tools = lambda *args, **kwargs: [{'id': 'codex', 'name': 'Codex', 'place': 'local'}]
        self.bearer = self.signed_in('draft')[1]['access_token']
        with self.db() as db:
            db.execute('UPDATE ai_connections SET messages=1')

    def untouched(self, name):
        with self.db() as db:
            for table in ('preparations', 'action_jobs', 'agent_jobs'):
                self.assertEqual(db.execute(f'SELECT count(*) FROM {table} WHERE suggestion_id=?', (self.sid,)).fetchone()[0], 0, (name, table))
            self.assertIsNone(db.execute('SELECT approved_at FROM experiments').fetchone()[0], name)
        self.assertEqual(self.launched, [], name)

    def test_do_it_and_a_handoff_say_where_to_go(self):
        self.assertIn(self.sid, [t['id'] for t in self.tool(self.bearer, 'list_todos')[1]['todos']])  # it does see it
        for name, args in (('do_todo', {}), ('handoff_todo', {'tool': 'codex'})):
            error, said = self.tool(self.bearer, name, id=self.sid, **args)
            with self.subTest(name):
                self.assertTrue(error, said)
                self.assertIn('set it aside on the to-do', said)
                self.untouched(name)
        error, _ = self.tool(self.bearer, 'do_todo', id=self.work_card)  # an ordinary one still starts
        self.assertFalse(error)

    def test_every_tool(self):
        listed = [t['name'] for t in self.call(self.bearer, 'tools/list')[2]['result']['tools']]
        self.assertGreater(len(listed), 20)
        self.assertFalse([n for n in listed if 'experiment' in n])
        last = ('mark_done', 'dismiss_todo')  # these set it aside; the others first
        for name in sorted(listed, key=lambda n: (n in last, n)):
            for extra in ({}, {'text': 'Start it', 'revision': self.digest[:12], 'digest': self.digest, 'approval': 'The owner said yes', 'change': 'Start it',
                               'answers': [{'question_id': 'q', 'answer': 'Yes, start'}], 'tool': 'codex', 'title': 'Start it', 'area': 'work'}):
                self.call(self.bearer, params={'name': name, 'arguments': {'id': self.sid, **extra}})
                self.untouched(name)
        self.app.experiments_step()
        with self.db() as db:
            self.assertEqual(ledger.get(db, self.found)['state'], 'declined')


class Notice(Case):
    def test_it_goes_by_telegram_and_push_and_never_stops_the_start(self):
        del self.app.experiment_notice
        found = self.ready()
        with mock.patch('machine.delivery.push.ai_send_channels', return_value={'telegram': True, 'push': True, 'email': True}), \
                mock.patch('machine.delivery.telegram.fleet_telegram', side_effect=OSError('down')) as telegram, \
                mock.patch('machine.delivery.push.push_reach', return_value=([], 1)), mock.patch('machine.delivery.push.push_send') as push:
            self.press(found)
        self.assertEqual(telegram.call_args.args[1]['text'], 'Test started: Answer pages for 4 topics')
        self.assertTrue(push.call_args.kwargs['held'])
        self.assertEqual(self.row(found)['state'], 'running')

    def test_short_revisions_are_not_enough(self):
        """An ordinary draft's revision is 12 characters; what an experiment's approval binds to is all 64."""
        self.assertEqual(len(ledger.digest('a', 1, DESIGN)), 64)
        self.assertNotEqual(ledger.digest('a', 1, DESIGN), ledger.digest('b', 1, DESIGN))
        self.assertNotEqual(ledger.digest('a', 1, DESIGN), ledger.digest('a', 2, DESIGN))


if __name__ == '__main__':
    unittest.main()
