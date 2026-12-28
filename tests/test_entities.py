"""Stable ids for people and organizations (machine/store/entities.py, entity_ids): with the flag off a build is as it
was; with it on a rebuild gives the same ids, an identifier seen before keeps its entity, a changed join is one logged
assertion, the owner's word survives rebuilds and moves no grant, and every delete reaches the three tables."""
import datetime as dt
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

import test_graph as tg

from machine.people import crm
from machine.graph import core as graph
from machine.graph import join_keys as graph_joins
import machine.main as machine_main
from machine.store import core, entities
from machine.shared_graph import core as shared_graph
from machine import work_removal

NOW = tg.NOW
ANN, ANN_SLACK = 'email:ann@client.com', 'slack:U0ANN'
NEW_TABLES = ('entities', 'entity_identifiers', 'entity_assertions', 'entity_returns')
NEW_COLUMNS = {('graph_nodes', 'entity_id'), *((table, column) for table, _, column in core.ENTITY_REFS + core.PROJECT_REFS)}
# what a build writes about itself, not about the Graph: how long it took, and the counters its own writes move
BOOKKEEPING = ('graph_state', 'graph_edits', 'data_stamps', 'sqlite_sequence')


def slack(days_ago, user):
    n = next(tg.counter)
    return {'account_id': 'slack', 'source_id': f's{n}', 'kind': 'slack.message', 'occurred_at': tg.at(days_ago), 'title': f'#DM {user}: hi', 'body': 'hi',
            'deleted': False, 'metadata': {'conversation_type': 'dm', 'channel_name': f'DM {user}', 'user_id': user, 'channel_id': 'D' + user}}


def dump(db, skip=()):
    """Every table's rows but the new ones and the build's own bookkeeping, without the new id columns."""
    out = {}
    for (table,) in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND sql NOT LIKE 'CREATE VIRTUAL%' ORDER BY name").fetchall():
        if table in NEW_TABLES or table in BOOKKEEPING or table in skip or table.startswith('event_search'):
            continue
        columns = [r[1] for r in db.execute(f'PRAGMA table_info("{table}")') if (table, r[1]) not in NEW_COLUMNS]
        out[table] = sorted(repr(tuple(r)) for r in db.execute('SELECT %s FROM "%s"' % (','.join(f'"{c}"' for c in columns), table)).fetchall())
    return out


class Base(unittest.TestCase):
    add, ids = tg.Graph.add, tg.Graph.ids

    def setUp(self):
        tg.Graph.setUp(self)
        self.config = {**tg.CONFIG, 'embeddings': {'model': 'test', 'dims': 4}, 'entity_ids': True}
        self.app.config = self.config
        self.app.graph_later = lambda: None

    def build(self, at=NOW, **config):
        with self.store.connect() as db:
            db.isolation_level = None
            return graph.build(db, {**self.config, **config}, at.isoformat())

    def entity(self, node_id):
        with self.store.connect() as db:
            row = db.execute('SELECT entity_id FROM graph_nodes WHERE id=?', (node_id,)).fetchone()
            return row[0] if row else None

    def open_rows(self):
        with self.store.connect() as db:
            return {r[0]: r[1] for r in db.execute('SELECT identifier,entity_id FROM entity_identifiers WHERE valid_to IS NULL')}

    def assertions(self):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute('SELECT change,entity_id,other_id,basis,said_by FROM entity_assertions ORDER BY id')]

    def rows(self, table):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute(f'SELECT * FROM {table} ORDER BY 1')]

    def ann_on_two_channels(self):
        """One person on mail and on Slack, by the same full name and LinkedIn profile."""
        self.add(tg.mail(2, 'Ann Example <ann@client.com>', 'sam@acme.com'), slack(1, 'U0ANN'))
        self.store.remember_name(ANN_SLACK, 'Ann Example', None)
        with self.store.connect() as db:
            db.executemany("INSERT OR REPLACE INTO person_facts(identifier,field,value,rank,source,seen_at) VALUES(?,'linkedin_url','https://linkedin.com/in/ann-made-up',2,'google',?)",
                           [(i, NOW.isoformat()) for i in (ANN, ANN_SLACK)])


