"""Whether a part of an address looks like a key rather than a name, and a part as it reads: one test for the browser
history the extension sends (machine/sources/browser_history.py, extension/sanitize.js tokenLike and decoded, the same
steps) and the addresses the owner's Chrome shows the Machine (machine/browser_control.py shown_url)."""
import re
import unicodedata
import urllib.parse

LAYER = 0  # address parts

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
    """A path or query part as it reads (extension/sanitize.js decoded, the same steps)."""
    text = str(part or '')
    for _ in range(3):
        if '%' not in text or not re.fullmatch(r'(?:[^%]|%[0-9A-Fa-f]{2})*', text):
            break
        try:
            text = urllib.parse.unquote(text, errors='strict')
        except UnicodeDecodeError:
            break
    return unicodedata.normalize('NFKC', text).lower()
