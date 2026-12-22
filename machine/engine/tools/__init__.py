"""The tools of a run: which ones it has, and the one way to call one. Every call passes a gate that decides as OpenClaw's
plugin does for the same run, nothing wider and nothing tighter; without its yes nothing is done.

A run here is anything with job, session (the job its session began with), kind (machine/engine/kinds), act(name, args)
(an action of the app's), config, config_path and told (machine/engine/runner.py Run).

- `policy.py`: one table of what each kind of run may do, and the decision on one call;
- `shell.py`, `addresses.py`: what a command does, and which web addresses a run nobody watches may open;
- `js.py`: JavaScript's reading of a pattern and an address, since the same rules run in the OpenClaw plugin;
- one module per tool, in MODULES. It never decides what is allowed (the gate did). It has:
  `has(name)`: whether this name is its;
  `tools(kind, owner_choices)`: what the model is told, [{'name', 'description', 'parameters'}];
  `looks(name, params)`: whether the call only looks, so it may run beside others;
  `do(run, name, params)`: does it and returns the text the model gets; a ValueError's words go to the model."""
from __future__ import annotations

import fnmatch

from machine.engine import gate
from machine.engine.tools import files, memory, signals, web

LAYER = 3
MODULES = [signals, memory, files, web]


def _module(name):
    return next((module for module in MODULES if module.has(name)), None)


def tools_for(kind, owner_choices=None):
    """What the model is told it has: [{'name', 'description', 'parameters'}], in the same order every time, for the prompt
    cache: the tools the kind names (a name, or `linear__*`). owner_choices: what the owner switched on or off (skills,
    tool servers); nothing depends on it yet."""
    return [tool for module in MODULES for tool in module.tools(kind.name, owner_choices)
            if any(fnmatch.fnmatchcase(tool['name'], named) for named in kind.tools)]


def together(run, name, arguments):
    """Whether this call only looks: it may run beside others asked for in the same answer."""
    module = _module(name)
    try:
        return module is None or module.looks(name, gate.parsed(arguments))
    except gate.Refused:
        return True


def call(run, call_id, name, arguments):
    """One tool call of the model's: decided on, written down and done. Returns the text the model gets."""
    return gate.call(run, call_id, name, arguments, _module(name))