class FlagOff(Base):
    def test_off_by_default_a_build_makes_no_table_and_no_column(self):
        self.add(tg.mail(2, 'Ann Example <ann@client.com>', 'sam@acme.com'))
        for config in ({'entity_ids': None}, {'entity_ids': False}, {'entity_ids': 'yes'}):
            self.assertNotIn('entities', self.build(**config))
        with self.store.connect() as db:
            self.assertFalse(db.execute("SELECT name FROM sqlite_master WHERE name LIKE 'entit%'").fetchall())
            for table, column in sorted(NEW_COLUMNS):
                self.assertNotIn(column, [r[1] for r in db.execute(f'PRAGMA table_info({table})')])
            self.assertEqual(entities.leaving(db, {1}, {}, NOW.isoformat()), 0)  # and a Work Fleet removal keeps nothing back
            self.assertEqual(entities.forget(db, [ANN]), 0)  # Delete permanently on such a Machine: nothing to do
        self.assertFalse(entities.on({}) or entities.on(None))

    def test_turning_it_on_changes_nothing_else_a_build_writes(self):
        self.ann_on_two_channels()
        self.add(tg.mail(3, 'Bo Baker <bo@globex.com>', 'sam@acme.com'), tg.mail(1, 'Sam <sam@acme.com>', 'bo@globex.com', ('SENT',)))
        self.build(entity_ids=False)
        with self.store.connect() as db:
            off = dump(db)
        summary = self.build()
        with self.store.connect() as db:
            self.assertEqual(dump(db), off)
        self.assertEqual({k: summary['entities'][k] for k in ('new', 'joins', 'splits')}, {'new': summary['entities']['entities'], 'joins': 0, 'splits': 0})
        self.build(entity_ids=False)  # and off again: the rows stay, a build neither reads nor writes them
        with self.store.connect() as db:
            self.assertEqual(dump(db), off)
        self.assertTrue(self.entity(ANN))


class Stable(Base):
    def test_a_rebuild_gives_the_same_ids_and_writes_nothing(self):
        self.ann_on_two_channels()
        self.add(tg.mail(3, 'Bo Baker <bo@globex.com>', 'sam@acme.com'))
        first = self.build()['entities']
        ids, kept = self.open_rows(), {t: self.rows(t) for t in NEW_TABLES}
        self.assertEqual((first['new'], first['joins'], first['splits']), (4, 0, 0))  # Ann, Bo and their two organizations
        self.assertEqual(ids[ANN], ids[ANN_SLACK])
        self.assertEqual(len({ids[ANN], ids['email:bo@globex.com'], ids['org:client.com'], ids['org:globex.com']}), 4)
        self.assertRegex(ids[ANN], r'^e-[0-9a-f]{16}$')  # opaque: nothing of the person in it
        self.assertEqual(self.entity(ANN), ids[ANN])
        self.assertEqual(self.entity('org:globex.com'), ids['org:globex.com'])
        with self.store.connect() as db:
            self.assertEqual(dict(db.execute('SELECT identifier,basis FROM entity_identifiers').fetchall()),
                             {ANN: 'seen', ANN_SLACK: 'profile', 'email:bo@globex.com': 'seen', 'org:client.com': 'seen', 'org:globex.com': 'seen'})
            self.assertEqual(dict(db.execute('SELECT id,kind FROM entities').fetchall())[ids['org:globex.com']], 'org')
            self.assertEqual(db.execute('SELECT count(*) FROM entity_identifiers WHERE event_id IS NULL').fetchone()[0], 0)
        for day in (1, 2):
            again = self.build(NOW + dt.timedelta(days=day))['entities']
            self.assertEqual((again['new'], again['joins'], again['splits']), (0, 0, 0))
            self.assertEqual({t: self.rows(t) for t in NEW_TABLES}, kept)
        self.assertEqual(self.assertions(), [])

    def test_an_identifier_seen_before_keeps_its_entity_when_the_record_gets_another_id(self):
        self.add(tg.chat(2, '00000000021', 'Jan Peeters'))
        self.build()
        was = self.entity('wa:00000000021')
        self.add(tg.mail(1, 'Jan Peeters <jan@client.example>', 'sam@acme.com'))
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_merges(a,b,same,created_at,source) VALUES('email:jan@client.example','wa:00000000021',1,?,'owner')", (NOW.isoformat(),))
        self.build(NOW + dt.timedelta(hours=1))
        self.assertIsNone(self.entity('wa:00000000021'))  # the record is named for the address now
        self.assertEqual(self.entity('email:jan@client.example'), was)
        self.assertEqual(self.open_rows()['email:jan@client.example'], was)
        self.assertEqual(self.assertions(), [])  # nobody was two entities: an identifier was added, with its reason
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT basis,valid_from FROM entity_identifiers WHERE identifier='email:jan@client.example'").fetchone()[:],
                             ('owner', (NOW + dt.timedelta(hours=1)).isoformat()))

    def test_an_identifier_the_graph_no_longer_has_stays_with_its_entity(self):
        self.ann_on_two_channels()
        self.build()
        was = self.open_rows()
        with self.store.connect() as db:
            db.execute("UPDATE events SET deleted=1 WHERE kind='slack.message'")
        self.build(NOW + dt.timedelta(hours=1))
        self.assertEqual(self.open_rows(), was)
        self.add(slack(0, 'U0ANN'))
        self.build(NOW + dt.timedelta(hours=2))
        self.assertEqual(self.open_rows(), was)
        self.assertEqual(self.assertions(), [])


