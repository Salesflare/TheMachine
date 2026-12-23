"""One-shot model turns on the ChatGPT sign-in straight from the sign-in service (docs/credential-broker.md, Callers).

With `"credential_broker": true`, a one-shot turn (reviews in batches, briefs and summaries, search answers, Help, the
background passes: everything that goes through model_service) whose model is on the ChatGPT sign-in asks the sign-in
service for the access token over its local socket (one connection kept open, from memory) and calls the ChatGPT route
itself. No Gateway hop, no Node process.

It is the same call OpenClaw 2026.11.10 makes for `openclaw infer model run --gateway` (its own session, no tools,
promptMode none; @openclaw/ai's openai-chatgpt-responses transport, whose default is "auto": a WebSocket first, then
SSE). This one is always plain SSE, OpenClaw's own way when the WebSocket is not there. The same endpoint,
instructions text, input, `text.verbosity`, `include`, reasoning effort for each thinking level (with thinkingDefault from openclaw.json
when the turn names none), a new session, and the same headers (originator openclaw, its User-Agent,
OpenAI-Beta, session_id). One difference: its prompt_cache_key is not the session's but this Machine's for the turn's
purpose (cache_key), so prefix caching works across a review's chunks and a pass's calls. What is not taken here is
left to OpenClaw (`request` raises Down): a level whose effort depends on the model (max, ultra), a model on the legacy
`openai-codex` provider, and a model OpenClaw would run on an OpenAI API key (an api-key route, a platform base URL).

It falls back to OpenClaw's path (raises Down, nothing sent, or nothing answered) whenever it can't be sure:
- the flag is off, or the model is not on the ChatGPT sign-in (a Claude sign-in, an API key, another provider);
- the service is down, has no app caller token yet, refuses, or has no ChatGPT sign-in (OpenClaw still owns it);
- the access token ends within MARGIN seconds: an access token is never sent after (or close to) its end; the service
  renews it ahead of time, so this means it is late, and OpenClaw's own copy is used meanwhile;
- OpenAI answers with an error status, or ends the stream with response.failed or error, before any of the answer (a
  usage limit, a 401, a 5xx, a refusal): OpenClaw's path takes the turn with its own limits, fallbacks and words.
Once an answer has started streaming, the turn is never sent again (it would be paid twice): a stream that breaks,
ends before response.completed or runs out of time ends as OpenClaw's path would, help_chat.Unavailable with the same
words. Part of an answer is never an answer.

The token is never logged, put in an error, or kept beyond the call: errors are codes."""
from __future__ import annotations

import hashlib
import http.client
import json
import platform
import socket
import sys
import threading
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path

import models
from help_chat import Unavailable, too_long
from i18n import t
from machine.credentials import APP_TOKEN, CHATGPT, enabled
from machine.credentials.broker import Client, Refused
from machine.credentials.refresh import PROBE_URL
from machine.credentials.vault import folder

MARGIN = 120          # seconds: an access token ending sooner is never sent (OpenClaw's path instead)
MAX_ANSWER = 4_000_000  # bytes of streamed answer read at most
PROVIDER = 'openai'   # OpenClaw 2026.11's ChatGPT route (openai-chatgpt-responses); openai-codex is its legacy id
# OpenClaw's system prompt for a model run (promptMode none: system-prompt buildAgentSystemPrompt)
INSTRUCTIONS = ('You are a personal assistant running inside OpenClaw.\nCurrent model identity: {ref}. If asked what '
                'model you are, answer with this value for the current run.')
ALIASES = {'none': 'off', 'on': 'low', 'think hard': 'low', 'think': 'minimal', 'min': 'minimal', 'med': 'medium',
           'harder': 'medium', 'ultrathink': 'high', 'highest': 'high', 'auto': 'adaptive', 'extrahigh': 'xhigh',
           'maximum': 'max'}  # OpenClaw's thinking.shared aliases
EFFORT = {'minimal': 'low', 'low': 'low', 'medium': 'medium', 'high': 'high', 'xhigh': 'xhigh',
          'adaptive': 'medium'}  # level -> reasoning effort on GPT-5.2 and later (minimal is not offered: low)
DEFAULT_LEVEL = 'medium'  # OpenClaw's default for a reasoning model on the ChatGPT route
ONE_SHOT = 'one-shot'  # the purpose of a turn whose caller names none (cache_key)

_lock = threading.Lock()
_clients = {}


