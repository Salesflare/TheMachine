"""Durable execution custody, not an approval layer. Uses the existing SQLite connection."""
import datetime
import json
import hashlib
import re
import uuid
from machine import journal_scrub
from machine import message_seal
from machine import action_basis, answer_size, todo_states
from machine.run_calls import (BROWSER_TOOLS, call_action, clipped, FAST_STEP, leading_action, PREPARATION_WAITING,  # noqa: F401
                               PROVIDER_REASONS, provider_wait_note)  # handed out as preparation_state.<name> too

TERMINAL = ('ok', 'error', 'aborted', 'timed_out', 'lost')

# How a run failed, as preparation-run.mjs names it: fixed codes only, for a review's and a preparation's log line and
# error report.
REVIEW_FAILURES = {'runtime_error','runtime_timeout','runtime_aborted','runtime_lost',
                   'model_idle_timeout','bridge_error','bridge_missing','rate_limited','usage_limited','connection_error','prompt_too_long',
                   'review_not_finished'}  # our own engine: it kept stopping without finish_analysis (machine/engine/runner.py)


REVIEW_FAILURE_PHASES = {'runtime','model','bridge','connection','queue','provider','tool','gateway_draining'}


# Why a generic runtime_error happened, from a fixed list (REASONS in preparation-run.mjs): logged, never the raw text.
REVIEW_REASONS = {'mcp_runtime_limit','context_overflow','model_unavailable','auth_failed','auth_missing','billing',
                  'provider_overloaded','provider_error','repeated_tool_error','not_eligible','unclassified'}

# Reasons that are the AI's or the Gateway's, never one batch's: the same for every signal, so a review that failed for
# one is never split up or blamed on a signal (machine/store/review_split.py).
ACCOUNT_REASONS = {'mcp_runtime_limit','model_unavailable','auth_failed','auth_missing','billing','not_eligible'} | PROVIDER_REASONS
# What a review keeps as its error in place of a bare runtime_error, when the runner knew why (Settings, the CLI and a
# hosted Machine's health report read it there)
NAMED_REASONS = ACCOUNT_REASONS - {'mcp_runtime_limit'}
# Seconds before a run the AI service failed goes again: an overload is often over in seconds, so one the owner waits for
# goes again soon at first; work nobody asked for yet gives a busy service its minute.
PROVIDER_BACKOFF = (60, 120, 300, 900)
PROVIDER_BACKOFF_ASKED = (5, 20, 60, 120, 300, 900)
PROVIDER_DEADLINE = datetime.timedelta(hours=6)
PROVIDER_NAMES = {'openai': 'OpenAI', 'openai-codex': 'OpenAI', 'azure-openai': 'Azure OpenAI', 'anthropic': 'Anthropic',
                  'claude-cli': 'Anthropic', 'google': 'Google', 'gemini-cli': 'Google', 'openrouter': 'OpenRouter',
                  'included': 'Included AI', 'xai': 'xAI'}

# Reasons that are the owner's sign-in to the AI (signed out, a sign-in that lapsed or was refused): theirs to fix, not
# a bug, so a review or preparation that failed for one stays out of the error reports, as a usage limit does. The AI's
# check runs again and says it (Needs you; a failed check that isn't a sign-in still reaches the error reports).
SIGNIN_REASONS = {'auth_failed','auth_missing'}

# Automatic retries of one to-do's runs (a run that failed, timed out, ended without a result, or was lost or cut off
# by a restart; the one after a new release): at most AUTO_RETRIES in all, the first after AUTO_RETRY_BACKOFF[0]
# seconds, the next after AUTO_RETRY_BACKOFF[1]. Counted in preparations.retries_spent, which only something new for
# the to-do starts over (Store.queue_preparation): new evidence, the owner's words, Do it, a sign-in or connection it
# waited on. A bare Try again runs once, as asked, without new automatic retries. After that the to-do waits, stuck.
AUTO_RETRIES = 2
AUTO_RETRY_BACKOFF = (60, 900)
FAILED_BEFORE = ('ai_run_failed', 'ai_run_timed_out', 'run_ended_without_preparation', 'completion_unconfirmed', 'ai_run_interrupted',
                 'prompt_too_long', 'invalid_attachments', 'invalid_request', 'engine_cannot', 'own_server')
MAX_SOURCE_EVENTS = 500  # a run with more inputs can't establish shareable skill provenance


def retry_left(job):
    """Whether this preparation's failed run may be retried by itself in its own session: its first automatic retry
    since it was asked, while the to-do has automatic retries left."""
    return not job['auto_retries'] and (job['retries_spent'] or 0) < AUTO_RETRIES


def retry_delay(job):
    """Seconds before the next automatic retry of this to-do."""
    return AUTO_RETRY_BACKOFF[min(job['retries_spent'] or 0, len(AUTO_RETRY_BACKOFF) - 1)]


def run_basis(db, job):
    """What a run records when it starts (preparation_runs.basis): what allowed it (action_basis.from_decision), marked
    retry:'auto' when it is an automatic retry of a failed run rather than the ask itself."""
    basis = action_basis.from_decision(db, job.get('decision_id'), job.get('action_id'), job.get('suggestion_id'))
    if job.get('error') in FAILED_BEFORE or job.get('error') in PROVIDER_REASONS:
        basis = {**basis, 'retry': 'auto'}
    return json.dumps(basis, ensure_ascii=False)


# Which tools a run called (tool_server_use.used), read without the calls' own rows and all they carried
CALLS_INDEX = 'CREATE INDEX IF NOT EXISTS preparation_calls_tool ON preparation_calls(job_id,tool)'


def calls_index(connect):
    """The index on the calls there are already, once: beside the running service (serve.py), as with hundreds of MB of
    them reading the disk takes 10 s. That is read first, holding up nobody; then making it holds up other writes for a
    moment only. Until it is there the same question takes longer, with the same answer."""
    with connect() as db:
        if db.execute("SELECT 1 FROM sqlite_master WHERE type='index' AND name='preparation_calls_tool'").fetchone():
            return
        db.execute('SELECT count(tool) FROM preparation_calls NOT INDEXED').fetchone()
    with connect() as db:
        db.execute(CALLS_INDEX)


