"""Request timing for the dashboard and API, and write lock timing for every Store step."""
import contextlib
import queue
import re
import sqlite3
import sys
import threading
import time
import weakref
from pathlib import Path
from time import perf_counter

from machine import busy_threads, peak_work, speed_days
from machine.config import LOG
from machine.message_seal import Connection

LAYER = 0  # request timing, shared by web and store


# A dashboard or API request that takes longer than this is logged with its path, its total time and the time it spent
# getting a database connection (opening it, waiting on the lock) and holding one: never a query, a body or an answer.
SLOW_REQUEST_SECONDS = 5.0
SLOW_WRITE_SECONDS = 2.0
SLOW_WRITE_WINDOW = 600
STRETCH = 0.1  # a stretch of a held lock under this many seconds isn't looked at (StoreConnection._stretch)
STEP_CPU_SECONDS = 600  # how often a worker's loop says where its CPU went (StepCpu)
_SLOW_WRITES, _SLOW_WRITE_LOCK = {}, threading.Lock()  # code location -> (last warning, suppressed count, their longest hold)
_WRITE = re.compile(r'^\s*(?:BEGIN\s+(?:IMMEDIATE|EXCLUSIVE)\b|'
                    r'(?:INSERT(?:\s+OR\s+\w+)?\s+INTO|REPLACE\s+INTO|UPDATE(?:\s+OR\s+\w+)?|DELETE\s+FROM)'
                    r'\s+(?!\s|temp\s*\.))', re.IGNORECASE)

# The tables whose triggers write a full-text index, themselves or through another table (tests/test_search_index_writes.py
# reads them from the triggers). Preparing a write to one opens that index; when another connection changed any table since
# this one read the schema, SQLite drops the schema the write is being prepared with, and the write fails with "no such
# table: events" or "vtable constructor failed", though nothing is wrong with the database.
INDEXED_TABLES = ('doc_passages', 'events', 'facts', 'recall_files', 'recall_passages', 'result_files', 'result_passages', 'run_turns', 'talk_lines')
_INDEXED_WRITE = re.compile(r'\s*(?:INSERT(?:\s+OR\s+\w+)?\s+INTO|REPLACE\s+INTO|UPDATE(?:\s+OR\s+\w+)?|DELETE\s+FROM)'
                            rf'\s+"?(?:{'|'.join(INDEXED_TABLES)})\b', re.IGNORECASE)

INDEX_NOT_OPENED = 'vtable constructor failed'

# It changes nothing, takes the write lock and has SQLite load the schema again if it changed. A write, not a read: a read
# would open the transaction's snapshot first, and SQLite then refuses a lock another connection holds at once ("database
# is locked") instead of waiting for it. A transaction that already read is refused at once with or without this.
SCHEMA_CHECK = 'DELETE FROM sqlite_sequence WHERE 0'


READS_KEPT = 1000


