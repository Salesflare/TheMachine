"""Deletion reaches every store ("Deleting someone" in the intelligence doc): a store added to keep history is filled
through its real writers, then Delete permanently and Work Fleet removal run, and nothing about the person or the
company's messages is left in it. A new store that keeps what people said or were gets a case here (STORES).
A temporary store with made-up data, no model call, no send."""
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

import crm_fields
import graph
import machine.main as machine_main
import person_summary
import test_graph as tg
import timeutil
import work_removal
from machine.export import inventory
from test_work_removal import ACCOUNTS, event

# The stores each case below fills and checks
STORES = ('changes',)


def dump(path, table):
    with sqlite3.connect(path) as db:
        return json.dumps([list(map(str, r)) for r in db.execute(f'SELECT * FROM "{table}"')])


class DeletePermanently(unittest.TestCase):
    add, build, node, ids = tg.Graph.add, tg.Graph.build, tg.Graph.node, tg.Graph.ids

    def setUp(self):
        tg.Graph.setUp(self)
        self.app.config = tg.CONFIG

    def test_their_kept_changes_go(self):
        self.add(tg.mail(3, 'Lee Parker <lee@globex.com>', 'sam@acme.com', title='Quote, from our Head of Sales'),
                 tg.mail(2, 'Sam <sam@acme.com>', 'Lee Parker <lee@globex.com>', ('SENT',), title='Re: quote'),
                 tg.mail(1, 'Ann Doe <ann@hooli.example>', 'sam@acme.com', title='Planning'),
                 tg.mail(1, 'Sam <sam@acme.com>', 'Ann Doe <ann@hooli.example>', ('SENT',), title='Hi Ann'))
        self.build()
        lee, ann = 'email:lee@globex.com', 'email:ann@hooli.example'
        now = tg.NOW.isoformat()
        with self.store.connect() as db:
            graph.set_role(db, lee, 'Sales lead', 'review', now)
            graph.set_role(db, lee, 'Head of Sales', 'owner', now)
            graph.rename(db, lee, 'Lee P.', now)
            graph.rename(db, lee, 'Lee Parker-Jones', now)
            graph.relate(db, ann, lee, 'colleague of', 'owner', now)
            graph.relate(db, ann, lee, 'manager of', 'owner', now)  # Ann's change, naming Lee as the other one
            graph.person_edit(db, ann, {'location': 'Ghent'}, now)
            graph.person_edit(db, ann, {'location': 'Antwerp'}, now)  # Ann's own: stays
            before = {t: db.execute(f'SELECT count(*) FROM "{t}"').fetchone()[0] for t in STORES}
        self.assertEqual(before, {'changes': 4})
        self.app.delete_person(lee, workspace=Path(self.temp.name) / 'workspace')
        text = dump(self.store.path, 'changes')
        for needle in ('lee@globex.com', 'Sales lead', 'Head of Sales', 'Lee P.', 'colleague of'):
            self.assertNotIn(needle, text)
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute('SELECT tbl FROM changes')], ['person_edits'])

    def test_what_their_field_summary_notes_and_promises_said_goes(self):
        self.add(tg.mail(3, 'Lee Parker <lee@globex.com>', 'sam@acme.com', title='Quote'),
                 tg.mail(1, 'Ann Doe <ann@hooli.example>', 'sam@acme.com', title='Planning'))
        self.build()
        lee, now = 'email:lee@globex.com', tg.NOW.isoformat()
        with self.store.connect() as db:
            field = crm_fields.save_field(db, {'kind': 'person', 'name': 'Budget', 'type': 'number'})['id']
            crm_fields.set_value(db, lee, field, '100', now)
            crm_fields.set_value(db, lee, field, '250', now)
            person_summary.edit(db, lee, ['Asked for a quote.'])
            person_summary.edit(db, lee, ['Wants the quote by Friday.'])
            planning = db.execute("SELECT id FROM events WHERE title='Planning'").fetchone()[0]
            promise = db.execute("INSERT INTO promises(direction,who,what,due,check_at,event_id,account_id,status,note,created_at,updated_at) "
                                 "VALUES('mine','Ann','plan the offsite','2026-12-01',?,?,'work','open','Ask Lee Parker first',?,?)",
                                 (now, planning, now, now)).lastrowid
            fact = db.execute("INSERT INTO facts(text,decision_id,created_at) VALUES('Lee Parker reads mail at night',?,?)", ('d1', now)).lastrowid
            mine = db.execute("INSERT INTO facts(text,decision_id,created_at) VALUES('Quotes go out as PDF',?,?)", ('d2', now)).lastrowid
        self.store.update_promise({'id': promise, 'status': 'kept', 'reason': 'Done'}, source='dashboard')
        self.store.edit_fact(fact, 'He reads mail late at night')
        self.store.edit_fact(mine, 'Quotes go out as a signed PDF')  # the owner's own, about no one: stays
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM changes').fetchone()[0], 5)
        self.app.delete_person(lee, workspace=Path(self.temp.name) / 'workspace')
        text = dump(self.store.path, 'changes')
        for needle in ('lee@globex.com', 'Lee Parker', 'quote by Friday', 'Asked for a quote', '250', 'late at night'):
            self.assertNotIn(needle, text)
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute('SELECT node_id FROM changes')], [f'fact:{mine}'])


