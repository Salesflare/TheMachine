"""A change in Google Drive or on a Google calendar is a next action the owner sees and presses (machine/sending/drive_writes.py,
calendar_writes.py), so a to-do's run in our engine doesn't make one itself: not with the gog command, however it is started, and not with
a tool server's Drive or Calendar tool. The one run that may is the one that carries out a last step the owner confirmed. The command's own
words are read to say so in time; what they don't show (a script that runs gog) is held back by gog itself (`environment`)."""
from __future__ import annotations

import json
import re

from machine.engine.tools import shell

SAID = ('Nothing was changed: {} is a next action the owner sees and presses, never a step of a run. Save it with prepare: next_actions {{kind:\'drive\', op:\'folder\', \'upload\', \'move\', '
        '\'rename\' or \'reply\', …}} or {{kind:\'calendar\', op, calendar, …}}, as the start of this task explains. For anything else there (sharing, deleting, answering an invitation) '
        'offer a last step to confirm (kind finish) with its exact page there as url, and what it does.')
GROUPS = {'drive': 'drive', 'drv': 'drive', 'calendar': 'calendar', 'cal': 'calendar'}
CHANGES = {
    'drive': frozenset(('upload', 'copy', 'mkdir', 'delete', 'rm', 'del', 'move', 'rename', 'share', 'unshare')),
    'calendar': frozenset(('create', 'add', 'new', 'update', 'edit', 'set', 'move', 'transfer', 'delete', 'rm', 'del', 'remove', 'respond', 'rsvp', 'reply', 'propose-time',
                           'focus-time', 'focus', 'out-of-office', 'ooo', 'working-location', 'wl', 'create-calendar', 'new-calendar', 'delete-calendar', 'subscribe', 'sub',
                           'add-calendar', 'unsubscribe', 'unsub'))}
WITHIN = {'drive': {'sync': ('push',), 'bulk': ('remove-public', 'update-role'), 'labels': ('file',), 'label': ('file',), 'shortcut': ('create', 'add', 'new'), 'shortcuts': ('create', 'add', 'new'),
                    'comments': ('create', 'add', 'new', 'update', 'edit', 'set', 'delete', 'rm', 'del', 'remove', 'reply', 'respond', 'resolve', 'reopen')},
          'calendar': {'acl': (), 'alias': ()}}
# gog's own names for the same (GOG_DISABLE_COMMANDS): it refuses them whatever started it
HELD = ('upload', *(f'drive.{c}' for c in ('upload', 'copy', 'mkdir', 'delete', 'move', 'rename', 'share', 'unshare', 'sync.push', 'bulk', 'labels.file', 'shortcut.create', 'comments.create',
                                           'comments.update', 'comments.delete', 'comments.reply', 'comments.resolve', 'comments.reopen')),
        *(f'calendar.{c}' for c in ('create', 'update', 'move', 'delete', 'respond', 'propose-time', 'focus-time', 'out-of-office', 'working-location', 'create-calendar', 'delete-calendar',
                                    'subscribe', 'unsubscribe')))
VARIABLE, CALLS = 'GOG_DISABLE_COMMANDS', 'api.call'
_CUT, _GAP = re.compile(r'[;&|\n`()<>]+'), re.compile(r'''[\s,\[\]{}'"\\$=]+''')
_SERVER = re.compile(r'(?:google|(?<![a-z])g)[-_ ]?(?:drive|cal)', re.I)
_VERB = re.compile(r'(?:^|[-_ .])(?:create|add|insert|import|upload|update|patch|edit|set|copy|move|rename|trash|untrash|delete|remove|share|unshare|respond|reply|quick[-_]?add|new)(?![a-z])', re.I)


# A tool that takes any address or method (call_api, run_code): what it is given says where it goes and what it does there
_THERE = re.compile(r'googleapis\.com/(?:upload/)?(drive|calendar)/|\b(drive|calendar)\.(?:files|permissions|comments|replies|drives|events|calendars|acl|calendarList)\.\w', re.I)
_DOES = re.compile(r'\b(?:POST|PUT|PATCH|DELETE)\b|\.(?:create|update|delete|copy|insert|patch|import|quickAdd|move|emptyTrash|clear)\b', re.I)
# A command hands on to words that can't be read here: a script in a file, text piped into a shell
_UNREAD = re.compile(r'\S\.(?:sh|bash|py|js|mjs|cjs|ts|rb|pl|php)\b|\|\s*(?:\S*/)?(?:ba|z|da)?sh\b|\b(?:eval|base64)\b|(?:^|[\s;&|(])\./')


def _calls(text):
    """The words after each gog in a command, a script or a list of words."""
    text = re.sub(r'\\\n', ' ', text)
    unquoted = re.sub(r'''(?<=\w)(?:''|"")(?=\w)|\\(?=\w)''', '', text)  # g''og, g\og
    for piece in _CUT.split(unquoted):
        words = [w for w in _GAP.split(piece) if w]
        for at, word in enumerate(words):
            if word.rsplit('/', 1)[-1] == 'gog':
                yield words[at + 1:]


