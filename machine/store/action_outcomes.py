"""Outcomes with proof: what an action did and what came of it, each pointing at its proof (docs/intelligence.md,
"Outcomes with proof").

Before this, a result lived as words in several places (a to-do's closing line, a decision's feedback, a promise's
note) and "sent as written" was read from the absence of an edit. Now:

- `action_states(job_id, suggestion_id, at, state, detail)`: every state an outbox job (`action_jobs`) passed through,
  append-only. Two triggers on `action_jobs` write it, so no writer of a job can skip it: a new job, and each change of
  its status. `detail` is the job's error as the code or the service wrote it, when it changed with the state.
- `outcomes(id, at, of_kind, of_id, kind, latency, judged_by, certainty, note, suggestion_id)`: one result of one
  thing (`of_kind` 'action_job', 'todo' or 'promise', and its id). Delivery, reply, completion and business result
  are separate kinds (KINDS), never one word for all. `latency` is seconds from the action (or the to-do) to the
  result; `judged_by` says what decided it (a fixed rule, a model's judgment, the owner); `certainty` is 'proven',
  'likely' or 'unknown'. `note` is the line the judging code had (sealed, message_seal.DERIVED).
- `outcome_links(outcome_id, kind, id, version)`: the proof, one row per thing it rests on (a message with the
  version read, the job, the approving decision, the proposal revision, an owner edit). A reference is always a row
  with its kind, id and version in columns, never a JSON list or text.

"Sent as written" (settled) is stored only when the words of the approved revision hash the same as the words of the
payload that went out, and no row in `draft_edits` by anyone but The Machine sits on the chain from that revision back
to the Machine's own (an owner edit mints a new revision, so the hash alone would call an edited draft "as written").
A proven edit on that chain gives 'sent_after_edit'. Anything else is 'sent' with certainty 'unknown': nobody can say.
No outcome row means unknown, never "not replied" or "not done" (I4).

Writers, each once per thing (the id is derived, so a second pass writes nothing): settle_sent (settled); a close by
itself because a message or a page showed it done or its result came, a teammate took it, or it was no longer needed
(its moment passed, its plan changed, its clash went) (closed); a promise kept, with the message that
showed it (promise_kept); a reply in the thread of a sent email (replies, a bounded pass with its own cursor); a
delivery report about a sent email (bounced); what the owner did elsewhere for a to-do they marked done, found in the
day around that tap (done_elsewhere). Outcomes are history: an Undo of a close adds its own decision and leaves the
outcome as it was judged then. The one exception is done_elsewhere, which rests on the owner's Mark done: their Undo
or Reopen drops it (drop_done_elsewhere).

Deletion wins. A to-do that goes takes its outcomes and job states (both carry suggestion_id, which Work Fleet
removal deletes by); their links go with them (a trigger). A message that goes (experience.forget_messages:
Delete permanently, Work Fleet removal, an exclusion) takes every link to it and the note of each outcome it proved,
and a done_elsewhere outcome whole (it rests on that message alone). Nothing here is pruned by time, except what
done_elsewhere's turns judged (done_elsewhere_judged), which only matters within its window.

Off with "outcomes": false in config.json: nothing new is written and the triggers are dropped; what was kept stays,
and deletion still reaches it. No model is called and nothing is sent: these are records only."""
from __future__ import annotations

import datetime as dt
import hashlib
import json

from machine import i18n
from machine import journal_scrub
from machine import kinds
from machine.store import event_pages, proposals
import next_actions
from machine.timeutil import now

FLAG = 'outcomes'
# kind -> its class. A send has one delivery outcome; a reply, a completion and a business result are their own.
KINDS = {
    'sent_as_written': 'delivery', 'sent_after_edit': 'delivery', 'sent': 'delivery', 'bounced': 'delivery',
    'replied': 'reply',
    'done': 'completion', 'promise_kept': 'completion', 'taken': 'completion', 'not_needed': 'completion',
    'result': 'result',
}
CERTAINTY = ('proven', 'likely', 'unknown')
LINKS = ('action_job', 'decision', 'proposal', 'proposal_first', 'draft_edit', 'event', 'promise', 'delivery_report')
MAIL = tuple(k for k in kinds.of(family=kinds.MAIL) if kinds.KINDS[k]['service'])  # the owner's own mailboxes (machine/todos/refunds.py reads the same)
CHAIN = 50  # edits followed back from an approved revision, at most
REPLY_PASS = 2000  # new messages read per replies pass
REPLY_DAYS = 120  # a sent email's thread is watched this long for its first reply
NOTE_CHARS = 300
DONE_ELSEWHERE = 'done_elsewhere:'  # outcomes.id of what the owner did elsewhere for a to-do they marked done: + that decision's id


