"""Connected AI access to a to-do's private notes, coding handoff and run receipts."""
import hashlib
import http.client
import json
import urllib.parse
import re

from machine.agents import jobs as agent_jobs
from machine import ai_access
from machine import chat_files
from machine import journal_scrub
import timeutil
from machine.runs import preparation_state
from machine import todo_states
from machine.browser import preparing_line
from machine.chat import CHAT_SENT, chat_text
from machine.owner_error import OwnerError
from machine.store import todo_context
from machine.store.decisions import question_details


def checked(app, db, connection, todo_id):
    current = ai_access.held(db, connection)
    ids, area = app.ai_accounts(current)
    row = app.ai_todo_row(db, todo_id, ids, area, refuse=True)
    return current, ids, area, row


def read(app, db, connection, row, ids, area, args):
    out = notes(db, row['id'], connection, area)
    out['agent_job'] = agent_view(app, db, connection, row, ids, area)
    if args.get('runs') is True:
        out['runs'] = runs(db, row['id'])
    return out


def notes(db, todo_id, connection, area):
    """After the to-do's own area check, only its note writers or a full reader see the words."""
    visible, withheld = [], 0
    for r in todo_context.active(db, todo_id):
        if r['connection_id'] == connection['id'] or (area is None and connection['messages']):
            visible.append({'at': r['created_at'], 'from': ai_access.connection_name(db, r['connection_id']) or 'Connected AI',
                            'text': ai_access.untrusted(safe_words(r['text']), 'ai')})
        else:
            withheld += 1
    return {'private_context': visible, **({'private_context_withheld': withheld} if withheld else {})}


def safe_words(text):
    return '[Private code or sign-in link withheld]' if ai_access.has_code(text) else ai_access.readable(journal_scrub.text(text))


def download(ref):
    """Fetch a client file without cookies, redirects or a general-purpose URL reader."""
    if not isinstance(ref, dict) or not all(isinstance(v, str) for v in ref.values()) or not ref.get('file_id', '').strip():
        raise ValueError('Missing file reference')
    url = urllib.parse.urlsplit(ref.get('download_url', ''))
    if url.scheme != 'https' or not re.fullmatch(r'(?:[a-z0-9-]+\.)+oaiusercontent\.com', url.netloc):
        raise ValueError('Unknown file host')
    conn = http.client.HTTPSConnection(url.netloc, timeout=12)
    try:
        conn.request('GET', urllib.parse.urlunsplit(('', '', url.path or '/', url.query, '')))
        response = conn.getresponse()
        if response.status != 200:
            raise ValueError('File unavailable')
        data = response.read(chat_files.FILE_BYTES + 1)
        if len(data) > chat_files.FILE_BYTES or response.length:
            raise ValueError('Incomplete or oversized file')
        name = ref.get('file_name') or response.headers.get_filename()
        if not name:
            mime = ref.get('mime_type') or response.headers.get_content_type()
            name = 'File' + next((ext for ext, typ in chat_files.TYPES.items() if typ == mime or
                                  (typ in chat_files.MAGIC and data.startswith(chat_files.MAGIC[typ]))), '')
        return name, data
    finally:
        conn.close()


def questions(db, row):
    """Bind every pick to the whole set and the run, even when the next run asks the same thing."""
    if row['status'] not in todo_states.OPEN_NOT_SNOOZED:
        return []
    prep = db.execute('SELECT job_id,status,reason,error,questions FROM preparations WHERE suggestion_id=?', (row['id'],)).fetchone()
    if not prep and row['status'] != todo_states.PREPARED:
        return []
    asks = question_details(db, row, prep)
    if not asks:
        return []
    key = json.dumps([row['id'], prep and prep['job_id'], asks])
    version = hashlib.sha256(key.encode()).hexdigest()[:16]
    def marked(words):
        return ai_access.untrusted(safe_words(words), 'ai')
    return [{'question_id': f'{version}-{i}', 'question': marked(q['question']),
             **({'options': list(map(marked, q['options']))} if q.get('options') else {}),
             **({'suggestion': marked(q['suggestion'])} if q.get('suggestion') else {})}
            for i, q in enumerate(asks, 1)]


