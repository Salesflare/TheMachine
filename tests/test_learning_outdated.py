"""Outdated learnings (machine/learning/loop.py, config learning_outdated, on by default): a learning pass may name a current
rule or fact that a newer one contradicts, or that the owner's signals since it was last said keep going against. The
code checks it against rows (the newer one's date, the cited signals' dates), keeps the mark as a row with its evidence
as rows, lowers its weight first and sets it aside on a second mark or a contradiction, never deletes it, and Undo puts
it back."""
import json
import unittest

from machine.runs import experience
from machine.learning import loop as learning_loop
from machine.export import inventory
from machine.store.facts import fact_outdated, fact_weight
import test_learning_loop as tl

OLD = '2026-01-01T09:00:00+00:00'


class Outdated(unittest.TestCase):
    add, later, step, one_pass = tl.DurableSignals.add, tl.DurableSignals.later, tl.DurableSignals.step, tl.DurableSignals.one_pass

    def setUp(self):
        tl.LearningLoop.setUp(self)
        self.clock = tl.dt.datetime.fromisoformat(tl.timeutil.now())
        with self.store.connect() as db:
            db.execute('UPDATE facts SET created_at=? WHERE id=?', (OLD, self.old_fact))
            self.rule = db.execute("INSERT INTO facts(text,decision_id,created_at,kind) VALUES('Sign off emails with Best regards.','d3',?,'draft')", (OLD,)).lastrowid

    def rows(self, sql, *args):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute(sql, args)]

    def current(self, fact_id):
        return next((f for f in self.store.facts() if f['id'] == fact_id), None)

    def mark(self, target, **more):
        self.add(3, prefix=f'm{self.clock:%H%M%S}')
        return self.one_pass([{'kind': 'outdated', 'target': target, 'why': 'You stopped doing this.', **more}])

    def test_on_by_default_and_off_changes_nothing(self):
        with self.store.connect() as db:
            self.assertIn('"outdated"', learning_loop.prompt('r', learning_loop.evidence(db, self.store.voices(db), outdated=True)))
        self.store.config[learning_loop.OUTDATED_FLAG] = False
        self.addCleanup(self.store.config.pop, learning_loop.OUTDATED_FLAG, None)  # the config dict outlives this test
        page = self.mark(self.old_fact, **{'from': [1, 2, 3]})
        self.assertNotIn('since', json.dumps(page['facts']))
        with self.store.connect() as db:
            self.assertNotIn('"outdated"', learning_loop.prompt('r', learning_loop.evidence(db, self.store.voices(db))))
        self.assertEqual(self.rows('SELECT count(*) FROM learning_outdated'), [(0,)])
        fact = self.current(self.old_fact)
        self.assertFalse(fact_outdated(fact))
        self.assertEqual(fact_weight(fact, OLD), fact_weight({**fact, 'outdated_at': None}, OLD))

    def test_not_followed_lowers_first_then_sets_aside_and_undo_brings_it_back(self):
        page = self.mark(self.old_fact, **{'from': [1, 2, 3]})
        self.assertTrue(page['facts'] and all('since' in f for f in page['facts']))
        (change, effect, reason, by), = self.rows('SELECT change_id,effect,reason,by_fact_id FROM learning_outdated WHERE fact_id=?', self.old_fact)
        self.assertEqual((effect, reason, by), ('lowered', 'not_followed', None))
        self.assertEqual(self.rows('SELECT DISTINCT basis FROM learning_change_signals WHERE change_id=?', change), [('cited',)])  # evidence as rows
        self.assertEqual(self.rows('SELECT count(*) FROM learning_change_signals WHERE change_id=?', change), [(3,)])
        fact = self.current(self.old_fact)
        self.assertTrue(fact_outdated(fact))
        self.assertAlmostEqual(fact_weight(fact, OLD), learning_loop.OUTDATED_WEIGHT * fact_weight({**fact, 'outdated_at': None}, OLD))
        with self.store.connect() as db:
            db.execute("INSERT INTO facts(text,decision_id,created_at,kind) VALUES('Invoices go to the finance inbox.','d3',?,'fact')", (OLD,))
        self.assertTrue(self.store.facts_text().endswith('Vendor newsletters can wait a week.'))  # a review reads it last
        # still not followed on a later pass: set aside, never deleted
        self.mark(self.old_fact, **{'from': [1, 2]})
        self.assertIsNone(self.current(self.old_fact))
        self.assertEqual(self.rows('SELECT merged_into FROM facts WHERE id=?', self.old_fact), [(f'outdated:{self.old_fact}',)])
        with self.store.connect() as db:
            shown = [c for c in learning_loop.recent(db) if c['kind'] == 'outdated']
        self.assertEqual([c['effect'] for c in shown], ['retired', 'lowered'])
        self.assertEqual([c['line'] for c in shown], [['Set aside as outdated: {}', 'Vendor newsletters can wait a week.'], ['Marked outdated: {}', 'Vendor newsletters can wait a week.']])
        self.app.action('learning_undo', {'id': shown[0]['id']}, owner_dashboard=True)
        self.assertIsNotNone(self.current(self.old_fact))
        self.app.action('learning_undo', {'id': shown[1]['id']}, owner_dashboard=True)
        self.assertFalse(fact_outdated(self.current(self.old_fact)))
        self.assertEqual(self.rows('SELECT count(*) FROM learning_outdated WHERE undone_at IS NULL'), [(0,)])
        self.assertEqual(self.rows('SELECT count(*) FROM learning_outdated'), [(2,)])  # the marks stay as history

    def test_a_newer_one_that_says_otherwise_sets_the_older_aside(self):
        with self.store.connect() as db:
            newer = db.execute("INSERT INTO facts(text,decision_id,created_at,kind) VALUES('Sign off emails with Cheers.','d3',?,'draft')",
                               (tl.timeutil.now(),)).lastrowid
        self.mark(newer, by=self.rule)  # the other way round: the older one can't outdate the newer
        self.assertEqual(self.rows('SELECT count(*) FROM learning_outdated'), [(0,)])
        self.mark(self.rule, by=newer)
        self.assertEqual(self.rows('SELECT reason,effect,by_fact_id FROM learning_outdated WHERE fact_id=?', self.rule), [('contradicted', 'retired', newer)])
        self.assertEqual(self.rows("SELECT count(*) FROM learning_change_signals c JOIN learning_outdated o ON o.change_id=c.change_id"), [(0,)])
        self.assertEqual(self.rows("SELECT count(*) FROM rule_changes WHERE ref=?", f'outdated:{self.rule}'), [(1,)])
        self.assertEqual(self.rows('SELECT count(*) FROM facts WHERE id=?', self.rule), [(1,)])

    def test_too_little_or_too_old_evidence_marks_nothing(self):
        self.mark(self.old_fact, **{'from': [1]})  # one signal: an exception
        self.mark(self.old_fact)  # none cited
        self.mark(self.old_fact, **{'from': [1, 99]}, by=self.old_fact)  # 99: not on the page; itself as the newer one
        self.assertEqual(self.rows('SELECT count(*) FROM learning_outdated'), [(0,)])
        with self.store.connect() as db:  # said again after the signals: they are older than it
            db.execute('UPDATE facts SET confirmed_at=? WHERE id=?', ((self.clock + tl.dt.timedelta(days=30)).isoformat(), self.old_fact))
        self.mark(self.old_fact, **{'from': [1, 2, 3]})
        self.assertEqual(self.rows('SELECT count(*) FROM learning_outdated'), [(0,)])

    def test_one_the_owner_kept_is_only_ever_lowered(self):
        with self.store.connect() as db:
            db.execute('UPDATE facts SET kept_at=? WHERE id=?', (OLD, self.old_fact))
        self.mark(self.old_fact, **{'from': [1, 2, 3]})
        self.mark(self.old_fact, **{'from': [1, 2, 3]})
        with self.store.connect() as db:
            newer = db.execute("INSERT INTO facts(text,decision_id,created_at,kind) VALUES('Vendor newsletters need a reply the same day.','d3',?,'fact')",
                               (tl.timeutil.now(),)).lastrowid
        self.mark(self.old_fact, by=newer)
        self.assertEqual(self.rows('SELECT effect FROM learning_outdated WHERE fact_id=?', self.old_fact), [('lowered',)])
        self.assertIsNotNone(self.current(self.old_fact))

    def test_said_again_counts_in_full(self):
        self.mark(self.old_fact, **{'from': [1, 2, 3]})
        with self.store.connect() as db:
            db.execute('UPDATE facts SET confirmed_at=? WHERE id=?', ((self.clock + tl.dt.timedelta(days=1)).isoformat(), self.old_fact))
        self.assertFalse(fact_outdated(self.current(self.old_fact)))

    def test_a_fact_deleted_for_good_takes_its_marks(self):
        with self.store.connect() as db:
            newer = db.execute("INSERT INTO facts(text,decision_id,created_at,kind) VALUES('Vendor newsletters are read on Fridays.','d3',?,'fact')",
                               (tl.timeutil.now(),)).lastrowid
        self.mark(self.old_fact, by=newer)
        with self.store.connect() as db:
            experience.forget_facts(db, [newer])
            self.assertEqual([tuple(r) for r in db.execute('SELECT fact_id,by_fact_id FROM learning_outdated')], [(self.old_fact, None)])
            experience.forget_facts(db, [self.old_fact])
            self.assertEqual(db.execute('SELECT count(*) FROM learning_outdated').fetchone()[0], 0)
            columns = {r[1] for r in db.execute('PRAGMA table_info(learning_outdated)')}
        self.assertEqual(columns, {'change_id', 'fact_id', 'reason', 'by_fact_id', 'effect', 'at', 'undone_at'})  # codes, ids, times
        self.assertEqual(inventory.TABLES.get('learning_outdated'), 'preferences')


if __name__ == '__main__':
    unittest.main()
