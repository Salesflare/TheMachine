"""A request's timing, shared by the dashboard's request handler (which starts it and logs a slow request) and
Store.connect (which adds the time spent getting and holding a database connection). Moved out of assistant.py as is."""
import contextlib
import queue
import sys
import threading
import time

from machine.config import LOG
from message_seal import Connection

LAYER = 0  # request timing, shared by web and store


# A dashboard or API request that takes longer than this is logged with its path, its total time and the time it spent
# getting a database connection (opening it, waiting on the lock) and holding one: never a query, a body or an answer.
SLOW_REQUEST_SECONDS = 5.0
SLOW_WRITE_SECONDS = 2.0


class StoreConnection(Connection):
    """Time the writer from successful BEGIN IMMEDIATE to release, excluding SQLite's wait for that lock."""

    _writer = None
    _changes = ('INSERT', 'UPDATE', 'DELETE', 'REPLACE')

    def _begin_write(self):
        super().execute('BEGIN IMMEDIATE')
        self._writer = (time.monotonic(), sys._getframe(2).f_code.co_name)

    def _write_released(self):
        if self._writer and not self.in_transaction:
            started, name = self._writer
            self._writer = None
            seconds = time.monotonic() - started
            if seconds > SLOW_WRITE_SECONDS:
                LOG.warning('slow database write holder=%s held=%.3fs', name, seconds)

    def execute(self, sql, parameters=(), /):
        if self._writer:
            try:
                return super().execute(sql, parameters)
            finally:
                self._write_released()
        if not self.in_transaction:
            head = sql.lstrip()[:16].upper()
            if head.startswith(('BEGIN IMMEDIATE', 'BEGIN EXCLUSIVE')):
                result = super().execute(sql, parameters)
                self._writer = (time.monotonic(), sys._getframe(1).f_code.co_name)
                return result
            if head.startswith(self._changes) and self.isolation_level in ('', 'DEFERRED', 'IMMEDIATE'):
                self._begin_write()
        return super().execute(sql, parameters)

    def executemany(self, sql, parameters, /):
        if not self.in_transaction and sql.lstrip()[:7].upper().startswith(self._changes) and self.isolation_level in ('', 'DEFERRED', 'IMMEDIATE'):
            self._begin_write()
        try:
            return super().executemany(sql, parameters)
        finally:
            self._write_released()

    def executescript(self, sql, /):
        if self._writer:
            self.commit()  # executescript would commit implicitly before running its statements
        return super().executescript(sql)

    def commit(self):
        try:
            return super().commit()
        finally:
            self._write_released()

    def rollback(self):
        try:
            return super().rollback()
        finally:
            self._write_released()

    def __exit__(self, *error):
        try:
            return super().__exit__(*error)
        finally:
            self._write_released()


_REQUEST_TIMING = threading.local()  # this thread's request, while one is answered (Store.connect adds to it)


@contextlib.contextmanager
def phase(name):
    """Wall time of a named part of a request, including any database time in that part."""
    timing = getattr(_REQUEST_TIMING, 'value', None)
    if timing is None:
        yield
        return
    start = time.monotonic()
    try:
        yield
    finally:
        parts = timing.setdefault('phases', {})
        parts[name] = parts.get(name, 0) + time.monotonic() - start


def waited(seconds):
    """Time this request waited on purpose (a to-do's run waiting for its Slack reads): not slow, so left out of the log."""
    timing = getattr(_REQUEST_TIMING, 'value', None)
    if timing is not None:
        timing['waited'] = timing.get('waited', 0) + seconds


def close_kept(timing):
    """Close the connections a request kept for its next store.connect (Store._connect): at the end of each request."""
    for kept in (timing or {}).pop('kept', {}).values():
        while kept:
            kept.pop().close()


# Small writes a dashboard read makes on the side (a visit counted, a first view marked). A read never waits for the
# write lock: while a first import takes in page after page, a write queues behind it for seconds, and the page that
# asked would stay blank that long. They go to one thread of their own, in order, and wait there instead.
_ASIDE, _ASIDE_LOCK, _ASIDE_WAITING = queue.SimpleQueue(), threading.Lock(), {}  # {what: how many wait}
_ASIDE_THREAD = None


def answering():
    """Is a dashboard or API request being answered on this thread?"""
    return getattr(_REQUEST_TIMING, 'value', None) is not None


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
