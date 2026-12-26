"""The sign-in service: credentials from memory over a local socket, refreshed ahead of time by one refresher.

Serving: a caller connects to the broker's Unix socket (in a 0700 folder of the service user's private runtime folder,
the socket itself 0600), and the broker checks the peer is the same account (SO_PEERCRED on Linux, LOCAL_PEERCRED on
macOS). Each request carries the caller's own token; the broker keeps only its hash, and each caller may read only the
credentials named in its scopes.
Answers come from memory: no disk read, no CLI start and no refresh on the caller's path. A connection stays open for
more requests, so a runner pays the connect once. Every read is in the audit log (vault.audit): who, what, when, served
or refused. Never the value.

Refreshing: one thread (`run`) refreshes each OAuth sign-in ahead of its end (refresh.due), under the vault's
cross-process lock. The order makes a crash harmless: mark the refresh as started (no secret), ask OpenAI, write the
new pair to disk atomically, then serve it and hand it on (`on_rotated`, e.g. into OpenClaw's own store while OpenClaw
keeps a copy for a move back). A refresh that started before a crash is tried again with the same token at the next
start and recorded as such (events). While OpenClaw holds a copy, `rotation_gate` lets a refresh run only when
OpenClaw can be paused for the copy (a quiet moment, any time of day: quiet.py), unless the access token would
otherwise get near its end (URGENT). The copy then waits for a quiet moment too (Side.pause), but not past the point
where OpenClaw would refresh on its own (within 5 minutes of its copy's end) with a token the broker already used,
which would sign the owner out: once its copy ends within COPY_FORCE, the run under way gets a bounded wait
(handover.COPY_FORCE_WAIT), then OpenClaw is paused anyway and ops hears of it (`openclaw_paused_busy`).

A real revocation stops the refreshing for that sign-in, keeps the old token (evidence; never used again), and sets
the "sign in again" line in status.json, with an alert (`alert`, which the cloud's agent turns into an ops line).

Errors never carry a secret: refresh errors are codes (refresh.RefreshError), `redact` takes every value the broker
holds out of any text before it is logged, and the socket answers with codes only."""
from __future__ import annotations

import hashlib
import hmac
import json
import os
import secrets
import socket
import socketserver
import struct
import threading
import time
from pathlib import Path

from machine import scrub
from machine.credentials import CHATGPT, refresh
from machine.credentials.openclaw_side import no_write
from machine.credentials.vault import VaultError

URGENT = 86400  # a refresh waits for a quiet moment unless the access token ends sooner than this
WINDOW_WAIT = 600  # seconds between checks while a refresh waits for a quiet moment
BEHIND_ALERT = 6 * 3600  # OpenClaw's copy lagging this long is an alert
COPY_FORCE = 1800  # OpenClaw's copy ending sooner than this gets the new pair even while work runs (after a short wait)
MAX_REQUEST = 8192
EVENTS_KEPT = 500  # refresh and handover events kept in the vault (no secrets), the oldest go first
SIGN_IN_AGAIN = {CHATGPT: 'ChatGPT is signed out. Sign in again in Settings, AI.'}
SECRET_FIELDS = ('access_token', 'refresh_token', 'id_token', 'key', 'copy_refresh', 'previous_refresh')


class Refused(Exception):
    """A read that was not served: 'unauthorized', 'forbidden', 'unknown', 'signed_out', 'bad_request'."""


def token_hash(token):
    return hashlib.sha256(('the-machine-broker:' + token).encode()).hexdigest()


def redact(text, values=()):
    """Text with every given secret value and anything shaped like a token taken out (machine/scrub.py)."""
    text = str(text or '')
    for value in sorted({v for v in values if isinstance(v, str) and len(v) >= 6}, key=len, reverse=True):
        text = text.replace(value, '<secret>')
    return scrub.scrub(text)


def runtime_socket():
    """The socket's place: $XDG_RUNTIME_DIR/the-machine-credentials/broker.sock (private, emptied at boot)."""
    run = Path(os.environ.get('XDG_RUNTIME_DIR') or f'/run/user/{os.getuid()}')
    return run / 'the-machine-credentials' / 'broker.sock'


