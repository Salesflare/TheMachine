"""Which model a run uses, over which way, at which address and with which key: OpenClaw's own settings, read each time and
never written. None: this model can't be reached from here. A Claude sign-in only goes through the owner's own
`claude` program (claude_program.py), never through our engine. OpenClaw's own ChatGPT sign-in never leaves OpenClaw: with
`own_loop_through_openclaw` it makes the call for us (through_openclaw); the owner's own sign-in to this app goes first.

Adding a provider that speaks a way the engine knows (engine/src/providers/mod.rs, WAYS) is one row in PROVIDERS. One with
a way of its own is a file there first. Either way its work stays with OpenClaw until CHECKED says when it was tried for real,
or until it passed a trial on this Machine (trial.py): an owner's own address can't be tried by us."""
from __future__ import annotations

import contextlib
import dataclasses
import importlib
import ipaddress
import json
import logging
import os
import re
import secrets
import threading
import time
import urllib.parse
import urllib.request
from pathlib import Path

import chat_model
import model_fallback
import models
from machine import answer_size, chatgpt_plan, claude_plan, feature_flags, openclaw_gateway, openclaw_off
from machine.credentials import openclaw_side
from machine.engine import claude_program, thinking, trial
from machine.engine.trial import AT_HOME

LOG = logging.getLogger('personal-assistant')
WINDOW = 200_000  # tokens, for a model whose provider entry names none (OpenClaw's own default)
PROVIDERS = {  # OpenClaw's name for it: (way, address, the variables OpenClaw takes its key from)
    'openai': ('responses', 'https://api.openai.com/v1', ('OPENAI_API_KEY',)),
    'anthropic': ('messages', 'https://api.anthropic.com/v1', ('ANTHROPIC_API_KEY',)),
    'google': ('gemini', 'https://generativelanguage.googleapis.com/v1beta/openai', ('GEMINI_API_KEY', 'GOOGLE_API_KEY')),
    'mistral': ('mistral', 'https://api.mistral.ai/v1', ('MISTRAL_API_KEY',)),
    'openrouter': ('openrouter', 'https://openrouter.ai/api/v1', ('OPENROUTER_API_KEY',)),
    'ollama': ('ollama', 'http://127.0.0.1:11434', ()),
}
WAYS = {'openai-responses': 'responses', 'azure-openai-responses': 'responses', 'openai-completions': 'completions',
        'anthropic-messages': 'messages', 'ollama': 'ollama'}  # `api` in a provider entry of openclaw.json