def initialize(db):
    db.executescript('''
      CREATE TABLE IF NOT EXISTS preparation_runs(
        job_id TEXT PRIMARY KEY,suggestion_id TEXT NOT NULL,session_job_id TEXT NOT NULL,
        status TEXT NOT NULL,started_at TEXT NOT NULL,finished_at TEXT,history_read INTEGER NOT NULL DEFAULT 0);
      CREATE TABLE IF NOT EXISTS preparation_calls(
        job_id TEXT NOT NULL,call_id TEXT NOT NULL,tool TEXT NOT NULL,params TEXT NOT NULL,
        result TEXT,error TEXT,started_at TEXT NOT NULL,finished_at TEXT,PRIMARY KEY(job_id,call_id));
      CREATE INDEX IF NOT EXISTS preparation_runs_todo ON preparation_runs(suggestion_id);
      CREATE INDEX IF NOT EXISTS preparation_runs_session ON preparation_runs(session_job_id);
      CREATE TABLE IF NOT EXISTS gateway_starts(
        job_id TEXT PRIMARY KEY,request TEXT NOT NULL,created_at TEXT NOT NULL);
    ''')
    if not db.execute('SELECT 1 FROM preparation_calls LIMIT 1').fetchone():
        db.execute(CALLS_INDEX)  # nothing to read; else calls_index makes it, once the service answers pages
    columns = {r['name'] for r in db.execute('PRAGMA table_info(preparations)')}
    if 'session_job_id' not in columns:
        db.execute('ALTER TABLE preparations ADD COLUMN session_job_id TEXT')
    if 'provider_wait' not in columns:
        db.execute('ALTER TABLE preparations ADD COLUMN provider_wait TEXT')
    run_columns = {r['name'] for r in db.execute('PRAGMA table_info(preparation_runs)')}
    if 'retry_at' not in run_columns:
        db.execute('ALTER TABLE preparation_runs ADD COLUMN retry_at TEXT')
    if 'basis' not in run_columns:  # what allowed the run's steps (machine/action_basis.py); the ones before it say so
        db.execute('ALTER TABLE preparation_runs ADD COLUMN basis TEXT')
        db.execute('UPDATE preparation_runs SET basis=?', (action_basis.BEFORE,))
    if 'saved_at' not in run_columns:
        db.execute('ALTER TABLE preparation_runs ADD COLUMN saved_at TEXT')
    if 'input_event_ids' not in run_columns:
        db.execute('ALTER TABLE preparation_runs ADD COLUMN input_event_ids TEXT')
    if 'explanation' not in run_columns:
        db.execute('ALTER TABLE preparation_runs ADD COLUMN explanation TEXT')
    # The Slack reads a run asked for (slack_asks), as [account id, channel id, asked at], and since when it waits for them.
    # slack_wait_at and slack_told_at were written until 2026-12-29
    if 'slack_wait_at' not in run_columns:
        db.execute('ALTER TABLE preparation_runs ADD COLUMN slack_wait_at REAL')
    if 'slack_read_ids' not in run_columns:
        db.execute('ALTER TABLE preparation_runs ADD COLUMN slack_read_ids TEXT')
    if 'slack_told_at' not in run_columns:
        db.execute('ALTER TABLE preparation_runs ADD COLUMN slack_told_at REAL')
    if 'slack_resume_at' not in run_columns:
        db.execute('ALTER TABLE preparation_runs ADD COLUMN slack_resume_at REAL')
    db.execute('CREATE INDEX IF NOT EXISTS preparation_runs_slack_resume ON preparation_runs(slack_resume_at) WHERE slack_resume_at IS NOT NULL')
    # A run's save held until Slack has read its people's conversations (handled_check.py, held_release): the save's
    # arguments (sealed, message_seal.DERIVED) until it lands, when it was held, and how the hold ended
    if 'held' not in run_columns:
        db.execute('ALTER TABLE preparation_runs ADD COLUMN held TEXT')
    if 'held_at' not in run_columns:
        db.execute('ALTER TABLE preparation_runs ADD COLUMN held_at TEXT')
    if 'held_end' not in run_columns:
        db.execute('ALTER TABLE preparation_runs ADD COLUMN held_end TEXT')
    db.execute(f'CREATE INDEX IF NOT EXISTS preparation_runs_checking ON preparation_runs(held_at) WHERE {CHECKING}')
    if 'held_seq' not in run_columns:  # which save of the run is held: one ends only the save it read (end_hold)
        db.execute('ALTER TABLE preparation_runs ADD COLUMN held_seq INTEGER')
    if 'held_note' not in run_columns:  # what a handed-back save's next run is told to read (sealed: names, ids)
        db.execute('ALTER TABLE preparation_runs ADD COLUMN held_note TEXT')
    if 'words_asked' not in run_columns:  # when its result in words alone was asked about, once (machine/app/words_only.py)
        db.execute('ALTER TABLE preparation_runs ADD COLUMN words_asked TEXT')
    db.execute('UPDATE preparations SET session_job_id=job_id WHERE session_job_id IS NULL')
    # Preserve pre-upgrade runtime custody. Closed historical rows aren't proof of a live run.
    for job in db.execute('''SELECT * FROM preparations p WHERE status IN ('starting','running')
                             AND NOT EXISTS(SELECT 1 FROM preparation_runs r WHERE r.job_id=p.job_id)''').fetchall():
        db.execute('INSERT OR IGNORE INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at,basis) VALUES(?,?,?,?,?,?)',
                   (job['job_id'], job['suggestion_id'], job['session_job_id'], job['status'], job['started_at'] or job['created_at'],
                    run_basis(db, dict(job))))


START_KEEP_DAYS = 2


def start_run(db, job_id, suggestion_id, session_job_id, stamp, basis=None):
    db.execute("INSERT OR IGNORE INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at,basis) VALUES(?,?,?,'starting',?,?)",
               (job_id, suggestion_id, session_job_id, stamp, basis))


def end_run(db, job_id, status, stamp):
    db.execute('UPDATE preparation_runs SET status=?,finished_at=? WHERE job_id=?', (status, stamp, job_id))


def same_start(db, request, stamp, usable=lambda kept: True):
    """The start to send for this run id. Its id is the Gateway's idempotency key, and an earlier start under it may have
    reached the Gateway: OpenClaw (2026.11.2) refuses the same key with other content for good ("Pending input
    idempotency key conflicts with the accepted input"), and a retry builds its message again (newer agent work, files),
    so every retry under one id sends exactly the first one it built. Kept until the run is admitted or over. A kept one
    that is not `usable` (it can't have reached the Gateway) is replaced."""
    db.execute('DELETE FROM gateway_starts WHERE created_at<?',
               ((datetime.datetime.fromisoformat(stamp) - datetime.timedelta(days=START_KEEP_DAYS)).isoformat(),))
    row = db.execute('SELECT request FROM gateway_starts WHERE job_id=?', (request['job_id'],)).fetchone()
    if row:
        kept = json.loads(row[0])
        if kept.get('kind') == request.get('kind') and kept.get('session_job_id') == request.get('session_job_id') and usable(kept):
            return kept
    db.execute('INSERT OR REPLACE INTO gateway_starts(job_id,request,created_at) VALUES(?,?,?)',
               (request['job_id'], json.dumps(request, ensure_ascii=False), stamp))
    if request.get('kind', 'preparation') == 'preparation' and '_input_event_ids' in request:
        ids = event_ids(request['_input_event_ids'])
        db.execute('UPDATE preparation_runs SET input_event_ids=? WHERE job_id=?',
                   (json.dumps(sorted(ids)) if len(ids) <= MAX_SOURCE_EVENTS else None, request['job_id']))
    return request


def kept_start(db, request):
    """The start already sent under this run id, waiting to be sent again (same_start), or None. Its message is the one
    that goes whatever a new one would say, so none is put together: 15 to 30 seconds of reading each time, every minute
    while the Gateway is down. Work prepared ahead is put together again: it makes way for the owner's then."""
    row = db.execute('SELECT request FROM gateway_starts WHERE job_id=?', (request['job_id'],)).fetchone()
    kept = json.loads(row[0]) if row else {}
    return kept if (kept.get('message') and kept.get('action') == 'start' and not kept.get('background')
                    and kept.get('session_job_id') == request['session_job_id']) else None


