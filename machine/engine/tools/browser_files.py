"""The files between a page and this computer: what a page gave (a download, the page as a PDF) and what it may get (an upload).
OpenClaw, Chrome and a run's commands have them in the real /tmp, and the app's service has a /tmp of its own: there it is done by
this same file as a small program outside the app, as files.py does."""
from __future__ import annotations

import base64
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

LAYER = 3
SECONDS = 60


def keep(folder, guid, name, size, since=None, temporary=None, downloads=None):
    """A copy of a download under a name of its own, or None. By the download's own number, which no other file has: where we told
    Chrome to save it, or in the folder of OpenClaw's connection, which has it so too and goes with that connection. OpenClaw itself
    keeps one in `folder` as a number of its own, a dash and the page's name for it. Else where Chrome
    saves by itself, under the page's name for it: a file of that name can be the owner's, so only one that came after `since`."""
    if not re.fullmatch(r'[\w-]{8,}', guid):
        return None
    folder = Path(folder)
    there = next((p for p in (folder / guid, *Path(temporary or tempfile.gettempdir()).glob(f'playwright-artifacts-*/{guid}')) if p.is_file()), None)
    there = there or _came(folder, name, size, since, numbered=True) or _came(Path(downloads or '~/Downloads').expanduser(), name, size, since)
    if there is None or size not in (None, there.stat().st_size):
        return None
    with _new(folder, name) as file, there.open('rb') as whole:
        shutil.copyfileobj(whole, file)
    if there == folder / guid:
        there.unlink()
    return file.name


NUMBER = re.compile(r'[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}-')


def _came(folder, name, size, since, numbered=False):
    """The one file that came into this folder after `since` with this size and this name, also as Chrome numbers a second one: "a (1).pdf".
    numbered: as OpenClaw names it, a number first and with other signs for what a file's name can't have."""
    if since is None or size is None or not folder.is_dir():
        return None
    plain = lambda text: re.sub(r'[\W_]+', '_', text)
    called = (lambda p: NUMBER.match(p.name) and plain(NUMBER.sub('', p.name, count=1)) == plain(name)) if numbered else (
        lambda p: name in (p.name, re.sub(r' \(\d+\)', '', p.name, count=1)))
    found = [p for p in folder.iterdir() if called(p) and p.is_file() and not p.is_symlink()
             and p.stat().st_ctime > since - .05 and p.stat().st_size == size]  # the clock of files is a little behind
    return found[0] if len(found) == 1 else None


def put(folder, name, data):
    """A new file with this in it."""
    with _new(Path(folder), name) as file:
        file.write(base64.b64decode(data))
    return file.name


def among(root, paths):
    """These files as they really are, when all of them are files in `root`; else None."""
    root, real = os.path.realpath(root), [os.path.realpath(os.path.expanduser(p)) for p in paths]
    return real if real and all(p.startswith(root + os.sep) and os.path.isfile(p) for p in real) else None


def _new(folder, name):
    folder.mkdir(parents=True, exist_ok=True)
    stem, dot, ending = Path(name).name.rpartition('.')
    return tempfile.NamedTemporaryFile(dir=folder, prefix=(stem or 'file')[:80] + '-', suffix=(dot + ending)[:20] if stem else '', delete=False)


DOES = {'keep': keep, 'put': put, 'among': among}


def outside(what, *given):
    """One of the above where Chrome and the commands see it. OSError when that can't be done."""
    from machine.engine.tools import commands
    owner = commands._owner()
    if owner is None:
        return DOES[what](*given)
    line = commands.unit_line(f'the-machine-file-{os.urandom(4).hex()}.service', owner, '/')
    try:
        done = subprocess.run([*line, '--', sys.executable, '-I', str(Path(__file__).resolve())], input=json.dumps([what, *given]).encode(), capture_output=True, timeout=SECONDS)
        return json.loads(done.stdout)
    except (ValueError, subprocess.SubprocessError):
        raise OSError('the program outside the app gave no answer') from None


if __name__ == '__main__':
    what, *given = json.loads(sys.stdin.buffer.read())
    sys.stdout.write(json.dumps(DOES[what](*given)))
