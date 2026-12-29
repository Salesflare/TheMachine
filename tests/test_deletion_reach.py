"""Deletion reaches every store ("Deleting someone" in the intelligence doc): a store added to keep history is filled
through its real writers, then Delete permanently and Work Fleet removal run, and nothing about the person or the
company's messages is left in it. A new store that keeps what people said or were gets a case here (STORES).
A temporary store with made-up data, no model call, no send."""
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from machine.people import crm_fields
from machine.graph import core as graph
import machine.main as machine_main
from machine.people import person_summary
import test_graph as tg
import timeutil
from machine import work_removal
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

    def test_their_messages_are_found_before_the_first_write_a_few_at_a_time(self):
        """Finding them opens every message, a minute on a large store: nobody waits for the database meanwhile, and a
        message of theirs that comes in then goes too."""
        self.add(*(tg.mail(n, 'Lee Parker <Lee@Globex.com>', 'sam@acme.com', title=f'Quote {n}') for n in (3, 4, 5)),
                 *(tg.mail(n, 'Ann Doe <ann@hooli.example>', 'sam@acme.com', title=f'Planning {n}') for n in (3, 4)),
                 tg.mail(2, 'Sam <sam@acme.com>', 'Lee Parker <lee@globex.com>', ('SENT',), title='Re: quote'),
                 tg.mail(1, 'Lee Parker <lee@globex.com>', 'Sam <sam@acme.com>, Ann Doe <ann@hooli.example>', title='All three'),
                 tg.mail(1, 'Ann Doe <ann@hooli.example>', 'Sam <sam@acme.com>, Lee Parker <lee@globex.com>', title='From Ann'))
        self.build()
        free, whole = [], graph._messages_of

        def reading(db, owner, gone, after=0):
            free.append(not db.in_transaction)
            found = whole(db, owner, gone, after)
            if len(free) == 1:
                self.add(tg.mail(0, 'Lee Parker <lee@globex.com>', 'sam@acme.com', title='Just now'))  # another writer gets in
            return found
        with mock.patch.object(graph, 'PERSON_READ', 2), mock.patch.object(graph, '_messages_of', reading):
            done = self.app.delete_person('email:lee@globex.com', workspace=Path(self.temp.name) / 'workspace')
        self.assertEqual((free, done['events']), ([True, False], 6))
        with self.store.connect() as db:
            self.assertEqual(sorted(r[0] for r in db.execute('SELECT title FROM events')), ['From Ann', 'Planning 3', 'Planning 4'])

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

    def test_a_page_loses_the_rows_from_their_messages_and_their_name(self):
        """machine/knowledge/page_gone.py: rows read from their message, rows that name them, and their name in the owner's own words, also in what Undo brings back."""
        from machine.knowledge import living_pages, note_pages
        self.add(tg.mail(3, 'Lee Parker <lee@globex.com>', 'sam@acme.com', title='Quote'), tg.mail(1, 'Ann Doe <ann@hooli.example>', 'sam@acme.com', title='Planning'))
        self.build()
        with self.store.connect() as db:
            quote, planning = (db.execute('SELECT id FROM events WHERE title=?', (t,)).fetchone()[0] for t in ('Quote', 'Planning'))
            rows = [['The roof', '$9,100'], ['Lee Parker', 'comes along'], ['Offsite', 'in May']]
            block = dict(key='b1', type='table', find='what is planned', title='Plans', columns=['What', 'Note'], rows=rows, rests=[[quote], [planning], [planning]], sources=[quote, planning],
                         used=sorted([quote, planning]), at=tg.NOW.isoformat())
            words = dict(key='b2', type='text', text='Ask Lee Parker about it')
            node = living_pages.new(db, 'Plans')
            living_pages.save(db, dict(living_pages.kept(db, node), blocks=[block, words], past=[dict(title='Lee Parker', days=30, blocks=[block])]))
        self.app.delete_person('email:lee@globex.com', workspace=Path(self.temp.name) / 'workspace')
        with self.store.connect() as db:
            text, page = json.dumps([r['data'] for r in note_pages.living_every(db)]), living_pages.kept(db, node)
        for needle in ('Lee Parker', '9,100'):
            self.assertNotIn(needle, text)
        self.assertEqual((page['blocks'][0]['rows'], page['blocks'][1]['text']), ([['Offsite', 'in May']], 'Ask someone about it'))

    def test_an_openclaw_jobs_words_lose_their_name(self):
        """OpenClaw's jobs kept as records (machine/routines/openclaw_records.py): a job that names them keeps its rhythm and its other
        words, without their name or address; a job about no one stays as it was."""
        from machine.routines import openclaw_records
        self.add(tg.mail(3, 'Lee Parker <lee@globex.com>', 'sam@acme.com', title='Quote'))
        self.build()
        with self.store.connect() as db:
            openclaw_records.ensure(db)
            for job_id, name, prompt in (('j1', 'Lee Parker check-in', 'Ask Lee Parker (lee@globex.com) about the quote.'),
                                         ('j2', 'Morning brief', 'Write the morning brief.')):
                db.execute("INSERT INTO openclaw_jobs(store_key,job_id,version,name,schedule,prompt,payload_kind,enabled,sha,seen_at) "
                           "VALUES('main',?,1,?,'{}',?,'agentTurn',0,'x',?)", (job_id, name, prompt, tg.NOW.isoformat()))
        self.app.delete_person('email:lee@globex.com', workspace=Path(self.temp.name) / 'workspace')
        text = dump(self.store.path, 'openclaw_jobs')
        for needle in ('Lee Parker', 'lee@globex.com'):
            self.assertNotIn(needle, text)
        with self.store.connect() as db:
            self.assertEqual([tuple(r) for r in db.execute('SELECT job_id,name,prompt FROM openclaw_jobs ORDER BY job_id')],
                             [('j1', 'someone check-in', 'Ask someone (someone) about the quote.'), ('j2', 'Morning brief', 'Write the morning brief.')])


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
    from machine.agents import jobs as agent_jobs  # noqa: E401
    from machine.sources import enrichment
    from machine.fleet import discovery
    from machine.graph import doc_about, doc_links
    from machine.people import contact_share
    from machine.meetings import calendar_clashes
    from machine.routines import birthdays_facebook
    from machine.fleet import family_invites
    from machine.knowledge import gbrain  # noqa: E401
    from machine.briefings import prep as meeting_prep, writer as meeting_writer
    from machine.learning import missed_work
    from machine.fleet import meet
    from machine.routines import goals
    from machine.people import ms_photos
    from machine.fleet import core as fleet, learnings as fleet_learnings, requests as fleet_requests
    from machine.shared_graph import core as shared_graph  # noqa: E401
    from machine.projects import stall as project_stall
    from machine.routines import opportunities, reorder, secondhand, stay_in_touch, subscriptions
    from machine.skills import core as skills
    from machine.app import reconnect_asks
    from machine.experiments import ledger, questions
    from machine.store import entities, first_pass, review_delivery, review_missed, review_saves
    for module in (birthdays_facebook, calendar_clashes, contact_share, discovery, doc_about, doc_links, entities, family_invites, first_pass, fleet, fleet_learnings,
                   fleet_requests, gbrain, goals, ledger, meet, meeting_prep, missed_work, opportunities, project_stall, questions, reconnect_asks, reorder, review_delivery, review_missed, review_saves,
                   secondhand, shared_graph, skills, stay_in_touch, subscriptions):
        module.ensure(db)
    ms_photos.tables(db)
    db.executescript(agent_jobs.SCHEMA)
    db.execute(meeting_writer.TABLE)
    from machine.knowledge import core as knowledge
    db.execute(knowledge.PRIVATE_GONE)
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
            # A list naming both what goes and what stays: it keeps what stays
            self.mixed = [(link, put(db, link.table, {link.column: json.dumps([json.loads(self.value(who, link))[0] for who in (self.doomed, self.kept)]),
                                                      **dict([link.where] if link.where else [])}, OTHER))
                          for link in inventory.links() if link.json and link.table not in WORLD and link.table not in inventory.LEDGER]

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
                if not self.reached(path, link) or link.keep:
                    continue
                row, doomed = self.row(db, link, rowid), str(self.value(self.doomed, link))
                if row is not None and link.unlink and any(MARK in str(row[c]) for c in link.cleared):
                    out.append((link.table, link.column))  # the link went, the words it quoted stayed
                    continue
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

    def assertLists(self, path):
        """Each row naming both what the path removed and what stays is still there, with only what stays."""
        with self.store.connect() as db:
            found = {(link.table, link.column): (json.loads(row[link.column]) if row else None, json.loads(self.value(self.kept, link)))
                     for link, row in ((link, self.row(db, link, rowid)) for link, rowid in self.mixed) if self.reached(path, link)}
        self.assertEqual({'board_backfill_asks', 'card_uses', 'graph_unnamed'} - {t for t, _ in found}, set())
        self.assertEqual({k: v for k, v in found.items() if v[0] != v[1]}, {})

    def test_every_table_has_an_entry_and_every_link_a_column(self):
        named = set(inventory.LINKS) | set(inventory.TEXT)
        # a list's side table follows its list, which must be a '[]' link a deletion reaches
        self.assertEqual({(link.table, link.column) for link in inventory.links() if link.json} >= set(inventory.LIST_ROWS.values()), True)
        self.assertEqual(set(inventory.LIST_ROWS) & (named | set(inventory.NO_PERSONAL)), set())
        named |= set(inventory.LIST_ROWS)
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
                if row is not None and link.form != '~' and not link.keep and str(self.value(self.doomed, link)) == str(row[link.column]):
                    out.append((link.table, link.column))
        return sorted(set(out))

    def bystander(self):
        """Rows about someone who stays that cite Lee's message: a permanent id first seen there, a role the owner set
        and one learned from it, a domain the owner hid, the owner's change whose old value it gave."""
        now, robin, cited = tg.NOW.isoformat(), 'email:robin@hooli.example', self.doomed['message']
        with self.store.connect() as db:
            db.execute("INSERT INTO entities(id,kind,created_at) VALUES('ent-robin','person',?)", (now,))
            db.execute("INSERT INTO entity_identifiers(entity_id,identifier,valid_from,basis,event_id) VALUES('ent-robin',?,?,'seen',?)", (robin, now, cited))
            db.execute("INSERT OR REPLACE INTO person_roles(identifier,role,source,created_at,event_id,quote) VALUES(?,'Head of Ops','owner',?,?,'Robin runs ops now')",
                       (robin, now, cited))
            db.execute("INSERT OR REPLACE INTO person_orgs(identifier,org,source,event_id,quote,created_at) VALUES(?,'Hooli','review',?,'Robin at Hooli',?)",
                       (robin, cited, now))
            db.execute("INSERT OR REPLACE INTO hidden_domains(domain,hidden,source,event_id,name,created_at) VALUES('hooli.example',1,'warmup',?,'Hooli',?)", (cited, now))
            db.execute("INSERT INTO changes(at,tbl,node_id,field,old,new,actor,why,old_event_id) "
                       "VALUES(?,'person_roles',?,'role','Ops lead, as the mail said','Head of Ops','owner','owner',?)", (now, robin, cited))
        return robin

    def assertBystanderStays(self, robin, change=True):
        with self.store.connect() as db:
            self.assertEqual([tuple(r) for r in db.execute('SELECT entity_id,event_id,valid_to FROM entity_identifiers WHERE identifier=?', (robin,))],
                             [('ent-robin', None, None)])
            self.assertEqual(tuple(db.execute('SELECT role,source,event_id,quote FROM person_roles WHERE identifier=?', (robin,)).fetchone()),
                             ('Head of Ops', 'owner', None, None))
            self.assertEqual(tuple(db.execute('SELECT org,event_id,quote FROM person_orgs WHERE identifier=?', (robin,)).fetchone()), ('Hooli', None, None))
            self.assertEqual(tuple(db.execute("SELECT hidden,event_id FROM hidden_domains WHERE domain='hooli.example'").fetchone()), (1, None))
            if change:
                self.assertEqual([tuple(r) for r in db.execute("SELECT new,old,old_row,old_event_id FROM changes WHERE node_id=?", (robin,))],
                                 [('Head of Ops', None, None, None)])

    def test_an_exclusion_leaves_what_stays_with_its_link_cleared(self):
        robin = self.bystander()
        with self.store.connect() as db:
            self.store.exclude_sources(db, 'acme-gmail', ['lee-1'], reason='owner_exclude_rule')
        self.assertBystanderStays(robin)

    def test_what_an_exclusion_unlinked_still_goes_with_its_work_fleet(self):
        """A row whose company message was taken out keeps that message's account, so leaving the Fleet later still finds it."""
        robin = self.bystander()
        with self.store.connect() as db:
            self.store.exclude_sources(db, 'acme-gmail', ['lee-1'], reason='owner_exclude_rule')
            self.assertEqual(db.execute('SELECT account_id FROM person_roles WHERE identifier=?', (robin,)).fetchone()[0], 'acme-gmail')
        work_removal.purge(self.config, ['acme-gmail'], self.store)
        with self.store.connect() as db:
            for table, column in (('entity_identifiers', 'identifier'), ('person_roles', 'identifier'), ('person_orgs', 'identifier'),
                                  ('hidden_domains', 'domain')):
                self.assertEqual(db.execute(f'SELECT count(*) FROM {table} WHERE {column} IN (?,?)', (robin, 'hooli.example')).fetchone()[0], 0, table)

    def test_unnamed_work_loses_the_title_of_a_message_taken_out(self):
        with self.store.connect() as db:
            put(db, 'graph_unnamed', {'event_ids': json.dumps([self.doomed['message'], self.kept['message']]),
                                      'titles': json.dumps(['Pricing review for the Globex renewal', 'Weekend plans with the cousins']), 'size': 2}, OTHER)
            self.store.exclude_sources(db, 'acme-gmail', ['lee-1'], reason='owner_exclude_rule')
            found = db.execute('SELECT event_ids,titles,size FROM graph_unnamed WHERE titles LIKE ?', ('%Weekend%',)).fetchone()
        self.assertEqual((json.loads(found[0]), json.loads(found[1]), found[2]), ([self.kept['message']], ['Weekend plans with the cousins'], 1))

    def test_a_list_drops_only_ids(self):
        """JSON true is never message 1, and what else the list holds stays as it was: only ids leave a list."""
        import deletion_reach
        with self.store.connect() as db:
            row = put(db, 'card_uses', {'event_ids': json.dumps([1, True, False, 2.5, None, 'x', {'id': 3}])}, OTHER)
            deletion_reach.gone(db, 'message', [1])
            self.assertEqual(db.execute('SELECT event_ids FROM card_uses WHERE rowid=?', (row,)).fetchone()[0],
                             '[true,false,2.5,null,"x",{"id":3}]')  # the text: in Python, 1 == True

    def test_delete_permanently_leaves_what_stays_with_its_link_cleared(self):
        """(A change resting on their message goes by the kept changes' own rule, change_log.forget.)"""
        from machine.app import graph_actions
        robin = self.bystander()
        graph_actions.delete_person_everywhere(self.store, self.config, self.doomed['person'][''], workspace=self.dir / 'workspace')
        self.assertBystanderStays(robin, change=False)

    def test_an_exclusion(self):
        with self.store.connect() as db:
            self.store.exclude_sources(db, 'acme-gmail', ['lee-1'], reason='owner_exclude_rule')
        self.assertEqual(self.left('message'), [])
        self.assertEqual(self.lost('message'), [])
        self.assertLists('message')

    def test_delete_permanently(self):
        from machine.app import graph_actions
        graph_actions.delete_person_everywhere(self.store, self.config, self.doomed['person'][''], workspace=self.dir / 'workspace')
        self.assertEqual(self.left('person'), [])
        self.assertLists('person')

    def test_leaving_a_work_fleet(self):
        from machine.fleet import core as fleet
        work_removal.purge(self.config, ['acme-gmail'], self.store)
        machine = object.__new__(fleet.Fleet)
        machine.connect = self.store.connect
        with self.store.connect() as db:
            db.execute("INSERT INTO team_sources(fleet,member,name,sign,snapshot,seq,threads,at) VALUES(?,?,?,?,?,?,?,?)",
                       (self.doomed['fleet'], 'm1', 'Kim', '', '', 1, 0, tg.NOW.isoformat()))
        machine._graph_forget([])
        self.assertEqual(self.left('work'), [])
        self.assertLists('work')

    def test_delete_data_for_one_connection(self):
        from machine import connection_data
        robin = self.bystander()
        connection_data.delete(self.store, self.config, ['acme-gmail'])
        self.assertEqual(self.left('data'), [])
        self.assertEqual(self.lost('data'), [])
        self.assertLists('data')
        with self.store.connect() as db:  # what only a message of it said
            self.assertEqual(db.execute('SELECT count(*) FROM person_orgs WHERE identifier=?', (robin,)).fetchone()[0], 0)

    def test_deleted_at_the_source(self):
        gone = {**self.lee, 'title': '', 'body': '', 'deleted': True, 'gone': 'deleted'}
        self.store.commit_page('acme-gmail', {'cursor': 'after'}, [gone])
        self.assertEqual(self.left('source'), [])
        self.assertEqual(self.lost('source'), [])


if __name__ == '__main__':
    unittest.main()
