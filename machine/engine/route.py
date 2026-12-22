"""Which model a run uses, over which way, at which address and with which key: OpenClaw's own settings, read each time and
never written. None: this model can't be reached from here. A Claude sign-in never can: that one only goes through the
owner's own `claude` program. OpenClaw's own ChatGPT sign-in isn't used either; the owner's sign-in to this app is.

Adding a provider that speaks a way the engine knows (engine/src/providers/mod.rs, WAYS) is one row in PROVIDERS. One with
a way of its own is a file there first."""
from __future__ import annotations

import dataclasses
import importlib
import ipaddress
import json
import logging
import urllib.parse
from pathlib import Path

import chat_model
import model_fallback
import models
from machine.credentials import openclaw_side

LOG = logging.getLogger('personal-assistant')
WINDOW = 200_000  # tokens, for a model whose provider entry names none (OpenClaw's own default)
AT_HOME = 32_768  # the same for Ollama: it takes this much memory for it at once
PROVIDERS = {  # OpenClaw's name for it: (way, address)
    'openai': ('responses', 'https://api.openai.com/v1'),
    'anthropic': ('messages', 'https://api.anthropic.com/v1'),
    'google': ('gemini', 'https://generativelanguage.googleapis.com/v1beta/openai'),
    'mistral': ('mistral', 'https://api.mistral.ai/v1'),
    'openrouter': ('openrouter', 'https://openrouter.ai/api/v1'),
    'ollama': ('ollama', 'http://127.0.0.1:11434'),
}
WAYS = {'openai-responses': 'responses', 'azure-openai-responses': 'responses', 'openai-completions': 'completions',
        'anthropic-messages': 'messages', 'ollama': 'ollama'}  # `api` in a provider entry of openclaw.json
SAME_ACCOUNT = {'auth_failed', 'usage_limited', 'not_eligible'}  # another model of the same provider fails on it too


@dataclasses.dataclass(frozen=True)
class Route:
    base_url: str
    key: str = dataclasses.field(repr=False)
    model: str = ''
    provider: str = ''
    window: int = WINDOW
    effort: str | None = None
    api: str = 'responses'  # which way of engine/src/providers
    header: str = ''  # takes the key as it is; '': the way's usual one
    client: str = dataclasses.field(default='', repr=False)  # of the ChatGPT sign-in this token is from

    def told(self):
        """As the engine gets it. The key goes over the pipe only."""
        return {'api': self.api, 'base_url': self.base_url, 'key': self.key, 'header': self.header, 'model': self.model, 'window': self.window, 'effort': self.effort}


def settings(config):
    path = Path((config or {}).get('openclaw_config') or Path.home() / '.openclaw' / 'openclaw.json').expanduser()
    try:
        found = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    return found if isinstance(found, dict) else {}


def secret(found, key):
    """A key written in openclaw.json, or in the file it points to. Anything else (an environment variable, a program): ''."""
    if isinstance(key, dict) and key.get('source') == 'file':
        store = ((found.get('secrets') or {}).get('providers') or {}).get(key.get('provider')) or {}
        if store.get('source') != 'file' or store.get('mode') != 'singleValue':
            return ''
        try:
            key = Path(store['path']).expanduser().read_text(encoding='utf-8').strip()
        except (OSError, KeyError):
            return ''
    return key if isinstance(key, str) and not key.startswith('$') else ''


def key_of(found, entry):
    """(header, key) of a provider entry: its key the usual way, or in a header of its own as Azure wants it. None: it has
    settings this doesn't know."""
    heads = entry.get('headers') or {}
    if not heads:
        return '', secret(found, entry.get('apiKey'))
    if entry.get('authHeader') is not False or len(heads) != 1:
        return None
    [(name, value)] = heads.items()
    key = secret(found, value)
    return (name, key) if key else None


def safe(address):
    """An address a key and someone's mail may go to: encrypted, or on this computer or its own network."""
    url = urllib.parse.urlsplit(str(address or ''))
    if url.scheme != 'http':
        return url.scheme == 'https' and bool(url.hostname)
    try:
        return ipaddress.ip_address(url.hostname or '').is_private
    except ValueError:
        return url.hostname == 'localhost'


