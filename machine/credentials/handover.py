"""Moving the sign-ins between OpenClaw and the broker, either way, with nobody signing in again.

Who refreshes is one field in the vault, `owner`: 'openclaw' (the default, and after a move back) or 'broker'. Only
the owner ever refreshes the ChatGPT sign-in (broker.refresh checks it), so there is one refresher at every moment.

take_over (OpenClaw -> broker), with OpenClaw paused:
  mark the move in the vault, pause OpenClaw, read its ChatGPT sign-in (and its API keys) from its own store, put
  them in the vault, resume OpenClaw, prove the service's own copy with one model call on the ChatGPT route (`prove`),
  check OpenClaw still answers on that route too, then `owner` = 'broker'. OpenClaw's store is not changed: it keeps
  the same pair, which stays valid, as the copy a move back starts from.
hand_back (broker -> OpenClaw), with OpenClaw paused:
  mark the move (from here the broker refreshes nothing; a refresh already running finishes first, under the vault
  lock, and its new pair is the one handed back), pause OpenClaw, write the newest pair into OpenClaw's store
  (compare-and-swap against what its copy held), read it back, resume OpenClaw, check it answers on the ChatGPT route,
  then `owner` = 'openclaw' and the broker forgets the sign-in, so it can never refresh it again.

While the broker owns the sign-in, OpenClaw's copy follows each rotation (`sync`, the broker's on_rotated): pause,
write, resume. So a move back always starts from a valid pair, never a used single-use token.

Every step is safe to repeat. Any failure of any kind rolls the move back: the mark is cleared, the previous owner
stays, and OpenClaw is resumed whatever happened (`_paused`: a `finally`, and a file that says OpenClaw was paused, so
even a killed process's pause is undone by whoever comes next). In both directions OpenClaw's store holds a valid pair
the whole time, so no failure leaves anyone signed out. A crash mid-move leaves the mark: `recover` rolls it back. It
runs at both commands, at every start of the service, and at every tick of a running service when the move's
process is gone (`recover_if_abandoned`). A pair OpenClaw refreshed on its own is taken by the service
(broker.adopt), never treated as a sign-out. Each move and its outcome is kept in the vault's events (no secrets).

OpenClaw is never paused while work runs on it (Side.pause checks quiet.busy first): a move then rolls back with
nothing changed and no Gateway stop (HandoverError, `busy`), and a rotation's copy stays behind and is tried again at
the next quiet moment."""
from __future__ import annotations

import contextlib
import os
import time

from machine.credentials import CHATGPT, refresh
from machine.credentials.broker import redact
from machine.credentials.openclaw_side import Busy, tokens_for_openclaw
from machine.credentials.vault import OPENCLAW_LOCK

PAUSED_MARK = 'openclaw.paused'  # in the vault folder while this service has OpenClaw paused (no secret)


class HandoverError(RuntimeError):
    """A move that did not happen; everything is as it was before it. Never holds a token. `busy`: it did not start
    because work ran on OpenClaw (try again at a quiet moment)."""
    busy = False


def owner(broker):
    with broker.vault.locked():
        return broker.vault.read().get('owner', 'openclaw')


def _mark(broker, direction, step, why=''):
    def change(doc):
        doc['handover'] = {'direction': direction, 'step': step,
                           'since': (doc.get('handover') or {}).get('since') or int(time.time())}
        broker._event(doc, kind='handover', direction=direction, step=step, why=why[:80])
    broker._commit(change)


def _finish(broker, direction, new_owner, drop=None):
    def change(doc):
        doc['handover'] = None
        doc['owner'] = new_owner
        doc['moves'] = doc.get('moves', 0) + 1  # only grows: a copy from before a move never counts as current
        if drop:
            for name in [n for n, r in doc['credentials'].items() if drop(n, r)]:
                del doc['credentials'][name]
        broker._event(doc, kind='handover_done', direction=direction, owner=new_owner)
    broker._commit(change)


def _resume(broker, side):
    """OpenClaw running again, and the paused mark gone once it is. Never raises (tried again by whoever is next)."""
    try:
        side.resume()
        with contextlib.suppress(FileNotFoundError):
            os.unlink(broker.vault.base / PAUSED_MARK)
    except Exception:  # noqa: BLE001 - the mark stays, so the next holder of the lock resumes it
        pass