class Broker:
    def __init__(self, vault, now=time.time, exchange=refresh.exchange, on_rotated=None, rotation_gate=None,
                 alert=None, claude=None, say=print, peer=None, housekeeping=None):
        self.vault, self.now, self.exchange = vault, now, exchange
        self.on_rotated, self.rotation_gate, self.alert = on_rotated, rotation_gate, alert
        self.claude, self.say = claude, say
        self.peer = peer  # what OpenClaw's own store holds now ({access, refresh, ...} or None), read only
        self.housekeeping = housekeeping  # run at every tick (handover.recover_if_abandoned)
        self.memory = threading.Lock()
        self.doc = None
        self.unsaved = None  # a document with a new pair the vault could not take (disk full): written at every tick
        self.skew = 0
        self.errors = 0
        self.alerts = []  # the last few alerts, shown in status.json (the cloud's agent turns them into ops lines)
        self.stop = threading.Event()
        self.wake = threading.Event()

    # ----------------------------------------------------------------- state
    def load(self):
        """The vault into memory. A token answer a crash left on disk (written ahead, never applied) is applied now,
        and its new pair handed on."""
        with self.vault.locked():
            doc = self.vault.read()
            waiting = [name for name, record in doc['credentials'].items()
                       if (record.get('pending') or {}).get('answer') is not None]
            rotated = [name for name in waiting if self._apply_answer(doc, name, self.now()) == 'rotated']
            if waiting:
                self._event(doc, kind='answer_applied_after_crash', credentials=waiting)
                self.vault.write(doc)
        self._serve(doc)
        for name in rotated:
            self.hand_on(name)
        return self

    def _values(self):
        doc = self.doc or {}
        return [record.get(field) for record in doc.get('credentials', {}).values() for field in SECRET_FIELDS]

    def _event(self, doc, **event):
        doc.setdefault('events', []).append({'at': int(self.now()), **event})
        del doc['events'][:-EVENTS_KEPT]

    def _commit(self, change):
        """Read the vault under its lock, apply `change(doc)`, write it, and serve the result. Returns change's value."""
        with self.vault.locked():
            doc = self.vault.read()
            value = change(doc)
            self.vault.write(doc)
        with self.memory:
            self.doc = doc
        self.write_status()
        return value

    def put(self, name, record, why='added'):
        """A credential in (a sign-in moved from OpenClaw, an API key). Replaces one of the same name."""
        def change(doc):
            doc['credentials'][name] = {**record, 'generation': record.get('generation', 0)}
            self._event(doc, kind='put', credential=name, why=why)
        self._commit(change)
        self.wake.set()

    def remove(self, name, why='removed'):
        def change(doc):
            doc['credentials'].pop(name, None)
            self._event(doc, kind='remove', credential=name, why=why)
        self._commit(change)

    def add_caller(self, name, scopes):
        """A new caller with its own token (returned once; only its hash is kept), allowed `scopes` only."""
        token = secrets.token_urlsafe(32)

        def change(doc):
            doc['callers'][name] = {'hash': token_hash(token), 'scopes': sorted(set(scopes)), 'added_at': int(self.now())}
            self._event(doc, kind='caller', caller=name, scopes=sorted(set(scopes)))
        self._commit(change)
        return token

    def remove_caller(self, name):
        def change(doc):
            doc['callers'].pop(name, None)
            self._event(doc, kind='caller_removed', caller=name)
        self._commit(change)

    # ----------------------------------------------------------------- serving
    def caller_for(self, token):
        digest = token_hash(token or '')
        for name, caller in (self.doc or {}).get('callers', {}).items():
            if hmac.compare_digest(caller.get('hash', ''), digest):
                return name, caller
        return None, None

    def get(self, token, name):
        """The credential `name` for the caller holding `token`, from memory. Raises Refused."""
        caller, entry = self.caller_for(token)
        if not caller:
            self.vault.audit('?', name, 'unauthorized')
            raise Refused('unauthorized')
        if name not in entry.get('scopes', ()):
            self.vault.audit(caller, name, 'forbidden')
            raise Refused('forbidden')
        with self.memory:
            record = dict((self.doc or {}).get('credentials', {}).get(name) or {})
        if not record:
            self.vault.audit(caller, name, 'unknown')
            raise Refused('unknown')
        if record.get('state') == 'revoked':
            self.vault.audit(caller, name, 'signed_out')
            raise Refused('signed_out')
        self.vault.audit(caller, name, 'served')
        if record.get('kind') == 'oauth':
            return {'kind': 'oauth', 'provider': record.get('provider'), 'access_token': record['access_token'],
                    'account_id': record.get('account_id'), 'expires_at': record['expires_at'] - self.skew}
        return {'kind': record.get('kind', 'api_key'), 'provider': record.get('provider'), 'key': record.get('key')}

    # ----------------------------------------------------------------- refreshing
    def refresh(self, name, force=False):
        """One refresh of `name` when it is due (or forced). Returns 'rotated', 'not_due', 'waiting', 'retry',
        'revoked' or 'rejected'. Holds the vault lock for the whole exchange: one refresher, across processes."""
        with self.vault.locked():
            if self.unsaved is not None and not self._flush_unsaved():
                return 'unsaved'  # memory holds the only copy of the newest pair: nothing goes out until it is on disk
            doc = self.vault.read()  # a newer pair another process wrote wins over what memory holds
            record = doc['credentials'].get(name)
            if not record or record.get('kind') != 'oauth':
                return 'not_due'
            if doc.get('owner') != 'broker' or doc.get('handover'):  # OpenClaw refreshes it, or a move is under way
                self._serve(doc)
                return 'not_owner'
            now = self.now()
            peer, verdict = self._peer_pair(doc, name, now)
            if verdict:  # OpenClaw refreshed on its own: its pair is the live one
                self._take(doc, name, peer)
                self._keep(doc)
                self._serve(doc)
                return 'adopted'
            skew = doc.get('skew', 0)
            if record.get('state') == 'revoked' or (not force and not refresh.due(record, now, skew)):
                self._serve(doc)
                return 'not_due'
            if self.on_rotated and (why := no_write()):  # OpenClaw would keep a spent token: it renews its own instead, and that is taken over (adopt)
                if not any(a['kind'] == 'openclaw_unsafe_sqlite' for a in self.alerts):
                    self._alert('openclaw_unsafe_sqlite', name, f'{name}: not renewed here: {why}')
                self._serve(doc)
                return 'waiting'
            urgent = record['expires_at'] - (now + skew) < URGENT
            if not force and self.rotation_gate and not urgent and not self.rotation_gate(name, record):
                self._serve(doc)
                return 'waiting'
            if record.get('pending'):  # a refresh started before a crash: the same token is all there is; try it
                self._event(doc, kind='resumed_after_crash', credential=name, generation=record.get('generation', 0))
            record['pending'] = {'since': int(now), 'generation': record.get('generation', 0)}
            self.vault.write(doc)  # the mark first (no secret), so a crash from here on is known at the next start
            raw, skew_seen, tried = None, 0, set()
            if peer is not None and verdict is None:
                # OpenClaw holds a pair the service never had and whose age can't be told (an opaque token, no
                # expiry): its own token may be spent already, so OpenClaw's pair is tried first, never a blind reuse
                tried.add(peer['refresh_token'])
                raw, skew_seen, record = self._try_peer(doc, name, record, peer, now)
            try:
                if raw is None:
                    raw, skew_seen = self.exchange(record, now=now)
            except refresh.RefreshError as error:
                # OpenClaw's store first (it may have spent the token: its pair is then the live one), and only then
                # the token before this one: a second reuse may end the whole sign-in
                if error.kind == 'revoked' and self._adopt_peer(doc, name, now, unclear=True, tried=tried):
                    self._keep(doc)
                    self._serve(doc)
                    return 'adopted'
                try:
                    raw, skew_seen = self._previous(doc, record, error, now)
                except refresh.RefreshError as last:
                    outcome = self._failed(doc, name, record, last, now)
                    self._keep(doc)
                    self._serve(doc)
                    return outcome
            # write-ahead: the answer as it came, on disk before anything parses it (a crash or a parse error from
            # here on never loses the only copy of the new single-use refresh token)
            record['pending'].update(answer=raw, skew=skew_seen)
            self._keep(doc)
            outcome = self._apply_answer(doc, name, now)
            self._keep(doc)
            self._serve(doc)
        if outcome == 'rotated':
            self.hand_on(name)
        return outcome

    def _previous(self, doc, record, error, now):
        """After OpenAI said the record's token was already used (`error`), and OpenClaw's store held nothing newer:
        the token before it (`previous_refresh`, e.g. the live one before a wrong adoption), once, before anything
        counts as signed out. The record then holds the token that worked. Raises `error` when there is none."""
        previous = record.get('previous_refresh')
        if error.code != 'refresh_token_reused' or not previous or previous == record['refresh_token']:
            raise error
        answer = self.exchange({**record, 'refresh_token': previous}, now=now)
        self._event(doc, kind='previous_token_used', generation=record.get('generation', 0))
        record['previous_refresh'], record['refresh_token'] = record['refresh_token'], previous
        return answer

    def _try_peer(self, doc, name, record, peer, now):
        """One exchange with OpenClaw's pair. Works: that pair becomes the record (with the pending mark) and its
        answer is returned. Refused: noted, and the record's own token is next. Returns (raw, skew, record)."""
        try:
            raw, skew = self.exchange(peer, now=now)
        except refresh.RefreshError as error:
            self._event(doc, kind='openclaw_pair_refused', credential=name, code=str(error.code)[:60])
            return None, 0, record
        peer['pending'] = record.get('pending')
        self._take(doc, name, peer)
        return raw, skew, doc['credentials'][name]

    def _apply_answer(self, doc, name, now):
        """The pending answer of `name` (written ahead) made its new record. Returns 'rotated', or 'retry' when the
        answer can't be read (the old pair is kept and tried again: OpenAI's answer to the retry tells)."""
        record = doc['credentials'][name]
        pending = record.get('pending') or {}
        skew = pending.get('skew', 0)
        try:
            fresh = refresh.rotated(record, refresh.parse_answer(pending.get('answer')), now, skew)
        except refresh.RefreshError as error:
            return self._failed(doc, name, record, error, now)
        doc['skew'] = skew
        for kept in ('copy_refresh', 'copy_expires_at', 'handed_on', 'openclaw_profile', 'from'):
            fresh[kept] = record.get(kept)
        fresh['previous_refresh'] = record['refresh_token']  # a copy may hold it after a move back rolled back
        # behind until handed on: a crash before hand_on is caught up at the next start (tick)
        fresh['openclaw_behind'] = record.get('openclaw_behind') or (int(now) if self.on_rotated else None)
        doc['credentials'][name] = fresh
        self._event(doc, kind='rotated', credential=name, generation=fresh['generation'],
                    refresh_token_rotated=fresh['refresh_token'] != record['refresh_token'])
        return 'rotated'

    def _keep(self, doc):
        """`doc` to disk. When the vault can't take it (disk full), memory keeps it as the newest (`unsaved`), it is
        served from memory, written again at every tick, and an alert says so. Returns whether it is on disk."""
        try:
            self.vault.write(doc)
        except VaultError as error:
            if self.unsaved is None:
                self._alert('vault_write_failed', '-', f'The sign-in service could not save its vault: {error}')
            self.unsaved = doc
            self._serve(doc)
            return False
        self.unsaved = None
        return True

    def _peer_pair(self, doc, name, now, tried=()):
        """(record, verdict) for a pair in OpenClaw's own store the service never had: verdict True when it was issued
        later than the service's (OpenClaw refreshed itself: the service was off, or its copy ran out), False when
        earlier (a store restored from a backup: never taken), None when that can't be told. (None, False) when
        there is no such pair."""
        if name != CHATGPT or not self.peer:
            return None, False
        try:
            found = self.peer()
        except Exception:  # noqa: BLE001 - OpenClaw's store unreadable now: nothing to adopt
            return None, False
        record = doc['credentials'][name]
        known = {record.get('refresh_token'), record.get('copy_refresh'), record.get('previous_refresh'), *tried}
        if not found or not found.get('refresh') or not found.get('access') or found['refresh'] in known:
            return None, False
        expires = int(found['expires']) // 1000 if isinstance(found.get('expires'), (int, float)) else None
        fresh = refresh.record_from_tokens(found['access'], found['refresh'], found.get('idToken'),
                                           found.get('accountId') or record.get('account_id'), now, expires=expires)
        fresh['client_id'] = fresh.get('client_id') or record.get('client_id')
        return fresh, refresh.newer(fresh, record)

    def _take(self, doc, name, fresh):
        """OpenClaw's pair (from _peer_pair) as the service's record."""
        record = doc['credentials'][name]
        fresh.update({'from': record.get('from'), 'openclaw_profile': record.get('openclaw_profile'),
                      'copy_refresh': fresh['refresh_token'], 'copy_expires_at': fresh['expires_at'],
                      'previous_refresh': record.get('refresh_token'), 'generation': record.get('generation', 0) + 1,
                      'openclaw_behind': None})
        doc['credentials'][name] = fresh
        self._event(doc, kind='adopted_from_openclaw', credential=name, generation=fresh['generation'])
        self._alert('openclaw_refreshed', name, 'OpenClaw refreshed the ChatGPT sign-in itself; the service took its pair')

    def _adopt_peer(self, doc, name, now, unclear=False, tried=()):
        """Take OpenClaw's pair when it is newer (or, with `unclear`, when that can't be told: after the service's own
        token was found spent). Returns whether it did."""
        fresh, verdict = self._peer_pair(doc, name, now, tried)
        if fresh is None or not (verdict or (unclear and verdict is None)):
            return False
        self._take(doc, name, fresh)
        return True

    def adopt(self, name=CHATGPT):
        """At start (and any time): take a pair OpenClaw refreshed on its own. Returns whether it did."""
        with self.vault.locked():
            doc = self.vault.read()
            record = doc['credentials'].get(name)
            if (doc.get('owner') != 'broker' or doc.get('handover') or not record or record.get('kind') != 'oauth'
                    or not self._adopt_peer(doc, name, self.now())):
                return False
            self._keep(doc)
            self._serve(doc)
        return True

    def _failed(self, doc, name, record, error, now):
        record.pop('pending', None)
        record['failures'] = record.get('failures', 0) + 1
        record['last_error'] = {'kind': error.kind, 'code': str(error.code)[:60], 'status': error.status, 'at': int(now)}
        self._event(doc, kind='refresh_failed', credential=name, error=error.kind, code=str(error.code)[:60],
                    status=error.status)
        if error.kind == 'revoked':
            record['state'] = 'revoked'  # the token stays (evidence) but is never sent again
            record['revoked_at'] = int(now)
            self._alert('signed_out', name, SIGN_IN_AGAIN.get(name, f'{name} is signed out. Sign in again.'))
            return 'revoked'
        wait = refresh.backoff(record['failures']) if error.kind == 'transient' else 3600
        record['retry_at'] = int(now + wait)
        if record['failures'] in (5, 20):
            self._alert('refresh_failing', name, f'{name}: refresh failing {record["failures"]} times in a row '
                                                 f'({error.code}); the sign-in is kept and tried again')
        return 'retry' if error.kind == 'transient' else 'rejected'

    def _serve(self, doc):
        with self.memory:
            self.doc = doc
            self.skew = doc.get('skew', 0)
        self.write_status()

    def hand_on(self, name, force=None):
        """The newest pair to whoever keeps a copy (OpenClaw's store while it may take back its sign-in). `force` (by
        default: the copy there ends within COPY_FORCE): it goes even while work runs, after a bounded wait
        (handover.sync)."""
        if not self.on_rotated:
            return True
        with self.memory:
            record = dict(((self.doc or {}).get('credentials') or {}).get(name) or {})
        if record.get('kind') != 'oauth':
            return True
        if force is None:
            force = self._copy_urgent(record, COPY_FORCE)
        try:
            self.on_rotated(name, record, **({'force': True} if force else {}))
        except Exception as error:  # noqa: BLE001 - any failure keeps it behind and is tried again
            waiting = getattr(error, 'waiting', False)  # work ran on OpenClaw: not paused, tried at a quiet moment
            message = redact(error, self._values())[:200]
            self.say(f'credential broker: handing {name} on {"waits" if waiting else "failed"}: {message}')

            def behind(doc):
                entry = doc['credentials'].get(name)
                if entry and not entry.get('openclaw_behind'):
                    entry['openclaw_behind'] = int(self.now())
                if not waiting or not entry or entry.get('waiting_since') is None:  # one event per wait, not per look
                    self._event(doc, kind='hand_on_waiting' if waiting else 'hand_on_failed', credential=name)
                if entry is not None and waiting:
                    entry['waiting_since'] = entry.get('waiting_since') or int(self.now())
            self._note(behind)
            return False

        def caught_up(doc):
            entry, generation = doc['credentials'].get(name), record.get('generation', 0)
            newest = (entry or {}).get('generation', 0)
            if entry and (entry.get('handed_on') or 0) <= generation <= newest:  # else a newer pair went there, or this is from before a move
                if generation == newest:  # a later refresh's mark stays
                    entry['openclaw_behind'] = None
                    entry.pop('waiting_since', None)
                entry['handed_on'] = generation
                entry['copy_refresh'] = record['refresh_token']  # what OpenClaw's copy holds now (for the next swap)
                entry['copy_expires_at'] = record['expires_at']  # and when the access token in it ends
        self._note(caught_up)
        return True

    def _note(self, change):
        """`change` to the vault, or to the unsaved document in memory while the vault can't be written."""
        if self.unsaved is None:
            self._commit(change)
            return
        with self.vault.locked():
            change(self.unsaved)
            self._flush_unsaved()

    def _flush_unsaved(self):
        """The newest pairs kept in memory while the vault could not be written, merged into the vault as it is on disk
        now (call it holding the vault lock). A move made meanwhile (another owner, or a move under way) wins: memory's
        copy is dropped, never written over it, so there is never a second refresher. Returns whether nothing is
        left unsaved."""
        pending = self.unsaved
        try:
            disk = self.vault.read()
        except VaultError:
            return False
        # a move finished meanwhile (`moves` only grows; generations start again at a take-over), or one is under way
        if ((disk.get('owner'), disk.get('handover'), disk.get('moves', 0))
                != (pending.get('owner'), pending.get('handover'), pending.get('moves', 0))):
            self.unsaved = None
            self._event(disk, kind='unsaved_dropped', why='moved meanwhile')
            self._alert('unsaved_dropped', '-', 'The sign-in moved while the vault was full; the newer move stands')
            self._keep(disk)
            self._serve(disk)
            return self.unsaved is None
        for name, record in pending['credentials'].items():
            current = disk['credentials'].get(name)
            if record.get('kind') == 'oauth' and (not current or record.get('generation', 0) >= current.get('generation', 0)):
                disk['credentials'][name] = record
        disk['skew'] = pending.get('skew', disk.get('skew', 0))
        seen = {json.dumps(event, sort_keys=True) for event in disk.get('events', [])}
        disk.setdefault('events', []).extend(e for e in pending.get('events', []) if json.dumps(e, sort_keys=True) not in seen)
        del disk['events'][:-EVENTS_KEPT]
        return self._keep(disk)

    def _copy_urgent(self, record, within=URGENT):
        """OpenClaw's copy holds an access token that ends within `within`: it must get the new pair now, window or
        not, before OpenClaw would refresh on its own (5 minutes before the end) with a token the broker already used."""
        ends = record.get('copy_expires_at')
        return ends is not None and ends - (self.now() + self.skew) < within

    def tick(self):
        """Refresh what is due; hand on what is behind; roll back a move whose process died. Returns seconds until the
        next look. Never raises: any failure is said (redacted), alerted, and tried again a minute later."""
        sleep = 3600
        try:
            if self.housekeeping:
                self.housekeeping()
            with self.memory:
                names = list((self.doc or {}).get('credentials', {}))
            for name in names:
                sleep = min(sleep, self._tick_one(name))
            self.errors = 0
        except Exception as error:  # noqa: BLE001 - the refresher thread must outlive any one failure
            self.errors += 1
            message = redact(f'{type(error).__name__}: {error}', self._values())[:200]
            self.say(f'credential broker: {message}')
            if self.errors in (1, 10) or self.errors % 100 == 0:
                self._alert('broker_error', '-', f'The sign-in service hit an error and keeps trying: {message}')
            return 60
        return max(1, sleep)

    def _tick_one(self, name):
        outcome = self.refresh(name)
        if outcome == 'unsaved':
            return 60
        with self.memory:
            record = dict(self.doc['credentials'].get(name) or {})
        if record.get('kind') != 'oauth':
            return 3600
        sleep = 3600
        if record.get('openclaw_behind'):
            # handing on pauses OpenClaw: at a quiet moment, or sooner when its copy would otherwise run out (even
            # then never while work runs on it: Side.pause refuses, and it is tried again at the next tick)
            if self._copy_urgent(record, COPY_FORCE) or not self.rotation_gate or self.rotation_gate(name, record) \
                    or self._copy_urgent(record):
                if not self.hand_on(name) and self.now() - record['openclaw_behind'] > BEHIND_ALERT:
                    self._alert('openclaw_behind', name, f'{name}: OpenClaw\'s copy of the sign-in is behind')
            sleep = 300
        later = WINDOW_WAIT if outcome == 'waiting' else refresh.next_due(record, self.now(), self.skew)
        return sleep if later is None else min(sleep, later)

    def _vault_stamp(self):
        try:
            return self.vault.path.stat().st_mtime_ns
        except OSError:
            return None

    def run(self, step=30):
        """The refresher: a tick when one is due or something was put in; a reload whenever another process (a
        take-over or hand-back run) changed the vault, so what is served is never older than `step` seconds. It never
        ends on an error, only on `stop`."""
        next_at, seen = 0, self._vault_stamp()
        while not self.stop.is_set():
            try:
                stamp = self._vault_stamp()
                if stamp != seen and self.unsaved is None:
                    self.load()
                    next_at, seen = 0, self._vault_stamp()
            except Exception as error:  # noqa: BLE001 - a vault that can't be read now is read again next step
                self.say(f'credential broker: reload failed: {redact(error, self._values())[:200]}')
            if self.wake.is_set() or time.monotonic() >= next_at:
                self.wake.clear()
                next_at = time.monotonic() + self.tick()
                seen = self._vault_stamp()
            self.wake.wait(max(0.05, min(step, next_at - time.monotonic())))

    # ----------------------------------------------------------------- what may be shown
    def _alert(self, kind, name, line):
        self.say(f'credential broker alert: {kind} {name}')
        self.alerts = (self.alerts + [{'at': int(self.now()), 'kind': kind, 'credential': name, 'line': line}])[-20:]
        if self.alert:
            try:
                self.alert(kind, name, line)
            except Exception:  # noqa: BLE001 - an alert path never stops the broker
                pass

    def status(self):
        """Everything shown about the broker: never a value."""
        with self.memory:
            doc = self.doc or {}
            creds = {}
            for name, record in doc.get('credentials', {}).items():
                revoked = record.get('state') == 'revoked'
                creds[name] = {'kind': record.get('kind'), 'provider': record.get('provider'),
                               'signed_in': not revoked, 'expires_at': record.get('expires_at'),
                               'refreshed_at': record.get('refreshed_at'), 'failures': record.get('failures', 0),
                               'last_error': record.get('last_error'), 'generation': record.get('generation', 0),
                               'openclaw_behind': record.get('openclaw_behind'),
                               'line': SIGN_IN_AGAIN.get(name, f'{name} is signed out. Sign in again.') if revoked else None}
            out = {'at': int(self.now()), 'credentials': creds, 'callers': sorted(doc.get('callers', {})),
                   'skew': doc.get('skew', 0), 'owner': doc.get('owner', 'openclaw'),
                   'handover': doc.get('handover'), 'alerts': list(self.alerts), 'running': True,
                   'vault_saved': self.unsaved is None}
        if self.claude:  # reported only: the Claude sign-in stays with the owner's `claude` CLI
            try:
                found = self.claude()
                out['claude'] = {k: found.get(k) for k in ('signed_in', 'expires_at', 'plan')} if found else None
            except Exception:  # noqa: BLE001
                out['claude'] = None
        return out

    def write_status(self):
        try:
            self.vault.write_status(self.status())
        except OSError:
            pass