def ran_long(db, job):
    """Whether this is the automatic second try of a run that was stopped at its time limit."""
    if not job['auto_retries']:
        return False
    last = db.execute('SELECT status FROM preparation_runs WHERE suggestion_id=? AND job_id!=? ORDER BY rowid DESC LIMIT 1',
                      (job['suggestion_id'], job['job_id'])).fetchone()
    return bool(last) and last['status'] == 'timed_out'


def start_settled(db, job_id):
    db.execute('DELETE FROM gateway_starts WHERE job_id=?', (job_id,))


def start_over(db, job_id, stamp, decision_id=None):
    """This start is dropped before anything ran and the to-do starts again under a new job id, which it returns: what the
    old one read isn't the new one's (machine/app/one_turn.py: the to-do moved to another area meanwhile). decision_id: the
    press it starts for now, when that is another one (machine/store/open_drafts.py)."""
    again = uuid.uuid4().hex
    end_run(db, job_id, 'aborted', stamp)
    db.execute("UPDATE preparations SET session_job_id=CASE WHEN session_job_id=job_id THEN '' ELSE session_job_id END,job_id=?,status='queued',started_at=NULL,retry_at=NULL,error=NULL,updated_at=? WHERE job_id=?",
               (again, stamp, job_id))
    if decision_id:
        db.execute('UPDATE preparations SET decision_id=? WHERE job_id=?', (decision_id, again))
    return again


def limit_over(db):
    """What waits for a usage limit goes on now: a run went through."""
    db.execute("UPDATE preparations SET retry_at=NULL WHERE status='queued' AND error='usage_limited'")


def wait_for_limit(db, job_id, stamp, seconds):
    """A start whose one turn met the plan's usage limit (machine/app/one_turn.py), if it is still wanted: nothing ran, so it
    starts again under a new job id after `seconds`, and the to-do says it waits for the limit."""
    if db.execute("SELECT 1 FROM preparations WHERE job_id=? AND status IN ('queued','starting')", (job_id,)).fetchone():
        until = datetime.datetime.fromisoformat(stamp) + datetime.timedelta(seconds=seconds)
        db.execute("UPDATE preparations SET error='usage_limited',retry_at=? WHERE job_id=?", (until.isoformat(), start_over(db, job_id, stamp)))


def forget(db, job_id, stamp, status='aborted'):
    """This start is dropped and nothing follows it (machine/store/open_drafts.py). A to-do that never had another run is
    as if it was never prepared (another start that was dropped as failed is no run either); else its earlier session
    stays, without a run."""
    end_run(db, job_id, status, stamp)
    if db.execute("SELECT 1 FROM preparation_runs WHERE job_id!=? AND NOT (status='error' AND saved_at IS NULL AND json_extract(basis,'$.kind')='ahead') "
                  'AND suggestion_id=(SELECT suggestion_id FROM preparations WHERE job_id=?) LIMIT 1',
                  (job_id, job_id)).fetchone():
        no_session(db, job_id)
        db.execute("UPDATE preparations SET status='cancelled',updated_at=? WHERE job_id=?", (stamp, job_id))
    else:
        db.execute('DELETE FROM preparations WHERE job_id=?', (job_id,))


def no_session(db, job_id):
    """The preparation ended with no session of its own (machine/app/one_turn.py): the next run starts one. '' says so:
    NULL is filled in as the service starts. An earlier session the to-do has stays: its chat goes on in that."""
    db.execute("UPDATE preparations SET session_job_id='' WHERE job_id=? AND session_job_id=job_id", (job_id,))


LONG_SESSION = 100_000  # characters its earlier runs' calls take in a session before carrying on costs more than a new start
COLD_SESSION = 3600     # seconds after its last run: by then the provider's prompt cache has let it go


def leaves_session(db, job, stamp):
    """Whether this run starts a session of its own instead of carrying on in the to-do's: a draft prepared ahead on a
    to-do whose earlier runs read a lot, a while ago. The model would read all of that again, uncached, before anything
    else. The new start holds the to-do as it is now with its earlier results and calls, each readable in full
    (preparation_history). Never a run the owner asked for, a retry, a confirmed step, or a to-do they chatted in: what
    was said there stays in one conversation."""
    session = job.get('session_job_id')
    if not session or session == job['job_id'] or not job['early'] or job.get('action_id') or job.get('auto_retries'):
        return False
    basis = json.loads(run_basis(db, job))
    if basis.get('kind') != 'ahead' or basis.get('resumed') or basis.get('retry'):
        return False
    if db.execute("SELECT 1 FROM decisions WHERE suggestion_id=? AND (choice='other' OR id LIKE 'chat-%' OR id LIKE 'talk-%') LIMIT 1", (job['suggestion_id'],)).fetchone():
        return False
    chars, last = db.execute("""SELECT coalesce(sum(length(c.params)+length(coalesce(c.result,''))),0),max(coalesce(r.finished_at,r.started_at))
        FROM preparation_runs r LEFT JOIN preparation_calls c USING(job_id) WHERE r.session_job_id=?""", (session,)).fetchone()
    return bool(last) and chars >= LONG_SESSION and \
        (datetime.datetime.fromisoformat(stamp) - datetime.datetime.fromisoformat(last)).total_seconds() >= COLD_SESSION


def own_session(db, job):
    """This run, about to start, gets a session of its own (leaves_session)."""
    db.execute('UPDATE preparations SET session_job_id=job_id WHERE job_id=?', (job['job_id'],))
    job['session_job_id'] = job['job_id']


def event_ids(values):
    return {int(i) for i in values if str(i).isdigit()}


def record_reads(db, job_id, ids):
    """Union the events shown by a tool with the actual start's inputs. NULL stays unknown, including on overflow."""
    if ids is None:
        db.execute('UPDATE preparation_runs SET input_event_ids=NULL WHERE job_id=?', (job_id,))
    elif ids:
        db.execute('UPDATE preparation_runs SET input_event_ids=(SELECT CASE WHEN count(*)<=? THEN json_group_array(id) END '
               'FROM (SELECT value AS id FROM json_each(input_event_ids) UNION SELECT value FROM json_each(?) ORDER BY id)) '
               'WHERE job_id=? AND input_event_ids IS NOT NULL', (MAX_SOURCE_EVENTS, json.dumps(sorted(event_ids(ids))), job_id))


def input_evidence(db, job_id, suggestion_id, *, history=False):
    """The event IDs read so far in this session. History can bring in earlier sessions of the same to-do too."""
    run = db.execute('SELECT rowid,* FROM preparation_runs WHERE job_id=? AND suggestion_id=?', (job_id, suggestion_id)).fetchone()
    if not run:
        return None
    rows = db.execute('SELECT job_id,input_event_ids FROM preparation_runs WHERE suggestion_id=? AND rowid<=? '
                      'AND (? OR session_job_id=? OR job_id=?) LIMIT ?',
                      (suggestion_id, run['rowid'], history, run['session_job_id'], run['session_job_id'], MAX_SOURCE_EVENTS + 1)).fetchall()
    if len(rows) > MAX_SOURCE_EVENTS or not any(r['job_id'] == run['session_job_id'] for r in rows):
        return None
    ids = set()
    for row in rows:
        if row['input_event_ids'] is None:
            return None
        ids.update(json.loads(row['input_event_ids']))
        if len(ids) > MAX_SOURCE_EVENTS:
            return None
    return json.dumps(sorted(ids))


