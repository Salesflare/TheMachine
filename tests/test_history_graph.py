"""History in the Graph (machine/store/graph_history.py): older mail counts toward closeness, last talked, who knows whom and
the people and organizations, by counting only; never toward projects, "new", reviews, lookups or the Network, and
Fleet answers read it under the same rules as signals. Nothing of it before a graph pass took it in."""
import json
import unittest
from unittest import mock

import test_graph as tg
import deletion_reach
import fleet
import person_summary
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

    def same_as_full(self):
        """Builds with what the last build kept (machine/graph/kept.py), then with nothing kept: the two Graphs are the
        same. Returns how many history rows the first build opened."""
        with mock.patch.object(graph_history, 'opened', wraps=graph_history.opened) as opening:
            self.build()
        kept = self.graph_tables()
        with self.store.connect() as db:
            records = db.execute('SELECT count(*) FROM graph_history_records').fetchone()[0]
            db.execute('DELETE FROM graph_history_records')
        with mock.patch.object(graph_history, 'opened', wraps=graph_history.opened) as everything:
            self.build()
        self.assertEqual(self.graph_tables(), kept)
        self.assertEqual(self.opened(everything), records)
        return self.opened(opening)

    def records(self):
        with self.store.connect() as db:
            return {r[0]: r[1] for r in db.execute('SELECT event_id,account_id FROM graph_history_records')}

    def test_a_build_opens_only_new_or_changed_history_and_equals_a_full_rebuild(self):
        self.advance()
        self.assertEqual(self.same_as_full(), 7)  # nothing kept yet: every row opened
        self.assertEqual(set(self.records()), self.history_ids)
        self.assertEqual(self.same_as_full(), 0)  # nothing changed
        later = old(60, 'Lee Park <lee@client.example>', 'sam@acme.com')
        self.store.commit_page('work', None, [later], record_sync=False, history=True)
        with self.store.connect() as db:
            ann = db.execute("SELECT id,metadata FROM events WHERE history=1 AND kind='gmail.message' AND json_extract(metadata,'$.from') LIKE 'Ann%'").fetchone()
            db.execute('UPDATE events SET metadata=? WHERE id=?', (json.dumps({**json.loads(ann[1]), 'from': 'Ann Bell-Ray <ann@client.example>'}), ann[0]))
        self.assertEqual(self.same_as_full(), 2)  # Lee's new row and Ann's rewritten one
        self.assertEqual(self.node('email:ann@client.example')['name'], 'Ann Bell-Ray')
        for same in (1, 0):  # joined by hand, then told apart: nothing to open again
            with self.store.connect() as db:
                db.execute('INSERT OR REPLACE INTO graph_merges(a,b,same,source,created_at) VALUES(?,?,?,?,?)',
                           ('email:ann@client.example', 'email:kim@client.example', same, 'owner', tg.NOW.isoformat()))
            self.assertEqual(self.same_as_full(), 0)
        # the owner writes to the robot now: its old mail counts, from its record (no row opened)
        self.store.commit_page('work', {}, [mail(1, 'Sam <sam@acme.com>', 'noreply@service.example', ('SENT',))])
        self.assertEqual(self.same_as_full(), 0)
        with self.store.connect() as db:  # an account removed: its rows go, with their records (inventory.LINKS)
            home = [r[0] for r in db.execute("SELECT id FROM events WHERE account_id='home'")]
            db.executemany('DELETE FROM events WHERE id=?', [(e,) for e in home])
            deletion_reach.gone(db, 'message', home)
            deletion_reach.gone(db, 'account', ['home'])
        self.assertNotIn('home', self.records().values())
        self.assertEqual(self.same_as_full(), 0)
        self.assertIsNone(self.node('email:pat@gmail.com'))
        with self.store.connect() as db:  # someone deleted permanently: every record goes, and they never come back from one
            graph.delete_person(db, 'email:ann@client.example', CONFIG, tg.NOW.isoformat())
            self.assertEqual(db.execute('SELECT count(*) FROM graph_history_records').fetchone()[0], 0)
        self.assertEqual(self.same_as_full(), len(self.records()))
        self.assertIsNone(self.node('email:ann@client.example'))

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