class WorkFleetRemoval(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dir = Path(temp.name)
        secret = self.dir / 'intercom.env'
        secret.write_text('INTERCOM_TOKEN=x\n')
        self.path = self.dir / 'config.json'
        self.path.write_text(json.dumps({'database': str(self.dir / 'events.sqlite'), 'accounts': [dict(a) for a in ACCOUNTS],
                                         'credentials': {'intercom-acme': str(secret), 'api-token': str(self.dir / 'api-token')}}))
        self.store = machine_main.Store(self.dir / 'events.sqlite')
        for account in ('acme-gmail', 'personal-gmail'):
            self.store.commit_page(account, {'cursor': account}, [event(account, f'{account}-1', 'Kim is now Head of Sales')])

    def test_changes_resting_on_the_companys_messages_go(self):
        kim, now = 'email:kim@example.com', timeutil.now()
        with self.store.connect() as db:
            work, home = (db.execute('SELECT id FROM events WHERE source_id=?', (s,)).fetchone()[0] for s in ('acme-gmail-1', 'personal-gmail-1'))
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,'person','Kim Example',1,?,2,?)",
                       (kim, now, json.dumps({'identifiers': [kim]})))
            db.executemany('INSERT INTO graph_events(node_id,event_id,at,direct) VALUES(?,?,?,1)', [(kim, work, now), (kim, home, now)])
            graph.set_role(db, kim, 'Sales lead', 'review', now, home, 'Head of Sales')
            graph.set_role(db, kim, 'Head of Sales', 'review', now, work, 'Head of Sales')  # new value rests on the company's message
            graph.set_role(db, kim, 'VP Sales', 'review', now, home, 'Head of Sales')  # old value did
            graph.set_org(db, kim, 'Example Corp', 'agent', now, home, 'Kim')
            graph.set_org(db, kim, 'Home Corp', 'owner', now)  # only personal: stays
            self.assertEqual(db.execute('SELECT count(*) FROM changes').fetchone()[0], 3)
        work_removal.remove(self.path, ['acme.com'], ['Acme'], restart=lambda: None, store=self.store)
        with self.store.connect() as db:
            left = [(r['tbl'], r['event_id'], r['old_event_id']) for r in db.execute('SELECT * FROM changes')]
        self.assertEqual(left, [('person_orgs', None, home)])


# Every table, by the registry (machine/export/inventory.py LINKS): what ties its rows to what a deletion removes.
# The made-up world: Lee's message in the company's mailbox, a to-do made only from it, a decision and a Do it job on
# that to-do, a note learned about Lee, and a Fleet that shared rows here. Ann's message in the personal mailbox, with
# a to-do, decision, job and note of its own, stays. Each path runs on a fresh copy; every row the registry ties to
# what the path removes is gone, or its link cleared ('-'), or it is a content-free ledger line (LEDGER).
MARK = 'Lee Parker lee@globex.com'
OTHER = 'filler'  # the kept rows' text: names no one
DOOMED = {'message': None, 'todo': 'card-doomed', 'decision': 'decision-doomed', 'job': 'job-doomed', 'fact': None, 'account': 'acme-gmail',
          'fleet': 'fleet-acme', 'person': {'': 'email:lee@globex.com', '@': 'lee@globex.com', '~': 'Lee Parker'}}