CHECKED = {  # what may run here, with the day and the outcome of its last check with real calls; all else stays with OpenClaw
    # A provider, or `<provider> <how its model's name begins>`; `<provider> search`, `sound` and `pictures` for those
    # Not `openai`: Azure passed, but OpenAI's own address has had no real call. evals/own-loop/check_provider.py does one, for all three
    'included': '2026-12-22: ten calls on our own test Machine: plain, tools, two at once, a stop, a long stream, the cache',
    'azure': '2026-12-22: GPT-6 Luna and GPT-6.1 Terra, two tools at once and thoughts given back; through our own gateway to Azure',
    'chatgpt': '2026-12-23: the owner\'s plan over their own sign-in here: two tools at once and their results given back, with GPT-6.2 Sol',
    'chatgpt search': '2026-12-23: one look on the web with GPT-6.2 Sol',
    'chatgpt pictures': '2026-12-24: the owner\'s plan over their own sign-in here: one, three, one in a tool\'s answer and a big one, with GPT-6.2 Sol',
    'anthropic': '2026-12-22: Haiku 5.5 on everything, Opus 5.6 on tools and thoughts, Opus 5.5 on the cache, Haiku 4.5 on tools',
    'anthropic search': '2026-12-22: one look on the web with Haiku 5.5',
    'azure search': '2026-12-22: one look on the web with GPT-6 Luna, through our own gateway to Azure',
    'azure sound': '2026-12-22: five made-up clips in English and Dutch with gpt-transcribe, through our own gateway to Azure',
    'google gemini-3.8-flash': '2026-12-22, a free key: two tools at once, a stop, a shape, a picture, a wrong key, and a run moved from GPT and back',
    'google gemini-3.5-flash-lite': '2026-12-27, a free key: two tools at once, pictures (one, three and a big one), a long answer in pieces, one cut off, an unknown model and a wrong key',
    'google gemini-4-hydrogen': '2026-12-22, a free key: two tools at once and their results given back',
    'google gemini-4-helium': '2026-12-22, a free key: two tools at once and their results given back; once busy or silent for minutes',
    'google gemini-helium': '2026-12-27, a free key: two tools at once and their results given back; Google was slow, three pictures got no answer in time',
    'openclaw': '2026-12-23, a free ChatGPT plan, OpenClaw 2026.11.33 running lean on our own test Machine: two tools at once, three runs at once, a stop, a restart halfway, with GPT-6 Luna',
    'openrouter anthropic/claude-haiku-5.5': '2026-12-27: two tools at once, pictures (one, three and a big one), a long answer in pieces, one cut off',
    'openrouter anthropic/claude-sonnet-5.6': '2026-12-27, little credit: two tools at once and an answer cut off',
    'openrouter deepseek/deepseek-v4.1-flash': '2026-12-27: two tools at once, a long answer in pieces, one cut off, an unknown model and a wrong key',
    'openrouter google/gemini-3.8-flash': '2026-12-27: two tools at once, a long answer in pieces, one cut off, an unknown model and a wrong key',
    'openrouter mistralai/mistral-5-flash': '2026-12-27: two tools at once, a long answer in pieces, one cut off; misread a number in a picture',
    'openrouter moonshotai/kimi-k3.2-flash': '2026-12-27: two tools at once, a long answer in pieces, one cut off; four pictures read, the big one not tried',
    'openrouter openai/gpt-6-luna': '2026-12-27: two tools at once, a long answer in pieces, one cut off, an unknown model and a wrong key; misread numbers in pictures',
    'openrouter openai/gpt-6.1-terra': '2026-12-27, little credit: two tools at once and an answer cut off',
    'openrouter openai/gpt-6.2-sol': '2026-12-27, little credit: two tools at once and an answer cut off',
    'openrouter qwen/qwen4-35b-a3b': '2026-12-27: two tools at once, a long answer in pieces, one cut off; misread a number in a big picture',
    'openrouter x-ai/grok-4.7': '2026-12-27, little credit: two tools at once and an answer cut off',
    'openrouter z-ai/glm-5.3-flash': '2026-12-27: two tools at once, a long answer in pieces, one cut off; misread a number in a big picture',
    'openrouter nvidia/nemotron-3-ultra': '2026-12-22, a free key: two tools at once, a stop, a shape, a wrong key, and a run moved from GPT and back',
}
AZURE = ('.openai.azure.com', '.services.ai.azure.com')
THROUGH = '/assistant/model'  # openclaw-plugin/route/model-route.ts, at OpenClaw's own address on this computer
THROUGH_KEY = 'model-route.key'  # beside the database: what the engine shows it
ASKED_FOR = 60  # seconds an answer of it holds: whether this OpenClaw can do it
_there, _there_lock = {}, threading.Lock()  # address: (when asked, whether it can)
SAME_ACCOUNT = {'auth_failed', 'usage_limited', 'not_eligible'}  # another model of the same provider fails on it too


