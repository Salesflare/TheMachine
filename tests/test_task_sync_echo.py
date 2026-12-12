"""Task apps echoing each other (task_sync.py, Store.follow_tasks): one to-do with a copy in Todoist, Microsoft To Do
and Google Tasks, each app a made-up task that keeps what was last written to it. A pass is what the sync does for
each app (read it, then write what the to-do asks: task_sync.to_push), then the follow of each app. A change made in
one place is applied once everywhere; The Machine's own writes read back, also one read before a newer write went,
record no decision and never bounce between the apps; the owner's own change in any app still comes through, once."""
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
from machine.cards import asked_snooze_time
from pinned import pinned
import task_sync
from timeutil import now

NOW = '2026-12-04T09:00:00+00:00'
SINCE = '2026-12-01T00:00:00+00:00'
APPS = ('todoist', 'ms_todo', 'google_tasks')


class App:
    """One task app's copy of the to-do: its date and whether it is done, and how many writes it got."""

    def __init__(self, service, due):
        self.service, self.account, self.task = service, service + '-account', service + '-copy'
        self.due, self.done, self.writes = due, False, 0

    def read(self, store):
        meta = {'provider': self.service, 'task_id': self.task, 'project_id': 'p-machine', 'from_me': True, 'machine': True,
                'done': self.done, 'recurring': False, 'completions': 0, 'due': self.due}
        store.commit_page(self.account, {}, [{'account_id': self.account, 'source_id': task_sync.SOURCE + self.task,
                                               'kind': task_sync.kind_of(self.service), 'occurred_at': NOW, 'title': 'Pay the painter',
                                               'body': '', 'metadata': meta, 'deleted': False, 'reviewed': True}])

    def write(self, store):
        with store.connect() as db:
            for link, ask, mark in task_sync.to_push(db, self.service, self.account, now(), SINCE):
                if ask in ('park', 'back'):  # a date alone, as Google Tasks and To Do keep it
                    self.due = task_sync.landing(link['away']['until'])[0] if ask == 'park' else task_sync.local_due(link['due'], link['due_at'])[0]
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
        pin.__enter__()
        self.addCleanup(pin.__exit__, None, None, None)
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

    def test_a_date_moved_in_one_app_snoozes_once_and_reaches_the_others_once(self):
        self.store.decide(self.sid, 'snooze', '', 'z1', 'dashboard', snooze_option='3d')
        self.cycle(2)
        self.apps['ms_todo'].due = '2026-12-11'  # the owner moves it in To Do
        self.cycle(6)
        self.assertEqual(self.decided(), [('ms_todo', 'snooze')])
        self.assertEqual(self.card()['snoozed_until'], asked_snooze_time('2026-12-11'))
        self.assertEqual({s: a.due for s, a in self.apps.items()}, dict.fromkeys(APPS, '2026-12-11'))
        self.assertEqual({s: a.writes for s, a in self.apps.items()}, {'todoist': 2, 'ms_todo': 2, 'google_tasks': 2})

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