# A page address a to-do prepared ahead didn't read and that could carry what it read (the plugin's outbound-urls.ts
# says which: unread_address). Opening it would hand that to the site's owner with nobody asked; SECURITY.md. The way on
# is one this Machine has: web_search where a search provider is set up, else a search page (its result links count as read).
UNREAD_ADDRESS = ('A to-do prepared ahead only opens an address it read (in a message, a search result or a page) or a '
                  'plain page address without a query. Search for it {} and open a result, or open the address exactly '
                  'as it was written.')


def unread_address(web_search):
    return UNREAD_ADDRESS.format('with web_search' if web_search else 'on a search page in the browser')


# A message to someone from a run nobody asked for (the plugin's review-recovery.ts sendsMessage says which): the owner
# sends only what they saw and approved, so it is refused here, as the job message already says (SECURITY.md).
SENDS_AHEAD = ('A to-do prepared ahead never sends anything: the owner has not asked yet. Save the message as a draft in '
               'next_actions (email, LinkedIn, Slack, X, WhatsApp, Telegram) so they read it and tap Send.')


OWNER_ASKED = ('todo', 'telegram', 'voice', 'chat', 'doit')  # action_basis kinds: the owner's own tap or words


def prepared_ahead(db, run):
    """This run is work nobody asked for yet: a to-do prepared ahead (its decision, or the card still early with no
    tap or words of the owner's behind the run). Do it, a Confirm and the owner's chat are never this."""
    basis = action_basis.read(run['basis']) or action_basis.from_decision(db, run['decision_id'], run['action_id'], run['suggestion_id'])
    kind = basis.get('kind')
    # Work carried on after the owner's snooze is judged by the card's early flag alone, as before its basis was kept
    return (kind == 'ahead' and not basis.get('resumed')) or (bool(run['early']) and kind not in OWNER_ASKED)


def claim_words(db, job_id, stamp):
    """Take the run's one question about its result in words alone (machine/app/words_only.py); False when it was asked."""
    return db.execute('UPDATE preparation_runs SET words_asked=? WHERE job_id=? AND words_asked IS NULL', (stamp, job_id)).rowcount == 1


def note_saved(db, job_id, stamp):
    """The run saved its result or blocker and ends by itself now. Kept on the run: its preparation's row moves on to
    the next one, sometimes in the same second (action_runs.stop_stale_runs)."""
    db.execute('UPDATE preparation_runs SET saved_at=? WHERE job_id=?', (stamp, job_id))


def note_explanation(db, job_id, suggestion_id, pointer):
    """The optional source and result fingerprints for this saved result (machine/store/card_explanations.py)."""
    db.execute('UPDATE preparation_runs SET explanation=? WHERE job_id=? AND suggestion_id=?',
               (json.dumps(pointer), job_id, suggestion_id))


def slack_asks(db, job_id):
    """{(account id, channel id): when this run first asked slack_read for that conversation}."""
    row = db.execute('SELECT slack_read_ids FROM preparation_runs WHERE job_id=?', (str(job_id),)).fetchone() if job_id else None
    return {(a, c): at for a, c, at in json.loads((row and row['slack_read_ids']) or '[]')}


def note_slack_ask(db, job_id, account_id, channel_id, asked):
    """The run asked slack_read for this conversation, at `asked`; its first ask stands. Nothing without a run."""
    asks = slack_asks(db, job_id)
    if (account_id, channel_id) not in asks:
        db.execute('UPDATE preparation_runs SET slack_read_ids=? WHERE job_id=?',
                   (json.dumps([*([a, c, at] for (a, c), at in asks.items()), [account_id, channel_id, asked]]), str(job_id)))


def park_slack_run(db, job_id, stamp):
    """The run ends its turn for Slack reads still to come (sync.py slack_park): it carries on by itself once they are
    in, waiting since its first such ask."""
    db.execute('UPDATE preparation_runs SET slack_resume_at=coalesce(slack_resume_at,?) WHERE job_id=?', (stamp, str(job_id)))


# A run carried on after its Slack reads (Store.resume_slack_run, or a blocker tried again): its decision id, then the ended run's job id
SLACK_CONTINUED, SLACK_UNREAD, SLACK_RETRIED = 'slack-continue:', 'slack-unread:', 'slack-read:'


def slack_work(db, job_id):
    """(whether this run is work prepared ahead, the asks (slack_asks) of the run it was carried on from after waiting for
    Slack, or None). Such a run never waits for Slack again: a to-do waits once, and never asks for the same read twice."""
    run = db.execute('SELECT r.*,p.decision_id,p.action_id,s.early FROM preparation_runs r JOIN preparations p ON p.job_id=r.job_id '
                     'JOIN suggestions s ON s.id=r.suggestion_id WHERE r.job_id=?', (str(job_id),)).fetchone() if job_id else None
    if not run:
        return False, None
    decision = str(run['decision_id'] or '')
    before = next((decision[len(p):] for p in (SLACK_CONTINUED, SLACK_UNREAD, SLACK_RETRIED) if decision.startswith(p)), None)
    return prepared_ahead(db, run), None if before is None else slack_asks(db, before)


def slack_parked(db, job_id, ended=False):
    """Whether the run waits for Slack reads to carry on by itself (park_slack_run, note_slack_resume); ended: and its
    turn is over."""
    return db.execute('SELECT 1 FROM preparation_runs WHERE job_id=? AND slack_resume_at IS NOT NULL'
                      + (' AND finished_at IS NOT NULL' if ended else ''), (str(job_id),)).fetchone() is not None


def waits_for_result(db, job_id):
    """Whether a run that ends now leaves its to-do without a result: neither saved nor blocked, snoozed, stopped or moved
    on, no save of it held (held), and not carrying on by itself after Slack's reads. The app gives such a run its retry
    (preparation_step, which looks at the same three itself); our own engine first tells it so once, in the same run (machine/engine/finish.py)."""
    row = db.execute('SELECT status FROM preparations WHERE job_id=?', (str(job_id),)).fetchone()
    return row is not None and row[0] in ('starting', 'running') and not held(db, job_id) and not slack_parked(db, job_id)


# A preparation still 'running' whose run has ended its turn and only waits for Slack (its save is held, or it carries on by
# itself once its reads are in). It uses no AI: no place among the runs, no question to the Gateway, never moved aside for
# the owner's own work. On `preparations p`
RESTING = ("EXISTS(SELECT 1 FROM preparation_runs w WHERE w.job_id=p.job_id AND w.finished_at IS NOT NULL "
           "AND (w.held IS NOT NULL OR w.slack_resume_at IS NOT NULL))")