class JoinsChange(Base):
    def without_the_rule(self):
        return mock.patch.object(graph_joins.Keys, 'proofs', lambda *args, **kwargs: [])

    def test_a_new_join_rule_is_one_logged_assertion_and_nothing_is_repointed_in_place(self):
        self.ann_on_two_channels()
        with self.without_the_rule():
            self.build()
        two = self.open_rows()
        self.assertNotEqual(two[ANN], two[ANN_SLACK])
        self.build(NOW + dt.timedelta(hours=1))  # the rule joins them now
        one = self.open_rows()
        self.assertEqual(one[ANN], two[ANN])  # the older entity stays
        self.assertEqual(one[ANN_SLACK], two[ANN])
        self.assertEqual(self.assertions(), [('join', two[ANN], two[ANN_SLACK], 'profile', 'machine')])
        with self.store.connect() as db:
            history = [tuple(r) for r in db.execute('SELECT entity_id,valid_from,valid_to,basis,assertion_id FROM entity_identifiers WHERE identifier=? ORDER BY id', (ANN_SLACK,))]
            self.assertEqual(db.execute('SELECT count(*) FROM entities').fetchone()[0], 3)  # the one that went is still there, with its history
        later = (NOW + dt.timedelta(hours=1)).isoformat()
        self.assertEqual(history, [(two[ANN_SLACK], NOW.isoformat(), later, 'seen', None), (two[ANN], later, None, 'profile', 1)])
        self.build(NOW + dt.timedelta(hours=2))
        self.assertEqual(len(self.assertions()), 1)

    def test_a_dropped_join_rule_is_one_split_and_coming_back_gives_the_old_id(self):
        self.ann_on_two_channels()
        with self.without_the_rule():
            self.build()
        two = self.open_rows()
        self.build(NOW + dt.timedelta(hours=1))
        with self.without_the_rule():
            self.build(NOW + dt.timedelta(hours=2))
            self.assertEqual(self.open_rows(), two)  # each has the id it had before the join
            self.assertEqual(self.assertions()[1:], [('split', two[ANN], two[ANN_SLACK], 'no_join', 'machine')])
            self.build(NOW + dt.timedelta(hours=3))
        self.assertEqual(len(self.assertions()), 2)
        self.assertEqual((self.entity(ANN), self.entity(ANN_SLACK)), (two[ANN], two[ANN_SLACK]))


class OwnersWord(Base):
    def grants(self):
        """What says who may see or have what: Keep private, the forgotten, who owns a record, sharing as it stands."""
        with self.store.connect() as db:
            return dump(db, skip=('graph_nodes', 'graph_links', 'graph_events', 'graph_identifiers', 'graph_same', 'graph_merges'))

    def test_not_the_same_splits_once_survives_rebuilds_and_moves_no_grant(self):
        self.ann_on_two_channels()
        self.build()
        one = self.entity(ANN)
        with self.store.connect() as db:
            shared_graph.ensure(db)
            db.execute('INSERT INTO share_private(node_id,at) VALUES(?,?)', (ANN, NOW.isoformat()))  # kept private as one person
            db.execute('INSERT OR REPLACE INTO record_owners(node_id,owner,name,set_at) VALUES(?,?,?,?)', (ANN, 'm-1', 'Sam', NOW.isoformat()))
        self.build(NOW + dt.timedelta(minutes=5))
        with self.store.connect() as db:
            graph.merge(db, ANN, ANN_SLACK, False, NOW.isoformat(), 'owner')
        self.build(NOW + dt.timedelta(hours=1), entity_ids=False)  # what the same split does to grants without entity ids
        expected = self.grants()
        self.build(NOW + dt.timedelta(hours=1))
        self.assertEqual(self.grants(), expected)
        split = self.entity(ANN_SLACK)
        self.assertEqual(self.entity(ANN), one)
        self.assertNotIn(split, (None, one))
        self.assertEqual(self.assertions(), [('split', one, split, 'not_same', 'owner')])
        with self.store.connect() as db:  # Keep private went to both parts, as before (machine.graph.join_keys.keep_private): by node, not by entity
            self.assertEqual({r[0] for r in db.execute('SELECT node_id FROM share_private')}, {ANN, ANN_SLACK})
        for hour in (2, 3):  # the name rule would join them again on every build: the owner's word wins
            self.build(NOW + dt.timedelta(hours=hour))
        self.assertEqual((self.entity(ANN), self.entity(ANN_SLACK)), (one, split))
        self.assertEqual(len(self.assertions()), 1)
        self.assertEqual(self.grants(), expected)

    def test_the_owners_merge_is_one_join_said_by_the_owner_and_stays(self):
        self.add(tg.mail(2, 'Jan Peeters <jan@client.example>', 'sam@acme.com'), tg.chat(1, '00000000021', 'Jan Peeters'))
        self.build()
        mail_id, chat_id = self.entity('email:jan@client.example'), self.entity('wa:00000000021')
        self.assertNotEqual(mail_id, chat_id)
        with self.store.connect() as db:
            graph.merge(db, 'wa:00000000021', 'email:jan@client.example', True, NOW.isoformat(), 'owner')
        for hour in (1, 2):
            self.build(NOW + dt.timedelta(hours=hour))
            self.assertEqual(self.assertions(), [('join', mail_id, chat_id, 'merge', 'owner')])
            self.assertEqual(self.open_rows()['wa:00000000021'], mail_id)

    def test_an_organization_folded_into_another_is_one_join_and_split_off_gives_its_id_back(self):
        self.add(tg.mail(2, 'Ann Example <ann@client.com>', 'sam@acme.com'), tg.mail(1, 'Bo Baker <bo@client.io>', 'sam@acme.com'))
        self.build()
        com, io = self.entity('org:client.com'), self.entity('org:client.io')
        with self.store.connect() as db:
            crm.merge_orgs(db, 'org:client.io', into='org:client.com', now=NOW.isoformat())
        self.build(NOW + dt.timedelta(hours=1))
        self.assertEqual(self.assertions(), [('join', com, io, 'alias', 'owner')])
        self.assertEqual(self.open_rows()['org:client.io'], com)
        with self.store.connect() as db:
            crm.split_org(db, 'org:client.io', now=NOW.isoformat())
        self.build(NOW + dt.timedelta(hours=2))
        self.assertEqual(self.assertions()[1:], [('split', com, io, 'apart', 'owner')])
        self.assertEqual((self.entity('org:client.com'), self.entity('org:client.io')), (com, io))