@contextlib.contextmanager
def _paused(broker, side):
    """OpenClaw paused for the block and resumed after it, whatever happens in it."""
    (broker.vault.base / PAUSED_MARK).touch(mode=0o600)
    try:
        side.pause()
    except Busy:  # never stopped: nothing to resume, no Gateway start either
        with contextlib.suppress(FileNotFoundError):
            os.unlink(broker.vault.base / PAUSED_MARK)
        raise
    except BaseException:
        _resume(broker, side)
        raise
    try:
        yield
    finally:
        _resume(broker, side)


def _alone(broker):
    """One pause of OpenClaw at a time: a move and a rotation's copy (sync) never interleave their pause and resume."""
    return broker.vault.locked(name=OPENCLAW_LOCK)


def recover(broker, side, why='recover'):
    """A move a crash left half done is rolled back: the owner before it stays, OpenClaw is resumed.
    Returns the direction rolled back, or None when no move was under way. Call it holding _alone."""
    if (broker.vault.base / PAUSED_MARK).exists():
        _resume(broker, side)
    with broker.vault.locked():
        mark = broker.vault.read().get('handover')
    if not mark:
        return None

    def change(doc):
        mark_now = doc.get('handover') or {}
        if mark_now.get('direction') == 'forward' and doc.get('owner') != 'broker':
            # never finished: OpenClaw stays the owner and its store was never changed; the broker's copy goes
            for name in [n for n, r in doc['credentials'].items() if r.get('from') == 'openclaw']:
                del doc['credentials'][name]
        doc['handover'] = None
        broker._event(doc, kind='handover_rolled_back', direction=mark_now.get('direction'),
                      step=mark_now.get('step'), why=why[:80])
    broker._commit(change)
    _resume(broker, side)
    return mark.get('direction')


def recover_if_abandoned(broker, side):
    """The running service's housekeeping: when no move or copy holds OpenClaw's lock, a mark or a pause left behind
    belongs to a process that died, and is rolled back now (not only at the next start or command)."""
    try:
        with broker.vault.locked(wait=False, name=OPENCLAW_LOCK):
            return recover(broker, side, 'abandoned')
    except BlockingIOError:
        return None  # a move or a copy is under way in another process


def peer(side):
    """What OpenClaw's store holds now, for broker.peer (read only, safe while OpenClaw runs)."""
    return side.read_chatgpt


def reconcile(broker, side):
    """At the service's start: take a pair OpenClaw refreshed on its own. Returns 'adopted' or None."""
    if broker.peer is None:
        broker.peer = peer(side)
    return 'adopted' if broker.adopt() else None


def _record_from_openclaw(found, now):
    expires = int(found['expires']) // 1000 if isinstance(found.get('expires'), (int, float)) else None
    record = refresh.record_from_tokens(found['access'], found['refresh'], found.get('idToken'), found.get('accountId'),
                                        now, expires=expires)
    record.update({'from': 'openclaw', 'copy_refresh': found['refresh'], 'copy_expires_at': record['expires_at'],
                   'openclaw_profile': found.get('profile'), 'generation': 0, 'refreshed_at': int(now)})
    return record


def _guarded(broker, side, what, body):
    """`body` as one move: on any error it is rolled back and HandoverError raised (its text redacted)."""
    try:
        return body()
    except Exception as error:  # noqa: BLE001 - every failure rolls back, whatever its kind
        with contextlib.suppress(Exception):
            recover(broker, side, f'{what} failed: {type(error).__name__}')
        text = error if isinstance(error, HandoverError) else f'{type(error).__name__}: {error}'
        failed = HandoverError(f'{what} rolled back: {redact(text, broker._values())[:300]}')
        failed.busy = isinstance(error, Busy)  # nothing was paused: the command waits and tries again (__main__)
        raise failed from None
    finally:
        _resume(broker, side)  # also after a KeyboardInterrupt or SystemExit; their mark is rolled back next time


