"""Earlier readings of a signal (machine/store/event_versions.py): a change at the source keeps the reading it
replaces, in the same transaction; the same content again and a replayed page add nothing; A, B, A stays three
readings in order; first_seen_at never moves and is never made up for an older row; only named ephemeral kinds have a
cap, with a marker for what was dropped. Deletion wins: every way an event or its text goes takes the earlier readings'
text along (DeletionReach, one row per way). Nothing else reads the table. Temporary stores with made-up data."""
import hashlib
import json
import re
import sqlite3
import tempfile
import unittest
from pathlib import Path

import test_graph as tg
from pinned import pinned

ROOT = Path(__file__).parent.parent
import machine.main as machine_main  # noqa: E402
from machine import work_removal  # noqa: E402
from machine.export import inventory  # noqa: E402
from machine.owner_error import OwnerError  # noqa: E402
from machine.store import event_versions  # noqa: E402
from machine.store import events as events_store  # noqa: E402
from machine.text import encoded  # noqa: E402

START = '2026-11-02T09:00:00+00:00'
CANARY = 'quartzzebra'  # in every earlier reading of the event a test deletes: title, text and metadata


def chat(source, text, account='home', title='Sam Doe', **meta):
    return {'account_id': account, 'source_id': source, 'kind': 'telegram.message', 'occurred_at': START, 'title': title,
            'body': text, 'metadata': {'chat_id': 'c1', 'from': 'Sam Doe', 'edited': True, **meta}, 'deleted': False}


class Base(unittest.TestCase):
    protect = None

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dir = Path(temp.name)
        self.store = machine_main.Store(self.dir / 'events.sqlite', protect=self.protect)
        clock = pinned(START)
        self.pin = clock.__enter__()
        self.addCleanup(clock.__exit__, None, None, None)

    def commit(self, *events, **more):
        """Each event as a sync page of its own, a minute apart."""
        for event in events:
            self.pin.move(minutes=1)
            self.store.commit_page(event['account_id'], {'cursor': str(self.pin.at)}, [event], **more)

    def event_id(self, source):
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (source,)).fetchone()[0]

    def readings(self, source):
        with self.store.connect() as db:
            return event_versions.readings(db, self.event_id(source))

    def kept(self):
        """Every stored earlier reading, opened, as text."""
        with self.store.connect() as db:
            return json.dumps([list(map(str, r)) for r in db.execute('SELECT * FROM event_versions ORDER BY event_id,version')])


