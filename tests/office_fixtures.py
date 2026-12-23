"""Small made-up Office files for tests and evals: a workbook, a deck and a Word file, built as their zip packages are,
with only the parts a reader needs (machine/search/attachment_passages.py)."""
import io
import zipfile
from xml.sax.saxutils import escape

S = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
PKG = 'http://schemas.openxmlformats.org/package/2006/relationships'
P = 'http://schemas.openxmlformats.org/presentationml/2006/main'
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'


def _zip(parts):
    out = io.BytesIO()
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as package:
        for name, text in parts.items():
            package.writestr(name, text)
    return out.getvalue()


def _col(n):
    out = ''
    while n:
        n, r = divmod(n - 1, 26)
        out = chr(65 + r) + out
    return out


def workbook(sheets):
    """sheets: {name: [row, ...]}, a row a list of cells (str or number). Strings go in the shared strings, the first
    of each sheet's rows inline, so both ways are read."""
    shared, index = [], {}
    names = list(sheets)
    parts = {
        'xl/workbook.xml': f'<workbook xmlns="{S}" xmlns:r="{R}"><sheets>' + ''.join(
            f'<sheet name="{escape(n)}" sheetId="{i}" r:id="rId{i}"/>' for i, n in enumerate(names, 1)) + '</sheets></workbook>',
        'xl/_rels/workbook.xml.rels': f'<Relationships xmlns="{PKG}">' + ''.join(
            f'<Relationship Id="rId{i}" Type="{R}/worksheet" Target="worksheets/sheet{i}.xml"/>' for i in range(1, len(names) + 1))
        + '</Relationships>'}
    for i, name in enumerate(names, 1):
        rows = []
        for r, row in enumerate(sheets[name], 1):
            cells = []
            for c, value in enumerate(row, 1):
                ref = f'{_col(c)}{r}'
                if value in ('', None):
                    continue
                if isinstance(value, (int, float)):
                    cells.append(f'<c r="{ref}"><v>{value}</v></c>')
                elif r == 1:
                    cells.append(f'<c r="{ref}" t="inlineStr"><is><t>{escape(value)}</t></is></c>')
                else:
                    if value not in index:
                        index[value] = len(shared)
                        shared.append(value)
                    cells.append(f'<c r="{ref}" t="s"><v>{index[value]}</v></c>')
            rows.append(f'<row r="{r}">{"".join(cells)}</row>')
        parts[f'xl/worksheets/sheet{i}.xml'] = f'<worksheet xmlns="{S}"><sheetData>{"".join(rows)}</sheetData></worksheet>'
    parts['xl/sharedStrings.xml'] = f'<sst xmlns="{S}">' + ''.join(f'<si><t>{escape(s)}</t></si>' for s in shared) + '</sst>'
    return _zip(parts)


def deck(slides):
    """slides: [[paragraph, ...], ...], the first paragraph of each its title."""
    parts = {
        'ppt/presentation.xml': f'<p:presentation xmlns:p="{P}" xmlns:r="{R}"><p:sldIdLst>' + ''.join(
            f'<p:sldId id="{255 + i}" r:id="rId{i}"/>' for i in range(1, len(slides) + 1)) + '</p:sldIdLst></p:presentation>',
        'ppt/_rels/presentation.xml.rels': f'<Relationships xmlns="{PKG}">' + ''.join(
            f'<Relationship Id="rId{i}" Type="{R}/slide" Target="slides/slide{i}.xml"/>' for i in range(1, len(slides) + 1))
        + '</Relationships>'}
    for i, paras in enumerate(slides, 1):
        body = ''.join(f'<a:p><a:r><a:t>{escape(p)}</a:t></a:r></a:p>' for p in paras)
        parts[f'ppt/slides/slide{i}.xml'] = (f'<p:sld xmlns:p="{P}" xmlns:a="{A}"><p:cSld><p:spTree><p:sp><p:txBody>{body}'
                                             '</p:txBody></p:sp></p:spTree></p:cSld></p:sld>')
    return _zip(parts)


def word(paragraphs):
    """paragraphs: [(style or '', text)], a style like Heading1."""
    body = ''.join((f'<w:p><w:pPr><w:pStyle w:val="{style}"/></w:pPr>' if style else '<w:p>') + f'<w:r><w:t>{escape(text)}</w:t></w:r></w:p>'
                   for style, text in paragraphs)
    return _zip({'word/document.xml': f'<w:document xmlns:w="{W}"><w:body>{body}</w:body></w:document>'})
