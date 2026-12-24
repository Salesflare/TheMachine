"""The owner's decision on a Fleet request outlives its notice (fleet_log.keep): a notice goes after NOTICE_DAYS,
the Confirm or Decline (and why nothing was done) stays a Fleet log line of its own, which the line cap leaves alone and
Work Fleet removal takes for a Work Fleet's requests. Fake relay, fake names, a temporary database; no network."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from machine.fleet import core as fleet
from machine.fleet import log as fleet_log
import machine.main as machine_main
from machine import work_removal
from test_fleet import CONFIG, FakeRelay

NOW = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
SEAT, FRIEND, ELSEWHERE, STALE, OLD = ('fn_' + c * 16 for c in 'abcde')


def seat(nid, version=1, status='open', text='Ann wants a Standard server in Acme: €30/month, new total €60/month.', outcome=''):
    return {'id': nid, 'kind': 'seat_request', 'fleet': 'work', 'fleet_name': 'Acme', 'status': status, 'version': version,
            'at': NOW.isoformat(), 'url': 'https://cp.example/account#fleet', 'text': text, 'key': 'k1', 'outcome': outcome,
            'buttons': [{'choice': 'confirm', 'label': 'Confirm'}, {'choice': 'decline', 'label': 'Decline'}] if status == 'open' else []}


def friend(nid, version=1, status='open'):
    return {**seat(nid, version, status, 'Bo wants to be friends.'), 'kind': 'friend_request', 'fleet': 'friends', 'fleet_name': 'Friends'}


class NoticeDecisions(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'events.sqlite'
        self.store = machine_main.Store(self.path)
        self.relay = FakeRelay()
        self.answers = []
        call = self.relay.call
        self.relay.call = lambda method, path, body=None, timeout=40: (
            self.relay.calls.append((method, path, body)) or self.answers.pop(0)) if path == '/decide' else call(method, path, body, timeout)
        self.fleet = self.start()

    def start(self):
        found = fleet.Fleet(self.store.connect, CONFIG, lambda: 'token', relay=self.relay)
        found.directory(refresh=True)
        return found

    def lines(self, nid=None):
        with self.store.connect() as db:
            rows = db.execute('SELECT * FROM fleet_log WHERE notice_id IS NOT NULL ORDER BY id' if nid is None else
                              'SELECT * FROM fleet_log WHERE notice_id=? ORDER BY id', () if nid is None else (nid,)).fetchall()
        return [(r['notice_id'], r['kind'], r['choice'], r['scope'], r['outcome']) for r in rows]

    def age(self, *ids, days=fleet.NOTICE_DAYS + 1):
        old = (NOW - dt.timedelta(days=days)).isoformat(timespec='seconds')
        with self.store.connect() as db:
            db.executemany('UPDATE fleet_notices SET received_at=? WHERE id=?', [(old, i) for i in ids])

    def notices(self):
        with self.store.connect() as db:
            return {r[0] for r in db.execute('SELECT id FROM fleet_notices')}

    def test_a_decision_and_why_nothing_was_done_stay_when_the_notice_goes(self):
        for view in (seat(SEAT), friend(FRIEND), seat(STALE, text='Cy wants a Standard server in Acme: €30/month.')):
            self.fleet.take_notice(view)
        self.answers = [{'status': 'declined', 'reason': '', 'notice': seat(SEAT, 2, 'declined')},
                        {'status': 'confirmed', 'reason': '', 'notice': friend(FRIEND, 2, 'accepted')},
                        {'status': 'stale', 'reason': 'Cy no longer asks for this Machine. Nothing was done.',
                         'notice': seat(STALE, 2, 'withdrawn', 'Cy wants a Standard server in Acme: €30/month.')}]
        self.fleet.decide_notice(SEAT, 'decline', 'k1')
        self.fleet.decide_notice(FRIEND, 'confirm', 'k1')
        self.fleet.decide_notice(STALE, 'confirm', 'k1', via='telegram')
        kept = [(SEAT, 'seat', 'decline', 'work', 'declined (dashboard)'), (FRIEND, 'friend', 'confirm', 'personal', 'confirmed (dashboard)'),
                (STALE, 'seat', 'confirm', 'work', 'nothing done: Cy no longer asks for this Machine. Nothing was done.')]
        self.assertEqual(self.lines(), kept)
        self.age(SEAT, FRIEND, STALE)
        self.fleet.step(wait=0)
        self.assertEqual(self.notices(), set())  # the notices went on their clock
        self.assertEqual(self.lines(), kept)  # the decisions did not, and the round added no second line
        self.start()
        self.assertEqual(self.lines(), kept)  # nor a start

    def test_a_request_decided_elsewhere_is_kept_with_the_relays_words(self):
        self.fleet.take_notice(seat(ELSEWHERE))
        self.fleet.take_notice(seat(ELSEWHERE, 2, 'confirmed', outcome='Confirmed on your Account page: their server is starting.'))
        self.fleet.take_notice(seat(ELSEWHERE, 3, 'confirmed', outcome='Confirmed on your Account page: their server is starting.'))
        self.assertEqual(self.lines(ELSEWHERE), [(ELSEWHERE, 'seat', 'confirm', 'work', 'Confirmed on your Account page: their server is starting.')])
        withdrawn = 'fn_' + 'f' * 16
        self.fleet.take_notice(seat(withdrawn))
        self.fleet.take_notice(seat(withdrawn, 2, 'withdrawn', outcome='Ann withdrew it. Nothing was started.'))
        self.assertEqual(self.lines(withdrawn), [])  # someone else's doing, not a decision of the owner's

    def test_requests_decided_before_this_change_are_kept_once(self):
        """Fake rows as an older Machine stored them: a decided notice with its log line (no notice id), one whose line
        the cap already dropped, a tap that did nothing, and an open one."""
        decided_at = (NOW - dt.timedelta(days=3)).isoformat(timespec='seconds')
        rows = [(SEAT, seat(SEAT, 2, 'declined', outcome='Declined in Telegram. Nothing was started or charged.'), decided_at, ''),
                (OLD, seat(OLD, 2, 'confirmed', 'Di wants a Standard server in Acme: €30/month.', 'Confirmed on your dashboard: their server is starting.'), decided_at, ''),
                (STALE, seat(STALE, 1, 'open', 'Cy wants a Standard server in Acme: €30/month.'), None, 'The terms changed since that message. Nothing was done.'),
                (FRIEND, friend(FRIEND), None, None)]
        with self.store.connect() as db:
            for nid, view, at, reason in rows:
                db.execute('INSERT INTO fleet_notices(id,fleet,kind,status,version,view,at,received_at,decided_at,reason) VALUES(?,?,?,?,?,?,?,?,?,?)',
                           (nid, 'work', view['kind'], view['status'], view['version'], json.dumps(view), NOW.isoformat(), decided_at, at, reason))
            db.execute("INSERT INTO fleet_log(at,direction,fleet,member_id,name,kind,what,outcome) VALUES(?,'in','work',NULL,'Ann','seat',?,'declined (telegram)')",
                       (decided_at, seat(SEAT)['text']))
            db.execute("INSERT INTO fleet_log(at,direction,fleet,member_id,name,kind,what,outcome) VALUES(?,'in','work',NULL,'Pat','relationships','Pat asked who knows Sam','answered')",
                       (decided_at,))
        self.start()
        self.assertEqual(self.lines(), [
            (SEAT, 'seat', 'decline', 'work', 'declined (telegram)'),  # its own line, linked: no second one
            (OLD, 'seat', 'confirm', 'work', 'Confirmed on your dashboard: their server is starting.'),
            (STALE, 'seat', None, 'work', 'nothing done: The terms changed since that message. Nothing was done.')])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT at FROM fleet_log WHERE notice_id=?', (OLD,)).fetchone()[0], decided_at)
            self.assertIsNone(db.execute("SELECT notice_id FROM fleet_log WHERE kind='relationships'").fetchone()[0])
        self.start()
        self.assertEqual(len(self.lines()), 3)  # a second start adds nothing

    def test_the_line_cap_leaves_the_decisions(self):
        self.fleet.take_notice(seat(SEAT))
        self.answers = [{'status': 'declined', 'reason': '', 'notice': seat(SEAT, 2, 'declined')}]
        self.fleet.decide_notice(SEAT, 'decline', 'k1')
        with mock.patch.object(fleet_log, 'LOG_LINES', 3), self.store.connect() as db:
            for n in range(6):
                self.fleet.log(db, 'in', 'work', 'pat1', 'Pat', 'relationships', f'question {n}', 'answered')
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute('SELECT what FROM fleet_log ORDER BY id')],
                             [seat(SEAT)['text'], 'question 3', 'question 4', 'question 5'])

    def test_work_fleet_removal_takes_the_work_decisions_and_keeps_the_personal_ones(self):
        self.fleet.take_notice(seat(SEAT))
        self.fleet.take_notice(friend(FRIEND))
        self.answers = [{'status': 'declined', 'reason': '', 'notice': seat(SEAT, 2, 'declined')},
                        {'status': 'confirmed', 'reason': '', 'notice': friend(FRIEND, 2, 'accepted')}]
        self.fleet.decide_notice(SEAT, 'decline', 'k1')
        self.fleet.decide_notice(FRIEND, 'confirm', 'k1')
        family = 'fn_' + '9' * 16
        self.fleet.take_notice({**seat(family), 'fleet': 'family'})
        self.fleet.take_notice({**seat(family, 2, 'confirmed', outcome='Confirmed on your Account page.'), 'fleet': 'family'})
        work_removal.purge({**CONFIG, 'database': str(self.path)}, ['work'], self.store)
        self.assertEqual([(n, s) for n, _, _, s, _ in self.lines()], [(FRIEND, 'personal'), (family, 'personal')])

    def test_leaving_one_work_fleet_keeps_another_work_fleets_decisions(self):
        left, stays, unnamed = 'fl_' + 'a' * 16, 'fl_' + 'b' * 16, 'fn_' + '8' * 16
        for nid, fleet_id in ((SEAT, left), (ELSEWHERE, stays)):
            self.fleet.take_notice({**seat(nid), 'fleet_id': fleet_id})
            self.fleet.take_notice({**seat(nid, 2, 'confirmed', outcome='Confirmed on your Account page.'), 'fleet_id': fleet_id})
        self.fleet.take_notice(seat(unnamed))  # from a relay before Fleet ids: its line names no Fleet
        self.fleet.take_notice(seat(unnamed, 2, 'declined'))
        with self.store.connect() as db:
            fleets = dict(db.execute('SELECT notice_id,fleet FROM fleet_log WHERE notice_id IS NOT NULL').fetchall())
        self.assertEqual((fleets[SEAT], fleets[ELSEWHERE]), (left, stays))  # the line names its Fleet
        work_removal.purge({**CONFIG, 'database': str(self.path)}, ['work'], self.store, fleets=work_removal.fleet_ids(left))
        self.assertEqual([n for n, *_ in self.lines()], [ELSEWHERE])  # the other Work Fleet's stays; the unnamed one goes, as before
        self.assertIsNone(work_removal.fleet_ids('work'))  # a name or kind is no id: every Work Fleet's, as before
        self.assertIsNone(work_removal.fleet_ids(None))


if __name__ == '__main__':
    unittest.main()
