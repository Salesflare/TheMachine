"""Admin's first reading of the held mail on the owner's own plan or Included AI (machine/admin/pace.py): round after round in a thread of its own, two
calls side by side (Included AI: one). A mixin of App (APP_MIXINS), beside machine/app/admin.py, which starts it (admin_step) and has the calls themselves.

- The last two months first, then the rest: older mail isn't even looked at before those are read.
- It gives way to what a person asked for and to a review of new mail: no new call starts while one runs, for GIVE_WAY at most.
- What it reserves of the budget it reserves in a write transaction (papers.reserve), so two calls never take the same tokens.
- It keeps nothing of its own: after a restart admin_step starts it again and it goes on from the queue."""
import datetime as dt
import sqlite3
import threading
import time

from machine import hosted_load
from machine.admin import pace, papers, rows, sieve
from machine.config import LOG
from models import included
from timeutil import local_day_text, now

LANES = 2
BATCH = 500        # messages looked at in one go: the pages stay quick meanwhile
BETWEEN = .4       # seconds between two of those
WAIT = 5           # seconds at most until it looks again how things are
GIVE_WAY = 120
RESUME = 60        # seconds between two pieces of sorting
NOTE = 15          # seconds between two updates of what the page says
WHOSE = 300        # seconds between two looks at whose the papers are, while it reads
HOUR = 3600
BUSY = ("SELECT EXISTS(SELECT 1 FROM review_runs WHERE status IN ('starting','running','recovering') AND julianday(updated_at)>julianday('now','-10 minutes')) "
        "OR EXISTS(SELECT 1 FROM action_jobs WHERE status='running')")


def told(waits):
    """Whether the page says that it waits for room in the plan: not for a night's rest."""
    return bool(waits) and waits['window'] != 'night'