class StoreConnection(Connection):
    """Time writes after SQLite grants the lock, excluding acquisition wait. The first write of a transaction to an indexed
    table (INDEXED_TABLES) has the schema as it is then (SCHEMA_CHECK)."""

    _writer = None
    write_caller = None
    _at = _slowest = None  # while it holds the lock: when its last statement ended; its longest stretch (_stretch)
    reads = None  # a worker's round keeps this connection for its next step: weak references to this step's cursors
    _schema_read = False  # this transaction has the lock and the schema: nobody can change it before it ends
    give_back = None  # Store._give_back, when the service keeps a few open
    queued_run = False  # this transaction queued a run: the preparation worker is woken once it is in (Store.connect)

    def _stretch(self, what):
        """One stretch of a held lock ended: a query, what the code did between two, or the commit. The longest is kept, with
        the place in our code, for the line about a long one."""
        now = perf_counter()
        took, self._at = now - self._at, now
        if took > max(STRETCH, self._slowest[0]):
            frame = sys._getframe(2)
            while frame.f_back and frame.f_code.co_filename in (__file__, contextlib.__file__):
                frame = frame.f_back
            self._slowest = took, what, f'{Path(frame.f_code.co_filename).stem}.{frame.f_code.co_name}:{frame.f_lineno}'

    def _write_released(self):
        if self._schema_read and not self.in_transaction:
            self._schema_read = False
        if self._writer and not self.in_transaction:
            started, cpu, caller = self._writer
            self._writer = None
            ended = time.monotonic()
            if ended - started <= SLOW_WRITE_SECONDS:
                return
            cpu = time.thread_time() - cpu
            with _SLOW_WRITE_LOCK:
                last, skipped, longest = _SLOW_WRITES.get(caller, (-SLOW_WRITE_WINDOW, 0, 0.0))
                if ended - last < SLOW_WRITE_WINDOW:
                    _SLOW_WRITES[caller] = last, skipped + 1, max(longest, ended - started)
                    return
                _SLOW_WRITES[caller] = ended, 0, 0.0
            LOG.warning('slow database write holder=%s thread=%s held=%.3fs cpu=%.3fs suppressed=%d longest=%.3fs slowest=%.1fs %s %s',
                        caller.co_name, threading.current_thread().name, ended - started, cpu, skipped, longest, *self._slowest)

    def _write_started(self, sql):
        if not self._writer and self.in_transaction and _WRITE.match(sql):
            # For implicit writes SQLite exposes no timestamp within the statement. Time from its successful return.
            self._writer = time.monotonic(), time.thread_time(), self.write_caller or sys._getframe(2).f_code
            self._at, self._slowest = perf_counter(), (0.0, 'none', '-')

    def _indexed_write(self, sql):
        """Before a transaction's first write to an indexed table: SCHEMA_CHECK. True when the connection has no
        transaction (isolation_level None): one is made for this write only, and _write ends it."""
        if self._schema_read or not _INDEXED_WRITE.match(sql):
            return False
        alone = not self.in_transaction and self.isolation_level is None
        if alone:
            super().execute('BEGIN IMMEDIATE')
        try:
            super().execute(SCHEMA_CHECK)
            self._schema_read = True
        except sqlite3.OperationalError as error:
            if 'no such table' not in str(error):  # a database from before events had AUTOINCREMENT: written as it is
                if alone and self.in_transaction:
                    super().rollback()
                raise
        return alone

    def _asked(self, ask, sql, parameters):
        """A read fails too when the tables change twice while SQLite opens the index for it, as when a new Machine makes its first ones.
        Nothing was read yet and it needs no lock, so no SCHEMA_CHECK: asked once more, it has the tables as they are now."""
        try:
            return ask(sql, parameters)
        except sqlite3.OperationalError as error:
            if INDEX_NOT_OPENED not in str(error) or _WRITE.match(sql):
                raise
        return ask(sql, parameters)

    def _write(self, write, sql, parameters):
        alone = self._indexed_write(sql)
        try:
            return self._asked(write, sql, parameters)
        finally:  # a write that failed left nothing of itself: ending its transaction lets the lock go, as without one
            if alone and self.in_transaction:
                super().commit()

    def execute(self, sql, parameters=(), /):
        if self._writer:
            self._stretch('between')
        try:
            result = self._write(super().execute, sql, parameters)
            if self.reads is not None:
                if len(self.reads) >= READS_KEPT:  # a long job asks thousands: the ones that are done go
                    self.reads = [r for r in self.reads if r() is not None]
                self.reads.append(weakref.ref(result))
        finally:
            if self._writer:
                self._stretch('query')
            self._write_released()
        self._write_started(sql)
        return result

    def executemany(self, sql, parameters, /):
        if not self.in_transaction and not isinstance(parameters, (list, tuple)):
            parameters = list(parameters)  # worked out before the lock is taken, not under it
        if self._writer:
            self._stretch('between')
        try:
            result = self._write(super().executemany, sql, parameters)
        finally:
            if self._writer:
                self._stretch('query')
            self._write_released()
        self._write_started(sql)
        return result

    def executescript(self, sql, /):
        try:
            return super().executescript(sql)
        finally:
            self._write_released()

    def end_reads(self):
        """Close this step's queries that were not read to their end and are still held somewhere: SQLite keeps the
        database as such a query saw it, past the commit, and the round's next step would read that old state."""
        reads, self.reads = self.reads or (), None
        for read in reads:
            cursor = read()
            if cursor is not None:
                cursor.close()

    def commit(self):
        if self._writer:
            self._stretch('between')
        try:
            return super().commit()
        finally:
            if self._writer:
                self._stretch('commit')
            self._write_released()

    def rollback(self):
        if self._writer:
            self._stretch('between')
        try:
            return super().rollback()
        finally:
            if self._writer:
                self._stretch('commit')
            self._write_released()

    def __exit__(self, *error):
        if self._writer:
            self._stretch('between')
        try:
            return super().__exit__(*error)
        finally:
            if self._writer:
                self._stretch('commit')
            self._write_released()


