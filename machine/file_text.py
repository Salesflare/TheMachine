"""The text of a file the owner added to a new to-do (machine/chat_files.py), so the review can fill the to-do in from it.

A PDF's text is read here with the standard library only: its content streams (plain or FlateDecode, also spelled in
letters, ASCII85 or hex, and inside object streams), the text it shows (Tj, TJ, ' and "), also in the forms a page draws, with
each font's ToUnicode map or encoding, and its widths to tell a word gap from a moved letter. A file that is encrypted but opens without a password
is read as any viewer does. Scanned pages (images only), files that ask for a password and other filters (LZW, predictors in a page) give no text;
the file itself still reaches the to-do's runs, which can read it with their own tools. Plain text files are read as UTF-8. Nothing leaves the Machine: this only reads
the bytes it already keeps.

Bounded on purpose, since a file comes from anywhere: at most INFLATE_BYTES inflated in all (STREAM_BYTES per
stream), MAX_OBJECTS objects, and at most `limit` characters out. A file it can't read gives ''. A PDF is always
read `apart`: in a process of its own, with a time and memory limit, so a file made to keep it busy blocks nothing."""
from __future__ import annotations

import base64
import binascii
import functools
import hashlib
import re
import subprocess
import sys
import unicodedata
import zlib

LAYER = 0  # a file in, its text out (a leaf; it runs itself apart)

INFLATE_BYTES = 24 * 1024 * 1024
STREAM_BYTES = 8 * 1024 * 1024
MAX_OBJECTS = 20000
MAX_TOKENS = 3_000_000
FORMS = 5  # forms drawn in forms
TEXT_LIMIT = 4000
APART_SECONDS = 10
APART_MEMORY = 1024 * 1024 * 1024
TEXT_TYPES = ('text/', 'application/json', 'message/rfc822')

_OBJ = re.compile(rb'(?<![0-9])(\d{1,10})[ \t\r\n\f\x00]{1,8}(\d{1,5})[ \t\r\n\f\x00]{1,8}obj\b')  # bounded: no slow scan of odd bytes
_REF = re.compile(rb'(\d{1,10})\s{1,8}\d{1,5}\s{1,8}R\b')
_NAME_REF = re.compile(rb'/([^\s/<>\[\]()%{}]{1,127})\s{1,8}(\d{1,10})\s{1,8}\d{1,5}\s{1,8}R\b')
_WS = b' \t\r\n\f\x00'
_DELIM = b'()<>[]{}/%'


def excerpt(data, mime, limit=TEXT_LIMIT, seconds=APART_SECONDS, rows=False):
    """Up to `limit` characters of a file's text, tidied (one space between words, at most one blank line), or ''. A PDF
    gets at most `seconds`. rows: a PDF's tables keep their columns (_rows)."""
    if mime == 'application/pdf':
        return apart(data, limit, seconds, rows=rows)
    return _read(data, mime, limit)


def _read(data, mime, limit, pages=False, rows=False):
    try:
        if mime == 'application/pdf' and rows:
            return re.sub(r'[\x00-\x08\x0b-\x1f\x7f�]', '', re.sub(r'(?<![ \t])[ \t]+\n', '\n', pdf_text(data, limit, rows=True))).strip()[:limit]
        if mime == 'application/pdf' and pages:  # a page a part, '\f' between them (machine/search/passages.py says which page)
            return '\f'.join(tidy(p, limit) for p in pdf_text(data, limit * 2, sep='\f').split('\f')).strip('\f')[:limit]
        if mime == 'application/pdf':  # only in the process apart() starts
            text = pdf_text(data, limit * 2)
        elif any(str(mime).startswith(t) for t in TEXT_TYPES):
            text = data[:limit * 4].decode('utf-8', 'replace')
        else:
            return ''
    except Exception:  # a broken file is not an error for the to-do: it just has no text to read
        return ''
    return tidy(text, limit)


def apart(data, limit=TEXT_LIMIT, seconds=APART_SECONDS, pages=False, rows=False):
    """excerpt of a PDF, read in a process of its own: one made to keep the reader busy or fill memory ends there, and
    gives '' like any file without text. pages: its pages apart, '\\f' between them."""
    if seconds <= 0 or not data.startswith(b'%PDF-'):
        return ''
    try:
        done = subprocess.run([sys.executable, '-I', __file__, str(limit), *(['pages'] if pages else ['rows'] if rows else [])], input=data,
                              capture_output=True, timeout=seconds)
    except (subprocess.TimeoutExpired, OSError):
        return ''
    return done.stdout.decode('utf-8', 'replace') if done.returncode == 0 else ''


def tidy(text, limit=TEXT_LIMIT):
    text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f�]', '', str(text or ''))
    lines = [' '.join(line.split()) for line in text.replace('\r\n', '\n').replace('\r', '\n').split('\n')]
    text = re.sub(r'\n{3,}', '\n\n', '\n'.join(lines)).strip()
    if len(text) > limit:
        cut = text[:limit - 1]
        text = (cut.rsplit(' ', 1)[0] if ' ' in cut[-40:] else cut).rstrip() + '…'
    return text


