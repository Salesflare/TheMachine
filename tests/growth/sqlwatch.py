"""What every SQL statement costs, counted by SQLite itself: steps of its virtual machine, rows of full scans, sorts and
pages asked for. None of these depend on how busy the computer is.

    import sqlwatch; sqlwatch.on()          before the app opens a database
    with sqlwatch.counted() as work: ...    work.rows: {(sql, place): [runs, steps, scanned, sorts, pages]}

As `sitecustomize` on PYTHONPATH with SQLWATCH_OUT=<folder> it records whole test runs: one JSON file per process, with
each statement once, where it was sent from, and a few whole INSERTs for each table (made-up test data)."""
import atexit
import collections
import contextlib
import ctypes
import json
import os
import re
import sqlite3
import sys
import threading

STMT, PROFILE = 1, 2
SCANNED, SORTS, STEPS = 1, 2, 4  # sqlite3_stmt_status
HIT, MISS = 7, 8  # sqlite3_db_status
lib = ctypes.CDLL('libsqlite3.so.0')
P = ctypes.c_void_p
CALL = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_uint, P, P, P)
lib.sqlite3_trace_v2.argtypes = [P, ctypes.c_uint, CALL, P]
lib.sqlite3_sql.argtypes, lib.sqlite3_sql.restype = [P], ctypes.c_char_p
lib.sqlite3_expanded_sql.argtypes, lib.sqlite3_expanded_sql.restype = [P], P
lib.sqlite3_free.argtypes = [P]
lib.sqlite3_stmt_status.argtypes = [P, ctypes.c_int, ctypes.c_int]
lib.sqlite3_db_handle.argtypes, lib.sqlite3_db_handle.restype = [P], P
lib.sqlite3_db_status.argtypes = [P, ctypes.c_int, ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int), ctypes.c_int]
ROOT = os.environ.get('SQLWATCH_ROOT') or os.getcwd()
HERE = os.path.dirname(os.path.abspath(__file__))
INSERT = re.compile(r'\s*(?:INSERT|REPLACE)\b.*?\bINTO\s+"?(\w+)', re.I | re.S)

rows = collections.defaultdict(lambda: [0, 0, 0, 0, 0, 0])  # (sql, place) -> runs, steps, scanned, sorts, pages, most steps in one run
samples = collections.defaultdict(list)  # table -> whole INSERTs
places = {}  # statement being run -> where it was sent from
lock = threading.Lock()
recording = bool(os.environ.get('SQLWATCH_OUT'))


def place():
    """file:line function of the first frame outside this file, the sealer and Python itself."""
    frame = sys._getframe(2)
    first = ''
    while frame:
        name = frame.f_code.co_filename
        if name.startswith(ROOT) and not name.startswith(HERE):
            here = f'{name[len(ROOT):].lstrip("/")}:{frame.f_lineno} {frame.f_code.co_name}'
            first = first or here
            if not name.endswith(('machine/message_seal.py', 'machine/store/core.py', 'machine/timing.py')):
                return here
        frame = frame.f_back
    return first or 'elsewhere'


def pages(db):
    now, most, total = ctypes.c_int(), ctypes.c_int(), 0
    for what in (HIT, MISS):
        lib.sqlite3_db_status(db, what, ctypes.byref(now), ctypes.byref(most), 1)
        total += now.value
    return total


@CALL
def traced(event, _, stmt, extra):
    try:
        if event == STMT:
            places[stmt] = place()
            return 0
        text = lib.sqlite3_sql(stmt)
        if text is None:
            return 0
        sql = text.decode('utf-8', 'replace')
        steps = lib.sqlite3_stmt_status(stmt, STEPS, 1)
        scanned, sorts = lib.sqlite3_stmt_status(stmt, SCANNED, 1), lib.sqlite3_stmt_status(stmt, SORTS, 1)
        asked = pages(lib.sqlite3_db_handle(stmt))
        found = INSERT.match(sql) if recording else None
        whole = None
        if found and len(samples[found[1]]) < 3:
            pointer = lib.sqlite3_expanded_sql(stmt)
            if pointer:
                raw = ctypes.string_at(pointer)
                lib.sqlite3_free(pointer)
                whole = raw.decode('utf-8', 'replace') if len(raw) < 20_000 else None
        where = places.pop(stmt, None) or place()  # a search's own inner statements say nothing when they begin
        with lock:
            row = rows[sql, where]
            for n, more in enumerate((1, steps, scanned, sorts, asked)):
                row[n] += more
            row[5] = max(row[5], steps)
            if whole:
                samples[found[1]].append(whole)
    except Exception:  # noqa: BLE001 - never in the way of what is watched
        pass
    return 0


def watch(db):
    lib.sqlite3_trace_v2(P.from_address(id(db) + 16), STMT | PROFILE, traced, None)  # the handle comes first in Python's object
    return db


def on():
    real = sqlite3.connect
    if getattr(real, 'watched', False):
        return

    def connect(*args, **kwargs):
        return watch(real(*args, **kwargs))
    connect.watched = True
    sqlite3.connect = connect


class Work:
    def __init__(self):
        self.rows = {}

    def total(self, n):
        return sum(r[n] for r in self.rows.values())


@contextlib.contextmanager
def counted():
    work = Work()
    with lock:
        rows.clear()
    yield work
    with lock:
        work.rows = {k: list(v) for k, v in rows.items()}


def dump():
    with lock:
        if not rows:
            return
        out = {'rows': [[*k, *v] for k, v in rows.items()], 'samples': dict(samples), 'argv': sys.argv[:3]}
        rows.clear()
    path = os.path.join(os.environ['SQLWATCH_OUT'], f'{os.getpid()}-{threading.get_ident() % 10 ** 6}-{os.urandom(3).hex()}.json')
    try:
        with open(path, 'w') as f:
            json.dump(out, f)
    except OSError:
        pass


if recording:
    on()
    atexit.register(dump)
    leave = os._exit

    def _exit(code):
        dump()
        leave(code)
    os._exit = _exit