def answer(app, connection, args):
    """One dashboard answer for the whole set. A replay rechecks access but needs no open question."""
    tid, cid = args['id'], connection['id']
    answers = {}
    for pair in args['answers']:
        key, words = pair.get('question_id'), pair.get('answer')
        if (set(pair) != {'question_id', 'answer'} or not isinstance(key, str) or key in answers
                or not isinstance(words, str) or not words.strip() or len(words.strip()) > 1500):
            raise ValueError('Give each question_id once with an answer of 1 to 1500 characters.')
        answers[key] = words.strip()
    if not answers:
        raise ValueError('Give the answers to the questions from get_todo.')
    key = json.dumps([cid, tid, answers], sort_keys=True)
    decision = 'ai-answer:' + hashlib.sha256(key.encode()).hexdigest()
    data = {'suggestion_id': tid, 'choice': 'other', 'decision_id': decision,
            'feedback': '\n'.join(' '.join(answers[k].splitlines()) for k in sorted(answers))}

    def check(db):
        _, _, _, row = checked(app, db, connection, tid)
        if db.execute('SELECT 1 FROM decisions WHERE id=?', (decision,)).fetchone():
            return
        if {q['question_id'] for q in questions(db, row)} != answers.keys():
            raise ai_access.TodoChanged('Give one answer for every current question. Read get_todo again.')
        from machine.app.action_runs import active_work
        from machine.store import send_later
        if send_later.waiting(db, tid) or any(w['suggestion_id'] == tid for rows in active_work(db).values() for w in rows):
            raise ai_access.TodoChanged('This to-do has work or a send in progress. Read get_todo again.')

    def then(db, result):
        if not result.get('duplicate'):
            record(db, cid, tid, 'answer_todo_question')

    result = app.decide_action('decide', data, ai=cid, check=check, then=then)
    return {'id': tid, 'link': app.ai_link(tid), 'answered': True, 'duplicate': bool(result.get('duplicate')),
            'note': 'Answers saved for preparation only. Nothing was approved.'}, '', None, ai_access.LOGGED


def add_context(app, connection, args):
    words = args.get('text', '').strip()
    file = None
    if 'file' in args or not words:
        with app.store.connect() as db:
            _, _, _, row = checked(app, db, connection, args['id'])
            if row['status'] not in todo_states.OPEN:
                raise ValueError('Private context can only be added to an open to-do.')
            tid = row['id']
        link = app.ai_issuer() + '/#chat=' + tid
        try:
            if 'file' in args:
                file = download(args['file'])
        except (ValueError, OSError, http.client.HTTPException):
            pass
        if not file:
            return {'id': tid, 'saved': False, 'upload_link': link,
                    'note': 'Nothing saved. Open the to-do and add the file with the + next to the message box (a paperclip on a computer).'}, ''
    if len(words) > todo_context.CHARS:
        raise ValueError(f'Keep the private note to {todo_context.CHARS} characters, including links.')
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        current, _, _, row = checked(app, db, connection, args['id'])
        if row['status'] not in todo_states.OPEN:
            raise ValueError('Private context can only be added to an open to-do.')
        tid, cid = row['id'], current['id']
        note_id = todo_context.add(db, tid, cid, words)
        if file:
            stored = chat_files.save_bytes(db, app.config, tid, *file, timeutil.now())
            todo_context.attach(db, tid, note_id, stored)
        write = ai_access.note_write(db, cid, 'add_todo_context', tid, {'note_id': note_id})
        record(db, cid, tid, 'add_todo_context', write=write)
    return {'id': tid, 'link': app.ai_link(tid), 'saved': True,
            'note': 'Saved as private context. Nothing was started or sent.'}, '', write, ai_access.LOGGED


def undo_context(db, change):
    if not todo_context.undo(db, change['node_id'], change['changes']['note_id']):
        raise OwnerError('This note was already removed.')
    ai_access.mark_undone(db, change['id'])
    return {'undone': True}


def record(db, cid, tid, tool, detail='', write=None):
    ai_access.log(db, cid, tool, 'ok', detail, todo=tid, write=write)
    ai_access.used(db, cid)


def evidence_allowed(app, db, connection, ids, area, row):
    rules = app.ai_rules(db, connection, ids, area)
    evidence = db.execute('SELECT id,kind,account_id,metadata,title,body FROM events WHERE deleted=0 '
                          'AND (id=? OR id IN (SELECT value FROM json_each(?)))', (row['based_on'], row['event_ids']))
    for e in evidence:
        if (rules.hidden(e) or (not rules.messages and e['kind'] != 'owner.card')
                or rules.coded(e['title'], e['body'], _json(e['metadata']) or {})):
            return False
    return True