def ensure(db, config=None):
    db.execute('CREATE TABLE IF NOT EXISTS outcomes(id TEXT PRIMARY KEY, at TEXT NOT NULL, of_kind TEXT NOT NULL, of_id TEXT NOT NULL, '
               'kind TEXT NOT NULL, latency INTEGER, judged_by TEXT NOT NULL, certainty TEXT NOT NULL, note TEXT, suggestion_id TEXT)')
    db.execute('CREATE INDEX IF NOT EXISTS outcomes_of ON outcomes(of_kind, of_id)')
    db.execute('CREATE INDEX IF NOT EXISTS outcomes_todo ON outcomes(suggestion_id)')
    db.execute('CREATE TABLE IF NOT EXISTS outcome_links(outcome_id TEXT NOT NULL, kind TEXT NOT NULL, id TEXT NOT NULL, version TEXT, '
               'PRIMARY KEY(outcome_id, kind, id))')
    db.execute('CREATE INDEX IF NOT EXISTS outcome_links_ref ON outcome_links(kind, id)')
    db.execute('CREATE TABLE IF NOT EXISTS action_states(job_id TEXT NOT NULL, suggestion_id TEXT, at TEXT NOT NULL, state TEXT NOT NULL, detail TEXT)')
    db.execute('CREATE INDEX IF NOT EXISTS action_states_job ON action_states(job_id)')
    db.execute('CREATE TABLE IF NOT EXISTS outcome_reply_scan(id INTEGER PRIMARY KEY CHECK(id=1), last_event INTEGER NOT NULL)')
    ensure_done_judged(db)
    if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='action_jobs'").fetchone():
        # the sends of a window (authorship.MachineSent.around), never every job
        db.execute('CREATE INDEX IF NOT EXISTS action_jobs_updated ON action_jobs(updated_at)')
    # an outcome that goes takes its proof rows: whoever deletes it (Work Fleet removal by suggestion_id) needs no call here
    db.execute('CREATE TRIGGER IF NOT EXISTS outcomes_gone AFTER DELETE ON outcomes BEGIN DELETE FROM outcome_links WHERE outcome_id=old.id; END')
    triggers(db, keeps(config))
    from machine.store import action_effects  # it imports this module
    action_effects.ensure(db)  # what an action did: its effect key and receipt


def triggers(db, on):
    """Keep action_states filling from action_jobs while the flag is on; off drops the two triggers.

    The store runs this on connect too: its config arrives after ensure() ran."""
    if on:
        db.execute('CREATE TRIGGER IF NOT EXISTS action_states_new AFTER INSERT ON action_jobs BEGIN '
                   'INSERT INTO action_states(job_id,suggestion_id,at,state,detail) VALUES(new.id,new.suggestion_id,new.updated_at,new.status,'
                   "substr(new.error,1,300)); END")
        # a status change keeps the writer's time when it gave one; one that left updated_at as it was gets the clock's
        db.execute('CREATE TRIGGER IF NOT EXISTS action_states_moved AFTER UPDATE OF status ON action_jobs WHEN new.status IS NOT old.status BEGIN '
                   'INSERT INTO action_states(job_id,suggestion_id,at,state,detail) VALUES(new.id,new.suggestion_id,'
                   "CASE WHEN new.updated_at IS NOT old.updated_at THEN new.updated_at ELSE strftime('%Y-%m-%dT%H:%M:%f+00:00','now') END,new.status,"
                   'CASE WHEN new.error IS NOT old.error THEN substr(new.error,1,300) END); END')
    else:
        db.execute('DROP TRIGGER IF EXISTS action_states_new')
        db.execute('DROP TRIGGER IF EXISTS action_states_moved')


def keeps(config):
    """Whether outcomes are kept (config outcomes, on unless false)."""
    return (config or {}).get(FLAG, True) is not False


def on(db):
    """Whether this connection writes outcomes (StoreCore._connect sets it from the config)."""
    return getattr(db, 'keep_outcomes', True) is not False


def _has(db):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='outcomes'").fetchone())


def _json(value):
    try:
        found = json.loads(value) if isinstance(value, str) else value
    except (TypeError, ValueError):
        return {}
    return found if isinstance(found, dict) else {}


def _seconds(start, end):
    try:
        return max(0, int((dt.datetime.fromisoformat(str(end)) - dt.datetime.fromisoformat(str(start))).total_seconds()))
    except (TypeError, ValueError):
        return None


def write(db, outcome_id, of_kind, of_id, kind, judged_by, certainty, links=(), at=None, latency=None, note=None, suggestion_id=None):
    """One outcome and its proof rows. links: (kind, id, version) each. The same id again writes nothing (a retry, a
    second pass). Returns whether it was written."""
    if not on(db) or kind not in KINDS or certainty not in CERTAINTY:
        return False
    if not db.execute('INSERT OR IGNORE INTO outcomes(id,at,of_kind,of_id,kind,latency,judged_by,certainty,note,suggestion_id) VALUES(?,?,?,?,?,?,?,?,?,?)',
                      (outcome_id, at or now(), of_kind, str(of_id), kind, latency, judged_by, certainty,
                       journal_scrub.kept(db, ' '.join(str(note).split())[:NOTE_CHARS]) if note else None, suggestion_id)).rowcount:
        return False
    db.executemany('INSERT OR IGNORE INTO outcome_links(outcome_id,kind,id,version) VALUES(?,?,?,?)',
                   [(outcome_id, k, str(i), None if v is None else str(v)) for k, i, v in links if k in LINKS and i not in (None, '')])
    return True


