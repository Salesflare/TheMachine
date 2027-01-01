"""What the one-shot turns that go straight to a provider share: the owner's ChatGPT plan over The Machine's own sign-in
(machine/chatgpt_plan.py), Included AI and API keys (machine/models/key.py) and our own engine (machine/engine/kinds/once.py).

It says whose model a turn is on and how much it thinks, as OpenClaw would with the same settings; the prompt cache key of a
purpose; and how a streamed answer is read. Down: nothing was answered, so the turn may still go OpenClaw's way. Once an
answer has started, a turn is never sent again (it would be paid twice): a stream that breaks, ends before
response.completed or runs out of time is help_chat.Unavailable. Part of an answer is never an answer.

It makes no call itself. OpenClaw's ChatGPT sign-in belongs to OpenClaw: a call on it is OpenClaw's to make."""
from __future__ import annotations

import hashlib
import http.client
import json
import socket
import time
from pathlib import Path

import models
from machine import openclaw_off
from machine.help.chat import Unavailable, too_long
from i18n import t

MAX_ANSWER = 4_000_000  # bytes of streamed answer read at most
PROVIDER = 'openai'   # OpenClaw 2026.11's ChatGPT route (openai-chatgpt-responses); openai-codex is its legacy id
ALIASES = {'none': 'off', 'on': 'low', 'think hard': 'low', 'think': 'minimal', 'min': 'minimal', 'med': 'medium',
           'harder': 'medium', 'ultrathink': 'high', 'highest': 'high', 'auto': 'adaptive', 'extrahigh': 'xhigh',
           'maximum': 'max'}  # OpenClaw's thinking.shared aliases
EFFORT = {'minimal': 'low', 'low': 'low', 'medium': 'medium', 'high': 'high', 'xhigh': 'xhigh',
          'adaptive': 'medium'}  # level -> reasoning effort on GPT-5.2 and later (minimal is not offered: low)
DEFAULT_LEVEL = 'medium'  # OpenClaw's default for a reasoning model on the ChatGPT route
ONE_SHOT = 'one-shot'  # the purpose of a turn whose caller names none (cache_key)

class Down(Exception):
    """Not taken, never sent: the turn goes OpenClaw's way. Its text is a code, never a value."""


def _openclaw_json(config):
    path = Path((openclaw_off.ai(config) or {}).get('openclaw_config') or Path.home() / '.openclaw' / 'openclaw.json').expanduser()
    try:
        found = json.loads(path.read_text())
    except (OSError, ValueError):
        return {}
    return found if isinstance(found, dict) else {}


def chatgpt_ref(config, model=None):
    """(provider, name) when this turn's model (or OpenClaw's main model) is on the ChatGPT sign-in, else None."""
    provider, _, name = (model or models.openclaw_model(config) or '').partition('/')
    return (provider, name) if provider in models.CHATGPT_PROVIDERS and name else None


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
    if ref[0] == PROVIDER and (by := models.openai_by(config)):
        return by == 'key'  # the owner's own choice
    settings = _openclaw_json(config)
    defaults = (settings.get('agents') or {}).get('defaults') or {}
    entry = (defaults.get('models') or {}).get(f'{ref[0]}/{ref[1]}') or {}
    if entry.get('authRequirement') == 'api-key' or (entry.get('params') or {}).get('authRequirement') == 'api-key':
        return True
    provider = ((settings.get('models') or {}).get('providers') or {}).get(ref[0]) or {}
    return provider.get('api') == 'openai-responses' or 'api.openai.com' in str(provider.get('baseUrl') or '')


def cache_key(seed, purpose, model_ref):
    """A turn's prompt_cache_key: the same for every turn of one purpose on one model on this Machine, so a review's
    chunks and follow-ups, and each pass's next call, reach the cache their shared prefix is in. OpenClaw sends a key
    apart from the session the same way for its isolated cron jobs (resolveIsolatedCronPromptCacheKey). `seed` is this
    Machine's own, never sent itself: one-way hashed with the purpose and model, so no two
    Machines share a key and the key carries nothing about the owner. Under OpenAI's 64 characters."""
    made = json.dumps({'v': 1, 'kind': 'the-machine-one-shot', 'machine': seed, 'purpose': purpose or ONE_SHOT,
                       'model': model_ref}, sort_keys=True)
    return 'the-machine-' + hashlib.sha256(made.encode()).hexdigest()[:32]


class Opening(str):
    """A prompt that starts with The Machine's own words, the same in every turn of its kind (`fixed`: how many characters of them, never
    with anything somebody else wrote). Where the model is asked over the owner's ChatGPT plan those go as a message of their own, as the host's:
    OpenAI reuses a prompt only up to the end of one (measured 2027-01-01: 96% of it so, nothing as one message). Anywhere else it is the one text it always was."""
    fixed = 0

    @classmethod
    def of(cls, fixed, rest):
        made = cls(fixed + rest)
        made.fixed = len(fixed)
        return made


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
