"""web_fetch: one web page as text, with its links. A plain GET without the owner's cookies, to public addresses only, also
after a redirect; the gate decided on the address. A page is kept 15 minutes, so reading on asks the site nothing."""
from __future__ import annotations

import http.client
import ipaddress
import re
import socket
import threading
import time
import urllib.parse
import zlib
from html.parser import HTMLParser

from connectors import web_page
from machine import browser_control

LAYER = 3
SECONDS, LONGEST = 30, 100  # for all of it, redirects too; and at most, whatever the owner set (the engine waits 120 for an answer)
WAIT = 10  # for one connection or one silence
BYTES = 2_000_000  # when the owner set no maxResponseBytes
SHOWN = 20_000  # characters in one answer, as OpenClaw's
REDIRECTS, MOST = 3, 20  # followed, as OpenClaw does; and at most, whatever the owner set
KEPT, PAGES = 900, 30  # seconds, pages
UA = 'TheMachine/1 (+https://github.com/Salesflare/TheMachine)'  # honest: sites answered it as well as Chrome's name, some better
THIN = 200  # characters: less than this in the page's main part, and the whole page counts
DEEP = 500  # tags open at once that are kept track of

TOOLS = [{'name': 'web_fetch', 'description': 'Read a web page as text with its links, not signed in and without running its scripts.',
          'parameters': {'type': 'object', 'required': ['url'], 'properties': {
              'url': {'type': 'string'}, 'start': {'type': 'integer', 'description': 'character to go on from'}}}}]

_pages, _lock = {}, threading.Lock()  # address: (until, redirects followed, final address, title, text)


def has(name):
    return name == 'web_fetch'


def tools(kind, owner_choices=None):
    return TOOLS


def looks(name, params):
    return True


def do(run, name, params):
    url = params.get('url')
    if not isinstance(url, str) or not url.strip():
        raise ValueError('Which page? Give url.')
    start = params.get('start') or 0
    if isinstance(start, bool) or not isinstance(start, int) or start < 0:
        raise ValueError('start is a number of characters, from 0.')
    url = url.strip()
    limits = _limits(getattr(getattr(run, 'switched', None), 'fetch', {}))
    most, _, size = limits
    with _lock:
        until, *page = _pages.get((url, size), (0,))
    if until < time.monotonic() or page[0] > most:
        page = _read(run, url, limits)
        with _lock:
            _pages.pop((url, size), None)
            _pages[url, size] = (time.monotonic() + KEPT, *page)
            while len(_pages) > PAGES:
                del _pages[next(iter(_pages))]
    return _part(url, start, *page[1:])


def _limits(set_):
    """(redirects, seconds, bytes): what the owner set in OpenClaw, in its own bounds, else ours."""
    size = set_.get('maxResponseBytes')
    return (min(set_.get('maxRedirects', REDIRECTS), MOST), min(set_.get('timeoutSeconds', SECONDS), LONGEST),
            BYTES if size is None else max(32_000, min(size, 10_000_000)))


