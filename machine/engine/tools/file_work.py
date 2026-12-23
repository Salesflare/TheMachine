"""What read, ls, write and edit do with a file, without the app's own modules: files.py calls it, or starts it as a small
program outside the app for a path only that sees as commands do (/tmp). `act` returns the text the model gets, or, of a
document or a picture, {'kind', 'data'} with its bytes in base64 (documents.py reads them, in the app); a ValueError's
words go to the model."""
import base64
import contextlib
import json
import os
import re
import secrets
import stat
import sys
from pathlib import Path

LAYER = 0
LINES, BYTES, NAMES = 2000, 50_000, 500
EDITED = 20 << 20  # bytes: a bigger file is not one to edit by its text
WHOLE = 10_000_000  # bytes of a document or a picture that is taken whole
OFFICE = {'.docx': 'word', '.docm': 'word', '.xlsx': 'sheet', '.xlsm': 'sheet', '.pptx': 'slides', '.pptm': 'slides'}
IMAGES = {b'\x89PNG': 'png', b'\xff\xd8\xff': 'jpeg', b'GIF8': 'gif', b'RIFF': 'webp'}


def act(name, full, params):
    try:
        if name == 'ls':
            return _ls(full, params.get('after'))
        if name == 'write':
            return _write(full, params.get('content'))
        if name == 'edit':
            return _edit(full, params)
        return _read(full, *asked(params))
    except FileNotFoundError:
        raise ValueError(_missing(full)) from None
    except OSError as problem:
        raise ValueError(f'{full}: {problem.strerror or type(problem).__name__}.') from None


def asked(params):
    """Which part to read: (first line, how many, bytes to skip in the first)."""
    return _number(params, 'offset', 1), min(_number(params, 'limit', LINES), LINES), _number(params, 'cursor', 0)


def _number(params, key, usual):
    value = params.get(key)
    if value is None:
        return usual
    if isinstance(value, bool) or not isinstance(value, int) or value < min(usual, 1):
        raise ValueError(f'{key} is a whole number from {min(usual, 1)}.')
    return value


def _missing(full):
    folder = Path(full).parent
    while not folder.is_dir() and folder != folder.parent:
        folder = folder.parent
    return f'There is no {full}. The nearest folder that exists is {folder}: list it with ls.'


def _read(full, first, count, cursor):
    kind = os.stat(full).st_mode
    if stat.S_ISDIR(kind):
        raise ValueError(f'{full} is a folder: list it with ls.')
    if not stat.S_ISREG(kind):
        raise ValueError(f'{full} is not an ordinary file, so it is not read.')
    with open(full, 'rb') as file:
        head = file.read(8192)
        file.seek(0)
        if kind := _kind(full, head):
            if os.path.getsize(full) > WHOLE:
                raise ValueError(f'{full} is over {WHOLE // 1_000_000} MB: too big for read.')
            return {'kind': kind, 'data': base64.b64encode(file.read(WHOLE)).decode()}
        if b'\0' in head:
            raise ValueError(f'{full} is not text or a kind of file read can open, {os.path.getsize(full)} bytes.')
        return page(file, full, first, count, cursor)


def _kind(full, head):
    """'pdf', 'word', 'sheet', 'slides' or a picture's type, by its first bytes; None for anything else."""
    if head.startswith(b'%PDF-'):
        return 'pdf'
    if head.startswith(b'PK\x03\x04'):
        return OFFICE.get(os.path.splitext(full)[1].lower())
    kind = next((name for mark, name in IMAGES.items() if head.startswith(mark)), None)
    return None if kind == 'webp' and head[8:12] != b'WEBP' else kind


def page(file, full, first, count, cursor):
    """The lines asked for, as many as fit, and how to go on."""
    for skipped in range(1, first):
        if not _skip_line(file):
            raise ValueError(f'{full} has {skipped - 1} lines; offset {first} is past its end.')
    file.seek(cursor, os.SEEK_CUR)
    kept, left, line = [], BYTES, first
    while line < first + count:
        part = file.readline(left + 1)
        if not part:
            return _shown(kept)
        if len(part) > left:  # more than fits on this page
            if kept:
                break
            while left and part[left] & 0xC0 == 0x80:  # never half a character
                left -= 1
            at = cursor + left
            return _shown([part[:left]]) + f'\n[Line {line} goes on: offset={line}, cursor={at}]'
        kept.append(part)
        left -= len(part)
        line += 1
        cursor = 0
    return _shown(kept) + (f'\n[Lines {first} to {line - 1}; the rest: offset={line}]' if file.read(1) or line < first + count else '')


def _skip_line(file):
    part = file.readline(1 << 20)
    if not part:
        return False
    while part and not part.endswith(b'\n'):
        part = file.readline(1 << 20)
    return True


def _shown(parts):
    return b''.join(parts).decode('utf-8', 'replace') or '(empty)'


