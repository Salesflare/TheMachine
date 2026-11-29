"""Moving the sign-ins between OpenClaw and the broker, either way, with nobody signing in again.

Who refreshes is one field in the vault, `owner`: 'openclaw' (the default, and after a move back) or 'broker'. Only
the owner ever refreshes the ChatGPT sign-in (broker.refresh checks it), so there is one refresher at every moment.

take_over (OpenClaw -> broker), with OpenClaw paused:
  mark the move in the vault, pause OpenClaw, read its ChatGPT sign-in (and its API keys) from its own store, put
  them in the vault, resume OpenClaw, check it still answers (model_check.probe), then `owner` = 'broker'.
  OpenClaw's store is not changed: it keeps the same pair, which stays valid, as the copy a move back starts from.
hand_back (broker -> OpenClaw), with OpenClaw paused:
  mark the move (from here the broker refreshes nothing; a refresh already running finishes first, under the vault
  lock, and its new pair is the one handed back), pause OpenClaw, write the newest pair into OpenClaw's store
  (compare-and-swap against what its copy held), read it back, resume OpenClaw, check it answers, then
  `owner` = 'openclaw' and the broker forgets the sign-in, so it can never refresh it again.

While the broker owns the sign-in, OpenClaw's copy follows each rotation (`sync`, the broker's on_rotated): pause,
write, resume. So a move back always starts from a valid pair, never a used single-use token.

Every step is safe to repeat. Any failure rolls the move back: the mark is cleared, the previous owner stays, OpenClaw
is resumed. In both directions OpenClaw's store holds a valid pair the whole time (the one it had, or the newest
one), so no failure leaves anyone signed out. A crash mid-move leaves the mark: `recover` (run at every broker start
and by both commands) rolls it back, and the command can simply be run again. A service that was turned off without
a move back finds, at its next start, a pair in OpenClaw's store it never had (`reconcile`): OpenClaw refreshed it
itself, so the service gives the sign-in up to OpenClaw. Each move and its outcome is kept in the
vault's events (no secrets): who moved what, when, why, and how it went."""
from __future__ import annotations

import time

from machine.credentials import CHATGPT, refresh
from machine.credentials.openclaw_side import OpenClawError, tokens_for_openclaw
from machine.credentials.vault import OPENCLAW_LOCK, VaultError


class HandoverError(RuntimeError):
    """A move that did not happen; everything is as it was before it. Never holds a token."""


def owner(broker):
    with broker.vault.locked():
        return broker.vault.read().get('owner', 'openclaw')


def _mark(broker, direction, step, why=''):
    def change(doc):
        doc['handover'] = {'direction': direction, 'step': step, 'since': (doc.get('handover') or {}).get('since') or int(time.time())}
        broker._event(doc, kind='handover', direction=direction, step=step, why=why[:80])
    broker._commit(change)


def _finish(broker, direction, new_owner, drop=None):
    def change(doc):
        doc['handover'] = None
        doc['owner'] = new_owner
        if drop:
            for name in [n for n, r in doc['credentials'].items() if drop(n, r)]:
                del doc['credentials'][name]
        broker._event(doc, kind='handover_done', direction=direction, owner=new_owner)
    broker._commit(change)


def recover(broker, side, why='recover'):
    """A move a crash left half done is rolled back: the owner before it stays, OpenClaw is resumed.
    Returns the direction rolled back, or None when no move was under way."""
    with broker.vault.locked():
        doc = broker.vault.read()
    mark = doc.get('handover')
    if not mark:
        return None

    def change(doc):
        mark_now = doc.get('handover') or {}
        if mark_now.get('direction') == 'forward' and doc.get('owner') != 'broker':
            # never finished: OpenClaw stays the owner and its store was never changed; the broker's copy goes
            for name in [n for n, r in doc['credentials'].items() if r.get('from') == 'openclaw']:
                del doc['credentials'][name]
        doc['handover'] = None
        broker._event(doc, kind='handover_rolled_back', direction=mark_now.get('direction'), step=mark_now.get('step'),
                      why=why[:80])
    broker._commit(change)
    try:
        side.resume()
    except Exception:  # noqa: BLE001 - resuming is retried by whoever runs next; the store is valid either way
        pass
    return mark.get('direction')


def reconcile(broker, side):
    """At the service's start: when OpenClaw's store holds a ChatGPT pair the service never had, OpenClaw refreshed it
    itself (the service was off while it owned the sign-in). Then OpenClaw's pair is the live one: the service gives
    the sign-in up to OpenClaw, so there are never two refreshers. Returns 'yielded' or None. Reads only."""
    with broker.vault.locked():
        doc = broker.vault.read()
    record = doc['credentials'].get(CHATGPT)
    if doc.get('owner') != 'broker' or not record or doc.get('handover'):
        return None
    try:
        found = side.read_chatgpt()
    except OpenClawError:
        return None
    known = {record.get('refresh_token'), record.get('copy_refresh'), record.get('previous_refresh')}
    if not found or found['refresh'] in known:
        return None
    _finish(broker, 'yield', 'openclaw', drop=lambda name, r: r.get('kind') == 'oauth')
    broker._alert('openclaw_refreshed', CHATGPT, 'OpenClaw refreshed the ChatGPT sign-in itself; it owns it again')
    return 'yielded'


