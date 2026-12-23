"""Learning keeps its trail (machine/learning/loop.py, step 9): each change the learning loop applies names the signals it came
from (learning_change_signals), every pass that claimed a signal is kept (learning_claims), the messages that ended a
fact are kept with it (fact_overturns), and a run's inputs read as one list with the memory it read (run_record.inputs).
The trail is ids only, a message delete takes the rows that name it, and a fact the owner took out is never learned
again."""
import json
import unittest

from machine.runs import experience
from machine.learning import loop as learning_loop
from machine.learning import memory_use
from machine.runs import run_record
from machine.runs import run_stamp
from machine.export import inventory
import test_learning_loop as tl

TRAIL = ('learning_claims', 'learning_change_signals', 'fact_overturns')


class Trail(unittest.TestCase):
    # the learning loop's own set-up and passes (test_learning_loop.py), borrowed without its tests
    add, later, step, one_pass = tl.DurableSignals.add, tl.DurableSignals.later, tl.DurableSignals.step, tl.DurableSignals.one_pass

    def setUp(self):
        tl.LearningLoop.setUp(self)
        self.clock = tl.dt.datetime.fromisoformat(tl.timeutil.now())

    def rows(self, sql, *args):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute(sql, args)]

    def fact(self, text):
        return self.rows('SELECT id FROM facts WHERE text=? AND removed_at IS NULL', text)

    def test_a_loop_fact_resolves_to_its_signals_after_a_retry(self):
        self.add(4)
        failed = self.one_pass(fail=True)
        first = self.rows("SELECT run_id FROM profile_runs WHERE kind='tune'")[0][0]
        page = self.one_pass([{'kind': 'fact', 'text': 'Reject notes about vendor demos need no to-do.', 'why': 'Dismissed two.', 'from': [1, 2]}])
        self.assertEqual([s['at'] for s in failed['signals']], [s['at'] for s in page['signals']])  # the same batch, retried
        second = self.rows("SELECT run_id FROM profile_runs WHERE kind='tune' AND run_id!=?", first)[0][0]
        (fact_id,), = self.fact('Reject notes about vendor demos need no to-do.')
        with self.store.connect() as db:
            keys = json.loads(db.execute('SELECT evidence FROM profile_runs WHERE run_id=?', (second,)).fetchone()[0])['keys']
            found = learning_loop.signals_of(db, fact_id)
        self.assertEqual(found, sorted((k[0], k[1], 'cited') for k in keys[:2]))
        for kind, ref, _ in found:  # both passes that read it are kept; learning_signals names only the newest
            self.assertEqual(set(self.rows('SELECT run_id FROM learning_claims WHERE kind=? AND ref=?', kind, ref)), {(first,), (second,)})
            self.assertEqual(self.rows('SELECT run_id,status FROM learning_signals WHERE kind=? AND ref=?', kind, ref), [(second, 'done')])

    def test_a_change_that_names_no_signals_keeps_the_whole_batch(self):
        page = self.one_pass([{'kind': 'voice', 'channel': 'Email', 'text': tl.EMAIL + '\nNo "kindly"', 'why': 'Two edits took it out.'}])
        (change,), = self.rows("SELECT id FROM learning_changes WHERE kind='voice'")
        self.assertEqual(self.rows('SELECT DISTINCT basis FROM learning_change_signals WHERE change_id=?', change), [('batch',)])
        self.assertEqual(self.rows('SELECT count(*) FROM learning_change_signals WHERE change_id=?', change), [(len(page['signals']),)])

    def test_a_forgotten_fact_is_not_relearned_from_its_trail(self):
        text = 'Vendor demo invitations never need a to-do.'
        self.add(3)
        self.one_pass([{'kind': 'fact', 'text': text, 'why': 'Dismissed three.', 'from': [1, 2, 3]}])
        (fact_id,), = self.fact(text)
        with self.store.connect() as db:
            trail = learning_loop.signals_of(db, fact_id)
        self.store.forget_fact(fact_id, said='n-1')  # the owner asked their chat to forget it
        self.assertEqual(self.fact(text), [])
        with self.store.connect() as db:  # the trail stays, text-free, and its signals are not read again
            self.assertEqual(learning_loop.signals_of(db, fact_id), trail)
            self.assertTrue(all(self.rows('SELECT status FROM learning_signals WHERE kind=? AND ref=?', k, r) == [('done',)] for k, r, _ in trail))
            self.assertFalse({(k, r) for k, r, _ in trail} & {(k, r) for k, r, _ in learning_loop.batch(db, learning_loop.floor(db))})
        # new signals that say it again: the pass offers it, the loop does not take it back
        self.add(3, prefix='y')
        self.one_pass([{'kind': 'fact', 'text': text.upper(), 'why': 'Dismissed again.', 'from': [1, 2, 3]}])
        self.assertEqual(self.rows('SELECT count(*) FROM facts WHERE lower(text)=lower(?) AND removed_at IS NULL', text), [(0,)])
        # and undoing a learned fact turns it down the same way
        self.add(3, prefix='z')
        self.one_pass([{'kind': 'fact', 'text': 'Webinar invitations never need a to-do.', 'why': 'x', 'from': [1]}])
        (change,), = self.rows("SELECT id FROM learning_changes WHERE kind='fact' AND after='Webinar invitations never need a to-do.'")
        self.app.action('learning_undo', {'id': change}, owner_dashboard=True)
        with self.store.connect() as db:
            self.assertTrue(learning_loop.turned_down(db, 'fact', 'webinar invitations  never need a to-do.'))

    def test_one_the_loop_replaced_can_come_back(self):
        self.add(3)
        self.one_pass([{'kind': 'fact', 'text': 'Vendor newsletters are read on Fridays.', 'why': 'x', 'replaces': self.old_fact, 'from': [1]}])
        self.assertEqual(self.fact('Vendor newsletters can wait a week.'), [])
        with self.store.connect() as db:
            self.assertFalse(learning_loop.turned_down(db, 'fact', 'Vendor newsletters can wait a week.'))

    def test_the_messages_that_ended_a_fact_are_kept_with_it_and_a_delete_takes_them(self):
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': f'm{i}', 'kind': 'gmail.message', 'occurred_at': self.clock.isoformat(),
                                             'title': 'Plans', 'body': 'The trip is off.', 'deleted': False,
                                             'metadata': {'from': 'Pat Doe <pat@example.org>', 'message-id': f'<m{i}@x>'}} for i in (1, 2)])
        with self.store.connect() as db:
            db.execute("UPDATE facts SET created_at='2026-01-01T09:00:00+00:00' WHERE id=?", (self.old_fact,))
            events = [r[0] for r in db.execute("SELECT id FROM events WHERE source_id IN ('m1','m2') ORDER BY id")]
        self.assertEqual(self.store.fact_overturned(self.old_fact, 'They said newsletters stop', events), {'ended': self.old_fact})
        self.assertEqual(self.rows('SELECT fact_id,event_id FROM fact_overturns ORDER BY event_id'), [(self.old_fact, e) for e in events])
        self.store.unmerge_fact(expired=self.old_fact)  # Bring back: the fact is current, its history stays
        self.assertEqual(len(self.rows('SELECT 1 FROM fact_overturns')), 2)
        with self.store.connect() as db:
            experience.forget_events(db, events[:1])  # a message deleted: its link goes
        self.assertEqual(self.rows('SELECT event_id FROM fact_overturns'), [(events[1],)])
        with self.store.connect() as db:
            experience.forget_facts(db, [self.old_fact])  # a fact deleted for good (a person, a Work Fleet removal)
        self.assertEqual(self.rows('SELECT 1 FROM fact_overturns'), [])

    def test_a_miss_deleted_takes_its_trail_and_the_trail_holds_no_text(self):
        self.add(3)
        with self.store.connect() as db:
            learning_loop.claim(db, 'run-x', [['miss', '77', '2026-11-01T00:00:00+00:00']])
            change = learning_loop.record(db, 'run-x', 'fact', 1, None, 'Some learned words', 'why')
            learning_loop.trail(db, change, {'from': [1, 2, 9]}, [['miss', '77', 'x'], ['edit', 'e1', 'x']])  # 9: not on the page
        self.one_pass([{'kind': 'fact', 'text': 'Vendor demo invitations never need a to-do.', 'why': 'Dismissed.', 'from': [1]}])
        with self.store.connect() as db:
            for table in TRAIL:  # ids, codes and times only
                columns = {r[1]: r[2] for r in db.execute(f'PRAGMA table_info({table})')}
                self.assertTrue(set(columns) <= {'kind', 'ref', 'run_id', 'at', 'change_id', 'basis', 'fact_id', 'event_id'}, table)
            self.assertEqual({r[0] for r in db.execute('SELECT basis FROM learning_change_signals')} - set(learning_loop.BASES), set())
            experience.forget_events(db, [77])
            self.assertEqual(db.execute("SELECT count(*) FROM learning_claims WHERE kind='miss'").fetchone()[0], 0)
            self.assertEqual(db.execute("SELECT count(*) FROM learning_change_signals WHERE kind='miss'").fetchone()[0], 0)
            self.assertEqual([tuple(r) for r in db.execute('SELECT kind,ref FROM learning_change_signals WHERE change_id=?', (change,))], [('edit', 'e1')])

    def test_every_trail_table_is_registered(self):
        self.assertEqual({t: inventory.TABLES.get(t) for t in TRAIL},
                         {'learning_claims': 'preferences', 'learning_change_signals': 'preferences', 'fact_overturns': 'memories'})


