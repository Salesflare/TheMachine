"""The gate every tool call passes: decided on by the one table (tools/policy.py), written into a to-do's steps where today's
runs are, done, and written down again. Without its yes nothing is done, and a gate that breaks allows nothing."""
from __future__ import annotations

import json

from machine.engine import codes, sessions
from machine.engine.tools import addresses, policy
from machine.engine.tools.signals import ACTIONS, HOST, NAME, READS, TOOL  # noqa: F401 - what the engine's own tests compare with the plugin
from machine.text import storable

JOURNAL = 22_000  # bytes of one call kept in the to-do's steps
RESULT = 60_000   # characters of one result the model gets
OVER = 'This task is no longer running. End this turn.'
CUT_SHORT = 'Not finished: the run was stopped while it was looking. That says nothing about the page or the source itself. Do it again if you still need it.'


class Refused(Exception):
    """This call doesn't run; the model is told why."""


def journal(value):
    text = json.dumps(value, ensure_ascii=False, separators=(',', ':'), default=str)
    return value if len(text.encode('utf-8', 'replace')) <= JOURNAL else {'clipped': True, 'preview': text[:5000], 'full': 'retained session transcript'}


def words(problem):
    """A failed step as the model reads it, like the service's own endpoint says it (machine/web/handler.py): its refusals
    are ValueErrors in words meant to be read; of anything else only the kind."""
    if isinstance(problem, KeyError) and problem.args:
        return f'Missing argument {str(problem.args[0])[:60]}: add it and call again.'
    return str(problem)[:2000] if isinstance(problem, ValueError) else f'The Machine could not do this ({type(problem).__name__}).'


def parsed(arguments):
    try:
        given = json.loads(arguments or '{}')
    except ValueError:
        raise Refused('The arguments were not valid JSON. Send the call again.') from None
    given = storable(given)
    if not isinstance(given, dict):
        raise Refused('The arguments must be one JSON object. Send the call again.')
    return given


NOTES = 'Your notes of the work so far:\n\n'  # what engine/src/run.rs fold() puts before the model's own summary, as a message of the user's


def seen(run):
    """The addresses this run read: what it was told, its session's earlier results, and each result as it comes. The
    messages in what it was told count too, as they do in the plugin (outbound-urls.ts notePrompt). Its own notes of a long session
    don't: the model wrote those."""
    if getattr(run, 'seen', None) is None:
        read, asked = addresses.Seen(), {}
        read.prompt(*run.told)
        for item in getattr(run, 'before', ()):
            if item.get('type') == 'message' and item.get('role') == 'user' and not str(item.get('text')).startswith(NOTES):
                read.prompt(sessions.without_own(item.get('text')))
            elif item.get('type') == 'call':
                asked[item.get('id')] = item
            elif item.get('type') == 'result' and item.get('call') in asked:
                call = asked[item['call']]
                read.result(call['name'], call.get('arguments'), opened(item.get('output')))
        run.seen = read
    return run.seen


def opened(text):
    """A result as the tool gave it: its addresses and the page it came from are read from the fields."""
    try:
        return json.loads(text)
    except (TypeError, ValueError):
        return text


def _has(run):
    """The tools of this run, less what the owner switched off."""
    off = getattr(run, 'switched', None)
    return [tool for tool in run.kind.tools if not (off and off.off(tool))]


def call(run, call_id, name, arguments, tool):
    """One call of the model's to a tool (a module of machine/engine/tools; None: no such tool). Returns the text it gets."""
    kind, step = run.kind.name, {'job_id': run.job, 'call_id': call_id}
    writes = policy.RULES[kind].journal
    try:
        if tool is None:
            raise Refused(f'There is no tool {name[:60]}. You have: {", ".join(_has(run))}.')
        params = codes.clean(run, parsed(arguments), codes.PLACE if name == 'browser' else codes.GONE)
        said = policy.load(run.config_path, run.config, web_search=lambda: 'web_search' in _has(run)).decide(kind, name, params, seen(run))
        if said.refused:
            raise Refused(said.refused)
        if writes:
            action = params.get('action')
            admitted = run.act('preparation_tool_intent', {**step, 'tool': policy.plain_name(name), 'tool_action': action if isinstance(action, str) else None,
                                                           **({'hears': True, 'looks': bool(tool.looks(name, params))} if getattr(run, 'hears', False) else {}),
                                                           'params': journal(codes.clean(run, getattr(tool, 'kept_call', lambda _, given: given)(run, params))), **said.marks})
            if not admitted.get('active') or admitted.get('refused'):
                raise Refused(str(admitted.get('refused') or admitted.get('reason') or OVER))
            if said.awaited:
                params['timeoutSeconds'] = policy.command_seconds(kind, params, admitted.get('ahead') is True)
        elif said.awaited:
            params['timeoutSeconds'] = policy.command_seconds(kind, params, True)
        if getattr(run, 'stopped', False) or getattr(run, 'done', None):  # stopped, or out of time, while this was decided
            raise Refused(OVER)
    except Refused as refused:
        return json.dumps({'error': str(refused)}, ensure_ascii=False)
    error = None
    try:
        text = tool.do(run, name, params)
        shown = codes.clean(run, storable(str(text)))  # half an emoji of a text that was cut can't go to the engine, nor in the database
        if shown != text:  # that, or a page or a mail that says the code
            said_so, text = text, type(text)(shown)
            text.__dict__.update(getattr(said_so, '__dict__', {})) if type(text) is not str else None
        run.seen.result(name, params, opened(text))
    except Exception as problem:  # noqa: BLE001 - a failed step is the model's to work with, never the end of the run
        # what a stop cut short is no slow page or dead site: the run after this one reads it, and believed that
        error = CUT_SHORT if getattr(run, 'stopped', False) and tool.looks(name, params) else storable(words(problem))
        text = json.dumps({'error': error}, ensure_ascii=False)
    if writes:
        text_kept, error = (codes.clean(run, getattr(tool, 'kept_text', lambda _, words: words)(run, words)) for words in (text, error))
        kept = {'result': None, 'error': error[:2000]} if error else {'result': journal({'content': [{'type': 'text', 'text': text_kept}]})}
        if stands := None if error else getattr(text, 'stands', None):  # beside the words: a long page's are cut, and most say nothing of it
            tab = stands['tab'] and {key: codes.clean(run, tool.kept_text(run, value)) if isinstance(value, str) else value for key, value in stands['tab'].items()}
            kept['result'] = {**kept['result'], 'stands': {**stands, 'tab': tab}}
        run.act('preparation_tool_result', {**step, **kept})
    return text if len(text) <= RESULT else text[:RESULT] + '\n[… cut here: ask for less at a time, or for the next page]'
