"""The program and the model for search by meaning on this computer (`meaning_search`, off): fetched in the background by
embedding_worker, checked against pins/search-pin.json of the signed release, then written down for machine/search/local.py.

The program comes the way our engine does (machine/engine/release.py). The model is some 280 MB, so it comes in pieces: it
stops as soon as something needs the computer, goes on where it was, also after a restart, and doesn't start when the disk
is short. Then the program turns it once into the form it reads (seconds, `converted` in the pin), and what came in goes.
Search is by words until both are in."""
from __future__ import annotations

import contextlib
import hashlib
import json
import logging
import os
import shutil
import subprocess
import urllib.error
import urllib.request

from machine.config import ROOT
from machine.engine import release
from machine.search import local

LOG = logging.getLogger('personal-assistant')
TERMS = ROOT / 'pins' / 'Gemma-Terms.txt'
PIECE = 1 << 20
ROOM = 2 * 1024 ** 3  # stays free on the disk once the model is in, as history keeps free (machine/app/history.py)


CONVERTS = 600  # seconds at most, on a slow disk


class Short(Exception):
    """Not enough room on the disk; the message is for the owner."""


def ready(config, hold=lambda: None, fetch=None):
    """One step towards the files: True once they are in. False when it stopped for `hold` (why the computer is needed now)
    or this release has none for this computer. Short, OSError or RuntimeError when it can't."""
    if local.settings(config):
        return True
    data, mark = local.pin()
    model = data.get('model') or {}
    if not model.get('sha256') or release.named(local.folder(config), data, what=release.SEARCH) is None or hold():
        return False
    program = release.install(local.folder(config), data, what=release.SEARCH)
    file = local.folder(config) / f"model-{model['converted']['sha256'][:16]}"
    if not file.exists():
        came = local.folder(config) / f"model-{model['sha256'][:16]}.gguf"
        if not came.exists() and not _model(came, model, hold, fetch or _open) or hold():
            return False
        _convert(program, came, file, model['converted'])
    file.with_name('NOTICE.txt').write_text(model['notice'] + '\n', encoding='utf-8')
    shutil.copyfile(TERMS, file.with_name(TERMS.name))  # what its maker asks to keep beside it
    fresh = local.record(config, mark).with_suffix('.new')
    fresh.write_text(json.dumps({'program': str(program), 'file': str(file), 'model': model['name']}), encoding='utf-8')
    os.replace(fresh, local.record(config, mark))
    _clear(file)
    LOG.info('search by meaning: the program and its model are in')
    return True


def _open(url, start):
    """The rest of it from byte `start`: (where the answer starts, the open answer)."""
    asked = urllib.request.Request(url, headers={'User-Agent': 'the-machine', **({'Range': f'bytes={start}-'} if start else {})})
    answer = urllib.request.urlopen(asked, timeout=60)
    return (start if answer.status == 206 else 0), answer


def _model(file, model, hold, fetch):
    """Whether it is whole now. What came so far stays beside it for the next step."""
    part = file.with_name(file.name + '.part')
    have = part.stat().st_size if part.exists() else 0
    free = shutil.disk_usage(file.parent).free
    needed = model['bytes'] - have + model['converted']['bytes'] + ROOM
    if free < needed:
        raise Short(f"Search by meaning needs {needed / 1e9:.1f} GB free on the disk, and there is {free / 1e9:.1f} GB. "
                    'It starts by itself once there is room; until then search is by words.')
    if have < model['bytes']:
        start, answer = fetch(model['url'], have)
        with contextlib.closing(answer), open(part, 'ab') as out:
            out.truncate(start)
            have = start
            while piece := answer.read(PIECE):
                have += len(piece)
                if have > model['bytes']:
                    break
                out.write(piece)
                if hold():
                    return False
    if have == model['bytes']:
        if _digest(part) == model['sha256']:
            os.replace(part, file)
            return True
    elif have < model['bytes']:
        raise OSError('the model stopped coming in')  # goes on from here at the next step
    part.unlink(missing_ok=True)
    raise RuntimeError('the model is not the one this release names')


def _digest(path):
    with open(path, 'rb') as file:
        return hashlib.file_digest(file, 'sha256').hexdigest()


def _convert(program, came, file, wanted):
    """`file`, only when it is what the release says; what came in goes either way."""
    fresh = file.with_name(file.name + '.new')
    try:
        ran = subprocess.run([str(program), 'convert', str(came), str(fresh)], stdin=subprocess.DEVNULL, capture_output=True, timeout=CONVERTS, env={})
        if ran.returncode or _digest(fresh) != wanted['sha256']:
            raise RuntimeError('the model could not be made ready on this computer')
        os.replace(fresh, file)
    except subprocess.TimeoutExpired:
        raise RuntimeError('the model took too long to be made ready on this computer') from None
    finally:
        for left in (came, fresh, fresh.with_name(fresh.name + '.part')):
            left.unlink(missing_ok=True)


def _clear(current):
    """The model in use and the one before it stay, for going back; unfinished ones of other releases go."""
    models = sorted((f for f in current.parent.glob('model-*') if f != current), key=lambda f: f.stat().st_mtime, reverse=True)
    whole = [f for f in models if not f.suffix]
    for file in [*whole[1:], *(f for f in models if f.suffix)]:
        file.unlink(missing_ok=True)
