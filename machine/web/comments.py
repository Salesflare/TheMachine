"""The dashboard's scripts and styles without their comments, as they're sent (serving.py dashboard_files): the comments
are for whoever reads the source, and were a quarter of what a phone downloaded before To-dos showed.

A scanner, not a search for comment marks: it walks strings, templates (with the code inside their ${}) and regular
expressions as such, so a // or /* in one of those stays. Every line keeps its number, so an error report's line is the
line in the file as assembled. A notice (a license, a copyright, /*! ...) and the @include, @lazy and @eager marks stay.

When it isn't sure (a / it can't place, a string or bracket that doesn't close), the whole file goes out as it was.
tests/test_served_comments.mjs parses every served script with Node's own parser and checks that the program is the
same as the source's, and that no file of ours falls back."""
import functools
import logging
import re

LOG = logging.getLogger(__name__)
KEPT = re.compile(r'^/[*/]!|@(?:include|lazy|eager|license|licence|preserve)\b|copyright|SPDX-|^//[#@] source', re.I)
CODE = re.compile(r'''['"`/(){}\[\]]''')
STRING = re.compile(r"""'(?:[^'\\\n]|\\[\s\S])*'|"(?:[^"\\\n]|\\[\s\S])*\"""")
TEMPLATE = re.compile(r'(?:[^`\\$]|\\[\s\S]|\$(?!\{))*(`|\$\{)')
REGEX = re.compile(r'/(?:[^/\\\[\n]|\\[^\n]|\[(?:[^\]\\\n]|\\[^\n])*\])+/\w*')
WORD = re.compile(r'(\.?)\s*([\w$]+)$')
BEFORE_REGEX = frozenset('return typeof case in of do else void delete new throw instanceof await yield'.split())
CONDITION = frozenset(('if', 'while', 'for', 'with'))
PAIRS = {')': '(', ']': '[', '}': '{'}
STYLE = re.compile(r'''/\*|['"]|url\(\s*(?!['"\s])[^)]*\)''', re.I)
ELEMENT = re.compile(r'<(script|style)\b([^>]*)>(.*?)</\1>', re.S)


class Unsure(ValueError):
    """The scanner can't tell what a piece of the file is."""


def _code_end(text, at):
    """`at`, back over the space before it."""
    while at and text[at - 1].isspace():
        at -= 1
    return at


def _last_word(text, end):
    """(the word that ends at `end`, or '', whether it is a name after a dot)."""
    found = WORD.search(text, max(0, end - 40), end)
    return (found[2], bool(found[1])) if found else ('', False)


def _starts_regex(text, end, opened):
    """Whether a / after text[:end] (no space or comment at its end) starts a regular expression rather than divides.
    opened: where the bracket that the last one closed was opened."""
    last = text[end - 1:end]
    if not last or last in '(,=:[!&|?{;<>~^%*':
        return True
    if last == ')':  # (a+b)/2, or if(a)/b/.test(c)
        word, member = _last_word(text, _code_end(text, opened))
        return word in CONDITION and not member
    if last in '\'"`].':
        return False
    if last.isalnum() or last in '_$':
        word, member = _last_word(text, end)
        return word in BEFORE_REGEX and not member
    if last in '+-' and text[end - 2:end] != last * 2:
        return True
    raise Unsure(f'a / after {last!r}')  # } (a block or an object?), ++, --


def script_comments(text):
    """[(start, end)] of the comments in JavaScript `text`. Raises Unsure."""
    out, stack, i, code_end, opened = [], [], 0, 0, 0
    # code_end: where the code before the last comments ends
    while found := CODE.search(text, i):
        at, c = found.start(), found[0]
        if c in '([{':
            stack.append((c, at))
            i = at + 1
        elif c in ')]}' and stack and stack[-1][0] == PAIRS[c]:
            opened = stack.pop()[1]
            i = at + 1
        elif c == '/' and text.startswith(('//', '/*'), at):
            end = text.find('\n', at) if text[at + 1] == '/' else text.find('*/', at + 2) + 2
            if end < 0 and text[at + 1] == '/':
                end = len(text)
            if end < at + 2:
                raise Unsure('a comment that does not close')
            before = _code_end(text, at)
            if not out or before > out[-1][1]:  # else it follows another comment
                code_end = before
            out.append((at, end))
            i = end
        elif c == '/':
            end = _code_end(text, at)
            if out and out[-1][1] >= end:  # only comments between the code and this /
                end = code_end
            if _starts_regex(text, end, opened):
                literal = REGEX.match(text, at)
                if not literal:
                    raise Unsure('a regular expression that does not close')
                i = literal.end()
            else:
                i = at + 1
        elif c in '\'"':
            literal = STRING.match(text, at)
            if not literal:
                raise Unsure('a string that does not close')
            i = literal.end()
        elif c == '`' or stack and (c, stack[-1][0]) == ('}', '${'):
            if c == '}':
                stack.pop()
            part = TEMPLATE.match(text, at + 1)
            if not part:
                raise Unsure('a template that does not close')
            if part[1] == '${':
                stack.append(('${', at))
            i = part.end()
        else:
            raise Unsure(f'a {c} with nothing to close')
    if stack:
        raise Unsure(f'a {stack[-1][0]} that does not close')
    return out


def style_comments(text):
    """[(start, end)] of the comments in CSS `text`. Raises Unsure."""
    out, i = [], 0
    while found := STYLE.search(text, i):
        at = found.start()
        if found[0] == '/*':
            i = text.find('*/', at + 2) + 2
            if i < 2:
                raise Unsure('a comment that does not close')
            out.append((at, i))
        elif found[0] in '\'"':
            literal = STRING.match(text, at)
            if not literal:
                raise Unsure('a string that does not close')
            i = literal.end()
        else:
            i = found.end()
    return out


def without_comments(text, kind):
    """`text` ('js' or 'css') with its comments taken out and every line still on its number. Raises Unsure."""
    out, last = [], 0
    for start, end in (script_comments if kind == 'js' else style_comments)(text):
        if KEPT.search(text[start:end]):
            continue
        before, lines = text[last:start], text.count('\n', start, end)
        apart = text[start - 1:start].isspace() or text[end:end + 1].isspace() or start == 0 or end == len(text)
        if kind == 'css' and not apart and text[start - 1] not in '{};' and text[end] not in '{};':
            continue  # .a/**/.b: without it, or with a space, this could be another selector
        if lines or text[end:end + 1] in ('', '\n'):
            before, between = before.rstrip(' \t'), '\n' * lines
        else:
            between = '' if apart or kind == 'css' else ' '
        out += [before, between]
        last = end
    return ''.join(out) + text[last:]


@functools.lru_cache(maxsize=8)
def cleaned(name, text):
    """clean(), kept: for the small files read on every request (sw.js)."""
    return clean(name, text)


def clean(name, text):
    """A dashboard file's text (dashboard_parts.assemble_split) without its comments: a .js or .css part, or the scripts
    and styles inside markup. As it was when the scanner isn't sure of it."""
    kind = name.rsplit('.', 1)[-1]
    try:
        if kind in ('js', 'css'):
            return without_comments(text, kind)
        if kind != 'html':
            return text
        return ELEMENT.sub(lambda m: m[0] if 'type=' in m[2] else
                           f'<{m[1]}{m[2]}>' + without_comments(m[3], 'js' if m[1] == 'script' else 'css') + f'</{m[1]}>', text)
    except Unsure as error:
        LOG.warning('%s is sent with its comments: %s', name, error)
        return text
