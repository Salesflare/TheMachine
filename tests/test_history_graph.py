"""History in the Graph (machine/store/graph_history.py): older mail counts toward closeness, last talked, who knows whom and
the people and organizations, by counting only; never toward projects, "new", reviews, lookups or the Network, and
Fleet answers read it under the same rules as signals. Nothing of it before a graph pass took it in."""
import json
import unittest
from unittest import mock

import test_graph as tg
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

    def parsing(self):
        """Build once: the history metadata parsed."""
        parsed, real = [], graph._metadata

        def counting(text):
            parsed.append(text)
            return real(text)
        with self.store.connect() as db, mock.patch.object(graph, '_metadata', counting):
            db.isolation_level = None
            texts = {r[0] for r in db.execute('SELECT metadata FROM events WHERE history=1')}
            graph.build(db, CONFIG, tg.NOW.isoformat(), history=True)
            self.assertEqual(db.execute("SELECT name FROM sqlite_temp_master WHERE type='table'").fetchall(), [])
        return sorted(t for t in parsed if t in texts), sorted(texts)

    def test_a_build_reads_and_opens_each_history_row_once(self):
        """Each history row is read once and its metadata parsed once (machine/graph/fold.py), however many passes count
        it; its temporary tables go with the build. A repeat build in the process parses only new or changed rows
        (identities.parsed_rows), and one that parses all of them again makes the same Graph."""
        from machine.graph import identities
        self.advance()
        parsed, texts = self.parsing()
        self.assertEqual(parsed, texts)  # each once
        built = self.graph_tables()
        self.assertEqual(self.parsing(), ([], texts))  # unchanged: none parsed again
        self.assertEqual(self.graph_tables(), built)
        identities._parsed.clear()  # a new process
        self.assertEqual(self.parsing(), (texts, texts))
        self.assertEqual(self.graph_tables(), built)

    def test_old_promotions_mail_counts_once_the_owner_wrote_to_its_sender_later(self):
        """Whom the owner wrote to is known only once all history is read: a Promotions mail read before the owner's
        answer to its sender counts once that answer is read, and in full; without it, it counts for nothing."""
        deals = old(140, 'Dana Deals <dana@shop.example>', 'sam@acme.com', labels=('INBOX', 'CATEGORY_PROMOTIONS'))
        self.store.commit_page('work', None, [deals], record_sync=False, history=True)
        self.advance()
        self.build()
        self.assertIsNone(self.node('email:dana@shop.example'))
        answer = old(130, 'Sam <sam@acme.com>', 'dana@shop.example', labels=('SENT',))
        self.store.commit_page('work', None, [answer], record_sync=False, history=True)
        self.advance()
        self.build()
        dana = self.node('email:dana@shop.example')
        self.assertEqual(dana['name'], 'Dana Deals')
        with self.store.connect() as db:
            ids = {r[0] for r in db.execute("SELECT event_id FROM graph_history_events WHERE node_id='email:dana@shop.example'")}
            self.assertEqual(len(ids), 2)  # her mail and the answer

    def test_history_reaches_joins_chat_proof_and_sides(self):
        """The passes after identities read history from the build's tables: an old LinkedIn headline, a meeting, and
        a thread the owner's review called personal (sides), as a signal's would."""
        li = tg.linkedin(100, 'conv-kim', 'Kim Lee', 'Hi', headline='Buyer at Client')
        meeting = {'account_id': 'work', 'source_id': 'old-meet', 'kind': 'calendar.event', 'occurred_at': tg.at(95), 'title': 'Call',
                   'body': '', 'deleted': False, 'metadata': {'created': tg.at(97), 'updated': tg.at(96), 'attendees': [
                       {'email': 'sam@acme.com', 'self': True}, {'email': 'kim@client.example'}]}}
        for e in (li, meeting):
            self.store.commit_page(e['account_id'], None, [e], record_sync=False, history=True)
        with self.store.connect() as db:
            db.execute('CREATE TABLE IF NOT EXISTS share_threads(thread TEXT PRIMARY KEY,verdict TEXT,hand TEXT,hand_at TEXT,event_id INTEGER,at TEXT NOT NULL)')
            for (t,) in db.execute("SELECT json_extract(metadata,'$.thread_id') FROM events WHERE history=1 AND account_id='home'").fetchall():
                db.execute("INSERT OR REPLACE INTO share_threads(thread,verdict,at) VALUES(?,'personal',?)", ('gm:' + t, tg.NOW.isoformat()))
        self.advance()
        self.build()
        pat = self.node('email:pat@gmail.com')
        with self.store.connect() as db:
            info = json.loads(db.execute("SELECT info FROM graph_nodes WHERE id='email:pat@gmail.com'").fetchone()[0])
            self.assertEqual((info['side'], info['side_why']), ('personal', 'review'))
            self.assertTrue(db.execute("SELECT 1 FROM graph_nodes WHERE id='li:conv-kim' OR info LIKE '%li:conv-kim%'").fetchone())
        self.assertTrue(pat)

    def test_an_unsubscribe_sent_in_history_is_found_by_its_subject(self):
        from machine.graph import identities
        unsub = {**old(60, 'Sam <sam@acme.com>', 'unsub-9@list.example', labels=('SENT',)), 'title': 'unsubscribe'}
        self.store.commit_page('work', None, [unsub], record_sync=False, history=True)
        self.advance()
        found, listed = [], identities.list_unsubscribes

        def unsubscribes(*args):
            found.append(listed(*args))
            return found[-1]
        with mock.patch.object(identities, 'list_unsubscribes', unsubscribes):
            self.build()
        with self.store.connect() as db:
            unsub_id = db.execute('SELECT id FROM events WHERE source_id=?', (unsub['source_id'],)).fetchone()[0]
        self.assertIn(unsub_id, found[0])
        self.assertIsNone(self.node('email:unsub-9@list.example'))  # no one the owner wrote to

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
