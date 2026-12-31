"""A sound clip written down by the owner's own provider, straight from here: what `openclaw infer audio transcribe` does, without
OpenClaw. One call, no model run, so it needs no engine. A clip is never sent twice: a second provider is not tried after one
that may have heard it."""
from __future__ import annotations

import json
import logging
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path

from machine.models import key as model_key
from machine import feature_flags, openclaw_off
from machine.credentials import openclaw_side
from machine.engine import route as routes
from machine.engine import trial

LOG = logging.getLogger('personal-assistant')
MOST = 25_000_000  # bytes of a clip, the least any of them takes
TYPES = {'wav': 'audio/wav', 'ogg': 'audio/ogg', 'mp3': 'audio/mpeg', 'm4a': 'audio/mp4', 'webm': 'audio/webm'}
HEARS = {'openai': 'gpt-transcribe', 'mistral': 'voxtral-mini-latest'}  # both take the same form at /audio/transcriptions
ON_AZURE = ('gpt-transcribe', 'gpt-4o-transcribe', 'gpt-4o-mini-transcribe')  # how the name of a deployment for sound begins there
MODEL = re.compile(r'transcribe|whisper|voxtral-mini')  # in the name of a model the owner listed for an address of their own
CLIP, WORD = Path(__file__).with_name('clip.ogg'), 'thursday'  # made up: "The meeting has moved to Thursday afternoon."
VERSION = '2025-03-01-preview'  # of Azure's address for a deployment
AGAIN = 6 * 3600  # seconds until one that didn't write it down is asked again
_asked = {}  # {address and model: when it was, time.monotonic()}


class Failed(Exception):
    """A code of ours, never the provider's words."""


def by(config):
    """The route of the first provider with the owner's key that can hear, or None: also while none was checked with a real clip
    (`openai sound` in CHECKED). A ChatGPT plan has no address for sound. Azure counts when the owner listed such a model in their
    entry for it (which ones they have there can't be known otherwise), and only without any OpenAI sign-in or key: with one,
    OpenClaw sends the clip to OpenAI, so it never moves to Azure unasked. Where OpenClaw isn't used, its sign-in sends nothing any more,
    and one that none of us checked counts too once it wrote down our made-up clip (learn): first what the owner listed for this."""
    if openclaw_off.on(config) and (way := next((way for way in _unchecked(config) if trial.heard(config, way)), None)):
        return way
    ways = (routes.way_to(config, provider, model, False) for provider, model in HEARS.items() if provider + ' sound' in routes.CHECKED)
    own = feature_flags.voice_own(config)  # then never through OpenClaw's Gateway either
    return next((way for way in ways if way and way.api != 'chatgpt' and not (own and way.kind() == 'openclaw')), None) or _azure(config)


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
            for m in entry.get('models') or [] if isinstance(m, dict) and str(m.get('id')).startswith(ON_AZURE))
    return next((way for way in ways if way and way.kind() == 'azure'), None)


def _unchecked(config):
    """Sound models the owner listed for an address of their own, then a key for a provider none of us checked with sound."""
    config = openclaw_off.ai(config)
    entries = ((routes.settings(config).get('models') or {}).get('providers') or {}).items()
    ways = [routes.way_to(config, provider, m['id'], False) for provider, entry in entries if isinstance(entry, dict) and entry.get('baseUrl')
            for m in entry.get('models') or [] if isinstance(m, dict) and MODEL.search(str(m.get('id')))]
    ways += [routes.way_to(config, provider, model, False) for provider, model in HEARS.items() if provider + ' sound' not in routes.CHECKED]
    return [way for way in ways if way and way.api != 'chatgpt' and way.kind() not in ('included', 'openclaw')]


def learn(config):
    """Those get our made-up clip, once: only what writes it down is sent anything the owner says or gets."""
    for way in _unchecked(config):
        name = (way.base_url, way.model)
        if trial.heard(config, way) or time.monotonic() - _asked.get(name, -AGAIN) < AGAIN:
            continue
        _asked[name] = time.monotonic()
        try:
            if WORD in written(way, CLIP.read_bytes(), 'ogg', timeout=60).lower():
                trial.keep(config, way, {'sound': True})
        except Failed:
            pass  # it is in the log, by its code


def _address(way, version=VERSION):
    """Azure has these models only under their deployment: 404 at the address for the rest, though Microsoft's page for that one lists them (tried 2026-12-31)."""
    if way.kind() == 'azure' and way.model.startswith('gpt-4o'):
        host = urllib.parse.urlsplit(way.base_url).hostname
        return f'https://{host}/openai/deployments/{urllib.parse.quote(way.model, safe="")}/audio/transcriptions?api-version={version}'
    return way.base_url + '/audio/transcriptions'


def written(way, data, kind='wav', language=None, timeout=120, opener=None, version=VERSION):
    """The words in a clip. kind: one of TYPES. language: two letters, when the owner chose one. version: of Azure's
    address for a deployment. Raises Failed."""
    if kind not in TYPES or not 0 < len(data) <= MOST:
        raise Failed('clip')
    edge = uuid.uuid4().hex
    fields = {'model': way.model, **({'language': language} if language else {})}
    form = ''.join(f'--{edge}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n{value}\r\n' for name, value in fields.items())
    form += f'--{edge}\r\nContent-Disposition: form-data; name="file"; filename="clip.{kind}"\r\nContent-Type: {TYPES[kind]}\r\n\r\n'
    call = urllib.request.Request(_address(way, version), data=form.encode() + data + f'\r\n--{edge}--\r\n'.encode(), headers={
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
