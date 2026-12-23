"""The built engine for this computer: named by pins/engine-pin.json in the signed release, fetched by the installer, checked
against its sha256 and started once before it is put in place.

A program is kept under its own checksum in the data folder (engine/the-machine-engine-<checksum>), so one that runs is never
written over, an older release finds its own again without a download, and which one is used follows from the release alone.
`source` in the pin is the checksum of the engine/ it was built from: scripts/engine_pin.py check fails a release whose
engine/ is another one.

SEARCH is a second program that takes the same way (search-core/, pins/search-pin.json, kept in search/): the one that makes
vectors for search by meaning. Each has its own pin, so one that is missing never holds back the other."""
from __future__ import annotations

import contextlib
import hashlib
import http.client
import json
import os
import platform
import select
import subprocess
import tempfile
import urllib.request
import zlib
from pathlib import Path
from typing import NamedTuple

from machine.config import ROOT

PIN = ROOT / 'pins' / 'engine-pin.json'
TARGETS = {'linux_amd64': 'x86_64-unknown-linux-musl', 'linux_arm64': 'aarch64-unknown-linux-musl',
           'darwin_arm64': 'aarch64-apple-darwin', 'darwin_amd64': 'x86_64-apple-darwin'}  # Windows runs the Linux one, in WSL
LARGEST = 40_000_000  # bytes of one program
KEPT = 2  # programs: the one in use and the one before it
STARTS = 10  # seconds
PROTOCOL = 1  # the lines of engine/src/main.rs; an engine of another protocol is not used


class Program(NamedTuple):
    name: str  # of the program and its files
    source: str  # the folder it is built from
    pin: Path
    kept: str  # its folder in the data folder
    called: str  # in a message
    protocol: int


ENGINE = Program('the-machine-engine', 'engine', PIN, 'engine', 'the engine', PROTOCOL)
SEARCH = Program('the-machine-search', 'search-core', ROOT / 'pins' / 'search-pin.json', 'search', 'the search program', 1)
PROGRAMS = {'engine': ENGINE, 'search': SEARCH}


def pin(path=PIN):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def source(root=ROOT, what=ENGINE):
    """The checksum of what a program is built from: every file of its folder that is in git, by name and content."""
    folder, found = Path(root) / what.source, hashlib.sha256()
    files = [f for f in folder.rglob('*') if f.is_file() and 'target' not in f.relative_to(folder).parts[:1]]
    for file in sorted(files, key=lambda f: f.relative_to(folder).as_posix()):
        content = file.read_bytes()
        found.update(f'{file.relative_to(folder).as_posix()}\0{len(content)}\0'.encode() + content)
    return found.hexdigest()


def computer(system=None, machine=None):
    """linux_amd64 and the like, or None where there is no build."""
    chip = {'x86_64': 'amd64', 'amd64': 'amd64', 'aarch64': 'arm64', 'arm64': 'arm64'}.get((machine or platform.machine()).lower())
    key = f'{(system or platform.system()).lower()}_{chip}'
    return key if key in TARGETS else None


def asset(key, what=ENGINE):
    return f'{what.name}-{key}.gz'


def folder(config, what=ENGINE):
    return Path(config['database']).expanduser().parent / what.kept


def named(where, data=None, key=None, what=ENGINE):
    """Where this release's program for this computer is kept, there or not; None when the release has none for it."""
    digest = ((data or pin(what.pin)).get('sha256') or {}).get(key or computer() or '')
    return Path(where) / f'{what.name}-{digest[:16]}' if digest else None


def _fetch(url):
    with urllib.request.urlopen(url, timeout=120) as response:
        return response.read(LARGEST)


def _digest(path):
    try:
        return hashlib.sha256(Path(path).read_bytes()).hexdigest()
    except OSError:
        return ''


def says(path):
    """The first line it says on this computer; {} when it doesn't start or says nothing in time."""
    try:
        proc = subprocess.Popen([str(path)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, env={})
    except OSError:
        return {}
    try:
        said = json.loads(proc.stdout.readline()) if select.select([proc.stdout], [], [], STARTS)[0] else {}
        return said if isinstance(said, dict) else {}
    except ValueError:
        return {}
    finally:
        proc.kill()
        proc.communicate()


def starts(path, protocol=PROTOCOL):
    """Whether it runs on this computer and says it is ready, in the protocol this app speaks."""
    said = says(path)
    return said.get('type') == 'ready' and said.get('protocol') == protocol


def install(where, data=None, key=None, fetch=_fetch, runs=starts, what=ENGINE):
    """This release's program, put in `where` when it isn't there yet. None when the release names none for this computer;
    RuntimeError or OSError when it can't be fetched, is not what the release says, or doesn't start here."""
    data, key = data or pin(what.pin), key or computer()
    target = named(where, data, key, what)
    if target is None:
        return None
    digest = data['sha256'][key]
    if _digest(target) == digest:
        os.utime(target)  # the newest in use, for _clear
        return target
    packed = fetch(f"https://github.com/{data['repository']}/releases/download/{data['tag']}/{asset(key, what)}")
    unpack = zlib.decompressobj(31)
    try:
        program = unpack.decompress(packed, LARGEST)
    except zlib.error:
        program = b''
    if hashlib.sha256(program).hexdigest() != digest:
        raise RuntimeError(f'{what.called} is not the one this release names')
    target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    handle, fresh = tempfile.mkstemp(prefix='.new-', dir=target.parent)
    try:
        with os.fdopen(handle, 'wb') as file:
            file.write(program)
            file.flush()
            os.fsync(file.fileno())
        os.chmod(fresh, 0o700)
        if not runs(fresh, what.protocol):
            raise RuntimeError(f'{what.called} does not start on this computer')
        os.replace(fresh, target)
    finally:
        with contextlib.suppress(FileNotFoundError):
            os.unlink(fresh)
    _clear(target, what)
    return target


def installed(data, say):
    """The installer's step. Not fatal: without the engine the AI work goes through OpenClaw, or while that is off through the engine from before."""
    try:
        if install(Path(data) / 'engine'):
            say('Engine: installed')
        return True
    except (OSError, RuntimeError, ValueError, http.client.HTTPException) as error:  # the last: a download cut off
        say(f'  warn  could not install the engine ({type(error).__name__}: {error}); until the next install AI work goes on without it')
        return False


def newest(where):
    """The newest program kept here, for a Machine without OpenClaw whose release's own could not be fetched; None without one."""
    return max(Path(where).glob(ENGINE.name + '-*'), key=lambda f: f.stat().st_mtime, default=None)


def still(program, say):
    """Whether the engine this Machine will use starts. Without OpenClaw there is no AI otherwise, so the installer stops and the running app stays."""
    if starts(program):
        return True
    say('FAIL  no engine that starts, and OpenClaw is off here. Run it again later.')
    return False


def _clear(current, what=ENGINE):
    """The newest KEPT stay. One that still runs goes on: its file is only taken off the list."""
    others = sorted((f for f in current.parent.glob(what.name + '-*') if f != current), key=lambda f: f.stat().st_mtime, reverse=True)
    for file in others[KEPT - 1:]:
        file.unlink(missing_ok=True)
