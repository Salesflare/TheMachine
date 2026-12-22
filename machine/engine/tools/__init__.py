"""The tools of a run: which ones it has, and the one way to call one. Every call passes a gate that decides as OpenClaw's
plugin does for the same run, nothing wider and nothing tighter; without its yes nothing is done.

A run here is anything with job, session (the job its session began with), kind (machine/engine/kinds) and act(name, args)
(an action of the app's)."""
from __future__ import annotations

from machine.engine import gate

LAYER = 3
SIGNALS = {gate.NAME: gate}


def tools_for(kind, owner_choices=None):
    """What the model is told it has: [{'name', 'description', 'parameters'}], in the same order every time, for the prompt
    cache. owner_choices: what the owner switched on or off (skills, tool servers); nothing depends on it yet."""
    return [SIGNALS[name].TOOL for name in kind.tools]


def together(run, name, arguments):
    """Whether this call only looks: it may run beside others asked for in the same answer."""
    return gate.together(name, arguments)


def call(run, call_id, name, arguments):
    """One tool call of the model's: decided on, written down and done. Returns the text the model gets."""
    return gate.call(run.act, run.job, run.kind.session + run.session, call_id, name, arguments)
