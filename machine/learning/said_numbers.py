"""Whether the numbers a note gives are in the owner's words it is from, also when those spell them ("elf uur" and 11, "half zeven" and
6:30). The words for numbers come from Unicode CLDR (number_words.json, written by scripts/number_words.py), never from a list of our own."""
from __future__ import annotations

import functools
import json
import re
from pathlib import Path

NUMBER = re.compile(r"(?<![A-Za-z\d])\d+(?:[.,]\d+)*")
YEAR = re.compile(r'(?:19|20)\d\d')
CLOCK = re.compile(r'(?<![\d.,])([01]?\d|2[0-4])(?:(?::|\s?h\s?|\.(?=\d\d\s?(?:am|pm|a\.m|p\.m|uhr|uur)))([0-5]\d))?(?:\s?([ap])\.?m\b\.?)?(?![\d%€$£])', re.I)
UNSPACED = re.compile(r'[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]')  # written without spaces, or with endings on the number itself


@functools.lru_cache(maxsize=1)
def _words():
    """({a word or a few, as written: its numbers}, the most words in one, the same for scripts without spaces)."""
    spaced, unspaced = {}, {}
    for n, said in json.loads(Path(__file__).with_name('number_words.json').read_text(encoding='utf-8'))['words'].items():
        for word in said.split('|'):
            (unspaced if UNSPACED.search(word) else spaced).setdefault(word, set()).add(n)
    return spaced, max(len(w.split()) for w in spaced), unspaced


def digits(text):
    """The numbers in a text written in digits (a year aside, and one that is part of a name: "the U8")."""
    return {_plain(n) for n in NUMBER.findall(str(text or '').translate(_WIDE)) if not YEAR.fullmatch(n)}


_WIDE = {0xFF10 + n: str(n) for n in range(10)}  # full-width digits


def _plain(number):
    """1,000 and 1.000 are 1000, as 3.50 and 3,50 are 3.5: three digits after a mark are thousands, in every language."""
    whole = re.sub(r'[.,](?=\d{3}(?!\d))', '', number).replace(',', '.')
    return whole.rstrip('0').rstrip('.') if '.' in whole else whole


def spelled(text):
    """The numbers a text spells, in any of the languages: a word that is one in some language counts. Of "vierentwintig" only 24."""
    spaced, longest, unspaced = _words()
    text, out = str(text or '').casefold(), set()
    tokens, at = re.findall(r"[^\W\d_]+", text), 0
    while at < len(tokens):
        for size in range(min(longest, len(tokens) - at), 0, -1):
            found = spaced.get(' '.join(tokens[at:at + size]))
            if found:
                out |= found
                at += size - 1
                break
        at += 1
    for run in re.findall(UNSPACED.pattern + '+', text):
        at = 0
        while at < len(run):
            size = next((s for s in range(min(8, len(run) - at), 0, -1) if run[at:at + s] in unspaced), 0)
            out |= unspaced.get(run[at:at + size], set()) if size else set()
            at += size or 1
    return out


def _on_the_clock(match, hours):
    """A time in a note is one the quote can mean: the same hour, 12 hours on or back ("7" and 19:00), or, past the hour, the hour
    before the one said ("half zeven" is 6:30, "Viertel vor acht" 7:45), which languages differ in and no data here says."""
    hour, minutes, half = int(match[1]), int(match[2] or 0), match[3]
    if not match[2] and not half:
        return False  # a plain number, no time
    return any((hour - h) % 12 == 0 or minutes >= 15 and minutes % 5 == 0 and (hour - h + 1) % 12 == 0 for h in hours)


def held(text, quote, english):
    """Whether every number in the note is one its quote gives, in digits or words. True, False, or None when it can't tell: a quote
    in a language without number words here, or in a script where a syllable can be a number by chance. english: the quote is."""
    said, words = digits(quote), spelled(quote)
    hours = {int(n) for n in said | words if n.isdigit() and int(n) <= 24} | {int(m[1]) for m in CLOCK.finditer(str(quote or ''))}
    left = CLOCK.sub(lambda m: ' ' if _on_the_clock(m, hours) else m[0], str(text or ''))
    if not digits(left) - said - words:
        return True
    if english or said or words - {'1'} and not UNSPACED.search(str(quote)):
        return False  # it has numbers of its own, or would have been read: these are others
    return None
