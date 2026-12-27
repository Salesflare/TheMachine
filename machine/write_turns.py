"""Background writes on a slow disk: nobody waits long for them.

SQLite has one writer at a time, and what waits longer than 20 seconds fails ("database is locked"). On a disk that is
busy with something else (a backup, a big copy) a write that takes a tenth of a second can take minutes: it reads pages
under the lock, and its commit waits until the disk has them.

turns: a write transaction that may only wait for the disk so long. Past that it is taken back whole, others get their
turn, and it is done again from its start. What it read is in memory by then, so each turn gets further. It stays one
transaction: a reader sees all of it or none, also when the app stops halfway.

unsynced: a commit that does not wait for the disk (synchronous=NORMAL), for what can be made or read again, never for what a
person made. It is this connection's own setting, nothing of it is in the file. The file stays whole and in order without it; a power cut can only take the last such transactions back, all of each."""
import contextlib
import sqlite3
import sys
import time

LAYER = 0

LIMITS = (1.0, 2.0, *(4.0,) * 36)  # seconds a turn may wait, one after another: some two and a half minutes, and nobody else waits longer than one
BREATH = 0.25  # of a turn's limit, after it: a waiting writer looks again every 0.1 second at most (SQLite), and there may be several
CHECK = 200  # SQLite steps between two looks: some tens of rows

KEPT_ON = ('_org_aliases', '_bounced_people')  # answers a connection keeps while its total_changes is the same (crm.py, bounces.py): an undone write doesn't take that back

SYNCHRONOUS = ('PRAGMA synchronous=OFF', 'PRAGMA synchronous=NORMAL', 'PRAGMA synchronous=FULL', 'PRAGMA synchronous=EXTRA')  # by the number SQLite gives


class TooSlow(Exception):
    """Every turn waited too long: nothing was written."""


def waited():
    """A clock that stands still while this thread computes: heavy work is not a slow disk, and doing it again saves nothing."""
    return time.monotonic() - time.thread_time()


@contextlib.contextmanager
def _at_most(db, seconds):
    """TooSlow for the statement that is running once this block has waited longer than seconds."""
    until, over = waited() + seconds, []

    def look():
        if waited() > until:
            over.append(True)
            return True
    db.set_progress_handler(look, CHECK)
    try:
        yield
    except sqlite3.OperationalError:
        if over:
            raise TooSlow from None
        raise
    finally:
        db.set_progress_handler(None, 0)
    if over:  # stopped, and something took that for another error
        raise TooSlow


def _named(db, code):
    """The "slow database write" line names our caller, not this file (timing.StoreConnection)."""
    if hasattr(db, 'write_caller'):
        db.write_caller = code


def turns(connect, act, last=True, limits=LIMITS):
    """act(db), each turn in a write transaction of its own from connect() (begun's, or Store.connect's kind). act is done
    again from its start in every turn: it changes nothing but the database. last: after the limits, one turn without
    any; else TooSlow."""
    caller = sys._getframe(1).f_code
    for limit in (*limits, *((None,) if last else ())):
        with contextlib.suppress(TooSlow), connect() as db:
            _named(db, caller)
            with _at_most(db, limit) if limit is not None else contextlib.nullcontext():
                return act(db)
        time.sleep(BREATH * limit)
    raise TooSlow


def begun(db):
    """connect, for turns: a write transaction on db that stays open after act, for the caller to finish and commit."""
    caller = sys._getframe(1).f_code

    @contextlib.contextmanager
    def connect():
        _named(db, caller)
        db.execute('BEGIN IMMEDIATE')
        try:
            yield db
        except BaseException:
            if db.in_transaction:  # SQLite takes a stopped write's transaction back itself
                db.execute('ROLLBACK')
            for kept in KEPT_ON:
                getattr(db, '__dict__', {}).pop(kept, None)
            raise
    return connect


@contextlib.contextmanager
def unsynced(db):
    """Commits in this block do not wait for the disk. Outside a transaction only: SQLite doesn't change it in one."""
    before = db.execute('PRAGMA synchronous').fetchone()[0]
    db.execute(SYNCHRONOUS[1])
    try:
        yield
    finally:
        db.execute(SYNCHRONOUS[before])


@contextlib.contextmanager
def unsynced_from(connect):
    """connect()'s connection, its transaction committed unsynced: for what is read again from its source, never for what a person made."""
    caller = sys._getframe(2).f_code  # past contextlib.__enter__
    with connect() as db, unsynced(db):
        _named(db, caller)
        try:
            yield db
            db.commit()
        except BaseException:
            db.rollback()
            raise