def take_over(broker, side, prove, now=time.time):
    """OpenClaw -> broker. `prove(record)` -> (ok, code) is one model call on the ChatGPT route with the service's own
    copy (refresh.probe). Returns 'done', 'already' or 'nothing' (OpenClaw has no ChatGPT sign-in). Raises
    HandoverError after rolling back."""
    with _alone(broker):
        recover(broker, side, 'before take-over')
        if owner(broker) == 'broker':
            return 'already'
        _mark(broker, 'forward', 'started')
        return _guarded(broker, side, 'take-over', lambda: _take_over(broker, side, prove, now))


def _take_over(broker, side, prove, now):
    with _paused(broker, side):
        _mark(broker, 'forward', 'paused')
        found = side.read_chatgpt()
        if found:
            broker.put(CHATGPT, _record_from_openclaw(found, now()), why='taken over from OpenClaw')
            _mark(broker, 'forward', 'stored')
            with broker.vault.locked():
                kept = broker.vault.read()['credentials'].get(CHATGPT) or {}
            if kept.get('refresh_token') != found['refresh'] or (side.read_chatgpt() or {}).get('refresh') != found['refresh']:
                raise HandoverError('the sign-in read back differently')
        for key in side.read_api_keys():  # static keys: OpenClaw keeps its own copy too (no refresh to collide)
            broker.put(f'key:{key["provider"]}:{key["profile"]}', {'kind': 'api_key', 'provider': key['provider'],
                                                                   'key': key['key'], 'from': 'openclaw'},
                       why='copied from OpenClaw')
    _mark(broker, 'forward', 'resumed')
    if found:
        ok, code = prove(kept)
        if not ok:
            raise HandoverError(f'the service\'s own copy did not answer a model call: {code or "no answer"}')
    ok, error = side.answers()
    if not ok:
        raise HandoverError(f'OpenClaw did not answer after the move: {error or "no answer"}')
    _finish(broker, 'forward', 'broker')
    return 'done' if found else 'nothing'


def sync(broker, side):
    """The broker's on_rotated while it owns the sign-in: OpenClaw's copy gets the newest pair, OpenClaw paused for
    the write. Raises on failure (the broker marks the copy behind and tries again)."""
    def hand_on(name, record):
        if name != CHATGPT or not record.get('copy_refresh'):
            return
        with _alone(broker), _paused(broker, side):
            side.write_chatgpt(tokens_for_openclaw(record),
                               expect_refresh=(record['copy_refresh'], record.get('previous_refresh')))
    return hand_on


def hand_back(broker, side, now=time.time):
    """Broker -> OpenClaw. Returns 'done' or 'already'. Raises HandoverError after rolling back (the broker then
    stays the owner and keeps refreshing; OpenClaw's copy holds the same valid pair)."""
    with _alone(broker):
        recover(broker, side, 'before hand-back')
        if owner(broker) != 'broker':
            return 'already'
        with contextlib.suppress(Exception):  # OpenClaw refreshed on its own: its pair is the one to hand back
            broker.adopt()
        _mark(broker, 'back', 'started')  # from here the broker refreshes nothing (a running refresh finished: the lock)
        return _guarded(broker, side, 'hand-back', lambda: _hand_back(broker, side))


def _hand_back(broker, side):
    with _paused(broker, side):
        _mark(broker, 'back', 'paused')
        with broker.vault.locked():
            record = broker.vault.read()['credentials'].get(CHATGPT)
        if record and record.get('kind') == 'oauth' and record.get('state') != 'revoked':
            tokens = tokens_for_openclaw(record)
            side.write_chatgpt(tokens, expect_refresh=(record.get('copy_refresh'), record.get('previous_refresh')))
            back = side.read_chatgpt()
            if not back or back['refresh'] != tokens['refresh'] or back['access'] != tokens['access']:
                raise HandoverError('OpenClaw\'s store read back differently')
            _mark(broker, 'back', 'written')
    _mark(broker, 'back', 'resumed')
    ok, error = side.answers()
    if not ok:
        raise HandoverError(f'OpenClaw did not answer after the move back: {error or "no answer"}')
    # the broker is off for the sign-in: it forgets it, so it can never refresh it again
    _finish(broker, 'back', 'openclaw', drop=lambda name, r: r.get('kind') == 'oauth' or r.get('from') == 'openclaw')
    return 'done'
