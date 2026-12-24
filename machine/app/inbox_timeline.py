"""What the owner did with a conversation, as lines between its messages when it is opened (api/originals' around,
ConversationApp.message_context_quiet): Snoozed until, Back from snooze, Unsnoozed, Marked done, Reopened, Not needed.
A to-do's own snooze is a to-do's line (of 'todo': "To-do snoozed until"), apart from the conversation's own snooze.

From the conversation's own Inbox choices (inbox_state, every row of the thread kept with when it ended and why) and
the owner's decisions on its to-dos from any surface (the dashboard, Telegram, a connected AI, a task app), as the
dashboard's to-do chat words them (CHAT_TAPS, card_chat.py). A to-do decision the Inbox already mirrors counts once,
and a run of the same line (a task app echoing one change, the same choice on each to-do) shows once. Kinds and times
only: the page words them, in the owner's language and time format. Read only."""
import datetime as dt
import json

from machine.todos import task_sync
from machine import todo_states
from machine.store import inbox_threads
from machine.store.decision_rows import AI, OWNER

LIMIT = 40  # the newest lines of a conversation; older ones sit before what an opened conversation shows
UNDONE_S = 60  # seconds: a choice taken back this fast (Undo on its toast) shows neither line, as the to-do chat
CHOICES = ('complete', 'reject', 'snooze', 'reopen', 'undo', 'accept')
PAIRS = {('snoozed', 'unsnoozed'), ('done', 'reopened'), ('not_needed', 'reopened')}


def _inbox_lines(db, thread, stamp):
    lines, mirrored = [], set()
    for r in db.execute('SELECT state,until,at,ended_at,ended_by,decisions,source FROM inbox_state WHERE thread=? ORDER BY at', (thread,)):
        if r['state'] == 'snoozed' and r['source'] == 'todo':
            continue  # a to-do's snooze once mirrored here: its to-do line says it (_todo_lines)
        mirrored.update(d if isinstance(d, str) else d[0] for d in json.loads(r['decisions'] or '[]'))
        undone = r['ended_by'] in ('undo', 'reopen')
        if r['state'] == 'snoozed':
            lines.append({'kind': 'snoozed', 'at': r['at'], 'until': r['until']})
            if r['until'] <= min(r['ended_at'] or stamp, stamp):
                lines.append({'kind': 'back', 'at': r['until']})
            elif undone:
                lines.append({'kind': 'unsnoozed', 'at': r['ended_at']})
        else:
            lines.append({'kind': 'done', 'at': r['at']})
            if undone:
                lines.append({'kind': 'reopened', 'at': r['ended_at']})
    return lines, mirrored


def _todo_lines(db, anchor, mirrored):
    ids = [r['id'] for r in inbox_threads.linked(db, anchor, todo_states.ALL)]
    if not ids:
        return []
    lines, last = [], {}
    for r in db.execute('SELECT id,suggestion_id,choice,source,created_at,actor,until FROM decisions '
                        'WHERE suggestion_id IN (SELECT value FROM json_each(?)) AND choice IN (SELECT value FROM json_each(?)) '
                        'ORDER BY created_at', (json.dumps(ids), json.dumps(CHOICES))):
        app = task_sync.DISPLAY_NAMES.get(r['source'])
        was = last.get(r['suggestion_id'])
        if r['choice'] == 'snooze':
            kind = 'snoozed'
        elif r['choice'] == 'complete':
            kind = None if r['id'].startswith('task-deleted:') else 'done'
        elif r['choice'] == 'reject':
            kind = 'not_needed'
        elif r['id'].startswith('task-back:') or was == 'snoozed' and r['choice'] in ('accept', 'undo', 'reopen'):
            kind = 'unsnoozed'
        elif r['choice'] in ('reopen', 'undo') and was in ('done', 'not_needed'):
            kind = 'reopened'
        else:
            kind = None
        if not kind:
            continue
        last[r['suggestion_id']] = kind  # The Machine's own moves count for what comes next, but show no line
        if r['id'] in mirrored or not (app or r['actor'] == OWNER or str(r['actor'] or '').startswith(AI)):
            continue
        lines.append({'kind': kind, 'at': r['created_at'], **({'until': r['until']} if kind == 'snoozed' and r['until'] else {}),
                      **({'via': app} if app else {}), **({'of': 'todo'} if kind in ('snoozed', 'unsnoozed') else {})})
    return lines


def _seconds(at):
    try:
        return dt.datetime.fromisoformat(str(at)).timestamp()
    except ValueError:
        return 0.0


def marks(db, event_id, stamp):
    """The lines of the conversation event_id is in, oldest first: [{kind, at, until?, via?}]."""
    anchor = db.execute(f'SELECT {inbox_threads.COLUMNS} FROM events WHERE id=? AND deleted=0', (event_id,)).fetchone()
    if not anchor or anchor['kind'] not in inbox_threads.KINDS:
        return []
    thread = inbox_threads.thread_id(inbox_threads._key(anchor, inbox_threads._meta(anchor)))
    lines, mirrored = _inbox_lines(db, thread, stamp)
    lines = sorted(lines + _todo_lines(db, anchor, mirrored), key=lambda x: x['at'])
    out = []
    for line in lines:
        prev = out[-1] if out else None
        same = prev and prev.get('of') == line.get('of')
        if same and prev['kind'] == line['kind'] and line.get('until') in (None, prev.get('until')):
            continue  # the same change again: a task app's echo, or the same choice on each of its to-dos
        if same and (prev['kind'], line['kind']) in PAIRS and _seconds(line['at']) - _seconds(prev['at']) < UNDONE_S:
            out.pop()  # taken back at once
            continue
        out.append(line)
    return out[-LIMIT:]
