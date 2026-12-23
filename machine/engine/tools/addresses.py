"""Web addresses a run nobody is watching may open: the rule of openclaw-plugin/outbound-urls.ts, decided the same here.
Opening a page sends its address to whoever runs that site, so an address the model put together could carry what it
read. Such a run opens an address it read as is, a plain page address, a lookup on a well-known service, or a page of
the owner's own company. SECURITY.md, "Pages a run opens by itself"."""
from __future__ import annotations

import json
import threading

from machine.engine.tools import js, shell
from machine.engine.tools.js import js as pattern

KEEP = 4000  # addresses remembered per session, newest kept
READ_TOOLS = frozenset(('web_search', 'web_fetch', 'browser', 'assistant_signals', 'memory_search', 'memory_get', 'read',
                        'file_fetch', 'dir_fetch', 'process'))
_LINK = pattern(r'''(?:\]\(|href\s*=\s*["']?)([^\s"'<>)]+)''', 'i')  # a Markdown link's target or an href, maybe relative
_NAME = pattern(r'^openclaw_*')


def _texts(value, out, depth=0):
    if depth > 12 or len(out) > 5000:
        return out
    if isinstance(value, str):
        out.append(value)
    elif isinstance(value, (list, dict)):
        for item in value if isinstance(value, list) else value.values():
            _texts(item, out, depth + 1)
    return out


def inside(value, base=None):
    """Every web address written in these values, as written and without its #fragment; links relative to `base` too."""
    found = {}

    def add(raw, against=None):
        for candidate in (raw, js.TRAILING.sub('', raw, count=1)):
            url = js.url(candidate, against)
            if url:
                found[url.href] = found[url.plain] = True
    for text in map(js.unescaped, _texts(value, [])):
        for m in js.URL_IN_TEXT.finditer(text):
            add(m[0])
        for m in _LINK.finditer(text) if base else ():
            add(m[1], base)
    return list(found)


def _undo(text):
    try:
        return js.decoded(text.replace('+', ' '))
    except ValueError:
        return text


def _said(params):
    """Whether an address is in a call's own arguments: a result that shows it back isn't something the run read."""
    said = []
    for text in map(js.unescaped, _texts(params, [])):
        said.append(text)
        for _ in range(3):
            after = _undo(text)
            if after == text:
                break
            said.append(text := after)
    whole = '\n'.join(said)
    return lambda url: any(js.size(v) > 10 and v in whole for u in (url, _undo(url)) for v in (u, u.removesuffix('/')))


def given(params):
    """A call's arguments, also when they come as JSON text."""
    if isinstance(params, str):
        try:
            params = json.loads(params)
        except ValueError:
            return {}
    return params if isinstance(params, dict) else {}


def _reads(tool, params):
    return tool in READ_TOOLS or tool.startswith('gbrain__') or (
        tool in shell.TOOLS and (isinstance(params.get('command'), (str, list)) or isinstance(params.get('cmd'), str)))


def of_result(tool, params, result):
    """The addresses a tool's result shows, less any the call itself was given."""
    tool, params = _NAME.sub('', tool, count=1), given(params)
    if result is None or not _reads(tool, params) or tool == 'assistant_signals' and params.get('action') == 'preparation_history':  # the model's own earlier calls
        return []
    said, base = _said(params), None
    if tool in ('web_fetch', 'browser'):
        page = None
        if isinstance(result, dict):
            details = result.get('details') if isinstance(result.get('details'), dict) else {}
            page = next((v for v in (result.get('finalUrl'), details.get('finalUrl'), result.get('url')) if js.true(v)), None)
        base = page or next((v for v in (params.get('url'), params.get('targetUrl')) if isinstance(v, str)), None)
    return [url for url in inside(result, js.text(base) if base else None) if not said(url)]


class Seen:
    """The addresses one session read."""

    def __init__(self):
        self.urls, self.lock = {}, threading.Lock()

    def note(self, urls):
        with self.lock:  # lookups end side by side
            for url in urls:
                self.urls.pop(url, None)
                self.urls[url] = True
            while len(self.urls) > KEEP:
                del self.urls[next(iter(self.urls))]

    def prompt(self, *texts):
        """What people and the app wrote to the run; never the model's own words."""
        self.note(inside(list(texts)))

    def result(self, tool, params, result):
        self.note(of_result(tool, params, result))


# --- an address that can't carry anything ------------------------------------------------------------------------------

