"""The tools of a run that writes a connector (kind 'connector'): reading a copy of the app, changing only the new connector's own files in it,
adding its texts to the string catalogs, and running the checks a pull request fails on. connector_result runs them itself and puts the
files in the running app only when all pass (machine/sources/connector_builds.py). There is no shell: the only program started is the checks."""
from __future__ import annotations

import json
import os
import shlex
import shutil
import site
import subprocess
import sys
import threading
import time

from machine.engine.tools import commands, file_work, policy
from machine.sources import connector_builds as builds

WAIT = 85           # seconds one call waits for the checks: the engine gives up on a silent app after 120 s
GROUP_SECONDS = 300  # of one group of checks
SAID = 6_000        # characters of a failure
FOUND = 80          # lines of one search
FIND_SECONDS = 20

_checks = {}  # session: (what was checked, its Command)
_lock = threading.Lock()

_PATH = {'type': 'string', 'description': 'from the app’s folder, as connectors/rss.py'}
TOOLS = [
    {'name': 'code_read', 'description': f'Read a file of the app. At most {file_work.LINES} lines or {file_work.BYTES // 1000} KB at a time; the last line says how to go on.',
     'parameters': {'type': 'object', 'additionalProperties': False, 'required': ['path'], 'properties': {
         'path': _PATH, 'offset': {'type': 'integer', 'description': 'first line, from 1'}, 'limit': {'type': 'integer', 'description': 'lines'}}}},
    {'name': 'code_find', 'description': f'Find lines in the app’s files that have this text, at most {FOUND}. Without text: the files in a folder.',
     'parameters': {'type': 'object', 'additionalProperties': False, 'properties': {
         'text': {'type': 'string', 'description': 'word for word, capitals do not matter'}, 'path': {'type': 'string', 'description': 'a file or folder to look in; default all'}}}},
    {'name': 'code_write', 'description': 'Make one of this connector’s files, or replace all of it.',
     'parameters': {'type': 'object', 'additionalProperties': False, 'required': ['path', 'content'], 'properties': {'path': _PATH, 'content': {'type': 'string'}}}},
    {'name': 'code_edit', 'description': 'Change part of one of this connector’s files.',
     'parameters': {'type': 'object', 'additionalProperties': False, 'required': ['path', 'oldText', 'newText'], 'properties': {
         'path': _PATH, 'oldText': {'type': 'string', 'description': 'what is there now, word for word, enough of it to be there once'}, 'newText': {'type': 'string'}}}},
    {'name': 'add_texts', 'description': 'Add this connector’s new texts to every string catalog. Give all of them in one call; one you give again is replaced. Texts that are in the catalogs already stay as they are.',
     'parameters': {'type': 'object', 'additionalProperties': False, 'required': ['texts'], 'properties': {'texts': {'type': 'array', 'items': {
         'type': 'object', 'required': ['text'], 'properties': {'text': {'type': 'string', 'description': 'the English text, exactly as in the code'}},
         'additionalProperties': {'type': 'string'}, 'description': 'and one field for every other language, named by its code (de, fr, …)'}}}}},
    {'name': 'check', 'description': 'Run the checks: the connector’s own tests, those every connector passes, and those for texts and help. Takes up to a few minutes: when it says they still run, call it again.',
     'parameters': {'type': 'object', 'additionalProperties': False, 'properties': {}}},
    {'name': 'connector_result', 'description': 'The end. With summary: the checks run once more if anything changed, and when all pass the connector is put in the app. With question: the owner is asked, and nothing is put in the app.',
     'parameters': {'type': 'object', 'additionalProperties': False, 'properties': {
         'summary': {'type': 'string', 'description': 'what it reads, what SETUP asks, how it signs in'}, 'question': {'type': 'string', 'description': 'one question, in plain words'}}}},
]


def has(name):
    return name in policy.CONNECTOR


