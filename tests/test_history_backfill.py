"""History backfill: older messages and meetings kept to search and read, never as signals (machine/store/history.py,
machine/app/history.py). Every source is faked: no network, no wacli, no model."""
import threading
import datetime as dt
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).parent))
from seams import patch_everywhere  # noqa: E402

spec = importlib.util.spec_from_file_location('assistant_history', Path(__file__).parent.parent / 'assistant.py')
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
from machine.people import bounces  # noqa: E402
from machine.todos import check_now  # noqa: E402
from machine.search import embeddings  # noqa: E402
from machine.graph import core as graph  # noqa: E402
from machine.sources import ms_graph  # noqa: E402
from machine.store import graph_history  # noqa: E402
from machine.app import history as app_history  # noqa: E402
from machine.owner_error import OwnerError  # noqa: E402
from machine.sources import read_gaps  # noqa: E402
from machine.store import history  # noqa: E402

FREE_DISK = app_history.free_disk  # the real one: the tests below patch it out
FREE_MEMORY = app_history.free_memory

NOW = '2026-11-06T09:00:00+00:00'
WA = {'id': 'wa', 'service': 'whatsapp', 'store': '/nowhere', 'identity_sha256': 'x', 'boundary': 'personal:whatsapp'}
MAIL = {'id': 'work', 'service': 'gmail', 'email': 'owner@example.com', 'boundary': 'work:Example'}
CAL = {'id': 'cal', 'service': 'calendar', 'email': 'owner@example.com', 'boundary': 'work:Example'}


def wa_row(n, at, text='Hello'):
    return {'ChatJID': '3200000000@s.whatsapp.net', 'MsgID': f'SYNTHETIC-{n}', 'Timestamp': at, 'FromMe': False,
            'SenderJID': '3200000000@s.whatsapp.net', 'Text': text, 'ChatName': 'Sample chat'}


def mail(n, at, subject='Quarterly numbers', sender='Sam <sam@example.org>'):
    stamp = int(dt.datetime.fromisoformat(at).timestamp() * 1000)
    return {'id': f'm{n}', 'threadId': f't{n}', 'internalDate': str(stamp), 'labelIds': ['INBOX'],
            'payload': {'mimeType': 'text/plain', 'headers': [{'name': 'Subject', 'value': subject}, {'name': 'From', 'value': sender},
                                                              {'name': 'To', 'value': 'owner@example.com'}],
                        'body': {'data': a.base64.urlsafe_b64encode(b'Here are the numbers.').decode()}}}


class FakeWhatsApp:
    rows, reads = [], []

    def __init__(self, config, account):
        pass

    def read(self, command):
        FakeWhatsApp.reads.append(command)
        after, before = command[command.index('--after') + 1], command[command.index('--before') + 1]
        found = [r for r in FakeWhatsApp.rows if after < r['Timestamp'].replace('Z', '+00:00') < before]  # wacli leaves out both ends
        return {'messages': found or None}  # as wacli answers an empty window: "messages": null


class FakeGmail:
    pages, reads = {}, []

    def __init__(self, config, account):
        pass

    def profile(self):
        return {'emailAddress': 'owner@example.com', 'historyId': '1'}

    def get(self, resource, params=None):
        FakeGmail.reads.append((resource, dict(params or {})))
        if resource == 'messages':
            return FakeGmail.pages[(params or {}).get('pageToken')]
        return FakeGmail.messages[resource.split('/')[1]]


class FakeCalendar:
    items, reads = [], []

    def __init__(self, config, account):
        pass

    def profile(self):
        return {'id': 'owner@example.com', 'timeZone': 'UTC'}

    def get(self, method, params):
        FakeCalendar.reads.append(params)
        return {'items': FakeCalendar.items, 'nextSyncToken': 'x'}


class Base(unittest.TestCase):
    accounts = [WA]

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.store = a.Store(Path(self.tmp.name) / 'events.sqlite')
        clock = patch_everywhere(a, 'now', return_value=NOW); clock.start(); self.addCleanup(clock.stop)
        self.app = object.__new__(a.App); self.app.store = self.store
        self.app.config = {'accounts': list(self.accounts), 'database': str(self.store.path)}
        self.app.collector_resting = {x['id'] for x in self.accounts}
        self.app.HISTORY_SOURCES = {'whatsapp': (FakeWhatsApp, a.whatsapp_event), 'mail': (FakeGmail, a.message_event),
                                    'calendar': (FakeCalendar, a.calendar_event, a.calendar_title_excluded),
                                    'slack': (None, a.slack_event)}
        FakeWhatsApp.rows, FakeWhatsApp.reads, FakeGmail.reads, FakeCalendar.reads = [], [], [], []
        with self.store.connect() as db:  # each connection's own first week is in (OnboardingFirst tests one that isn't)
            db.executemany('INSERT INTO milestones(name,at) VALUES(?,?)', [('first_import:' + i, NOW) for i in ('wa', 'work', 'cal')])
        for x in [p for p in (mock.patch.object(app_history, 'free_disk', return_value=True),
                              mock.patch.object(app_history, 'free_memory', return_value=True))]:
            x.start(); self.addCleanup(x.stop)

    def first_look_over(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at,detail) VALUES('first_dig_done',?,'cards')", (NOW,))

    def rows(self, sql='SELECT source_id,history,version,analyzed_version FROM events ORDER BY source_id'):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute(sql)]


class HalfAnEmoji(Base):
    accounts = [MAIL]

    def test_a_text_cut_in_the_middle_of_an_emoji_is_kept_with_the_rest_of_its_page(self):
        half = a.message_event(MAIL, mail(1, '2026-11-05T10:00:00+00:00', 'Numbers \ud83d'))
        whole = a.message_event(MAIL, mail(2, '2026-11-05T11:00:00+00:00', 'Numbers \U0001f600'))
        for _ in range(2):  # read again: the same message, not an edit
            self.store.commit_page('work', {'cursor': 1}, [half, whole])
        self.assertEqual(self.rows('SELECT title,version FROM events ORDER BY source_id'), [('Numbers \ufffd', 1), ('Numbers \U0001f600', 1)])


class TheLine(Base):
    """History rows are stored reviewed and stay so; everything that makes signals skips them; search finds them."""

    def setUp(self):
        super().setUp()
        self.store.commit_page(MAIL['id'], {}, [a.message_event(MAIL, mail(1, '2026-11-05T10:00:00+00:00', 'Signal now'))])
        kept = self.store.commit_page(MAIL['id'], None, [a.message_event(MAIL, mail(2, '2026-03-02T10:00:00+00:00', 'Old numbers')),
                                                         a.message_event(MAIL, mail(1, '2026-11-05T10:00:00+00:00', 'Signal now'))],
                                      record_sync=False, history=True)
        self.assertEqual(kept, 1)  # the signal already here stays a signal, untouched
        with self.store.connect() as db:
            self.old, self.new = (db.execute('SELECT id FROM events WHERE source_id=?', (s,)).fetchone()[0] for s in ('m2', 'm1'))

    def test_history_is_reviewed_from_the_start_and_through_edits(self):
        self.assertEqual(self.rows(), [('m1', 0, 1, 0), ('m2', 1, 1, 1)])
        edited = a.message_event(MAIL, mail(2, '2026-03-02T10:00:00+00:00', 'Old numbers, relabeled'))
        self.store.commit_page(MAIL['id'], {}, [edited])  # the mailbox's own sync sees a label change on it
        self.assertEqual(self.rows(), [('m1', 0, 1, 0), ('m2', 1, 2, 2)])
        again = self.store.commit_page(MAIL['id'], None, [a.message_event(MAIL, mail(2, '2026-03-02T10:00:00+00:00', 'Other'))],
                                       record_sync=False, history=True)
        self.assertEqual(again, 0)  # a replayed page keeps nothing twice and never rewrites a row
        self.assertEqual(self.rows('SELECT title FROM events WHERE source_id=\'m2\''), [('Old numbers, relabeled',)])

    def test_no_review_first_look_or_new_count_sees_history(self):
        pending = self.store.events([MAIL['id']], pending=True, limit=100)
        self.assertEqual([r['id'] for r in pending], [self.new])
        with self.store.connect() as db:
            self.assertEqual(check_now.waiting(db, json.dumps([MAIL['id']])), 1)
            self.assertEqual(db.execute('SELECT count(*) FROM events WHERE analyzed_version=0').fetchone()[0], 1)  # the first look's own
        connector = next(c for c in self.store_status()['connectors'] if c['id'] == MAIL['id'])
        self.assertEqual(connector['signals_24h'], 1)  # history in today is no "new" signal

    def test_the_cards_total_counts_history_and_its_other_numbers_do_not(self):
        # The card said "1 message" beside "History: back to March 2026" while the Machine kept 2: its total is all of it
        with self.store.connect() as db:
            db.execute('UPDATE events SET ingested_at=? WHERE id=?', (NOW, self.old))  # history that came in today
        card = next(c for c in self.store_status()['connectors'] if c['id'] == MAIL['id'])
        self.assertEqual((card['total'], card['signals_24h'], card['pending']), (2, 1, 1))

    def store_status(self):
        return self.store.snapshot([MAIL])

    def test_graph_embeddings_and_bounces_read_signals_only(self):
        with self.store.connect() as db:
            self.assertEqual([s[0] for s in graph._signals(db, '2025-01-01')], [self.new])
            self.assertEqual([r['id'] for r in embeddings.pending(db, {'model': 'm', 'dims': 4}, 10)], [self.new])
            db.execute("UPDATE events SET metadata=json_set(metadata,'$.from','MAILER-DAEMON@example.org')")
            seen = []
            with mock.patch.object(bounces, 'from_event', side_effect=lambda row: seen.append(row['id'])):
                bounces.scan(db)  # the first pass over every message collected before
                db.execute("UPDATE email_bounce_scan SET last_event=0")
                bounces.scan(db)  # and the passes over new ones
            self.assertEqual(seen, [self.new, self.new])

    def test_search_finds_history_and_says_so(self):
        found = self.store.events([MAIL['id']], query='old numbers', limit=10)
        self.assertEqual([r['id'] for r in found], [self.old])
        self.assertTrue(a.review_view(found[0])['history'])
        self.assertNotIn('history', a.review_view(self.store.events([MAIL['id']], event_ids=[self.new])[0]))


