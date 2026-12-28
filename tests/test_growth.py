"""Nothing may get slower because there is more of it: a page, a poll, a model tool and a background step do about the same
work however many messages, people and to-dos are stored.

Two made-up stores, one five times the other, and SQLite's own count of its work (never the clock) for each operation of
tests/growth/operations.py. One that does more on the larger store, about a step for each message added (GROWS), fails here,
unless KNOWN names it. KNOWN only gets shorter: an operation on it that no longer grows fails too, until its line goes. What to do when a new one
fails: follow an index and stop after what is shown, or keep the answer up to date for what changed. The statements behind
it: python3 tests/growth/sweep.py on a larger store, then causes.py (tests/growth/README.md). The stores have no
statistics (ANALYZE), as no Machine has them."""
import collections
import contextlib
import functools
import itertools
import json
import os
from pathlib import Path
import sqlite3
import sys
import tempfile
import threading
import time
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'tests' / 'growth')]
import data
import holds
import operations

GROWS, FLAT = 3_500, 1_500  # more steps on the larger store: from the first on is growth, under the second is none
EVERY = 20  # steps between two counts
SIZES = {'guard-small': (900, 200, 120, 90, 24), 'guard-large': (4_500, 200, 120, 450, 120)}  # as data.SIZES
# What grows today, to be fixed one by one. Never add to it to get a change through: fix the change.
KNOWN = {
    'Do it: possibly related',
    'Do it: start: records',
    'Do it: what a run starts with',
    'action: message filter, chats',
    'action: message filter, person',
    'action: message info',
    'page: calendar, month',
    'page: calendar, week',
    'page: done to-dos',
    'page: done to-dos, search',
    'page: graph',
    'page: graph search',
    'page: inbox',
    'page: inbox, search',
    'page: inbox, waiting',
    'page: invitees',
    'page: message view, chat',
    'page: message view, mail',
    'page: messages, common word',
    'page: organizations list',
    'page: people list',
    'page: people list, filtered',
    'page: people list, page 20',
    'page: places',
    'page: projects list',
    'page: record, org',
    'page: record, person',
    'page: to-do list, made again',
    'page: timeline page 10, org',
    'page: timeline page 10, person',
    'page: timeline, org',
    'page: timeline, person',
    'page: to-do sources',
    'review: questions that slipped',
    'review: what a review starts with',
    'tool: events, kinds',
    'tool: events, words',
    'tool: graph, person',
    'tool: graph, project',
    'tool: graph, search',
    'tool: graph, top',
    'tool: status',
    'worker: bounce_step',
    'worker: digest_step',
    'worker: graph build',
    'worker: review_step',
    'worker: style_step',
}
# Not the same number twice: the to-do list is made on another thread while these run (it is counted by itself, as 'page: to-do
# list, made again'), or there is only sometimes something to do
UNSTEADY = {'page: session', 'page: start page', 'page: status (to-do list)', 'worker: ahead_rank_step', 'worker: preparation_step', 'worker: profile_step'}

# These end early on the made-up stores, on both alike. Anything else that fails was not counted, so the test fails too
ENDS_EARLY = {
    'page: photo': 'HTTP 404',  # nobody by that name
    'page: progress': 'HTTP 404',  # nothing runs for the to-do
    'worker: review_step': 'FileNotFoundError',  # starts OpenClaw after its reading, and there is none
}


# One write at a time: while one holds the lock every other waits, and fails after 20 seconds. Counted the same way, by the function that
# holds it (tests/growth/holds.py). These write a row for each thing they find when they run first, or once ever; the list only gets shorter
HELD_KNOWN = {f'{name}, the first time' for name in (
    'core._build_in',  # the whole Graph
    'drains.step',  # what the owner did more than once in the last months
    'facts.contacts_once', 'facts.name_links_once',  # once ever: the facts already saved
    'signature_details.queue',  # everyone in the Graph, to be read one by one later
)}


