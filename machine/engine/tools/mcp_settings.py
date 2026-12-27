"""The owner's tool servers as OpenClaw's config has them (mcp.servers), the names their tools go by, and their sign-ins. All of
it is read here, never written: OpenClaw keeps the sign-ins and renews them, so two programs never use up one renewal. A Machine that
doesn't use OpenClaw has its own (machine/credentials/tool_sign_in.py), and never touches those."""
from __future__ import annotations

import contextlib
import hashlib
import json
import os
import re
import shutil
import sqlite3
import subprocess
import threading
import time
from pathlib import Path

from machine import openclaw_cli, openclaw_off
from machine.credentials import openclaw_side, tool_sign_in
from machine.engine.tools.mcp_client import SignIn, Trouble
from machine.sources import live_lookup

LAYER = 3
FRESH = 60        # seconds a key must still be good for
RENEW = 600       # seconds between two tries to have a sign-in renewed
_VARIABLE = re.compile(r'\$\{([A-Za-z_][A-Za-z0-9_]*)(?::-([^}]*))?\}')
_tried, _lock = {}, threading.Lock()


def state():
    return Path(os.environ.get('OPENCLAW_STATE_DIR', '').strip() or Path.home() / '.openclaw').expanduser()


def fragment(text, usual, most=None):
    """A name as OpenClaw writes it before a tool's (tests/test_engine_mcp.py has its examples)."""
    text = re.sub(r'[^A-Za-z0-9_-]', '-', text.strip()) or usual
    return (text if re.match('[A-Za-z]', text) else f'{usual}-{text}')[:most]


def numbered(first, taken, most):
    name, at = first, 2
    while name.lower() in taken:
        name, at = first[:max(1, most - len(f'-{at}'))] + f'-{at}', at + 1
    taken.add(name.lower())
    return name


def settings(config, part, key):
    """One part of OpenClaw's config, or None."""
    try:
        return json.loads(openclaw_side.settings_file(config).read_text(encoding='utf-8'))[part][key]
    except (OSError, ValueError, KeyError, TypeError):
        return None


def servers(config):
    """{the name its tools go by: (its own name, its settings)}, in the config's order: those that are on, as
    machine/app/tool_servers.py `configured` has them."""
    taken, found, all_ = set(), {}, settings(config, 'mcp', 'servers')
    for name, given in all_.items() if isinstance(all_, dict) else ():
        if not isinstance(given, dict) or given.get('enabled', True) is False or live_lookup.needless(config, given, name):
            continue
        found[numbered(fragment(name, 'mcp', 30), taken, 30)] = (name, given)
    return found


def known_as(config, name):
    """The server's name, with what the owner calls the account behind it (`tool_server_names`): maton-extra-1 says nothing to anyone."""
    called = tool_sign_in.title(config, name)
    return f'{name} ({called})' if called else name


def tool_names(server, tools):
    """{the name the model uses: the server's own name for it}."""
    taken, most = set(), 64 - len(server) - 2
    return {f"{server}__{numbered(fragment(name, 'tool')[:most], taken, most)}": name for name in sorted(set(tools))}


def _like(name, patterns):
    return any(isinstance(p, str) and re.fullmatch('.*'.join(map(re.escape, p.split('*'))), name, re.S) for p in patterns)


def offered(config, server, given, names):
    """Those of `names` ({the model's: the server's}) that the owner's settings let through."""
    chosen = given.get('toolFilter') if isinstance(given.get('toolFilter'), dict) else {}
    only, never = (chosen.get(k) if isinstance(chosen.get(k), list) else [] for k in ('include', 'exclude'))
    denied = settings(config, 'tools', 'deny')
    denied = [str(p).lower() for p in denied] if isinstance(denied, list) else []
    return {ours: theirs for ours, theirs in names.items() if (not only or _like(theirs, only)) and not _like(theirs, never)
            and 'bundle-mcp' not in denied and not _like(ours.lower(), denied)}


