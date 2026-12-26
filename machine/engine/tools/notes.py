"""owner_notes: the owner's notes and documents, in the to-do's own area, by the actions `assistant note-find`, `note`, `doc-find` and `doc`
ask the app too (machine/app/obsidian.py, machine/app/docs.py). As a tool there is no program to start for each question. Only reading; a
run whose owner has no such connection isn't told of it, and OpenClaw's runs keep the commands."""
from __future__ import annotations

import json
import re

from machine.abilities import DOC_SERVICES
from machine.kinds import KINDS

NAME, ANSWER = 'owner_notes', 40_000
FIND_NOTE, NOTE, FIND_DOC, DOC = 'find_note', 'note', 'find_doc', 'doc'
SERVICES = {row['service'] for row in KINDS.values() if row['notes']} | set(DOC_SERVICES)
LOOKS = {FIND_NOTE: ('note_find', {'query': 'words'}), NOTE: ('note_read', {'id': 'id'}),
         FIND_DOC: ('doc_find', {'query': 'words'}), DOC: ('doc_text', {'file': 'file_id', 'event': 'event_id', 'range': 'range'})}
JOB = r' --job <job id>'
# The commands as a start message and the app's own answers name them -> the same question to this tool
COMMANDS = ((r"assistant note-find '<([^>]*)>'" + JOB, r'owner_notes look find_note, query <\1>,'),
            (r'assistant note <id>' + JOB, r'owner_notes look note, id <id>'),
            (r"assistant doc-find '<words>'" + JOB, r'owner_notes look find_doc, query <words>,'),
            (r'assistant doc --file <([^>]*)>' + JOB, r'owner_notes look doc, file <\1>'))


def told(text):
    """That text for a run that has this tool: where it names a command, the tool."""
    for command, tool in COMMANDS:
        text = re.sub(command, tool, text)
    return text


def has(name):
    return name == NAME


def tools(kind, owner_choices=None):
    if not getattr(owner_choices, 'notes', False):
        return []
    return [{'name': NAME, 'description': (
        'The owner’s own notes and documents, in this to-do’s area. It only reads. find_note: notes that match query (a few words), by meaning too; '
        'note: one whole, by its id; find_doc: documents that match query; doc: one’s text, by file (its id) or event (the id of its doc event), and '
        'range for a part of a sheet ("Tab!A1:H50"). Use this, not the assistant command.'),
        'parameters': {'type': 'object', 'additionalProperties': False, 'required': ['look'], 'properties': {
            'look': {'type': 'string', 'enum': list(LOOKS)}, 'query': {'type': 'string'}, 'id': {'type': 'integer'}, 'file': {'type': 'string'},
            'event': {'type': 'integer'}, 'range': {'type': 'string'}}}}]


def looks(name, params):
    return True


def do(run, name, params):
    look = params.get('look')
    if not isinstance(look, str) or look not in LOOKS:
        raise ValueError('look is one of: ' + ', '.join(LOOKS))
    action, takes = LOOKS[look]
    asked = {there: params[here] for here, there in takes.items() if params.get(here) not in (None, '')}
    if not asked:
        raise ValueError(f'{look} needs ' + ' or '.join(here for here in takes if here != 'range') + '.')
    text = told(json.dumps(run.act(action, {**asked, 'job_id': run.job}), ensure_ascii=False, separators=(',', ':'), default=str))
    return text if len(text) <= ANSWER else text[:ANSWER] + f'\n[cut: {len(text) - ANSWER} of {len(text)} characters left out]'