class Readings(Base):
    def test_three_changes_keep_three_readings_and_the_first_seen_time(self):
        self.commit(chat('m1', 'one'), chat('m1', 'two'), chat('m1', 'three'), chat('m1', 'four'))
        rows = self.readings('m1')
        self.assertEqual([(r['version'], r['body'], r['current']) for r in rows],
                         [(1, 'one', False), (2, 'two', False), (3, 'three', False), (4, 'four', True)])
        # each reading: seen when it came, replaced when the next one did
        self.assertEqual([r['seen_at'][11:16] for r in rows], ['09:01', '09:02', '09:03', '09:04'])
        self.assertEqual([(r['replaced_at'] or '')[11:16] for r in rows], ['09:02', '09:03', '09:04', ''])
        self.assertEqual(json.loads(rows[0]['metadata'])['from'], 'Sam Doe')
        with self.store.connect() as db:
            row = db.execute("SELECT first_seen_at,ingested_at,version FROM events WHERE source_id='m1'").fetchone()
        self.assertEqual((row['first_seen_at'][11:16], row['ingested_at'][11:16]), ('09:01', '09:04'))
        self.assertEqual(event_versions.first_seen(row), row['first_seen_at'])

    def test_a_then_b_then_a_keeps_all_three_in_order(self):
        self.commit(chat('m1', 'Friday works'), chat('m1', 'Thursday works'), chat('m1', 'Friday works'))
        self.assertEqual([r['body'] for r in self.readings('m1')], ['Friday works', 'Thursday works', 'Friday works'])

    def test_the_same_content_and_a_replayed_page_add_nothing(self):
        self.commit(chat('m1', 'one'), chat('m1', 'two'))
        before = self.kept()
        self.commit(chat('m1', 'two'), chat('m1', 'two'))  # read again, nothing changed
        self.assertEqual(self.kept(), before)
        self.assertEqual(len(self.readings('m1')), 2)
        with self.store.connect() as db:  # the copy itself, asked twice for the same reading: once
            event_versions.keep(db, self.event_id('m1'), START)
            event_versions.keep(db, self.event_id('m1'), START)
            self.assertEqual(db.execute('SELECT count(*) FROM event_versions').fetchone()[0], 2)
            db.execute("DELETE FROM event_versions WHERE version=2")

    def test_a_calendars_updated_stamp_alone_is_no_new_reading(self):
        def meeting(updated, title='Planning'):
            return {'account_id': 'cal', 'source_id': 'e1', 'kind': 'calendar.event', 'occurred_at': START, 'title': title, 'body': 'Agenda',
                    'metadata': {'start': {'dateTime': START}, 'end_at': '2026-11-02T10:00:00+00:00', 'updated': updated, 'status': 'confirmed'},
                    'deleted': False}

        def row():
            with self.store.connect() as db:
                r = dict(db.execute("SELECT version,content_hash,metadata FROM events WHERE source_id='e1'").fetchone())
            return r['version'], r['content_hash'], json.loads(r['metadata'])['updated']
        self.commit(meeting('2026-11-01T08:00:00Z'))
        now_hash = row()[1]
        # a row from before this rule: its hash still counts the stamp it came with
        old_hash = hashlib.sha256(encoded(meeting('2026-11-01T08:00:00Z')).encode()).hexdigest()
        with self.store.connect() as db:
            db.execute("UPDATE events SET content_hash=? WHERE source_id='e1'", (old_hash,))  # not a version: the fixture's older hash
        for stamp in ('2026-11-01T08:00:00Z', '2026-11-01T09:00:00Z', '2026-11-01T10:00:00Z', None):
            self.commit(meeting(stamp))
            self.assertEqual(row(), (1, now_hash, stamp))  # the same reading, its stamp kept up to date
        self.commit(meeting('2026-11-01T11:00:00Z', title='Planning, moved'))
        self.assertEqual([r['title'] for r in self.readings('e1')], ['Planning', 'Planning, moved'])

    def test_a_change_to_a_calendar_event_from_before_that_rule_is_still_a_reading(self):
        event = {'account_id': 'cal', 'source_id': 'e1', 'kind': 'calendar.event', 'occurred_at': START, 'title': 'Planning', 'body': 'Agenda',
                 'metadata': {'updated': '2026-11-01T08:00:00Z'}, 'deleted': False}
        self.commit(event)
        with self.store.connect() as db:  # not a version: the fixture's older hash
            db.execute("UPDATE events SET content_hash=?", (hashlib.sha256(encoded(event).encode()).hexdigest(),))
        self.commit({**event, 'body': 'Another agenda', 'metadata': {'updated': '2026-11-01T09:00:00Z'}})
        self.assertEqual([r['body'] for r in self.readings('e1')], ['Agenda', 'Another agenda'])

    def test_a_page_that_fails_keeps_neither_the_reading_nor_the_change(self):
        self.commit(chat('m1', 'one'))
        with self.assertRaises(OwnerError):  # the second event belongs to another account: the whole page is refused
            self.store.commit_page('home', {'cursor': 'x'}, [chat('m1', 'two'), chat('m2', 'other', account='work')])
        self.assertEqual([(r['version'], r['body']) for r in self.readings('m1')], [(1, 'one')])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM event_versions').fetchone()[0], 0)
        self.commit(chat('m1', 'two'))  # the page again, whole: one reading kept
        self.assertEqual([r['body'] for r in self.readings('m1')], ['one', 'two'])

    def test_turned_off_keeps_no_new_reading_and_still_clears(self):
        self.commit(chat('m1', 'one'), chat('m1', CANARY))
        self.store.config = {'keep_versions': False}
        self.assertFalse(event_versions.keeps(self.store.config))
        self.assertTrue(event_versions.keeps({}) and event_versions.keeps(None) and event_versions.keeps({'keep_versions': True}))
        self.commit(chat('m1', 'three'), chat('m1', 'four'))
        self.assertEqual([r['body'] for r in self.readings('m1')], ['one', 'four'])
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT first_seen_at FROM events WHERE source_id='m1'").fetchone()[0][11:16], '09:01')
        self.commit({**chat('m1', ''), 'deleted': True})  # deleted at its source: what was kept before is cleared all the same
        self.assertEqual([(r['body'], r['state']) for r in self.readings('m1')], [('', 'cleared'), ('', 'kept')])

    def test_an_older_row_gets_its_first_seen_time_only_when_it_is_provable(self):
        digest = 'x' * 64
        with self.store.connect() as db:  # two rows from before the column: one never updated, one updated twice
            for source, version in (('never', 1), ('twice', 3)):
                db.execute('INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at,version) '
                           "VALUES('home',?,'telegram.message',?,'Sam Doe','old','{}',?,?,?)", (source, START, digest, '2026-10-01T08:00:00+00:00', version))
            rows = {r['source_id']: r for r in db.execute('SELECT source_id,first_seen_at,ingested_at,version FROM events')}
        self.assertEqual(event_versions.first_seen(rows['never']), '2026-10-01T08:00:00+00:00')
        self.assertIsNone(event_versions.first_seen(rows['twice']))  # its first time was overwritten long ago: unknown
        self.commit(chat('never', 'new'), chat('twice', 'new'))
        with self.store.connect() as db:
            rows = {r['source_id']: r for r in db.execute('SELECT source_id,first_seen_at,ingested_at,version FROM events')}
        self.assertEqual(rows['never']['first_seen_at'], '2026-10-01T08:00:00+00:00')  # taken along before it was lost
        self.assertIsNone(rows['twice']['first_seen_at'])
        self.assertIsNone(event_versions.first_seen(rows['twice']))
        self.assertEqual([r['seen_at'] for r in self.readings('twice')][0], '2026-10-01T08:00:00+00:00')  # when that reading came, which is known

    def test_first_seen_is_set_once(self):
        self.commit(chat('m1', 'one'))
        with self.assertRaises(sqlite3.IntegrityError):
            with self.store.connect() as db:
                db.execute("UPDATE events SET first_seen_at='2020-01-01T00:00:00+00:00' WHERE source_id='m1'")
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT first_seen_at FROM events WHERE source_id='m1'").fetchone()[0][11:16], '09:01')

    def test_only_ephemeral_kinds_are_capped_and_a_dropped_reading_leaves_a_marker(self):
        self.assertTrue(event_versions.ephemeral('android.notification') and event_versions.ephemeral('machine.system_log')
                        and event_versions.ephemeral('gateway.alert'))
        self.assertFalse(any(event_versions.ephemeral(k) for k in ('gmail.message', 'calendar.event', 'intercom.conversation', 'meeting.notes', 'telegram.message')))
        total = event_versions.EPHEMERAL_KEPT + 13
        for n in range(total):
            self.commit({**chat('log', f'Sync failed {n} times'), 'kind': 'machine.system_log'}, chat('m1', f'edit {n}'))
        durable, log = self.readings('m1'), self.readings('log')
        self.assertEqual([r['body'] for r in durable], [f'edit {n}' for n in range(total)])  # evidence: every one, no cap
        gap, rest = log[0], log[1:]
        self.assertEqual((gap['state'], gap['dropped'], gap['title'], gap['body'], gap['metadata'], gap['content_hash']), ('gap', 12, '', '', '{}', ''))
        self.assertEqual((gap['seen_at'][11:16], gap['version']), ('09:01', 12))  # from the first dropped reading on
        self.assertEqual([r['body'] for r in rest], [f'Sync failed {n} times' for n in range(12, total)])
        self.assertEqual(len(rest), event_versions.EPHEMERAL_KEPT + 1)  # the newest kept ones and the current reading

    def test_the_owners_meeting_notes_keep_what_they_said_before_and_removed_notes_keep_nothing(self):
        note = {'account_id': 'home', 'source_id': 'notes:1', 'kind': 'meeting.notes', 'occurred_at': START, 'title': 'Roadmap',
                'body': 'Budget is ' + CANARY, 'metadata': '{}', 'content_hash': 'a' * 64, 'ingested_at': START}
        with self.store.connect() as db:
            notes_id = self.store.save_meeting_notes(db, ('insert', note))['notes_id']
            self.store.save_meeting_notes(db, ('update', notes_id, {**note, 'body': 'Budget is approved', 'ingested_at': '2026-11-02T10:00:00+00:00'}))
            rows = event_versions.readings(db, notes_id)
            self.assertEqual([(r['body'], r['seen_at'][11:16]) for r in rows], [('Budget is ' + CANARY, '09:00'), ('Budget is approved', '10:00')])
            self.assertEqual(db.execute('SELECT first_seen_at FROM events WHERE id=?', (notes_id,)).fetchone()[0], START)
            self.store.save_meeting_notes(db, ('remove', notes_id))
        self.assertNotIn(CANARY, self.kept())


