"""The graph worker's build in a process of its own (machine.graph.apart): the child builds exactly the graph a build in the
server's process makes, on a plain and on a protected (sealed) store; an edit meanwhile is Outdated there as here;
where no child can run, or it fails, the caller builds in-process."""
import json
import subprocess
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

import test_graph as tg
from machine.graph import core as graph
from machine.graph import apart
from machine import openclaw_cli, timing
from machine.app import graph_actions
from machine.search import embeddings, local
import timeutil
import machine.main as machine_main

CONFIG = {**tg.CONFIG, 'embeddings': {'url': 'http://embed.invalid', 'model': 'test', 'dims': 4}}
GRAPH = ('SELECT id,kind,name,strength,signals FROM graph_nodes ORDER BY id', 'SELECT * FROM graph_links ORDER BY 1,2,3',
         'SELECT node_id,event_id,probable,direct FROM graph_events ORDER BY 1,2')


class Apart(unittest.TestCase):
    PROTECT = None

    def setUp(self):
        timeutil.pin(tg.NOW); self.addCleanup(timeutil.pin, None)
        self.stores = [self.store()]

    def store(self):
        """A store with the same three messages each time."""
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        store = machine_main.Store(Path(temp.name) / 'events.sqlite', protect=self.PROTECT)
        for e in (tg.mail(9, 'Sam <sam@acme.com>', 'Ann Lee <ann@partner.example>', ('SENT',), thread='deal'),
                  tg.mail(3, 'Ann Lee <ann@partner.example>', 'sam@acme.com', thread='deal', title='Re: the listing'),
                  tg.mail(1, 'Sam <sam@acme.com>', 'Bo <bo@other.example>', ('SENT',), thread='other')):
            store.commit_page(e['account_id'], {}, [e])
        return store

    def app(self, **more):
        """What App.graph_build reads of the app."""
        app = mock.Mock(store=self.stores[0], config=CONFIG, fleet_addresses=set, fleet_circles=dict, **more)
        app._graph_build = lambda *args: machine_main.App._graph_build(app, *args)
        return app

    def built(self, store):
        with store.connect() as db:
            return [[tuple(r) for r in db.execute(q)] for q in GRAPH]

    def here(self, store):
        with store.connect() as db:
            db.isolation_level = None
            return graph.build(db, CONFIG, tg.NOW.isoformat(), set(), {}, history=True)

    def test_the_child_builds_what_building_here_builds(self):
        self.stores.append(self.store())
        here = self.here(self.stores[0])
        there = apart.run(self.stores[1], CONFIG, tg.NOW.isoformat(), set(), {}, history=True, lock_last=True)
        self.assertIsNotNone(there, 'the child ran')
        self.assertTrue(self.built(self.stores[0])[0], 'people to compare')
        self.assertEqual(self.built(self.stores[1]), self.built(self.stores[0]))
        self.assertEqual({k: v for k, v in there.items() if k not in ('took_ms', 'passes_ms', 'code')},
                         {k: v for k, v in here.items() if k not in ('took_ms', 'passes_ms', 'code')})

    def test_the_child_finds_the_vectors_with_only_the_flag_on(self):
        """meaning_search without an `embeddings` block: the program's files say where vectors come from, in the child too."""
        store = self.stores[0]
        config = {**tg.CONFIG, 'database': str(store.path), 'meaning_search': True}
        build = lambda: apart.run(store, config, tg.NOW.isoformat(), set(), {}, history=True, lock_last=True)
        mails = [tg.mail(5, 'Cy <cy@client.example>', 'sam@acme.com', title='Pricing'), tg.mail(4, 'Cy <cy@client.example>', 'sam@acme.com')]
        for e in mails:
            store.commit_page(e['account_id'], {}, [e])
        with store.connect() as db:
            ids = [db.execute('SELECT id FROM events WHERE source_id=?', (e['source_id'],)).fetchone()[0] for e in mails]
            graph.label(db, ids[:1], 'Acme deal', 'review', tg.NOW.isoformat())
        folder = local.folder(config); folder.mkdir()
        (folder / 'program').write_text(''); (folder / 'model').write_text('')
        local.record(config, local.pin()[1]).write_text(json.dumps({'program': str(folder / 'program'), 'file': str(folder / 'model'), 'model': 'm'}))
        with store.connect() as db:
            embeddings.save(db, embeddings.settings(config), [{'id': i, 'version': 1} for i in ids], [[1.0] + [0.0] * 255, [0.98, 0.199] + [0.0] * 254])
        with store.connect() as db:
            found = lambda: [r[0] for r in db.execute("SELECT DISTINCT event_id FROM graph_events WHERE probable=1")]
            self.assertIsNotNone(build(), 'the child ran')
            self.assertEqual(found(), ids[1:])
            config['meaning_search'] = False
            self.assertIsNotNone(build())
            self.assertEqual(found(), [])

    def test_a_service_from_before_the_update_starts_it_by_its_old_path(self):
        start = subprocess.Popen

        def by_old_path(args, **options):
            self.assertEqual(args[1:], ['-m', 'machine.graph.apart'])
            return start([args[0], str(Path(__file__).resolve().parent.parent / 'graph_apart.py')], **options)
        with mock.patch.object(subprocess, 'Popen', side_effect=by_old_path) as started:
            there = apart.run(self.stores[0], CONFIG, tg.NOW.isoformat(), set(), {}, history=True, lock_last=True)
        self.assertTrue(there['people'])
        started.assert_called_once()

    def test_an_edit_meanwhile_is_outdated_as_here(self):
        with mock.patch.object(apart, '_loads', side_effect=[{'outdated': True}]):
            with self.assertRaises(graph.Outdated):
                apart.run(self.stores[0], CONFIG, tg.NOW.isoformat(), set(), {}, history=True, lock_last=False)
        with mock.patch.object(graph, 'build', side_effect=graph.Outdated()):  # the child says so, and nothing else
            self.assertEqual(apart.build(None, {'config': CONFIG, 'now': '', 'team': set(), 'kin': {}, 'history': True, 'lock_last': False, 'lists': True}),
                             {'outdated': True})

    def test_a_slow_write_in_the_child_is_in_the_servers_log(self):
        request = {'path': str(self.stores[0].path), 'key': getattr(self.stores[0], '_seal_key', None), 'protected': bool(self.stores[0].protected),
                   'config': CONFIG, 'now': tg.NOW.isoformat(), 'team': set(), 'kin': {}, 'history': True, 'lock_last': True, 'lists': True}
        with mock.patch.object(timing, 'SLOW_WRITE_SECONDS', -1), mock.patch.dict(timing._SLOW_WRITES, clear=True), \
                self.assertLogs(apart.LOG, 'WARNING'):
            found = apart.work(request)
        self.assertTrue(found['built']['people'])
        publish = [line for line in found['slow_writes'] if line.startswith('slow database write holder=_build_in ')]
        self.assertEqual(len(publish), 1, found['slow_writes'])
        with mock.patch.object(apart, '_loads', side_effect=[found]), self.assertLogs(apart.LOG, 'WARNING') as logged:
            self.assertEqual(apart.run(self.stores[0], CONFIG, tg.NOW.isoformat(), set(), {}, history=True, lock_last=True), found['built'])
        self.assertIn(publish[0], [r.getMessage() for r in logged.records])

    def test_where_no_program_may_start_the_caller_builds_here(self):
        with mock.patch.object(subprocess, 'Popen', side_effect=PermissionError('sandbox: no programs')):
            self.assertIsNone(apart.run(self.stores[0], CONFIG, tg.NOW.isoformat(), set(), {}, history=True, lock_last=True))

    def test_a_child_that_fails_gives_none_and_logs_only_the_kind_of_error(self):
        store = self.stores[0]
        broken = mock.Mock(path=Path(store.path).parent / 'missing' / 'events.sqlite', _seal_key=store._seal_key,
                           sealer=store.sealer, protected=False)
        with self.assertLogs('personal-assistant', 'WARNING') as logs:
            self.assertIsNone(apart.run(broken, CONFIG, tg.NOW.isoformat(), set(), {}, history=True, lock_last=True))
        self.assertIn('reason=child_exit', '\n'.join(logs.output))
        self.assertNotIn('missing', logs.output[0])

    def test_a_child_the_kernel_stopped_is_not_built_again_here(self):
        """A child stopped by a signal (the kernel at the service's memory ceiling) skips the round: the same build in
        the server's own process would need that memory on top of its own."""
        killed = mock.Mock(returncode=-9, communicate=mock.Mock(return_value=(b'', b'')))
        with mock.patch.object(subprocess, 'Popen', return_value=killed), self.assertLogs('personal-assistant', 'WARNING') as logs:
            with self.assertRaises(apart.Stopped):
                apart.run(self.stores[0], CONFIG, tg.NOW.isoformat(), set(), {}, history=True, lock_last=True)
        self.assertIn('reason=child_stopped code=-9', '\n'.join(logs.output))
        app = self.app()
        with mock.patch.object(apart, 'run', side_effect=apart.Stopped()), mock.patch.object(graph, 'build') as here:
            with self.assertRaises(apart.Stopped):
                machine_main.App.graph_build(app, apart=True)
        here.assert_not_called()

    def test_the_child_streams_history_and_keeps_none_of_it(self):
        """In the child (graph_history.KEEP off) history rows come one at a time and no opened copy stays behind; the
        rows are the ones a build here reads."""
        from machine.store import graph_history
        store = self.stores[0]
        e = tg.mail(30, 'Ann Lee <ann@partner.example>', 'sam@acme.com', thread='old')
        store.commit_page('work', None, [e], record_sync=False, history=True)
        horizon = (tg.NOW - tg.dt.timedelta(days=graph.HORIZON_DAYS)).isoformat()
        with store.connect() as db:
            graph_history.ensure(db)
            graph_history.advance(db, horizon, tg.NOW.isoformat(), 10)
            kept = graph_history.rows(db, horizon)
            self.addCleanup(setattr, graph_history, 'KEEP', True)
            graph_history._opened.clear()
            graph_history.KEEP = False
            streamed = graph_history.rows(db, horizon)
            self.assertNotIsInstance(streamed, list)
            self.assertEqual(list(streamed), kept)
            self.assertEqual(len(kept), 1)
            self.assertEqual(graph_history._opened, {})

    def test_a_child_the_service_stop_took_is_no_error_and_an_out_of_memory_kill_is(self):
        """systemd stops the whole cgroup at once, the build child too (SIGTERM), often before the server's own handler
        set its stop flag: no error report. A SIGKILL while the service runs (out of memory) still is one, by its name."""
        import signal as signals
        from machine.faults import FaultLog
        store = mock.Mock(spec=['record_fault', 'record_error'])
        log = FaultLog(store, root=Path(apart.__file__).resolve().parents[2])

        def worker(code, stop_set=False):
            store.reset_mock()
            stop = threading.Event()
            rounds = iter([True])  # one round, then the service stops and the worker ends
            app = mock.Mock(stop=stop, graph_freshness=lambda: None)
            app.graph_dirty.wait = lambda _: next(rounds, None) or stop.set()
            child = mock.Mock(returncode=code, communicate=mock.Mock(return_value=(b'', b'')))

            def build(*_, **__):
                if stop_set:
                    stop.set()
                return apart.run(self.stores[0], CONFIG, tg.NOW.isoformat(), set(), {}, history=True, lock_last=True)
            app.graph_build = build
            with mock.patch.object(subprocess, 'Popen', return_value=child), self.assertLogs('personal-assistant', 'WARNING'):
                apart.LOG.addHandler(log)  # as the service's (watch_faults), next to assertLogs' own
                machine_main.App.graph_worker(app)
            return [c.args[1] for c in store.record_error.call_args_list]

        self.assertEqual(worker(-signals.SIGTERM), [])  # the service stopping, its stop flag not set yet
        self.assertEqual(worker(-signals.SIGINT), [])
        self.assertEqual(worker(-signals.SIGHUP, stop_set=True), [])  # anything once the service is stopping
        self.assertEqual(worker(-signals.SIGKILL), ['Killed.graph_worker'])
        self.assertEqual(worker(-signals.SIGSEGV), ['Stopped.graph_worker'])
        self.assertIsInstance(apart.stopped(-signals.SIGKILL), apart.Stopped)  # every caller that skips a Stopped round skips this too

    def test_a_busy_worker_waits_then_retries_without_building_here_or_logging_an_error(self):
        stop = mock.Mock()
        stop.is_set.side_effect = [False, False, True]  # one round
        app = self.app(stop=stop, graph_freshness=lambda: None, gbrain_after_build=True)
        app.graph_dirty.wait.return_value = True
        app.graph_build = lambda **kwargs: machine_main.App.graph_build(app, **kwargs)
        with (mock.patch.object(openclaw_cli, '_free', threading.BoundedSemaphore(1)), openclaw_cli.slot(),
              mock.patch.object(subprocess, 'Popen') as child, mock.patch.object(graph, 'build') as here,
              self.assertNoLogs('personal-assistant', 'WARNING')):
            machine_main.App.graph_worker(app)
        child.assert_not_called()
        here.assert_not_called()
        app.graph_dirty.set.assert_called_once()
        stop.wait.assert_called_once_with(graph_actions.GRAPH_RETRY_SECONDS)
        self.assertTrue(app.gbrain_after_build)
        app.gbrain_start.assert_not_called()

    def test_the_worker_builds_apart_and_here_when_no_child_can(self):
        app = self.app()
        with mock.patch.object(apart, 'run', return_value=None) as run:
            summary = machine_main.App.graph_build(app, apart=True)
        run.assert_called_once()
        self.assertTrue(summary['people'], 'built here instead')
        with mock.patch.object(apart, 'run') as run:
            machine_main.App.graph_build(app)
        run.assert_not_called()  # a command, or an edit that found no slot in time (graph_build_now)

    def edit_app(self, *answers):
        """An app whose builds apart end as `answers` say, in turn; its builds here are a mock."""
        app = self.app()
        app.graph_build = mock.Mock(side_effect=answers)
        return app

    def test_an_edit_builds_in_a_child_and_the_answer_has_it(self):
        app = self.app()
        app.graph_build = lambda **kwargs: machine_main.App.graph_build(app, **kwargs)
        with mock.patch.object(graph, 'build') as here:
            summary = machine_main.App.graph_build_now(app)
        here.assert_not_called()
        self.assertTrue(summary['people'], 'the child built')
        self.assertTrue(self.built(self.stores[0])[0], 'on the Graph as the edit answers')
        app.graph_later.assert_not_called()

    def test_an_edit_waits_for_the_slot(self):
        app = self.edit_app(apart.Busy('openclaw', 0), apart.Busy('openclaw', 0), {'people': 2})
        with mock.patch.object(graph_actions.time, 'sleep') as sleep:
            self.assertEqual(machine_main.App.graph_build_now(app), {'people': 2})
        self.assertEqual(sleep.call_count, 2)
        self.assertEqual(app.graph_build.call_args_list, [mock.call(apart=True)] * 3)
        app.graph_later.assert_not_called()

    def test_an_edit_that_finds_no_slot_builds_here_so_its_answer_has_it(self):
        app = self.edit_app(apart.Busy('openclaw', 0), {'people': 2})
        with mock.patch.object(graph_actions, 'GRAPH_SLOT_WAIT', 0):
            self.assertEqual(machine_main.App.graph_build_now(app), {'people': 2})
        self.assertEqual(app.graph_build.call_args_list, [mock.call(apart=True), mock.call()])
        app.graph_later.assert_not_called()

    def test_an_edit_whose_child_was_stopped_goes_to_the_worker(self):
        """Out of memory: the same build here would need as much, on top of the server's own."""
        import signal as signals
        for why in (apart.Killed(signals.SIGKILL), apart.Stopped(signals.SIGTERM), graph.Outdated()):
            with self.subTest(type(why).__name__):
                app = self.edit_app(why)
                machine_main.App.graph_build_now(app)
                app.graph_build.assert_called_once_with(apart=True)
                app.graph_later.assert_called_once_with()

    def test_an_edits_real_error_is_not_hidden(self):
        app = self.edit_app(ValueError('broken'))
        with self.assertRaises(ValueError):
            machine_main.App.graph_build_now(app)
        app.graph_later.assert_not_called()

    def test_each_try_apart_is_a_child_of_its_own_and_the_mark_is_the_published_tries(self):
        """The worker's tries are graph.build's (graph_setup.build), each one in a child of its own that reads
        config.json's owner itself; the last holds the lock. The keep mark is the owner the published try built from."""
        app = self.app(config_path='/no/config.json')
        calls = []

        def run(store, config, *args, lock_last, tries=None, saved=None, **kwargs):
            calls.append((lock_last, tries, saved))
            if len(calls) <= graph.BUILD_TRIES:
                raise graph.Outdated()
            return {'people': 1, 'identity': 'published'}
        with mock.patch.object(apart, 'run', side_effect=run):
            self.assertEqual(machine_main.App.graph_build(app, apart=True), {'people': 1, 'identity': 'published'})
        self.assertEqual(calls, [(False, 1, '/no/config.json')] * graph.BUILD_TRIES + [(True, 0, '/no/config.json')])
        self.assertEqual(app.graph_mark[0], graph_actions._inputs((CONFIG, None, set(), {}), 'published'))

class SealedApart(Apart):
    """The child writes a protected store with the same key."""
    PROTECT = True

    def setUp(self):
        super().setUp()
        self.assertTrue(self.stores[0].sealer and self.stores[0]._seal_key)


if __name__ == '__main__':
    unittest.main()
