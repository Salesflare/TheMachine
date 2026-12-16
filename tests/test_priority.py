"""Effective priority (priority.py): the review's two optional words (importance, shape) are kept on the to-do, and
the open lists' tiers are worked out in code from them, an open promise of the owner's, a goal it helps, its people, a
deadline and the days since its last news. Urgency for notifications stays apart, agents' status never carries it, and
no model is asked. Made-up to-dos only; nothing is sent."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zoneinfo import ZoneInfo

import notify
import priority
import timeutil
import machine.main as machine_main
from machine.app import batch_review
from machine.app.status import compact_card
from machine.prompts.batch_review import instructions
from seams import patch_everywhere

NOW = '2026-11-06T09:00:00+00:00'
TODAY = dt.date(2026, 11, 6)
TZ = ZoneInfo('Europe/Brussels')


def ago(days):
    return (dt.datetime.fromisoformat(NOW) - dt.timedelta(days=days)).isoformat()


class Points(unittest.TestCase):
    def tier(self, quiet=0, committed=False, **card):
        return priority.tier(priority.points(card, committed, quiet, TODAY))

    def test_what_comes_ahead_and_what_falls_behind(self):
        self.assertEqual(self.tier(), 1, 'nothing said: as before')
        self.assertEqual(self.tier(importance='high'), 2)
        self.assertEqual(self.tier(importance='low'), 0)
        self.assertEqual(self.tier(helps='Close the seed round'), 2, 'a goal it helps comes ahead, as with goals alone')
        self.assertEqual(self.tier(committed=True), 1, 'a promise alone is not enough...')
        self.assertEqual(self.tier(committed=True, weight=1.2), 2, '...with someone the owner deals with regularly it is')
        self.assertEqual(self.tier(weight=4), 1, 'closeness alone never jumps the list')
        self.assertEqual(self.tier(due='2026-11-11'), 2, 'a deadline within a week')
        self.assertEqual(self.tier(due='2026-11-20'), 1)

    def test_time_moves_rising_up_and_fading_down(self):
        self.assertEqual([self.tier(q, shape='rising') for q in (0, 3, 9, 30)], [1, 1, 2, 2])
        self.assertEqual([self.tier(q, shape='fading') for q in (0, 3, 6, 30)], [1, 1, 0, 0])
        self.assertEqual(self.tier(30, importance='high', shape='fading'), 1, 'important but fading: no longer ahead after a while')
        self.assertEqual(self.tier(30), 1, 'steady: silence alone changes nothing')

    def test_only_known_words_are_kept(self):
        self.assertEqual(priority.clean('high', 'fading'), ('high', 'fading'))
        self.assertEqual(priority.clean('urgent', 'steady'), (None, None))
        self.assertEqual(priority.clean(3, ['rising']), (None, None))

    def test_open_order_puts_tiers_after_due_soon(self):
        local = dt.datetime.fromisoformat(NOW).astimezone(TZ)
        rows = [{'id': 'new', 'created_at': ago(0)}, {'id': 'ahead', 'created_at': ago(5), 'priority': 2},
                {'id': 'behind', 'created_at': ago(0.5), 'priority': 0}, {'id': 'due', 'created_at': ago(9), 'due': '2026-11-06', 'priority': 0}]
        self.assertEqual([r['id'] for r in notify.open_order(rows, local)], ['due', 'ahead', 'new', 'behind'])
        plain = [{k: v for k, v in r.items() if k != 'priority'} for r in rows]
        self.assertEqual([r['id'] for r in notify.open_order(plain, local)], ['due', 'new', 'behind', 'ahead'], 'without tiers: as before')

    def test_older_safety_tasks_can_still_be_urgent(self):
        self.assertEqual(priority.urgency({'title': 'Follow up on the **911** call'}), 2)
        self.assertEqual(priority.urgency({'body': 'Check in because their safety is at risk.'}), 2)
        self.assertEqual(priority.urgency({'title': 'Review safety training and invoice 911'}), 0)

    def test_lift_puts_a_goal_ahead_and_out_of_older(self):
        cards = [{'id': 'a', 'status': 'pending', 'priority': 1, 'priority_points': 0, 'helps': 'Grow the shop', 'older': ago(8)},
                 {'id': 'b', 'status': 'pending', 'priority': 1, 'priority_points': 0, 'older': ago(8)}]
        priority.lift(cards)
        self.assertEqual([(c['priority'], 'older' in c) for c in cards], [(2, False), (1, True)])


class Stored(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        for p in (patch.object(timeutil, 'LOCAL_TZ', TZ), patch_everywhere(timeutil, 'now', return_value=NOW)):
            p.start()
            self.addCleanup(p.stop)
        self.store = machine_main.Store(Path(self.tmp.name) / 'events.sqlite')
        self.n = 0

    def event(self, days):
        self.n += 1
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': f'm{self.n}', 'kind': 'gmail.message', 'occurred_at': ago(days),
                                             'title': 'Quote', 'body': f'Could you send quote {self.n}?', 'metadata': {'from': f'sam{self.n}@client.example'},
                                             'deleted': False}])
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (f'm{self.n}',)).fetchone()[0]

    def row(self, sid):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())

    def test_the_reviews_words_are_kept_and_an_update_keeps_what_it_leaves_out(self):
        first = self.event(2)
        sid = self.store.suggest('k1', 'Renew the retainer', 'Owen asks about Q1.', [first], 'digest', importance='high', shape='rising')['id']
        self.assertEqual((self.row(sid)['importance'], self.row(sid)['shape']), ('high', 'rising'))
        self.store.suggest('k1', 'Renew the retainer', 'Owen asks again.', [first, self.event(1)], 'digest', card_id=sid, match=True)
        self.assertEqual((self.row(sid)['importance'], self.row(sid)['shape']), ('high', 'rising'), 'left out: kept')
        self.store.suggest('k1', 'Renew the retainer', 'Owen found someone else.', [first, self.event(0.5)], 'digest', card_id=sid, match=True, shape='fading')
        self.assertEqual((self.row(sid)['importance'], self.row(sid)['shape']), ('high', 'fading'))
        odd = self.store.suggest('k2', 'Call back', 'About the robots.', [self.event(1)], 'digest', importance='urgent', shape='soon')['id']
        self.assertEqual((self.row(odd)['importance'], self.row(odd)['shape']), (None, None))

    def test_importance_is_not_urgency(self):
        """How much it matters orders the list; it never makes a notification go sooner (urgent, deliver_after)."""
        plain = self.store.suggest('k1', 'Plain', 'One.', [self.event(1)], 'digest', work=True)
        high = self.store.suggest('k2', 'High', 'Two.', [self.event(1)], 'digest', work=True, importance='high', shape='rising')
        self.assertEqual(high['deliver_after'], plain['deliver_after'])
        self.assertEqual(self.row(high['id'])['urgent'], 0)

    def test_tiers_from_the_store_with_a_promise_and_the_days_since_news(self):
        ahead = self.store.suggest('k1', 'Send Tom the comments', 'Tom waits.', [self.event(4)], 'digest')['id']
        fading = self.store.suggest('k2', 'Answer the meetup invite', 'Lena asks.', [self.event(10)], 'digest', shape='fading')['id']
        plain = self.store.suggest('k3', 'Call the dentist', 'Book again.', [self.event(10)], 'digest')['id']
        with self.store.connect() as db:
            for sid, days in ((ahead, 4), (fading, 10), (plain, 10)):
                db.execute('UPDATE suggestions SET created_at=? WHERE id=?', (ago(days), sid))
            event = json.loads(db.execute('SELECT event_ids FROM suggestions WHERE id=?', (ahead,)).fetchone()[0])[0]
            db.execute("INSERT INTO promises(direction,who,what,check_at,event_id,account_id,status,created_at,updated_at) "
                       "VALUES('mine','Tom','send the comments',?,?,'work','open',?,?)", (NOW, event, ago(4), ago(4)))
            cards = [dict(r) for r in db.execute('SELECT * FROM suggestions')]
            cards[[c['id'] for c in cards].index(ahead)]['weight'] = 1.5
            priority.annotate(db, cards, NOW, TZ)
        self.assertEqual({c['id']: c['priority'] for c in cards}, {ahead: 2, fading: 0, plain: 1})

    def test_the_review_may_give_both_and_agents_never_see_the_tiers(self):
        self.assertIn('importance', batch_review.TODO_KEYS)
        self.assertIn('shape', batch_review.TODO_KEYS)
        text = instructions()
        self.assertIn('"importance": "high | low", "shape": "rising | fading"', text)
        self.assertLess(text.count('importance'), 3, 'one key and one short rule: the review stays lean')
        card = compact_card({'id': 'x', 'status': 'pending', 'title': 'T', 'body': 'B', 'importance': 'high', 'shape': 'rising',
                             'priority': 2, 'priority_points': 5})
        self.assertFalse({'importance', 'shape', 'priority', 'priority_points'} & set(card))


if __name__ == '__main__':
    unittest.main()
