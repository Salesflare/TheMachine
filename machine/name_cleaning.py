"""Text without anything personal (strip) and the names this Machine knows, which it takes out (known_names): for the learnings
for The Machine team, the topics asked in Help and a log line that is shown or sent (scrub_log)."""
from __future__ import annotations

import functools
import re

LAYER = 0  # text and the Graph's names in, plain text out (a leaf)

LOG_MAX = 1200
EMAIL = re.compile(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+')
URL = re.compile(r'(?i)\b(?:https?://|www\.)\S+|\b[\w-]+(?:\.[\w-]+)*\.(?:com|org|net|io|ai|be|nl|de|fr|uk|eu|co|app|dev|computer)\b(?:/\S*)?')
HANDLE = re.compile(r'(?<![\w@])@[A-Za-z0-9_]{2,}')
PHONE = re.compile(r'\+?\d[\d ()./-]{6,}\d')
DATE = re.compile(r'\b\d{4}-\d{2}-\d{2}(?:[T ][\d:.+Z-]+)?\b|\b\d{1,2}[/.]\d{1,2}[/.]\d{2,4}\b')
MONEY = re.compile(r'(?i)(?:[$€£¥]\s?\d[\d.,]*|\b\d[\d.,]*\s?(?:eur|usd|gbp|euro|euros|dollars?)\b)')
LONG_NUMBER = re.compile(r'\b\d{4,}\b')
PATTERNS = ((EMAIL, 'an address', 'address'), (URL, 'a link', 'link'), (HANDLE, 'someone', 'handle'), (DATE, 'a date', 'date'),
            (MONEY, 'an amount', 'amount'), (PHONE, 'a number', 'number'), (LONG_NUMBER, 'a number', 'number'))
# What The Machine itself works with stays: a learning about WhatsApp or Gmail is about the product, not a person.
PRODUCTS = {'google', 'gmail', 'calendar', 'microsoft', 'outlook', 'teams', 'slack', 'whatsapp', 'linkedin', 'telegram', 'signal', 'imessage', 'zoom', 'stripe',
            'github', 'intercom', 'trello', 'shortcut', 'linear', 'ticktick', 'todoist', 'granola', 'fireflies', 'salesflare', 'x', 'twitter', 'android', 'iphone', 'apple', 'claude', 'chatgpt',
            'openai', 'anthropic', 'codex', 'openclaw', 'the machine', 'rss', 'drive', 'docs', 'sheets', 'peppol'}
# Plain words a learning and its use cases are written in, never taken for a name (an account called owner@ or info@)
GENERIC = {'owner', 'customer', 'customers', 'colleague', 'client', 'supplier', 'partner', 'team', 'someone', 'user', 'admin', 'info',
           'sales', 'support', 'hello', 'contact', 'office', 'billing', 'invoices', 'accounts', 'work', 'home'}
PLACEHOLDER = {'person': 'someone', 'org': 'a company', 'project': 'a project', 'account': 'an account'}


def known_names(db, config=None):
    """Every name this Machine knows, as (name, kind): its graph's people, organizations and projects, and its own
    accounts. People also by their first and last names, so "Sam" goes as well as "Sam Lee"."""
    found, products = {}, set(PRODUCTS)
    try:
        import onboarding
        products |= {str(v).lower() for v in onboarding.SERVICES.values()} | {str(k).lower() for k in onboarding.SERVICES}
    except Exception:
        pass

    def add(name, kind):
        name = ' '.join(str(name or '').split())
        if len(name) >= 3 and not EMAIL.fullmatch(name) and any(c.isalpha() for c in name) and name.lower() not in products and name.lower() not in GENERIC:
            found.setdefault(name, kind)

    try:
        for kind, name in db.execute("SELECT kind,name FROM graph_nodes WHERE kind IN ('person','org','project')"):
            add(name, kind)
            if kind == 'person':
                for part in str(name).split():
                    if part[:1].isupper():
                        add(part.strip('.,()'), kind)
    except Exception:
        pass  # no graph yet
    try:
        for (name,) in db.execute('SELECT name FROM graph_names'):
            add(name, 'person')
    except Exception:
        pass
    for account in (config or {}).get('accounts') or []:
        if isinstance(account, dict):
            add(account.get('display_name'), 'account')
            local = str(account.get('email') or '').split('@')[0]
            if '.' in local or len(local) >= 4:
                add(local, 'account')
            domain = str(account.get('email') or '').partition('@')[2].split('.')[0]
            if domain and domain not in ('gmail', 'outlook', 'hotmail', 'icloud', 'yahoo', 'proton', 'protonmail', 'live', 'me'):
                add(domain, 'org')
    return sorted(found.items(), key=lambda n: -len(n[0]))


def _name_pattern(name):
    """A name as a whole word: a longer name in any case; a single word with its capital (so a person called Will
    doesn't take "will" out of every learning), or in any case when it is long or not a plain word, like a handle."""
    words = name.split()
    body = r'\s+'.join(re.escape(w) for w in words)
    if len(words) > 1:
        return re.compile(r'(?i)(?<!\w)' + body + r'(?!\w)')
    if name[:1].isupper():
        return re.compile(r'(?<!\w)' + body + r'(?!\w)')
    return re.compile(r'(?i)(?<!\w)' + body + r'(?!\w)') if not name.isalpha() or len(name) >= 5 else None


class _Fold(dict):
    """A character as the regex engine compares it ignoring case: its lowercase, and one of the lowercase letters that
    share an uppercase (i and dotless i, s and long s, ...): a name's word can only match where its fold is in the text's."""
    def __missing__(self, char):
        low = _sre.unicode_tolower(char)
        self[char] = rep = min((low, *_EXTRA_CASES.get(low, ())))
        return rep


try:
    import _sre
    from re._casefix import _EXTRA_CASES
    _FOLD = _Fold()
except ImportError:  # another Python: no quick check, every name's pattern runs as before
    _FOLD = None


@functools.lru_cache(maxsize=1 << 16)
def _name_word(name):
    """A word of the name it can't match without, folded ('' when there is no such quick check)."""
    words = name.split()
    return max((w.translate(_FOLD) for w in words), key=len) if words and _FOLD is not None else ''


@functools.lru_cache(maxsize=1 << 16)
def _cached_pattern(name):
    """Compiled once per name, and only for a name whose word is in the text. A Graph has tens of thousands of names,
    past re's own cache, so a save compiled them all again for every text (some 20 s of CPU a run)."""
    return _name_pattern(name)


_WORDS = (None, [], [])  # the last names list strip saw, a copy of it and its words: one save strips many texts


def _words_of(names):
    """(the names as a list, each one's word): worked out once for the same unchanged list of names. One tuple swapped
    whole, so a thread never reads one list's names with another's words."""
    global _WORDS
    seen = _WORDS
    if seen[0] is not names or seen[1] != names:
        listed = list(names)
        seen = _WORDS = (names, listed, [_name_word(name) for name, _ in listed])
    return seen[1], seen[2]


def strip(text, names=()):
    """(text without anything personal, what was taken out: ['name', 'address', ...])."""
    out, taken = ' '.join(str(text or '').split()), []
    for pattern, replacement, what in PATTERNS:  # addresses and links first, so a name inside one doesn't break it up
        out, n = pattern.subn(replacement, out)
        taken += [what] * n
    names, words = _words_of(names)
    start, found = 0, None
    while found is None or start < len(names):
        folded = out.translate(_FOLD) if _FOLD is not None else ''
        found = [i for i, word in enumerate(words[start:], start) if word in folded]  # most names aren't in the text at all
        start = len(names)
        for i in found:
            name, kind = names[i]
            pattern = _cached_pattern(name)
            if pattern and pattern.search(out):
                out, n = pattern.subn(PLACEHOLDER.get(kind, 'someone'), out)
                taken += ['name'] * n
                start = i + 1  # the text changed: the names after this one look again
                break
    if taken and out[:1].islower() and str(text or '').lstrip()[:1].isupper():
        out = out[:1].upper() + out[1:]
    return out, taken


def scrub_log(text, names=()):
    from machine import scrub  # the support bundle's redaction: tokens, keys, addresses, long hex
    text = scrub.scrub(text)
    out = []
    for line in text.splitlines():
        line, _ = strip(line, names)
        out.append(line)
    return '\n'.join(out)[:LOG_MAX]
