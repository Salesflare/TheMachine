"""A one-shot call in our own engine: text in, text out, no tools, no session, nothing kept. The way of model_service.run
while `own_loop` is on and `own_loop_kinds` names `once`, before its other ways, with their contract (model_key.run): Down leaves the turn to them, and it
is raised only while nothing of an answer had begun; after that the turn is never sent again: it would be paid twice.
It can have pictures with it, or a look on the web by the provider itself: Down where this model or provider can't.

What it shares with the direct calls of machine/models/key.py: the check that the turn goes nowhere but where the owner's setup
sends it (same_route), how many go at once, and the rest after a provider's "too many"."""
from __future__ import annotations

import base64
import dataclasses
import queue
import time
import uuid

from machine.help import chat as help_chat
from machine.models import direct as model_direct
from machine.models import key as model_key
import models
from machine import feature_flags, openclaw_off
from machine.config import LOG
from machine.engine import host, kinds
from machine.engine.route import on_same_key, proven, reads_pictures, route, settings, way_to
from machine.engine.thinking import ELSEWHERE

FLAG = 'own_loop'
LATE = 5  # seconds after the engine's own limit, for its last line to come


def takes(config, model=None, purpose=None):
    return feature_flags.on(config, FLAG) and kinds.on(config, 'once', purpose) and '/' in str(model or models.openclaw_model(config) or '')


def way(config, model, thinking, images=(), search=False):
    """The Route of this turn, with the thinking level as its provider takes it (thinking.py), or Down: a provider the engine
    doesn't know, or an agent that could answer elsewhere. A level only OpenClaw can place is OpenClaw's; without OpenClaw
    the turn goes with none said, and the model thinks as much as it does by itself."""
    ref = str(model or models.openclaw_model(config) or '')
    model_key.same_route(settings(config), ref)
    found = route(config, *ref.split('/', 1), asked=thinking)
    if found is None and openclaw_off.on(config):
        found = way_to(config, *ref.split('/', 1), asked=thinking)
        found = found and found.effort == ELSEWHERE and proven(config, dataclasses.replace(found, effort=None)) or None
    if found is None:
        raise model_direct.Down('route')
    if found.api in ('chatgpt', 'claude'):
        raise model_direct.Down('sign_in')  # a plan has its own way for these (machine/chatgpt_plan.py, machine/models/claude_print.py)
    if images and not reads_pictures(config, found):
        raise model_direct.Down('images')
    if search and not found.searches():
        raise model_direct.Down('search')
    return found


def run(config, text, model=None, thinking=None, timeout=120, usage=None, purpose=None, on_text=None, engine=None, images=(), search=False, work=None):
    """One turn's reply text. images: (bytes, type) of each picture. search: the provider may look on the web for it.
    work: what it is for, one word, said to Included AI only (Route.for_work).
    Raises Down (nothing answered) or help_chat.Unavailable (it had begun, or nobody knows)."""
    try:
        found = way(config, model, thinking, images, search)
        if model_key.resting(found.base_url):
            raise model_direct.Down('resting')
        began = time.monotonic()
        # full: OpenClaw takes it at once; where that is off nobody does, so it waits for a place, in its own time
        if not model_key.FREE.acquire(timeout=max(0, float(timeout) / 2) if openclaw_off.on(config) else 0):
            raise model_direct.Down('busy')
        try:
            left = lambda: float(timeout) - (time.monotonic() - began)  # noqa: E731
            try:
                return _asked(engine or host.of(config), found.for_work(work), text, left(), usage, purpose, on_text, images, search)
            except model_direct.Down as down:
                if not (other := on_same_key(config, found, str(down), thinking)):
                    raise
            return _asked(engine or host.of(config), other.for_work(work), text, left(), usage, purpose, on_text, images, search)
        finally:
            model_key.FREE.release()
    except model_direct.Down as down:
        LOG.info('one-shot left by the engine code=%s', down)
        raise


def _asked(engine, found, text, timeout, usage, purpose, on_text, images, search):
    kind, ref, rid, lines = kinds.KINDS['once'], f'{found.provider}/{found.model}', 'once-' + uuid.uuid4().hex, queue.SimpleQueue()
    until = time.monotonic() + float(timeout)
    try:
        engine.start(rid, {'route': found.told(), 'instructions': kind.who.format(ref=ref), 'message': text, 'tools': [], 'items': [],
                           # the key is this Machine's own: hashed with the purpose, so no two Machines share one
                           'cache_key': model_direct.cache_key(found.key, purpose, ref), 'max_output': min(model_key.MAX_OUTPUT, found.window // 4),
                           'seconds': float(timeout), 'rounds': kind.rounds, 'tries': 1, 'last': kind.last, 'fold': kind.fold,
                           'stream': bool(on_text), 'images': [f'data:{mime};base64,{base64.b64encode(data).decode()}' for data, mime in images],
                           'search': search}, lines.put)
    except (OSError, RuntimeError):
        raise model_direct.Down('engine') from None  # it isn't there: nothing was asked
    written, asked = '', {}
    while True:
        try:
            said = lines.get(timeout=max(0, until + LATE - time.monotonic()))
        except queue.Empty:
            engine.send({'type': 'stop', 'run': rid})
            raise help_chat.too_long() from None
        if said['type'] == 'asked':
            asked = said
        elif said['type'] == 'text' and on_text:
            written = '' if said.get('again') else written + str(said.get('text') or '')
            on_text(written)
        elif said['type'] == 'done':
            break
    if said['status'] == 'timed_out':
        raise help_chat.too_long()
    if said['status'] == 'error' and asked.get('error') and not asked.get('began'):
        if asked['error'] in ('rate_limited', 'usage_limited'):
            model_key.rest(found.base_url)
        raise model_direct.Down(asked['error'])
    used = asked.get('usage') or {}
    if usage is not None and used:
        cached = used.get('cached') or 0
        usage.append({'provider': found.provider, 'model': found.model, 'input': max(0, (used.get('input') or 0) - cached), 'cached': cached,
                      'output': used.get('output') or 0})
    if said['status'] != 'ok' or said.get('cut') or not said.get('text'):
        raise model_direct.gone()  # it broke off, or the engine went: it may have been paid for, so never again
    return said['text']
