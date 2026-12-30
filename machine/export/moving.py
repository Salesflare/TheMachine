"""Moving The Machine: everything it knows and how it is set up, in one archive, and back again on another computer.

An export holds everything The Machine knows and has done (machine/export/inventory.py lists it by part): the
databases (messages from every source, to-dos with their history, drafts and sends, decisions, promises, the Graph,
memories, learned preferences, skills, agent jobs), the data folder's files (attachments, photos, job folders),
config.json, connectors you built yourself, your OpenClaw workspace (AGENTS.md, USER.md, memory notes), OpenClaw's
conversations and their photos (machine/export/home.py), the agent jobs' own transcripts and who may talk to your
Telegram bot. Its manifest.json lists every part with counts and checksums, and what could not come along and why.

It is always encrypted and authenticated (AES-256-GCM, with PBKDF2), with a passphrase you pick or, without one,
an export code made for it and shown once (CODE). Import also reads older OpenSSL exports.
Keys and tokens come along only when asked (`keys=True`), and then only with a passphrase you pick; without them the
import lists what to connect again. The archive is packed straight into the encryptor, so no unencrypted archive is
written; the database copies it needs on the way sit in a private folder (700) next to the archive and are
overwritten before they are removed, as is what an import unpacks.

An import puts it all back on a fresh install and holds what was waiting (machine/export/hold.py): nothing is sent
by itself, and nothing old comes back as a new to-do.
"""
import base64
import datetime as dt
import hashlib
import io
import secrets
import json
import os
import re
import shutil
import sqlite3
import subprocess
import tarfile
import tempfile
import zipfile
from contextlib import closing
from contextlib import suppress
from contextlib import contextmanager
from pathlib import Path, PurePosixPath

from machine.export import chat_mirrors
from machine import message_seal
from machine.store import seal_all
import portable
from machine.chat_stores import telegram_store
import timeutil
from machine import openclaw_off
from machine import own_place
from machine.config import STAYS_HERE, proxy_key_path
from machine.model_usage import node_bin
from machine.export import hold as moved
from machine.export import home as elsewhere
from machine.export import inventory


FORMAT = 4  # 3: chat mirrors' mirror_keys; 4: authenticated archive envelope
APP = Path(__file__).resolve().parents[2]
PASSPHRASE_ENV = 'THE_MACHINE_EXPORT_PASSPHRASE'
MIN_PASSPHRASE = 10
# An export code: 36 characters that can't be mistaken for one another (no 0/O, 1/I/L), about 178 bits, in groups of 4
CODE = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789'
CODE_LENGTH, LEGACY_CODE_LENGTH = 36, 20
WRONG_PASSPHRASE = 'Wrong export code or passphrase, or the file is damaged'
# OpenSSL for older full exports and the separate knowledge export.
OPENSSL = ['openssl', 'enc', '-aes-256-cbc', '-pbkdf2', '-iter', '600000', '-md', 'sha256']
# Workspace parts that are not yours to move: the app itself (git's bookkeeping is in REBUILDABLE)
WORKSPACE_SKIP = {'tools'}
SKIP_SUFFIXES = ('.bak', '.lock', '.tmp', '-wal', '-shm', '-journal')
# Files in the data folder that are keys even when config.json does not point at them
SECRET_NAMES = {'network-keys.json', 'learnings-keys.json', 'owner-token', 'api-token', 'vapid.json', 'gog-password', 'browser-logins.sealed', 'browser-logins.enc',
                'browser-logins.key', 'browser-logins.v2.sealed', 'browser-logins.v2.enc', 'session.sealed', 'fleet-token',
                # private keys and the sign-in files of ssh, curl, git and PostgreSQL, wherever they sit
                'id_rsa', 'id_dsa', 'id_ecdsa', 'id_ed25519', '.netrc', '.pgpass', '.git-credentials'}
# A file kept in a folder by that name: the sign-ins of AWS, Docker and Kubernetes
SECRET_IN_FOLDER = {('.aws', 'credentials'), ('.docker', 'config.json'), ('.kube', 'config')}
# A Telegram session, a store's own key, private keys and certificates, a password vault, a VPN profile
SECRET_SUFFIXES = ('.key', '.pem', '.sealed', '.p12', '.pfx', '.ppk', '.jks', '.kdbx', '.ovpn')
# A backup-style last ending (server.pem.old, tls.key.bak2, vault.sealed.1): the ending before it says what the file is
BACKUP_ENDING = re.compile(r'^\.(?:old|bak\d*|prev|orig|\d+)$')
# .env and its variants are keys (.env.local, app.env.production); the templates checked into projects are not
ENV_TEMPLATES = {'.env.example', '.env.sample'}
ENV_VARIANTS = {'.local', '.production', '.prod', '.development', '.dev', '.staging', '.test'}
# Folders that only hold keys (a copied gog keyring, OpenClaw's credentials), and copies of OpenClaw's own settings
SECRET_DIRS = {'keyring', 'credentials', '.ssh', '.gnupg', 'signal-keys'}
SECRET_FILE = re.compile(r'^openclaw.*\.json$')
# A key in a form nothing else takes, in any file: a private key spelled out (PEM), a token with a provider's own prefix,
# a private key or AWS secret with its value, an env-style NAME_KEY=value line or a YAML api_key: whose value looks real,
# a JSON access_token, refresh_token, api_key, apiKey, botToken, client_secret or password with a long value (also inside
# an escaped JSON string, as transcripts keep them), an Authorization: Bearer
# A real value: it has a digit, and is not a sample (POSTGRES_PASSWORD=postgres, API_KEY=your_api_key_here, changeme1)
REAL_VALUE = rb'(?![$<{])(?=[^\s"\'\\]*[0-9])(?!(?i:your[_-]|example|sample|changeme|placeholder|dummy|xxxx))'
KEY_SHAPED = re.compile(
    rb'-----BEGIN [A-Z ]*PRIVATE KEY-----'
    rb'|\b(?:gh[oprsu]_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{22,}|sk-ant-[A-Za-z0-9_\-]{20,}|sk-(?=[A-Za-z0-9_\-]*[0-9])[A-Za-z0-9_\-]{20,}'
    rb'|[sr]k_live_[A-Za-z0-9]{20,}|AIza[0-9A-Za-z_\-]{35}|[0-9]{8,10}:AA[A-Za-z0-9_\-]{33}|xapp-[A-Za-z0-9\-]{20,}|hf_[A-Za-z0-9]{30,}'
    rb'|xox[abp]-[A-Za-z0-9\-]{10,}|AKIA[0-9A-Z]{16}\b|ntn_[A-Za-z0-9]{20,}|glpat-[A-Za-z0-9_\-]{20,})'
    rb'|(?i:private[_-]?key|aws_secret_access_key)\\?["\']?\s*[:=]\s*\\?["\']?[A-Za-z0-9_\-./+]{20,}'
    rb'|(?:^|\\n|[\s"\'])(?:export[ \t]+)?[A-Z][A-Z0-9_]*(?:KEY|TOKEN|SECRET|PASSWORD|PASSWD)[A-Z0-9_]*=' + REAL_VALUE + rb'[^\s"\'\\]{8,}'
    rb'|(?:^|\\n)[ \t]*api_key:[ \t]*["\']?' + REAL_VALUE + rb'[A-Za-z0-9_\-./+]{12,}'
    rb'|\\?"(?:access_token|refresh_token|api_key|apiKey|botToken|client_secret|password)\\?"\s*:\s*\\?"[^"\\\s]{12,}\\?"'
    rb'|(?i:authorization)\\?["\']?\s*[:=]\s*\\?["\']?(?i:bearer)[ \t]+[A-Za-z0-9_\-.=+/]{20,}', re.MULTILINE)
# A small text file that spells out a token, key or password is a key too, whatever its name (a saved API answer, say).
# Not a token in a link (an unsubscribe link's ?token=): the name must not follow a ? or &.
TOKEN_LIKE = re.compile(
    rb'(?<![\w?&\-])[A-Za-z0-9_\-]*(?:token|api[_-]?key|secret|password|bearer|private[_-]?key|aws_secret_access_key)'
    rb'["\']?\s*[:=]\s*["\']?[A-Za-z0-9_\-./+]{20,}'
    # .netrc's password <token>: after a machine on its line, alone on a line when it is not a plain word, or token-long
    rb'|^[ \t]*(?:machine|default)\b[^\n]*\bpassword[ \t]+\S+'
    rb'|^[ \t]*password[ \t]+(?=\S*[^A-Za-z\s])\S{6,}[ \t]*$'
    rb'|\bpassword[ \t]+[A-Za-z0-9_\-./+]{20,}', re.IGNORECASE | re.MULTILINE)
SCAN_SUFFIXES = ('.json', '.jsonl', '.txt', '.md', '.env', '.yaml', '.yml', '.log', '.ini', '.conf', '.toml', '.sh', '.py', '')
# Transcripts and logs quote links, code and mail all day: only KEY_SHAPED counts there
KEY_SHAPED_ONLY = ('.jsonl', '.log')
SCAN_LIMIT = 1_000_000  # a bigger file is read at its start and end, this much of each
# Older copies of a database or a file kept by hand or before a change (events.sqlite.bak-20261020,
# events-before-port-20261116.sqlite): not needed to move. The one pattern the nightly rotation shares.
COPY_NAME = inventory.COPY_NAME
COPIES = 'older copies (.bak, made before a change)'
# Folders any computer rebuilds by itself (installed packages, caches, git's own history): left out wherever they sit
REBUILDABLE = {'.git', 'node_modules', '.venv', '.venvs', 'venv', '__pycache__', '.cache', '.pytest_cache', '.mypy_cache',
               '.ruff_cache', '.tox', 'signal-cli'}
