"""A WhatsApp photo read by the Machine's own model (`describe`), and a picture by our own engine (`by_our_engine`): what is asked,
of which model, and what it said. What is kept of it, and where, is machine/sources/whatsapp_images.py."""
from __future__ import annotations

import json
import logging
import re
import subprocess
import time
from pathlib import Path

from machine.models import claude_print
from machine import chatgpt_plan, openclaw_cli
from machine.sources import enrichment
from machine.sources import whatsapp_images

LOG = logging.getLogger('personal-assistant')


class SignedOut(Exception):
    """Claude Code said its sign-in can't be used: nothing was read, and the photo waits for it (describe)."""


def reached(answer):
    """The models OpenClaw's image routing tried that didn't answer, in order, as `provider/model` refs: its answer's
    `attempts` when one answered, else the models its error names ("All image models failed (2): a/x: ... | b/y: ...",
    or "Image model failed (a/x): ...")."""
    if answer.get('ok'):
        return [f"{a['provider']}/{a['model']}" for a in answer.get('attempts') or ()
                if isinstance(a, dict) and isinstance(a.get('provider'), str) and isinstance(a.get('model'), str)]
    message = str((answer.get('error') or {}).get('message') or '') if isinstance(answer.get('error'), dict) else ''
    found = re.match(r'All image models failed \(\d+\): (.*)', message, re.S)
    if found:
        return list(dict.fromkeys(m[1] for part in found[1].split(' | ') if (m := re.match(r'([A-Za-z0-9_.-]+/[A-Za-z0-9_.:@-]+): ', part))))
    single = re.search(r'Image model failed \(([A-Za-z0-9_.-]+/[A-Za-z0-9_.:@-]+)\)', message)
    return [single[1]] if single else []


def way_of(config, model, asked=False):
    """Which way of The Machine's own reads a picture on this model (`provider/model`), now: 'claude' (Claude Code), 'plan' (this app's
    ChatGPT sign-in), 'engine' (a key, Included AI, or the ChatGPT sign-in OpenClaw keeps), or '' for none. asked: the owner waits for it,
    so a ChatGPT plan needs no second yes. The engine does pictures whatever `own_loop_kinds` says; `own_loop: false` in config.json
    keeps it out."""
    from machine.credentials import own_chatgpt
    from machine.models import direct as model_direct
    config = config or {}
    if not model or 'spark' in model:  # Spark reads words only
        return ''
    if claude_print.ref(config, model):
        return 'claude'
    if chatgpt_plan.takes(config, model):
        try:
            own_chatgpt.access(config, not asked)
            return 'plan'
        except own_chatgpt.Refused:
            pass
    if config.get('own_loop') is False:
        return ''
    from machine.engine.kinds import once
    try:
        once.way(config, model, None, images=True)
        return 'engine'
    except model_direct.Down:
        return ''


def own_models(config, asked=False):
    """The models that read a picture here without OpenClaw, in the order they are asked: the image models the owner chose in OpenClaw,
    the main sign-in's small model, the background or main model, the owner's fallbacks for background work, and Included AI where it is
    set up beside another."""
    import model_fallback
    import models
    small, swap = models.small_model(config), models.background_model(config)
    main, fallbacks = model_fallback.configured(config)
    refs = [*models.image_route(config), small and small[0], '/'.join(swap) if swap else main, *model_fallback.separate(main, fallbacks, config),
            f'{models.INCLUDED}/{models.SMALL_MODELS[models.INCLUDED]}' if models.included_beside(config) else None]
    return [ref for ref in dict.fromkeys(refs) if ref and way_of(config, ref, asked)]


def by_our_engine(config, prompt, path, model, timeout, purpose, seen=None, thinking=None, asked=False):
    """What a model says about one picture on this app's own ChatGPT sign-in or by The Machine's own engine (way_of). None: not
    taken, or not reached, so another model may be asked. '' when an answer had begun and broke off, or the plan is at its
    limit: it may have been paid for."""
    from machine.help import chat as help_chat
    from machine.models import direct as model_direct
    way, used = way_of(config, model, asked), []
    if way not in ('plan', 'engine'):
        return None
    began, status = time.monotonic(), 'failed'
    try:
        data = Path(path).read_bytes()
        picture = [(data, enrichment.image_type(data) or 'image/jpeg')]
        if way == 'plan':
            said = chatgpt_plan.run(config, prompt, model, thinking, timeout=timeout, usage=used, purpose=purpose, images=picture, asked=asked)
        else:
            from machine.engine.kinds import once
            said = once.run(config, prompt, model, thinking, timeout=timeout, usage=used, purpose=purpose, work='other', images=picture)
        status = 'ok'
    except (model_direct.Down, OSError):
        return None
    except help_chat.Unavailable:
        return ''
    finally:
        noted(purpose, way, status, began)
    if isinstance(seen, dict):
        seen.update(zip(('provider', 'model'), model.split('/', 1)))
        if used:
            seen.update(tokens_in=used[0].get('input', 0) + used[0].get('cached', 0), tokens_out=used[0].get('output', 0))
    return said


