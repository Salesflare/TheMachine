"""What a to-do's session goes on with when the program that ran it is another one now: a chat that began in OpenClaw and
goes on in our engine, or the other way around, weeks later too. From The Machine's own record of the conversation
(run_record.conversation): what the owner and the run said, not its tool calls."""
from __future__ import annotations

import json

import preparation_state
from machine.runs import run_record
from machine.store import runtime_items

LIMIT = 30_000  # characters, the newest ones
NAMES = {'owner': 'The owner', 'reply': 'You', 'asked': 'You asked', 'stopped': 'You, until the owner pressed Stop'}
BEFORE = ('(This to-do was worked on before, and only what was said is left of that. Oldest first; look things up again '
          'where you count on them.)')
PICTURES = ('(Pictures the owner added to earlier messages here are not shown to you now. Where one matters, ask for it again; '
            'don\'t guess what was in it.)')
LOST = ('(Your earlier work on this to-do is no longer here: something in it was deleted, or it was long ago. Where the text below '
        'counts on it, look the to-do and its messages up first.)')


HAND_OVER, HANDED_OVER = 'hand_over', 'handed_over'  # the tool that gives a to-do to OpenClaw (tools/hand_over.py), and how such a run ends
PASSED_ON = ('(Another program of The Machine worked on this to-do and handed it to you, because it needs: {}. Read preparation_history before you change or send anything, '
             'and do nothing again that it did. A change in Google Drive or on a calendar was not handed over: it stays a next action for the owner to press, so make none yourself. Its notes:\n{})')
OWN = '<earlier-work>\n{}\n</earlier-work>'  # around it: mostly a model's own words, so an address in there counts as none it read (gate.seen, outbound-urls.ts)
NOTES = 6000  # characters of the notes


def without_own(text):
    """A message without the block a run gets of its session's earlier work: to the last end of it, as notes can have one in them."""
    text = str(text or '')
    begin, end = OWN.split('\n{}\n')
    first, last = text.find(begin), text.rfind(end)
    return text[:first] + text[last + len(end):] if 0 <= first < last else text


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
    before = f'{BEFORE}\n{PICTURES}' if had_pictures(db, runs[0][1]) else BEFORE
    return f'{before}\n\n{text if len(text) <= LIMIT else "[…]" + text[-LIMIT:]}' if text else ''


def had_pictures(db, suggestion):
    """Whether a message of the owner's in this to-do came with a picture (machine/chat_files.py; not a to-do's own files, which every run hears of)."""
    return (db.execute('PRAGMA table_info(chat_files)').fetchone() is not None
            and db.execute("SELECT 1 FROM chat_files WHERE suggestion_id=? AND decision_id IS NOT NULL AND decision_id NOT LIKE 'card:%' AND mime LIKE 'image/%' LIMIT 1",
                           (suggestion,)).fetchone() is not None)


NOT_DONE = '{"error": "Not done: The Machine started again before it. Ask for it again if it is still needed."}'
UNSURE = ('{"error": "The Machine started again and the answer to this got lost. It may have been saved. Ask for a lookup or a claim again as it was; '
          'a suggest too, with the same dedupe_key: it says whether it was saved. Of anything else, look first whether it is there."}')
SAVES = ('prepare', 'preparation_blocked')  # what ends a to-do's work: one transaction, with preparations.status in it


def outcome(db, job, call):
    """What became of a to-do run's call that was under way when the app ended, from what was written down around it
    (gate.call): the text the model gets, 'saved' when its result is on the to-do, or None: it began, and nobody knows."""
    row = db.execute('SELECT result,error,finished_at FROM preparation_calls WHERE job_id=? AND call_id=?', (job, preparation_state.journal_id(db, call['id']))).fetchone()
    if row is None:
        return NOT_DONE  # the gate writes it down before it is done, whatever the tool: it never began
    if row[2]:
        if row[1]:
            return json.dumps({'error': row[1]}, ensure_ascii=False)
        said = preparation_state.decoded(row[0])
        parts = said.get('content') if isinstance(said, dict) else None
        return parts[0]['text'] if parts else '{"note": "This was done. What it answered was too long to keep: read it again if you need it."}'
    from machine.engine import gate  # here: this module is loaded with our engine off too
    given = gate.parsed(call['arguments'])
    if call['name'] != gate.NAME or given.get('action') not in SAVES or given.get('send_now') or (given.get('args') or {}).get('send_now'):
        return None
    now = db.execute('SELECT status FROM preparations WHERE job_id=?', (job,)).fetchone()
    return NOT_DONE if now and now[0] in ('starting', 'running') and not preparation_state.held(db, job) else 'saved'


