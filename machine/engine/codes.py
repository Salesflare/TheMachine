"""A sign-in code a site mailed the owner (machine/app/live_reads.py). The model never gets it: it types PLACE, and the browser puts the code there,
only in a field of the site it is for (tools/browser.py coded). Should the code show up anyway (a page that repeats it, the mail itself),
it is blanked in what tools give back, in what other tools get, and in everything that is kept or said of the run."""
from __future__ import annotations

import re

LAYER = 0
GONE = '[not kept]'
PLACE = 'SIGN_IN_CODE'
_PLACE = re.compile(PLACE + r'(?:\[(\d{1,2})\])?')


def plain(code):
    """As it is typed: "482-913" is 482913, and the letter before "G-123456" is only on the mail."""
    return re.sub(r'[ -]', '', re.sub(r'^[A-Za-z]-', '', str(code).strip()))


def note(run, code):
    run.codes = (getattr(run, 'codes', None) or set()) | {plain(code)}


def put(text, code):
    """The text with the code where PLACE stands; PLACE[2] is its second sign, for a page with a box for each."""
    return _PLACE.sub(lambda m: code if m[1] is None else code[int(m[1]) - 1:int(m[1])], text)


def clean(run, value, instead=GONE):
    """The same value without the codes this run was given, however they are spaced."""
    given = getattr(run, 'codes', None)
    if not given:
        return value
    said = re.compile('|'.join(r'(?<![A-Za-z0-9])(?:[A-Za-z]-)?' + r'[ -]?'.join(map(re.escape, code)) + r'(?![A-Za-z0-9])' for code in sorted(given, key=len, reverse=True)), re.I)
    return _clean(said, value, instead)


def _clean(said, value, instead):
    if isinstance(value, dict):
        return {_clean(said, k, instead): _clean(said, v, instead) for k, v in value.items()}
    if isinstance(value, list):
        return [_clean(said, v, instead) for v in value]
    if isinstance(value, int) and not isinstance(value, bool):
        return instead if said.fullmatch(str(value)) else value
    return said.sub(instead, value) if isinstance(value, str) else value
