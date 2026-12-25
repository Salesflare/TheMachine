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

A move never pauses OpenClaw while work runs on it (checked before anything is marked: HandoverError, `busy`, nothing
changed, no Gateway stop). A rotation's copy stays behind and is tried again at the next quiet moment, until OpenClaw's
copy is about to end (broker.COPY_FORCE): then the run under way gets COPY_FORCE_WAIT seconds, and OpenClaw is paused
anyway, with an alert. A Gateway someone else stopped is never started by this, and one in between states is not
touched (Side.pause); a start that fails keeps the paused mark, is tried again and alerts once (`_resume`)."""
from __future__ import annotations

import contextlib
import os
import time

from machine.credentials import CHATGPT, refresh
from machine.credentials.broker import redact
from machine.credentials.openclaw_side import Busy, OpenClawError, Untouched, no_write, tokens_for_openclaw
from machine.credentials.vault import OPENCLAW_LOCK

PAUSED_MARK = 'openclaw.paused'  # in the vault folder while this service has OpenClaw paused (no secret)
RESUME_TRIES = 3  # starts of the Gateway after a pause before the mark is left for the next try (and ops hears)
RESUME_GAP = 2  # seconds between them
COPY_FORCE_WAIT = 600  # seconds a copy OpenClaw needs soon waits for the run under way, then goes anyway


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


def _write_mark(broker, text):
    """The paused mark: 'stopping' (this may have stopped OpenClaw: start it again) or 'left' (someone else stopped
    it: never start it). No secret."""
    fd = os.open(broker.vault.base / PAUSED_MARK, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'w') as out:
        out.write(text)


def _drop_mark(broker):
    with contextlib.suppress(FileNotFoundError):
        os.unlink(broker.vault.base / PAUSED_MARK)


def _resume(broker, side):
    """OpenClaw running again when this stopped it (the paused mark says so), and the mark gone once it is. No mark:
    nothing to start (never a Gateway someone else stopped). A start that fails is tried RESUME_TRIES times; then
    the mark stays (the next holder of the lock tries again) and ops hears of it once (`openclaw_not_started`).
    Never raises."""
    path = broker.vault.base / PAUSED_MARK
    try:
        mark = path.read_text().strip()
    except FileNotFoundError:
        return
    except OSError:
        mark = 'stopping'
    if mark == 'left':
        _drop_mark(broker)
        return
    for attempt in range(RESUME_TRIES):
        try:
            side.resume()
        except Exception as error:  # noqa: BLE001
            failed = error
            if attempt + 1 < RESUME_TRIES:
                time.sleep(RESUME_GAP)
            continue
        _drop_mark(broker)
        broker.start_alerted = False
        return
    if not getattr(broker, 'start_alerted', False):
        broker.start_alerted = True
        with contextlib.suppress(Exception):
            broker._alert('openclaw_not_started', '-', f'OpenClaw did not start again after a pause: '
                                                       f'{redact(failed, broker._values())[:160]}')


@contextlib.contextmanager
def _paused(broker, side, wait=None):
    """OpenClaw paused for the block and resumed after it, whatever happens in it. One that someone else had stopped
    stays stopped (the store is written while it is, and it is never started by this)."""
    _write_mark(broker, 'stopping')
    try:
        stopped = side.pause(wait=wait)
    except Untouched:  # never stopped (busy, or in a state this leaves alone): nothing to start either
        _drop_mark(broker)
        raise
    except BaseException:
        _resume(broker, side)
        raise
    if not stopped:
        _write_mark(broker, 'left')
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


def _not_busy(side, what):
    """A move that would only find work running ends here, before its marks and events (one wait, not one start and
    rollback per try). Side.pause checks again right before its stop."""
    why = side.busy()
    if why:
        waiting = HandoverError(f'{what} waits: OpenClaw is busy ({why})')
        waiting.busy = True
        raise waiting


def take_over(broker, side, prove, now=time.time):
    """OpenClaw -> broker. `prove(record)` -> (ok, code) is one model call on the ChatGPT route with the service's own
    copy (refresh.probe). Returns 'done', 'already' or 'nothing' (OpenClaw has no ChatGPT sign-in). Raises
    HandoverError after rolling back."""
    with _alone(broker):
        recover(broker, side, 'before take-over')
        if owner(broker) == 'broker':
            return 'already'
        if why := no_write():  # each renewal has to be written into OpenClaw's database after this
            raise HandoverError(f'take-over refused: {why}')
        _not_busy(side, 'take-over')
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
    the write. Raises on failure (the broker marks the copy behind and tries again). `force` (OpenClaw's own copy ends
    within broker.COPY_FORCE: it would soon refresh with a token the service already used, and sign the owner out):
    the run under way gets up to COPY_FORCE_WAIT seconds to finish, then OpenClaw is paused anyway, and ops hears of
    it (`openclaw_paused_busy`)."""
    def hand_on(name, record, force=False):
        if name != CHATGPT or not record.get('copy_refresh'):
            return
        if why := no_write():  # before OpenClaw is stopped for it
            raise OpenClawError(why)
        with _alone(broker), _paused(broker, side, wait=COPY_FORCE_WAIT if force else None):
            side.write_chatgpt(tokens_for_openclaw(record),
                               expect_refresh=(record['copy_refresh'], record.get('previous_refresh')))
        if side.forced:
            broker._alert('openclaw_paused_busy', name, f'{name}: OpenClaw paused while busy ({side.forced}): its copy '
                                                        'of the sign-in was about to end')
    return hand_on


def hand_back(broker, side, now=time.time):
    """Broker -> OpenClaw. Returns 'done' or 'already'. Raises HandoverError after rolling back (the broker then
    stays the owner and keeps refreshing; OpenClaw's copy holds the same valid pair)."""
    with _alone(broker):
        recover(broker, side, 'before hand-back')
        if owner(broker) != 'broker':
            return 'already'
        _not_busy(side, 'hand-back')
        with contextlib.suppress(Exception):  # OpenClaw refreshed on its own: its pair is the one to hand back
            broker.adopt()
        with broker.vault.locked():
            record = broker.vault.read()['credentials'].get(CHATGPT)
        if (why := no_write()) and record and record.get('state') != 'revoked' and not side.holds(tokens_for_openclaw(record)):
            raise HandoverError(f'hand-back refused: {why}')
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
