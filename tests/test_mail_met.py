"""Who the owner wrote to and who wrote to them (machine/store/mail_met.py): right at any moment of its filling, after
any change to a mail, and the same when it is made again. Made-up mail in temporary databases, no live calls."""
import json
import random
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
from machine.store import mail_met

PEOPLE = ['ann@x.example', 'joann@x.example', 'bo@y.example', 'cy@y.example', 'dee@z.example']


def meta(rnd):
    some = rnd.sample(PEOPLE, rnd.randint(1, 3))
    mine = rnd.random() < .4
    return {'from': 'Me <me@x.example>' if mine else f'"{some[0].title()}" <{some[0]}>', 'to': ', '.join(some) if mine else 'me@x.example',
            'labels': ['SENT'] if mine else ['INBOX'], 'thread_id': 't'}


def asked(db):
    """The answer from the messages themselves, one by one."""
    out = {p: (False, None) for p in PEOPLE}
    for at, data in db.execute("SELECT occurred_at,metadata FROM events WHERE kind='gmail.message'").fetchall():
        m = json.loads(data)
        sent = 'SENT' in m.get('labels', [])
        for who in mail_met.ADDRESS.findall(str(m.get('to' if sent else 'from') or '').lower()):
            if who in out:
                wrote, first = out[who]
                out[who] = (True, first) if sent else (wrote, min(at, first or at))
    return out


class MailMet(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')

    def add(self, db, n, rnd, kind='gmail.message'):
        db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) VALUES(?,?,?,?,'','',?,'x','x')",
                   (f'a{n % 2}', f'm{n}', kind, f'2026-{rnd.randint(1, 12):02}-01T00:00:00+00:00', json.dumps(meta(rnd))))

    def rows(self, db):
        return sorted(map(tuple, db.execute('SELECT who,sent,at,event_id FROM mail_met')))

    def test_right_after_every_change_while_it_fills_and_the_same_made_again(self):
        rnd = random.Random(3)
        with patch.object(mail_met, 'PIECE', 4), self.store.connect() as db:
            for n in range(400):
                ids = [r[0] for r in db.execute('SELECT id FROM events')]
                what = rnd.choice(['add', 'add', 'add', 'step', 'delete', 'edit', 'date', 'gone', 'other', 'read'])
                if what == 'add' or not ids:
                    self.add(db, n, rnd)
                elif what == 'other':
                    self.add(db, n, rnd, 'calendar.event')
                elif what == 'step':
                    mail_met.step(db)
                elif what == 'delete':  # the newest too: its id never comes back
                    db.execute('DELETE FROM events WHERE id=?', (rnd.choice(ids + [max(ids)] * 3),))
                elif what == 'edit':
                    db.execute('UPDATE events SET metadata=? WHERE id=?', (json.dumps(meta(rnd)), rnd.choice(ids)))
                elif what == 'date':
                    db.execute("UPDATE events SET occurred_at='2025-01-01T00:00:00+00:00' WHERE id=?", (rnd.choice(ids),))
                elif what == 'gone':  # a tombstone keeps the row without its words
                    db.execute("UPDATE events SET deleted=1,metadata='{}' WHERE id=?", (rnd.choice(ids),))
                elif what == 'read':
                    left = db.execute('SELECT count(*) FROM mail_met_left').fetchone()[0]
                    one = rnd.choice(ids)
                    old = json.loads(db.execute('SELECT metadata FROM events WHERE id=?', (one,)).fetchone()[0])
                    db.execute('UPDATE events SET metadata=? WHERE id=?', (json.dumps({**old, 'labels': old.get('labels', []) + ['STARRED']}), one))
                    self.assertEqual(db.execute('SELECT count(*) FROM mail_met_left').fetchone()[0], left)  # a label is no reason to read it again
                self.assertEqual(mail_met.met(db, PEOPLE), asked(db), (n, what))
            while mail_met.step(db):
                pass
            full = self.rows(db)
            self.assertEqual(mail_met.met(db, PEOPLE), asked(db))
            db.execute("DELETE FROM events WHERE account_id='a1'")  # an account that goes
            self.assertEqual(mail_met.met(db, PEOPLE), asked(db))
            kept = self.rows(db)
            self.assertLess(len(kept), len(full))
            mail_met.rebuild(db)
            self.assertEqual(self.rows(db), [])
            self.assertEqual(mail_met.met(db, PEOPLE), asked(db))
            while mail_met.step(db):
                pass
            self.assertEqual(self.rows(db), kept)
            self.assertFalse(mail_met.step(db))  # nothing new: nothing written

    def test_a_missing_trigger_starts_it_over_at_the_next_start(self):
        rnd = random.Random(4)
        with self.store.connect() as db:
            self.add(db, 1, rnd)
            while mail_met.step(db):
                pass
            self.assertTrue(self.rows(db))
            db.execute('DROP TRIGGER mail_met_gone')
            db.execute('DELETE FROM events')
        store = machine_main.Store(self.store.path)
        with store.connect() as db:
            self.assertEqual(self.rows(db), [])
            self.assertEqual(mail_met.met(db, PEOPLE), asked(db))


if __name__ == '__main__':
    unittest.main()
