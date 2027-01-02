"""Google, Microsoft, Zoom, Stripe and Slack sign-ins of broker accounts, kept on this Machine only (docs/configuration.md, "Broker accounts").

A hosting control plane keeps the OAuth client and its secret, never the sign-ins themselves. A broker account's refresh
token lives here, in `mail-grants.json` next to the database (mode 600), sealed with the message key (machine/message_seal.py).
The app sends it along with each request for an access token (machine/sources/google_api.py, machine/sources/ms_graph.py); the control plane asks
Google or Microsoft with its client secret and answers with the access token (and Microsoft's rotated refresh token,
saved here), keeping neither. Disconnecting forgets a sign-in here; it is never revoked at Google or Microsoft from
here. The control plane's OAuth client is shared: the same person's other Machines (a hosted one next to one on their own
computer, a test Machine next to their main one) and other apps of that Google project sign in to the same address with
it, and Google ends the whole grant for every one of them when any one token is revoked. Forgetting the only copy
ends this Machine's access; the owner can remove the app at Google or Microsoft too.

Each disconnect leaves a receipt (`revocations.json` next to it: provider, address, when, no token), which Connections
shows under Disconnected lately once no copy is left here, one row per account (machine/names.py disconnected_rows). Older versions kept a sign-in whose revoke Google hadn't
confirmed under `revoke:<provider>:<address>`; `retry` now drops those without asking Google.

An account connected before this has its sign-in at the control plane until it is moved here; until then the app asks
without one, as before."""
from __future__ import annotations

import base64
import datetime as dt
import json
import os
from pathlib import Path
import secrets
import time

from machine import message_seal
import portable

FILE = 'mail-grants.json'
RECEIPTS = 'revocations.json'
PENDING = 'revoke:'  # from older versions: a sign-in kept only to revoke at Google again; `retry` drops it
RECEIPT_DAYS = 30
RETRY_MINUTES = 60
PROVIDERS = ('google', 'microsoft', 'zoom', 'stripe', 'slack', 'google_meet', 'google_docs', 'google_tasks', 'search_console', 'salesforce')  # Google Meet, Google Docs and Google Tasks: each its own Google sign-in. All forgotten here, none revoked there. Zoom, Stripe and Slack (connectors/zoom.py, connectors/stripe.py, machine/sources/slack_api.py): forgotten here; the owner can remove the app there
REVOKES_AT_GOOGLE = False  # the control plane's agent reads this: older versions revoked at Google, which ends the grant everywhere
GOOGLE_REMOVE = 'myaccount.google.com/permissions'
MICROSOFT_REMOVE = 'myapps.microsoft.com (work) or account.live.com/consent/Manage (personal)'


ENDED_RETRY = 3 * 3600  # seconds between tries of a sign-in that ended; signing in again reads at once (kept_after)
ENDED = ('access was revoked', 'this Machine has no sign-in')  # the broker's words for it, after which only a new sign-in helps


def ended(status, reply):
    """Whether the broker says this sign-in ended: the owner withdrew the access at Google or Microsoft, or no copy is
    left. By its words: a 401 alone can also be the broker not knowing this Machine for a moment, which passes."""
    return status == 401 and isinstance(reply, dict) and str(reply.get('error') or '').startswith(ENDED)


class GrantError(Exception):
    """The kept sign-ins can't be read or written (the message key has not arrived, or the file is damaged)."""


def _database(config):
    if not config.get('database'):
        raise GrantError('no database in the config')
    return Path(config['database']).expanduser()


def path(config):
    return _database(config).parent / FILE


def _sealer(config):
    try:
        key = message_seal.load_key(_database(config), create=True)
    except (message_seal.SealError, OSError) as error:
        raise GrantError('the message key is not here yet') from error
    return message_seal.Sealer(key)


def _name(provider, email):
    if provider not in PROVIDERS:
        raise ValueError(provider)
    return f'{provider}:{str(email).strip().lower()}'


def _read(config):
    try:
        data = json.loads(path(config).read_text())
    except FileNotFoundError:
        return {}
    except (OSError, ValueError) as error:
        raise GrantError(f'{FILE} does not open') from error
    return data if isinstance(data, dict) else {}


