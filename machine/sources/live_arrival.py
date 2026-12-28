"""New WhatsApp, Telegram and Signal messages within seconds, not at the next 5-minute read. Their helpers (wacli's
`sync --follow`, telegram_mirror.py, signal_mirror.py) keep the messages in a local SQLite store the moment they
arrive; nothing here talks to the services. Every LOOK_SECONDS the Machine looks at each store's files (two stat
calls); only when they changed does it open the store read-only and ask for its newest message row (max(rowid), one
index lookup), so a mirror's own heartbeat or a profile picture wakes nothing. A new message wakes the account's
collector (collector_wake, the same read the phone app and Check now start), at most once per WAKE_GAP: a burst of
messages is read together, and a wake while it reads is read right after it (collector_pending).

Between full reads, the collector reads from its committed cursor with a small overlap (window). Full reads still
pick up edits, deletes and messages that reached the helper with an older time. To-dos are decided in batches as
always (review_wait): more messages never mean more model runs."""
import contextlib
import datetime as dt
from pathlib import Path
import sqlite3
import time

from machine.sources import read_gaps

LOOK_SECONDS = 3
WAKE_GAP = 10  # seconds between two wakes of one source
QUICK_MARGIN = 600  # a woken read reads back this far before the last read began
FULL_SLACK = 30  # seconds: a round's own read, a little early, is the full one
MIRROR_QUIET = dt.timedelta(minutes=30)  # a mirror notes every minute that it is there


def stores():
    """service -> (the store's database file, the query for its newest message row)."""
    from machine.chat_stores import signal_store  # noqa: PLC0415 - the mirrors' modules, only when a store is looked at
    from machine.chat_stores import telegram_store  # noqa: PLC0415
    return {'whatsapp': ('wacli.db', NEWEST['messages']), 'telegram': (telegram_store.DB_NAME, NEWEST['messages']),
            'signal': (signal_store.DB_NAME, NEWEST['signal_messages'])}


# each store's newest message row, as fixed queries
NEWEST = {'messages': 'SELECT coalesce(max(rowid), 0) FROM messages',
          'signal_messages': 'SELECT coalesce(max(rowid), 0) FROM signal_messages'}


def files_seen(path):
    """What a change to the store shows on disk: the database and its write-ahead log, each (mtime, size); None for one
    that isn't there."""
    seen = []
    for name in (path, path.with_name(path.name + '-wal')):
        try:
            stat = name.stat()
            seen.append((stat.st_mtime_ns, stat.st_size))
        except OSError:
            seen.append(None)
    return tuple(seen)


def newest(path, query):
    """The store's newest message row (0 when it has none), read-only; None when it can't be read."""
    try:
        with contextlib.closing(sqlite3.connect(f'file:{path}?mode=ro', uri=True, timeout=2)) as db:
            return db.execute(query).fetchone()[0]
    except sqlite3.Error:
        return None


class Watch:
    """The stores' last look, per account id: wake(account id) when a new message came in since."""

    def __init__(self, clock=time.monotonic):
        self.clock, self.seen, self.due, self.woke = clock, {}, set(), {}

    def look(self, accounts, wake):
        known = stores()
        for account in accounts:
            spec = known.get(account.get('service'))
            if not spec or not account.get('store') or account.get('shared') or account.get('signals') is False:
                continue
            key = account['id']
            path = Path(account['store']).expanduser() / spec[0]
            files, before = files_seen(path), self.seen.get(key)
            if before is None or before[0] != files:
                top = newest(path, spec[1]) if files[0] else None
                self.seen[key] = (files, top)
                # the first look only notes where the store stands (the collector reads at its start anyway); a store
                # that can't be read wakes on any change to its files, never more than once per WAKE_GAP
                if before is not None and files[0] and (top is None or top != before[1]):
                    self.due.add(key)
            if key in self.due and self.clock() - self.woke.get(key, float('-inf')) >= WAKE_GAP:
                self.due.discard(key)
                self.woke[key] = self.clock()
                wake(key)
        for key in set(self.seen) - {a.get('id') for a in accounts}:  # disconnected: nothing kept for it
            self.seen.pop(key, None)
            self.due.discard(key)
            self.woke.pop(key, None)


def window(store, config, account, stamp, *, full_seconds=None, overlap_seconds=QUICK_MARGIN):
    """Start of the retained window when a full read is due, else the last committed read minus the overlap."""
    full_after = stamp - dt.timedelta(days=config.get('bootstrap_days', 7))
    state = store.checkpoint(account['id']) or {}
    interval = full_seconds if full_seconds is not None else account.get('poll_seconds', config.get('poll_seconds', 300)) - FULL_SLACK
    try:
        full_at, last = dt.datetime.fromisoformat(state['full_at']), dt.datetime.fromisoformat(state['before'])
        since = (stamp - full_at).total_seconds()
        if not 0 <= since < interval or not full_at <= last <= stamp:
            return full_after, True
        return max(full_after, last - dt.timedelta(seconds=overlap_seconds)), False
    except (KeyError, TypeError, ValueError):
        return full_after, True


def note_gap(store, config, account, source, state, stamp):
    """For a mirror's read as it begins (Telegram, Signal): the time since the last good read, when that is longer ago
    than its window, and later the backlog of that time as the service hands it over: the messages the store took since
    the last read (state['row'], its newest row then) that are older than the window."""
    read_gaps.outage(store, config, account['id'], stamp)
    if not hasattr(source, 'arrived'):
        return
    before, (state['row'], oldest) = state.get('row'), source.arrived(state.get('row'))
    start = stamp - dt.timedelta(days=config.get('bootstrap_days', 7))
    if before is not None and oldest and dt.datetime.fromisoformat(oldest) < start:
        with store.connect() as db:
            read_gaps.arrived(db, account['id'], dt.datetime.fromisoformat(oldest), start, stamp)


def mirror_heard(state, last_ok, stamp):
    """Notes in a WhatsApp, Telegram or Signal read's checkpoint when the mirror last reached its service, and since when this
    Machine sees it quiet: its store still reads fine, so nothing else tells."""
    state['mirror_last_ok'] = last_ok
    if last_ok and stamp - dt.datetime.fromisoformat(last_ok) > MIRROR_QUIET:
        state.setdefault('mirror_quiet', stamp.isoformat())
    else:
        state.pop('mirror_quiet', None)


def mirror_offline(account, state, stamp):
    """silent_failure's answer for a mirror that stopped without saying why, else None. Seen quiet for a while, not only
    just now: after a computer wakes, the mirror gets the time to be back first."""
    seen = state.get('mirror_quiet')
    if not seen or stamp - dt.datetime.fromisoformat(seen) < MIRROR_QUIET:
        return None
    return {'error': f"{account['service']}_offline", 'silent_since': state['mirror_last_ok']}


def keep_read(state, full, after, before, found, **full_only):
    """The checkpoint after a read: a full one keeps its window and counts (full_at); a woken one only moves `before`
    and the newest message, so what the card shows of the seven days stays the full read's."""
    latest = max(filter(None, (found, None if full else state.get('source_latest_message'))), default=None)
    if full:
        state.update(mode='incremental', after=after, before=before, full_at=before, source_latest_message=latest, **full_only)
    else:
        state.update(before=before, source_latest_message=latest)
    return state