@dataclasses.dataclass(frozen=True)
class Route:
    base_url: str
    key: str = dataclasses.field(repr=False)
    model: str = ''
    provider: str = ''
    window: int = WINDOW
    effort: str | None = None  # how much it thinks: thinking.py
    api: str = 'responses'  # which way of engine/src/providers
    headers: dict = dataclasses.field(default_factory=dict, repr=False)  # more of them, or the key where a provider wants it elsewhere
    client: str = dataclasses.field(default='', repr=False)  # of the ChatGPT sign-in this token is from
    sized: bool = True  # whether the owner's settings, or what we know of a provider, say how much it takes at once
    passed: tuple = ()  # what else its trial on this Machine showed (trial.py)

    def kind(self):
        """Its name in CHECKED; '' for an address of the owner's own."""
        if self.api in ('chatgpt', claude_program.API):
            return self.api  # the owner's plan: not what a key gets
        if self.base_url.startswith('http://127.0.0.1:') and self.base_url.endswith(THROUGH):
            return 'openclaw'
        if self.api == 'responses' and self.provider == 'included':
            return 'included'
        if self.api == 'responses' and (urllib.parse.urlsplit(self.base_url).hostname or '').endswith(AZURE):
            return 'azure'
        return self.provider if (self.api, self.base_url) == PROVIDERS.get(self.provider, ())[:2] else ''

    def checked(self):
        """Whether it may run here: its provider was checked, or, where one address has the models of many, this family of them."""
        kind = self.kind()
        return kind in CHECKED or bool(kind) and any(name.startswith(kind + ' ') and f'{kind} {self.model}'.startswith(name) for name in CHECKED)

    def searches(self):
        """Whether it may look on the web itself, for a start that says `search`."""
        return self.kind() + ' search' in CHECKED or 'search' in self.passed

    def for_work(self, work):
        """This route with what its calls are for, one of the fixed words the cloud counts (docs: openclaw-plugin/purpose.ts), on
        Included AI only: no other provider hears it."""
        if self.kind() != 'included' or not re.fullmatch('[a-z_]{1,30}', str(work or '')):
            return self
        return dataclasses.replace(self, headers={**self.headers, 'X-Machine-Purpose': work})

    def told(self):
        """As the engine gets it. The key goes over the pipe only."""
        return {'api': self.api, 'base_url': self.base_url, 'key': self.key, 'headers': self.headers, 'model': self.model, 'window': self.window, 'effort': self.effort}


def settings(config):
    """The file that says which model and with which key: OpenClaw's, or our own in its format (openclaw_off.ai)."""
    return theirs(openclaw_off.ai(config))