_REQUEST_TIMING = threading.local()  # this thread's request, while one is answered (Store.connect adds to it)
_BESIDE = threading.local()  # the parts of work a request has done on this other thread (beside)
_ROUND = threading.local()  # this thread's worker round (round_connections)


@contextlib.contextmanager
def phase(name):
    """Wall time of a named part of a request, including any database time in that part."""
    timing = getattr(_REQUEST_TIMING, 'value', None) or getattr(_BESIDE, 'value', None)
    if timing is None:
        yield
        return
    start = time.monotonic()
    try:
        yield
    finally:
        parts = timing.setdefault('phases', {})
        parts[name] = parts.get(name, 0) + time.monotonic() - start


def spent(name, seconds):
    """The same for a part timed by the caller."""
    timing = getattr(_REQUEST_TIMING, 'value', None) or getattr(_BESIDE, 'value', None)
    if timing is not None:
        parts = timing.setdefault('phases', {})
        parts[name] = parts.get(name, 0) + seconds


@contextlib.contextmanager
def beside(into):
    """Work a request has done on another thread: its named parts, its CPU and its whole time go into `into`, which who waits
    for it adds to the request (besides). Its line then says what a wait was, not only how long."""
    start, cpu = time.monotonic(), time.thread_time()
    _BESIDE.value = {'phases': into}
    try:
        yield
    finally:
        _BESIDE.value = None
        into.update(cpu=time.thread_time() - cpu, all=time.monotonic() - start)


def besides(name, parts):
    """The parts of one such work that took time, on the line of the request that waited for it."""
    for part, seconds in list(parts.items()):
        if seconds >= 0.05:
            spent(f'{name}.{part}', seconds)


def made_again(what, seconds):
    """Something kept between requests (stamps.Kept: `what`, a fixed word) that this request had to work out again."""
    timing = getattr(_REQUEST_TIMING, 'value', None)
    if timing is not None and isinstance(what, str):
        made = timing.setdefault('made', {})
        made[what] = made.get(what, 0) + seconds


def counted(**numbers):
    """Counts for the slow-page line (slow_page)."""
    timing = getattr(_REQUEST_TIMING, 'value', None)
    if timing is not None:
        for name, n in numbers.items():
            timing.setdefault('counts', {})[name] = timing.get('counts', {}).get(name, 0) + n


SIZES = ((100, 'under_100'), (1000, '100_1000'), (10_000, '1000_10000'))  # above: over_10000


def loaded(name, n):
    """For the slow-request line: roughly how much was loaded for a request, the most at once. A class, never the number."""
    timing = getattr(_REQUEST_TIMING, 'value', None)
    if timing is not None:
        timing.setdefault('loaded', {})[name] = max(n, timing.get('loaded', {}).get(name, 0))


def sizes(timing):
    """' only_you=100_1000' for what this request loaded; '' without any."""
    return ''.join(f" {name}={next((word for most, word in SIZES if n < most), 'over_10000')}" for name, n in timing.get('loaded', {}).items())


