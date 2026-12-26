"""What quotes a message that went is cleared even when the app stops in between (machine/runs/quotes_left.py): the app is killed at
every step after the page that removed the message, for a message deleted at its source and for one an exclusion took out,
and a new start leaves nothing that quotes it. Made-up data only."""
import json
import re
import signal
import sqlite3
import subprocess
import sys
import textwrap
import threading
from pathlib import Path
from unittest import mock

import experience_fixtures as fx
import machine.main as machine_main
import test_experience as tx
from machine import timeutil
from machine import steps_apart
from machine.runs import experience, quotes_left

ROOT = Path(__file__).resolve().parent.parent
BODY = 'CANARYTEXT The offer ends Friday and the pilot starts on the first of next month for the whole team.'
# The app itself in a process of its own: it takes the message out and is killed (SIGKILL) at the nth write after the page, or before any
APP = textwrap.dedent('''
    import os, signal, sys
    path, way, nth = sys.argv[1], sys.argv[2], int(sys.argv[3])
    import machine.main as main
    from machine.runs import experience
    store = main.Store(path)
    real, done = experience._forget_quoting, []
    def killed(db, gone):
        done.append(1)
        if len(done) == nth:
            os.kill(os.getpid(), signal.SIGKILL)
        return real(db, gone)
    if nth:
        experience._forget_quoting = killed
    else:
        experience.quoting = lambda *what: os.kill(os.getpid(), signal.SIGKILL)
    if way == 'deleted':
        store.commit_page('own', {}, [store.tombstone('own', 'm1')])
    else:
        store.commit_page('own', {}, [], excluded_source_ids=['m1'])
''')