class SealedReadings(Readings):
    """The same with message protection on: an earlier reading is sealed like the event it came from."""
    protect = True

    def test_an_earlier_reading_is_sealed_at_rest(self):
        self.commit(chat('m1', 'Budget is ' + CANARY, title=CANARY, note=CANARY), chat('m1', 'two'))
        self.assertIn(CANARY, self.kept())  # the app reads it
        with sqlite3.connect(self.store.path) as raw:  # a connection without the key does not
            rows = raw.execute('SELECT title,body,metadata FROM event_versions').fetchall()
            guards = {r[0] for r in raw.execute("SELECT name FROM sqlite_master WHERE type='trigger' AND tbl_name='event_versions'")}
        self.assertEqual(len(rows), 1)
        self.assertTrue(all(type(r[0]) is bytes and type(r[1]) is bytes for r in rows))
        self.assertNotIn(CANARY, repr(rows))
        self.assertIn('"from":"Sam Doe"', rows[0][2])  # the same keys in the clear as on the event, the rest sealed
        self.assertEqual(guards, {f'mc_event_versions_{c}_{op}' for c in ('title', 'body', 'metadata') for op in ('insert', 'update')})
        self.assertNotIn(CANARY.encode(), Path(self.store.path).read_bytes() + Path(str(self.store.path) + '-wal').read_bytes())


