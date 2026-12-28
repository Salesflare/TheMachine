"""One connection to one tool server (Model Context Protocol, https://modelcontextprotocol.io): a program on this computer, or an
address, over streamable HTTP or the older event stream. Only what a run needs of it: hello, the list of tools, a call.

Nothing a server says is trusted: its list is bounded, its answers are bounded, what it asks of us is declined, and every wait
has an end. A call is never sent twice: when no answer came, it may have been done."""
from __future__ import annotations

import contextlib
import http.client
import itertools
import json
import os
import queue
import ssl
import subprocess
import threading
import time
import urllib.parse

import portable

LAYER = 3
PROTOCOL, VERSION = '2025-06-18', '1'
CONNECT, REQUEST = 30, 60   # seconds, unless the server's settings say otherwise; as in OpenClaw
LONGEST = 100               # of one tool call, whatever they say: the engine ends a run it hears nothing of for 120 s
TOOLS, PAGES = 500, 20      # of one server's list
LINE = 8_000_000            # characters of one message; a longer one ends the connection
PLAIN = ('HOME', 'LOGNAME', 'PATH', 'SHELL', 'TERM', 'USER', 'LANG', 'LC_ALL', 'TMPDIR', 'APPDATA', 'LOCALAPPDATA', 'HOMEDRIVE', 'HOMEPATH', 'PATHEXT', 'SYSTEMDRIVE', 'SYSTEMROOT',
         'TEMP', 'USERNAME', 'USERPROFILE', 'WINDIR', 'PROGRAMFILES')  # what a server's program gets of our environment: none of our keys
# Names that make another program run before it, never from its settings: as OpenClaw refuses them
LOADERS = ('NODE_OPTIONS', 'PYTHONSTARTUP', 'PYTHONHOME', 'PYTHONPATH', 'PERL5OPT', 'PERL5LIB', 'RUBYOPT', 'RUBYLIB', 'BASH_ENV', 'BASHOPTS', 'SHELLOPTS', 'ENV', 'KSH_ENV', 'JAVA_TOOL_OPTIONS')


class Trouble(ValueError):
    """In words the model may read. For a caller that is no model: `status` of the HTTP answer behind it, and the seconds it said to wait."""
    status = retry_after = None

    def of(self, response):
        wait = response.getheader('Retry-After') or ''
        self.status, self.retry_after = response.status, int(wait) if wait.isdecimal() and len(wait) < 7 else None
        return self


class SignIn(Trouble):
    """The server wants a sign-in, or another one."""


class Away(Trouble):
    """The connection is gone. A next call makes a new one."""


class Connection:
    """The part both kinds share: numbered requests, and answers that come on another thread."""

    def __init__(self, name, settings):
        self.name, self.settings, self.numbers, self.waiting, self.lock = name, settings, itertools.count(1), {}, threading.Lock()
        self.over = False

    def seconds(self, key, usual):
        given = self.settings.get(key)
        return given / 1000 if isinstance(given, (int, float)) and not isinstance(given, bool) and given > 0 else usual

    def hello(self):
        """The greeting. Whole within the connection's time, or Trouble."""
        until = time.monotonic() + self.seconds('connectionTimeoutMs', CONNECT)
        self.start(until)
        said = self.ask('initialize', {'protocolVersion': PROTOCOL, 'capabilities': {}, 'clientInfo': {'name': 'the-machine', 'version': VERSION}}, until)
        self.version = said.get('protocolVersion') if isinstance(said.get('protocolVersion'), str) else PROTOCOL
        self.tell('notifications/initialized')
        return self.listed(until)

    def listed(self, until):
        found, after = [], None
        for _ in range(PAGES):
            said = self.ask('tools/list', {'cursor': after} if after else {}, until)
            found += [t for t in said.get('tools') or [] if isinstance(t, dict) and isinstance(t.get('name'), str) and t['name'].strip()] if isinstance(said.get('tools'), list) else []
            after = said.get('nextCursor')
            if not isinstance(after, str) or not after or len(found) >= TOOLS:
                break
        return found[:TOOLS]

    def call(self, tool, arguments, stopped=lambda: False):
        return self.ask('tools/call', {'name': tool, 'arguments': arguments}, time.monotonic() + min(self.seconds('requestTimeoutMs', REQUEST), LONGEST), stopped)

    def ask(self, method, params, until, stopped=lambda: False):
        """The result of one request."""
        number, answer = next(self.numbers), queue.SimpleQueue()
        with self.lock:
            self.waiting[number] = answer
        try:
            self.send({'jsonrpc': '2.0', 'id': number, 'method': method, 'params': params}, until)
            while True:
                try:
                    said = answer.get(timeout=max(0.01, min(0.2, until - time.monotonic())))
                    break
                except queue.Empty:
                    if self.over:
                        raise Away(f'The connection to {self.name} was lost.') from None
                    if stopped() or time.monotonic() >= until:
                        self.tell('notifications/cancelled', {'requestId': number})
                        raise Trouble('This run is over.' if stopped() else f'{self.name} gave no answer in time.') from None
        finally:
            with self.lock:
                self.waiting.pop(number, None)
        if isinstance(said, Exception):
            raise said
        if isinstance(said.get('error'), dict):
            raise Trouble(f"{self.name} refused: {str(said['error'].get('message') or 'no reason given')[:1000]}")
        return said['result'] if isinstance(said.get('result'), dict) else {}

    def tell(self, method, params=None):
        with contextlib.suppress(Trouble, OSError):
            self.send({'jsonrpc': '2.0', 'method': method, **({'params': params} if params else {})}, time.monotonic() + 5)

    def heard(self, said):
        """A message of the server's: an answer to one of ours (then True), or something it asks, which is declined."""
        answered = False
        for one in said if isinstance(said, list) else [said]:
            if not isinstance(one, dict):
                continue
            if 'method' in one:
                if one.get('id') is not None:
                    answer = {'result': {}} if one['method'] == 'ping' else {'error': {'code': -32601, 'message': 'Not offered here'}}
                    with contextlib.suppress(Trouble, OSError):
                        self.send({'jsonrpc': '2.0', 'id': one['id'], **answer}, time.monotonic() + 5)
                continue
            with self.lock:
                waits = self.waiting.get(one.get('id')) if isinstance(one.get('id'), int) else None
            if waits:
                waits.put(one)
                answered = True
        return answered

    def heard_text(self, text):
        with contextlib.suppress(ValueError):  # a line that isn't JSON is its own business
            return self.heard(json.loads(text))
        return False


