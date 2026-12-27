"""The draft written when the owner opens a to-do that waits for a reply (machine/app/draft_on_open.py): when one may start,
and how a to-do goes back when it came to nothing.

It is a draft ahead (Store.start_ahead) under a decision of its own, PREFIX with the to-do and what its messages were then
(ahead_rank.decision). That decision is the mark that keeps it to once per state of the to-do, and it counts as a draft
ahead in the day's room. No table of its own."""
import json

from machine.briefings import prep as meeting_prep
from machine.runs import preparation_state
from machine import todo_states
from machine.store import ahead_hold, ahead_rank, cards

PREFIX = ahead_hold.OPENED  # quiet: its to-do was sent already, and the owner is looking at it
TRIES = 3          # for one state of a to-do, when the ones before failed
DAILY = 8          # at most this many in 24 hours, inside the day's room for drafts ahead
WAIT_SECONDS = 20  # one that couldn't start by then isn't waited for: Do it works as always


FAILED = 'error'   # how a try's run ends when it failed: it wasn't the turn's own answer (one_turn.ANSWERED)


def mine(decision_id):
    return str(decision_id or '').startswith(PREFIX)


def spent(db, since):
    return db.execute("SELECT count(*) FROM decisions WHERE choice='prepare_ahead' AND created_at>=? AND id LIKE ?",
                      (since, PREFIX + '%')).fetchone()[0]


def decision(db, sid, now):
    """The decision id a draft for this to-do as it is now would have; None when it has a draft or anything is done with
    it already, when it is no ordinary to-do, or when one was tried for these messages (on opening or by rank)."""
    card = db.execute("""SELECT event_ids,dedupe_key FROM suggestions s WHERE id=? AND status=? AND next_action IS NULL AND owner_step=0
        AND handled_hint IS NULL AND (expires_at IS NULL OR expires_at>?)
        AND NOT EXISTS(SELECT 1 FROM preparations WHERE suggestion_id=s.id AND status='blocked')
        AND NOT EXISTS(SELECT 1 FROM first_look_ahead WHERE suggestion_id=s.id)
        AND NOT EXISTS(SELECT 1 FROM follow_up_cards WHERE suggestion_id=s.id)
        AND NOT EXISTS(SELECT 1 FROM skill_clusters WHERE suggestion_id=s.id)""", (sid, todo_states.PENDING, now)).fetchone()
    if not card or meeting_prep.is_briefing(card['dedupe_key']):
        return None
    if not ahead_rank.decision(db, sid, card['event_ids']):
        return None
    for n in range(1, TRIES + 1):  # the first has the plain key, a later one its number
        key = ahead_rank.decision(db, sid, card['event_ids'], prefix=PREFIX if n == 1 else f'{PREFIX}{n}:')
        if key:
            return key
        last = db.execute('SELECT created_at FROM decisions WHERE id LIKE ? ORDER BY rowid DESC LIMIT 1', (f"{PREFIX}{'' if n == 1 else f'{n}:'}{sid}:%",)).fetchone()
        run = last and db.execute('SELECT status FROM preparation_runs WHERE suggestion_id=? AND started_at>=? ORDER BY rowid DESC LIMIT 1',
                                  (sid, last['created_at'])).fetchone()
        if not last or run and run['status'] != FAILED:
            return None  # it answered, or a draft of theirs came of it
    return None


def why_not(db, sid):
    """For the log, once decision() said None: 'has_draft' (or is past needing one), 'special' (no ordinary to-do) or 'tried'."""
    card = db.execute("""SELECT status,next_action,owner_step,handled_hint,dedupe_key,EXISTS(SELECT 1 FROM preparations WHERE suggestion_id=s.id AND status='blocked')
        OR EXISTS(SELECT 1 FROM first_look_ahead WHERE suggestion_id=s.id) OR EXISTS(SELECT 1 FROM follow_up_cards WHERE suggestion_id=s.id)
        OR EXISTS(SELECT 1 FROM skill_clusters WHERE suggestion_id=s.id) OR EXISTS(SELECT 1 FROM ahead_holds WHERE suggestion_id=s.id) other
        FROM suggestions s WHERE id=?""", (sid,)).fetchone()
    if not card or card['status'] != todo_states.PENDING or card['next_action'] is not None:
        return 'has_draft'
    return 'special' if card['owner_step'] or card['handled_hint'] is not None or card['other'] or meeting_prep.is_briefing(card['dedupe_key']) else 'tried'


def newest(db, sid):
    """The to-do's messages, newest first: [(event id, metadata)]."""
    return [(r['id'], json.loads(r['metadata'] or '{}')) for r in db.execute(
        'SELECT id,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each((SELECT event_ids FROM suggestions WHERE id=?))) '
        'ORDER BY occurred_at DESC,id DESC', (sid,))]


def put_back(db, job_id, stamp, failed=False):
    """This draft came to nothing (it needs the full run, or couldn't start): the to-do is as it was before it was opened.
    'back'; the owner's press when they pressed Do it meanwhile: the run starts over as theirs, under its new job id;
    None when the to-do moved on by itself (snoozed, done, a note of theirs)."""
    job = db.execute('SELECT p.suggestion_id,p.decision_id,s.early,s.status FROM preparations p JOIN suggestions s ON s.id=p.suggestion_id '
                     'WHERE p.job_id=?', (job_id,)).fetchone()
    if not job or not mine(job['decision_id']) or job['status'] != todo_states.ACCEPTED:
        return None
    sid = job['suggestion_id']
    if not job['early']:
        press = db.execute("SELECT id FROM decisions WHERE suggestion_id=? AND choice='accept' ORDER BY rowid DESC LIMIT 1", (sid,)).fetchone()
        return press and preparation_state.start_over(db, job_id, stamp, press['id'])
    preparation_state.forget(db, job_id, stamp, FAILED if failed else 'aborted')
    cards.ahead_dropped(db, sid, stamp)
    return 'back'


def settle(db, before, stamp):
    """Drafts on opening that ended without a result, wait for a second try, or couldn't start since `before`."""
    for row in db.execute("SELECT p.job_id,p.error FROM preparations p JOIN suggestions s ON s.id=p.suggestion_id WHERE s.early=1 AND s.status=? "
                          "AND p.decision_id LIKE ? AND (p.status='blocked' OR p.status='queued' AND (p.attempts>0 OR p.created_at<?))",
                          (todo_states.ACCEPTED, PREFIX + '%', before)).fetchall():
        put_back(db, row['job_id'], stamp, failed=row['error'] != 'stopped')
