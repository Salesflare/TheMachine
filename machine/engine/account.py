"""Which models the owner's keys and sign-ins offer, asked of the providers themselves: what OpenClaw's Gateway answers to
`models.list`, without the Gateway. listing() gives the same rows, so chat_model.parse_catalog reads them as before.

Each provider is asked at its own address for its list (free, no model call), with the key or token way_to() finds. Claude on a
plan: the owner's own `claude` program says it, without a prompt. A provider that doesn't answer keeps its last list, and what
the owner's settings name is always there, so a chosen model never goes missing."""
from __future__ import annotations

import hashlib
import importlib
import json
import logging
import re
import subprocess
import tempfile
import urllib.error
import urllib.request

import chat_model
from machine import chatgpt_plan
from machine.credentials import own_chatgpt
from machine.models import claude_print
from machine.help import chat as help_chat
from machine.models import direct as model_direct
import model_fallback
from machine.models import key as model_key
from machine.engine import route as routes
from machine.engine import trial

LOG = logging.getLogger('personal-assistant')
SECONDS = 15
MOST = 20_000_000  # bytes of one list; OpenRouter's is about 1 MB
LEVELS = ('off', 'low', 'medium', 'high')  # for a model that thinks, when its provider doesn't say which levels
DEEPER = (*LEVELS, 'xhigh')  # OpenAI's from GPT-5.2: its list has names only
OPENAI = re.compile(r'gpt-(?:5\.[2-9]|[6-9](?:\.\d+)?)(?:-(?!\d{4}-)[a-z]+)*')  # the ones that take these levels, without dated copies
NO_CHAT = re.compile(r'image|audio|tts|live|realtime|transcribe|embedding|search|robotics|computer-use|omni')
WORDS = {  # a failed check in words that model_check reads as it reads a provider's (its limit(), AUTH and NOT_REACHED)
    'usage_limited': 'Usage limit reached.', 'rate_limited': 'Rate limit: too many requests.', 'auth_failed': 'Unauthorized: the key or sign-in was refused.',
    'not_eligible': 'Forbidden: this plan does not allow it.', 'no_model': 'This model is not available with this key or sign-in.'}
_last = {}  # (provider, address, key's hash): rows, in memory only


def levels(names):
    """The provider's words for its levels as ours."""
    found = {'off' if name == 'none' else name for name in names if isinstance(name, str)}
    return [name for name in chat_model.LEVELS if name in found]


def row(provider, model, name=None, thinks=(), default=None):
    default = {'none': 'off'}.get(default, default)
    return {'provider': provider, 'id': model, 'name': name or model, 'available': True, 'thinkingLevels': [{'id': level} for level in thinks],
            **({'thinkingDefault': default} if default in thinks else {})}


def of_openai(data):
    return [row('openai', m['id'], None, DEEPER) for m in data['data'] if OPENAI.fullmatch(m['id']) and not NO_CHAT.search(m['id'])]


def of_chatgpt(data):
    """What this plan may use. The page names slug, display_name and visibility; the levels only when they come along."""
    return [row('openai', m['slug'], m.get('display_name'), levels(x.get('effort') for x in m.get('supported_reasoning_levels') or []) or DEEPER,
                m.get('default_reasoning_level')) for m in data['models'] if m.get('visibility') == 'list']


def of_anthropic(data):
    found = []
    for m in data['data']:
        effort = (m.get('capabilities') or {}).get('effort') or {}
        thinks = levels(name for name, can in effort.items() if isinstance(can, dict) and can.get('supported'))
        found.append(row('anthropic', m['id'], m.get('display_name'), thinks))
    return found


def of_google(data):
    return [row('google', m['name'].removeprefix('models/'), m.get('displayName'), LEVELS if m.get('thinking') else ())
            for m in data['models'] if m['name'].startswith('models/gemini-') and 'generateContent' in (m.get('supportedGenerationMethods') or [])
            and not NO_CHAT.search(m['name'])]


