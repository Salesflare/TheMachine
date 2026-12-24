"""Search by meaning without a server to set up (`meaning_search` in config.json, off): the `embeddings` block for the small
program this release names in pins/search-pin.json, once machine/app/search_files.py has fetched and checked it and its model.

The record of what was checked is good for one pin only. After an update that names other files there is no block until those
are in, so search is by words meanwhile, and going back to an older release finds what that one had."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from machine import feature_flags
from machine.config import ROOT

FLAG = 'meaning_search'
PIN = ROOT / 'pins' / 'search-pin.json'
DIMS = 256


# What config.example.json gives every installation: nobody chose it, so it is no word against the flag
SHIPPED = {'enabled': False, 'url': 'http://127.0.0.1:8792', 'model': 'embeddinggemma-300m', 'dims': 256}


def wanted(config):
    """The flag is on, and there is no `embeddings` block of the owner's: any other than SHIPPED, also an empty one or one
    that is off, is their word."""
    return feature_flags.on(config, FLAG) and config.get('embeddings', SHIPPED) == SHIPPED and bool(config.get('database'))


def pin():
    """(what the signed release names, the mark of exactly that)."""
    text = PIN.read_bytes()
    return json.loads(text), hashlib.sha256(text).hexdigest()[:16]


def folder(config):
    return Path(config['database']).expanduser().parent / 'search'


def record(config, mark):
    return folder(config) / f'checked-{mark}.json'


def settings(config):
    """{'program', 'file', 'model', 'dims'}, or None: not wanted, or not everything is here yet."""
    if not wanted(config):
        return None
    try:
        found = json.loads(record(config, pin()[1]).read_text(encoding='utf-8'))
        if Path(found['program']).is_file() and Path(found['file']).is_file():
            return {'program': found['program'], 'file': found['file'], 'model': found['model'], 'dims': DIMS, 'closeness_ranking': True}
    except (OSError, ValueError, KeyError, TypeError):
        pass
    return None