def _record_from_openclaw(found, now):
    record = refresh.record_from_tokens(found['access'], found['refresh'], found.get('idToken'), found.get('accountId'), now)
    if found.get('expires') and not refresh.jwt_claims(found['access']).get('exp'):
        record['expires_at'] = int(found['expires']) // 1000
    record.update({'from': 'openclaw', 'copy_refresh': found['refresh'], 'copy_expires_at': record['expires_at'],
                   'openclaw_profile': found.get('profile'), 'generation': 0, 'refreshed_at': int(now)})
    return record


def _alone(broker):
    """One pause of OpenClaw at a time: a move and a rotation's copy (sync) never interleave their pause and resume."""
    return broker.vault.locked(name=OPENCLAW_LOCK)


def take_over(broker, side, now=time.time):
    """OpenClaw -> broker. Returns 'done', 'already' or 'nothing' (OpenClaw has no ChatGPT sign-in). Raises
    HandoverError after rolling back."""
    with _alone(broker):
        return _take_over(broker, side, now)


def _take_over(broker, side, now):
    recover(broker, side, 'before take-over')
    if owner(broker) == 'broker':
        return 'already'
    _mark(broker, 'forward', 'started')
    try:
        side.pause()
        _mark(broker, 'forward', 'paused')
        found = side.read_chatgpt()
        if found:
            record = _record_from_openclaw(found, now())
            broker.put(CHATGPT, record, why='taken over from OpenClaw')
            _mark(broker, 'forward', 'stored')
            with broker.vault.locked():
                kept = broker.vault.read()['credentials'].get(CHATGPT) or {}
            if kept.get('refresh_token') != found['refresh'] or side.read_chatgpt()['refresh'] != found['refresh']:
                raise HandoverError('the sign-in read back differently')
        for key in side.read_api_keys():  # static keys: OpenClaw keeps its own copy too (no refresh to collide)
            broker.put(f'key:{key["provider"]}:{key["profile"]}', {'kind': 'api_key', 'provider': key['provider'],
                                                                   'key': key['key'], 'from': 'openclaw'}, why='copied from OpenClaw')
        side.resume()
        _mark(broker, 'forward', 'resumed')
        ok, error = side.answers()
        if not ok:
            raise HandoverError(f'OpenClaw did not answer after the move: {error or "no answer"}')
        _finish(broker, 'forward', 'broker')
        return 'done' if found else 'nothing'
    except (OpenClawError, VaultError, HandoverError, OSError) as error:
        recover(broker, side, f'take-over failed: {type(error).__name__}')
        raise HandoverError(f'take-over rolled back: {error}') from None


def sync(broker, side):
    """The broker's on_rotated while it owns the sign-in: OpenClaw's copy gets the newest pair, OpenClaw paused for
    the write. Raises on failure (the broker marks the copy behind and tries again)."""
    def hand_on(name, record):
        if name != CHATGPT or not record.get('copy_refresh'):
            return
        with _alone(broker):
            side.pause()
            try:
                side.write_chatgpt(tokens_for_openclaw(record),
                                   expect_refresh=(record['copy_refresh'], record.get('previous_refresh')))
            finally:
                side.resume()
    return hand_on


def hand_back(broker, side, now=time.time):
    """Broker -> OpenClaw. Returns 'done' or 'already'. Raises HandoverError after rolling back (the broker then
    stays the owner and keeps refreshing; OpenClaw's copy holds the same valid pair)."""
    with _alone(broker):
        return _hand_back(broker, side)


def _hand_back(broker, side):
    recover(broker, side, 'before hand-back')
    if owner(broker) != 'broker':
        return 'already'
    _mark(broker, 'back', 'started')  # from here the broker refreshes nothing (a running refresh finished: the lock)
    try:
        side.pause()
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
        side.resume()
        _mark(broker, 'back', 'resumed')
        ok, error = side.answers()
        if not ok:
            raise HandoverError(f'OpenClaw did not answer after the move back: {error or "no answer"}')
        # the broker is off for the sign-in: it forgets it, so it can never refresh it again
        _finish(broker, 'back', 'openclaw', drop=lambda name, r: r.get('kind') == 'oauth' or r.get('from') == 'openclaw')
        return 'done'
    except (OpenClawError, VaultError, HandoverError, OSError) as error:
        recover(broker, side, f'hand-back failed: {type(error).__name__}')
        raise HandoverError(f'hand-back rolled back: {error}') from None
