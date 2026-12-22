"""What a to-do's session goes on with when the program that ran it is another one now: a chat that began in OpenClaw and
goes on in our engine, or the other way around, weeks later too. From The Machine's own record of the conversation
(run_record.conversation): what the owner and the run said, not its tool calls."""
from __future__ import annotations

import run_record
from machine.store import runtime_items

LIMIT = 30_000  # characters, the newest ones
NAMES = {'owner': 'The owner', 'reply': 'You', 'asked': 'You asked', 'stopped': 'You, until the owner pressed Stop'}
BEFORE = ('(This to-do was worked on before, and only what was said is left of that. Oldest first; look things up again '
          'where you count on them.)')
LOST = ('(Your earlier work on this to-do is no longer here: something in it was deleted, or it was long ago. Where the text below '
        'counts on it, look the to-do and its messages up first.)')


def elsewhere(db, session, job, ours):
    """What was said in this session since the program that goes on with it last had it, or ''. ours: that is our engine."""
    if not run_record._has(db):
        return ''
    runs = db.execute("SELECT job_id,suggestion_id FROM preparation_runs WHERE coalesce(nullif(session_job_id,''),job_id)=? AND job_id!=? "
                      'ORDER BY started_at DESC,rowid DESC', (session, job)).fetchall()
    missed = set()
    for run, _ in runs:
        if runtime_items.known(db, run) == ours:
            break
        missed.add(run)
    if not missed:
        return ''
    lines = [f'{NAMES[turn["role"]]}: {turn["text"]}' for turn in run_record.conversation(db, runs[0][1]) if turn['run_id'] in missed and turn['text']]
    text = '\n\n'.join(lines)
    return f'{BEFORE}\n\n{text if len(text) <= LIMIT else "[…]" + text[-LIMIT:]}' if text else ''


def back(connect, request, limit):
    """This start as OpenClaw gets it: with what was said in our engine since OpenClaw last had the session. Every other
    request, and one of a session our engine never had, as it is."""
    session, job = request.get('session_job_id'), request.get('job_id')
    if request.get('action') != 'start' or request.get('kind', 'preparation') != 'preparation' or not session or session == job:
        return request
    with connect() as db:
        said = elsewhere(db, session, job, False) if runtime_items.had(db, session) else ''
    if not said or len(said) + len(request['message']) + 2 > limit:
        return request
    return {**request, 'message': f'{said}\n\n{request["message"]}'}
