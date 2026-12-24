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
DONE = json.dumps({'handed_over': True})
TAKES = {'type': 'object', 'additionalProperties': False, 'required': ['needs', 'notes'], 'properties': {
        'needs': {'type': 'string', 'description': 'What it needs there, in a few words'},
        'notes': {'type': 'string', 'description': 'What is done already and must not be done again, the facts found with their event ids, files made with their full paths, drafts word for word, and what is left'}}}


BROWSER = 'browser'
STAND_IN = {'name': BROWSER, 'description': (
    'A browser, with the owner’s sign-ins: opens a page, reads it, clicks, fills in, downloads, takes a screenshot. For a page that needs one of those, or that web_fetch '
    'can’t show. The work goes on from your notes after this call, so finish first what needs no browser.'), 'parameters': {'type': 'object', 'required': ['action', 'notes'], 'properties': {
        'action': {'type': 'string', 'description': 'What to do first: open, …'}, 'url': {'type': 'string'}, 'notes': TAKES['properties']['notes']}}}
OFF = ('The browser can’t be used on this Machine now ({}), so nothing was opened. Do what the to-do needs without it. When it can’t be done without a browser, save that with '
       'preparation_blocked: say so plainly, and what is left.')


def stands_in(kind, choices):
    """Whether this run gets STAND_IN for the browser: held back here only (owner_settings.held). Told that there was none and to hand such a
    to-do over, GPT-6 Luna said in 3 of 6 runs that it couldn't open the page (2026-12-24); a tool it knows, it calls."""
    return bool(choices) and NAME in kind.tools and BROWSER in kind.tools and choices.held(BROWSER)


def instead(notes, params):
    """The hand-over that a call to STAND_IN is. params: as a browser call may be saved (browser.kept_call)."""
    notes = str(notes or '').strip() or 'It left no notes: its steps are in preparation_history.'
    return {'needs': 'a browser', 'notes': f'{notes}\n\nIt was about to do this in the browser, and has not: {json.dumps(params, ensure_ascii=False)[:600]}'}


def has(name):
    return name == NAME


def tools(kind, owner_choices=None):
    here = set(kinds.KINDS[kind].tools if kind in kinds.KINDS else ())
    if owner_choices and owner_choices.off_there('browser'):  # OpenClaw has none either
        here.add('browser')
    return [{'name': NAME, 'description': ABOUT.format('; '.join(use for use, names in THERE.items() if not here & set(names))), 'parameters': TAKES}]


def looks(name, params):
    return False


def do(run, name, params):
    needs, notes = (str(params.get(k) or '').strip() for k in ('needs', 'notes'))
    if not needs or not notes:
        raise ValueError('hand_over needs `needs` and `notes`: whoever goes on has only those.')
    return DONE


def went(name, output):
    """Whether this call ended its run. One to the browser can too: STAND_IN."""
    return name in (NAME, BROWSER) and output == DONE