_ODD, _MAIL = pattern(r'[=&?\s/\\]'), pattern(r'.@')
_BETWEEN = pattern(r"[-_.~+,:;!()'*$]+")
_DIGIT, _LETTER, _LOWER, _UPPER = pattern(r'\d'), pattern(r'[A-Za-z]'), pattern(r'[a-z]'), pattern(r'[A-Z]')
_CAMEL = pattern(r'^(?:[A-Z]?[a-z]{2,})+$')
_HEX, _COUNT, _LONG_NUMBER = pattern(r'^[0-9a-f]{16,}$', 'i'), pattern(r'^\d{1,20}$'), pattern(r'^\d{21,}$')
_SECOND = pattern(r'^(?:co|com|org|net|gov|ac|edu)$')


def _plain_word(word):
    size = js.size(word)
    return (size <= 30 and not (size >= 12 and _DIGIT.search(word) and _LETTER.search(word))
            and not (size >= 16 and _LOWER.search(word) and _UPPER.search(word) and not _CAMEL.search(word))
            and not (_HEX.search(word) and not _COUNT.search(word)) and not _LONG_NUMBER.search(word))


def _plain_part(part):
    """Short ordinary words (an article's slug, a @handle): no address, no long code or number that could spell something."""
    try:
        text = js.decoded(part)
    except ValueError:
        return False
    if js.size(text) > 100 or _ODD.search(text) or _MAIL.search(text):
        return False
    return all(map(_plain_word, _BETWEEN.split(text.removeprefix('@'))))


def plain(url, fragment_sent):
    if url.username or url.password or len(url.search) > 1:
        return False
    if fragment_sent and len(url.hash) > 1 and not _plain_part(url.hash[1:]):
        return False
    segments, labels = [s for s in url.pathname.split('/') if s], url.hostname.split('.')
    # The site's own name is fixed; only labels in front of it could be made up per request
    site = 3 if len(labels) > 2 and _SECOND.search(labels[-2]) else 2
    return len(segments) <= 8 and all(map(_plain_part, segments)) and all(map(_plain_part, labels[:-site]))


# --- lookups and signed-in apps on well-known services -------------------------------------------------------------------

_ANY = r'^\/'
SERVICES = tuple(tuple(p and pattern(p) for p in (*row, None)[:3]) for row in (
    (r'^(?:www\.)?google\.[a-z.]{2,6}$', r'^\/(?:search|maps(?:\/.*)?)$'),
    (r'^(?:maps|mail|calendar|drive|meet|contacts|photos|keep|chat|console\.cloud|admin|myaccount|analytics|ads|search|play|support|business|merchants|tagmanager|lookerstudio|translate|news|scholar|books|trends)\.google\.com$', _ANY),
    (r'^docs\.google\.com$', _ANY, r'^\/forms\/.*\/formResponse\b'),
    (r'^(?:www\.)?bing\.com$', r'^\/(?:search|maps)$'),
    (r'^(?:html\.|lite\.)?duckduckgo\.com$', r'^\/(?:html\/?)?$'),
    (r'^search\.brave\.com$', r'^\/search$'),
    (r'^[a-z-]{2,12}\.(?:m\.)?wikipedia\.org$', r'^\/(?:wiki\/[^/]+|w\/index\.php)$'),
    (r'^(?:www\.)?wikidata\.org$', r'^\/(?:wiki\/[^/]+|w\/index\.php|w\/api\.php)$'),
    (r'^(?:www\.)?openstreetmap\.org$', r'^\/(?:search)?$'),
    (r'^nominatim\.openstreetmap\.org$', r'^\/(?:search|reverse|lookup)(?:\.php)?$'),
    (r'^(?:api|geocoding-api|air-quality-api|marine-api)\.open-meteo\.com$', r'^\/v1\/[a-z-]+$'),
    (r'^wttr\.in$', r'^\/[^/]*$'),
    (r'^(?:www\.)?linkedin\.com$', _ANY, r'^\/(?:redir|slink)\b'),
    (r'^(?:www\.|m\.)?youtube\.com$', _ANY, r'^\/(?:redirect|attribution_link)\b'),
    (r'^api\.github\.com$', _ANY),
    (r'^(?:outlook\.office|outlook\.office365|outlook\.live|teams\.microsoft|admin\.microsoft|portal\.azure)\.com$', _ANY),
    (r'^dashboard\.stripe\.com$', _ANY),
    (r'^(?:www\.)?zapier\.com$', _ANY),
    (r'^app\.slack\.com$', _ANY),
    (r'^business\.facebook\.com$', _ANY),
    (r'^apps\.apple\.com$', _ANY),
    (r'^(?:www\.)?amazon\.(?:com|[a-z]{2}|co\.[a-z]{2}|com\.[a-z]{2})$', _ANY, r'^\/gp\/redirect\b'),
    (r'^(?:www\.)?(?:x|twitter)\.com$', _ANY),
    (r'^wise\.com$', _ANY),
    (r'^app\.aikido\.dev$', _ANY),
    (r'^[a-z0-9]+\.documents\.adobe\.com$', _ANY),
))
_GITHUB = pattern(r'^(?:www\.)?github\.com$')
_COMMIT, _COMPARED = pattern(r'^[0-9a-f]{7,40}$'), pattern(r'^[0-9a-f]{7,40}\.\.\.?[0-9a-f]{7,40}$')
# An owner address at a mail provider doesn't make the provider's other hosts the owner's
MAIL_PROVIDERS = pattern(r'^(?:g(?:oogle)?mail\.com|outlook\.[a-z.]+|hotmail\.[a-z.]+|live\.[a-z.]+|msn\.com|yahoo\.[a-z.]+|icloud\.com|me\.com|mac\.com|aol\.com|proton(?:mail)?\.[a-z.]+|pm\.me|gmx\.[a-z.]+|web\.de|zoho\.com|yandex\.[a-z.]+|mail\.[a-z.]+|fastmail\.[a-z.]+|hey\.com|skynet\.be|telenet\.be)$')


