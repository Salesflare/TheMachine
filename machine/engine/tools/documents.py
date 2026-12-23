"""What `read` gives of a document or a picture. A PDF, Word, Excel or PowerPoint file is read with the app's own reader, in a
process of its own with a limit on its time and memory (file_text.py, attachment_passages.py), and shown in pages like any
text. A picture goes with the answer to a model that can see it there."""
from __future__ import annotations

import base64
import io

import attachment_passages
import file_text
from machine.engine.route import reads_pictures
from machine.engine.tools import file_work

LAYER = 3
PDF_CHARS = 400_000  # of a PDF's text; of an Office file the reader keeps FILE_CHARS
PICTURE = 3_700_000  # bytes: Anthropic takes 5 MB of base64 for one
PICTURES = 15_000_000  # bytes of all pictures of one run: they go along with each of its model calls
APIS = ('responses', 'messages')  # the ways that take a picture in a tool's answer; `chatgpt` was never tried
NAMES = {'pdf': 'PDF', 'word': 'Word file', 'sheet': 'workbook', 'slides': 'presentation'}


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
    if len(data) > PICTURE:
        raise ValueError(f'{full} is a picture of {len(data) / 1e6:.1f} MB, and read shows them up to {PICTURE / 1e6:.1f} MB. Tell the owner so in your result; don\'t guess what is in it.')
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
    """The pictures the owner added to what started this run (chat_files.for_run), as the engine takes them."""
    return [f"data:{one['mimeType']};base64,{one['content']}" for one in request.get('attachments') or ()]


def fit(request):
    """Whether every provider takes them as they are."""
    return all(len(one['content']) * 3 // 4 <= PICTURE for one in request.get('attachments') or ())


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
