"""What the proactive work keeps before it is a to-do (machine/store/findings.py, and the tables of the two finders beside it): every flag off,
nothing runs, and a deletion reaches it. Made-up data, no model, no send."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import machine.main as machine_main
import timeutil
from seams import patch_everywhere
from machine import feature_flags, steps_apart
from machine.routines import defaults, discoveries, finding_steps, opportunities
from machine.store import findings

AT = '2026-12-01T09:00:00+00:00'


class Base(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite', protect=True)  # as on a real Machine: SQL sees no text

    def message(self, db, n):
        return db.execute('INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) '
                          "VALUES('work',?,'gmail.message',?,'Quote','Please send it','{}',?,?)", (f'm{n}', AT, f'h{n}', AT)).lastrowid

    def finding(self, db, name, state, *events):
        db.execute("INSERT INTO findings(id,maker,vein,area,matter,state,text,found_at) VALUES(?,'look_further','asked','work',?,?,'{}',?)", (name, name, state, AT))
        db.executemany('INSERT INTO finding_events(finding_id,event_id) VALUES(?,?)', [(name, e) for e in events])

    def rows(self, db, sql):
        return [tuple(r) for r in db.execute(sql)]


class Off(unittest.TestCase):
    def test_every_flag_is_off_and_no_finder_gets_a_turn(self):
        self.assertEqual([f for f in (findings.FLAG, *findings.FLAGS) if feature_flags.on({}, f)], [])
        finding_steps.step(mock.Mock(spec=['config'], config={}))  # a call of any method would fail

    def test_a_finder_gets_its_turn_with_its_flag_and_one_that_fails_stops_no_other(self):
        app = mock.Mock(config={f: True for f in findings.FLAGS})
        app.consequences_step.side_effect = ValueError
        with self.assertLogs('personal-assistant', 'WARNING'):
            finding_steps.step(app)
        app.look_further_step.assert_called_once_with()
        app.takeover_step.assert_called_once_with()
        self.assertEqual({flag for flag, _ in finding_steps.TURNS}, {*findings.FLAGS, 'lookups_again'})  # that one offers a routine, no finding

    def test_the_app_has_each_step(self):
        for _, name in finding_steps.TURNS:
            self.assertTrue(callable(getattr(machine_main.App, name)), name)


class OnTheTodo(Base):
    def test_only_a_to_do_made_from_a_finding_is_told_to_agree_to_nothing(self):
        from machine.app import prep_reads
        with self.store.connect() as db:
            event = self.message(db, 1)
        with self.store.connect() as db:
            ids = [self.store.suggest(f'k{n}', f'Answer {n}', 'They asked', [event], _db=db, match=False)['id'] for n in range(2)]
            self.finding(db, 'f', 'shown', event)
            db.execute("UPDATE findings SET suggestion_id=?,shown_at=? WHERE id='f'", (ids[0], AT))
        with self.store.connect() as db:
            self.assertEqual(findings.made(db, ids), {ids[0]})
            self.assertEqual([prep_reads.FOUND in prep_reads.review_brief(db, i) for i in ids], [True, False])
            db.execute("UPDATE findings SET shown_at=NULL")  # it only joined a to-do that was there
            self.assertEqual(findings.made(db, ids), set())

    def test_it_says_itself_how_long_it_was_quiet(self):
        from machine.todos import gap_note
        for unsynced, kept in (([], {'other'}), (['WhatsApp'], {'found', 'other'})):
            cards = [{'id': i, 'status': 'prepared', 'people': [{'id': 'p'}]} for i in ('found', 'other')]
            lines = mock.Mock()
            lines.of.return_value = {'days': 38, 'channel': 'email', 'unsynced': unsynced}
            with self.subTest(unsynced=unsynced), self.store.connect() as db, mock.patch.object(gap_note, 'Lines', return_value=lines), \
                    mock.patch.object(findings, 'made', return_value={'found'}), mock.patch('machine.store.views.recurring.annotate'), \
                    mock.patch('machine.store.views.priority.annotate'), \
                    mock.patch('machine.store.views.still_needed.annotate'), mock.patch('machine.store.views.still_needed.older'):
                self.store._card_clock(db, cards)
            self.assertEqual({c['id'] for c in cards if 'gap' in c}, kept)


class Deleting(Base):
    def test_a_message_that_goes_takes_what_rested_on_it(self):
        for how in ('UPDATE events SET deleted=1 WHERE id=?', 'DELETE FROM events WHERE id=?'):
            with self.subTest(how=how), self.store.connect() as db:
                db.execute('DELETE FROM findings')
                one, two = self.message(db, how + '1'), self.message(db, how + '2')
                self.finding(db, 'waits', 'waiting', one, two)
                self.finding(db, 'shown', 'shown', one, two)
                self.finding(db, 'alone', 'shown', one)
                self.finding(db, 'other', 'waiting', two)
                db.executemany("INSERT INTO finding_parts(id,finding_id,n,text,sure,event_id,at) VALUES(?,'shown',?,'x','certain',?,?)", [('a', 1, one, AT), ('b', 2, two, AT)])
                db.execute(how, (one,))
                self.assertEqual(self.rows(db, 'SELECT id,text FROM findings ORDER BY id'), [('other', '{}'), ('shown', None)])
                self.assertEqual(self.rows(db, 'SELECT finding_id,event_id FROM finding_events ORDER BY finding_id'), [('other', two), ('shown', two)])
                self.assertEqual(self.rows(db, 'SELECT n FROM finding_parts'), [(2,)])
                db.execute("DELETE FROM findings WHERE id='shown'")
                self.assertEqual(self.rows(db, 'SELECT n FROM finding_parts'), [])

    def test_a_kind_of_work_forgets_what_it_learned_from_a_message_that_goes_and_not_what_only_grew_old(self):
        with self.store.connect() as db:
            one, two, old = (self.message(db, n) for n in range(3))
            db.execute("INSERT INTO work_kinds(id,area,label,procedure,state,first_at,last_at) VALUES('k','work','Quotes','How','new',?,?)", (AT, AT))
            for e in (one, two, old):
                db.execute("INSERT INTO time_drain_times(ref,key,kind,account_id,at,event_id) VALUES(?,'x','chase','work',?,?)", (f'e:{e}', AT, e))
                db.execute("INSERT INTO work_kind_items(ref,kind_id) VALUES(?,'k')", (f'e:{e}',))
            db.execute('DELETE FROM time_drain_times WHERE event_id=?', (old,))
            self.assertEqual(self.rows(db, 'SELECT label,procedure FROM work_kinds'), [('Quotes', 'How')])
            self.assertEqual(self.rows(db, 'SELECT count(*) FROM work_kind_items'), [(2,)])
            db.execute('DELETE FROM events WHERE id=?', (one,))
            self.assertEqual(self.rows(db, 'SELECT label,procedure FROM work_kinds'), [('Quotes', None)])
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (two,))
            self.assertEqual(self.rows(db, 'SELECT label FROM work_kinds') + self.rows(db, 'SELECT ref FROM work_kind_items'), [])


class Kept(Base):
    """Doubles, noes, room, the purse and the one way to a to-do, without any model."""
    TEXT = {'title': 'Send Nora the contract', 'why': 'Nora said yes on October 14.', 'step': 'Reply with it.', 'line': 'Nora still waits for the contract.'}

    def setUp(self):
        super().setUp()
        self.time = '2026-12-01T09:00:00+00:00'
        clock = patch_everywhere(timeutil, 'now', side_effect=lambda: self.time)
        clock.start()
        self.addCleanup(clock.stop)
        self.app = mock.Mock(store=self.store, config={})

    def mail(self, db, n, thread='t', at=AT, kind='gmail.message'):
        meta = {'thread_id': thread, 'from': 'nora@client.example'} if kind == 'gmail.message' else {'chat_id': thread, 'sender_name': 'Nora'}
        return db.execute('INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at,history) '
                          "VALUES('work',?,?,?,'Quote','Please send it',?,?,?,1)", (f'm{n}', kind, at, json.dumps(meta), f'h{n}', at)).lastrowid

    def found(self, db, *events, vein='asked', maker='look_further', value=2, **more):
        return findings.add(db, maker, vein, 'work', self.TEXT, events, value, True, **more)

    def shown(self, n, **more):
        with self.store.connect() as db:
            fid = self.found(db, self.mail(db, n, f't{n}'), **more)
            if fid:
                findings.looked(db, fid, True, 2, True)
        return fid and findings.show(self.app, fid, f'look_further:{n}')

    def say(self, todo, choice):
        self.store.decide(todo, choice, '', f'{todo}-{choice}-{self.time}', 'dashboard')

    def test_a_finding_becomes_one_quiet_to_do_and_never_a_second_for_its_thread(self):
        with self.store.connect() as db:
            one = self.mail(db, 1)
            fid = self.found(db, one)
            self.assertIsNone(self.found(db, one))
            self.assertIsNone(self.found(db, self.mail(db, 2)))  # the same thread
        self.assertIsNone(findings.show(self.app, fid, 'k'))  # nobody checked it yet
        with self.store.connect() as db:
            findings.looked(db, fid, True, 3, True, text={'line': 'Nora waits.'})
        todo = findings.show(self.app, fid, 'k')
        self.assertIsNone(findings.show(self.app, fid, 'k'))
        with self.store.connect() as db:
            self.assertEqual(self.rows(db, 'SELECT title,body FROM suggestions'), [('Send Nora the contract', 'Nora said yes on October 14.\nReply with it.')])
            self.assertEqual(self.rows(db, 'SELECT status FROM deliveries'), [('not_sent',)])
            self.assertEqual((findings.line(db, todo), findings.unasked(db, todo)), ('Nora waits.', True))
            self.assertIsNone(self.found(db, self.mail(db, 3, at='2026-12-01T10:00:00+00:00')))  # the owner has it in front of them
        self.say(todo, 'accept')
        with self.store.connect() as db:
            self.assertFalse(findings.unasked(db, todo))

    def test_an_open_to_do_of_another_feature_gets_the_messages(self):
        with self.store.connect() as db:
            one, two = self.mail(db, 1), self.mail(db, 2)
        other = self.store.suggest('review:x', 'Contract for Nora', 'She asked.', [one])['id']
        with self.store.connect() as db:
            self.assertEqual([(k['what'], k['id'], k['same']) for k in findings.known(db, 'work', [two])], [('todo', other, 'conversation')])
            fid = self.found(db, two)
            findings.looked(db, fid, True, 2, True)
        self.assertEqual(findings.show(self.app, fid, 'k'), other)
        with self.store.connect() as db:
            self.assertEqual(self.rows(db, 'SELECT title,body FROM suggestions'), [('Contract for Nora', 'She asked.')])
            self.assertEqual(set(json.loads(self.rows(db, 'SELECT event_ids FROM suggestions')[0][0])), {one, two})
            self.assertEqual(self.rows(db, 'SELECT state,reason,text FROM findings'), [('dropped', 'has_todo', None)])

    def test_work_and_personal_never_share_a_to_do_or_its_words(self):
        accounts = [{'id': 'work', 'boundary': 'work:Acme', 'service': 'gmail'}, {'id': 'home', 'boundary': 'personal', 'service': 'gmail'}]
        self.store.accounts = accounts
        for n, (mine, other) in enumerate((('work', 'personal'), ('personal', 'work'))):
            with self.store.connect() as db:
                one, two, three = (self.mail(db, 10 * n + k, f'area{n}{k // 3}') for k in (1, 2, 3))  # one and two are in one conversation
            there = self.store.suggest(f'review:{n}', f'A {other} matter', 'She asked.', [one], **({'personal': True} if other == 'personal' else {'company': 'work:Acme'}))['id']
            with self.subTest(finding=mine), self.store.connect() as db:
                self.assertEqual([k['id'] for k in findings.known(db, mine, [two])], [])  # nothing of it for the judge to read
                self.assertEqual([(k['id'], k['area']) for k in findings.known(db, None, [two])], [(there, other)])
                db.execute('UPDATE events SET side=? WHERE id IN (?,?)', (mine, two, three))
                joins, own = (findings.add(db, 'look_further', 'asked', mine, self.TEXT, [e], 2, True) for e in (two, three))
                for fid in (joins, own):
                    findings.looked(db, fid, True, 2, True)
            self.assertIsNone(findings.show(self.app, joins, f'k{n}'))
            made = findings.show(self.app, own, f'own{n}')
            with self.store.connect() as db:
                self.assertEqual(json.loads(db.execute('SELECT event_ids FROM suggestions WHERE id=?', (there,)).fetchone()[0]), [one])
                self.assertEqual(tuple(db.execute('SELECT state,reason FROM findings WHERE id=?', (joins,)).fetchone()), ('dropped', 'has_todo'))
                self.assertEqual(db.execute('SELECT area FROM suggestions WHERE id=?', (made,)).fetchone()[0], {'work': 'work:Acme', 'personal': 'personal'}[mine])
            self.time = f'2026-12-0{n + 2}T10:00:00+00:00'

    def test_four_changes_wait_for_the_owner_at_most(self):
        todos = []
        for n in range(6):
            self.time = f'2026-12-{n // 2 * 2 + 1:02}T09:00:00+00:00'
            todos.append(self.shown(n, maker='consequences', vein='changed', matter=f'change {n}'))
        self.assertEqual([bool(t) for t in todos], [True] * 4 + [False] * 2)
        self.say(todos[0], 'accept')
        self.assertTrue(self.shown(7, maker='consequences', vein='changed', matter='change 7'))

    def test_what_follows_from_a_change_hangs_on_the_to_do_that_was_there_and_counts_nowhere(self):
        with self.store.connect() as db:
            one = self.mail(db, 1)
        other = self.store.suggest('review:x', 'Contract for Nora', 'She asked.', [one])['id']
        with self.store.connect() as db:
            fid = self.found(db, self.mail(db, 2), maker='consequences', vein='changed')
            findings.keep_parts(db, fid, [{'text': {'who': 'Hotel Alba'}, 'sure': 'certain'}])
            findings.looked(db, fid, True, 2, True, text={'line': 'The hotel does not know yet.'})
            before = findings.room(db, 'consequences', self.time)
        self.assertEqual(findings.show(self.app, fid, 'k'), other)
        with self.store.connect() as db:
            self.assertEqual(self.rows(db, 'SELECT state,shown_at,suggestion_id,reason FROM findings'), [('shown', None, other, None)])
            self.assertEqual([p['text'] for p in findings.parts(db, other)], [{'who': 'Hotel Alba'}])
            self.assertEqual((findings.line(db, other), findings.unasked(db, other)), ('The hotel does not know yet.', False))
            self.assertEqual(findings.room(db, 'consequences', self.time), before)
        self.say(other, 'reject')
        with self.store.connect() as db:
            findings.settle(db)
            self.assertEqual(self.rows(db, 'SELECT state,noes FROM findings'), [('resting', 1)])
            self.assertIsNone(findings.state(db, 'consequences', 'noes:changed'))  # the no was to the other to-do

    def test_a_chat_holds_many_matters_so_only_the_same_message_is_the_same_one(self):
        with self.store.connect() as db:
            one, two = self.mail(db, 1, 'chat', kind='whatsapp.message'), self.mail(db, 2, 'chat', kind='whatsapp.message')
        self.store.suggest('review:x', 'Bring the ladder', 'For Saturday.', [one])
        with self.store.connect() as db:
            self.assertEqual(findings.known(db, 'work', [two]), [])
            self.assertTrue(self.found(db, two))

    def test_what_is_done_or_refused_comes_back_only_with_something_newer_and_after_two_noes_never(self):
        todo = self.shown(1)
        self.time = '2026-12-02T09:00:00+00:00'
        self.say(todo, 'reject')
        with self.store.connect() as db:
            self.assertIsNone(self.found(db, self.mail(db, 'old', 't1', '2026-11-20T09:00:00+00:00')))  # older mail, only now brought in
            self.assertEqual(self.rows(db, 'SELECT state,noes,reason FROM findings'), [('resting', 1, 'not_needed')])
            self.time = '2026-12-09T09:00:00+00:00'
            fid = self.found(db, self.mail(db, 'new', 't1', '2026-12-08T09:00:00+00:00'))
            self.assertEqual(self.rows(db, 'SELECT id,state,noes FROM findings'), [(fid, 'found', 1)])
            findings.looked(db, fid, True, 2, True)
        again = findings.show(self.app, fid, 'look_further:1b')
        self.say(again, 'reject')
        with self.store.connect() as db:
            self.time = '2026-12-20T09:00:00+00:00'
            self.assertIsNone(self.found(db, self.mail(db, 'newer', 't1', '2026-12-19T09:00:00+00:00')))
        with self.store.connect() as db:  # a to-do the owner finished, of any feature
            done = self.mail(db, 'd', 'done', '2026-12-01T08:00:00+00:00')
        other = self.store.suggest('review:d', 'Done thing', 'Done.', [done])['id']
        self.say(other, 'complete')
        with self.store.connect() as db:
            self.assertIsNone(self.found(db, self.mail(db, 'd2', 'done', '2026-12-02T08:00:00+00:00')))
            self.assertTrue(self.found(db, self.mail(db, 'd3', 'done', '2026-12-21T08:00:00+00:00')))

    def test_a_no_of_the_gate_keeps_a_code_and_no_words(self):
        with self.store.connect() as db:
            fid = self.found(db, self.mail(db, 1))
            findings.looked(db, fid, False, reason='over', tokens=900)
            self.assertEqual(self.rows(db, 'SELECT state,reason,text,tokens FROM findings'), [('dropped', 'over', None, 900)])
            self.assertIsNone(self.found(db, self.mail(db, 2)))

    def test_three_noes_in_a_row_rest_a_vein_and_an_undo_takes_one_back(self):
        last = None
        for n in range(3):
            self.time = f'2026-12-0{n + 1}T{9 + n:02}:00:00+00:00'
            last = self.shown(n) or self.fail(n)
            self.say(last, 'reject')
        with self.store.connect() as db:
            self.assertIsNone(self.found(db, self.mail(db, 'x', 'x')))
            self.assertTrue(self.found(db, self.mail(db, 'y', 'y'), vein='promised'))
        self.say(last, 'undo')
        with self.store.connect() as db:
            self.assertTrue(self.found(db, self.mail(db, 'z', 'z')))
            self.assertEqual(self.rows(db, "SELECT noes,state FROM findings WHERE suggestion_id='" + last + "'"), [(0, 'shown')])
        self.time = '2026-12-03T12:00:00+00:00'
        self.say(last, 'reject')
        with self.store.connect() as db:
            findings.settle(db)
            self.assertTrue(findings.resting(db, 'look_further', 'asked'))
            self.time = '2027-03-10T09:00:00+00:00'
            self.assertFalse(findings.resting(db, 'look_further', 'asked'))

    def test_three_the_first_day_then_one_a_day_and_four_a_week_and_none_while_three_wait(self):
        todos = [self.shown(n) for n in range(5)]
        self.assertEqual([bool(t) for t in todos], [True, True, True, False, False])
        self.time = '2026-12-03T09:00:00+00:00'
        self.assertIsNone(self.shown(10))  # three wait for the owner
        for todo in todos[:3]:
            self.say(todo, 'accept')
        self.assertTrue(self.shown(11))
        self.assertIsNone(self.shown(12))  # one a day
        self.time = '2026-12-05T09:00:00+00:00'
        self.assertIsNone(self.shown(13))  # four this week
        with self.store.connect() as db:
            self.assertEqual(findings.room(db, 'consequences', self.time), 2)
            self.time = '2026-12-12T09:00:00+00:00'
            self.assertEqual((findings.room(db, 'look_further', self.time), findings.room(db, 'takeover', self.time)), (1, 1))
            opportunities.ensure(db)
            db.executemany("INSERT INTO opportunity_items(suggestion_id,threads,created_at) VALUES(?,'[]',?)", [(f's{n}', self.time) for n in range(4)])
            self.assertEqual(findings.room(db, 'look_further', self.time), 0)  # the others' to-dos count

    def test_the_weekly_routines_see_them_for_everybody_and_leave_one_matter_alone(self):
        todo = self.shown(1)
        with self.store.connect() as db:
            opportunities.ensure(db)
            discoveries.ensure(db)
            now = dt.datetime.fromisoformat(self.time)
            self.assertEqual((defaults.week_left(db, now), defaults.week_left(db, now, True)), (None, 3))
            one, two, other = self.mail(db, 'a', 't1'), self.mail(db, 'b', 't1'), self.mail(db, 'c', 'else')
            self.assertEqual([findings.covered(db, ids) for ids in ([one, two], [one, other], [other])], [True, False, False])
        self.say(todo, 'reject')
        with self.store.connect() as db:
            findings.settle(db)
            self.assertTrue(findings.covered(db, [one, two]))
            self.assertFalse(findings.covered(db, [one, self.mail(db, 'd', 't1', '2026-12-09T09:00:00+00:00')]))

    def test_a_judgment_of_over_a_week_ago_is_made_again_first(self):
        with self.store.connect() as db:
            fid = self.found(db, self.mail(db, 1))
            findings.looked(db, fid, True, 2, True)
        self.time = '2026-12-09T09:00:00+00:00'
        self.assertIsNone(findings.show(self.app, fid, 'k'))

    def test_a_write_cut_off_halfway_leaves_nothing_and_the_next_one_makes_one(self):
        with self.store.connect() as db:
            fid = self.found(db, self.mail(db, 1))
            findings.looked(db, fid, True, 2, True)
        suggest = self.store.suggest

        def cut(*args, **more):
            suggest(*args, **more)
            raise KeyboardInterrupt
        with mock.patch.object(self.store, 'suggest', cut), self.assertRaises(KeyboardInterrupt):
            findings.show(self.app, fid, 'k')
        with self.store.connect() as db:
            self.assertEqual(self.rows(db, 'SELECT count(*) FROM suggestions'), [(0,)])
        self.assertTrue(findings.show(self.app, fid, 'k'))

    def test_the_best_goes_first(self):
        with self.store.connect() as db:
            ids = {}
            for name, value, due, tie in (('plain', 2, None, False), ('tie', 2, None, True), ('due', 2, '2026-12-05', False), ('big', 3, '2026-12-05', True)):
                ids[name] = self.found(db, self.mail(db, name, name), value=value, due=due, tie=tie)
                findings.looked(db, ids[name], True, value, True)
            self.assertEqual(findings.best(db), [ids[n] for n in ('big', 'due', 'tie', 'plain')])
            findings.looked(db, ids['plain'], True, 2, True, text={'ready': True, 'due': None})
            ids['bigger'] = self.found(db, self.mail(db, 'bigger', 'bigger'), value=3)
            findings.looked(db, ids['bigger'], True, 3, True, text={'ready': False})
            self.assertLess(findings.best(db).index(ids['bigger']), findings.best(db).index(ids['plain']))  # finished counts at the same value only
            ids['unready'] = self.found(db, self.mail(db, 'unready', 'unready'), value=2)
            findings.looked(db, ids['unready'], True, 2, True, text={'ready': False})
            self.assertLess(findings.best(db).index(ids['plain']), findings.best(db).index(ids['unready']))

    def test_the_purse_is_one_for_the_month_and_says_when_it_is_empty(self):
        included = {'openclaw_config': '/nowhere'}
        with mock.patch('models.included', return_value=True), self.store.connect() as db:
            self.assertEqual(findings.left(db, included), 2.0)
            self.assertEqual(findings.spend(db, included, 1_000_000, 100_000, 'machine/gpt-6-terra'), 1.5)
            self.assertEqual(findings.spend(db, included, 1_000_000, 200_000, 'machine/gpt-6-luna'), 0.2)
            self.assertAlmostEqual(findings.left(db, included), 0.3)
            findings.spend(db, included, 1_000_000, 0, 'machine/gpt-6-terra')
            self.assertEqual(findings.left(db, included), 0)
            self.time = '2027-01-01T00:00:00+00:00'
            self.assertEqual(findings.left(db, included), 2.0)
        with mock.patch('machine.admin.cost.free', return_value=True), self.store.connect() as db:
            self.assertEqual((findings.spend(db, {}, 10**9, 10**9, 'x/y'), findings.left(db, {})), (0, float('inf')))

    def test_two_at_once_never_share_the_last_of_the_purse(self):
        included, model = {'openclaw_config': '/nowhere'}, 'machine/gpt-6-terra'
        with mock.patch('models.included', return_value=True), self.store.connect() as db:
            held = findings.reserve(db, included, 1_000_000, 50_000, model)
            self.assertEqual(held, 1.25)
            self.assertIsNone(findings.reserve(db, included, 1_000_000, 50_000, model))
            self.assertEqual(findings.left(db, included), 0.75)  # a refused one takes nothing
            findings.spend(db, included, 500_000, 0, model, held=held)
            self.assertAlmostEqual(findings.left(db, included), 1.5)
        with mock.patch('machine.admin.cost.free', return_value=True), self.store.connect() as db:
            self.assertEqual(findings.reserve(db, {}, 10**9, 10**9, 'x/y'), 0)

    def test_a_part_keeps_its_id_and_state_when_a_new_look_moves_it(self):
        with self.store.connect() as db:
            fid = self.found(db, self.mail(db, 1))
            part = lambda text, pid=None: {'id': pid, 'text': {'what': text}, 'sure': 'certain', 'event_id': None, 'ref': 'event:1'}  # noqa: E731
            hotel, car, nora = findings.keep_parts(db, fid, [part('hotel'), part('car'), part('nora')])
            self.assertTrue(findings.part_state(db, hotel, 'sent'))
            self.assertFalse(findings.part_state(db, hotel, 'sent'))
            findings.looked(db, fid, True, 2, True)
        todo = findings.show(self.app, fid, 'k')
        self.assertTrue(findings.skip_part(self.app, car))
        self.assertFalse(findings.skip_part(self.app, hotel))  # it was sent: nothing takes that back
        self.assertFalse(findings.skip_part(self.app, 'none'))
        with self.store.connect() as db:
            new = findings.keep_parts(db, fid, [part('school'), part('nora later', nora)])
            self.assertEqual([(p['id'], p['text']['what'], p['state']) for p in findings.parts(db, todo)],
                             [(new[0], 'school', 'open'), (nora, 'nora later', 'open'), (hotel, 'hotel', 'sent'), (car, 'car', 'skipped')])
            self.assertEqual(self.rows(db, "SELECT id,revision FROM finding_parts WHERE revision>1"), [(nora, 2)])

    def test_the_night_forgets_old_noes_and_what_never_got_its_turn(self):
        with self.store.connect() as db:
            no, yes, late = (self.found(db, self.mail(db, n, str(n))) for n in range(3))
            findings.looked(db, no, False, reason='over')
            self.time = '2027-01-15T09:00:00+00:00'
            late = self.found(db, self.mail(db, 9, '9'))
            self.time = '2027-02-20T09:00:00+00:00'
            findings.prune(db)
            self.assertEqual({r[0] for r in self.rows(db, 'SELECT id FROM findings')}, {no, late})
            self.time = '2028-02-20T09:00:00+00:00'
            findings.prune(db)
            self.assertEqual(self.rows(db, 'SELECT id FROM findings') + self.rows(db, 'SELECT finding_id FROM finding_events'), [])


class Agreed(Base):
    def test_an_empty_machine_has_nothing_and_says_so(self):
        with self.store.connect() as db:
            self.assertEqual((findings.known(db, 'work', [1]), findings.add(db, 'look_further', 'asked', 'work', {}, [1], 2, True),
                              findings.room(db, 'look_further', AT), findings.best(db), findings.parts(db, 'x'), findings.line(db, 'x'), findings.unasked(db, 'x')),
                             ([], None, 3, [], [], None, False))

    def test_a_finders_reading_has_a_process_of_its_own(self):
        given = {'look_further': ('work', 'work', '2026-01-01T00:00:00+00:00', '2027-01-01T00:00:00+00:00', None, {'addresses': [], 'slack': []}, '2027-01-01'), 'unused': ([], '2027-01-01')}
        for name in steps_apart.FINDERS:
            self.assertEqual(steps_apart.finder(self.store, name, *given.get(name, ())), {'look_further': {'picked': [], 'rows': 0, 'before': None}, 'unused': []}.get(name, {}))


if __name__ == '__main__':
    unittest.main()