class Deleting(Base):
    def named(self, needle):
        """Rows of the new tables that still name an identifier or an entity."""
        with self.store.connect() as db:
            return [(table, tuple(r)) for table in NEW_TABLES for r in db.execute(f'SELECT * FROM {table}') if any(needle in str(v) for v in tuple(r))]

    def test_delete_permanently_takes_the_entity_its_history_and_its_assertions_and_they_never_come_back(self):
        self.ann_on_two_channels()
        self.add(tg.mail(3, 'Bo Baker <bo@globex.com>', 'sam@acme.com'))
        with mock.patch.object(graph_joins.Keys, 'proofs', lambda *args, **kwargs: []):
            self.build()
        was = self.open_rows()
        self.build(NOW + dt.timedelta(hours=1))  # joined: a closed row, an open one and an assertion about them
        self.assertEqual(len(self.assertions()), 1)
        self.app.delete_person(ANN, workspace=Path(self.temp.name) / 'workspace')
        for needle in ('ann@client.com', 'U0ANN', was[ANN], was[ANN_SLACK]):
            self.assertEqual(self.named(needle), [])
        self.assertEqual(self.assertions(), [])
        self.assertEqual(self.open_rows()['email:bo@globex.com'], was['email:bo@globex.com'])  # someone else's stays
        # they write again: the build leaves them out as before, and no entity is made for them
        self.add(tg.mail(0, 'Ann Example <ann@client.com>', 'sam@acme.com'), slack(0, 'U0ANN'))
        for hour in (2, 3):
            self.build(NOW + dt.timedelta(hours=hour))
        self.assertEqual(self.named('ann@client.com') + self.named('U0ANN'), [])
        with self.store.connect() as db:
            self.assertEqual({r[0] for r in db.execute("SELECT kind FROM entities")}, {'person', 'org'})
            self.assertEqual(db.execute("SELECT count(*) FROM entities WHERE kind='person'").fetchone()[0], 1)
            # and whatever hands the build a forgotten identifier: it gets no row
            nodes = [(ANN, 'person', 'x', 1.0, None, 1, None, 0, None, json.dumps({'identifiers': [ANN, 'email:new@client.com']}))]
            entities.assign(db, nodes, NOW.isoformat(), gone=graph.forgotten(db))
            self.assertEqual([r[0] for r in db.execute("SELECT identifier FROM entity_identifiers WHERE identifier LIKE '%client.com' AND identifier LIKE 'email:%'")],
                             ['email:new@client.com'])

    def test_delete_permanently_takes_an_identifier_of_theirs_the_graph_no_longer_had(self):
        self.ann_on_two_channels()
        self.build()
        with self.store.connect() as db:
            db.execute("UPDATE events SET deleted=1 WHERE kind='slack.message'")
        self.build(NOW + dt.timedelta(hours=1))
        self.assertIn(ANN_SLACK, self.open_rows())
        self.app.delete_person(ANN, workspace=Path(self.temp.name) / 'workspace')
        self.assertEqual(self.named('U0ANN') + self.named('ann@client.com'), [])


