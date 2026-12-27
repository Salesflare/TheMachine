"""The keyword ranking of a question over a large history (machine/search/word_ranking.py): the rare words choose what is
scored, common words alone take the newest, one ranking serves the searches that ask it, and one typed over stops."""
import random
import tempfile
import threading
import unittest
import urllib.parse
from pathlib import Path
from unittest import mock

from machine import message_seal
from machine.main import App, Store
from machine.search import embeddings, word_ranking
from machine.store import event_counts
from machine.web import newest
from machine.web.handler import make_handler

COMMON, OFTEN, RARE = 'budget', 'garden', 'zebra'
IN_ORDER = embeddings.in_order
LIMITS = {'SMALL': 50, 'CHOOSE': 200, 'ALL': 300, 'KEEP': 150, 'ENOUGH': 30, 'CHECK': 200}


class WordRanking(unittest.TestCase):
    PROTECT = None

    @classmethod
    def setUpClass(cls):
        cls.store = cls.made(cls.addClassCleanup)

    @classmethod
    def made(cls, cleanup):
        temp = tempfile.TemporaryDirectory()
        cleanup(temp.cleanup)
        store, rnd = Store(Path(temp.name) / 'events.sqlite', protect=cls.PROTECT), random.Random(3)
        store.commit_page('a', {}, [cls.row(n, ' '.join([COMMON] * (rnd.random() < .8) + [OFTEN] * (rnd.random() < .5) + [RARE] * (n % 40 == 0) + ['filler'] * rnd.randrange(1, 40)))
                                    for n in range(1500)])
        return store

    @staticmethod
    def row(n, body, account='a', kind='gmail.message', title='Message'):
        return {'account_id': account, 'source_id': f'{account}{n}', 'kind': kind, 'occurred_at': '2026-05-01T09:00:00+00:00', 'title': title, 'body': body, 'metadata': {}, 'deleted': False}

    def setUp(self):
        word_ranking._kept.clear()
        self.enterContext(mock.patch.multiple(word_ranking, **LIMITS))

    def every(self, db, query, more=''):
        return [r[0] for r in db.execute('SELECT rowid FROM event_search WHERE event_search MATCH ?' + more + ' ORDER BY rank,rowid', (message_seal.match(db, query.split(), ' OR '),))]

    def ranks(self):
        """How many rankings are made while it is on."""
        return mock.patch.object(word_ranking, '_rank', side_effect=word_ranking._rank)

    def test_a_rare_word_chooses_and_the_common_ones_still_score(self):
        """Every message with the rare word comes as ranking every match has it: with the common words too first."""
        with self.store.connect() as db:
            got = embeddings.fts_ids(db, ['a'], f'{COMMON} {RARE} {OFTEN}', 30)
            scores = dict(db.execute(word_ranking.SCORES, (message_seal.match(db, [COMMON, RARE, OFTEN], ' OR '), 0)).fetchall())
            self.assertEqual([round(scores[i], 6) for i in got], [round(scores[i], 6) for i in self.every(db, f'{COMMON} {RARE} {OFTEN}')[:30]])

    def test_only_common_words_take_the_newest_that_have_them_all(self):
        with self.store.connect() as db:
            both = {r[0] for r in db.execute('SELECT rowid FROM event_search WHERE event_search MATCH ?', (message_seal.match(db, [COMMON, OFTEN], ' AND '),))}
            newest_200 = set(sorted(both)[-200:])
            self.assertGreater(len(both), 400)
            self.assertLessEqual(set(embeddings.fts_ids(db, ['a'], f'{COMMON} {OFTEN}', 30)), newest_200)
            self.assertEqual(len(embeddings.fts_ids(db, ['a'], 'what did the ' + COMMON, 30)), 30)

    def test_few_with_the_rare_word_are_filled_with_the_common_ones(self):
        with self.store.connect() as db:
            rare = set(self.every(db, RARE))
            got = embeddings.fts_ids(db, ['a'], f'{RARE} {COMMON} {OFTEN}', 60)
            self.assertEqual((set(got[:len(rare)]), len(got)), (rare, 60))

    def test_a_narrow_search_still_finds_all_it_did(self):
        """What the kept places hold too little of is ranked whole, as before."""
        store = self.made(self.addCleanup)
        store.commit_page('b', {}, [self.row(n, f'{COMMON} {OFTEN} ' + 'filler ' * 60, 'b') for n in range(3)])
        store.commit_page('c', {}, [self.row(n, f'{COMMON} {OFTEN} filler', 'c') for n in range(400)])
        with store.connect() as db:
            self.assertEqual(len(embeddings.fts_ids(db, ['b'], f'{COMMON} {OFTEN}', 10)), 3)
            self.assertEqual(embeddings.fts_ids(db, ['nobody'], f'{COMMON} {OFTEN}', 10), [])

    def test_accounts_with_few_messages_give_all_theirs_and_read_no_others(self):
        """Browser history among a million messages: its matches in the order ranking everything has them, and no message of
        another account is read on the way."""
        store, rnd = self.made(self.addCleanup), random.Random(5)
        store.commit_page('b', {}, [self.row(n, f'{COMMON} ' + f'{OFTEN} ' * (n % 3) + 'filler ' * rnd.randrange(50, 90), 'b') for n in range(80)])
        with store.connect() as db:
            for query in (f'{COMMON} {OFTEN}', f'{COMMON} {OFTEN} {RARE}', OFTEN, RARE):
                theirs = {r[0] for r in db.execute("SELECT id FROM events WHERE account_id='b'")}
                scores = dict(db.execute(word_ranking.SCORES, (message_seal.match(db, query.split(), ' OR '), 0)).fetchall())
                every = sorted((i for i in scores if i in theirs), key=lambda i: (round(scores[i], 9), i))
                read = []
                with mock.patch.object(embeddings, 'in_order', side_effect=lambda db, asked, order, visible=None: read.extend(order) or IN_ORDER(db, asked, order, visible)):
                    self.assertEqual(embeddings.fts_ids(db, ['b'], query, 60, few=True), every[:60])
                self.assertLessEqual(set(read), theirs)
            self.assertEqual(embeddings.fts_ids(db, ['nobody'], f'{COMMON} {OFTEN}', 10, few=True), [])
            with mock.patch.multiple(word_ranking, FEW=20, THEIR_NEWEST=20):  # accounts that hold more: only common words take the newest
                word_ranking._kept.clear()
                self.assertEqual(set(embeddings.fts_ids(db, ['b'], COMMON, 60, few=True)), set(sorted(theirs)[-20:]))
                self.assertEqual(len(embeddings.fts_ids(db, ['b'], f'{COMMON} {RARE}', 80, few=True)), 80)

    def test_only_what_an_index_can_list_is_ranked_and_it_comes_as_ranking_everything_has_it(self):
        """One person's messages, some days', a small account's: the matches ranking everything has, in its order, and no other message is read."""
        store = self.made(self.addCleanup)
        store.commit_page('b', {}, [{**self.row(n, f'{COMMON} ' + f'{OFTEN} ' * (n % 4) + 'filler ' * (n % 37), 'b'), 'occurred_at': f'2026-06-{n % 28 + 1:02d}T09:00:00+00:00'} for n in range(90)])
        store.commit_page('c', {}, [self.row(n, f'{COMMON} {OFTEN} filler', 'c') for n in range(400)])
        hers, days = list(range(3, 1500, 11)), ('2026-06-02T00:00:00+00:00', '2026-06-09T00:00:00+00:00')
        with store.connect() as db, mock.patch.object(word_ranking, 'SHARE', 5):
            event_counts.by_account(db)  # as the list of messages does
            account = dict(db.execute('SELECT id,account_id FROM events').fetchall())
            when = dict(db.execute('SELECT id,occurred_at FROM events').fetchall())
            for query in (f'{COMMON} {OFTEN}', f'{RARE} {COMMON}', RARE, 'nowhere'):
                every = self.every(db, query)
                for asked, more, fits in ((['a'], {'only_ids': hers}, lambda i: i in hers), (['a', 'b'], {'days': days}, lambda i: account[i] == 'b' and days[0] <= when[i] < days[1]),
                                          (['a', 'b'], {'days': days, 'only_ids': hers}, lambda i: False), (['b'], {}, lambda i: account[i] == 'b'), (['a'], {'only_ids': []}, lambda i: False)):
                    read = set()

                    def order(db, asked, order, visible=None):
                        return IN_ORDER(db, asked, (read.add(i) or i for i in order), visible)
                    with self.subTest(query=query, more=list(more)), mock.patch.object(embeddings, 'in_order', side_effect=order):
                        self.assertEqual(embeddings.fts_ids(db, asked, query, 25, **more), [i for i in every if fits(i)][:25])
                        self.assertLessEqual(read, {*hers} if 'only_ids' in more else {i for i in account if fits(i)})

    def test_an_index_alone_lists_them(self):
        with self.store.connect() as db:
            self.assertFalse(db.execute("SELECT count(*) FROM sqlite_master WHERE name='sqlite_stat1'").fetchone()[0])  # as on every Machine
            for sql in (*word_ranking.RANKED_AMONG.values(), word_ranking.IN_DAYS):
                plan = [r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql, dict.fromkeys(('words', 'ids', 'accounts', 'since', 'until', 'low', 'high', 'most')))]
                self.assertTrue(all('COVERING INDEX' in step for step in plan if ' events ' in f'{step} '), plan)

    def test_one_ranking_for_all_that_ask_it_until_a_message_comes_in(self):
        query = f'{COMMON} {OFTEN}'
        with self.ranks() as made:
            with self.store.connect() as db:
                first = embeddings.fts_ids(db, ['a'], query, 40)
                embeddings.best_word_hits(db, ['a'], query, 1)
            with self.store.connect() as db:
                self.assertEqual(embeddings.fts_ids(db, ['a'], query, 40), first)
            self.assertEqual(made.call_count, 1)
            self.store.commit_page('a', {}, [self.row('new', f'{COMMON} {OFTEN}')])
            with self.store.connect() as db:
                new = db.execute("SELECT id FROM events WHERE source_id='anew'").fetchone()[0]
                self.assertIn(new, embeddings.fts_ids(db, ['a'], query, 40))
            self.assertEqual(made.call_count, 2)
            self.store.commit_page('a', {}, [self.row('new', 'nothing of it')])  # as long as it was, other words
            with self.store.connect() as db:
                self.assertNotIn(new, embeddings.fts_ids(db, ['a'], query, 40))

    def test_a_deleted_message_never_comes_from_a_kept_ranking(self):
        query = f'{COMMON} {OFTEN}'
        with self.store.connect() as db:
            first = embeddings.fts_ids(db, ['a'], query, 5)[0]
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (first,))
        with self.store.connect() as db:
            self.assertNotIn(first, embeddings.fts_ids(db, ['a'], query, 40))

    def test_two_that_ask_it_at_once_make_it_once(self):
        began, go, found = threading.Event(), threading.Event(), []
        real = word_ranking._rank

        def slow(*args):
            began.set()
            go.wait(20)
            return real(*args)

        def ask():
            with self.store.connect() as db:
                found.append(embeddings.fts_ids(db, ['a'], f'{COMMON} {OFTEN}', 40))
        with mock.patch.object(word_ranking, '_rank', side_effect=slow) as made:
            threads = [threading.Thread(target=ask, daemon=True) for _ in range(3)]
            threads[0].start()
            self.assertTrue(began.wait(20))
            for t in threads[1:]:
                t.start()
            go.set()
            for t in threads:
                t.join(20)
            self.assertEqual((made.call_count, len(found)), (1, 3))
        self.assertEqual(found[0], found[1])

    def test_one_typed_over_stops_and_the_next_that_asks_it_gets_it(self):
        looks = []

        def over():
            looks.append(1)
            return len(looks) > 2  # it is typed over while the ranking runs
        with self.store.connect() as db:
            with self.assertRaises(word_ranking.TypedOver), word_ranking.stopping(over):
                embeddings.fts_ids(db, ['a'], f'{COMMON} {OFTEN}', 40)
            self.assertEqual((len(looks) > 2, len(word_ranking._kept)), (True, 0))
            self.assertEqual(len(embeddings.fts_ids(db, ['a'], f'{COMMON} {OFTEN}', 40)), 40)  # the same connection goes on