def _write(config, data):
    target = path(config)
    target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    fresh = target.with_name(target.name + '.new')
    fd = os.open(fresh, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'w') as handle:
        json.dump(data, handle, sort_keys=True)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(fresh, target)
    _marks.pop(target, None)  # two writes may share one file time
    if os.name != 'nt':
        fd = os.open(target.parent, os.O_RDONLY)
        try:
            os.fsync(fd)  # the handoff may only be acknowledged after its renamed file is durable
        finally:
            os.close(fd)


class _Locked:
    """Changes one at a time, across the app and the hosting agent's steps."""

    def __init__(self, config):
        self.file = path(config).with_name(FILE + '.lock')

    def __enter__(self):
        self.file.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        self.handle = open(self.file, 'a+')
        portable.lock(self.handle)
        return self

    def __exit__(self, *exc):
        self.handle.close()


def _record(config, provider, email):
    """The refresh token kept here for this sign-in, or None (not connected here, or still at the control plane)."""
    name = _name(provider, email)
    if not config.get('database'):
        return None
    sealed = _read(config).get(name)
    if not sealed:
        return None
    try:
        kept = json.loads(_sealer(config).open(base64.b64decode(sealed)))
    except (message_seal.SealError, ValueError) as error:
        raise GrantError('a kept sign-in does not open') from error
    if kept.get('for') != name:  # sealed for another sign-in: never sent for this one
        raise GrantError('a kept sign-in is for another account')
    return kept


def get(config, provider, email):
    """The refresh token kept on this Machine, or None."""
    return (_record(config, provider, email) or {}).get('token') or None


_marks = {}  # the file -> (which version of it, {a sign-in's name: its mark})


def mark(config, provider, email):
    """Which sign-in is kept here, for whoever keeps an access token made with it: another one after every sign-in (put),
    also when the provider gave the same refresh token back with more permissions, and the same one through a rotation.
    '' with none kept, None when that can't be read now. Kept per version of the file, so asking costs one stat."""
    if not config.get('database'):
        return ''
    name, file = _name(provider, email), path(config)
    try:
        stat = file.stat()
    except FileNotFoundError:
        return ''
    except OSError:
        return None
    version = (stat.st_ino, stat.st_mtime_ns, stat.st_size)
    known = _marks.get(file)
    if not known or known[0] != version:
        known = _marks[file] = (version, {})
    if name not in known[1]:
        try:
            kept = _record(config, provider, email)
        except GrantError:
            return None
        known[1][name] = str(kept.get('sign') or kept.get('at') or 'before') if kept else ''
    return known[1][name]


def current(config, provider, email, made_with):
    """Whether what was made with that sign-in (its mark) still counts: not once the owner signed in again."""
    now = mark(config, provider, email)
    return now is None or now == made_with


def handed(config, provider, email, handoff):
    """Whether this exact handoff was durably saved, including after a token rotation."""
    return bool(handoff and (_record(config, provider, email) or {}).get('handoff') == handoff)


def put(config, provider, email, token, handoff=None):
    name = _name(provider, email)
    if not isinstance(token, str) or not token or len(token) > 4096:
        raise ValueError('not a refresh token')
    sealed = base64.b64encode(_sealer(config).seal(json.dumps({'for': name, 'token': token, 'at': int(time.time()), 'sign': secrets.token_hex(8),
                                                                **({'handoff': handoff} if handoff else {})}))).decode()
    with _Locked(config):
        data = _read(config)
        data[name] = sealed
        _write(config, data)
        _receipt(config, provider, email, None)  # connected again: no longer a disconnect to show


def rotate(config, provider, email, previous, token):
    """Keep a rotated token only if the sign-in that made the request is still current.

    A slow refresh must not overwrite a later owner reconnect or resurrect a disconnected account.
    """
    with _Locked(config):
        if get(config, provider, email) != previous:
            return False
        # put uses the same file lock, so write here rather than recursively locking it.
        name = _name(provider, email)
        if not isinstance(token, str) or not token or len(token) > 4096:
            raise ValueError('not a refresh token')
        data = _read(config)
        kept = _record(config, provider, email)
        data[name] = base64.b64encode(_sealer(config).seal(json.dumps({**kept, 'token': token}))).decode()
        _write(config, data)
        return True


def has(config, provider, email):
    try:
        return bool(_read(config).get(_name(provider, email)))
    except GrantError:
        return False


def held(config):
    """(provider, email) of every sign-in kept here."""
    if not config.get('database'):
        return []
    return [tuple(name.split(':', 1)) for name in sorted(_read(config)) if not name.startswith(PENDING)]


