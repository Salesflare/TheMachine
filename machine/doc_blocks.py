"""A document's text as blocks (headings, paragraphs, a sheet's rows): what its reader keeps with it and the search splits
into passages (machine/search/passages.py)."""
from __future__ import annotations

import re

LAYER = 0  # text in, blocks out (a leaf)

DOC_CHARS = 120_000   # of one document's text: about 30k tokens, some 130 parts
HEADING = re.compile(r'^(#{1,6})\s+(.+?)\s*#*$')


def text_blocks(text):
    """Blocks of a plain or markdown text: its pages ('\\f' between them, from a PDF), its headings ('# ...') and its
    paragraphs."""
    text = str(text or '')
    pages = text.split('\f')
    out = []
    for n, part in enumerate(pages, 1):
        page = n if len(pages) > 1 else None
        para = []
        for line in part.split('\n'):
            found = HEADING.match(line.strip())
            if found or not line.strip():
                if para:
                    out.append({'text': ' '.join(para), **({'page': page} if page else {})})
                    para = []
                if found:
                    out.append({'text': found[2], 'heading': len(found[1]), **({'page': page} if page else {})})
                continue
            para.append(' '.join(line.split()))
        if para:
            out.append({'text': ' '.join(para), **({'page': page} if page else {})})
    return out


def csv_blocks(text, tab=None, first_row=1):
    """Blocks of a sheet's rows (CSV): one a row, its range and the header row (the first) as its context."""
    import csv  # noqa: PLC0415
    import io  # noqa: PLC0415
    rows = list(csv.reader(io.StringIO(str(text or ''))))
    header = ' | '.join(c.strip() for c in rows[0] if c.strip()) if rows else ''
    out = []
    for n, row in enumerate(rows, first_row):
        cells = [' '.join(str(c).split()) for c in row]
        if not any(cells):
            continue
        out.append({'text': ' | '.join(cells), 'row': n, 'cols': max(len(cells), 1), 'tab': tab, 'header': header if n > first_row else ''})
    return out