def agent_view(app, db, connection, row, ids, area):
    agents = getattr(app, 'agents', None)
    if not agents or not (job := agents.latest_one(db, row['id'])):
        return None
    view = agents.view(job, include_remote_link=False)
    # Dashboard error text and progress can include a command, a file name, or a message. Publish fixed descriptions.
    state = view['status']
    out = {'tool': view['tool'], 'name': view['name'], 'place': view['place'], 'status': 'done' if state == 'result' else state,
           'at': view['updated_at'], 'link': app.ai_link(row['id']), 'can_answer': False}
    if state == 'running':
        raw = view['progress'] or ''
        out['progress'] = ('Running a command.' if raw.startswith('Running ') and raw != 'Running in Codex cloud'
                           else 'Updating files.' if raw.startswith('Changed ') else 'Working on the to-do.')
    elif state == 'waiting':
        out['progress'] = 'Waiting for the runner to come online.'
    elif state == 'failed':
        out['reason'] = AGENT_ERRORS.get(view['error_kind'], 'The coding agent stopped before it finished. Open the to-do for details.')
    direct = view['url'] if not view['opens_later'] else None
    can_answer = row['status'] not in todo_states.CLOSED and agents.can_answer(job)
    if (direct or can_answer) and evidence_allowed(app, db, connection, ids, area, row):
        if direct:
            out['open_run'] = direct
        if can_answer:
            out['can_answer'] = connection['level'] == 'draft'
            if area is None and connection['messages']:
                # The dashboard shows the agent's final reply; a standalone final question is follow-up work.
                raw = (view['summary'] or '').strip().split('\n\n')[-1]
                if re.fullmatch(r'[^\n?]{1,300}\?', raw):
                    safe = chat_text(safe_words(raw), step=True, chars=300)
                    out.update(status='waiting', question=ai_access.untrusted(safe, 'ai'))
    return out


AGENT_ERRORS = {
    'signed_out': 'The coding agent is signed out. Open the to-do for sign-in instructions.',
    'limit': 'The coding agent hit its usage limit. Try again when it resets.',
    'unavailable': 'The coding agent could not reach its service. Try again in a few minutes.',
    'max_turns': 'The coding agent ran out of turns. Open the to-do to continue.',
    'busy': 'The coding agent is busy. Open the to-do to try again.',
    'timeout': 'The coding agent ran out of time.',
    'folder': 'The Machine could not make the job folder.',
    'restart': 'The Machine restarted before the coding agent finished.',
    'moved': 'The Machine moved before the coding agent finished.',
}


def handoff(app, connection, args):
    tid, tool, instructions, answer = args['id'], args['tool'], args.get('instructions'), args.get('answer')
    if instructions and answer:
        raise ValueError('Give instructions to start a job, or an answer to continue it, one at a time.')
    if len(instructions or answer or '') > agent_jobs.ASK_MAX:
        raise ValueError(f'Keep instructions or the answer to {agent_jobs.ASK_MAX:,} characters.')

    def check(db):
        current, ids, area, row = checked(app, db, connection, tid)
        if not evidence_allowed(app, db, current, ids, area, row):
            raise OwnerError('This connection cannot share all of the to-do’s source material. Hand it off from the to-do.')
        return row

    def then(db):
        record(db, connection['id'], tid, 'handoff_todo', 'Passed on an answer' if answer else 'Handed to ' + ('Codex' if tool == 'codex' else 'Claude Code'))

    with app.store.connect() as db:
        checked(app, db, connection, tid)  # refuse outside the area before returning any dashboard links
    link = app.ai_link(tid)
    settings = (app.ai_issuer() or '') + '/#settings/model'
    try:
        agents = getattr(app, 'agents', None)
        if not agents:
            raise OwnerError('Coding handoffs are off on this Machine.')
        with app.store.connect() as db:
            check(db)
            job = agents.latest_one(db, tid)
            if answer and (not job or job['tool'] != tool or not agents.can_answer(job)):
                raise OwnerError('That coding job cannot take an answer here. Open the to-do to see its state.')
        if answer:
            app.agent_action('agent_follow_up', {'job_id': job['id'], 'text': answer}, check=check, then=then)
        else:
            agents.tool(tool, wait=True)
            brief = app.agent_action('agent_draft', {'suggestion_id': tid})['brief']
            app.agent_action('agent_send', {'suggestion_id': tid, 'tool': tool, 'brief': brief, 'note': instructions},
                             check=check, then=then)
    except OwnerError as error:
        target = settings if 'not available' in str(error) or 'are off' in str(error) else link
        raise ValueError(f'{str(error).rstrip(".")}. Open The Machine: {target}' if target else str(error)) from None
    with app.store.connect() as db:
        current, ids, area, row = checked(app, db, connection, tid)
        out = agent_view(app, db, current, row, ids, area)
    return {'id': tid, 'link': link, 'agent_job': out}, '', None, ai_access.LOGGED


