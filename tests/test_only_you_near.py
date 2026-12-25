"""One message held against the Only you projects without loading all their messages (knowledge.only_you_near): the same answer in every case."""
import random
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

import message_seal
from machine import kinds
from machine.graph import core as graph
from machine.knowledge import core as knowledge
from machine.main import Store
from machine.shared_graph import core as shared_graph, private
from machine.sources import phone_threads
from machine.store import events

AT = '2026-12-01T00:00:00+00:00'
KEYS = ('3', '7', 'a', 'A', 'wa:3', 'gm:7', 'é', "o'x")
MADE = {'gmail.message': ('thread_id',), 'salesflare.email': ('thread_id',), 'slack.message': ('channel_id', 'message_ts', 'thread_ts'), 'whatsapp.message': ('chat_id',),
        'telegram.message': ('chat_id',), 'signal.message': ('chat_id',), 'imessage.message': ('chat_id',), 'linkedin.message': ('conversation_id',), 'x.dm': ('conversation_id',),
        'x.mention': ('conversation_id',), 'intercom.conversation': ('conversation_id',), phone_threads.KINDS[0]: ('chat_id',), 'calendar.event': ('recurring_event_id',),
        'github.notification': ('repo', 'number'), 'docs.comment': ('file_id', 'comment_id'), 'notion.page': ()}