# Tokens that only work for a hosted server; they are never exported
HOSTED_ONLY = {'google-broker', 'microsoft-broker', 'zoom-broker', 'google_meet-broker', 'google_docs-broker', 'google_tasks-broker', 'search_console-broker'}
# Settings a hosted server added that mean nothing elsewhere
HOSTED_KEYS = ('google_broker', 'microsoft_broker', 'zoom_broker', 'google_meet_broker', 'google_docs_broker', 'google_tasks_broker', 'search_console_broker',
               'salesforce_broker', 'manage_url', 'needs_you_file')


class MoveError(Exception):
    pass


def _workspace(path=None):
    return Path(path or os.environ.get('OPENCLAW_WORKSPACE') or Path.home() / '.openclaw/workspace').expanduser()


def home_root(openclaw_home=None, home=None):
    """The home folder an export reads (and an import writes) the send logs and agent transcripts in: given, else the
    folder OpenClaw's sits in (the home folder, or a test's own folder)."""
    return Path(home).expanduser() if home else _openclaw_home(openclaw_home).parent


def _openclaw_home(path=None):
    return Path(path or os.environ.get('OPENCLAW_HOME') or Path.home() / '.openclaw').expanduser()


def _size(root):
    total = 0
    for base, _, names in os.walk(root):
        for name in names:
            try:
                total += os.lstat(os.path.join(base, name)).st_size
            except OSError:
                pass
    return total


def _files(root, skip_top=(), left_out=None, live=None, unreadable=None):
    """The files under root worth moving. Folders any computer rebuilds (REBUILDABLE) and hand-made copies stay out;
    left_out, when given, counts their bytes by name so the export can say what it skipped. `live`: root is the data
    folder and this its main database: database files in a folder of copies stay out too (inventory.is_copy), and
    the main database always comes, whatever its name. `unreadable`, when given, collects the folders that could not
    be opened."""
    found = []

    def closed(error):
        if unreadable is not None and isinstance(error, PermissionError):
            unreadable.append(str(error.filename))
    for base, dirs, names in os.walk(root, onerror=closed):
        here = Path(base)
        for name in list(dirs):
            path = here / name
            if (here == root and name in skip_top) or path.is_symlink():
                dirs.remove(name)
            elif name in REBUILDABLE:
                dirs.remove(name)
                if left_out is not None:
                    left_out[name] = left_out.get(name, 0) + _size(path)
        for name in names:
            path = here / name
            if path.is_symlink() or not path.is_file() or name.endswith(SKIP_SUFFIXES):
                continue
            copy = (inventory.is_copy(path.relative_to(root)) and path.resolve() != live.resolve()) if live else COPY_NAME.search(name)
            if copy:
                if left_out is not None:
                    with suppress(FileNotFoundError):  # gone just now
                        left_out[COPIES] = left_out.get(COPIES, 0) + path.stat().st_size
                continue
            found.append((path, path.relative_to(root)))
    return sorted(found)


def is_db(path):
    return path.suffix in ('.sqlite', '.db')


def _secret_place(path, relative):
    """A key by where it sits or its name."""
    name = path.name
    return bool(name in SECRET_NAMES or SECRET_FILE.match(name) or (path.parent.name, name) in SECRET_IN_FOLDER or _key_ending(name) or SECRET_DIRS & set(relative.parts[:-1]))


def holds_key(name, data):
    """The same for a file at hand, not on disk (machine/experiments/build.py): in any kind of file a key in a form nothing else takes
    counts, and in a settings or text file what looks like one."""
    path = PurePosixPath(name)
    return _secret_place(path, path) or bool(KEY_SHAPED.search(data) or path.suffix.lower() in SCAN_SUFFIXES and TOKEN_LIKE.search(data))


def _secretish(path, relative):
    """A key by where it sits, its name, or what it says, even when config.json does not point at it."""
    if _secret_place(path, relative):
        return True
    if path.suffix.lower() not in SCAN_SUFFIXES:
        return False
    shapes = (KEY_SHAPED,) if path.suffix.lower() in KEY_SHAPED_ONLY else (KEY_SHAPED, TOKEN_LIKE)
    try:
        with open(path, 'rb') as handle:
            head = handle.read(SCAN_LIMIT)
            size = os.fstat(handle.fileno()).st_size
            if size > 2 * SCAN_LIMIT:  # a big one: its start and its end
                handle.seek(size - SCAN_LIMIT)
            tail = handle.read(SCAN_LIMIT) if size > SCAN_LIMIT else b''
        joined = head[-4096:] if size <= 2 * SCAN_LIMIT else b''  # a line across the seam, when the two meet
        return any(shape.search(head) or (tail and shape.search(joined + tail)) for shape in shapes)
    except OSError:
        return False


def _key_ending(name):
    """A key by its ending: the last one, or the one before a backup-style last one (server.pem.old, not my.key.notes.md)."""
    lower = name.lower()
    if lower == '.env' or lower.startswith('.env.'):
        return lower not in ENV_TEMPLATES
    if lower in SECRET_SUFFIXES:  # a name that is only an ending (.pem)
        return True
    ends = Path(lower).suffixes
    if ends and BACKUP_ENDING.match(ends[-1]):
        ends = ends[:-1]
    if len(ends) > 1 and ends[-2] == '.env' and ends[-1] in ENV_VARIANTS:
        return True
    return bool(ends) and ends[-1] in ('.env', *SECRET_SUFFIXES)


def _mirror_stores(items, config):
    """A chat mirror's database (Telegram or Signal), wherever a root found it (its `store` may sit in the workspace),
    told apart by chat_mirrors.is_mirror_db: an ordinary file becomes 'store-db', copied through SQLite like every
    database (chat_mirrors.scrubbed_copy), never byte for byte; its -wal, -shm and -journal stay out (the SQLite copy
    holds what they had)."""
    found = {path.resolve() for kind, path, _ in items if kind != 'openclaw-db' and chat_mirrors.is_mirror_db(path, config)}
    out = []
    for kind, path, name in items:
        if any(path.name == base.name + end and path.parent.resolve() == base.parent for base in found for end in ('-wal', '-shm', '-journal')):
            continue
        out.append(('store-db' if kind == 'file' and path.resolve() in found else kind, path, name))
    return out


CONFIGS = ('config/config.json', 'secrets/openclaw/openclaw.json')  # an export without one is no export


def reachable(kind, path, entry, unreadable):
    """Whether a planned file can still be read. Minutes can pass between listing the files and packing them, so an
    ordinary file that is gone by now is skipped; one this computer won't let us read is added to `unreadable`, by its
    name in the archive. A database or a config file always has to come: reading it fails as it did."""
    if kind in ('db', 'openclaw-db', 'store-db') or (kind == 'secret' and is_db(path)) or entry in CONFIGS:
        return True
    try:
        with open(path, 'rb'):
            return True
    except FileNotFoundError:
        return False
    except OSError:
        unreadable.append(entry.removeprefix('secrets/'))
        return False


def plan(config_path, workspace=None, openclaw_home=None, left_out=None, home=None, unreadable=None):
    """What an export holds: [(kind, source path, name in the archive)]. kind is db, file, secret, store-db (a Telegram
    mirror's database outside the data folder, _mirror_stores) or openclaw-db (an OpenClaw database, its sign-in tables
    emptied without keys). left_out, when given, collects the bytes of what was
    skipped as rebuildable, and unreadable the folders that could not be opened (see _files)."""
    config_path = Path(config_path).expanduser()
    config = json.loads(config_path.read_text())
    data = config_path.parent
    keys = {Path(p).expanduser().resolve() for name, p in (config.get('credentials') or {}).items() if name not in HOSTED_ONLY}
    from machine.fleet.network import keys_path
    network_key = keys_path(config)
    if network_key:
        keys.add(network_key.resolve())
    hosted = {Path(p).expanduser().resolve() for name, p in (config.get('credentials') or {}).items() if name in HOSTED_ONLY}
    items = [('file', config_path, 'config/config.json')]
    main = Path(config.get('database') or data / 'events.sqlite').expanduser()
    for path, relative in _files(data, inventory.DATA_STAYS, left_out=left_out, live=main, unreadable=unreadable):
        resolved = path.resolve()
        # the message key sealed with the recovery key opens nothing after an import (it seals with a key of its own):
        # the built-in backup carries it apart (machine/backup/core.py)
        if path == config_path or resolved in hosted or path.name in ('machine-token', message_seal.KEY_NAME, message_seal.KEYRING_NAME, message_seal.KEY_NAME + '.moving',
                                                                      message_seal.RECOVERY_NAME):
            continue
        # a key first, whatever its type: signal-cli keeps a linked device's keys in a database (signal-keys/account.db)
        # ai/ is what openclaw.json and its keys are elsewhere (machine/own_place.py): only in an export with keys
        if resolved in keys or relative.parts[0] == own_place.AI or _secretish(path, relative):
            items.append(('secret', path, f'secrets/data/{relative}'))
        elif is_db(path):
            items.append(('db', path, f'data/{relative}'))
        else:
            items.append(('file', path, f'data/{relative}'))
    for path in keys - {p.resolve() for _, p, _ in items}:  # keys kept outside the data folder
        if path.is_file():
            # the Network keys get their own place, so they can't clash with a credential of the same name
            items.append(('secret', path, f'secrets/network/{path.name}' if network_key and path == network_key.resolve()
                          else f'secrets/elsewhere/{path.name}'))
    space = _workspace(workspace)
    if space.is_dir():
        for path, relative in _files(space, WORKSPACE_SKIP, left_out, unreadable=unreadable):
            if path.resolve() in hosted or path.name == 'machine-token':
                continue
            secret = path.resolve() in keys or _secretish(path, relative)
            items.append(('secret' if secret else 'file', path,
                          f'{"secrets/" if secret else ""}workspace/{relative}'))
    items += [('file', path, f'connectors/{path.relative_to(APP)}') for path in own_connectors()]
    home, home_dir = _openclaw_home(openclaw_home), home_root(openclaw_home, home)
    if (home / 'openclaw.json').is_file():
        items.append(('secret', home / 'openclaw.json', 'secrets/openclaw/openclaw.json'))
    if (home / 'credentials').is_dir():
        items += [('secret', path, f'secrets/openclaw/credentials/{relative}') for path, relative in _files(home / 'credentials')]
    for kind, path, entry in elsewhere.items(home, home_dir, main, config, left_out):
        if kind == 'file' and _secretish(path, Path(entry)):  # a skill's .env, a token in a saved fix: a key too
            kind, entry = 'secret', f'secrets/{entry}'
        items.append((kind, path, entry))
    items = _mirror_stores(items, config)
    # A configured credential can be reached through more than one root. Prefer the workspace's
    # restorable location, but never downgrade a known secret to an ordinary file.
    # Your own Caddy's key stays on this Machine, whichever root would carry it
    own = {proxy_key_path(config).resolve()} if config.get('database') else set()
    unique = {}
    for kind, path, name in items:
        if path.resolve() in own or path.name in STAYS_HERE:
            continue
        previous = unique.get(path.resolve())
        if previous is None or kind == 'secret' or name.startswith(('workspace/', 'secrets/workspace/')):
            unique[path.resolve()] = (kind, path, name)
    return [item for path, item in unique.items() if not ob_store_file(path)]


