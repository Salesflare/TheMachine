"""People's and organizations' names as messages give them: cleaned to show, folded to compare, and what is no person's
name (a team address, a meeting room). Plain functions: no database, nothing from the Graph, so anything may use them.
machine/graph/core.py hands them out too."""
from __future__ import annotations

import functools
import re
import unicodedata

from machine import folding

LAYER = 0  # names as messages give them: cleaned, compared (a leaf)

FREEMAIL = {'gmail.com', 'googlemail.com', 'hotmail.com', 'hotmail.be', 'outlook.com', 'outlook.be', 'live.com', 'live.be', 'msn.com',
            'yahoo.com', 'yahoo.fr', 'icloud.com', 'me.com', 'mac.com', 'proton.me', 'protonmail.com', 'telenet.be', 'skynet.be',
            'gmx.com', 'gmx.de', 'web.de', 'aol.com', 'pandora.be', 'scarlet.be', 'proximus.be', 'yandex.com', 'zoho.com'}
ROLE = re.compile(r'^(?:info|support|hello|hi|team|sales|billing|admin|office|contact|help|accounts?|finance|jobs|hr|press|legal|security|privacy|feedback)@')
GENERIC_NAMES = {'you', 'linkedin member', 'x conversation', 'linkedin conversation', 'unknown', 'unknown sender', 'unknown caller'}
DOMAIN_NAME = re.compile(r'[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}')  # "HelloTV.nl": a sender's domain, not a person's name
# The apps machine/sources/phone_chats.py reads a chat of from the phone's notifications (app:<key>:<name>), as people read them
PHONE_CHATS = {'messenger': 'Messenger', 'instagram': 'Instagram', 'whatsapp': 'WhatsApp', 'telegram': 'Telegram', 'signal': 'Signal', 'viber': 'Viber', 'line': 'LINE', 'sms': 'Messages'}
SUFFIX = re.compile(r'\s+(?:[|/\-–—•·:@]|via|from|at|for)\s+.*$')
DEGREE = re.compile(r'^(?:[A-Z]{2,6}|Ph\.?D\.?|MSc|BSc|Jr\.?|Sr\.?)$')


def person_name(name):
    """Only the name, without what people or their tools add to it: "Kim Lee (Initech)", "Ann Bell | Acme",
    "Sam at Globex", "(second) Pat Lee", "Doe EXT, Sam" and "Smith, PhD". "Doe, Jane" is
    turned around. Left as it was when nothing that looks like a name is left."""
    return _person_name(str(name or ''))


@functools.lru_cache(maxsize=32768)
def _person_name(name):
    raw = ' '.join(name.replace('"', ' ').split())
    text = re.sub(r'[\(\[\{<][^)\]}>]*[\)\]}>]', ' ', raw)  # (Initech), [Acme], (@handle), <note>
    text = SUFFIX.sub('', ' '.join(text.split()))  # "| Acme", "- Acme", "at Acme", "via LinkedIn"
    text = ''.join(c for c in text if not unicodedata.category(c).startswith('S'))  # emoji and symbols
    text = re.sub(r'\b(?:EXT|Ext|ext|EXTERNAL|External)\b\.?', ' ', text)
    parts = [p.strip() for p in text.split(',')]
    while len(parts) > 1 and (DEGREE.match(parts[-1]) or not parts[-1]):
        parts.pop()  # ", PhD", ", DBA, MPA"
    text = ', '.join(parts)
    if len(parts) == 2:
        before, after = parts
        if before and 1 <= len(after.split()) <= 3 and len(before.split()) <= 3 and not re.search(r'\d', after):
            text = f'{after} {before}'  # "Last, First"
    text = ' '.join(text.strip(' ,;:-–—|/').split())
    return text if re.search(r'[^\W\d_]{2}', text) else raw


HANDLE_NAME = re.compile(r"[a-z][a-z'.-]{0,30}(?: [a-z][a-z'.-]{0,30}){0,2}")  # "razvan", "steven pyck": a chat handle


def most_seen(counts):
    """The names in {name: how often it was seen}, the most seen first; the same count goes by the name itself, so the
    order messages were read in decides nothing."""
    return sorted(counts, key=lambda n: (-counts[n], n))


def shown_name(counts):
    """The name a person goes by, from {name: how often it was seen}: the most seen, except that a lower-case chat
    handle ("razvan", from a Slack profile) gives way to their name as written elsewhere ("Razvan-Ionut Mitrica"),
    the full one when one begins with it. A handle alone stays as it is (incomplete_name: a Fleet may know better);
    handle_shown writes it as a name where it is shown."""
    ranked = most_seen(counts)
    proper = [n for n in ranked if not HANDLE_NAME.fullmatch(n)]
    name = proper[0] if proper else ranked[0]
    first = name.split()[0].casefold() if name.split() else ''
    fuller = [n for n in proper if len(n.split()) > 1 and n.split()[0].split('-')[0].casefold() == first]
    if len(name.split()) == 1 and fuller:
        name = fuller[0]  # "Razvan" from a profile, "Razvan Mitrica" from mail
    return name