class OnlyYouNear(unittest.TestCase):
    PROTECT = True

    def setUp(self):
        folder = tempfile.TemporaryDirectory(); self.addCleanup(folder.cleanup)
        self.store = Store(Path(folder.name) / 'events.sqlite', protect=self.PROTECT)
        self.store.config = self.config = {'accounts': [{'id': 'one', 'scope': 'work'}, {'id': 'two', 'scope': 'personal'}]}
        with self.store.connect() as db:
            graph.ensure(db); shared_graph.ensure(db)

    def message(self, n, kind, meta, account='one', deleted=False):
        self.store.commit_page(account, {}, [{'account_id': account, 'source_id': f's{n}', 'kind': kind, 'occurred_at': AT, 'title': 'x', 'body': 'y', 'metadata': meta, 'deleted': deleted}])

    def rows(self, db):
        return [dict(r) for r in db.execute('SELECT * FROM events ORDER BY id')]

    def same(self, db, rows, say=''):
        """few and whole agree on every message, each asked first (a check of its own) and after others."""
        hidden = 0
        for area in ('work', 'personal', None):
            whole, on = knowledge.held_check(db, area), knowledge.held_check(db, area, few=True)
            for r in rows:
                want = whole(r)
                self.assertEqual((on(r), knowledge.held_check(db, area, few=True)(r)), (want, want), (say, area, r['kind'], r['metadata']))
                hidden += want
        return hidden

    def change(self, db, rnd, ids):
        what, event, project = rnd.randrange(9), rnd.choice(ids), rnd.randint(1, 5)
        if what <= 1:
            db.execute("INSERT OR IGNORE INTO event_projects(event_id,project_id,source,created_at) VALUES(?,?,'owner',?)", (event, project, AT))
        elif what == 2:
            db.execute('INSERT OR REPLACE INTO graph_events(node_id,event_id,at,probable) VALUES(?,?,?,?)', (f'project:{project}', event, AT, rnd.randrange(2)))
        elif what == 3:
            db.execute('UPDATE projects SET visibility=? WHERE id=?', (rnd.choice(('only_you', 'people', 'team', None)), project))
        elif what == 4:
            db.execute('DELETE FROM event_projects WHERE event_id=?', (event,))
        elif what == 5:  # moved to another project
            db.execute('UPDATE OR IGNORE event_projects SET project_id=? WHERE event_id=?', (project, event))
        elif what == 6:
            db.execute('UPDATE events SET deleted=1-deleted WHERE id=?', (event,))
        elif what == 7:
            db.execute('INSERT OR REPLACE INTO share_threads(thread,verdict,hand,at) SELECT ?,?,?,?',
                       (rnd.choice(('gm:', 'wa:', 'sl:')) + rnd.choice(KEYS), rnd.choice(('other', 'sensitive', 'personal', 'client', None)), rnd.choice((None, 'private')), AT))
        else:  # the message itself is gone, its place in a project stays
            db.execute("INSERT OR IGNORE INTO event_projects(event_id,project_id,source,created_at) VALUES(?,?,'owner',?)", (90_000 + event, project, AT))

    def test_the_same_over_random_messages_projects_and_changes(self):
        found = 0
        for seed in range(12):
            rnd = random.Random(seed)
            with self.store.connect() as db:
                for table in ('event_projects', 'graph_events', 'share_threads', 'projects'):
                    db.execute(f'DELETE FROM {table}')  # noqa: S608 - fixed names, a test
                db.executemany('INSERT INTO projects(id,name,visibility,created_at) VALUES(?,?,?,?)',
                               [(n, f'P{n}', rnd.choice(('only_you', 'people', 'team', None)), AT) for n in range(1, 6)])
            for n in range(25):
                kind = rnd.choice(list(MADE))
                value = lambda: rnd.choice(KEYS if kind == 'slack.message' else (*KEYS, *KEYS, 3, 7, 0, '', None, 7.0, True))  # noqa: E731, B023 - Slack's are always text
                self.message(seed * 1000 + n, kind, {k: value() for k in MADE[kind] if rnd.random() < .9}, rnd.choice(('one', 'two')), rnd.random() < .1)
            with self.store.connect() as db:
                ids = [r['id'] for r in self.rows(db)][-60:]
            for step in range(8):
                with self.store.connect() as db:  # another connection than the one that checks, as another program's
                    for _ in range(4):
                        self.change(db, rnd, ids)
                with self.store.connect() as db:
                    found += self.same(db, self.rows(db)[-60:], (seed, step))
        self.assertGreater(found, 1000)

    def test_a_key_sql_looks_for_is_in_the_clear_and_the_graphs_own(self):
        for kind in kinds.KINDS:
            if key := kinds.conversation_key(kind):
                self.assertIn(key, message_seal.PLAIN_METADATA)
                self.assertIn('named', graph.thread_key(kind, {key: 'named', 'message_ts': '1'})[0])
        self.assertIsNone(kinds.conversation_key(phone_threads.KINDS[0]))

    def test_keys_that_read_as_one_another(self):
        """A number and its text, a value written another way in Python than in SQL, a phone chat whose id is another kind's whole key."""
        pairs = ((('gmail.message', {'thread_id': 7}), ('gmail.message', {'thread_id': '7'}), True), (('gmail.message', {'thread_id': True}), ('gmail.message', {'thread_id': 'True'}), True),
                 (('gmail.message', {'thread_id': 1e20}), ('gmail.message', {'thread_id': '1e+20'}), True), ((phone_threads.KINDS[0], {'chat_id': 'wa:3'}), ('whatsapp.message', {'chat_id': '3'}), True),
                 (('whatsapp.message', {'chat_id': '3'}), (phone_threads.KINDS[0], {'chat_id': 'wa:3'}), True), (('signal.message', {'chat_id': '3'}), ('imessage.message', {'chat_id': '3'}), True),
                 (('gmail.message', {'thread_id': 2**63}), ('gmail.message', {'thread_id': str(2**63)}), True), (('gmail.message', {'thread_id': float('nan')}), ('gmail.message', {'thread_id': 'nan'}), True),
                 (('slack.message', {'channel_id': 'C', 'thread_ts': 'D:1.2'}), ('slack.message', {'channel_id': 'C:D', 'message_ts': '1.2'}), True),
                 (('gmail.message', {'thread_id': 'a'}), ('gmail.message', {'thread_id': 'A'}), False), (('gmail.message', {'thread_id': '3'}), ('salesflare.email', {'thread_id': '3'}), False),
                 (('slack.message', {'channel_id': 'C', 'message_ts': '1'}), ('slack.message', {'channel_id': 'C', 'message_ts': '2'}), False),
                 (('slack.message', {'channel_id': 'C', 'message_ts': '1'}), ('slack.message', {'channel_id': 'C', 'message_ts': '2', 'thread_ts': '1'}), True))
        with self.store.connect() as db:
            db.execute("INSERT INTO projects(id,name,visibility,created_at) VALUES(1,'P','only_you',?)", (AT,))
        for n, (kept, asked, hidden) in enumerate(pairs):
            for m, (kind, meta) in enumerate((kept, asked)):
                self.message(f'{n}-{m}', kind, meta)
            with self.store.connect() as db:
                one, two = (dict(db.execute('SELECT * FROM events WHERE source_id=?', (f's{n}-{m}',)).fetchone()) for m in (0, 1))
                db.execute('DELETE FROM event_projects'); db.execute("INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(?,1,'owner',?)", (one['id'], AT))
                near = events.message_check(db, self.config, None, few=True)(two)  # a SQLite that can't read a NaN fails: hidden too
                self.assertEqual((bool(near), knowledge.held_check(db, None)(two)), (hidden, hidden), (kept, asked))

    def test_people_kept_private_and_only_you_projects_together(self):
        """What a to-do's start may list for a teammate (events.start_check): someone kept private, by mark or by rule, on the message or another of
        its thread, beside Only you projects; marks and places come and go in between. few and whole agree, and neither hides less than the other."""
        whole = knowledge.held_check
        slow = lambda db, area=None, few=False, own=None: whole(db, area, False, own)  # noqa: E731
        seen = set()
        for seed in range(6):
            rnd = random.Random(seed)
            with self.store.connect() as db:
                db.execute('INSERT OR IGNORE INTO projects(id,name,visibility,created_at) VALUES(1,?,?,?)', ('P', 'only_you', AT))
                for n in range(4):
                    db.execute("INSERT OR IGNORE INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,'{}')", (f'email:p{n}@client.example', f'P{n}'))
            for n in range(12):
                self.message(seed * 100 + n, 'gmail.message', {'thread_id': f'{seed}-{rnd.randrange(5)}', 'from': f'p{rnd.randrange(4)}@client.example', 'to': [f'p{rnd.randrange(4)}@client.example']})
            for step in range(6):
                with self.store.connect() as db:
                    ids = [r['id'] for r in self.rows(db)][-12:]
                    person, event = f'email:p{rnd.randrange(4)}@client.example', rnd.choice(ids)
                    what = rnd.randrange(6)
                    if what == 0:
                        db.execute('INSERT OR REPLACE INTO share_private(node_id,at) VALUES(?,?)', (person, AT))
                    elif what == 1:
                        db.execute('DELETE FROM share_private WHERE node_id=?', (person,))
                    elif what == 2:
                        db.execute("INSERT OR REPLACE INTO share_rules(key,choice,at) VALUES(?,'private',?)", (person[6:], AT))
                    elif what == 3:
                        db.execute('DELETE FROM share_rules')
                    elif what == 4:
                        db.execute("INSERT OR IGNORE INTO event_projects(event_id,project_id,source,created_at) VALUES(?,1,'owner',?)", (event, AT))
                    else:
                        db.execute('DELETE FROM event_projects WHERE event_id=?', (event,))
                with self.store.connect() as db, mock.patch.object(private, 'with_fleet', return_value=True):
                    rows = self.rows(db)[-12:]
                    near = [events.start_check(db, self.config, 'work', 'todo')(r) for r in rows]
                    with mock.patch.object(knowledge, 'held_check', slow):
                        self.assertEqual(near, [events.start_check(db, self.config, 'work', 'todo')(r) for r in rows], (seed, step))
                    seen.update(near)
        self.assertEqual(seen, {None, 'It is kept private.', 'Someone on it is kept private.'})  # each of the three came up

    def test_a_message_that_is_gone_by_now_is_still_hidden(self):
        self.message(1, 'gmail.message', {'thread_id': 't'})
        with self.store.connect() as db:
            row = self.rows(db)[0]
            db.execute("INSERT INTO projects(id,name,visibility,created_at) VALUES(1,'P','only_you',?)", (AT,))
            db.execute("INSERT INTO graph_events(node_id,event_id,at,probable) VALUES('project:1',1,?,0)", (AT,))
            db.execute('DELETE FROM events')
            self.assertEqual((knowledge.held_check(db, None, few=True)(row), knowledge.held_check(db, None)(row)), (True, True))

    def test_a_late_message_of_a_conversation_kept_to_yourself_is_hidden_from_its_first_look(self):
        self.message(1, 'gmail.message', {'thread_id': 't'})
        with self.store.connect() as db:
            db.execute("INSERT INTO projects(id,name,visibility,created_at) VALUES(1,'P','only_you',?)", (AT,))
            db.execute("INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(1,1,'owner',?)", (AT,))
        self.message(2, 'gmail.message', {'thread_id': 't'}, 'two')
        self.message(3, 'gmail.message', {'thread_id': 'u'})
        with self.store.connect() as db:
            self.assertEqual([knowledge.held_check(db, None, few=True)(r) for r in self.rows(db)], [True, True, False])
            db.execute('UPDATE events SET deleted=1 WHERE id=1')  # its place in the project stays: so does its conversation's
            self.assertEqual([knowledge.held_check(db, None, few=True)(r) for r in self.rows(db)], [True, True, False])

    def test_a_change_between_two_looks_of_one_answer_counts_at_the_second(self):
        for n in (1, 2):
            self.message(n, 'whatsapp.message', {'chat_id': f'c{n}'})
        with self.store.connect() as db:
            db.execute("INSERT INTO projects(id,name,visibility,created_at) VALUES(1,'P','only_you',?)", (AT,))
        with self.store.connect() as db:
            rows, check = self.rows(db), knowledge.held_check(db, None, few=True)
            self.assertFalse(check(rows[0]))

            def other():
                with self.store.connect() as mine:
                    mine.execute("INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(2,1,'owner',?)", (AT,))
            t = threading.Thread(target=other); t.start(); t.join()
            self.assertTrue(check(rows[1]))

    def changed_during(self, name, change, before=()):
        """What a check says of message 2 when another connection commits `change` right after the check's own call to graph/knowledge `name`."""
        with self.store.connect() as db:
            for sql in ("INSERT INTO projects(id,name,visibility,created_at) VALUES(1,'P','only_you','x'),(2,'Q','only_you','x')", *before):
                db.execute(sql)
        done = []

        def other():
            with self.store.connect() as mine:
                mine.execute('BEGIN IMMEDIATE')
                for sql in change:
                    mine.execute(sql)

        def after(real):
            def run(*args, **more):
                out = real(*args, **more)
                if not done:
                    done.append(1)
                    t = threading.Thread(target=other); t.start(); t.join()
                return out
            return run
        owner = {'hidden_project_ids': graph, 'thread_of': shared_graph, 'only_you_near': knowledge}[name]
        with self.store.connect() as db:
            row = self.rows(db)[1]
            with mock.patch.object(owner, name, after(getattr(owner, name))):
                said = knowledge.held_check(db, None, few=True)(row)
        self.assertTrue(done)
        with self.store.connect() as db:
            self.assertTrue(knowledge.held_check(db, None, few=True)(row))  # private after it too
        return said

    def test_a_project_split_during_a_look_never_shows_its_conversation(self):
        for n in (1, 2):
            self.message(n, 'gmail.message', {'thread_id': 't'})
        self.assertTrue(self.changed_during('hidden_project_ids', ("INSERT INTO projects(id,name,visibility,created_at) VALUES(3,'R','only_you','x')", 'UPDATE event_projects SET project_id=3'),
                                            ("INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(1,1,'owner','x')",)))

    def test_from_a_project_to_kept_private_and_back_during_a_look(self):
        for n in (1, 2):
            self.message(n, 'gmail.message', {'thread_id': 't'})
        label, hand = "INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(1,1,'owner','x')", "INSERT INTO share_threads(thread,hand,at) VALUES('gm:t','private','x')"
        off = {label: 'DELETE FROM event_projects', hand: 'DELETE FROM share_threads'}
        for name in ('thread_of', 'hidden_project_ids', 'only_you_near'):
            for had, gets in ((label, hand), (hand, label)):
                with self.subTest(after=name, had=had[:26]):
                    with self.store.connect() as db:
                        for table in ('event_projects', 'share_threads', 'projects'):
                            db.execute(f'DELETE FROM {table}')  # noqa: S608 - fixed names, a test
                    self.assertTrue(self.changed_during(name, (off[had], gets), (had,)))

    def test_a_load_for_one_kind_is_never_used_for_a_later_conversation(self):
        self.message(1, 'calendar.event', {'recurring_event_id': 'r'})
        for n in (2, 3):
            self.message(n, 'gmail.message', {'thread_id': 't'})
        with self.store.connect() as db:
            db.execute("INSERT INTO projects(id,name,visibility,created_at) VALUES(1,'P','only_you','x')")
        with self.store.connect() as db:
            rows, check = self.rows(db), knowledge.held_check(db, None, few=True)
            self.assertFalse(check(rows[0]))

            def other():
                with self.store.connect() as mine:
                    mine.execute("INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(2,1,'owner','x')")
            t = threading.Thread(target=other); t.start(); t.join()
            self.assertTrue(check(rows[2]))

    def test_a_look_that_fails_hides_and_stays_hidden(self):
        self.message(1, 'gmail.message', {'thread_id': 't', 'from': 'a@b.example'})
        with self.store.connect() as db:
            row, check = self.rows(db)[0], events.message_check(db, self.config, 'work', few=True)
            with mock.patch.object(knowledge, '_NEAR', 'SELECT nothing FROM nowhere'), mock.patch.object(graph, 'hidden_project_ids', return_value={1}):
                self.assertEqual(check(row), 'It is kept private.')
            self.assertEqual(check(row), 'It is kept private.')

    def test_only_the_conversations_own_messages_are_read(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO projects(id,name,visibility,created_at) VALUES(1,'P','only_you',?)", (AT,))
        self.store.commit_page('one', {}, [{'account_id': 'one', 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': AT, 'title': 'x', 'body': 'y',
                                            'metadata': {'thread_id': f't{n}'}, 'deleted': False} for n in range(400)])
        with self.store.connect() as db:
            db.execute("INSERT INTO event_projects(event_id,project_id,source,created_at) SELECT id,1,'owner',? FROM events WHERE id>1", (AT,))
            rows = self.rows(db)
            with mock.patch.object(graph, 'hidden_event_ids', side_effect=AssertionError('loaded them all')), \
                    mock.patch.object(shared_graph, 'thread_of', side_effect=shared_graph.thread_of) as looked:
                self.assertEqual([knowledge.held_check(db, None, few=True)(r) for r in (rows[0], rows[5])], [False, True])
            self.assertLess(looked.call_count, 6)


class OnlyYouNearPlain(OnlyYouNear):
    """The same on a store without sealing ("message_protection": false)."""
    PROTECT = False


if __name__ == '__main__':
    unittest.main()