# --------------------------------------------------------------------- the socket
SOL_LOCAL = 0  # macOS's level for LOCAL_PEERCRED (sys/un.h); Python names the option, not the level
XUCRED = 'IIh16I'  # macOS's struct xucred: cr_version, cr_uid, cr_ngroups, cr_groups[16]


def peer_uid(sock):
    """The account on the other end of the socket: Linux's SO_PEERCRED (struct ucred: pid, uid, gid), macOS's
    LOCAL_PEERCRED (struct xucred, version 0). None where the system gives neither, and the caller is turned away."""
    if hasattr(socket, 'SO_PEERCRED'):
        creds = sock.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, struct.calcsize('3i'))
        return struct.unpack('3i', creds)[1]
    if hasattr(socket, 'LOCAL_PEERCRED'):
        creds = sock.getsockopt(SOL_LOCAL, socket.LOCAL_PEERCRED, struct.calcsize(XUCRED))
        version, uid = struct.unpack_from('II', creds)
        return uid if version == 0 else None
    return None


class Handler(socketserver.StreamRequestHandler):
    def handle(self):
        broker = self.server.broker
        try:
            if peer_uid(self.request) != os.getuid():
                return
        except OSError:
            return
        while True:
            line = self.rfile.readline(MAX_REQUEST + 1)
            if not line:
                return
            answer = self.answer(broker, line)
            self.wfile.write(json.dumps(answer).encode() + b'\n')
            self.wfile.flush()

    @staticmethod
    def answer(broker, line):
        if len(line) > MAX_REQUEST:
            return {'ok': False, 'error': 'bad_request'}
        try:
            request = json.loads(line)
            op, token = request.get('op'), request.get('token')
        except (ValueError, AttributeError):
            return {'ok': False, 'error': 'bad_request'}
        try:
            if op == 'get':
                return {'ok': True, 'credential': broker.get(token, str(request.get('name', '')))}
            if op == 'status':
                if not broker.caller_for(token)[0]:
                    raise Refused('unauthorized')
                return {'ok': True, 'status': broker.status()}
            return {'ok': False, 'error': 'bad_request'}
        except Refused as refused:
            return {'ok': False, 'error': str(refused)}


