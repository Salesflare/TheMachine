"""Which model the owner's Claude plan really gives for work that is set to one: a plan can lack the model that is chosen here.
Then the next one of STAND_INS does it on the same sign-in, as chatgpt_plan.there does on a ChatGPT plan: only when Anthropic says
that the model isn't there, never at a limit, a timeout or an outage, for those pass and the model stays. Remembered for a day, or
until another sign-in; then the chosen one is asked again. Settings, Model says which one does the work (instead).

The newest ones are also refused to an organization whose data Anthropic doesn't keep for 30 days (refused). Then Opus 5.5 does the
work, also on an API key and beside OpenClaw, which has no way around it."""
from __future__ import annotations

import hashlib
import re
import threading
import time

from machine import claude_signin, openclaw_off

LAYER = 1
STAND_INS = ('claude-sonnet-5-6', 'claude-haiku-5-5')  # today's, from https://platform.claude.com/docs/en/models/overview
KEPT = 86400  # seconds
UNKEPT = re.compile(r'must have data retention enabled|data retention mode \S+ is not available for this model')  # the second in the `claude` program 2.1.358
NEWEST, BEFORE = ('claude-opus-5-6', 'claude-fable-'), 'claude-opus-5-5'  # those that need the data kept, and the one that doesn't
_lock = threading.Lock()
_lacks = {}  # (model, on a key) -> (when, the sign-in or the key it was said to)


def bare(model):
    """'claude-cli/claude-opus-5-5@profile': claude-opus-5-5."""
    return str(model or '').split('/', 1)[-1].split('@', 1)[0]


def refused(error):
    """Whether an error of Anthropic's says that the model needs the data kept, a 400 that only its words tell from the others:
    https://platform.claude.com/docs/en/manage-claude/api-and-data-retention#model-specific-data-retention-requirements"""
    return bool(UNKEPT.search(str(error or '')))


def kept_from(line):
    """The model that the owner's organization doesn't let them use, from a line of the `claude` program (2.1.358), or None. The program
    then goes to one it picks itself, a Sonnet for an Opus: its answer isn't of the model that was asked for."""
    found = line.get('model_restriction')
    return found.get('requested_model') if isinstance(found, dict) else None


def _said_to(key):
    return hashlib.sha256(key.encode()).hexdigest() if key else claude_signin.stamp()


def lacks(model, key=''):
    """Anthropic said that this plan, or the account of this API key, doesn't have the model."""
    with _lock:
        _lacks[bare(model), bool(key)] = time.monotonic(), _said_to(key)


def lacking(model, key=''):
    with _lock:
        at, said_to = _lacks.get((bare(model), bool(key)), (None, None))
    return at is not None and time.monotonic() - at < KEPT and said_to == _said_to(key)


def there(config, model, key=''):
    """The model for work that is set to `model`: that one, or while the plan lacks it the first stand-in it has, never one above it.
    None: none is left. On a key, and where OpenClaw is, only BEFORE stands in: the rest is the owner's fallback's or OpenClaw's, as before."""
    name = bare(model)
    if not lacking(name, key):
        return name
    after = (BEFORE,) if name.startswith(NEWEST) else ()
    if not key and openclaw_off.on(config):
        after += () if 'haiku' in name else STAND_INS[1:] if name == STAND_INS[0] else STAND_INS
    return next((other for other in after if not lacking(other, key)), None)


def said_no(model):
    """Whether Anthropic turned this model down here in the last day, on a plan or a key: an answer to a question on it came from another."""
    with _lock:
        return any(name == bare(model) and time.monotonic() - at < KEPT for (name, _), (at, _) in _lacks.items())


def on_a_key():
    """Whether an API key was refused a model since the app began: only then is it worth a look which one does the work."""
    with _lock:
        return any(key for _, key in _lacks)


def reset():
    with _lock:
        _lacks.clear()
