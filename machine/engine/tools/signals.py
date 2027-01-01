"""assistant_signals: the app's own actions, for every kind of run. The same tool with the same refusals as the OpenClaw
plugin's (openclaw-plugin/index.ts); tests/test_engine_gate.py puts the same calls through both. The app says whose run is
asking, whatever the model wrote (host_args)."""
from __future__ import annotations

import contextlib
import json
import threading
from pathlib import Path

from machine.runs import run_stamp
from machine.engine.tools import policy
from machine.routines import finding_run

NAME = policy.SIGNALS
ACTIONS = (*policy.ACTIONS, policy.SHOP, policy.ROUTINES)
READS = ('status', 'events', 'preparation_history', 'correction_sources', policy.SHOP)
# Lookups that change nothing: those asked for in one answer run side by side (runner.py); anything else in its turn
TOGETHER = frozenset((*READS, 'related', 'read_around', 'filter_messages'))
HOST = ('full', '_folder', '_review_session', '_review_read', '_review_run', '_profile_session', '_skills_session', '_notes_session',
        '_routine_session', '_owner_chat', '_prep_run', '_wait', '_held', '_session', '_run', '_released_ids', '_context')
STAMPED = ('suggest', 'remember_fact', 'promise', 'graph')
# Actions of one kind of run only, and what another kind's call reads
ONLY = {
    'preparation_history': ('preparation', 'History belongs to the current preparation'),
    'mail_attachment': ('preparation', 'Attachments are read for a to-do’s own run'),
    'slack_read': ('preparation', 'Slack conversations are read for a to-do’s own run'),
    'skills_found': ('skills', 'Only the Find my skills turn reports skills'),
    'routine_result': ('routine', 'Only a routine’s own run reports its result'),
}
SAVE_NOW = 'You have read enough. Save now what you have with page_save, and say in missing what you could not find.'
ANSWER_NOW = 'You have read enough. Call finding_result now with what you have, and say in it what you could not find.'
UNSEEN = 'Only the owner sends: save the draft without send_now, for them to read and tap Send'

TOOL = {'name': NAME,
        'description': (Path(__file__).parents[1] / 'assistant_signals.txt').read_text(encoding='utf-8').strip(),
        'parameters': {'type': 'object', 'additionalProperties': True, 'required': ['action'], 'properties': {
            'action': {'type': 'string', 'enum': list(ACTIONS)},
            'args': {'type': 'object', 'additionalProperties': True, 'description': (
                "For prepare, wait for a date with outcome:'snoozed' and snooze_until; recheck:true runs the check then. Wait for someone with "
                "outcome:'waiting' and optional wait_until (local date/time). Only promise a check you scheduled.")}}}}


# What a page's run is told of it, and all it may pass: nothing that reads a mailbox live or by another way
PAGE_TOOL = ('Read the owner’s messages, notes and meetings. events: account_ids (["all"] for every one), and a query with semantic:true (by meaning and words) or event_ids (to read '
             'some whole, all in one call); limit. related: event_ids and account_ids, for what is close to them. read_around: account_ids and event_id, for the messages before and '
             'after it in its conversation. filter_messages: account_ids and any of person, sent_by (owner or others), after and before (YYYY-MM-DD), channel, words, order, limit. '
             'Ask for all you need in one answer: up to 4 calls side by side.')
PAGE_ARGS = frozenset(('account_ids', 'query', 'semantic', 'event_ids', 'event_id', 'limit', 'body_offset', 'row_offset', 'exclude_event_ids', 'kinds', 'before', 'after',
                       'person', 'sent_by', 'channel', 'words', 'order', 'area', 'same_conversation_as'))


OPTIONS = ('order', 'channel', 'kinds', 'sent_by', 'limit', 'after', 'before')  # that only narrow or order what a lookup finds


def page_look(run, action, sent):
    """A page's lookup. An option that can't be read is left out, not the whole search, and the answer names it. Words that no message has all
    of (a list of other words for the same) are looked for by any of them."""
    sent, ignored = {k: ' '.join(map(str, v)) if k in ('query', 'words') and isinstance(v, list) else v for k, v in sent.items()}, []
    while True:
        try:
            answer = run.act(action, sent)
            break
        except ValueError as error:
            name = (str(error).split() or [''])[0].rstrip(':')
            if name not in OPTIONS or name not in sent:
                raise
            ignored.append(name)
            sent = {k: v for k, v in sent.items() if k != name}
    words = str(sent.get('words') or '').strip()
    if action == 'filter_messages' and len(words.split()) > 1 and isinstance(answer, dict) and not answer.get('messages'):
        if any(sent.get(k) for k in ('person', 'sent_by', 'after', 'before', 'channel', 'same_conversation_as')):
            return {**answer, 'note': 'No message here has all of these words. Give one or two, or none.'}
        answer = run.act('events', {k: v for k, v in sent.items() if k in ('account_ids', '_page_run', '_finding_run', '_review_read')} | {'query': words, 'semantic': True, 'limit': 12})
    return {**answer, 'not_used': ignored} if ignored and isinstance(answer, dict) else answer