class NotExposed(Base):
    def test_search_finds_only_the_current_reading(self):
        self.commit(chat('m1', 'the ' + CANARY + ' offer'), chat('m1', 'the final offer'))
        self.assertEqual(self.store.events(['home'], query=CANARY), [])
        self.assertEqual(len(self.store.events(['home'], query='final')), 1)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM event_search WHERE event_search MATCH ?', (CANARY,)).fetchone()[0], 0)

    def test_the_full_export_carries_it_and_the_portable_copy_does_not(self):
        # which files may name the table at all: tests/test_architecture.py (EarlierReadings)
        self.assertEqual(inventory.TABLES['event_versions'], 'messages')  # it moves with a full export of the owner's own Machine
        # the portable copy reads only numbers and times of earlier readings, never what they said
        reads = re.findall(r'SELECT ([^"\']*?) FROM event_versions', (ROOT / 'machine/export/knowledge.py').read_text())
        self.assertEqual(reads, ['event_id,version,seen_at,replaced_at,state'])


def earlier(source, account='home', **over):
    """An event with two earlier readings that carry CANARY in title, text and metadata, and a clean current one."""
    first = {**chat(source, 'Offer one ' + CANARY, account=account, title='Sam ' + CANARY, note=CANARY), **over}
    return [first, {**first, 'body': 'Offer two ' + CANARY}, {**first, 'title': 'Sam Doe', 'body': 'Final offer', 'metadata': {**first['metadata'], 'note': 'none'}}]


