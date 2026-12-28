"""Search in text written without spaces, and nothing of it where there is none (machine/unspaced.py). All text is made up."""
import contextlib
import datetime as dt
import sqlite3
import tempfile
import unittest
import unittest.mock
import zoneinfo
from pathlib import Path

from machine import message_seal, unspaced
from machine.app import unspaced_step
from machine.main import Store
from machine.search import embeddings
from machine.store import seal_all

LATIN = ['The budget meeting moved to Thursday', 'Grüße aus München, das Café öffnet später', 'Встреча по бюджету в четверг', 'اجتماع الميزانية يوم الخميس']
OTHER = {1: 'Zoomの予算会議は木曜日に延期されました。', 2: '季度预算会议改到星期四下午', 3: 'ประชุมงบประมาณเลื่อนเป็นวันพฤหัสบดี', 4: '新しいノートパソコンが届きました'}


class Unspaced(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.store = Store(Path(self.folder.name) / 'events.sqlite', protect=True)
        self.assertTrue(self.store.protected)
        self.count = 0
        room = unittest.mock.patch.object(unspaced_step, 'free_disk', return_value=True)
        self.room = room.start()
        self.addCleanup(room.stop)
        day = unittest.mock.patch.object(unspaced_step, 'NIGHT', ('', ''))  # whenever this runs
        if 'night' not in self._testMethodName:
            day.start()
            self.addCleanup(day.stop)

    def put(self, *texts):
        ids = []
        with self.store.connect() as db:
            for text in texts:
                self.count += 1
                ids.append(db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,deleted,content_hash,ingested_at) "
                                      "VALUES('a',?,'gmail.message','2026-12-01T10:00:00+00:00',?,?,'{}',0,'h','2026-12-01T10:00:00+00:00')",
                                      (f's{self.count}', f'{self.count}', text)).lastrowid)
        return ids

    def find(self, query):
        with self.store.connect() as db:
            return set(embeddings.fts_ids(db, ['a'], query, 30))

    def through(self):
        for _ in range(20):
            if not unspaced_step.step(self.store):
                return
        self.fail('never done')

    def sql(self, text, *args):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute(text, args)]

    def index(self):
        """What the index holds, word by word: compared with one made at once from the messages."""
        with self.store.connect() as db:
            db.execute("INSERT INTO event_search(event_search) VALUES('integrity-check')")
            db.execute("CREATE VIRTUAL TABLE temp.seen USING fts5vocab(main,event_search,instance)")
            found = sorted(tuple(r) for r in db.execute('SELECT term,doc,col,offset FROM temp.seen'))
            db.execute('DROP TABLE temp.seen')
            return found

    def expected(self, pairs=True):
        words = self.store.sealer.words_and_pairs if pairs else self.store.sealer.words
        return sorted((w, i, c, n) for i, t, b in self.sql('SELECT id,title,body FROM events') for c, text in (('title', t), ('body', b)) for n, w in enumerate(words(text).split()))

    def test_a_word_inside_a_sentence_is_found(self):
        ja, zh, th, laptop = self.put(*OTHER.values())
        self.assertEqual(self.find('会議'), set())
        self.through()
        self.assertEqual(self.find('予算会議'), {ja})
        self.assertEqual(self.find('木曜日'), {ja})
        self.assertEqual(self.find('预算'), {zh})
        self.assertEqual(self.find('งบประมาณ'), {th})
        self.assertEqual(self.find('ノートパソコン'), {laptop})
        with self.store.connect() as db:
            self.assertEqual(embeddings.fts_ids(db, ['a'], '予算会議はいつに延期されましたか', 1), [ja])  # a question
        later, = self.put('予算会議の議事録です')  # as it comes in
        self.assertEqual(self.find('議事録'), {later})
        self.assertEqual(self.index(), self.expected())

    def test_mixed_text_is_found_by_either(self):
        mixed, = self.put('明日のZoom会議でAtlas計画を話します')
        self.through()
        for query in ('Zoom', 'atlas', '会議', '計画', 'Zoom会議', 'Atlas 計画'):
            self.assertEqual(self.find(query), {mixed}, query)
        with self.store.connect() as db:
            self.assertEqual(len(self.store.events(['a'], '会議 Atlas')), 1)
            self.assertEqual(embeddings.title_ids(db, ['a'], '会議', 5), [])  # in the text, not in the title

    def test_other_databases_stay_as_they_are(self):
        self.put(*LATIN * 20)
        with self.store.connect() as db:
            before = message_seal.triggers(db), self.index(), db.execute('PRAGMA page_count').fetchone()[0]
        self.through()
        with self.store.connect() as db, unittest.mock.patch.object(message_seal.unspaced, 'index_words', side_effect=AssertionError):
            self.assertIsNone(unspaced.on(db))
            self.assertEqual((message_seal.triggers(db), self.index(), db.execute('PRAGMA page_count').fetchone()[0]), before)
            self.assertFalse([sql for sql in message_seal.triggers(db).values() if 'mc_pairs' in sql])
        with unittest.mock.patch.object(self.store.sealer, 'words_and_pairs', side_effect=AssertionError):  # new ones neither
            self.put(*LATIN)
            self.find('budget Café')
        with unittest.mock.patch.object(unspaced_step, '_look', wraps=unspaced_step._look) as look:  # and is looked through once
            unspaced_step.step(self.store)
            self.assertEqual(look.call_count, 2)  # the new ones, and that nothing is left
            unspaced_step.step(self.store)
            self.assertEqual(look.call_count, 3)

    def test_a_change_or_deletion_takes_out_what_went_in(self):
        ids = self.put(*OTHER.values(), *LATIN, *OTHER.values())
        with unittest.mock.patch.object(unspaced_step, 'ROWS', 3):
            self.step_once()  # finds one: on
            self.step_once()  # the newest three have their pairs, the others not
        self.assertEqual(self.sql("SELECT n FROM data_stamps WHERE name='search_pairs'"), [(ids[-3],)])
        for i in (ids[0], ids[-1]):
            with self.store.connect() as db:
                db.execute("UPDATE events SET body='歯医者の予約' WHERE id=?", (i,))
        for i in (ids[1], ids[-2]):
            with self.store.connect() as db:
                db.execute('DELETE FROM events WHERE id=?', (i,))
        self.through()
        self.assertEqual(self.index(), self.expected())
        self.assertEqual(self.find('歯医者'), {ids[0], ids[-1]})

    def step_once(self):
        """One batch."""
        locked = iter([False, True])
        with unittest.mock.patch.object(unspaced_step.backup, 'RUNNING') as running:
            running.locked = lambda: next(locked)
            self.assertTrue(unspaced_step.step(self.store))

    def test_it_waits_for_a_backup_room_and_a_stop(self):
        self.put(*OTHER.values())
        with unittest.mock.patch.object(unspaced_step.backup, 'RUNNING') as running:
            running.locked.return_value = True
            self.assertTrue(unspaced_step.step(self.store))
        self.assertTrue(unspaced_step.step(self.store, lambda: True))
        self.assertEqual(self.sql("SELECT name FROM data_stamps WHERE name GLOB 'search_*'"), [])
        self.step_once()
        self.room.return_value = False
        self.assertTrue(unspaced_step.step(self.store))
        self.assertEqual(self.find('会議'), set())
        self.room.return_value = True
        self.through()
        self.assertEqual(len(self.find('会議')), 1)

    def test_not_at_night(self):
        self.put(*OTHER.values())
        self.step_once()
        self.step_once()
        for at, works in (('00:30:00', False), ('02:29:59', False), ('02:30:00', True), ('00:29:59', True)):  # Brussels is an hour ahead
            with unittest.mock.patch.object(unspaced_step.timeutil, 'clock', return_value=dt.datetime.fromisoformat(f'2026-12-02T{at}+00:00')), \
                    unittest.mock.patch.object(unspaced_step.timeutil, 'local_tz', return_value=zoneinfo.ZoneInfo('Europe/Brussels')), \
                    unittest.mock.patch.object(unspaced_step, '_back', side_effect=RuntimeError):
                with self.store.connect() as db:
                    unspaced.reached(db, 3)
                with self.assertRaises(RuntimeError) if works else contextlib.nullcontext():
                    self.assertTrue(unspaced_step.step(self.store))

    def test_a_restart_halfway_goes_on_from_there(self):
        self.put(*[OTHER[n % 4 + 1] for n in range(30)])
        with unittest.mock.patch.object(unspaced_step, 'ROWS', 4):
            for _ in range(4):
                self.step_once()
            halfway = self.sql("SELECT n FROM data_stamps WHERE name='search_pairs'")[0][0]
            self.assertTrue(1 < halfway < 30)
            back, seen = unspaced_step._back, []

            def killed(db, since):
                back(db, since)
                raise KeyboardInterrupt  # in the middle of a batch: nothing of it stays
            with unittest.mock.patch.object(unspaced_step, '_back', killed), self.assertRaises(KeyboardInterrupt):
                unspaced_step.step(self.store)
            self.store = Store(self.store.path, protect=True)
            self.assertEqual(self.sql("SELECT n FROM data_stamps WHERE name='search_pairs'"), [(halfway,)])
            with unittest.mock.patch.object(unspaced_step, '_back', lambda db, since: (seen.append(since), back(db, since))):
                self.through()
        self.assertEqual(seen[0], halfway)
        self.assertEqual(self.index(), self.expected())

    def test_after_a_rollback_it_is_gone_through_again(self):
        self.put(*OTHER.values())
        self.through()
        with self.store.connect() as db:  # the earlier version puts its own triggers back
            for name, sql in message_seal.SEARCH_SEALED.items():
                db.execute(f'DROP TRIGGER {name}')
                db.execute(sql)
        new, = self.put('予算の件')
        with self.store.connect() as db:
            db.execute("UPDATE events SET body='歯医者の予約' WHERE id=1")
            message_seal.seal_new(db)
        self.through()
        self.assertEqual(self.find('予算') & {new}, {new})
        self.assertEqual(self.find('歯医者'), {1})
        with self.store.connect() as db:
            db.execute("INSERT INTO event_search(event_search) VALUES('integrity-check')")

    def test_opened_and_protected_again(self):
        self.put(*OTHER.values())
        self.through()
        with self.store.connect() as db:
            message_seal.rebuild_search(db)
        self.assertEqual(self.index(), self.expected())
        with self.store.connect() as db:
            seal_all.unprotect(db)
            self.assertIsNone(unspaced.on(db))
            self.assertFalse([sql for sql in message_seal.triggers(db).values() if 'mc_' in sql])
            seal_all.protect(db)
        self.through()
        self.assertEqual(self.index(), self.expected())

    def test_nothing_readable_in_the_index(self):
        self.put(*OTHER.values())
        self.through()
        self.assertFalse([w for w, *_ in self.index() if not w.isascii() or len(w) != 13])
        with self.assertRaises(sqlite3.OperationalError), sqlite3.connect(self.store.path) as raw:
            raw.execute("UPDATE events SET body='x'")


if __name__ == '__main__':
    unittest.main()
