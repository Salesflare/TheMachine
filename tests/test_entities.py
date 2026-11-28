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

import crm
import graph
import graph_joins
import machine.main as machine_main
from machine.store import entities
import shared_graph
import work_removal

NOW = tg.NOW
ANN, ANN_SLACK = 'email:ann@client.com', 'slack:U0ANN'
NEW_TABLES = ('entities', 'entity_identifiers', 'entity_assertions')
# what a build writes about itself, not about the Graph: how long it took, and the counters its own writes move
BOOKKEEPING = ('graph_state', 'graph_edits', 'data_stamps', 'sqlite_sequence')


def slack(days_ago, user):
    n = next(tg.counter)
    return {'account_id': 'slack', 'source_id': f's{n}', 'kind': 'slack.message', 'occurred_at': tg.at(days_ago), 'title': f'#DM {user}: hi', 'body': 'hi',
            'deleted': False, 'metadata': {'conversation_type': 'dm', 'channel_name': f'DM {user}', 'user_id': user, 'channel_id': 'D' + user}}


def dump(db, skip=()):
    """Every table's rows but the new ones and the build's own bookkeeping, graph_nodes without entity_id."""
    out = {}
    for (table,) in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND sql NOT LIKE 'CREATE VIRTUAL%' ORDER BY name").fetchall():
        if table in NEW_TABLES or table in BOOKKEEPING or table in skip or table.startswith('event_search'):
            continue
        columns = [r[1] for r in db.execute(f'PRAGMA table_info("{table}")') if (table, r[1]) != ('graph_nodes', 'entity_id')]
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
        """One person by the same full name on mail and on Slack: joined by the name rule."""
        self.add(tg.mail(2, 'Ann Example <ann@client.com>', 'sam@acme.com'), slack(1, 'U0ANN'))
        self.store.remember_name(ANN_SLACK, 'Ann Example', None)


class FlagOff(Base):
    def test_off_by_default_a_build_makes_no_table_and_no_column(self):
        self.add(tg.mail(2, 'Ann Example <ann@client.com>', 'sam@acme.com'))
        for config in ({'entity_ids': None}, {'entity_ids': False}, {'entity_ids': 'yes'}):
            self.assertNotIn('entities', self.build(**config))
        with self.store.connect() as db:
            self.assertFalse(db.execute("SELECT name FROM sqlite_master WHERE name LIKE 'entit%'").fetchall())
            self.assertNotIn('entity_id', [r[1] for r in db.execute('PRAGMA table_info(graph_nodes)')])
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
                             {ANN: 'seen', ANN_SLACK: 'name', 'email:bo@globex.com': 'seen', 'org:client.com': 'seen', 'org:globex.com': 'seen'})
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
    def without_the_name_rule(self):
        return mock.patch.object(graph_joins.Keys, 'join_names', lambda *args, **kwargs: None)

    def test_a_new_join_rule_is_one_logged_assertion_and_nothing_is_repointed_in_place(self):
        self.ann_on_two_channels()
        with self.without_the_name_rule():
            self.build()
        two = self.open_rows()
        self.assertNotEqual(two[ANN], two[ANN_SLACK])
        self.build(NOW + dt.timedelta(hours=1))  # the rule joins them now
        one = self.open_rows()
        self.assertEqual(one[ANN], two[ANN])  # the older entity stays
        self.assertEqual(one[ANN_SLACK], two[ANN])
        self.assertEqual(self.assertions(), [('join', two[ANN], two[ANN_SLACK], 'name', 'machine')])
        with self.store.connect() as db:
            history = [tuple(r) for r in db.execute('SELECT entity_id,valid_from,valid_to,basis,assertion_id FROM entity_identifiers WHERE identifier=? ORDER BY id', (ANN_SLACK,))]
            self.assertEqual(db.execute('SELECT count(*) FROM entities').fetchone()[0], 3)  # the one that went is still there, with its history
        later = (NOW + dt.timedelta(hours=1)).isoformat()
        self.assertEqual(history, [(two[ANN_SLACK], NOW.isoformat(), later, 'seen', None), (two[ANN], later, None, 'name', 1)])
        self.build(NOW + dt.timedelta(hours=2))
        self.assertEqual(len(self.assertions()), 1)

    def test_a_dropped_join_rule_is_one_split_and_coming_back_gives_the_old_id(self):
        self.ann_on_two_channels()
        with self.without_the_name_rule():
            self.build()
        two = self.open_rows()
        self.build(NOW + dt.timedelta(hours=1))
        with self.without_the_name_rule():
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
        with self.store.connect() as db:  # Keep private went to both parts, as before (graph_joins.keep_private): by node, not by entity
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
        with mock.patch.object(graph_joins.Keys, 'join_names', lambda *args, **kwargs: None):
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