# --- PDF ---------------------------------------------------------------------------------------------------------

class _Budget:
    """What reading one file may still take: inflated bytes, content tokens."""
    def __init__(self):
        self.left = INFLATE_BYTES
        self.tokens = MAX_TOKENS


class _Out(list):
    """The text so far, with its length."""
    chars = 0

    def append(self, text):
        self.chars += len(text)
        super().append(text)


def _inflate(raw, budget):
    take = min(STREAM_BYTES, budget.left)
    if take <= 0:
        return None
    d = zlib.decompressobj()
    try:
        out = d.decompress(raw, take)
    except zlib.error:
        # Some writers end a stream early or with junk: keep what inflated
        return None
    budget.left -= len(out)
    return out


ASCII = (b'ASCII85Decode', b'A85', b'ASCIIHexDecode', b'AHx')


def _ascii(name, raw):
    """The bytes a stream spells in letters, as ReportLab writes every page (invoices, tickets, labels); None when it is broken."""
    raw = raw.strip(_WS)
    try:
        if name in (b'ASCII85Decode', b'A85'):
            return base64.a85decode(raw.removeprefix(b'<~').removesuffix(b'~>'), ignorechars=_WS)
        digits = bytes(c for c in raw.split(b'>')[0] if c not in _WS)
        return binascii.unhexlify(digits + b'0' * (len(digits) % 2))
    except ValueError:
        return None


def _stream(dictionary, raw, budget, unlock=None):
    """A stream's decoded bytes, or None for a filter this doesn't read (images, LZW...). unlock: opens it first in an encrypted file."""
    if unlock:
        if re.search(rb'/Subtype\s*/Image\b|/Length1\b|/Type\s*/XRef\b', dictionary):  # a picture, a font's own file: no text, and slow to open
            return None
        raw = unlock(raw)
    found = re.search(rb'/Filter\s*(\[[^\]]*\]|/[A-Za-z0-9]+)', dictionary)
    filters = re.findall(rb'/([A-Za-z0-9]+)', found[1]) if found else []
    if not filters:
        return raw
    if len(filters) < 3 and filters[-1] in (b'FlateDecode', b'Fl', *ASCII):  # an image's own filter comes last: its bytes stay as they are
        while filters and filters[0] in ASCII:
            raw = _ascii(filters.pop(0), raw[:STREAM_BYTES])
            if raw is None or not filters:
                return raw
    if filters in ([b'FlateDecode'], [b'Fl']) and not re.search(rb'/Predictor\s+(?:[2-9]|1\d)', dictionary):
        return _inflate(raw, budget)
    return None


def _objects(data, budget, key=None):
    """{object number: (dictionary bytes, decoded stream or None)}; objects in object streams too."""
    objects, packed = {}, []
    room = 8 * len(data) + STREAM_BYTES  # bodies only overlap in odd files: all of them together, a few times the file at most
    for count, m in enumerate(_OBJ.finditer(data)):
        if count >= MAX_OBJECTS:
            break
        start = m.end()
        end = data.find(b'endobj', start)
        if end < 0:
            end = len(data)
        room -= end - start
        if room < 0:
            break
        body = data[start:end]
        s = re.search(rb'\bstream(?:\r\n|\n|\r)', body)
        number = int(m[1])
        if s:
            dictionary = body[:s.start()]
            raw = body[s.end():]
            e = raw.rfind(b'endstream')
            raw = raw[:e] if e >= 0 else raw
            stream = _stream(dictionary, raw, budget, key and functools.partial(key, number, int(m[2]), _length(dictionary)))
            objects[number] = (dictionary, stream)
            if stream and re.search(rb'/Type\s*/ObjStm\b', dictionary):
                packed.append((dictionary, stream))
        else:
            objects.setdefault(number, (body, None))
    for dictionary, stream in packed:  # PDF 1.5: small objects (fonts, pages) packed in a compressed stream
        n, first = re.search(rb'/N\s+(\d+)', dictionary), re.search(rb'/First\s+(\d+)', dictionary)
        if not n or not first:
            continue
        head = stream[:int(first[1])].split()
        pairs = [(int(head[i]), int(head[i + 1])) for i in range(0, min(len(head) - 1, 2 * int(n[1])), 2) if head[i].isdigit() and head[i + 1].isdigit()]
        for i, (number, offset) in enumerate(pairs):
            start = int(first[1]) + offset
            end = int(first[1]) + pairs[i + 1][1] if i + 1 < len(pairs) else len(stream)
            if number not in objects or objects[number][0].strip() in (b'', b'null'):
                objects[number] = (stream[start:end], None)
        if len(objects) > MAX_OBJECTS:
            break
    return objects


def _length(dictionary):
    m = re.search(rb'/Length\s+(\d+)(?!\s+\d+\s+R)\b', dictionary)
    return int(m[1]) if m else None


# --- a file encrypted only against changes or printing: its password to open is empty (many banks, tickets, telecom bills)

_PAD = bytes.fromhex('28BF4E5E4E758A4164004E56FFFA01082E2E00B6D0683E802F0CA9FE6453697A')