def own_entry(found, entry, provider, model):
    """The route of a provider that openclaw.json describes: Included AI, or one the owner added."""
    listed = next((m for m in entry.get('models') or [] if isinstance(m, dict) and m.get('id') == model), {})
    api = listed.get('api') or entry.get('api')
    way, address, key = WAYS.get(api), entry.get('baseUrl'), key_of(found, entry)
    if not way or not safe(address) or key is None or not (key[1] or way == 'ollama'):
        return None
    header, key = key
    if way == 'completions':  # those we know better by their address
        host = urllib.parse.urlsplit(address).hostname
        way = next((known for known, url in PROVIDERS.values() if urllib.parse.urlsplit(url).hostname == host), way)
    if api == 'azure-openai-responses' and not header:
        header = 'api-key'
    window = listed.get('contextWindow') or (AT_HOME if way == 'ollama' else WINDOW)
    # As OpenClaw: no thinking for a model whose entry doesn't name it
    return Route(address, key, model, provider, int(window), None if listed.get('reasoning') else 'none', way, header)


def signed_in(config, model, background, refused=None):
    """The owner's ChatGPT plan with a token of their own sign-in to this app. None: not signed in, or not for this."""
    try:
        own = importlib.import_module('machine.credentials.own_chatgpt')
    except ImportError:
        return None
    try:
        token, client = own.access(config, background, refused=refused)
    except own.Refused:
        return None
    return Route(PROVIDERS['openai'][1], token, model, 'openai', api='chatgpt', client=client)


def route(config, provider=None, model=None, background=True):
    """`background`: The Machine's own work, for which a ChatGPT plan needs the owner's second yes."""
    found = settings(config)
    if not (provider and model):
        main = ((found.get('agents') or {}).get('defaults') or {}).get('model') or ''
        provider, _, model = str(main.get('primary') or '' if isinstance(main, dict) else main).partition('/')
    model = str(model or '').split('@', 1)[0]  # what follows names a sign-in of OpenClaw's
    ref = f'{provider}/{model}'
    if not provider or not model or chat_model.claude_code(config, ref):
        return None
    entry = ((found.get('models') or {}).get('providers') or {}).get(provider)
    if isinstance(entry, dict) and entry.get('baseUrl'):
        return own_entry(found, entry, provider, model)
    if provider == 'ollama' or provider not in PROVIDERS:
        return None
    if models.key_configured(config, ref):  # a key and no sign-in: never a bill the owner didn't choose
        try:
            keys = [k['key'] for k in openclaw_side.Side(config).read_api_keys() if k['provider'] == provider]
        except openclaw_side.OpenClawError:
            keys = []
        way, address = PROVIDERS[provider]
        return Route(address, keys[0], model, provider, api=way) if keys else None
    return signed_in(config, model, background) if provider == 'openai' else None


def after(config, tried, error, background=True):
    """How a run goes on after its model gave no answer (the engine's `route` line): a fresh token for the same model, else
    the owner's next fallback model. None: it ends here. tried: the routes it had, the failed one last. In the background
    only what is billed apart from the main model, as today (model_fallback.separate): never a costlier model."""
    failed = tried[-1]
    if failed.api == 'chatgpt':
        if error == 'auth_failed' and sum(way.api == 'chatgpt' and way.model == failed.model for way in tried) == 1:
            fresh = signed_in(config, failed.model, background, refused=failed.key)
            if fresh:
                return fresh
        if error == 'not_eligible':
            importlib.import_module('machine.credentials.own_chatgpt').not_eligible(config, failed.client)
    main, refs = model_fallback.configured(config)
    if background:
        refs = model_fallback.separate(main, refs, config)
    had = {(way.provider, way.model) for way in tried}
    for ref in refs:
        provider, _, model = ref.partition('/')
        if (provider, model) in had or (error in SAME_ACCOUNT and provider == failed.provider):
            continue
        way = route(config, provider, model, background)
        if way:
            LOG.info('engine goes on with another model after=%s', error)
            return way
    return None