class WhenItRuns(Base):
    """Onboarding stays fast: nothing is read before the first look ended, or while a review, a first import or a
    sync read runs."""

    def test_whether_the_first_look_holds_is_known_without_reading_every_sync(self):
        """On a Machine from before the first look, every history step went through every read there was for the first one."""
        current = dt.datetime.fromisoformat('2026-11-15T08:30:00+00:00')
        ago = lambda **k: (current - dt.timedelta(**k)).isoformat()
        with self.store.connect() as db:
            db.execute("DELETE FROM milestones WHERE name='first_dig_done'")
            db.execute('DELETE FROM sync_activity')
            add = lambda at, status='success': db.execute('INSERT INTO sync_activity(id,account_id,at,status) VALUES(?,?,?,?)', (at + status, 'wa', at, status))
            holds = lambda at=current: self.app.first_look_holds(db, at)
            self.assertTrue(holds())  # nothing read yet
            add(ago(days=30), 'failed')
            add(ago(hours=2))
            self.assertTrue(holds())
            self.assertFalse(holds(current + dt.timedelta(hours=22)))  # a day after the first read
            self.assertFalse(holds((current + dt.timedelta(hours=22)).astimezone(dt.timezone(dt.timedelta(hours=9)))))
            db.execute('DELETE FROM sync_activity')
            add(ago(days=30))
            for n in range(20_000):
                add(ago(minutes=n % 1000, seconds=n % 60, microseconds=n))
            steps = [0]
            db.set_progress_handler(lambda: steps.__setitem__(0, steps[0] + 1), 100)
            self.assertFalse(holds())
            db.set_progress_handler(None, 0)
            self.assertLess(steps[0], 20)

    def test_a_new_install_reads_no_history_until_the_first_look_ended(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO sync_activity VALUES('s1','wa',?,'success',3,NULL,NULL)", (NOW,))
        FakeWhatsApp.rows = [wa_row(1, '2026-06-01T10:00:00Z')]
        self.assertEqual(self.app.history_wait(), 'first_look')
        self.assertFalse(self.app.history_step())
        self.assertEqual(FakeWhatsApp.reads, [])  # not one read on the source while setup runs
        self.first_look_over()
        self.assertIsNone(self.app.history_wait())

    def test_an_older_machine_without_a_first_look_starts_a_day_after_its_first_read(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO sync_activity VALUES('s1','wa','2026-10-01T09:00:00+00:00','success',3,NULL,NULL)")
        self.assertIsNone(self.app.history_wait())

    def test_waits_for_a_review_a_first_import_and_room(self):
        self.first_look_over()
        with self.store.connect() as db:
            db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at) VALUES('r','running',?,?)", (NOW, NOW))
        self.assertEqual(self.app.history_wait(), 'review')
        with self.store.connect() as db:
            db.execute("UPDATE review_runs SET status='ok'")
            db.execute("INSERT INTO checkpoints(account_id,state) VALUES('work',?)", (json.dumps({'mode': 'bootstrap', 'after': 1}),))
        self.assertEqual(self.app.history_wait(), 'first_import')
        with self.store.connect() as db:
            db.execute("UPDATE checkpoints SET state=?", (json.dumps({'mode': 'incremental'}),))
        self.app.collector_resting = set()  # a sync read holds back only its own connection (history_step), never all
        self.assertIsNone(self.app.history_wait())
        self.app.collector_resting = {'wa'}
        with mock.patch.object(app_history, 'free_disk', return_value=False):
            self.assertEqual(self.app.history_wait(), 'disk')
        with mock.patch.object(app_history, 'free_memory', return_value=False):
            self.assertEqual(self.app.history_wait(), 'memory')
        self.app.config['history_days'] = 0
        self.assertEqual(self.app.history_wait(), 'off')

    def test_disk_room_is_absolute_on_a_big_disk_and_relative_on_a_small_one(self):
        gb, db = 1024 ** 3, self.store.path
        def room(total, free, path=db):
            usage = app_history.shutil._ntuple_diskusage(total * gb, (total - free) * gb, free * gb)
            with mock.patch.object(app_history.shutil, 'disk_usage', return_value=usage):
                return FREE_DISK(path)
        self.assertTrue(room(469, 43))  # 91% used, but 43 GB is plenty: a tenth of a big disk is capped at 5 GB
        self.assertFalse(room(469, 4.5))
        self.assertFalse(room(32, 3))  # a small disk still keeps a tenth free
        self.assertTrue(room(32, 3.5))
        self.assertFalse(room(16, 1.9))  # never under 2 GB
        big = Path(self.tmp.name) / 'big.sqlite'
        with open(big, 'wb') as f:
            f.truncate(3 * gb)  # sparse: takes no real space
        self.assertTrue(room(469, 43, big))
        self.assertFalse(room(469, 5.5, big))  # twice the database must fit
        with mock.patch.object(app_history.shutil, 'disk_usage', side_effect=OSError):
            self.assertTrue(FREE_DISK(db))  # can't tell: no reason to wait

    def test_depth_is_a_setting_with_a_safe_default(self):
        self.assertEqual(history.depth({}), 365)
        self.assertEqual(history.depth({'history_days': 90}), 90)
        self.assertEqual(history.depth({'history_days': 10 ** 6}), history.MAX_DAYS)
        self.assertEqual(history.depth({'history_days': 'lots'}), 365)

    def test_only_own_connections_with_a_store_go_back(self):
        self.app.config['accounts'] = [WA, {**MAIL, 'shared': True}, {**WA, 'id': 'wa2', 'store': ''}, CAL]
        self.assertEqual([x['id'] for x in self.app.history_accounts()], ['wa', 'cal'])

    def test_memory_figure(self):
        path = Path(self.tmp.name) / 'meminfo'
        path.write_text('MemTotal: 3900000 kB\nMemAvailable: 300000 kB\n')
        self.assertFalse(FREE_MEMORY(path))
        path.write_text('MemTotal: 3900000 kB\nMemAvailable: 900000 kB\n')
        self.assertTrue(FREE_MEMORY(path))
        for total, free, history_goes, program_goes in ((3_900_000, 900_000, True, True), (3_900_000, 700_000, True, False), (3_900_000, 400_000, False, False),
                                                        (2_000_000, 600_000, True, True), (2_000_000, 400_000, False, False)):
            path.write_text(f'MemTotal: {total} kB\nMemAvailable: {free} kB\n')
            self.assertEqual((FREE_MEMORY(path), FREE_MEMORY(path, program=True)), (history_goes, program_goes), (total, free))


class NotionSignedInAgain(Base):
    accounts = [{'id': 'wa', 'service': 'notion', 'transport': 'api', 'boundary': 'work:Example'}]

    def test_its_history_is_walked_once_more_from_the_newest_page(self):
        """2026-12: pages the owner picked in a later sign-in, last edited before the sync's days, never came in."""
        self.first_look_over()
        walked = []

        def page(account, state):
            walked.append(state.get('cursor'))
            state['cursor'] = f"c{int((state.get('cursor') or 'c0')[1:]) + 1}"
            return 0, None, state['cursor'] == 'c2'
        self.app.history_connector = page

        def walk():
            walked.clear()
            while self.app.history_step():
                self.assertLess(len(walked), 9)
            return list(walked)
        self.assertEqual((walk(), walk()), ([None, 'c1'], []))
        account = self.app.config['accounts'][0] = {**self.app.config['accounts'][0], 'connected_at': '2026-11-06T10:00:00+00:00'}
        self.assertEqual((walk(), walk()), ([None, 'c1'], []))
        account['connected_at'] = '2026-11-07T10:00:00+00:00'
        self.assertTrue(self.app.history_step())
        account['connected_at'] = '2026-11-07T11:00:00+00:00'  # in the middle of a walk: from the newest again
        self.assertEqual((walk(), walk()), ([None, 'c1'], []))


class WhatsAppHistory(Base):
    def test_walks_back_a_week_a_step_to_its_depth_and_resumes(self):
        self.first_look_over()
        self.app.config['history_days'] = 30
        FakeWhatsApp.rows = [wa_row(1, '2026-10-20T10:00:00Z', 'Older'), wa_row(2, '2026-10-12T10:00:00Z', 'Oldest'),
                             wa_row(3, '2026-11-05T10:00:00Z', 'This week'), wa_row(4, '2025-01-01T10:00:00Z', 'Too old')]
        steps = 0
        while self.app.history_step():
            steps += 1
            self.assertLess(steps, 10)
        self.assertEqual(steps, 4)  # 22 days from the week the sync rereads back to 30 days: four reads of a week or less
        self.assertEqual(sorted(r[0] for r in self.rows('SELECT body,history,analyzed_version FROM events')), ['Older', 'Oldest'])
        self.assertTrue(all(r[1] == 1 and r[2] == 1 for r in self.rows('SELECT body,history,analyzed_version FROM events')))
        with self.store.connect() as db:
            self.assertEqual(history.progress(db, ['wa']), {'wa': {'back_to': '2026-10', 'done': True, 'kept': 2}})
        reads = len(FakeWhatsApp.reads)
        self.assertFalse(self.app.history_step())  # done: no more reads
        self.assertEqual(len(FakeWhatsApp.reads), reads)
        self.app.config['history_days'] = 365  # deeper since: it walks on from where it stopped, not again
        self.assertTrue(self.app.history_step())
        after = FakeWhatsApp.reads[-1]
        self.assertEqual(after[after.index('--before') + 1][:10], '2026-10-07')

    def test_a_restart_goes_on_from_the_saved_cursor(self):
        self.first_look_over()
        self.app.config['history_days'] = 30
        self.assertTrue(self.app.history_step())
        with self.store.connect() as db:
            cursor = history.get(db, 'wa')['state']['cursor']
        again = object.__new__(a.App); again.__dict__.update(self.app.__dict__)
        self.assertTrue(again.history_step())
        last = FakeWhatsApp.reads[-1]
        self.assertEqual(last[last.index('--before') + 1], cursor)


class BetweenSyncs(Base):
    """A Machine with many sources has some sync reading nearly all the time. History steps in between them: a
    connection's own read holds back only that connection, a short while, and the wait is logged once per change."""
    accounts = [WA, {'id': 'slack', 'service': 'slack', 'boundary': 'work:Example'}]

    def test_other_reads_never_hold_it_back_and_its_own_only_briefly(self):
        self.first_look_over()
        FakeWhatsApp.rows = [wa_row(1, '2026-10-20T10:00:00Z', 'Older')]
        self.app.collector_resting = {'wa'}  # Slack reads all the time
        self.assertTrue(self.app.history_step())
        self.assertIsNone(self.app.history_why)
        self.app.collector_resting = {'slack'}  # WhatsApp's own sync reads now
        with self.assertLogs(app_history.LOG, 'INFO') as logged:
            reads = len(FakeWhatsApp.reads)
            self.assertFalse(self.app.history_step())
            self.assertFalse(self.app.history_step())
            self.assertEqual(len(FakeWhatsApp.reads), reads)
            self.assertEqual(self.app.history_why, 'sync')
            self.assertIn('sync', app_history.SHORT_WAITS)  # tried again in STEP_GAP_SECONDS, not WAIT_SECONDS
            self.app.collector_resting = {'wa', 'slack'}
            self.assertTrue(self.app.history_step())
        self.assertEqual([r.getMessage() for r in logged.records if 'history' in r.getMessage() and 'kept' not in r.getMessage()],
                         ['history waits reason=sync', 'history goes'])  # once per change, not every step


class MailHistory(Base):
    accounts = [MAIL]

    def test_pages_of_older_mail_kept_as_history_without_reading_what_is_here(self):
        self.first_look_over()
        with self.store.connect() as db:
            db.execute('INSERT INTO checkpoints(account_id,state) VALUES(?,?)', ('work', json.dumps({'mode': 'incremental', 'after': 1793350800})))
        self.store.commit_page('work', None, [a.message_event(MAIL, mail(2, '2026-10-01T10:00:00+00:00'))], record_sync=False)
        FakeGmail.messages = {'m1': mail(1, '2026-10-20T10:00:00+00:00'), 'm2': mail(2, '2026-10-01T10:00:00+00:00'),
                              'm3': mail(3, '2026-02-01T10:00:00+00:00', 'Contract draft')}
        FakeGmail.pages = {None: {'messages': [{'id': 'm1'}, {'id': 'm2'}], 'nextPageToken': 'p2'}, 'p2': {'messages': [{'id': 'm3'}]}}
        with mock.patch.object(self.app, 'history_bookings', return_value=False) as bookings:  # its own test: test_trip_notes.HeldMail
            self.assertTrue(self.app.history_step())
            self.assertTrue(self.app.history_step())
            self.assertFalse(self.app.history_step())
        self.assertEqual(bookings.call_count, 1)  # only once the walk is done
        q = FakeGmail.reads[0][1]['q']
        self.assertEqual(q, f"after:{int(dt.datetime.fromisoformat('2025-11-06T09:00:00+00:00').timestamp())} before:1793350800")
        self.assertNotIn(('messages/m2', {'format': 'full'}), FakeGmail.reads)  # already here: not read again
        self.assertEqual(self.rows('SELECT source_id,history FROM events ORDER BY source_id'), [('m1', 1), ('m2', 0), ('m3', 1)])
        with self.store.connect() as db:
            self.assertEqual(history.progress(db, ['work'])['work'], {'back_to': '2026-02', 'done': True, 'kept': 2})
        connector = next(c for c in self.app.store.snapshot([MAIL])['connectors'] if c['id'] == 'work')
        self.assertEqual(connector['backfill'], {'back_to': '2026-02', 'done': True, 'kept': 2})  # its card's (not WhatsApp's own `history`)

    def test_a_page_read_while_it_was_disconnected_is_read_again_once_connected_again(self):
        # history_keep kept nothing from a page read across a Disconnect, but its step still saved the cursor past it:
        # the same mailbox connected again walked on from the next page and never kept that one
        self.first_look_over()
        with self.store.connect() as db:
            db.execute('INSERT INTO checkpoints(account_id,state) VALUES(?,?)', ('work', json.dumps({'mode': 'incremental', 'after': 1793350800})))
        FakeGmail.messages = {'m1': mail(1, '2026-10-20T10:00:00+00:00'), 'm3': mail(3, '2026-02-01T10:00:00+00:00')}
        FakeGmail.pages = {None: {'messages': [{'id': 'm1'}], 'nextPageToken': 'p2'}, 'p2': {'messages': [{'id': 'm3'}]}}
        get = FakeGmail.get

        def disconnecting(source, resource, params=None):
            if resource == 'messages/m1' and not self.app.__dict__.get('retired_accounts'):
                self.assertTrue(self.app.retire_account('work'))
            return get(source, resource, params)
        with mock.patch.object(FakeGmail, 'get', disconnecting), mock.patch.object(self.app, 'history_bookings', return_value=False):
            self.assertTrue(self.app.history_step())
            self.assertEqual(self.rows(), [])
            with self.store.connect() as db:
                self.assertIsNone(history.get(db, 'work'))  # nothing saved for it, not even its cursor
            self.app.config['accounts'].append(dict(MAIL))  # connected again: a new object, the same id
            self.app.collector_resting.add('work')
            self.assertTrue(self.app.history_step())
        self.assertEqual([p.get('pageToken') for r, p in FakeGmail.reads if r == 'messages'], [None, None])
        self.assertEqual(self.rows('SELECT source_id,history FROM events ORDER BY source_id'), [('m1', 1)])

    def test_a_message_it_cannot_read_is_skipped_and_the_walk_goes_on(self):
        # one message that failed to parse raised out of every step: the walk retried that page forever, and the
        # mailbox longest without a step went first each time, so every other mailbox's history stopped too
        self.first_look_over()
        with self.store.connect() as db:
            db.execute('INSERT INTO checkpoints(account_id,state) VALUES(?,?)', ('work', json.dumps({'mode': 'incremental', 'after': 1793350800})))
        deep = mail(2, '2026-09-01T10:00:00+00:00')
        for _ in range(2000):
            deep['payload'] = {'mimeType': 'multipart/mixed', 'headers': deep['payload'].pop('headers'), 'parts': [deep['payload']]}
        FakeGmail.messages = {'m1': mail(1, '2026-10-20T10:00:00+00:00'), 'm2': deep, 'm3': mail(3, '2026-08-01T10:00:00+00:00'),
                              'm4': mail(4, '2026-07-01T10:00:00+00:00')}
        FakeGmail.pages = {None: {'messages': [{'id': 'm1'}, {'id': 'm2'}, {'id': 'm3'}], 'nextPageToken': 'p2'}, 'p2': {'messages': [{'id': 'm4'}]}}

        def event(account, raw, config=None):
            if raw['id'] == 'm3':
                raise RecursionError('maximum recursion depth exceeded')
            return a.message_event(account, raw, config)
        self.app.HISTORY_SOURCES = {**self.app.HISTORY_SOURCES, 'mail': (FakeGmail, event)}
        with mock.patch.object(self.app, 'history_bookings', return_value=False):
            self.assertTrue(self.app.history_step())
            self.assertTrue(self.app.history_step())
        self.assertEqual(self.rows('SELECT source_id,history FROM events ORDER BY source_id'), [('m1', 1), ('m2', 1), ('m4', 1)])
        with self.store.connect() as db:
            found = history.get(db, 'work')
        self.assertTrue(found['done_at'])
        self.assertEqual(found['state']['skipped_rows'], {'invalid_message': 1})  # counted, never the message itself

    def failing_walk(self, broken, steps):
        """Steps an hour and a half apart, with the reads of `broken` answered by a 503."""
        self.first_look_over()
        with self.store.connect() as db:
            db.execute('INSERT INTO checkpoints(account_id,state) VALUES(?,?)', ('work', json.dumps({'mode': 'incremental', 'after': 1793350800})))
        FakeGmail.messages = {f'm{n}': mail(n, f'2026-0{9 - n}-01T10:00:00+00:00') for n in range(1, 5)}
        FakeGmail.pages = {None: {'messages': [{'id': 'm1'}, {'id': 'm2'}, {'id': 'm3'}], 'nextPageToken': 'p2'}, 'p2': {'messages': [{'id': 'm4'}]}}
        get = FakeGmail.get

        def answer(source, resource, params=None):
            if resource.split('/')[-1] in broken:
                raise a.SourceError('HTTP_503', 503)
            return get(source, resource, params)
        for n in range(steps):
            at = (dt.datetime.fromisoformat(NOW) + dt.timedelta(hours=1.5 * n)).isoformat()
            self.app.history_rested = 0
            with mock.patch.object(FakeGmail, 'get', answer), mock.patch.object(self.app, 'history_bookings', return_value=False), \
                    patch_everywhere(a, 'now', return_value=at):
                self.app.history_step(dt.datetime.fromisoformat(at))
        with self.store.connect() as db:
            return [r[0] for r in self.rows()], history.get(db, 'work')

    def test_a_message_the_service_keeps_failing_on_never_holds_up_older_mail(self):
        kept, found = self.failing_walk({'m2'}, 1)
        self.assertEqual(kept, ['m1', 'm3'])  # the rest of its page is in at once
        self.assertIsNone(found['done_at'])

    def test_after_enough_tries_the_walk_goes_on_past_it(self):
        kept, found = self.failing_walk({'m2'}, app_history.MESSAGE_TRIES + 1)
        self.assertEqual(kept, ['m1', 'm3', 'm4'])
        self.assertTrue(found['done_at'])
        self.assertEqual((found['kept'], found['state']['skipped_rows']), (3, {'failed_message': 1}))
        self.assertNotIn('failing', found['state'])

    def test_a_message_passed_by_is_read_once_more_a_day_later(self):
        self.failing_walk({'m2'}, app_history.MESSAGE_TRIES + 1)
        later = (dt.datetime.fromisoformat(NOW) + dt.timedelta(days=3)).isoformat()
        with mock.patch.object(self.app, 'history_bookings', return_value=False), patch_everywhere(a, 'now', return_value=later):
            self.assertTrue(self.app.history_step(dt.datetime.fromisoformat(later)))
            self.assertFalse(self.app.history_step(dt.datetime.fromisoformat(later)))  # once
        self.assertEqual([r[0] for r in self.rows()], ['m1', 'm2', 'm3', 'm4'])
        with self.store.connect() as db:
            self.assertNotIn('set_aside', history.get(db, 'work')['state'])

    def test_when_more_messages_fail_the_service_is_down_and_none_is_passed_by(self):
        kept, found = self.failing_walk({'m1', 'm2', 'm3', 'm4'}, app_history.MESSAGE_TRIES + 2)
        self.assertEqual((kept, found['done_at'], found['state'].get('skipped_rows')), ([], None, None))

    def imap_history(self, state, kept):
        self.first_look_over()
        account = {**MAIL, 'service': 'imap'}
        self.app.config['accounts'] = [account]
        with self.store.connect() as db:
            db.execute('INSERT INTO checkpoints(account_id,state) VALUES(?,?)', ('work', json.dumps({'mode': 'incremental', 'after': 1793350800})))
            history.save(db, 'work', state, NOW, kept, '2026-09-01T00:00:00+00:00', state.get('token') is None, 365)
        FakeGmail.messages = {'m1': mail(1, '2026-10-20T10:00:00+00:00'), 'm3': mail(3, '2026-02-01T10:00:00+00:00')}
        FakeGmail.pages = {None: {'messages': [{'id': 'm1'}], 'nextPageToken': 'p2'}, 'p2': {'messages': [{'id': 'm3'}]}}

    def test_an_imap_history_cut_at_the_newest_messages_is_walked_once_more(self):
        done = {'upper': '2026-10-30T09:00:00+00:00', 'target': '2025-11-06T09:00:00+00:00', 'token': None, 'bookings': {'version': 1, 'done': True}}
        self.imap_history(done, 5200)
        self.store.commit_page('work', None, [a.message_event(MAIL, mail(1, '2026-10-20T10:00:00+00:00'))], record_sync=False, history=True)
        with mock.patch.object(self.app, 'history_bookings', return_value=False):
            self.assertLess(self.steps(), 20)  # once: the next step has nothing to do
        self.assertEqual([r for r, _ in FakeGmail.reads if r != 'messages'], ['messages/m3'])  # what is here is only listed
        with self.store.connect() as db:
            found = history.get(db, 'work')
        self.assertTrue(found['done_at'])
        self.assertEqual(found['state']['bookings'], done['bookings'])

    def test_a_small_imap_history_stays_done(self):
        self.imap_history({'upper': '2026-10-30T09:00:00+00:00', 'target': '2025-11-06T09:00:00+00:00', 'token': None}, 40)
        with mock.patch.object(self.app, 'history_bookings', return_value=False):
            self.assertFalse(self.app.history_step())
        self.assertEqual(FakeGmail.reads, [])

    def test_a_refused_page_token_starts_from_the_top(self):
        self.imap_history({'upper': '2026-10-30T09:00:00+00:00', 'target': '2025-11-06T09:00:00+00:00', 'token': 'gone'}, 3)
        get = FakeGmail.get

        def refusing(source, resource, params=None):
            if (params or {}).get('pageToken') == 'gone':
                raise a.SourceError('imap_uidvalidity_reset', 400)
            return get(source, resource, params)
        with mock.patch.object(FakeGmail, 'get', refusing), mock.patch.object(self.app, 'history_bookings', return_value=False):
            self.steps()
        self.assertEqual(self.rows('SELECT source_id FROM events ORDER BY source_id'), [('m1',), ('m3',)])

    def steps(self):
        """How many steps history takes until it has nothing to do."""
        return next(n for n in range(50) if not self.app.history_step())

    def test_an_imap_stretch_is_whole_before_the_next_one_starts(self):
        # a folder lists mail in the order it came in: m3 and m5 are old ones moved in yesterday, so they come first
        dates = {'m5': '2026-10-05T10:00:00+00:00', 'm3': '2026-02-01T10:00:00+00:00', 'm1': '2026-10-20T10:00:00+00:00',
                 'm4': '2026-09-28T10:00:00+00:00', 'm2': '2026-07-20T10:00:00+00:00'}
        at = lambda day: dt.datetime.fromisoformat(day).timestamp()
        begin = {'upper': '2026-10-30T09:00:00+00:00', 'target': '2025-11-06T09:00:00+00:00', 'token': None}
        self.imap_history({**begin, 'uncut': True}, 0)
        self.app.config['look_further'] = True
        with self.store.connect() as db:
            db.execute("UPDATE history_backfill SET done_at=NULL")
        FakeGmail.messages = {m: mail(int(m[1]), day) for m, day in dates.items()}
        get, seen = FakeGmail.get, []

        def by_date(source, resource, params=None):
            if resource != 'messages':
                return get(source, resource, params)
            after, before = (int(x.split(':')[1]) for x in params['q'].split()[:2])
            found = [m for m, day in dates.items() if after <= at(day) < before]
            place = int(params.get('pageToken') or 0)
            return {'messages': [{'id': m} for m in found[place:place + 1]], **({'nextPageToken': str(place + 1)} if place + 1 < len(found) else {})}
        with mock.patch.object(FakeGmail, 'get', by_date), mock.patch.object(self.app, 'history_bookings', return_value=False):
            for _ in range(50):
                if not self.app.history_step():
                    break
                with self.store.connect() as db:
                    here, state = {r[0] for r in db.execute('SELECT source_id FROM events')}, history.get(db, 'work')['state']
                if state.get('through'):
                    seen.append(state['through'])
                    self.assertEqual({m for m, day in dates.items() if day >= state['through']} - here, set())
        self.assertEqual([(dt.datetime.fromisoformat(begin['upper']) - dt.datetime.fromisoformat(x)).days for x in dict.fromkeys(seen)], [30, 90, 180, 358])
        with self.store.connect() as db:
            self.assertTrue(history.get(db, 'work')['done_at'])
        self.assertEqual(len(here), 5)

    def walked_whole(self, **state):
        """An IMAP walk from that state, without look_further: asked for all of its days at once."""
        begin = {'upper': '2026-10-30T09:00:00+00:00', 'target': '2025-11-06T09:00:00+00:00'}
        whole = ' '.join(f'{word}:{int(dt.datetime.fromisoformat(begin[key]).timestamp())}' for word, key in (('after', 'target'), ('before', 'upper')))
        self.imap_history({**begin, 'uncut': True, **state}, 0)
        with self.store.connect() as db:
            db.execute('UPDATE history_backfill SET done_at=NULL')
        get, asked = FakeGmail.get, []

        def noted(source, resource, params=None):
            if resource == 'messages':
                asked.append((params['q'], params.get('pageToken')))
            return get(source, resource, params)
        with mock.patch.object(FakeGmail, 'get', noted), mock.patch.object(self.app, 'history_bookings', return_value=False):
            self.steps()
        self.assertEqual([(q.startswith(whole), token) for q, token in asked], [(True, None), (True, 'p2')])
        with self.store.connect() as db:
            self.assertFalse({'stretch', 'through'} & set(history.get(db, 'work')['state']))

    def test_without_the_look_back_an_imap_mailbox_is_read_as_before(self):
        self.walked_whole(token=None)

    def test_the_look_back_switched_off_halfway_leaves_an_imap_mailbox_to_the_old_walk(self):
        self.walked_whole(token='p9', stretch=['2026-09-30T09:00:00+00:00', '2026-10-30T09:00:00+00:00'])

    def test_outlook_reads_the_same_window(self):
        calls = []
        with mock.patch.object(ms_graph, 'call', side_effect=lambda *x, **k: calls.append(x[4]) or {'value': []}):
            ms_graph.gmail_call({}, None, MAIL, 'gmail.users.messages.list', {'q': 'after:1735689600 before:1793350800', 'maxResults': 20})
        self.assertEqual(calls[0]['$filter'], 'receivedDateTime ge 2025-01-01T00:00:00Z and receivedDateTime lt 2026-10-30T09:00:00Z')


class CalendarHistory(Base):
    accounts = [CAL]

    def test_a_year_of_meetings_and_the_calendar_starts_there(self):
        self.first_look_over()
        FakeCalendar.items = [{'id': 'e1', 'summary': 'Board meeting', 'status': 'confirmed', 'start': {'dateTime': '2026-03-03T10:00:00Z'},
                               'end': {'dateTime': '2026-03-03T11:00:00Z'}},
                              {'id': 'e2', 'summary': 'Gone', 'status': 'cancelled', 'start': {'dateTime': '2026-03-04T10:00:00Z'},
                               'end': {'dateTime': '2026-03-04T11:00:00Z'}}]
        with self.store.connect() as db:
            self.assertIsNone(history.calendar_start(db, ['cal']))
        self.assertTrue(self.app.history_step())
        self.assertEqual(FakeCalendar.reads[0]['timeMin'][:10], '2025-11-06')
        self.assertEqual(self.rows('SELECT source_id,history,analyzed_version FROM events'), [('e1', 1, 1)])
        with self.store.connect() as db:
            self.assertEqual(history.calendar_start(db, ['cal']), '2025-11-06')
        with self.store.connect() as db:
            db.execute("INSERT INTO sync_activity VALUES('s1','cal','2026-10-30T09:00:00+00:00','success',3,NULL,NULL)")
        with mock.patch.object(a.App, 'started_at', return_value='2026-10-30T09:00:00+00:00'):
            self.assertEqual(self.app.calendar_starts(), {'day': '2025-11-06', 'joined': False, 'history': True})  # the line moves back
        meetings = self.store.calendar(['cal'], '2026-03-01T00:00:00+00:00', '2026-03-08T00:00:00+00:00')
        self.assertEqual([m['title'] for m in meetings], ['Board meeting'])  # readable on the Calendar

    def test_no_start_line_while_older_meetings_still_come_in(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO sync_activity VALUES('s1','cal','2026-10-30T09:00:00+00:00','success',3,NULL,NULL)")
            history.save(db, 'cal', {'target': '2025-11-06T09:00:00+00:00'}, a.now(), 3, '2026-06-01T10:00:00+00:00')
        with mock.patch.object(a.App, 'started_at', return_value='2026-10-30T09:00:00+00:00'):
            self.assertIsNone(self.app.calendar_starts())  # its meetings land before the first-read start: no edge there yet


class OnboardingFirst(Base):
    """History never holds back onboarding: a connection's own first week first (also one added later), nothing of
    history (backfill, Graph passes, embeddings) while the first look or a check runs, and a 429 to history rests
    history alone, never live sync."""
    accounts = [MAIL]

    def setUp(self):
        super().setUp()
        FakeGmail.messages = {'m3': mail(3, '2026-02-01T10:00:00+00:00', 'Contract draft')}
        FakeGmail.pages = {None: {'messages': [{'id': 'm3'}]}}

    def test_it_starts_soon_after_the_first_look_and_reads_nothing_during_it(self):
        waits = []

        class Stop:
            def wait(_, seconds):
                waits.append(seconds)
                if len(waits) == 4:
                    self.assertEqual(FakeGmail.reads, [])  # looked three times at whether the first look is over, and that is all
                    self.first_look_over()
                return len(waits) == 5
        self.app.stop = Stop()
        with mock.patch.object(app_history, 'lowest_priority'):
            self.app.history_worker()
        self.assertEqual(waits, [app_history.STEP_GAP_SECONDS] * 5)
        self.assertTrue(FakeGmail.reads)

    def test_a_connection_added_after_setup_waits_for_its_own_first_week(self):
        self.first_look_over()
        with self.store.connect() as db:
            db.execute("DELETE FROM milestones WHERE name='first_import:work'")  # added just now: never read yet
        self.assertFalse(self.app.history_step())
        self.assertEqual((FakeGmail.reads, self.app.history_why), ([], 'first_import'))
        self.assertIn('first_import', app_history.SHORT_WAITS)  # looked at again soon, then it goes
        with self.store.connect() as db:  # its first week is coming in
            db.execute("INSERT INTO milestones(name,at) VALUES('first_page:work',?)", (NOW,))
            db.execute('INSERT INTO checkpoints(account_id,state,last_success) VALUES(?,?,?)', ('work', json.dumps({'mode': 'incremental'}), NOW))
        self.assertFalse(self.app.history_step())
        self.assertEqual(FakeGmail.reads, [])
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at) VALUES('first_import:work',?)", (NOW,))
        self.assertTrue(self.app.history_step())
        self.assertTrue(FakeGmail.reads)

    def test_setup_runs_no_history_work_at_all(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO sync_activity VALUES('s1','work',?,'success',3,NULL,NULL)", (NOW,))
        self.store.commit_page('work', None, [a.message_event(MAIL, mail(4, '2026-01-01T10:00:00+00:00'))], record_sync=False, history=True)
        with mock.patch.object(embeddings, 'embed_pending', side_effect=AssertionError('no history embedding during setup')):
            for why in ('first_look', 'review'):
                if why == 'review':
                    self.first_look_over()
                    with self.store.connect() as db:
                        db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at) VALUES('r','running',?,?)", (NOW, NOW))
                self.assertEqual(self.app.history_wait(), why)
                self.assertFalse(self.app.history_step())
                self.assertFalse(self.app.history_graph_step())
                self.assertEqual(self.app.history_embed_step({'url': 'http://127.0.0.1:1', 'model': 'm'}), app_history.WAIT_SECONDS)
        self.assertEqual(FakeGmail.reads, [])
        with self.store.connect() as db:
            self.assertIsNone(graph_history.since(db))  # so a build during setup reads no history row
            db.isolation_level = None
            self.assertEqual(graph.build(db, self.app.config, NOW, history=True)['history'], 0)

    def test_a_history_429_rests_history_and_never_live_sync(self):
        self.first_look_over()

        def busy(resource, params=None):
            FakeGmail.reads.append((resource, params))
            raise a.SourceError('gmail', 429, retry_after=60)
        with mock.patch.object(FakeGmail, 'get', side_effect=busy):
            self.assertFalse(self.app.history_step())
        self.assertEqual(len(FakeGmail.reads), 1)  # no quick retry: none of the budget live sync needs
        self.assertEqual(self.app.history_why, 'rate_limit')
        self.assertEqual(self.app.history_wait(), 'rate_limit')  # all history work rests
        self.assertFalse(self.app.history_graph_step())
        with self.store.connect() as db:  # what live sync waits on is untouched
            self.assertIsNone(db.execute("SELECT 1 FROM checkpoints WHERE account_id='work' AND (error IS NOT NULL OR retry_at IS NOT NULL)").fetchone())
        self.app.history_rested = 0.0  # its rest over: it goes on
        self.assertIsNone(self.app.history_wait())

    def test_a_live_429_holds_history_back(self):
        self.first_look_over()
        with self.store.connect() as db:
            db.execute('INSERT INTO checkpoints(account_id,state,error,error_at,failures) VALUES(?,?,?,?,1)',
                       ('work', json.dumps({'mode': 'incremental'}), 'gmail:HTTP_429', NOW))
        self.assertEqual(self.app.history_wait(), 'rate_limit')
        self.assertFalse(self.app.history_step())
        self.assertEqual(FakeGmail.reads, [])

    def test_history_embeddings_come_after_signals_newest_first_and_rest_on_a_429(self):
        self.first_look_over()
        self.store.commit_page('work', {}, [a.message_event(MAIL, mail(1, '2026-11-05T10:00:00+00:00', 'Live'))])
        for n, at in ((5, '2026-01-01T10:00:00+00:00'), (6, '2026-06-01T10:00:00+00:00')):
            self.store.commit_page('work', None, [a.message_event(MAIL, mail(n, at, f'Old {n}'))], record_sync=False, history=True)
        settings = {'url': 'http://127.0.0.1:1', 'model': 'm', 'dims': 4}
        with self.store.connect() as db:
            self.assertEqual([r['title'] for r in embeddings.pending(db, settings, 10)], ['Live'])
            self.assertEqual([r['title'] for r in embeddings.pending(db, settings, 10, history=True)], ['Old 6', 'Old 5'])
        self.app.stop = threading.Event()
        newest_first = embeddings.pending_ids(self.store.connect, settings, 10, history=True)
        with mock.patch.object(embeddings, 'embed_pending', return_value=2) as embedded, mock.patch.object(app_history.embed_pace, 'used', return_value=None):
            self.assertGreater(self.app.history_embed_step(settings), app_history.embed_pace.GAP_SECONDS - 5)  # the pause of a busy computer, as it can't be told here
        self.assertEqual(embedded.call_args.kwargs, {'history': True, 'ids': newest_first})
        self.app.embed_pace, self.app.embed_ahead = app_history.embed_pace.Pace(), []
        with mock.patch.object(embeddings, 'embed_pending', side_effect=embeddings.EmbeddingError('http_429')):
            self.assertEqual(self.app.history_embed_step(settings), app_history.WAIT_SECONDS)
        self.assertEqual(self.app.history_wait(), 'rate_limit')


SLACK = {'id': 'slack', 'service': 'slack', 'transport': 'broker', 'team_id': 'T0ACME0001', 'user_id': 'U0OWNER01',
         'email': 'owner@example.com', 'slack_host': 'acme-example.slack.com', 'boundary': 'work:Example'}
LIVE_AFTER = dt.datetime.fromisoformat(NOW) - dt.timedelta(days=7)


def ts(at):
    return f'{dt.datetime.fromisoformat(at).timestamp():.6f}'


def slack_msg(at, user, text, **more):
    return {'type': 'message', 'ts': ts(at), 'user': user, 'text': text, **more}


class FakeSlackClient:
    """The collector's Slack client as history uses it: its pacing and conversations.history / replies pages."""

    def __init__(self, account, pages):
        self.account, self.pages, self.reads, self.wait, self.round, self.fail = account, pages, [], 0, 180, None

    def limited_wait(self):
        return self.wait

    def limited_gap(self):
        return 65

    def get(self, method, params):
        self.reads.append((method, dict(params)))
        if self.fail:
            raise self.fail
        return self.pages[(method, params['channel'], params.get('ts'), params.get('cursor'))]


class SlackSetUp(Base):
    """Slack's year of history: the collector's own conversations only, newest first, a page at a time in a slow lane
    that never takes a minute the collector wants, resting on a 429 and going on from its saved cursor."""
    accounts = [SLACK]
    KICKOFF = '2026-05-01T10:00:00+00:00'

    def setUp(self):
        super().setUp()
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at) VALUES('first_import:slack',?)", (NOW,))
            db.execute('INSERT INTO checkpoints(account_id,state) VALUES(?,?)', ('slack', json.dumps({
                'mode': 'incremental', 'phase': 'scan', 'index': 0, 'after': f'{LIVE_AFTER.timestamp():.6f}', 'channels': [
                    {'id': 'C0SALES001', 'name': 'sales', 'type': 'channel', 'last_activity': 1790000000.0, 'threads': []},
                    {'id': 'D0SAM00001', 'name': 'DM U0SAM0001', 'type': 'dm', 'last_activity': 1793000000.0, 'threads': []},
                    {'id': 'C0LEFT0001', 'name': 'left-it', 'type': 'channel', 'error': 'slack_not_in_channel', 'threads': []}]})))
        self.client = FakeSlackClient(SLACK, {
            ('conversations.history', 'D0SAM00001', None, None): {'messages': [slack_msg('2026-09-01T10:00:00+00:00', 'U0SAM0001', 'Can we talk pricing?')],
                                                                  'response_metadata': {'next_cursor': 'dm2'}},
            ('conversations.history', 'D0SAM00001', None, 'dm2'): {'messages': [slack_msg('2026-03-01T10:00:00+00:00', 'U0OWNER01', 'Sent the deck')]},
            ('conversations.history', 'C0SALES001', None, None): {'messages': [slack_msg(self.KICKOFF, 'U0ROBIN01', 'Kickoff notes', reply_count=1)]},
            ('conversations.replies', 'C0SALES001', ts(self.KICKOFF), None): {'messages': [
                slack_msg(self.KICKOFF, 'U0ROBIN01', 'Kickoff notes', reply_count=1),
                slack_msg('2026-05-02T10:00:00+00:00', 'U0SAM0001', 'Looks good', thread_ts=ts(self.KICKOFF))]}})
        self.app.slack_sources = {'slack': self.client}
        self.app.collector_rest_until = {'slack': app_history.time.monotonic() + 300}
        gap = mock.patch.object(app_history, 'SLACK_GAP_SECONDS', 0); gap.start(); self.addCleanup(gap.stop)