def _rc4(key, data):
    box, j = list(range(256)), 0
    for i in range(256):
        j = (j + box[i] + key[i % len(key)]) & 255
        box[i], box[j] = box[j], box[i]
    out, i, j = bytearray(), 0, 0
    for c in data:
        i = (i + 1) & 255
        j = (j + box[i]) & 255
        box[i], box[j] = box[j], box[i]
        out.append(c ^ box[(box[i] + box[j]) & 255])
    return bytes(out)


def _aes(key, start, data, locks=False):
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes  # noqa: PLC0415 - optional; without it such a file has no text
    cipher = Cipher(algorithms.AES(key), modes.CBC(start))
    work = cipher.encryptor() if locks else cipher.decryptor()
    return work.update(data[:len(data) // 16 * 16]) + work.finalize()


def _hash(password, salt, revision):
    """The password's hash of AES-256 files (ISO 32000-2, 7.6.4.3.4), for the owner-less user password."""
    k = hashlib.sha256(password + salt).digest()
    n = 0
    while revision > 5:
        e = _aes(k[:16], k[16:32], (password + k) * 64, locks=True)
        k = (hashlib.sha256, hashlib.sha384, hashlib.sha512)[sum(e[:16]) % 3](e).digest()
        n += 1
        if n >= 64 and e[-1] <= n - 32:
            break
    return k[:32]


def _said(dictionary, name):
    """A string in a dictionary, as bytes."""
    m = re.search(rb'/' + name + rb'\s*([(<])', dictionary)
    if not m:
        return b''
    return _literal(dictionary, m.start(1))[0] if m[1] == b'(' else _hex(dictionary[m.end(1):dictionary.find(b'>', m.end(1))])


def _key(data):
    """What opens the streams of an encrypted file: f(object, generation, length, raw), when its password to open is empty. None: it asks for one."""
    at = max(data.rfind(b'/Encrypt '), data.rfind(b'/Encrypt<'), data.rfind(b'/Encrypt\n'), data.rfind(b'/Encrypt\r'))
    ref = re.match(rb'/Encrypt\s+(\d+)\s+(\d+)\s+R', data[at:at + 60])
    if ref:
        begins = [m.end() for m in re.finditer(rb'(?<!\d)' + ref[1] + rb'\s+' + ref[2] + rb'\s+obj\b', data)]
        if not begins:
            return None
        lock = data[begins[-1]:begins[-1] + 4096]
    else:
        lock = data[at:at + 4096]
    number = lambda name, other: int(m[1]) if (m := re.search(rb'/' + name + rb'\s+(-?\d+)', lock)) else other  # noqa: E731
    version, revision, bits, allowed = number(b'V', 0), number(b'R', 0), number(b'Length', 40), number(b'P', 0)
    if not re.search(rb'/Filter\s*/Standard\b', lock) or version not in (1, 2, 4, 5):
        return None
    method = re.search(rb'/CFM\s*/(\w+)', lock) if version > 3 else None
    method = method[1] if method else b'V2'
    owner, user = _said(lock, b'O'), _said(lock, b'U')
    if version == 5:
        if len(user) < 48 or _hash(b'', user[32:40], revision) != user[:32]:
            return None
        key = _aes(_hash(b'', user[40:48], revision), bytes(16), _said(lock, b'UE')[:32])
    else:
        named = re.search(rb'/ID\s*\[\s*([(<])', data)
        begins = named and named.start(1)
        first = b'' if not named else _literal(data, begins)[0] if named[1] == b'(' else _hex(data[begins + 1:data.find(b'>', begins)])
        size = 16 if version == 4 else 5 if revision == 2 else min(16, max(5, bits // 8))
        clear = b'\xff' * 4 if revision > 3 and re.search(rb'/EncryptMetadata\s+false', lock) else b''
        key = hashlib.md5(_PAD + owner[:32] + (allowed & 0xffffffff).to_bytes(4, 'little') + first + clear, usedforsecurity=False).digest()  # nosec: the file's own format
        for _ in range(50 if revision > 2 else 0):
            key = hashlib.md5(key[:size], usedforsecurity=False).digest()
        key = key[:size]
        check = _PAD if revision == 2 else hashlib.md5(_PAD + first, usedforsecurity=False).digest()
        for i in range(1 if revision == 2 else 20):
            check = _rc4(bytes(b ^ i for b in key), check)
        if check[:16] != user[:16]:
            return None

    def opens(obj, generation, length, raw):
        if method in (b'None', b'Identity'):
            return raw
        raw = raw[:length] if length is not None and length <= len(raw) else raw.removesuffix(b'\n').removesuffix(b'\r')
        one = key if version == 5 else hashlib.md5(key + obj.to_bytes(4, 'little')[:3] + generation.to_bytes(4, 'little')[:2] + (b'sAlT' if method == b'AESV2' else b''),
                                                   usedforsecurity=False).digest()[:min(16, len(key) + 5)]
        if method == b'V2':
            return _rc4(one, raw[:STREAM_BYTES])
        return _aes(one, raw[:16], raw[16:]) if len(raw) > 31 else b''
    return opens


def _hex(s):
    s = re.sub(rb'[^0-9A-Fa-f]', b'', s)
    if len(s) % 2:
        s += b'0'
    return bytes.fromhex(s.decode())


def _cmap(stream):
    """A ToUnicode CMap: ({code bytes: text}, code lengths)."""
    out = {}
    for block in re.findall(rb'beginbfchar(.*?)endbfchar', stream, re.S):
        for src, dst in re.findall(rb'<([0-9A-Fa-f\s]+)>\s*<([0-9A-Fa-f\s]*)>', block):
            out[_hex(src)] = _hex(dst).decode('utf-16-be', 'ignore')
    for block in re.findall(rb'beginbfrange(.*?)endbfrange', stream, re.S):
        for lo, hi, rest in re.findall(rb'<([0-9A-Fa-f\s]+)>\s*<([0-9A-Fa-f\s]+)>\s*(<[0-9A-Fa-f\s]*>|\[[^\]]*\])', block):
            lo, hi = _hex(lo), _hex(hi)
            a, b, size = int.from_bytes(lo, 'big'), int.from_bytes(hi, 'big'), len(lo)
            if b < a or b - a > 65535:
                continue
            if rest.startswith(b'['):
                for i, dst in enumerate(re.findall(rb'<([0-9A-Fa-f\s]*)>', rest)):
                    if a + i <= b:
                        out[(a + i).to_bytes(size, 'big')] = _hex(dst).decode('utf-16-be', 'ignore')
            else:
                start = _hex(rest[1:-1])
                if not start:
                    continue
                base = int.from_bytes(start, 'big')
                for i in range(b - a + 1):
                    try:
                        out[(a + i).to_bytes(size, 'big')] = (base + i).to_bytes(len(start), 'big').decode('utf-16-be', 'ignore')
                    except OverflowError:
                        break
    return out, sorted({len(k) for k in out}, reverse=True) or [1]


_MARKS = {'acute': '\u0301', 'grave': '\u0300', 'dieresis': '\u0308', 'circumflex': '\u0302', 'tilde': '\u0303', 'ring': '\u030a', 'cedilla': '\u0327', 'caron': '\u030c',
          'macron': '\u0304', 'ogonek': '\u0328', 'breve': '\u0306', 'dotaccent': '\u0307', 'hungarumlaut': '\u030b'}
_GLYPHS = {**dict(zip('zero one two three four five six seven eight nine'.split(), '0123456789')), 'Euro': '€', 'euro': '€', 'space': ' ', 'nbspace': ' ', 'comma': ',', 'period': '.',
           'colon': ':', 'semicolon': ';', 'hyphen': '-', 'minus': '-', 'endash': '–', 'emdash': '—', 'slash': '/', 'backslash': '\\', 'parenleft': '(', 'parenright': ')',
           'bracketleft': '[', 'bracketright': ']', 'plus': '+', 'equal': '=', 'percent': '%', 'ampersand': '&', 'at': '@', 'numbersign': '#', 'asterisk': '*', 'underscore': '_',
           'dollar': '$', 'sterling': '£', 'yen': '¥', 'quotesingle': "'", 'quoteright': '’', 'quoteleft': '‘', 'quotedbl': '"', 'quotedblleft': '“', 'quotedblright': '”',
           'quotedblbase': '„', 'quotesinglbase': '‚', 'exclam': '!', 'question': '?', 'bullet': '•', 'degree': '°', 'section': '§', 'less': '<', 'greater': '>', 'bar': '|',
           'ff': 'ff', 'fi': 'fi', 'fl': 'fl', 'ffi': 'ffi', 'ffl': 'ffl', 'germandbls': 'ß', 'ae': 'æ', 'AE': 'Æ', 'oe': 'œ', 'OE': 'Œ', 'oslash': 'ø', 'Oslash': 'Ø',
           'lslash': 'ł', 'Lslash': 'Ł', 'dotlessi': 'ı', 'ellipsis': '…', 'copyright': '©', 'registered': '®', 'trademark': '™'}


def _glyph(name):
    """What a glyph's name says ("eacute", "f_i", "uni20AC"), or None."""
    name = name.partition('.')[0]
    if name in _GLYPHS or len(name) == 1:
        return _GLYPHS.get(name, name)
    if m := re.fullmatch(r'uni([0-9A-F]{4})|u([0-9A-F]{4,5})', name):
        return chr(int(m[1] or m[2], 16))
    if '_' in name:
        parts = [_glyph(p) for p in name.split('_')]
        return ''.join(parts) if all(parts) else None
    return unicodedata.normalize('NFC', name[0] + _MARKS[name[1:]]) if name[1:] in _MARKS else None


class _Font:
    """What a font's codes say and how wide they are (in ems): text {code: text}, sizes: the lengths of a code, longest first."""

    def __init__(self, objects, dictionary):
        ref = re.search(rb'/ToUnicode\s+(\d{1,10})\s{1,8}\d{1,5}\s{1,8}R', dictionary)
        stream = objects.get(int(ref[1]), (b'', None))[1] if ref else None
        text, self.sizes = _cmap(stream) if stream else ({}, [1])
        self.wide = bool(re.search(rb'/Subtype\s*/Type0\b', dictionary))
        if self.wide:  # its codes are glyph numbers: without a map nothing says what they are
            self.text, self.sizes = text, self.sizes if text else [2]
            self.widths, self.other = self._cid_widths(objects, dictionary)
            return
        said = re.search(rb'/Encoding\s*/(\w+)', dictionary)
        encoding = _under(objects, dictionary, b'Encoding')
        base = said or re.search(rb'/BaseEncoding\s*/(\w+)', encoding)
        table = {bytes([c]): bytes([c]).decode('mac_roman' if base and base[1] == b'MacRomanEncoding' else 'cp1252', 'ignore') for c in range(32, 256)}
        for run in re.findall(rb'/Differences\s*\[([^\]]*)', encoding):
            code = 0
            for number, name in re.findall(rb'(\d+)|/([^\s/\[\]]+)', run):
                if number:
                    code = int(number)
                elif code < 256:
                    if (told := _glyph(name.decode('latin-1'))) or name == b'.notdef':
                        table[bytes([code])] = told or ''
                    code += 1
        # its codes are one byte, however long the map writes them; what the map leaves out is said by an encoding, when the font has one
        self.text, self.sizes = {**(table if base or encoding or not text else {}), **{code[-1:]: said for code, said in text.items()}}, [1]
        self.widths, self.other = {}, None
        first, listed = re.search(rb'/FirstChar\s+(\d+)', dictionary), re.search(rb'/Widths\s*(?:\[([^\]]*)\]|(\d+)\s+\d+\s+R)', dictionary)
        if first and listed and not re.search(rb'/Subtype\s*/Type3\b', dictionary):
            row = listed[1] if listed[1] is not None else objects.get(int(listed[2]), (b'', None))[0].strip(_WS + b'[]')
            self.widths = {bytes([int(first[1]) + i]): w / 1000 for i, w in enumerate(_numbers(row)[:256]) if int(first[1]) + i < 256}

    @staticmethod
    def _cid_widths(objects, dictionary):
        ref = re.search(rb'/DescendantFonts\s*\[?\s*(\d+)\s+\d+\s+R', dictionary)
        below = objects.get(int(ref[1]), (b'', None))[0] if ref else dictionary
        if (more := re.fullmatch(rb'\s*\[?\s*(\d+)\s+\d+\s+R\s*\]?\s*', below)):  # the array itself in an object of its own
            below = objects.get(int(more[1]), (b'', None))[0]
        other = re.search(rb'/DW\s+(\d+)', below)
        listed = re.search(rb'/W\s*(?:(\d+)\s+\d+\s+R|\[((?:[^\[\]]|\[[^\]]*\])*)\])', below)
        if not re.search(rb'/Encoding\s*/Identity-H\b', dictionary) or not listed:
            return {}, None
        row = objects.get(int(listed[1]), (b'', None))[0].strip(_WS)[1:-1] if listed[1] else listed[2]
        widths, loose = {}, []
        for part in re.findall(rb'\[[^\]]*\]|[-\d.]+', row)[:70000]:
            if part[:1] == b'[':
                start = int(loose.pop()) if loose else 0
                widths.update((c.to_bytes(2, 'big'), w / 1000) for c, w in enumerate(_numbers(part), start) if c < 65536)
                loose = []
            else:
                loose += _numbers(part)
                if len(loose) == 3:
                    widths.update((c.to_bytes(2, 'big'), loose[2] / 1000) for c in range(int(loose[0]), min(int(loose[1]), int(loose[0]) + 5000, 65535) + 1))
                    loose = []
        return widths, int(other[1]) / 1000 if other else 1.0

    def read(self, raw):
        """(the text of a shown string, how wide it is in ems or None when the font doesn't say)."""
        out, i, width = [], 0, 0.0
        while i < len(raw):
            for size in self.sizes:
                code = raw[i:i + size]
                if code in self.text:
                    out.append(self.text[code])
                    break
            else:
                size, code = self.sizes[-1], raw[i:i + self.sizes[-1]]  # a code without text (a ligature's other half, a symbol)
            i += size
            if width is not None:
                one = self.widths.get(code, self.other)
                width = None if one is None else width + one
        return ''.join(out), width


def _numbers(row):
    out = []
    for word in re.findall(rb'-?\d*\.?\d+', row):
        out.append(float(word))
    return out


def _under(objects, dictionary, name):
    """The dictionary under a name, inline or in an object of its own; b'' when there is none."""
    m = re.search(rb'/' + name + rb'\s*(?:(\d{1,10})\s{1,8}\d{1,5}\s{1,8}R|(<<))', dictionary)
    if not m:
        return b''
    if m[1]:
        return objects.get(int(m[1]), (b'', None))[0]
    depth, at = 0, m.start(2)
    for part in re.finditer(rb'<<|>>', dictionary[at:]):
        depth += 1 if part[0] == b'<<' else -1
        if not depth:
            return dictionary[at + 2:at + part.start()]
    return dictionary[at + 2:]


class _Names:
    """What a page's or a form's own names stand for: its fonts and the forms it draws. A name it doesn't have is looked up in what is around it,
    then among all of the file's."""

    def __init__(self, objects):
        self.objects, self.made, self.all, self.kept = objects, {}, None, {}

    def of(self, dictionary, depth=0):
        """({font name: object number}, {form name: object number}) of a page or form, a page's also from the page tree above it."""
        body = _under(self.objects, dictionary, b'Resources')
        found = tuple({n: int(o) for n, o in _NAME_REF.findall(_under(self.objects, body, kind))} for kind in (b'Font', b'XObject'))
        above = re.search(rb'/Parent\s+(\d{1,10})\s{1,8}\d{1,5}\s{1,8}R', dictionary)
        if not body and above and depth < 16 and int(above[1]) in self.objects:
            return self.of(self.objects[int(above[1])][0], depth + 1)
        return found

    def page(self, number):
        if number not in self.kept:
            self.kept[number] = self.of(self.objects[number][0]) if number in self.objects else ({}, {})
        return self.kept[number]

    def font(self, name, fonts):
        number = fonts.get(name)
        if number is None:
            if self.all is None:  # a file whose pages don't say it: the first font of that name
                self.all = {}
                for dictionary, _ in self.objects.values():
                    if b'/Font' in dictionary:
                        for n, o in _NAME_REF.findall(_under(self.objects, dictionary, b'Font')):
                            self.all.setdefault(n, int(o))
            number = self.all.get(name)
        if number not in self.made:
            self.made[number] = _Font(self.objects, self.objects[number][0]) if number in self.objects else PLAIN
        return self.made[number]


def _pages(objects, data):
    """Each page's content streams, in page order (the page tree from the catalog): [(its number, [stream, ...]), ...], a page's
    several streams together. Else every stream that shows text, each as its own page."""
    root = re.search(rb'/Root\s+(\d{1,10})\s{1,8}\d{1,5}\s{1,8}R', data[-4096:]) or re.search(rb'/Root\s+(\d{1,10})\s{1,8}\d{1,5}\s{1,8}R', data)
    order, seen = [], set()

    def walk(number, depth=0):
        if number in seen or number not in objects or depth > 32 or sum(len(page) for _, page in order) > 2000:
            return
        seen.add(number)
        dictionary = objects[number][0]
        kids = re.search(rb'/Kids\s*\[([^\]]*)\]', dictionary)
        if kids and re.search(rb'/Type\s*/Pages\b', dictionary):
            for k in _REF.findall(kids[1]):
                walk(int(k), depth + 1)
            return
        contents = re.search(rb'/Contents\s*(\[[^\]]*\]|\d{1,10}\s{1,8}\d{1,5}\s{1,8}R)', dictionary)
        if contents:
            page = []
            for c in _REF.findall(contents[1]):
                c = int(c)
                if c in objects and objects[c][1] is None:  # an array of streams kept in another object
                    page.extend(int(x) for x in _REF.findall(objects[c][0]))
                else:
                    page.append(c)
            order.append((number, page))

    if root and int(root[1]) in objects:
        pages = re.search(rb'/Pages\s+(\d{1,10})\s{1,8}\d{1,5}\s{1,8}R', objects[int(root[1])][0])
        if pages:
            walk(int(pages[1]))
    pages = [(number, [objects[n][1] for n in page if n in objects and objects[n][1]]) for number, page in order]
    if not any(page for _, page in pages):
        return [(None, [s]) for d, s in objects.values() if s and b'BT' in s and (b'Tj' in s or b'TJ' in s)]
    return pages


def _literal(s, i):
    """A (literal string) from s[i] == '(': (bytes, index after it)."""
    out, depth, i = bytearray(), 1, i + 1
    escapes = {ord('n'): 10, ord('r'): 13, ord('t'): 9, ord('b'): 8, ord('f'): 12}
    while i < len(s):
        c = s[i]
        if c == 0x5c:  # backslash
            i += 1
            if i >= len(s):
                break
            c = s[i]
            if c in escapes:
                out.append(escapes[c])
            elif 0x30 <= c <= 0x37:
                j = i
                while j < len(s) and j < i + 3 and 0x30 <= s[j] <= 0x37:
                    j += 1
                out.append(int(s[i:j], 8) & 0xff)
                i = j
                continue
            elif c in (10, 13):  # a line continuation
                if c == 13 and i + 1 < len(s) and s[i + 1] == 10:
                    i += 1
            else:
                out.append(c)
        elif c == 0x28:
            depth += 1
            out.append(c)
        elif c == 0x29:
            depth -= 1
            if depth == 0:
                return bytes(out), i + 1
            out.append(c)
        else:
            out.append(c)
        i += 1
    return bytes(out), i


def _tokens(s):
    """A content stream's operands and operators: ('s', bytes) strings, ('n', float), ('/', name), ('[',) and (']',), ('op', name)."""
    i, n = 0, len(s)
    while i < n:
        c = s[i]
        if c in _WS:
            i += 1
        elif c == 0x25:  # % comment
            while i < n and s[i] not in b'\r\n':
                i += 1
        elif c == 0x28:
            value, i = _literal(s, i)
            yield ('s', value)
        elif c == 0x3c:
            if s[i + 1:i + 2] == b'<':
                yield ('<<',)
                i += 2
            else:
                j = s.find(b'>', i)
                j = n if j < 0 else j
                yield ('s', _hex(s[i + 1:j]))
                i = j + 1
        elif c == 0x3e:
            i += 2 if s[i + 1:i + 2] == b'>' else 1
        elif c == 0x5b:
            yield ('[',)
            i += 1
        elif c == 0x5d:
            yield (']',)
            i += 1
        elif c == 0x2f:
            j = i + 1
            while j < n and s[j] not in _WS and s[j] not in _DELIM:
                j += 1
            yield ('/', s[i + 1:j])
            i = j
        else:
            j = i
            while j < n and s[j] not in _WS and s[j] not in _DELIM:
                j += 1
            word = s[i:j] or s[i:i + 1]
            i = j if j > i else i + 1
            try:
                yield ('n', float(word))
            except ValueError:
                yield ('op', word)


PLAIN = _Font({}, b'')  # a string in a font the file doesn't give


def _times(a, b):
    """Two PDF matrices (a b c d e f), a applied first."""
    return (a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3], a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3],
            a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5])


class _Spots(list):
    """Where on the page each text is: (its place in the text so far, x, y, size); and where the last one ended, `pen`: (x, y, size), None when its font
    doesn't say."""
    pen, along, gap = None, 0.0, False  # along: how far the texts since the last move came; gap: a move on the line whose size is still to be seen
    page, line, saved, leading = (1, 0, 0, 1, 0, 0), (1, 0, 0, 1, 0, 0), (), 0

    def moved(self, op, n):
        if op == b'q':
            self.saved = (*self.saved[-50:], self.page)
        elif op == b'Q' and self.saved:
            *self.saved, self.page = self.saved
        elif op == b'cm' and len(n) >= 6:
            self.page = _times(n[-6:], self.page)
        elif op == b'BT':
            self.line = (1, 0, 0, 1, 0, 0)
        elif op == b'Tm' and len(n) >= 6:
            self.line = tuple(n[-6:])
        elif op == b'TL' and n:
            self.leading = n[-1]
        elif op in (b'Td', b'TD') and len(n) >= 2:
            self.line = _times((1, 0, 0, 1, n[-2], n[-1]), self.line)
            self.leading = -n[-1] if op == b'TD' else self.leading
        elif op in (b'T*', b"'", b'"'):
            self.line = _times((1, 0, 0, 1, 0, -self.leading), self.line)
        else:
            return
        self.along = 0.0

    def shown(self, at, size):
        m = _times(self.line, self.page)
        self.append((at, m[4], m[5], abs(size * m[3]) or size))

    def between(self, out, size, width):
        """A space before the next text when what lies between is a word's gap, not a moved letter; and where that text ends."""
        m = _times(self.line, self.page)
        x, big = m[4] + self.along * m[0], abs(size * m[0])
        if self.gap:
            if self.pen is None or not big or abs(self.pen[1] - m[5]) > big * .5 or not -.5 * big < x - self.pen[0] < .15 * big:
                out.append(' ')
            self.gap = False
        self.pen = None if width is None or not big else (x + width * big, m[5])
        self.along += (width or 0) * size


def _rows(out, spots):
    """A page's text with what stands on one line, apart, on one line and about as far apart: an empty cell stays a gap, so the
    number after it isn't read as its column's."""
    if not spots:
        return ''.join(out)
    unit, left = sorted(s[3] for s in spots)[len(spots) // 2] / 2, min(s[1] for s in spots)
    text, last = ''.join(out[:spots[0][0]]), None
    for (at, x, y, size), after in zip(spots, [*(s[0] for s in spots[1:]), len(out)]):
        piece = ''.join(out[at:after])
        if last and abs(y - last[1]) < size * .4 and x > last[0]:
            if x - last[2] > size * 1.2:
                text = text.rstrip()
                text += ' ' * max(3, min(300, round((x - left) / unit)) - (len(text) - text.rfind('\n') - 1))
            elif text.endswith('\n'):
                text = text.rstrip() + ' '
        text += piece
        last = x, y, x + len(piece.strip()) * size / 2
    return text


def _show(content, names, here, out, limit, budget, spots, rows=False, depth=0):
    """Append the text a content stream shows to out; False once out holds `limit` characters or the work budget is spent.
    here: its own fonts and forms (_Names.of). spots: where it stands; with rows it takes where each text is."""
    font, operands, array, y = PLAIN, [], None, None
    font_size, shown, apart_by = 10.0, 0, 0.0  # shown: characters of the last string, to tell a word gap from kerning; apart_by: Tc

    def put(raw):
        nonlocal shown
        text, width = font.read(raw)
        if text:
            spots.between(out, font_size, None if width is None else width + apart_by / font_size * len(text))
            out.append(text)
        elif width:
            spots.along += width * font_size
        shown += len(text)

    for tok in _tokens(content):
        budget.tokens -= 1
        if budget.tokens <= 0:
            return False
        kind = tok[0]
        if kind == '[':
            array = []
        elif kind == ']':
            operands.append(('a', array or []))
            array = None
        elif array is not None:
            array.append(tok)
        elif kind != 'op':
            operands.append(tok)
        else:
            op = tok[1]
            spots.moved(op, [o[1] for o in operands if o[0] == 'n'])
            if op == b'Tf' and len(operands) >= 2 and operands[-2][0] == '/':
                font = names.font(operands[-2][1], here[0])
                if operands[-1][0] == 'n' and operands[-1][1] > 0:
                    font_size = operands[-1][1]
            elif op == b'Tc' and operands and operands[-1][0] == 'n':
                apart_by = operands[-1][1]
            elif op in (b'Tj', b"'", b'"') and operands and operands[-1][0] == 's':
                if op != b'Tj':
                    out.append('\n')
                    spots.gap = False
                if rows and font.read(operands[-1][1])[0].strip():
                    spots.shown(len(out), font_size)
                shown = 0
                put(operands[-1][1])
            elif op == b'TJ' and operands and operands[-1][0] == 'a':
                shown = 0
                if rows and any(p[0] == 's' and font.read(p[1])[0].strip() for p in operands[-1][1]):
                    spots.shown(len(out), font_size)
                for part in operands[-1][1]:
                    if part[0] == 's':
                        put(part[1])
                    elif part[0] == 'n':
                        spots.along -= part[1] / 1000 * font_size
                        if part[1] < -180:  # a gap wider than a space: a space
                            out.append(' ')
                            shown = 0
            elif op in (b'Td', b'TD') and len(operands) >= 2 and operands[-1][0] == 'n' and operands[-2][0] == 'n':
                if abs(operands[-1][1]) > 0.01:
                    out.append('\n')
                    spots.gap = False
                elif spots.pen:
                    spots.gap = True
                elif operands[-2][1] > font_size * (0.5 * shown + 0.15):  # further than the last text's width: a gap
                    out.append(' ')
                shown = 0
            elif op == b'T*':
                out.append('\n')
                spots.gap = False
            elif op == b'Tm' and len(operands) >= 6 and operands[-1][0] == 'n':
                if y is not None and abs(operands[-1][1] - y) > 0.01:
                    out.append('\n')
                    spots.gap = False
                else:
                    spots.gap = True
                y = operands[-1][1]
            elif op == b'ET':
                spots.gap = True
            elif op == b'Do' and operands and operands[-1][0] == '/' and depth < FORMS:
                number = here[1].get(operands[-1][1])
                dictionary, drawn = names.objects.get(number, (b'', None))
                if drawn and re.search(rb'/Subtype\s*/Form\b', dictionary):  # a letterhead, a filled-in template: its text is the page's
                    was, own = (spots.page, spots.saved), names.page(number)
                    turned = re.search(rb'/Matrix\s*\[([^\]]*)\]', dictionary)
                    if turned and len(_numbers(turned[1])) == 6:
                        spots.page = _times(_numbers(turned[1]), spots.page)
                    out.append('\n')
                    going = _show(drawn, names, ({**here[0], **own[0]}, own[1]), out, limit, budget, spots, rows, depth + 1)
                    out.append('\n')
                    (spots.page, spots.saved), spots.gap, spots.pen = was, False, None
                    if not going:
                        return False
            operands = []
            if out.chars > limit:
                return False
    return True


def pdf_text(data, limit=TEXT_LIMIT * 2, sep='\n\n', rows=False):
    """The text a PDF shows, in page order, `sep` after each page, or '' (see the module's note). rows: with its tables' columns."""
    if not data.startswith(b'%PDF-'):
        return ''
    key = None
    if re.search(rb'/Encrypt(?:\s|<<)', data):
        try:
            key = _key(data)
        except ImportError:
            pass
        if key is None:
            return ''
    budget = _Budget()
    objects = _objects(data, budget, key)
    names = _Names(objects)
    out = _Out()
    for number, page in _pages(objects, data):
        spots, begins, here = _Spots(), len(out), names.page(number)
        going = all(_show(content, names, here, out, limit, budget, spots, rows) for content in page)
        if rows:
            out[begins:] = [_rows(out[begins:], [(at - begins, *spot) for at, *spot in spots])]
        out.append(sep)
        if not going:
            break
    return ''.join(out)


if __name__ == '__main__':  # apart(): the PDF on stdin, its text on stdout
    try:
        import resource
        resource.setrlimit(resource.RLIMIT_AS, (APART_MEMORY, APART_MEMORY))
        resource.setrlimit(resource.RLIMIT_CPU, (APART_SECONDS, APART_SECONDS))
    except (ImportError, OSError, ValueError):  # Windows has none of this: the time limit alone
        pass
    sys.stdout.buffer.write(_read(sys.stdin.buffer.read(), 'application/pdf', int(sys.argv[1]), sys.argv[2:3] == ['pages'], sys.argv[2:3] == ['rows']).encode())
