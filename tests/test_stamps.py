import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from machine import stamps
import machine.main as machine_main
import timeutil


class Stamps(unittest.TestCase):
    """What a request works out from a few tables is kept between requests and worked out again after any committed
    change to one of them: never from a change that is not committed, never for a table without its counters."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.db = sqlite3.connect(Path(self.temp.name) / 'k.sqlite')
        self.addCleanup(self.db.close)
        self.db.execute('CREATE TABLE people(id INTEGER PRIMARY KEY,name TEXT)')
        self.db.execute('CREATE TABLE notes(id INTEGER PRIMARY KEY,text TEXT)')
        stamps.watch(self.db, ('people', 'gone'))  # a table that isn't there is left out
        self.db.commit()
        self.kept, self.made = stamps.Kept(4), []

    def names(self):
        def make():
            self.made.append(1)
            return [r[0] for r in self.db.execute('SELECT name FROM people ORDER BY id')]
        return self.kept.get('names', stamps.stamp(self.db, ('people',)), make)

    def test_kept_until_an_insert_update_or_delete(self):
        self.assertEqual(self.names(), [])
        self.assertEqual(self.names(), [])
        self.assertEqual(len(self.made), 1)
        for change in ("INSERT INTO people(name) VALUES('Ann')", "UPDATE people SET name='Bo'", 'DELETE FROM people'):
            self.db.execute(change)
            self.db.commit()
            before = len(self.made)
            self.names()
            self.names()
            self.assertEqual(len(self.made), before + 1, change)
        self.db.execute("INSERT INTO notes(text) VALUES('x')")  # another table: still kept
        self.db.commit()
        self.names()
        self.assertEqual(len(self.made), 4)

    def test_nothing_kept_inside_a_transaction_or_for_a_table_without_counters(self):
        self.db.execute("INSERT INTO people(name) VALUES('Ann')")  # not committed: it could still roll back
        self.assertIsNone(stamps.stamp(self.db, ('people',)))
        self.assertEqual(self.names(), ['Ann'])
        self.db.rollback()
        self.assertEqual(self.names(), [])
        self.assertIsNone(stamps.stamp(self.db, ('notes',)))
        self.assertIsNone(stamps.stamp(sqlite3.connect(':memory:'), ('people',)))

    def test_an_answer_whose_own_reads_find_the_same_is_kept_past_a_change(self):
        """stamps.Reads: a change elsewhere in a busy table keeps the answer; one that any of its reads sees does not."""
        class Connection(sqlite3.Connection):
            pass
        db = sqlite3.connect(Path(self.temp.name) / 'k.sqlite', factory=Connection)
        self.addCleanup(db.close)
        db.executemany('INSERT INTO people(id,name) VALUES(?,?)', [(1, 'Ann'), (2, 'Bo'), (3, 'Cy')])
        db.commit()
        write = []

        def make():
            self.made.append(1)
            with stamps.Reads(('people',)).noted(db) as reads:
                first = db.execute('SELECT name FROM people WHERE id=?', (1,)).fetchone()[0]
                after = [r[0] for r in db.execute('SELECT name FROM people WHERE name>? ORDER BY name LIMIT 1', (first,))]
                db.execute('SELECT text FROM notes').fetchall()
                for sql in write:
                    db.execute(sql)
            return (first, after), reads
        ask = lambda: self.kept.get('k', stamps.stamp(db, ('people',)), make, lambda at, value: value[1].same(db))[0]

        def change(sql):
            self.db.execute(sql)  # another connection's
            self.db.commit()
            before = len(self.made)
            return ask(), len(self.made) - before
        self.assertEqual(ask(), ('Ann', ['Bo']))
        self.assertNotIn('execute', vars(db))  # only while it is noted
        self.assertEqual(change("INSERT INTO people(id,name) VALUES(4,'Di')"), (('Ann', ['Bo']), 0))
        self.assertEqual(change("UPDATE people SET name='Ari' WHERE id=4"), (('Ann', ['Ari']), 1))
        self.assertEqual(change("UPDATE people SET name='Amy' WHERE id=1"), (('Amy', ['Ari']), 1))
        self.assertEqual(change('DELETE FROM people WHERE id=3'), (('Amy', ['Ari']), 0))
        write.append("UPDATE people SET name=name WHERE id=1")  # an answer that writes is never kept past a change, nor written again
        self.assertEqual(change('DELETE FROM people WHERE id=4'), (('Amy', ['Bo']), 1))
        db.commit()
        self.assertEqual(change("INSERT INTO people(id,name) VALUES(5,'Zed')"), (('Amy', ['Bo']), 1))

    def test_two_databases_never_share_an_answer(self):
        other = sqlite3.connect(Path(self.temp.name) / 'other.sqlite')
        self.addCleanup(other.close)
        other.execute('CREATE TABLE people(id INTEGER PRIMARY KEY,name TEXT)')
        stamps.watch(other, ('people',))
        other.commit()
        self.assertNotEqual(stamps.stamp(self.db, ('people',)), stamps.stamp(other, ('people',)))

    def test_once_runs_again_after_a_schema_change_or_on_a_new_database_at_the_same_path(self):
        runs = []

        def make(db):
            runs.append(1)
            db.execute('CREATE TABLE IF NOT EXISTS made(x)')
        for _ in range(3):
            stamps.once(self.db, 'test', make, 'made')
        self.assertEqual(len(runs), 1)
        self.db.execute('CREATE TABLE later(x)')
        stamps.once(self.db, 'test', make, 'made')
        self.assertEqual(len(runs), 2)
        self.db.execute('DROP TABLE made')
        stamps.once(self.db, 'test', make, 'made')
        self.assertEqual(len(runs), 3)
        self.assertTrue(self.db.execute("SELECT 1 FROM sqlite_master WHERE name='made'").fetchone())


class PageQueries(unittest.TestCase):
    """A record's page, the to-do list and the Done list read by index, never a pass over every event or decision (each
    took a large part of a second on a real mailbox)."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 's.sqlite')

    def plan(self, sql, args=()):
        with self.store.connect() as db:
            return ' | '.join(r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql, args))

    def test_the_queries_of_a_page_use_their_index(self):
        from machine.shared_graph import core as sg
        scope = object.__new__(sg.Scope)
        scope.accounts, scope.mine, scope.internal = {'work'}, set(), set()
        seen = []
        with self.store.connect() as db:
            real = db.execute

            class Watch:
                def execute(self, sql, args=()):
                    seen.append(sql)
                    return real(sql, args)
            scope._db = Watch()
            scope.automated_only({'gm:t1', 'ic:9', 'ev:3'})
        plan = self.plan(seen[0], ('[]', '[]', '[]', '[]', '[]'))
        self.assertIn('events_thread_id', plan)
        self.assertIn('events_conversation', plan)
        for sql in ("SELECT metadata FROM events WHERE kind='owner.card' AND deleted=0",
                    "SELECT id FROM events WHERE kind='zoom.summary' AND deleted=0 AND occurred_at>=? AND occurred_at<=?",
                    "SELECT COUNT(*),MAX(id),SUM(version) FROM events WHERE kind='intercom.conversation' AND deleted=0",
                    "SELECT source_id FROM events WHERE kind='meeting.notes' AND deleted=0 AND source_id IN (SELECT ? || value FROM json_each(?))"):
            plan = self.plan(sql, ('a', 'b') if '?' in sql else ())
            self.assertIn('events_kind_', plan, sql)
            self.assertNotRegex(plan, r'SCAN events(?! USING INDEX events_kind_)', sql)
        # the Calendar tab's week: by the meetings' own index, not every message of every account
        week = self.plan("SELECT id FROM events WHERE kind='calendar.event' AND deleted=0 AND +account_id IN (?,?) AND occurred_at<? "
                         "AND coalesce(json_extract(metadata,'$.end_at'),occurred_at)>? ORDER BY occurred_at,id LIMIT 300", ('a', 'b', 'x', 'y'))
        self.assertIn('events_kind_calendar_event', week)
        # the phone's calls on its card and the Android calls tile (phone_calls.received): the calls alone
        from machine.sources import phone_calls
        with self.store.connect() as db:
            seen = []
            real = db.execute

            class Calls:
                def execute(self, sql, args=()):
                    seen.append(sql)
                    return real(sql, args)
            phone_calls.received(Calls(), 'phone')
        self.assertIn('events_kind_android_call', self.plan(seen[0], ('android.call', 'phone')))
        self.assertNotIn('events_account_time', week)
        self.assertIn('decisions_suggestion', self.plan(
            "SELECT max(d.created_at) FROM decisions d WHERE d.suggestion_id=? AND d.choice IN ('complete','reject')", ('x',)))

    def test_the_hash_index_hashes_only_new_addresses_after_a_change(self):
        from machine.shared_graph import core as sg
        from machine.shared_graph import kept
        keys = ('a' * 43 + '=', 'b' * 43 + '=')
        hashed = []

        def keyed(key, value):
            hashed.append(value)
            return sg.keyed(key, value)

        def plain(db, keys=keys):  # what it was: every address hashed with every key
            out = {}
            for row in db.execute("SELECT id,kind,info FROM graph_nodes WHERE kind IN ('person','org')"):
                info = json.loads(row['info'] or '{}')
                values = (['email:' + i[6:].lower() for i in [row['id'], *info.get('identifiers', [])] if str(i).startswith('email:')]
                          if row['kind'] == 'person' else (['domain:' + info['domain']] if info.get('domain') else []))
                for key in keys:
                    for v in values:
                        out.setdefault(sg.keyed(key, v), row['id'])
            return out
        with self.store.connect() as db:
            for node, kind, info in [('email:ann@acme.example', 'person', {'identifiers': ['email:Ann.B@acme.example']}),
                                     ('org:acme', 'org', {'domain': 'acme.example'}), ('wa:1', 'person', {'identifiers': ['wa:1']})]:
                db.execute('INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,?,?,1,1,?)', (node, kind, node, json.dumps(info)))
            self.assertEqual(kept.hash_index(db, keys, keyed), plain(db))
            self.assertEqual(len(hashed), 6)  # 3 addresses and domains, 2 keys
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('email:bo@b.example','person','Bo',1,1,'{}')")
            hashed.clear()
            self.assertEqual(kept.hash_index(db, keys, keyed), plain(db))
            self.assertEqual(hashed, ['email:bo@b.example'] * 2)  # only the new address
            hashed.clear()
            self.assertEqual(kept.hash_index(db, keys[:1], keyed), plain(db, keys[:1]))
            self.assertEqual(len(hashed), 4)  # other keys: hashed again

    def test_the_sharing_rules_open_only_the_changed_people_after_a_change(self):
        from machine.shared_graph import core as sg
        from machine.shared_graph import kept
        opened = []
        real = kept.graph.own_life

        def scope(db):
            opened.clear()
            return sg.Scope(db, ['mail'], {'acme.example'}, {'me@acme.example'}, personal=('email:cy@c.example',))
        with self.store.connect() as db:
            sg.ensure(db)
            for node, kind, info in [('email:ann@b.example', 'person', {'identifiers': ['email:Ann.B@b.example'], 'org': 'org:b'}),
                                     ('email:cy@c.example', 'person', {}), ('org:b', 'org', {'domain': 'b.example'})]:
                db.execute('INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,?,?,1,1,?)', (node, kind, node, json.dumps(info)))
        with mock.patch.object(kept.graph, 'own_life', lambda info: opened.append(1) or real(info)):
            with self.store.connect() as db:
                first = scope(db)
                self.assertEqual(first.org_of, {'ann@b.example': 'org:b', 'ann.b@b.example': 'org:b'})
                self.assertEqual(first.private_ids, {'cy@c.example'})  # only in Family or Friends
                self.assertEqual(len(opened), 2)
                scope(db)
                self.assertEqual(opened, [])
                # the owner's own words count at once, also before they are committed
                db.execute("UPDATE graph_nodes SET info=json_set(info,'$.side','personal','$.side_why','owner','$.side_by','owner') WHERE id='email:ann@b.example'")
                self.assertEqual(scope(db).private_ids, {'cy@c.example', 'ann@b.example', 'ann.b@b.example'})
                self.assertEqual(len(opened), 1)  # only Ann
                db.rollback()
                self.assertEqual(scope(db).private_ids, {'cy@c.example'})
                db.execute("INSERT INTO share_private(node_id,at) VALUES('org:b','2026-01-01')")
                self.assertEqual(scope(db).private_ids, {'cy@c.example', 'ann@b.example', 'ann.b@b.example', '@b.example'})
                db.execute("DELETE FROM graph_nodes WHERE id='email:ann@b.example'")
                self.assertEqual(scope(db).org_of, {})

    def test_slack_names_are_kept_until_a_name_changes(self):
        from machine.sources.slack import slack_name_table
        with self.store.connect() as db:
            self.assertEqual(slack_name_table(db, {'U01234567'}), {})
            db.execute("INSERT INTO identity_names(identifier,name,checked_at) VALUES('slack:U01234567','Lee','2026-01-01')")
        with self.store.connect() as db:
            self.assertEqual(slack_name_table(db, {'U01234567'}), {'U01234567': 'Lee'})
            slack_name_table(db, {'U01234567'})['U01234567'] = 'changed by a caller'  # each caller gets its own copy
            self.assertEqual(slack_name_table(db, {'U01234567'}), {'U01234567': 'Lee'})
            db.execute("UPDATE identity_names SET name='Lee Park'")
        with self.store.connect() as db:
            self.assertEqual(slack_name_table(db, {'U01234567'}), {'U01234567': 'Lee Park'})

    def test_the_to_do_lists_slack_names_are_kept_until_a_person_changes(self):
        """Each status poll names the cards' Slack members (source_lines_shown): one pass over every person, kept until a
        person, a name or a member changes."""
        from unittest.mock import patch
        from machine.store import views
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('email:lee@example.com','person','Lee',1,0,?)",
                       ('{"identifiers": ["email:lee@example.com", "slack:U07654321"]}',))
        with patch.object(views, '_slack_people_names', wraps=views._slack_people_names) as made:
            for _ in range(3):
                with self.store.connect() as db:
                    self.assertEqual(views.slack_people_names(db, {'U07654321'}), {'U07654321': 'Lee'})
            self.assertEqual(made.call_count, 1)
            with self.store.connect() as db:
                views.slack_people_names(db, {'U07654321'})['U07654321'] = 'changed by a caller'  # each caller gets its own copy
                db.execute("UPDATE graph_nodes SET name='Lee Park'")
            with self.store.connect() as db:
                self.assertEqual(views.slack_people_names(db, {'U07654321'}), {'U07654321': 'Lee Park'})
            self.assertEqual(made.call_count, 2)

    def test_the_to_dos_views_are_kept_between_polls_until_what_they_read_changes(self):
        """Each status poll works out what the to-dos show beyond their rows (card_views): kept until one of the tables it
        read changes (test_card_views_batched checks it reads only CARD_TABLES)."""
        from unittest.mock import patch
        from machine.store import views
        views.CARDS.clear()
        self.store.commit_page('w', {}, [{'account_id': 'w', 'source_id': 'w1', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                          'title': 'Ann', 'body': 'Can you answer?', 'metadata': {}, 'deleted': False}])
        card = self.store.suggest('k1', 'Answer Ann', 'Ann asked.', [1])['id']
        # one CARD_KEEP_S window for the whole test: polls on either side of its edge build again by design, which a
        # busy runner once hit (4 builds, not 2)
        clock = views.time.time()
        with patch.object(views.ViewsStore, '_card_views', autospec=True, side_effect=views.ViewsStore._card_views) as made, \
                patch.object(views.time, 'time', return_value=clock - clock % views.CARD_KEEP_S + 1):
            first = self.store.snapshot([])
            mine = next(c for c in first['suggestions'] if c['id'] == card)
            mine['latest_feedback'] = 'changed by a caller'
            again = self.store.snapshot([])
            self.assertEqual(made.call_count, 2)  # the first poll's two passes; the second poll kept both
            self.assertEqual(json.dumps(again['suggestions'], sort_keys=True, default=str),
                             json.dumps(self.store.snapshot([])['suggestions'], sort_keys=True, default=str))
            self.assertIsNone(next(c for c in again['suggestions'] if c['id'] == card)['latest_feedback'])  # each poll its own copy
            self.store.decide(card, 'other', 'shorter please', 'd1', 'dashboard')  # a change: worked out again
            after = self.store.snapshot([])
            self.assertEqual(made.call_count, 4)
            self.assertEqual(next(c for c in after['suggestions'] if c['id'] == card)['latest_feedback']['feedback'], 'shorter please')

    def test_the_owners_colleagues_are_kept_until_a_person_changes(self):
        """Each Graph load tells the projects' organizations from the owner's colleagues (graph.colleagues): one pass
        over every person, kept until a person changes."""
        from unittest.mock import patch
        from machine.graph import core as graph
        graph.KEPT.clear()
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('email:lee@acme.example','person','Lee',1,0,?)",
                       ('{"colleague": true, "org": "org:acme.example", "identifiers": ["email:lee@acme.example"]}',))
        with patch.object(graph, '_colleagues', wraps=graph._colleagues) as made:
            for _ in range(3):
                with self.store.connect() as db:
                    self.assertEqual(graph.colleagues(db), ({'org:acme.example'}, ('email:lee@acme.example',)))
            self.assertEqual(made.call_count, 1)
            with self.store.connect() as db:
                db.execute("UPDATE graph_nodes SET info=json_set(info,'$.colleague',json('false'))")
            with self.store.connect() as db:
                self.assertEqual(graph.colleagues(db), (set(), ()))
            self.assertEqual(made.call_count, 2)

