"""The draft a to-do's run is writing, while it writes: read from the pieces of its save as the model puts them down (`writing`
lines, engine/src/run.rs and claude_program.py), for the to-do and its chat to show. In memory only, never logged and never
kept: what counts is what was saved. A model that gives a call in one piece just shows nothing until then."""
import json
import re

from machine.engine import checks, codes

LAYER = 3
MOST = 400_000  # characters of one call that are looked at
CUT = re.compile(r'(?<!\\)((?:\\\\)*)\\(?:u[0-9a-fA-F]{0,3})?\Z')  # an escape that isn't whole yet
HALF = re.compile(r'(?<!\\)((?:\\\\)*)\\u[dD][89abAB][0-9a-fA-F]{2}\Z')  # the first half of an emoji
WORD = re.compile(r'[^\s,\]}]*')


class Over(Exception):
    """The text ends in the middle of this value: what there is of it, or nothing."""


def so_far(text):
    """The value a JSON text that may stop anywhere has given up to there, and whether it is whole; (None, False) for no JSON."""
    try:
        return _value(text, _space(text, 0))[0], True
    except Over as over:
        return (over.args[0] if over.args else None), False
    except (ValueError, RecursionError):
        return None, False


def _space(text, at):
    while at < len(text) and text[at] in ' \t\r\n':
        at += 1
    if at == len(text):
        raise Over()
    return at


def _value(text, at):
    if text[at] == '"':
        return _words(text, at)
    if text[at] in '{[':
        return _group(text, at)
    end = WORD.match(text, at).end()
    if end == len(text):
        raise Over()  # a number or a true that may go on
    return json.loads(text[at:end]), end


def _words(text, at):
    try:
        return json.decoder.scanstring(text, at + 1, False)
    except ValueError:
        if re.compile(r'(?:[^"\\]|\\.)*"', re.S).match(text, at + 1):
            raise  # it ends, and is no JSON
    rest = HALF.sub(r'\1', CUT.sub(r'\1', text[at + 1:]))
    raise Over(json.loads(f'"{rest}"', strict=False))


def _group(text, at):
    named, end = (True, '}') if text[at] == '{' else (False, ']')
    found, at = {} if named else [], at + 1
    try:
        while True:
            at = _space(text, at)
            if text[at] == end:
                return found, at + 1
            if text[at] == ',':
                at = _space(text, at + 1)
            key = None
            if named:
                try:
                    key, at = _words(text, at) if text[at] == '"' else _no()
                except Over:
                    raise Over() from None  # half a name says nothing
                at = _space(text, at)
                at = _space(text, at + 1) if text[at] == ':' else _no()
            try:
                one, at = _value(text, at)
            except Over as over:
                if over.args:
                    found.update({key: over.args[0]}) if named else found.append(over.args[0])
                raise Over() from None
            found.update({key: one}) if named else found.append(one)
    except Over:
        raise Over(found) from None


def _no():
    raise ValueError


class Writing:
    """What one run is writing. `hear` is called on the one reader of all runs, so it only takes the piece."""

    def __init__(self):
        self.pieces, self.long, self.shown, self.read = [], 0, '', (None, '', False)

    def hear(self, said):
        if said.get('new'):
            self.shown = self.draft()[0]
            self.pieces, self.long = [], 0
        elif self.long < MOST:
            self.pieces.append(str(said.get('text') or ''))
            self.long += len(self.pieces[-1])

    def call(self):
        """The call that is being put down right now, as far as it goes; None when there is none."""
        said, whole = so_far(''.join(self.pieces)) if self.pieces else (None, True)
        return None if whole else said

    def over(self):
        self.pieces, self.long, self.shown, self.read = [], 0, '', (None, '', False)

    def draft(self, run=None):
        """(the first message of what it is saving, as far as it is written; whether it is being written right now). One that is
        written anew takes the place of the one before when it is as long or whole, so what is on the page never shrinks away."""
        pieces = self.pieces
        many = len(pieces)
        if self.read[0] != (id(pieces), many):
            said, whole = so_far(''.join(pieces[:many])) if many else (None, True)
            action, args = checks.of(said) if isinstance(said, dict) else (None, {})
            drafts = checks.drafts(args) if action in (None, 'prepare') else []
            self.read = ((id(pieces), many), drafts[0][1].strip() if drafts else '', whole)
        _, text, whole = self.read
        if text and not whole and len(text) < len(self.shown) or not text:
            text, writes = self.shown, bool(text)
        else:
            writes = not whole
        return codes.clean(run, text), writes
