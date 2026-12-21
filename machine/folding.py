"""Names and words compared without case or accents, with the letters of every script: "Café" is "cafe", "РОМАШКА" is
"ромашка", "さくら商事" stays itself. Folding to ASCII instead made every name in another script the same empty one."""
from __future__ import annotations

import re
import unicodedata

LAYER = 0

# The marks that are accents or vowel points (Latin, Greek, Cyrillic; Hebrew; Arabic): a name is the same without them.
# Marks that spell another sound (Japanese voicing, Indic and Thai vowels) stay.
ACCENTS = re.compile('[\u0300-\u036f\u0591-\u05bd\u05bf-\u05c7\u0610-\u061a\u064b-\u065f\u0670]')
LETTERS = str.maketrans({'ø': 'o', 'æ': 'ae', 'œ': 'oe', 'ł': 'l', 'đ': 'd', 'ð': 'd', 'þ': 'th', 'ı': 'i'})  # Latin letters no accent comes off


def fold(text):
    text = str(text or '')
    if text.isascii():
        return text.casefold()
    return unicodedata.normalize('NFC', ACCENTS.sub('', unicodedata.normalize('NFKD', text))).casefold().translate(LETTERS)


def words(text):
    """The words and numbers of a text, folded."""
    return re.findall(r'\w+', fold(text))


def latin(text):
    """Whether every letter in a text is a Latin one."""
    return all(not c.isalpha() or c < '\u0250' or '\u1e00' <= c <= '\u1eff' for c in unicodedata.normalize('NFKC', str(text or '')))


def ascii_words(text):
    """words() as they were before other scripts counted, for what is kept under them: a Latin name's stay as they are
    (Ørsted: rsted), any other's are its own."""
    found = ascii_only(text)
    return found if found and latin(text) else words(text)


def ascii_only(text):
    """The words of a text with every letter outside ASCII left out."""
    return re.findall(r'\w+', unicodedata.normalize('NFKD', str(text or '')).encode('ascii', 'ignore').decode().casefold())


def letters(name):
    """The words of a person's name, letters only: a Latin one's as they always were (what is kept is found by them)."""
    if latin(name):
        return re.findall('[a-z]+', unicodedata.normalize('NFKD', str(name or '')).encode('ascii', 'ignore').decode().casefold())
    return re.findall(r'[^\W\d_]+', fold(name))
