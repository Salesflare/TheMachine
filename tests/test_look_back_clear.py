"""Taking back what the look back made (machine/store/findings.py clear, `assistant look-back clear`): what nobody touched goes, what the owner decided on
stays, and without the word for it nothing is written. Made-up data on a sealed database, stand-ins for the models."""
import json
import unittest

import test_finding_gate as gate
import test_handled_first as handled
from machine.owner_error import OwnerError
from machine.store import findings


class Clear(gate.Judged):
    def old(self, n):
        row = handled.email(f'old-{n}', f'2026-08-{n:02}T08:00:00+00:00', thread=f'old-{n}', who=f'p{n}@firm{n}.example', title=f'Matter {n}', body=f'Could you send paper {n}?')
        self.store.commit_page('work', None, [row], record_sync=False, history=True)
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (f'old-{n}',)).fetchone()[0]

    def made(self, n, show=True):
        fid = self.finding(self.old(n), quote=f'Could you send paper {n}?')
        with self.store.connect() as db:
            findings.looked(db, fid, True, 2, True, text={'title': f'Send paper {n}', 'why': 'They asked.', 'step': 'Send it.', 'line': 'They asked.'})
        return fid, findings.show(self.app, fid, f'look_further:{fid}') if show else None

    def clear(self, do=False):
        return self.app.look_back_clear_action('look_back_clear', {'do': do})['look_back']

    def all(self):
        with self.store.connect() as db:
            return [[tuple(r) for r in db.execute(sql)] for sql in ('SELECT * FROM findings ORDER BY id', 'SELECT * FROM finding_state ORDER BY maker,name', 'SELECT * FROM suggestions ORDER BY id', 'SELECT * FROM decisions ORDER BY id')]

    def setUp(self):
        super().setUp()
        self.untouched, self.taken, self.refused = (self.made(n) for n in (1, 2, 3))
        self.assertTrue(all(todo for _, todo in (self.untouched, self.taken, self.refused)))
        self.store.decide(self.taken[1], 'accept', '', 'yes-1', 'dashboard')
        self.store.decide(self.refused[1], 'reject', '', 'no-1', 'dashboard')
        self.waits = self.made(4, show=False)[0]
        self.out = self.finding(self.old(5), quote='Could you send paper 5?')
        with self.store.connect() as db:
            findings.looked(db, self.out, False, reason='solved')
            findings.settle(db)
            findings.set_state(db, 'look_further', 'at:work', json.dumps({'days': 90}))
            findings.set_state(db, 'consequences', 'at', 'theirs')

    def test_first_only_counts(self):
        before = self.all()
        self.assertEqual(self.clear(), {'todos': 1, 'found': 1, 'left_out': 1, 'kept_todos': 1, 'kept_noes': 1, 'done': False})
        self.assertEqual(self.all(), before)

    def test_then_what_nobody_touched_goes_and_the_rest_stays(self):
        dry = self.clear()
        self.assertEqual(self.clear(do=True), {**dry, 'done': True})
        with self.store.connect() as db:
            self.assertEqual({r[0] for r in db.execute('SELECT id FROM findings')}, {self.taken[0], self.refused[0]})
            status = dict(db.execute('SELECT id,status FROM suggestions').fetchall())
            names = {(r[0], r[1]) for r in db.execute('SELECT maker,name FROM finding_state')}
            orphans = db.execute('SELECT count(*) FROM finding_events WHERE finding_id NOT IN (SELECT id FROM findings)').fetchone()[0]
        self.assertEqual([status[todo] for _, todo in (self.untouched, self.taken, self.refused)], ['completed', 'accepted', 'rejected'])
        self.assertEqual(names, {('look_further', 'noes:asked'), ('consequences', 'at')})
        self.assertEqual(orphans, 0)
        self.assertEqual(self.clear(do=True), {'todos': 0, 'found': 0, 'left_out': 0, 'kept_todos': 1, 'kept_noes': 1, 'done': True})
        with self.store.connect() as db:  # the owner said no to that one: it is not found again
            self.assertIsNone(findings.add(db, 'look_further', 'asked', 'work', {'title': 'x', 'quotes': []}, [db.execute("SELECT id FROM events WHERE source_id='old-3'").fetchone()[0]], 2, True))

    def test_not_while_it_looks(self):
        self.app.config['look_further'] = True
        self.assertEqual(self.clear()['todos'], 1)
        with self.assertRaises(OwnerError):
            self.clear(do=True)


del gate  # its own tests run in its own file

if __name__ == '__main__':
    unittest.main()