def _events(db, event_ids):
    """(event, its id, the version read now) for messages that are still there."""
    ids = sorted({int(i) for i in event_ids or () if str(i).lstrip('-').isdigit()})[:20]
    if not ids:
        return []
    return [('event', r[0], r[1]) for r in db.execute(f"SELECT id,version FROM events WHERE id IN ({','.join('?' * len(ids))})", ids)]


# ------------------------------------------------------------------ sent as written

def words(action):
    """A hash of what a draft says: its kind, subject, text and attachments. Who it goes to and from which address are
    picked from what the draft offered (confirm_action) and are not its words."""
    if not isinstance(action, dict) or not action.get('kind'):
        return None
    try:
        text = next_actions.draft_text(action)
    except (KeyError, TypeError, ValueError):
        text = action.get('body')
    said = {'kind': action.get('kind'), 'subject': action.get('subject'), 'text': text, 'attachments': action.get('attachments')}
    return hashlib.sha256(next_actions.canonical(said).encode()).hexdigest()


def revision_hash(action):
    """The hash a draft's revision is named by (next_actions: the draft without its own name)."""
    return hashlib.sha256(next_actions.canonical({k: v for k, v in action.items() if k != 'revision'}).encode()).hexdigest()[:12]


def _approved(db, suggestion_id, draft_revision):
    """The draft as approved, and the first proposal revision that put it forward: from the proposal log when it holds
    it (never changed), else from the to-do as it reads now. Only a draft whose content still hashes to its revision's
    name counts. (None, None) when neither can stand behind it."""
    first, found = None, None
    for revision, value in proposals.made(db, suggestion_id):
        try:
            action = next_actions.selected(value, draft_revision) if value else None
        except (TypeError, ValueError, KeyError, AttributeError):
            action = None
        if action:
            first, found = revision, action
            break
    if found is None:
        row = db.execute('SELECT next_action FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
        try:
            found = next_actions.selected(row['next_action'], draft_revision) if row and row['next_action'] else None
        except (TypeError, ValueError, KeyError, AttributeError):
            found = None
    if found is None or revision_hash(found) != draft_revision:
        return None, None
    return found, first


def edits(db, suggestion_id, draft_revision):
    """The edits on the chain from an approved draft revision back to the Machine's own, newest first:
    [(draft_edits id, source)]. An edit's new revision is the next one's start; the chain ends at a revision no edit
    made (CHAIN at most, and never round a loop)."""
    chain, seen, current = [], set(), draft_revision
    for _ in range(CHAIN):
        row = db.execute('SELECT id,old_revision,source FROM draft_edits WHERE suggestion_id=? AND new_revision=? ORDER BY created_at DESC,rowid DESC LIMIT 1',
                         (suggestion_id, current)).fetchone()
        if not row or current in seen:
            break
        seen.add(current)
        chain.append((row['id'], row['source']))
        current = row['old_revision']
    return chain


def shown(db, suggestion_id, draft_revision, approval_id, before):
    """The proposal revision the owner had in front of them when they approved, when something proves it: the revision
    their tap named (decisions.on_revision, where this database has it) holding this draft, else the last presentation
    of this draft (draft_seen) at or before the approval. None when nothing does: never the newest by default."""
    try:
        tapped = db.execute('SELECT on_revision FROM decisions WHERE id=?', (approval_id,)).fetchone()
    except Exception:  # noqa: BLE001 - a database whose decisions have no on_revision yet
        tapped = None
    if tapped and tapped[0]:
        for _, value in proposals.made(db, suggestion_id, tapped[0]):
            try:
                if value and next_actions.selected(value, draft_revision):
                    return tapped[0]
            except (TypeError, ValueError, KeyError, AttributeError):
                pass
    try:
        row = db.execute('SELECT proposal_revision FROM draft_seen WHERE suggestion_id=? AND revision=? AND proposal_revision>0 '
                         'AND seen_at<=? ORDER BY coalesce(last_at,seen_at) DESC LIMIT 1', (suggestion_id, draft_revision, before)).fetchone()
    except Exception:  # noqa: BLE001 - no draft_seen on this database
        row = None
    return row[0] if row else None


def settled(db, suggestion_id, job_id, at=None):
    """The delivery outcome of a job that went through (settle_sent): sent_as_written, sent_after_edit, or sent with
    certainty unknown. Returns its kind, or None when nothing was written."""
    if not on(db) or not _has(db):
        return None
    job = db.execute('SELECT * FROM action_jobs WHERE id=?', (job_id,)).fetchone()
    if not job or job['status'] not in ('sent', 'done') or job['suggestion_id'] != suggestion_id:
        return None
    at = at or now()
    approved, first = _approved(db, suggestion_id, job['revision'])
    chain = edits(db, suggestion_id, job['revision'])
    by_people = [edit_id for edit_id, source in chain if source != 'agent']
    same = approved is not None and words(approved) is not None and words(approved) == words(_json(job['payload']))
    if by_people:
        kind, certainty, judged = 'sent_after_edit', 'proven', 'rule:edit_on_chain'
    elif same:
        kind, certainty, judged = 'sent_as_written', 'proven', 'rule:hash_and_no_edit'
    else:
        kind, certainty, judged = 'sent', 'unknown', 'rule:hash_and_no_edit'
    links = [('action_job', job_id, job['revision']), ('decision', job['approval_id'], None),
             ('proposal', suggestion_id, shown(db, suggestion_id, job['revision'], job['approval_id'], job['created_at'])),
             ('proposal_first', suggestion_id, first)]
    links = [l for l in links if l[0] not in ('proposal', 'proposal_first') or l[2] is not None]
    links += [('draft_edit', edit_id, None) for edit_id, _ in chain]
    write(db, 'delivery:' + job_id, 'action_job', job_id, kind, judged, certainty, links, at=at, latency=_seconds(job['created_at'], at),
          suggestion_id=suggestion_id)
    return kind


# ------------------------------------------------------------------ closes, promises, replies, bounces

def closed(db, suggestion_id, decision_id, kind, judged_by, certainty, event_ids=(), note=None, at=None):
    """A to-do that closed by itself because something showed it done (kind 'done'), its agreed result came ('result'), a
    teammate took it ('taken') or it was no longer needed ('not_needed'): the close's decision and the messages that
    showed it, with the version read."""
    if not on(db) or not _has(db):
        return False
    at = at or now()
    row = db.execute('SELECT created_at FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    return write(db, f'{kind}:{decision_id}', 'todo', suggestion_id, kind, judged_by, certainty,
                 [('decision', decision_id, None)] + _events(db, event_ids), at=at, latency=_seconds(row['created_at'], at) if row else None,
                 note=note, suggestion_id=suggestion_id)


# After Mark done: what the owner did elsewhere within this many hours of the tap (either side of it, as syncs lag) is
# linked to the to-do as its outcome (machine/app/done_elsewhere.py), while it comes in during the hours after the tap
DONE_WINDOW_HOURS = 24
DONE_LATE_HOURS = 2  # a grace after the window: a message written at 23:50 that syncs at 24:10 counts
DONE_FINAL_HOURS = 2  # the final turn runs once the grace is over, within this long (passes pause, the Machine sleeps)
DONE_ROWS = 60  # to-dos looked at per pass, newest Mark done first, after the ones skipped
# A decision row that is the owner's own Mark done: their tap anywhere (decision_rows), or a row from before actor was kept
OWNER_DONE_SQL = ("d.choice='complete' AND (d.actor='owner' OR (d.actor IS NULL AND d.source IN ('dashboard','telegram','voice')))")
# The one note a done_elsewhere outcome carries: a fixed line for the channel (voices.ANSWERED_ELSEWHERE), never the judge's words
DONE_MEETING_NOTE, DONE_OTHER_NOTE = 'Settled in a meeting', 'Answered elsewhere'
# A Mark done's working state, kept across restarts and gone after its window (prune_done_judged), with the to-do
# (Work Fleet removal: decision_id, suggestion_id, event_id columns) and, for what was read, with the message
# (forget_events):
# - done_elsewhere_turns: each turn it spent, taken before the model is asked (1.., FINAL_TURN for the one after its
#   grace). Never given back: not by a crash, an unreadable reply or a deleted message.
# - done_elsewhere_judged: each message read at its version, with the turn that judged it, or SKIPPED: read and
#   ruled out by the code (someone else's, The Machine's, a word or two), so the next read goes past it.
DONE_JUDGED, DONE_TURNS = 'done_elsewhere_judged', 'done_elsewhere_turns'
FINAL_TURN, SKIPPED = 0, -1
# A live proof: the outcome's message is still there (a deleted one frees the Mark done for another match)
_LIVE_PROOF = ("EXISTS(SELECT 1 FROM outcome_links l JOIN events e ON e.id=CAST(l.id AS INTEGER) "
               "WHERE l.outcome_id=o.id AND l.kind='event' AND e.deleted=0)")
# An outcome of what the owner did elsewhere whose message is gone: no reader shows it (of, the experience export)
UNPROVEN_SQL = f"(substr(o.id,1,{len(DONE_ELSEWHERE)})='{DONE_ELSEWHERE}' AND NOT {_LIVE_PROOF})"


def ensure_done_judged(db):
    db.execute('CREATE TABLE IF NOT EXISTS done_elsewhere_judged(decision_id TEXT NOT NULL, suggestion_id TEXT NOT NULL, event_id INTEGER NOT NULL, '
               'version INTEGER NOT NULL, turn INTEGER NOT NULL, at TEXT NOT NULL, PRIMARY KEY(decision_id, event_id, version))')
    db.execute('CREATE TABLE IF NOT EXISTS done_elsewhere_turns(decision_id TEXT NOT NULL, suggestion_id TEXT NOT NULL, turn INTEGER NOT NULL, '
               'at TEXT NOT NULL, PRIMARY KEY(decision_id, turn))')


def marked_done(db, suggestion_id=None, skip=None):
    """To-dos the owner marked done in the last DONE_WINDOW_HOURS (and its grace and final hours) that are still
    done by that tap (an Undo or Reopen since takes them out) and have nothing linked to it yet (or only a message gone
    since), newest tap first, at most DONE_ROWS after the ones skip(row) leaves out. Each with done_id and done_at (the
    tap), and the window its signals fall in: start (a day before the tap, and after the to-do's own newest message)
    and until (a day after the tap, and never later than now: a meeting that hasn't happened shows nothing)."""
    from machine import todo_states
    from machine.store.evidence_moments import Moments
    hours = dt.timedelta(hours=DONE_WINDOW_HOURS)
    stamp = now()
    since = (dt.datetime.fromisoformat(stamp) - hours - dt.timedelta(hours=DONE_LATE_HOURS + DONE_FINAL_HOURS)).isoformat()
    rows = db.execute('SELECT s.id,s.title,s.event_ids,s.next_action,s.created_at,s.account_ids,s.area,d.id done_id,d.created_at done_at '
                      f'FROM suggestions s JOIN decisions d ON d.id=s.closed_decision_id WHERE s.status=? AND d.created_at>=? AND {OWNER_DONE_SQL} '
                      f'AND (? IS NULL OR s.id=?) AND NOT EXISTS(SELECT 1 FROM outcomes o WHERE o.id=?||d.id AND {_LIVE_PROOF}) ORDER BY d.created_at DESC',
                      (todo_states.COMPLETED, since, suggestion_id, suggestion_id, DONE_ELSEWHERE)).fetchall() if _has(db) else []
    out = []
    for row in rows:
        if skip and skip(row):
            continue
        done = dt.datetime.fromisoformat(row['done_at'])
        ids = [i for i in json.loads(row['event_ids'] or '[]') if isinstance(i, int)]
        newest = Moments(db, ids).everywhere if ids else None
        out.append({**dict(row), 'start': max((done - hours).isoformat(), newest or row['created_at']),
                    'until': min((done + hours).isoformat(), stamp)})
        if len(out) >= DONE_ROWS:
            break
    return out


# On events e: not judged at this version by the Mark done whose decision id is the value
UNJUDGED = ' AND NOT EXISTS(SELECT 1 FROM done_elsewhere_judged j WHERE j.decision_id=? AND j.event_id=e.id AND j.version=e.version)'


# On events e, a window kept to what a Mark done may still read: messages of these accounts it hasn't judged at their
# version. :only and :done from unjudged; without them (None) no condition.
ONLY_UNJUDGED = ("(:only IS NULL OR (e.account_id IN (SELECT value FROM json_each(:only)) AND NOT EXISTS("
                 "SELECT 1 FROM done_elsewhere_judged j WHERE j.decision_id=:done AND j.event_id=e.id AND j.version=e.version)))")


def unjudged(only):
    """ONLY_UNJUDGED's values. only: (account ids, the Mark done's decision id), or None for no condition."""
    accounts, done_id = only or (None, None)
    return {'only': None if only is None else json.dumps(list(accounts)), 'done': done_id}


def done_accounts(row, accounts):
    """The accounts whose messages and meetings may show what the owner did for a to-do (marked_done's row): the ones
    connected now (config accounts) in the one area the to-do is in (todo_areas.current: Personal, or Work at one
    company). The account ids kept on the to-do grant nothing by themselves (one can come from related evidence, or
    be disconnected since): when one of them isn't connected now or is in another area, or the to-do is in no one area
    (several companies, Work at no company), the answer is none. A Personal message is never proof for a Work to-do."""
    from machine import todo_areas
    raw = json.loads(row['account_ids'] or '[]') if isinstance(row['account_ids'], str) else list(row['account_ids'] or ())
    ids = {str(i) for i in raw}
    connected = {str(a['id']): a for a in accounts or () if isinstance(a, dict) and a.get('id')}
    area = todo_areas.current(sorted(ids), list(connected.values()), row['area'])
    if area in (None, todo_areas.WORK) or not ids or any(i not in connected or todo_areas.area_of_account(connected[i]) != area for i in ids):
        return set()
    return set(todo_areas.accounts_in(area, list(connected.values())))


def done_meeting_held(event, stamp=None):
    """Whether a message or meeting can show what the owner did. A meeting's notes only once it ended (by stamp, now),
    when they say when it ended. A meeting on their calendar only once it ended, not canceled, on their own calendar
    (on one shared with them, 'self' is its owner), and that they went to: they accepted it or organized it. An
    invite never answered, or declined, shows nothing. Any other message: yes."""
    m = event['metadata'] if isinstance(event['metadata'], dict) else json.loads(event['metadata'] or '{}')
    if (kinds.KINDS.get(event['kind']) or {}).get('family') != kinds.MEETING:
        return True
    calendar = event['kind'] == 'calendar.event' or isinstance(m.get('start'), dict) or isinstance(m.get('attendees'), list)
    end = m.get('end_at')
    if end or calendar:
        try:
            if dt.datetime.fromisoformat(str(end or '')) > dt.datetime.fromisoformat(stamp or now()):
                return False
        except (ValueError, TypeError):
            return False  # when it ends unknown: not shown held
    if not calendar:
        return True  # notes: the call happened
    me = next((a for a in m.get('attendees') or () if isinstance(a, dict) and a.get('self')), None)
    went = (me or {}).get('responseStatus') == 'accepted' or bool((m.get('organizer') or {}).get('self'))
    return went and m.get('status') != 'cancelled' and m.get('access') != 'shared_read_only' and bool(m.get('attendees'))


def done_judged(db, decision_id):
    """A Mark done's turns so far: (turns in its window, whether its final turn was taken)."""
    ensure_done_judged(db)
    turns = {r[0] for r in db.execute(f'SELECT turn FROM {DONE_TURNS} WHERE decision_id=?', (decision_id,))}
    return len(turns - {FINAL_TURN}), FINAL_TURN in turns


def take_turn(db, row, turn):
    """Before the model is asked: this turn of a Mark done is spent, whatever comes of it. False when it was already."""
    ensure_done_judged(db)
    return bool(db.execute(f'INSERT OR IGNORE INTO {DONE_TURNS}(decision_id,suggestion_id,turn,at) VALUES(?,?,?,?)',
                           (row['done_id'], row['id'], turn, now())).rowcount)


def judge_done(db, row, read, turn):
    """These messages (each {'id', 'version'}) were read for a Mark done, at those versions: judged by a turn, or
    ruled out (SKIPPED). Kept, so no restart reads them again."""
    ensure_done_judged(db)
    stamp = now()
    db.executemany(f'INSERT OR IGNORE INTO {DONE_JUDGED}(decision_id,suggestion_id,event_id,version,turn,at) VALUES(?,?,?,?,?,?)',
                   [(row['done_id'], row['id'], int(x['id']), int(x['version']), turn, stamp) for x in read])


def prune_done_judged(db):
    """A Mark done's working state goes once its final hours are past: nothing reads it then."""
    ensure_done_judged(db)
    gone = dt.datetime.fromisoformat(now()) - dt.timedelta(hours=DONE_WINDOW_HOURS + DONE_LATE_HOURS + DONE_FINAL_HOURS + 1)
    for table in (DONE_JUDGED, DONE_TURNS):
        db.execute(f'DELETE FROM {table} WHERE decision_id IN (SELECT DISTINCT j.decision_id FROM {table} j LEFT JOIN decisions d '
                   'ON d.id=j.decision_id WHERE d.id IS NULL OR d.created_at<?)', (gone.isoformat(),))


def drop_unproven(db, event_ids):
    """Messages gone in the caller's transaction (notes the owner removed): an outcome of what the owner did elsewhere
    that rested on one goes with it, so nothing shows it without its proof and a later match can take its place."""
    ids = [str(int(i)) for i in event_ids or () if str(i).lstrip('-').isdigit()]
    if ids and _has(db):
        db.execute(f"DELETE FROM outcomes WHERE substr(id,1,?)=? AND id IN (SELECT outcome_id FROM outcome_links WHERE kind='event' "
                   f"AND id IN ({','.join('?' * len(ids))}))", [len(DONE_ELSEWHERE), DONE_ELSEWHERE, *ids])


def done_elsewhere(db, row, event_id, version, accounts, judged_by='model:done_elsewhere', certainty='likely', stamp=None):
    """What the owner did elsewhere for a to-do they marked done (marked_done's row, read again by the caller under
    the write lock): a 'done' outcome of the to-do at the time of that message or meeting, resting on their Mark done
    and on the message or meeting at the version that was judged. Only one still there at that version, inside the
    to-do's window, on an account it may read (done_accounts), and a meeting only once held (done_meeting_held). Its
    note is a fixed line for the channel, never free text. Once per Mark done: one whose message is gone since makes
    way. Returns whether it was written."""
    if not on(db) or not _has(db):
        return False
    event = db.execute('SELECT id,account_id,kind,occurred_at,version,metadata FROM events WHERE id=? AND deleted=0', (event_id,)).fetchone()
    if not event or event['version'] != version or not row['start'] < event['occurred_at'] <= row['until'] \
            or event['account_id'] not in done_accounts(row, accounts) or not done_meeting_held(event, stamp):
        return False
    from machine.store.voices import ANSWERED_ELSEWHERE
    note = ANSWERED_ELSEWHERE.get(event['kind']) or (DONE_MEETING_NOTE if (kinds.KINDS.get(event['kind']) or {}).get('family') == kinds.MEETING
                                                      else DONE_OTHER_NOTE)
    note = i18n.t(note)  # the owner's language, as the event lines
    made = db.execute('SELECT created_at FROM suggestions WHERE id=?', (row['id'],)).fetchone()
    outcome = DONE_ELSEWHERE + str(row['done_id'])
    db.execute(f'DELETE FROM outcomes WHERE id=? AND NOT {_LIVE_PROOF.replace("o.id", "outcomes.id")}', (outcome,))  # its message went
    links = [('decision', row['done_id'], None), ('event', event['id'], version)]
    return write(db, outcome, 'todo', row['id'], 'done', judged_by, certainty, links, at=event['occurred_at'],
                 latency=_seconds(made['created_at'], event['occurred_at']) if made else None, note=note, suggestion_id=row['id'])


def drop_done_elsewhere(db, suggestion_id):
    """Undo or Reopen on a to-do: what was linked to it after Mark done goes (unlike the other outcomes, which stay as
    judged then: this one stood on a Mark done the owner took back)."""
    if _has(db):
        db.execute('DELETE FROM outcomes WHERE suggestion_id=? AND substr(id,1,?)=?', (suggestion_id, len(DONE_ELSEWHERE), DONE_ELSEWHERE))


def promise_kept(db, promise_id, detail, event_ids=(), note=None, at=None):
    """A promise closed as kept (promise_log 'kept', its detail): by a check that read a message ('check:<event>'), a
    refund that came in ('refund:<event>'), a review run that named the messages ('assistant', event_ids), or the owner
    (any other detail: where they said it). Returns whether it was written."""
    if not on(db) or not _has(db):
        return False
    at = at or now()
    detail = str(detail or '')
    how, _, ref = detail.partition(':')
    event = ref if how in ('check', 'refund') and ref.isdigit() else None
    if event:
        judged, certainty = {'check': ('model:promise_check', 'likely'), 'refund': ('rule:refund', 'proven')}[how]
    elif detail == 'assistant':
        judged, certainty = 'model:review', 'likely'
    elif detail.startswith('ai:'):  # a connected AI said so, the owner asking (machine.app.ai_access.ai_tool_close_promise): its claim
        judged, certainty = detail, 'likely'
    else:
        judged, certainty = 'owner', 'proven'
    try:
        row = db.execute('SELECT created_at,suggestion_id FROM promises WHERE id=?', (promise_id,)).fetchone()
    except Exception:  # noqa: BLE001 - no promises table
        row = None
    return write(db, f'promise_kept:{promise_id}', 'promise', promise_id, 'promise_kept', judged, certainty,
                 [('promise', promise_id, None)] + _events(db, [event] if event else event_ids), at=at,
                 latency=_seconds(row['created_at'], at) if row and 'created_at' in row.keys() else None, note=note,
                 suggestion_id=row['suggestion_id'] if row else None)


def _sent_emails(db, since):
    """Sent emails since then, by (account, thread) and by Message-ID. The payload is read in Python: it may be sealed."""
    threads, ids = {}, {}
    for j in db.execute("SELECT id,suggestion_id,rfc_message_id,payload,updated_at FROM action_jobs WHERE status='sent' AND updated_at>=? "
                        'ORDER BY updated_at DESC LIMIT 2000', (since,)).fetchall():
        payload = _json(j['payload'])
        if payload.get('kind') != 'email':
            continue
        job = {k: j[k] for k in ('id', 'suggestion_id', 'updated_at')}
        job['to'] = ' '.join(' '.join(map(str, v)) if isinstance(v, list) else str(v or '') for v in (payload.get(k) for k in ('to', 'cc', 'bcc'))).lower()
        job['sent_at'] = (db.execute("SELECT min(at) FROM action_states WHERE job_id=? AND state='sent'", (j['id'],)).fetchone() or [None])[0] or j['updated_at']
        if payload.get('thread_id') and payload.get('account_id'):
            threads.setdefault((payload['account_id'], payload['thread_id']), []).append(job)
        if j['rfc_message_id']:
            ids[str(j['rfc_message_id']).strip()] = job
    return threads, ids


_REPLY_CURSOR = 'SELECT last_event FROM outcome_reply_scan WHERE id=1'


def replies_due(db, own=(), limit=REPLY_PASS):
    """Plan the first replies and their next cursor with no write transaction."""
    if not on(db) or not _has(db):
        return None
    state = db.execute(_REPLY_CURSOR).fetchone()
    top = db.execute('SELECT coalesce(max(id),0) FROM events').fetchone()[0]
    if state is None:
        return state, top, [], []
    if top <= state['last_event']:
        return None
    rows = db.execute(f"SELECT id,account_id,occurred_at,version,metadata FROM events WHERE id>? AND id<=? AND kind IN ({','.join('?' * len(MAIL))}) AND deleted=0 "
                      'ORDER BY id LIMIT ?', (state['last_event'], top, *MAIL, limit)).fetchall()
    last = rows[-1]['id'] if len(rows) >= limit else top
    if not rows:
        return state, last, [], []
    since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=REPLY_DAYS)).isoformat()
    threads, ids = _sent_emails(db, since)
    own = {str(o).lower() for o in own}
    matches, seen = [], set()
    for e in rows:
        meta = _json(e['metadata'])
        sender = str(meta.get('from') or '').lower()
        if meta.get('from_me') or any(o and o in sender for o in own) or 'mailer-daemon' in sender or 'postmaster' in sender:
            continue
        named = {str(meta.get(k) or '').strip() for k in ('in-reply-to', 'in_reply_to')} | set(str(meta.get('references') or '').split())
        proven = [ids[n] for n in named if n in ids]
        jobs = proven or threads.get((e['account_id'], meta.get('thread_id') or meta.get('conversation_id')), [])
        for job in jobs:
            if job['id'] in seen or str(e['occurred_at']) <= str(job['sent_at']):
                continue
            seen.add(job['id'])
            matches.append((e, job, bool(proven)))
    return state, last, rows, matches


