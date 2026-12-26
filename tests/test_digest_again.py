"""A digest that reached the owner nowhere (a computer that just woke, no network yet) is tried again that day; one that
went out, or may have, never goes twice. Every send here is a fake."""
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from machine import notify
from machine.sources import reading as sources
from machine import timeutil
from machine.app import notifications
from machine.delivery.telegram import DeliveryNotSent
from machine.main import App, Store
from pinned import pinned
from seams import patch_everywhere

SUB = {'endpoint': 'https://fcm.googleapis.com/fcm/send/abc', 'keys': {'p256dh': 'B' + 'x' * 86, 'auth': 'y' * 22}}
MORNING, EVENING = '2026-11-12T09:00:00+00:00', '2026-11-12T16:30:00+00:00'  # a Thursday


class DigestAgain(unittest.TestCase):
    def setUp(self):
        notify.reset_active()
        self.addCleanup(notify.reset_active)
        self.pin = self.enterContext(pinned(MORNING))
        tmp = self.enterContext(tempfile.TemporaryDirectory())
        self.store = Store(Path(tmp) / 'events.sqlite')
        self.app = object.__new__(App)
        self.app.store = self.store
        self.app.config = {'openclaw_workspace': tmp, 'accounts': [], 'dashboard_host': 'the-machine.example', 'dashboard_path': '/', 'digest_at': '08:30',
                           'evening_at': '16:30'}
        self.enterContext(patch_everywhere(timeutil, 'local_tz', return_value=timeutil.dt.timezone.utc))
        timeutil.set_work_hours({'start': '08:00', 'end': '18:00'})
        self.addCleanup(timeutil.set_work_hours, None)
        digest = notify.compose([], [], [{'title': 'Answer the school'}])
        self.enterContext(patch.object(self.app, 'digest', return_value=digest))
        self.enterContext(patch.object(self.app, 'evening_digest', return_value={**digest, 'push': {**digest['push'], 'tag': 'evening'}}))
        self.enterContext(patch.object(notifications.notify, 'there_since', return_value=True))
        self.pushes, self.answer = 0, 0

    def subscribe(self):
        self.app.action('push_subscribe', SUB, owner_dashboard=True)

    def push(self, _request):
        self.pushes += 1
        if isinstance(self.answer, Exception):
            raise self.answer
        return {'results': [{'endpoint': SUB['endpoint'], 'status': self.answer}]}

    def statuses(self):
        with self.store.connect() as db:
            return [r[0] for r in db.execute('SELECT status FROM notify_digests')]

    def again_and_once(self, step):
        self.subscribe()
        self.assertEqual(step(push=self.push), [])  # the push service can't be reached
        self.pin.move(minutes=1)
        self.assertIsNone(step(push=self.push))  # not at once
        self.pin.move(minutes=5)
        self.assertEqual(step(push=self.push), [])
        self.answer = 201
        self.pin.move(minutes=5)
        self.assertEqual(step(push=self.push), ['push'])
        self.pin.move(minutes=10)
        self.assertIsNone(step(push=self.push))
        self.assertEqual((self.pushes, self.statuses()), (3, ['sent']))

    def test_the_morning_one_goes_once_the_network_is_back(self):
        self.again_and_once(self.app.digest_step)

    def test_the_evening_one_too(self):
        timeutil.pin(EVENING)
        self.again_and_once(self.app.evening_step)

    def test_it_stops_when_the_morning_is_over(self):
        self.subscribe()
        self.assertEqual(self.app.digest_step(push=self.push), [])
        self.pin.move(hours=3)
        self.assertIsNone(self.app.digest_step(push=self.push))
        self.assertEqual(self.pushes, 1)

    def test_one_that_may_have_arrived_never_goes_twice(self):
        self.subscribe()
        self.answer = 504  # no answer in time
        self.assertEqual(self.app.digest_step(push=self.push), [])
        self.pin.move(minutes=30)
        self.assertIsNone(self.app.digest_step(push=self.push))
        self.assertEqual((self.pushes, self.statuses()), (1, ['not_sent']))

    def test_telegram_is_tried_again_only_when_it_surely_did_not_go(self):
        self.app.config['telegram_owner'] = '42'
        for error, tries in ((DeliveryNotSent('gateway_preflight_failed'), 2), (subprocess.TimeoutExpired('node', 60), 1)):
            with self.subTest(error=type(error).__name__):
                with self.store.connect() as db:
                    notify.ensure(db)
                    db.execute('DELETE FROM notify_digests')
                    notify.set_pref(db, 'digest', 'telegram', True)
                timeutil.pin(MORNING)
                told = []

                def tell(text, told=told, error=error):
                    told.append(text)
                    raise error

                self.assertEqual(self.app.digest_step(telegram_send=tell), [])
                self.pin.move(minutes=6)
                self.app.digest_step(telegram_send=tell)
                self.assertEqual(len(told), tries)

    def test_the_email_carries_one_id_for_the_day(self):
        """The control plane mails one id once, so a try whose answer got lost is no second email."""
        self.app.config.update(credentials={'fleet': 'fleet'}, fleet={'url': 'https://cp.example/api/fleet'})
        sent = []

        def answer(request, timeout):
            sent.append(json.loads(request.data)['delivery'])
            raise TimeoutError

        with patch_everywhere(sources, 'credential', return_value='token'), patch.object(notify.urllib.request, 'urlopen', answer), \
                patch.object(notify.mail, '__defaults__', (answer, None)):
            for step, at in ((self.app.digest_step, MORNING), (self.app.evening_step, EVENING)):
                timeutil.pin(at)
                self.assertEqual(step(), [])
                self.pin.move(minutes=6)
                self.assertEqual(step(), [])
        morning, evening = sent[:2], sent[2:]
        self.assertEqual((len(set(morning)), len(set(evening)), len(set(sent)), len(sent)), (1, 1, 2, 4))
        self.assertRegex(sent[0], '^[0-9a-f]{32}$')  # what cloud/notify_mail.py takes


if __name__ == '__main__':
    unittest.main()
