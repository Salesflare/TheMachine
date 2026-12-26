"""Message text on its way to an AI: marked as untrusted (untrusted, unmarked), kept back when it holds a one-time code or
sign-in link (has_code), a meeting's passcode out of it (readable). Plain functions of the text; machine/ai_access.py hands them
out too."""
import re

from machine import journal_scrub

LAYER = 0  # text rules: a leaf

# A one-time code or sign-in link in a message never goes out: the rule the chat sources apply when they store one
# (assistant.whatsapp_event and the like), applied to every message an AI or a family question reads, mail too
SECURITY_CODE = re.compile(r'(?i)verification code|security code|login code|sign-in code|one.time (?:code|password)|\bOTP\b|'
                           r'verificatiecode|password reset|reset your password|magic link|sign-in link|login link')


def has_code(title, body='', meta=None):
    """Whether a message carries a one-time code or sign-in link: its source said so when it stored it, its subject or
    text names one (SECURITY_CODE), or holds one as the journal's scrubber finds them in any language it knows (never a
    zip, order or promo code: journal_scrub.has_code). Then its subject stays out with its text, as a code is often in
    it. The one check for every message a connected AI or a family question reads."""
    text = f"{title or ''}\n{body or ''}"
    return bool((meta or {}).get('security_code_omitted')) or bool(SECURITY_CODE.search(text)) or journal_scrub.has_code(text)


def readable(text):
    """A message's subject or text as an AI may read it when it holds no one-time code (has_code): a meeting's
    passcode next to its Meeting ID or link replaced, the invite otherwise as written."""
    return journal_scrub.without_meeting_passcodes(text)


_MARKER = re.compile(r'<(\s*(?:/\s*)?untrusted)', re.I)


def untrusted(text, source):
    """Text that came from other people, or was written from what they sent, marked as such for the AI: inside
    <untrusted source="..."> and </untrusted>. A marker in the text itself is escaped, so it can't close the block or
    open one of its own. source is one of ours (a channel, messages, team, web), never taken from the text."""
    text = str(text or '')
    if not text:
        return text
    return f'<untrusted source="{source}">' + _MARKER.sub(r'&lt;\1', text) + '</untrusted>'


_MARKED = re.compile(r'<untrusted source="[a-z_.-]*">(.*?)</untrusted>', re.S)
_ESCAPED = re.compile(r'&lt;(\s*(?:/\s*)?untrusted)', re.I)


def unmarked(text):
    """untrusted's text back as it was, for the owner's own eyes or ears (Siri, machine/app/siri.py), never a model."""
    return _MARKED.sub(lambda m: _ESCAPED.sub(r'<\1', m.group(1)), str(text or ''))