class Program(Connection):
    """A server that is a program here: a message a line, over its input and output."""

    def start(self, until):
        given = self.settings
        env = {k: v for k, v in os.environ.items() if k.upper() in PLAIN}
        env.update({str(k): str(v) for k, v in (given.get('env') or {}).items() if str(k).upper() not in LOADERS and not str(k).upper().startswith(('LD_', 'DYLD_', 'BASH_FUNC_'))})
        try:
            self.proc = subprocess.Popen([str(given['command']), *map(str, given.get('args') or [])], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                         cwd=given.get('cwd') or given.get('workingDirectory') or None, env=env, text=True, encoding='utf-8', errors='replace', **portable.new_group())
        except (OSError, ValueError) as problem:
            raise Trouble(f'{self.name} did not start ({type(problem).__name__}).') from None
        with contextlib.suppress(OSError), open(f'/proc/{self.proc.pid}/oom_score_adj', 'w', encoding='ascii') as score:
            score.write('800')  # when memory runs out this one ends, not the app (machine/child_oom.py)
        self.writing = threading.Lock()
        threading.Thread(target=self.read, name='tool-server', daemon=True).start()

    def read(self):
        with contextlib.suppress(OSError, ValueError):
            while line := self.proc.stdout.readline(LINE):
                if len(line) >= LINE:
                    break
                self.heard_text(line)
        self.over = True

    def send(self, said, until):
        """Written on a thread of its own: a program that doesn't read would hold the writer for good."""
        def write():
            with self.writing, contextlib.suppress(OSError, ValueError):
                self.proc.stdin.write(json.dumps(said, ensure_ascii=False) + '\n')
                self.proc.stdin.flush()
        if self.over:
            raise Away(f'{self.name} has ended.')
        writer = threading.Thread(target=write, name='tool-server-write', daemon=True)
        writer.start()
        writer.join(max(0.01, min(2, until - time.monotonic())))

    def close(self):
        self.over = True
        if getattr(self, 'proc', None) is None:
            return
        threading.Thread(target=self.proc.stdin.close, daemon=True).start()  # a server ends when its input does
        with contextlib.suppress(subprocess.TimeoutExpired):
            self.proc.wait(1)
        portable.end_group(self.proc)
        with contextlib.suppress(OSError, ValueError):
            self.proc.stdout.close()