class Inputs(unittest.TestCase):
    """What a run had: its own references and the memory it read, one list (run_record.inputs, run_stamp.resolve)."""

    def test_a_runs_inputs_fold_in_the_memory_it_read(self):
        import tempfile
        from pathlib import Path
        import machine.main as machine_main
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        with store.connect() as db:
            run_record.open_run(db, 'job-1', 'preparation', '2026-11-29T08:00:00+00:00', suggestion_id='s1')
            run_record.open_attempt(db, 'job-1', '2026-11-29T08:00:00+00:00')
            run_record.add_input(db, 'job-1', 'todo', 's1', '2026-11-29T08:00:00+00:00', suggestion_id='s1')
        memory_use.record(store, 'preparation', [['fact', '12', 'closeness', 0.91, 40, 0], ['promise', '3', 'always', None, 20, 0]], 'job-1', 's1',
                          at='2026-11-29T08:00:01+00:00')
        memory_use.record(store, 'ask', [['fact', '99', 'search', None, 10, 0]])  # no run: not this run's
        with store.connect() as db:
            got = [(i['kind'], i['ref'], i['how']) for i in run_record.inputs(db, 'job-1')]
            said = run_stamp.resolve(db, 'job-1', 1)
        self.assertEqual(got, [('todo', 's1', ''), ('memory.fact', '12', 'closeness'), ('memory.promise', '3', 'always')])
        self.assertEqual([(i['kind'], i['ref']) for i in said['inputs']], [g[:2] for g in got])


if __name__ == '__main__':
    unittest.main()