class Steps:
    """Steps of SQLite's virtual machine on every connection opened while it is on."""

    def __init__(self):
        self.by_thread = collections.Counter()

    def step(self):
        self.by_thread[threading.get_ident()] += EVERY

    def total(self):
        return sum(self.by_thread.values())

    @functools.cache
    def counted(self, factory):
        """This kind of connection, still counted when the app watches it too: SQLite has one progress handler a connection, so a
        write's time limit (machine/write_turns.py) would take the count's place, and its end would stop it."""
        step = self.step

        class Counted(factory):
            def set_progress_handler(self, handler, every):
                turns = itertools.count(1)

                def both():
                    step()
                    return handler() if handler and not next(turns) % max(1, every // EVERY) else None
                super().set_progress_handler(both, EVERY)
        return Counted

    @contextlib.contextmanager
    def on(self):
        real = sqlite3.connect

        def connect(*args, **kwargs):
            db = real(*args, **{**kwargs, 'factory': self.counted(kwargs.get('factory') or sqlite3.Connection)})
            # Opening reads the schema and what the planner knows of each index: up to 24 samples of it where SQLite is built
            # with STAT4 (Arch, Fedora; not Ubuntu). That goes by how many indexes there are, never by what is stored.
            with contextlib.suppress(sqlite3.Error):
                db.execute('SELECT 1 FROM sqlite_master LIMIT 1').fetchone()
            db.set_progress_handler(None, 0)
            return db
        # None kept for the next one: a kept one reads the schema again after a table was made, 8,000 steps here, in whichever step comes next
        with mock.patch.object(sqlite3, 'connect', connect), mock.patch('machine.store.core.StoreCore.READY', 0):
            yield self


def read_ahead(app, most=60):
    """Waits for what an opened to-do has read ahead on a thread of its own (prep_context.ready_soon): it counts whole with
    the call that asked for it. Else it is cut off wherever that call ends, another number each time, and the rest falls on
    the next operation."""
    end = time.monotonic() + most
    while app._ready()['asked']:
        if time.monotonic() > end:
            raise TimeoutError('read ahead')
        time.sleep(0.005)


def one_piece(app):
    """Merges each word index into one piece. SQLite adds a piece with each write and merges them now and then, and a word is looked up in
    each: about 800 steps a piece in 'message search, ask about a day', with a few or a dozen of them depending on when the last merge was,
    never on what is stored."""
    with app.store.connect() as db:
        for (name,) in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND sql LIKE 'CREATE VIRTUAL TABLE%USING fts5(%'").fetchall():
            db.execute(f'INSERT INTO "{name}"("{name}") VALUES(\'optimize\')')


def sweep(folder, size):
    """({operation: steps}, {operation: how it failed}, {who writes: the most steps of one write, while everyone else's waits}). The steps are the dearer of nothing changed and one new mail, each the least of two (what another thread did
    meanwhile is left out); a background step's first round too, which is where a look at everything hides."""
    steps, found, failed, held, state = Steps(), {}, {}, collections.defaultdict(int), 'first'

    def told(hold):
        if hold.holder != holds.TEST:
            name = hold.holder + (', the first time' if state == 'first' else '')
            held[name] = max(held[name], hold.steps)
    with steps.on(), holds.watched(told, EVERY):
        app = operations.app_profile.app_of(folder)
        found['start'] = steps.total()
        at = operations.ids_of(app)
        with operations.app_profile.serving(app) as ask:
            for n, (kind, name, call) in enumerate(operations.operations(app, ask, at)):
                runs = collections.defaultdict(list)
                name = f'{kind}: {name}'
                one_piece(app)  # the same start for both stores; not counted
                for state in ('first', 'again', 'mail', 'again', 'mail'):
                    if state == 'mail':
                        operations.app_profile.mails(app, 1, 500 + n)
                    before = steps.total()
                    try:
                        said = call()
                        if kind == 'page' and isinstance(said, tuple) and said[0] >= 400:
                            failed[name] = f'HTTP {said[0]}'
                        read_ahead(app)
                    except Exception as error:  # noqa: BLE001 - told in the test's own message
                        failed[name] = type(error).__name__
                    runs[state].append(steps.total() - before)
                found[name] = max(min(done) for state, done in runs.items() if state != 'first' or kind == 'worker')
    return found, failed, held


if __name__ == '__main__' and len(sys.argv) == 3 and sys.argv[1] in SIZES:  # a store of its own process: HOME, clock and caches
    data.SIZES.update(SIZES)
    data.SHARES.update({size: data.SHARES['large'] for size in SIZES})
    # A Machine's words are in more messages than these stores hold: the ranking's own limits, as much smaller
    from machine.search import word_ranking
    word_ranking.SMALL, word_ranking.CHOOSE, word_ranking.ALL, word_ranking.KEEP, word_ranking.ENOUGH, word_ranking.FEW, word_ranking.LISTED = 40, 150, 300, 100, 45, 80, 80
    where = Path(sys.argv[2])
    data.make(where, sys.argv[1])
    (where / 'steps.json').write_text(json.dumps(sweep(where, sys.argv[1])))
    os._exit(0)


@unittest.skipUnless(sys.platform == 'linux', 'counted once, on Linux: the statements are the same everywhere')
class GrowthTest(unittest.TestCase):
    def measured(self):
        """The work of each operation on the small and on the large store."""
        import subprocess
        with tempfile.TemporaryDirectory() as tmp:
            runs = {size: subprocess.Popen([sys.executable, __file__, size, str(Path(tmp, size))], cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
                    for size in SIZES}
            work, held = {}, {}
            for size, run in runs.items():
                (Path(tmp, size)).mkdir(exist_ok=True)
                said = run.communicate(timeout=600)[0]
                self.assertEqual(run.returncode, 0, said[-3000:])
                work[size], failed, held[size] = json.loads(Path(tmp, size, 'steps.json').read_text())
                self.assertEqual({k: v for k, v in failed.items() if ENDS_EARLY.get(k) != v}, {}, f'these failed, so their work was not counted ({size})')
        self.held = held['guard-small'], held['guard-large']
        return work['guard-small'], work['guard-large']

    def test_work_does_not_grow_with_what_is_stored(self):
        small, large = self.measured()
        self.assertGreater(len(large), 100, 'the operations ran')
        more = {name: steps - small.get(name, 0) for name, steps in large.items() if name not in UNSTEADY}
        grown = {name for name, steps in more.items() if steps > GROWS} - KNOWN
        say = lambda names: ''.join(f'\n  {name}: {small.get(name, 0):,} -> {large.get(name, 0):,} steps' for name in sorted(names))
        if grown:  # once more: work that grows does so each time, a search cut short on a busy computer only that once
            print('measured again:' + say(grown), file=sys.stderr)
            small, large = self.measured()
            grown = {name for name in grown if large.get(name, 0) - small.get(name, 0) > GROWS}
        self.assertFalse(grown, 'these do more work because more is stored (see this file\'s first lines):' + say(grown))
        small, large = self.held
        longer = {name for name, steps in large.items() if steps - small.get(name, 0) > GROWS} - HELD_KNOWN
        self.assertFalse(longer, 'these hold the write lock longer because more is stored: read and work out first, then write what was found:' + say(longer))
        better = {name for name in KNOWN if more.get(name, 0) < FLAT}
        self.assertFalse(better, 'these no longer grow, or are gone: take them off KNOWN:' + say(better))


if __name__ == '__main__':
    unittest.main()