def theirs(config):
    """OpenClaw's own file, for everything but the model."""
    try:
        found = json.loads(openclaw_side.settings_file(config).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    return found if isinstance(found, dict) else {}


def environment(config, found):
    """Where OpenClaw's own documentation puts keys as variables, the first one that has a name counts: the .env file in its
    folder, then `env` in openclaw.json. What only its service was started with can't be seen from here."""
    known = {}
    for name in ('vars', None):
        block = (found.get('env') or {}).get(name) if name else found.get('env')
        known.update({k: v for k, v in (block or {}).items() if isinstance(v, str)} if isinstance(block, dict) else {})
    with contextlib.suppress(OSError, ValueError):
        for line in (openclaw_side.state_dir(config) / '.env').read_text(encoding='utf-8').splitlines():
            name, is_one, value = line.strip().removeprefix('export ').partition('=')
            value = value.strip()
            if is_one and name.strip().isidentifier():
                known[name.strip()] = value[1:-1] if len(value) > 1 and value[0] == value[-1] and value[0] in '"\'' else value.split(' #')[0].strip()
    return known


def secret(config, found, key):
    """A key written in openclaw.json, in the file it points to, or in a variable of environment(). Anything else (a program): ''."""
    if isinstance(key, dict) and key.get('source') == 'file':
        store = ((found.get('secrets') or {}).get('providers') or {}).get(key.get('provider')) or {}
        if store.get('source') != 'file' or store.get('mode') != 'singleValue':
            return ''
        try:
            return Path(store['path']).expanduser().read_text(encoding='utf-8').strip()
        except (OSError, KeyError):
            return ''
    if isinstance(key, dict):
        return environment(config, found).get(key.get('id'), '') if key.get('source') == 'env' else ''
    if not isinstance(key, str):
        return ''
    name = re.fullmatch(r'\$(?:\{(\w+)\}|(\w+))|([A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+)', key)  # the last: a bare name is a variable to OpenClaw too
    return environment(config, found).get(name[1] or name[2] or name[3], '') if name else '' if '$' in key or key.startswith('secretref') else key


def stored(config, found, provider, names, chosen=False):
    """The owner's key for a provider OpenClaw knows itself: from its key store, or a variable when that has nothing for it.
    '' with a sign-in there (unless the owner chose the key: `chosen`), or with more than one key: then none is billed without the owner's choice, and OpenClaw knows which.
    In our own file (machine/engine/own_ai.py) it stands with the provider."""
    if openclaw_off.ours(config):
        return secret(config, found, (((found.get('models') or {}).get('providers') or {}).get(provider) or {}).get('apiKey'))
    named = ((found.get('auth') or {}).get('profiles') or {}).values()
    kinds = {str(p.get('mode')) for p in named if isinstance(p, dict) and p.get('provider') == provider}
    kinds |= {kind for of, kind, _ in openclaw_side.profile_routes(config) if of == provider}
    if chosen and 'api_key' in kinds:
        kinds = {'api_key'}
    if not kinds:
        known = environment(config, found)
        return next((known[name] for name in names if known.get(name)), '')
    if kinds != {'api_key'}:
        return ''
    try:
        keys = {k['key'] for k in openclaw_side.Side(config).read_api_keys() if k['provider'] == provider}
        return keys.pop() if len(keys) == 1 else ''
    except openclaw_side.OpenClawError:
        return ''


def safe(address):
    """An address a key and someone's mail may go to: encrypted, or on this computer or its own network."""
    url = urllib.parse.urlsplit(str(address or ''))
    if url.scheme != 'http':
        return url.scheme == 'https' and bool(url.hostname)
    return at_home(address)


def at_home(address):
    """A server on this computer or its own network, which may ask for no key."""
    try:
        return ipaddress.ip_address(urllib.parse.urlsplit(str(address or '')).hostname or '').is_private
    except ValueError:
        return urllib.parse.urlsplit(str(address or '')).hostname == 'localhost'


def room(config, found, provider, model, unsaid=WINDOW):
    """How many tokens this model takes at once here, as OpenClaw goes by it: the model's own size and the owner's lower limit
    (contextTokens, of the model or of all runs), or the size OpenClaw's catalog has. unsaid: when nobody says it."""
    entry = ((found.get('models') or {}).get('providers') or {}).get(provider)
    listed = next((m for m in (entry.get('models') if isinstance(entry, dict) else None) or [] if isinstance(m, dict) and m.get('id') == model), {})
    said = answer_size.sizes(listed) or answer_size.known(config.get('openclaw_package_dir'), provider, model)
    return int(min([*said, *answer_size.main_model(found)[1]] if said else [unsaid, *answer_size.main_model(found)[1]]))


def own_entry(config, found, entry, provider, model, asked=None):
    """The route of a provider that openclaw.json describes: Included AI, or one the owner added."""
    listed = next((m for m in entry.get('models') or [] if isinstance(m, dict) and m.get('id') == model), {})
    api = listed.get('api') or entry.get('api')
    way, address = WAYS.get(api), entry.get('baseUrl')
    if not way or not safe(address) or entry.get('request'):
        return None
    headers = {name: secret(config, found, value) for name, value in {**(entry.get('headers') or {}), **(listed.get('headers') or {})}.items()}
    key = '' if entry.get('authHeader') is False else secret(config, found, entry.get('apiKey'))
    if not all(headers.values()) or not (key or headers or way == 'ollama' or not entry.get('apiKey') and at_home(address)):
        return None
    if key and api == 'azure-openai-responses':
        headers, key = {'api-key': key, **headers}, ''
    if key and way == 'messages' and entry.get('authHeader'):
        headers, key = {'Authorization': 'Bearer ' + key, **headers}, ''
    if way == 'completions':  # those we know better by their address; on this computer it says nothing, Ollama's is anyone's there
        host = urllib.parse.urlsplit(address).hostname
        way = next((known for known, url, _ in PROVIDERS.values() if url.startswith('https:') and urllib.parse.urlsplit(url).hostname == host), way)
    return Route(address, key, model, provider, room(config, found, provider, model, AT_HOME if way == 'ollama' else WINDOW), thinking.effort(config, provider, model, asked, way, listed), way, headers,
                 sized=bool(listed.get('contextWindow')))


def signed_in(config, model, background, refused=None, asked=None):
    """The owner's ChatGPT plan with a token of their own sign-in to this app, thinking as much as in OpenClaw. None: not
    signed in, not for this, or a level only OpenClaw can place (max, ultra: machine/chatgpt_plan.py leaves those there too)."""
    if thinking.effort(config, 'openai', model, asked, 'chatgpt') in ('max', thinking.ELSEWHERE):
        return None
    try:
        own = importlib.import_module('machine.credentials.own_chatgpt')
    except ImportError:
        return None
    try:
        token, client = own.access(config, background, refused=refused)
    except own.Refused:
        return None
    model = chatgpt_plan.there(config, client, model) or model  # another one while the plan doesn't have it, where no OpenClaw can take it
    effort = thinking.effort(config, 'openai', model, asked, 'chatgpt')
    if effort in ('max', thinking.ELSEWHERE):
        return None
    return Route(PROVIDERS['openai'][1], token, model, 'openai', room(config, settings(config), 'openai', model), effort, 'chatgpt', client=client)


def through_key(config):
    """What the engine shows OpenClaw's plugin (openclaw-plugin/route/model-route.ts): made once, for this account only."""
    path = Path((config or {}).get('database') or '~/.local/share/personal-assistant/events.sqlite').expanduser().parent / THROUGH_KEY
    with contextlib.suppress(FileExistsError):
        with os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), 'w') as handle:
            handle.write(secrets.token_hex(32))
    return path.read_text(encoding='utf-8').strip()


