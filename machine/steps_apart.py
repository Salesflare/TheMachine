"""Background steps that calculate over much of the store and only read it, in a process of their own (machine/apart.py says
how and when). The child opens the same database for reading only, runs the same function, and hands back what it found; the
step in the server decides and writes, as before. A child that ends early therefore loses nothing: nothing was written.

A step belongs here when it takes seconds of Python on a large store, is not waited for by the owner, and needs nothing but
the database: no sign-in, no session, no network, no state of the server. Reading less comes first; this is for what is left."""
from __future__ import annotations

import contextlib
import datetime as dt
import logging
import os
import pickle
import sys
import time

import timeutil
from machine import apart, child_oom
from machine.apart import Busy, Killed, Stopped, _dumps, _loads, _set_state, _state  # noqa: F401 (Busy, Killed, Stopped: for callers)

LAYER = 2  # reaches the routines' own code (machine/routines)
LOG = logging.getLogger('personal-assistant')
TIMEOUT = 900


def _patterns(db, today, tz, owner_ids):
    from machine.routines import patterns
    found = patterns.find(db, dt.date.fromisoformat(today), timeutil.zone(tz, 'UTC'), owner_ids)
    return [{**one, 'anchor': one['anchor'].isoformat()} for one in found]  # the pipe takes plain values only


def _quoting(db, found, tied):
    from machine.runs import experience
    return experience.quoting(db, {i: {**f, 'since': f['since'] and dt.datetime.fromisoformat(f['since'])} for i, f in found.items()}, tied)


def _documents_about(db, *given):
    from machine.graph import doc_about
    return doc_about.look(db, *given)


def _documents_meaning(db, *given):
    from machine.graph import doc_meaning
    return doc_meaning.look(db, *given)


def _documents_again(db, *given):
    from machine.graph import doc_meaning
    return doc_meaning.again(db, *given) or ()


def _time_drains(db, *given):
    from machine.routines import drains
    return drains.look(db, *given)


FINDERS = ('look_further', 'consequences', 'takeover', 'unused', 'lookups_again')  # machine/routines/<name>.py look


def _finder(db, name, *given):
    from machine.routines import consequences, look_further, lookups_again, takeover, unused
    return dict(zip(FINDERS, (look_further, consequences, takeover, unused, lookups_again)))[name].look(db, *given)


READS = {'routine patterns': _patterns, 'quoting': _quoting, 'documents about': _documents_about, 'documents by meaning': _documents_meaning, 'documents again': _documents_again,
         'time drains': _time_drains, 'finder': _finder}  # each: (db, *plain values) to plain values, never None


def run(store, step, *args):
    """What READS[step] finds, from a child; None when the caller should look in-process. Raises Busy without a free slot
    (try on the next round) and Stopped when the child was stopped by a signal (skip this one)."""
    where = apart.readable(store)
    if where is None:
        return None
    out = apart.call('machine.steps_apart', lambda: {**where, 'step': step, 'args': list(args), 'state': _state()}, step, 'step', TIMEOUT)
    if out is None:
        return None
    try:
        return _loads(out)
    except (pickle.UnpicklingError, EOFError, ValueError, TypeError) as error:
        LOG.warning('%s in-process reason=%s', step, type(error).__name__)
        return None


def routine_patterns(store, today, tz, owner_ids):
    """patterns.find's answer from a child, as run()."""
    found = run(store, 'routine patterns', today.isoformat(), str(tz), sorted(owner_ids))
    return found and [{**one, 'anchor': dt.date.fromisoformat(one['anchor'])} for one in found]


QUOTING_WAIT = 60  # seconds a deletion waits for a free slot (a Graph build, another step) before it is matched in-process
PATIENT = 3  # rounds in a row without a free slot, after which a round waits for one (as long as a deletion does)
_missed = {}  # {database: rounds in a row the documents had no free slot}


def documents_about(store, *given):
    """doc_about.look's answer from a child; None, nothing this time, when there is no free slot or the child was stopped:
    the documents wait for the next round. After PATIENT such rounds in a row one keeps trying for a minute, so that short
    commands that happen to run each time don't keep them waiting. Where no child can run it is worked out here."""
    key, until = str(store.path), time.monotonic()
    if _missed.get(key, 0) >= PATIENT:
        until += QUOTING_WAIT
    while True:
        try:
            found = run(store, 'documents about', *given)
            break
        except Busy:
            if time.monotonic() < until:
                time.sleep(1)
                continue
            _missed[key] = _missed.get(key, 0) + 1
            LOG.info('documents about wait reason=no_slot rounds=%d', _missed[key])
            return None
        except Stopped:
            return None
    _missed.pop(key, None)
    if found is None:
        from machine.graph import doc_about
        return doc_about.look_here(store, *given)
    return found


def documents_meaning(store, *given):
    """doc_meaning.look's answer from a child; None, nothing this time, without a free slot or when the child was stopped."""
    try:
        found = run(store, 'documents by meaning', *given)
    except (Busy, Stopped):
        return None
    if found is None:
        from machine.graph import doc_meaning
        return doc_meaning.look_here(store, *given)
    return found


def documents_again(store, *given):
    """doc_meaning.again's answer from a child; None, nothing this time, without a free slot or when the child was stopped."""
    try:
        found = run(store, 'documents again', *given)
    except (Busy, Stopped):
        return None
    if found is None:
        from machine.graph import doc_meaning
        return doc_meaning.again_here(store, *given)
    return found


def time_drains(store, *given):
    """drains.look's answer from a child; None, nothing this time, without a free slot or when the child was stopped."""
    try:
        found = run(store, 'time drains', *given)
    except (Busy, Stopped):
        return None
    if found is None:
        from machine.routines import drains
        return drains.look_here(store, *given)
    return found


def quoting(store, found, tied):
    """experience.quoting's answer from a child, or None: the caller matches in-process. A deletion is never skipped, so a
    slot that stays busy and a child that was stopped are None too."""
    plain = {i: {**f, 'since': f['since'] and f['since'].isoformat()} for i, f in found.items()}
    until = time.monotonic() + QUOTING_WAIT
    while True:
        try:
            return run(store, 'quoting', plain, set(tied))
        except Busy:
            if time.monotonic() >= until:
                return None
            time.sleep(1)
        except Stopped:
            return None


def main():
    child_oom.raise_score()
    request = _loads(sys.stdin.buffer.read())
    if hasattr(os, 'nice'):
        os.nice(10)  # nobody waits for it, and it holds no lock the server waits for
    _set_state(request['state'])
    with contextlib.closing(apart.reading(request['path'], request['key'], request['protected'])) as db:
        found = READS[request['step']](db, *request['args'])
    sys.stdout.buffer.write(_dumps(found))
    sys.stdout.buffer.flush()


if __name__ == '__main__':
    main()


def finder(store, name, *given):
    """What a proactive finder (FINDERS) works out by plain code: its look's answer from a child, never None there; None, nothing this
    time, without a free slot or when the child was stopped."""
    try:
        found = run(store, 'finder', name, *given)
    except (Busy, Stopped):
        return None
    if found is None:
        with store.connect() as db:
            return _finder(db, name, *given)
    return found