def reviewed(db, job, call):
    """The same for a review's call: everything it saves is in The Machine itself, and none of it goes out, so the review
    can always go on. 'saved' when it had finished its batch."""
    from machine.engine import gate  # here: this module is loaded with our engine off too
    given = gate.parsed(call['arguments'])
    if given.get('action') == 'finish_analysis':
        return 'saved' if db.execute("SELECT 1 FROM analyses WHERE owner_run=? AND status='complete'", (job,)).fetchone() else NOT_DONE
    return UNSURE


def unsure(db, job):
    """Whether this run of ours was cut off in a step nobody knows the end of: the owner has to look, and it isn't tried
    again by itself."""
    row = runtime_items.run(db, job)
    return bool(row and row['error'] == 'cut_off')


def handed(db, session, job, room=NOTES):
    """The notes of the run of ours that handed this to-do to OpenClaw, for the run there that goes on with it first; else ''."""
    for last, in db.execute("SELECT job_id FROM preparation_runs WHERE coalesce(nullif(session_job_id,''),job_id)=? AND job_id!=? ORDER BY started_at DESC,rowid DESC", (session, job)).fetchall():
        row = runtime_items.run(db, last)
        if row is None and not db.execute('SELECT 1 FROM preparation_calls WHERE job_id=? LIMIT 1', (last,)).fetchone():
            continue  # one of OpenClaw's that ended before it did anything
        if not row or row['error'] != HANDED_OVER:
            return ''
        call = db.execute('SELECT params FROM preparation_calls WHERE job_id=? AND tool=? AND error IS NULL ORDER BY rowid DESC LIMIT 1', (last, HAND_OVER)).fetchone()
        params = call and preparation_state.decoded(call[0])
        return PASSED_ON.format(str(params.get('needs'))[:300], str(params.get('notes'))[:max(0, min(room, NOTES))]) if isinstance(params, dict) else ''
    return ''


NOTHING_DONE = ('this to-do was handed to you for something the program before you couldn\'t do, and you have used no tool for it in this run. Do it first, '
                'and say only what you did and saw; when you can\'t, save what stands in the way instead')


def nothing_done(db, job):
    """What a save is told, once, in the run that goes on with a to-do our engine handed over and used no other tool than
    The Machine's own: GPT-6 Luna saved "Created and verified" of a job it never made (our test Machine, 2026-12-23). []: fine."""
    row = db.execute("SELECT coalesce(nullif(session_job_id,''),job_id) FROM preparation_runs WHERE job_id=?", (str(job or ''),)).fetchone()
    if not row or runtime_items.known(db, job) or not runtime_items.had(db, row[0]) or not handed(db, row[0], job):
        return []
    return [] if db.execute("SELECT 1 FROM preparation_calls WHERE job_id=? AND tool!='assistant_signals' LIMIT 1", (job,)).fetchone() else [NOTHING_DONE]


def left_behind(connect, request):
    """The answer about a run of ours for an app that started again with our engine off: nothing goes on with it. Its end when that
    was written down; else lost, and where a step of it was under way the owner has to look first (unsure). None: not one of ours."""
    job = request.get('job_id')
    if request.get('action') == 'start' or not job:
        return None
    with connect() as db:
        row = runtime_items.run(db, job)
        if not row:
            return None
        status, error = row['status'], row['error']
        if not status:
            status = 'aborted' if request.get('action') == 'stop' else 'lost'
            busy = db.execute('SELECT 1 FROM preparation_calls WHERE job_id=? AND finished_at IS NULL LIMIT 1', (job,)).fetchone()
            error = 'cut_off' if busy and status == 'lost' else None
            runtime_items.mark(db, job, status=status, error=error)
    if status == 'ok':
        return {'run_id': job, 'status': 'ok'}
    return {'run_id': job, 'status': status, 'error': (error or 'runtime_error') if status == 'error' else 'runtime_' + {'timed_out': 'timeout'}.get(status, status),
            'error_phase': 'model' if status == 'error' else 'runtime'}


def back(connect, request, limit):
    """This start as OpenClaw gets it: with what was said in our engine since OpenClaw last had the session. Every other
    request, and one of a session our engine never had, as it is."""
    session, job = request.get('session_job_id'), request.get('job_id')
    if request.get('action') != 'start' or request.get('kind', 'preparation') != 'preparation' or not session or session == job:
        return request
    room = limit - len(request['message']) - len(OWN) - 2
    with connect() as db:
        if not runtime_items.had(db, session):
            return request
        said, notes = elsewhere(db, session, job, False), handed(db, session, job, room - len(PASSED_ON) - 300)
    both = '\n\n'.join(t for t in (said, notes) if t)
    told = next((t for t in (both, notes) if t and len(t) <= room), '')  # what must not be done twice goes before what was said
    return {**request, 'message': f'{OWN.format(told)}\n\n{request["message"]}'} if told else request