class WorkFleetRemoval(unittest.TestCase):
    """Leaving a Work Fleet takes the entities its account brought in; a person from a personal account keeps their id."""

    def test_nothing_of_the_company_is_left_and_personal_ids_stay(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        path = Path(temp.name) / 'events.sqlite'
        store = machine_main.Store(path)
        config = {'database': str(path), 'entity_ids': True, 'accounts': [{'id': 'work', 'service': 'gmail', 'email': 'sam@acme.com'},
                                                                           {'id': 'home', 'service': 'gmail', 'email': 'sam@home.example'}]}
        recent = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=2)
        for n, (account, sender, to) in enumerate((('work', 'Lee Parker <lee@globex.com>', 'sam@acme.com'), ('home', 'Pat Doe <pat@friends.example>', 'sam@home.example'))):
            store.commit_page(account, {}, [{'account_id': account, 'source_id': f'src-{n}', 'kind': 'gmail.message', 'occurred_at': recent.isoformat(),
                                             'title': 'Note', 'body': 'Hello', 'deleted': False, 'metadata': {'from': sender, 'to': to, 'message-id': f'<{n}@x>'}}])
        with store.connect() as db:
            db.isolation_level = None
            graph.build(db, config, dt.datetime.now(dt.timezone.utc).isoformat())
            before = dict(db.execute('SELECT identifier,entity_id FROM entity_identifiers').fetchall())
        self.assertEqual(set(before), {'email:lee@globex.com', 'org:globex.com', 'email:pat@friends.example', 'org:friends.example'})
        work_removal.purge(config, ['work'], store)
        with store.connect() as db:
            after = dict(db.execute('SELECT identifier,entity_id FROM entity_identifiers').fetchall())
            self.assertEqual(after, {k: v for k, v in before.items() if 'friends' in k})
            self.assertEqual({r[0] for r in db.execute('SELECT id FROM entities')}, set(after.values()))
            self.assertEqual({r[0] for r in db.execute('SELECT entity_id FROM graph_nodes WHERE entity_id IS NOT NULL')}, set(after.values()))