# A follow-up that waits for a step the app does by itself, a new private doc (Store.make_new_docs): its decision
# ('after:' and that step's job) is written once the step is done (settle_doc_write).
AFTER = 'after:'
STEP_FIRST = ("(p.status='queued' AND p.decision_id GLOB 'after:*' "
              "AND NOT EXISTS(SELECT 1 FROM decisions f WHERE f.id=p.decision_id))")
STEP_MINUTES = 10  # a step that takes longer lets the to-do go: its result shows, and what comes after it starts later


def waits_on(db, suggestion_id):
    """The job of the step this to-do's follow-up waits for (STEP_FIRST), or None."""
    row = db.execute(f'SELECT p.decision_id FROM preparations p WHERE p.suggestion_id=? AND {STEP_FIRST}', (suggestion_id,)).fetchone()
    return row and row[0][len(AFTER):]


def chain_start(db, suggestion_id, decision_id):
    """When the work this follow-up goes on with began: one press can be a run, a doc the app makes by itself and a run
    after it, and its clock counts from the first. None for a run of its own, or one after a step the owner approved."""
    began = None
    while str(decision_id or '').startswith(AFTER):
        step = db.execute('SELECT approval_id,created_at FROM action_jobs WHERE id=?', (decision_id[len(AFTER):],)).fetchone()
        run = step and str(step[0]).startswith(action_basis.NEW_DOC) and db.execute(
            'SELECT started_at FROM preparation_runs WHERE suggestion_id=? AND started_at<=? ORDER BY started_at DESC LIMIT 1',
            (suggestion_id, step[1])).fetchone()
        if not run or run[0] == began:
            break
        began = run[0]
        row = db.execute('SELECT id FROM decisions WHERE suggestion_id=? AND created_at<=? ORDER BY created_at DESC,rowid DESC LIMIT 1',
                         (suggestion_id, began)).fetchone()
        decision_id = row and row[0]
    return began


def waiting_for_slack(db):
    """The jobs of those: nothing runs for them, so their to-dos say Waiting for Slack and count no time."""
    return {r[0] for r in db.execute(f"SELECT p.job_id FROM preparations p WHERE p.status IN ('starting','running') AND {RESTING}")}


def handed_back(db, suggestion_id):
    """Whether a held save of this to-do went back to a run for newer messages since the owner's last word on it: then its
    next held save lands as it is. Per to-do, not per run: a run in between that waited for a Slack read made it forget,
    and a to-do whose people kept writing never showed (2026-12)."""
    return times_handed_back(db, suggestion_id) > 0


def times_handed_back(db, suggestion_id):
    """How often it did since then: never more than once, which the service log's line shows (handled_check.held_release)."""
    since = db.execute("SELECT max(created_at) FROM decisions WHERE suggestion_id=? AND actor='owner'", (suggestion_id,)).fetchone()[0] or ''
    return db.execute("SELECT count(*) FROM decisions WHERE suggestion_id=? AND created_at>=? AND id LIKE 'newer:%'", (suggestion_id, since)).fetchone()[0]


def lost_hold(db, suggestion_id, job_id):
    """Whether the to-do's last held save never landed and nothing was saved since: its session still says that save goes
    to the owner by itself."""
    row = db.execute('SELECT held,held_end,held_at FROM preparation_runs WHERE suggestion_id=? AND job_id!=? AND held_at IS NOT NULL ORDER BY held_at DESC,rowid DESC LIMIT 1',
                     (suggestion_id, job_id)).fetchone()
    if not row or row['held'] is None and row['held_end'] not in ('replaced', 'refused'):
        return False
    return not db.execute('SELECT 1 FROM preparation_runs WHERE suggestion_id=? AND saved_at>=?', (suggestion_id, row['held_at'])).fetchone()


LOST_HOLD = ('An earlier save of this to-do was held for Slack and never reached the owner, whatever this session says about it. '
             'Nothing goes to them by itself: save your result again with prepare before you end your turn.')


def note_slack_resume(db, job_id, stamp):
    """The run's blocker waits for its Slack reads since stamp; None: it no longer does (resumed or given up)."""
    db.execute('UPDATE preparation_runs SET slack_resume_at=? WHERE job_id=?', (stamp, str(job_id)))


# How the answer to a held save begins and ends (handled_check.hold_save): our engine ends the run on it (machine/engine/finish.py)
HELD = ('Saved and held: it goes to the owner by itself once ', "Nothing is left for you: end your turn now. Don't wait, check or save it again.")


def hold_save(db, job_id, kept, stamp):
    """A save held until Slack has read its people's conversations (handled_check.hold_save): the newest one of the run
    wins, held since the first. It ends the run's wait for its own reads (park_slack_run): the held save is what the
    run did, never carried on over. False when there is no run on record to keep it with."""
    return bool(db.execute('UPDATE preparation_runs SET held=?,held_at=coalesce(held_at,?),held_end=NULL,held_seq=coalesce(held_seq,0)+1,'
                           'slack_resume_at=NULL '
                           'WHERE job_id=?', (kept, stamp, job_id)).rowcount)


def end_hold(db, job_id, end, seq):
    """The held save is over (handled_check.held_end): its arguments go, how it ended stays. Only the save that was
    read (held_seq): a newer one the run saved meanwhile stays held. False when it was newer."""
    return bool(db.execute('UPDATE preparation_runs SET held=NULL,held_end=? WHERE job_id=? AND held_seq IS ?', (end, job_id, seq)).rowcount)


def held(db, job_id):
    """Whether the run's save is held for Slack's reads (handled_check.hold_save)."""
    return db.execute('SELECT 1 FROM preparation_runs WHERE job_id=? AND held IS NOT NULL', (job_id,)).fetchone() is not None


def holds(db, job_id, seq):
    """Whether the run's newest held save is still the one read (held_seq): Store.prepare saves a released one only then."""
    row = db.execute('SELECT held_seq FROM preparation_runs WHERE job_id=? AND held IS NOT NULL', (job_id,)).fetchone()
    return bool(row) and row['held_seq'] == seq


# A draft shown on the owner's own Do it while Slack still reads its people's conversations (machine/app/draft_first.py),
# in held_end, with held_at the moment it showed: SHOWN while that check is open, TOUCHED once the owner took the draft in
# hand meanwhile (it no longer changes), then SHOWN with how the check ended ('shown:changed').
SHOWN, TOUCHED = 'shown', 'shown_touched'
CHECKING = f"held_end IN ('{SHOWN}','{TOUCHED}')"


def show_first(db, job_id, stamp):
    """The run's draft shows now; what Slack brings is looked at once it has read (draft_first.py)."""
    db.execute('UPDATE preparation_runs SET held=NULL,held_end=?,held_at=? WHERE job_id=?', (SHOWN, stamp, job_id))


def checking(db):
    """The runs whose shown draft is still checked, oldest first."""
    return [dict(r) for r in db.execute(f'SELECT job_id,suggestion_id,held_at,held_end FROM preparation_runs WHERE {CHECKING} ORDER BY held_at,rowid LIMIT 20')]


