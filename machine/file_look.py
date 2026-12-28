"""Looking in the text of a file that is longer than what a model gets of it (machine/owner_tools.py, look_in_file): the lines
that have the words it asks for, and for a table its number columns added up over them, which a model can't do by itself."""
import csv
from decimal import Decimal
import re

LAYER = 0  # text in, text out

CELL = ' | '        # between two cells of a table's row (table, attachment_passages.sheet_blocks)
SHEET = 'Sheet: '   # the line before each sheet of a workbook
CHARS = 10_000      # of what one look gives back
CENTS = re.compile(r'\d[.,]\d{1,2}$')
NUMBER = re.compile(r'-?\d+(\.\d+)?')
MONEY = re.compile(r'^(?:[€$£¥]|EUR|USD|GBP)\s*|(?<!\s)\s*(?:[€$£¥]|EUR|USD|GBP)$')


def table(text):
    """A CSV's rows as lines with CELL between the cells; the text itself when it is no table."""
    head = text.lstrip().split('\n', 1)[0]
    mark = max(',;\t', key=head.count)
    if not head.count(mark):
        return text
    try:
        return '\n'.join(CELL.join(' '.join(c.split()) for c in row) for row in csv.reader(text.splitlines(), delimiter=mark) if any(row))
    except csv.Error:
        return text


def numbers(cells):
    """A column's cells as numbers, however its thousands and cents are written: {place: Decimal}, or None when it has other
    words, or when 1.234 could be either."""
    cells = {n: MONEY.sub('', c).replace(' ', '').replace('\xa0', '').replace("'", '') for n, c in cells.items() if c}
    ends = {c[-2 if c[-2] in '.,' else -3] for c in cells.values() if CENTS.search(c)}
    if len(ends) > 1:
        return None
    if not ends and any(re.search(r'[.,]\d{3}$', c) for c in cells.values()):
        marks = {m for c in cells.values() for m in c if m in '.,'}
        if len(marks) > 1 or marks == {'.'}:
            return None  # no cents anywhere: 1,234 is a thousand, 1.234 may be a weight
    cents = ends.pop() if ends else '.'
    out = {n: c.replace(',' if cents == '.' else '.', '').replace(cents, '.') for n, c in cells.items()}
    return {n: Decimal(c) for n, c in out.items()} if out and all(NUMBER.fullmatch(c) for c in out.values()) else None


def look(text, words):
    """What the lines with all of these words say (all lines without words), a table's sheet by sheet with its first row and
    its sums. In running text, where a word may be bent, part of a word counts, and the lines around it come along."""
    words = [' '.join(str(w).split()).casefold() for w in words if str(w).strip()]
    lines = text.split('\n')
    if sum(CELL in line for line in lines) * 2 < len(lines):
        return prose([line for line in lines if line.strip()], words)
    whole = [re.compile(r'(?<!\w)' + re.escape(w) + r'(?!\w)') for w in words]
    parts, name = [], ''
    for line in lines:
        if line.startswith(SHEET):
            name = line
        elif CELL in line:
            if not parts or parts[-1][0] != name:
                parts.append((name, line, []))
            else:
                parts[-1][2].append(line)
    found = [(name, head, rows, [r for r in rows if all(w.search(r.casefold()) for w in whole)]) for name, head, rows in parts]
    found = [f for f in found if f[3]]
    return '\n\n'.join(sheet(*f, CHARS // len(found)) for f in found) or 'No line has all of these words.'


def sheet(name, head, rows, got, room):
    lines = [*([name] if name else []), f'{len(got)} of {len(rows)} rows:', head]
    sums, columns = [], [c.strip() for c in head.split('|')]
    cells = [[c.strip() for c in r.split('|')] for r in got]
    for n, column in enumerate(columns):
        there = numbers({i: c[n] for i, c in enumerate(cells) if n < len(c)}) if len(got) > 1 else None
        if there and column:
            low, high = min(there, key=there.get), max(there, key=there.get)
            sums.append(f'{column}: sum {sum(there.values())}, lowest {there[low]} in ({got[low][:200]}), highest {there[high]} in ({got[high][:200]})')
    sums = [f'Worked out over these {len(got)} rows (a total row among them counts too):', *sums][:9] if sums else []
    room -= sum(map(len, [*lines, *sums]))
    for k, row in enumerate(got):
        room -= len(row) + 1
        if room < 0:
            lines.append(f'({len(got) - k} more rows not shown)')
            break
        lines.append(row)
    return '\n'.join([*lines, *sums])


def prose(lines, words):
    if not words:
        return 'Say which words to look for.'
    score = {n: sum(w in line.casefold() for w in words) for n, line in enumerate(lines)}
    out, taken, room = [], set(), CHARS
    for n in sorted((n for n in score if score[n]), key=lambda n: -score[n]):
        around = [k for k in range(max(0, n - 1), min(len(lines), n + 2)) if k not in taken]
        room -= sum(len(lines[k]) + 1 for k in around)
        if room < 0:
            break
        taken.update(around)
    for n in sorted(taken):
        if out and n - 1 not in taken:
            out.append('…')
        out.append(lines[n])
    return '\n'.join(out) or 'None of these words are in it.'
