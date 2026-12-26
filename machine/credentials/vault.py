"""The broker's store on disk: sealed, written atomically, one writer at a time, every read audited.

Layout (one folder, 0700, owned by the service user; `folder()`):
- `vault.sealed`: every credential and caller, as one JSON document sealed with message_seal.Sealer.seal_bytes
  (SHAKE256 keystream, BLAKE2b MAC: the standard library only, as the rest of the app). A changed or damaged file
  never opens (SealError), it is never read as plain text.
- the key, never in this folder: in the OS keyring when one answers (Secret Service through secret-tool,
  message_keyring.SecretService), else 32 random bytes in a 0600 file elsewhere (`key_file()`, by default under
  ~/.local/share, apart from the vault under ~/.local/state). `vault.keyring` says which (it holds no secret).
- `vault.lock`: an flock that every writer and every refresh holds, across processes: a second broker, a CLI run and a
  handover all wait for it, so two refreshes of the same single-use token can never run at once.
- `audit.log`: one JSON line per read: when, which caller, which credential, served or refused and why. Never a value.
- `status.json`: what the dashboard and the cloud's agent may show (signed in or not, the "sign in again" line, the
  last refresh). Never a value either.

What the sealing protects against: other accounts on the computer (with the folder's modes), and a copy of the vault
folder alone (a backup, an export, a disk image of that folder) without the key. Not against a process running as the
same account, which can read the key file or ask the keyring as the service does.

Writes: the new document is sealed and opened again (verified) before it goes to disk; then a temporary file in the
same folder, flushed and fsynced, renamed over the old one, and the folder fsynced. A crash at any point leaves the old
document or the new one, never half of either and never neither. No older copy is kept."""
from __future__ import annotations

import base64
import contextlib
import json
import os
import secrets
import stat
import sys
import time
from pathlib import Path

from machine import message_keyring
from machine import message_seal
from machine import portable

VAULT, PREVIOUS, KEY, KEYRING_MARK = 'vault.sealed', 'vault.sealed.prev', 'vault.key', 'vault.keyring'
PLACE = '.local/state/the-machine/credentials'  # in the home folder
LOCK, AUDIT, STATUS = 'vault.lock', 'audit.log', 'status.json'
OPENCLAW_LOCK = 'openclaw.lock'  # held from pausing OpenClaw until it runs again: one pause at a time (handover.py)
KEYRING_KIND = 'credential-broker-key'
AUDIT_KEEP = 2 * 1024 * 1024  # bytes of audit log kept; the older half moves to audit.log.1 (one file kept)
VERSION = 1
KEYRING_LOCKED = 'The keyring is locked: the sign-in service waits for it. OpenClaw keeps its own copy meanwhile.'


class VaultError(RuntimeError):
    """The vault can't be opened or written (never says what it holds)."""


class KeyLocked(VaultError):
    """The vault's key is in a keyring that is locked or not answering now: wait, nothing is lost."""


def not_from_a_test(path, program=None, home=None):
    """`path`, unless a test found a real vault there: then it fails and nothing is read. A test run gives each file a home folder of its
    own (scripts/test.py); one started by hand has this account's, with the sign-ins of whoever works here."""
    program = sys.argv[0] if program is None else program  # `python -m unittest` puts itself there
    if (program.endswith('unittest') or Path(program).name.startswith(('test_', 'pytest', 'py.test'))) \
            and path == Path(home or _account_home()) / PLACE and (path / VAULT).exists():
        raise AssertionError(f'A test looked for its sign-ins in {path}, which holds real ones. Run it with scripts/test.py, or give its config a credential_broker_dir.')
    return path


def _account_home():
    try:
        import pwd
        return pwd.getpwuid(os.getuid()).pw_dir
    except (ImportError, KeyError):  # Windows
        return os.environ.get('USERPROFILE') or '/'


def folder(config=None):
    """Where the vault lives: `credential_broker_dir` in config.json, else ~/.local/state/the-machine/credentials."""
    own = (config or {}).get('credential_broker_dir')
    return Path(own).expanduser() if own else not_from_a_test(Path.home() / PLACE)


def key_file(config=None):
    """Where the key file is when there is no keyring: `credential_broker_key` in config.json, else
    ~/.local/share/the-machine/credential-broker.key: never in the vault's folder."""
    own = (config or {}).get('credential_broker_key')
    return Path(own).expanduser() if own else Path.home() / '.local/share/the-machine/credential-broker.key'


