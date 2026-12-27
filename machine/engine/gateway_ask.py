"""A question to this computer's own OpenClaw Gateway over its own protocol (docs/gateway/protocol/handshake.md there), as its local
helpers do: one short connection, no `openclaw` command and so no program of 200 MB to start."""
from __future__ import annotations

import contextlib
import json
import logging
import os
import time

from machine.setup.browser_login import browser_cdp
from machine import openclaw_gateway, openclaw_use
from machine.credentials import openclaw_side

LAYER = 3
LOG = logging.getLogger('personal-assistant')
PROTOCOL = 4  # the Gateway's; a test compares it with the pinned OpenClaw's
NO_ANSWER = (OSError, ValueError, TypeError, AttributeError, KeyError, browser_cdp.CdpError)
USAGE_WAIT = 30  # seconds: OpenClaw asks ChatGPT itself for it


def key(found):
    """What opens this computer's Gateway, from its settings (OpenClaw's own order: docs/gateway/remote.md there). ValueError with the
    setting's name where we can never ask it: a secret kept elsewhere, TLS, a proxy that signs people in, or another computer's."""
    gateway = found.get('gateway') or {}
    auth, tls = gateway.get('auth') or {}, gateway.get('tls') or {}
    if '$include' in gateway or '$include' in auth or '$include' in tls:
        raise ValueError('gateway')
    if gateway.get('mode') == 'remote' or os.environ.get('OPENCLAW_GATEWAY_URL'):
        raise ValueError('gateway.mode')
    if tls.get('enabled'):
        raise ValueError('gateway.tls')
    mode = auth.get('mode') or ('password' if auth.get('password') and not auth.get('token') else 'token')
    if mode == 'none':
        return {}
    if mode not in ('token', 'password'):
        raise ValueError('gateway.auth.mode')
    secret = auth.get(mode) or os.environ.get(f'OPENCLAW_GATEWAY_{mode.upper()}')
    if not isinstance(secret, str) or '${' in secret or not secret.strip():
        raise ValueError(f'gateway.auth.{mode}')
    return {mode: secret.strip()}


@contextlib.contextmanager
def line(config, port, wait):
    """A connection to it, for `wait` seconds in all: asked(method, params) gives the answer, asked.can
    says what it answers. One of NO_ANSWER when there is none."""
    openclaw_use.note()
    until, path = time.monotonic() + wait, openclaw_side.settings_file(config)
    opens = key(json.loads(path.read_text(encoding='utf-8')))
    socket, count = browser_cdp._Socket(f'http://127.0.0.1:{port}', '', wait, path='/'), 0

    def heard(is_it):
        while True:
            socket.sock.settimeout(max(0.01, until - time.monotonic()))
            said = json.loads(socket.receive())
            if is_it(said):
                return said

    def asked(method, params):
        nonlocal count
        count += 1
        ident = str(count)
        socket.send(json.dumps({'type': 'req', 'id': ident, 'method': method, 'params': params}))
        said = heard(lambda m: m.get('type') == 'res' and m.get('id') == ident)
        if said.get('ok') is not True:
            raise ValueError('refused')
        return said['payload']
    try:
        heard(lambda m: m.get('event') == 'connect.challenge')
        hello = asked('connect', {'minProtocol': PROTOCOL, 'maxProtocol': PROTOCOL, 'role': 'operator', 'scopes': ['operator.admin'], 'caps': [], 'auth': opens,
                                  'client': {'id': 'gateway-client', 'version': '1', 'platform': os.name, 'mode': 'backend'}})  # as model-run-service.mjs
        can = (hello.get('features') or {}).get('methods')
        asked.can = can if isinstance(can, list) else []  # what it answers, by its own word
        yield asked
    finally:
        socket.close()


def usage(config):
    """How much of the ChatGPT plan is used, while the Gateway runs for that sign-in alone (openclaw_off.lean): the answer
    model_usage.usage_status gets from the `openclaw` command otherwise. None: no answer. It names the account: never logged."""
    try:
        with line(config, openclaw_gateway.port(config), USAGE_WAIT) as asked:
            found = asked('usage.status', {})
        return found if isinstance(found, dict) else None
    except NO_ANSWER as error:
        LOG.warning('plan usage not read error=%s', type(error).__name__)
        return None
