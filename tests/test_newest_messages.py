"""The message list and its words (machine/search/newest.py): the same rows in the same order as the one query that sorted
every message, and work that goes by what is shown, not by what is stored."""
import datetime as dt
import itertools
import json
import random
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from machine import message_seal
from machine import timeutil
from machine.main import Store
from machine.search import newest
from machine.sources import browser_history

NOW = dt.datetime(2026, 6, 1, 9, tzinfo=dt.timezone.utc)
KINDS = ('gmail.message', 'slack.message', 'calendar.event', 'whatsapp.message')


def sorted_all(db, accounts, current, *, match=None, kinds=None, since='', days=None):
    """The query the list was before: every message that fits, sorted."""
    sql, args = ('SELECT e.id FROM events e WHERE e.account_id IN (SELECT value FROM json_each(?)) AND e.deleted=0 AND '
                 + browser_history.SHOWN.format(e='e')), [json.dumps(accounts)]
    for part, values in ((' AND e.occurred_at>=?', [since] if since else []), (' AND e.occurred_at>=? AND e.occurred_at<?', days or []),
                         (' AND e.kind IN (SELECT value FROM json_each(?))', [json.dumps(kinds)] if kinds else []),
                         (' AND e.id IN (SELECT rowid FROM event_search WHERE event_search MATCH ?)', [match] if match is not None else [])):
        if values:
            sql, args = sql + part, args + list(values)
    sql += (" ORDER BY CASE WHEN e.kind='calendar.event' AND e.occurred_at>=? THEN 0 ELSE 1 END,"
            " CASE WHEN e.kind='calendar.event' AND e.occurred_at>=? THEN e.occurred_at END ASC, e.occurred_at DESC,e.id DESC")
    return [r[0] for r in db.execute(sql, (*args, current, current))]