def tools(kind, owner_choices=None):
    return TOOLS if kind == 'connector' else []


def looks(name, params):
    return name in ('code_read', 'code_find')


def do(run, name, params):
    return {'code_read': _read, 'code_find': _find, 'code_write': _write, 'code_edit': _write, 'add_texts': _texts, 'check': _check, 'connector_result': _end}[name](run, params, name)


def over(run, blocked=False):
    if getattr(run.kind, 'name', '') == 'connector':
        with _lock:
            _, going = _checks.pop(run.session, (None, None))
        if going:
            going.end(forget=True)


def _copy(run):
    return builds.folder(run.job) / 'app'


def _at(run, path):
    """Where this path is in the copy; never outside it, also not through a link."""
    copy = os.path.realpath(_copy(run))
    full = os.path.realpath(os.path.join(copy, str(path or '.')))
    if full != copy and not full.startswith(copy + '/'):
        raise ValueError('Only files of the app: give a path from its folder, as connectors/rss.py.')
    return full


def _within(run, text):
    return text.replace(os.path.realpath(_copy(run)) + '/', '')


def _read(run, params, name):
    said = _act(run, 'read', _at(run, params.get('path')), params)
    if not isinstance(said, str):
        raise ValueError('That is no text file.')
    return said


def _act(run, name, full, params):
    try:
        return file_work.act(name, full, params)
    except ValueError as problem:
        raise ValueError(_within(run, str(problem))) from None


def _find(run, params, name):
    text, where = str(params.get('text') or ''), _at(run, params.get('path'))
    if not text:
        return _act(run, 'ls', where, {})
    if '\n' in text or '\0' in text:
        raise ValueError('text is one line.')
    if not os.path.exists(where):
        raise ValueError('There is no such file or folder.')
    copy = os.path.realpath(_copy(run))
    try:
        ran = subprocess.run(['git', '--literal-pathspecs', 'grep', '-nIiF', '-m', '20', '-e', text, '--', os.path.relpath(where, copy)], cwd=copy, capture_output=True, timeout=FIND_SECONDS, check=False)
    except subprocess.TimeoutExpired:
        raise ValueError('That took too long: look in one folder.') from None
    lines = [line[:300] for line in ran.stdout.decode('utf-8', 'replace').splitlines()]
    return ('\n'.join(lines[:FOUND]) + (f'\n[{len(lines) - FOUND} more: look in one folder, or for more words]' if len(lines) > FOUND else '')) or 'Nothing found.'


def _write(run, params, name):
    path = os.path.normpath(str(params.get('path') or ''))
    may = builds.own_files(builds.load(builds.folder(run.job) / 'build.json')['service'], _copy(run))
    if path not in may:
        raise ValueError(f'This connector may only change: {", ".join(may)}. Texts go in with add_texts.')
    said = _act(run, 'write' if name == 'code_write' else 'edit', _at(run, path), params)
    return _within(run, said)


def _texts(run, params, name):
    given = params.get('texts')
    if not isinstance(given, list) or not given:
        raise ValueError('Give texts: a list, each with text and every language.')
    added, known = builds.add_texts(run.job, given)
    return json.dumps({'added': len(added), **({'there_already': known[:40]} if known else {})}, ensure_ascii=False)


# ------------------------------------------------------------------ the checks

def groups(service):
    # First what takes seconds: nearly every connector misses a text at first, and test_i18n would say so minutes later
    return [('its texts (add with add_texts what is missing here)', ['scripts/i18n_extract.py', '--check']), ('its own tests', ['-m', 'unittest', f'test_connector_{service}']),
            ('the checks every connector must pass', ['-m', 'unittest', 'test_connectors', 'test_new_connectors']),
            ('its texts and help article', ['-m', 'unittest', 'test_i18n', 'test_help', 'test_us_english'])]