class Down(Exception):
    """Not taken, never sent: the turn goes OpenClaw's way. Its text is a code, never a value."""


def _openclaw_json(config):
    path = Path((config or {}).get('openclaw_config') or Path.home() / '.openclaw' / 'openclaw.json').expanduser()
    try:
        found = json.loads(path.read_text())
    except (OSError, ValueError):
        return {}
    return found if isinstance(found, dict) else {}


def chatgpt_ref(config, model=None):
    """(provider, name) when this turn's model (or OpenClaw's main model) is on the ChatGPT sign-in, else None."""
    provider, _, name = (model or models.openclaw_model(config) or '').partition('/')
    return (provider, name) if provider in models.CHATGPT_PROVIDERS and name else None


def takes(config, model=None):
    """Whether to try the service first for this turn (flag on and a ChatGPT model)."""
    return enabled(config) and chatgpt_ref(config, model) is not None


def level(config, model_ref, thinking=None, default=DEFAULT_LEVEL):
    """The thinking level OpenClaw would use for this turn: the turn's own, else the default agent's thinkingDefault,
    the model's `thinking` param, agents.defaults.thinkingDefault, else medium (agent-command, model-thinking-default). default: '' to know that nobody set one."""
    settings = _openclaw_json(config)
    agents = settings.get('agents') if isinstance(settings.get('agents'), dict) else {}
    defaults = agents.get('defaults') if isinstance(agents.get('defaults'), dict) else {}
    listed = [a for a in agents.get('list') or [] if isinstance(a, dict)]
    agent = next((a for a in listed if a.get('default')), None) or next((a for a in listed if a.get('id') == 'main'), {})
    params = ((defaults.get('models') or {}).get(model_ref) or {}).get('params') or {}
    model_thinking = params.get('thinking') if isinstance(params, dict) else None
    if model_thinking is False or model_thinking == 'disabled':
        model_thinking = 'off'
    for found in (thinking, agent.get('thinkingDefault'), model_thinking, defaults.get('thinkingDefault')):
        if isinstance(found, str) and found.strip():
            word = found.strip().lower()
            return ALIASES.get(word, word)
    return default


def api_key_route(config, ref):
    """Whether OpenClaw runs this model on an OpenAI API key (api.openai.com), not the ChatGPT sign-in: an api-key
    route asked for, or a provider set to the platform API (model-auth-policy, base-url)."""
    settings = _openclaw_json(config)
    defaults = (settings.get('agents') or {}).get('defaults') or {}
    entry = (defaults.get('models') or {}).get(f'{ref[0]}/{ref[1]}') or {}
    if entry.get('authRequirement') == 'api-key' or (entry.get('params') or {}).get('authRequirement') == 'api-key':
        return True
    provider = ((settings.get('models') or {}).get('providers') or {}).get(ref[0]) or {}
    return provider.get('api') == 'openai-responses' or 'api.openai.com' in str(provider.get('baseUrl') or '')


def _token(config):
    try:
        return (folder(config) / APP_TOKEN).read_text().strip()
    except OSError:
        raise Down('no_caller') from None


def _client(config):
    token = _token(config)
    with _lock:
        client = _clients.get(token)
        if client is None:
            for old in _clients.values():  # a new token: the old connection's caller is gone
                old.close()
            _clients.clear()
            client = _clients[token] = Client(token, timeout=5)
        return client


def credential(config, now=time.time):
    """The ChatGPT access token record from the service, or Down. Never one ending within MARGIN."""
    client = _client(config)
    try:
        with _lock:
            found = client.get(CHATGPT)
    except Refused as refused:
        raise Down(str(refused)) from None
    if found.get('kind') != 'oauth' or not found.get('access_token'):
        raise Down('not_oauth')
    ends = found.get('expires_at')
    if not isinstance(ends, (int, float)) or ends - now() < MARGIN:
        raise Down('ending')
    return found


def _user_agent():
    arch = {'x86_64': 'x64', 'amd64': 'x64', 'aarch64': 'arm64'}.get(platform.machine().lower(), platform.machine().lower())
    return f'openclaw ({sys.platform} {platform.release()}; {arch})'  # Node's os.platform(), os.release(), os.arch()