class Newest(unittest.TestCase):
    PROTECT = None

    def setUp(self):
        timeutil.pin(NOW)
        self.addCleanup(timeutil.pin, None)

    def store(self, count, seed=1, words=('budget', 'garden', 'zebra')):
        """count messages over a year and two months ahead, in three accounts; their ids don't follow their times."""
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        store, rnd = Store(Path(temp.name) / 'events.sqlite', protect=self.PROTECT), random.Random(seed)
        shares = (.8, .1, .002)
        events = []
        for n in range(count):
            kind = rnd.choice(KINDS)
            at = NOW + dt.timedelta(minutes=rnd.randrange(-525600, 86400 if kind == 'calendar.event' else 0) // 30 * 30)
            events.append({'account_id': rnd.choice(('a', 'b', 'c')), 'source_id': f's{n}', 'kind': kind, 'occurred_at': at.isoformat(),
                           'title': f'Message {n}', 'body': ' '.join(w for w, share in zip(words, shares) if rnd.random() < share) or 'other',
                           'metadata': {'from': f'Person {n % 7} <p{n % 7}@a.example>', 'to': f'q{n % 5}@B.example'} if n % 11 else {}, 'deleted': False})
        for account in ('a', 'b', 'c'):
            store.commit_page(account, {}, [e for e in events if e['account_id'] == account])
        with store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id%17=0')
        return store

    def test_the_same_as_sorting_them_all(self):
        store = self.store(1500)
        with store.connect() as db:
            for few, stretch, walked in ((newest.FEW, newest.STRETCH, newest.WALKED), (5, 20, 10 ** 6), (5, 20, 60)):
                with mock.patch.multiple(newest, FEW=few, STRETCH=stretch, STRETCH_MOST=stretch * 4, WALKED=walked):
                    for words, accounts, kinds, more in itertools.product(
                            (None, 'budget', 'garden', 'zebra', 'budget garden', 'nowhere'), (['a', 'b', 'c'], ['b']),
                            (None, ['gmail.message', 'slack.message'], ['calendar.event']),
                            ({}, {'since': (NOW - dt.timedelta(days=30)).isoformat()},
                             {'days': ((NOW - dt.timedelta(days=90)).isoformat(), (NOW + dt.timedelta(days=9)).isoformat())})):
                        asked = {'match': message_seal.match(db, words.split(), ' AND ') if words else None, 'kinds': kinds, **more}
                        with self.subTest(few=few, walked=walked, words=words, accounts=accounts, kinds=kinds, **more):
                            self.assertEqual([r['id'] for r in newest.rows(db, accounts, NOW.isoformat(), **asked)],
                                             sorted_all(db, accounts, NOW.isoformat(), **asked))

    def test_the_first_ones_from_either_end(self):
        """filter_messages by time, channel and account: what sorting every message of those kinds gave."""
        store = self.store(1500)
        day = lambda n: (NOW + dt.timedelta(days=n)).isoformat()
        with store.connect() as db:
            for stretch, walked in ((newest.STRETCH, newest.LOOKED), (20, 10 ** 6), (20, 60)):
                with mock.patch.multiple(newest, STRETCH=stretch, STRETCH_MOST=stretch * 4, LOOKED=walked):
                    for accounts, kinds, oldest, limit, after, before in itertools.product(
                            (['a', 'b', 'c'], ['b'], ['nobody']), (list(KINDS), ['slack.message'], ['teams.message'], ['teams.message', 'calendar.event']),
                            (False, True), (1, 200, 5000), (None, '', day(-90), day(400)), (None, '', day(-30), day(-800))):
                        sql = ('SELECT id FROM events WHERE deleted=0 AND account_id IN (SELECT value FROM json_each(?)) AND kind IN (SELECT value FROM json_each(?))'
                               + ' AND occurred_at>=?' * bool(after) + ' AND occurred_at<?' * bool(before)
                               + (' ORDER BY occurred_at,id' if oldest else ' ORDER BY occurred_at DESC,id DESC') + ' LIMIT ?')
                        wanted = [r[0] for r in db.execute(sql, (json.dumps(accounts), json.dumps(kinds), *(v for v in (after, before) if v), limit))]
                        with self.subTest(walked=walked, accounts=accounts, kinds=kinds, oldest=oldest, limit=limit, after=after, before=before):
                            self.assertEqual(newest.first_ids(db, accounts, kinds, limit, after=after, before=before, oldest=oldest), wanted)

    def test_by_a_name_by_ids_and_by_words(self):
        """What filter_messages narrows with, alone and together, against one query with all of it."""
        store = self.store(900)
        with store.connect() as db:
            some = set(range(1, 900, 3))
            for walked, who, among, words, oldest, before, accounts in itertools.product(
                    (newest.LOOKED, 60), (None, 'p3@a', 'nobody', ''), (None, some, set()), (None, 'garden', 'nowhere'),
                    (False, True), ('', (NOW - dt.timedelta(days=60)).isoformat()), (['a', 'b', 'c'], ['b'])):
                match = message_seal.match(db, words.split(), ' AND ') if words else None
                sql, args = 'SELECT id,occurred_at FROM events WHERE deleted=0 AND account_id IN (SELECT value FROM json_each(?)) AND kind<>?', [json.dumps(accounts), KINDS[1]]
                if who is not None:
                    sql, args = sql + " AND (instr(lower(json_extract(metadata,'$.from')),?) OR instr(lower(json_extract(metadata,'$.to')),?))", [*args, who, who]
                if match is not None:
                    sql, args = sql + ' AND id IN (SELECT rowid FROM event_search WHERE event_search MATCH ?)', [*args, match]
                rows = [r for r in db.execute(sql, args) if (among is None or r['id'] in among) and (not before or r['occurred_at'] < before)]
                wanted = [r['id'] for r in sorted(rows, key=lambda r: (r['occurred_at'], r['id']), reverse=not oldest)][:30]
                with self.subTest(walked=walked, who=who, among=among and len(among), words=words, oldest=oldest, before=before, accounts=accounts), \
                        mock.patch.multiple(newest, STRETCH=20, LOOKED=walked):
                    self.assertEqual(newest.first_ids(db, accounts, [KINDS[0], *KINDS[2:]], 30, before=before, oldest=oldest, who=who, among=among, match=match), wanted)
                    if who is not None and among is None and match is None:  # before the index of From and To is made
                        with mock.patch.object(newest, 'by_name', return_value=False):
                            self.assertEqual(newest.first_ids(db, accounts, [KINDS[0], *KINDS[2:]], 30, before=before, oldest=oldest, who=who), wanted)

    def test_the_walk_searches_the_time_index_between_its_bounds(self):
        with self.store(50).connect() as db:
            for walk in (newest.WALK_NEWEST, newest.WALK_OLDEST):
                plan = [r['detail'] for r in db.execute('EXPLAIN QUERY PLAN ' + walk, {'account': 'a', 'after': None, 'before': None})]
                self.assertEqual(plan, ['SEARCH events USING COVERING INDEX events_account_time (account_id=? AND occurred_at>? AND occurred_at<?)'])

    def test_the_list_itself(self):
        store = self.store(600)
        with store.connect() as db:
            wanted = sorted_all(db, ['a', 'c'], NOW.isoformat(), match=message_seal.match(db, ['budget'], ' AND '))
        self.assertEqual([r['id'] for r in store.events(['a', 'c'], 'budget', 25)], wanted[:25])
        self.assertEqual([r['id'] for r in store.events(['a', 'c'], 'budget', 25, visible=lambda db: lambda r: r['id'] % 2)],
                         [i for i in wanted if i % 2][:25])

    def test_four_times_the_messages_is_not_more_work(self):
        def steps(store, *asked):
            count = [0]

            def tick():
                count[0] += 1
                return 0
            with store.connect() as db:
                db.set_progress_handler(tick, 10)
                if asked[:1] == ('first',):
                    newest.first_ids(db, ['a', 'b', 'c'], KINDS, 40, oldest=asked[1])
                else:
                    list(itertools.islice(newest.rows(db, ['a', 'b', 'c'], NOW.isoformat(), **{
                        'match': message_seal.match(db, list(asked), ' AND ') if asked else None}), 40))
                db.set_progress_handler(None, 0)
            return count[0]
        with mock.patch.multiple(newest, FEW=100, STRETCH=100):
            small, big = self.store(1500), self.store(6000)
            for words in ((), ('budget',), ('first', False), ('first', True)):
                self.assertLess(steps(big, *words), 1.6 * steps(small, *words), words)


class SealedNewest(Newest):
    """The same on a protected store, where the word index holds hashes."""
    PROTECT = True


if __name__ == '__main__':
    unittest.main()
