"""New WhatsApp, Telegram and Signal messages within seconds (machine/sources/live_arrival.py): a new message in the
helper's local store wakes its collector, a heartbeat doesn't, a burst is one wake, and a woken read reads only what is
new. A made-up Telegram mirror store on disk stands in for the helper; nothing talks to a service and nothing is sent."""
import datetime as dt
import json
import os
import sqlite3
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from seams import patch_everywhere
from machine.todos import check_now
import machine.main as machine_main
from machine.sources import live_arrival
from machine.sources import telegram as telegram_source
from machine.chat_stores import telegram_store as ts


def mirror(folder):
    """A Telegram mirror's store with one chat and no messages, as the mirror leaves it."""
    seal = ts.sealer(folder)
    db = ts.connect(folder)
    ts.set_state(db, identity=ts.identity(4242))
    db.execute("INSERT INTO chats(id, kind, name, skipped, updated_at) VALUES ('7','dm',?,'',?)", (seal.seal('Sam Example'), ts.now()))
    db.commit()
    return db, seal


def arrive(db, seal, mid, at=None):
    """The helper saves a message the moment it arrives."""
    db.execute('INSERT INTO messages(chat_id, msg_id, from_me, sender_id, sender_name, text, occurred_at) VALUES (?,?,?,?,?,?,?)',
               ('7', mid, 0, '7', seal.seal('Sam Example'), seal.seal(f'Message {mid}'), at or ts.now()))
    db.commit()