class AdminReadingApp:
    ACTIONS = {}

    def admin_fast(self):
        return self.admin_lanes() == 1 or pace.own_plan(self.config, getattr(self, 'model_usage', None))

    def admin_lanes(self):
        """Calls side by side: one on Included AI, which every Machine shares."""
        return 1 if included(self.config) else LANES

    def admin_waits(self):
        """Why no call may go now: a limit, the plan's short window, its week above pace.WEEK_USED, Included AI's month above
        pace.MONTH_USED, or the servers' night. None: it may."""
        if hosted_load.night(self.config, now()):
            return {'window': 'night', 'until': None, 'limited': False}
        return (self.background_pause(signals=True, job='admin-read') or pace.week_full(self.config, getattr(self, 'model_usage', None))
                or pace.month_full(self.config, getattr(self, 'included_budget_seen', (None, None))[1]))

    def admin_gives_way(self, since):
        """The moment a person's work or a review began to run beside this, or None when none does or it waited long enough."""
        with self.store.connect() as db:
            busy = db.execute(BUSY).fetchone()[0]
        return (since or time.monotonic()) if busy else None

    def admin_rounds(self):
        try:
            return self._admin_rounds()
        except (sqlite3.Error, ValueError, KeyError, TypeError) as error:  # admin_step starts it again, from the same place
            LOG.warning('admin reading error=%s', type(error).__name__)

    def _admin_rounds(self):
        turn, flying, done, asking = threading.Condition(), {}, [], []
        started, hour, noted, busy = time.monotonic(), time.monotonic(), 0, None
        stopped, seen = getattr(self, 'stop', None) or threading.Event(), {'calls': 0, 'mails': 0, 'all': 0, 'tokens': self._admin_tokens()}

        def lane(kind, ids, work):
            kept = None
            try:
                kept = work()
            except Exception as error:  # noqa: BLE001 - what it took stays counted and waits for its next try
                LOG.warning('admin %s error=%s', kind, type(error).__name__)
            with turn:
                flying.pop(threading.current_thread(), None)
                if kind == 'question':
                    asking.clear()
                done.append((kept is not None, len(ids) if kind == 'read' else 0))
                turn.notify()

        def go(kind, mails, work):
            thread = threading.Thread(target=lane, args=(kind, [m['id'] for m in mails], work), name='admin-' + kind, daemon=True)
            with turn:
                flying[thread] = [m['id'] for m in mails] if kind == 'read' else []
                if kind == 'question':
                    asking.append(1)
            thread.start()

        over = False
        while not stopped.is_set() and self.admin_on():
            stamp, more, picked = now(), False, False
            waits = self.admin_waits()
            if not over and not waits:
                more = self.admin_look(stamp, BATCH, held=self._admin_near_read(flying, asking))
            self.admin_settle(local_day_text(stamp))
            busy = self.admin_gives_way(busy)
            gives_way = busy is not None and time.monotonic() - busy <= GIVE_WAY
            if not over and not waits and not gives_way:
                found = self._admin_pick(stamp, flying, asking, go, stopped)
                picked, over = found is True, found is None
            with turn:
                failed, calls, mails = any(not ok for ok, _ in done), len(done), sum(n for _, n in done)
                done.clear()
            for name, n in (('calls', calls), ('mails', mails), ('all', calls)):
                seen[name] += n
            over = over or failed
            if time.monotonic() - noted > NOTE or calls:
                noted, ran = time.monotonic(), (time.monotonic() - started) / HOUR
                with self.store.connect() as db:
                    left = pace.look(db, self.admin_since(stamp))  # before the write lock
                    db.execute('BEGIN IMMEDIATE')
                    pace.note(db, stamp, left, True, seen['all'] / ran if ran > .05 and seen['all'] > 5 else None, told(waits))
            if time.monotonic() - hour > HOUR:
                hour, over = self._admin_hour(seen), True  # admin_step has its own work, and starts this again
            if not flying and (over or waits or not more and not picked and not gives_way):
                break
            if more:
                stopped.wait(BETWEEN)
            else:
                with turn:
                    if not done:
                        turn.wait(WAIT)
        self.admin_settle(local_day_text(now()))
        waits = told(self.admin_waits())
        with self.store.connect() as db:
            left = pace.look(db, self.admin_since(now()))  # before the write lock
            db.execute('BEGIN IMMEDIATE')
            sieve.stop(db, now())
            pace.note(db, now(), papers._held_left(db) and left, True, None, waits)
        while self.admin_same_ask() or self.admin_names_ask():
            pass
        self._admin_hour(seen)

    def _admin_near_read(self, flying, asking):
        """Whether what is older than two months is looked at too: once the last two months are read as far as they can be."""
        with self.store.connect() as db:
            if papers.state(db, 'near') != 'done' or papers.state(db, 'held'):
                return True  # look() itself takes those two months first
            if flying or asking or sieve.unsure(db, 1) or any(papers.pending(db, now(), papers.areas(self.config.get('accounts') or []), 1)):
                return False
            papers.state(db, 'held', '1')
            return True

    def _admin_pick(self, stamp, flying, asking, go, stopped):
        """Starts what can go now, up to LANES calls: whether one did; None when the budget or a rest holds it."""
        picked = False
        while len(flying) < self.admin_lanes() and not stopped.is_set():
            with self.store.connect() as db:
                if not papers.room(db, stamp, papers.ANSWER, fast=True):
                    return None
                lines = [] if asking else sieve.unsure(db)
                taken = [i for ids in list(flying.values()) for i in ids]
                mails, copies = ([], []) if len(lines) >= sieve.ASK_LINES // 2 else papers.pending(db, stamp, papers.areas(self.config.get('accounts') or []), papers.MAILS, taken)
            if lines and not mails and not copies:
                go('question', lines, lambda lines=lines: self.admin_ask_lines(lines, fast=True))
            elif mails or copies:
                go('read', mails, lambda mails=mails, copies=copies: self.admin_read_mails(mails, copies, fast=True))
                if not mails:
                    return True  # copies alone take no call: their rows are written in a moment
            else:
                break
            picked = True
        return picked

    def _admin_tokens(self):
        with self.store.connect() as db:
            return int((papers.state(db, 'all') or '0 0').split()[1])

    def _admin_hour(self, seen):
        """One line an hour, and at the end: counts only."""
        if seen['calls']:
            with self.store.connect() as db:
                left = db.execute('SELECT count(*) FROM admin_queue WHERE done_at IS NULL AND tries<?', (papers.TRIES,)).fetchone()[0]
            used = self._admin_tokens()
            LOG.info('admin hour calls=%d read=%d left=%d tokens=%d all=%d', seen['calls'], seen['mails'], left, used - seen['tokens'], used)
            seen.update(calls=0, mails=0, tokens=used)
        return time.monotonic()

    def admin_since(self, stamp):
        return (dt.date.fromisoformat(stamp[:10]) - dt.timedelta(days=papers.LOOK_DAYS)).isoformat()

    def admin_settle(self, today, seconds=5):
        """The rows a new paper or a change touched, worked out for `seconds` at most. One at a time: only this thread or admin_step does it."""
        if self.__dict__.get('admin_whose_at') is None or time.monotonic() - self.admin_whose_at > WHOSE:
            self.admin_whose()
        began, done = time.monotonic(), 0
        while (n := rows.settle(self.store, self.config.get('accounts') or [], today)) or self.admin_same():
            done += n
            if time.monotonic() - began > seconds:
                break
        with self.store.connect() as db:
            self.admin_sorts = time.monotonic() if rows.left(db) else None
        if self.admin_sorts or done > rows.TOUCHED:
            LOG.info('admin sorted refs=%d ms=%d left=%s', done, 1000 * (time.monotonic() - began), bool(self.admin_sorts))

    def admin_sort_on(self):
        """Between two steps: what is still to be worked out, a short piece every RESUME seconds, giving way as the reading does. Never a call, so False."""
        thread, since = getattr(self, '_admin_thread', None), self.__dict__.get('admin_sorts')
        if since is None or time.monotonic() - since < RESUME or thread and thread.is_alive():
            return False
        self.admin_sort_busy = self.admin_gives_way(self.__dict__.get('admin_sort_busy'))
        if self.admin_sort_busy is None or time.monotonic() - self.admin_sort_busy > GIVE_WAY:
            self.admin_settle(local_day_text(now()))
        return False