class AlreadyServing(RuntimeError):
    """A live broker answers on the socket: a second one never takes its place."""


def socket_alive(path):
    probe = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    probe.settimeout(2)
    try:
        probe.connect(str(path))
        return True
    except OSError:
        return False
    finally:
        probe.close()


# Windows has no UnixStreamServer: no Machine serves there, but the desktop smoke's sandbox imports this.
class Server(socketserver.ThreadingMixIn, getattr(socketserver, 'UnixStreamServer', socketserver.BaseServer)):
    daemon_threads = True
    allow_reuse_address = True
    request_queue_size = 128  # many callers connecting at once wait in the backlog, not on a full queue

    def __init__(self, path, broker):
        path = Path(path)
        path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        os.chmod(path.parent, 0o700)
        if path.exists() or path.is_symlink():
            if socket_alive(path):
                raise AlreadyServing(f'another sign-in service already answers on {path.name}')
            path.unlink()  # a socket a dead broker left
        old = os.umask(0o177)
        try:
            super().__init__(str(path), Handler)
        finally:
            os.umask(old)
        self.broker = broker


def serve(broker, path=None):
    """The socket and the refresher; returns (server, threads). server.shutdown() and broker.stop.set() end them."""
    server = Server(path or runtime_socket(), broker)
    threads = [threading.Thread(target=server.serve_forever, name='broker-socket', daemon=True),
               threading.Thread(target=broker.run, name='broker-refresh', daemon=True)]
    for thread in threads:
        thread.start()
    return server, threads