class SlackHistory(SlackSetUp):
    def test_a_year_of_its_own_conversations_newest_first_then_thread_replies(self):
        self.first_look_over()
        for _ in range(5):
            self.assertTrue(self.app.history_step())
        self.assertFalse(self.app.history_step())
        self.assertEqual(self.app.history_why, 'done')
        self.assertEqual([(m, p['channel'], p.get('cursor')) for m, p in self.client.reads],
                         [('conversations.history', 'D0SAM00001', None), ('conversations.history', 'D0SAM00001', 'dm2'),
                          ('conversations.history', 'C0SALES001', None), ('conversations.replies', 'C0SALES001', None)])
        params = self.client.reads[0][1]  # back a year, up to where the live import starts; Slack's page size
        self.assertEqual((params['oldest'], params['latest'], params['limit']),
                         (ts('2025-11-06T09:00:00+00:00'), f'{LIVE_AFTER.timestamp():.6f}', 15))
        self.assertNotIn('C0LEFT0001', json.dumps(self.client.reads))  # never a conversation the live sync can't read
        rows = self.rows('SELECT title,history,version=analyzed_version FROM events ORDER BY occurred_at')
        self.assertEqual([(r[1], r[2]) for r in rows], [(1, 1)] * 4)  # history, reviewed from the start: no to-do sees it
        self.assertEqual(len(rows), 4)  # the thread's first message once
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM events WHERE history=0').fetchone()[0], 0)
            self.assertEqual(history.progress(db, ['slack'])['slack'], {'back_to': '2026-03', 'done': True, 'kept': 4})
            graph_history.ensure(db)
            self.assertTrue(graph_history.advance(db, '2025-01-01T00:00:00+00:00', NOW))
            self.assertEqual(len(graph_history.rows(db, '2025-01-01T00:00:00+00:00')), 4)  # the Graph counts it
        connector = next(c for c in self.app.store.snapshot([SLACK])['connectors'] if c['id'] == 'slack')
        self.assertEqual(connector['backfill'], {'back_to': '2026-03', 'done': True, 'kept': 4})  # the card's History line

    def test_a_deletion_it_comes_across_takes_the_kept_message_and_its_thread_is_still_read(self):
        self.first_look_over()
        root, named, new = ts(self.KICKOFF), ts('2026-04-20T10:00:00+00:00'), ts('2026-04-10T10:00:00+00:00')
        kept = [a.slack_event(SLACK, {'id': 'C0SALES001', 'name': 'sales', 'type': 'channel'}, m) for m in (
            slack_msg(self.KICKOFF, 'U0ROBIN01', 'Kickoff heron'), slack_msg('2026-04-20T10:00:00+00:00', 'U0ROBIN01', 'Second heron'))]
        self.store.commit_page('slack', None, kept, record_sync=False, history=True)
        gone = {'type': 'message', 'subtype': 'tombstone', 'user': 'USLACKBOT', 'text': 'This message was deleted.', 'hidden': True}
        first = {**gone, 'ts': root, 'thread_ts': root, 'reply_count': 1}
        self.client.pages[('conversations.history', 'C0SALES001', None, None)] = {'messages': [
            first, {'type': 'message', 'subtype': 'message_deleted', 'ts': ts('2026-04-21T10:00:00+00:00'), 'deleted_ts': named}, {**gone, 'ts': new}]}
        self.client.pages[('conversations.replies', 'C0SALES001', root, None)]['messages'][0] = first
        while self.app.history_step():
            pass
        rows = {r[0]: tuple(r)[1:] for r in self.rows("SELECT source_id,deleted,title,body,history FROM events WHERE source_id LIKE 'C0%'")}
        reply = rows.pop('C0SALES001:' + ts('2026-05-02T10:00:00+00:00'))
        self.assertEqual((reply[0], reply[2]), (0, 'Looks good'))
        self.assertEqual(rows, {'C0SALES001:' + t: (1, '', '', 1) for t in (root, named)})  # still history; the one never kept isn't there
        self.assertEqual(len(self.rows('SELECT event_id FROM source_deletions')), 2)
        self.assertEqual(self.rows("SELECT 1 FROM event_search WHERE event_search MATCH 'heron'"), [])

    def test_a_conversation_slack_refuses_never_holds_up_the_others(self):
        # An answer about one conversation that isn't "gone" (a label Slack.read doesn't know, a missing scope for its
        # kind) kept that conversation first in line, so this connection's history never went on.
        self.first_look_over()
        read = self.client.get
        def get(method, params):
            if params['channel'] == 'D0SAM00001':
                self.client.reads.append((method, dict(params)))
                raise a.SourceError('slack_invalid_response:' + method)
            return read(method, params)
        self.client.get = get
        for _ in range(8):
            if not self.app.history_step():
                break
        self.assertEqual(self.app.history_why, 'done')
        self.assertEqual([(m, p['channel']) for m, p in self.client.reads],
                         [('conversations.history', 'D0SAM00001'), ('conversations.history', 'C0SALES001'), ('conversations.replies', 'C0SALES001')])

    def test_its_slow_lane_never_takes_a_minute_the_collector_wants(self):
        self.first_look_over()
        self.assertTrue(self.app.history_step())  # the list: no Slack call
        self.app.collector_resting = set()  # the collector reads now
        self.assertFalse(self.app.history_step())
        self.app.collector_resting = {'slack'}
        self.app.collector_rest_until = {'slack': app_history.time.monotonic() + 60}  # it reads again within a minute
        self.assertFalse(self.app.history_step())
        self.app.collector_rest_until = {'slack': app_history.time.monotonic() + 300}
        self.client.wait = 120  # this connection's minute of the round is two minutes off
        self.assertFalse(self.app.history_step())
        self.assertEqual((self.client.reads, self.app.history_why), ([], 'sync'))
        self.client.wait = 0
        self.assertTrue(self.app.history_step())
        self.assertEqual(len(self.client.reads), 1)
        with mock.patch.object(app_history, 'SLACK_GAP_SECONDS', 180):
            self.assertTrue(self.app.history_step())  # the lane's gap starts with this read
            self.assertFalse(self.app.history_step())  # and holds the next one back
        self.assertEqual(len(self.client.reads), 2)

    def test_a_429_rests_all_history_and_the_walk_goes_on_from_its_cursor(self):
        self.first_look_over()
        self.assertTrue(self.app.history_step())
        self.assertTrue(self.app.history_step())  # the direct message's first page: its cursor is saved
        self.client.fail = a.SourceError('slack:conversations.history', 429, retry_after=3600)
        self.assertFalse(self.app.history_step())
        self.assertEqual(self.app.history_why, 'rate_limit')
        self.assertGreater(self.app.history_rested - app_history.time.monotonic(), 3500)  # Slack's Retry-After, over the usual rest
        self.assertEqual(self.app.history_wait(), 'rate_limit')
        with self.store.connect() as db:
            self.assertIsNone(db.execute("SELECT 1 FROM checkpoints WHERE account_id='slack' AND (error IS NOT NULL OR retry_at IS NOT NULL)").fetchone())
            self.assertEqual(history.get(db, 'slack')['state']['cursor'], 'dm2')
        # a restart after the rest: a new service, the same database
        self.app = restarted = object.__new__(a.App)
        restarted.store, restarted.config, restarted.HISTORY_SOURCES = self.store, {'accounts': [SLACK], 'database': str(self.store.path)}, {'slack': (None, a.slack_event)}
        restarted.collector_resting, restarted.slack_sources = {'slack'}, {'slack': self.client}
        restarted.collector_rest_until = {'slack': app_history.time.monotonic() + 300}
        self.client.fail, self.client.reads = None, []
        later = (dt.datetime.fromisoformat(NOW) + dt.timedelta(hours=2)).isoformat()
        with mock.patch.object(app_history, 'now', return_value=later):
            self.assertTrue(restarted.history_step())
        self.assertEqual([(m, p['channel'], p.get('cursor')) for m, p in self.client.reads], [('conversations.history', 'D0SAM00001', 'dm2')])

    def test_the_real_client_shares_one_minute_between_collector_and_history(self):
        client = a.Slack({}, SLACK)
        self.assertEqual((client.round, client.limited_gap()), (180, 65))
        client.last_limited, client.last_call = app_history.time.monotonic() - 10, 0
        self.assertGreater(client.limited_wait(), 54)  # a read ten seconds ago: not within the same minute
        client.last_limited = app_history.time.monotonic() - 500
        with mock.patch.object(client, 'slot_wait', return_value=0):
            self.assertEqual(client.limited_wait(), 0)
        self.assertTrue(client.limited_lock.acquire(blocking=False)); client.limited_lock.release()