def replies(db, own=(), limit=REPLY_PASS, plan=None):
    """Record each sent email's first reply and the cursor in the same transaction."""
    if plan is None:
        plan = replies_due(db, own, limit)
    if plan is None:
        return 0
    state, last, rows, matches = plan
    if db.execute(_REPLY_CURSOR).fetchone() != state or not event_pages.still_current(db, rows):
        return 0
    if state is None:
        db.execute('INSERT INTO outcome_reply_scan(id,last_event) VALUES(1,?)', (last,))
        return 0
    # A changed match has to be read again, not lost behind the cursor.
    for _, job, _ in matches:
        if not db.execute("SELECT 1 FROM action_jobs WHERE id=? AND status='sent' AND updated_at=?",
                          (job['id'], job['updated_at'])).fetchone():
            return 0
    written = 0
    for e, job, proven in matches:
        written += write(db, 'reply:' + job['id'], 'action_job', job['id'], 'replied', 'rule:in_reply_to' if proven else 'rule:same_thread',
                         'proven' if proven else 'likely', [('action_job', job['id'], None), ('event', e['id'], e['version'])],
                         at=e['occurred_at'], latency=_seconds(job['sent_at'], e['occurred_at']), suggestion_id=job['suggestion_id'])
    db.execute('UPDATE outcome_reply_scan SET last_event=? WHERE id=1', (last,))
    return written


