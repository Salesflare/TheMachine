"""What the proactive work keeps before it is a to-do (machine/store/findings.py, and the tables of the two finders beside it): every flag off,
nothing runs, and a deletion reaches it. Made-up data, no model, no send."""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import machine.main as machine_main
from machine import feature_flags, steps_apart
from machine.routines import finding_gate, finding_steps
from machine.store import findings

AT = '2026-12-01T09:00:00+00:00'


class Base(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')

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
        self.assertEqual({flag for flag, _ in finding_steps.TURNS}, set(findings.FLAGS))

    def test_the_app_has_each_step(self):
        for _, name in finding_steps.TURNS:
            self.assertTrue(callable(getattr(machine_main.App, name)), name)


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


class Agreed(Base):
    def test_what_the_finders_write_against_gives_its_empty_answer(self):
        with self.store.connect() as db:
            self.assertEqual((findings.known(db, 'work', [1]), findings.add(db, 'look_further', 'asked', 'work', {}, [1], 2, True),
                              findings.room(db, 'look_further', AT), findings.left(db, {}), findings.spend(db, {}, 1, 1, 'x')), ([], None, 0, 0.0, 0.0))
            self.assertEqual((findings.keep_parts(db, 'x', []), findings.part_state(db, 'x', 'sent'), findings.parts(db, 'x'), findings.line(db, 'x'),
                              findings.unasked(db, 'x')), ([], False, [], None, False))
        self.assertFalse(findings.skip_part(None, 'x'))
        self.assertIsNone(findings.show(None, 'x', 'key'))
        self.assertFalse(finding_gate.passes(None, 'x')['ok'])

    def test_a_finders_reading_has_a_process_of_its_own(self):
        for name in steps_apart.FINDERS:
            self.assertEqual(steps_apart.finder(self.store, name), {})


if __name__ == '__main__':
    unittest.main()