class NamesCarryIds(Base):
    """A promise, a fact and a to-do carry the entity of who they name, next to the name, set once."""
    BO = 'email:bo@client.com'

    def seed(self):
        """Ann and Bo of one organization, and an Ann elsewhere; promises, facts and to-dos that name them or nobody."""
        self.add(tg.mail(4, 'Ann Example <ann@client.com>', 'sam@acme.com'), tg.mail(3, 'Bo Baker <bo@client.com>', 'sam@acme.com'),
                 tg.mail(2, 'Ann Other <ann@elsewhere.example>', 'sam@acme.com'))
        stamp = NOW.isoformat()
        with self.store.connect() as db:
            ann, bo, other = [r[0] for r in db.execute('SELECT id FROM events ORDER BY id')]
            for who, event in (('Ann Example', ann), ('bo@client.com', bo), ('Ann', other), ('The supplier', ann)):
                db.execute("INSERT INTO promises(direction,who,what,check_at,event_id,account_id,status,created_at,updated_at) VALUES('theirs',?,'send the plan',?,?,'work','open',?,?)",
                           (who, stamp, event, stamp, stamp))
            for n, about in enumerate((ANN, 'org:client.com', 'project:1'), 1):
                db.execute("INSERT INTO facts(id,text,decision_id,created_at) VALUES(?,?,'d1',?)", (n, f'Note {n}', stamp))
                db.execute("INSERT INTO fact_about(fact_id,node_id,by,created_at) VALUES(?,?,'review',?)", (n, about, stamp))
            for n, org in enumerate(('org:client.com', '', None), 1):
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at,org) VALUES(?,?,'Reply','','[]','[\"work\"]',?,?)", (f's{n}', f'k{n}', stamp, org))
            crm.ensure(db)
            for node in (self.BO, 'project:1'):
                crm.change(db, node, 'owner', None, 'me', stamp)

    def carried(self):
        with self.store.connect() as db:
            return {'promises': dict(db.execute('SELECT who,entity_id FROM promises').fetchall()),
                    'facts': dict(db.execute('SELECT node_id,entity_id FROM fact_about').fetchall()),
                    'todos': dict(db.execute('SELECT id,org_entity_id FROM suggestions').fetchall()),
                    'history': dict(db.execute('SELECT node_id,entity_id FROM record_changes').fetchall())}

    def test_each_gets_the_entity_of_who_it_names_and_nothing_is_guessed(self):
        self.seed()
        first = self.build()['entities']
        ann, bo, org = self.entity(ANN), self.entity(self.BO), self.entity('org:client.com')
        self.assertEqual(self.carried(), {'promises': {'Ann Example': ann, 'bo@client.com': bo, 'Ann': None, 'The supplier': None},  # a first name, a role: none
                                         'facts': {ANN: ann, 'org:client.com': org, 'project:1': None},  # a project has no entity
                                         'todos': {'s1': org, 's2': None, 's3': None},
                                         'history': {self.BO: bo, 'project:1': None}})
        self.assertEqual(first['linked'], 6)
        again = self.build(NOW + dt.timedelta(hours=1))['entities']
        self.assertEqual((again['linked'], again['new']), (0, 0))

    def test_a_name_that_changes_gets_the_id_of_the_new_name(self):
        """Whoever rewrites the name, its id is cleared with it and the next build sets the new one's."""
        self.seed()
        self.build()
        ann, bo = self.entity(ANN), self.entity(self.BO)
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET org=NULL WHERE id='s1'")
            db.execute("UPDATE promises SET who='The client' WHERE who='Ann Example'")
            db.execute("UPDATE promises SET who='Bo Baker' WHERE who='bo@client.com'")
            db.execute("UPDATE fact_about SET created_at=? WHERE node_id=?", (NOW.isoformat(), ANN))  # another column: the id stays
        self.assertEqual(self.carried()['promises'], {'The client': None, 'Bo Baker': None, 'Ann': None, 'The supplier': None})
        self.assertEqual((self.carried()['todos']['s1'], self.carried()['facts'][ANN]), (None, ann))
        self.build(NOW + dt.timedelta(hours=1))
        self.assertEqual(self.carried()['promises'], {'The client': None, 'Bo Baker': bo, 'Ann': None, 'The supplier': None})
        self.assertEqual(self.carried()['todos']['s1'], None)

    def test_an_id_is_set_once_and_a_join_says_where_it_went(self):
        self.ann_on_two_channels()
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE kind='slack.message'").fetchone()[0]
            db.execute("INSERT INTO promises(direction,who,what,check_at,event_id,account_id,status,created_at,updated_at) VALUES('theirs','Ann Example','call back',?,?,'slack','open',?,?)",
                       (NOW.isoformat(), event, NOW.isoformat(), NOW.isoformat()))
        with mock.patch.object(graph_joins.Keys, 'proofs', lambda *args, **kwargs: []):
            self.build()  # two people for now: the promise is the Slack one's
        was = self.open_rows()
        self.assertEqual(self.carried()['promises'], {'Ann Example': was[ANN_SLACK]})
        self.build(NOW + dt.timedelta(hours=1))  # they are one: the id on the promise is not re-pointed, the join is on record
        kept, gone = self.entity(ANN), (set(was.values()) - set(self.open_rows().values())).pop()
        self.assertEqual(self.carried()['promises'], {'Ann Example': was[ANN_SLACK]})
        self.assertEqual([a[:3] for a in self.assertions()], [('join', kept, gone)])
        self.assertIn(was[ANN_SLACK], (kept, gone))
        with self.store.connect() as db:  # and the Store's own function never replaces one
            core.entity_link(db, 'promises', [('e-other', r[0]) for r in db.execute('SELECT id FROM promises')])
        self.assertEqual(self.carried()['promises'], {'Ann Example': was[ANN_SLACK]})

    def test_whose_runs_fixed_sql_on_the_column_entity_refs_names(self):
        """graph_promises.whose takes no SQL text: its unlinked query names the promises column core.ENTITY_REFS lists,
        and a string passed in only switches to it."""
        from machine.store import graph_promises
        self.assertIn(('promises', 'who', 'entity_id'), core.ENTITY_REFS)
        self.assertTrue(graph_promises.UNLINKED_SQL.endswith(' AND p.entity_id IS NULL'))
        self.seed()
        self.build()
        with self.store.connect() as db:
            linked = graph_promises.whose(db)
            self.assertTrue(linked)
            self.assertEqual(graph_promises.whose(db, unlinked=True), {})  # the build set every id it could
            self.assertEqual(graph_promises.whose(db, "1) OR 1=1 --"), {})
            self.assertEqual(db.execute('SELECT count(*) FROM promises').fetchone()[0], 4)

    def test_delete_permanently_clears_their_id_from_every_row_that_stays(self):
        self.seed()
        self.build()
        ann, bo = self.entity(ANN), self.entity(self.BO)
        self.app.delete_person(ANN, workspace=Path(self.temp.name) / 'workspace')
        with self.store.connect() as db:
            for table, _, column in core.ENTITY_REFS:
                self.assertNotIn(ann, [r[0] for r in db.execute(f'SELECT {column} FROM {table}')], table)
            self.assertEqual([r[0] for r in db.execute("SELECT entity_id FROM promises WHERE who='bo@client.com'")], [bo])  # someone else's stays
        self.build(NOW + dt.timedelta(hours=1))
        self.assertNotIn(ann, [v for part in self.carried().values() for v in part.values()])


