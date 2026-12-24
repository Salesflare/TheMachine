"""A WhatsApp voice note written down: through OpenClaw's own transcription, straight to OpenAI where that is the same, or on
Included AI through the control plane (`way`). What is kept of it is machine/sources/whatsapp_voice.py, and the audio never is."""
from __future__ import annotations

import json
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from machine import feature_flags, file_text, openclaw_cli
from machine.ai.reach import NO_REDIRECTS
from machine.sources import reading as sources
import models
from machine.voice import voice_input

TEXT_LIMIT = 8000
TIMEOUT = 180
FLAG = 'whatsapp_voice_included'  # config.json: voice notes on Included AI (included); on by default
HOLD = 3600                    # seconds, at most, before a control plane that said not now is asked again


class NotNow(openclaw_cli.SlotBusy):
    """The control plane takes no clip now (the month's or the minute's limit, or it is off there): nothing was written
    down and it is nobody's clip's fault. wait: seconds until it is worth asking again."""
    def __init__(self, wait):
        super().__init__('included', 0)
        self.wait = wait


def way(config, run=openclaw_cli.try_run):
    """What writes voice notes down here: 'included' on Included AI, else 'openclaw' when it has an audio provider, or
    None. Raises openclaw_cli.SlotBusy as ready does. OpenClaw isn't asked on Included AI: it lists OpenAI as configured
    there with no key or sign-in at all, then writes nothing down (OpenClaw 2026.11.33, on a real Machine)."""
    if feature_flags.on(config, FLAG) and models.included(config) and _included_url(config):
        return 'included'
    return 'openclaw' if ready(config, run) else None


def _included_url(config):
    parts = urllib.parse.urlsplit(str((config.get('google_broker') or {}).get('url') or ''))
    return f'https://{parts.netloc}/ai/v1/audio/transcriptions' if parts.scheme == 'https' and parts.netloc else None


def included(config, path, seen=None, call=NO_REDIRECTS.open):
    """What was said in one clip, through this Machine's control plane with its own credential, as the rest of Included
    AI: the text ('' for silence), or None when it didn't answer or can't take this clip. Raises NotNow."""
    try:
        request = urllib.request.Request(_included_url(config), data=Path(path).read_bytes(), headers={
            'Authorization': 'Bearer ' + sources.credential(config, 'google-broker'), 'Content-Type': 'audio/ogg'})
        with call(request, timeout=TIMEOUT) as response:
            answer = json.loads(response.read(1_000_000))
        text = answer['text']
    except urllib.error.HTTPError as error:
        if error.code not in (401, 403, 404, 429):
            return None
        wait = str(error.headers.get('Retry-After') or '')
        raise NotNow(min(HOLD, int(wait)) if wait.isdigit() else HOLD) from None
    except (OSError, ValueError, LookupError, TypeError):
        return None
    if isinstance(seen, dict):
        seen.update(provider=models.INCLUDED, **({'model': answer['model']} if isinstance(answer.get('model'), str) else {}))
    return file_text.tidy(voice_input.clean(str(text or '')), TEXT_LIMIT)


def ready(config, run=openclaw_cli.try_run):
    """Whether OpenClaw has an audio provider that can write a clip down (its audio providers list). Raises
    openclaw_cli.SlotBusy when another `openclaw` command runs: not known yet, asked again on a later step."""
    if voice_input.direct(config, picked=False):
        return True
    try:
        result = run([str(config.get('openclaw') or 'openclaw'), 'infer', 'audio', 'providers', '--json'],
                     capture_output=True, text=True, timeout=90)
        providers = json.loads(result.stdout)
    except openclaw_cli.SlotBusy:
        raise
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return False
    return isinstance(providers, list) and any(isinstance(p, dict) and p.get('configured') is True for p in providers)


def transcribe(config, path, run=openclaw_cli.try_run, seen=None):
    """What was said in one clip, through OpenClaw's own transcription at a lower priority: the text ('' for silence),
    or None when it didn't answer. OpenClaw's CLI gives no error code or HTTP status when it fails (only a message on
    stderr), so why is never guessed from words: the worker tells a provider that is down from one bad clip by
    whether different clips fail in a row (machine.app.whatsapp_images.whatsapp_voice_take). seen: a dict that gets the
    provider and model OpenClaw says answered. Raises openclaw_cli.SlotBusy when another `openclaw` command runs: never
    asked, so no miss counted (the worker tries again on a later step). Straight to OpenAI where that is the same
    (voice_input.direct): sent once, and None when it fails, never through OpenClaw as well."""
    way = voice_input.direct(config, picked=False)
    if way:
        from machine.engine import hearing
        try:
            text = hearing.written(way, Path(path).read_bytes(), 'ogg', timeout=TIMEOUT)
        except (hearing.Failed, OSError):
            return None
        if isinstance(seen, dict):
            seen.update(provider=way.provider, model=way.model)
        return file_text.tidy(voice_input.clean(text), TEXT_LIMIT)
    command, low = voice_input.lowered([str(config.get('openclaw') or 'openclaw'), 'infer', 'audio', 'transcribe',
                                        '--file', str(path), '--json'])
    try:
        result = run(command, capture_output=True, text=True, timeout=TIMEOUT, **low)
        answer = json.loads(result.stdout)
    except openclaw_cli.SlotBusy:
        raise
    except (OSError, TypeError, ValueError, subprocess.TimeoutExpired):
        return None
    outputs = answer.get('outputs') if isinstance(answer, dict) and answer.get('ok') else None
    if not isinstance(outputs, list):
        return None
    if isinstance(seen, dict):
        seen.update({key: answer.get(key) for key in ('provider', 'model') if isinstance(answer.get(key), str)})
    text = ' '.join(str(o.get('text') or '').strip() for o in outputs if isinstance(o, dict))
    return file_text.tidy(voice_input.clean(text), TEXT_LIMIT)
