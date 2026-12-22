"""A Graph build keeps what the next one need not compute again (machine/graph/kept.py): a signal's probable projects.
Whatever changes between builds (a signal added, a vector made again, a merge and its undo, an account's signals gone,
a labeled signal deleted), a build that reuses what was kept publishes the same Graph as one that keeps nothing, and
compares only the signals whose candidates changed."""
import datetime as dt
import sys
import unittest
from unittest.mock import patch

import test_graph as tg
from machine.graph import core as graph
from machine.graph import kept, projects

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
