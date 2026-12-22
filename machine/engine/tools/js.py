"""JavaScript's meaning of a pattern, a text and an address, in Python. The rules in this folder were written for the
OpenClaw plugin (openclaw-plugin/*.ts) and must decide the same here, so its patterns are copied as they stand there and
`js` gives them JavaScript's sense: \\w, \\d and \\b are plain ASCII, \\s has JavaScript's spaces, $ is the very end and a
dot stops at every line end. `Url` is what `new URL()` gives there for a web address; None for anything else."""
from __future__ import annotations

import ipaddress
import re
from urllib.parse import quote, unquote_to_bytes

SPACES = '\t\n\v\f\r \xa0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000\ufeff'
STRIPPED = SPACES.replace('\u2000-\u200a', ''.join(map(chr, range(0x2000, 0x200b))))


def js(source, flags=''):
    """A JavaScript pattern as a Python one (`flags`: i)."""
    out, at, inside = [], 0, False
    while at < len(source):
        c, two = source[at], source[at:at + 2]
        if c == '\\':
            out.append((SPACES if inside else f'[{SPACES}]') if two == '\\s' else f'[^{SPACES}]' if two == '\\S' else two)
            at += 2
            continue
        if inside:
            inside = c != ']'
            out.append('\\[' if c == '[' else c)
        elif c == '[':
            inside = True
            out.append(c)
        else:
            out.append({'$': r'\Z', '.': '[^\n\r\u2028\u2029]'}.get(c, c))
        at += 1
    return re.compile(''.join(out), re.ASCII | (re.IGNORECASE if 'i' in flags else 0))


URL_IN_TEXT = js(r'''https?:\/\/[^\s"'<>`\\|{}\[\]]+''', 'i')
TRAILING = js(r'''[.,;:!?'")\]}>*_]+$''')  # what a sentence puts after an address


def unescaped(value):
    """A text with & and / as they are, not as HTML or JSON writes them."""
    value = re.sub('&amp;', '&', value, flags=re.I)
    return re.sub(r'\\u0026', '&', value, flags=re.I).replace('\\/', '/')


def true(value):
    """Whether JavaScript counts it as true: an empty list or object is."""
    return value is not None and value is not False and value != '' and not (isinstance(value, (int, float)) and value == 0)


def text(value):
    """String(value), of what JSON can hold."""
    if isinstance(value, str):
        return value
    if value is None or isinstance(value, bool):
        return {None: 'null', True: 'true', False: 'false'}[value]
    if isinstance(value, list):
        return ','.join('' if v is None else text(v) for v in value)
    if isinstance(value, dict):
        return '[object Object]'
    return str(int(value)) if isinstance(value, float) and value.is_integer() else str(value)


def size(value):
    """length: a character outside the basic plane counts for two."""
    return len(value) + sum(c > '\uffff' for c in value)


def decoded(value):
    """decodeURIComponent; ValueError where it throws."""
    if re.search('%(?![0-9A-Fa-f]{2})', value):
        raise ValueError(value)
    return unquote_to_bytes(value).decode('utf-8')


_SCHEME = re.compile(r'([a-zA-Z][a-zA-Z0-9+.-]*):')
_BAD_HOST = re.compile(r'[\x00-\x20#%/:<>?@\[\\\]^|\x7f]')
_KEEP = "!$%&'()*+,-./:;=@[]_~|\\"  # what stays as it is in a path, besides letters and digits


class Url:
    def __init__(self, protocol, username, password, hostname, port, path, search, fragment):
        self.protocol, self.username, self.password, self.hostname, self.port = protocol, username, password, hostname, port
        self.pathname, self.search, self.hash = path, search, fragment

    @property
    def plain(self):
        """The address without its #fragment."""
        who = self.username + (':' + self.password if self.password else '')
        return f'{self.protocol}//{who + "@" if who else ""}{self.hostname}{":" + self.port if self.port else ""}{self.pathname}{self.search}'

    @property
    def href(self):
        return self.plain + self.hash


def _number(part):
    base, digits = (16, part[2:]) if part[:2].lower() == '0x' else (8, part[1:]) if len(part) > 1 and part[0] == '0' else (10, part)
    if digits and not re.fullmatch({16: '[0-9a-fA-F]+', 8: '[0-7]+', 10: '[0-9]+'}[base], digits):
        return None
    return int(digits or '0', base)


