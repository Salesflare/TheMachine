"""Which model the owner's Claude plan really gives for work that is set to one: a plan can lack the model that is chosen here.
Then the next one of STAND_INS does it on the same sign-in, as chatgpt_plan.there does on a ChatGPT plan: only when Anthropic says
that the model isn't there, never at a limit, a timeout or an outage, for those pass and the model stays. Remembered for a day, or
until another sign-in; then the chosen one is asked again. Settings, Model says which one does the work (instead)."""
from __future__ import annotations

import threading
import time

from machine import claude_signin, openclaw_off

LAYER = 1
STAND_INS = ('claude-sonnet-5-6', 'claude-haiku-5-5')  # today's, from https://platform.claude.com/docs/en/models/overview
KEPT = 86400  # seconds
_lock = threading.Lock()
_lacks = {}  # model -> (when, the sign-in it was said to: claude_signin.stamp)


def bare(model):
    """'claude-cli/claude-opus-5-5@profile': claude-opus-5-5."""
    return str(model or '').split('/', 1)[-1].split('@', 1)[0]


def lacks(model):
    """Anthropic said that this plan doesn't have the model."""
    with _lock:
        _lacks[bare(model)] = time.monotonic(), claude_signin.stamp()


def lacking(model):
    with _lock:
        at, signed = _lacks.get(bare(model), (None, None))
    return at is not None and time.monotonic() - at < KEPT and signed == claude_signin.stamp()


def there(config, model):
    """The model for work that is set to `model`: that one, or while the plan lacks it the first stand-in it has, never one above it.
    None: none is left. Where OpenClaw is, it takes what this plan lacks, as before."""
    name = bare(model)
    if not lacking(name):
        return name
    if not openclaw_off.on(config):
        return None
    after = () if 'haiku' in name else STAND_INS[1:] if name == STAND_INS[0] else STAND_INS
    return next((other for other in after if not lacking(other)), None)


def reset():
    with _lock:
        _lacks.clear()
