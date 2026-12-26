"""A press on a to-do answers within a second whatever the database is doing, and is never lost (machine/app/presses.py)."""
import json
import os
from pathlib import Path
import shutil
import sqlite3
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

from machine import message_seal
from machine.export import moving
import machine.main as machine_main
from machine.app import presses
from machine.owner_error import OwnerError
from machine import timeutil
from machine import work_removal


def note_age(kept, path):
    return path.stat().st_ctime - kept['at']


class Presses(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'events.sqlite'
        self.app = self.service()
        self.store = self.app.store
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                             'title': 'Evidence', 'body': 'Actual evidence', 'metadata': {}, 'deleted': False}])
        self.sid = self.store.suggest('task', 'Prepare a draft', 'I can draft this.', [1])['id']

    def service(self):
        app = object.__new__(machine_main.App)
        app.store, app.config, app.stop = machine_main.Store(self.path), {'accounts': []}, threading.Event()
        self.addCleanup(self.settled, app)
        return app

    def settled(self, app):
        end = time.monotonic() + 10
        while app._presses()['waiting'] and time.monotonic() < end:
            time.sleep(0.01)

    def args(self, choice='accept', n=1, **extra):
        return {'suggestion_id': self.sid, 'choice': choice, 'feedback': '', 'decision_id': f'click-{n}', **extra}

    def status(self):
        with self.store.connect() as db:
            return db.execute('SELECT status FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0]

    def notes(self):
        folder = self.path.parent / 'presses'
        return sorted(folder.iterdir()) if folder.exists() else []

    def left(self):
        """The notes still there once those of finished presses had their time to go: a press ends just before its note does."""
        end = time.monotonic() + 10
        while self.notes() and time.monotonic() < end:
            time.sleep(0.01)
        return self.notes()

    def locked(self):
        """Another writer holds the database."""
        db = sqlite3.connect(self.path, isolation_level=None, check_same_thread=False)
        db.execute('BEGIN IMMEDIATE')
        self.addCleanup(db.close)
        return db

    def test_a_quiet_machine_answers_with_the_result(self):
        self.assertEqual(self.app.press(self.args())['status'], 'accepted')
        self.assertEqual(self.status(), 'accepted')
        self.settled(self.app)
        self.assertEqual(self.left(), [])

    def test_a_refusal_known_in_time_is_the_answer(self):
        with self.assertRaises((OwnerError, ValueError)):
            self.app.press({**self.args(), 'suggestion_id': 'gone'})

    def test_a_locked_database_never_holds_or_fails_a_press(self):
        self.store.BUSY_TIMEOUT = 0.1  # past it a write fails: it goes again
        writer, begun = self.locked(), time.monotonic()
        self.assertEqual(self.app.press(self.args()), {'noted': True, 'status': 'accepted'})
        self.assertLess(time.monotonic() - begun, 5)  # the lock lasts until this test lets go
        self.assertEqual(len(self.notes()), 1)
        shown = {'suggestions': [{'id': self.sid, 'status': 'pending'}, {'id': 'other', 'status': 'pending'}]}
        self.app.presses_shown(shown)
        self.assertEqual([s['status'] for s in shown['suggestions']], ['accepted', 'pending'])
        writer.execute('ROLLBACK')
        self.settled(self.app)
        self.assertEqual((self.status(), self.left()), ('accepted', []))

    def test_presses_go_in_in_the_order_pressed(self):
        writer = self.locked()
        self.app.press(self.args('accept', 1))
        self.app.press(self.args('complete', 2))
        writer.execute('ROLLBACK')
        self.settled(self.app)
        self.assertEqual(self.status(), 'completed')

    def test_one_refused_after_its_answer_is_told(self):
        writer = self.locked()
        self.app.press(self.args('complete', 1))
        self.app.press({**self.args('accept', 2), 'suggestion_id': 'gone'})
        writer.execute('ROLLBACK')
        self.settled(self.app)
        status = {}
        self.app.presses_shown(status)
        self.assertEqual([f['id'] for f in status['press_failed']], ['click-2'])

    def test_a_restart_carries_out_what_was_noted_once(self):
        entry = presses.Press(self.args(), 'Mozilla')
        self.app._note_press(entry)
        again = self.service()
        again.presses_resume()
        self.settled(again)
        self.assertEqual((self.status(), self.left()), ('accepted', []))
        self.app._note_press(entry)  # carried out just before a crash took its note's deletion
        again.presses_resume()
        self.settled(again)
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM decisions WHERE choice='accept'").fetchone()[0], 1)

    def test_an_old_or_unreadable_note_is_dropped(self):
        folder = self.path.parent / 'presses'
        folder.mkdir()
        (folder / '1').write_bytes(b'not a note')
        (folder / '2').write_text('{"args": {}, "at": 1577836800}')
        self.app.presses_resume()
        self.assertEqual((self.notes(), self.status()), ([], 'pending'))

    def test_a_restored_note_is_never_carried_out(self):
        self.app._note_press(presses.Press(self.args(), None))
        note = self.notes()[0]
        kept = json.loads(note.read_bytes())
        shutil.copy2(note, note.with_name('restored'))  # a copy keeps the times a program can set, never its ctime
        note.unlink()
        with patch.object(presses, 'COPIED_SECONDS', note_age(kept, self.notes()[0]) - 0.001):
            self.app.presses_resume()
        self.assertEqual((self.notes(), self.status()), ([], 'pending'))

    def test_an_export_or_backup_leaves_the_notes_out(self):
        config = self.path.parent / 'config.json'
        config.write_text(json.dumps({'database': str(self.path), 'accounts': []}))
        self.app._note_press(presses.Press(self.args(), None))
        names = [name for _, _, name in moving.plan(config, workspace=self.path.parent / 'none', openclaw_home=self.path.parent / 'none')]
        self.assertIn('data/events.sqlite', names)
        self.assertEqual([n for n in names if 'presses' in n], [])

    def test_removing_a_fleets_data_takes_the_notes(self):
        self.app._note_press(presses.Press(self.args(), None))
        work_removal._drop_files({'database': str(self.path)}, {}, ())
        self.assertEqual(self.notes(), [])

    def test_a_note_is_private_and_sealed_when_messages_are(self):
        self.store.sealer = message_seal.Sealer(os.urandom(32))
        entry = presses.Press(self.args('other', feedback='a private word'), None)
        self.app._note_press(entry)
        self.assertNotIn(b'private word', entry.path.read_bytes())
        self.assertEqual(entry.path.stat().st_mode & 0o777, 0o600)


if __name__ == '__main__':
    unittest.main()