class DeletionReach(Base):
    """Every way an event, or what it said, leaves The Machine reaches its earlier readings. Each row seeds the same
    event with two earlier readings and runs one way out; a bystander's readings must stay."""

    def seed(self):
        self.commit(*earlier('gone'), *earlier('stays', title='Kim Roe'))
        self.assertEqual(self.kept().count(CANARY), 10)  # two earlier readings each: title, text and metadata, less the bystander's title

    def source_deleted(self):
        self.commit({**earlier('gone')[2], 'body': '', 'deleted': True})

    def tombstone(self):
        self.commit(self.store.tombstone('home', 'gone'))

    def disappearing(self):  # a chat message whose timer ran out: its mirror gives it without text
        self.commit({**chat('gone', '', revoked=False, no_content=True, disappearing=True), 'deleted': True})

    def excluded_by_rule(self):
        self.assertEqual(self.store.purge_excluded('home', [{'chats': ['c9']}]), 0)
        with self.store.connect() as db:
            db.execute("UPDATE events SET metadata=json_set(metadata,'$.chat_id','c9') WHERE source_id='gone'")
        self.assertEqual(self.store.purge_excluded('home', [{'chats': ['c9']}]), 1)

    def excluded_at_sync(self):
        self.store.commit_page('home', {'cursor': 'x'}, [], excluded_source_ids=['gone'])

    def work_fleet_removal(self):
        config = {'database': str(self.store.path), 'accounts': [{'id': 'home'}, {'id': 'other'}]}
        with self.store.connect() as db:
            db.execute("UPDATE events SET account_id='other' WHERE source_id!='gone'")
        self.assertEqual(work_removal.purge(config, ['home'], self.store)['events'], 1)

    def any_delete(self):  # a merged twin, a later feature: whatever deletes the event
        with self.store.connect() as db:
            db.execute("DELETE FROM events WHERE source_id='gone'")

    def forget_a_fact(self):  # Forget removes what was learned; the message stays, and so do its readings (checked below)
        with self.store.connect() as db:
            fact = db.execute("INSERT INTO facts(text,decision_id,created_at,kind) VALUES('Sam wants the final offer','note-1',?,'fact')", (START,)).lastrowid
        self.store.forget_fact(fact)

    WAYS = [  # (name, the way out, what is left of the event's earlier readings)
        ('deleted at its source', source_deleted, 'cleared'),
        ('a tombstone from the sync', tombstone, 'cleared'),
        ('a disappearing message', disappearing, 'cleared'),
        ("the owner's exclusion rule", excluded_by_rule, 'none'),
        ('excluded by the sync', excluded_at_sync, 'none'),
        ('Work Fleet removal', work_fleet_removal, 'none'),
        ('any other delete of the event', any_delete, 'none'),
        ('Forget, of a learned fact', forget_a_fact, 'kept'),
    ]

    def test_every_way_out_reaches_the_earlier_readings(self):
        for name, way, left in self.WAYS:
            with self.subTest(way=name):
                self.setUp()
                self.seed()
                gone = self.event_id('gone')
                way(self)
                with self.store.connect() as db:
                    rows = [dict(r) for r in db.execute('SELECT * FROM event_versions WHERE event_id=? ORDER BY version', (gone,))]
                    others = db.execute('SELECT count(*) FROM event_versions WHERE event_id!=?', (gone,)).fetchone()[0]
                    orphans = db.execute('SELECT count(*) FROM event_versions WHERE event_id NOT IN (SELECT id FROM events)').fetchone()[0]
                self.assertEqual((others, orphans), (2, 0))  # the bystander keeps its readings; none outlives its event
                if left == 'kept':
                    self.assertEqual([r['state'] for r in rows], ['kept', 'kept'])
                    continue
                self.assertNotIn(CANARY, json.dumps(rows, default=str))
                if left == 'none':
                    self.assertEqual(rows, [])
                else:  # times and version numbers stay, nothing that says what it was
                    self.assertEqual([(r['version'], r['state'], r['title'], r['body'], r['metadata'], r['content_hash']) for r in rows[:2]],
                                     [(1, 'cleared', '', '', '{}', ''), (2, 'cleared', '', '', '{}', '')])
                    self.assertTrue(all(r['seen_at'] and r['replaced_at'] for r in rows))

    def test_a_canceled_meeting_keeps_its_frame_and_loses_its_text(self):
        meeting = {'account_id': 'cal', 'source_id': 'ev1', 'kind': 'calendar.event', 'occurred_at': START, 'title': 'Roadmap review',
                   'body': 'Agenda: ' + CANARY, 'metadata': {'end_at': '2026-11-02T10:00:00+00:00', 'attendees': ['kim@acme.example']}, 'deleted': False}
        moved = {**meeting, 'occurred_at': '2026-11-03T09:00:00+00:00', 'metadata': {**meeting['metadata'], 'attendees': ['kim@acme.example', 'lee@acme.example']}}
        self.commit(meeting, moved)
        canceled = self.store.tombstone('cal', 'ev1')
        canceled['metadata']['status'] = 'cancelled'  # as machine/sources/calendar.py gives a canceled meeting
        self.commit(canceled)
        rows = self.readings('ev1')
        self.assertNotIn(CANARY, self.kept())
        self.assertEqual([(r['state'], r['title'], r['body'], r['occurred_at'][:10]) for r in rows[:2]],
                         [('text_cleared', 'Roadmap review', '', '2026-11-02'), ('text_cleared', 'Roadmap review', '', '2026-11-03')])
        self.assertEqual(json.loads(rows[0]['metadata'])['attendees'], ['kim@acme.example'])  # who was invited before it moved
        gone = self.store.tombstone('cal', 'ev1')
        gone['metadata']['removal_reason'] = 'absent_from_complete_window'  # then gone from the calendar: nothing stays
        gone['metadata'].pop('status')
        self.commit(gone)
        self.assertEqual({(r['state'], r['title'], r['metadata']) for r in self.readings('ev1')[:-1]}, {('cleared', '', '{}')})

    def test_account_deletion_has_no_other_file_to_find(self):
        self.seed()
        names = {p.name for p in self.dir.iterdir()}
        self.assertEqual(names - {'events.sqlite', 'events.sqlite-wal', 'events.sqlite-shm'}, set())  # the readings live in the database itself


