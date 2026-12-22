"""One streamed call of the Responses API: its items, what it used, or why there is no answer."""
from __future__ import annotations

import http.client
import json
import re
import socket
import time
import urllib.parse

MAX_ANSWER = 20_000_000  # bytes of one streamed answer
IDLE = 120               # seconds without a byte before a call counts as broken
CONTEXT = re.compile(r'context_length_exceeded|context (?:window|length)|maximum context|too many tokens|prompt is too long', re.I)
USAGE = re.compile(r'insufficient_quota|usage.?limit|quota exceeded|credit balance|billing', re.I)


class Failed(Exception):
    """No answer. code: context_overflow, rate_limited, usage_limited, auth_failed, provider_error, connection_error,
    refused. Its text is only the code: never the provider's words."""

    def __init__(self, code, wait=None):
        super().__init__(code)
        self.code, self.wait = code, wait

    @property
    def again(self):
        return self.code in ('rate_limited', 'provider_error', 'connection_error')


class Stopped(Exception):
    """The run was stopped."""


class Stop:
    """A run's stop switch: it also ends the model call it is in."""

    def __init__(self):
        self.on, self.connection = False, None

    def press(self):
        self.on = True
        sock = getattr(self.connection, 'sock', None)
        if sock is not None:
            try:
                sock.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass  # it had just ended by itself

    def check(self):
        if self.on:
            raise Stopped()


def failure(status, text):
    if CONTEXT.search(text):
        return 'context_overflow'
    if status == 429 or 'rate_limit' in text:
        return 'usage_limited' if USAGE.search(text) else 'rate_limited'
    if status == 402:
        return 'usage_limited'
    if status in (401, 403):
        return 'auth_failed'
    return 'provider_error' if status is None or status >= 500 else 'refused'


def wait_of(headers):
    value = headers.get('Retry-After') or ''
    return min(300, int(value)) if value.isdigit() else None


def ask(route, body, stop, deadline):
    """One answer: {'items', 'usage', 'cut'}. Raises Failed or Stopped. Nothing it says has been acted on yet, so a
    broken answer may be asked for again."""
    url = urllib.parse.urlsplit(route.base_url)
    kind = http.client.HTTPSConnection if url.scheme == 'https' else http.client.HTTPConnection
    seconds = max(1, min(IDLE, deadline - time.monotonic()))
    connection = stop.connection = kind(url.netloc, timeout=seconds)
    try:
        stop.check()
        connection.request('POST', url.path.rstrip('/') + '/responses', json.dumps({**body, 'model': route.model, 'store': False, 'stream': True}),
                           {'Authorization': 'Bearer ' + route.key, 'Content-Type': 'application/json', 'Accept': 'text/event-stream'})
        response = connection.getresponse()
        if response.status != 200:
            raise Failed(failure(response.status, response.read(20_000).decode('utf-8', 'replace')), wait_of(response.headers))
        return read(response, stop, deadline)
    except (OSError, http.client.HTTPException, ValueError):
        stop.check()  # Stop closes the connection under the read
        raise Failed('connection_error') from None
    finally:
        stop.connection = None
        connection.close()


def read(response, stop, deadline):
    items, size = [], 0
    for raw in response:
        stop.check()
        size += len(raw)
        if size > MAX_ANSWER or time.monotonic() > deadline:
            raise Failed('connection_error')
        if not raw.startswith(b'data:') or raw[5:].strip() == b'[DONE]':
            continue
        event = json.loads(raw[5:])
        kind = event.get('type')
        if kind == 'response.output_item.done':
            items.append(event['item'])
        elif kind in ('response.failed', 'error'):
            raise Failed(failure(None, json.dumps(event)))
        elif kind in ('response.completed', 'response.incomplete'):
            answer = event.get('response') or {}
            return {'items': items or answer.get('output') or [], 'usage': answer.get('usage') or {}, 'cut': kind == 'response.incomplete'}
    raise Failed('connection_error')  # it ended before it was complete


def said(items):
    """The text the model wrote in these items."""
    return '\n'.join(part['text'] for item in items if item.get('type') == 'message'
                     for part in item.get('content') or [] if part.get('type') == 'output_text' and part.get('text')).strip()