class ProjectsCarryIds(Base):
    """A to-do's project, kept by name, carries the project's own id next to it: the same through a rename, the other
    one's after a merge, gone with the project."""

    def projects(self):
        with self.store.connect() as db:
            return dict(db.execute('SELECT id,project_id FROM suggestions ORDER BY id').fetchall())

    def test_a_project_keeps_its_id_through_a_rename_and_a_merge_or_a_delete_says_where_it_went(self):
        self.add(tg.mail(2, 'Ann Example <ann@client.com>', 'sam@acme.com'))
        self.build()
        stamp = NOW.isoformat()
        with self.store.connect() as db:
            launch, audit = (db.execute('INSERT INTO projects(name,created_at) VALUES(?,?)', (name, stamp)).lastrowid for name in ('Launch', 'Audit'))
            for n, project in enumerate(('launch', 'Audit', 'Not a project', None), 1):  # any case, as the to-do's own view reads it
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at,project) VALUES(?,?,'Reply','','[]','[]',?,?)",
                           (f't{n}', f'k{n}', stamp, project))
        self.assertEqual(self.build(NOW + dt.timedelta(hours=1))['entities']['linked'], 2)
        self.assertEqual(self.projects(), {'t1': launch, 't2': audit, 't3': None, 't4': None})
        self.assertEqual(self.build(NOW + dt.timedelta(hours=2))['entities']['linked'], 0)  # set once
        with self.store.connect() as db:
            graph.rename(db, f'project:{launch}', 'Go live', stamp)  # the to-dos follow by name: the id is cleared, then set again
            self.assertEqual(tuple(db.execute("SELECT project,project_id FROM suggestions WHERE id='t1'").fetchone()), ('Go live', None))
        self.build(NOW + dt.timedelta(hours=3))
        self.assertEqual(self.projects()['t1'], launch)
        with self.store.connect() as db:
            graph.label(db, [db.execute('SELECT id FROM events').fetchone()[0]], 'Audit', 'owner', stamp)
            with self.assertRaisesRegex(ValueError, 'called “Audit” already'):  # another's name is refused
                graph.rename(db, f'project:{launch}', 'audit', stamp)
            db.execute("UPDATE suggestions SET project='Audit',project_id=NULL WHERE id='t1'")  # as a merge moves it
            with self.assertRaises(KeyError):
                core.entity_link(db, 'suggestions', [(1, 't1')], 'title')  # only a listed column takes an id
        self.build(NOW + dt.timedelta(hours=4))
        self.assertEqual(self.projects(), {'t1': audit, 't2': audit, 't3': None, 't4': None})
        with self.store.connect() as db:
            graph.delete_project(db, f'project:{audit}')
        self.assertEqual(self.projects(), {'t1': None, 't2': None, 't3': None, 't4': None})  # at once, not at the next build
        with self.store.connect() as db:
            again = db.execute("INSERT INTO projects(name,created_at) VALUES('Not a project',?)", (stamp,)).lastrowid
        self.build(NOW + dt.timedelta(hours=5))
        self.assertEqual(self.projects(), {'t1': None, 't2': None, 't3': again, 't4': None})

    def test_off_a_rename_and_a_delete_work_as_before(self):
        self.add(tg.mail(2, 'Ann Example <ann@client.com>', 'sam@acme.com'))
        self.build(entity_ids=False)
        with self.store.connect() as db:
            project = db.execute("INSERT INTO projects(name,created_at) VALUES('Launch',?)", (NOW.isoformat(),)).lastrowid
            graph.rename(db, f'project:{project}', 'Go live', NOW.isoformat())
            self.assertEqual(graph.delete_project(db, f'project:{project}'), {'deleted': 'Go live'})
            self.assertNotIn('project_id', [r[1] for r in db.execute('PRAGMA table_info(suggestions)')])


