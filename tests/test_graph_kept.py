"""A Graph build keeps what the next one need not compute again (machine/graph/kept.py): a signal's probable projects.
Whatever changes between builds (a signal added, a vector made again, a merge and its undo, an account's signals gone,
a labeled signal deleted), a build that reuses what was kept publishes the same Graph as one that keeps nothing, and
compares only the signals whose candidates changed."""
import datetime as dt
import json
import sys
import unittest
from unittest.mock import patch

import test_graph as tg
from machine.graph import core as graph
from machine.graph import kept, projects
from machine.store import graph_history

TABLES = {'graph_nodes': 'id,kind,name,strength,last_at,signals,gap_days,quiet,trend,info', 'graph_links': 'a,b,kind,strength,last_at',
          'graph_events': 'node_id,event_id,at,probable,direct', 'graph_unnamed': 'event_ids,people,size,last_at'}


class Kept(unittest.TestCase):
    setUp, add, build, ids, vectors = tg.Graph.setUp, tg.Graph.add, tg.Graph.build, tg.Graph.ids, tg.Graph.vectors

    def graph(self):
        with self.store.connect() as db:
            return {t: sorted(map(tuple, db.execute(f'SELECT {cols} FROM {t}'))) for t, cols in TABLES.items()}

    def probable(self):
        with self.store.connect() as db:
            return {r[0]: r[1] for r in db.execute("SELECT event_id,node_id FROM graph_events WHERE probable=1")}

    def same_as_full(self):
        """A build with what the last one kept, then one with nothing kept: the same Graph. Returns the first one's
        comparisons for probable projects (unnamed work compares on its own, every build)."""
        calls = []
        real = projects.cosine
        with patch.object(projects, 'cosine', lambda a, b: calls.append(sys._getframe(1).f_code.co_name) or real(a, b)):
            self.build()
        incremental = self.graph()
        with self.store.connect() as db:
            db.execute('DELETE FROM graph_probable')
        self.build()
        self.assertEqual(self.graph(), incremental)
        return calls.count('probable_projects')

    def test_a_build_with_what_was_kept_equals_one_without_and_compares_only_what_changed(self):
        mails = {'label': tg.mail(9, 'Ann <ann@client.com>', 'sam@acme.com', title='Pricing'),
                 'alike': tg.mail(8, 'Ann <ann@client.com>', 'sam@acme.com'),
                 'other': tg.mail(7, 'Ann <ann@client.com>', 'sam@acme.com'),
                 'bo_label': tg.mail(9, 'Bo Berg <bo@else.com>', 'sam@acme.com'),
                 'bo_home': tg.mail(6, 'Bo Berg <bo.b@home.example>', 'sam@acme.com'),
                 'side': {**tg.mail(5, 'Ann <ann@client.com>', 'sam@acme.com'), 'account_id': 'side'}}
        self.add(*mails.values())
        self.vectors([(mails['label']['source_id'], [1, 0.1, 0, 0]), (mails['alike']['source_id'], [1, 0.2, 0, 0]),
                      (mails['other']['source_id'], [0, 0, 1, 0]), (mails['bo_label']['source_id'], [0, 1, 0, 0]),
                      (mails['bo_home']['source_id'], [0, 1, 0.1, 0]), (mails['side']['source_id'], [1, 0.15, 0, 0])])
        ids = dict(zip(mails, self.ids([m['source_id'] for m in mails.values()])))
        with self.store.connect() as db:
            graph.label(db, [ids['label']], 'Acme deal', 'review', tg.NOW.isoformat())
            graph.label(db, [ids['bo_label']], 'Beta', 'review', tg.NOW.isoformat())
        self.assertEqual(self.same_as_full(), 3)  # each of Ann's three unlabeled signals against her labeled one
        self.assertEqual(self.probable(), {ids['alike']: 'project:1', ids['side']: 'project:1'})
        self.assertEqual(self.same_as_full(), 0)  # nothing changed: nothing compared again

        added = tg.mail(4, 'Ann <ann@client.com>', 'sam@acme.com')  # a signal comes in
        self.add(added)
        self.vectors([(added['source_id'], [1, 0.12, 0, 0])])
        self.assertEqual(self.same_as_full(), 1)
        self.assertIn(self.ids([added['source_id']])[0], self.probable())

        self.vectors([(mails['other']['source_id'], [1, 0.3, 0, 0])])  # its vector made again: it now reads alike
        self.assertEqual(self.same_as_full(), 1)
        self.assertIn(ids['other'], self.probable())

        with self.store.connect() as db:  # the owner merges Bo's two addresses: the home one shares a person with Beta
            db.execute("INSERT INTO graph_merges(a,b,same,created_at,source) VALUES(?,?,1,?,'owner')",
                       ('email:bo@else.com', 'email:bo.b@home.example', tg.NOW.isoformat()))
        self.assertEqual(self.same_as_full(), 1)
        self.assertEqual(self.probable()[ids['bo_home']], 'project:2')
        with self.store.connect() as db:  # and undoes it
            db.execute('UPDATE graph_merges SET same=0')
        self.same_as_full()
        self.assertNotIn(ids['bo_home'], self.probable())

        with self.store.connect() as db:  # a connection removed with its signals
            db.execute("DELETE FROM events WHERE account_id='side'")
        self.assertEqual(self.same_as_full(), 0)
        with self.store.connect() as db:
            self.assertNotIn(ids['side'], {r[0] for r in db.execute('SELECT event_id FROM graph_probable')})

        self.add({**mails['label'], 'deleted': True})  # the labeled signal deleted: nothing reads like the project any more
        self.assertEqual(self.same_as_full(), 0)
        self.assertEqual(self.probable(), {})
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM graph_probable').fetchone()[0], 0)

    def test_a_build_reads_only_the_vectors_it_compares_a_batch_at_a_time(self):
        """A vector is about 1 KB and every message has one: a build reads those of labeled signals, of signals that share
        a person with one, and of the last weeks' mail without a project. Never a chat with somebody else, old mail, a
        meeting, a label of a closed project or history; and a batch's size changes nothing."""
        meeting = {'account_id': 'work', 'source_id': 'meet1', 'kind': 'calendar.event', 'occurred_at': tg.at(60), 'title': 'Call', 'body': '', 'deleted': False,
                   'metadata': {'attendees': [{'email': 'sam@acme.com', 'self': True}, {'email': 'ann@client.com'}]}}
        mails = {'label': tg.mail(90, 'Ann <ann@client.com>', 'sam@acme.com'), 'alike': tg.mail(80, 'Ann <ann@client.com>', 'sam@acme.com'),
                 'history': tg.mail(70, 'Ann <ann@client.com>', 'sam@acme.com'), 'stranger': tg.mail(75, 'Zed <zed@else.com>', 'sam@acme.com'),
                 'closed': tg.mail(85, 'Bo Berg <bo@else.com>', 'sam@acme.com'), 'bo': tg.mail(84, 'Bo Berg <bo@else.com>', 'sam@acme.com'),
                 'chat': tg.chat(3, '00000000001', 'Kim Chat'), 'meeting': meeting,
                 **{f'new{n}': tg.mail(9 - n, 'Lee Park <lee@new.com>', 'Sam Stone <sam@acme.com>', thread=f'n{n}') for n in range(3)},
                 'mine': tg.mail(5, 'Sam Stone <sam@acme.com>', 'Lee Park <lee@new.com>', ('SENT',), thread='n0')}
        self.add(*mails.values())
        self.vectors([(m['source_id'], [1, 0.02 * n, 0, 0]) for n, m in enumerate(mails.values())])
        ids = dict(zip(mails, self.ids([m['source_id'] for m in mails.values()])))
        with self.store.connect() as db:
            graph.label(db, [ids['label']], 'Acme deal', 'review', tg.NOW.isoformat())
            graph.label(db, [ids['closed']], 'Beta', 'review', tg.NOW.isoformat())
            db.execute("UPDATE projects SET closed_at=? WHERE name='Beta'", (tg.NOW.isoformat(),))
            db.execute('UPDATE events SET history=1 WHERE id=?', (ids['history'],))
            db.execute('DELETE FROM event_vectors WHERE event_id=?', (ids['new0'],))  # its thread goes on without it
            graph_history.advance(db, tg.at(300), tg.NOW.isoformat())
        graphs, name_of = [], {i: name for name, i in ids.items()}
        for size in (500, 1):
            read, most, real = set(), [], projects.load_vectors

            def loaded(db, wanted, settings):
                found = real(db, wanted, settings)
                read.update(name_of[i] for i in found)
                most.append(len(found))
                return found
            with patch.object(projects, 'load_vectors', loaded), patch.object(projects, 'BATCH', size), self.store.connect() as db:
                db.isolation_level = None
                self.assertEqual(graph.build(db, {**tg.CONFIG, 'embeddings': {'url': 'http://embed.invalid', 'model': 'test', 'dims': 4}}, tg.NOW.isoformat(), history=True)['history'], 1)
            self.assertEqual(read, {'label', 'alike', 'new1', 'new2', 'mine'})
            graphs.append(self.graph())
        self.assertEqual(max(most), 1)
        self.assertEqual(graphs[0], graphs[1])
        self.assertEqual(self.probable(), {ids['alike']: 'project:1'})
        self.assertEqual([r[0] for r in graphs[0]['graph_unnamed']], [json.dumps(sorted(ids[k] for k in ('new1', 'new2', 'mine')))])

    def test_once_a_week_what_was_kept_is_computed_again(self):
        tz = graph.owner_tz({'timezone': 'Europe/Brussels'})
        sunday = dt.datetime(2026, 12, 6, 3, 0, tzinfo=dt.timezone.utc)  # 04:00 in Brussels
        self.assertEqual(kept.fresh_since(sunday, tz), int(sunday.timestamp()))
        self.assertEqual(kept.fresh_since(sunday - dt.timedelta(minutes=1), tz), int((sunday - dt.timedelta(days=7)).timestamp()))
        self.assertEqual(kept.fresh_since(sunday + dt.timedelta(days=6), tz), int(sunday.timestamp()))
        label, alike = tg.mail(9, 'Ann <ann@client.com>', 'sam@acme.com'), tg.mail(8, 'Ann <ann@client.com>', 'sam@acme.com')
        self.add(label, alike)
        self.vectors([(label['source_id'], [1, 0.1, 0, 0]), (alike['source_id'], [1, 0.2, 0, 0])])
        with self.store.connect() as db:
            graph.label(db, self.ids([label['source_id']]), 'Acme deal', 'review', tg.NOW.isoformat())
        self.assertEqual(self.same_as_full(), 1)
        self.assertEqual(self.same_as_full(), 0)
        with self.store.connect() as db:  # kept before the last weekly refresh
            db.execute('UPDATE graph_probable SET at=?', (kept.fresh_since(tg.NOW, graph.owner_tz(tg.CONFIG)) - 1,))
        self.assertEqual(self.same_as_full(), 1)


if __name__ == '__main__':
    unittest.main()
