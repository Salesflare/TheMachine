"""The people graph's rebuild holds no write lock while it computes (graph.build): syncs, the review, delivery and the
dashboard write on meanwhile. Only a short prepare and the publish take the lock. An edit to the graph committed
while it computed is never overwritten by the older graph: it is computed again, and after BUILD_TRIES the last try
holds the lock throughout, as every build did before."""
import os
import sqlite3
import unittest
from unittest.mock import patch

from machine.people import crm
from machine.graph import publish as graph_publish
import test_graph as tg
from test_graph import NOW, graph, mail

KIM = 'email:kim@initech.example'


class Lock(unittest.TestCase):
    setUp_graph, add, build, node = tg.Graph.setUp, tg.Graph.add, tg.Graph.build, tg.Graph.node  # test_graph's helpers

    def setUp(self):
        self.setUp_graph()
        self.add(mail(3, 'Kim Lee <kim@initech.example>', 'sam@acme.com'), mail(2, 'Sam <sam@acme.com>', 'kim@initech.example', ('SENT',)))
        with self.store.connect() as db:
            db.execute('CREATE TABLE IF NOT EXISTS probe(at TEXT)')  # what a sync or the review writes meanwhile
        self.path = self.store.path

    def during(self, act):
        """Runs act(other connection) while the build computes (crm.decorate is called near its end)."""
        real = crm.decorate
        calls = []

        def decorate(db, nodes, links):
            calls.append(db.in_transaction)
            other = sqlite3.connect(self.path, timeout=0.3)  # a writer that gives up quickly
            try:
                act(other, len(calls))
                other.commit()
            finally:
                other.close()
            return real(db, nodes, links)
        return patch.object(crm, 'decorate', decorate), calls

    def test_a_write_during_the_rebuild_goes_through_at_once(self):
        written = []

        def write(other, n):
            other.execute('INSERT INTO probe(at) VALUES(?)', (NOW.isoformat(),))
            written.append(n)
        hook, calls = self.during(write)
        with hook:
            self.build()
        self.assertEqual(written, [1])  # not "database is locked": the rebuild held no write lock while it computed
        self.assertEqual(self.node(KIM)['name'], 'Kim Lee')

        # as every build did before: one write transaction throughout, so the same write waits and gives up
        def blocked(other, n):
            with self.assertRaisesRegex(sqlite3.OperationalError, 'locked'):
                other.execute('INSERT INTO probe(at) VALUES(?)', (NOW.isoformat(),))
        hook, calls = self.during(blocked)
        with hook, self.store.connect() as db:
            db.isolation_level = None
            graph._build(db, {**tg.CONFIG, 'embeddings': {'url': 'http://embed.invalid', 'model': 'test', 'dims': 4}}, NOW.isoformat(), locked=True)
        self.assertEqual(len(calls), 1)

    def test_an_edit_meanwhile_is_never_overwritten_by_the_older_graph(self):
        self.build()

        def rename(other, n):
            if n == 1:  # the owner renames Kim while the rebuild computes
                other.execute("INSERT OR REPLACE INTO graph_names(node_id,name,created_at) VALUES(?,?,?)", (KIM, 'Kimberly Lee', NOW.isoformat()))
                other.execute('UPDATE graph_nodes SET name=? WHERE id=?', ('Kimberly Lee', KIM))
        hook, calls = self.during(rename)
        with hook:
            self.build()
        self.assertEqual(len(calls), 2)  # computed again from a snapshot with the edit
        self.assertEqual(self.node(KIM)['name'], 'Kimberly Lee')

    def test_edits_every_time_end_in_one_build_under_the_lock(self):
        tries = []

        def edit(other, n):
            tries.append(n)
            try:
                other.execute("INSERT OR REPLACE INTO graph_names(node_id,name,created_at) VALUES(?,?,?)", (KIM, f'Kim {n}', NOW.isoformat()))
            except sqlite3.OperationalError:
                pass  # the last try holds the lock: this edit waits for it
        hook, calls = self.during(edit)
        with hook:
            found = self.build()
        self.assertEqual(len(calls), graph.BUILD_TRIES + 1)
        self.assertEqual(found['people'], 1)
        self.assertEqual(self.node(KIM)['name'], f'Kim {graph.BUILD_TRIES}')  # the last edit that got in

    def test_the_worker_tries_again_later_instead_of_holding_the_lock(self):
        def edit(other, n):
            other.execute("INSERT OR REPLACE INTO graph_names(node_id,name,created_at) VALUES(?,?,?)", (KIM, f'Kim {n}', NOW.isoformat()))
        hook, calls = self.during(edit)
        with hook, self.store.connect() as db:
            db.isolation_level = None
            with self.assertRaises(graph.Outdated):  # lock_last=False: the graph worker builds again in a few seconds
                graph.build(db, {**tg.CONFIG, 'embeddings': {'url': 'http://embed.invalid', 'model': 'test', 'dims': 4}}, NOW.isoformat(), lock_last=False)
        self.assertEqual(len(calls), graph.BUILD_TRIES)  # never a try under the lock throughout
        self.assertEqual(len([c for c in calls if c]), len(calls))  # each computed from a read snapshot

    def test_a_pass_may_write_its_own_temp_tables_but_never_the_store(self):
        real = crm.decorate
        refused = []

        def decorate(db, nodes, links):
            db.execute('CREATE TEMP TABLE IF NOT EXISTS scratch(n INTEGER)')
            db.execute('INSERT INTO temp.scratch(n) VALUES(1)')
            db.execute('DROP TABLE temp.scratch')
            try:
                db.execute('INSERT INTO probe(at) VALUES(?)', (NOW.isoformat(),))
            except sqlite3.DatabaseError as error:
                refused.append(str(error))
                raise
            return real(db, nodes, links)
        with patch.object(crm, 'decorate', decorate), self.store.connect() as db:
            db.isolation_level = None
            graph.build(db, {**tg.CONFIG, 'embeddings': {'url': 'http://embed.invalid', 'model': 'test', 'dims': 4}}, NOW.isoformat())
            self.assertEqual(refused[:1], ['not authorized'])  # the unlocked try: refused, so it tried again
            self.assertEqual(len(refused), graph.BUILD_TRIES)  # the last try holds the lock throughout and may write
            db.execute('INSERT INTO probe(at) VALUES(?)', (NOW.isoformat(),))  # the connection writes again after the build
        self.assertEqual(self.node(KIM)['name'], 'Kim Lee')
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM probe').fetchone()[0], 2)

    def test_work_removed_while_it_computes_is_never_published_back(self):
        from machine import work_removal

        def purge(other, n):
            if n == 1:  # the first build ever: no person yet for the removal to take out of the graph
                with patch.object(graph, 'build'):  # the removal's own rebuild: this test is about the build already running
                    work_removal.purge({'database': str(self.path)}, ['work'], store=self.store)
        hook, calls = self.during(purge)
        with hook:
            self.build()
        self.assertEqual(len(calls), 2)  # computed again from a snapshot without the account
        self.assertIsNone(self.node(KIM))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM graph_history_events').fetchone()[0], 0)

    def test_work_removed_from_an_account_with_no_messages_sends_a_running_build_back(self):
        """Its to-dos and their decisions (a project's) go with no message deleted: the purge moves the fence itself."""
        from machine import work_removal
        self.build()

        def purge(other, n):
            if n == 1:
                with patch.object(graph, 'build'):
                    work_removal.purge({'database': str(self.path)}, ['calendar-only'], store=self.store)
        hook, calls = self.during(purge)
        with hook:
            self.build()
        self.assertEqual(len(calls), 2)  # computed again from after the removal

    def test_work_removed_right_after_the_signals_are_read_is_never_published_back(self):
        from machine import work_removal
        real, reads = graph._signals, []

        def signals(db, horizon, *rest):
            found = real(db, horizon, *rest)
            reads.append(len(found))
            if len(reads) == 1:  # before the build's snapshot opens: it must read them again
                with patch.object(graph, 'build'):
                    work_removal.purge({'database': str(self.path)}, ['work'], store=self.store)
            return found
        with patch.object(graph, '_signals', signals):
            self.build()
        self.assertEqual(len(reads), 2)
        self.assertEqual(reads[1], 0)
        self.assertIsNone(self.node(KIM))

    def test_the_setup_writes_nothing_from_signals_read_before_a_removal(self):
        from machine import own_addresses
        from machine.graph import setup as graph_setup
        from machine.store import core
        self.build()
        real, reads, refreshed = graph._signals, [], []
        real_refresh = own_addresses.refresh

        def signals(db, horizon, *rest):
            found = real(db, horizon, *rest)
            reads.append(1)
            if len(reads) == 1:  # a message excluded right after the build read it
                with self.store.connect() as other:
                    source = other.execute("SELECT source_id FROM events WHERE kind='gmail.message' ORDER BY id LIMIT 1").fetchone()[0]
                    core.exclude_sources(other, 'work', [source])
                    other.commit()
            return found

        def refresh(*args):
            refreshed.append(len(reads))
            return real_refresh(*args)
        with patch.object(graph, '_signals', signals), patch.object(own_addresses, 'refresh', refresh), \
                patch.object(graph_setup, 'unusable_profiles', lambda db: True):  # a setup that writes
            self.build()
        self.assertEqual(refreshed, [2])  # never from the first read: the build read the signals again first

    def test_a_try_turned_back_at_its_publish_leaves_no_temp_table_for_the_next(self):
        self.build()
        real = crm.decorate
        made = []

        def decorate(db, nodes, links):
            db.execute('CREATE TEMP TABLE fold_a(id INTEGER PRIMARY KEY AUTOINCREMENT)')  # SQLite's temp.sqlite_sequence too
            db.execute('CREATE TEMP TABLE fold_probe(n INTEGER REFERENCES fold_a(id))')  # no IF NOT EXISTS: a leftover would stop the next try
            db.execute('INSERT INTO temp.fold_a DEFAULT VALUES')
            db.execute('INSERT INTO temp.fold_probe(n) SELECT id FROM temp.fold_a')
            db.execute('CREATE TEMP VIEW fold_seen AS SELECT n FROM temp.fold_probe')
            db.execute('CREATE TEMP TABLE fold_child(n INTEGER REFERENCES fold_late(id))')  # made before its parent
            db.execute('CREATE TEMP TABLE fold_late(id INTEGER PRIMARY KEY)')
            db.execute('INSERT INTO temp.fold_late(id) VALUES(1)')
            db.execute('INSERT INTO temp.fold_child(n) VALUES(1)')
            made.append(1)
            if len(made) == 1:  # the owner renames Kim meanwhile: this try's publish is turned back
                with sqlite3.connect(self.path) as other:
                    other.execute('UPDATE graph_nodes SET name=? WHERE id=?', ('Kimberly Lee', KIM))
            return real(db, nodes, links)
        with patch.object(crm, 'decorate', decorate), self.store.connect() as db:
            db.isolation_level = None
            self.assertEqual(db.execute('PRAGMA foreign_keys').fetchone()[0], 1)  # a parent dropped before its child fails
            graph.build(db, tg.CONFIG, NOW.isoformat())
            self.assertEqual(len(made), 2)
            self.assertEqual(db.execute("SELECT name FROM temp.sqlite_master WHERE name LIKE 'fold%'").fetchall(), [])
            self.assertEqual(db.execute('PRAGMA foreign_keys').fetchone()[0], 1)  # on again after

    def config_file(self, config):
        import json
        import tempfile
        folder = tempfile.mkdtemp()
        self.addCleanup(__import__('shutil').rmtree, folder)
        path = os.path.join(folder, 'config.json')
        self.save_config(path, config)
        return path

    def save_config(self, path, config):
        import json
        with open(path, 'w') as handle:
            json.dump(config, handle)

    def test_each_try_builds_from_the_owner_config_json_has_and_publishes_only_while_it_still_does(self):
        from machine.graph import setup as graph_setup
        self.build()
        removed = {**tg.CONFIG, 'accounts': [a for a in tg.CONFIG['accounts'] if a.get('id') != 'work']}
        path = self.config_file(tg.CONFIG)
        seen, real = [], graph_setup.prepare

        def prepare(db, config, *args):
            seen.append([a.get('id') for a in config['accounts']])
            return real(db, config, *args)

        for locked in (False, True):
            with self.subTest(locked=locked):
                self.save_config(path, tg.CONFIG)
                seen.clear()

                def remove(other, n):
                    if n == 1:  # any writer, another process too, takes the sign-in out while the first try computes
                        self.save_config(path, removed)
                hook, calls = self.during(remove)
                with hook, patch.object(graph_setup, 'prepare', prepare), self.store.connect() as db:
                    db.isolation_level = None
                    if locked:  # the one try, under the lock throughout: rolled back, nothing published
                        with self.assertRaises(graph.Outdated):
                            graph.build(db, tg.CONFIG, NOW.isoformat(), saved=path, tries=0)
                        built = graph.build(db, tg.CONFIG, NOW.isoformat(), saved=path, tries=0)
                    else:
                        built = graph.build(db, tg.CONFIG, NOW.isoformat(), saved=path)
                self.assertIn('work', seen[0])
                self.assertNotIn('work', seen[-1])  # the next try: the owner config.json has, never the running copy's
                self.assertEqual(len(calls), 2)
                self.assertEqual(built['identity'], graph_setup.owner_config(tg.CONFIG, path)[1])

    def test_a_contact_from_an_alias_removed_after_the_signals_were_read_is_never_folded_into_about_you(self):
        """Folding a person into About you is a publish of what the try's owner was: an alias taken out of config.json
        right after the signals were read leaves the try Outdated, and the contact stays (after a clean build too)."""
        path, real = self.config_file(tg.CONFIG), graph._signals
        for locked in (True, False):
            with self.subTest(locked=locked):
                alias = f'alias{int(locked)}@acme.com'
                with_alias = {**tg.CONFIG, 'owner_emails': [alias]}
                self.save_config(path, with_alias)
                with self.store.connect() as db:  # the alias is known as the owner's first: only the fold is left to do
                    db.isolation_level = None
                    graph.build(db, with_alias, NOW.isoformat(), saved=path)
                with self.store.connect() as db:
                    db.execute("INSERT INTO manual_nodes(identifier,kind,name,created_at) VALUES(?,'person','Ann Alias',?)",
                               ('email:' + alias, NOW.isoformat()))  # made before New person checked for the owner's own
                read = []

                def signals(db, horizon, *rest):
                    got = real(db, horizon, *rest)
                    if not read:  # the alias goes right after the first try read the signals
                        self.save_config(path, tg.CONFIG)
                    read.append(1)
                    return got
                with patch.object(graph, '_signals', signals), self.store.connect() as db:
                    db.isolation_level = None
                    if locked:
                        with self.assertRaises(graph.Outdated):
                            graph.build(db, with_alias, NOW.isoformat(), saved=path, tries=0)
                    else:  # the retry builds from the owner without the alias
                        graph.build(db, with_alias, NOW.isoformat(), saved=path)
                with self.store.connect() as db:
                    db.isolation_level = None
                    graph.build(db, with_alias, NOW.isoformat(), saved=path)  # a clean build
                    self.assertEqual([r[0] for r in db.execute('SELECT name FROM manual_nodes WHERE identifier=?', ('email:' + alias,))], ['Ann Alias'])
                    self.assertEqual(db.execute("SELECT COUNT(*) FROM self_record_backups").fetchone()[0], 0)

    def test_a_contact_merged_with_an_address_that_becomes_the_owners_stays_and_the_next_build_runs(self):
        """A person made from an address the owner merged with Kim: once that address is the owner's, the build folds it
        into About you at its publish and computes as if it already had, so Kim stays; the fold counts as a change."""
        from machine.graph import setup as graph_setup
        mine = {**tg.CONFIG, 'owner_emails': ['alias@acme.com']}
        path = self.config_file(tg.CONFIG)
        with self.store.connect() as db:
            db.execute("INSERT INTO manual_nodes(identifier,kind,name,created_at) VALUES('email:alias@acme.com','person','Kim',?)", (NOW.isoformat(),))
            db.execute("INSERT INTO graph_merges(a,b,same,created_at,source) VALUES('email:alias@acme.com',?,1,?,'owner')", (KIM, NOW.isoformat()))
        self.build()
        self.save_config(path, mine)  # the address becomes the owner's
        with self.store.connect() as db:
            db.isolation_level = None
            built = graph.build(db, mine, NOW.isoformat(), saved=path)
            self.assertEqual(db.execute('SELECT COUNT(*) FROM self_record_backups').fetchone()[0], 1)
            self.assertFalse(graph_setup.unchanged(db, built['mark']))  # folding in changed what the next build reads
        self.assertIsNotNone(self.node(KIM))  # published by the build that folded, not only the next one
        with self.store.connect() as db:
            db.isolation_level = None
            again = graph.build(db, mine, NOW.isoformat(), saved=path)
            self.assertTrue(graph_setup.unchanged(db, again['mark']))

    def test_a_callers_own_authorizer_stays_on_a_locked_build(self):
        asked = []

        def mine(*args):
            asked.append(args[0])
            return sqlite3.SQLITE_OK
        with self.store.connect() as db:
            db.isolation_level = None
            db.set_authorizer(mine)
            graph.build(db, tg.CONFIG, NOW.isoformat(), tries=0)
            asked.clear()
            db.execute('SELECT 1 FROM graph_nodes LIMIT 1').fetchall()
            self.assertTrue(asked)

    def test_the_owners_word_on_an_address_a_domain_or_a_linked_number_meanwhile_fences_the_build(self):
        from machine import own_addresses
        for write in ("INSERT OR REPLACE INTO own_address_choices(address,choice,at) VALUES('kim@initech.example','remove','x')",
                      "INSERT OR REPLACE INTO own_domains(domain,at) VALUES('initech.example','x')",
                      lambda other: graph.keep_linked_number(other, '15550100:12@s.whatsapp.net', 'x')):  # a WhatsApp sync
            with self.subTest(write=write.split()[4] if isinstance(write, str) else 'owner_numbers'):
                self.build()
                with self.store.connect() as db:
                    own_addresses.ensure(db)
                real, reads = graph._signals, []

                def signals(db, horizon, *rest):
                    found = real(db, horizon, *rest)
                    reads.append(1)
                    if len(reads) == 1:  # Not mine, or a company domain, in Settings right after the build read the signals
                        with sqlite3.connect(self.path) as other:
                            other.execute(write) if isinstance(write, str) else write(other)
                    return found
                with patch.object(graph, '_signals', signals):
                    self.build()
                self.assertEqual(len(reads), 2)

    def test_an_excluded_source_or_a_deletion_at_the_source_fences_a_running_build_and_new_mail_does_not(self):
        from machine.store import core
        old = mail(5, 'Bo Park <bo@initech.example>', 'sam@acme.com')
        self.add(old)
        self.build()

        def edits():
            with self.store.connect() as db:
                return db.execute('SELECT n FROM graph_edits WHERE id=1').fetchone()[0]
        start = edits()
        self.add(mail(1, 'Ann Bell <ann@client.example>', 'sam@acme.com'))  # new mail: the next build runs, no fence
        self.assertEqual(edits(), start)
        self.add({**old, 'deleted': True})  # deleted at its source
        self.assertEqual(edits(), start + 1)
        with self.store.connect() as db:
            source = db.execute("SELECT source_id FROM events WHERE kind='gmail.message' AND deleted=0 ORDER BY id LIMIT 1").fetchone()[0]
            core.exclude_sources(db, 'work', [source])
            db.commit()
        self.assertEqual(edits(), start + 2)
        with self.store.connect() as db:  # any path, a new one too: SQL straight on the table moves it all the same
            first, second = [r[0] for r in db.execute("SELECT id FROM events WHERE kind='gmail.message' AND deleted=0 ORDER BY id LIMIT 2")]
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (first,))
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (first,))  # already gone: no second move
            db.execute('DELETE FROM events WHERE id=?', (first,))
            db.execute('DELETE FROM events WHERE id=?', (second,))
            db.commit()
        self.assertEqual(edits(), start + 4)
        self.add({**mail(1, 'Ann Bell <ann@client.example>', 'sam@acme.com'), 'kind': 'browser.visit', 'source_id': 'visit-1'})
        with self.store.connect() as db:  # the owner's browsing, which no build reads, never does
            self.assertEqual(db.execute("DELETE FROM events WHERE kind='browser.visit'").rowcount, 1)
            db.commit()
        self.assertEqual(edits(), start + 4)

    def test_a_build_writes_only_what_changed(self):
        self.build()
        with self.store.connect() as db:
            db.isolation_level = None
            before = {t: sorted(map(tuple, db.execute(f'SELECT * FROM {t}'))) for t in graph_publish.TABLES}
            edits = graph._edits(db)
            self.build()
            self.assertEqual(graph._edits(db), edits + 1)  # the publish's own generation only: no row written again
            self.assertEqual({t: sorted(map(tuple, db.execute(f'SELECT * FROM {t}'))) for t in graph_publish.TABLES}, before)
            db.execute("INSERT OR REPLACE INTO graph_names(node_id,name,created_at) VALUES(?,?,?)", (KIM, 'Kimberly Lee', NOW.isoformat()))
            edits = graph._edits(db)
            self.build()
            self.assertEqual(self.node(KIM)['name'], 'Kimberly Lee')
            self.assertLessEqual(graph._edits(db) - edits, 4)  # the publish and her row, not every row again

    def tables(self):
        with self.store.connect() as db:
            return {t: sorted(map(tuple, db.execute(f'SELECT * FROM {t}'))) for t in graph_publish.COMPARED}

    def test_the_rows_are_compared_before_the_lock(self):
        """Under the lock nothing of the big tables is read and compared again: only what differs is written."""
        self.build()
        self.add(mail(1, 'Ann Bell <ann@client.example>', 'sam@acme.com'))
        with patch.object(graph_publish, 'replace', side_effect=AssertionError('compared under the lock')):
            self.build()
        self.assertTrue(self.node('email:ann@client.example'))
        made = self.tables()
        with self.store.connect() as db:  # as a build that compares under the lock makes them
            db.isolation_level = None
            graph._build(db, {**tg.CONFIG, 'embeddings': {'url': 'http://embed.invalid', 'model': 'test', 'dims': 4}}, NOW.isoformat(), locked=True)
        self.assertEqual(self.tables(), made)

    def test_a_table_changed_after_the_comparison_is_compared_again(self):
        """A write between the comparison and the lock that no edit counts (GRAPH_WATCHED): the build still leaves exactly
        its own rows, none missing and none too many."""
        from machine.store import graph_history
        self.build()
        whole = self.tables()
        real = graph_history.compare
        for table, sql in (('graph_links', "INSERT INTO graph_links(a,b,kind,strength) VALUES('email:x@y.example','org:y.example','member',1)"),
                           ('graph_links', 'DELETE FROM graph_links'), ('graph_events', 'DELETE FROM graph_events'),
                           ('graph_events', "INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES('email:x@y.example',1,'2026-01-01',0,1)"),
                           ('graph_unnamed', "INSERT INTO graph_unnamed(key,event_ids,people,titles,size,last_at) VALUES(999,'[]','[]','[]',1,'2026-01-01')"),
                           ('graph_history_events', "INSERT INTO graph_history_events(node_id,event_id,at,direct) VALUES('email:x@y.example',1,'2026-01-01',1)")):
            def compare(db, *some):
                real(db, *some)
                other = sqlite3.connect(self.path, timeout=0.3)
                try:
                    other.execute(sql)
                    other.commit()
                finally:
                    other.close()
            with self.subTest(sql), patch.object(graph_history, 'compare', compare):
                self.build()
                self.assertEqual(self.tables()[table], whole[table])

    def test_a_signal_on_a_node_twice_keeps_the_confirmed_label(self):
        """graph_events is diffed in SQL through a temporary table: rows on one node and signal merge (the first time,
        a confirmed label over a probable one, direct when any is), the same rows again write nothing, and a row no
        longer there goes."""
        rows = [('project:1', 7, '2026-01-02', 1, 0), ('project:1', 7, '2026-01-03', 0, 0), ('project:1', 7, '2026-01-04', 1, 1),
                ('project:1', 8, '2026-01-05', True, False)]
        self.build()
        with self.store.connect() as db:
            db.execute('DELETE FROM graph_events')
            self.assertEqual(graph_publish.replace(db, 'graph_events', rows), 2)
            self.assertEqual(sorted(map(tuple, db.execute('SELECT * FROM graph_events'))),
                             [('project:1', 7, '2026-01-02', 0, 1), ('project:1', 8, '2026-01-05', 1, 0)])
            self.assertEqual(graph_publish.replace(db, 'graph_events', rows), 0)
            self.assertEqual(graph_publish.replace(db, 'graph_events', rows[:3]), 1)
            self.assertEqual(sorted(map(tuple, db.execute('SELECT * FROM graph_events'))), [('project:1', 7, '2026-01-02', 0, 1)])
            self.assertIsNone(db.execute("SELECT 1 FROM sqlite_temp_master WHERE name='staged_graph_events'").fetchone())

    def test_history_links_keep_the_first_row_for_a_node_and_write_only_what_changed(self):
        from machine.store import graph_history
        self.build()
        with self.store.connect() as db:
            graph_history.ensure(db)
            rows = [('email:a@x.example', 1, '2025-01-01', 1), ('email:a@x.example', 1, '2025-02-01', 0), ('email:b@x.example', 2, '2025-03-01', 0)]
            graph_history.publish(db, rows)
            self.assertEqual(sorted(map(tuple, db.execute('SELECT * FROM graph_history_events'))),
                             [('email:a@x.example', 1, '2025-01-01', 1), ('email:b@x.example', 2, '2025-03-01', 0)])
            kept = sorted(map(tuple, db.execute('SELECT rowid,* FROM graph_history_events')))
            graph_history.publish(db, rows)
            self.assertEqual(sorted(map(tuple, db.execute('SELECT rowid,* FROM graph_history_events'))), kept)  # the same rows: none written again
            graph_history.publish(db, rows[2:])
            self.assertEqual(sorted(map(tuple, db.execute('SELECT * FROM graph_history_events'))), [('email:b@x.example', 2, '2025-03-01', 0)])

    def test_an_older_build_never_publishes_over_a_newer_one(self):
        self.build()
        with self.store.connect() as db:
            event, at = db.execute("SELECT event_id,at FROM graph_events WHERE node_id=? ORDER BY at LIMIT 1", (KIM,)).fetchone()
        moved = graph.parse_time(at).replace(minute=(graph.parse_time(at).minute + 7) % 60).isoformat()

        def newer(other, n):
            if n == 1:  # a sync moves a message's time (no edit: no fence), then a whole build publishes it meanwhile
                with self.store.connect() as db:
                    db.execute('UPDATE events SET occurred_at=? WHERE id=?', (moved, event))
                    db.commit()
                self.build()
        hook, calls = self.during(newer)
        with hook:
            self.build()
        self.assertEqual(len(calls), 3)  # the first, the newer one, then the first again from a snapshot after it
        with self.store.connect() as db:  # the older graph never put the old time back
            self.assertEqual(db.execute('SELECT at FROM graph_events WHERE node_id=? AND event_id=?', (KIM, event)).fetchone()[0], moved)

    def test_only_edits_to_the_graph_are_counted(self):
        with self.store.connect() as db:  # the triggers exist once a build ran: a sync's or the review's write is no edit
            db.isolation_level = None
            self.build()
            before = graph._edits(db)
            db.execute('INSERT INTO probe(at) VALUES(?)', (NOW.isoformat(),))
            self.assertEqual(graph._edits(db), before)
            db.execute('UPDATE graph_nodes SET strength=strength WHERE id=?', (KIM,))
            self.assertEqual(graph._edits(db), before + 1)


if __name__ == '__main__':
    unittest.main()