class SlackBusyWorkspace(SlackSetUp):
    """A workspace where something is always due: the collector reads again at once each time. Its real client and the real
    import steps on one clock, as the service runs them: the collector rests as told, and a step comes every 20 seconds."""

    def run_for(self, hours, round=180, turn=True, asked=False):
        start = dt.datetime.fromisoformat(NOW)
        clock = [start.timestamp()]
        reads = {'live': [], 'history': []}
        client = a.Slack({}, SLACK)
        client.round, client.slots, client.slot = round, round // 60, 1
        who = ['live']
        def page(method, params):
            client.pace(method)
            reads[who[0]].append(clock[0] - start.timestamp())
            return {'messages': [], 'response_metadata': {'next_cursor': 'more'}}
        state = {'mode': 'incremental', 'channels': [{'id': 'D0SAM00001'}], 'scan': {}}
        self.app.slack_sources, self.app.slack_turns = {'slack': client}, {}
        with mock.patch('time.time', lambda: clock[0]), mock.patch('time.monotonic', lambda: clock[0]), \
                mock.patch('time.sleep', lambda s: clock.__setitem__(0, clock[0] + s)), mock.patch.object(client, 'get', page), \
                mock.patch.object(app_history, 'now', lambda: dt.datetime.fromtimestamp(clock[0], dt.timezone.utc).isoformat()), \
                mock.patch.object(app_history, 'SLACK_GAP_SECONDS', 180), \
                mock.patch.object(app_history, 'slack_ask', return_value=(0, clock[0]) if asked else None):
            client.last_limited = client.last_call = clock[0] - 500
            self.app.history_step()  # the list of conversations: no Slack call
            while clock[0] < start.timestamp() + hours * 3600:
                who[0], self.app.collector_resting = 'live', set()
                page('conversations.history', {})
                clock[0] += 1
                rest = self.app.slack_lane_turn(SLACK, client, state) if turn else 0
                end = clock[0] + rest
                who[0], self.app.collector_resting, self.app.collector_rest_until = 'history', {'slack'}, {'slack': end}
                while clock[0] + 20 < end:
                    clock[0] += 20
                    self.app.history_step()
                clock[0] = max(clock[0], end)
        return reads

    def test_the_import_stood_still_and_now_gets_a_turn_now_and_then(self):
        self.first_look_over()
        before = self.run_for(2, turn=False)
        self.assertEqual((len(before['history']), len(before['live'])), (0, 41))  # what happened: not one page in hours
        after = self.run_for(4)
        self.assertGreaterEqual(len(after['history']), 6)  # about one each half hour
        self.assertGreaterEqual(len(after['live']), 70)  # the live reads keep the rest
        both = sorted(after['live'] + after['history'])
        self.assertGreaterEqual(min(b - a for a, b in zip(both, both[1:])), 65)  # and never two in Slack's minute

    def test_a_long_round_in_a_shared_workspace_gives_one_turn_in_ten(self):
        self.first_look_over()
        reads = self.run_for(12, round=720)
        self.assertGreaterEqual(len(reads['history']), 4)
        self.assertGreaterEqual(len(reads['live']), 9 * len(reads['history']))

    def test_no_turn_while_a_run_waits_on_a_read_or_nothing_is_left_to_import(self):
        self.first_look_over()
        self.assertEqual(self.run_for(2, asked=True)['history'], [])
        client = mock.Mock(round=180, limited_wait=lambda: 100, limited_gap=lambda: 65)
        state = {'mode': 'incremental', 'channels': []}
        with self.store.connect() as db:
            old = '2026-11-01T09:00:00+00:00'
            history.save(db, 'slack', {'chats': []}, old, 5, old, True, 365)
            self.app.slack_turns = {}
            self.assertEqual(self.app.slack_lane_turn(SLACK, client, state), 0)  # all in
            read_gaps.note(db, 'slack', old, NOW, old)
        self.assertEqual(self.app.slack_lane_turn(SLACK, client, {**state, 'mode': 'bootstrap'}), 0)
        with mock.patch.object(self.app, 'history_hold', return_value='review'):
            self.assertEqual(self.app.slack_lane_turn(SLACK, client, state), 0)  # it could not use the turn
        self.assertEqual(self.app.slack_lane_turn(SLACK, client, state), 185)  # a stretch an outage left out waits for the same lane
        self.assertEqual(self.app.slack_lane_turn(SLACK, client, state), 0)  # one, then not again for a while

    def test_the_collector_rests_as_long_as_the_turn_takes(self):
        rests = []
        class Stop:
            def is_set(self): return bool(rests)
            def wait(self, seconds): return self.is_set()
        self.app.stop = Stop()
        self.app.collector_rest = lambda account_id, seconds: rests.append(seconds)
        with mock.patch.object(a.App, 'resume_wait', return_value=0), mock.patch.object(a.App, 'slack_lane_turn', return_value=265), \
                mock.patch.object(a.App, 'sync_retrying', return_value={'mode': 'incremental', 'events': 0, 'more': True}):
            self.app.collector(SLACK)
        self.assertEqual(rests, [265])