# A person's, organization's or project's page, or the Team view (team_lists: its People and Organizations), over this many seconds is in the log with where the time went: far under
# SLOW_REQUEST_SECONDS, since somebody clicked and waits. Fixed words and numbers only.
SLOW_PAGE_SECONDS = 0.3
PAGE_VIEWS = frozenset(w + tail for w in ('person', 'org', 'project') for tail in ('', '_head')) | {'team', 'team_lists'}


def slow_page(timing, total):
    """The line for a slow page (PAGE_VIEWS), or None. made: what had to be worked out again (made_again)."""
    if total < SLOW_PAGE_SECONDS or timing.get('view') not in PAGE_VIEWS:
        return None
    parts = [f'{k}={v:.2f}s' for k, v in timing.get('phases', {}).items()]
    made = ','.join(f"{k.replace(' ', '_')}:{v:.2f}" for k, v in sorted(timing.get('made', {}).items(), key=lambda x: -x[1]) if v >= 0.005)
    return ' '.join([f"slow page view={timing['view']} total={total:.2f}s cpu={time.thread_time() - timing['cpu']:.2f}s app_cpu={time.process_time() - timing['app_cpu']:.2f}s",
                     f"core_wait={core_wait() - timing['core_wait']:.2f}s db_open={timing.get('db_open', 0):.2f}s db_connections={timing['db_connections']}",
                     *parts, *(f'{k}={n}' for k, n in timing.get('counts', {}).items()), 'made=' + (made or '-')])


def view_is(word):
    """Which page this request is for, a fixed word, for the slow-request line: several pages share one path."""
    timing = getattr(_REQUEST_TIMING, 'value', None)
    if timing is not None:
        timing['view'] = word


_BUILDS = [0]  # Graph builds published since the start
_ANSWERED = {}  # {a Graph page's word: _BUILDS when it was last answered}


def graph_built():
    """A Graph build was published: the next ask of each page works out again what it keeps between requests."""
    _BUILDS[0] += 1


def first_since(view):
    """' first=start' or ' first=build' for the slow-request line: nobody asked this page since the app started, or since
    the last Graph build. '' for any other ask. Called once for each request that is over."""
    before, _ANSWERED[view] = _ANSWERED.get(view), _BUILDS[0]
    return ' first=start' if before is None else ' first=build' if before != _BUILDS[0] else ''


def waited(seconds):
    """Time this request waited on purpose (a to-do's run waiting for its Slack reads): not slow, so left out of the log."""
    timing = getattr(_REQUEST_TIMING, 'value', None)
    if timing is not None:
        timing['waited'] = timing.get('waited', 0) + seconds


@contextlib.contextmanager
def round_connections():
    """One round of a background worker: its store.connects reuse a connection, as a request's do (Store._connect), and
    it is closed at the end. Opening one reads the whole schema (some 9 ms of CPU), and a worker's steps opened several
    every few seconds, all day."""
    before, _ROUND.value = getattr(_ROUND, 'value', None), {}
    try:
        yield
    finally:
        close_kept(_ROUND.value)
        _ROUND.value = before


def let_go():
    """In the middle of a round, before a long wait (and outside any connect): its kept connections close, and the next
    store.connect opens one."""
    close_kept(getattr(_ROUND, 'value', None))


def rounds(stop, seconds):
    """A background worker's rounds: one every `seconds` until `stop` is set, each on its own round_connections."""
    while not stop.wait(seconds):
        with round_connections():
            yield


def close_kept(timing):
    """Close the connections a request kept for its next store.connect (Store._connect), or give them back for the next
    request (Store._give_back): at the end of each request."""
    for kept in (timing or {}).pop('kept', {}).values():
        while kept:
            db = kept.pop()
            db.give_back(db) if db.give_back else db.close()


