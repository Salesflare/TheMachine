"""What a to-do's start and its reads may show (MessageReadsApp.read_rows): a few messages are each looked up by their own conversation,
more load all that is private. Both give the same messages, and a look that fails shows none."""
import random
import sqlite3
import unittest
from types import SimpleNamespace
from unittest import mock

import test_only_you_near as near
from machine.app import message_reads
from machine.graph import core as graph
from machine.knowledge import core as knowledge
from machine.shared_graph import core as shared_graph

AT = near.AT
SIDES = ('work', 'personal', None)


class ReadRowsPrivate(unittest.TestCase):
    PROTECT = True
    setUp, message, rows, change = near.OnlyYouNear.setUp, near.OnlyYouNear.message, near.OnlyYouNear.rows, near.OnlyYouNear.change

    def read(self, ids, area, few=True):
        """The ids read_rows shows, one way: each looked up, or all that is private loaded."""
        app = SimpleNamespace(store=self.store, config=self.config)
        with mock.patch.object(message_reads, 'FEW_ROWS', len(ids) if few else 0):
            return {r['id'] for r in message_reads.MessageReadsApp.read_rows(app, ['one', 'two'], area, ids, sources=True)}

    def both(self, ids, area, say=''):
        few, whole = self.read(ids, area), self.read(ids, area, few=False)
        self.assertEqual(few, whole, (say, area))
        alone = ids[:2] if len(ids) > 2 else ids
        self.assertEqual({i for i in alone if self.read([i], area)}, whole & set(alone), (say, area, 'one at a time'))
        return few

    def do(self, sql, *args):
        with self.store.connect() as db:
            db.execute(sql, args)

    def test_every_kind_of_conversation(self):
        """(conversation, what is said of it, the sides that may read it)."""
        everyone, nobody = set(SIDES), set()
        mail, chat, group = (lambda key: ('gmail.message', {'thread_id': key})), (lambda key: ('whatsapp.message', {'chat_id': key})), (lambda key: ('whatsapp.message', {'chat_id': key + '@g.us', 'is_group': True}))
        channel = lambda key: ('slack.message', {'channel_id': key, 'message_ts': '1.1', 'thread_ts': '1.0'})  # noqa: E731
        said = {'none': (None, None, everyone), 'shared': ('other', None, everyone), 'shared by hand': ('other', 'shared', everyone), 'sensitive': ('sensitive', None, nobody),
                'kept private': ('other', 'private', nobody), 'private without a verdict': (None, 'private', nobody), 'personal': ('personal', None, everyone - {'work'}),
                'a client': ('client', None, everyone - {'personal'}), 'the team': ('internal', None, everyone - {'personal'}), 'personal and kept private': ('personal', 'private', nobody)}
        wanted, n = {}, 0
        with self.store.connect() as db:
            db.executemany('INSERT INTO projects(id,name,visibility,created_at) VALUES(?,?,?,?)', [(1, 'Mine', 'only_you', AT), (2, 'Some', 'people', AT), (3, 'Team', 'team', AT)])
        for place in (None, 1, 2, 3):
            for name, (verdict, hand, sides) in said.items():
                for how, made in (('mail', mail), ('chat', chat), ('group', group), ('channel', channel)):
                    n += 1
                    kind, meta = made(f'{how}{n}')
                    self.message(f'{n}-a', kind, meta)
                    self.message(f'{n}-b', kind, {**meta, **({'message_ts': '1.2'} if kind == 'slack.message' else {})}, 'two')
                    with self.store.connect() as db:
                        first, second = (db.execute('SELECT id FROM events WHERE source_id=?', (f's{n}-{x}',)).fetchone()[0] for x in 'ab')
                        if verdict or hand:
                            thread = shared_graph.thread_of(kind, meta, first)
                            db.execute('INSERT INTO share_threads(thread,verdict,hand,at) VALUES(?,?,?,?)', (thread, verdict, hand, AT))
                        if place:  # one of its messages is in the project: the whole conversation goes with it
                            db.execute("INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(?,?,'owner',?)", (first, place, AT))
                    wanted[first] = wanted[second] = (nobody if place in (1, 2) else sides, (place, name, how))
        ids = sorted(wanted)
        for area in SIDES:
            shown = self.both(ids, area)
            for i in ids:
                self.assertEqual(i in shown, area in wanted[i][0], (area, wanted[i][1]))

    def test_the_same_over_random_messages_projects_and_changes(self):
        shown = hidden = 0
        for seed in range(6):
            rnd = random.Random(seed)
            with self.store.connect() as db:
                for table in ('event_projects', 'graph_events', 'share_threads', 'projects'):
                    db.execute(f'DELETE FROM {table}')  # noqa: S608 - fixed names, a test
                db.executemany('INSERT INTO projects(id,name,visibility,created_at) VALUES(?,?,?,?)', [(i, f'P{i}', rnd.choice(('only_you', 'people', 'team', None)), AT) for i in range(1, 6)])
            for n in range(12):
                kind = rnd.choice(list(near.MADE))
                self.message(seed * 1000 + n, kind, {k: rnd.choice(near.KEYS) for k in near.MADE[kind] if rnd.random() < .9}, rnd.choice(('one', 'two')))
            with self.store.connect() as db:
                ids = [r['id'] for r in self.rows(db)][-24:]
            for step in range(6):
                with self.store.connect() as db:
                    for _ in range(4):
                        self.change(db, rnd, ids)
                for area in SIDES:
                    found = self.both(ids, area, (seed, step))
                    shown, hidden = shown + len(found), hidden + len(ids) - len(found)
        self.assertGreater(min(shown, hidden), 100)

    def test_a_verdict_that_changes_between_two_reads(self):
        for n in (1, 2):
            self.message(n, 'gmail.message', {'thread_id': 't'})
        self.do("INSERT INTO projects(id,name,visibility,created_at) VALUES(1,'P','only_you',?)", AT)
        self.assertEqual(self.both([1, 2], 'work'), {1, 2})
        for change, back in (("INSERT INTO share_threads(thread,verdict,at) VALUES('gm:t','sensitive','x')", 'DELETE FROM share_threads'),
                             ("INSERT INTO share_threads(thread,verdict,hand,at) VALUES('gm:t','other','private','x')", "UPDATE share_threads SET hand=NULL"),
                             ("UPDATE share_threads SET verdict='personal'", "UPDATE share_threads SET verdict='client'"),
                             ("INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(1,1,'owner','x')", "UPDATE projects SET visibility='team'")):
            self.do(change)
            self.assertEqual(self.both([1, 2], 'work'), set(), change)
            self.do(back)
            self.assertEqual(self.both([1, 2], 'work'), {1, 2}, back)

    def test_all_messages_of_one_read_are_judged_at_one_moment(self):
        """From an Only you project to kept private while the second message is looked at: neither way of being private is missed."""
        for n in (1, 2):
            self.message(n, 'gmail.message', {'thread_id': 't'})
        self.do("INSERT INTO projects(id,name,visibility,created_at) VALUES(1,'P','only_you',?)", AT)
        self.do("INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(1,1,'owner','x')")
        real, asked = knowledge.only_you_near, []

        def moved(*args):
            if not asked:  # another program's, in between
                other = sqlite3.connect(self.store.path)
                with other:
                    other.execute('DELETE FROM event_projects')
                    other.execute("INSERT INTO share_threads(thread,hand,at) VALUES('gm:t','private','x')")
                other.close()
            asked.append(1)
            return real(*args)
        with mock.patch.object(knowledge, 'only_you_near', moved):
            self.assertEqual(self.read([1, 2], None), set())
        self.assertTrue(asked)
        self.assertEqual(self.both([1, 2], None), set())

    def test_a_check_kept_for_more_rows_asks_each_verdict_anew(self):
        for n in (1, 2):
            self.message(n, 'gmail.message', {'thread_id': 't'})
        with self.store.connect() as db:
            rows, check = self.rows(db), knowledge.held_check(db, None, few=True)
            self.assertFalse(check(rows[0]))
        self.do("INSERT INTO share_threads(thread,hand,at) VALUES('gm:t','private','x')")
        with self.store.connect() as db:
            check_again = knowledge.held_check(db, None, few=True)
            self.assertTrue(check_again(rows[0]))
            db.execute('DELETE FROM share_threads')
            self.assertFalse(check_again(rows[1]))

    def test_a_look_that_fails_shows_nothing(self):
        self.message(1, 'gmail.message', {'thread_id': 't'})
        self.assertEqual(self.both([1], 'work'), {1})
        with mock.patch.object(graph, 'hidden_project_ids', side_effect=sqlite3.OperationalError('database is locked')):
            self.assertEqual(self.read([1], 'work'), set())
        self.do('ALTER TABLE share_threads RENAME COLUMN hand TO hand_gone')
        self.assertEqual(self.read([1], 'work'), set())  # the verdicts are there and can't be read
        self.do('ALTER TABLE share_threads RENAME COLUMN hand_gone TO hand')
        self.assertEqual(self.read([1], 'work'), {1})
        self.do('DROP TABLE share_threads')  # a Machine without a Shared Graph has no verdicts
        self.assertEqual(self.read([1], 'work'), {1})

    def test_a_few_never_load_all_that_is_private(self):
        self.message(1, 'gmail.message', {'thread_id': 't'})
        self.do("INSERT INTO projects(id,name,visibility,created_at) VALUES(1,'P','only_you',?)", AT)
        with mock.patch.object(graph, 'hidden_event_ids', side_effect=AssertionError('loaded them all')):
            self.assertEqual(self.read([1], 'work'), {1})


class ReadRowsPrivatePlain(ReadRowsPrivate):
    """The same on a store without sealing."""
    PROTECT = False


if __name__ == '__main__':
    unittest.main()