def _part(url, start, final, title, text):
    if start and start >= len(text):
        raise ValueError(f'This page has {len(text)} characters: start is past its end.')
    end = start + SHOWN
    if end < len(text):  # at a line's end where there is one, else a space: no address is cut in two
        end = next((at + 1 for at in (text.rfind('\n', start + SHOWN // 2, end), text.rfind(' ', start + SHOWN // 2, end)) if at > 0), end)
    head = [f'Page: {title}'] if title and not start else []
    if final != url and not start:
        head.append(f'Opened at: {final}')
    tail = [f'[characters {start} to {end} of {len(text)}; to go on: start={end}]'] if end < len(text) else []
    return '\n'.join([*head, text[start:end].rstrip('\n'), *tail])


def _read(run, url, limits=(REDIRECTS, SECONDS, BYTES)):
    """(redirects followed, final address, title, text). In a thread: a name that doesn't resolve can't be interrupted, so nobody waits for it."""
    said, over, held = {}, threading.Event(), {}
    most, seconds, size = limits

    def go():
        try:
            said['page'] = _page(url, time.monotonic() + seconds, held, most, size)
        except Exception as problem:  # noqa: BLE001 - told below, in the run's own thread
            said['problem'] = problem
        over.set()
    threading.Thread(target=go, name='engine-web', daemon=True).start()
    ends = time.monotonic() + seconds
    while not over.wait(0.1):
        if run.stopped or time.monotonic() > ends:
            held['over'] = True
            if held.get('socket') is not None:
                try:
                    held['socket'].shutdown(socket.SHUT_RDWR)  # ends a read that waits
                except OSError:
                    pass
            raise ValueError(f'The page did not answer in {seconds} seconds.')
    problem = said.get('problem')
    if isinstance(problem, TimeoutError):
        raise ValueError('The site did not answer in time.')
    if isinstance(problem, socket.gaierror):
        raise ValueError('There is no site at that address: check its name.')
    if isinstance(problem, (OSError, http.client.HTTPException)):
        raise ValueError(f'The site could not be reached ({type(problem).__name__}).')
    if problem:
        raise problem
    return said['page']


def _page(url, ends, held, most=REDIRECTS, size=BYTES):
    for followed in range(most + 1):
        url, parts = _address(url)
        connection, answer = _connection(parts, held), None
        try:
            path = urllib.parse.quote(parts.path or '/', safe="/%:@!$&'()*+,;=~-._") + (
                '?' + urllib.parse.quote(parts.query, safe="/%:@!$&'()*+,;=~-._?[]") if parts.query else '')
            connection.request('GET', path, headers={
                'User-Agent': UA, 'Accept': 'text/markdown,text/html;q=0.9,text/plain;q=0.8,*/*;q=0.5', 'Accept-Language': 'en-US,en;q=0.9', 'Accept-Encoding': 'gzip'})
            held['socket'] = connection.sock
            answer = connection.getresponse()
            if answer.status in (301, 302, 303, 307, 308) and answer.getheader('Location'):
                url = urllib.parse.urljoin(url, answer.getheader('Location'))
                continue
            return (followed, url, *_content(url, answer, ends, held, size))
        finally:
            if answer:
                answer.close()
            connection.close()
    raise ValueError(f'The site sent this address on more than {most} times.')


def _address(url):
    """The address without its #fragment, and its parts. Never one on this computer or its network."""
    try:
        parts = urllib.parse.urlsplit(url)
        host, _ = parts.hostname, parts.port
        if host:
            host = host if ':' in host else host.encode('idna').decode()
    except ValueError:
        raise ValueError('That is not a web address.') from None
    if parts.scheme not in ('http', 'https') or not host or parts.username or parts.password:
        raise ValueError('Only http:// and https:// addresses, without a name or password in them.')
    if browser_control.private_host(host):
        raise ValueError("That address is on this computer or its own network, which web_fetch doesn't open.")
    parts = parts._replace(fragment='')
    return urllib.parse.urlunsplit(parts), parts


def _connection(parts, held):
    """To a public address of that name only, looked up once: the one checked is the one connected to."""
    def create(address, *_args, **_more):
        found = sorted(socket.getaddrinfo(*address, type=socket.SOCK_STREAM), key=lambda i: i[0] != socket.AF_INET)
        if not found or not all(web_page.public(ipaddress.ip_address(i[4][0].split('%')[0])) for i in found):
            raise ValueError("That address leads to this computer or its own network, which web_fetch doesn't open.")
        for n, (family, kind, proto, _, at) in enumerate(found):
            if held.get('over'):
                raise TimeoutError
            raw = socket.socket(family, kind, proto)
            raw.settimeout(WAIT)
            held['socket'] = raw
            try:
                raw.connect(at)
                return raw
            except OSError:
                raw.close()
                if n == len(found) - 1:
                    raise
    host = parts.hostname if ':' in parts.hostname else parts.hostname.encode('idna').decode()
    connection = (http.client.HTTPSConnection if parts.scheme == 'https' else http.client.HTTPConnection)(host, parts.port, timeout=WAIT)
    connection._create_connection = create
    return connection


def _content(url, answer, ends, held, size=BYTES):
    kind = (answer.getheader('Content-Type') or 'text/html').split(';')[0].strip().lower()
    if answer.status >= 400:
        more = {401: ': it wants a sign-in', 403: ': it refuses readers like this one', 404: ': there is no such page', 410: ': the page is gone', 429: ': too many readers now'}
        raise ValueError(f'The site answered {answer.status}{more.get(answer.status, "")}.' + (' The browser may open it.' if answer.status in (401, 403, 429) else ''))
    if not (kind.startswith('text/') or re.search(r'json|xml|javascript|yaml', kind)):
        raise ValueError(f'This is a file ({kind}), not a page of text. To use it, download it with a command.')
    body, cut = b'', False
    unpack = zlib.decompressobj(16 + zlib.MAX_WBITS) if (answer.getheader('Content-Encoding') or '').lower() == 'gzip' else None
    while not cut and (part := answer.read1(65536)):
        if held.get('over') or time.monotonic() > ends:
            raise TimeoutError
        try:
            body += unpack.decompress(part, size + 1 - len(body)) if unpack else part
        except zlib.error:
            raise ValueError("The site's answer could not be unpacked.") from None
        cut = len(body) > size
    text = _decoded(body[:size], answer.getheader('Content-Type') or '')
    title = ''
    if kind in ('text/html', 'application/xhtml+xml'):
        title, text = page_text(text, url)
        if not text:
            raise ValueError('This page shows its text only when its scripts run. Open it in the browser.')
    return title, text + (f'\n[the page is over {size / 1_000_000:g} MB: the rest was not read]' if cut else '')


def _decoded(body, kind):
    for mark, name in ((b'\xef\xbb\xbf', 'utf-8-sig'), (b'\xff\xfe', 'utf-16'), (b'\xfe\xff', 'utf-16')):
        if body.startswith(mark):
            return body.decode(name, 'replace')
    named = re.search(r'charset=["\']?([\w.-]+)', kind, re.I) or re.search(r'<(?:meta|\?xml)[^>]+(?:charset|encoding)=["\']?([\w.-]+)', body[:4096].decode('latin-1'), re.I)
    try:
        return body.decode(named[1] if named else 'utf-8', 'replace')
    except (LookupError, UnicodeError):
        return body.decode('utf-8', 'replace')


# ------------------------------------------------------------------ a page as text with links

NEVER = {'script', 'style', 'noscript', 'template', 'svg', 'canvas', 'iframe', 'object', 'video', 'audio', 'head', 'select', 'button'}
AROUND = {'nav', 'footer', 'aside', 'dialog'}  # left out unless the page has little else
HIDDEN = re.compile(r'(?i)(?:display\s*:\s*none|visibility\s*:\s*hidden)')
NOTICE = re.compile(r'(?i)(?:^|[\s_-])(?:cookies?|consent|gdpr|interlanguage)(?:$|[\s_-])')  # the last: Wikipedia's list of other languages
LOOSE_ENDS = {'p', 'li', 'dt', 'dd', 'tr', 'td', 'th', 'option'}  # HTML lets these stay open


class _Markdown(HTMLParser):
    def __init__(self, url):
        super().__init__(convert_charrefs=True)
        self.url, self.open, self.title, self.in_title = url, [], '', False
        self.all, self.body, self.main = [], [], []  # everything; without what is around it; its main part
        self.links, self.pre = [], 0
        # open: (tag, never shown, around the page, its main part), each also when a tag it is in is

    def handle_starttag(self, tag, attrs):
        a = {k: v or '' for k, v in attrs}
        if tag == 'body':
            self.open = [o for o in self.open if o[0] != 'head']  # a page may leave </head> out
        if tag == 'base' and a.get('href'):
            self.url = urllib.parse.urljoin(self.url, a['href'])
        if tag in web_page.VOID:
            if tag in ('br', 'hr'):
                self.put('\n')
            return
        if tag in LOOSE_ENDS and self.open and self.open[-1][0] == tag:
            self.handle_endtag(tag)
        never = tag in NEVER or 'hidden' in a or a.get('aria-hidden') == 'true' or bool(HIDDEN.search(a.get('style', '')))
        around = tag in AROUND or a.get('role') in ('navigation', 'contentinfo', 'dialog') or bool(NOTICE.search(f'{a.get("id", "")} {a.get("class", "")}'))
        self.in_title = tag == 'title' and not self.title and all(o[0] != 'svg' for o in self.open)
        if tag in web_page.BLOCK:
            self.put('\n')
        main = tag == 'main' or a.get('role') == 'main'
        _, in_never, in_around, in_main = self.open[-1] if self.open else ('', False, False, False)
        if len(self.open) >= DEEP:
            return
        self.open.append((tag, never or in_never, around or in_around, main or in_main))
        if re.fullmatch('h[1-6]', tag):
            self.put('#' * int(tag[1]) + ' ')
        elif tag == 'li':
            self.put('- ')
        elif tag in ('td', 'th'):
            self.put(' | ')
        elif tag == 'pre':
            self.pre += 1
            self.put('```\n')
        elif tag == 'a':
            self.links.append(self.address(a.get('href', '').strip()))
            self.put('[' if self.links[-1] else '')

    def handle_endtag(self, tag):
        if all(o[0] != tag for o in self.open):
            return
        if tag == 'a' and self.links:
            to = self.links.pop()
            self.put(f']({to})' if to else '')
        if tag == 'pre' and self.pre:
            self.pre -= 1
            self.put('\n```\n')
        while self.open.pop()[0] != tag:
            pass
        self.in_title = False
        if tag in web_page.BLOCK:
            self.put('\n')

    def address(self, href):
        """A link's whole address; '' for one that only moves on this page or runs a script."""
        if not href or href.startswith('#') or re.match(r'(?i)(?:javascript|data|blob):', href):
            return ''
        try:
            to = urllib.parse.urljoin(self.url, href)
        except ValueError:
            return ''
        return re.sub(r'[\s()<>"]', lambda c: urllib.parse.quote(c[0], safe='') if c[0] not in '()' else f'%{ord(c[0]):02X}', to)

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        else:
            self.put(data if self.pre else re.sub(r'\s+', ' ', data))

    def put(self, text):
        _, never, around, main = self.open[-1] if self.open else ('', False, False, False)
        if never or text == '\n' and self.all[-1:] == ['\n'] and not self.pre:
            return
        self.all.append(text)
        if not around:
            self.body.append(text)
            if main:
                self.main.append(text)


def page_text(html, url):
    """(title, text) of a page: its main part when it marks one, else all but menus and footers, else everything."""
    reader = _Markdown(url)
    try:
        reader.feed(html)
        reader.close()
    except (AssertionError, ValueError):  # an unreadable tag: what was read so far
        pass
    found = [_tidy(''.join(part)) for part in (reader.main, reader.body, reader.all)]
    text = next((t for t in found if len(t) >= THIN), max(found, key=len))
    return ' '.join(reader.title.split())[:200], text


def _tidy(text):
    text = re.sub(r'\[\s{0,3}\]\([^)\s]*\)', '', text)  # a link around a picture
    text = re.sub(r'\[(\S+)\]\(\1/?\)', r'\1', re.sub(r'\s{1,3}(\]\()', r'\1', re.sub(r'\[\s{1,3}', '[', text)))
    lines, code = [], False
    for line in text.split('\n'):
        if line.strip() == '```':
            code = not code
        elif not code:
            line = ' '.join(line.split())
            if not line.strip('-#| ') and line != '---':
                continue  # an empty line, bullet or cell
        lines.append(line.rstrip())
    return '\n'.join(lines).strip()