class QuietMirror(unittest.TestCase):
    """A mirror whose service stopped, or can't reach Telegram: its store still reads fine, so its card says it."""

    def test_a_mirror_that_stopped_without_a_word_shows_on_its_card(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        db, seal = mirror(str(Path(tmp.name) / 'tg'))
        self.addCleanup(db.close)
        account = {'id': 'tg', 'service': 'telegram', 'store': str(Path(tmp.name) / 'tg'), 'identity_sha256': ts.identity(4242), 'boundary': 'personal'}
        store = machine_main.Store(Path(tmp.name) / 'events.sqlite')
        at = dt.datetime.fromisoformat(ts.now())
        error = lambda: store.snapshot([account])['connectors'][0]['error']

        def read(minutes):
            stamp = (at + dt.timedelta(minutes=minutes)).isoformat()
            with patch_everywhere(machine_main, 'now', side_effect=lambda: stamp):
                telegram_source.sync_telegram(store, {}, account)
                return error()
        ts.set_state(db, last_ok=at.isoformat())
        self.assertIsNone(read(5))
        self.assertIsNone(read(600))  # the computer just woke: the mirror gets the time to be back
        self.assertEqual(read(635), 'telegram_offline')
        ts.set_state(db, last_ok=(at + dt.timedelta(minutes=636)).isoformat())
        self.assertIsNone(read(640))


class Clock:
    def __init__(self): self.t = 1000.0
    def __call__(self): return self.t


class Watching(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = str(Path(self.tmp.name) / 'tg')
        self.db, self.seal = mirror(self.folder)
        self.addCleanup(self.db.close)
        self.account = {'id': 'tg', 'service': 'telegram', 'store': self.folder}
        self.clock, self.woken = Clock(), []
        self.watch = live_arrival.Watch(self.clock)

    def look(self, accounts=None):
        self.watch.look(accounts if accounts is not None else [self.account], self.woken.append)

    def test_a_new_message_wakes_its_source_and_a_heartbeat_does_not(self):
        self.look()
        self.assertEqual(self.woken, [])  # the first look only notes where the store stands
        ts.set_state(self.db, last_ok=ts.now())  # the mirror's own minute heartbeat: the files change, no message
        self.look()
        self.assertEqual(self.woken, [])
        arrive(self.db, self.seal, 1)
        self.look()
        self.assertEqual(self.woken, ['tg'])
        self.look()
        self.assertEqual(self.woken, ['tg'])  # nothing new since

    def test_a_burst_is_one_wake_and_the_next_waits_out_the_gap(self):
        self.look()
        for mid in range(1, 31):
            arrive(self.db, self.seal, mid)
        self.look()
        self.assertEqual(self.woken, ['tg'])  # 30 messages, one read
        arrive(self.db, self.seal, 31)
        self.clock.t += live_arrival.WAKE_GAP - 1
        self.look()
        self.assertEqual(self.woken, ['tg'])  # within the gap: kept for later, never dropped
        self.clock.t += 1
        self.look()
        self.assertEqual(self.woken, ['tg', 'tg'])

    def test_only_own_chat_stores_with_signals_on(self):
        for mid, other in enumerate(({**self.account, 'shared': True}, {**self.account, 'signals': False},
                                     {**self.account, 'service': 'gmail'}, {'id': 'tg', 'service': 'telegram'}), 100):
            watch = live_arrival.Watch(self.clock)
            watch.look([other], self.woken.append)
            arrive(self.db, self.seal, mid)
            watch.look([other], self.woken.append)
            self.assertEqual((self.woken, watch.seen), ([], {}))

    def test_a_store_it_cannot_read_wakes_on_a_change_and_a_disconnected_one_is_forgotten(self):
        path = Path(self.tmp.name) / 'wa'
        path.mkdir()
        sqlite3.connect(path / 'wacli.db').execute('CREATE TABLE other(x)').connection.commit()
        account = {'id': 'wa', 'service': 'whatsapp', 'store': str(path)}
        self.look([account])
        db = sqlite3.connect(path / 'wacli.db')
        db.execute('INSERT INTO other VALUES (1)')
        db.commit()
        db.close()
        later = (path / 'wacli.db').stat().st_mtime_ns + live_arrival.LOOK_SECONDS * 10**9
        os.utime(path / 'wacli.db', ns=(later, later))  # looks are seconds apart; two writes here can get the same file time
        self.look([account])
        self.assertEqual(self.woken, ['wa'])  # a wacli whose table it can't read: any change wakes, at most once a gap
        self.look([])
        self.assertEqual((self.watch.seen, self.watch.woke), ({}, {}))


class Window(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.store = machine_main.Store(Path(self.tmp.name) / 'events.sqlite')
        self.account = {'id': 'tg', 'service': 'telegram', 'poll_seconds': 300}
        self.stamp = dt.datetime(2026, 12, 8, 12, tzinfo=dt.timezone.utc)

    def test_full_read_first_and_once_a_round_a_woken_one_reads_only_what_is_new(self):
        week = self.stamp - dt.timedelta(days=7)
        self.assertEqual(live_arrival.window(self.store, {}, self.account, self.stamp), (week, True))  # no read yet, or one from before
        self.store.commit_page('tg', {'mode': 'incremental', 'before': self.stamp.isoformat()}, [])
        self.assertEqual(live_arrival.window(self.store, {}, self.account, self.stamp), (week, True))
        last = self.stamp - dt.timedelta(seconds=40)
        self.store.commit_page('tg', {'mode': 'incremental', 'full_at': (self.stamp - dt.timedelta(seconds=100)).isoformat(), 'before': last.isoformat()}, [])
        self.assertEqual(live_arrival.window(self.store, {}, self.account, self.stamp), (last - dt.timedelta(seconds=live_arrival.QUICK_MARGIN), False))
        later = self.stamp + dt.timedelta(seconds=300 - live_arrival.FULL_SLACK - 100)
        self.assertEqual(live_arrival.window(self.store, {}, self.account, later), (later - dt.timedelta(days=7), True))  # its round: all of it
        earlier = self.stamp - dt.timedelta(seconds=200)  # the clock went back: all of it
        self.assertEqual(live_arrival.window(self.store, {}, self.account, earlier)[1], True)

    def test_a_woken_read_keeps_the_full_reads_counts(self):
        state = live_arrival.keep_read({}, True, 'a', 'b', '2026-12-08T10:00:00+00:00', available_messages=500)
        self.assertEqual((state['full_at'], state['available_messages']), ('b', 500))
        live_arrival.keep_read(state, False, 'x', 'c', None, available_messages=2)
        self.assertEqual((state['after'], state['before'], state['full_at'], state['available_messages'], state['source_latest_message']),
                         ('a', 'c', 'b', 500, '2026-12-08T10:00:00+00:00'))


class EndToEnd(unittest.TestCase):
    """The real collector, the real watch and the real Telegram read: the time from the helper saving a message to it
    being an event on the Machine."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = str(Path(self.tmp.name) / 'tg')
        self.db, self.seal = mirror(self.folder)
        self.addCleanup(self.db.close)
        self.store = machine_main.Store(Path(self.tmp.name) / 'events.sqlite')
        self.account = {'id': 'tg', 'service': 'telegram', 'transport': 'telegram_mirror', 'store': self.folder,
                        'identity_sha256': ts.identity(4242), 'poll_seconds': 300}
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.stop = self.store, threading.Event()
        self.app.config = {'accounts': [self.account]}
        self.app.check, self.app.collector_wakes, self.app.collector_reads, self.app.collector_resting = check_now.Check(), {}, {}, set()
        self.threads = []
        self.addCleanup(self.stop)
        self.reads = []
        real = telegram_source.Telegram.messages
        def messages(source, after):
            self.reads.append(after)
            return real(source, after)
        patcher = patch.object(telegram_source.Telegram, 'messages', messages)
        patcher.start()
        self.addCleanup(patcher.stop)

    def start(self, work, *args):
        self.threads.append(threading.Thread(target=work, args=args, daemon=True))
        self.threads[-1].start()

    def stop(self):
        """The workers are done before their folder goes: one still writing there failed its removal."""
        self.app.stop.set()
        for wake in self.app.collector_wakes.values():
            wake.set()
        for thread in self.threads:
            thread.join(20)
            self.assertFalse(thread.is_alive())

    def arrived(self, mid):
        with self.store.connect() as db:
            return any(json.loads(r[0])['message_id'] == mid for r in db.execute("SELECT metadata FROM events WHERE kind='telegram.message'"))

    def wait(self, test, seconds):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            if test():
                return True
            time.sleep(0.05)
        return False

    def test_a_new_message_is_in_within_seconds_and_read_from_shortly_before(self):
        arrive(self.db, self.seal, 1, (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=2)).isoformat())
        with patch.object(machine_main.App, 'resume_wait', return_value=0):
            self.start(self.app.collector, self.account)
            self.assertTrue(self.wait(lambda: 'tg' in self.app.collector_resting, 20))
            self.assertTrue(self.arrived(1))  # the first read: the week
            self.start(self.app.live_arrival_worker)
            time.sleep(live_arrival.LOOK_SECONDS + 0.5)  # its first look notes where the store stands
            sent = time.monotonic()
            arrive(self.db, self.seal, 2)
            self.assertTrue(self.wait(lambda: self.arrived(2), 15))
            delay = time.monotonic() - sent
        self.assertLess(delay, 15)
        self.assertEqual(len(self.reads), 2)
        first, woken = (dt.datetime.fromisoformat(r) for r in self.reads)
        self.assertGreater(woken - first, dt.timedelta(days=6))  # the woken read reads only from shortly before the last one
        self.assertEqual(self.store.checkpoint('tg')['available_messages'], 1)  # the card keeps the week's count
        print(f'\nlive arrival: a new Telegram message was an event {delay:.1f} s after the helper saved it')


if __name__ == '__main__':
    unittest.main()