class SealedDeletionReach(DeletionReach):
    protect = True

    def test_account_deletion_has_no_other_file_to_find(self):
        self.seed()
        self.assertEqual({p.name for p in self.dir.iterdir()} - {'events.sqlite', 'events.sqlite-wal', 'events.sqlite-shm', 'message-content.key'}, set())


class DeletePermanently(unittest.TestCase):
    """Delete permanently (graph.delete_person): the person's messages go with every earlier reading, and a later
    message from them is dropped at the sync, readings and all."""
    add = tg.Graph.add
    build = tg.Graph.build
    ids = tg.Graph.ids

    def setUp(self):
        tg.Graph.setUp(self)
        self.app.config = tg.CONFIG

    def test_their_messages_go_with_every_earlier_reading(self):
        lee = tg.mail(3, 'Lee Parker <lee@globex.example>', 'sam@acme.com', title='Quote')
        ann = tg.mail(2, 'Ann Doe <ann@hooli.example>', 'sam@acme.com', title='Planning')
        own = tg.mail(1, 'Sam <sam@acme.com>', 'Ann Doe <ann@hooli.example>', ('SENT',), title='Hi Ann')
        self.add({**lee, 'body': 'First ' + CANARY}, {**lee, 'body': 'Second ' + CANARY, 'metadata': {**lee['metadata'], 'labels': ['INBOX', 'DRAFT']}},
                 {**lee, 'body': 'Final'}, {**ann, 'body': 'One'}, {**ann, 'body': 'Two', 'metadata': {**ann['metadata'], 'labels': ['INBOX', 'DRAFT']}}, own)
        self.build()
        lee_id, ann_id = self.ids([lee['source_id'], ann['source_id']])
        with self.store.connect() as db:
            self.assertEqual(dict(db.execute('SELECT event_id,count(*) FROM event_versions GROUP BY 1').fetchall()), {lee_id: 2, ann_id: 1})
        self.app.delete_person('email:lee@globex.example', workspace=Path(self.temp.name) / 'workspace')
        with self.store.connect() as db:
            left = [list(map(str, r)) for r in db.execute('SELECT * FROM event_versions')]
            self.assertEqual({r[0] for r in db.execute('SELECT event_id FROM event_versions')}, {ann_id})
        self.assertNotIn(CANARY, json.dumps(left))
        self.assertNotIn('globex', json.dumps(left))
        self.add({**tg.mail(0, 'Lee Parker <lee@globex.example>', 'sam@acme.com', title='Again'), 'body': CANARY})  # never kept again
        with self.store.connect() as db:
            self.assertEqual({r[0] for r in db.execute('SELECT event_id FROM event_versions')}, {ann_id})
            self.assertEqual(db.execute("SELECT count(*) FROM events WHERE title='Again'").fetchone()[0], 0)


if __name__ == '__main__':
    unittest.main()