RUN_LIMIT, CALL_LIMIT = 15, 12
RUN_ERRORS = {'timed_out': 'The preparation ran out of time.', 'lost': 'The Machine could not confirm how the preparation ended.',
              'error': 'The preparation stopped with an error.', 'blocked': 'The preparation needs attention. Open the to-do to see what it needs.'}
ACTION_ERRORS = {'failed': 'This step did not complete.', 'blocked': 'This step needs attention.',
                 'uncertain': 'The Machine could not confirm whether this step completed.'}
TOOL_ERRORS = (
    (r'tim(?:e|ed)[ -]?out|deadline exceeded', 'The tool did not respond in time.'),
    (r'not connected|not available|browser lease|no tab|target closed|browser.*closed', 'The tool or page was not available.'),
    (r'signed out|not logged in|sign in required', 'The tool needed a sign-in.'),
    (r'permission|access denied|forbidden', 'The tool did not have permission.'),
)


def _json(value):
    try:
        return json.loads(value or 'null')
    except ValueError:
        return None


def calls(db, job_id, ended):
    out = []
    for call in db.execute('SELECT tool,params,started_at,finished_at,error FROM preparation_calls '
                           'WHERE job_id=? ORDER BY started_at DESC,rowid DESC LIMIT ?', (job_id, CALL_LIMIT)):
        params = preparation_state.decoded(call['params'])
        line = preparing_line(call['tool'], params)
        if not line:
            continue
        screenshot = call['tool'] == 'browser' and isinstance(params, dict) and params.get('action') == 'screenshot'
        error = call['error']
        item = {'tool': 'browser screenshot' if screenshot else line, 'at': call['started_at'],
                'state': 'failed' if error else 'done' if call['finished_at'] else 'unconfirmed' if ended else 'running'}
        if error:
            item['reason'] = next((why for pattern, why in TOOL_ERRORS if re.search(pattern, error, re.I)),
                                  'The browser did not produce a screenshot.' if screenshot else 'The tool did not complete.')
        elif item['state'] == 'unconfirmed':
            item['reason'] = 'The run ended without recording the tool’s result.'
        out.append(item)
    return out


def runs(db, todo_id):
    """The dashboard's work and send receipts, projected onto names, states and times only."""
    rows = db.execute('''
        SELECT 'preparation' kind,job_id id,started_at at,finished_at ended,status,NULL payload,saved_at
        FROM preparation_runs WHERE suggestion_id=?
        UNION ALL
        SELECT 'preparation',p.job_id,p.created_at,p.updated_at,p.status,NULL,NULL FROM preparations p
        WHERE p.suggestion_id=? AND NOT EXISTS(SELECT 1 FROM preparation_runs r WHERE r.job_id=p.job_id)
        UNION ALL
        SELECT 'step',id,created_at,updated_at,status,payload,NULL FROM action_jobs WHERE suggestion_id=?
        ORDER BY at DESC,id DESC LIMIT ?''', (todo_id, todo_id, todo_id, RUN_LIMIT))
    out = []
    for r in rows:
        item = {'kind': r['kind'], 'at': r['at'], 'updated_at': r['ended'], 'state': r['status']}
        if r['kind'] == 'preparation':
            item['state'] = 'done' if r['saved_at'] or r['status'] in ('ok', 'machine_fix') else r['status']
            item['tools'] = calls(db, r['id'], bool(r['ended']))
            reason = RUN_ERRORS.get(item['state'])
        else:
            action = _json(r['payload'])
            kind = action.get('kind') if isinstance(action, dict) else None
            if isinstance(kind, str) and kind in CHAT_SENT:
                item.update(kind='send', channel=kind)
            reason = ACTION_ERRORS.get(r['status'])
        if reason:
            item['reason'] = reason
        out.append(item)
    return out
