"""A sign-in code a run was given (machine/app/live_reads.py): it goes into the browser and nowhere else. Any other tool gets GONE in
its place, and so does everything that is kept or said of the run."""
from __future__ import annotations

import re

LAYER = 0
GONE = '[not kept]'


def note(run, code):
    given = getattr(run, 'codes', None) or set()
    run.codes = given | {re.sub(r'[ -]', '', str(code))}


def clean(run, value):
    """The same value without the codes this run was given, however they are spaced."""
    given = getattr(run, 'codes', None)
    if not given:
        return value
    said = re.compile('|'.join(r'(?<![A-Za-z0-9])' + r'[ -]?'.join(map(re.escape, code)) + r'(?![A-Za-z0-9])' for code in sorted(given, key=len, reverse=True)), re.I)
    return _clean(said, value)


def _clean(said, value):
    if isinstance(value, dict):
        return {k: _clean(said, v) for k, v in value.items()}
    if isinstance(value, list):
        return [_clean(said, v) for v in value]
    if isinstance(value, int) and not isinstance(value, bool):
        return GONE if said.fullmatch(str(value)) else value
    return said.sub(GONE, value) if isinstance(value, str) else value