def cache_key(seed, purpose, model_ref):
    """A turn's prompt_cache_key: the same for every turn of one purpose on one model on this Machine, so a review's
    chunks and follow-ups, and each pass's next call, reach the cache their shared prefix is in. OpenClaw sends a key
    apart from the session the same way for its isolated cron jobs (resolveIsolatedCronPromptCacheKey). `seed` is this
    Machine's own (its app caller token, never sent itself): one-way hashed with the purpose and model, so no two
    Machines share a key and the key carries nothing about the owner. Under OpenAI's 64 characters."""
    made = json.dumps({'v': 1, 'kind': 'the-machine-one-shot', 'machine': seed, 'purpose': purpose or ONE_SHOT,
                       'model': model_ref}, sort_keys=True)
    return 'the-machine-' + hashlib.sha256(made.encode()).hexdigest()[:32]


def request(config, text, model=None, thinking=None):
    """(body, headers without Authorization and account) of the call OpenClaw would make for this turn, or Down when
    this can't be sure it is that call. Its prompt_cache_key is the new session's own, as OpenClaw's; run() puts this
    Machine's key for the turn's purpose in its place (cache_key)."""
    ref = chatgpt_ref(config, model)
    if not ref:
        raise Down('not_chatgpt')
    if ref[0] != PROVIDER:
        raise Down('legacy_provider')  # OpenClaw 2026.11 itself no longer runs openai-codex/... as given
    if api_key_route(config, ref):
        raise Down('api_key_route')
    model_ref = f'{ref[0]}/{ref[1]}'
    chosen = level(config, model_ref, thinking)
    body = {'model': ref[1], 'store': False, 'stream': True, 'instructions': INSTRUCTIONS.format(ref=model_ref),
            'input': [{'type': 'message', 'role': 'user', 'content': [{'type': 'input_text', 'text': text}]}],
            'text': {'verbosity': 'low'}, 'include': ['reasoning.encrypted_content']}
    if chosen == 'off':
        if '-codex' not in ref[1]:  # a -codex model offers no "none": no reasoning field at all
            body['reasoning'] = {'effort': 'none'}
    elif chosen in EFFORT:
        body['reasoning'] = {'effort': EFFORT[chosen], 'summary': 'auto'}
    else:
        raise Down('level')  # max, ultra: their effort depends on the model; OpenClaw knows it
    session = str(uuid.uuid4())
    body['prompt_cache_key'] = session
    headers = {'content-type': 'application/json', 'accept': 'text/event-stream', 'originator': 'openclaw',
               'User-Agent': _user_agent(), 'OpenAI-Beta': 'responses=experimental', 'session_id': session,
               'x-client-request-id': session}
    return body, headers


class _Refused(Exception):
    """OpenAI ended the turn (response.failed, response.incomplete, error) before any of the answer came: nothing was answered.
    code: OpenAI's own word for why, when it gave one."""

    def __init__(self, kind, code=None):
        super().__init__(kind)
        self.code = code


def _code(event):
    """The error code in a failed event: under its response, or on the event itself."""
    response = event.get('response') if isinstance(event.get('response'), dict) else {}
    error = response.get('error') if isinstance(response.get('error'), dict) else event.get('error')
    code = error.get('code') if isinstance(error, dict) else event.get('code')
    return code if isinstance(code, str) else None


def spent(event):
    """What a completed response says it used, as OpenClaw normalizes it: input without the cached part, output, cached.
    {} when it says nothing countable."""
    usage = (event.get('response') or {}).get('usage') if isinstance(event.get('response'), dict) else None
    if not isinstance(usage, dict):
        return {}
    found = {}
    details = usage.get('input_tokens_details') if isinstance(usage.get('input_tokens_details'), dict) else {}
    given, cached = usage.get('input_tokens'), details.get('cached_tokens')
    if type(given) is int and given >= 0:
        found['input'] = max(0, given - (cached if type(cached) is int and cached > 0 else 0))
        if type(cached) is int and 0 <= cached <= given:
            found['cached'] = cached
    if type(usage.get('output_tokens')) is int and usage['output_tokens'] >= 0:
        found['output'] = usage['output_tokens']
    return found


def _said_whole(event):
    """The answer's text in an event that ends a response, as far as it holds any."""
    output = (event.get('response') or {}).get('output') or []
    return ''.join(c.get('text', '') for item in output if isinstance(item, dict)
                   for c in item.get('content') or [] if isinstance(c, dict) and c.get('type') == 'output_text')