class TeamsHistory(Base):
    accounts = [{'id': 'teams', 'service': 'teams', 'email': 'owner@example.com', 'boundary': 'work:Example'}]

    def test_a_teams_history_from_before_channels_walks_its_channels_too(self):
        self.first_look_over()
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at) VALUES('first_import:teams',?)", (NOW,))
            history.save(db, 'teams', {'joined': True, 'chats': [], 'upper': '2026-10-29T09:00:00+00:00', 'target': '2025-11-06T09:00:00+00:00'},
                         NOW, 5, '2026-01-01T00:00:00+00:00', True, 365)
        seen = []

        def page(config, account, helpers, state, upper, target):
            seen.append((dict(state), upper, target))
            state['channels'] = []
            return [], True
        import machine.sources.connectors as connectors
        with mock.patch.object(connectors, 'load_connector', return_value=mock.Mock(history_page=page)):
            self.assertTrue(self.app.history_step())
            self.assertFalse(self.app.history_step())  # its channels are in: done again
        self.assertEqual(seen[0][1:], ('2026-10-29T09:00:00+00:00', '2025-11-06T09:00:00+00:00'))  # the same window
        self.assertEqual(seen[0][0]['chats'], [])  # its chats are not read again


class DocsHistory(Base):
    accounts = [{'id': 'docs', 'service': 'docs', 'email': 'owner@example.com', 'boundary': 'work:Example'}]

    def test_a_docs_history_from_before_its_formats_walks_once_more_for_the_new_ones_only(self):
        from machine.sources import doc_pages
        self.first_look_over()
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at) VALUES('first_import:docs',?)", (NOW,))
            history.save(db, 'docs', {'cursor': None, 'upper': '2026-10-29T09:00:00+00:00', 'target': '2025-11-06T09:00:00+00:00'},
                         NOW, 5, '2026-01-01T00:00:00+00:00', True, 365)
        seen = []

        def page(config, account, helpers, state, upper, target, store=None):
            seen.append(dict(state))
            return [], True
        import machine.sources.connectors as connectors
        with mock.patch.object(connectors, 'load_connector', return_value=mock.Mock(history_page=page, HISTORY_UPPER_DAYS=0)):
            self.assertTrue(self.app.history_step())
            self.assertFalse(self.app.history_step())  # walked once for them: done again
        self.assertEqual(len(seen), 1)
        self.assertEqual((seen[0]['formats'], seen[0]['new_only']), (doc_pages.FORMATS, True))
        self.assertEqual(seen[0]['target'], history.target(NOW, 365))  # its whole window again, from now

    def test_the_formats_walk_reads_only_the_formats_added_since(self):
        from machine.sources import doc_pages
        import machine.sources.connectors as connectors
        docs = connectors.load_connector('docs')._parts()
        self.assertTrue(set(doc_pages.NEW_MIMES) <= set(docs.KEPT_MIMES) and docs.DOC_MIME not in doc_pages.NEW_MIMES)
        self.assertTrue(set(doc_pages.NEW_KEPT) <= set(docs.KEPT) and not set(doc_pages.NEW_KEPT) & set(docs.WORD))