def _ls(full, after):
    if not os.path.isdir(full):
        os.stat(full)
        raise ValueError(f'{full} is a file: open it with read.')
    with os.scandir(full) as found:
        names = sorted((e.name, e.is_dir(follow_symlinks=False)) for e in found if not isinstance(after, str) or e.name > after)
    lines, left = [], BYTES
    for name, folder in names[:NAMES]:
        line = json.dumps(name + '/' * folder, ensure_ascii=False)
        left -= len(line.encode('utf-8', 'replace')) + 1
        if left < 0:
            break
        lines.append(line)
    more = f'\n[{len(names) - len(lines)} more: after={json.dumps(names[len(lines) - 1][0], ensure_ascii=False)}]' if len(lines) < len(names) else ''
    return '\n'.join(lines) + more if names else '(empty folder)'


# ---------------------------------------------------------------- writing

def _write(full, content):
    if not isinstance(content, str):
        raise ValueError('What goes in the file? Give content, as text.')
    if os.path.isdir(full):
        raise ValueError(f'{full} is a folder: give the path of a file in it.')
    there = os.path.exists(full)
    _folders(Path(full).parent)
    data = content.encode('utf-8', 'replace')
    _put(full, data)
    return f'{"Replaced" if there else "Made"} {full} ({len(data)} bytes).'


def _folders(folder):
    """Makes what is missing, readable as OpenClaw's are: the app's own files are private by default."""
    missing = []
    while not folder.exists():
        missing.append(folder)
        folder = folder.parent
    for new in reversed(missing):
        new.mkdir(exist_ok=True)
        new.chmod(0o755)


def _put(full, data):
    """The whole file or nothing: written beside it, then in its place. A link stays one; so does who may read it."""
    real = os.path.realpath(full)
    if os.path.exists(real) and not os.path.isfile(real):
        raise ValueError(f'{full} is not an ordinary file, so it is not written.')
    mode = stat.S_IMODE(os.stat(real).st_mode) if os.path.exists(real) else 0o644
    beside = f'{real}.{secrets.token_hex(4)}.part'
    try:
        with open(os.open(beside, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), 'wb') as file:
            file.write(data)
            os.fchmod(file.fileno(), mode)
        if os.path.exists(real) and not os.access(real, os.W_OK):
            raise PermissionError(13, 'This file may not be written')
        os.replace(beside, real)
    except BaseException:
        with contextlib.suppress(OSError):
            os.unlink(beside)
        raise


def _edit(full, params):
    edits = params.get('edits') if isinstance(params.get('edits'), list) else [params]
    pairs = []
    for one in edits:
        one = one if isinstance(one, dict) else {}
        old, new = (next((one[k] for k in names if isinstance(one.get(k), str)), None) for names in (('oldText', 'old_string', 'old'), ('newText', 'new_string', 'new')))
        if not old or new is None:
            raise ValueError('An edit is oldText (what is there now, word for word) and newText. To make a new file, use write.')
        pairs.append((old, new, True in (one.get('replaceAll'), one.get('replace_all'))))
    if os.path.isdir(full):
        raise ValueError(f'{full} is a folder: list it with ls.')
    if os.path.getsize(full) > EDITED:
        raise ValueError(f'{full} is over {EDITED >> 20} MB: change it with a command.')
    with open(full, 'rb') as file:
        data = file.read()
    try:
        text = data.decode('utf-8')
    except UnicodeDecodeError:
        raise ValueError(f'{full} is not UTF-8 text: change it with a command.') from None
    windows = '\r\n' in text and not re.search(r'(?<!\r)\n', text)  # its lines end as Windows writes them; read shows that as any other
    at, count = [], 0
    for old, new, everywhere in pairs:
        if windows:
            old, new = (re.sub(r'\r?\n', '\r\n', part) for part in (old, new))
        found = text.count(old)
        if not found:
            raise ValueError(_not_there(full, text, old) + (' Nothing was changed.' if len(pairs) > 1 else ''))
        if found > 1 and not everywhere:
            lines = [text.count('\n', 0, m.start()) + 1 for m in re.finditer(re.escape(old), text)]
            raise ValueError(f'That text is in {full} {found} times (lines {", ".join(map(str, lines[:8]))}): give more of what is around it, or replaceAll. Nothing was changed.')
        at.append(text.count('\n', 0, text.index(old)) + 1)
        text = text.replace(old, new)
        count += found
    _put(full, text.encode('utf-8'))
    return f'Changed {full} in {count} place{"" if count == 1 else "s"} (line{"" if len(at) == 1 else "s"} {", ".join(map(str, at))}).'


def _not_there(full, text, old):
    """Where it nearly is: the same words with other spaces, else a line of it."""
    loose = re.search(r'\s+'.join(map(re.escape, old.split())), text) if len(old) < 4000 and old.split() else None
    if loose:
        return f'Not in {full} with these spaces and line breaks. It says, at line {text.count(chr(10), 0, loose.start()) + 1}: {loose[0][:1500]!r}'
    first = max((line.strip() for line in old.splitlines()), key=len, default='')
    line = text.count('\n', 0, text.index(first)) + 1 if first and first in text else 0
    return f'Not in {full} as given' + (f'; its longest line is there, at line {line}: read from there.' if line else ': read the file and copy the text from it.')


def main():
    order = json.loads(sys.stdin.buffer.read())
    try:
        said = {'text': act(order['name'], order['path'], order['params'])}
    except ValueError as refused:
        said = {'refused': str(refused)}
    sys.stdout.buffer.write(json.dumps(said).encode())


if __name__ == '__main__':
    main()
