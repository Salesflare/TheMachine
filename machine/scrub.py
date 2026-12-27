"""Text with anything that looks like a secret or an address taken out: for the support bundle, the error reports, the learnings
for The Machine team and the sign-in service's own errors."""
import re

LAYER = 0  # text in, text without secrets out (a leaf)

PATTERNS = [
    (re.compile(r'(?i)\b(bearer|basic)\s+[A-Za-z0-9._~+/=-]{8,}'), r'\1 <redacted>'),
    (re.compile(r'\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]*'), '<jwt>'),
    (re.compile(r'\b\d{6,12}:[A-Za-z0-9_-]{30,}\b'), '<bot-token>'),
    (re.compile(r'\b(sk|pk|rk)-[A-Za-z0-9_-]{16,}'), '<api-key>'),
    (re.compile(r'\b(gh[pousr]_[A-Za-z0-9]{20,}|xox[abprs]-[A-Za-z0-9-]{10,}|ya29\.[A-Za-z0-9_-]{20,}|1//[A-Za-z0-9_-]{20,})'), '<token>'),
    (re.compile(r'(?i)([?&](?:key|token|code|secret|sig|signature|access_token|k)=)[^&\s"\']+'), r'\1<redacted>'),
    (re.compile(r'(?i)(#k=)[^\s"\']+'), r'\1<redacted>'),
    (re.compile(r'\b[0-9a-f]{32,}\b', re.I), '<hex>'),
    (re.compile(r'(?<![/\w.-])[A-Za-z0-9+_-]{40,}={0,2}'), '<secret>'),
    (re.compile(r'[\w.+-]+@[\w-]+(\.[\w-]+)+'), '<email>'),
    (re.compile(r'(?i)((?:token|secret|password|passphrase|api[_-]?key)\s*[=:]\s*)\S+'), r'\1<redacted>'),
]
HOME = re.compile(r'(?<![\w.])(/home/|/Users/|[A-Za-z]:\\Users\\)[^/\\\s"\']+')  # a home folder is often a person's name


def scrub(text):
    """Text with anything that looks like a secret or an address taken out."""
    text = str(text or '')
    for pattern, replacement in PATTERNS:
        text = pattern.sub(replacement, text)
    return text
