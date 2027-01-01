"""He raises his hand (robot_invites: notify.invites, machine/delivery/hand.py): a to-do's notification as an invitation into Chat on the one
computer in use, in place of the notification. Never both, never neither. Made-up to-dos and robots; nothing is sent."""
import datetime as dt
import threading
import unittest
from unittest import mock

import test_ux as ux
import timeutil
from machine import main as machine_main, notify, security_levels
from machine.delivery import deliver, desk, hand, push
from machine.store import main_chat as lines

ONE, TWO = 'a' * 32, 'b' * 32
MONDAY = dt.datetime(2026, 10, 12, 10, 0, tzinfo=dt.timezone.utc)
FOUND = 'Northside is free on the 14th and saves $340. Quickvan is full that day.'
FITS = {'goes': True, 'asked': True, 'why': '', 'says': 'Northside saves $340.', 'talking': False, 'up': False, 'today': 0, 'rests': False}


class Rule(unittest.TestCase):
    def test_each_condition_alone_makes_it_a_plain_notice(self):
        self.assertTrue(notify.invites(FITS))
        self.assertTrue(notify.invites({**FITS, 'today': notify.HANDS - 1}))
        for less in ({'goes': False}, {'asked': False}, {'asked': False, 'why': 'reply'}, {'says': ''}, {'talking': True}, {'up': True}, {'today': notify.HANDS}, {'rests': True}):
            self.assertFalse(notify.invites({**FITS, **less}), less)
        for why in ('urgent', 'due'):  # can't wait: also what nobody asked for
            self.assertTrue(notify.invites({**FITS, 'asked': False, 'why': why}))

    def test_he_says_the_finding_or_the_question(self):
        row = {'title': 'Compare the three movers', 'status': 'prepared', 'body': FOUND}
        self.assertEqual(hand.says(row), 'Northside is free on the 14th and saves $340.')
        self.assertEqual(hand.says({**row, 'body': 'Compare the three movers. ' + FOUND}), 'Northside is free on the 14th and saves $340.')
        self.assertEqual(hand.says({**row, 'outcome': '{"needs": "Which day suits you?"}'}), 'Which day suits you?')
        self.assertEqual(hand.says({**row, 'body': 'Compare the three movers'}), '')
        self.assertEqual(hand.says({**row, 'status': 'pending'}), '')
        self.assertEqual(hand.says({**row, 'outcome': '{"state": "answered", "nothing": true}'}), '', 'it came to nothing')
        stuck = {'title': 'Book a table', 'status': 'accepted', 'body': '', 'preparation_status': 'blocked'}
        self.assertEqual(hand.says({**stuck, 'preparation_questions': '["How many people?"]'}), 'How many people?')
        self.assertEqual(hand.says({**stuck, 'preparation_questions': '["How many people?"]', 'preparation_error': 'timeout'}), '')
        self.assertEqual(hand.says(stuck), '')


