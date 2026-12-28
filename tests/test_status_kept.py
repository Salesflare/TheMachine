"""The status is built once and kept until the database or config changes (StatusApp.status_kept): the dashboard asks
on every load, poll and action, from each open tab, and each one was built in full (half a second quiet, up to half a
minute on a busy Machine). What changes without them (the model's state, reviews running, the heartbeat) is fresh on
every ask, and what only Settings shows comes from api/settings, not the status."""
import datetime as dt
import sqlite3
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from machine import speed_days
from machine import actions
from machine.app import serve as serve_module
from machine.app import status
from machine import timing
import machine.main as machine_main
from machine.store.views import DONE_FIRST
from machine.web import handler

NOW = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
WORK = {'id': 'work', 'email': 'owner@acme.example', 'service': 'gmail', 'boundary': 'work:Acme'}
SETTINGS_ONLY = ('agents_settings', 'signatures', 'lookups', 'own_addresses')


def mail(n):
    return {'account_id': 'work', 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': (NOW - dt.timedelta(hours=n)).isoformat(),
            'title': f'Mail {n}', 'body': 'Hello', 'deleted': False,
            'metadata': {'from': f'Sam Lee <sam{n}@client.example>', 'to': 'owner@acme.example', 'labels': ['INBOX'], 'thread_id': f't{n}'}}


