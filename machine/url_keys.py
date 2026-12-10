"""Whether a part of an address looks like a key rather than a name, and a part as it reads: one test for the browser
history the extension sends (machine/sources/browser_history.py, extension/sanitize.js tokenLike and decoded, the same
steps) and the addresses the owner's Chrome shows the Machine (machine/browser_control.py shown_url)."""
import re
import unicodedata
import urllib.parse

LAYER = 0  # address parts

SENSITIVE_PATHS = ('login', 'logout', 'signin', 'sign-in', 'signout', 'sign-out', 'oauth', 'oauth2', 'authorize', 'callback',
                   'reset', 'reset-password', 'password', 'passwords', 'verify', 'magic', 'magic-link', 'unsubscribe', '2fa', 'mfa', 'otp',
                   'invite', 'invites', 'invitation', 'invitations', 'confirm', 'confirmation', 'activate', 'activation', 'auth', 'sso', 'saml',
                   'token', 'tokens', 'recover', 'recovery', 'forgot', 'forgot-password')
ORIGIN_ROUTES = ('pay', 'payment', 'payments', 'billing', 'invoice', 'invoices', 'checkout')
# The key rules' version: a change to what token_like finds changes stored visits' keys, so each one adds a version
# here. browser_history drops what it kept under earlier ones and the browsers' backfill refills it (refill); token_like
# keeps the rules of each earlier one (rules=) for a visit's deletion key, made under rules 1 (original_key)
RULES = 2  # 2: base64url keys whole (with their - and _) inside a part, before it is split into words
UUID = re.compile(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}', re.I)


def token_like(part, rules=RULES):
    """A path part or a word that looks like a key, not a name (extension/sanitize.js tokenLike, the same test; rules:
    an earlier version's, RULES)."""
    text = str(part or '')
    if not text:
        return False
    if text.startswith('eyJ') or UUID.fullmatch(text):
        return True
    if len(text) >= 16 and re.search(r'[=+]|%2B|%3D|%2F', text, re.I):
        return True
    if rules >= 2 and any(_opaque(run) for run in re.split(r'[^A-Za-z0-9_-]+', text)):  # a key.pdf too
        return True
    return any(len(p) >= 32 or (len(p) >= 16 and re.search(r'\d', p) and re.search(r'[A-Za-z]', p))
               or (len(p) >= 12 and p.isascii() and p.isdigit())
               or (len(p) >= 12 and re.fullmatch(r'[0-9a-f]+', p, re.I) and re.search(r'\d', p) and re.search(r'[a-f]', p, re.I))
               or (len(p) >= 20 and re.search(r'[a-z]', p) and re.search(r'[A-Z]', p[1:]))
               for p in re.split(r'[-_.~]', text))


def key_like(part, rules=RULES):
    """A path part, a parameter's name or value, or a search word that is a key, as written or as it reads (decoded
    again and again up to unescaped's limit, its case kept: %2D or %252D for a key's -). Every key check goes through
    it (extension/sanitize.js keyLike, the same test)."""
    return token_like(part, rules) or rules >= 2 and token_like(unescaped(part), rules)


def _opaque(text):
    """A base64url key whole (each run of base64url characters in a part), before it is split into words: its - and _ are of its alphabet (extension/sanitize.js
    opaque, the same test). 16 or more of A-Z a-z 0-9 - _, with a - or _, and at least 4 changes of kind inside a word
    (lower to upper, letter to digit and back; upper to lower only after two capitals, not a word's capital): a slug
    (how-to-pick-a-lamp, iphone-15-pro-max, How-To-Pick-A-Lamp) has few or none."""
    if len(text) < 16 or not re.fullmatch(r'[A-Za-z0-9_-]+', text) or not re.search(r'[-_]', text):
        return False
    kind = lambda c: 'u' if c.isupper() else 'l' if c.islower() else 'd' if c.isdigit() else ''
    return sum(1 for i in range(1, len(text)) if kind(text[i - 1]) and kind(text[i]) and kind(text[i - 1]) != kind(text[i])
               and not (kind(text[i - 1]) == 'u' and kind(text[i]) == 'l' and (i < 2 or kind(text[i - 2]) != 'u'))) >= 4


def decoded(part):
    """A path or query part as it reads, lowercased: for matching names (extension/sanitize.js decoded, the same steps).
    A key check takes unescaped's: lowercase hides a mixed-case key."""
    return unescaped(part).lower()


def unescaped(part):
    """A path or query part as it reads, its case kept (extension/sanitize.js unescaped, the same steps)."""
    text = str(part or '')
    for _ in range(3):
        if '%' not in text or not re.fullmatch(r'(?:[^%]|%[0-9A-Fa-f]{2})*', text):
            break
        try:
            text = urllib.parse.unquote(text, errors='strict')
        except UnicodeDecodeError:
            break
    return unicodedata.normalize('NFKC', text)


def words(text):
    return [w for w in re.split(r'[\W_]+', text) if w]


def sensitive_route(path):
    """A path of a sign-in, reset, invite or payment page, where even a short key can look like a name: only its site
    is kept (the browser history's rules, and the addresses the owner's Chrome shows the Machine)."""
    read = [decoded(p) for p in str(path or '').split('/') if p]
    return any(p in SENSITIVE_PATHS for p in read) or any(w in ORIGIN_ROUTES for p in read for w in words(p))