def noted(purpose, way, status, began):
    """One line of the log for each picture a model was asked about: fixed words and seconds, nothing of the picture."""
    LOG.info('picture read purpose=%s way=%s status=%s seconds=%.1f', purpose, way, status, time.monotonic() - began)


def describe(config, path, model=None, run=openclaw_cli.try_run, seen=None, prompt=whatsapp_images.PROMPT):
    """What the Machine's model reads in one photo: (description, text), or None when it didn't answer (said)."""
    answer = said(config, path, model, run, seen, prompt)
    return whatsapp_images.parse(answer) if answer else None


def said(config, path, model, run, seen, prompt, thinking=None, asked=False, timeout=120):
    """What a model answers to `prompt` about one picture, or None when it didn't. seen: a dict that gets the provider and model that
    answered. model: that model alone. One our own ways reach (way_of) is asked there and nowhere else: the caller goes on with the next of
    own_models. A Claude model on Claude Code's route goes through Claude Code (claude_print.image: the photo inside the message, no tools).
    OpenClaw is asked only for a model no way of ours reaches, or for None, its own image routing: whatsapp_photo_models names
    those only on a Machine without any AI we reach. Then `seen` also gets, under 'failed', the models its routing tried before
    (reached). OpenClaw 2026.11.10's `infer image describe --model` tries agents.defaults.imageModel's fallbacks after the model
    asked, and has no way to turn them off: so with an image route set, the route goes in one call.
    Raises SignedOut when Claude Code says its sign-in can't be used (noted: claude_print.refused): the photo waits, no try counted.
    Raises openclaw_cli.SlotBusy when another `openclaw` command runs (background work: never started, no try counted either)."""
    way = way_of(config, model, asked)
    if way == 'claude':
        return by_claude(config, path, model, run, seen, prompt)
    if way:
        return by_our_engine(config, prompt, path, model, timeout, purpose='photo', seen=seen, thinking=thinking, asked=asked) or None
    began, answer = time.monotonic(), None
    try:
        answer = by_openclaw(config, path, model, run, seen, prompt)
    finally:
        noted('photo', 'openclaw', 'ok' if answer else 'failed', began)
    return answer


def by_claude(config, path, model, run, seen, prompt):
    claude, began, status = claude_print.ref(config, model), time.monotonic(), 'failed'
    try:
        data = Path(path).read_bytes()
        answer = claude_print.image(config, prompt, data, whatsapp_images.check(data) or 'image/jpeg', claude, 180, openclaw_cli.ungated(run))
        status = 'ok'
    except claude_print.Failed as error:
        if claude_print.refused(error):
            raise SignedOut() from None
        return None
    except (OSError, subprocess.TimeoutExpired):
        return None
    finally:
        noted('photo', 'claude', status, began)
    if isinstance(seen, dict):
        seen.update(zip(('provider', 'model'), claude.split('/', 1)))
    return answer


def by_openclaw(config, path, model, run, seen, prompt):
    command =[str(config.get('openclaw') or 'openclaw'), 'infer', 'image', 'describe', '--file', str(path), '--prompt', prompt,
               '--timeout-ms', '120000', '--json', *(['--model', model] if model else [])]
    try:
        result = run(command, capture_output=True, text=True, timeout=180)
        answer = json.loads(result.stdout)
    except openclaw_cli.SlotBusy:
        raise
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return None
    outputs = answer.get('outputs') if isinstance(answer, dict) and answer.get('ok') else None
    if isinstance(answer, dict) and isinstance(seen, dict):  # what answered, and what it used when OpenClaw says so
        seen['failed'] = reached(answer)
        seen.update({key: answer.get(key) for key in ('provider', 'model') if isinstance(answer.get(key), str)})
        usage = answer.get('usage') if isinstance(answer.get('usage'), dict) else {}
        for key, names in (('tokens_in', ('input', 'input_tokens')), ('tokens_out', ('output', 'output_tokens'))):
            count = next((usage[n] for n in names if type(usage.get(n)) is int), None)
            if count is not None:
                seen[key] = count
    return ' '.join(str(o.get('text') or '').strip() for o in outputs or [] if isinstance(o, dict)).strip() or None
