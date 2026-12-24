"""Push by kind of device (notify.DEVICES): Settings, Notifications has a Phone and a Desktop column instead of one Push
column. Phone is the mobile app and a phone's browser; Desktop the desktop app's robot and a computer's browser. The
old Push switch starts both; each kind of device then gets only the kinds it is on for, held while a dashboard is in
use as before, and the waiting email still goes for what nothing reached. Made-up to-dos only; every send is a fake."""
import unittest

from machine import notify
from machine.delivery import desk, push
from test_waiting_email import Base, Clock, LAPTOP, PHONE, ROBOT


class Migration(Base):
    def test_the_old_push_switch_starts_both_columns(self):
        with self.store.connect() as db:
            notify.ensure(db)
            db.executemany('INSERT INTO notify_prefs(key,value) VALUES(?,?)', [('todo.push', 'off'), ('result.push', 'on'), ('digest.telegram', 'on')])
            chosen = notify.prefs(db)
        self.assertEqual(chosen['todo'], {'phone': False, 'desktop': False, 'telegram': True, 'email': True})
        self.assertEqual(chosen['result'], {'phone': True, 'desktop': True, 'telegram': True, 'email': True})
        self.assertEqual(chosen['digest'], {'phone': True, 'desktop': True, 'telegram': True, 'email': True})  # never set: the default
        # One flipped: the other keeps what it had, and the old switch says "either is on" for an older release
        view = self.app.action('notify_set', {'kind': 'todo', 'channel': 'desktop', 'on': True}, owner_dashboard=True)
        self.assertEqual(view['prefs']['todo'], {'phone': False, 'desktop': True, 'telegram': True, 'email': True})
        with self.store.connect() as db:
            stored = dict(db.execute("SELECT key,value FROM notify_prefs WHERE key LIKE 'todo.%'").fetchall())
            self.assertEqual(stored, {'todo.push': 'on', 'todo.phone': 'off', 'todo.desktop': 'on'})
            self.assertTrue(notify.allowed(db, 'todo', 'push'))
            self.assertEqual(notify.push_to(db, 'todo'), ('desktop',))
        self.app.action('notify_set', {'kind': 'todo', 'channel': 'desktop', 'on': False}, owner_dashboard=True)
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT value FROM notify_prefs WHERE key='todo.push'").fetchone()[0], 'off')
            self.assertFalse(notify.allowed(db, 'todo', 'push'))
            self.assertEqual(notify.push_to(db, 'todo'), ())

    def test_which_kind_a_browser_is(self):
        for agent, kind in (('Mozilla/5.0 (Linux; Android 15) Mobile', 'phone'), ('Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X)', 'phone'),
                            ('Mozilla/5.0 (iPad; CPU OS 18_0 like Mac OS X)', 'phone'), ('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)', 'desktop'),
                            ('Mozilla/5.0 (Windows NT 10.0; Win64; x64)', 'desktop'), ('Mozilla/5.0 (X11; CrOS x86_64 14541.0.0)', 'desktop'),
                            ('', 'desktop')):  # not known (before this was kept): a desktop, as push.shown takes it
            with self.subTest(agent=agent):
                self.assertEqual(notify.device_kind(desk.computer(agent)), kind)
        self.assertEqual(desk.app('Mozilla/5.0 (X11; CrOS x86_64 14541.0.0)')['on'], None)  # still no desktop app for it

    def test_settings_count_each_kind_of_device(self):
        self.assertEqual(self.app.notify_view()['device_kinds'], {'phone': 0, 'desktop': 0})
        self.browser(PHONE, 'other'); self.phone_app()
        self.assertEqual(self.app.notify_view()['device_kinds'], {'phone': 2, 'desktop': 0})
        self.browser(LAPTOP, 'chromeos')
        self.app.desk_look(ROBOT, True)  # the desktop app, also without a browser's push
        view = self.app.notify_view()
        self.assertEqual(view['device_kinds'], {'phone': 2, 'desktop': 2})
        self.assertEqual(view['push_devices'], 3)


