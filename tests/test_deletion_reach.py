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


if __name__ == '__main__':
    unittest.main()
