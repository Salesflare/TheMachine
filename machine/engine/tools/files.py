"""read and ls: files and folders on this computer, a page at a time, with the names and limits a run has in OpenClaw. The
gate decided on the path; it is opened exactly as the gate read it (policy.Policy.at)."""
from __future__ import annotations

import json
import os
import stat
import threading
from pathlib import Path

import journal_scrub
from machine.engine.tools import policy

LINES, BYTES, NAMES = 2000, 50_000, 500
SECONDS = 30  # a network drive that hangs never holds the run longer
IMAGES = {b'\x89PNG': 'png', b'\xff\xd8\xff': 'jpeg', b'GIF8': 'gif', b'RIFF': 'webp'}

TOOLS = [
    {'name': 'read', 'description': f'Read a text file: at most {LINES} lines or {BYTES // 1000} KB at a time; the last line says how to go on.',
     'parameters': {'type': 'object', 'required': ['path'], 'properties': {
         'path': {'type': 'string', 'description': 'absolute, ~/ or from the workspace'},
         'offset': {'type': 'integer', 'description': 'first line, from 1'}, 'limit': {'type': 'integer', 'description': 'lines'},
         'cursor': {'type': 'integer', 'description': 'bytes to skip in that first line, for a very long line'}}}},
    {'name': 'ls', 'description': f'List a folder by name, at most {NAMES} at a time; / marks a folder.',
     'parameters': {'type': 'object', 'properties': {
         'path': {'type': 'string', 'description': 'default: the workspace'}, 'after': {'type': 'string', 'description': 'go on after this name'}}}},
]


def has(name):
    return name in ('read', 'ls')


def tools(kind, owner_choices=None):
    return TOOLS


def looks(name, params):
    return True


def do(run, name, params):
    path = next(iter(policy.path_params(params)), '.' if name == 'ls' else '')
    if not path:
        raise ValueError('Which file? Give path.')
    full = policy.load(run.config_path, run.config).at(path)
    work = (lambda: _ls(full, params.get('after'))) if name == 'ls' else (
        lambda: _read(full, _number(params, 'offset', 1), min(_number(params, 'limit', LINES), LINES), _number(params, 'cursor', 0)))
    return _within(SECONDS, run, full, work)


def _number(params, key, usual):
    value = params.get(key)
    if value is None:
        return usual
    if isinstance(value, bool) or not isinstance(value, int) or value < min(usual, 1):
        raise ValueError(f'{key} is a whole number from {min(usual, 1)}.')
    return value


def _within(seconds, run, full, work):
    """work's answer, or a refusal in time: a drive that hangs can't be interrupted, so nobody waits for it."""
    said, over = {}, threading.Event()

    def go():
        try:
            said['text'] = work()
        except Exception as problem:  # noqa: BLE001 - told below, in the run's own thread
            said['problem'] = problem
        over.set()
    threading.Thread(target=go, name='engine-files', daemon=True).start()
    waited = 0.0
    while not over.wait(0.25):
        waited += 0.25
        if waited >= seconds or run.stopped:
            raise ValueError(f'{full} did not answer in {seconds} seconds (a network drive?). Go on without it.')
    problem = said.get('problem')
    if isinstance(problem, FileNotFoundError):
        raise ValueError(_missing(full))
    if isinstance(problem, OSError):
        raise ValueError(f'{full}: {problem.strerror or type(problem).__name__}.')
    if problem:
        raise problem
    return said['text']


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
        image = next((name for mark, name in IMAGES.items() if head.startswith(mark)), None)
        if image or b'\0' in head:
            raise ValueError(f'{full} is {f"an image ({image})" if image else "not text"}, {os.path.getsize(full)} bytes: read gives text only.')
        file.seek(0)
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
    return journal_scrub.text(b''.join(parts).decode('utf-8', 'replace')) or '(empty)'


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
