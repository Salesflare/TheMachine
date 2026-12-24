"""Opening a person in the Graph: who each to-do is about is judged once and kept while nothing it was judged by changes
(card_lead.not_theirs), an Intercom conversation is opened once per version of it, and both are made ahead after a build
(App.graph_ready). Every kept answer is held against one worked out from nothing."""
import gc
import json
import random
import threading
import time
import unittest
import weakref
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch

from machine.graph import card_lead
from machine.web.graph_page import Same
from test_timeline import graph, intercom, meeting, tg
import test_timeline

IVY, LEO, MAX = 'email:ivy@globex.example', 'email:leo@globex.example', 'email:max@other.example'


class SameAnswer(unittest.TestCase):
    def test_asks_that_wait_share_the_next_turn_and_never_one_that_started_before_them(self):
        same, started, go, made = Same(), threading.Event(), threading.Event(), []

        def make():
            made.append(len(made))
            if len(made) == 1:
                started.set()
                go.wait(10)
            return made[-1]
        with ThreadPoolExecutor(6) as pool:
            first = pool.submit(same.answer, 'a', make)
            self.assertTrue(started.wait(10))
            rest = [pool.submit(same.answer, 'a', make) for _ in range(4)]
            self.assertEqual(pool.submit(same.answer, 'b', lambda: 'b').result(10), 'b')  # another page waits for nobody
            while pool._work_queue.qsize():
                time.sleep(0.01)
            time.sleep(0.1)
            go.set()
            self.assertEqual(first.result(10), 0)
            self.assertEqual([f.result(10) for f in rest], [1] * 4)  # what was saved during the first turn is in theirs
        self.assertEqual((made, same.turns), ([0, 1], {}))
        self.assertEqual(same.answer('a', make), 2)

    def test_an_error_reaches_everyone_and_the_next_ask_tries_again(self):
        same = Same()
        with self.assertRaises(ValueError):
            same.answer('a', lambda: int('x'))
        self.assertEqual((same.answer('a', lambda: 1), same.turns), (1, {}))