def signs_in_there(config):
    """Whether OpenClaw keeps a ChatGPT sign-in of its own."""
    return any(of == 'openai' and kind == 'oauth' for of, kind, _ in openclaw_side.profile_routes(config))


def through_openclaw(config, model, asked=None):
    """The ChatGPT sign-in OpenClaw keeps: OpenClaw makes the call and passes on the answer, we never see a token. None: not
    switched on, no such sign-in, a level only OpenClaw can place, or this OpenClaw can't do it now (its helpers moved, or
    it is down). Then the whole run is OpenClaw's, from its start."""
    if not feature_flags.on(config, 'own_loop_through_openclaw') or not signs_in_there(config):
        return None
    effort = thinking.effort(config, 'openai', model, asked, 'chatgpt')
    if effort in ('max', thinking.ELSEWHERE):
        return None
    address = f'http://127.0.0.1:{openclaw_gateway.port(config)}{THROUGH}'
    try:
        key = through_key(config)
    except OSError:
        return None
    with _there_lock:
        when, can = _there.get(address, (None, False))
        if when is None or time.monotonic() - when > ASKED_FOR or not can:
            try:
                ask = urllib.request.Request(address + '/responses', headers={'Authorization': 'Bearer ' + key})
                with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(ask, timeout=3) as answer:
                    can = json.loads(answer.read(1000)).get('ok') is True
            except (OSError, ValueError, AttributeError):
                can = False
            _there[address] = (time.monotonic(), can)
    return Route(address, key, model, 'openai', room(config, settings(config), 'openai', model), effort) if can else None


def route(config, provider=None, model=None, background=True, asked=None):
    """The way there for a run: way_to(), when it was checked with real calls and knows the thinking level. None: OpenClaw does it."""
    found = on_claude(config, provider, model, asked) or way_to(config, provider, model, background, asked)
    return proven(config, found) if found and found.effort != thinking.ELSEWHERE else None


