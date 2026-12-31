"""What the owner says turned into text on Microsoft Azure: through the control plane, on a hosted Machine whose control plane offers
that, or straight on the owner's own resource (own_voice.py), which has no minutes. Whichever AI does the rest. Never before the owner agreed once (CONSENT), and within the month's minutes; else the Machine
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
from machine.voice import own_voice, pauses, voice_input

LOG = logging.getLogger('personal-assistant')
CONSENT = 'What you say goes to Microsoft Azure to be turned into text. We don’t keep the sound.'
KEPT = 600        # seconds the control plane's answer (offered, agreed, minutes left) holds
TIMEOUT = 15      # seconds for its answer (a clip took 1 to 2), and a quarter of the clip's length: then the Machine does it itself
_lock, _known = threading.Lock(), {}  # {address: (until, what it said or None)}
_missed = set()   # the owner's own resources that didn't answer the last time: Settings says so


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
    """{'agreed', 'left' (seconds), 'minutes'} as the control plane says, kept KEPT seconds, or None where it isn't offered. On the owner's
    own resource {'agreed', 'own', 'missed'}."""
    if own := own_voice.azure(config):
        return {'agreed': own_voice.agreed(config, own), 'own': True, 'missed': own.base_url in _missed}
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
    """The owner's answer to CONSENT, kept at the control plane, which lets nothing through without it; for their own resource here."""
    if own := own_voice.azure(config):
        try:
            own_voice.agree(config, own, yes)
        except OSError:
            raise Failed('other') from None
        return state(config)
    _post(config, json.dumps({'do': 'agree' if yes else 'stop'}).encode(), 'application/json')
    return state(config, fresh=True)


def room(found):
    """Whether what `state` said leaves minutes; the owner's own resource has no end."""
    return bool(found and (found.get('own') or found['left'] > 0))


def ready(config):
    """Whether it takes a clip now."""
    found = state(config)
    return room(found) and found['agreed']


def _own(config, way, frames, language, hear, allowed):
    from machine.engine import hearing  # here: only with the flag
    try:
        text = own_voice.written(frames, lambda piece: hearing.written(way, voice_input.wav_bytes(piece), 'wav', language or None, TIMEOUT + len(piece) / 128_000,
                                                                       version=own_voice.VERSION), hear, lambda: own_voice.agreed(config, way) and allowed())
    except own_voice.Stopped:
        raise Failed('voice_consent') from None
    except hearing.Failed as error:
        _missed.add(way.base_url)
        raise Failed(str(error)) from None
    _missed.discard(way.base_url)
    return text


def written(config, frames, language=None, hear=None, allowed=lambda: True):
    """The words in 16 kHz mono 16-bit sound, with nothing left out (left_out.py; hear: the model here). allowed: whether it may
    still leave the Machine, asked before each piece. Raises Failed: nothing is known then, and the Machine can do the clip itself."""
    if own := own_voice.azure(config):
        return _own(config, own, frames, language, hear, allowed)
    try:
        text = own_voice.written(frames, lambda piece: _post(config, voice_input.wav_bytes(piece), 'audio/wav', language).get('text'), hear, allowed)
    except own_voice.Stopped:
        raise Failed('voice_consent') from None
    except Failed as error:
        LOG.info('voice not written down by the control plane code=%s', error)
        if str(error) in ('voice_used_up', 'voice_consent', 'off'):
            state(config, fresh=True)
        raise
    found = state(config)
    if found:  # until it is asked again
        found['left'] = max(0, found['left'] - round(len(frames) / 2 / pauses.RATE))
    return text