class GraphOpen(unittest.TestCase):
    add, build = tg.Graph.add, tg.Graph.build

    def setUp(self):
        test_timeline.Timeline.setUp(self)
        card_lead._JUDGED.clear()
        card_lead._SURE['now'] = (None, {})
        self.add(tg.mail(2, 'Leo Marsh <leo@globex.example>', 'sam@acme.com', title='Seats'), tg.mail(1, 'Max Orr <max@other.example>', 'sam@acme.com', title='Venue'),
                 meeting(1, 'Venue walk', 'leo@globex.example', 'max@other.example'))
        self.build()
        with self.store.connect() as db:
            self.on = {t: [r[0] for r in db.execute('SELECT id FROM events WHERE title=? ORDER BY id', (t,))] for t in ('Seats', 'Venue', 'Venue walk')}
            for title, ids in (('Answer on the seats', [*self.on['Seats'], *self.on['Venue walk']]), ('Book the venue', [*self.on['Venue'], *self.on['Venue walk']])):
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,?,'',?,'[\"work\"]','pending',?)",
                           (title, title, title, json.dumps(ids), tg.at(1)))
            self.seats, self.venue = (db.execute('SELECT id FROM suggestions WHERE title=?', (t,)).fetchone()[0] for t in ('Answer on the seats', 'Book the venue'))

    def run_sql(self, sql, *args):
        with self.store.connect() as db:
            db.execute(sql, args)

    def answer(self, node):
        """not_theirs as a page asks it, the same as each to-do judged from nothing."""
        with self.store.connect() as db:
            cards = [dict(c) for c in db.execute('SELECT id,title,body,awaiting,event_ids FROM suggestions')]
            found = card_lead.not_theirs(db, cards, [node])
            plain = set()
            for card in cards:
                ids = json.loads(card['event_ids'])
                on = {r['id'] for r in card_lead.links(db, ids)}
                if node in on and node in card_lead.about(db, ids, card_lead.links(db, ids), card)[0]:
                    plain.add(card['id'])
        self.assertEqual(found, plain)
        return found

    def judged(self, call):
        with patch.object(card_lead, 'about', wraps=card_lead.about) as about:
            call()
        return about.call_count

    def test_a_verdict_is_kept_and_made_again_when_anything_it_was_made_from_changes(self):
        self.assertEqual(self.answer(LEO), {self.venue})  # only on the walk
        self.assertEqual(self.answer(MAX), {self.seats})
        ask = lambda: self.run_not_theirs(LEO)  # noqa: E731
        self.assertEqual(self.judged(ask), 0)
        with patch.object(card_lead, '_marks') as looked:
            self.assertEqual((ask(), self.run_not_theirs(MAX)), ({self.venue}, {self.seats}))  # nothing changed: not even looked up
            looked.assert_not_called()
        # the to-do's own words
        self.run_sql("UPDATE suggestions SET title='Book the venue with Leo Marsh' WHERE id=?", self.venue)
        self.assertEqual(self.answer(LEO), set())
        self.run_sql("UPDATE suggestions SET title='Book the venue with Kim' WHERE id=?", self.venue)
        self.assertEqual(self.answer(LEO), {self.venue})
        # a person's name, as a build or an edit writes it
        self.run_sql("UPDATE graph_nodes SET name='Kim Marsh' WHERE id=?", LEO)
        self.assertEqual(self.answer(LEO), set())
        self.run_sql("UPDATE graph_nodes SET name='Leo Marsh' WHERE id=?", LEO)
        self.assertEqual(self.answer(LEO), {self.venue})
        # who is on a message
        self.run_sql("INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,1)", LEO, self.on['Venue'][0], tg.at(1))
        self.assertEqual(self.answer(LEO), set())
        self.run_sql('DELETE FROM graph_events WHERE node_id=? AND event_id=?', LEO, self.on['Venue'][0])
        self.assertEqual(self.answer(LEO), {self.venue})
        # a message itself: another one wrote it
        with self.store.connect() as db:
            m = json.loads(db.execute('SELECT metadata FROM events WHERE id=?', (self.on['Venue'][0],)).fetchone()[0])
            db.execute('UPDATE events SET metadata=? WHERE id=?', (json.dumps({**m, 'from': 'Leo Marsh <leo@globex.example>'}), self.on['Venue'][0]))
        self.assertEqual(self.answer(LEO), set())

    def test_a_new_message_or_the_reviews_bookkeeping_leaves_every_verdict_not_even_looked_up(self):
        """Any new message made the next person opened wait while all their to-dos were looked at again, 100 ms and more."""
        self.answer(LEO)
        self.add(tg.mail(0, 'Ivy Parker <ivy@else.example>', 'sam@acme.com', title='Something else'))
        self.run_sql('UPDATE events SET analyzed_version=version,deferrals=1')
        self.run_sql("UPDATE suggestions SET status='completed' WHERE id=?", self.venue)
        with patch.object(card_lead, '_marks') as looked:
            self.assertEqual(self.run_not_theirs(LEO), {self.venue})
            looked.assert_not_called()

    def test_made_ahead_is_there_for_the_page(self):
        with self.store.connect() as db:
            card_lead.judge(db, [self.seats, self.venue])
        with patch.object(card_lead, '_marks') as looked:
            self.assertEqual((self.run_not_theirs(LEO), self.run_not_theirs(MAX)), ({self.venue}, {self.seats}))
            looked.assert_not_called()

    def test_a_message_that_comes_back_counts(self):
        self.answer(LEO)
        with self.store.connect() as db:
            last = db.execute('SELECT max(id) FROM events').fetchone()[0]
            db.execute('UPDATE suggestions SET event_ids=? WHERE id=?', (json.dumps([last + 5, *self.on['Venue walk']]), self.venue))
            db.execute("INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,1)", (LEO, last + 5, tg.at(1)))
        self.answer(LEO)
        with self.store.connect() as db:  # as a backup puts it back: under its own id, the newest
            db.execute('INSERT INTO events(id,account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) '
                       "SELECT ?,account_id,'back',kind,occurred_at,title,body,metadata,content_hash,ingested_at FROM events WHERE id=?", (last + 5, self.on['Seats'][0]))
        self.assertEqual(self.answer(LEO), set())

    def test_kept_says_what_judging_from_nothing_says_after_any_change(self):
        rng, seen = random.Random(3), set()
        people = [r'Leo Marsh <leo@globex.example>', 'Max Orr <max@other.example>', 'Ivy Parker <ivy@else.example>', 'desk@venue.example']
        for n in range(80):
            what, one = rng.randrange(8), rng.choice((self.seats, self.venue))
            every = [i for ids in self.on.values() for i in ids]
            if what == 0:
                self.add(tg.mail(0, rng.choice(people), 'sam@acme.com', title=f'New {n}'))
            elif what == 1:
                with self.store.connect() as db:
                    i = rng.choice(every)
                    m = json.loads(db.execute('SELECT metadata FROM events WHERE id=?', (i,)).fetchone()[0])
                    db.execute('UPDATE events SET metadata=? WHERE id=?', (json.dumps({**m, 'from': rng.choice(people)}), i))
            elif what == 2:
                self.run_sql('UPDATE suggestions SET title=? WHERE id=?', rng.choice(('Ask Leo Marsh', 'Ask Max Orr', 'Ask about it', 'Call Leo')), one)
            elif what == 3:
                self.run_sql('UPDATE suggestions SET event_ids=? WHERE id=?', json.dumps(rng.sample(every, 2)), one)
            elif what == 4:
                self.run_sql('UPDATE graph_nodes SET name=? WHERE id=?', rng.choice(('Leo Marsh', 'Max Orr', 'Kim Vos')), rng.choice((LEO, MAX)))
            elif what == 5:
                self.run_sql('INSERT OR REPLACE INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,?)', rng.choice((LEO, MAX)), rng.choice(every), tg.at(1), rng.randrange(2))
            elif what == 6:
                self.run_sql('DELETE FROM graph_events WHERE node_id=? AND event_id=?', rng.choice((LEO, MAX)), rng.choice(every))
            elif what == 7:
                self.run_sql('INSERT OR REPLACE INTO graph_identifiers(identifier,node_id) VALUES(?,?)', 'email:desk@venue.example', rng.choice((LEO, MAX)))
            for node in (LEO, MAX):
                seen.add((node, frozenset(self.answer(node))))  # it compares the two itself
        self.assertGreater(len(seen), 4)

    def test_whose_an_address_is_counts(self):
        """The one who wrote is known by another address: once that is another person's, the verdict is made again."""
        with self.store.connect() as db:
            m = json.loads(db.execute('SELECT metadata FROM events WHERE id=?', (self.on['Venue'][0],)).fetchone()[0])
            db.execute('UPDATE events SET metadata=? WHERE id=?', (json.dumps({**m, 'from': 'desk@venue.example'}), self.on['Venue'][0]))
        self.assertEqual(self.answer(LEO), {self.venue})
        with self.store.connect() as db:
            info = json.loads(db.execute('SELECT info FROM graph_nodes WHERE id=?', (LEO,)).fetchone()[0])
            db.execute('UPDATE graph_nodes SET info=? WHERE id=?', (json.dumps({**info, 'identifiers': [*info['identifiers'], 'email:desk@venue.example']}), LEO))
            db.execute('INSERT OR REPLACE INTO graph_identifiers(identifier,node_id) VALUES(?,?)', ('email:desk@venue.example', LEO))
        self.assertEqual(self.answer(LEO), set())

    def run_not_theirs(self, node):
        with self.store.connect() as db:
            return card_lead.not_theirs(db, [dict(c) for c in db.execute('SELECT id,title,body,awaiting,event_ids FROM suggestions')], [node])

    def test_a_change_to_somebody_else_judges_nothing_again(self):
        self.answer(LEO)
        self.answer(MAX)
        self.run_sql("UPDATE graph_nodes SET name='Ivy Parker' WHERE id=?", IVY)  # on none of these to-dos
        self.assertEqual(self.judged(lambda: self.run_not_theirs(LEO)), 0)

    def test_inside_a_write_nothing_is_kept(self):
        with self.store.connect() as db:
            db.execute("UPDATE graph_nodes SET name='Kim Marsh' WHERE id=?", (LEO,))
            card_lead.not_theirs(db, [dict(c) for c in db.execute('SELECT id,title,body,awaiting,event_ids FROM suggestions')], [LEO])
            self.assertEqual(card_lead._JUDGED, {})
            db.rollback()
        self.assertEqual(self.answer(LEO), {self.venue})

    def test_a_long_timeline_judges_each_to_do_once(self):
        """It was asked after every 400 messages, for all the to-dos so far."""
        self.add(*[{**tg.mail(3, 'Leo Marsh <leo@globex.example>', 'sam@acme.com', title=f'Note {i}'), 'source_id': f'note{i}'} for i in range(900)])
        self.build()
        with patch.object(card_lead, 'not_theirs', wraps=card_lead.not_theirs) as asked:
            found = self.app.graph_timeline(LEO)
        self.assertEqual(asked.call_count, 1)
        self.assertGreater(found['total'], 900)
        with self.store.connect() as db:
            cards = [i['id'] for i in graph.timeline(db, LEO, 'cards')['items'] if i['type'] == 'card']
        self.assertEqual(cards, [self.seats])

    def test_only_a_changed_conversation_is_opened_again(self):
        with self.store.connect() as db:
            graph._INTERCOM.clear()
            before = graph.intercom_index(db)
        self.add(intercom(4, '101', 'kim@globex.example', 'Export fails', ('c-kim',)), intercom(2, '105', 'new@globex.example', 'New one'))
        with self.store.connect() as db, patch.object(graph, 'relayed', wraps=graph.relayed) as opened:
            after = graph.intercom_index(db)
            self.assertEqual(opened.call_count, 2)
            graph._INTERCOM.clear()
            self.assertEqual(graph.intercom_index(db), after)
        self.assertEqual((len(before), len(after)), (4, 5))
        self.assertIn(frozenset({'kim@globex.example'}), [r[2] for r in after])
        self.run_sql("UPDATE events SET deleted=1 WHERE source_id='105'")
        with self.store.connect() as db:
            self.assertEqual(len(graph.intercom_index(db)), 4)

    def test_made_ahead_after_a_build_and_not_again_while_nothing_changed(self):
        self.app.stop, self.app.graph_dirty, self.app.fleet = threading.Event(), threading.Event(), None
        self.assertEqual(self.judged(self.app.graph_ready), 2)
        self.assertEqual(self.judged(lambda: self.app.graph_timeline(LEO)), 0)
        with patch.object(card_lead, 'judge') as judge:
            self.app.graph_ready()
            judge.assert_not_called()
            self.run_sql("UPDATE graph_state SET built_at='2099-01-01T00:00:00+00:00'")  # the next build
            self.app.graph_ready()
            judge.assert_called()

    def test_python_looks_for_what_nothing_uses_before_the_page_and_loses_nothing(self):
        """Its full look comes at the end of what is made ahead, not with the first page. What stayed then and is let go of
        later is found at the next one."""
        class Pair:
            pass
        self.app.stop, self.app.graph_dirty, self.app.fleet = threading.Event(), threading.Event(), None
        self.addCleanup(gc.unfreeze)
        one, other = Pair(), Pair()
        one.other, other.one, gone = other, one, weakref.ref(one)
        self.app.graph_ready()
        self.assertGreater(gc.get_freeze_count(), 0)
        del one, other
        self.run_sql("UPDATE graph_state SET built_at='2099-01-01T00:00:00+00:00'")  # the next build
        self.app.graph_ready()
        self.assertIsNone(gone())

    def test_an_error_ahead_of_a_page_never_stops_the_graph_worker(self):
        self.app.stop, self.app.graph_dirty, self.app.fleet = threading.Event(), threading.Event(), None
        with patch.object(card_lead, 'judge', side_effect=AttributeError):
            self.app.graph_ready()
        self.assertEqual(self.judged(self.app.graph_ready), 2)

    def test_the_lists_come_without_the_boards_and_all_else_is_the_same(self):
        """People and Organizations ask for part=lists; every other part is as in the whole answer, which has the boards."""
        import http.client
        import served
        from machine.graph import boards
        self.run_sql("INSERT INTO boards(id,name,stages,source,created_at) VALUES(1,'Partners','[{\"name\":\"Lead\"}]','owner',?)", tg.at(1))
        self.run_sql("INSERT INTO projects(id,name,created_at,board_id,stage,value) VALUES(1,'Globex deal',?,1,'Lead',10)", tg.at(1))
        with self.store.connect() as db, patch.object(boards.graph, 'boards') as made:
            self.assertEqual(boards.board_list(db), [{'id': 1, 'name': 'Partners', 'side': True, 'visibility': 'team', 'default': False,
                                                      'stages': [{'name': 'Lead'}, {'name': graph.STALLED, 'side': True}], 'deal': True}])
            made.assert_not_called()
        self.app.token, self.app.owner_token, self.app.stop = 'test-token', 'owner-key', threading.Event()
        self.app.config = {**self.app.config, 'tailscale_owner': 'owner@example.com', 'dashboard_host': 'machine.example:8443', 'port': 0, 'http_timeout': 1}
        port = served.serve(self)

        def get(path):
            conn = http.client.HTTPConnection('127.0.0.1', port, timeout=20)
            conn.request('GET', path, headers={'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com'})
            answer = json.loads(conn.getresponse().read())
            conn.close()
            return answer
        whole, lists, pick = get('/api/graph'), get('/api/graph?part=lists'), get('/api/graph?part=pick')
        apart = {'boards', 'board_suggestions', 'project_names', 'person_names'}
        self.assertEqual(set(whole) - set(lists), apart)
        self.assertEqual({k: v for k, v in lists.items() if k != '_token'}, {k: v for k, v in whole.items() if k not in apart | {'_token'}})
        self.assertEqual(pick, {'board_list': whole['board_list'], 'person_names': whole['person_names']})
        self.assertEqual([b['name'] for b in whole['boards']], ['Partners'])

    def test_a_boards_to_dos_are_looked_up_by_their_signals_never_by_every_project(self):
        """With a list of 1,320 projects it asked for each signal under each project: a second on every open of Projects."""
        from machine.graph import boards
        plans = []
        with self.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) "
                       "SELECT 'todo'||id,'k'||id,'Plan','',json_array(id),'[\"work\"]','pending','2026-10-01' FROM events")

            class Asked:
                def execute(self, sql, args=()):
                    if 'graph_events' in sql:
                        plans.extend(r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql, args))
                    return db.execute(sql, args)
            found = boards._todos(Asked(), {LEO: 'Leo'})  # any node: the people here stand in for projects
            self.assertEqual({i for i, _ in found[LEO] if i.startswith('todo')}, {'todo' + str(r[0]) for r in db.execute('SELECT event_id FROM graph_events WHERE node_id=? AND probable=0', (LEO,))})
        self.assertTrue(found[LEO])
        self.assertTrue(any('graph_events_event' in p for p in plans), plans)

    def test_the_owners_company_is_told_by_domain_as_before(self):
        team = (frozenset({'org:acme.com'}), ('email:a@acme.co', 'slack:U1', 'email:b@x@odd.example', 'email:c@'))
        for key in ('acme.com', 'acme.co', 'cme.co', 'odd.example', 'x@odd.example', 'U1', '', None, 'other.example'):
            tail = '@' + str(key or '')
            self.assertEqual(graph.own_domain(None, key, team), 'org:' + str(key or '') in team[0] or any(i.endswith(tail) for i in team[1]), key)

    def test_nothing_is_made_ahead_beside_a_do_it_or_a_review(self):
        self.app.stop, self.app.graph_dirty, self.app.fleet = threading.Event(), threading.Event(), None
        with patch('machine.apart.running', return_value=True):
            self.assertEqual(self.judged(self.app.graph_ready), 0)
        with patch('machine.apart.running', side_effect=[False, True]):  # one starts meanwhile
            self.assertEqual(self.judged(self.app.graph_ready), 0)
        self.app.graph_dirty.set()  # an edit: its build goes first
        self.assertEqual(self.judged(self.app.graph_ready), 0)
        self.app.graph_dirty.clear()
        self.assertEqual(self.judged(self.app.graph_ready), 2)  # the next minute


if __name__ == '__main__':
    unittest.main()