class StepCpu:
    """The CPU time each step of a worker's loop used, one log line every STEP_CPU_SECONDS: which part keeps a worker busy
    when no single step is slow. `other` is what the loop used outside its steps. Only the worker's own thread counts."""

    def __init__(self, worker):
        self.worker, self.thread, self.parts, self.rounds = worker, None, {}, 0

    def begin(self):
        """At the start of each round: the line when it is due."""
        stamp, cpu, thread = time.monotonic(), time.thread_time(), threading.get_ident()
        if thread != self.thread:
            self.thread, self.parts, self.rounds, self.since, self.cpu = thread, {}, 0, stamp, cpu
        elif stamp - self.since >= STEP_CPU_SECONDS:
            total = cpu - self.cpu
            parts = sorted(((k, v) for k, v in self.parts.items() if v >= 0.05), key=lambda p: -p[1])
            speed_days.note('cpu', total)
            LOG.info('worker cpu worker=%s seconds=%.0f rounds=%d cpu=%.1fs parts=%s', self.worker, stamp - self.since, self.rounds, total,
                     ','.join(f'{k}:{v:.1f}' for k, v in [*parts, ('other', max(0.0, total - sum(self.parts.values())))]))
            self.parts, self.rounds, self.since, self.cpu = {}, 0, stamp, cpu
        self.rounds += 1

    @contextlib.contextmanager
    def step(self, part):
        began = time.thread_time()
        busy_threads.began(part)
        try:
            with peak_work.mark(self.worker):
                yield
        finally:
            busy_threads.ended(part, time.thread_time() - began)
            if threading.get_ident() == self.thread:
                self.parts[part] = self.parts.get(part, 0.0) + time.thread_time() - began


# Small writes a dashboard read makes on the side (a visit counted, a first view marked). A read never waits for the
# write lock: while a first import takes in page after page, a write queues behind it for seconds, and the page that
# asked would stay blank that long. They go to one thread of their own, in order, and wait there instead.
_ASIDE, _ASIDE_LOCK, _ASIDE_WAITING = queue.SimpleQueue(), threading.Lock(), {}  # {what: how many wait}
_ASIDE_THREAD = None


def answering():
    """Is a dashboard or API request being answered on this thread?"""
    return getattr(_REQUEST_TIMING, 'value', None) is not None


def core_wait():
    """Seconds this thread has waited for a processor while it could run (Linux; 0 elsewhere): the computer was busy with
    other work, not this service."""
    try:
        with open('/proc/thread-self/schedstat', encoding='ascii') as f:
            return int(f.read().split()[1]) / 1e9
    except (OSError, ValueError, IndexError):
        return 0.0


def aside(write, what, once=True):
    """Run write() off the request: on the side thread when a request is being answered on this one, right away
    otherwise (a worker, a test). `what` names it for the log; with `once`, one of a kind waits at a time (the status
    poll asks for the same marks every few seconds). An error is logged there, as the caller can no longer hear it."""
    global _ASIDE_THREAD
    if not answering():
        return write()
    with _ASIDE_LOCK:
        if once and what in _ASIDE_WAITING:
            return None
        _ASIDE_WAITING[what] = _ASIDE_WAITING.get(what, 0) + 1
        if _ASIDE_THREAD is None or not _ASIDE_THREAD.is_alive():
            _ASIDE_THREAD = threading.Thread(target=_aside_run, name='aside-writes', daemon=True)
            _ASIDE_THREAD.start()
    _ASIDE.put((write, what))
    return None


def _aside_run():
    while True:
        write, what = _ASIDE.get()
        try:
            with round_connections():
                write()
        except Exception as error:  # noqa: BLE001 - a count or a mark: the next ask makes it again
            LOG.warning('write on the side failed what=%s error=%s', what, type(error).__name__)
        finally:
            with _ASIDE_LOCK:
                _ASIDE_WAITING[what] -= 1
                if not _ASIDE_WAITING[what]:
                    del _ASIDE_WAITING[what]


def aside_settled(timeout=10.0):
    """Wait until the writes handed aside so far are made (tests; nothing in the service waits on them)."""
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if not _ASIDE_WAITING:
            return True
        time.sleep(0.01)
    return False