def owner_domains(config):
    """The domains of the owner's connected addresses: their own company's sites."""
    emails = []
    for value in (config.get('owner_emails'), *(v for a in config.get('accounts') or [] if isinstance(a, dict) for v in (a.get('email'), a.get('owner_emails')))):
        emails += value if isinstance(value, list) else [value]
    split = [js.text(e).lower().split('@') if js.true(e) else [''] for e in emails]
    return tuple(dict.fromkeys(parts[1] for parts in split if len(parts) > 1 and parts[1]))


def service(url, domains=()):
    if url.username or url.password or url.protocol != 'https:':
        return False
    host = url.hostname.lower()
    if any(d and not MAIL_PROVIDERS.search(d) and (host == d or host.endswith('.' + d)) for d in domains):
        return True
    if _GITHUB.search(host) and all(_COMMIT.search(p) or _COMPARED.search(p) or _plain_part(p) for p in url.pathname.split('/') if p):
        return True
    return any(hosts.search(host) and paths.search(url.pathname) and not (never and never.search(url.pathname)) for hosts, paths, never in SERVICES)


# --- the check -----------------------------------------------------------------------------------------------------------

BLOCKED = ('This run only opens an address it read (in a message, a search result or a page) or a plain page address without a query. '
           'Search for it {} and open a result, or open the address exactly as it was written.')


def blocked(web_search):
    return BLOCKED.format('with web_search' if web_search else 'on a search page in the browser')


def opened(tool, params):
    """The addresses a call opens."""
    if tool == 'web_fetch':
        found = [params.get('url')]
    elif tool in ('browser', 'computer'):
        request = params.get('request') if isinstance(params.get('request'), dict) else {}
        found = [params.get('url'), params.get('targetUrl'), request.get('url'), request.get('targetUrl')]
    else:
        return []
    return [v for v in found if isinstance(v, str) and (tool == 'web_fetch' or v.strip(js.STRIPPED))]


def unread(seen, tool, params, domains=()):
    """Whether this call opens an address the run didn't read and that could carry what it did read."""
    params = given(params)
    raws, fragment_sent = opened(tool, params), tool in ('browser', 'computer')  # only a page's script reads #fragment
    if tool in shell.TOOLS:
        reach = shell.Reach(params)
        if reach.refuse:
            return True
        for url in map(js.url, reach.sends):
            if url and not shell.LOCAL_HOST.search(url.hostname) and not service(url, domains):
                return True
        raws = reach.urls
    for raw in raws:
        url = js.url(raw.strip(js.STRIPPED))
        if url is None or shell.LOCAL_HOST.search(url.hostname) or (url.href if fragment_sent else url.plain) in seen.urls:
            continue  # about:blank, a file, this computer: nothing leaves it
        if not plain(url, fragment_sent) and not service(url, domains):
            return True
    return False