def bounced(db, event, address, bounce, original_id, thread_id, account_id):
    """A delivery report about one recipient (bounces.record; bounce 'hard' or 'soft'): the sent email it names by
    Message-ID (proven) or by its thread (likely), and that went to that address before the report, gets a bounced
    outcome linked to the report. Returns how many."""
    if not on(db) or not _has(db) or not (original_id or thread_id) or not address:
        return 0
    try:
        since = (dt.datetime.fromisoformat(str(event['occurred_at'])) - dt.timedelta(days=30)).isoformat()
    except ValueError:
        return 0
    threads, ids = _sent_emails(db, since)
    proven = ids.get(str(original_id or '').strip())
    jobs = [proven] if proven else threads.get((account_id, thread_id), [])
    written = 0
    proof = [('delivery_report', event['id'], None)] if event['id'] < 0 else _events(db, [event['id']])
    for job in jobs:
        if address.lower() not in job['to'] or str(job['sent_at']) > str(event['occurred_at']):
            continue
        written += write(db, f"bounce:{job['id']}:{address.lower()}", 'action_job', job['id'], 'bounced', f'rule:delivery_report_{bounce}',
                         'proven' if proven else 'likely', [('action_job', job['id'], None)] + proof, at=event['occurred_at'],
                         latency=_seconds(job['sent_at'], event['occurred_at']), suggestion_id=job['suggestion_id'])
    return written


