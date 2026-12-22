"""One model turn for an experiment, only on a route shown to give the model no tools: what a turn reads may try to talk it
into something, so it must have nothing to do it with.

- A Claude sign-in: Claude Code says which tools it has in its first line, before it asks the model. The turn goes on only
  when that list is empty (claude_print.without_tools).
- OpenClaw's one-shot turn (and the sign-in service's own copy of it, model_direct.py, whose request this app builds): only
  on the versions in PROVEN. tests/test_experiments_turns.py runs a Gateway of each against a stand-in model and reads what
  the model was sent: no tools, next to an ordinary turn that has them. A new pin has to pass there to be added here.

Anything else raises NotShown: no turn, and the goal says so."""
from __future__ import annotations

import subprocess

import claude_print
import help_chat
import model_service

PROVEN = frozenset({'2026.11.10', '2026.11.33'})


class NotShown(Exception):
    """This Machine's model route wasn't shown to come without tools."""


def shown(config, model=None):
    """Raises NotShown unless this route may be asked. Once per look: OpenClaw doesn't change version under a turn."""
    if claude_print.ref(config, model):
        return
    try:
        from machine import openclaw_update  # noqa: PLC0415 - it needs fcntl, which Windows doesn't have
    except ImportError:
        raise NotShown('no fcntl') from None
    if openclaw_update.version() not in PROVEN:
        raise NotShown('openclaw')


def ask(config, text, model=None, timeout=240, usage=None):
    """The reply's text, after shown(). Raises NotShown, or help_chat.Unavailable as any one-shot turn."""
    claude = claude_print.ref(config, model)
    if claude:
        try:
            return claude_print.without_tools(config, text, claude, timeout=timeout)
        except claude_print.HasTools:
            raise NotShown('claude') from None
        except subprocess.TimeoutExpired:
            raise help_chat.too_long() from None
        except claude_print.Failed:
            raise help_chat.Unavailable(help_chat.t('Help can’t reach your model right now.')) from None
    return model_service.run(config, text, model, timeout=timeout, usage=usage, purpose='experiments')