def _start(run, service):
    """In a unit of its own as every command, at low priority, with an empty home folder: it sees none of the owner's settings or keys by name."""
    here, copy = builds.folder(run.job), _copy(run)
    home = here / 'home'
    shutil.rmtree(home, ignore_errors=True)
    home.mkdir(parents=True)
    env = {'PATH': os.environ.get('PATH', '/usr/bin:/bin'), 'HOME': str(home), 'LANG': 'C.UTF-8', 'PYTHONUSERBASE': site.getuserbase(), 'PYTHONPATH': f'{copy}/tests:{copy}',
           'ASSISTANT_CONFIG': str(home / 'none.json'),
           'MESSAGE_SEAL_AUDIT': '1'}  # a message's text in a field that is not sealed fails here too, as in scripts/test.py
    clean = 'env -i ' + ' '.join(f'{k}={shlex.quote(v)}' for k, v in env.items())
    lines = [f'echo "== {about}"; {clean} nice -n 15 {"timeout -k 5 " + str(GROUP_SECONDS) + " " if shutil.which("timeout") else ""}{shlex.quote(sys.executable)} -W ignore {" ".join(run_this)} '
             f'|| {{ r=$?; [ $r = 124 ] && echo "This took over {GROUP_SECONDS} seconds and was stopped."; exit 1; }}' for about, run_this in groups(service)]
    return commands.Command('\n'.join(lines), str(copy), {}, GROUP_SECONDS * len(lines) + 60, run.job)


def checked(run):
    """(None while they run, else whether all passed; what they said). They run once for the same files."""
    service, mark = builds.load(builds.folder(run.job) / 'build.json')['service'], builds.mark(run.job)
    with _lock:
        seen, going = _checks.get(run.session, (None, None))
        if seen != mark:
            if going:
                going.end(forget=True)
            going = _start(run, service)
            _checks[run.session] = (mark, going)
    until = time.monotonic() + WAIT
    while going.code() is None and time.monotonic() < until:
        if run.stopped:
            raise ValueError('This task was stopped.')
        time.sleep(0.2)
    if going.code() is None:
        return None, f'The checks still run, for {time.monotonic() - going.begun:.0f} seconds now.'
    if builds.mark(run.job) != mark:
        return False, 'Failed: the tests changed the connector’s own files. A test writes only in a temporary folder.'
    said = _within(run, going.log())
    about, _, said = said.rpartition('== ')[2].partition('\n')
    if going.code() == 0:
        said = 'All checks passed.'
    elif len(said) > SAID:
        said = said[:SAID // 3] + '\n[…]\n' + said[-SAID * 2 // 3:]
    said = said if going.code() == 0 else f'Failed: {about}\n{said}'
    builds.save(builds.folder(run.job) / 'tests.txt', None, said)
    return going.code() == 0, said


def _check(run, params, name):
    passed, said = checked(run)
    return said if passed is not None else said + ' Call check again to wait for them.'


def _end(run, params, name):
    question, summary = (' '.join(str(params.get(key) or '').split()) for key in ('question', 'summary'))
    if question:
        if len(builds.load(builds.folder(run.job) / 'build.json')['answers']) >= builds.QUESTIONS:
            raise ValueError('The owner answered enough questions. Choose the careful way yourself and say so in the summary.')
        builds.ended(run.job, state='question', question=question[:500])
        return json.dumps({'asked': True})
    if not summary:
        raise ValueError('Give a summary, or a question for the owner.')
    if left := [path for path, text in builds.written(run.job).items() if 'TODO' in text]:
        raise ValueError(f'There is still a TODO in {", ".join(left)}.')
    passed, said = checked(run)
    if passed is None:
        raise ValueError(said + ' Nothing is put in the app yet: call connector_result again to wait for them.')
    if not passed:
        raise ValueError('Not put in the app. ' + said)
    builds.put_in_place(run.job)
    builds.ended(run.job, state='done', summary=str(params['summary']).strip()[-4000:])
    return json.dumps({'placed': True})