class Routing(Base):
    def setUp(self):
        super().setUp()
        self.browser(PHONE, 'other'); self.browser(LAPTOP, 'mac'); self.phone_app()

    def switch(self, kind, device, on):
        self.app.action('notify_set', {'kind': kind, 'channel': device, 'on': on}, owner_dashboard=True)

    def went(self):
        return sorted(s['endpoint'] for r in self.pushed for s in r['subscriptions']), len(self.woken)

    def test_both_on_every_device_gets_it(self):
        self.todo()
        self.assertEqual(self.went(), (sorted([PHONE, LAPTOP]), 1))

    def test_desktop_off_only_the_phones(self):
        self.switch('todo', 'desktop', False)
        self.todo()
        self.assertEqual(self.went(), ([PHONE], 1))

    def test_phone_off_only_the_computers(self):
        self.switch('todo', 'phone', False)
        self.todo()
        self.assertEqual(self.went(), ([LAPTOP], 0))
        self.switch('result', 'phone', False)  # other kinds keep their own
        self.assertEqual(push.reminder_channels(self.store, self.config, 'reminder')['push'], 3)  # two browsers and the app
        self.assertEqual(push.reminder_channels(self.store, self.config, 'todo')['push'], 1)  # the computer's browser

    def test_the_robot_is_a_desktop(self):
        # on a Linux computer, whose browser has no notifications on: the robot shows them there
        self.app.desk_look(ROBOT, True, on='linux')
        self.switch('todo', 'phone', False)
        self.todo(1)
        self.assertEqual(len(self.app.desk_look(ROBOT, True, on='linux')['notices']), 1)
        self.assertEqual(self.woken, [])
        desk.reset(); self.app.desk_look(ROBOT, True, on='linux')
        self.switch('todo', 'phone', True); self.switch('todo', 'desktop', False)
        self.pushed.clear(); self.later(10)
        self.todo(2)
        self.assertEqual(self.app.desk_look(ROBOT, True, on='linux'), {'notices': []})
        self.assertEqual(self.went(), ([PHONE], 1))

    def test_held_while_in_use_then_only_to_the_kinds_on(self):
        """Away or idle: a push after a minute, as ever; it still goes only where its kind is on at that moment."""
        self.switch('todo', 'phone', False)
        notify.mark_active(lambda: Clock.at.timestamp() - 10, client='desk', on=True)
        notify.mark_active(lambda: Clock.at.timestamp() - 5, client='desk', on=False)  # left it just now
        self.todo()
        self.assertEqual(self.went(), ([], 0))  # just left: held
        self.later(2)  # past AWAY_GRACE
        self.assertEqual(self.step(), ['push'])
        self.assertEqual(self.went(), ([LAPTOP], 0))

    def test_the_digest_follows_its_own_row(self):
        self.switch('digest', 'phone', False)
        with self.store.connect() as db:
            chosen = notify.prefs(db)['digest']
        digest = {'push': {'title': 'Good morning', 'body': '2 to-dos', 'url': './#digest=morning', 'tag': 'digest'}, 'text': 'x', 'subject': 'x'}
        self.assertEqual(self.app.digest_send(digest, {**chosen, 'email': False}, 'digest', '2026-11-12'), (['push'], 'sent'))
        self.assertEqual(self.went(), ([LAPTOP], 0))
        self.switch('digest', 'desktop', False)
        with self.store.connect() as db:
            chosen = notify.prefs(db)['digest']
        self.assertEqual(self.app.digest_send(digest, {**chosen, 'email': False}, 'digest', '2026-11-12'), ([], 'not_sent'))

    def test_a_fleet_question_pings_only_where_results_are_on(self):
        self.assertTrue(self.app.fleet_pings())
        self.switch('result', 'phone', False); self.switch('result', 'desktop', False)
        self.config.pop('telegram_owner')
        self.assertFalse(self.app.fleet_pings())


class Fallback(Base):
    """The waiting email, per kind of device: what a phone showed is reached; a computer alone isn't for what is urgent."""
    def test_phone_off_and_shown_on_the_computer(self):
        self.browser(PHONE, 'other'); self.browser(LAPTOP, 'linux')
        self.app.action('notify_set', {'kind': 'todo', 'channel': 'phone', 'on': False}, owner_dashboard=True)
        self.todo(1)
        self.browsers_show(LAPTOP)
        self.assertEqual(self.emailed(), 0)
        self.later(60)
        self.todo(2, deliver=False); self.deliver('urgent')
        self.browsers_show(LAPTOP)
        self.assertEqual(self.emailed(), 1)  # urgent, and only a computer showed it

    def test_both_off_nothing_buzzes_and_the_email_still_goes(self):
        self.browser(PHONE, 'other'); self.browser(LAPTOP, 'linux'); self.phone_app()
        for device in notify.DEVICES:
            self.app.action('notify_set', {'kind': 'todo', 'channel': device, 'on': False}, owner_dashboard=True)
        self.todo()
        self.assertEqual((self.pushed, self.woken), ([], []))
        self.assertEqual(self.emailed(), 1)


if __name__ == '__main__':
    unittest.main()
