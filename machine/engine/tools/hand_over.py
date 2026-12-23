"""hand_over: the way out for a to-do that needs something only OpenClaw has. The run ends, and the app starts the to-do again
there at once (App.preparation_step), with this run's notes (sessions.handed) and its steps. From then on that to-do stays there
(Runner.better_there). What OpenClaw has and we don't is in THERE; tests/test_engine_tool_lists.py holds it next to OpenClaw's own list."""
from __future__ import annotations

import json

from machine.engine import kinds
from machine.engine.sessions import HAND_OVER as NAME

LAYER = 3
THERE = {  # {what it is for: OpenClaw's tools for it}; one this kind of run has here, or that the owner switched off, isn't named to it
    'work in a browser (a page behind a sign-in, or that needs clicking or filling in)': ('browser', 'assistant_browser_step'),
    'make a picture, music, a video or speech': ('image_generate', 'music_generate', 'video_generate', 'tts', 'talk_voice'),
    'plan a job in OpenClaw’s own schedule': ('automations', 'cron'),
    'reach the owner’s paired phone or other computer, or files on it': ('nodes', 'computer', 'file_fetch', 'file_write', 'dir_list', 'dir_fetch', 'mobile_ui'),
    'read or write to the owner’s other chats in OpenClaw, or its helpers': (
        'sessions', 'sessions_create', 'sessions_history', 'sessions_list', 'sessions_search', 'sessions_send', 'sessions_spawn', 'sessions_yield', 'subagents', 'agents_list', 'agents_wait',
        'conversations_list', 'conversations_send', 'conversations_turn'),
    'search X': ('x_search',),
    'use its research, meeting transcripts or Python on another server': ('deep_research', 'transcripts', 'code_execution'),
    'use a tool of a plugin the owner added to OpenClaw, or change OpenClaw itself because the owner asks for it': ('gateway', 'plugins', 'openclaw', 'secrets', 'skill_workshop'),
}
ABOUT = (
    'Hands this whole to-do to OpenClaw on this computer, which can do some things you can’t: {}. Only when the to-do can’t be '
    'done without one of those, or without a skill that your instructions say only OpenClaw can open: never because a step failed, something is unclear, or a permission is missing. It ends this run and OpenClaw goes on from your notes, '
    'so finish what you can’t hand over first (a command still running is stopped).')
TAKES = {'type': 'object', 'additionalProperties': False, 'required': ['needs', 'notes'], 'properties': {
        'needs': {'type': 'string', 'description': 'What it needs there, in a few words'},
        'notes': {'type': 'string', 'description': 'What is done already and must not be done again, the facts found with their event ids, files made with their full paths, drafts word for word, and what is left'}}}


def has(name):
    return name == NAME


def tools(kind, owner_choices=None):
    here = set(kinds.KINDS[kind].tools if kind in kinds.KINDS else ())
    if owner_choices and owner_choices.off_there('browser'):  # OpenClaw has none either
        here.add('browser')
    elif owner_choices and owner_choices.off('browser'):  # only ours is held back
        here.discard('browser')
    return [{'name': NAME, 'description': ABOUT.format('; '.join(use for use, names in THERE.items() if not here & set(names))), 'parameters': TAKES}]


def looks(name, params):
    return False


def do(run, name, params):
    needs, notes = (str(params.get(k) or '').strip() for k in ('needs', 'notes'))
    if not needs or not notes:
        raise ValueError('hand_over needs `needs` and `notes`: whoever goes on has only those.')
    return json.dumps({'handed_over': True})


def went(name, output):
    """Whether this call ended its run."""
    try:
        return name == NAME and json.loads(output).get('handed_over') is True
    except (ValueError, AttributeError):
        return False
