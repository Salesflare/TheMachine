"""SKILL.md files: their header, where OpenClaw keeps those of its own, and which of them are on without it.

OpenClaw's list (`openclaw skills list`) is kept in skills-catalog.json next to the database (core.py Catalog). On a Machine that
works without OpenClaw it stays as last read, and so does which skills were on; its folders stay too. What the owner turns
on or off from then on is ours: `chosen` in that file, {name: on}. OpenClaw's own settings are only read. Once OpenClaw is back, it says."""
from __future__ import annotations

import re
from pathlib import Path

FRONTMATTER = re.compile(r'\A---\s*\n(.*?)\n---\s*\n?', re.S)
CAME = ('openclaw-bundled', 'openclaw-custodian')
DEEP = 3     # folders down a skill is looked for


def header(text):
    """A SKILL.md's top-level header fields as text: `key: value`, quoted values, and `>` or `|` blocks. Nested fields
    (metadata, tools) come back as the key with an empty value, so their presence shows; they are never used."""
    found = FRONTMATTER.match(text or '')
    fields, key, block = {}, None, None
    for line in (found.group(1).splitlines() if found else []):
        if block is not None and (line.startswith((' ', '\t')) or not line.strip()):
            block.append(line.strip())
            fields[key] = ' '.join(b for b in block if b) if style == '>' else '\n'.join(block).strip()
            continue
        block = None
        if line.startswith((' ', '\t', '#', '-')) or ':' not in line:
            continue
        key, _, value = line.partition(':')
        key, value = key.strip(), value.strip()
        if value[:1] in ('>', '|'):
            style, block, fields[key] = value[0], [], ''
            continue
        if len(value) >= 2 and value[0] == value[-1] and value[0] in '"\'':
            value = value[1:-1]
            if line.strip().endswith('"'):
                value = value.replace('\\"', '"')
        fields[key] = value
    return fields


def folders(source, config, found, state, workspace):
    """Where OpenClaw keeps the skills of a source (docs/tools/skills.md, Loading order)."""
    package = (config or {}).get('openclaw_package_dir')
    package = Path(package).expanduser() if package else None
    if source == 'openclaw-extra':
        more = ((found.get('skills') or {}).get('load') or {}).get('extraDirs') or []
        return [*(Path(d).expanduser() for d in more if isinstance(d, str)), state / 'plugin-skills']
    if source in CAME:
        return [package / ('skills' if source == 'openclaw-bundled' else 'custodian-skills')] if package else []
    return {'openclaw-workspace': [workspace / 'skills'], 'agents-skills-project': [workspace / '.agents/skills'], 'agents-skills-personal': [Path.home() / '.agents/skills'],
            'openclaw-managed': [state / 'skills'], 'openclaw-workshop': [state / 'agents/main/agent/workshop-skills']}.get(source, [])


def named(file, name):
    try:
        with file.open(encoding='utf-8', errors='replace') as f:
            return header(f.read(20_000)).get('name') == name
    except OSError:
        return False


def place(name, places):
    """(folder, the skill's own folder in it) or None. Its folder has its name, or is looked for by the name in its file."""
    for folder in places:
        if named(folder / name / 'SKILL.md', name):
            return folder, name
    for folder in places:
        for deep in range(1, DEEP + 1):
            for file in sorted(folder.glob('*/' * deep + 'SKILL.md')):
                if named(file, name):
                    return folder, str(file.parent.relative_to(folder))
    return None


def hidden(file):
    """Whether it is only for when the owner names it: OpenClaw never offers such a skill to a run."""
    try:
        with file.open(encoding='utf-8', errors='replace') as f:
            return header(f.read(20_000)).get('disable-model-invocation', '').lower() == 'true'
    except OSError:
        return True


def as_chosen(row, chosen, entries):
    """A skill of the kept list as it is now: turned on or off since, here (chosen) or in OpenClaw's settings (entries)."""
    name = row.get('name')
    entry = entries.get(row.get('skillKey') or name) if isinstance(entries, dict) else None
    on = chosen.get(name) if name in chosen else entry.get('enabled') if isinstance(entry, dict) else None
    if not isinstance(on, bool) or on is (row.get('disabled') is not True):
        return row
    needs = row.get('missing') if isinstance(row.get('missing'), dict) else {}
    ready = on and not any(needs.values()) and row.get('blockedByAllowlist') is not True and row.get('blockedByAgentFilter') is not True
    return {**row, 'disabled': not on, 'eligible': ready, 'modelVisible': ready}