def page_read(run, action, answer):
    """Kept for the line under a page's table (page_save): which messages the run was given, and whether its last list had more."""
    if not isinstance(answer, dict):
        return
    rows = [r for k in ('events', 'messages') if isinstance(answer.get(k), list) for r in answer[k]]
    run.page_ids = getattr(run, 'page_ids', set()) | {r['id'] for r in rows if isinstance(r, dict) and type(r.get('id')) is int}
    if action == 'filter_messages':
        run.page_more = bool(answer.get('more'))


# Lookups at once, of all runs together: a model can ask for dozens in one answer, and each reads the database
_lookups = threading.BoundedSemaphore(8)


def has(name):
    return name == NAME


def tools(kind, owner_choices=None):
    if kind == 'preparation':
        return [TOOL]
    # Only what can work in this kind of run: no action it would be refused
    actions = [a for a in policy.RULES[kind].actions if ONLY.get(a, (kind,))[0] == kind]
    given = TOOL['parameters']
    if kind in ('page', 'finding'):
        return [{**TOOL, 'description': PAGE_TOOL, 'parameters': {**given, 'properties': {'action': {'type': 'string', 'enum': actions}, 'args': {'type': 'object', 'additionalProperties': True}}}}]
    return [{**TOOL, 'parameters': {**given, 'properties': {**given['properties'], 'action': {'type': 'string', 'enum': actions}}}}]


def looks(name, params):
    return params.get('action') in TOGETHER if isinstance(params.get('action'), str) else True


def host_args(kind, action, args, job, session):
    """The model's arguments without any that only the host may set, and with the ones it does set."""
    args = {k: v for k, v in args.items() if k not in HOST}
    only, why = ONLY.get(action, (kind, ''))
    if only != kind:
        raise ValueError(why)
    if kind == 'page':
        return {**{k: v for k, v in args.items() if k in PAGE_ARGS}, '_page_run': job, '_review_read': True}
    if kind == 'finding':  # its connections and its area are the app's to say, whatever the model wrote
        return {**{k: v for k, v in args.items() if k in PAGE_ARGS}, **finding_run.reads(job), '_finding_run': job, '_review_read': True}
    todo = kind == 'preparation'
    if action in ('preparation_history', 'mail_attachment', 'slack_read'):
        args['job_id'] = job
    if action == 'prepare' and args.get('send_now', False) is not False:
        if not todo:
            raise ValueError(UNSEEN)
        args['job_id'] = job
    if action in ('events', 'related', 'read_around', 'filter_messages', 'graph', 'status', policy.SHOP, policy.ROUTINES):
        if todo:
            args['_prep_run'] = job
        if kind == 'routine':
            args['_routine_session'] = session
    if kind == 'profile' and action in ('save_profile', 'profile_evidence'):
        args['_profile_session'] = session
    if action == 'skills_found':
        args['_skills_session'] = session
    if action == 'routine_result':
        args['_routine_session'] = session
    if action in ('events', 'related'):
        args['_review_read'] = True
    if action in ('graph', 'begin_analysis', 'finish_analysis') or (action == 'status' and kind == 'review'):
        args['_review_session'] = session
    if action == 'meeting_notes':
        args['_notes_session'] = session
    owns = kind in ('preparation', 'review')  # the kinds whose run the plugin ties to what it writes
    if action in ('begin_analysis', 'finish_analysis') and owns:
        args['_review_run'] = job
    if action in STAMPED:
        args.update(_session=session, **({'_run': job} if owns else {}))
    return args


def do(run, name, params):
    params = dict(params)
    action, nested = params.pop('action', None), params.pop('args', None)
    if not isinstance(action, str) or action not in policy.RULES[run.kind.name].actions:
        raise ValueError(f'No action {json.dumps(action, ensure_ascii=False)[:60]} here. Use one of: ' + ', '.join(tools(run.kind.name)[0]['parameters']['properties']['action']['enum']))
    if getattr(run, 'spent', False):  # Kind.tokens
        raise ValueError(ANSWER_NOW if run.kind.name == 'finding' else SAVE_NOW)
    sent = host_args(run.kind.name, action, {**params, **(nested if isinstance(nested, dict) else {})}, run.job, run.kind.session + run.session)
    if run.kind.name == 'page':
        run.act('page_doing', sent)  # the line on the page that says what happens now
    with run_stamp.bound(sent), _lookups if looks(run.kind.name, {'action': action}) else contextlib.nullcontext():
        answer = page_look(run, action, sent) if run.kind.name in ('page', 'finding') else run.act(action, sent)
        if run.kind.name == 'page':
            page_read(run, action, answer)
        return json.dumps(answer, ensure_ascii=False, separators=(',', ':'), default=str)