class StatusKept(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config_path, self.app.config = self.store, None, {'accounts': [WORK]}
        self.builds, built = [], self.app.status_built

        def counted(done):
            self.builds.append(done)
            return built(done)
        self.app.status_built = counted
        # the minute is part of what keeps it (status_mark): it stands still, or a test that crosses one builds it again
        minute = patch('machine.app.status.now', return_value=NOW.isoformat()); minute.start(); self.addCleanup(minute.stop)
        self.status(); self.status(); self.builds.clear()  # a new database's first build makes its tables: one more build
        self.addCleanup(lambda: (self.app.__dict__.get('_status_kept') or {}).get('watch') and self.app._status_kept['watch'].close())
        self.addCleanup(timing.aside_settled)  # first: what a poll left to the side thread still writes in the folder

    def status(self):
        return self.app.action('status', {'full': True, 'done': 25})

    def as_a_request(self, ask=None):
        """The status as a dashboard request asks for it: what is handed aside then runs on the side thread."""
        timing._REQUEST_TIMING.value = spent = {'db_wait': 0.0, 'db_held': 0.0, 'db_connections': 0, 'read': True}
        try:
            return (ask or self.status)()
        finally:
            timing._REQUEST_TIMING.value = None
            timing.close_kept(spent)

    def test_asked_again_without_a_change_it_is_built_once(self):
        first = self.status()
        for _ in range(4):
            self.assertEqual(self.status(), first)
        self.assertEqual(self.builds, [])
        self.app.action('status', {'full': True})  # another Done page (the CLI): its own build
        self.assertEqual(self.builds, [None])

    def test_the_first_page_after_a_start_has_the_list_made_before_the_workers(self):
        waited, self.app.stop = [], threading.Event()
        self.app.__dict__.pop('_status_quality', None)
        noted = patch.object(speed_days, 'note', lambda what, seconds: spans.append((what, seconds >= 0)))
        spans = []
        noted.start(); self.addCleanup(noted.stop)
        self.app.first_list()
        self.assertEqual(spans, [('first_list', True)], 'a quick one counts too')
        self.assertEqual(self.builds, [DONE_FIRST])
        self.assertIn('_status_quality', self.app.__dict__, 'with its figures: no page counts them beside the workers')
        found = self.app.action('status', {'full': True, 'done': DONE_FIRST, 'recent': True}, owner_dashboard=True)
        self.assertEqual((len(self.builds), 'suggestions' in found), (1, True))  # that one, with nothing built again
        with patch.object(self.app, 'status_kept', side_effect=ValueError), self.assertLogs(level='ERROR'):
            self.app.first_list()  # the start goes on
        self.assertEqual(len(spans), 1, 'one that failed has no time')
        going = threading.Event()
        self.addCleanup(going.set)
        with patch.object(self.app, 'status_kept', lambda done: going.wait(20)), patch.object(serve_module, 'FIRST_LIST', 0.05):
            at = time.monotonic()
            self.app.first_list()  # a slow one never holds the workers up
            waited.append(time.monotonic() - at)
        self.assertLess(waited[0], 5)

    def test_the_quality_figures_are_counted_after_the_answer_and_the_next_poll_has_them(self):
        """Nobody waits for How it's going's figures: an answer after a to-do changed has the ones before, and the next
        poll the new ones. A to-do that changes while they are counted is counted too."""
        self.store.commit_page('work', {}, [mail(1)])
        cards = [self.store.suggest(f's{n}', f'Card {n}', 'Body', [1])['id'] for n in range(2)]
        counted, going, go = self.store.quality_report, threading.Event(), threading.Event()
        self.as_a_request(); timing.aside_settled(); before = self.as_a_request()['quality']  # the tables a status counts are watched by now

        def slow():
            going.set()
            self.assertTrue(go.wait(10))
            return counted()

        answer = self.as_a_request
        with patch.object(self.store, 'quality_report', slow):
            self.store.decide(cards[0], 'reject', '', 'r0', 'dashboard')
            self.assertEqual(answer()['quality'], before)  # answered while the figures wait
            self.assertTrue(going.wait(10))
            self.store.decide(cards[1], 'reject', '', 'r1', 'dashboard')
            self.assertEqual(answer()['quality'], before)
            go.set()
            self.assertTrue(timing.aside_settled())
        after = answer()['quality']  # the next poll, whatever it builds
        self.assertEqual((after['dismissed'], after['open']), (before['dismissed'] + 2, before['open'] - 2))
        self.assertEqual(after, counted())

    def test_the_quality_figures_are_counted_once_the_status_is_handed_out(self):
        """Also for a build made on the side: a request that waits for that build doesn't wait for the count."""
        self.status()
        busy, counted = [], self.store.quality_report
        with patch.object(self.store, 'quality_report', lambda: busy.append(self.app._status_kept['busy']) or counted()):
            self.store.commit_page('work', {}, [mail(2)])
            self.store.suggest('late', 'Late', 'Body', [1])
            self.builds.clear()
            self.assertEqual(self.status()['quality']['open'], 1)
        self.assertEqual((self.builds, busy), ([25], [False]))

    def test_the_first_status_since_the_start_has_the_quality_figures(self):
        del self.app.__dict__['_status_quality'], self.app.__dict__['_status_kept']
        self.assertEqual(self.as_a_request()['quality'], self.store.quality_report())

    def test_the_first_figures_are_counted_once_for_every_page_that_asks(self):
        del self.app.__dict__['_status_quality']
        count, asked, together = self.store.quality_report, [], threading.Barrier(4)

        def slow():
            asked.append(1)
            time.sleep(0.2)
            return count()

        def page():
            together.wait(10)
            found.append(self.app.status_quality())
        found = []
        with patch.object(self.store, 'quality_report', slow):
            pages = [threading.Thread(target=page) for _ in range(4)]
            [p.start() for p in pages]; [p.join(20) for p in pages]
        self.assertEqual((asked, found), ([1], [count()] * 4))

    def test_the_command_line_s_status_does_not_take_the_dashboard_s_away(self):
        first = self.status()
        for _ in range(3):
            self.app.action('status', {'full': True})  # the last 100 done: another Done list than the page's
            self.assertEqual(self.status(), first)
        self.assertEqual(self.builds, [None], 'one build for the command line, none for the page')
        self.store.commit_page('work', {}, [mail(1)])
        self.app.status_written()
        self.assertEqual(self.app.action('status', {'full': True})['connectors'], self.status()['connectors'])
        self.assertEqual(self.builds, [None, None, 25], 'after a change each is built again: neither shows the old one')

    def test_only_the_last_two_done_lists_are_kept(self):
        for done in (25, None, 5, 7):
            self.app.action('status', {'full': True, 'done': done})
        self.assertEqual(list(self.app._status_kept['each']), [5, 7])

    def test_a_page_takes_its_own_kept_one_while_the_command_line_s_is_built(self):
        kept = self.app.status_kept(25)
        self.store.commit_page('work', {}, [mail(1)])  # a change since: the command line's build is a long one
        building, go = threading.Event(), threading.Event()
        built = self.app.status_built
        self.app.status_built = lambda done: (building.set(), go.wait(10), built(done))[2]
        cli = threading.Thread(target=lambda: self.app.status_kept(None)); cli.start()
        self.addCleanup(cli.join); self.addCleanup(go.set)
        self.assertTrue(building.wait(10))
        self.assertIs(self.app.status_kept(25), kept, 'at once, not after that build')

    def test_an_error_or_speed_report_keeps_it(self):
        from machine import error_feed
        from machine import load_speed

        def report():
            with self.store.connect() as db:
                load_speed.ensure(db)
                errors = error_feed.record_client(db, [{'api': 'api/calendar', 'status': 500}])
                return errors, load_speed.note(db, [{'drawn': 300, 'tap': 400, 'warm': True, 'phone': True, 'app': False}], '2026-12-22', 'v1')
        self.assertEqual(report(), (1, 1), 'both were written')
        first = self.status(); self.builds.clear()  # the first report makes its table
        self.assertEqual(report(), (1, 1))
        self.assertEqual(self.status(), first)
        self.assertEqual(self.builds, [])

    def test_failed_goals_read_does_not_cost_the_status(self):
        self.assertEqual(self.status()['goals'], {'items': [], 'ask': None, 'sides': ['work']})
        self.store.commit_page('work', {}, [mail(1)])  # force a new build
        with patch('machine.routines.goals.view', side_effect=sqlite3.OperationalError), self.assertLogs('personal-assistant', 'WARNING') as log:
            reply = self.status()
        self.assertIsNone(reply['goals'])
        self.assertEqual([c['id'] for c in reply['connectors']], ['work'])
        self.assertIn('goals status error=OperationalError', log.output[0])

    def test_a_change_in_the_database_builds_it_again(self):
        self.status()
        self.store.commit_page('work', {}, [mail(1)])  # this process
        self.status(); self.assertEqual(len(self.builds), 1)
        self.status(); self.assertEqual(len(self.builds), 1)
        with sqlite3.connect(self.store.path) as db:  # another process (a worker)
            db.execute("UPDATE events SET title='Mail one' WHERE source_id='m1'")
        self.status(); self.assertEqual(len(self.builds), 2)

    def test_a_config_change_or_the_next_minute_builds_it_again(self):
        self.status()
        self.app.config['owner_name'] = 'Pat'
        self.status(); self.assertEqual(len(self.builds), 1)
        with patch('machine.app.status.now', return_value='2099-01-01T00:00:00+00:00'):
            self.status(); self.assertEqual(len(self.builds), 2)

    def test_what_changes_in_memory_is_fresh_without_a_build(self):
        self.status()
        self.app.model_usage = {'used': 42}
        out = self.status()
        self.assertEqual(out['model_usage'], {'used': 42})
        self.assertEqual(self.builds, [])
        out['review_health']['marked'] = True  # a caller changing its copy leaves the kept one alone
        self.assertNotIn('marked', self.status()['review_health'])

    def test_requests_at_once_share_one_build(self):
        # One tab starts the build, five more ask while it runs. The minute is part of what the status is kept for, so
        # the clock stands still here: a minute turning during the build made the late ones build again (on a busy runner)
        built, building, release = self.app.status_built, threading.Event(), threading.Event()

        def slow(done):
            building.set(); release.wait(10)
            return built(done)
        self.app.status_built = slow
        self.store.commit_page('work', {}, [mail(1)])  # something new: one build is due
        out = []

        def ask():
            out.append(self.status())
        with patch('machine.app.status.now', return_value=NOW.isoformat()):
            threads = [threading.Thread(target=ask)]
            threads[0].start(); self.assertTrue(building.wait(10))
            threads += [threading.Thread(target=ask) for _ in range(5)]
            for t in threads[1:]: t.start()
            time.sleep(0.2); release.set()  # the five are waiting on it by now (or come after it: kept, as nothing changed)
            for t in threads: t.join(10)
        self.assertEqual(len(out), 6)
        self.assertEqual(len(self.builds), 1, 'six tabs asking at once: one build')

    # A busy Machine commits every few seconds (the Network's rounds, syncs, reviews): builds ran back to back, and a request
    # that came during one waited for it and then for its own, up to 45 s, past the desktop robot's 20 s
    def slow_first_build(self):
        built, building, release = self.app.status_built, threading.Event(), threading.Event()

        def slow(done):
            if not building.is_set():
                building.set(); release.wait(10)
            return built(done)
        self.app.status_built = slow
        return building, release

    def asked(self):
        out = []
        thread = threading.Thread(target=lambda: out.append(self.status()))
        thread.start()
        return thread, out

    def test_a_request_while_a_build_runs_takes_the_kept_one_at_once(self):
        before = self.status()
        building, release = self.slow_first_build()
        self.addCleanup(release.set)
        self.store.commit_page('work', {}, [mail(1)])  # a worker's commit: a build is due
        first, _ = self.asked(); self.assertTrue(building.wait(10))
        self.store.commit_page('work', {}, [mail(2)])  # and another one while it runs
        late, out = self.asked(); late.join(2)
        self.assertFalse(late.is_alive(), 'never queued behind the build that runs')
        self.assertEqual(out[0]['suggestions'], before['suggestions'])
        release.set(); first.join(10)
        self.assertEqual(len(self.builds), 1)

    def test_after_the_owner_acted_a_request_waits_for_a_build_begun_after(self):
        before = self.status()
        building, release = self.slow_first_build()
        self.addCleanup(release.set)
        self.store.commit_page('work', {}, [mail(1)])
        first, _ = self.asked(); self.assertTrue(building.wait(10))
        self.app.status_written()  # the owner's action, while the build runs
        with self.store.connect() as db:
            ids = [r['id'] for r in db.execute('SELECT id FROM events')]
        self.store.suggest('todo-1', 'Reply to Sam', 'Body', ids[:1])
        self.app.status_written()
        late, out = self.asked(); late.join(0.5)
        self.assertTrue(late.is_alive(), 'neither the kept one nor the running build: both began before the action')
        release.set(); first.join(10); late.join(10)
        self.assertEqual(len(out[0]['suggestions']), len(before['suggestions']) + 1, 'with what the owner just did')
        self.assertEqual(len(self.builds), 2)

    def test_a_request_after_a_build_begun_after_the_action_takes_that_one(self):
        self.status()
        self.app.status_written()
        building, release = self.slow_first_build()
        self.addCleanup(release.set)
        self.store.commit_page('work', {}, [mail(1)])
        first, _ = self.asked(); self.assertTrue(building.wait(10))
        self.store.commit_page('work', {}, [mail(2)])  # a worker's commit during it
        late, out = self.asked(); late.join(0.5)
        self.assertTrue(late.is_alive(), 'the kept one began before the action')
        release.set(); first.join(10); late.join(10)
        self.assertEqual(len(out), 1)
        self.assertEqual(len(self.builds), 1, 'the build that ran began after the action: no second one')

    # A poll (a request) with no build running takes the kept one too, and the build runs on the side for its next ask:
    # each of a build's reads waited its turn behind the service's busy threads, and a poll that built took up to 15 s
    def polled(self):
        timing._REQUEST_TIMING.value = spent = {'db_wait': 0.0, 'db_held': 0.0, 'db_connections': 0, 'read': True}
        try:
            return self.status()
        finally:
            timing._REQUEST_TIMING.value = None
            timing.close_kept(spent)

    def built_on_the_side(self, count):
        for _ in range(200):
            if len(self.builds) >= count and not self.app._status_kept['busy']:
                return
            time.sleep(0.05)
        self.fail('no build on the side')

    def test_a_poll_takes_the_kept_one_and_the_next_poll_the_new_one(self):
        before = self.polled()
        self.store.commit_page('work', {}, [mail(1)])  # a worker's commit: a build is due
        with self.store.connect() as db:
            self.store.suggest('todo-1', 'Reply to Sam', 'Body', [db.execute('SELECT id FROM events').fetchone()['id']])
        self.assertEqual(self.polled()['suggestions'], before['suggestions'], 'at once, without waiting for a build')
        self.built_on_the_side(1)
        self.assertEqual(len(self.polled()['suggestions']), len(before['suggestions']) + 1)
        self.assertEqual(len(self.builds), 1)

    def test_after_a_heavy_build_polls_wait_before_the_next_but_never_for_a_to_do(self):
        # Mail coming in all the time: polls of open dashboards had it built back to back
        with patch('machine.app.status.STATUS_HEAVY', 0), patch('machine.app.status.STATUS_REST', 10_000):
            self.store.commit_page('work', {}, [mail(1)])
            self.polled()
            self.built_on_the_side(1)
            for n in (2, 3, 4):
                self.store.commit_page('work', {}, [mail(n)])
                self.polled()
                self.assertTrue(timing.aside_settled())
            self.assertEqual(len(self.builds), 1)
            with self.store.connect() as db:
                event = db.execute('SELECT id FROM events').fetchone()['id']
            self.store.suggest('todo-1', 'Reply to Sam', 'Body', [event])
            self.polled()
            self.built_on_the_side(2)
            self.assertEqual([s['title'] for s in self.polled()['suggestions']], ['Reply to Sam'])
            self.store.commit_page('work', {}, [mail(5)])
            self.app.status_written()  # what the owner did shows at once, as before
            self.polled()
            self.assertEqual(len(self.builds), 3)

    def test_after_the_owner_acted_a_poll_waits_for_a_new_build(self):
        before = self.polled()
        self.store.commit_page('work', {}, [mail(1)])
        with self.store.connect() as db:
            self.store.suggest('todo-1', 'Reply to Sam', 'Body', [db.execute('SELECT id FROM events').fetchone()['id']])
        self.app.status_written()
        self.assertEqual(len(self.polled()['suggestions']), len(before['suggestions']) + 1, 'with what the owner just did')
        self.assertEqual(len(self.builds), 1)

    # After a press on a to-do a poll waits STATUS_WAIT for the new list at most, then takes the kept one with what changed
    # in it: on a busy computer with a lot of data every open page waited up to 50 s for a build begun after the press
    def pressed_while_a_build_runs(self, *change):
        """(what a poll shows after change() while the build is held up, what it shows once that build is in)."""
        building, release = self.slow_first_build()
        self.addCleanup(release.set)
        self.store.commit_page('work', {}, [mail(1)])
        first, _ = self.asked(); self.assertTrue(building.wait(10))
        for card, does in change:
            self.app.status_written(card)
            does()
            self.app.status_written(card)
        begun = time.monotonic()
        with patch('machine.app.status.STATUS_WAIT', 0.05):
            at_once = self.polled()
        self.assertLess(time.monotonic() - begun, 5)
        self.assertTrue(self.app._status_kept['busy'], 'the build that was running is still held up')
        release.set(); first.join(10); self.assertTrue(timing.aside_settled(20))
        self.assertGreater(self.app._status_kept['last']['checked'], self.app._status_written, 'and the whole one is built behind it')
        return at_once, self.polled()

    def decide(self, card, choice, **more):
        return self.store.decide(card, choice, '', f'press-{card}-{choice}', 'dashboard', **more)

    def four_cards(self):
        self.store.commit_page('work', {}, [mail(9)])
        with self.store.connect() as db:
            event = db.execute('SELECT id FROM events').fetchone()['id']
        cards = [self.store.suggest(f'todo-{n}', f'Reply to Sam about {n}', 'Body', [event])['id'] for n in range(4)]
        self.decide(cards[3], 'complete')
        self.status(); self.builds.clear()
        return event, cards

    def test_after_a_press_a_poll_never_waits_for_a_whole_build(self):
        event, (done, later, other, closed) = self.four_cards()
        until = (NOW + dt.timedelta(days=1)).isoformat()
        at_once, whole = self.pressed_while_a_build_runs(
            (done, lambda: self.decide(done, 'complete')),
            (later, lambda: self.decide(later, 'snooze', snoozed_until=until)),
            (closed, lambda: self.store.suggest('todo-new', 'Call Ann', 'Body', [event])))  # and one that came by itself
        self.assertEqual({c['title']: c['status'] for c in at_once['suggestions']},
                         {'Call Ann': 'pending', 'Reply to Sam about 0': 'completed', 'Reply to Sam about 1': 'snoozed',
                          'Reply to Sam about 2': 'pending', 'Reply to Sam about 3': 'completed'})
        self.assertEqual(at_once['suggestions'], whole['suggestions'], 'every row as the whole build has it, in its order')
        for part in ('done_counts', 'suggestion_counts', 'deliveries', 'done_tally', 'recurring_offer', 'follow_up_progress'):
            self.assertEqual(at_once[part], whole[part], part)

    def test_one_more_done_to_do_takes_the_place_of_the_oldest(self):
        _, cards = self.four_cards()
        self.decide(cards[2], 'complete')
        old = (NOW - dt.timedelta(days=3)).isoformat()
        with self.store.connect() as db:
            db.execute('UPDATE decisions SET created_at=? WHERE suggestion_id IN (?,?)', (old, cards[2], cards[3]))  # both at once
        done = self.app.action
        with patch.object(self, 'status', lambda: done('status', {'full': True, 'done': 2})):
            self.status(); self.builds.clear()
            at_once, whole = self.pressed_while_a_build_runs((cards[0], lambda: self.decide(cards[0], 'complete')))
        self.assertNotIn(max(cards[2:]), [c['id'] for c in at_once['suggestions']])
        self.assertEqual(at_once['suggestions'], whole['suggestions'])

    def test_what_an_action_did_to_to_dos_it_does_not_name_shows_at_once(self):
        """Done or Snooze on a conversation in the Inbox closes or snoozes its to-dos, one snoozed to another day keeps
        its row, and New to-do adds one: none of those actions names a to-do."""
        event, cards = self.four_cards()
        until = [(NOW + dt.timedelta(days=n)).isoformat() for n in (3, 9)]
        self.decide(cards[2], 'snooze', snoozed_until=until[0])
        self.status(); self.builds.clear()

        def inbox():
            self.decide(cards[0], 'complete')
            self.store.decide(cards[2], 'snooze', '', 'later', 'dashboard', snoozed_until=until[1])
            self.store.suggest('todo-new', 'Call Sam', 'Body', [event])
        at_once, whole = self.pressed_while_a_build_runs(('', inbox))
        self.assertEqual(at_once['suggestions'], whole['suggestions'])
        shown = {c['id']: c for c in at_once['suggestions']}
        self.assertEqual((shown[cards[0]]['status'], shown[cards[2]]['snoozed_until']), ('completed', until[1]))
        self.assertIn('Call Sam', [c['title'] for c in at_once['suggestions']])

    def test_a_to_do_that_is_gone_leaves_the_list_at_once(self):
        _, cards = self.four_cards()

        def remove():
            with self.store.connect() as db:
                db.execute('PRAGMA foreign_keys=OFF')
                db.execute('DELETE FROM suggestions WHERE id=?', (cards[1],))
        at_once, whole = self.pressed_while_a_build_runs((cards[0], remove))
        self.assertEqual([c['id'] for c in at_once['suggestions']], [c['id'] for c in whole['suggestions']])
        self.assertNotIn(cards[1], [c['id'] for c in at_once['suggestions']])

    def test_the_kept_list_is_never_changed_by_what_is_patched_in(self):
        _, cards = self.four_cards()
        kept = self.app._status_kept['last']['result']
        before = [dict(c) for c in kept['suggestions']]
        self.pressed_while_a_build_runs((cards[0], lambda: self.decide(cards[0], 'complete')))
        self.assertEqual(kept['suggestions'], before)

    def test_after_an_action_that_is_not_about_one_to_do_a_poll_waits_for_the_build(self):
        _, cards = self.four_cards()
        self.app.status_written(cards[0])
        self.app.status_written()  # a setting: what it changed is nowhere in the to-dos
        with patch('machine.app.status.STATUS_WAIT', 0):
            self.assertIsNone(self.app.status_after_press(25))
            self.store.suggest('todo-new', 'Call Ann', 'Body', [1])
            self.assertIn('Call Ann', [c['title'] for c in self.polled()['suggestions']])
        self.assertEqual(len(self.builds), 1)

    def test_an_action_without_a_snapshot_change_checks_once(self):
        self.status()
        self.app.status_written()
        before = self.app._status_kept['last']
        self.polled()
        self.assertIs(self.app._status_kept['last']['result'], before['result'])
        self.assertGreater(self.app._status_kept['last']['checked'], self.app._status_written)

    def test_settings_only_parts_come_from_settings_views(self):
        status = self.status()
        for key in SETTINGS_ONLY:
            self.assertNotIn(key, status)
        self.assertEqual(set(self.app.settings_views()), set(SETTINGS_ONLY))

    def test_without_a_database_file_nothing_is_kept(self):
        self.builds.clear()
        self.app.store = type('Bare', (), {'path': None, '__getattr__': lambda s, n: getattr(self.store, n)})()
        self.status(); self.status()
        self.assertEqual(len(self.builds), 2)

    # A page's first read (api/status with X-Status-Kept) may take the one kept a moment ago (status_recent): shown at once with its
    # age while the current one is built on the side, and the page asks for that right after
    def recent(self):
        return self.app.action('status', {'full': True, 'done': 25, 'recent': True})

    def test_a_first_read_takes_the_kept_one_and_the_current_one_is_built(self):
        kept = self.app.status_kept(25)
        self.store.commit_page('work', {}, [mail(1)])  # a change since
        out = self.recent()
        self.assertTrue(0 <= out.pop('_kept') < status.STATUS_RECENT)
        for part in ('suggestions', 'promises', 'connectors'):
            self.assertIs(out[part], kept[part], 'the one kept, as it was')
        self.assertEqual(len(self.builds), 1, 'and the current one built on the side')
        self.assertNotIn('_kept', self.status())
        self.assertEqual(len(self.builds), 1, 'which the next read takes')

    def test_a_first_read_has_what_changes_in_memory_fresh(self):
        self.status()
        self.app.model_usage = {'used': 7}
        self.assertEqual(self.recent()['model_usage'], {'used': 7})

    def grown_old(self, seconds=240):
        """The kept list as it is after a while in which nobody asked."""
        kept = self.app._status_kept
        old = {**kept['last'], 'started': kept['last']['started'] - seconds, 'checked': kept['last']['checked'] - seconds, 'next': 0.0}
        kept['last'], kept['each'] = old, {25: old}
        return old

    def test_the_app_opened_after_a_while_shows_the_to_dos_as_they_are_now_before_the_whole_list_is_built(self):
        """A kept list from hours ago: a page's first read waited for a whole build, 5 to 22 s on a busy computer. It has the
        to-dos of now with that list's age, starts no build beside it, and the page's next read has the whole list."""
        self.store.commit_page('work', {}, [mail(1), mail(2)])
        gone, _, removed = [self.store.suggest(k, k, 'Body', [1])['id'] for k in ('Reply to Sam', 'Call Ann', 'Old one')]
        self.decide(removed, 'complete')
        self.status(); self.grown_old(7200); self.builds.clear()
        self.decide(gone, 'complete')
        self.store.suggest('new', 'Book the room', 'Body', [2])
        with self.store.connect() as db:  # a done one removed meanwhile: neither it nor what was decided on it shows
            db.execute('PRAGMA defer_foreign_keys=ON')
            db.execute('DELETE FROM suggestions WHERE id=?', (removed,))
            for table, *_ in db.execute('PRAGMA foreign_key_check').fetchall():
                db.execute(f'DELETE FROM {table} WHERE suggestion_id=?', (removed,))
        out = self.as_a_request(self.recent)
        self.assertTrue(timing.aside_settled(20))
        self.assertEqual(self.builds, [])
        self.assertGreaterEqual(out.pop('_kept'), 7200)
        self.assertEqual({c['title']: c['status'] for c in out['suggestions']}, {'Reply to Sam': 'completed', 'Call Ann': 'pending', 'Book the room': 'pending'})
        self.assertNotIn(removed, [d['suggestion_id'] for d in out['decisions']])
        whole = self.as_a_request()
        self.assertEqual(len(self.builds), 1)
        self.assertEqual(whole['suggestions'], out['suggestions'])

    def test_a_run_that_went_on_meanwhile_shows_as_it_is_now(self):
        self.store.commit_page('work', {}, [mail(1)])
        card = self.store.suggest('a', 'Reply to Sam', 'Body', [1])['id']
        with self.store.connect() as db:
            db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES(?,'d','j','running',?,?)", (card, NOW.isoformat(), NOW.isoformat()))
        self.status(); self.grown_old()
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='blocked',reason='Which day?',updated_at=?", ((NOW + dt.timedelta(minutes=1)).isoformat(),))
        self.assertEqual([c['preparation_status'] for c in self.recent()['suggestions']], ['blocked'])

    def test_a_slow_line_says_why_it_waited_for_the_whole_list(self):
        self.status()
        self.assertEqual(self.app.status_waits(30, True), 'first_none')
        self.grown_old()
        self.assertEqual(self.app.status_waits(25, False), 'poll_old')
        self.app.status_written()
        self.assertEqual(self.app.status_waits(25, False), 'poll_action:other')
        self.app.status_written(None, 'set_voice')
        self.assertEqual(self.app.status_waits(25, False), 'poll_action:set_voice')

    def test_an_old_list_is_not_shown_after_a_setting_or_another_config(self):
        self.status(); old = self.grown_old()
        self.app.config = {'accounts': [WORK], 'other': 1}
        self.assertIsNone(self.app.status_older(25))
        self.app.config = {'accounts': [WORK]}
        self.assertIsNotNone(self.app.status_older(25))
        self.app._status_kept['last'], self.app._status_kept['each'] = old, {25: old}
        self.app.status_written()  # a setting: what it changed is nowhere in the to-dos
        self.assertIsNone(self.app.status_older(25))

    def test_a_to_do_pressed_long_ago_is_still_made_again_in_a_list_from_before_it(self):
        self.status(); self.grown_old(7200)
        self.app.status_written('first')
        self.app._status_cards['first'] -= status.STATUS_RECENT + 60
        self.app.status_written('second')
        self.assertEqual(set(self.app._status_cards), {'first', 'second'})

    def test_a_restarted_machine_has_none_from_before(self):
        self.status()
        self.app = object.__new__(machine_main.App)  # a new process: nothing kept in memory
        self.app.store, self.app.config_path, self.app.config = self.store, None, {'accounts': [WORK]}
        self.addCleanup(lambda: (self.app.__dict__.get('_status_kept') or {}).get('watch') and self.app._status_kept['watch'].close())
        self.assertIsNone(self.app.status_recent(25))
        self.assertNotIn('_kept', self.recent())

    def test_only_a_first_read_of_the_same_done_page_takes_it(self):
        self.status()
        self.assertIsNone(self.app.status_recent(None))
        self.assertNotIn('_kept', self.status())


class OwnerActionMarks(unittest.TestCase):
    """The web server marks the owner's own actions (StatusApp.status_written) as they start and end; an agent's does not."""
    def setUp(self):
        import assistant as a
        import served
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.app = object.__new__(a.App)
        self.app.store, self.app.token, self.app.stop = a.Store(Path(self.temp.name) / 'events.sqlite'), 'test-token', threading.Event()
        self.app.graph_dirty, self.app.owner_token = threading.Event(), 'owner-key'
        self.app.config = {'accounts': [], 'tailscale_owner': 'owner@example.com', 'dashboard_host': 'machine.example:8443',
                           'port': 0, 'http_timeout': 1, 'digest_at': '08:30'}
        self.marks, self.about = [], []
        marking = patch.object(a.App, 'status_written', lambda app, about=None, action='': self.about.append(about) or self.marks.append(time.monotonic())); marking.start(); self.addCleanup(marking.stop)
        self.port = served.serve(self, a)

    def post(self, headers, action='whats_new_seen', args=None):
        import http.client
        import json
        conn = http.client.HTTPConnection('127.0.0.1', self.port, timeout=10)
        conn.request('POST', '/api/action', json.dumps({'action': action, 'args': args or {}}), {'Content-Type': 'application/json', **headers})
        response = conn.getresponse(); response.read(); conn.close()
        return response.status

    def test_a_page_that_opens_registers_for_notifications_again_and_nobody_waits_for_a_new_list(self):
        """Each page load with notifications on made every open page wait for a whole new to-do list, most of all right
        after a restart, when they all open again."""
        from machine.web.serving import dashboard_csrf
        headers = {'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com',
                   'Origin': 'https://machine.example:8443', 'X-CSRF-Token': dashboard_csrf('test-token', 'owner@example.com')}
        here = {'endpoint': 'https://push.example/one', 'keys': {'p256dh': 'k' * 20, 'auth': 'a' * 20}}

        def written():
            with self.app.store.connect() as db:
                return db.execute('SELECT total(n) FROM data_stamps').fetchone()[0]
        with self.app.store.connect() as db:
            from machine import stamps
            stamps.watch(db, ['push_subscriptions'])
        self.assertEqual(self.post(headers, 'push_subscribe', here), 200)
        self.assertEqual(len(self.marks), 1, 'a new one shows at once')
        self.assertEqual(self.post(headers, 'push_desk', {'desk': 'd' * 32, 'endpoint': here['endpoint']}), 200)
        before = written()
        for _ in range(3):
            self.assertEqual(self.post(headers, 'push_subscribe', here), 200)
            self.assertEqual(self.post(headers, 'push_desk', {'desk': 'd' * 32, 'endpoint': here['endpoint']}), 200)
        self.assertEqual((len(self.marks), written()), (1, before))
        self.post(headers, 'push_subscribe', {**here, 'keys': {**here['keys'], 'auth': 'b' * 20}})
        self.assertEqual(len(self.marks), 2, 'other keys are a change')

    def test_a_dashboard_action_marks_and_an_agent_s_does_not(self):
        from machine.web.serving import dashboard_csrf
        headers = {'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com',
                   'Origin': 'https://machine.example:8443', 'X-CSRF-Token': dashboard_csrf('test-token', 'owner@example.com')}
        self.assertEqual(self.post(headers), 200)
        self.assertEqual(len(self.marks), 2, 'as it starts and as it ends')
        self.assertEqual(self.post(headers, 'notify_active'), 200)
        self.assertEqual(len(self.marks), 2, 'a page presence ping is not a decision')
        for own in ('client_error', 'load_speed'):  # the page's own reports: the status says nothing of them
            self.post(headers, own)
            self.assertEqual(len(self.marks), 2, own)
        with patch.object(self.app, 'action', return_value={}):
            for look in handler.LOOKS_UP:  # a search, a person, a skill: the list is no other after it
                self.assertEqual(self.post(headers, look), 200, look)
            self.assertEqual(len(self.marks), 2)
        self.assertLessEqual({*handler.LOOKS_UP, *handler.TODOS_ONLY}, actions.DASHBOARD_ACTIONS)
        with patch.object(self.app, 'action', return_value={}):
            self.post(headers, 'card_new')
        self.assertEqual(self.about[-2:], ['', ''], 'its to-do is found by itself')
        with patch.object(self.app, 'action', return_value={}):
            self.post(headers, args={'suggestion_id': ''})
        self.assertEqual(self.about[-2:], [None, None], 'an empty to-do names none: the whole list')
        self.marks[2:] = []
        self.post({'Authorization': 'Bearer test-token'})
        self.assertEqual(len(self.marks), 2)


if __name__ == '__main__':
    unittest.main()