def ob_store_file(path):
    """Whether a file is Obsidian Headless's own (its sign-in, vault keys or sync state), which never leaves, wherever it
    is: in its store now, in any obsidian-headless folder (XDG_CONFIG_HOME was another at setup, or puts it in the data
    folder or the workspace), its auth_token, or a vault's config.json with its keys and what sits beside it
    (inventory.NOT_EXPORTED_HOME)."""
    from machine.sources.obsidian_local import ob_home
    path = Path(path).resolve()
    if path.is_relative_to(ob_home().resolve()) or path.name == 'auth_token':
        return True
    if any(part.lower() in ('obsidian-headless', '.obsidian-headless') for part in path.parts):
        return True
    try:
        setup = json.loads((path.parent / 'config.json').read_text()) if path.parent.parent.name == 'sync' else None
    except (OSError, ValueError):
        setup = None
    return isinstance(setup, dict) and bool({'encryptionKey', 'encryptionSalt'} & setup.keys())


def own_connectors():
    """Connectors built here that the app's own repository doesn't have."""
    try:
        listed = subprocess.run(['git', '-C', str(APP), 'ls-files', '--others', '--exclude-standard', '--', 'connectors',
                                 'tests/test_connector_*.py', 'test_connector_*.py'], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return []
    return [APP / line for line in listed.stdout.splitlines()
            if line.endswith('.py') and '__pycache__' not in line and (APP / line).is_file()]


def telegram(openclaw_home=None):
    """Who may talk to the bot, without the bot's token: enough to recognize you again after a move."""
    try:
        config = json.loads((_openclaw_home(openclaw_home) / 'openclaw.json').read_text())
    except (OSError, ValueError):
        return None
    allowed = (config.get('commands') or {}).get('ownerAllowFrom') or []
    channel = (config.get('channels') or {}).get('telegram') or {}
    return {'enabled': bool(channel.get('enabled')), 'owner_allow_from': allowed} if channel or allowed else None


def network_identity(config):
    """Whether this Machine has keys on The Machine Network (network-keys.json): they are its identity there."""
    from machine.fleet.network import keys_path
    found = keys_path(config)
    return bool(found and found.is_file())


def ai_there(config, openclaw_home=None):
    """(the model in use, the names of the tool servers), without any key: where each is written on this Machine."""
    def read(path):
        try:
            found = json.loads(Path(path).expanduser().read_text(encoding='utf-8'))
            return found if isinstance(found, dict) else {}
        except (OSError, ValueError):
            return {}
    own = openclaw_off.ours(config) and (openclaw_off.ai(config) or {}).get('openclaw_config')
    theirs = _openclaw_home(openclaw_home) / 'openclaw.json'
    model = ((read(own or theirs).get('agents') or {}).get('defaults') or {}).get('model')
    model = model.get('primary') if isinstance(model, dict) else model
    servers = (read(own if openclaw_off.never(config) and own else theirs).get('mcp') or {}).get('servers')
    return model if isinstance(model, str) else '', sorted(map(str, servers)) if isinstance(servers, dict) else []


def reconnect(config, secrets, openclaw_home=None):
    """What has to be connected again after an import, in plain words."""
    out = []
    for account in config.get('accounts') or []:
        service = account.get('service', 'gmail')
        if account.get('transport') == 'broker' and service in ('outlook', 'outlook_calendar'):
            out.append(f'{account["id"]}: sign in to Microsoft again (hosted Microsoft access does not move along): assistant connect '
                       + service)
        elif account.get('transport') == 'broker':
            out.append(f'{account["id"]}: sign in to Google again (hosted Google access does not move along)')
        elif not secrets and account.get('credential'):
            out.append(f'{account["id"]}: its {service} key or token')
    model, servers = ai_there(config, openclaw_home)
    out.append(f'your model{model and f" ({model})"}: sign in to ChatGPT or your Claude plan again, or paste your API key'
               + (f'; then your tool servers: {", ".join(servers)}' if servers else ''))
    if not secrets:
        out.append('Telegram: your bot token (the people allowed to talk to it are kept)')
    if not secrets and network_identity(config):
        out.append('The Machine Network: a new Network identity will be made; your teammates and friends see a '
                   'key-change notice once')
    return out


def estimate(config_path, secrets=False, workspace=None, openclaw_home=None, home=None):
    left_out = {}
    items = [i for i in plan(config_path, workspace, openclaw_home, left_out, home) if secrets or i[0] != 'secret']
    return {'files': len(items), 'bytes': sum(path.stat().st_size for _, path, _ in items), 'left_out': left_out}


class _Hashing:
    """A file read into the archive, hashed on the way: one pass over it."""

    def __init__(self, handle):
        self.handle, self.sha = handle, hashlib.sha256()

    def read(self, size=-1):
        data = self.handle.read(size)
        self.sha.update(data)
        return data


def _add_file(archive, path, entry):
    """Add one file and return its sha256."""
    info = archive.gettarinfo(str(path), entry)
    with open(path, 'rb') as handle:
        reader = _Hashing(handle)
        archive.addfile(info, reader)
    return reader.sha.hexdigest()


def _tables(path, name):
    """{'<db>/<table>': {'part', 'rows', 'sha256'}} of an (opened) database copy."""
    out = {}
    with closing(sqlite3.connect(f'file:{path}?mode=ro', uri=True)) as db:
        for table, virtual in inventory.tables(db):
            if virtual:
                continue
            rows, sha = inventory.digest(db, table)
            out[f'{name}/{table}'] = {'part': inventory.part_of(table), 'rows': rows, 'sha256': sha}
    return out


def parts(files, tables):
    """The manifest's parts: {part: {'label', 'files', 'bytes', 'tables', 'rows'}}."""
    out = {key: {'label': label, 'files': 0, 'bytes': 0, 'tables': 0, 'rows': 0} for key, label in inventory.PARTS.items()}
    out['other'] = {'label': 'Other', 'files': 0, 'bytes': 0, 'tables': 0, 'rows': 0}
    for entry, found in files.items():
        part = 'settings' if entry.startswith('secrets/') else inventory.file_part(entry)
        out[part]['files'] += 1
        out[part]['bytes'] += found['bytes']
    for found in tables.values():
        out[found['part']]['tables'] += 1
        out[found['part']]['rows'] += found['rows']
    return {k: v for k, v in out.items() if v['files'] or v['tables']}


KEPT_BACK_LISTED = 200  # files a keyless export leaves out, listed one by one up to this many


UNREADABLE = "it could not be read on this computer"
BROWSING = "Browser history"


def browsing_accounts(config):
    return [a['id'] for a in config.get('accounts') or [] if a.get('service') == 'browser' and a.get('id')]


def _without_browsing(copy, config):
    """Leave out the Browser history source's stored and waiting rows and browser pairings; the copy is vacuumed.
    The owner's transcripts travel separately. A new Machine pairs its browsers anew."""
    from machine.sources import browser_history
    from machine.store import events as event_store
    with closing(sqlite3.connect(copy)) as db:
        with db:
            browser_history.forget_waiting(db)
            if not event_store.forget_copied(db, browser_history.KINDS, browsing_accounts(config)):
                return
            message_seal.rebuild_search(db)  # its index keeps a deleted row's words until made anew
        db.execute('VACUUM')


def not_exported(config, keys, emptied, kept_back=(), unreadable=()):
    """What this export could not take, and why: inventory.NOT_EXPORTED as true for this install, each file without
    keys left out as a key or token (`kept_back`: their names in the archive), each file or folder that could not be
    read (`unreadable`), and Browser history."""
    services = {a.get('service') for a in config.get('accounts') or []}
    brokered = any(a.get('transport') == 'broker' for a in config.get('accounts') or [])
    out = []
    for item in inventory.NOT_EXPORTED:
        what = item['what']
        if what.startswith('Sign-ins to Google') and not brokered:
            continue
        if what.startswith("WhatsApp") and 'whatsapp' not in services:
            continue
        if keys and (what.startswith('Telegram, Slack') or what.startswith('The Machine Network')):
            continue
        out.append(dict(item))
    if browsing_accounts(config):
        out.append({'what': BROWSING, 'why': 'Shared visits, searches, and browser pairings stay on this Machine.',
                    'after': 'Connect the browser extension to the new Machine'})
    if emptied:
        out.append({'what': "Your AI's own sign-ins", 'why': 'kept out without keys: ' + ', '.join(sorted(set(emptied))),
                    'after': "The new install's own sign-ins are kept"})
    out += [{'what': f'~/{path}', 'why': why, 'after': ''} for path, why in inventory.NOT_EXPORTED_HOME
            if not (keys and path == '.openclaw/credentials')]
    kept_back = sorted(name.removeprefix('secrets/') for name in kept_back)
    out += [{'what': name, 'why': 'a key or token: it comes along only when you include keys', 'after': ''}
            for name in kept_back[:KEPT_BACK_LISTED]]
    if len(kept_back) > KEPT_BACK_LISTED:
        out.append({'what': 'More keys and tokens', 'why': 'a key or token: it comes along only when you include keys', 'after': '',
                    'count': len(kept_back) - KEPT_BACK_LISTED})  # the files this one line stands for
    unreadable = sorted(unreadable)
    out += [{'what': name, 'why': UNREADABLE, 'after': ''} for name in unreadable[:KEPT_BACK_LISTED]]
    if len(unreadable) > KEPT_BACK_LISTED:
        out.append({'what': 'More files', 'why': UNREADABLE, 'after': '', 'count': len(unreadable) - KEPT_BACK_LISTED})
    return out


def _add_bytes(archive, name, data):
    info = tarfile.TarInfo(name)
    info.size, info.mode, info.mtime = len(data), 0o600, int(timeutil.clock(None).timestamp())
    archive.addfile(info, io.BytesIO(data))


def new_code():
    """A fresh export code, in groups of four."""
    return _group_code(''.join(secrets.choice(CODE) for _ in range(CODE_LENGTH)))


def _group_code(raw):
    return '-'.join(raw[i:i + 4] for i in range(0, len(raw), 4))


def _code_form(text):
    """What was typed, as an export code is written (upper case, groups of 4), or None when it can't be one."""
    raw = re.sub(r'[\s-]', '', text or '').upper()
    if len(raw) not in (CODE_LENGTH, LEGACY_CODE_LENGTH) or any(c not in CODE for c in raw):
        return None
    return _group_code(raw)


def _archive_process(mode, passphrase, node, *, stdin, stdout):
    try:
        return subprocess.Popen([shutil.which(node) or 'node', str(APP / 'machine/export/archive-seal.mjs'), mode],
                                env={**os.environ, PASSPHRASE_ENV: passphrase}, stdin=stdin, stdout=stdout,
                                stderr=subprocess.DEVNULL)
    except FileNotFoundError:
        raise MoveError('Node.js is needed to encrypt or open this export; install it and try again') from None


def export(config_path, out_dir, passphrase=None, workspace=None, openclaw_home=None, source='local', now=None, keys=False,
           home=None):
    """Write the encrypted archive (name ends in .tar.gz.enc) into out_dir and return (path, manifest). Without a
    passphrase an export code is made and returned as manifest['code'] (never written into the archive): show it,
    the import needs it. Keys and tokens come along only when `keys` is true, and then only with a passphrase.
    The Browser history source rows and pairings are left out (_without_browsing)."""
    if passphrase is not None and len(passphrase) < MIN_PASSPHRASE:
        raise MoveError(f'Pick a passphrase of at least {MIN_PASSPHRASE} characters')
    if keys and passphrase is None:
        raise MoveError('Keys and tokens come along only with a passphrase you pick')
    config_path = Path(config_path).expanduser()
    config = json.loads(config_path.read_text())
    secrets_too = bool(keys)
    code = None if passphrase is not None else new_code()
    left_out, unreadable = {}, []
    planned = plan(config_path, workspace, openclaw_home, left_out, home, unreadable)
    items = [i for i in planned if secrets_too or i[0] != 'secret']
    kept_back = [] if secrets_too else [entry for kind, _, entry in planned if kind == 'secret']
    now = now or timeutil.clock()
    manifest = {'format': FORMAT, 'created_at': now.isoformat(timespec='seconds'), 'source': source,
                **_folders('data_dir', config_path.parent), **_folders('workspace_dir', _workspace(workspace)),
                'includes_keys': secrets_too,
                'telegram': telegram(openclaw_home), 'reconnect': reconnect(config, secrets_too, openclaw_home), 'model': ai_there(config, openclaw_home)[0], 'left_out': left_out,
                'network_identity': ('kept' if secrets_too else 'new') if network_identity(config) else None}
    out_dir = Path(out_dir)
    out_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
    name = f'the-machine-export-{now:%Y-%m-%d}.tar.gz.enc'
    work = Path(portable.private_dir(out_dir, '.the-machine-export-'))
    files, tables, emptied, versions, mirror_keys = {}, {}, [], {}, {}
    try:
        sealed = work / name
        with sealed.open('wb') as output:
            proc = _archive_process('seal', passphrase or code, node_bin(config), stdin=subprocess.PIPE, stdout=output)
        try:
            with tarfile.open(fileobj=proc.stdin, mode='w|gz', compresslevel=6) as archive:  # 9, the default, takes three times as long for 1% less
                _add_bytes(archive, 'README.txt', readme(manifest).encode())
                for kind, path, entry in items:
                    if not reachable(kind, path, entry, unreadable):
                        continue
                    database = kind in ('db', 'openclaw-db', 'store-db') or (kind == 'secret' and is_db(path))
                    moved = None if database else _moved_sealed_file(path, entry, config, mirror_keys)
                    if moved is not None:  # a mirror's session, sealed with the move's key
                        _add_bytes(archive, entry, moved)
                        files[entry] = {'bytes': len(moved), 'sha256': hashlib.sha256(moved).hexdigest()}
                        continue
                    if not database and message_seal.is_sealed_file(path):  # an email attachment kept sealed (machine/sources/mail_attachments.py)
                        data = _open_file(path, config)
                        _add_bytes(archive, entry, data)
                        files[entry] = {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
                        continue
                    if not database:
                        size = path.stat().st_size
                        files[entry] = {'bytes': size, 'sha256': _add_file(archive, path, entry)}
                        continue
                    copy = work / 'copy.sqlite'
                    try:
                        if kind == 'openclaw-db':
                            emptied += elsewhere.copy_db(path, copy, secrets_too)
                        else:
                            chat_mirrors.scrubbed_copy(path, copy)  # consistent while the service writes; no group asks
                            _moved_mirror(path, copy, entry, config, mirror_keys)
                        if kind == 'db':  # a key's database (signal-keys/) goes as it is
                            _open_messages(copy, path)
                            _without_browsing(copy, config)
                            tables.update(_tables(copy, str(Path(entry).relative_to('data'))))
                            with closing(sqlite3.connect(copy)) as db:  # its schema version (machine/store/schema_version.py)
                                versions[str(Path(entry).relative_to('data'))] = db.execute('PRAGMA user_version').fetchone()[0]
                        files[entry] = {'bytes': copy.stat().st_size, 'sha256': _add_file(archive, copy, entry)}
                    finally:
                        portable.shred(copy)
                manifest.update(files=files, tables=tables, schema_versions=versions, parts=parts(files, tables),
                                not_exported=not_exported(config, secrets_too, emptied, kept_back, unreadable))
                inside = {**manifest, 'mirror_keys': mirror_keys} if mirror_keys else manifest  # never shown, never outside
                _add_bytes(archive, 'manifest.json', json.dumps(inside, indent=2).encode())  # last: it has the checksums
            proc.stdin.close()
            if proc.wait(timeout=600):
                raise MoveError('Could not encrypt the export')
        except BaseException:
            proc.kill()
            proc.wait()
            try:
                proc.stdin.close()
            except OSError:  # the encryptor is gone: what was still buffered for it is dropped
                pass
            raise
        os.chmod(sealed, 0o600)
        target = out_dir / name
        os.replace(sealed, target)
    finally:
        portable.shred_tree(work)
    return target, ({**manifest, 'code': code} if code else manifest)


def _mirror_sealer(module, path, config):
    """The sealer a chat mirror's store in `path`'s folder seals with on this Machine, None when it has no key (it never
    sealed anything)."""
    database = config.get('database')
    return module.sealer(path.parent, database and Path(database).expanduser(), create=False)


def _moved_mirror(path, copy, entry, config, keys):
    """A chat mirror's database in an export (its copy): sealed again with the move's key (chat_mirrors), as no
    export carries the message key its own derives from."""
    module = chat_mirrors.store_of(path, config)
    old = module and _mirror_sealer(module, path, config)
    if old:
        chat_mirrors.rekey_db(copy, module, old, chat_mirrors.move_key(keys, chat_mirrors.key_folder(entry), module))


def _moved_sealed_file(path, entry, config, keys):
    """A chat mirror's sealed file (its session) as an export holds it, sealed with the move's key; None for any
    other file."""
    module = next((m for m in chat_mirrors.STORES if path.name in m.SEALED_FILES), None)
    old = module and _mirror_sealer(module, path, config)
    if not old:
        return None
    new = chat_mirrors.move_key(keys, chat_mirrors.key_folder(entry), module)
    return chat_mirrors._reseal(path.read_bytes(), old, new)


def _open_messages(copy, original):
    """An export holds message contents in the clear (it is the owner's), so it opens anywhere without their key."""
    key = message_seal.load_key(original)
    with closing(sqlite3.connect(copy, factory=message_seal.Connection)) as db:
        if not message_seal.is_protected(db):
            return
        if not key:
            raise MoveError('The messages in this database are sealed and their key is missing; nothing was exported.')
        message_seal.attach(db, message_seal.Sealer(key))
        with db:
            seal_all.unprotect(db)
        db.execute('VACUUM')


def _open_file(path, config):
    """A sealed email attachment goes into the export opened, like the messages."""
    key = message_seal.load_key(Path(config['database']).expanduser()) if config.get('database') else None
    if not key:
        raise MoveError(f'{path.name} is encrypted and the message key is missing; nothing was exported.')
    return message_seal.Sealer(key).open_bytes(path.read_bytes())


DECRYPTED_NAME = 'export.zip'  # an encrypted zip, which can't be read as a stream (_unpack_encrypted)
GZIP_HEAD, ZIP_HEAD = b'\x1f\x8b', b'PK\x03\x04'


class _Joined(io.RawIOBase):
    """The bytes already read (`head`) and then the rest of a stream, as one stream."""
    def __init__(self, head, rest):
        super().__init__()
        self.head, self.rest = head, rest

    def readable(self):
        return True

    def readinto(self, buffer):
        if self.head:
            n = min(len(buffer), len(self.head))
            buffer[:n], self.head = self.head[:n], self.head[n:]
            return n
        data = self.rest.read1(len(buffer))
        buffer[:len(data)] = data
        return len(data)


def _openssl_reader(archive_path, passphrase):
    """openssl decrypting an export to its output, never to a file."""
    try:
        return subprocess.Popen(OPENSSL + ['-d', '-in', str(archive_path), '-pass', f'env:{PASSPHRASE_ENV}'],
                                env={**os.environ, PASSPHRASE_ENV: passphrase}, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    except FileNotFoundError:
        raise MoveError('openssl is needed to open an export; install it and try again') from None


def _decrypted(archive_path, passphrase, node='node'):
    """Try the passphrase as typed, then as an export code is written. Return the decryptor, its stream and whether
    it is a zip. Legacy OpenSSL decryption may return noise even with a wrong passphrase; check the archive header."""
    with open(archive_path, 'rb', buffering=0) as source:
        legacy = source.read(8) == b'Salted__'
        for attempt in dict.fromkeys(p for p in (passphrase, _code_form(passphrase)) if p):
            source.seek(0)
            proc = (_openssl_reader(archive_path, attempt) if legacy else
                    _archive_process('open', attempt, node, stdin=source, stdout=subprocess.PIPE))
            head = proc.stdout.read(len(ZIP_HEAD))
            if head[:2] == GZIP_HEAD or head == ZIP_HEAD:
                return proc, io.BufferedReader(_Joined(head, proc.stdout), 1 << 20), head == ZIP_HEAD
            proc.kill()
            proc.wait()
            proc.stdout.close()
    raise MoveError(WRONG_PASSPHRASE)


def _done(proc, stream):
    """Read to the end and check the decryptor's verdict before accepting the archive."""
    while stream.read(1 << 20):
        pass
    if proc.wait(timeout=600):
        raise MoveError(WRONG_PASSPHRASE)


def _unpack_encrypted(archive_path, temp, passphrase, unpacked, node):
    """An encrypted export unpacked into `unpacked` straight from the decryptor: the archive, and the manifest
    that may hold the chat mirrors' keys for the move, never on the disk (_safe_extract). Returns the manifest's bytes."""
    proc, stream, zipped = _decrypted(archive_path, passphrase, node)
    try:
        if not zipped:
            with tarfile.open(fileobj=stream, mode='r|gz') as archive:
                raw = _safe_extract(archive, unpacked)
            _done(proc, stream)
            return raw
        # A zip can't be read as a stream: written to the private folder, shredded once unpacked.
        plain = Path(temp).resolve() / DECRYPTED_NAME  # never a name from the archive or the caller
        fd = os.open(plain, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, 'O_NOFOLLOW', 0), 0o600)
        try:
            with os.fdopen(fd, 'wb') as out:
                shutil.copyfileobj(stream, out)
            _done(proc, stream)
            with zipfile.ZipFile(plain) as archive:
                return _safe_extract(archive, unpacked)
        finally:
            portable.shred(plain)
    finally:
        if proc.poll() is None:
            proc.kill()
            proc.wait()
        stream.close()
        proc.stdout.close()


def readme(manifest):
    lines = ['The Machine: your export', '', f'Made {manifest["created_at"]}.',
             'This holds what The Machine knows and how it was set up. It is yours: keep it somewhere safe.', '',
             'To run it on your own computer:',
             '  1. Install The Machine: https://themachine.computer/help/self-hosted-setup',
             '     Stop its service before importing: assistant service stop',
             '  2. Put it back:  assistant import <this file>',
             '  3. Connect what the import lists, then check with:  assistant doctor', '']
    lines.append('Keys and tokens are included.' if manifest['includes_keys'] else
                 'Keys and tokens are not included; the import lists what to connect again.')
    lines += ['', 'Connect again after the import:'] + [f'  - {line}' for line in manifest['reconnect']]
    if manifest.get('left_out'):
        lines += ['', 'Left out, because a computer rebuilds them (installed packages, caches, git history, older copies):',
                  '  ' + left_out_text(manifest['left_out'])]
    return '\n'.join(lines) + '\n'


def left_out_text(left_out):
    """'node_modules 1.2 GB, .venvs 640 MB' for what an export skipped, biggest first."""
    def size(n):
        return f'{n / 1e9:.1f} GB' if n >= 1e9 else f'{n / 1e6:.0f} MB' if n >= 1e6 else f'{n / 1e3:.0f} KB'
    return ', '.join(f'{name} {size(n)}' for name, n in sorted(left_out.items(), key=lambda kv: -kv[1]))


def _outside(name, zipped=False):
    path = Path(name)
    # a zip may come from Windows: a backslash or a drive letter there points outside as well
    return path.is_absolute() or '..' in path.parts or (zipped and ('\\' in name or name[1:2] == ':'))


def _safe_extract(archive, target):
    """An archive's files and folders unpacked into `target`, none outside it and no links. Returns manifest.json's
    bytes, which it never writes: it may hold the move's keys for the chat mirrors (machine/export/chat_mirrors.py). A tar is read
    one member at a time, so it can come straight from openssl."""
    manifest = None
    if isinstance(archive, zipfile.ZipFile):
        for member in archive.infolist():
            kind = (member.external_attr >> 16) & 0o170000
            if _outside(member.filename, zipped=True) or kind not in (0, 0o100000, 0o040000):  # files and folders only, no links
                raise MoveError('This archive has entries outside its own folder; not importing it')
        for member in archive.infolist():
            if Path(member.filename).as_posix() == 'manifest.json':
                manifest = archive.read(member)
            else:
                archive.extract(member, target)
        return manifest
    for member in archive:
        if _outside(member.name) or not (member.isfile() or member.isdir()):
            raise MoveError('This archive has entries outside its own folder; not importing it')
        if member.isfile() and Path(member.name).as_posix() == 'manifest.json':
            manifest = archive.extractfile(member).read()
        else:
            archive.extract(member, target, filter='data') if hasattr(tarfile, 'data_filter') else archive.extract(member, target)
    return manifest


def _folders(key, path):
    """A folder as the manifest names it: as given, and as the disk resolves it when that differs (a symlink on the way,
    as macOS's /var is to /private/var), since the config may name it either way."""
    found = {key: str(path)}
    with suppress(OSError, RuntimeError):
        real = str(Path(path).expanduser().resolve())
        if real != found[key]:
            found[key + '_real'] = real
    return found


def _roots(manifest, key):
    """Every name the export's folder had (_folders)."""
    return [root for root in (manifest.get(key), manifest.get(key + '_real')) if isinstance(root, str) and root]


def _rebased(config, manifest, data, space):
    """The exported config with the old data and workspace folders, by any of their names, made the new ones."""
    for key, new in (('data_dir', data), ('workspace_dir', space)):
        for root in _roots(manifest, key):
            config = _rebase(config, root, str(new))
    return config


def _rebase(value, old, new):
    if isinstance(value, dict):
        return {k: _rebase(v, old, new) for k, v in value.items()}
    if isinstance(value, list):
        return [_rebase(v, old, new) for v in value]
    if isinstance(value, str) and old and (value == old or value.startswith(old.rstrip('/') + '/')):
        return new + value[len(old.rstrip('/')):]
    return value


def _atomic_copy(source, target, mode=0o600):
    """Replace a file through a unique sibling, never a shared or symlinked temporary name."""
    target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(prefix=target.name + '.import-', dir=target.parent)
    temporary = Path(name)
    try:
        with os.fdopen(fd, 'wb') as handle, source.open('rb') as original:
            shutil.copyfileobj(original, handle)
            if hasattr(os, 'fchmod'):
                os.fchmod(handle.fileno(), mode)
            else:  # Windows: no POSIX modes; the folder's own access rules apply
                os.chmod(name, mode)
            handle.flush()
            os.fsync(handle.fileno())
        temporary.replace(target)
    finally:
        temporary.unlink(missing_ok=True)


def _place(source, target, notes, mode=0o600, placed=None):
    """Copy one file into place. A different file already there is kept, and the imported one sits next to it.
    placed: _import's record, so a failed restore takes back what this wrote (home.note_new). Returns where it went."""
    if target.exists() and target.read_bytes() != source.read_bytes():
        target = target.with_name(target.name + '.from-export')
        notes.append(f'kept your {target.name[:-len(".from-export")]}; the exported one is {target}')
    if placed is not None and not (target.exists() and target.read_bytes() == source.read_bytes()):
        elsewhere.note_new(target, placed)
    target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    _atomic_copy(source, target, mode)
    return target


def _keep_copy(data, keep, config):
    """The copy of the data folder an import with --force keeps first: as it is, links staying links, but a Telegram
    mirror's database (chat_mirrors.is_mirror_db) goes through the SQLite copy and scrub, its -wal, -shm and
    -journal left out, so no group ask is kept here either."""
    mirrors = []

    def skip(folder, names):
        here = [Path(folder) / n for n in names]
        found = [p for p in here if not p.is_symlink() and p.is_file() and chat_mirrors.is_mirror_db(p, config)]
        mirrors.extend(found)
        return {p.name for p in found} | {p.name + end for p in found for end in ('-wal', '-shm', '-journal')}
    shutil.copytree(data, keep, symlinks=True, ignore=skip)
    for path in mirrors:
        chat_mirrors.scrubbed_copy(path, keep / path.relative_to(data))
        os.chmod(keep / path.relative_to(data), 0o600)


@contextmanager
def offline_target(config_path):
    """Share the service's lock before touching any imported files. Never overlay an existing WAL."""
    data = Path(config_path).expanduser().parent
    data.mkdir(mode=0o700, parents=True, exist_ok=True)
    with (data / 'service.lock').open('a') as lock:
        try:
            portable.lock(lock, blocking=False)
        except BlockingIOError:
            raise MoveError('Stop personal-assistant first: assistant service stop. Then import again.') from None
        try:
            if any(data.rglob('*-wal')) or any(data.rglob('*-shm')):
                raise MoveError('The target database is still open (SQLite WAL files exist). Close its readers and stop '
                                'personal-assistant before importing; do not delete its WAL files.')
            yield
        finally:
            portable.unlock(lock)


def import_(archive_path, config_path, passphrase=None, workspace=None, openclaw_home=None, force=False, now=None, home=None,
            keep_hosted=False):
    with offline_target(config_path):
        return _import(archive_path, config_path, passphrase, workspace, openclaw_home, force, now, home, keep_hosted)


def finish(openclaw_home=None, now=None):
    """`assistant import --finish`: OpenClaw's conversations an import left waiting because OpenClaw ran."""
    now = now or timeutil.clock()
    notes = []
    return {'restored': elsewhere.finish(_openclaw_home(openclaw_home), notes, f'{now:%Y%m%d-%H%M%S}'), 'notes': notes}


STAGED_HOURS = 24  # an export uploaded to be imported waits this long for the import, then it is shredded


def _staged_dir(config_path):
    data = Path(config_path).expanduser().parent
    return data.parent / f'.{data.name}.import-staged'


def stage(archive_path, config_path, passphrase=None, now=None):
    """Open and check an export now (a wrong passphrase or a damaged file says so at once) and keep it unpacked in a
    private folder until apply_staged() puts it in place with the service stopped (a hosted Machine's server does
    that: the dashboard can't stop itself). Returns its summary: {'created_at', 'source', 'parts', 'not_exported',
    'includes_keys', 'staged_at'}. A newer upload replaces an older one."""
    discard_staged(config_path)
    folder = _staged_dir(config_path)
    os.makedirs(folder.parent, mode=0o700, exist_ok=True)
    folder.mkdir(mode=0o700)
    try:
        unpacked, manifest, original_config = _unpack(Path(archive_path).expanduser(), folder, passphrase, config_path)
        if manifest.get('mirror_keys'):  # the move's keys never wait on the disk: sealed with this Machine's own now
            data = Path(config_path).expanduser().parent
            config = _rebased(original_config, manifest, data, _workspace(None))
            key, fresh = _destination_key(config)
            _, settled = _settle_mirrors(unpacked, manifest.pop('mirror_keys'), key)
            fd = os.open(folder / 'mirrors.json', os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)  # the key, checked as it goes live
            with os.fdopen(fd, 'w') as out:
                out.write(json.dumps({'check': _key_check(key), 'new': key.hex() if fresh else None}))
            for entry in settled if isinstance(manifest.get('files'), dict) else ():
                if entry in manifest['files']:
                    manifest['files'][entry] = {'bytes': (unpacked / entry).stat().st_size,
                                                'sha256': inventory.file_digest(unpacked / entry)}
        fd = os.open(unpacked / 'manifest.json', os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)  # for apply_staged
        with os.fdopen(fd, 'w') as out:
            out.write(json.dumps(manifest))
        summary = {'created_at': manifest.get('created_at'), 'source': manifest.get('source'), 'parts': manifest.get('parts') or {},
                   'not_exported': manifest.get('not_exported') or [], 'includes_keys': bool(manifest.get('includes_keys')),
                   'staged_at': (now or timeutil.clock()).isoformat(timespec='seconds')}
        (folder / 'staged.json').write_text(json.dumps(summary))
        for name in os.listdir(folder):  # only the unpacked export, its summary and its mirrors' key stay
            if name not in ('export', 'staged.json', 'mirrors.json'):
                portable.shred_tree(folder / name)
        return summary
    except BaseException:
        portable.shred_tree(folder)
        raise


def staged(config_path, now=None):
    """The summary of an export waiting to be imported (stage), or None. One older than STAGED_HOURS is shredded."""
    folder = _staged_dir(config_path)
    try:
        summary = json.loads((folder / 'staged.json').read_text())
    except (OSError, ValueError):
        return None
    at = dt.datetime.fromisoformat(summary.get('staged_at') or '1970-01-01T00:00:00+00:00')
    if (now or timeutil.clock()) - at > dt.timedelta(hours=STAGED_HOURS):
        discard_staged(config_path)
        return None
    return summary


def discard_staged(config_path):
    portable.shred_tree(_staged_dir(config_path))


def apply_staged(config_path, workspace=None, openclaw_home=None, force=False, now=None, home=None, keep_hosted=False, placed=None,
                 mirror_keys=None):
    """Put the staged export in place, with the service stopped. The staged folder is shredded afterwards. placed and
    mirror_keys: see _import."""
    folder = _staged_dir(config_path)
    if not staged(config_path, now):
        raise MoveError('There is no export waiting to be imported; upload it again')
    with offline_target(config_path):
        return _import(None, config_path, None, workspace, openclaw_home, force, now, home, keep_hosted, staged=folder, placed=placed,
                       mirror_keys=mirror_keys)


def _unpack_staged(folder):
    unpacked = Path(folder) / 'export'
    manifest = json.loads((unpacked / 'manifest.json').read_text())
    _check(unpacked, manifest)
    return unpacked, manifest, json.loads((unpacked / 'config/config.json').read_text())


def _check(unpacked, manifest):
    """Every file the manifest lists is there with its checksum (format 2 on), before anything is replaced."""
    for entry, found in (manifest.get('files') or {}).items() if isinstance(manifest.get('files'), dict) else []:
        path = unpacked / entry
        if _outside(entry) or not path.is_file() or inventory.file_digest(path) != (found or {}).get('sha256'):
            raise MoveError('The export is damaged (a file does not match its checksum); nothing was imported.')


def _hold(config, manifest, data, now):
    """What waited to go out stays waiting for the owner (machine/export/hold.py). {what: count}. The main database's,
    once in place; the chat mirrors' are held before (_settle_mirrors)."""
    held = {}
    main = Path(config.get('database') or data / 'events.sqlite').expanduser()
    since = manifest.get('created_at') or now.isoformat(timespec='seconds')
    if main.is_file():
        with closing(sqlite3.connect(main, timeout=30)) as db, db:
            held.update(moved.hold(db, now.isoformat(timespec='seconds'), since, bool(manifest.get('includes_keys')),
                                   manifest.get('source')))
    return held


MIRROR_ROOTS = ('data', 'secrets/data', 'workspace', 'secrets/workspace')  # where an export holds chat mirrors


def _destination_key(config):
    """(the message key the mirrors here derive their keys from, whether it is new), or (None, False) when they use
    their own store's key (telegram_store.store_key). With message protection on and no key yet, a new one is made in
    memory only: _install_key puts it in place during the publish, after the copy a failed import is taken back from,
    so a refused import or a discarded upload leaves none behind. One that can't be had (a locked keyring, a host's
    key not there) stops the import before anything is put in place."""
    database = config.get('database') and Path(config['database']).expanduser()
    if not database:
        return None, False
    try:
        key = message_seal.load_key(database)
    except (message_seal.SealError, OSError):
        key = None
        if message_seal.wanted(config):
            raise MoveError("This Machine's message key can't be read right now, so the chats from Telegram and Signal can't be "
                            'sealed with it. Nothing was imported. Start The Machine or unlock its keyring, then import again.') from None
    if key or not message_seal.wanted(config):
        return key, False
    path = message_seal.key_path(database)
    if path.is_symlink() or path.with_name(message_seal.KEYRING_NAME).exists():  # kept elsewhere: never a new one here
        raise MoveError("This Machine's message key can't be read right now, so the chats from Telegram and Signal can't be "
                        'sealed with it. Nothing was imported. Start The Machine or unlock its keyring, then import again.')
    return secrets.token_bytes(32), True


def _key_check(key):
    """A check value of the key a staged upload's mirrors were sealed with (None: their stores' own keys)."""
    return hashlib.blake2b(key, person=b'tm-mirror-check', digest_size=16).hexdigest() if key else None


def _install_key(config, key):
    """The message key _destination_key made, put in place during the publish. One that appeared there since and is
    another stops the import: the mirrors are sealed with this one."""
    database = Path(config['database']).expanduser()
    path = message_seal.key_path(database)
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    try:
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        if message_seal.load_key(database) != key:
            raise MoveError("This Machine's message key changed after the export was uploaded, so its chats from Telegram and Signal "
                            'no longer match it. Nothing was imported. Upload the export again.') from None
        return
    with os.fdopen(fd, 'wb') as out:
        out.write(base64.b64encode(key) + b'\n')
        out.flush()
        os.fsync(out.fileno())


def _staged_key(folder, config):
    """A staged upload's mirrors (stage: mirrors.json), checked against the key that goes live with them: this
    Machine's, else the one made for them at the upload, which is then returned to put in place (_install_key)."""
    record = json.loads((Path(folder) / 'mirrors.json').read_text())
    database = config.get('database') and Path(config['database']).expanduser()
    try:
        live = message_seal.load_key(database) if database else None
    except (message_seal.SealError, OSError):
        live = None
    new = bytes.fromhex(record['new']) if record.get('new') else None
    if _key_check(live or new) != record.get('check'):
        raise MoveError("This Machine's message key changed after the export was uploaded, so its chats from Telegram and Signal "
                        'no longer match it. Nothing was imported. Upload the export again.')
    return new if live is None else None


def _left_out_mirrors(unpacked, config):
    """An export without mirror_keys (one made before them): its chat mirrors are sealed with the old Machine's key,
    which it doesn't carry. Each one the key going live can't open is left out of the unpacked copy, so everything
    else is still imported. Returns a note for each."""
    database = config.get('database') and Path(config['database']).expanduser()
    try:
        live = message_seal.load_key(database) if database else None
    except (message_seal.SealError, OSError):
        live = None
    notes = []
    for root in MIRROR_ROOTS:
        for path in sorted((unpacked / root).rglob('*')) if (unpacked / root).is_dir() else []:
            module = path.is_file() and chat_mirrors.store_of(path)
            if not module:
                continue
            folder = chat_mirrors.key_folder(path.relative_to(unpacked).as_posix())
            own = unpacked / 'secrets' / folder / module.OWN_KEY
            raw = live or (bytes.fromhex(own.read_text().strip()) if own.is_file() and not message_seal.wanted(config) else None)
            sealer = raw and message_seal.Sealer(module.derive(raw))
            files = [unpacked / place / name for place in (folder, f'secrets/{folder}') for name in module.SEALED_FILES]
            files = [f for f in files if f.is_file()]
            if sealer and chat_mirrors.opens(path, module, sealer) and all(chat_mirrors.opens(f, None, sealer) for f in files):
                continue
            for gone in [path, *files]:
                portable.shred(gone)
            name = module.SERVICE.capitalize()
            notes.append(f'the chats from {name} were left out: this export is older and can\'t be opened with this '
                         f'Machine\'s key. Everything else was imported. To bring the {name} chat history along, make a '
                         f'new export on the old Machine if you still have it, then connect {name} again')
    return notes


def _mirror_places(config, original_config, manifest, unpacked, data, space):
    """Each chat mirror account pointed at where its store's database goes, from its entry in the export, the one
    place the conflict check (_mirror_conflicts) and the publish put it too: a workspace inside the data folder
    goes with the workspace, as the export (plan) chose."""
    for old, new in zip(original_config.get('accounts') or (), config.get('accounts') or ()):
        module = isinstance(old, dict) and next((m for m in chat_mirrors.STORES if old.get('service') == m.SERVICE), None)
        if not module or not old.get('store') or not isinstance(new, dict):
            continue
        database = Path(old['store']).expanduser() / module.DB_NAME
        for root, folder, base in [(root, folder, base) for key, folder, base in (('workspace_dir', 'workspace', space), ('data_dir', 'data', data))
                                   for root in _roots(manifest, key)]:
            if database.is_relative_to(Path(root).expanduser()):
                relative = database.relative_to(Path(root).expanduser())
                if (unpacked / folder / relative).is_file():
                    new['store'] = str((base / relative).parent)
                    break


def _settle_mirrors(unpacked, keys, key, now=None):
    """In the unpacked copy, before any of it is put in place: each chat mirror sealed with this Machine's own key
    (chat_mirrors.settle_tree; `keys`: what they are sealed with now; `key`: _destination_key's) and, with `now`,
    what waited to go out held (machine/export/hold.py). Returns ({what: count} held, the files it sealed again,
    relative to `unpacked`)."""
    settled = []
    if keys:

        def destination(folder, module):
            raw = key
            if raw is None:  # the store's own key, which goes along with it
                own = unpacked / 'secrets' / folder / module.OWN_KEY
                if own.is_file():
                    raw = bytes.fromhex(own.read_text().strip())
                else:
                    raw = os.urandom(32)
                    own.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
                    fd = os.open(own, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
                    with os.fdopen(fd, 'w') as out:
                        out.write(raw.hex() + '\n')
            return message_seal.Sealer(module.derive(raw))
        settled = chat_mirrors.settle_tree(unpacked, keys, destination)
    held = {}
    for root in MIRROR_ROOTS if now else ():
        for path in sorted((unpacked / root).rglob('*')) if (unpacked / root).is_dir() else []:
            module = path.is_file() and chat_mirrors.store_of(path)
            if not module:
                continue
            with closing(sqlite3.connect(path, timeout=30)) as db, db:
                if module is telegram_store:
                    count = moved.hold_telegram(db, now.isoformat(timespec='seconds'))
                    if count:
                        held['telegram'] = held.get('telegram', 0) + count
                else:  # Signal sends count with the others
                    held['sends'] = held.get('sends', 0) + moved.hold_signal(db, now.isoformat(timespec='seconds'))
    return held, settled


def take_back(data, before, placed, place=None):
    """An import or a restore that failed after it began putting things in place: everything it put there goes
    again, so nothing half applied is left. The data folder is as it was before, files it added elsewhere go, files it
    replaced elsewhere (OpenClaw databases too) get their copy from before back, and `place` goes when it made it."""
    if Path(before).is_dir():  # copied back beside it first: a copy that fails leaves both as they are
        back = data.with_name(f'.{data.name}.taking-back')
        portable.shred_tree(back)
        shutil.copytree(before, back, symlinks=True)
        portable.shred_tree(data)
        if data.exists():  # a file still open on Windows
            shutil.copytree(back, data, symlinks=True, dirs_exist_ok=True)
            portable.shred_tree(back)
        else:
            os.replace(back, data)
    else:
        portable.shred_tree(data)
    for path in placed.get('created') or ():
        portable.shred_tree(path)
    for target, kept in placed.get('replaced') or ():
        with suppress(FileNotFoundError):
            os.replace(kept, target)
    if place:
        portable.shred_tree(place)


def _unpack(archive_path, temp, passphrase, config_path):
    """Open, unpack and check an export into the private folder `temp`: (unpacked folder, manifest, its config).
    Nothing of this install is touched."""
    archive_path = Path(archive_path)
    if archive_path.name.endswith('.enc') and not passphrase:
        raise MoveError('This export is encrypted; give its export code or passphrase')
    unpacked = temp / 'export'
    try:
        if archive_path.name.endswith('.enc'):
            config = {}
            with suppress(OSError, ValueError):
                config = json.loads(Path(config_path).expanduser().read_text())
            raw = _unpack_encrypted(archive_path, temp, passphrase, unpacked, node_bin(config if isinstance(config, dict) else {}))
        else:
            with (zipfile.ZipFile(archive_path) if zipfile.is_zipfile(archive_path) else tarfile.open(archive_path, 'r:gz')) as archive:
                raw = _safe_extract(archive, unpacked)
    except (tarfile.TarError, zipfile.BadZipFile, OSError, EOFError):
        raise MoveError('This is not an export of The Machine, or it is damaged') from None
    try:
        manifest = json.loads(raw)
    except (TypeError, ValueError):
        raise MoveError('This archive has no manifest; it is not an export of The Machine') from None
    if not isinstance(manifest, dict) or not isinstance(manifest.get('format', 0), int):
        raise MoveError('The export manifest is invalid; nothing was imported')
    if manifest.get('format', 0) > FORMAT:
        raise MoveError('This export is newer than this install; update The Machine first')
    _check(unpacked, manifest)
    try:
        original_config = json.loads((unpacked / 'config/config.json').read_text())
        if not isinstance(manifest, dict) or not isinstance(original_config, dict):
            raise ValueError('not an object')
        if not isinstance(original_config.get('accounts', []), list) or not isinstance(original_config.get('credentials', {}), dict):
            raise ValueError('invalid configuration')
    except (OSError, ValueError, TypeError):
        raise MoveError('The exported configuration is invalid; nothing was imported') from None
    # Validate every database before replacing any live file.
    for root in (unpacked / 'data', unpacked / 'secrets/data'):
        for path in root.rglob('*') if root.is_dir() else []:
            if path.suffix in ('.sqlite', '.db') and path.is_file():
                try:
                    with closing(sqlite3.connect(f'file:{path}?mode=ro', uri=True)) as check:
                        valid = check.execute('PRAGMA integrity_check').fetchone()[0] == 'ok'
                except sqlite3.Error:
                    valid = False
                if not valid:
                    raise MoveError('An exported database failed its integrity check; nothing was imported.')
    return unpacked, manifest, original_config


def occupied(config_path):
    """Whether this install already has connected sources: an import or a restore goes only into a fresh one."""
    try:
        return bool(json.loads(Path(config_path).expanduser().read_text()).get('accounts'))
    except (OSError, ValueError, AttributeError):
        return False


def _import(archive_path, config_path, passphrase=None, workspace=None, openclaw_home=None, force=False, now=None, home=None,
            keep_hosted=False, staged=None, placed=None, mirror_keys=None):
    """Put an export back on this computer. Returns {'restored', 'reconnect', 'notes', 'telegram', 'held', 'parts',
    'not_exported'}. keep_hosted: a hosted Machine takes an export of a computer, keeping its own hosted settings.
    placed: filled as it goes, also when it fails half way, with what outside the data folder it put there (`created`:
    files that were not there) or replaced (`replaced`: [file, its copy from before]), so a restore can take it back.
    Without it, an import that fails half way takes back what it put in place itself (take_back). mirror_keys: what
    the chat mirrors are sealed with now, kept in memory by a restore (chat_mirrors.sealed_with); else the manifest's."""
    config_path = Path(config_path).expanduser()
    now, home_dir = now or timeutil.clock(), home
    if occupied(config_path) and not force:
        raise MoveError(f'{config_path} already has connected sources; import into a fresh install, '
                        'or pass --force to replace it (the current data folder is kept as a copy first)')
    placed = placed if placed is not None else {}
    placed.setdefault('created', [])
    placed.setdefault('replaced', [])
    data = config_path.parent
    temp = staged or Path(portable.private_dir(data.parent, f'.{data.name}.import-'))  # what it unpacks: private, overwritten after
    keep_temp = False
    try:
        if staged:
            unpacked, manifest, original_config = _unpack_staged(staged)
        else:
            unpacked, manifest, original_config = _unpack(archive_path, temp, passphrase, config_path)
        hosted_here = {}
        if keep_hosted and config_path.exists():
            try:
                hosted_here = json.loads(config_path.read_text())
            except ValueError:
                hosted_here = {}
        config = own_place.stays(_rebased(original_config, manifest, data, _workspace(workspace)), config_path)
        _mirror_places(config, original_config, manifest, unpacked, data, _workspace(workspace))
        _mirror_conflicts(unpacked, workspace)
        # Sealed with this Machine's key and their sends held while still unpacked: no mirror is ever in place half done.
        keys, key, fresh, left_out = manifest.get('mirror_keys') if mirror_keys is None else mirror_keys, None, False, []
        if staged and (Path(staged) / 'mirrors.json').is_file():  # sealed at the upload already
            new = _staged_key(staged, config)
            fresh, key = bool(new), new
        elif keys:
            key, fresh = _destination_key(config)
        else:  # an older export: no keys for its mirrors
            left_out = _left_out_mirrors(unpacked, config)
        held, _ = _settle_mirrors(unpacked, keys, key, now)
        before = temp / 'before'
        if 'aside' not in placed:  # no restore around it to take back what it put in place: it does so itself
            placed['aside'] = str(temp / 'aside')
            own = True
        else:
            own = False
        if force and data.exists() and any(data.iterdir()):
            keep = data.with_name(f'{data.name}.before-import-{now:%Y%m%d-%H%M%S}')
            # links stay links: a message key the host or the keyring keeps in memory never lands on the disk here
            try:
                here = json.loads(config_path.read_text()) if config_path.is_file() else {}
            except ValueError:
                here = {}
            _keep_copy(data, keep, here if isinstance(here, dict) else {})
            os.chmod(keep, 0o700)
            before = keep
        elif own and data.is_dir():  # a clean install's few files
            shutil.copytree(data, before, symlinks=True)
        data.mkdir(mode=0o700, parents=True, exist_ok=True)
        for name in inventory.DATA_STAYS:  # what waited here was for the database this import replaces
            portable.shred_tree(data / name)
        try:
            if fresh:  # after the copy it is taken back from
                _install_key(config, key)
            done = _publish(unpacked, manifest, config, config_path, data, hosted_here, workspace, openclaw_home, home_dir,
                            now, placed, held)
            done['notes'] += left_out
            return done
        except BaseException:
            if own:
                try:
                    take_back(data, before, placed)
                except BaseException:
                    keep_temp = True  # what was there before stays, for the owner to put back
                    raise MoveError(f'The import stopped half way and could not take back all it had put in place. What '
                                    f'was there before is kept in {temp}: put it back from there before you try '
                                    'again.') from None
            raise
    finally:
        if not keep_temp:
            portable.shred_tree(temp)


def _mirror_conflicts(unpacked, workspace):
    """A chat mirror's store the export puts in the workspace where this computer already has one: the import stops
    before anything is put in place. Side by side, the account would stay on this computer's store, sealed with a key
    the import doesn't give it."""
    space = _workspace(workspace)
    for folder in ('workspace', 'secrets/workspace'):
        for path in sorted((unpacked / folder).rglob('*')) if (unpacked / folder).is_dir() else []:
            module = path.is_file() and chat_mirrors.store_of(path)
            target = space / path.relative_to(unpacked / folder)
            if module and target.exists():
                name = module.SERVICE.capitalize()
                raise MoveError(f'This computer already has its own {name} chats store in {target.parent}. Nothing was '
                                f'imported. Move that folder somewhere else, or disconnect {name} here, then import again.')


def _publish(unpacked, manifest, config, config_path, data, hosted_here, workspace, openclaw_home, home_dir, now, placed, held):
    """_import's second half: the unpacked export, its chat mirrors already settled, put in place."""
    restored, notes = [], []
    for folder, mode in (('data', 0o600), ('secrets/data', 0o600)):
        root = unpacked / folder
        for path in sorted(root.rglob('*')) if root.is_dir() else []:
            if path.is_file() and path.name not in STAYS_HERE:  # your own Caddy's key and signed-in browsers stay on their Machine
                target = data / path.relative_to(root)
                target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
                _atomic_copy(path, target, mode)
                restored.append(str(target))
    for key in HOSTED_KEYS:
        config.pop(key, None)
        if key in hosted_here:
            config[key] = hosted_here[key]
    if manifest.get('model') and openclaw_off.ours(config):
        config['model_before'] = manifest['model']  # which one to start with once its owner signed in (machine/engine/own_ai.py)
    for name in HOSTED_ONLY:
        (config.get('credentials') or {}).pop(name, None)
        if name in (hosted_here.get('credentials') or {}):
            config.setdefault('credentials', {})[name] = hosted_here['credentials'][name]
    if (config.get('enrichment') or {}).get('by') == 'hosting':
        config['enrichment'] = {'enabled': False}  # hosting did the look-ups; set up your own service to turn it on
        notes.append('organization look-ups were done by the hosting; the profiles found so far are kept')
    for account in config.get('accounts') or []:
        if account.get('transport') == 'broker' and account.get('service') in ('outlook', 'outlook_calendar'):
            account['transport'] = 'graph'  # Microsoft from here on goes through your own app registration
        elif account.get('transport') == 'broker':
            account['transport'] = 'gog'  # Google from here on goes through your own sign-in
    for name, path in list((config.get('credentials') or {}).items()):
        if not Path(path).expanduser().exists() and (unpacked / 'secrets/elsewhere' / Path(path).name).is_file():
            target = data / Path(path).name
            _place(unpacked / 'secrets/elsewhere' / Path(path).name, target, notes)
            config['credentials'][name] = str(target)
    # Always copy external identity keys into this installation, even on the same computer.
    # Keep their destination separate when a credential has the same basename.
    found = config.get('network_keys')
    if found:
        name = Path(found).name
        source = next((p for p in (unpacked / 'secrets/network' / name, unpacked / 'secrets/elsewhere' / name) if p.is_file()), None)
        if source:
            target = data / name
            credential_paths = {Path(p).expanduser().resolve() for p in (config.get('credentials') or {}).values()}
            if target.resolve() in credential_paths or (target.exists() and target.read_bytes() != source.read_bytes()):
                target = data / 'network-identity' / name
                number = 2
                while target.resolve() in credential_paths or (target.exists() and target.read_bytes() != source.read_bytes()):
                    target = data / 'network-identity' / f'{name}.{number}'
                    number += 1
            _atomic_copy(source, target)
            config['network_keys'] = str(target)
            restored.append(str(target))
        elif not manifest.get('includes_keys') or not Path(found).expanduser().is_file():
            config.pop('network_keys')  # never reuse the exporting Machine's external path in a plain import
    if config_path.exists():
        shutil.copyfile(config_path, config_path.with_name(config_path.name + '.bak'))
    fd = os.open(config_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'w') as handle:
        handle.write(json.dumps(config, indent=2) + '\n')
    restored.append(str(config_path))
    space = _workspace(workspace)
    for folder in ('workspace', 'secrets/workspace'):
        for path in sorted((unpacked / folder).rglob('*')) if (unpacked / folder).is_dir() else []:
            if path.is_file():
                target = space / path.relative_to(unpacked / folder)
                restored.append(str(_place(path, target, notes, placed=placed)))
    for path in sorted((unpacked / 'connectors').rglob('*')) if (unpacked / 'connectors').is_dir() else []:
        if path.is_file():
            target = APP / path.relative_to(unpacked / 'connectors')
            restored.append(str(_place(path, target, notes, mode=0o644, placed=placed)))
    home = _openclaw_home(openclaw_home)
    for path in sorted((unpacked / 'secrets/openclaw').rglob('*')) if (unpacked / 'secrets/openclaw').is_dir() else []:
        if path.is_file():
            target = home / path.relative_to(unpacked / 'secrets/openclaw')
            restored.append(str(_place(path, target, notes, placed=placed)))
    stamp = f'{now:%Y%m%d-%H%M%S}'
    for folder in ('openclaw', 'home', 'agents-home', 'secrets/home', 'secrets/agents-home'):  # secrets/openclaw: above
        for path in sorted((unpacked / folder).rglob('*')) if (unpacked / folder).is_dir() else []:
            if not path.is_file():
                continue
            entry = str(path.relative_to(unpacked)).removeprefix('secrets/')
            target = elsewhere.target_for(entry, home, home_root(openclaw_home, home_dir), data, config)
            if target is None:
                continue
            if folder == 'openclaw' and path.suffix == '.sqlite':
                restored.append(str(elsewhere.restore_db(path, target, notes, stamp, placed)))
            else:
                restored.append(str(_place(path, target, notes, placed=placed)))
    held = {**held, **{k: held.get(k, 0) + v for k, v in _hold(config, manifest, data, now).items()}}
    return {'restored': restored, 'reconnect': manifest.get('reconnect') or [], 'notes': notes,
            'telegram': manifest.get('telegram'), 'held': held, 'parts': manifest.get('parts') or {},
            'not_exported': manifest.get('not_exported') or []}
