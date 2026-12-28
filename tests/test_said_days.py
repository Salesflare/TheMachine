"""Which days a message names (machine/store/said_days.py): dates in digits only, in every language alike; they come and go with the message, and
older messages are read a step at a time without missing or keeping one."""
import datetime as dt
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from machine.main import Store
from machine.store import said_days

SENT = dt.date(2026, 11, 9)


def message(n, body, **more):
    return {'account_id': 'work', 'source_id': f's{n}', 'kind': 'gmail.message', 'occurred_at': '2026-11-09T10:00:00+00:00', 'title': 'Plan', 'body': body, 'metadata': {}, 'deleted': False, **more}


class Named(unittest.TestCase):
    def test_a_date_in_digits_in_any_language(self):
        for text, days in {
                'See you on 2026-12-25.': ['2026-12-25'], 'Wir kommen am 5.12. an': ['2026-12-05'], 'le 25/12 à 10h': ['2026-12-25'], '打ち合わせは12月3日です': ['2026-12-03'],
                '12월 3일에 만나요': ['2026-12-03'], '会议 2027年1月8日': ['2027-01-08'], 'до 15.01.2027 включительно': ['2027-01-15'], 'op 15-01-27': ['2027-01-15'],
                'verso il 13/11': ['2026-11-13'], 'on 1/8': ['2026-08-01', '2027-01-08']}.items():
            self.assertEqual(said_days.named(text, SENT), days, text)

    def test_what_is_no_day(self):
        for text in ('24/7 support, 1/2 of it', 'version 3.10.2', 'at 10.0.0.1', 'call 02 511 45 12', '4.500,00 in all', '10-12 people', '99/99', '31/02', 'we meet on December 3', '45/12%', '2026-13-40', ''):
            self.assertEqual(said_days.named(text, SENT), [], text)

    def test_not_the_day_it_was_sent_and_not_a_whole_list(self):
        self.assertEqual(said_days.named('Today, 2026-11-09, about 2026-12-01', SENT), ['2026-12-01'])
        self.assertEqual(said_days.named(' '.join(f'2026-12-{n:02d}' for n in range(1, 20)), SENT), [])


class Kept(unittest.TestCase):
    PROTECT = None

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'events.sqlite'
        self.store = Store(self.path, protect=self.PROTECT)
        self.commit(message(1, 'On 2026-12-01'), message(2, 'Nothing'), message(3, 'From 2026-12-01 to 2026-12-04'))

    def commit(self, *events):
        self.store.commit_page('work', {}, list(events))

    def days(self):
        with self.store.connect() as db:
            ids = {r[0]: r[1] for r in db.execute('SELECT id,source_id FROM events')}
            return sorted((r[0], ids.get(r[1], r[1])) for r in db.execute("SELECT day,event_id FROM event_days"))

    ALL = [('2026-12-01', 's1'), ('2026-12-01', 's3'), ('2026-12-04', 's3')]

    def test_written_with_the_message_and_over_its_earlier_reading(self):
        self.assertEqual(self.days(), self.ALL)
        self.commit(message(1, 'Moved to 2026-12-02'))
        self.assertEqual(self.days(), [('2026-12-01', 's3'), ('2026-12-02', 's1'), ('2026-12-04', 's3')])

    def test_gone_with_the_message(self):
        self.commit(message(3, '', deleted=True))
        self.assertEqual(self.days(), self.ALL[:1])
        with self.store.connect() as db:
            db.execute("DELETE FROM events WHERE source_id='s1'")
        self.assertEqual(self.days(), [])

    def test_older_messages_a_step_at_a_time(self):
        with self.store.connect() as db:
            db.execute('DROP TABLE event_days')
        self.store = Store(self.path, protect=self.PROTECT)
        self.assertEqual(self.days(), [])
        self.commit(message(4, 'On 2026-12-09'))  # one that comes in meanwhile
        with mock.patch.object(said_days, 'PART', 2):
            self.assertTrue(said_days.walk(self.store.connect, seconds=0))
            self.assertEqual(self.days(), [('2026-12-01', 's3'), ('2026-12-04', 's3'), ('2026-12-09', 's4')])  # the newest first
            self.assertFalse(said_days.walk(self.store.connect, seconds=0))
        self.assertEqual(self.days(), sorted([*self.ALL, ('2026-12-09', 's4')]))
        self.assertFalse(said_days.walk(self.store.connect, seconds=0))
        self.store = Store(self.path, protect=self.PROTECT)  # the next start asks for nothing again
        with self.store.connect() as db:
            self.assertEqual(said_days.left(db), 0)

    def test_one_that_changes_or_goes_while_it_is_read(self):
        with self.store.connect() as db:
            db.execute('DELETE FROM event_days')
            said_days._mark(db, 3)
        named = said_days.named

        def meanwhile(text, sent):
            if '2026-12-04' in text:
                self.commit(message(3, 'Now 2026-12-08'), message(1, '', deleted=True))
            return named(text, sent)
        with mock.patch.object(said_days, 'named', meanwhile):
            said_days.walk(self.store.connect)
        self.assertEqual(self.days(), [('2026-12-08', 's3')])

    def test_a_missing_trigger_reads_all_again(self):
        with self.store.connect() as db:
            db.execute('DROP TRIGGER event_days_gone')
            db.execute("DELETE FROM events WHERE source_id='s1'")
        self.store = Store(self.path, protect=self.PROTECT)
        self.assertEqual(self.days(), [])
        said_days.walk(self.store.connect)
        self.assertEqual(self.days(), self.ALL[1:])

    def test_a_day_looks_only_in_the_accounts_asked(self):
        self.store.commit_page('home', {}, [message(9, 'On 2026-12-01', account_id='home')])
        with self.store.connect() as db:
            self.assertEqual(len(said_days.on(db, '2026-12-01', ['work'], 10)), 2)
            self.assertEqual(len(said_days.on(db, '2026-12-01', ['work', 'home'], 10)), 3)
            self.assertEqual(said_days.on(db, '', ['work'], 10), [])
            plan = ' '.join(r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + said_days.ON, {'day': 'x', 'read': 9, 'accounts': '[]', 'limit': 1}))
        self.assertNotIn('SCAN event_days', plan)
        self.assertNotIn('SCAN e ', plan)


class Sealed(Kept):
    PROTECT = True


if __name__ == '__main__':
    unittest.main()