def handle_shown(name):
    """A lower-case handle ("razvan") as a name on a chip ("Razvan")."""
    return name.title() if isinstance(name, str) and HANDLE_NAME.fullmatch(name) else name


def address_shown(identifier):
    """A readable name for someone known only by their address: kim.lv@ is "Kim", jane.doe@ is "Jane Doe".
    None for a team address (info@, sales@) or a local part that doesn't read as a name."""
    if not str(identifier or '').startswith('email:') or ROLE.match(identifier[6:]):
        return None
    parts = [p for p in re.split(r'[._-]+', identifier[6:].split('@', 1)[0].split('+', 1)[0]) if p]
    if not parts or not all(re.fullmatch(r'[^\W\d_]+', p) for p in parts) or len(parts[0]) < 2 or len(parts) > 3:
        return None
    words = [parts[0]] + ([parts[-1]] if len(parts) > 1 and len(parts[-1]) >= 3 else [])
    if len(parts) == 1 and not 3 <= len(parts[0]) <= 12:
        return None
    return ' '.join(w[:1].upper() + w[1:].lower() for w in words)


def plain_name(name):
    """Comparable full name: accents, case, punctuation and extra spaces removed; None unless it
    looks like a person's full name (two or more words, no address)."""
    return _plain_name(str(name or ''))


@functools.lru_cache(maxsize=32768)
def _plain_name(name):
    """Once per name: a build compares the same names thousands of times."""
    name = person_name(name)
    if not name or '@' in name or name.casefold() in GENERIC_NAMES or DOMAIN_NAME.fullmatch(name):
        return None
    words = folding.letters(name)
    return ' '.join(words) if len(words) >= 2 and all(len(w) > 1 for w in words[:2]) else None


def name_words(name, identifier=None):
    """Folded words of a person's name; for an address with no name, of its local part when that reads as a full name
    (jane.doe@ → jane doe). Empty when there is no name."""
    name = person_name(name) if name else ''
    if name and '@' not in name and not DOMAIN_NAME.fullmatch(name) and name.casefold() not in GENERIC_NAMES and name != shown_id(identifier or '', {}):
        return folding.letters(name)
    if identifier and identifier.startswith('email:'):
        local = identifier[6:].split('@', 1)[0]
        parts = re.split(r'[._-]', local.casefold())
        if len(parts) >= 2 and all(re.fullmatch(r'[a-z]{2,}', p) for p in parts) and not ROLE.match(local + '@'):
            return parts
    return []


def shown_id(identifier, x_names):
    space, _, value = identifier.partition(':')
    return {'email': value, 'wa': '+' + value if value.isdigit() else 'WhatsApp', 'tg': 'Telegram', 'slack': 'Slack', 'li': 'LinkedIn',
            'x': '@' + x_names[identifier] if x_names.get(identifier) else 'X', 'gh': 'GitHub ' + value, 'app': PHONE_CHATS.get(value.partition(':')[0], identifier)}.get(space, identifier)


def incomplete_name(name):
    """A name from the messages that is only part of one: a single word ("sam"), all lower case, or an address."""
    name = str(name or '').strip()
    return not name or '@' in name or plain_name(name) is None or name == name.lower()


# A meeting room by its address or its name on the invite, for one an outside organization's calendar booked (Google and
# Outlook flag their own rooms as resources, another organization's room comes as a plain guest): "boardroom@",
# "falconheavy_room@", "Room 2.14", "Falcon Heavy Meeting Room", "Vergaderzaal Noord". Rooms on Google Workspace use
# addresses at resource.calendar.google.com.
ROOM_ADDRESS = re.compile(r'(?:^|[._+-])(?:rooms?|(?:meeting|conference|conf|board|huddle)[._-]?rooms?|vergader(?:zaal|ruimte|lokaal)|'
                          r'(?:besprechungs|konferenz|sitzungs)raum)(?:[._+-]|\d|@)|@(?:[\w-]+\.)*resource\.calendar\.google\.com$', re.I)
ROOM_NAME = re.compile(r'\b(?:meeting|conference|conf|board|huddle)[\s-]*rooms?\b|^\s*rooms?\s+\S|\brooms?\s*[\d.]+\s*$|\bvergader(?:zaal|ruimte|lokaal)\b|'
                       r'\bsalle\s+de\s+(?:r[ée]union|conf[ée]rence)s?\b|\bsala\s+(?:de\s+)?(?:reuni[oó]n(?:es)?|reuni[ãa]o|riunioni|conferencias?)\b|'
                       r'\b(?:besprechungs|konferenz|sitzungs)raum\b', re.I)


def room_like(address, name=None):
    """Whether an invite's guest is a meeting room by its address or name (see ROOM_ADDRESS): never a person."""
    address = str(address or '').strip().lower()
    return bool(('@' in address and ROOM_ADDRESS.search(address)) or (name and '@' not in str(name) and ROOM_NAME.search(str(name))))


def folded_words(text):
    return ' '.join(folding.words(text))


def named_org(name):
    """The id of an organization known only by its name, or '' when the name has no letter or digit."""
    words = folding.ascii_words(name)
    return 'org:named:' + '-'.join(words)[:80] if words else ''