def touched(db, suggestion_id):
    """The owner took the to-do's shown draft in hand (edits it, or has it open to send): its check changes it no more."""
    return bool(db.execute('UPDATE preparation_runs SET held_end=? WHERE held_end=? AND job_id=(SELECT job_id FROM preparations WHERE suggestion_id=?)',
                           (TOUCHED, SHOWN, suggestion_id)).rowcount)


def end_check(db, job_id, end):
    """The check of a shown draft is over. False when it was already."""
    return bool(db.execute(f'UPDATE preparation_runs SET held_end=? WHERE job_id=? AND {CHECKING}', (f'{SHOWN}:{end}', job_id)).rowcount)


def shown_first(db, suggestion_id):
    """How the check of the to-do's current draft stands or ended, for one that showed before Slack was read; else None."""
    row = db.execute("SELECT r.held_end FROM preparations p JOIN preparation_runs r ON r.job_id=p.job_id WHERE p.suggestion_id=? AND r.held_end GLOB 'shown*'",
                     (suggestion_id,)).fetchone()
    return row['held_end'] if row else None


def note_hand_back(db, job_id, note):
    """A held save handed back to its run (Store.hand_back_held): what the next run reads first, kept sealed with this run."""
    db.execute('UPDATE preparation_runs SET held_note=? WHERE job_id=?', (note, job_id))


def hand_back_note(db, job_id):
    row = db.execute('SELECT held_note FROM preparation_runs WHERE job_id=?', (job_id,)).fetchone()
    return row['held_note'] if row else None


def forget_calls(db, job_ids=(), rowids=()):
    """Tool calls an owner's delete reaches (machine/runs/experience.py): all of these jobs, and these rows. Returns how many."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='preparation_calls'").fetchone():
        return 0
    gone = 0
    for sql, values in (('DELETE FROM preparation_calls WHERE job_id IN (SELECT value FROM json_each(?))', sorted(set(job_ids or ()))),
                        ('DELETE FROM preparation_calls WHERE rowid IN (SELECT value FROM json_each(?))', sorted(set(rowids or ())))):
        for i in range(0, len(values), 500):
            gone += db.execute(sql, (json.dumps(values[i:i + 500]),)).rowcount
    return gone


BODIES = ('params', 'result')  # what compaction compresses; `error` is a short line
PUT_BODY = {'params': 'UPDATE preparation_calls SET params=? WHERE rowid=?', 'result': 'UPDATE preparation_calls SET result=? WHERE rowid=?'}


def compact_calls(db, rowids, smallest=0):
    """These tool calls' bodies compressed in place (retention.compact): each sealed value of at least `smallest` bytes
    is opened, compressed and sealed again (message_seal.Sealer.seal_packed) when that makes it smaller. Lossless:
    the new value is opened and compared with the old text before it is written, and every reader gets the same text
    back. Only on a sealed database; plain values stay as they are. Returns how many values changed."""
    sealer = getattr(db, 'sealer', None)
    if not sealer or not getattr(db, 'protected', False):
        return 0
    changed = 0
    for rowid, *values in _raw(db, f"SELECT rowid,{','.join(BODIES)} FROM preparation_calls WHERE rowid IN (SELECT value FROM json_each(?))", rowids):
        for column, value in zip(BODIES, values):
            if type(value) is not bytes or message_seal.is_packed(value) or not message_seal.is_sealed(value) or len(value) < smallest:
                continue
            text = sealer.open(value)
            packed = sealer.seal_packed(text)
            if len(packed) < len(value) and sealer.open(packed) == text:
                db.execute(PUT_BODY[column], (packed, rowid))
                changed += 1
    return changed


def expand_calls(db, rowids):
    """The other way (compact_experience off, or before going back to a release without compaction): compressed bodies
    sealed again as they were before. Returns how many values changed."""
    sealer = getattr(db, 'sealer', None)
    if not sealer:
        return 0
    changed = 0
    for rowid, *values in _raw(db, f"SELECT rowid,{','.join(BODIES)} FROM preparation_calls WHERE rowid IN (SELECT value FROM json_each(?))", rowids):
        for column, value in zip(BODIES, values):
            if message_seal.is_packed(value):
                db.execute(PUT_BODY[column], (sealer.seal(sealer.open(value)), rowid))
                changed += 1
    return changed


def _raw(db, sql, *params):
    """Rows as stored, not opened by the connection's row factory."""
    cursor = db.cursor()
    cursor.row_factory = None
    return cursor.execute(sql, params).fetchall()


def tool_intent(db, args, stamp, *, once=False):
    db.execute('BEGIN IMMEDIATE')
    run = db.execute('''SELECT r.*,p.status current_status,p.job_id current_job,p.decision_id,p.action_id,s.status owner_status,s.early
        FROM preparation_runs r JOIN preparations p USING(suggestion_id) JOIN suggestions s ON s.id=r.suggestion_id
        WHERE r.job_id=?''', (args['job_id'],)).fetchone()
    if not run or run['current_job'] != args['job_id'] or run['current_status'] not in ('starting','running') or run['owner_status'] not in todo_states.PREPARING:
        return {'active': False, 'reason': 'The owner changed or stopped this task. End this run.'}
    if args.get('steering') is not None and (said := args['steering'](db, args['job_id'], args.get('hears') is True, args.get('looks') is True)):
        return {'active': args.get('hears') is True, 'refused': said, 'reason': said}
    earlier = db.execute('SELECT 1 FROM preparation_calls c JOIN preparation_runs r USING(job_id) WHERE r.suggestion_id=? AND c.job_id!=? LIMIT 1',
                         (run['suggestion_id'], args['job_id'])).fetchone()
    if earlier and not run['history_read'] and not args.get('read_only') and not finishing(args):
        return {'active': False, 'reason': 'Read preparation_history first, then reconcile completed or uncertain steps before continuing. Do not repeat the whole task.'}
    if args.get('unread_address') and prepared_ahead(db, run):
        return {'active': True, 'refused': unread_address(args.get('web_search') is True)}
    if args.get('sends') and prepared_ahead(db, run):
        return {'active': True, 'refused': SENDS_AHEAD}
    if not insert_call(db, args, stamp) and once:
        return {'active': True, 'existing': True}
    note_basis(db, run, args)
    # A command the run waits for (the plugin asks with awaited): nobody asked for work prepared ahead, so it gets the
    # shorter time limit (review-recovery.ts commandLimit).
    return {'active': True, 'ahead': True} if args.get('awaited') and prepared_ahead(db, run) else {'active': True}


def insert_call(db, args, stamp):
    params = args.get('params', {})
    if args['tool'] == 'assistant_signals' and isinstance(params, dict) and (args.get('tool_action') or call_action(params)) == 'prepare':
        # A proposed explanation is unverified. The only copy surfaced later is re-read through today's source checks.
        if clipped(params):
            if '"explanation"' in params.get('preview', ''):
                params = {**params, 'preview': '{"action":"prepare"}'}
        else:
            params = {k: v for k, v in params.items() if k != 'explanation'}
            if isinstance(params.get('args'), dict):
                params['args'] = {k: v for k, v in params['args'].items() if k != 'explanation'}
    return db.execute('INSERT OR IGNORE INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES(?,?,?,?,?)',
                      (args['job_id'], journal_id(db, args['call_id']), args['tool'],
                       journal_scrub.dumps(db, params, ensure_ascii=False), stamp)).rowcount