KEPT = {'message': None, 'todo': 'card-kept', 'decision': 'decision-kept', 'job': 'job-kept', 'fact': None, 'account': 'personal-gmail',
        'fleet': 'fleet-other', 'person': {'': 'email:ann@hooli.example', '@': 'ann@hooli.example', '~': 'Ann Doe'}}
# Rows the made-up world writes itself, and the search indexes, which follow their table by trigger
WORLD = ('events', 'suggestions', 'decisions', 'preparations', 'facts', 'fact_about', 'graph_nodes', 'event_search', 'fact_search')
BODY = 'Here are the numbers for the Globex renewal we went over on Monday, with the discount the whole team agreed to give'


def make_tables(db):
    """The tables a module makes when it first needs them, as their own code makes them."""
    import agent_jobs, birthdays_facebook, calendar_clashes, contact_share, discovery, enrichment, family_invites, fleet  # noqa: E401
    import fleet_learnings, fleet_requests, gbrain, meet, meeting_prep, meeting_writer, missed_work, ms_photos  # noqa: E401
    import opportunities, project_stall, reorder, secondhand, shared_graph, skills, stay_in_touch, subscriptions  # noqa: E401
    from machine.app import reconnect_asks
    from machine.store import entities, first_pass, review_saves
    for module in (birthdays_facebook, calendar_clashes, contact_share, discovery, entities, family_invites, first_pass, fleet, fleet_learnings,
                   fleet_requests, gbrain, meet, meeting_prep, missed_work, opportunities, project_stall, reconnect_asks, reorder, review_saves,
                   secondhand, shared_graph, skills, stay_in_touch, subscriptions):
        module.ensure(db)
    ms_photos.tables(db)
    db.executescript(agent_jobs.SCHEMA)
    db.execute(meeting_writer.TABLE)
    for name in ('whatsapp_photo_asks', 'telegram_photo_asks'):
        db.execute(enrichment.PHOTO_ASKS_SQL[name]['create'])


def put(db, table, values, mark=MARK):
    """One row with these values; every other column that needs one gets a made-up value with `mark` in its text."""
    info = db.execute(f'PRAGMA table_info("{table}")').fetchall()
    row = dict(values)
    for n, (_, name, kind, notnull, default, pk) in enumerate(info):
        if name in row or (pk and 'INT' in kind.upper() and sum(r[5] > 0 for r in info) == 1):
            continue
        kind = kind.upper()
        row[name] = 1000 + next(tg.counter) if 'INT' in kind else 1.5 if 'REAL' in kind else f'{mark} {table} {name} {next(tg.counter)}'
    db.execute(f'INSERT OR REPLACE INTO "{table}"({",".join(row)}) VALUES({",".join("?" * len(row))})', list(row.values()))
    if 'WITHOUT ROWID' in db.execute("SELECT upper(sql) FROM sqlite_master WHERE name=?", (table,)).fetchone()[0]:
        return {r[1]: row[r[1]] for r in info if r[5]}  # found again by its primary key
    return db.execute('SELECT last_insert_rowid()').fetchone()[0]