class GraphWho(unittest.TestCase):
    """graph_who: what the sharing rules read from graph_nodes. A graph build rewrites every person's strength, profile
    and live each few minutes; that keeps what is kept by it (a person page's sharing rules and team graph), and a change
    to who someone is (id, kind, name, the rest of info) or a row added or gone does not."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.db = sqlite3.connect(Path(self.temp.name) / 'g.sqlite')
        self.addCleanup(self.db.close)
        self.db.execute('CREATE TABLE graph_nodes(id TEXT PRIMARY KEY,kind TEXT NOT NULL,name TEXT NOT NULL,strength REAL NOT NULL,'
                        'last_at TEXT,signals INTEGER NOT NULL,gap_days REAL,quiet INTEGER NOT NULL DEFAULT 0,trend REAL,info TEXT NOT NULL)')
        self.db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('email:lee@acme.example','person','Lee',1,0,?)",
                        ('{"identifiers":["email:lee@acme.example"],"profile":{"title":"CFO"},"live":{"at":"1"}}',))
        stamps.watch(self.db, ('graph_nodes',))
        stamps.watch_graph_who(self.db)
        stamps.watch_graph_who(self.db)  # once: again changes nothing
        self.db.commit()

    def changed(self, sql, *args):
        before = stamps.stamp(self.db, ('graph_who',))
        self.db.execute(sql, args)
        self.db.commit()
        return stamps.stamp(self.db, ('graph_who',)) != before

    def test_a_builds_rewrite_keeps_it_who_someone_is_does_not(self):
        self.assertIsNotNone(stamps.stamp(self.db, ('graph_who',)))
        self.assertFalse(self.changed('UPDATE graph_nodes SET strength=strength*0.9,last_at=?,signals=signals+1', '2026-11-08'))
        self.assertFalse(self.changed("UPDATE graph_nodes SET info=json_set(info,'$.profile.title','CEO','$.live.at','2')"))
        self.assertFalse(self.changed('UPDATE graph_nodes SET info=info'))
        self.assertTrue(self.changed("UPDATE graph_nodes SET name='Lee Park'"))
        self.assertTrue(self.changed("UPDATE graph_nodes SET info=json_set(info,'$.side','personal')"))
        self.assertTrue(self.changed("UPDATE graph_nodes SET info=json_insert(info,'$.identifiers[#]','email:lee@home.example')"))
        self.assertTrue(self.changed("UPDATE graph_nodes SET info='not json'"))
        self.assertTrue(self.changed("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('org:acme.example','org','Acme',1,0,'{}')"))
        self.assertTrue(self.changed("DELETE FROM graph_nodes WHERE id='org:acme.example'"))

    def test_a_graph_publish_changes_rows_in_place(self):
        """machine.graph.publish updates a node that is there (an INSERT OR REPLACE would count as a new row): the same table
        after, and a new strength or profile does not count."""
        from machine.graph import publish as graph_publish
        node = lambda name, strength, info: ('email:lee@acme.example', 'person', name, strength, None, 0, None, 0, None, json.dumps(info))
        info = {'identifiers': ['email:lee@acme.example'], 'profile': {'title': 'CFO'}}
        self.db.execute('DELETE FROM graph_nodes')
        graph_publish.replace(self.db, 'graph_nodes', [node('Lee', 1.0, info)])
        self.db.commit()
        before = stamps.stamp(self.db, ('graph_who',))
        graph_publish.replace(self.db, 'graph_nodes', [node('Lee', 0.5, {**info, 'profile': {'title': 'CEO'}})])
        self.db.commit()
        self.assertEqual(stamps.stamp(self.db, ('graph_who',)), before)
        self.assertEqual(self.db.execute('SELECT name,strength,json_extract(info,"$.profile.title") FROM graph_nodes').fetchall(), [('Lee', 0.5, 'CEO')])
        ann = ('email:ann@acme.example', 'person', 'Ann', 2.0, None, 0, None, 0, None, '{}')
        graph_publish.replace(self.db, 'graph_nodes', [node('Lee Park', 0.5, info), ann])
        self.db.commit()
        self.assertNotEqual(stamps.stamp(self.db, ('graph_who',)), before)
        self.assertEqual(self.db.execute('SELECT id,name FROM graph_nodes ORDER BY id').fetchall(),
                         [('email:ann@acme.example', 'Ann'), ('email:lee@acme.example', 'Lee Park')])


if __name__ == '__main__':
    unittest.main()
