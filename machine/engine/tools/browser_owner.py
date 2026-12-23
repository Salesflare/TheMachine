"""Whether the owner has taken control of the assistant's browser in OpenClaw's Browser panel. OpenClaw's own tool then gives no
click or key; ours reaches the same Chrome without it, so it asks. Only the Gateway knows: it is asked over its own protocol
(docs/gateway/protocol/handshake.md there), as this computer's own helpers do, one short connection a question. It only looks
(GET /control), and never takes or releases control. No answer, whatever the reason, is no "nobody": then the run waits."""
from __future__ import annotations

import json
import os
import shutil
import threading
import time

from browser_login import browser_cdp
from machine import openclaw_gateway, openclaw_off
from machine.credentials import openclaw_side

LAYER = 3
PROTOCOL = 4  # the Gateway's; a test compares it with the pinned OpenClaw's
FRESH = 1     # seconds an answer counts
WAIT = 8      # for one: a Gateway that is busy can hold everyone up for seconds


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


def here(config):
    """Whether there is an OpenClaw here that can have the browser: not one that is off on purpose and stopped, nor a lean one."""
    return not openclaw_gateway.gone(config) and not without_browser(config) and bool(shutil.which(str((config or {}).get('openclaw') or 'openclaw')))


def without_browser(config):
    """Whether OpenClaw's Gateway is lean and leaves its browser out (a plugin of its own; machine/openclaw_lean.py): then it has no
    panel to take control in and can't be asked. By its settings, as it starts with them."""
    if not openclaw_off.lean(config):
        return False
    try:
        allowed = json.loads(openclaw_side.settings_file(config).read_text(encoding='utf-8'))['plugins']['allow']
        return isinstance(allowed, list) and 'browser' not in allowed
    except (OSError, ValueError, KeyError, TypeError):
        return False


def never(config, found):
    """The setting that keeps us from ever asking who has control: such a run belongs on OpenClaw (owner_settings). '' when we can."""
    try:
        if here(config):
            key(found)
    except ValueError as setting:
        return str(setting)
    return ''


class Owner:
    """Called: True when the owner has control, False when nobody has, None when that can't be seen."""

    def __init__(self, config):
        self.config, self.lock, self.port, self.said, self.at = config or {}, threading.Lock(), None, None, 0

    def __call__(self):
        with self.lock:
            if self.said is None or time.monotonic() - self.at > FRESH:
                self.said = self._see()
                self.at = time.monotonic()
            return self.said

    def _see(self):
        if not here(self.config):
            return False  # no OpenClaw here, so no panel
        try:
            self.port = self.port or openclaw_gateway.port(self.config)
            return self._ask()
        except (OSError, ValueError, TypeError, AttributeError, KeyError, browser_cdp.CdpError):
            return None

    def _ask(self):
        until, path = time.monotonic() + WAIT, openclaw_side.settings_file(self.config)
        opens = key(json.loads(path.read_text(encoding='utf-8')))
        line = browser_cdp._Socket(f'http://127.0.0.1:{self.port}', '', WAIT, path='/')
        try:
            def heard(is_it):
                while True:
                    line.sock.settimeout(max(0.01, until - time.monotonic()))
                    said = json.loads(line.receive())
                    if is_it(said):
                        return said

            def asked(ident, method, params):
                line.send(json.dumps({'type': 'req', 'id': ident, 'method': method, 'params': params}))
                said = heard(lambda m: m.get('type') == 'res' and m.get('id') == ident)
                if said.get('ok') is not True:
                    raise ValueError('refused')
                return said['payload']
            heard(lambda m: m.get('event') == 'connect.challenge')
            asked('1', 'connect', {'minProtocol': PROTOCOL, 'maxProtocol': PROTOCOL, 'role': 'operator', 'scopes': ['operator.admin'], 'caps': [], 'auth': opens,
                                   'client': {'id': 'gateway-client', 'version': '1', 'platform': os.name, 'mode': 'backend'}})  # as model-run-service.mjs
            said = asked('2', 'browser.request', {'target': 'host', 'method': 'GET', 'path': '/control', 'query': {'profile': 'openclaw'}, 'timeoutMs': WAIT * 1000})
            return said['controlled'] if isinstance(said.get('controlled'), bool) else None
        finally:
            line.close()
