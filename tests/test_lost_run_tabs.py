"""Which tabs of lost runs may close after a start of the app (machine/engine/tools/browser_left.py), by the record alone."""
import datetime as dt
import json
import unittest

import test_preparation as p
from machine.engine.tools import browser_left

NOW = dt.datetime(2026, 12, 20, 12, tzinfo=dt.timezone.utc)
AT = '2026-12-20T10:00:00+00:00'


class Left(unittest.TestCase):
    setUp = p.Preparation.setUp

    def run_of(self, job, *steps, session='s1', status=None, resumed=0, finished=AT, state='failed', at=AT):
        """steps: (the tab's id, whether it worked in it, all it has open), oldest first."""
        with self.store.connect() as db:
            db.execute("INSERT INTO runtime_runs(id,session,kind,at,status,resumed) VALUES(?,?,'preparation',?,?,?)", (job, session, at, status, resumed))
            db.execute('INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at,finished_at) VALUES(?,?,?,?,?,?)', (job, 'to-do-' + session, session, 'error', at, finished))
            row = {r['name']: r for r in db.execute('PRAGMA table_info(preparations)')}
            needed = {n: '' for n, r in row.items() if r['notnull'] and r['dflt_value'] is None}
            values = {**needed, 'job_id': job, 'suggestion_id': 'to-do-' + session, 'status': state}
            db.execute('INSERT OR REPLACE INTO preparations(%s) VALUES(%s)' % (','.join(values), ','.join('?' * len(values))), tuple(values.values()))
            for n, (tab, worked, there) in enumerate(steps):
                result = {'stands': {'tab': {'targetId': tab, 'url': 'https://example.com/' + tab, 'worked': worked, 'stays': worked}, 'open': there}}
                db.execute("INSERT INTO preparation_calls(job_id,call_id,tool,params,result,started_at) VALUES(?,?,'browser','{}',?,?)", (job, f'{job}-{n}', json.dumps(result), f'{at[:17]}{n:02}+00:00'))

    def left(self):
        with self.store.connect() as db:
            return sorted(browser_left.left(db, NOW))

    def test_only_what_a_lost_run_read_in_and_had_open(self):
        self.run_of('lost', ('A', False, ['A']), ('B', True, ['A', 'B']), ('C', False, ['A', 'B', 'C']), ('D', False, ['A', 'B', 'D', 'E']))
        self.assertEqual(['A', 'D'], self.left())   # B it worked in, C it closed, E it never named: a page opened it

    def test_runs_that_ended_by_themselves_are_not_looked_at(self):
        self.run_of('ok', ('A', False, ['A']), status='ok')
        self.run_of('again', ('B', False, ['B']), session='s2', status='ok', resumed=1)
        self.run_of('gone', ('C', False, ['C']), session='s3', status='lost')
        self.run_of('old', ('D', False, ['D']), session='s4', at='2026-12-01T10:00:00+00:00')
        self.assertEqual(['B', 'C'], self.left())

    def test_never_while_its_to_do_runs_or_is_stuck(self):
        self.run_of('lost', ('A', False, ['A']))
        self.run_of('next', session='s1', finished=None, state='running')
        self.run_of('lost2', ('B', False, ['B']), session='s2', state='blocked')
        self.assertEqual([], self.left())

    def test_a_tab_a_later_run_went_on_in_stays(self):
        self.run_of('lost', ('A', False, ['A', 'B']), ('B', False, ['A', 'B']))
        self.run_of('next', ('A', True, ['A']), status='ok', state='done')
        self.assertEqual(['B'], self.left())


if __name__ == '__main__':
    unittest.main()
