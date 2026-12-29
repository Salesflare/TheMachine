"""Take care of this, suggested on a to-do it fits (machine/app/care_hints.py, flag care_hints): on Try next's turn, at most once a
week, never after two times Not now. Made-up data."""
import datetime as dt
import json
import unittest

import test_try_next as base
from machine.app import try_next

NOW = base.NOW
DAY = dt.timedelta(days=1)


class CareHints(unittest.TestCase):
    run_sql, onboarded, group, event, pick, phone = (getattr(base.TryNext, n) for n in ('run_sql', 'onboarded', 'group', 'event', 'pick', 'phone'))

    def setUp(self):
        base.TryNext.setUp(self)
        self.config.update(care_hints=True, accounts=[{'id': 'me-gmail', 'service': 'gmail', 'email': 'sam@example.org', 'boundary': 'personal'}])

    def todo(self, sid, people=0, snoozed=0, days_ago=3, **columns):
        when = (NOW - dt.timedelta(days=days_ago)).isoformat()
        with self.store.connect() as db:
            ids = []
            for i in range(people):
                self.n += 1
                ids.append(db.execute('INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) VALUES(?,?,?,?,?,?,?,?,?)',
                                      ('me-gmail', f'{sid}-{i}', 'gmail.message', when, 'x', 'x', json.dumps({'from': f'Person {i} <p{i}@example.org>'}), 'h', when)).lastrowid)
            row = {'id': sid, 'dedupe_key': sid, 'title': 'Arrange the garden', 'body': '', 'event_ids': json.dumps(ids), 'account_ids': '["me-gmail"]', 'created_at': when, **columns}
            db.execute(f"INSERT INTO suggestions({','.join(row)}) VALUES({','.join('?' * len(row))})", tuple(row.values()))
            for i in range(snoozed):
                db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES(?,?,'snooze','','dashboard',?)", (f'{sid}-s{i}', sid, when))

    def view(self, current=NOW):
        got = try_next.care_view(self.store, current)
        if got:
            try_next.answer(self.store, 'care:' + got['id'], 'seen', current)
        return got

    def test_several_people_or_snoozed_again_and_again(self):
        self.todo('a1', people=2)
        self.assertIsNone(self.pick())
        self.todo('b1', people=3)
        self.assertEqual(self.pick(), 'care:b1')
        self.assertEqual(self.view(), {'id': 'b1', 'why': 'people'})
        self.assertIsNone(try_next.view(self.store, NOW))  # Try next has no turn that day

    def test_one_that_keeps_coming_back_goes_first(self):
        self.todo('b1', people=4)
        self.todo('c1', snoozed=3)
        self.assertEqual(self.pick(), 'care:c1')
        self.assertEqual(self.view()['why'], 'back')

    def test_one_person_writing_often_is_one(self):
        self.todo('b1', people=3)
        self.run_sql("UPDATE events SET metadata=?", json.dumps({'from': 'Sam <sam@example.org>'}))
        self.assertIsNone(self.pick())

    def test_the_owner_never_counts(self):
        self.todo('b1', people=3)
        self.run_sql("UPDATE events SET metadata=? WHERE source_id='b1-0'", json.dumps({'from': 'me@example.org', 'from_me': True}))
        self.assertIsNone(self.pick())

    def test_it_shares_try_nexts_turn_and_shows_once_a_week(self):
        self.event('whatsapp.message', 25)
        for sid in ('b1', 'b2', 'b3'):
            self.todo(sid, people=3)
        seen = []
        for n in range(16):
            day = NOW + n * DAY
            self.event('whatsapp.message', 25, days_ago=-n)
            self.pick(day)
            care, feature = self.view(day), try_next.view(self.store, day)
            if feature:
                try_next.answer(self.store, feature['id'], 'seen', day)
            self.assertFalse(care and feature)
            seen += [(n, 'care' if care else 'try')] if care or feature else []
        self.assertEqual([n for n, what in seen if what == 'care'][:1], [0])
        days = [n for n, what in seen if what == 'care']
        self.assertTrue(all(later - earlier >= 7 for earlier, later in zip(days, days[1:])), seen)
        self.assertTrue(all(later - earlier >= try_next.GAP_DAYS for (earlier, _), (later, _) in zip(seen, seen[1:])), seen)
        self.assertIn('try', [what for _, what in seen])

    def test_two_times_not_now_ends_it(self):
        for n in range(3):
            self.todo(f'b{n}', people=3)
        for n in range(2):
            day = NOW + 7 * n * DAY
            picked = self.pick(day)
            self.assertTrue(picked.startswith('care:'), n)
            self.view(day)
            try_next.answer(self.store, picked, 'never', day)
            self.assertIsNone(self.view(day))
        self.assertIsNone(self.pick(NOW + 40 * DAY))

    def test_never_twice_on_the_same_to_do(self):
        self.todo('b1', people=3)
        self.pick()
        self.view()
        self.assertIsNone(self.pick(NOW + 10 * DAY))

    def test_off_without_the_flag_goals_or_suggestions(self):
        self.todo('b1', people=3)
        for config in ({'care_hints': False}, {'goals': False}):
            self.assertIsNone(self.pick(config={**self.config, **config}))
        try_next.set_on(self.store, False)
        self.assertIsNone(self.pick())

    def test_closed_or_snoozed_meanwhile_it_is_gone(self):
        self.todo('b1', people=3)
        self.pick()
        for status in ('snoozed', 'completed'):
            self.run_sql("UPDATE suggestions SET status=? WHERE id='b1'", status)
            self.assertIsNone(self.view())

    def test_only_a_side_with_mail_or_chat(self):
        self.todo('b1', people=3)
        self.config['accounts'] = [{'id': 'me-gmail', 'service': 'google_calendar', 'email': 'sam@example.org'}]
        self.assertIsNone(self.pick())

    def test_try_nexts_measure_leaves_it_out(self):
        self.todo('b1', people=3)
        self.pick()
        self.view()
        with self.store.connect() as db:
            self.assertEqual(try_next.report(db)['shown']['picks'], 0)


if __name__ == '__main__':
    unittest.main()