def _kept_since(config, provider, email):
    """When this sign-in was kept here (put, in seconds since the epoch). One kept by an older version has no time:
    the file's last change stands in, which is never earlier than it was kept."""
    at = (_record(config, provider, email) or {}).get('at')
    if isinstance(at, (int, float)):
        return at
    try:
        return path(config).stat().st_mtime
    except OSError:
        return time.time()


def kept_after(config, account, since):
    """Whether this broker account was signed in again after `since` (an ISO time), as after a restart in between."""
    service = account.get('service') or 'gmail'
    own = {'gmail': ('google',), 'calendar': ('google',), 'docs': ('google', 'google_docs', 'microsoft')}.get(
        service, (service,) if service in PROVIDERS else ('microsoft',))
    try:
        when = dt.datetime.fromisoformat(since).timestamp()
        email = account.get('signin') or account.get('email')
        return path(config).stat().st_mtime > when and any(has(config, p, email) and _kept_since(config, p, email) > when for p in own)
    except (OSError, TypeError, ValueError, GrantError):
        return False


def forget(config, provider, email, revoke=True, older_than=None):
    """Forget a sign-in here. Nothing is revoked at Google or Microsoft (the module docstring says why). Returns
    'forgotten', or None when nothing was kept. revoke: a disconnect the owner sees, which leaves a receipt (False for
    internal cleanup); the name stays for the callers from before. older_than: only one kept here at least that many
    seconds, looked at under the same lock as a setup's put, so one kept just now is never forgotten."""
    name = _name(provider, email)
    outcome = None
    with _Locked(config):
        data = _read(config)
        if older_than is not None and name in data and time.time() - _kept_since(config, provider, email) < older_than:
            return None
        if name in data or PENDING + name in data:
            outcome = 'forgotten'
            data.pop(name, None)
            data.pop(PENDING + name, None)
            _write(config, data)
        if revoke and outcome:
            _receipt(config, provider, email, 'removed')
    return outcome


def _now():
    import timeutil
    return timeutil.stamp()


def _age_minutes(stamp):
    import timeutil
    try:
        return (timeutil.clock() - dt.datetime.fromisoformat(stamp)).total_seconds() / 60
    except (TypeError, ValueError):
        return 1e9


def _receipts_path(config):
    return _database(config).parent / RECEIPTS


def receipts(config):
    """The disconnects of the last RECEIPT_DAYS, newest first: [{provider, email, at, state: removed or pending}]."""
    try:
        found = json.loads(_receipts_path(config).read_text())
    except (OSError, ValueError, GrantError):
        return []
    found = [r for r in found if isinstance(r, dict) and _age_minutes(r.get('at')) < RECEIPT_DAYS * 1440] if isinstance(found, list) else []
    return sorted(found, key=lambda r: r.get('at') or '', reverse=True)


def _receipt(config, provider, email, state):
    """Called with the lock held. One receipt per sign-in: a new disconnect replaces it, a retry updates its state, and
    connecting it again (state None) drops it."""
    email = str(email).strip().lower()
    kept = [r for r in receipts(config) if (r.get('provider'), r.get('email')) != (provider, email)]
    old = next((r for r in receipts(config) if (r.get('provider'), r.get('email')) == (provider, email)), None)
    if state is None and not old:
        return
    at = old['at'] if old and state == 'removed' and old.get('state') == 'pending' else _now()
    if state:
        kept.insert(0, {'provider': provider, 'email': email, 'at': at, 'state': state, **({'confirmed_at': _now()} if state == 'removed' else {})})
    target = _receipts_path(config)
    fresh = target.with_name(target.name + '.new')
    fd = os.open(fresh, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'w') as handle:
        json.dump(kept[:100], handle)
    os.replace(fresh, target)


def retry(config, only=None, due_only=False):
    """Sign-ins older versions kept only to revoke at Google again (all, or `only` one): dropped now without asking
    Google, each receipt marked removed. Returns how many still wait: always 0."""
    if not config.get('database'):
        return 0
    try:
        pending = [n for n in _read(config) if n.startswith(PENDING) and (only is None or n == PENDING + only)]
    except GrantError:
        return 0
    if not pending:
        return 0
    with _Locked(config):
        data = _read(config)
        for name in pending:
            if data.pop(name, None) is not None:
                provider, email = name[len(PENDING):].split(':', 1)
                _receipt(config, provider, email, 'removed')
        _write(config, data)
    return 0