# ------------------------------------------------------------------ reading and deletion

def of(db, of_kind, of_id):
    """The outcomes of one thing, oldest first, each with its proof rows. An empty list means unknown, never "none"."""
    if not _has(db):
        return []
    out = []
    for r in db.execute(f'SELECT * FROM outcomes o WHERE of_kind=? AND of_id=? AND NOT {UNPROVEN_SQL} ORDER BY at,rowid', (of_kind, str(of_id))).fetchall():
        links = [{'kind': l['kind'], 'id': l['id'], 'version': l['version']}
                 for l in db.execute('SELECT kind,id,version FROM outcome_links WHERE outcome_id=? ORDER BY rowid', (r['id'],))]
        out.append({**{k: r[k] for k in r.keys()}, 'class': KINDS.get(r['kind']), 'links': links})
    return out


def forget_events(db, event_ids):
    """Messages that go: every link to one of them, and the note of each outcome one proved. Returns how many links."""
    ids = sorted({str(int(i)) for i in event_ids or () if str(i).lstrip('-').isdigit()})
    if not ids or not _has(db):
        return 0
    gone = 0
    for i in range(0, len(ids), 500):
        part = ids[i:i + 500]
        marks = ','.join('?' * len(part))
        # what the owner did elsewhere rests on its message alone: it goes with it, so another match can take its place
        db.execute(f"DELETE FROM outcomes WHERE substr(id,1,?)=? AND id IN (SELECT outcome_id FROM outcome_links WHERE kind='event' AND id IN ({marks}))",
                   [len(DONE_ELSEWHERE), DONE_ELSEWHERE, *part])
        db.execute(f'DELETE FROM {DONE_JUDGED} WHERE event_id IN ({marks})', [int(i) for i in part])
        db.execute(f"UPDATE outcomes SET note=NULL WHERE id IN (SELECT outcome_id FROM outcome_links WHERE kind='event' AND id IN ({marks}))", part)
        gone += db.execute(f"DELETE FROM outcome_links WHERE kind='event' AND id IN ({marks})", part).rowcount
    return gone
