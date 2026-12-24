"""What `read` gives of a document or a picture. A PDF, Word, Excel or PowerPoint file is read with the app's own reader, in a
process of its own with a limit on its time and memory (machine/file_text.py, machine/search/attachment_passages.py), and shown in pages like any
text. A picture goes with the answer to a model that can see it there."""
from __future__ import annotations

import base64
import io
import subprocess
import threading

from machine.search import attachment_passages
from machine import file_text
from machine.engine import host
from machine.engine.route import reads_pictures
from machine.engine.tools import file_work

LAYER = 3
PDF_CHARS = 400_000  # of a PDF's text; of an Office file the reader keeps FILE_CHARS
PICTURE = 3_700_000  # bytes: Anthropic takes 5 MB of base64 for one
SIDE = 8000  # pixels: Anthropic refuses a picture wider or higher (a screenshot of a whole page can be)
PICTURES = 15_000_000  # bytes of all pictures of one run: they go along with each of its model calls
APIS = ('responses', 'messages', 'chatgpt', 'claude')  # the ways that take a picture in a tool's answer
SMALLER = 30  # seconds for making one picture smaller
NAMES = {'pdf': 'PDF', 'word': 'Word file', 'sheet': 'workbook', 'slides': 'presentation'}


_one = threading.Lock()  # one picture at a time is made smaller: a large one takes some 200 MB while it is


class Seen(str):
    """An answer with a picture beside its words."""
    image = None


def show(run, full, found, first, count, cursor):
    data = base64.b64decode(found['data'])
    if found['kind'] in NAMES:
        text = _text(full, found['kind'], data)
        return file_work.page(io.BytesIO(text.encode()), full, first, count, cursor)
    return _picture(run, full, found['kind'], data)


def _picture(run, full, kind, data):
    if not sees(run.config, getattr(run, 'way', None)):
        raise ValueError(f'{full} is a picture ({kind}), and this model can\'t be shown one here. Tell the owner so in your result; don\'t guess what is in it.')
    if len(data) > PICTURE or max(sides(data) or (0,)) > SIDE:
        data = smaller(run.config, data)
        if not data:
            raise ValueError(f'{full} is too big a picture for read, and it could not be made smaller. Tell the owner so in your result; don\'t guess what is in it.')
    run.pictures = getattr(run, 'pictures', 0) + len(data)
    if run.pictures > PICTURES:
        raise ValueError(f'This run has looked at {PICTURES // 1_000_000} MB of pictures, the most it can. Go on with what they showed.')
    said = Seen(f'The picture {full} ({kind}) is with this answer.')
    said.image = data
    return said


def sees(config, way):
    """Whether the model of this route is known to read pictures, and gets them in a tool's answer."""
    return bool(way) and way.api in APIS and reads_pictures(config, way)


def attached(request):
    """The pictures the owner added to what started this run (chat_files.for_run), as the engine takes them, and the names of
    those no provider takes as they are."""
    given = request.get('attachments') or ()
    return [f"data:{one['mimeType']};base64,{one['content']}" for one in given if fits(one)], [one['fileName'] for one in given if not fits(one)]


def fitted(config, request):
    """Whether every picture that came with a start can be shown; one too big for a provider is made smaller first, in its place."""
    for one in request.get('attachments') or ():
        if not fits(one) and (made := smaller(config, base64.b64decode(one['content']))):
            one.update(content=base64.b64encode(made).decode(), mimeType='image/jpeg')
    return all(map(fits, request.get('attachments') or ()))


def smaller(config, data):
    """The picture as a JPEG every provider takes, made by the engine's program in a process of its own (engine/src/picture.rs).
    None: it is damaged or too large for that, or this engine is from before it could."""
    try:
        with _one:
            made = subprocess.run([str(host.program(config)), 'smaller', str(PICTURE)], input=data, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, env={}, timeout=SMALLER).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    return made if made.startswith(b'\xff\xd8\xff') and len(made) <= PICTURE else None


def fits(one):
    data = base64.b64decode(one['content'])
    return len(data) <= PICTURE and max(sides(data) or (SIDE + 1,)) <= SIDE


def sides(data):
    """A picture's width and height, from its first bytes. None: not found there."""
    number = lambda at, size, order: int.from_bytes(data[at:at + size], order)  # noqa: E731
    if data.startswith(b'\x89PNG') and data[12:16] == b'IHDR':
        return number(16, 4, 'big'), number(20, 4, 'big')
    if data.startswith(b'GIF8') and len(data) >= 10:
        return number(6, 2, 'little'), number(8, 2, 'little')
    if data.startswith(b'RIFF') and data[8:12] == b'WEBP' and len(data) >= 30:
        if data[12:16] == b'VP8X':
            return number(24, 3, 'little') + 1, number(27, 3, 'little') + 1
        if data[12:16] == b'VP8L':
            both = number(21, 4, 'little')
            return (both & 0x3fff) + 1, (both >> 14 & 0x3fff) + 1
        return number(26, 2, 'little') & 0x3fff, number(28, 2, 'little') & 0x3fff
    at = 2
    while data.startswith(b'\xff\xd8') and at + 9 <= len(data) and data[at] == 0xff:
        mark = data[at + 1]
        if 0xc0 <= mark <= 0xcf and mark not in (0xc4, 0xc8, 0xcc):  # the frame's own header
            return number(at + 7, 2, 'big'), number(at + 5, 2, 'big')
        at += 1 if mark == 0xff else 2 + number(at + 2, 2, 'big')
    return None


def url(data):
    """A picture as the engine takes it."""
    kind = next((name for mark, name in file_work.IMAGES.items() if data.startswith(mark)), 'jpeg')
    return f'data:image/{kind};base64,{base64.b64encode(data).decode()}'


def _text(full, kind, data):
    if kind == 'pdf':
        text = file_text.apart(data, PDF_CHARS, pages=True)
        cut = len(text) >= PDF_CHARS
        parts = [f'[Page {n}]\n{part}' for n, part in enumerate(text.split('\f'), 1)] if text.strip() else []
    else:
        blocks = attachment_passages.file_blocks('x' + next(end for end, name in file_work.OFFICE.items() if name == kind), data)
        cut = _cut(blocks)
        parts, place = [], None
        for block in blocks:
            here = f'[Sheet {block["tab"]}]' if 'tab' in block else f'[Slide {block["slide"]}]' if 'slide' in block else None
            if here != place:
                parts.append(here)
                place = here
            parts.append(f'{block["row"]}: {block["text"]}' if 'row' in block else block['text'])
    if not parts:
        raise ValueError(f'No text could be read from {full} ({NAMES[kind]}, {len(data)} bytes): it is a scan or has only pictures, or it is locked or damaged. '
                         'Tell the owner so in your result; don\'t guess what is in it.')
    return '\n'.join(parts) + ('\n[This file may go on: read stops here in a file this long.]' if cut else '')


def _cut(blocks):
    """Whether the reader may have left something out: it stops at these and doesn't say so."""
    rows = {}
    for block in blocks:
        rows[block.get('tab')] = rows.get(block.get('tab'), 0) + 1
    return (sum(len(b['text']) for b in blocks) > attachment_passages.FILE_CHARS * 0.8 or any(tab and n >= attachment_passages.SHEET_ROWS for tab, n in rows.items())
            or len([tab for tab in rows if tab]) >= attachment_passages.SHEETS or any(b.get('cols', 0) >= attachment_passages.COLS for b in blocks)
            or any(b.get('slide', 0) >= attachment_passages.SLIDES for b in blocks))
