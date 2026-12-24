"""The page of somebody the owner meets all the time: hundreds of meetings, on several calendars, with notes, a transcript or a
Zoom summary. Which rows are one meeting, and what belongs to it, is as it was when each was read against all others."""
import datetime as dt
import itertools
import json
import random
import unittest
from unittest.mock import patch

from machine.graph import core as graph
from machine.shared_graph import copies
from machine.shared_graph import core as sg
import test_graph as tg

WHO = 'kim@initech.example'


def copies_before(rows):
    """_meeting_copies as it was, from every meeting opened."""
    seen, out = {}, {}
    for i, title, at, m in rows:
        keys = [('when', at, ' '.join(title.split()).casefold()), *([('uid', m['ical_uid'], at)] if m.get('ical_uid') else [])]
        kept = next((seen[k] for k in keys if k in seen), None)
        if kept is None:
            out[i], kept = [], i
        else:
            out[kept].append(i)
            out[i] = None
        for k in keys:
            seen.setdefault(k, kept)
    return out


class CloseColleague(unittest.TestCase):
    setUp, add, build = tg.Graph.setUp, tg.Graph.add, tg.Graph.build

    def met(self, rng, n=160):
        start = tg.NOW if isinstance(tg.NOW, dt.datetime) else graph.parse_time(tg.NOW)
        self.add(*[{'account_id': rng.choice(('work', 'home')), 'source_id': f'cal-{i}', 'kind': 'calendar.event',
                    'occurred_at': (start - dt.timedelta(hours=rng.randrange(70))).isoformat(), 'title': rng.choice(('Weekly', 'weekly ', 'Plan')), 'body': '', 'deleted': False,
                    'metadata': {'n': i, 'attendees': [{'email': WHO}, {'email': 'sam@acme.com', 'self': True}], **({'ical_uid': f'u{rng.randrange(6)}'} if rng.random() < .6 else {})}}
                   for i in range(n)])
        self.build()

    def test_copies_are_as_when_every_meeting_was_opened(self):
        self.met(random.Random(5))
        with self.store.connect() as db:
            rows = [(r['id'], r['title'], r['occurred_at'], json.loads(r['metadata'])) for r in db.execute("SELECT * FROM events WHERE kind='calendar.event' ORDER BY id")]
            found = graph._meeting_copies(db, [r[0] for r in rows])
        self.assertEqual(found, copies_before(rows))
        self.assertTrue(any(found.values()) and [] in found.values() and None in found.values())

    def test_a_meeting_is_opened_once_until_it_changes(self):
        self.met(random.Random(5))
        with self.store.connect() as db:
            ids = [r[0] for r in db.execute("SELECT id FROM events WHERE kind='calendar.event' ORDER BY id")]
            before = graph._meeting_copies(db, ids)
            with patch.object(copies, 'hash', side_effect=hash, create=True) as made:
                self.assertEqual(graph._meeting_copies(db, ids), before)
                marks = made.call_count
            kept = next(i for i, same in before.items() if same)
            other = before[kept][0]
            m = json.loads(db.execute('SELECT metadata FROM events WHERE id=?', (other,)).fetchone()[0])
            m.pop('ical_uid', None)
            db.execute("UPDATE events SET title='Something else',metadata=? WHERE id=?", (json.dumps(m), other))
            with patch.object(copies, 'hash', side_effect=hash, create=True) as made:
                now = graph._meeting_copies(db, ids)
            self.assertIn(made.call_count - marks, (1, 2))  # its title, and an iCalUID when it has one
            rows = [(r['id'], r['title'], r['occurred_at'], json.loads(r['metadata'])) for r in db.execute("SELECT * FROM events WHERE kind='calendar.event' ORDER BY id")]
        self.assertEqual(now, copies_before(rows))
        self.assertEqual(now[other], [])

    def test_what_is_opened_ahead_is_what_the_page_asks(self):
        self.add(*[tg.mail(d, f'Kim <{WHO}>', 'sam@acme.com') for d in range(1, 9)])
        self.met(random.Random(9), 40)
        accounts = [{'id': 'work'}, {'id': 'home'}]
        copies._identities.clear()
        copies._meetings.clear()
        with self.store.connect() as db:
            mails = [r[0] for r in db.execute("SELECT e.id FROM graph_events g JOIN events e ON e.id=g.event_id WHERE g.node_id=? AND e.kind='gmail.message'", ('email:' + WHO,))]
            copies.ahead(db, accounts, ['email:' + WHO, 'email:nobody@initech.example'])
            self.assertTrue(copies._meetings and mails and set(mails) <= set(copies._identities))
            kept = {**copies._identities}, {**copies._meetings}
            graph.timeline(db, 'email:' + WHO, combine=lambda items: copies.combine(db, items, accounts, None, None, False))
            self.assertEqual((copies._identities, copies._meetings), kept)
            copies._identities.clear()
            copies.ahead(db, accounts, ['email:' + WHO], stop=lambda: True)
            self.assertFalse(copies._identities)

    def test_a_meeting_at_an_hour_of_its_own_is_not_opened(self):
        self.met(random.Random(6), 30)
        with self.store.connect() as db:
            rows = db.execute("SELECT id,occurred_at FROM events WHERE kind='calendar.event'").fetchall()
            alone = {i for i, at in rows if sum(at == other for _, other in rows) == 1}
            opened, real = set(), json.loads
            with patch.object(graph.json, 'loads', lambda text: opened.add(text) or real(text)):
                graph._meeting_copies(db, [r[0] for r in rows])
            self.assertTrue(alone)
            self.assertEqual(len(opened & {r[0] for r in db.execute('SELECT metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(alone)),))}), 0)

    def test_notes_transcripts_and_zoom_are_the_meetings_own_with_and_without_statistics(self):
        self.met(random.Random(7), 40)
        with self.store.connect() as db:
            cal = db.execute("SELECT id,account_id,occurred_at FROM events WHERE kind='calendar.event' ORDER BY id").fetchall()
            other = {'work': 'home', 'home': 'work'}
            made = []
            for n, (i, account, at) in enumerate(cal):
                prefix, kind = (('notes', 'meeting.notes'), ('machine-notes', 'meeting.notes'), ('transcript', 'meeting.transcript'), ('notes', 'meeting.transcript'))[n % 4]
                made.append({'account_id': other[account] if n % 5 == 0 else account, 'source_id': f'{prefix}:{i}', 'kind': kind, 'occurred_at': at,
                             'title': 'Notes', 'body': 'Text', 'deleted': n % 7 == 0, 'metadata': {}})
            for n, minutes in enumerate((-5000, *range(-90, 90, 7))):
                made.append({'account_id': 'work', 'source_id': f'zoom-{n}', 'kind': 'zoom.summary', 'title': 'Call', 'body': '', 'deleted': False, 'metadata': {},
                             'occurred_at': (graph.parse_time(cal[0][2]) + dt.timedelta(minutes=minutes)).isoformat()})
        self.add(*made)
        for statistics in (False, True):
            with self.store.connect() as db:
                if statistics:
                    db.execute('ANALYZE')
                own = {r[0] for r in db.execute(
                    "SELECT n.id FROM events n JOIN events m ON m.kind='calendar.event' AND n.account_id=m.account_id AND n.deleted=0 AND ((n.kind='meeting.notes' AND "
                    "n.source_id IN ('notes:' || m.id,'machine-notes:' || m.id)) OR (n.kind='meeting.transcript' AND n.source_id='transcript:' || m.id))")}
                near = {i for (i, at), m in itertools.product([tuple(r) for r in db.execute("SELECT id,occurred_at FROM events WHERE kind='zoom.summary'")], cal)
                        if abs(graph.parse_time(at) - graph.parse_time(m[2])) <= graph.ZOOM_NEAR}
                self.assertTrue(own and near and len(near) < 27)
                found = {i['id'] for i in graph.timeline(db, 'email:' + WHO, 'meetings', limit=1000, most=1000)['items'] if i['type'] == 'event'}
                kinds = {r[0] for r in db.execute("SELECT id FROM events WHERE kind IN ('meeting.notes','meeting.transcript','zoom.summary')")}
                self.assertEqual(found & kinds, own | near)
                self.assertEqual(sg._items(db, [c[0] for c in cal]), {c[0] for c in cal} | own)

    def test_a_zoom_summary_of_a_meeting_stored_in_two_time_zones(self):
        day = graph.parse_time(tg.NOW).date() if isinstance(tg.NOW, str) else tg.NOW.date()
        day = (day - dt.timedelta(days=2)).isoformat()
        self.add(*[{'account_id': 'work', 'source_id': f'zone-{n}', 'kind': 'calendar.event', 'occurred_at': day + at, 'title': 'Plan', 'body': '', 'deleted': False,
                    'metadata': {'n': n, 'attendees': [{'email': WHO}, {'email': 'sam@acme.com', 'self': True}]}} for n, at in enumerate(('T05:00:00-05:00', 'T10:00:00+00:00'))],
                 {'account_id': 'work', 'source_id': 'zoom-zone', 'kind': 'zoom.summary', 'occurred_at': day + 'T10:15:00+00:00', 'title': 'Call', 'body': '', 'deleted': False, 'metadata': {}})
        self.build()
        with self.store.connect() as db:
            self.assertIn('zoom.summary', [i.get('kind') for i in graph.timeline(db, 'email:' + WHO, 'meetings')['items']])

    def test_notes_are_looked_up_by_their_own_ids(self):
        self.met(random.Random(8), 20)
        with self.store.connect() as db:
            plans, real = [], db.execute

            class Asked:
                def __getattr__(self, name):
                    return getattr(db, name)

                def execute(self, sql, args=()):
                    if 'source_id IN' in sql:
                        plans.extend(r[3] for r in real('EXPLAIN QUERY PLAN ' + sql, args))
                    return real(sql, args)
            graph.timeline(Asked(), 'email:' + WHO)
        self.assertTrue(any('account_id=? AND source_id=?' in p for p in plans), plans)


if __name__ == '__main__':
    unittest.main()
