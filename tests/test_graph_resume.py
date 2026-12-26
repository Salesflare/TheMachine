"""A restart with nothing edited or updated waits out the half hour of the last published build (machine/graph/resume.py);
an edit, a setting, a Fleet, new code, an unfinished build or a history import builds at once, as before."""
import shutil
import tempfile
import threading
import time
import unittest
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch

import machine.app.graph_actions as graph_actions
import machine.main as machine_main
import test_graph as tg
from machine import timeutil
from machine.graph import core as graph, resume
from test_graph import CONFIG, NOW, mail

SETTINGS = {**CONFIG, 'embeddings': {'model': 'test', 'dims': 4}}
EVERY = graph_actions.GRAPH_EVERY_SECONDS


class Resume(unittest.TestCase):
    def setUp(self):
        timeutil.pin(NOW); self.addCleanup(timeutil.pin, None)
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'events.sqlite'
        self.fleets, self.history = {}, False
        self.app = self.start()
        self.add(mail(9, 'Sam <sam@acme.com>', 'Ann Lee <ann@partner.example>', ('SENT',)), mail(3, 'Ann Lee <ann@partner.example>', 'sam@acme.com'))

    def start(self, config=SETTINGS):
        """The service as it starts: a new App on the same database."""
        app = object.__new__(machine_main.App)
        app.store, app.config, app.graph_dirty, app.stop = machine_main.Store(self.path), config, threading.Event(), threading.Event()
        app.fleet_addresses, app.fleet_circles = set, lambda: self.fleets
        app.own_addresses_fetch = app.doc_links_step = lambda: None
        app.history_graph_step = lambda: self.history
        return app

    def add(self, *events):
        for e in events:
            self.app.store.commit_page(e['account_id'], {}, [e])

    def worker(self, app, dirty_after=False, built=None):
        """The worker until its first build is through (a real child); how long it had waited for it."""
        clock, real, waited = [10_000.0], app.graph_build, []

        class Dirty:
            flag = False
            def wait(self, timeout): clock[0] += 0 if self.flag else timeout; return self.flag
            def set(self): self.flag = True
            def clear(self): self.flag = False
            def is_set(self): return self.flag

        def build(**kwargs):
            waited.append(clock[0] - 10_000)
            app.graph_dirty.flag = dirty_after
            return (built or real)(**kwargs)
        app.graph_dirty, app.graph_build = Dirty(), build
        app.stop = type('S', (), {'is_set': lambda s: bool(waited), 'wait': lambda s, t: False})()
        with patch.object(graph_actions.time, 'monotonic', lambda: clock[0]), patch.object(graph_actions.work_removal, 'prune', lambda config: None):
            app.graph_worker()
        return waited[0]

    def left(self, **kwargs):
        return self.start(**kwargs).graph_resumed()

    def test_a_restart_waits_out_the_half_hour_of_the_last_build(self):
        self.assertEqual(self.left(), 0)  # never built
        self.assertEqual(self.worker(self.app), 30)
        timeutil.pin(NOW + timedelta(minutes=10))
        self.assertEqual(self.left(), EVERY - 600)
        self.add(mail(0, 'Ann Lee <ann@partner.example>', 'sam@acme.com'))  # a new message waits for the timed rebuild, as without a restart
        self.assertEqual(self.left(), EVERY - 600)
        waited = self.worker(self.start(), built=lambda **_: {'people': 1})
        self.assertTrue(EVERY - 600 <= waited <= EVERY - 600 + 90, waited)  # its checks are a minute apart
        for minutes in (30, -1):  # its half hour is over, or a clock that went back
            timeutil.pin(NOW + timedelta(minutes=minutes))
            self.assertEqual(self.left(), 0)

    def test_what_asks_for_a_build_still_gets_it_after_a_restart(self):
        self.worker(self.app)
        self.assertEqual(self.left(), EVERY)
        self.assertEqual(self.left(config={**SETTINGS, 'owner_name': 'Sam Owner'}), 0)  # a setting
        self.fleets = {'ann@partner.example': {'family'}}
        self.assertEqual(self.left(), 0)  # a Fleet
        self.fleets = {}
        with patch.object(resume, 'digest', return_value='other'):
            self.assertEqual(self.left(), 0)  # an update
        self.assertEqual(self.left(), EVERY)
        with self.app.store.connect() as db:
            graph.rename(db, 'email:ann@partner.example', 'Ann Bell', NOW.isoformat())  # an edit
        self.assertEqual(self.left(), 0)

    def test_a_build_that_did_not_finish_or_met_something_leaves_no_record(self):
        def stopped(*_, **__):
            raise graph_actions.graph_apart.Stopped('gone')
        self.worker(self.app)
        with patch.object(graph_actions.graph_apart, 'run', stopped), self.assertRaises(graph_actions.graph_apart.Stopped):
            self.start().graph_build(apart=True)  # the service was stopped during a build somebody's edit asked for
        self.assertEqual(self.left(), 0)
        self.worker(self.start(), dirty_after=True)  # an edit that came during the build
        self.assertEqual(self.left(), 0)
        self.history = True
        self.worker(self.start())  # history is coming in: the next build is a minute away
        self.assertEqual(self.left(), 0)
        self.history = False
        with patch.object(graph_actions.graph_apart, 'run', return_value=None):
            self.worker(self.start())  # built inside the server: which code it ran is not certain
        self.assertEqual(self.left(), 0)
        self.worker(self.start())
        self.assertEqual(self.left(), EVERY)

    def tries(self, errors, asked=True, copying=lambda n: False):
        """When (seconds after the first) the worker built, with these errors one after another and then a build that comes through."""
        app, clock, built = self.app, [10_000.0], []
        app.graph_freshness, app.graph_fill, app.graph_ready, app.graph_unfollowed = (lambda: None for _ in range(4))
        app.graph_resumed = lambda: 0

        class Dirty:
            flag = asked
            def wait(self, timeout): clock[0] += 0 if self.flag else timeout; return self.flag
            def set(self): self.flag = True
            def clear(self): self.flag = False
            def is_set(self): return self.flag

        def build(**_):
            built.append(clock[0])
            if len(built) <= len(errors):
                raise errors[len(built) - 1]
            return {'people': 1}
        looked = iter(range(10 ** 6))
        app.graph_dirty, app.graph_build = Dirty(), build
        app.stop = type('S', (), {'is_set': lambda s: len(built) > len(errors), 'wait': lambda s, t: False})()
        with patch.object(graph_actions.time, 'monotonic', lambda: clock[0]), patch.object(graph_actions.work_removal, 'prune', lambda config: None), \
                patch.object(graph_actions.backup, 'RUNNING', type('R', (), {'locked': lambda s: copying(next(looked))})()), self.assertLogs('personal-assistant', 'ERROR'):
            app.graph_worker()
        return [round(at - built[0]) for at in built]

    def test_an_edit_whose_build_was_stopped_gets_the_next_one_soon(self):
        apart = graph_actions.graph_apart
        self.assertEqual(self.tries([apart.Stopped(11), ValueError('x')]), [0, 60, 120])
        self.assertEqual(self.tries([apart.Stopped(11)] * 5), [0, 60, 120, 180, 180 + EVERY, 180 + 2 * EVERY])  # a few, then its usual time
        self.assertEqual(self.tries([apart.Killed(9)]), [0, EVERY])  # memory ran out: again at once would take as much
        self.assertEqual(self.tries([MemoryError()]), [0, EVERY])
        self.assertEqual(self.tries([apart.Stopped(11)], copying=lambda n: n < 3), [0, 240])  # not beside a backup's copy
        self.assertEqual(self.tries([apart.Stopped(11)], asked=False), [0, EVERY])  # nobody waits for it

    def test_the_record_covers_the_code_a_build_ran(self):
        built = self.app.graph_build(apart=True)
        self.assertIn('people', built)
        files = set(self.app.graph_kept[3]['files'])
        self.assertLessEqual({'machine/graph/core.py', 'machine/graph/strength.py', 'machine/graph/identities.py', 'machine/graph/publish.py',
                              'machine/store/graph_history.py', 'machine/mail_senders.py', 'machine/people_names.py'}, files)
        root = Path(tempfile.mkdtemp()); self.addCleanup(shutil.rmtree, root)
        (root / 'a.py').write_text('x = 1\n')
        with patch.object(resume, 'ROOT', root):
            before = resume.digest(['a.py'])
            self.assertEqual(resume.digest(['a.py']), before)
            (root / 'a.py').write_text('x = 2\n')
            self.assertNotEqual(resume.digest(['a.py']), before)
            self.assertIsNone(resume.digest(['a.py', 'gone.py']))
        self.assertIsNone(resume.code(0))  # files put there after the process started: an update going on
        self.assertIsNotNone(resume.code(time.time() + 1))


if __name__ == '__main__':
    unittest.main()