def of_mistral(data):
    """The names that stay (`...-latest`): every dated copy is in the list too."""
    can = lambda m, what: (m.get('capabilities') or {}).get(what) is True  # noqa: E731
    return [row('mistral', m['id'], m['id'], LEVELS if can(m, 'reasoning') else ()) for m in data['data']
            if m['id'].endswith('-latest') and can(m, 'completion_chat') and can(m, 'function_calling')]


def of_openrouter(data):
    """Those that can use tools and write text, in its order. A `:batch` one answers hours later."""
    found = []
    for m in data['data']:
        if m['id'].endswith(':batch'):
            continue
        thinking = m.get('reasoning')
        if 'tools' in (m.get('supported_parameters') or []) and 'text' in ((m.get('architecture') or {}).get('output_modalities') or []):
            thinks = () if not thinking else levels(thinking.get('supported_efforts') or ()) or LEVELS[bool(thinking.get('mandatory')):]
            found.append(row('openrouter', m['id'], m.get('name'), thinks, (thinking or {}).get('default_effort')))
    return found


ASK = {  # provider: (its list, how the key goes along, how to read the answer)
    'openai': ('/models', lambda key: {'Authorization': 'Bearer ' + key}, of_openai),
    'anthropic': ('/models?limit=1000', lambda key: {'x-api-key': key, 'anthropic-version': '2023-06-01'}, of_anthropic),
    'google': ('/../models?pageSize=1000', lambda key: {'x-goog-api-key': key}, of_google),  # beside the address for OpenAI's format, which says less
    'mistral': ('/models', lambda key: {'Authorization': 'Bearer ' + key}, of_mistral),
    'openrouter': ('/models', lambda key: {'Authorization': 'Bearer ' + key}, of_openrouter),
}


def asked(way, opener=None):
    """The rows of one provider: its answer now, else its last one for this key, else none."""
    path, headers, read = ASK[way.provider]
    if way.api == 'chatgpt':
        read = of_chatgpt
    mine = (way.provider, way.api, hashlib.sha256(way.key.encode()).hexdigest())
    address = (way.base_url + path).replace('/openai/..', '')
    call = urllib.request.Request(address, headers={**headers(way.key), 'Accept': 'application/json', 'User-Agent': 'the-machine'})
    try:
        with (opener or model_key._open)(call, timeout=SECONDS) as response:
            _last[mine] = read(json.loads(response.read(MOST)))
    except (OSError, ValueError, LookupError, TypeError, AttributeError) as error:  # HTTPError is an OSError
        LOG.info('model list not read provider=%s code=%s', way.provider, getattr(error, 'code', type(error).__name__))
        if isinstance(error, urllib.error.HTTPError):
            error.close()
    return _last.get(mine, [])


def claude_name(model):
    """claude-haiku-4-5-20251001: Claude Haiku 4.5. Claude Code's own names for them are only Opus or Haiku."""
    words = [word for word in model.split('-') if not re.fullmatch(r'\d{8}', word)]
    return re.sub(r'(?<=\d) (?=\d)', '.', ' '.join(words).title())


def of_claude(config, run=subprocess.run):
    """What Claude Code offers, from its own answer to `initialize` (its Agent SDK's supportedModels): no prompt, no model call."""
    program = config.get('claude') is not False and claude_print.binary(config)
    if not program:
        return []
    ask = {'type': 'control_request', 'request_id': 'init', 'request': {'subtype': 'initialize'}}
    try:
        with tempfile.TemporaryDirectory(prefix='claude-models-') as folder:
            said = run([str(program), '-p', '--input-format', 'stream-json', '--output-format', 'stream-json', '--verbose', '--tools', '',
                        '--strict-mcp-config', '--disable-slash-commands', '--no-session-persistence', '--setting-sources', ''],
                       input=json.dumps(ask) + '\n', capture_output=True, text=True, timeout=60, cwd=folder, env=claude_print.env()).stdout
        answers = [json.loads(line) for line in said.splitlines() if '"control_response"' in line]
        found = {m['resolvedModel']: m for m in answers[0]['response']['response']['models'] if m.get('resolvedModel') and m.get('value') != 'default'}
        _last['claude'] = [row('claude-cli', name, claude_name(name), levels(m.get('supportedEffortLevels') or ()))
                           for name, m in found.items()]
    except (OSError, ValueError, LookupError, TypeError, AttributeError, subprocess.SubprocessError) as error:
        LOG.info('model list not read provider=claude code=%s', type(error).__name__)
    return _last.get('claude', [])


