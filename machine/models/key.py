"""One-shot model turns on Included AI or an API key, straight to the provider (docs/models.md, Direct calls).

With `"direct_key_calls": true` (off by default), a one-shot turn (model_service.run: reviews in batches, summaries,
Help, a plain reply done in one turn, the background passes) whose model is on a provider with a static key in
openclaw.json calls that provider itself, instead of through a whole agent turn in OpenClaw's Gateway. Measured on a quiet
hosted server on Included AI (2026-12-22, ten calls each way): 1.45 s through the Gateway, 0.80 s direct, at the median.

It sends the body OpenClaw 2026.11.10 sends for the same turn (checked against the real package), to the same address
with the same key. So Included AI's month, its limits per minute and at once and its record of each call are kept where
they always were, by its proxy, and the caller's `usage` gets the same entry (model_service.counted).

Only what it is sure of: the model the agent in openclaw.json would run too (same_route), a provider of `openai-responses` with nothing set beyond ITS keys, a model with nothing set
beyond MODEL's, no thinking level (a model entry that doesn't say it reasons takes only `off`), a key that is written in
openclaw.json or in a private file it names. Anything else raises Down and OpenClaw takes the turn: other kinds of API, a
key in OpenClaw's own store, the environment or a command. So does a call that failed before any of its answer came,
since OpenClaw then has its own retries and fallback models. Once an answer has begun the turn is never sent again: it
would be paid twice (model_direct.finish).

The key is read for the call and sent in its header only: never in an address, a log, an error or a command, and never
to another host (a redirect is refused)."""
from __future__ import annotations

import http.client
import json
import os
import re
import stat
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import models
from machine.models.direct import Down, finish, gone, too_long
from machine.config import LOG

CONFIG = 'direct_key_calls'
API = 'openai-responses'
ITS = {'baseUrl', 'api', 'apiKey', 'models', 'authHeader', 'headers'}
MODEL = {'id', 'name', 'api', 'reasoning', 'input', 'cost'}
IDENTITY = 'Current model identity: {ref}. If asked what model you are, answer with this value for the current run.'
MAX_OUTPUT = 32768   # OpenClaw's for a model that names no maximum
AT_ONCE = 2          # more go OpenClaw's way: Included AI answers a few per Machine at once, runs with tools among them
REST_MAX = 60        # seconds at most that a provider's "not now" sends turns OpenClaw's way without asking it again
LOOPBACK = {'127.0.0.1', 'localhost'}
# What the agent's own entry in openclaw.json may set without changing which model answers, where or how
AGENT = {'id', 'default', 'name', 'workspace', 'agentDir', 'identity', 'skills', 'tools', 'utilityModel', 'tts'}

FREE = threading.BoundedSemaphore(AT_ONCE)  # with the engine's one-shots (machine/engine/kinds/once.py)
_rests = {}          # provider's address: monotonic time until which it isn't asked directly


def resting(base):
    """Whether this provider said "too many" a moment ago."""
    return _rests.get(base.rstrip('/'), 0) > time.monotonic()


def rest(base, seconds=10):
    _rests[base.rstrip('/')] = time.monotonic() + min(seconds, REST_MAX)


def takes(config, model=None):
    """Whether to try this first for the turn: the flag is on and its model names a provider (request() has the rest)."""
    return (config or {}).get(CONFIG) is True and '/' in str(model or models.openclaw_model(config) or '')


def _dict(value):
    return value if isinstance(value, dict) else {}


def private_key(path):
    """The one value in a file only this user can read, else Down."""
    try:
        with open(Path(str(path or '')).expanduser(), encoding='utf-8') as file:
            info = os.fstat(file.fileno())
            if not stat.S_ISREG(info.st_mode) or info.st_mode & 0o077 or info.st_uid != os.getuid():
                raise Down('key_file')
            key = file.read(4096).strip()
    except (OSError, ValueError):
        raise Down('key_file') from None
    if not re.fullmatch(r'[!-~]+', key):
        raise Down('key_file')
    return key


def _secret(settings, ref):
    """A key as openclaw.json gives it: written there, or in a private file of one value it points at. Else Down."""
    if isinstance(ref, str):
        if re.fullmatch(r'[!-~]{16,}', ref) and '$' not in ref and not re.fullmatch(r'[A-Z0-9_]+|secretref.*', ref):
            return ref
        raise Down('key_form')  # a variable's name, or a marker: OpenClaw knows what it stands for
    ref = _dict(ref)
    source = _dict(_dict(_dict(settings.get('secrets')).get('providers')).get(ref.get('provider')))
    if ref.get('source') != 'file' or ref.get('id') != 'value' or source.get('source') != 'file' or source.get('mode') != 'singleValue':
        raise Down('key_form')
    return private_key(source.get('path'))


def same_route(settings, ref):
    """Down when the agent OpenClaw would run (`main`, model-run-service.mjs) can answer with something else than `ref` on
    its provider: settings of its own beyond AGENT's (its own model, models, policy, runtime, params), another default
    agent, or a model policy that doesn't name `ref`. The text goes only where the owner's setup sends it."""
    agents = _dict(settings.get('agents'))
    listed = agents.get('list') if isinstance(agents.get('list'), list) else []
    entries = [{**a, 'id': str(a.get('id'))} for a in listed if isinstance(a, dict)] + \
        [{**_dict(a), 'id': str(name)} for name, a in _dict(agents.get('entries')).items()]
    own = [a for a in entries if a['id'].strip().lower() == 'main']
    if entries and not own or any(set(a) - AGENT for a in own) or any(a.get('default') for a in entries if a not in own):
        raise Down('agent')
    defaults = _dict(agents.get('defaults'))
    policy = defaults.get('modelPolicy')
    allow = policy.get('allow') if isinstance(policy, dict) else policy
    if allow and (not isinstance(allow, list) or ref not in allow) or defaults.get('agentRuntime'):
        raise Down('policy')


