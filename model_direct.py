"""One-shot model turns on the ChatGPT sign-in straight from the sign-in service (docs/credential-broker.md, Callers).

With `"credential_broker": true`, a one-shot turn (reviews in batches, briefs and summaries, search answers, Help, the
background passes: everything that goes through model_service) whose model is on the ChatGPT sign-in asks the sign-in
service for the access token over its local socket (one connection kept open, from memory) and calls the ChatGPT route
itself: the Codex responses endpoint OpenClaw also calls, with the account header, a streamed answer. No Gateway hop,
no Node process.

It falls back to OpenClaw's path (raises Down, nothing sent) whenever it can't be sure:
- the flag is off, or the model is not on the ChatGPT sign-in (a Claude sign-in, an API key, another provider);
- the service is down, has no app caller token yet, refuses, or has no ChatGPT sign-in (OpenClaw still owns it);
- the access token ends within MARGIN seconds: an access token is never sent after (or close to) its end; the service
  renews it ahead of time, so this means it is late, and OpenClaw's own copy is used meanwhile;
- OpenAI answers with an error status before any answer (a usage limit, a 401, a 5xx): nothing was answered, so
  OpenClaw's path takes the turn with its own limits, fallbacks and words for them.
Once an answer has started streaming, the turn is never sent again (it would be paid twice): a stream that breaks or
runs out of time ends as OpenClaw's path would, help_chat.Unavailable with the same words.

The token is never logged, put in an error, or kept beyond the call: errors are codes."""
from __future__ import annotations

import json
import socket
import threading
import time
import urllib.error
import urllib.request

import models
from help_chat import Unavailable
from i18n import t
from machine.credentials import APP_TOKEN, CHATGPT, enabled
from machine.credentials.broker import Client, Refused
from machine.credentials.refresh import PROBE_URL
from machine.credentials.vault import folder

MARGIN = 120          # seconds: an access token ending sooner is never sent (OpenClaw's path instead)
LEVELS = ('minimal', 'low', 'medium', 'high', 'xhigh')  # thinking levels the ChatGPT route takes as reasoning effort
INSTRUCTIONS = 'Answer the user message as asked.'
MAX_ANSWER = 4_000_000  # bytes of streamed answer read at most

_lock = threading.Lock()
_clients = {}


class Down(Exception):
    """Not taken, never sent: the turn goes OpenClaw's way. Its text is a code, never a value."""


def chatgpt_ref(config, model=None):
    """(provider, name) when this turn's model (or OpenClaw's main model) is on the ChatGPT sign-in, else None."""
    provider, _, name = (model or models.openclaw_model(config) or '').partition('/')
    return (provider, name) if provider in models.CHATGPT_PROVIDERS and name else None


def takes(config, model=None):
    """Whether to try the service first for this turn (flag on and a ChatGPT model)."""
    return enabled(config) and chatgpt_ref(config, model) is not None


def _client(config):
    try:
        token = (folder(config) / APP_TOKEN).read_text().strip()
    except OSError:
        raise Down('no_caller') from None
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


def _answer(response, deadline):
    """The text of a streamed Codex answer (server-sent events): the deltas, else the completed response's text."""
    parts, final, read = [], '', 0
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
        kind = event.get('type')
        if kind == 'response.output_text.delta' and isinstance(event.get('delta'), str):
            parts.append(event['delta'])
        elif kind in ('response.failed', 'error', 'response.incomplete'):
            raise ValueError(kind)
        elif kind == 'response.completed':
            output = (event.get('response') or {}).get('output') or []
            final = ''.join(c.get('text', '') for item in output if isinstance(item, dict)
                            for c in item.get('content') or [] if isinstance(c, dict) and c.get('type') == 'output_text')
            break
    return (''.join(parts) or final).strip()


def run(config, text, model=None, thinking=None, timeout=120, opener=urllib.request.urlopen, url=None, now=time.time):
    """One turn's reply text. Raises Down (not sent: OpenClaw's path) or help_chat's Unavailable (sent, no answer)."""
    ref = chatgpt_ref(config, model)
    if not ref:
        raise Down('not_chatgpt')
    found = credential(config, now)
    body = {'model': ref[1], 'instructions': INSTRUCTIONS, 'store': False, 'stream': True,
            'input': [{'type': 'message', 'role': 'user', 'content': [{'type': 'input_text', 'text': text}]}]}
    if thinking in LEVELS:
        body['reasoning'] = {'effort': thinking}
    headers = {'Content-Type': 'application/json', 'Accept': 'text/event-stream', 'originator': 'the-machine',
               'Authorization': f'Bearer {found["access_token"]}'}
    if found.get('account_id'):
        headers['chatgpt-account-id'] = found['account_id']
    request = urllib.request.Request(url or (config or {}).get('credential_broker_model_url') or PROBE_URL,
                                     data=json.dumps(body).encode(), method='POST', headers=headers)
    deadline = time.monotonic() + float(timeout)
    try:
        response = opener(request, timeout=float(timeout))
    except urllib.error.HTTPError as error:
        error.close()
        raise Down(f'http_{error.code}') from None  # answered with an error, nothing else: OpenClaw's path takes it
    except (socket.timeout, TimeoutError):
        raise Unavailable(t('Help took too long to answer. Try again.')) from None  # it may be answering: never again
    except (urllib.error.URLError, OSError) as error:
        raise Down(type(getattr(error, 'reason', error)).__name__) from None  # never reached OpenAI
    try:
        with response:
            answer = _answer(response, deadline)
    except (socket.timeout, TimeoutError):
        raise Unavailable(t('Help took too long to answer. Try again.')) from None
    except (OSError, ValueError, AttributeError):
        raise Unavailable(t('Help can’t reach your model right now.')) from None
    if not answer:
        raise Unavailable(t('Help can’t reach your model right now.'))
    return answer
