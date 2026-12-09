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
UUID = re.compile(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}', re.I)


def token_like(part):
    """A path part or a word that looks like a key, not a name (extension/sanitize.js tokenLike, the same test)."""
    text = str(part or '')
    if not text:
        return False
    if text.startswith('eyJ') or UUID.fullmatch(text):
        return True
    if len(text) >= 16 and re.search(r'[=+]|%2B|%3D|%2F', text, re.I):
        return True
    return any(len(p) >= 32 or (len(p) >= 16 and re.search(r'\d', p) and re.search(r'[A-Za-z]', p))
               or (len(p) >= 12 and p.isascii() and p.isdigit())
               or (len(p) >= 12 and re.fullmatch(r'[0-9a-f]+', p, re.I) and re.search(r'\d', p) and re.search(r'[a-f]', p, re.I))
               or (len(p) >= 20 and re.search(r'[a-z]', p) and re.search(r'[A-Z]', p[1:]))
               for p in re.split(r'[-_.~]', text))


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