class KnownPersonallyToo(unittest.TestCase):
    """Work Fleet removal: someone first seen through the work account who also writes to a personal one keeps their
    id; what only the company's signals had is gone, and nothing is kept back after the rebuild."""

    def test_their_id_stays_and_the_company_only_ones_go(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        path = Path(temp.name) / 'events.sqlite'
        store = machine_main.Store(path)
        config = {'database': str(path), 'entity_ids': True, 'accounts': [{'id': 'work', 'service': 'gmail', 'email': 'sam@acme.com'},
                                                                           {'id': 'home', 'service': 'gmail', 'email': 'sam@home.example'}]}
        day = lambda days: (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)).isoformat()
        for n, (account, days, sender, to) in enumerate((('work', 9, 'Pat Doe <pat@friends.example>', 'sam@acme.com'),  # Pat wrote to the work address first
                                                         ('work', 8, 'Lee Parker <lee@globex.com>', 'sam@acme.com'),
                                                         ('home', 2, 'Pat Doe <pat@friends.example>', 'sam@home.example'))):
            store.commit_page(account, {}, [{'account_id': account, 'source_id': f'src-{n}', 'kind': 'gmail.message', 'occurred_at': day(days),
                                             'title': 'Note', 'body': 'Hello', 'deleted': False, 'metadata': {'from': sender, 'to': to, 'message-id': f'<{n}@x>'}}])
        pat = 'email:pat@friends.example'
        with store.connect() as db:
            db.execute("INSERT INTO facts(id,text,decision_id,created_at) VALUES(1,'Likes tea','d1',?)", (day(1),))
            db.execute("INSERT INTO fact_about(fact_id,node_id,by,created_at) VALUES(1,?,'owner',?)", (pat, day(1)))
            db.commit()
            db.isolation_level = None
            graph.build(db, config, day(0))
            before = dict(db.execute('SELECT identifier,entity_id FROM entity_identifiers').fetchall())
            work = {r[0] for r in db.execute("SELECT id FROM events WHERE account_id='work'")}
            # the case this is about: Pat's rows hang on a work signal, which the removal's sweep takes
            self.assertTrue({r[0] for r in db.execute('SELECT event_id FROM entity_identifiers WHERE identifier IN (?,?)', (pat, 'org:friends.example'))} <= work)
        work_removal.purge(config, ['work'], store)
        with store.connect() as db:
            after = dict(db.execute('SELECT identifier,entity_id FROM entity_identifiers').fetchall())
            self.assertEqual(after, {k: v for k, v in before.items() if 'friends' in k})
            self.assertEqual(len(after), 2)
            self.assertEqual({r[0] for r in db.execute('SELECT id FROM entities')}, set(after.values()))
            self.assertEqual(db.execute('SELECT entity_id FROM fact_about').fetchall()[0][0], before[pat])  # and what carried it still does
            self.assertFalse({r[0] for r in db.execute('SELECT event_id FROM entity_identifiers')} & work)
            self.assertEqual(db.execute('SELECT count(*) FROM entity_returns').fetchone()[0], 0)  # claimed or not, nothing is kept back
            for table in NEW_TABLES:
                self.assertFalse([r for r in db.execute(f'SELECT * FROM {table}') if 'globex' in repr(tuple(r))], table)

    def test_what_is_kept_until_the_rebuild_is_a_hash_and_not_with_the_flag_off(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        nodes = [('email:lee@globex.com', 'person', 'x', 1.0, None, 1, None, 0, None, json.dumps({'identifiers': ['email:lee@globex.com']}))]
        with store.connect() as db:
            entities.assign(db, nodes, NOW.isoformat(), signals={'email:lee@globex.com': {7}})
            entity = db.execute('SELECT entity_id FROM entity_identifiers').fetchone()[0]
            self.assertEqual(entities.leaving(db, {7}, {}, NOW.isoformat()), 0)
            self.assertEqual(entities.leaving(db, {8}, {'entity_ids': True}, NOW.isoformat()), 0)  # not a row that goes
            self.assertEqual(entities.leaving(db, {7}, {'entity_ids': True}, NOW.isoformat()), 1)
            self.assertEqual(entities.leaving(db, {7}, {'entity_ids': True}, NOW.isoformat()), 1)  # asked twice (a removal that settles): one line
            kept = [tuple(r) for r in db.execute('SELECT * FROM entity_returns')]
            self.assertEqual(len(kept), 1)
            self.assertNotIn('globex', repr(kept))
            db.execute('DELETE FROM entity_identifiers WHERE event_id=7')  # the sweep
            entities.assign(db, [], NOW.isoformat())  # the rebuild no longer has them: nothing comes back, nothing is kept
            self.assertEqual([db.execute(f'SELECT count(*) FROM {t}').fetchone()[0] for t in NEW_TABLES], [0, 0, 0, 0])
            self.assertFalse(db.execute('SELECT 1 FROM entities WHERE id=?', (entity,)).fetchone())


class Bounded(Base):
    def test_a_join_and_a_split_in_one_build_and_an_identifier_two_nodes_claim(self):
        """assign by itself, on hand-made nodes: every case leaves one open row per identifier and names its reason."""
        def person(node, *more):
            return (node, 'person', 'x', 1.0, None, 1, None, 0, None, json.dumps({'identifiers': [node, *more]}))
        at = lambda hour: (NOW + dt.timedelta(hours=hour)).isoformat()
        with self.store.connect() as db:
            entities.assign(db, [person('email:a@x.example', 'wa:1'), person('email:b@x.example', 'wa:2')], at(0))
            was = dict(db.execute('SELECT identifier,entity_id FROM entity_identifiers').fetchall())
            # a and b turn out to be one, while a's number is someone else's now, and two nodes list wa:2
            nodes = [person('email:a@x.example', 'email:b@x.example', 'wa:2'), person('wa:1'), person('wa:2')]
            done = entities.assign(db, nodes, at(1), joined={'email:a@x.example': [('email:a@x.example', 'email:b@x.example', 'thread')]})
            self.assertEqual((done['joins'], done['splits'], done['new']), (1, 1, 1))
            now = dict(db.execute('SELECT identifier,entity_id FROM entity_identifiers WHERE valid_to IS NULL').fetchall())
            a, b = was['email:a@x.example'], was['email:b@x.example']
            self.assertEqual({k: now[k] for k in ('email:a@x.example', 'email:b@x.example', 'wa:2')}, dict.fromkeys(('email:a@x.example', 'email:b@x.example', 'wa:2'), a))
            self.assertNotIn(now['wa:1'], (a, b))
            self.assertEqual([tuple(r) for r in db.execute('SELECT change,entity_id,other_id,basis,said_by FROM entity_assertions ORDER BY id')],
                             [('join', a, b, 'thread', 'machine'), ('split', a, now['wa:1'], 'no_join', 'machine')])
            self.assertEqual(db.execute('SELECT count(*) FROM entity_identifiers WHERE valid_to IS NULL').fetchone()[0], 4)
            again = entities.assign(db, nodes, at(2))
            self.assertEqual((again['joins'], again['splits'], again['new']), (0, 0, 0))
            self.assertEqual(db.execute('SELECT count(*) FROM entity_identifiers').fetchone()[0], 4 + 3)  # three moved: a row closed, a row opened


if __name__ == '__main__':
    unittest.main()
