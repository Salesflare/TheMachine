"""The Machine's own skills over MCP (SEP-2640, the extension io.modelcontextprotocol/skills; docs/ai-connections.md,
Skills over MCP): an AI that supports it finds them with skills/list and reads their files as skill:// resources, so a
connected AI has the skills that fit this Machine's tools, with nothing to install.

The files are the ones claude-plugin/skills/files.txt names, as released: the same text every package has
(scripts/skill_package.py), the same for every owner, never anything of theirs. Nothing else in that folder goes out, nor
a listed name that is no regular file there (a symlink, or one behind a symlinked folder). Each carries its digest and size, so a host asks again when one changed.

On by default (config ai_skills_mcp): with it off, initialize says nothing of skills and skills/*
are unknown methods. A leaf module: the App (machine/app/ai_access.py) hands a Skills to ai_access.handle beside the apps."""
from __future__ import annotations

import functools
import hashlib
import logging
import re
from pathlib import Path

from machine import feature_flags

FLAG = 'ai_skills_mcp'
SCHEME = 'skill'
EXTENSION = 'io.modelcontextprotocol/skills'
FOLDER = Path(__file__).resolve().parents[2] / 'claude-plugin' / 'skills'
MIME = 'text/markdown'


def on(config):
    return feature_flags.on(config, FLAG)


def listed(folder):
    """{skill's name: {file: its bytes}} in files.txt's order (a path per line, the core skill first), regular files only."""
    folder, out = Path(folder).resolve(), {}
    for rel in (folder / 'files.txt').read_text(encoding='utf-8').split():
        path = folder / rel
        if path.is_file() and path.resolve() == path:
            name, _, file = rel.partition('/')
            out.setdefault(name, {})[file] = path.read_bytes()
    return out


def entries(folder):
    """{skill's uri: (its entry in skills/list, {file's uri: bytes})}."""
    out = {}
    for name, found in listed(folder).items():
        root = f'{SCHEME}://{name}/'
        files = {root + file: data for file, data in found.items()}
        if root + 'SKILL.md' not in files:
            continue
        head = files[root + 'SKILL.md'].decode('utf-8').split('---\n', 2)[1]
        frontmatter = dict(re.findall(r'^([a-z-]+): (.+)$', head, re.M))
        if not {'name', 'description'} <= frontmatter.keys():
            raise ValueError
        out[root + 'SKILL.md'] = ({'uri': root + 'SKILL.md', 'frontmatter': frontmatter,
                                   'resources': [{'uri': uri, 'digest': 'sha256:' + hashlib.sha256(data).hexdigest(), 'size': len(data)}
                                                 for uri, data in files.items()]}, files)
    return out


@functools.cache
def built():
    return entries(FOLDER)  # this release's: read once


def available():
    try:
        return built()
    except (OSError, ValueError, IndexError) as error:
        logging.getLogger('personal-assistant').warning('ai skills left out error=%s', type(error).__name__)
        return {}


class Skills:
    """An ai_access resource provider with the extension's own methods."""
    scheme = SCHEME
    extension = {EXTENSION: {'directoryRead': False}}
    methods = ('skills/list', 'skills/get')

    def resources(self):
        return [{'uri': uri, 'name': entry['frontmatter']['name'], 'description': entry['frontmatter']['description'], 'mimeType': MIME}
                for uri, (entry, _) in available().items()]

    def read(self, uri):
        data = next((files[uri] for _, files in available().values() if uri in files), None)
        return None if data is None else [{'uri': uri, 'mimeType': MIME, 'text': data.decode('utf-8')}]

    def call(self, method, params):
        """A skills/* result, or None for a skill it doesn't have."""
        if method == 'skills/list':
            return {'skills': [entry for entry, _ in available().values()]}
        uri = params.get('uri')
        found = available().get(uri) if isinstance(uri, str) else None
        return found and {'skill': found[0]}