class NotionHistory(Base):
    """A Notion connection from before its history (2026-12): after the update its walk starts by itself, after the
    first look, one small step at a time, from where its sync's own window ends."""
    accounts = [{'id': 'notion', 'service': 'notion', 'transport': 'api', 'boundary': 'work', 'credential': 'notion'}]

    def test_an_existing_notion_connection_walks_its_older_pages_one_step_at_a_time(self):
        from connectors import notion
        self.store.commit_page('notion', {'since': NOW, 'texts': {}}, [])  # its live sync has run: no milestone of its own
        seen = []

        def page(config, account, helpers, state, upper, target):
            seen.append((upper, target))
            state['cursor'] = f'c{len(seen)}'
            return [{'account_id': 'notion', 'source_id': f'page:{len(seen):032x}', 'kind': 'notion.page', 'occurred_at': '2026-06-01T09:00:00+00:00',
                     'title': 'Older page', 'body': 'What it says.', 'metadata': {'provider': 'notion'}, 'deleted': False}], len(seen) == 2
        import machine.sources.connectors as connectors
        with mock.patch.object(connectors, 'load_connector', return_value=mock.Mock(history_page=page, HISTORY_UPPER_DAYS=notion.HISTORY_UPPER_DAYS)):
            self.assertFalse(self.app.history_step())  # never before the first look ended
            self.first_look_over()
            self.assertTrue(self.app.history_step())
            self.assertTrue(self.app.history_step())
            self.assertFalse(self.app.history_step())  # all in
        self.assertEqual(seen, [(history.before(NOW, notion.HISTORY_UPPER_DAYS), history.target(NOW, history.DEFAULT_DAYS))] * 2)
        self.assertEqual(self.rows(), [(f'page:{1:032x}', 1, 1, 1), (f'page:{2:032x}', 1, 1, 1)])  # history: reviewed, never news
        self.assertEqual(history.kind(self.accounts[0]), 'connector')