class Reach(unittest.TestCase):
    maxDiff = None

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dir = Path(temp.name)
        self.config = {'database': str(self.dir / 'events.sqlite'), 'credentials': {},
                       'accounts': [{'id': 'acme-gmail', 'service': 'gmail', 'email': 'alex@acme.com', 'boundary': 'work:Acme'},
                                    {'id': 'personal-gmail', 'service': 'gmail', 'email': 'alex@gmail.com', 'boundary': 'personal:me'}]}
        self.store = machine_main.Store(self.dir / 'events.sqlite')
        self.lee = {'account_id': 'acme-gmail', 'source_id': 'lee-1', 'kind': 'gmail.message', 'occurred_at': tg.at(1),
                    'title': 'Pricing review for the Globex renewal', 'body': BODY, 'deleted': False,
                    'metadata': {'from': 'Lee Parker <lee@globex.com>', 'to': 'alex@acme.com', 'thread_id': 'thread-lee-1', 'labels': ['INBOX']}}
        ann = {**self.lee, 'account_id': 'personal-gmail', 'source_id': 'ann-1', 'title': 'Weekend plans with the cousins', 'body': 'See you there',
               'metadata': {'from': 'Ann Doe <ann@hooli.example>', 'to': 'alex@gmail.com', 'thread_id': 'thread-ann-1', 'labels': ['INBOX']}}
        for e in (self.lee, ann):
            self.store.commit_page(e['account_id'], {'cursor': e['source_id']}, [e])
        now = tg.NOW.isoformat()
        with self.store.connect() as db:
            db.isolation_level = None
            graph.build(db, self.config, now)
            db.execute('PRAGMA foreign_keys=OFF')  # made-up rows point at made-up projects and runs
            db.isolation_level = ''
            make_tables(db)
            doomed, kept = dict(DOOMED), dict(KEPT)
            for values, event, account in ((doomed, 'lee-1', 'acme-gmail'), (kept, 'ann-1', 'personal-gmail')):
                values['message'] = db.execute('SELECT id FROM events WHERE source_id=?', (event,)).fetchone()[0]
                put(db, 'suggestions', {'id': values['todo'], 'title': f"Reply about {'Globex' if values is doomed else 'the weekend'}",
                                        'body': '', 'event_ids': json.dumps([values['message']]), 'account_ids': json.dumps([account]),
                                        'status': 'new', 'created_at': now})
                put(db, 'decisions', {'id': values['decision'], 'suggestion_id': values['todo'], 'choice': 'done', 'feedback': '', 'created_at': now})
                put(db, 'preparations', {'suggestion_id': values['todo'], 'decision_id': values['decision'], 'job_id': values['job']})
            doomed['fact'] = put(db, 'facts', {'text': 'Lee Parker wants a call before any quote', 'decision_id': 'd1', 'created_at': now})
            kept['fact'] = put(db, 'facts', {'text': 'Quotes go out as a signed PDF', 'decision_id': 'd2', 'created_at': now})
            db.execute('INSERT INTO fact_about(fact_id,node_id,by,created_at) VALUES(?,?,?,?)', (doomed['fact'], doomed['person'][''], 'owner', now))
            self.doomed, self.kept, self.rows, self.others = doomed, kept, [], []
            for link in inventory.links():
                if link.table in WORLD or link.kind == 'store':
                    continue
                # a ledger line's other columns are its own (a review's receipt covers many messages): no words of what goes
                self.rows.append((link, self.seed(db, link, self.doomed, OTHER if link.table in inventory.LEDGER else MARK)))
                self.others.append((link, self.seed(db, link, self.kept, OTHER)))

    def value(self, values, link):
        found = values[link.kind][link.form] if link.kind == 'person' else values[link.kind]
        return json.dumps([{'id': found}] if link.table == 'analyses' else [found]) if link.json else found

    def seed(self, db, link, values, mark=MARK):
        """A row whose `link` names one of `values`; its other columns name nothing that goes."""
        row = {link.column: self.value(values, link)}
        if link.where:
            row[link.where[0]] = link.where[1]
        types = {r[1]: r[2].upper() for r in db.execute(f'PRAGMA table_info("{link.table}")')}
        row = {k: (str(v) if 'INT' not in types[k] and isinstance(v, int) else v) for k, v in row.items()}
        return put(db, link.table, row, mark)

    def row(self, db, link, rowid):
        key = rowid if isinstance(rowid, dict) else {'rowid': rowid}
        return db.execute(f'SELECT * FROM "{link.table}" WHERE ' + ' AND '.join(f'{k}=?' for k in key), list(key.values())).fetchone()

    def reached(self, path, link):
        kinds = inventory.DELETION_PATHS[path][2]
        return link.kind in kinds and (path != 'source' or link.words)

    def left(self, path):
        """[(table, column)] of rows still tied to what the path removed. A name in text ('~') is left when it is still
        there; a ledger line when it still holds any text."""
        out = []
        with self.store.connect() as db:
            for link, rowid in self.rows:
                if not self.reached(path, link):
                    continue
                row, doomed = self.row(db, link, rowid), str(self.value(self.doomed, link))
                if row is None or ((link.unlink or link.form == '~') and doomed not in str(row[link.column])):
                    continue
                if link.table in inventory.LEDGER and not any(MARK in str(v) for v in tuple(row)) and not (link.json and row[link.column] == doomed):
                    continue  # kept as a line with no words; a review's receipt marks the message as gone
                out.append((link.table, link.column))
        return sorted(set(out))

    def lost(self, path):
        """[(table, column)] of rows tied only to what stays that the path deleted or changed: it reaches no further."""
        out = []
        with self.store.connect() as db:
            for link, rowid in self.others:
                row = self.row(db, link, rowid)
                if row is None or str(row[link.column]) != str(self.value(self.kept, link)):
                    out.append((link.table, link.column))
        return sorted(set(out))

    def test_every_table_has_an_entry_and_every_link_a_column(self):
        named = set(inventory.LINKS) | set(inventory.TEXT)
        self.assertEqual(set(inventory.TABLES) - named - set(inventory.NO_PERSONAL), set())
        self.assertEqual(named & set(inventory.NO_PERSONAL), set())
        self.assertEqual((named | set(inventory.NO_PERSONAL)) - set(inventory.TABLES), set())
        self.assertTrue(all(inventory.NO_PERSONAL.values()))
        with self.store.connect() as db:
            for link in inventory.links():
                if link.kind == 'store' or link.table in ('event_search', 'fact_search'):
                    continue
                columns = {r[1] for r in db.execute(f'PRAGMA table_info("{link.table}")')}
                self.assertIn(link.column, columns, link)
                self.assertIn(link.kind, inventory.DELETION_KINDS, link)

    def test_the_registry_rule_reaches_no_further(self):
        """deletion_reach.gone, the rule every path ends with, leaves each row tied only to what stays. (Delete
        permanently and leaving a Fleet also clear some tables whole by their own code: every waiting learned draft,
        all a left Fleet sent.)"""
        import deletion_reach
        with self.store.connect() as db:
            for kind in ('message', 'decision', 'todo', 'job', 'fact', 'person', 'account', 'fleet'):  # a decision before its to-do
                deletion_reach.gone(db, kind, [self.doomed[kind][''] if kind == 'person' else self.doomed[kind]])
        self.assertEqual(self.lost('all'), [])
        self.assertEqual([r for r in self.left_all() if r[0] not in inventory.LEDGER], [])  # a ledger line is its path's own

    def left_all(self):
        out = []
        with self.store.connect() as db:
            for link, rowid in self.rows:
                row = self.row(db, link, rowid)
                if row is not None and link.form != '~' and str(self.value(self.doomed, link)) == str(row[link.column]):
                    out.append((link.table, link.column))
        return sorted(set(out))

    def test_an_exclusion(self):
        with self.store.connect() as db:
            self.store.exclude_sources(db, 'acme-gmail', ['lee-1'], reason='owner_exclude_rule')
        self.assertEqual(self.left('message'), [])
        self.assertEqual(self.lost('message'), [])

    def test_delete_permanently(self):
        from machine.app import graph_actions
        graph_actions.delete_person_everywhere(self.store, self.config, self.doomed['person'][''], workspace=self.dir / 'workspace')
        self.assertEqual(self.left('person'), [])

    def test_leaving_a_work_fleet(self):
        import fleet
        work_removal.purge(self.config, ['acme-gmail'], self.store)
        machine = object.__new__(fleet.Fleet)
        machine.connect = self.store.connect
        with self.store.connect() as db:
            db.execute("INSERT INTO team_sources(fleet,member,name,sign,snapshot,seq,threads,at) VALUES(?,?,?,?,?,?,?,?)",
                       (self.doomed['fleet'], 'm1', 'Kim', '', '', 1, 0, tg.NOW.isoformat()))
        machine._graph_forget([])
        self.assertEqual(self.left('work'), [])

    def test_deleted_at_the_source(self):
        gone = {**self.lee, 'title': '', 'body': '', 'deleted': True, 'gone': 'deleted'}
        self.store.commit_page('acme-gmail', {'cursor': 'after'}, [gone])
        self.assertEqual(self.left('source'), [])
        self.assertEqual(self.lost('source'), [])


if __name__ == '__main__':
    unittest.main()