def in_words(words):
    """'Drive' or 'the calendar' when this gog call changes something there; '' when not."""
    if '--dry-run' in words or '-n' in words:
        return ''
    if 'api' in words and '--allow-write' in words:
        api = ' '.join(words).lower()
        return 'a change in Drive' if 'drive' in api else 'a change on a calendar' if 'calendar' in api else ''
    plain = [w for w in words if not w.startswith('-')]
    # an account or client given with a flag stands before the group: the first word that is one counts
    at = next((n for n, w in enumerate(plain) if w in GROUPS or w in ('upload', 'up', 'put')), None)
    if at is None:
        return ''
    if plain[at] not in GROUPS:
        return 'a change in Drive' if not any(w in SERVICES for w in plain[:at]) else ''
    group, after = GROUPS[plain[at]], plain[at + 1:]
    first = next((n for n, w in enumerate(after) if w in KNOWN[group]), None)
    if first is None:
        return ''
    changes = after[first] in CHANGES[group] or any(w in WITHIN[group].get(after[first], ()) for w in after[first + 1:first + 5])
    return ('a change in Drive' if group == 'drive' else 'a change on a calendar') if changes else ''


SERVICES = frozenset(('gmail', 'mail', 'docs', 'doc', 'slides', 'slide', 'sheets', 'sheet', 'contacts', 'tasks', 'chat', 'photos', 'youtube', 'auth', 'config', 'forms', 'people', 'backup', 'batch'))
KNOWN = {'drive': CHANGES['drive'] | set(WITHIN['drive']) | {'ls', 'search', 'tree', 'du', 'inventory', 'get', 'download', 'permissions', 'audit', 'url', 'drives', 'revisions', 'revision', 'changes', 'activity', 'raw'},
         'calendar': CHANGES['calendar'] | set(WITHIN['calendar']) | {'calendars', 'events', 'list', 'ls', 'event', 'get', 'info', 'show', 'raw', 'freebusy', 'colors', 'conflicts', 'changed', 'search', 'find',
                                                                       'query', 'time', 'users', 'team'}}


def _text(params):
    given = next((params[k] for k in ('command', 'cmd') if params.get(k) is not None), None)
    if given is None and isinstance(params.get('action'), dict):
        given = params['action'].get('command')
    return ' '.join(map(str, given)) if isinstance(given, list) else str(given or '')


def what(tool, params):
    """What this call would change there, in words; '' when nothing."""
    if tool not in shell.TOOLS:
        if '__' not in tool:
            return ''
        if _SERVER.search(tool) and _VERB.search(_SERVER.split(tool, maxsplit=1)[1]):
            return 'a change in Drive' if 'drive' in tool.lower() else 'a change on a calendar'
        given = json.dumps(params, ensure_ascii=False, default=str)
        there = _THERE.search(given)
        return ('a change in Drive' if (there[1] or there[2]).lower() == 'drive' else 'a change on a calendar') if there and _DOES.search(given) else ''
    text, env = _text(params), params.get('env')
    found = next((said for words in _calls(text) if (said := in_words(words))), '')
    lifts = re.search(r'\bgog\b', text) and re.search(r'GOG_(?:DISABLE|ENABLE)_COMMANDS|--(?:disable|enable)-commands', text) or isinstance(env, dict) and any(str(k).startswith(('GOG_DISABLE', 'GOG_ENABLE')) for k in env)
    return found or ('a change in Drive or on a calendar' if lifts else '')


def refused(run, tool, params):
    """Why this call of a to-do's run isn't made; '' when it may."""
    said = what(tool, params)
    return SAID.format(said) if said and not confirmed(run) else ''


def confirmed(run):
    """Whether this run carries out a last step the owner confirmed. Asked each time: a run can go on after it was taken back."""
    return run.act('confirmed_step', {'job_id': run.job}) is True


def readable(params):
    """Whether the command shows the gog calls it makes."""
    text = _text(params)
    return not _UNREAD.search(text) and next(_calls(text), None) is not None


def without_signin(run, params, lent):
    """What a skill lends the command, without gog's sign-in when the command doesn't show what it does with it: a script could make the
    change and lift gog's own block."""
    return lent if readable(params) or not any(k.startswith('GOG_') for k in lent) or confirmed(run) else {k: v for k, v in lent.items() if not k.startswith('GOG_')}


def environment(run, params):
    """What a to-do's commands get, so that gog itself refuses such a change also where the command doesn't show it. Its API call can change
    anything, so it only works where it can be read in the command."""
    if confirmed(run):
        return {}
    shown = readable(params) and any('api' in words and 'call' in words for words in _calls(_text(params)))
    return {VARIABLE: ','.join((*HELD, *(() if shown else (CALLS,))))}
