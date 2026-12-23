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
from machine import openclaw_gateway
from machine.credentials import openclaw_side

LAYER = 3
PROTOCOL = 4  # the Gateway's; a test compares it with the pinned OpenClaw's
FRESH = 1     # seconds an answer counts
WAIT = 8      # for one: a Gateway that is busy can hold everyone up for seconds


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
        if not shutil.which(str(self.config.get('openclaw') or 'openclaw')):
            return False  # no OpenClaw here, so no panel
        try:
            self.port = self.port or openclaw_gateway.port(self.config)
            return self._ask()
        except (OSError, ValueError, TypeError, AttributeError, KeyError, browser_cdp.CdpError):
            return None

    def _ask(self):
        until = time.monotonic() + WAIT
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
            asked('1', 'connect', {'minProtocol': PROTOCOL, 'maxProtocol': PROTOCOL, 'role': 'operator', 'scopes': ['operator.admin'], 'caps': [], 'auth': self._key(),
                                   'client': {'id': 'gateway-client', 'version': '1', 'platform': os.name, 'mode': 'backend'}})  # as model-run-service.mjs
            said = asked('2', 'browser.request', {'target': 'host', 'method': 'GET', 'path': '/control', 'query': {'profile': 'openclaw'}, 'timeoutMs': WAIT * 1000})
            return said['controlled'] if isinstance(said.get('controlled'), bool) else None
        finally:
            line.close()

    def _key(self):
        """The Gateway's own token or password, from the same places its helpers here read (helpers/chat-history-run.mjs)."""
        auth = (json.loads(openclaw_side.settings_file(self.config).read_text(encoding='utf-8')).get('gateway') or {}).get('auth') or {}
        found = {'token': os.environ.get('OPENCLAW_GATEWAY_TOKEN') or auth.get('token'), 'password': os.environ.get('OPENCLAW_GATEWAY_PASSWORD') or auth.get('password')}
        return {k: v for k, v in found.items() if isinstance(v, str) and v}
