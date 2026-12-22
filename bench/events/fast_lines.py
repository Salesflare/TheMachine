"""An HTML mail's lines (machine/mail_quotes.py _Lines.read), read in one loop. Ordinary markup only: anything else goes to
_Lines itself, so the result is always what _Lines gives. read(value, mail) -> (lines, kinds, starts, whether it was fast)."""
import html
import re

from machine import mail_quotes as mq

NAME = r'[a-zA-Z][a-zA-Z0-9:_.-]*'
VALUE = r'''"[^"]*"|'[^']*'|[^\s"'<>=`/&]+(?=[ \t\r\n>]|\Z)'''
ATTRIBUTE = re.compile(rf'''([a-zA-Z_:][a-zA-Z0-9:_.-]*)(?:[ \t\r\n]*=[ \t\r\n]*({VALUE}))?''')
# one piece of markup: a start tag, an end tag, a plain comment or a doctype
TAG = re.compile(rf'''<(?:({NAME})((?:[ \t\r\n]+[a-zA-Z_:][a-zA-Z0-9:_.-]*(?:[ \t\r\n]*=[ \t\r\n]*(?:{VALUE}))?)*+)[ \t\r\n]*(/?)>'''
                 rf'''|/({NAME})[ \t\r\n]*>|!--(?!-?>)[^-]*+(?:-(?!-)[^-]*+)*+-->|![dD][oO][cC][tT][yY][pP][eE][ \t\r\n][^<>\[]*>)''')
HOLDS = re.compile(r'(?i)\b(?:id|class)[ \t\r\n]*=')
END = {'script': re.compile(r'(?i)</script[ \t\r\n]*>'), 'style': re.compile(r'(?i)</style[ \t\r\n]*>')}
VOID, REST_IDS, QUOTE_CLASSES, LINE = mq.VOID, mq.REST_IDS, mq.QUOTE_CLASSES, mq.LINE
X = re.compile(r'^(?:x_)+')


class Odd(Exception):
    pass


def attributes(text):
    return [(m[1].lower(), html.unescape(m[2][1:-1] if m[2][0] in '"\'' else m[2]) if m[2] else None) for m in ATTRIBUTE.finditer(text)]


def container(tag, attrs):
    attrs = {k: str(v or '') for k, v in attrs}
    if X.sub('', attrs.get('id', '').casefold()) in REST_IDS:
        return 'rest'
    classes = {X.sub('', c) for c in attrs.get('class', '').casefold().split()}
    if tag == 'blockquote':
        return 'cite' if attrs.get('type', '').casefold() == 'cite' or 'cite' in attrs or classes & QUOTE_CLASSES else 'plain'
    return 'cite' if 'yahoo_quoted' in classes else 'around' if 'gmail_quote' in classes else None


def ordinary(value, mail):
    blocks = mq.BLOCKS if mail else mq.MESSAGE_BLOCKS
    opened, inside, tags, ids, at = [], (), {}, 0, None
    kinds, starts = {}, {}
    written = space = 0
    after_block = False
    line = {'text': '', 'in': (), 'at': None, 'soft': False, 'space': False}
    lines = [line]
    pos, end, match, find, margins = 0, len(value), TAG.match, value.find, {}
    while pos < end:
        lt = find('<', pos)
        if lt < 0:
            lt = end
        if lt > pos:
            data = value[pos:lt]
            if '&' in data:
                if lt == end:
                    raise Odd  # the parser holds back what may be half a character reference
                data = html.unescape(data)
            where = pos
            for n, part in enumerate(LINE.split(data)):
                if n:
                    line = {'text': '', 'in': inside, 'at': None, 'soft': False, 'space': False}
                    lines.append(line)
                if part and not part.isspace():
                    if after_block and line['at'] is not None:
                        line = {'text': '', 'in': inside, 'at': None, 'soft': False, 'space': False}
                        lines.append(line)
                    if line['at'] is None:
                        line['at'] = where if at is None else at
                        line['space'] = space == 2
                    written += 1
                    space, after_block, at = 0, False, None
                line['text'] += part
                where += len(part) + 1
            if lt == end:
                break
        m = match(value, lt)
        if m is None:
            raise Odd
        pos = m.end()
        name, rest, closed, ending = m.groups()
        if name:
            tag = name.lower()
            if at is None and tag != 'img':
                at = lt
            if tag in END:
                over = END[tag].search(value, pos)
                if closed or over is None:
                    raise Odd
                pos = over.end()  # its text is hidden, its end tag leaves `at`
                continue
            quote_block = mail and tag == 'blockquote'
            found = None
            if mail and (quote_block or rest and HOLDS.search(rest)):
                kind = container(tag, attributes(rest))
                if kind and len(inside) < mq.NESTED and ids < mq.CONTAINERS:
                    ids += 1
                    found = ids
                    kinds[ids], starts[ids] = kind, lt
            before_quote = not inside and (found or quote_block)
            block = tag in blocks or quote_block
            top = bottom = False
            if tag == 'p':
                if rest not in margins:
                    margins[rest] = mq._paragraph_margins(attributes(rest))
                top, bottom = margins[rest]
            if tag not in VOID:
                opened.append((tag, found, (written, bottom) if block else None))
                tags[tag] = tags.get(tag, 0) + 1
                if found:
                    inside += (found,)
            if tag == 'img':
                at = None
            if top or before_quote:
                space = 2
            if tag == 'br':
                space = min(2, max(space, after_block) + 1)
            elif tag in ('img', 'hr', 'table'):
                written += 1
            if block or tag == 'br' or found:
                line = {'text': '', 'in': inside, 'at': None, 'soft': not block and tag != 'br', 'space': False}
                lines.append(line)
            if not closed:
                continue
            ending = tag
        elif ending:
            ending = ending.lower()
            if ending in END:
                continue
        else:
            continue
        if tags.get(ending):
            i = len(opened) - 1
            while opened[i][0] != ending:
                i -= 1
            gone = opened[i:]
            del opened[i:]
            closing, left = False, []
            for tag, q, block in gone:
                tags[tag] -= 1
                if block is not None:
                    after_block = True
                    if block[0] == written or block[1]:
                        space = 2
                if q:
                    closing = True
                    if kinds[q] == 'rest':
                        left.append(q)
            for q in left:
                opened.append(('#rest', q, None))
                tags['#rest'] = tags.get('#rest', 0) + 1
            if closing:
                inside = tuple(q for _, q, _ in opened if q)
                line = {'text': '', 'in': inside, 'at': None, 'soft': True, 'space': False}
                lines.append(line)
        at = None
    return lines, kinds, starts


def read(value, mail=True):
    try:
        return *ordinary(value, mail), True
    except Odd:
        reader = mq._Lines(mail=mail)
        return reader.read(value), reader.kinds, reader.starts, False