def proven(config, way):
    """This route when one of us checked it, or as its trial on this Machine found it. None: neither."""
    return way if way.checked() else trial.known(config, way)


def untried(config, provider, model):
    """The way to a model that only has to prove itself here before our engine may use it, else None."""
    found = on_claude(config, provider, model) or way_to(config, provider, model)
    return found if found and found.effort != thinking.ELSEWHERE and not proven(config, found) else None


def on_claude(config, provider, model, asked=None):
    """The owner's Claude plan, through their own `claude` program: no key and no address here, that program has the sign-in."""
    ref = f'{provider}/{model}' if provider and model else chat_model.main(config or {})[0]
    provider, _, model = str(ref or '').split('@', 1)[0].partition('/')
    if not model or not chat_model.claude_code(config or {}, f'{provider}/{model}') or not claude_program.program(config):
        return None
    model = claude_plan.there(config, model) or model  # another one while the plan doesn't have it
    return Route('', '', model, provider, effort=thinking.effort(config, provider, model, asked, 'messages'), api=claude_program.API)


def way_to(config, provider=None, model=None, background=True, asked=None):
    """Any way there that the owner's settings have, checked or not (the model list shows them all). `background`: The Machine's
    own work, for which a ChatGPT plan needs the owner's second yes. `asked`: the thinking level this start asks for."""
    config = openclaw_off.ai(config)
    found = settings(config)
    if not (provider and model):
        main = ((found.get('agents') or {}).get('defaults') or {}).get('model') or ''
        provider, _, model = str(main.get('primary') or '' if isinstance(main, dict) else main).partition('/')
    model, pinned, _ = str(model or '').partition('@')  # what follows names a sign-in of OpenClaw's
    ref = f'{provider}/{model}'
    if not provider or not model or chat_model.claude_code(config, ref):
        return None
    entry = ((found.get('models') or {}).get('providers') or {}).get(provider)
    if isinstance(entry, dict) and entry.get('baseUrl'):
        return own_entry(config, found, entry, provider, model, asked)
    if provider not in PROVIDERS:
        return None
    if provider == 'ollama':  # on this computer, without settings of its own
        way, address, _ = PROVIDERS[provider]
        return Route(address, '', model, provider, AT_HOME, thinking.effort(config, provider, model, asked, way), way, sized=False)
    by = models.openai_by(config) if provider == 'openai' else None  # what the owner chose: the other one never stands in for it
    own = signed_in(config, model, background, asked=asked) if provider == 'openai' and by != 'key' else None
    own = own or (through_openclaw(config, model, asked) if provider == 'openai' and by != 'key' and not pinned else None)  # the route can't say which sign-in
    way, address, names = PROVIDERS[provider]
    key = '' if own or by == 'plan' else stored(config, found, provider, names, chosen=by == 'key')
    if key and provider == 'anthropic':
        model = claude_plan.there(config, model, key) or model  # another one while its account can't have it
    return own or (Route(address, key, model, provider, room(config, found, provider, model), thinking.effort(config, provider, model, asked, way), way) if key else None)


def more_there(config, background=True):
    """Whether OpenClaw has a fallback model that doesn't run here: then a run that ended here because its model gave no
    answer is better tried again there. A run on a Claude plan has none here: its program can't change to another."""
    main, refs = model_fallback.configured(config)
    refs = model_fallback.separate(main, refs, config) if background else refs
    return bool(refs) and chat_model.claude_code(config or {}, main) or any(next_way(config, ref, background) is None for ref in refs)


def next_way(config, ref, background, asked=None):
    """The route of a fallback model for a run that is going in our engine: never a Claude plan, which is another program."""
    way = route(config, *ref.split('/', 1), background, asked)
    return way if way and way.api != claude_program.API else None


