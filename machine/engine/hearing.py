"""A sound clip written down by the owner's own provider, straight from here: what `openclaw infer audio transcribe` does, without
OpenClaw. One call, no model run, so it needs no engine. A clip is never sent twice: a second provider is not tried after one
that may have heard it."""
from __future__ import annotations

import json
import logging
import urllib.error
import urllib.request
import uuid

import model_key
from machine import openclaw_off
from machine.credentials import openclaw_side
from machine.engine import route as routes

LOG = logging.getLogger('personal-assistant')
MOST = 25_000_000  # bytes of a clip, the least any of them takes
TYPES = {'wav': 'audio/wav', 'ogg': 'audio/ogg', 'mp3': 'audio/mpeg', 'm4a': 'audio/mp4', 'webm': 'audio/webm'}
HEARS = {'openai': 'gpt-transcribe', 'mistral': 'voxtral-mini-latest'}  # both take the same form at /audio/transcriptions


class Failed(Exception):
    """A code of ours, never the provider's words."""


def by(config):
    """The route of the first provider with the owner's key that can hear, or None: also while none was checked with a real clip
    (`openai sound` in CHECKED). A ChatGPT plan has no address for sound. Azure counts when the owner listed such a model in their
    entry for it (which ones they have there can't be known otherwise), and only without any OpenAI sign-in or key: with one,
    OpenClaw sends the clip to OpenAI, so it never moves to Azure unasked. Where OpenClaw isn't used, its sign-in sends nothing any more."""
    ways = (routes.way_to(config, provider, model, False) for provider, model in HEARS.items() if provider + ' sound' in routes.CHECKED)
    return next((way for way in ways if way and way.api != 'chatgpt'), None) or _azure(config)


def _azure(config):
    config = openclaw_off.ai(config)
    found = routes.settings(config)
    named = ((found.get('auth') or {}).get('profiles') or {}).values()
    theirs = not openclaw_off.on(config) and (any(isinstance(p, dict) and p.get('provider') == 'openai' for p in named)
                                              or any(provider == 'openai' for provider, _, _ in openclaw_side.profile_routes(config)))
    if 'azure sound' not in routes.CHECKED or theirs or routes.way_to(config, 'openai', HEARS['openai'], False):
        return None
    entries = ((found.get('models') or {}).get('providers') or {}).items()
    ways = (routes.way_to(config, provider, m['id'], False) for provider, entry in entries if isinstance(entry, dict)
            for m in entry.get('models') or [] if isinstance(m, dict) and str(m.get('id')).startswith(HEARS['openai']))
    return next((way for way in ways if way and way.kind() == 'azure'), None)


def written(way, data, kind='wav', language=None, timeout=120, opener=None):
    """The words in a clip. kind: one of TYPES. language: two letters, when the owner chose one. Raises Failed."""
    if kind not in TYPES or not 0 < len(data) <= MOST:
        raise Failed('clip')
    edge = uuid.uuid4().hex
    fields = {'model': way.model, **({'language': language} if language else {})}
    form = ''.join(f'--{edge}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n{value}\r\n' for name, value in fields.items())
    form += f'--{edge}\r\nContent-Disposition: form-data; name="file"; filename="clip.{kind}"\r\nContent-Type: {TYPES[kind]}\r\n\r\n'
    call = urllib.request.Request(way.base_url + '/audio/transcriptions', data=form.encode() + data + f'\r\n--{edge}--\r\n'.encode(), headers={
        **({'Authorization': 'Bearer ' + way.key} if way.key else {}), **way.headers, 'Content-Type': 'multipart/form-data; boundary=' + edge, 'User-Agent': 'the-machine'})
    try:
        with (opener or model_key._open)(call, timeout=timeout) as response:
            text = json.loads(response.read(2_000_000))['text']
    except urllib.error.HTTPError as error:
        error.close()
        code = {401: 'auth_failed', 403: 'auth_failed', 402: 'usage_limited', 404: 'no_model', 429: 'rate_limited'}.get(error.code, 'provider_error' if error.code >= 500 else 'refused')
    except (OSError, ValueError, LookupError, TypeError):
        code = 'connection_error'
    else:
        return str(text or '').strip()
    LOG.info('clip not written down provider=%s code=%s', way.provider, code)
    raise Failed(code)