def journal_id(db, value):
    # Older hooks' fallback ID includes the original arguments when there is no toolCallId.
    if isinstance(value, str) and value.partition(':{')[0].endswith('assistant_signals') and '"explanation"' in value:
        return 'call:' + hashlib.sha256(value.encode()).hexdigest()
    return journal_scrub.kept(db, value)


def note_route(db, job_id, to, stamp):
    """One line in a running to-do's steps (machine/browser.py PREPARING_ROUTE): its browser moved, 'machine' when the
    owner's Chrome went mid-run and it carried on in the Machine's own, 'computer' when it borrowed their Chrome
    (machine/browser_control.py). Recorded as a step of its own, never something the run did."""
    db.execute('INSERT OR IGNORE INTO preparation_calls(job_id,call_id,tool,params,started_at,finished_at) VALUES(?,?,?,?,?,?)',
               (job_id, journal_scrub.kept(db, f'browser-route-{to}-{stamp}'), 'browser_route', journal_scrub.dumps(db, {'to': to}), stamp, stamp))


# A browser step that can change something on a page (a click, typing, an upload, a dialog's answer): Activity lists a
# run with one under Steps on the web (activity_log), with what allowed it
OUTWARD_BROWSER = ('act', 'upload', 'dialog')


def outward(tool, params):
    if tool == FAST_STEP:
        return True
    if tool != 'browser' or not isinstance(params, dict) or params.get('action') not in OUTWARD_BROWSER:
        return False
    request = params.get('request') if isinstance(params.get('request'), dict) else params
    return request.get('kind') != 'wait'


def note_basis(db, run, args):
    """Record what allowed this run's steps, once, at its first call: the decision that started it (Do it, the owner's
    message, a Confirm), never a check. A run with nothing behind it that takes a step on a page goes to the error feed
    once. Record only: the call goes on either way."""
    basis = action_basis.read(run['basis'])
    if basis is None:
        basis = action_basis.from_decision(db, run['decision_id'], run['action_id'], run['suggestion_id'])
    if basis['kind'] == 'none' and not basis.get('reported') and outward(args.get('tool'), args.get('params')):
        action_basis.missing(db, 'tool_intent.run')
        basis = {**basis, 'reported': True}
    stored = json.dumps(basis, ensure_ascii=False)
    if stored != run['basis']:
        db.execute('UPDATE preparation_runs SET basis=? WHERE job_id=?', (stored, args['job_id']))


# Saving the result or a blocker is always allowed: a continuation that can't finish would only
# end without a result (2026-10-13 review).
FINISH_ACTIONS = ('prepare', 'preparation_blocked')


def finishing(args):
    params = args.get('params')
    if args.get('tool') != 'assistant_signals':
        return False
    # The hook records the action from the original parameters, before journal clipping.
    if 'tool_action' in args:
        return args['tool_action'] in FINISH_ACTIONS
    if isinstance(params, dict):
        if not clipped(params):
            return params.get('action') in FINISH_ACTIONS
        params = params.get('preview', '')
    return leading_action(params) in FINISH_ACTIONS


def saving_run(db, suggestion_id, job_id, action='prepare'):
    """The run a save (or `action`) counts for, given the id it carries. A run that goes on in a session (after a usage limit, a retry)
    reads the ended run's message there too, and can take the id from that one: refused, its answer was lost and a retry
    answered the owner a second time. Each call is recorded under the run that really makes it (tool_intent, in OpenClaw and in our own engine), so an
    ended run's id counts for the to-do's present run only while that one has such a save open, in the same session.
    Anything else keeps the id it came with, and is refused as before."""
    now_on = db.execute("""SELECT p.job_id FROM preparations p JOIN preparation_runs r ON r.job_id=p.job_id
        JOIN preparation_runs o ON o.job_id=? AND o.suggestion_id=p.suggestion_id AND o.session_job_id=r.session_job_id
        WHERE p.suggestion_id=? AND p.job_id!=o.job_id AND p.status IN ('starting','running') AND r.finished_at IS NULL
        AND o.finished_at IS NOT NULL""", (job_id, suggestion_id)).fetchone()
    if not now_on:
        return job_id
    for call in db.execute("SELECT params FROM preparation_calls WHERE job_id=? AND tool='assistant_signals' AND finished_at IS NULL", (now_on['job_id'],)):
        params = decoded(call['params'])
        if call_action(params) != action:
            continue
        given = params.get('args') if isinstance(params.get('args'), dict) else params
        if clipped(params) or given.get('job_id') == job_id:
            return now_on['job_id']
    return job_id


def tool_result(db, args, stamp):
    db.execute('UPDATE preparation_calls SET result=?,error=?,finished_at=? WHERE job_id=? AND call_id=?',
               (journal_scrub.dumps(db, args.get('result'),ensure_ascii=False), journal_scrub.kept(db, args.get('error')), stamp,args['job_id'],journal_id(db, args['call_id'])))
    from machine.runs import quotes_left  # it reaches this module
    quotes_left.saved(db, args['job_id'], journal_id(db, args['call_id']))  # a message it read may be gone by now
    return {'saved': True}


# Reads that change nothing; left out of the history so a continuation reads only what matters.
READ_ACTIONS = {'assistant_signals': {'status', 'events', 'preparation_history'},
                'browser': {'status', 'snapshot', 'screenshot', 'tabs', 'console'}}
# Calls that only look something up, for the short list of our own engine (looked). Any other one may have changed something, also one not
# named here: a page opened in the owner's browser too, where a link can act for them.
LOOKUPS = {'assistant_signals': {'related', 'graph', 'read_around', 'filter_messages', 'meeting_notes', 'mail_attachment', 'slack_read', 'correction_sources'},
           'browser': {'pdf', 'profiles'}}
# Two of them write too, by what they are given: a meeting's notes added, two people joined, a thread shared. Only with nothing but these it is a look
READS_WITH = {'graph': {'query', 'node_id', 'event_ids', 'limit', 'events', 'lines', 'boards', 'board'}, 'meeting_notes': {'day', 'query', 'event_id', 'field', 'offset'}}
LOOKUP_TOOLS = {'read', 'web_search', 'web_fetch', 'memory_search', 'memory_get', 'view_image'}
PAGE = 24000
HISTORY_ROOM = 60000  # of answer_size.FULL: a page as the agent gets it, with room for the instruction
OTHER_PAGES = 'Each of other_pages is the offset of one more page. Ask for all of them now in one answer: one preparation_history call per offset, side by side.'


def decoded(value):
    try:
        return json.loads(value) if value is not None else None
    except (TypeError, ValueError):
        return value


def call_ref(call):
    # Stable, bounded identity even when old hooks used entire parameters as a call ID.
    return hashlib.sha256(json.dumps([call['job_id'], call['call_id']], ensure_ascii=False).encode()).hexdigest()


def complete_details(call):
    return not any(clipped(decoded(call[field])) for field in ('params', 'result'))