def listing(config, opener=None, run=subprocess.run):
    """{'models': rows}: what the owner's settings describe or name, then what each provider they have a key for offers."""
    found = routes.settings(config)
    main, fallbacks = model_fallback.configured(config)
    defaults = chat_model.openclaw_settings(config)
    entries = {name: entry for name, entry in ((found.get('models') or {}).get('providers') or {}).items() if isinstance(entry, dict) and entry.get('baseUrl')}
    rows = [row(name, m['id'], m.get('name'), LEVELS if m.get('reasoning') else ()) for name, entry in entries.items()
            for m in entry.get('models') or [] if isinstance(m, dict) and m.get('id') and routes.way_to(config, name, m['id'], False)]
    for provider in ASK:
        way = None if provider in entries else routes.way_to(config, provider, 'any', False)
        rows += asked(way, opener) if way else []
    if chat_model.claude_code(config, main) or chat_model.runtime(config, 'anthropic/*') == 'claude-cli':
        rows += of_claude(config, run)
    known = {(r['provider'], r['id']) for r in rows}
    named = [ref.split('@', 1)[0].partition('/') for ref in (main, *fallbacks, *(defaults.get('models') or {})) if '/' in ref and not ref.endswith('*')]
    for provider, _, model in dict.fromkeys(named):
        if (provider, model) not in known and routes.way_to(config, provider, model, False):
            rows.insert(0, row(provider, model))
    return {'models': rows}


QUESTION = {  # how a provider's own address is asked one short question: (its path, the body); all others speak chat completions
    'responses': ('/responses', lambda model: {'model': model, 'input': model_fallback.PROMPT, 'max_output_tokens': 16, 'store': False}),
    'messages': ('/messages', lambda model: {'model': model, 'max_tokens': 8, 'messages': [{'role': 'user', 'content': model_fallback.PROMPT}]})}


def ask_key(config, ref, opener=None):
    """(ok, the provider's own words) of one short question with the owner's own API key straight to its provider, or None: not such a
    key, or no clear answer. OpenClaw rests the whole provider after one refusal ("skipping all models"), and then says neither why nor
    whether another model of it answers (model_check.check)."""
    provider, _, model = str(ref or '').split('@', 1)[0].partition('/')
    way = routes.way_to(config, provider, model, False) if model and provider in ASK else None
    if not way or not way.key or way.kind() != provider:
        return None
    path, body = QUESTION.get(way.api) or ('/chat/completions', lambda name: {'model': name, 'max_tokens': 8, 'messages': [{'role': 'user', 'content': model_fallback.PROMPT}]})
    headers = {'Authorization': 'Bearer ' + way.key} if way.api != 'messages' else ASK['anthropic'][1](way.key)
    call = urllib.request.Request(way.base_url + path, json.dumps(body(model)).encode(), {**headers, 'Content-Type': 'application/json', 'User-Agent': 'the-machine'})
    try:
        with (opener or model_key._open)(call, timeout=SECONDS):
            return True, None
    except urllib.error.HTTPError as error:
        with error:
            try:
                said = json.loads(error.read(100_000))
            except (OSError, ValueError):
                said = None
        said = said[0] if isinstance(said, list) and said else said  # Google's chat completions answer in a list
        found = said.get('error') if isinstance(said, dict) and isinstance(said.get('error'), dict) else said if isinstance(said, dict) else {}
        words = ' | '.join(str(found[k]) for k in ('message', 'detail', 'code', 'type') if isinstance(found.get(k), (str, int)))
        return None if error.code >= 500 else (False, f'HTTP {error.code}: {words}')
    except (OSError, ValueError):
        return None


