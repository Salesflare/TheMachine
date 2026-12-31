"""What the owner says turned into text on Microsoft Azure through the control plane, on a hosted Machine whose control plane offers
that, whichever AI does the rest. Never before the owner agreed once (CONSENT), and within the month's minutes; else the Machine
does it itself. The sound is only ever in memory, here and there."""
from __future__ import annotations

import json
import logging
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

from machine.ai.reach import NO_REDIRECTS
from machine.sources import reading as sources
from machine.voice import left_out, pauses, voice_input

LOG = logging.getLogger('personal-assistant')
CONSENT = 'What you say goes to Microsoft Azure to be turned into text. We don’t keep the sound.'
KEPT = 600        # seconds the control plane's answer (offered, agreed, minutes left) holds
TIMEOUT = 15      # seconds for its answer (a clip took 1 to 2), and a quarter of the clip's length: then the Machine does it itself
_lock, _known = threading.Lock(), {}  # {address: (until, what it said or None)}


class Failed(Exception):
    """A code of ours, never the provider's words."""


def url(config):
    """The control plane's address for this on a hosted Machine, else None."""
    if not str((config or {}).get('manage_url') or '').startswith('https://'):
        return None
    parts = urllib.parse.urlsplit(str(((config or {}).get('google_broker') or {}).get('url') or ''))
    return f'https://{parts.netloc}/ai/v1/voice' if parts.scheme == 'https' and parts.netloc else None


def _post(config, data, kind, language=None):
    call = urllib.request.Request(url(config) or '', data=data, method='POST', headers={
        'Authorization': 'Bearer ' + sources.credential(config, 'google-broker'), 'Content-Type': kind, **({'X-Language': language} if language else {})})
    try:
        with NO_REDIRECTS.open(call, timeout=TIMEOUT + len(data) / 128_000) as response:
            found = json.loads(response.read(1_000_000))
        if isinstance(found, dict):
            return found
        code = 'other'
    except urllib.error.HTTPError as error:
        with error:
            try:
                code = str(json.loads(error.read(10_000))['error']['code'])
            except (OSError, ValueError, LookupError, TypeError):
                code = 'off' if error.code == 404 else 'other'
    except (OSError, ValueError, LookupError, TypeError):
        code = 'offline'
    raise Failed(code)


def _keep(config, found):
    with _lock:
        _known[url(config)] = (time.monotonic() + KEPT, found)
    return found


def state(config, fresh=False):
    """{'agreed', 'left' (seconds), 'minutes'} as the control plane says, kept KEPT seconds, or None where it isn't offered."""
    if not url(config):
        return None
    until, found = _known.get(url(config), (0, None))
    if not fresh and until > time.monotonic():
        return found
    try:
        said = _post(config, b'{"do": "state"}', 'application/json')
        return _keep(config, {'agreed': said.get('agreed') is True, 'left': int(said.get('left') or 0), 'minutes': int(said.get('minutes') or 0)})
    except (Failed, ValueError, TypeError):
        return _keep(config, None)


def agree(config, yes):
    """The owner's answer to CONSENT, kept at the control plane, which lets nothing through without it."""
    _post(config, json.dumps({'do': 'agree' if yes else 'stop'}).encode(), 'application/json')
    return state(config, fresh=True)


def ready(config):
    """Whether it takes a clip now."""
    found = state(config)
    return bool(found and found['agreed'] and found['left'] > 0)


def written(config, frames, language=None, hear=None):
    """The words in 16 kHz mono 16-bit sound, with nothing left out (left_out.py; hear: the model here). Raises Failed: nothing is known then, and the Machine can do the clip itself."""
    try:
        text = left_out.written(frames, lambda piece: _post(config, voice_input.wav_bytes(piece), 'audio/wav', language).get('text'), hear)
    except Failed as error:
        LOG.info('voice not written down by the control plane code=%s', error)
        if str(error) in ('voice_used_up', 'voice_consent', 'off'):
            state(config, fresh=True)
        raise
    found = state(config)
    if found:  # until it is asked again
        found['left'] = max(0, found['left'] - round(len(frames) / 2 / pauses.RATE))
    return text