class AllHistory(Base):
    """"All" per connection (2026-11-29): past the old 730-day cap with the clock pinned, never before the first look
    or a connection's own first week, fair between connections, and resumable. Every mail and chat is made up."""
    accounts = [MAIL, WA, CAL]

    def choose(self, account, choice):
        return self.app.history_depth_action('history_depth', {'account': account, 'choice': choice}, owner_dashboard=True)

    def test_the_choice_wins_over_the_setting_and_all_is_as_far_as_the_source_has(self):
        self.assertEqual(history.depth({'history_days': 'all'}), history.ALL_DAYS)
        self.assertEqual(history.depth({'history_days': 90}, MAIL, 'all'), history.ALL_DAYS)
        self.assertEqual(history.depth({'history_days': 'all'}, MAIL, '0'), 0)
        self.assertEqual(history.depth({}, MAIL, '730'), 730)
        self.assertEqual(history.depth({'social_history_days': 30}, {'service': 'linkedin'}, 'all'), 30)  # their own slow setting
        self.assertEqual(history.target(NOW, history.ALL_DAYS), history.FLOOR)
        self.assertEqual(history.target(NOW, 365), '2025-11-06T09:00:00+00:00')
        with self.assertRaises(OwnerError):
            self.app.history_depth_action('history_depth', {'account': 'work', 'choice': 'all'}, owner_dashboard=False)
        with self.assertRaises(OwnerError):
            self.choose('work', '9999')
        with self.assertRaises(OwnerError):
            self.choose('nowhere', 'all')
        self.assertEqual(self.choose('work', 'all'), {'choice': 'all', 'days': history.ALL_DAYS, 'all': history.ALL_DAYS,
                                                      'choices': list(history.CHOICES)})
        card = next(c for c in self.store.snapshot([MAIL])['connectors'] if c['id'] == 'work')
        self.assertEqual((card['history_depth']['choice'], card['backfill']), ('all', None))  # chosen, not started: no History line
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT depth_choice_at FROM history_backfill WHERE account_id='work'").fetchone()[0], NOW)
            self.assertFalse(history.calendar_coming(db, ['work']))
        self.assertEqual(self.app.history_depths(), {'work': history.ALL_DAYS, 'wa': 365, 'cal': 365})

    def test_never_before_the_first_look_or_its_own_first_week(self):
        self.choose('work', 'all')
        with self.store.connect() as db:
            db.execute("INSERT INTO sync_activity VALUES('s1','work',?,'success',3,NULL,NULL)", (NOW,))
            db.execute("DELETE FROM milestones WHERE name='first_import:work'")
        self.assertEqual(self.app.history_wait(), 'first_look')
        self.first_look_over()
        self.app.config['accounts'] = [MAIL]
        self.assertFalse(self.app.history_step())
        self.assertEqual((FakeGmail.reads, self.app.history_why), ([], 'first_import'))

    def test_a_mailbox_walks_past_the_old_cap_and_a_restart_goes_on(self):
        self.first_look_over()
        self.app.config['accounts'] = [MAIL]
        self.choose('work', 'all')
        FakeGmail.messages = {'m1': mail(1, '2026-01-10T10:00:00+00:00'), 'm2': mail(2, '2021-03-01T10:00:00+00:00', 'Lease'),
                              'm3': mail(3, '2009-06-01T10:00:00+00:00', 'Old offer')}
        FakeGmail.pages = {None: {'messages': [{'id': 'm1'}, {'id': 'm2'}], 'nextPageToken': 'p2'}, 'p2': {'messages': [{'id': 'm3'}]}}
        with mock.patch.object(self.app, 'history_bookings', return_value=False):
            self.assertTrue(self.app.history_step())
            again = object.__new__(a.App); again.__dict__.update(self.app.__dict__)  # a restart between two steps
            self.assertTrue(again.history_step())
            self.assertFalse(again.history_step())
        self.assertTrue(FakeGmail.reads[0][1]['q'].startswith('after:86400 before:'))  # 1970-01-02: every reader's "after:"
        self.assertEqual(FakeGmail.reads[-1][0], 'messages/m3')
        self.assertEqual(self.rows('SELECT source_id,history FROM events ORDER BY source_id'), [('m1', 1), ('m2', 1), ('m3', 1)])
        with self.store.connect() as db:
            self.assertEqual(history.progress(db, ['work'])['work'], {'back_to': '2009-06', 'done': True, 'kept': 3})
        self.choose('work', '365')  # shallower: what came in stays, nothing more is read
        reads = len(FakeGmail.reads)
        with mock.patch.object(self.app, 'history_bookings', return_value=False):
            self.assertFalse(self.app.history_step())
        self.assertEqual((len(FakeGmail.reads), len(self.rows())), (reads, 3))

    def test_a_deep_walk_never_holds_back_another_connections_year(self):
        self.first_look_over()
        self.app.config['accounts'] = [MAIL, CAL]
        with self.store.connect() as db:  # the mailbox is far into "all"; the calendar has not started
            history.choose(db, 'work', 'all', NOW)
            history.save(db, 'work', {'upper': '2026-10-29T09:00:00+00:00', 'target': history.FLOOR, 'token': 'p9'}, NOW, 900,
                         '2019-01-01T00:00:00+00:00', False, history.ALL_DAYS)
        with self.store.connect() as db:
            self.assertEqual([x['id'] for x in self.app.history_order(db, self.app.history_accounts(), NOW)], ['cal', 'work'])
        FakeCalendar.items = []
        self.assertTrue(self.app.history_step())
        self.assertEqual((len(FakeCalendar.reads), FakeGmail.reads), (1, []))  # the calendar's year went first
        with self.store.connect() as db:  # two walks inside the old cap: the one stepped longest ago goes first
            history.save(db, 'work', {'upper': '2026-10-29T09:00:00+00:00', 'target': '2025-11-06T09:00:00+00:00'}, '2026-11-06T08:00:00+00:00')
            db.execute("UPDATE history_backfill SET oldest='2026-05-01T00:00:00+00:00',done_at=NULL WHERE account_id='work'")
            db.execute("UPDATE history_backfill SET done_at=NULL,updated_at=? WHERE account_id='cal'", (NOW,))
            self.assertEqual([x['id'] for x in self.app.history_order(db, self.app.history_accounts(), NOW)], ['work', 'cal'])

    def test_a_calendar_reads_two_years_at_a_time_back_to_the_floor(self):
        self.first_look_over()
        self.app.config['accounts'] = [CAL]
        self.choose('cal', 'all')
        FakeCalendar.items = []
        steps = 0
        while self.app.history_step():
            steps += 1
            self.assertLess(steps, 40)
        spans = [(dt.datetime.fromisoformat(r['timeMax']) - dt.datetime.fromisoformat(r['timeMin'])).days for r in FakeCalendar.reads]
        self.assertEqual(max(spans), app_history.CALENDAR_WINDOW_DAYS)  # never wider than before "all"
        self.assertEqual(FakeCalendar.reads[-1]['timeMin'], history.FLOOR)
        self.assertEqual(steps, len(FakeCalendar.reads))  # 56 years of empty calendar: one read per two years
        self.assertLess(steps, 30)

    def test_whatsapp_skips_empty_years_fast_and_reads_found_chats_a_week_at_a_time(self):
        self.first_look_over()
        self.app.config['accounts'] = [WA]
        self.choose('wa', 'all')
        FakeWhatsApp.rows = [wa_row(n, f'2026-{m:02d}-15T10:00:00Z') for n, m in ((1, 3), (2, 6))] + [wa_row(3, '2016-05-04T10:00:00Z', 'First chat')]
        steps = 0
        while self.app.history_step():
            steps += 1
            self.assertLess(steps, 400)
        self.assertEqual(sorted(r[0] for r in self.rows('SELECT body FROM events')), ['First chat', 'Hello', 'Hello'])
        inside = 730 // app_history.WHATSAPP_DAYS + 1  # within the old cap: a week a read, as before
        self.assertLess(steps, inside + 70)  # 2 to 56 years back: about a read a year, not 2,800 weekly ones
        reads = [(c[c.index('--after') + 1], c[c.index('--before') + 1]) for c in FakeWhatsApp.reads]
        widest = max((dt.datetime.fromisoformat(b) - dt.datetime.fromisoformat(f)).days for f, b in reads)
        self.assertEqual(widest, app_history.WHATSAPP_WIDE_DAYS)

    def test_a_whatsapp_message_right_where_two_reads_meet_comes_in(self):
        self.first_look_over()
        self.app.config['accounts'] = [WA]
        with self.store.connect() as db:
            history.choose(db, 'wa', 'all', NOW)
            history.save(db, 'wa', {'joined': True, 'upper': '2026-10-29T09:00:00+00:00', 'target': history.FLOOR,
                                    'cursor': '2026-09-08T00:00:00+00:00'}, NOW, 0, None, False, history.ALL_DAYS)
        FakeWhatsApp.rows = [wa_row(1, '2026-09-01T00:00:00Z', 'On the hour')]
        for _ in range(2):
            self.assertTrue(self.app.history_step())
        self.assertEqual([r[0] for r in self.rows('SELECT body FROM events')], ['On the hour'])

    def test_a_full_widened_whatsapp_read_is_read_again_a_week_at_a_time(self):
        self.first_look_over()
        self.app.config['accounts'] = [WA]
        with self.store.connect() as db:
            history.choose(db, 'wa', 'all', NOW)
            history.save(db, 'wa', {'joined': True, 'upper': '2026-10-29T09:00:00+00:00', 'target': history.FLOOR,
                                    'cursor': '2020-01-01T00:00:00+00:00', 'span': 112}, NOW, 0, None, False, history.ALL_DAYS)
        FakeWhatsApp.rows = [wa_row(n, f'2019-12-{1 + n % 28:02d}T10:{n % 60:02d}:{n // 60 % 60:02d}Z') for n in range(app_history.WHATSAPP_LIMIT)]
        self.assertTrue(self.app.history_step())
        with self.store.connect() as db:
            state = history.get(db, 'wa')['state']
        self.assertEqual((state['cursor'], state['span'], self.rows()), ('2020-01-01T00:00:00+00:00', app_history.WHATSAPP_DAYS, []))
        self.assertTrue(self.app.history_step())
        last = FakeWhatsApp.reads[-1]
        self.assertEqual(last[last.index('--after') + 1][:19], '2019-12-24T23:59:59')  # a week now


if __name__ == '__main__':
    unittest.main()