def for_others(config):
    """What answers when someone else's question starts the work and the main model is on the owner's ChatGPT plan, which OpenAI allows
    for the owner's own activity only (chatgpt_plan.OWN): the first of their fallback models that background work may use and that no
    plan pays for. None: none is set up."""
    main, refs = model_fallback.configured(config)
    for ref in model_fallback.separate(main, refs, config):
        way = route(config, *ref.split('/', 1))
        if way and way.api not in ('chatgpt', 'openclaw', claude_program.API):
            return ref
    return None


def on_same_key(config, failed, error, asked=None):
    """The way on when Anthropic won't give an API key's account the newest model: the one before it, on the same key. Else None."""
    if error != 'no_model' or failed.provider != 'anthropic' or not failed.key:
        return None
    claude_plan.lacks(failed.model, failed.key)
    other = way_to(config, failed.provider, failed.model, asked=asked)
    if not other or other.model == failed.model or other.effort == thinking.ELSEWHERE:
        return None
    LOG.info('engine goes on with another model on the same key')
    return proven(config, other)


def after(config, tried, error, background=True, asked=None):
    """How a run goes on after its model gave no answer (the engine's `route` line): a fresh token for the same model, else
    the owner's next fallback model. None: it ends here. tried: the routes it had, the failed one last. In the background
    only what is billed apart from the main model, as today (model_fallback.separate): never a costlier model."""
    failed = tried[-1]
    if failed.api == 'chatgpt':
        if error == 'auth_failed' and sum(way.api == 'chatgpt' and way.model == failed.model for way in tried) == 1:
            fresh = signed_in(config, failed.model, background, refused=failed.key, asked=asked)
            if fresh:
                return fresh
        if error == 'provider_error':  # tried again already (engine/src/run.rs), and still no room: this run goes on with the plan's other model, the next one starts as chosen
            name = chatgpt_plan.when_busy(failed.client, failed.model)
            other = signed_in(config, name, background, asked=asked) if name else None
            if other and other.model == name:
                LOG.info('engine goes on with another model of the plan after=%s busy=%s model=%s', error, failed.model, name)
                return other
        if error == 'no_model':  # the free plan has no Sol, though it can be listed: the same sign-in goes on with one it has
            chatgpt_plan.lacks(failed.client, failed.model)
            if any(way.api == 'chatgpt' and chatgpt_plan.WHEN_BUSY.get(way.model) == failed.model and not chatgpt_plan.lacking(way.client, way.model) for way in tried[:-1]):
                return None  # it only stood in for one that was busy: never further down
            other = signed_in(config, failed.model, background, asked=asked)
            if other and other.model not in {way.model for way in tried if way.api == 'chatgpt'}:
                LOG.info('engine goes on with another model of the plan')
                return other
        if error == 'not_eligible':
            importlib.import_module('machine.credentials.own_chatgpt').not_eligible(config, failed.client)
    if other := on_same_key(config, failed, error, asked):
        return other
    main, refs = model_fallback.configured(config)
    if background:
        refs = model_fallback.separate(main, refs, config)
    had = {(way.provider, way.model) for way in tried}
    for ref in refs:
        provider, _, model = ref.partition('/')
        if (provider, model) in had or (error in SAME_ACCOUNT and provider == failed.provider):
            continue
        way = next_way(config, ref, background, asked)
        if way:
            LOG.info('engine goes on with another model after=%s', error)
            return way
    return None


def reads_pictures(config, way):
    """Whether the model reads pictures in a message: known from the owner's settings, or a key's own provider, whose models
    here all do. On a ChatGPT sign-in too, OpenClaw's or our own (both tried on 2026-12-24, in a message and in a tool's answer),
    but for the small Spark models, which read words only."""
    if way.kind() in ('openclaw', 'chatgpt'):
        return 'spark' not in way.model
    return way.kind() in ('openai', 'anthropic', 'claude') or models.takes_images(config, f'{way.provider}/{way.model}')
