"""Background steps that run every few seconds look without the database's write lock and take it only for what they
found: held while they opened photos and messages, it kept presses, saves and a review's result waiting for up to 20
seconds, and past that they failed ("database is locked")."""
import contextlib
import sqlite3
import unittest
from unittest import mock

from machine.people import follow_ups
import test_feedback_prompts
import test_fleet
import test_follow_ups
import test_whatsapp_images
import test_whatsapp_voice
from machine.sources import whatsapp_images


class LookBeforeLock(unittest.TestCase):
    def made(self, case):
        """Another test case's set-up, cleaned up with this one."""
        made = case(next(n for n in dir(case) if n.startswith('test_')))
        made.setUp()
        self.addCleanup(made.doCleanups)
        return made

    @contextlib.contextmanager
    def held(self, store):
        """Someone else holds the write lock, and a step that wants it fails at once instead of after 20 seconds."""
        other = sqlite3.connect(store.path, timeout=0)
        try:
            other.execute('BEGIN IMMEDIATE')
            with mock.patch.object(store, 'BUSY_TIMEOUT', 0):
                yield
        finally:
            other.rollback()
            other.close()

    def free(self, store, seen):
        """Notes whether the write lock is free now."""
        other = sqlite3.connect(store.path, timeout=0)
        try:
            other.execute('BEGIN IMMEDIATE')
            seen.append(True)
        except sqlite3.OperationalError:
            seen.append(False)
        finally:
            other.close()

    def test_photos_with_nothing_to_do(self):
        case = self.made(test_whatsapp_images.PhotoTests)
        case.turn_on()
        case.sync(test_whatsapp_images.WORK, test_whatsapp_images.raw())
        app = case.app()
        self.assertEqual(app.whatsapp_photo_step(test_whatsapp_images.answered(test_whatsapp_images.READ)), 1)
        app.whatsapp_photo_step()  # settles what a first step does once
        with self.held(case.store):
            self.assertEqual(app.whatsapp_photo_step(), 0)

    def test_a_photo_file_is_sealed_again_all_the_same(self):
        case = self.made(test_whatsapp_images.PhotoTests)
        case.turn_on()
        case.sync(test_whatsapp_images.WORK, test_whatsapp_images.raw())
        case.app().whatsapp_photo_step(test_whatsapp_images.answered(test_whatsapp_images.READ))
        path = whatsapp_images.folder(case.config) / case.photos()[0]['id']
        sealed = path.read_bytes()
        path.write_bytes(test_whatsapp_images.PNG)
        case.app().whatsapp_photo_step()
        self.assertNotEqual(path.read_bytes(), test_whatsapp_images.PNG)
        self.assertEqual(path.read_bytes()[:4], sealed[:4])

    def test_voice_notes_with_nothing_to_do(self):
        case = self.made(test_whatsapp_voice.VoiceTests)
        app = case.app()
        case.step(app)
        with self.held(case.store):
            self.assertEqual(case.step(app), 0)

    def test_no_change_request_to_ask_for(self):
        case = self.made(test_feedback_prompts.FeedbackPrompts)
        app = case.app()
        with self.held(case.store):
            app.feedback_prompt_step(sender=lambda row: self.fail('nothing to send'))

    def test_claims_open_the_emails_without_the_lock(self):
        case = self.made(test_fleet.Fleet)
        shared = test_fleet.mail('work', 1, 'sam@client.example', 'owner@acme.example', cc=test_fleet.TEAM, message_id='<deal@client.example>')
        case.store.commit_page('work', {}, [shared])
        case.card('pending', shared['source_id'])
        case.fleet.set_rule('work', 'pat1', 'handling', 'always')
        seen, real = [], case.fleet.claim_match

        def match(*args):
            self.free(case.store, seen)
            return real(*args)
        with mock.patch.object(case.fleet, 'claim_match', match):
            case.fleet.claims_round()
        self.assertTrue(seen)
        self.assertNotIn(False, seen)

    def test_follow_ups_with_nothing_due_read_without_the_lock(self):
        case = self.made(test_follow_ups.FollowUps)
        seen, real = [], follow_ups.plan

        def plan(db, *args, **kw):
            self.free(case.store, seen)
            return [{**x, 'state': 'waiting'} for x in real(db, *args, **kw)]
        with mock.patch.object(follow_ups, 'plan', plan), mock.patch.object(follow_ups, 'any_on', return_value=True):
            self.assertEqual(case.app().follow_up_step(), {'drafted': 0})
        self.assertTrue(seen)
        self.assertNotIn(False, seen)


if __name__ == '__main__':
    unittest.main()
