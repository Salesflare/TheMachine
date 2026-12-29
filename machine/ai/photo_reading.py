"""A WhatsApp photo read by the Machine's own model (`describe`), and a picture by our own engine (`by_our_engine`): what is asked,
of which model, and what it said. What is kept of it, and where, is machine/sources/whatsapp_images.py."""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

from machine.models import claude_print
from machine import chatgpt_plan, feature_flags, openclaw_cli
from machine.sources import enrichment
from machine.sources import whatsapp_images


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


def by_our_engine(config, prompt, path, model, timeout, purpose, seen=None):
    """What a model says about one picture, on this app's own ChatGPT sign-in or by The Machine's own engine (`own_loop`). None: not
    taken, or not reached, so the caller's other way may ask. '' when an answer had begun and broke off, or the plan is at its
    limit: it may have been paid for, so nobody asks again now. model None: the first image model the owner chose in OpenClaw, if any."""
    from machine.help import chat as help_chat
    from machine.models import direct as model_direct
    import models
    ref = model or next(iter(models.image_route(config)), None)
    if not ref:
        return None
    used = []
    try:
        data = Path(path).read_bytes()
        picture = [(data, enrichment.image_type(data) or 'image/jpeg')]
        if chatgpt_plan.takes(config, ref):
            said = chatgpt_plan.run(config, prompt, ref, timeout=timeout, usage=used, purpose=purpose, images=picture)
        elif feature_flags.on(config, 'own_loop'):
            from machine.engine.kinds import once  # here: only with the flag
            if not once.takes(config, ref):
                return None
            said = once.run(config, prompt, ref, timeout=timeout, usage=used, purpose=purpose, work='other', images=picture)
        else:
            return None
    except (model_direct.Down, OSError):
        return None
    except help_chat.Unavailable:
        return ''
    if isinstance(seen, dict):
        seen.update(zip(('provider', 'model'), ref.split('/', 1)))
        if used:
            seen.update(tokens_in=used[0].get('input', 0) + used[0].get('cached', 0), tokens_out=used[0].get('output', 0))
    return said


def describe(config, path, model=None, run=openclaw_cli.try_run, seen=None, prompt=whatsapp_images.PROMPT):
    """What the Machine's model reads in one photo: (description, text), or None when it didn't answer (said)."""
    answer = said(config, path, model, run, seen, prompt)
    return whatsapp_images.parse(answer) if answer else None


def said(config, path, model, run, seen, prompt):
    """What a model answers to `prompt` about one picture, or None when it didn't. seen: a dict
    that gets the provider and model OpenClaw says answered (its --json answer names them) and, under 'failed', the
    models its routing tried before (reached). model: that model alone, or None for OpenClaw's own image routing.
    OpenClaw 2026.11.10's `infer image describe --model` tries agents.defaults.imageModel's fallbacks after the model
    asked, and has no way to turn them off: so a model is only named while no image route is set (no fallbacks to
    add), and with one set the route goes in one call (whatsapp_photo_models). A Claude model on Claude
    Code's route (claude_print.ref) reads it through Claude Code instead (claude_print.image: the photo inside the
    message, no tools), since OpenClaw's image routing never takes that route. Any other goes through our own engine first
    while `own_loop` is on (by_our_engine). Raises SignedOut when Claude Code says its
    sign-in can't be used (noted: claude_print.refused): the photo waits, no try counted. Raises openclaw_cli.SlotBusy
    when another `openclaw` command runs (background work: never started, no try counted either)."""
    claude = claude_print.ref(config, model) if model else None
    if claude:
        try:
            data = Path(path).read_bytes()
            answer = claude_print.image(config, prompt, data, whatsapp_images.check(data) or 'image/jpeg', claude, 180, openclaw_cli.ungated(run))
        except claude_print.Failed as error:
            if claude_print.refused(error):
                raise SignedOut() from None
            return None
        except (OSError, subprocess.TimeoutExpired):
            return None
        if isinstance(seen, dict):
            seen.update(zip(('provider', 'model'), claude.split('/', 1)))
        return answer
    answer = by_our_engine(config, prompt, path, model, 120, purpose='photo', seen=seen)
    if answer is not None:
        return answer or None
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
