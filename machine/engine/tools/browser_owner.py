"""Whether the owner has taken control of the assistant's browser in OpenClaw's Browser panel. OpenClaw's own tool then gives no
click or key; ours reaches the same Chrome without it, so it asks. Only the Gateway knows: it is asked over its own protocol
(docs/gateway/protocol/handshake.md there), as this computer's own helpers do, one short connection a question. It only looks
(GET /control), and never takes or releases control. No answer, whatever the reason, is no "nobody": then the run waits."""
from __future__ import annotations

import shutil
import threading
import time

from machine import openclaw_gateway, openclaw_off
from machine.engine import gateway_ask
from machine.engine.gateway_ask import key

LAYER = 3
FRESH = 1     # seconds an answer counts
WAIT = 8      # for one: a Gateway that is busy can hold everyone up for seconds
KEPT = 24 * 3600
_had = [None]  # when a run last found the owner in control, for the runs after it as well


def here(config):
    """Whether there is an OpenClaw here that we ask about the browser: not one that is off on purpose and stopped, nor one that The Machine
    doesn't use."""
    return not openclaw_off.unused(config) and not openclaw_gateway.gone(config) and bool(shutil.which(str((config or {}).get('openclaw') or 'openclaw')))


def never(config, found):
    """The setting that keeps us from ever asking who has control: such a run belongs on OpenClaw (owner_settings). '' when we can."""
    try:
        if here(config):
            key(found)
    except ValueError as setting:
        return str(setting)
    return ''


def had_it(since):
    """Whether the owner had control after `since` (time.monotonic), as far as a run saw it, in the last day."""
    at = _had[0]
    return at is not None and at > since and time.monotonic() - at < KEPT


class Owner:
    """Called: True when the owner has control, False when nobody has, None when that can't be seen."""

    def __init__(self, config):
        self.config, self.lock, self.port, self.said, self.at = config or {}, threading.Lock(), None, None, 0

    def __call__(self):
        with self.lock:
            if self.said is None or time.monotonic() - self.at > FRESH:
                self.said = self._see()
                self.at = time.monotonic()
            if self.said:
                _had[0] = self.at
            return self.said

    def _see(self):
        if not here(self.config):
            return False  # no OpenClaw here, so no panel
        try:
            self.port = self.port or openclaw_gateway.port(self.config)
            return self._ask()
        except gateway_ask.NO_ANSWER:
            return None

    def _ask(self):
        with gateway_ask.line(self.config, self.port, WAIT) as asked:
            if asked.can and 'browser.request' not in asked.can:
                return False  # it runs without its browser plugin, so it has no panel; by what it says, not by its settings, which can be newer than it
            said = asked('browser.request', {'target': 'host', 'method': 'GET', 'path': '/control', 'query': {'profile': 'openclaw'}, 'timeoutMs': WAIT * 1000})
        return said['controlled'] if isinstance(said.get('controlled'), bool) else None