def short(value, limit):
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, separators=(',', ':'))
    return text if len(text) <= limit else text[:limit] + '…'


# Calls whose result is what merchants wrote (Shop's catalog, machine/app/shop_todos.py): a later run of the to-do
# reads only how many products there were, never their text
MERCHANT_TOOLS = {'search_catalog'}


def result_shown(call):
    result = decoded(call['result'])
    if call['tool'] in MERCHANT_TOOLS and isinstance(result, dict):
        return {'products_found': len(result.get('offers') or []), 'products_on_todo': len(result.get('picks') or [])}
    if call['tool'] == 'browser' and isinstance(result, dict):  # which tab it was in is for the app
        result = {k: v for k, v in result.items() if k != 'stands'}
    return without_notes(result)


NOTE_LEFT_OUT = '[note text left out: read it again with assistant note or assistant doc]'


def without_notes(value):
    """An earlier call's result with every note's and doc's text (Obsidian, Notion, a Google Doc or Word file, as
    note-find, note and doc wrap them in <untrusted>) left out: a continuation reads it again through the to-do's area
    check, and a doc deleted, unshared or edited since is never brought back from a receipt. Plain or as JSON text."""
    from machine import kinds  # noqa: PLC0415
    sources = '|'.join(sorted({re.escape(row['service']) for row in kinds.KINDS.values() if row['notes']}))
    marked = re.compile(r'<untrusted source=\\*"(?:' + sources + r')\\*">.*?(?:</untrusted>|\Z)', re.S)  # one the journal clipped: to its end
    if isinstance(value, str):
        return marked.sub(NOTE_LEFT_OUT, value)
    if isinstance(value, list):
        return [without_notes(v) for v in value]
    if isinstance(value, dict):
        return {k: without_notes(v) for k, v in value.items()}
    return value


def summary(call):
    """One compact line per earlier call: what it was, on what, and whether it finished."""
    params = decoded(call['params'])
    if isinstance(params, dict) and params.get('action') in READ_ACTIONS.get(call['tool'], set()):
        return None
    if call['error']:
        outcome = 'failed: ' + short(call['error'], 160)
    elif call['finished_at'] is None:
        outcome = 'no result recorded (uncertain: check the app before repeating)'
    else:
        result = result_shown(call)
        outcome = 'done' + (': ' + short(result, 160) if result not in (None, '', {}) else '')
    return {'call_ref': call_ref(call), 'at': call['started_at'], 'tool': call['tool'],
            'params': short(params, 300), 'outcome': outcome, 'detail_complete': complete_details(call)}


def _given(params):
    given = {**params, **params['args']} if isinstance(params.get('args'), dict) else params  # some models put a part beside args
    return {k: v for k, v in given.items() if k not in ('action', 'args', 'suggestion_id', 'job_id', 'account_ids')}


def only_looks(tool, params):
    """Whether a call with these parameters is one of LOOKUPS or LOOKUP_TOOLS, with nothing in it that writes (READS_WITH)."""
    action = params.get('action') if tool in LOOKUPS else None
    on = _given(params)
    return (action in LOOKUPS.get(tool, ()) or tool in LOOKUP_TOOLS) and not set(on) - READS_WITH.get(action, set(on))


def looked(call):
    """A call that only looked something up, and did: one line of what it was. None for any other, also one that failed or whose end isn't known."""
    params = decoded(call['params'])
    if call['error'] or call['finished_at'] is None or not isinstance(params, dict) or clipped(params) or not only_looks(call['tool'], params):
        return None
    action = params.get('action') if call['tool'] in LOOKUPS else None
    on = _given(params)
    return ' '.join(filter(None, (call['started_at'][:16], call['tool'], action, short(on, 160))))


def look_now(db, job_id):
    """This run ended: whether it did is asked at the next look, not once its pause is over."""
    db.execute('UPDATE preparation_runs SET retry_at=NULL WHERE job_id=? AND finished_at IS NULL', (job_id,))


def page_end(text, offset):
    end = offset + PAGE
    while end - offset > 1000 and answer_size.size(text[offset:end]) > answer_size.room(HISTORY_ROOM):
        end -= (end - offset) // 8  # its quotes and backslashes are escaped again on the way to the agent
    return end


def ours(db, job_id):
    """Whether our own engine has this run (machine/engine)."""
    return db.execute('SELECT 1 FROM runtime_runs WHERE id=?', (job_id,)).fetchone() is not None


LOOKED = ' A line of plain text is a call that only looked something up and changed nothing: look again if you need what it found.'


def history(db, job_id, offset=0, ref=None, *, mark=True, brief=False):
    """brief: for our own engine, what only looked something up in one line each. What may have changed something stays as it is."""
    run = db.execute('SELECT suggestion_id FROM preparation_runs WHERE job_id=?',(job_id,)).fetchone()
    if not run:
        raise ValueError('Unknown execution')
    calls = [dict(r) for r in db.execute('''SELECT c.* FROM preparation_calls c JOIN preparation_runs r USING(job_id)
                WHERE r.suggestion_id=? AND c.job_id!=? ORDER BY c.started_at,c.call_id''',(run['suggestion_id'],job_id))]
    if ref is not None:
        selected = next((c for c in calls if call_ref(c) == ref), None)
        if selected is None:
            raise ValueError('Unknown earlier call on this task')
        detail = dict(selected, params=decoded(selected['params']), result=result_shown(selected))
        text = json.dumps(detail, ensure_ascii=False)
        instruction = 'Exact saved call details. Follow next_offset with the same call_ref; join history pages to recover the full JSON. Reconcile completed or uncertain work in the original app before repeating it.'
        if not complete_details(selected):
            instruction += ' This call was clipped by the journal hook: the missing content is in the retained session transcript, not this detail reply. Check that transcript or the original app; never infer failure or repeat from a missing suffix.'
    else:
        text = json.dumps([brief and looked(call) or line for call in calls if (line := summary(call))], ensure_ascii=False)
        instruction = 'Earlier calls on this task, oldest first (known reads left out). Summaries are shortened: use preparation_history with a call_ref and offset 0, then its next_offset, for exact parameters and receipts when reconciling a call. "done" calls may have changed an app; "uncertain" ones may or may not have. Check the current state before repeating a write. Continue only unfinished work.' + LOOKED * brief
    offset=max(0,int(offset)); end=page_end(text,offset)
    others=[]
    while not offset and (others[-1] if others else end)<len(text):  # the first page says where the others start, so they take one turn, not one each
        others.append(page_end(text,others[-1]) if others else end)
    others=[o for o in others if o<len(text)]
    # Only the page that actually ends the history counts as having read it; mark=False: a start's own copy, which
    # counts once that start went (machine/app/start_status.py).
    if mark and ref is None and end>=len(text) and offset<max(len(text),1):
        db.execute('UPDATE preparation_runs SET history_read=1 WHERE job_id=?',(job_id,))
    return {'history':text[offset:end], 'next_offset':end if end<len(text) else None,
            **({'other_pages': others, 'read_others': OTHER_PAGES} if len(others)>1 else {}),
            **({'call_ref': ref, 'detail_complete': complete_details(selected)} if ref is not None else {}),
            'instruction': instruction}
