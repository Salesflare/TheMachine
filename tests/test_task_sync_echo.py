"""Task apps echoing each other (machine/todos/task_sync.py, Store.follow_tasks): one to-do with a copy in Todoist, Microsoft To Do
and Google Tasks, each app a made-up task that keeps what was last written to it. A pass is what the sync does for
each app (read it, then write what the to-do asks: task_sync.to_push), then the follow of each app. A change made in
one place is applied once everywhere; The Machine's own writes read back, also one read before a newer write went,
record no decision and never bounce between the apps; the owner's own change in any app still comes through, once."""
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch
from zoneinfo import ZoneInfo

import machine.main as machine_main
from machine.cards import asked_snooze_time
from pinned import pinned
from machine.todos import task_sync
from timeutil import now

NOW = '2026-12-04T09:00:00+00:00'
SINCE = '2026-12-01T00:00:00+00:00'
APPS = ('todoist', 'ms_todo', 'google_tasks')


class App:
    """One task app's copy of the to-do: its date and whether it is done, and how many writes it got."""

    def __init__(self, service, due):
        self.service, self.account, self.task = service, service + '-account', service + '-copy'
        self.due, self.done, self.writes = due, False, 0
        self.render_due = lambda due: due

    def read(self, store):
        due = self.render_due(self.due)
        meta = {'provider': self.service, 'task_id': self.task, 'project_id': 'p-machine', 'from_me': True, 'machine': True,
                'done': self.done, 'recurring': False, 'completions': 0, 'due': due[:10]}
        if len(due) > 10:
            meta['due_at'] = due
        store.commit_page(self.account, {}, [{'account_id': self.account, 'source_id': task_sync.SOURCE + self.task,
                                               'kind': task_sync.kind_of(self.service), 'occurred_at': now(), 'title': 'Pay the painter',
                                               'body': '', 'metadata': meta, 'deleted': False, 'reviewed': True}])

    def write(self, store):
        with store.connect() as db:
            for link, ask, mark in task_sync.to_push(db, self.service, self.account, now(), SINCE):
                if ask in ('park', 'back'):
                    day, time = task_sync.landing(link['away']['until']) if ask == 'park' else task_sync.local_due(link['due'], link['due_at'])
                    self.due = time if time and self.service == 'todoist' else day
                    mark = task_sync.wrote(mark, self.due)
                else:
                    self.done = ask == 'close'
                self.writes += 1
                task_sync.mark(db, self.service, self.account, self.task, mark, at=now())


class EchoTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        pin = pinned(NOW)
        self.clock = pin.__enter__()
        self.addCleanup(pin.__exit__, None, None, None)
        self.enterContext(patch('timeutil.LOCAL_TZ', ZoneInfo('Europe/Brussels')))
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.sid = self.store.owner_card('Pay the painter', 'todoist-account', due='2026-12-05')['id']
        self.apps = {s: App(s, '2026-12-05') for s in APPS}
        with self.store.connect() as db:
            for app in self.apps.values():
                task_sync.link(db, app.service, app.account, app.task, self.sid, 'machine')
        self.cycle()  # each copy read back once

    def cycle(self, times=1):
        for _ in range(times):
            for app in self.apps.values():
                app.read(self.store)
                app.write(self.store)
            for app in self.apps.values():
                self.store.follow_tasks(app.service, accounts={app.account})
            self.clock.move(minutes=5)

    def card(self):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM suggestions WHERE id=?', (self.sid,)).fetchone())

    def decided(self):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute(f"SELECT source,choice FROM decisions WHERE suggestion_id=? AND source IN {tuple(APPS)} ORDER BY rowid",
                                                 (self.sid,))]

    def test_two_snoozes_in_a_row_reach_every_app_once_and_never_bounce_between_them(self):
        self.store.decide(self.sid, 'snooze', '', 'z1', 'dashboard', snooze_option='1w')
        self.cycle()
        self.store.decide(self.sid, 'snooze', '', 'z2', 'dashboard', snooze_option='3d')  # changed their mind before the first was read back
        until = self.card()['snoozed_until']
        self.cycle(6)
        self.assertEqual(self.decided(), [])
        self.assertEqual((self.card()['status'], self.card()['snoozed_until']), ('snoozed', until))
        self.assertEqual({s: (a.due, a.writes) for s, a in self.apps.items()}, {s: (task_sync.landing(until)[0], 2) for s in APPS})

    def test_a_to_do_brought_back_before_its_snooze_was_read_back_never_bounces(self):
        """The overnight loop: a snooze's date went out, then a new signal brought the to-do back before that date was
        read back, so the copies got their due date again. Read before that write, the snooze date looked like the
        owner's move, and the two dates went back and forth between the three apps every pass."""
        self.store.decide(self.sid, 'snooze', '', 'z1', 'dashboard', snooze_option='3d')
        self.cycle()
        with self.store.connect() as db:  # as Store.suggest's update does: back to For you, no longer snoozed
            db.execute("UPDATE suggestions SET status='pending',snoozed_until=NULL WHERE id=?", (self.sid,))
        self.cycle(8)
        self.assertEqual(self.decided(), [])
        self.assertEqual((self.card()['status'], self.card()['snoozed_until']), ('pending', None))
        self.assertEqual({s: (a.due, a.writes) for s, a in self.apps.items()}, dict.fromkeys(APPS, ('2026-12-05', 2)))

    def test_a_date_moved_in_one_app_snoozes_once_and_reaches_the_others_once(self):
        self.store.decide(self.sid, 'snooze', '', 'z1', 'dashboard', snooze_option='3d')
        self.cycle(2)
        self.apps['ms_todo'].due = '2026-12-11'  # the owner moves it in To Do
        self.cycle(6)
        self.assertEqual(self.decided(), [('ms_todo', 'snooze')])
        self.assertEqual(self.card()['snoozed_until'], asked_snooze_time('2026-12-11'))
        self.assertEqual({s: a.due for s, a in self.apps.items()}, dict.fromkeys(APPS, '2026-12-11'))
        self.assertEqual({s: a.writes for s, a in self.apps.items()}, {'todoist': 2, 'ms_todo': 2, 'google_tasks': 2})

    def test_a_normalized_old_date_read_before_a_new_write_cannot_restart_the_loop(self):
        todoist = self.apps['todoist']
        # This app reads a calendar date back as a midnight timestamp, and timed dates in UTC.
        todoist.render_due = lambda due: (f'{due}T00:00:00.000Z' if len(due) == 10 else
                                         datetime.fromisoformat(due).replace(tzinfo=ZoneInfo('Europe/Brussels'))
                                         .astimezone(timezone.utc).isoformat())
        self.store.decide(self.sid, 'snooze', '', 'z1', 'dashboard', snooze_option='1w')
        self.cycle()  # first date written; the task app hasn't returned it yet
        self.store.decide(self.sid, 'snooze', '', 'z2', 'dashboard', snoozed_until='2026-12-08T23:30:45+00:00')
        until = self.card()['snoozed_until']
        self.cycle(12)
        self.assertEqual(self.decided(), [])
        self.assertEqual(self.card()['snoozed_until'], until)
        self.assertEqual([a.writes for a in self.apps.values()], [2, 2, 2])
        self.assertEqual(todoist.due, '2026-12-09T00:30:45')
        self.assertEqual(self.apps['ms_todo'].due, self.apps['google_tasks'].due)
        self.assertEqual(self.apps['ms_todo'].due, '2026-12-09')

        # A different time on that same local day is the owner's. The other apps only keep the day.
        todoist.due = '2026-12-09T18:00:00'
        self.cycle(12)
        self.assertEqual(self.decided(), [('todoist', 'snooze')])
        self.assertEqual(self.card()['snoozed_until'], '2026-12-09T17:00:00+00:00')
        self.assertEqual([a.writes for a in self.apps.values()], [3, 3, 3])

    def test_a_new_offset_for_the_same_remote_time_is_not_an_owner_edit(self):
        todoist = self.apps['todoist']
        with self.store.connect() as db:
            db.execute("UPDATE task_links SET origin='owner' WHERE service='todoist'")  # an imported task, no write to echo
        todoist.due = '2026-12-09T00:30:00+01:00'
        self.cycle(2)
        self.assertEqual(self.decided(), [('todoist', 'snooze'), ('todoist', 'update')])
        self.assertEqual(self.card()['snoozed_until'], '2026-12-08T23:30:00+00:00')
        # The next version just spells that instant in UTC; the local calendar day doesn't move.
        todoist.due = '2026-12-08T23:30:00.000Z'
        self.cycle(3)
        self.assertEqual(self.decided(), [('todoist', 'snooze'), ('todoist', 'update')])
        self.assertEqual(self.card()['snoozed_until'], '2026-12-08T23:30:00+00:00')
        self.assertEqual(self.card()['due'], '2026-12-09')
        with self.store.connect() as db:
            due_updates = db.execute("SELECT count(*) FROM decisions WHERE suggestion_id=? AND id LIKE 'task-due:%'", (self.sid,))
            self.assertEqual(due_updates.fetchone()[0], 1)

    def test_a_time_given_in_a_task_app_goes_when_a_message_moves_the_to_do_to_another_day(self):
        mail = lambda n: {'account_id': 'work', 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': now(), 'title': 'Quote', 'body': 'By then?',  # noqa: E731
                          'metadata': {'from': 'sam@client.example', 'thread_id': 't1'}, 'deleted': False}
        self.store.commit_page('work', {}, [mail(1), mail(2)])
        with self.store.connect() as db:
            first, second = [r[0] for r in db.execute("SELECT id FROM events WHERE account_id='work' ORDER BY id")]
        self.sid = self.store.suggest('quote', 'Send the quote', 'Sam asked for it.', [first], due='2026-12-05')['id']
        copy = App('todoist', '2026-12-05')
        copy.task = 'quote-copy'
        with self.store.connect() as db:
            task_sync.link(db, copy.service, copy.account, copy.task, self.sid, 'machine')
        self.apps = {'todoist': copy}
        self.cycle(2)
        copy.due = '2026-12-04T15:00:00'  # the owner gives it a time today, in Todoist
        self.cycle(2)
        self.assertEqual((self.card()['due'], self.card()['due_at']), ('2026-12-04', '2026-12-04T14:00+00:00'))
        self.store.suggest('quote', 'Send the quote', 'Sam: next week Wednesday is fine.', [second], due='2026-12-09', card_id=self.sid, match=True)
        self.assertEqual((self.card()['due'], self.card()['due_at']), ('2026-12-09', None))
        self.cycle(3)
        self.assertEqual((self.card()['due'], self.card()['due_at'], self.card()['status']), ('2026-12-09', None, 'pending'))

    def test_done_in_one_app_closes_the_to_do_and_the_other_copies_once(self):
        self.apps['google_tasks'].done = True
        self.cycle(4)
        self.assertEqual(self.card()['status'], 'completed')
        self.assertEqual(self.decided(), [('google_tasks', 'complete')])
        self.assertEqual({s: (a.done, a.writes) for s, a in self.apps.items()},
                         {'todoist': (True, 1), 'ms_todo': (True, 1), 'google_tasks': (True, 0)})

    def test_the_same_new_date_in_two_apps_at_once_is_one_decision(self):
        self.store.decide(self.sid, 'snooze', '', 'z1', 'dashboard', snooze_option='3d')
        self.cycle(2)
        self.apps['todoist'].due = self.apps['ms_todo'].due = '2026-12-11'  # one app echoing the other's change by itself
        self.cycle(4)
        self.assertEqual(self.decided(), [('todoist', 'snooze')])  # the second is a snooze to the time it is snoozed until
        self.assertEqual({s: a.due for s, a in self.apps.items()}, dict.fromkeys(APPS, '2026-12-11'))


if __name__ == '__main__':
    unittest.main()