class Client:
    """A caller's side: one connection kept open, `get(name)` -> the credential dict. Raises Refused."""

    def __init__(self, token, path=None, timeout=5):
        self.token, self.path, self.timeout = token, str(path or runtime_socket()), timeout
        self.sock = self.reader = None

    def _connect(self):
        self.sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.sock.settimeout(self.timeout)
        self.sock.connect(self.path)
        self.reader = self.sock.makefile('rb')

    def ask(self, request):
        for attempt in (0, 1):
            try:
                if self.sock is None:
                    self._connect()
                self.sock.sendall(json.dumps({**request, 'token': self.token}).encode() + b'\n')
                line = self.reader.readline(1_000_000)
                if not line:
                    raise ConnectionError('closed')
                answer = json.loads(line)
                break
            except (OSError, ValueError):
                self.close()
                if attempt:
                    raise Refused('unavailable') from None
        if not answer.get('ok'):
            raise Refused(answer.get('error', 'refused'))
        return answer

    def get(self, name):
        return self.ask({'op': 'get', 'name': name})['credential']

    def status(self):
        return self.ask({'op': 'status'})['status']

    def close(self):
        for part in (self.reader, self.sock):
            if part is not None:
                try:
                    part.close()
                except OSError:
                    pass
        self.sock = self.reader = None
