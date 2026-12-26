"""A split and its Undo are in the Graph at once (machine/graph/show.py show_projects): what the pages show right after is what a
whole build makes of the same rows, and the build that follows leaves the same Graph, however splits, Undos, merges and new mail
follow each other. Made-up rows (tests/graph_equality.py)."""
import json
import os
import random
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tests'))
import graph_equality as g  # noqa: E402
from machine.graph import core as graph, fill, follow, publish, show  # noqa: E402
from machine.projects import split as project_split  # noqa: E402
from test_graph_lists import NOW  # noqa: E402
from test_graph_part import Part  # noqa: E402

SEEDS = [int(s) for s in os.environ.get('SPLIT_SEEDS', '1 2 3').split()]


class SplitNow(Part):
    def setUp(self):
        super().setUp()
        with self.store.connect() as db:
            for name in ('Mixed bag', 'Harbor'):
                db.execute("INSERT INTO projects(name,created_at,made_by) VALUES(?,?,'owner')", (name, NOW))
            ids = [r[0] for r in db.execute('SELECT id FROM events WHERE deleted=0 AND history=0 ORDER BY id')]
            for n, event_id in enumerate(random.Random(5).sample(ids, 60)):
                db.execute("INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(?,?,'review',?)", (event_id, 1 + (n % 4 == 0), NOW))
            person = db.execute("SELECT id FROM graph_nodes WHERE kind='person' ORDER BY strength DESC,id LIMIT 1").fetchone()[0]
            db.execute('INSERT INTO project_people(project_id,node_id,created_at) VALUES(1,?,?)', (person, NOW))
        self.build()

    def split(self, rnd, pid=1):
        """A split as the owner confirms it: two parts, some of it stays and some is taken off. Its id."""
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            _, found = project_split.items(db, f'project:{pid}')
            keys = sorted(found)
            rnd.shuffle(keys)
            a, b, c = sorted(rnd.sample(range(1, len(keys)), 3)) if len(keys) > 3 else (1, 2, len(keys))
            names = [f'Part {rnd.randrange(10 ** 9)}' for _ in range(2)]
            done = project_split.apply(db, f'project:{pid}', [{'name': n, 'items': k} for n, k in zip(names, (keys[:a], keys[a:b]))], keys[c:], NOW, None, g.CONFIG)
        return done['split_id'], [int(p['node_id'].split(':')[1]) for p in done['projects']]

    def undo(self, split_id):
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            project_split.undo(db, split_id, NOW, g.CONFIG)

    def people(self, db):
        return [r[0] for r in db.execute("SELECT id FROM graph_nodes WHERE kind='person' AND id LIKE 'email:%' ORDER BY id")]

    def unfollow(self):
        with self.store.connect() as db:
            db.commit()
            follow.unfollow(db)

    def everyone(self):
        want = self.from_messages()
        built = self.build()
        self.assertEqual((built['from_lists'], built['again']), (True, None))
        self.assertSame(want)

    def assertShown(self):
        """Each project and its messages are as a whole build makes them already, and who is on them, unless that build now finds
        two people to be one (a name alike on the same project): that is for the build."""
        have, want = g.outputs(self.store), self.from_messages()
        who = [{(r[0], tuple(json.loads(r[9])['identifiers'])) for r in map(json.loads, out['graph_nodes']) if r[1] == 'person'} for out in (have, want)]
        for table in ('graph_nodes', 'graph_events'):
            have[table], want[table] = ([row for row in rows if row.startswith('["project:')] for rows in (have[table], want[table]))
        tables = ('graph_nodes', 'graph_events', 'graph_links') if who[0] == who[1] else ('graph_nodes', 'graph_events')
        self.assertEqual(g.differences({t: have[t] for t in tables}, {t: want[t] for t in tables}), [])
        return len(tables) == 3

    def test_the_pages_show_what_a_whole_build_makes(self):
        rnd = random.Random(1)
        split_id, made = self.split(rnd)
        self.assertEqual(len(made), 2)
        self.assertTrue(self.assertShown(), 'the people on them too')
        with self.store.connect() as db:
            shown = {r['id']: r['signals'] for r in db.execute("SELECT id,signals FROM graph_nodes WHERE kind='project'")}
        self.assertTrue(all(shown[f'project:{pid}'] for pid in made), 'their messages are on them')
        self.assertIsNotNone(self.again())  # and the next build is not over everyone for it
        self.undo(split_id)
        self.assertShown()
        self.assertIsNotNone(self.again())

    def test_undo_before_any_build(self):
        before = g.outputs(self.store)
        split_id, _ = self.split(random.Random(2))
        self.undo(split_id)
        after = g.outputs(self.store)
        self.assertEqual([d for d in g.differences(after, before) if d[0] in ('graph_nodes', 'graph_links', 'graph_events')], [])

    def test_conversations_come_from_the_lists_and_from_messages_not_in_them_yet(self):
        with self.store.connect() as db:
            ids = [r[0] for r in db.execute('SELECT id FROM events WHERE deleted=0 AND history=0 ORDER BY id')]
            talks = lambda: sorted(sorted(members) for members in show._Shown(db, ids, NOW).threads)
            opened = lambda: sum('SELECT metadata' in sql for sql in said)
            said = []
            db.set_trace_callback(said.append)
            listed = talks()
            self.assertEqual(opened(), 0)
            self.assertGreater(max(map(len, listed)), 1)
            db.executemany('INSERT INTO graph_touched VALUES(?)', [(e,) for e in ids[::3]])  # changed since
            self.assertEqual(talks(), listed)
            self.assertEqual(opened(), len(ids[::3]))
            with mock.patch.object(fill, '_own_key', return_value=False):  # a backup restored under another key: none of it is used
                self.assertEqual(talks(), listed)

    def test_mail_that_came_in_after_the_last_build(self):
        """On the project already (a review put it there), it is on the new one at once; the rest of its thread with the next build."""
        came = lambda: self.rows.mail(self.rows.when(0, 5), 'Ann Late <ann@late.example>', g.OWNER, thread='late')
        rows = [came() for _ in range(3)]
        sources = json.dumps([r['source_id'] for r in rows])
        ids = lambda db: [r[0] for r in db.execute('SELECT id FROM events WHERE source_id IN (SELECT value FROM json_each(?)) ORDER BY id', (sources,))]
        label = lambda db, event_id: db.execute("INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(?,1,'review',?)", (event_id, NOW))
        g.put(self.store, {}, rows[:1])
        with self.store.connect() as db:
            label(db, ids(db)[0])
        self.again()
        g.put(self.store, {}, rows[1:])
        with self.store.connect() as db:
            first, second, third = ids(db)
            label(db, second)
            self.assertEqual([r[0] for r in db.execute('SELECT event_id FROM graph_message WHERE event_id IN (?,?,?)', (first, second, third))], [first])
            _, found = project_split.items(db, 'project:1')
            key = next(k for k, item in found.items() if first in item.get('events', ()))
            db.commit()
            db.execute('BEGIN IMMEDIATE')
            done = project_split.apply(db, 'project:1', [{'name': 'Late', 'items': [key]}], (), NOW, None, g.CONFIG)
            on = lambda: {r[0] for r in db.execute('SELECT event_id FROM graph_events WHERE node_id=?', (done['projects'][0]['node_id'],))}
            self.assertLessEqual({first, second}, on())
            db.commit()
        self.again()
        with self.store.connect() as db:
            self.assertEqual(on(), {first, second, third})

    def test_all_or_nothing(self):
        before = g.outputs(self.store)
        with mock.patch.object(publish, 'write', side_effect=[1, KeyboardInterrupt]), self.assertRaises(KeyboardInterrupt):  # stopped halfway
            self.split(random.Random(4))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM projects').fetchone()[0], 2)
        self.assertEqual(g.differences(g.outputs(self.store), before), [])

    def test_the_page_says_it_is_being_worked_in_until_a_build_has_it(self):
        later = NOW.replace('T09:', 'T10:')
        said = lambda: [project_split.settling(db, pid) for pid in (1, *made)]
        split_id, made = self.split(random.Random(3))
        with self.store.connect() as db:
            self.assertEqual(said(), [False] * 3)  # as old as the build
            db.execute('UPDATE project_splits SET created_at=?', (later,))
            self.assertEqual(said(), [True] * 3)
            db.execute('UPDATE graph_state SET built_at=?', (later.replace('T10:', 'T11:'),))
            self.assertEqual(said(), [False] * 3)

    def test_in_any_order(self):
        for seed in SEEDS:
            with self.subTest(seed=seed):
                self.setUp()  # a store of its own
                if seed % 3:  # else graph_lists on: every build over everyone
                    again = self.again
                else:
                    again = self.everyone
                    self.unfollow()
                rnd, splits, built = random.Random(seed), [], False
                for step in range(8):
                    what = rnd.choice(('split', 'split', 'undo', 'mail', 'merge', 'forget', 'label'))
                    if what == 'split':
                        with self.store.connect() as db:
                            open_ = [r[0] for r in db.execute('SELECT id FROM projects WHERE closed_at IS NULL ORDER BY id')]
                            pids = [p for p in open_ if len(project_split.items(db, f'project:{p}')[1]) > 3]
                        if pids:
                            splits.append(self.split(rnd, rnd.choice(pids))[0])
                            if built:
                                self.assertShown()
                    elif what == 'undo' and splits:
                        try:
                            self.undo(splits.pop(rnd.randrange(len(splits))))
                            if built:
                                self.assertShown()
                        except ValueError:
                            pass  # the project it came from was undone meanwhile
                    elif what == 'mail':
                        g.put(self.store, {}, [self.rows.row(self.rows.when(0, 5)) for _ in range(3)])
                    elif what == 'merge':
                        with self.store.connect() as db:
                            graph.merge(db, *rnd.sample(self.people(db), 2), rnd.random() < 0.7, NOW, source='owner')
                    elif what == 'forget':
                        with self.store.connect() as db:
                            graph.delete_person(db, rnd.choice(self.people(db)), g.CONFIG, NOW)
                        self.fill()
                    elif what == 'label':
                        with self.store.connect() as db:
                            db.execute("INSERT OR IGNORE INTO event_projects(event_id,project_id,source,created_at) SELECT event_id,2,'review',? FROM graph_events "
                                       "WHERE node_id LIKE 'email:%' ORDER BY event_id LIMIT 1 OFFSET ?", (NOW, rnd.randrange(200)))
                    built = rnd.random() < 0.6
                    if built:
                        again()
                again()


del Part  # its own tests run in test_graph_part.py


if __name__ == '__main__':
    unittest.main()