def ask_plan(config, ref, opener=None):
    """(ok, the reason) of one short question that only the owner's ChatGPT plan can answer: their sign-in to this app, else the one
    OpenClaw keeps, named in the question so that OpenClaw takes no key for it."""
    model = str(ref).split('@', 1)[0].partition('/')[2]
    if own_chatgpt.status(config).get('signed_in'):
        try:
            return bool(chatgpt_plan.run(config, model_fallback.PROMPT, f'openai/{model}', timeout=model_fallback.TIMEOUT, purpose='model_check')), None
        except chatgpt_plan.Down as down:
            return False, chatgpt_plan.NOT_ON_PLAN if chatgpt_plan.missing(config, f'openai/{model}') else 'ChatGPT is not signed in.' if str(down) == 'signed_out' else WORDS.get(str(down), 'The provider gave no answer.')
        except help_chat.Unavailable as error:
            return False, 'Its usage limit is reached.' if chatgpt_plan.limited(config) else str(error)
    profiles = ((routes.settings(config).get('auth') or {}).get('profiles') or {}).items()
    name = next((name for name, row in profiles if isinstance(row, dict) and row.get('provider') == 'openai' and row.get('mode') == 'oauth'), None)
    if not name or not routes.signs_in_there(config):
        return False, 'ChatGPT is not signed in.'
    way = routes.through_openclaw(config, model)
    if not way:
        return False, 'The provider gave no answer.'
    asked = {'model': f'{model}@{name}', 'stream': True, 'input': [{'type': 'message', 'role': 'user', 'content': [{'type': 'input_text', 'text': model_fallback.PROMPT}]}]}
    call = urllib.request.Request(way.base_url + '/responses', json.dumps(asked).encode(), {'Authorization': 'Bearer ' + way.key, 'Content-Type': 'application/json'})
    try:
        with (opener or urllib.request.build_opener(urllib.request.ProxyHandler({})).open)(call, timeout=model_fallback.TIMEOUT) as answer:
            said = answer.read(1_000_000).decode(errors='replace')
    except urllib.error.HTTPError as error:
        with error:
            return False, f'HTTP {error.code}: ' + error.read(4000).decode(errors='replace')
    except (OSError, ValueError):
        return False, 'The provider gave no answer.'
    return ('response.output_text.delta' in said and 'response.failed' not in said), None if 'response.failed' not in said else said[-2000:]


def ask_by(config, ref, by):
    """(ok, the reason) of a short question answered by what the owner chose, their ChatGPT 'plan' or their 'key', never by the other one."""
    chosen = {**config, 'openai_by': by}
    if by == 'plan':
        return ask_plan(chosen, ref)
    return ask_key(chosen, ref) or (False, 'The provider gave no answer.')


def check(config, model=None, ask=None):
    """(ok, error) of one tiny turn on that model alone, for model_check.probe while `own_loop` is on. ask: once.run's shape."""
    ask = ask or importlib.import_module('machine.engine.kinds.once').run
    ref = str(model or model_fallback.configured(config)[0] or '').split('@', 1)[0]
    new = routes.untried(config, *ref.split('/', 1)) if '/' in ref else None
    if new and (failed := trial.run(config, new)):
        return False, WORDS.get(failed) or trial.why(failed)
    try:
        return bool(ask(config, model_fallback.PROMPT, model, timeout=model_fallback.TIMEOUT)), None
    except model_direct.Down as down:
        return False, WORDS.get(str(down), 'The provider gave no answer.')
    except help_chat.Unavailable:
        return False, f'No answer within {model_fallback.TIMEOUT} seconds.'
