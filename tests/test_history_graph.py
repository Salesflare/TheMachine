"""History in the Graph (machine/store/graph_history.py): older mail counts toward closeness, last talked, who knows whom and
the people and organizations, by counting only; never toward projects, "new", reviews, lookups or the Network, and
Fleet answers read it under the same rules as signals. Nothing of it before a graph pass took it in."""
import ast
import inspect
import json
import unittest
import weakref
from pathlib import Path
from unittest import mock

import test_graph as tg
from machine.fleet import core as fleet
from machine.people import person_summary
from machine.store import graph_history

graph, mail = tg.graph, tg.mail
HOME = {'id': 'home', 'email': 'sam@home.example', 'boundary': 'personal:Home'}
CONFIG = {**tg.CONFIG, 'accounts': [*tg.CONFIG['accounts'], HOME]}


def old(days_ago, sender, to, account='work', **extra):
    return {**mail(days_ago, sender, to, **extra), 'account_id': account}


class HistoryGraph(unittest.TestCase):
    node = tg.Graph.node

    def setUp(self):
        tg.Graph.setUp(self)
        self.app.config = CONFIG
        self.live = mail(2, 'Kim Lee <kim@client.example>', 'sam@acme.com', thread='deal')
        self.store.commit_page('work', {}, [self.live, mail(1, 'Sam <sam@acme.com>', 'kim@client.example', ('SENT',), thread='deal')])
        history = [old(200, 'Kim Lee <kim@client.example>', 'sam@acme.com', thread='deal'),
                   old(150, 'Sam <sam@acme.com>', 'kim@client.example', labels=('SENT',)),
                   old(120, 'Sam <sam@acme.com>', 'ann@client.example, kim@client.example', labels=('SENT',)),
                   old(110, 'Ann Bell <ann@client.example>', 'sam@acme.com'),
                   old(100, 'Robot <noreply@service.example>', 'sam@acme.com'),
                   old(90, 'Pat Home <pat@gmail.com>', 'sam@home.example', account='home'),
                   old(80, 'Sam <sam@home.example>', 'pat@gmail.com', account='home', labels=('SENT',))]
        for e in history:
            self.store.commit_page(e['account_id'], None, [e], record_sync=False, history=True)
        with self.store.connect() as db:
            db.execute("INSERT INTO projects(id,name,created_at) VALUES(1,'Deal',?)", (tg.NOW.isoformat(),))
            live_id = db.execute('SELECT id FROM events WHERE source_id=?', (self.live['source_id'],)).fetchone()[0]
            db.execute("INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(?,1,'review',?)", (live_id, tg.NOW.isoformat()))
            self.history_ids = {r[0] for r in db.execute('SELECT id FROM events WHERE history=1')}

    def build(self):
        with self.store.connect() as db:
            db.isolation_level = None
            return graph.build(db, CONFIG, tg.NOW.isoformat(), history=True)

    def advance(self, step=graph_history.STEP):
        horizon = (tg.NOW - tg.dt.timedelta(days=graph.HORIZON_DAYS)).isoformat()
        with self.store.connect() as db:
            return graph_history.advance(db, horizon, tg.NOW.isoformat(), step)

    def test_no_history_before_a_graph_pass_took_it_in(self):
        self.assertEqual(self.build()['history'], 0)
        self.assertIsNone(self.node('email:ann@client.example'))
        kim = self.node('email:kim@client.example')
        self.assertEqual(kim['signals'], 2)

    def test_each_pass_takes_in_a_bounded_slice_newest_first(self):
        self.assertTrue(self.advance(step=2))
        self.assertEqual(self.build()['history'], 2)
        self.assertTrue(self.advance(step=2))
        self.assertEqual(self.build()['history'], 4)
        while self.advance(step=2):
            pass
        self.assertEqual(self.build()['history'], 7)
        self.assertFalse(self.advance(step=2))

    def test_history_counts_toward_people_closeness_and_who_knows_whom_only(self):
        self.build()
        before = self.node('email:kim@client.example')
        self.advance()
        self.build()
        kim, ann = self.node('email:kim@client.example'), self.node('email:ann@client.example')
        self.assertGreater(kim['strength'], before['strength'])
        self.assertEqual(kim['signals'], 2)  # its signals; history counted apart
        self.assertEqual((ann['name'], ann['org']), ('Ann Bell', 'org:client.example'))
        self.assertIsNone(self.node('email:noreply@service.example'))  # automated senders stay out, as with signals
        with self.store.connect() as db:
            info = json.loads(db.execute("SELECT info FROM graph_nodes WHERE id='email:ann@client.example'").fetchone()[0])
            self.assertEqual((info['live'], info['history']), (0, 2))
            self.assertTrue(db.execute("SELECT 1 FROM graph_links WHERE kind='together' AND a='email:ann@client.example' AND b='email:kim@client.example'").fetchone())
            # graph_events (what reviews, preparations, to-dos and the Team Graph read) holds signals only
            self.assertFalse({r[0] for r in db.execute('SELECT event_id FROM graph_events')} & self.history_ids)
            self.assertEqual({r[0] for r in db.execute("SELECT event_id FROM graph_history_events WHERE node_id LIKE 'project:%'")}, set())
            project = {r[0] for r in db.execute("SELECT event_id FROM graph_events WHERE node_id='project:1'")}
            self.assertEqual(project & self.history_ids, set())  # an old mail in the deal's thread never joins the project
            # never "new", never a review's or a summary's pick, never looked up
            self.assertNotIn('email:ann@client.example', [p['id'] for p in graph.overview(db)['new']])
            picked = db.execute(f"SELECT id FROM graph_nodes WHERE kind='person' AND {graph_history.live()}>=0.01").fetchall()
            self.assertNotIn('email:ann@client.example', [r[0] for r in picked])
            self.assertNotIn('email:ann@client.example', [p['id'] for p in person_summary.active(db, tg.NOW)])

    def test_an_organization_known_only_from_history_is_never_looked_up(self):
        import enrichment
        for e in (old(60, 'Lee Park <lee@vendor.example>', 'sam@acme.com'),
                  old(59, 'Sam <sam@acme.com>', 'lee@vendor.example', labels=('SENT',))):
            self.store.commit_page(e['account_id'], None, [e], record_sync=False, history=True)
        self.advance()
        self.build()
        with self.store.connect() as db:
            info = json.loads(db.execute("SELECT info FROM graph_nodes WHERE id='org:vendor.example'").fetchone()[0])
            self.assertEqual(info['live'], 0)  # on the Graph, from history alone
            picked = enrichment.due(db, tg.NOW.isoformat(), 50, countries=False)
            self.assertIn('client.example', picked)  # its people write now too: looked up as before
            self.assertNotIn('vendor.example', picked)
            db.execute("UPDATE graph_nodes SET info=json_set(info,'$.manual',json('true')) WHERE id='org:vendor.example'")
            self.assertIn('vendor.example', enrichment.due(db, tg.NOW.isoformat(), 50, countries=False))  # the owner made it

    def graph_tables(self):
        with self.store.connect() as db:
            return {t: [tuple(r) for r in db.execute(f'SELECT * FROM {t} ORDER BY 1,2,3')]
                    for t in ('graph_nodes', 'graph_links', 'graph_events', 'graph_history_events', 'graph_same', 'graph_unnamed')}

    @staticmethod
    def opened(spy):
        return sum(len(c.args[1]) for c in spy.call_args_list)

    def test_a_build_opens_only_new_or_changed_history_and_equals_one_that_opens_all(self):
        self.advance()
        self.build()  # this process has opened every history row
        later = old(60, 'Lee Park <lee@client.example>', 'sam@acme.com')
        self.store.commit_page('work', None, [later], record_sync=False, history=True)
        with self.store.connect() as db:
            ann = db.execute("SELECT id,metadata FROM events WHERE history=1 AND kind='gmail.message' AND json_extract(metadata,'$.from') LIKE 'Ann%'").fetchone()
            db.execute('UPDATE events SET metadata=? WHERE id=?', (json.dumps({**json.loads(ann[1]), 'from': 'Ann Bell-Ray <ann@client.example>'}), ann[0]))
            db.execute("UPDATE events SET deleted=1 WHERE history=1 AND account_id='home'")  # Pat's two, gone
            db.execute("INSERT INTO graph_merges(a,b,same,source,created_at) VALUES('email:ann@client.example','email:kim@client.example',0,'owner',?)",
                       (tg.NOW.isoformat(),))  # an owner edit: the rebuild it starts
        with mock.patch.object(graph_history, '_open', wraps=graph_history._open) as opening:
            self.build()
        self.assertEqual(self.opened(opening), 2)  # Lee's new row and Ann's rewritten one; the rest as this process had them
        cached = self.graph_tables()
        self.assertEqual(self.node('email:ann@client.example')['name'], 'Ann Bell-Ray')
        self.assertIsNone(self.node('email:pat@gmail.com'))
        graph_history._opened.clear()  # a new process: every row opened again
        with mock.patch.object(graph_history, '_open', wraps=graph_history._open) as opening:
            self.build()
        self.assertEqual(self.opened(opening), 6)
        self.assertEqual(self.graph_tables(), cached)

    def test_a_history_row_keeps_every_metadata_key_the_later_passes_read(self):
        """A history row reaches the passes after identities with only identities.LATER of its metadata: each key
        graph.thread_key and the passes given per_event read (m.get('k'), m['k'], 'k' in m) is one of them, or it would
        read as missing."""
        from machine.graph import identities
        root = Path(__file__).resolve().parent.parent
        passes = ('joins.py', 'chat_proof.py', 'strength.py', 'sides.py')
        sources = [inspect.getsource(graph.thread_key), *((root / 'machine' / 'graph' / f).read_text() for f in passes)]
        named = set()
        for source in sources:
            for node in ast.walk(ast.parse(source)):
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == 'get':
                    holder, key = node.func.value, node.args[0] if node.args else None
                elif isinstance(node, ast.Subscript):
                    holder, key = node.value, node.slice
                elif isinstance(node, ast.Compare) and len(node.ops) == 1 and isinstance(node.ops[0], (ast.In, ast.NotIn)):
                    holder, key = node.comparators[0], node.left
                else:
                    continue
                if isinstance(holder, ast.Name) and holder.id == 'm' and isinstance(key, ast.Constant) and isinstance(key.value, str):
                    named.add(key.value)
        self.assertTrue(named)
        self.assertEqual(sorted(named - set(identities.LATER)), [])
        # and those passes are the only ones per_event goes to: a new one must be scanned too
        build = ast.parse(inspect.getsource(graph._build_in))
        given = {n.func.id for n in ast.walk(build) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
                 and any(isinstance(a, ast.Name) and a.id == 'per_event' for a in n.args)}
        self.assertEqual(given, {'join_identities', 'weigh_contact', 'read_sides'})

    def test_a_history_row_reaches_the_later_passes_slim_and_the_graph_is_the_same_as_with_all_of_it(self):
        """After identities a history row holds only identities.LATER of its metadata and a signal all of it; and the
        Graph, with old chats, a meeting and threads the owner called personal (sides reads their thread), is the one
        a build keeping all of it makes."""
        from machine.graph import identities, joins, reading
        li = tg.linkedin(100, 'conv-kim', 'Kim Lee', 'Hi', headline='Buyer at Client')
        meeting = {'account_id': 'work', 'source_id': 'old-meet', 'kind': 'calendar.event', 'occurred_at': tg.at(95), 'title': 'Call',
                   'body': '', 'deleted': False, 'metadata': {'created': tg.at(97), 'updated': tg.at(96), 'attendees': [
                       {'email': 'sam@acme.com', 'self': True}, {'email': 'kim@client.example'}]}}
        for e in (li, meeting):
            self.store.commit_page(e['account_id'], None, [e], record_sync=False, history=True)
        with self.store.connect() as db:
            db.execute('CREATE TABLE IF NOT EXISTS share_threads(thread TEXT PRIMARY KEY,verdict TEXT,hand TEXT,hand_at TEXT,event_id INTEGER,at TEXT NOT NULL)')
            for (t,) in db.execute("SELECT json_extract(metadata,'$.thread_id') FROM events WHERE history=1 AND kind='gmail.message'").fetchall():
                db.execute("INSERT OR REPLACE INTO share_threads(thread,verdict,at) VALUES(?,'personal',?)", ('gm:' + t, tg.NOW.isoformat()))
        self.advance()
        seen, real = [], joins.join_identities

        def spy(db, per_event, *args, **kwargs):
            seen.append({e: m for e, (_, _, _, m, _) in per_event.items()})
            return real(db, per_event, *args, **kwargs)
        with mock.patch.object(joins, 'join_identities', spy):
            self.build()
        slim = self.graph_tables()
        history = {e: m for e, m in seen[0].items() if e in self.history_ids}
        live = {e: m for e, m in seen[0].items() if e not in self.history_ids}
        self.assertTrue(history and live)
        self.assertTrue(all(set(m) <= set(identities.LATER) for m in history.values()))
        self.assertTrue(any('from' in m for m in live.values()))  # a signal keeps all of its metadata
        with self.store.connect() as db:
            every = {k for (m,) in db.execute('SELECT metadata FROM events') if m for k in json.loads(m)}
        graph_history._opened.clear()
        with mock.patch.object(identities, 'LATER', tuple(sorted(every))), mock.patch.object(reading, 'MAIL', tuple(sorted(every))):
            self.build()
        self.assertEqual(self.graph_tables(), slim)

    def test_each_part_of_a_build_goes_after_its_last_reader(self):
        """What a build holds at once is the memory a small server needs for it: the signals are gone when the people
        are made, the joins' keys right after them (the signals per identity stay for the permanent ids only), and each
        node's messages once its rows are staged, before the publish compares."""
        from machine.graph import join_keys, people, publish, rows

        class Signals(list):  # a list that can be watched
            pass
        self.advance()
        real_signals, real_people = graph._signals, people.person_nodes
        real_rows, real_compare, real_keys = rows.event_and_unnamed_rows, publish.compare, join_keys.Keys
        for ids in (False, True):
            held, seen = {}, []

            def signals(*args):
                found = Signals(real_signals(*args))
                held['signals'] = weakref.ref(found)
                return found

            def keys(*args, **kwargs):
                held['keys'] = real_keys(*args, **kwargs)
                return held['keys']

            def person_nodes(*args, **kwargs):
                self.assertIsNone(held['signals']())
                self.assertIsNone(held['keys'].threads)
                self.assertEqual(held['keys'].signals is None, not ids)
                seen.append('people')
                return real_people(*args, **kwargs)

            def event_rows(db, nodes, links, kept, node_events, project_events, direct_people, history_events, unnamed):
                held['events'] = (node_events, history_events)
                self.assertTrue(node_events and history_events)
                return real_rows(db, nodes, links, kept, node_events, project_events, direct_people, history_events, unnamed)

            def compare(*args):
                self.assertEqual([len(e) for e in held['events']], [0, 0])
                seen.append('compare')
                return real_compare(*args)
            with mock.patch.object(graph, '_signals', signals), mock.patch('machine.graph.join_keys.Keys', keys), \
                    mock.patch.object(people, 'person_nodes', person_nodes), mock.patch.object(rows, 'event_and_unnamed_rows', event_rows), \
                    mock.patch.object(publish, 'compare', compare), mock.patch.dict(CONFIG, {'entity_ids': ids}):
                built = self.build()
            self.assertEqual(seen, ['people', 'compare'])
            self.assertEqual(built['signals'], 2)

    def test_the_rows_of_a_build_are_the_same_made_one_node_at_a_time(self):
        """A build that holds the write lock makes its rows at the publish, the others before it: the same Graph."""
        self.advance()
        self.build()
        apart = self.graph_tables()
        with self.store.connect() as db:
            for table in ('graph_events', 'graph_history_events'):
                self.assertTrue(db.execute(f'SELECT COUNT(*) FROM {table}').fetchone()[0])
                db.execute(f'DELETE FROM {table}')
        with self.store.connect() as db:
            db.isolation_level = None
            graph.build(db, CONFIG, tg.NOW.isoformat(), history=True, tries=0)
        self.assertEqual(self.graph_tables(), apart)

    def test_history_is_held_small_and_opened_once(self):
        """identities.history_rows: a history row is opened once and held packed (no dict, a mail only what a build
        reads) until read_identities' main loop takes it, one row at a time, and nothing of it stays; whether it could be an unsubscribe and whom the owner wrote to are taken at that first
        read, and an unsubscribe sent in history is still found by its subject."""
        from machine.graph import identities, reading
        unsub = {**old(60, 'Sam <sam@acme.com>', 'unsub-9@list.example', labels=('SENT',)), 'title': 'unsubscribe'}
        self.store.commit_page('work', None, [unsub], record_sync=False, history=True)
        self.advance()
        held, found, real, listed = [], [], identities.history_rows, identities.list_unsubscribes
        opened, packed = [], []

        class Counted(reading.Reader):
            def opened(self, text):
                opened.append(1)
                return super().opened(text)

        def rows(found, owner, reader):
            held.extend(real(found, owner, Counted(None)))
            packed.extend(r[4].names for r in held)
            return held

        def unsubscribes(*args):
            found.append(listed(*args))
            return found[-1]
        with mock.patch.object(identities, 'history_rows', rows), mock.patch.object(identities, 'list_unsubscribes', unsubscribes):
            self.build()
        self.assertTrue(held and all(type(r[4]) is reading.Packed for r in held))
        self.assertTrue(all(r[4].values == () for r in held), 'taken by the main loop: gone')
        self.assertTrue(packed and all(set(names) <= set(reading.MAIL) for names in packed))
        self.assertEqual(len(opened), len(held), 'each history row opened once')
        with self.store.connect() as db:
            unsub_id = db.execute('SELECT id FROM events WHERE source_id=?', (unsub['source_id'],)).fetchone()[0]
        self.assertIn(unsub_id, found[0])
        by_id = {r[0]: r for r in held}
        self.assertTrue(by_id[unsub_id][5])
        self.assertIn('kim@client.example', {a for r in held if r[6] for a in r[6]})  # the owner wrote to Kim in history

    def test_a_page_timeline_shows_the_history_its_last_contact_counts_and_a_model_never_reads_it(self):
        self.advance()
        self.build()
        ann, org = self.node('email:ann@client.example'), self.node('org:client.example')
        self.assertTrue(ann['last_at'])  # last contact from history alone
        shown = {i['id']: i for i in self.app.graph_timeline('email:ann@client.example', now=tg.NOW.isoformat())['items'] if i['type'] == 'event'}
        self.assertTrue(shown and set(shown) <= self.history_ids)
        self.assertEqual(max(i['occurred_at'] for i in shown.values())[:10], ann['last_at'])  # the newest row is the last contact
        # The organization: its people's history and signals, newest first, its last contact on top
        items = [i for i in self.app.graph_timeline('org:client.example', now=tg.NOW.isoformat())['items'] if i['type'] == 'event']
        self.assertTrue(set(shown) <= {i['id'] for i in items})
        self.assertEqual(items[0]['occurred_at'][:10], org['last_at'])
        with self.store.connect() as db:
            self.assertFalse(set(graph.recent_messages(db, 'org:client.example', 100, now=tg.NOW.isoformat())) & self.history_ids)
            self.assertEqual(graph.timeline(db, 'email:ann@client.example', now=tg.NOW.isoformat())['items'], [])

    def test_fleet_who_knows_reads_work_history_and_never_personal_history(self):
        self.advance()
        self.build()
        work = fleet.work_accounts(CONFIG)
        with self.store.connect() as db:
            self.assertTrue(fleet.relationships(db, 'ann@client.example', work, False)['knows'])
            self.assertFalse(fleet.relationships(db, 'pat@gmail.com', work, False)['knows'])  # only personal history
            # a Team Graph gate that shares nothing: history goes nowhere a signal wouldn't
            self.assertFalse(fleet.relationships(db, 'ann@client.example', work, False, ok=lambda row: False)['knows'])
            pat = json.loads(db.execute("SELECT info FROM graph_nodes WHERE id='email:pat@gmail.com'").fetchone()[0])
        self.assertEqual(pat['side'], 'personal')


if __name__ == '__main__':
    unittest.main()
