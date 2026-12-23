"""read, ls, write and edit: files and folders on this computer, with the names a run has in OpenClaw. The gate decided on
the path; it is opened exactly as the gate read it (policy.Policy.at). The work is in file_work.py, and documents and pictures in documents.py.

The app's service has a /tmp of its own; commands, the browser and the owner have the real one. A path in there is done
by a small program outside the app, held as a command is (commands.py)."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import threading
from pathlib import Path

from machine.engine.tools import commands, documents, file_work, policy
from machine.engine.tools.file_work import BYTES, LINES, NAMES

SECONDS = 30  # a network drive that hangs never holds the run longer
OWN = ('/tmp', '/var/tmp')  # what PrivateTmp gives a service of its own

_PATH = {'type': 'string', 'description': 'absolute, ~/ or from the workspace'}
TOOLS = [
    {'name': 'read', 'description': f'Read a file: text, PDF, Word, Excel, PowerPoint or a picture. At most {LINES} lines or {BYTES // 1000} KB at a time; the last line says how to go on.',
     'parameters': {'type': 'object', 'required': ['path'], 'properties': {
         'path': _PATH,
         'offset': {'type': 'integer', 'description': 'first line, from 1'}, 'limit': {'type': 'integer', 'description': 'lines'},
         'cursor': {'type': 'integer', 'description': 'bytes to skip in that first line, for a very long line'}}}},
    {'name': 'ls', 'description': f'List a folder by name, at most {NAMES} at a time; / marks a folder.',
     'parameters': {'type': 'object', 'properties': {
         'path': {'type': 'string', 'description': 'default: the workspace'}, 'after': {'type': 'string', 'description': 'go on after this name'}}}},
    {'name': 'write', 'description': 'Make a file, or replace all of it. Makes missing folders.',
     'parameters': {'type': 'object', 'required': ['path', 'content'], 'properties': {'path': _PATH, 'content': {'type': 'string'}}}},
    {'name': 'edit', 'description': 'Change part of a text file.',
     'parameters': {'type': 'object', 'required': ['path', 'oldText', 'newText'], 'properties': {
         'path': _PATH, 'oldText': {'type': 'string', 'description': 'what is there now, word for word, enough of it to be there once'},
         'newText': {'type': 'string'}, 'replaceAll': {'type': 'boolean'}}}},
]


def has(name):
    return name in ('read', 'ls', 'write', 'edit')


def tools(kind, owner_choices=None):
    return TOOLS


def looks(name, params):
    return name in ('read', 'ls')


def do(run, name, params):
    path = next(iter(policy.path_params(params)), '.' if name == 'ls' else '')
    if not path:
        raise ValueError('Which file? Give path.')
    full = policy.load(run.config_path, run.config).at(path)
    if _elsewhere(full):
        return _shown(run, full, _outside(name, full, params), params)
    return _within(SECONDS, run, full, lambda: _shown(run, full, file_work.act(name, full, params), params))


def _shown(run, full, said, params):
    return documents.show(run, full, said, *file_work.asked(params)) if isinstance(said, dict) else said


def _elsewhere(full):
    real = os.path.realpath(full)
    return any(real == own or real.startswith(own + '/') for own in OWN) and commands._owner() is not None


def _outside(name, full, params):
    line = commands.unit_line(f'the-machine-file-{os.urandom(4).hex()}.service', commands._owner(), '/')
    order = json.dumps({'name': name, 'path': full, 'params': params}).encode()
    try:
        done = subprocess.run([*line, '--', sys.executable, '-I', str(Path(file_work.__file__))], input=order, capture_output=True, timeout=SECONDS)
        said = json.loads(done.stdout)
    except (OSError, ValueError, subprocess.SubprocessError):
        raise ValueError(f'{full} could not be reached. Try it with a command.') from None
    if 'refused' in said:
        raise ValueError(said['refused'])
    return said['text']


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
            raise ValueError(f'{full} did not answer in {seconds} seconds (a network drive?). Go on without it; what was being written may still arrive.')
    if 'problem' in said:
        raise said['problem']
    return said['text']
