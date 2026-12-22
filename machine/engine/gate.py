"""The one tool a to-do's run has, and what is checked before each call: the same tool, the same refusals and the same
journal as the OpenClaw plugin's (openclaw-plugin/index.ts and review-recovery.ts), kept equal by
tests/test_own_loop.py. There is no browser, shell or file tool here, so nothing to check for them."""
from __future__ import annotations

import json
from pathlib import Path

import run_stamp

NAME = 'assistant_signals'
SESSION = 'agent:main:assistant-review-preparation-'
ACTIONS = ('status', 'events', 'begin_analysis', 'analysis_page', 'finish_analysis', 'suggest', 'prepare', 'preparation_blocked',
           'preparation_history', 'remember_fact', 'looks_handled', 'handoff_on_it', 'meeting_notes', 'promise', 'related', 'graph',
           'profile_evidence', 'save_profile', 'skills_found', 'correction_sources', 'fix_source', 'bug_offer', 'mail_attachment',
           'slack_read', 'routine_result', 'read_around', 'filter_messages', 'shop_search')
ELSEWHERE = ('begin_analysis', 'analysis_page', 'finish_analysis', 'profile_evidence', 'save_profile', 'skills_found', 'routine_result')
READS = ('status', 'events', 'preparation_history', 'correction_sources', 'shop_search')
# Lookups that change nothing: those asked for in one answer run side by side (runner.py); anything else in its turn
TOGETHER = (*READS, 'related', 'read_around', 'filter_messages')
# Which argument tells the service whose run is asking: set here, whatever the model wrote
BY_JOB = ('preparation_history', 'mail_attachment', 'slack_read')
BY_RUN = ('events', 'related', 'graph', 'status', 'shop_search', 'read_around', 'filter_messages')
STAMPED = ('suggest', 'remember_fact', 'promise', 'graph')
HOST = ('full', '_folder', '_review_session', '_review_read', '_review_run', '_profile_session', '_skills_session', '_notes_session',
        '_routine_session', '_owner_chat', '_prep_run', '_wait', '_held', '_session', '_run', '_released_ids')
JOURNAL = 22_000  # bytes of one call kept in the to-do's steps
RESULT = 60_000   # characters of one result the model gets

TOOL = {'type': 'function', 'name': NAME, 'strict': False,
        'description': (Path(__file__).parent / 'assistant_signals.txt').read_text(encoding='utf-8').strip(),
        'parameters': {'type': 'object', 'additionalProperties': True, 'required': ['action'], 'properties': {
            'action': {'type': 'string', 'enum': list(ACTIONS)},
            'args': {'type': 'object', 'additionalProperties': True, 'description': (
                "For prepare, wait for a date with outcome:'snoozed' and snooze_until; recheck:true runs the check then. Wait for someone with "
                "outcome:'waiting' and optional wait_until (local date/time). Only promise a check you scheduled.")}}}}


class Refused(Exception):
    """This call doesn't run; the model is told why."""


def journal(value):
    text = json.dumps(value, ensure_ascii=False, default=str)
    return value if len(text.encode()) <= JOURNAL else {'clipped': True, 'preview': text[:5000], 'full': 'retained session transcript'}


def host_args(action, args, job, session):
    """The model's arguments without any that only the host may set, and with the ones it does set."""
    args = {k: v for k, v in args.items() if k not in HOST}
    if action in BY_JOB or (action == 'prepare' and args.get('send_now') not in (None, False)):
        args['job_id'] = job
    if action in BY_RUN:
        args['_prep_run'] = job
    if action in ('events', 'related'):
        args['_review_read'] = True
    if action == 'graph':
        args['_review_session'] = session
    if action == 'meeting_notes':
        args['_notes_session'] = session
    if action in STAMPED:
        args.update(_session=session, _run=job)
    return args


def words(problem):
    """A failed action as the model reads it, like the service's own endpoint says it (machine/web/handler.py): its refusals
    are ValueErrors in words meant to be read; of anything else only the kind."""
    if isinstance(problem, KeyError) and problem.args:
        return f'Missing argument {str(problem.args[0])[:60]}: add it and call again.'
    return str(problem)[:2000] if isinstance(problem, ValueError) else f'The Machine could not do this ({type(problem).__name__}).'


def together(name, arguments):
    try:
        return parsed(name, arguments)[0] in TOGETHER
    except Refused:
        return True


def parsed(name, arguments):
    try:
        given = json.loads(arguments or '{}')
    except ValueError:
        raise Refused('The arguments were not valid JSON. Send the call again.') from None
    if name != NAME or not isinstance(given, dict):
        raise Refused(f'There is no such tool. The only one is {NAME}.')
    action = given.pop('action', None)
    if action not in ACTIONS or action in ELSEWHERE:
        raise Refused('That action is not for a to-do’s run.')
    nested = given.pop('args', None)
    return action, {**given, **(nested if isinstance(nested, dict) else {})}


def call(app_action, job, session_job, call_id, name, arguments):
    """One tool call of the model's: checked, journaled, run, journaled again. Returns the text the model gets."""
    try:
        action, args = parsed(name, arguments)
        step = {'job_id': job, 'call_id': call_id}
        admitted = app_action('preparation_tool_intent', {**step, 'tool': NAME, 'tool_action': action,
                                                          'params': journal({'action': action, 'args': args}), 'read_only': action in READS})
        if not admitted.get('active') or admitted.get('refused'):
            raise Refused(str(admitted.get('refused') or admitted.get('reason') or 'This task is no longer running. End this turn.'))
    except Refused as refused:
        return json.dumps({'error': str(refused)}, ensure_ascii=False)
    error, result = None, None
    try:
        sent = host_args(action, args, job, SESSION + session_job)
        with run_stamp.bound(sent):
            result = app_action(action, sent)
        text = json.dumps(result, ensure_ascii=False, default=str)
    except Exception as problem:  # noqa: BLE001 - a failed step is the model's to work with, never the end of the run
        error = words(problem)
        text = json.dumps({'error': error}, ensure_ascii=False)
    app_action('preparation_tool_result', {**step, 'result': journal({'content': [{'type': 'text', 'text': text}]}) if error is None else None, 'error': error})
    return text if len(text) <= RESULT else text[:RESULT] + '\n[… cut here: ask for less at a time, or for the next page]'