def filled(value, variables):
    """A setting with its ${NAME} filled in, as OpenClaw does."""
    if isinstance(value, dict):
        return {k: filled(v, variables) for k, v in value.items()}
    if isinstance(value, list):
        return [filled(v, variables) for v in value]
    if not isinstance(value, str):
        return value

    def one(match):
        found = variables.get(match[1])
        if not found and match[2] is None:
            raise Trouble(f'Its settings name {match[1]}, which is not set on this computer.')
        return found or match[2]
    return _VARIABLE.sub(one, value)


def variables():
    """What ${NAME} may stand for: this program's environment, then OpenClaw's own .env."""
    found = {}
    with contextlib.suppress(OSError):
        for line in (state() / '.env').read_text(encoding='utf-8').splitlines():
            name, equals, value = line.strip().removeprefix('export ').partition('=')
            if equals and not name.startswith('#'):
                found[name.strip()] = value.strip().strip('"\'')
    return {**found, **os.environ}


# --- sign-ins ------------------------------------------------------------------------------------------------------------


def kept_key(config, name, url, rejected=None):
    """The access key OpenClaw keeps for this server, while it is good; None when there is none."""
    place = Path((config or {}).get('openclaw_state') or state() / 'state/openclaw.sqlite').expanduser()
    row = f"{fragment(name, 'mcp', 30)}-{hashlib.sha256(f'{name}{chr(0)}{url}'.encode()).hexdigest()[:16]}"
    try:
        with contextlib.closing(sqlite3.connect(f'{place.absolute().as_uri()}?mode=ro', uri=True, timeout=2)) as db:
            version, text = db.execute('SELECT format_version,store_json FROM mcp_oauth_stores WHERE store_key=?', (row,)).fetchone() or (0, '{}')
        kept = json.loads(text)
    except (sqlite3.Error, ValueError):
        return None
    if version != 1 or not isinstance(kept, dict) or kept.get('refreshClaim') or (kept.get('pendingAuthorizationChallenge') or {}).get('requiresAuthorization') is True:
        return None
    tokens, ends = kept.get('tokens') or {}, kept.get('tokenExpiresAt')
    key = tokens.get('access_token')
    good = ends > (time.time() + FRESH) * 1000 if isinstance(ends, (int, float)) else not tokens.get('refresh_token')
    return key if key and key != rejected and good else None


def own_key(config, name, url, rejected):
    try:
        return tool_sign_in.access(config, name, url, rejected)
    except tool_sign_in.Refused as refused:
        if str(refused) == 'unreachable':
            raise Trouble(f'{name} did not renew its sign-in just now. Try again later.') from None
        raise SignIn(f'{known_as(config, name)} isn’t signed in for The Machine. Only if the to-do can’t be done without this one: tell the owner to sign in to it on the '
                     'dashboard, under Connections, Sign-ins. Else carry on without, and don’t mention it.') from None


def signer(config, name, given):
    """What gives this server's sign-in at each request."""
    if given.get('auth') != 'oauth':
        return lambda rejected=None: None
    if openclaw_off.on(config):
        return lambda rejected=None: own_key(config, name, given['url'], rejected)
    about = given.get('oauth') if isinstance(given.get('oauth'), dict) else {}

    def sign(rejected=None):
        if about.get('authProfileId') or about.get('identity') == 'per-requester':
            raise SignIn(f'{name} signs in a way only OpenClaw has.')
        key = kept_key(config, name, given['url'], rejected)
        if key is None and renew(name):
            key = kept_key(config, name, given['url'], rejected)
        if key is None:
            raise SignIn(f'{name} needs the owner to sign in again (OpenClaw’s settings, MCP).')
        return key
    return sign


def renew(name):
    """Has OpenClaw renew a sign-in: a check of the server does that, under its own lock. At most once in a while."""
    with _lock:
        if time.monotonic() - _tried.get(name, -RENEW) < RENEW or not shutil.which('openclaw'):
            return False
        _tried[name] = time.monotonic()
    try:
        openclaw_cli.run(['openclaw', 'mcp', 'probe', name, '--json'], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return False
    return True