class QuotesLeft(tx.Case):
    def build(self, w):
        first, _ = w.arrive(fx.mail('m1', fx.START, BODY, **{'message-id': '<mid-00000001@client.example>'}),
                            fx.mail('m2', fx.START, 'Another mail, about something else altogether and long enough to be its own.'))
        w.tick()
        sid = w.todo('offer', 'Offer ends Friday', 'Robin wrote about an offer.', [first])
        w.sql("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES('run-1',?,'session-1','done',?)", sid, timeutil.now())
        for job, call, result in (('session-1', 'c1', 'nothing about it'),  # tied: the run of the to-do made from it
                                  ('other-1', 'c2', json.dumps({'id': '<mid-00000001@client.example>'})),  # names it
                                  ('other-2', 'c3', 'Pasted: ' + BODY),  # carries its words
                                  ('looked-up', 'one-turn-lookup-1', 'Found: ' + BODY),  # a one-turn reply's: its run goes too
                                  ('other-3', 'c4', 'An unrelated page about the weather.')):  # stays
            w.sql("INSERT INTO preparation_calls(job_id,call_id,tool,params,result,started_at) VALUES(?,?,'read','{}',?,?)", job, call, result, timeutil.now())
        for run, words in (('looked-up', 'an answer that says nothing of it'), ('stays', 'the weather')):  # only its run says the first goes
            w.sql('INSERT INTO runtime_items(session,run_id,item,at) VALUES(?,?,?,?)', run, run, json.dumps({'type': 'said', 'text': words}), timeutil.now())
        w.sql("INSERT INTO profile_runs(run_id,status,started_at,updated_at,evidence) VALUES('p1','completed',?,?,?)", timeutil.now(), timeutil.now(), 'Read: ' + BODY)
        w.tick()
        return sid

    def left(self, world):
        return ([r[0] for r in world.sql('SELECT call_id FROM preparation_calls ORDER BY call_id')], [r[0] for r in world.sql('SELECT run_id FROM runtime_items')],
                [r[0] for r in world.sql('SELECT run_id FROM profile_runs WHERE evidence IS NOT NULL')])

    CLEAN = (['c4'], ['stays'], [])

    def killed(self, way, nth):
        """A world whose app was killed there, opened again."""
        world, _ = self.case(self.build)
        ran = subprocess.run([sys.executable, '-W', 'ignore', '-c', APP, str(world.path), way, str(nth)], cwd=ROOT, capture_output=True, text=True, timeout=120)
        self.assertEqual(ran.returncode, -signal.SIGKILL, ran.stderr[-2000:])
        world.store = machine_main.Store(world.path)
        self.assertEqual(world.sql("SELECT count(*) FROM events WHERE source_id='m1' AND deleted=0")[0][0], 0)  # the page itself is in
        return world

    def test_killed_at_any_step_nothing_that_quotes_it_is_left(self):
        for way in ('deleted', 'excluded'):
            for nth in range(5):  # before any of the matching, then before the starts, the evidence, the sessions and the calls go
                with self.subTest(way=way, nth=nth):
                    world = self.killed(way, nth)
                    self.assertNotEqual(self.left(world), self.CLEAN)
                    self.assertEqual(quotes_left.settle_all(world.store), 1)
                    self.assertEqual(self.left(world), self.CLEAN)
                    self.assertEqual(world.sql('SELECT count(*) FROM quotes_left WHERE cleared IS NULL')[0][0], 0)
                    self.assertEqual(quotes_left.settle_all(world.store), 0)

    def test_the_note_holds_no_words_of_the_message(self):
        world = self.killed('deleted', 0)
        note, = [r[0] for r in world.sql('SELECT what FROM quotes_left')]
        said = {w for w in re.findall(r'\w+', BODY.casefold()) if len(w) > 3}
        self.assertFalse(said & set(re.findall(r'\w+', note.casefold())))
        self.assertTrue(json.loads(note)['prints'])

    def test_a_page_leaves_no_note_when_all_went_well(self):
        for way in ({'events': ['m1']}, {'excluded_source_ids': ['m1']}, {}):
            with self.subTest(way):
                world, _ = self.case(self.build)
                gone = [world.store.tombstone('own', i) for i in way.pop('events', ())]
                world.store.commit_page('own', {}, gone, **way)
                self.assertEqual(world.sql('SELECT count(*) FROM quotes_left WHERE cleared IS NULL')[0][0], 0)

    def test_a_page_that_is_rolled_back_leaves_no_note(self):
        world, _ = self.case(self.build)

        def fails(db, rules, left):
            raise RuntimeError('the page is not stored')
        with self.assertRaises(RuntimeError):
            world.store.commit_page('own', {}, [], excluded_source_ids=['m1'], after=fails)
        self.assertEqual(world.sql('SELECT count(*) FROM quotes_left WHERE cleared IS NULL')[0][0], 0)
        self.assertEqual(world.sql("SELECT count(*) FROM events WHERE source_id='m1'")[0][0], 1)

    def test_a_database_that_fails_is_tried_again_and_one_note_keeps_no_other_waiting(self):
        world, _ = self.case(self.build)
        with mock.patch.object(experience, 'forget_quoting', side_effect=sqlite3.OperationalError('locked')):
            world.store.commit_page('own', {}, [], excluded_source_ids=['m1'])  # the page is in all the same
            self.assertEqual(quotes_left.settle_all(world.store), 0)
        self.assertNotEqual(self.left(world), self.CLEAN)
        world.sql("INSERT INTO quotes_left(id,at,what) VALUES(0,'2026-01-01T00:00:00+00:00','not a note')")
        self.assertEqual(quotes_left.settle_all(world.store), 1)
        self.assertEqual(self.left(world), self.CLEAN)

    def test_two_threads_never_settle_the_same_note(self):
        world = self.killed('excluded', 0)
        inside, go, seen = threading.Event(), threading.Event(), []
        real = experience.forget_quoting

        def slow(*what, **how):
            inside.set()
            go.wait(30)
            return real(*what, **how)
        with mock.patch.object(experience, 'forget_quoting', slow):
            first = threading.Thread(target=lambda: seen.append(quotes_left.settle_all(world.store)))
            first.start()
            self.assertTrue(inside.wait(30))
            second = threading.Thread(target=lambda: seen.append(quotes_left.settle_all(world.store)))
            second.start()
            second.join(0.5)
            self.assertTrue(second.is_alive())  # it waits its turn, and then finds the note gone
            world.sql("INSERT INTO milestones(name,at) VALUES('another writer goes on','2026-01-01')")
            go.set()
            first.join(30)
            second.join(30)
        self.assertEqual(sorted(seen), [0, 1])
        self.assertEqual(self.left(world), self.CLEAN)

    def test_a_message_that_went_never_takes_a_call_from_before_it_for_the_times_of_another(self):
        """One page deletes a message and an exclusion takes out a much older one: the to-do's run from before the first stays."""
        def build(w):
            self.build(w)
            w.arrive(fx.mail('old', '2025-01-01T00:00:00+00:00', 'A much older mail, on something else, with words enough to be its very own.'))
            w.sql("INSERT INTO preparation_calls(job_id,call_id,tool,params,result,started_at) VALUES('session-1','before','read','{}','the weather','2025-02-01T00:00:00+00:00')")
        world, _ = self.case(build)
        world.store.commit_page('own', {}, [world.store.tombstone('own', 'm1')], excluded_source_ids=['old'])
        self.assertEqual(self.left(world)[0], ['before', 'c4'])

    def test_a_number_that_is_none_in_a_kept_result_stops_nothing(self):
        world = self.killed('deleted', 0)
        world.sql("INSERT INTO preparation_calls(job_id,call_id,tool,params,result,started_at) VALUES('other-4','c5','read','{}',?,?)", json.dumps({'event_id': '2026²'}), timeutil.now())
        self.assertEqual(quotes_left.settle_all(world.store), 1)
        self.assertEqual(self.left(world)[0], ['c4', 'c5'])

    def saves(self, world, call, result, before):
        """A tool call that began, `before` ran, and only then its result came."""
        from machine.runs import preparation_state
        with world.store.connect() as db:
            db.execute("INSERT INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES('late',?,'read','{\"query\":\"pilot\"}',?)", (call, timeutil.stamp()))
        before()
        with world.store.connect() as db:
            self.assertEqual(preparation_state.tool_result(db, {'job_id': 'late', 'call_id': call, 'result': result}, timeutil.stamp()), {'saved': True})
        return [r[0] for r in world.sql('SELECT call_id FROM preparation_calls ORDER BY call_id')]

    def test_a_result_that_comes_after_the_clearing_is_not_kept_when_it_quotes_the_message(self):
        ways = {'deleted': lambda w: w.store.commit_page('own', {}, [w.store.tombstone('own', 'm1')]),
                'excluded': lambda w: w.store.commit_page('own', {}, [], excluded_source_ids=['m1'])}
        for way, goes in ways.items():
            with self.subTest(way):
                world, _ = self.case(self.build)
                kept = self.saves(world, 'words', {'messages': [{'text': BODY}]}, lambda: goes(world))
                self.assertEqual(kept, ['c4'])
                self.assertEqual(self.saves(world, 'names', {'id': '<mid-00000001@client.example>'}, lambda: None), ['c4'])  # within the page's own minutes
                self.assertEqual(self.saves(world, 'other', {'messages': [{'text': 'the weather, at some length, for everyone who asks'}]}, lambda: None), ['c4', 'other'])

    def test_a_result_stays_when_nothing_went_since_its_call_began(self):
        world, _ = self.case(self.build)
        self.assertIn('words', self.saves(world, 'words', {'messages': [{'text': BODY}]}, lambda: None))
        world.store.commit_page('own', {}, [world.store.tombstone('own', 'm1')])
        world.sql("UPDATE quotes_left SET at='2020-01-01T00:00:00+00:00'")  # long before this one began
        self.assertIn('later', self.saves(world, 'later', {'messages': [{'text': BODY}]}, lambda: None))

    def test_a_cleared_note_goes_once_no_run_can_still_have_read_the_message(self):
        world, _ = self.case(self.build)
        world.store.commit_page('own', {}, [world.store.tombstone('own', 'm1')])
        quotes_left.settle_all(world.store)
        self.assertEqual(world.sql('SELECT count(*) FROM quotes_left')[0][0], 1)
        from machine.app import prep_reads
        self.assertGreater(quotes_left.KEPT.total_seconds(), prep_reads.RUN_SECONDS)
        world.sql('UPDATE quotes_left SET at=?', quotes_left._before(timeutil.stamp(), quotes_left.KEPT * 2))
        quotes_left.settle_all(world.store)
        self.assertEqual(world.sql('SELECT count(*) FROM quotes_left')[0][0], 0)

    def test_a_process_of_its_own_reads_the_note_the_same(self):
        world = self.killed('deleted', 0)
        with mock.patch.object(experience, 'APART_ROWS', 1), mock.patch.object(experience, 'quoting') as here:
            self.assertEqual(quotes_left.settle_all(world.store), 1)
        here.assert_not_called()
        self.assertTrue(steps_apart.READS['quoting'])
        self.assertEqual(self.left(world), self.CLEAN)

    def test_a_start_and_each_round_pick_it_up(self):
        for rounds in (0, 1):
            with self.subTest(rounds):
                world = self.killed('excluded', 0)
                app = world.app()
                app.stop = mock.Mock(wait=mock.Mock(side_effect=[False] * rounds + [True]))
                with mock.patch('machine.app.workers.backup'), mock.patch('machine.app.workers.retention'), mock.patch('machine.app.workers.chat_files'):
                    if rounds:
                        with mock.patch.object(quotes_left, 'settle_soon'):
                            app.retention_worker()
                    else:
                        app.retention_worker()
                        for thread in threading.enumerate():
                            if thread.name == 'quotes-left':
                                thread.join(60)
                self.assertEqual(self.left(world), self.CLEAN)