def request(config, text, model=None, thinking=None):
    """(address, body, headers with the key) of the call OpenClaw would make for this turn, or Down."""
    ref = str(model or models.openclaw_model(config) or '')
    name, _, wanted = ref.partition('/')
    settings = models._openclaw_json(config)
    same_route(settings, ref)
    provider = _dict(_dict(_dict(settings.get('models')).get('providers')).get(name))
    if provider.get('api') != API or set(provider) - ITS:
        raise Down('provider')
    entry = next((m for m in provider.get('models') or () if isinstance(m, dict) and m.get('id') == wanted), None)
    if entry is None or set(entry) - MODEL or entry.get('api', API) != API or entry.get('reasoning'):
        raise Down('model')
    if thinking not in (None, '', 'off'):
        raise Down('level')  # OpenClaw refuses it for such a model, in its own words
    defaults = _dict(_dict(settings.get('agents')).get('defaults'))
    if defaults.get('params') or _dict(_dict(defaults.get('models')).get(ref)):
        raise Down('settings')
    base = str(provider.get('baseUrl') or '').rstrip('/')
    try:
        url = urllib.parse.urlsplit(base)
        plain = url.scheme == 'http' and url.hostname in LOOPBACK
    except ValueError:
        raise Down('address') from None
    if not (url.scheme == 'https' and url.hostname or plain) or url.query or url.fragment or url.username or url.password:
        raise Down('address')
    headers = {'content-type': 'application/json', 'accept': 'text/event-stream', 'user-agent': 'the-machine'}
    for header, value in _dict(provider.get('headers')).items():
        if not re.fullmatch(r'[A-Za-z0-9-]{1,60}', str(header)) or header.lower() in ('host', 'content-length', *headers):
            raise Down('headers')
        headers[header.lower()] = _secret(settings, value)
    headers.setdefault('authorization', 'Bearer ' + _secret(settings, provider.get('apiKey')))
    said = lambda role, words: {'type': 'message', 'role': role, 'content': [{'type': 'input_text', 'text': words}]}  # noqa: E731
    body = {'model': wanted, 'input': [said('system', IDENTITY.format(ref=ref)), said('user', text)], 'stream': True,
            'max_output_tokens': MAX_OUTPUT, 'tools': [], 'store': False}
    return base + '/responses', body, headers


class NoRedirect(urllib.request.HTTPRedirectHandler):
    """The key goes to the address in openclaw.json and nowhere else: a redirect is an error like any other."""

    def redirect_request(self, *args):
        return None


def _open(call, timeout):
    """An address on this computer is asked without any proxy: over http one would read the key and the text. A remote one
    is https (request), so the system's proxy, which a company may need, sees neither."""
    here = urllib.parse.urlsplit(call.full_url).hostname in LOOPBACK
    return urllib.request.build_opener(NoRedirect(), *([urllib.request.ProxyHandler({})] if here else [])).open(call, timeout=timeout)


def run(config, text, model=None, thinking=None, timeout=120, usage=None, on_text=None, opener=None, work=None):
    """One turn's reply text. Raises Down (nothing answered: OpenClaw's path) or help_chat.Unavailable (its answer had
    begun, or may be on its way: never sent again). work: what it is for, one word, said to Included AI only."""
    try:
        url, body, headers = request(config, text, model, thinking)
        if work and str(model or models.openclaw_model(config)).startswith(models.INCLUDED + '/'):
            headers['x-machine-purpose'] = work
        if resting(url.removesuffix('/responses')):
            raise Down('resting')
        if not FREE.acquire(blocking=False):
            raise Down('busy')
    except Down as down:
        LOG.debug('direct key call left to OpenClaw code=%s', down)
        raise
    try:
        ref = str(model or models.openclaw_model(config))
        call = urllib.request.Request(url, data=json.dumps(body, ensure_ascii=False).encode(), method='POST', headers=headers)
        deadline = time.monotonic() + float(timeout)
        try:
            response = (opener or _open)(call, timeout=float(timeout))
        except urllib.error.HTTPError as error:
            code, wait = error.code, str((error.headers or {}).get('Retry-After') or '')
            error.close()
            if code == 429:  # its limit: OpenClaw's path says so in its own way, and the next turns don't ask twice
                rest(url.removesuffix('/responses'), int(wait) if wait.isdigit() else 10)
            raise Down(f'http_{code}') from None
        except TimeoutError:
            raise too_long() from None  # it may be answering: never again
        except urllib.error.URLError as error:  # never the whole turn sent
            raise Down(type(error.reason).__name__) from None
        except (OSError, http.client.HTTPException):
            raise gone() from None
        return finish(response, deadline, tuple(ref.split('/', 1)), usage, on_text)
    except Down as down:
        LOG.info('direct key call left to OpenClaw code=%s', down)
        raise
    finally:
        FREE.release()