def write_private(path, data):
    """`data` (bytes) to `path` atomically: temp file, fsync, rename, folder fsync. Mode 0600."""
    path = Path(path)
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    temp = _temp_file(path, data)
    try:
        os.replace(temp, path)
    except BaseException:
        with contextlib.suppress(OSError):
            os.unlink(temp)
        raise
    sync_folder(path.parent)


def create_private(path, data):
    """`data` to `path` only when nothing is there yet (an exclusive create, all or nothing). False when it was."""
    path = Path(path)
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    temp = _temp_file(path, data)
    try:
        os.link(temp, path)  # fails when the path exists: two creators never both win
    except FileExistsError:
        return False
    finally:
        with contextlib.suppress(OSError):
            os.unlink(temp)
    sync_folder(path.parent)
    return True


def _temp_file(path, data):
    temp = path.with_name(f'.{path.name}.{secrets.token_hex(6)}.tmp')
    fd = os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        with os.fdopen(fd, 'wb') as out:
            out.write(data)
            out.flush()
            os.fsync(out.fileno())
    except BaseException:
        with contextlib.suppress(OSError):
            os.unlink(temp)
        raise
    return temp


def sync_folder(path):
    with contextlib.suppress(OSError):
        fd = os.open(path, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


def check_private(path):
    """Refuse a folder or file another account could read or write, or that isn't this account's own."""
    info = os.lstat(path)
    if stat.S_ISLNK(info.st_mode):
        raise VaultError(f'{Path(path).name} is a link; the vault keeps only its own files')
    if info.st_uid != os.getuid():
        raise VaultError(f'{Path(path).name} belongs to another account')
    if info.st_mode & 0o077:
        raise VaultError(f'{Path(path).name} can be read by other accounts (it must be 0600 or 0700)')


class FileKey:
    """The key in a 0600 file of this account, outside the vault's folder (key_file)."""
    where = 'file'

    def __init__(self, path):
        self.path = Path(path)

    def load(self, create):
        if not self.path.exists():
            if not create:
                raise VaultError('the vault key is missing')
            create_private(self.path, secrets.token_bytes(32))  # whoever created it first, that key is the one
        check_private(self.path)
        key = self.path.read_bytes()
        if len(key) != 32:
            raise VaultError('the vault key file is damaged')
        return key


class KeyringKey:
    """The key in the OS keyring (Secret Service), found by a random id in `vault.keyring`. Never prompts: a locked or
    missing keyring raises KeyLocked and the service waits for it."""
    where = 'keyring'

    def __init__(self, base, backend=None):
        self.mark = Path(base) / KEYRING_MARK
        self.backend = backend or message_keyring.BACKEND

    def _attributes(self, ident):
        return message_keyring.attributes(ident, KEYRING_KIND)

    def load(self, create):
        try:
            return self._load(create)
        except (message_keyring.Unavailable, OSError) as error:
            raise KeyLocked(KEYRING_LOCKED) from error

    def _load(self, create):
        mark = None
        with contextlib.suppress(OSError, ValueError):
            mark = json.loads(self.mark.read_text())
        if isinstance(mark, dict) and str(mark.get('id', '')).isalnum():
            raw = self.backend.read(self._attributes(mark['id']))
            try:
                key = base64.b64decode(raw, validate=True)
            except ValueError:
                raise VaultError('the keyring holds a damaged vault key') from None
            if len(key) != 32 or message_keyring.check_value(key) != mark.get('check'):
                raise VaultError('the keyring holds a different vault key than this one')
            return key
        if not create:
            raise VaultError('the vault key is missing')
        self.backend.ready()
        ident, key = secrets.token_hex(8), secrets.token_bytes(32)
        self.backend.store(self._attributes(ident), base64.b64encode(key))
        if base64.b64decode(self.backend.read(self._attributes(ident))) != key:  # read it back before relying on it
            raise VaultError('the keyring did not keep the vault key')
        mark = json.dumps({'id': ident, 'check': message_keyring.check_value(key)}).encode()
        if create_private(self.mark, mark):
            return key
        # another first run made its key first: that one is the vault's key, this one goes
        with contextlib.suppress(message_keyring.Unavailable, OSError):
            self.backend.clear(self._attributes(ident))
        return self._load(create=False)


def choose_key(base, key_path, prefer_keyring=True, backend=None):
    """The keyring when this vault already uses it, or when it answers now and there is no key file yet; else the
    0600 file at `key_path`. A vault that has a key file keeps it (moving the key is a separate, explicit step)."""
    base = Path(base)
    if (base / KEYRING_MARK).exists():
        return KeyringKey(base, backend)
    if Path(key_path).exists() or not prefer_keyring:
        return FileKey(key_path)
    keyring = KeyringKey(base, backend)
    try:
        (backend or message_keyring.BACKEND).ready()
        message_keyring.runtime_dir()
        keyring.load(create=True)
        return keyring
    except (message_keyring.Unavailable, VaultError, OSError, ValueError):
        return FileKey(key_path)


class Vault:
    """One broker's store. `read()` and `write(doc)` move the whole document; `locked()` is the cross-process lock."""

    def __init__(self, base, key_source, now=time.time):
        self.base = Path(base)
        self.base.mkdir(mode=0o700, parents=True, exist_ok=True)
        check_private(self.base)
        self.now = now
        self.key_source = key_source
        self._sealer = None

    @property
    def path(self):
        return self.base / VAULT

    def _seal(self, create):
        if self._sealer is None:
            self._sealer = message_seal.Sealer(self.key_source.load(create))
        return self._sealer

    @contextlib.contextmanager
    def locked(self, wait=True, name=LOCK):
        """The vault's lock (or another one in its folder, `name`), held across processes; wait=False raises
        BlockingIOError when someone else holds it."""
        with os.fdopen(os.open(self.base / name, os.O_RDWR | os.O_CREAT, 0o600), 'r+b', buffering=0) as handle:
            portable.lock(handle, blocking=wait)
            try:
                yield
            finally:
                with contextlib.suppress(OSError):
                    portable.unlock(handle)

    def exists(self):
        return self.path.exists()

    def read(self):
        """The document, or a new empty one when there is no vault yet."""
        if not self.path.exists():
            return empty()
        check_private(self.path)
        try:
            doc = json.loads(self._seal(False).open_bytes(self.path.read_bytes()))
        except message_seal.SealError:
            raise VaultError('the vault did not open: a different key or a damaged file') from None
        except ValueError:
            raise VaultError('the vault is damaged') from None
        if not isinstance(doc, dict) or doc.get('version') != VERSION:
            raise VaultError('the vault has a version this broker does not know')
        return doc

    def write(self, doc):
        """The whole document, sealed, verified, atomically. Raises VaultError (nothing changed on disk) on failure."""
        doc = {**doc, 'version': VERSION, 'written_at': int(self.now())}
        plain = json.dumps(doc, sort_keys=True).encode()
        sealer = self._seal(True)
        sealed = sealer.seal_bytes(plain)
        if sealer.open_bytes(sealed) != plain:
            raise VaultError('the vault did not seal correctly; nothing was written')
        try:
            write_private(self.path, sealed)
        except OSError as error:
            raise VaultError(f'the vault could not be written ({error.strerror or type(error).__name__})') from None
        with contextlib.suppress(FileNotFoundError):  # an older broker kept a copy here: the new vault is in place
            os.unlink(self.base / PREVIOUS)

    def audit(self, caller, name, outcome):
        """One line per read: never the value, only who asked for what and whether it was served."""
        line = json.dumps({'at': int(self.now()), 'caller': str(caller)[:64], 'credential': str(name)[:64],
                           'outcome': str(outcome)[:40]}, sort_keys=True) + '\n'
        path = self.base / AUDIT
        with contextlib.suppress(OSError):
            if path.exists() and path.stat().st_size > AUDIT_KEEP:
                os.replace(path, self.base / (AUDIT + '.1'))
            fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
            with os.fdopen(fd, 'a', encoding='utf-8') as out:
                out.write(line)

    def audit_lines(self):
        try:
            return [json.loads(line) for line in (self.base / AUDIT).read_text(encoding='utf-8').splitlines() if line]
        except (OSError, ValueError):
            return []

    def write_status(self, status):
        write_private(self.base / STATUS, json.dumps(status, sort_keys=True).encode())


def empty():
    return {'version': VERSION, 'credentials': {}, 'callers': {}, 'events': []}


def read_status(base):
    """What the broker last said of itself (no secrets), or None."""
    try:
        return json.loads((Path(base) / STATUS).read_text())
    except (OSError, ValueError):
        return None