class SealedWordRanking(WordRanking):
    """The same on a protected store, where the word index holds hashes."""
    PROTECT = True


class TypedOver(unittest.TestCase):
    def test_any_newer_search_of_the_page_is_over_an_older_one(self):
        searches = newest.Newest()
        over = searches.over('abcd1234.4')
        with searches.turn('abcd1234.4', 'words'), searches.turn('other123.9'):
            self.assertFalse(over())
        with searches.turn('abcd1234.5', 'words'):
            self.assertTrue(over())  # also the full search beside it, of the other kind
        self.assertIsNone(searches.over(''))

    def test_the_page_gets_nothing_for_one_that_was_stopped(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        app = object.__new__(App)
        app.store = Store(Path(temp.name) / 'events.sqlite')
        app.config = {'accounts': [{'id': 'a'}], 'embeddings': {'url': 'http://127.0.0.1:1', 'model': 'made-up', 'dims': 2}}
        app.store.commit_page('a', {}, [WordRanking.row(1, 'budget garden')])
        handler, real, running, typed = make_handler(app), embeddings.fts_ids, threading.Event(), threading.Event()

        def ask(turn):
            said = []

            class Request:
                events_found = handler.events_found

                def output(self, status, body):
                    said.append((status, [r['title'] for r in body]))
            handler.get_api_events(Request(), urllib.parse.urlsplit(f'/api/events?account=all&words=1&q=budget&turn=abcd1234.{turn}'))
            return said[0]

        def slow(db, *args, **more):
            if not typed.is_set():
                running.set()
                typed.wait(20)
                with word_ranking.stoppable(db):  # as a long ranking: it looks now and then
                    db.execute('WITH RECURSIVE n(i) AS (SELECT 1 UNION ALL SELECT i+1 FROM n) SELECT count(*) FROM n').fetchone()
            return real(db, *args, **more)
        got = {}
        with mock.patch.object(embeddings, 'fts_ids', side_effect=slow):
            first = threading.Thread(target=lambda: got.update(first=ask(1)), daemon=True)
            first.start()
            self.assertTrue(running.wait(20))
            second = threading.Thread(target=lambda: got.update(second=ask(2)), daemon=True)
            second.start()
            typed.set()
            for thread in (first, second):
                thread.join(30)
        self.assertEqual(got, {'first': (200, []), 'second': (200, ['Message'])})


if __name__ == '__main__':
    unittest.main()
