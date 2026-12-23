"""The skills OpenClaw offers a run, for the start of a run in our own engine: a name, a short line and the file, which `read`
opens. Which ones is OpenClaw's own answer (modelVisible), as the app has it on disk and reads it again every half hour
(machine/skills/core.py Catalog); nothing is asked here, so no run waits for it. The Machine's own skills are left out: the app names
those itself, with what they are for (follow_ups.prep_skill_note).

What can't be followed keeps the run on OpenClaw (`doubts`, for owner_settings.keeps): a list we don't have, a skill whose
file isn't where its source says, and a skill OpenClaw lends a key of its own for the time of a run."""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

from machine.skills import core as skills

LAYER = 3
MOST = 2200  # characters of the whole part
# characters of a skill's line: (the owner's own, those that came with OpenClaw), the first that fits. Names always stay
LINES = (90, 90), (90, 50), (70, 35), (70, 0), (50, 0), (35, 0), (0, 0)
CAME = ('openclaw-bundled', 'openclaw-custodian')
DEEP = 3     # folders down a skill is looked for
HEAD = ('Ways to do certain work, written down. When one is for this work, open its file with `read` first and follow it; '
        'it never allows sending. Files: <folder>/<name>/SKILL.md')


@dataclass
class Skills:
    text: str = ''
    doubts: dict = field(default_factory=dict)  # {why: the tools it is about}


def _folders(source, config, found, state, workspace):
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


def _named(file, name):
    try:
        with file.open(encoding='utf-8', errors='replace') as f:
            return skills.header(f.read(20_000)).get('name') == name
    except OSError:
        return False


def _place(name, folders):
    """(folder, the skill's own folder in it) or None. Its folder has its name, or is looked for by the name in its file."""
    for folder in folders:
        if _named(folder / name / 'SKILL.md', name):
            return folder, name
    for folder in folders:
        for deep in range(1, DEEP + 1):
            for file in sorted(folder.glob('*/' * deep + 'SKILL.md')):
                if _named(file, name):
                    return folder, str(file.parent.relative_to(folder))
    return None


def _short(line, most):
    line = ' '.join(str(line or '').split())
    if len(line) <= most:
        return line
    return line[:most].rsplit(' ', 1)[0].rstrip(' ,.;:') + '…' if most > 15 else ''


def _written(groups, own_most, came_most):
    out = [HEAD]
    for (came, folder), rows in groups:
        most = came_most if came else own_most
        out.append(f'In {folder}:')
        lines = [(own if own == name else f'{own} ({name})', _short(about, most)) for name, own, about in rows]
        if any(line for _, line in lines):
            out += [f'- {name}: {line}' if line else f'- {name}' for name, line in lines]
        else:
            out.append(', '.join(name for name, _ in lines))
    return '\n'.join(out)


def of(config, found, state):
    """This Machine's. found: openclaw.json; state: OpenClaw's own folder."""
    out, database = Skills(), (config or {}).get('database')
    if not database:
        return out
    try:
        rows = json.loads((Path(database).expanduser().parent / 'skills-catalog.json').read_text(encoding='utf-8'))['skills']
        rows = {r['name']: r for r in rows}
    except (OSError, ValueError, KeyError, TypeError):
        out.doubts['the list of skills is not there yet'] = ('read',)
        return out
    workspace = Path((config or {}).get('openclaw_workspace') or state / 'workspace').expanduser()
    for key, entry in ((found.get('skills') or {}).get('entries') or {}).items():
        if isinstance(entry, dict) and entry.get('enabled') is not False and (entry.get('env') or entry.get('apiKey')) and rows.get(key, {}).get('modelVisible') is not False:
            out.doubts[f'skills.entries.{key} has a key of its own'] = ('exec',)
    groups = {}
    for name, row in sorted(rows.items()):
        if row.get('modelVisible') is not True:
            continue
        place = _place(name, _folders(row.get('source'), config, found, state, workspace))
        if not place:
            out.doubts['a skill whose file was not found'] = ('read',)
        elif not (row.get('source') == 'openclaw-workspace' and place[1].split('/')[0] == skills.FOLDER):
            groups.setdefault((row.get('source') in CAME, str(place[0])), []).append((name, place[1], row.get('description')))
    groups = sorted(groups.items())
    if groups:
        out.text = next((text for most in LINES if len(text := _written(groups, *most)) <= MOST), None) or _written(groups, 0, 0)
    return out
