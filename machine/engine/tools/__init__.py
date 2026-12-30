"""The tools of a run: which ones it has, and the one way to call one. Every call passes a gate that decides as OpenClaw's
plugin does for the same run, nothing wider and nothing tighter; without its yes nothing is done.

A run here is anything with job, session (the job its session began with), kind (machine/engine/kinds), act(name, args)
(an action of the app's), config, config_path and told (machine/engine/runner.py Run).

- `policy.py`: one table of what each kind of run may do, and the decision on one call;
- `shell.py`, `addresses.py`: what a command does, and which web addresses a run nobody watches may open;
- `js.py`: JavaScript's reading of a pattern and an address, since the same rules run in the OpenClaw plugin;
- `documents.py`: PDFs, Office files and pictures for `read`; an answer with `.image` (bytes) takes that picture along;
- `owner_settings.py`: what the owner switched off in OpenClaw, which is off here too;
- one module per tool, in MODULES. It never decides what is allowed (the gate did). It has:
  `has(name)`: whether this name is its;
  `tools(kind, owner_choices)`: what the model is told, [{'name', 'description', 'parameters'}];
  `looks(name, params)`: whether the call only looks, so it may run beside others;
  `do(run, name, params)`: does it and returns the text the model gets; a ValueError's words go to the model;
  and, if it needs them, `over(run, blocked)`: the run is over, let go of what it held, without waiting;
  `unwrapped(name, arguments)`: the tool really called, when the call came wrapped in another;
  `kept_call(run, params)` and `kept_text(run, text)`: a call and an answer as they may be saved."""
from __future__ import annotations

import fnmatch
import json
import logging

from machine.engine import codes, gate
from machine.engine.tools import browser, commands, connector_files, files, hand_over, lookups, mcp, memory, notes, owner_settings, page_maker, pages, search, signals, web

LAYER = 3
LOG = logging.getLogger(__name__)
MODULES = [signals, memory, files, commands, search, web, browser, lookups, notes, mcp, hand_over, pages, page_maker, connector_files]


def _module(run, name):
    """The module of a tool this kind of run has. One its list doesn't name is no tool of it, whatever the model writes."""
    if not _named(run.kind, name) or switched(run).off(name):
        return None
    return next((module for module in MODULES if module.has(name)), None)


def switched(run):
    """What the owner switched off in OpenClaw, as it was when this run first asked."""
    if getattr(run, 'switched', None) is None:
        run.switched = owner_settings.of(run.config, getattr(run, 'way', None), getattr(getattr(run, 'kind', None), 'skills', True))
    return run.switched


def _named(kind, name):
    return any(fnmatch.fnmatchcase(name, named) for named in kind.tools)


def tools_for(kind, owner_choices=None):
    """What the model is told it has: [{'name', 'description', 'parameters'}], in the same order every time, for the prompt
    cache: the tools the kind names (a name, or `linear__*`), less what is off in owner_choices (owner_settings.of)."""
    stand_in = hand_over.stands_in(kind, owner_choices)
    return [tool for module in MODULES for tool in ([hand_over.STAND_IN] if module is browser and stand_in else module.tools(kind.name, owner_choices))
            if _named(kind, tool['name']) and (tool is hand_over.STAND_IN or not (owner_choices and owner_choices.off(tool['name'])))]


def together(run, name, arguments):
    """Whether this call only looks: it may run beside others asked for in the same answer."""
    name, arguments = _unwrapped(name, arguments)
    if name == hand_over.BROWSER and hand_over.stands_in(run.kind, switched(run)):
        return False
    module = _module(run, name)
    try:
        return module is None or module.looks(name, gate.parsed(arguments))
    except gate.Refused:
        return True


def only_looks(name, params):
    """Whether a call of this name only looks, whether or not the run has the tool. False for one that isn't ours."""
    module = next((module for module in MODULES if module.has(name)), None)
    return module is not None and bool(module.looks(name, params))


def call(run, call_id, name, arguments):
    """One tool call of the model's: decided on, written down and done. Returns the text the model gets."""
    name, arguments = _unwrapped(name, arguments)
    if name == hand_over.BROWSER and hand_over.stands_in(run.kind, switched(run)):
        if not switched(run).openclaw:  # nobody to hand it to
            return json.dumps({'error': hand_over.OFF.format(', '.join(switched(run).why('browser')))}, ensure_ascii=False)
        try:
            asked = gate.parsed(arguments)
        except gate.Refused as refused:
            return json.dumps({'error': str(refused)}, ensure_ascii=False)
        notes = asked.pop('notes', None)
        name, arguments = hand_over.NAME, json.dumps(hand_over.instead(notes, browser.kept_call(run, asked)), ensure_ascii=False)
    return gate.call(run, call_id, name, arguments, _module(run, name))


def kept(run, item):
    item = _kept(run, item)
    if item.get('type') == 'call' and getattr(run, 'codes', None):  # as JSON, also where it is a bare number
        try:
            return {**item, 'arguments': json.dumps(codes.clean(run, gate.parsed(item.get('arguments'))), ensure_ascii=False)}
        except gate.Refused:
            return {**item, 'arguments': '{}'}
    return codes.clean(run, item)


def _kept(run, item):
    """An item of the run's conversation as it may be saved: what its tools keep out of every record is left out."""
    if item.get('type') == 'call':
        name, arguments = _unwrapped(item.get('name'), item.get('arguments'))
        module = next((m for m in MODULES if hasattr(m, 'kept_call') and m.has(name)), None)
        try:
            return {**item, 'arguments': json.dumps(module.kept_call(run, gate.parsed(arguments)), ensure_ascii=False)} if module else item
        except gate.Refused:  # no JSON: nothing is done with it, and nobody can say what is in it
            return {**item, 'arguments': '{}'}
    for module in MODULES:
        for key in ('text', 'output'):
            if hasattr(module, 'kept_text') and isinstance(item.get(key), str):
                item = {**item, key: module.kept_text(run, item[key])}
    return item


def close(run, blocked=False):
    """The run is over, for whatever reason: what its tools still hold ends too (its commands). Never raises, never waits."""
    for module in MODULES:
        try:
            getattr(module, 'over', lambda *_: None)(run, blocked)
        except Exception as error:  # noqa: BLE001 - the others still have to let go
            LOG.error('engine tool close failed module=%s error=%s', module.__name__, type(error).__name__)


def _unwrapped(name, arguments):
    """The tool a call is really for, before the gate and the to-do's steps see it (a tool found by the small search)."""
    for module in MODULES:
        if hasattr(module, 'unwrapped'):
            name, arguments = module.unwrapped(name, arguments)
    return name, arguments