def _answer(response, deadline, said=None, on_text=None):
    """The text of a streamed Codex answer (server-sent events): the deltas, else the completed response's text. Only
    a stream that reached response.completed is an answer: one that ends or breaks before it raises (never part of
    an answer). A failure before any text raises _Refused (OpenClaw's path may take it), after some text ValueError.
    What the completed response says it used goes into `said` (a dict), when given. on_text gets the text so far with
    every piece, to show while it is written: never an answer itself."""
    parts, read = [], 0
    for raw in response:
        read += len(raw)
        if read > MAX_ANSWER or time.monotonic() > deadline:
            raise TimeoutError('answer')
        line = raw.decode('utf-8', 'replace').strip()
        if not line.startswith('data:'):
            continue
        data = line[5:].strip()
        if not data or data == '[DONE]':
            continue
        event = json.loads(data)
        kind = event.get('type') if isinstance(event, dict) else None
        if kind == 'response.output_text.delta' and isinstance(event.get('delta'), str):
            parts.append(event['delta'])
            if on_text:
                on_text(''.join(parts))
        elif kind in ('response.failed', 'error'):
            if not parts:
                raise _Refused(kind, _code(event))
            raise ValueError(kind)
        elif kind == 'response.incomplete':  # cut short (a length limit): part of an answer is no answer
            if not parts and not _said_whole(event):
                raise _Refused(kind)
            raise ValueError(kind)
        elif kind in ('response.completed', 'response.done'):
            final = _said_whole(event)
            if said is not None:
                said.update(spent(event))
            return (''.join(parts) or final).strip()
    raise ValueError('ended before response.completed')


def finish(response, deadline, ref, usage=None, on_text=None):
    """The answer of a call that was taken, read whole (_answer), here and in model_key.run. Down when it failed before any of
    it came; else, once it has begun, Unavailable: never sent again. ref: (provider, model), for what it says it used."""
    said = {}
    try:
        with response:
            answer = _answer(response, deadline, said, on_text)
    except _Refused as refused:
        down = Down(f'refused_{refused}')  # failed before any of the answer: OpenClaw's path takes it
        down.code = refused.code
        raise down from None
    except (socket.timeout, TimeoutError):
        raise too_long() from None
    except (OSError, ValueError, AttributeError, http.client.HTTPException):  # IncompleteRead, a broken stream
        raise gone() from None
    if not answer:
        raise gone()
    if usage is not None and said:
        usage.append({**dict(zip(('provider', 'model'), ref)), **said})
    return answer


def gone():
    return Unavailable(t('Help can’t reach your model right now.'))


def run(config, text, model=None, thinking=None, timeout=120, opener=urllib.request.urlopen, url=None, now=time.time, usage=None,
        purpose=None, on_text=None):
    """One turn's reply text. Raises Down (not sent, or not answered: OpenClaw's path) or help_chat's Unavailable
    (sent, no whole answer). What an answered turn used goes into the `usage` list (model_service.counted). `purpose`
    (batch_review, first_pass, ...) picks the turn's prompt_cache_key (cache_key); its session is a new one each turn. `on_text`: see _answer."""
    body, headers = request(config, text, model, thinking)
    body['prompt_cache_key'] = cache_key(_token(config), purpose, f"{PROVIDER}/{body['model']}")
    found = credential(config, now)
    headers['Authorization'] = f'Bearer {found["access_token"]}'
    if not found.get('account_id'):
        raise Down('no_account')  # OpenClaw refuses such a token too ("Failed to extract accountId")
    headers['chatgpt-account-id'] = found['account_id']
    call = urllib.request.Request(url or (config or {}).get('credential_broker_model_url') or PROBE_URL,
                                  data=json.dumps(body).encode(), method='POST', headers=headers)
    deadline = time.monotonic() + float(timeout)
    try:
        response = opener(call, timeout=float(timeout))
    except urllib.error.HTTPError as error:
        error.close()
        raise Down(f'http_{error.code}') from None  # answered with an error, nothing else: OpenClaw's path takes it
    except (socket.timeout, TimeoutError):
        raise too_long() from None  # it may be answering: never again
    except urllib.error.URLError as error:  # urllib wraps the connect and send: OpenAI never had the whole turn
        raise Down(type(error.reason).__name__) from None
    except (OSError, http.client.HTTPException):  # sent, then the connection dropped before a status: never again
        raise gone() from None
    return finish(response, deadline, chatgpt_ref(config, model) or (), usage, on_text)