class Hand(unittest.TestCase):
    def setUp(self):
        ux.UX.setUp(self)
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.stop = self.store, threading.Event()
        self.app.config = self.config = {'accounts': [], 'database': str(self.root / 'events.sqlite'), 'dashboard_host': 'machine.example', 'robot_invites': True,
                                         'telegram_owner': '42'}
        self.app._talk = mock.Mock(open={})
        self.app._desk_noted = True
        desk.reset(); notify.reset_active()
        self.addCleanup(desk.reset); self.addCleanup(notify.reset_active)
        self.at, self.told, self.pushed, self.mailed, self.got, self.number = MONDAY, [], [], [], {}, 0
        for patch in (mock.patch('time.time', lambda: self.at.timestamp()), mock.patch.object(timeutil, 'clock', lambda tz=dt.timezone.utc: self.at.astimezone(tz)),
                      mock.patch.object(deliver, 'telegram', lambda c, row, action, *a: self.told.append((row['id'], bool(row.get('_silent')))) or {'messageId': '7'}),
                      mock.patch.object(deliver, 'push_notify', lambda s, c, row: self.pushed.append(row['id'])),
                      mock.patch.object(deliver, 'hold_mail', lambda *a, **k: self.mailed.append(a[4].split(':')[1])),
                      mock.patch.object(deliver, 'reconcile_uncertain')):
            patch.start(); self.addCleanup(patch.stop)
        with self.store.connect() as db:
            notify.visited(db)
            db.execute("UPDATE deliveries SET status='sent'")

    def later(self, seconds):
        self.at += dt.timedelta(seconds=seconds)

    def ready(self, body=FOUND, asked=True, **extra):
        """A to-do whose work is done: asked for by the owner, or by itself."""
        self.number += 1
        sid = self.store.suggest(f'mover-{self.number}', f'Compare the three movers {self.number}', 'They asked for a quote.', [1], **extra)['id']
        self.run_of(sid, body, asked)
        return sid

    def run_of(self, sid, body=FOUND, asked=True):
        self.number += 1
        self.store.decide(sid, 'accept', '', f'd{self.number}', 'dashboard')
        with self.store.connect() as db:
            if not asked:
                db.execute("UPDATE decisions SET choice='prepare_ahead',source='assistant' WHERE id=?", (f'd{self.number}',))
            db.execute("UPDATE deliveries SET needs_edit=0 WHERE suggestion_id=?", (sid,))
            job = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()[0]
            db.execute("UPDATE preparations SET status='running' WHERE suggestion_id=?", (sid,))
        self.store.prepare(sid, body, job)
        with self.store.connect() as db:
            db.execute("UPDATE deliveries SET needs_edit=0,status='queued',reminder=1 WHERE suggestion_id=?", (sid,))

    def step(self):
        deliver.deliver(self.store, self.config, self.app.in_talk)

    def look(self, ident=ONE, up=True, knows='1', there=True, shows=True):
        """A robot's look: it names what it showed since the one before."""
        found = self.app.desk_look(ident, up, self.got.get(ident, ()), 'linux', '', knows, there).get('notices', [])
        self.got[ident] = [n['key'] for n in found] if shows else []
        return [n['id'] for n in found if n['kind'] == 'hand']

    def raised(self, sid, **robot):
        """The whole way: a robot is there, the hand is offered, shown and named."""
        self.look(**robot); self.step()
        self.assertEqual(self.look(**robot), [sid])
        self.later(3); self.look(**robot); self.step()

    def test_one_notice_in_all_with_the_finding_and_chat_goes_on_from_it(self):
        sid = self.ready()
        self.look(); self.step()
        self.assertEqual((self.told, self.pushed), ([], []), 'while he may still raise it nothing else goes')
        self.assertEqual(self.look(), [sid])
        said = push.app_notice(self.store, self.config, sid, 'hand', 2)
        self.assertEqual((said['title'], said['body']), ('Northside is free on the 14th and saves $340.', 'Compare the three movers 1'))
        self.assertEqual([said['labels'][a] for a in said['actions']], ['Show me', 'Later'])
        self.later(3); self.assertEqual(self.look(), []); self.step()
        self.assertEqual((self.told, self.pushed, self.mailed), ([(sid, True)], [], []), 'Telegram has it without a sound, and no push or email')
        self.later(600); self.step(); self.look()
        self.assertEqual((len(self.told), self.pushed), (1, []))
        line = self.app.action('main_chat_show', {'id': sid}, True)['line']
        self.assertEqual(self.app.action('main_chat_show', {'id': sid}, True)['line'], line, 'pressed twice: one line')
        with self.store.connect() as db:
            row = lines.line(db, line)
            self.assertEqual((row['text'], row['suggestion_id'], row['data']['cards']), (FOUND, sid, [sid]))
            self.assertEqual(lines.focus(db, line + 1)[0], sid, 'the next question is about it')
            lines.add(db, 'other', 'machine', 'Something else.', suggestion_id=self.sid)
        self.assertGreater(self.app.action('main_chat_show', {'id': sid}, True)['line'], line, 'the chat went on about something else: said once more')

    def test_what_he_cannot_show_goes_the_usual_way(self):
        """Due today, so today it buzzes: when his hand can't be seen, the notification goes, once."""
        ways = {'the app is gone': lambda: self.later(hand.WAIT + 1), 'locked, presenting or full screen': lambda: self.look(up=False),
                'nobody came to see it': lambda: (self.look(shows=False), self.later(45), self.look(shows=False), self.later(50)),
                'the dashboard is in use': lambda: notify.mark_active()}
        for why, happens in ways.items():
            with self.subTest(why):
                desk.reset(); notify.reset_active(); self.got.clear(); self.pushed.clear(); self.told.clear(); self.later(3600 * 25)
                with self.store.connect() as db:
                    notify.visited(db)
                sid = self.ready(due=self.at.date().isoformat())
                self.look(); self.step()
                self.assertEqual(self.pushed, [], why)
                happens(); self.step()
                self.assertEqual((self.pushed, [t[0] for t in self.told]), ([sid], [sid]), why)
                self.later(5)
                self.assertEqual(self.look(), [], 'and his hand stays down')
                self.step(); self.assertEqual(len(self.pushed), 1)

    def test_no_robot_that_may_speak_and_it_is_today_s_notification(self):
        for why, robot in {'none': None, 'locked': {'up': False}, 'nobody at it': {'there': False}, 'no robot, only notifications': {'knows': '0'},
                           'from before hands': {'knows': ''}}.items():
            with self.subTest(why):
                desk.reset(); self.pushed.clear(); self.later(3600 * 25)
                with self.store.connect() as db:
                    notify.visited(db)
                sid = self.ready(due=self.at.date().isoformat())
                if robot is not None:
                    self.look(**robot)
                self.step()
                self.assertEqual(self.pushed, [sid], why)

    def test_a_robot_from_before_hands_only_gets_what_would_have_been_quiet(self):
        sid = self.ready()
        self.look(knows=''); self.step()
        self.assertEqual(self.look(knows=''), [sid])
        said = push.app_notice(self.store, self.config, sid, 'hand', 2)
        self.assertEqual((said['title'], said['body']), ('Northside is free on the 14th and saves $340.', 'Compare the three movers 1'), 'it cuts its second line short')
        self.assertEqual(self.app.hand_linked(), {'hand': sid}, 'its button opens the to-do itself: that leads to Chat')
        self.later(3); self.look(knows=''); self.step()
        self.assertEqual((self.pushed, self.mailed), ([], []))
        self.app.action('main_chat_show', {'id': sid}, True)
        self.assertEqual(self.app.hand_linked(), {})

    def test_two_computers(self):
        sid = self.ready(due=self.at.date().isoformat())
        self.look(ONE, there=False); self.look(TWO)
        self.step()
        self.assertEqual((self.look(ONE), self.look(TWO)), ([], [sid]), 'on the one in use')
        self.later(3); self.look(TWO); self.step()
        self.assertEqual(self.pushed, [])
        self.later(3600)
        both = self.ready(due=self.at.date().isoformat())
        self.look(ONE); self.look(TWO); self.step()
        self.assertEqual(self.pushed, [both], 'in use both: no guess, the notification goes everywhere')

    def test_a_restart_in_the_middle(self):
        for shown in (True, False):
            with self.subTest(shown=shown):
                self.pushed.clear(); self.got.clear(); self.later(3600 * 25)
                with self.store.connect() as db:
                    notify.visited(db)
                sid = self.ready(due=self.at.date().isoformat())
                self.look(); self.step(); self.assertEqual(self.look(shows=shown), [sid])
                desk.reset(); notify.reset_active()  # what was in memory is gone
                self.later(5); self.step()
                self.assertEqual(self.pushed, [], 'not before the robot could say what it showed')
                if shown:
                    self.look()
                else:
                    self.later(hand.WAIT)
                self.step()
                self.assertEqual(self.pushed, [] if shown else [sid])

    def test_who_did_not_ask_gets_no_hand_unless_it_cannot_wait(self):
        self.ready(asked=False)
        self.look(); self.step()
        self.assertEqual(self.look(), [])
        self.assertEqual(self.pushed, [], 'it can wait for the morning summary, as today')
        self.later(3600)
        due = self.ready(asked=False, due=self.at.date().isoformat())
        self.look(); self.step()
        self.assertEqual(self.look(), [due])

    def test_not_in_a_talk_outside_hours_on_a_day_off_with_desktop_off_or_text_hidden(self):
        def talk(): self.app._talk = mock.Mock(open={'t': {}}, gone=lambda found: False)
        def desktop_off():
            with self.store.connect() as db:
                notify.set_pref(db, 'result', 'desktop', False)
        hidden = mock.patch.object(security_levels, 'notify_text', lambda db, work: False)
        for why, sets in {'talk': talk, 'night': lambda: self.later(3600 * 12), 'day off': lambda: self.later(-86400), 'desktop off': desktop_off, 'hidden text': hidden.start,
                          'off': lambda: self.config.update(robot_invites=False)}.items():
            with self.subTest(why):
                was, self.at = self.at, MONDAY
                self.app._talk, self.config['robot_invites'] = mock.Mock(open={}), True
                self.ready(); sets()
                self.look(); self.step()
                self.assertEqual(self.look(), [], why)
                with self.store.connect() as db:
                    notify.set_pref(db, 'result', 'desktop', True)
                    db.execute("UPDATE deliveries SET status='sent',last_notified_at=NULL,pushed_at=NULL")
                if why == 'hidden text':
                    hidden.stop()
                self.at = was

    def test_three_a_day_then_plain_and_a_week_of_plain_after_three_left_alone(self):
        for _ in range(notify.HANDS):
            self.raised(self.ready()); self.later(1200)
        fourth = self.ready(due=self.at.date().isoformat())
        self.look(); self.step()
        self.assertEqual(self.pushed, [fourth], 'the fourth is a plain notification')
        self.pushed.clear(); self.later(86400)
        with self.store.connect() as db:
            notify.visited(db)
        next_day = self.ready(due=self.at.date().isoformat())
        self.look(); self.step()
        self.assertEqual(self.pushed, [next_day], 'nobody answered three in a row: plain for a week')
        self.later(7 * 86400)
        with self.store.connect() as db:
            notify.visited(db)
        self.raised(self.ready())

    def test_an_answered_one_starts_the_count_again(self):
        ids = []
        for _ in range(notify.HANDS):
            ids.append(self.ready()); self.raised(ids[-1]); self.later(1200)
        self.store.decide(ids[1], 'complete', '', 'notify-1', 'dashboard')
        self.later(86400)
        with self.store.connect() as db:
            notify.visited(db)
        self.raised(self.ready())

    def test_one_hand_at_a_time_and_the_others_go_on(self):
        first, second = self.ready(), self.ready(due=self.at.date().isoformat())
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET created_at=? WHERE id=?', ('2026-10-12T08:00:00+00:00', first))
        self.look(); self.step()
        self.assertEqual(self.pushed, [second], 'one is offered; the other is not held up by it')
        self.assertEqual(self.look(), [first])

    def test_work_that_came_to_nothing_stays_a_quiet_line(self):
        sid = self.ready()
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET outcome=? WHERE id=?", ('{"state": "answered", "nothing": true}', sid))
        self.look(); self.step()
        self.assertEqual((self.look(), self.told, self.pushed), ([], [(sid, True)], []))

    def test_the_next_morning_summary_does_not_repeat_what_was_opened(self):
        opened, other = self.ready(), self.ready()
        with self.store.connect() as db:
            db.execute("UPDATE deliveries SET status='sent' WHERE suggestion_id=?", (other,))
        self.raised(opened)
        self.app.action('main_chat_show', {'id': opened}, True)
        rows = [{'id': opened, 'title': 'A'}, {'id': other, 'title': 'B'}]
        parts = {'due': rows, 'overnight': rows, 'top': rows, 'ready': rows, 'total': 2}
        left = lambda at: [[r['id'] for r in self.app.without_opened(parts, at)[k]] for k in ('due', 'overnight', 'top', 'ready')]
        tomorrow = self.at + dt.timedelta(hours=20)
        self.assertEqual(left(tomorrow), [[opened, other], [other], [other], [other]], 'what is due today is still said')
        with self.store.connect() as db:
            notify.ensure(db); notify.digest_claim(db, '2026-10-13', tomorrow.isoformat())
        self.assertEqual(left(tomorrow + dt.timedelta(days=1))[3], [opened, other], 'the one after has it again: it still waits')

    def test_later_brings_it_back(self):
        sid = self.ready()
        self.look(); self.step(); self.look()
        self.later(3); self.look()  # shown, and Later pressed before the delivery's next step
        self.store.decide(sid, 'snooze', '', 'notify-1', 'dashboard')
        self.step()
        self.later(3 * 3600)
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET snoozed_until=? WHERE id=?", ((self.at - dt.timedelta(minutes=1)).isoformat(), sid))
            db.execute("UPDATE deliveries SET needs_edit=0")
        self.look(); self.step()
        self.assertEqual(self.look(), [sid], 'its snooze is over: a hand of its own, not taken for the one before')

    def test_gone_meanwhile_he_says_nothing_and_just_left_the_dashboard_he_waits_a_minute(self):
        notify.mark_active(client='p'); notify.mark_active(client='p', on=False)
        sid = self.ready()
        self.look(); self.step()
        self.assertEqual(self.look(), [], 'they left the dashboard just now')
        self.later(notify.AWAY_GRACE + 1)
        self.assertEqual(self.look(), [sid])
        self.store.decide(sid, 'complete', '', 'x', 'dashboard')
        self.assertEqual(push.app_notice(self.store, self.config, sid, 'hand', 2), {'gone': True})
        self.step(); self.assertEqual((self.pushed, self.look()), ([], []))


if __name__ == '__main__':
    unittest.main()