class Address(Connection):
    """A server at an address. sign(rejected=None): its Authorization, or None."""

    def __init__(self, name, settings, sign=lambda rejected=None: None):
        super().__init__(name, settings)
        self.sign, self.session, self.version, self.streams, self.older = sign, None, None, set(), settings.get('transport') != 'streamable-http'
        self.url = str(settings['url'])

    def start(self, until):
        if not self.older:
            return
        self.post, ready = None, threading.Event()
        response = self.open('GET', self.url, None, until, {'Accept': 'text/event-stream'})

        def event(kind, data):
            if kind == 'endpoint' and self.post is None:
                to = urllib.parse.urljoin(self.url, data.strip())
                if urllib.parse.urlsplit(to)[:2] == urllib.parse.urlsplit(self.url)[:2]:  # never our key to another address
                    self.post = to
                ready.set()
            elif kind in ('message', None):
                self.heard_text(data)

        def read():
            self.events(response, event)
            self.over = True
            ready.set()
        threading.Thread(target=read, name='tool-server', daemon=True).start()
        ready.wait(max(0.01, until - time.monotonic()))
        if not self.post:
            raise Trouble(f'{self.name} did not say where to write to.')

    def send(self, said, until):
        """Sent on a thread of its own, since the answer to a request may be a stream; what goes wrong is the answer then."""
        waits = self.waiting.get(said.get('id')) if 'method' in said else None

        def work():
            try:
                self.exchange(said, until)
                if waits and not self.older:
                    waits.put(Away(f'{self.name} ended its answer early.'))  # after a real answer nobody reads this
            except Trouble as problem:
                if waits:
                    waits.put(problem)
            except (OSError, http.client.HTTPException, ValueError):
                if waits:
                    waits.put(Away(f'The connection to {self.name} was lost.'))
        sender = threading.Thread(target=work, name='tool-server-send', daemon=True)
        sender.start()
        if not waits:
            sender.join(max(0.01, min(3, until - time.monotonic())))  # told before what comes after it

    def exchange(self, said, until):
        body = json.dumps(said, ensure_ascii=False).encode()
        headers = {'Content-Type': 'application/json', 'Accept': 'application/json, text/event-stream'}
        response = self.open('POST', self.post if self.older else self.url, body, until, headers)
        try:
            if self.older:
                return
            self.session = response.getheader('Mcp-Session-Id') or self.session
            if 'text/event-stream' in (response.getheader('Content-Type') or ''):
                self.events(response, lambda kind, data: kind in ('message', None) and self.heard_text(data))
            else:
                text = response.read(LINE + 1)
                if len(text) > LINE:
                    raise Trouble(f'The answer of {self.name} was too long.')
                if text.strip():
                    self.heard_text(text.decode('utf-8', 'replace'))
        finally:
            self.shut(response)

    def open(self, method, url, body, until, headers, moved=0, rejected=None):
        """One HTTP request, as far as its answer's head."""
        parts, given = urllib.parse.urlsplit(url), {str(k): str(v) for k, v in (self.settings.get('headers') or {}).items()}
        if parts.scheme not in ('http', 'https') or not parts.hostname:
            raise Trouble(f'{self.name} has no web address.')
        token = self.sign(rejected)
        if token:
            given = {k: v for k, v in given.items() if k.lower() != 'authorization'} | {'Authorization': f'Bearer {token}'}
        if self.session:
            given['Mcp-Session-Id'] = self.session
        if self.version:
            given['MCP-Protocol-Version'] = self.version
        left = max(0.05, until - time.monotonic())
        link = (http.client.HTTPSConnection(parts.hostname, parts.port, timeout=left, context=self.trust()) if parts.scheme == 'https'
                else http.client.HTTPConnection(parts.hostname, parts.port, timeout=left))
        try:
            link.request(method, (parts.path or '/') + ('?' + parts.query if parts.query else ''), body, {'User-Agent': f'the-machine/{VERSION}', **headers, **given})
            response = link.getresponse()
        except (OSError, http.client.HTTPException):
            link.close()
            raise Away(f'{self.name} can’t be reached.') from None
        response.link = link
        if response.status < 300:
            self.streams.add(response)
            return response
        self.shut(response)
        to = urllib.parse.urljoin(url, response.getheader('Location') or '')
        if response.status in (307, 308) and moved < 3 and urllib.parse.urlsplit(to)[:2] == parts[:2]:
            return self.open(method, to, body, until, headers, moved + 1, rejected)
        if response.status == 401 and token and token != rejected:
            return self.open(method, url, body, until, headers, moved, token)  # refused before anything was done: once more with a fresh one
        if response.status in (401, 403):
            raise SignIn(f'{self.name} did not accept the sign-in.').of(response)
        if response.status == 404 and self.session:
            self.over = True
            raise Away(f'{self.name} ended the session, so this was not done. Call it again.')
        raise Trouble(f'{self.name} answered with error {response.status}.').of(response)

    def trust(self):
        given = self.settings
        context = ssl.create_default_context()
        if given.get('sslVerify') is False:  # the owner's own choice in the server's settings, for an address on their network
            context.check_hostname, context.verify_mode = False, ssl.CERT_NONE
        if given.get('clientCert'):
            context.load_cert_chain(given['clientCert'], given.get('clientKey') or None)
        return context

    def events(self, response, each):
        """Reads an event stream: each(kind, data), until one returns True or the stream ends."""
        kind, data, size = None, [], 0
        with contextlib.suppress(OSError, ValueError, http.client.HTTPException, AttributeError):
            while line := response.readline(LINE):
                size += len(line)
                if size > LINE:
                    break
                line = line.decode('utf-8', 'replace').rstrip('\r\n')
                if line:
                    field, _, value = line.partition(':')
                    value = value.removeprefix(' ')
                    if field == 'event':
                        kind = value
                    elif field == 'data':
                        data.append(value)
                    continue
                if data and each(kind, '\n'.join(data)):
                    break
                kind, data, size = None, [], 0
        self.shut(response)

    def shut(self, response):
        self.streams.discard(response)
        with contextlib.suppress(OSError):
            response.link.close()

    def close(self):
        self.over = True
        if self.session:
            with contextlib.suppress(Trouble, OSError):
                self.shut(self.open('DELETE', self.url, None, time.monotonic() + 2, {}))
        for response in list(self.streams):
            with contextlib.suppress(OSError, AttributeError):
                response.link.sock and response.link.sock.close()
            self.shut(response)