def _ipv4(host):
    """The host when its last part isn't a number; else the IPv4 address it spells, or None when it spells none."""
    parts = host.split('.')
    if parts[-1] == '' and len(parts) > 1:
        parts.pop()
    if not (parts[-1].isdigit() or (parts[-1][:2].lower() == '0x' and _number(parts[-1]) is not None)):
        return host
    numbers = [_number(p) if p else None for p in parts]
    if len(parts) > 4 or None in numbers or any(n > 255 for n in numbers[:-1]) or numbers[-1] >= 256 ** (5 - len(numbers)):
        return None
    return str(ipaddress.IPv4Address(numbers[-1] + sum(n << 8 * (3 - i) for i, n in enumerate(numbers[:-1]))))


def _host(raw):
    if raw.startswith('['):
        try:
            return f'[{ipaddress.IPv6Address(raw[1:-1])}]' if raw.endswith(']') and '%' not in raw else None
        except ValueError:
            return None
    try:
        host = unquote_to_bytes(raw).decode('utf-8').replace('\xad', '')
        if not host.isascii():
            host = '.'.join(p.encode('idna').decode() if p else '' for p in re.split('[.\u3002\uff0e\uff61]', host))
    except UnicodeError:
        return None
    host = host.lower()
    return None if not host or _BAD_HOST.search(host) else _ipv4(host)


def _path(raw, before=()):
    out = list(before)
    parts = re.split(r'[/\\]', raw)
    for i, part in enumerate(parts):
        dots = re.sub('%2e', '.', part, flags=re.I)
        if dots in ('.', '..'):
            if dots == '..' and out:
                out.pop()
            if i == len(parts) - 1:
                out.append('')
        else:
            out.append(quote(part, safe=_KEEP))
    return '/' + '/'.join(out)


def _tail(raw):
    """(path, ?query, #fragment) as they stand in an address, an empty query or fragment left out."""
    raw, _, fragment = raw.partition('#')
    path, _, query = raw.partition('?')
    return path, '?' + quote(query, safe=_KEEP.replace("'", '') + '?^`{}') if query else '', '#' + quote(fragment, safe=_KEEP + '?#^{}') if fragment else ''


def url(raw, base=None):
    """`new URL(raw, base)` for a web address (http, https); None where that throws or it is another kind of address."""
    raw = raw.encode('utf-16', 'surrogatepass').decode('utf-16', 'replace')  # half a character: the sign for an unknown one
    raw = re.sub('[\t\n\r]', '', raw.strip(''.join(map(chr, range(0x21)))))
    base = url(base) if base else None
    scheme = _SCHEME.match(raw)
    if scheme:
        protocol = scheme[0].lower()
        if protocol not in ('http:', 'https:'):
            return None
        raw = raw[scheme.end():]
        if base is None or base.protocol != protocol or raw[:1] in ('/', '\\') and raw[1:2] in ('/', '\\'):
            return _absolute(protocol, raw.lstrip('/\\'))
    if base is None:
        return None
    if re.match(r'[/\\]{2}', raw):
        return _absolute(base.protocol, raw.lstrip('/\\'))
    path, search, fragment = _tail(raw)
    if path:
        before = [] if path[0] in '/\\' else base.pathname.split('/')[1:-1]
        pathname = _path(path[1:] if path[0] in '/\\' else path, before)
    else:
        pathname, search = base.pathname, search if raw[:1] == '?' else base.search
    return Url(base.protocol, base.username, base.password, base.hostname, base.port, pathname, search, fragment)


def _absolute(protocol, raw):
    end = re.search(r'[/\\?#]', raw)
    authority, rest = (raw[:end.start()], raw[end.start():]) if end else (raw, '')
    who, at, place = authority.rpartition('@')
    user, _, password = who.partition(':') if at else ('', '', '')
    found = re.fullmatch(r'(\[[^\]]*\]|[^:]*)(?::([0-9]*))?', place)
    host = _host(found[1]) if found else None
    if not host or (found[2] and int(found[2]) > 65535):
        return None
    port = str(int(found[2])) if found[2] else ''
    path, search, fragment = _tail(rest)
    return Url(protocol, quote(user, safe="!$%&'()*+,-._~"), quote(password, safe="!$%&'()*+,-._~"), host,
               '' if port == {'http:': '80', 'https:': '443'}[protocol] else port, _path(path[1:]), search, fragment)
