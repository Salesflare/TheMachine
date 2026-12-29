"""The proposal log: every version of a to-do The Machine put forward, kept as it was (docs/intelligence.md,
"The proposal log").

`suggestions` stays the current view: a review or a preparation overwrites its title, text and next action in place.
Before that is lost, and right after each write, the to-do as it reads is appended here as a revision:

- `proposal_revisions`: one row per revision, never changed. A revision is named by (suggestion_id, revision), the
  revision counting from 1 per to-do, so the same words in two to-dos, or from two runs, are two revisions. It holds
  the title, the text and the next action (sealed like the to-do's own, message_seal.DERIVED), who wrote it
  (`made_by`: the code path; `said_by`: machine, owner or unknown) and the run and try that made it, when known
  (`run_id`, `attempt`: run_stamp.stamp, so a review's to-do names its run as a to-do run's does). Something not proposed has the same shape with state 'not_made' and the reason
  as it was shown: a suggest call that was refused, or a review's line on why a message got no to-do. Only words that
  were visible are kept: the tool call and its answer. A model's hidden reasoning has no column.
- `proposal_evidence`: what a revision rested on, one row per message with the version of it read then. A reference
  to another record is always a row with its id and version in columns, never a JSON list, so whatever deletes by
  `event_id` or `suggestion_id` reaches it without knowing this module.
- Shown is not a table here: `draft_seen` (machine/talk_live.py) says which revision a draft was presented under, apart from
  when it was made (`made_at`) and from being sent to a page or a phone, which is recorded nowhere: a status poll or
  a notification proves nothing about a reader. A row is written only on a signal that the client really presented
  it (SIGNALS). A revision with no row was not "not shown": its state is unknown.

Deletion wins. A to-do that is deleted takes its rows along (every table carries suggestion_id, which Work Fleet
removal deletes by). A revision whose evidence row is deleted, by anyone, loses its words in the same statement (the
trigger in ensure): the row stays as a marker with its times and gap_state 'redacted'. So excluded messages
(events_gone), a person deleted for good (graph.delete_person's list of tables, and person_gone for what names them)
and messages that leave with a Work Fleet all reach it. Nothing here is pruned by time.

Nothing reads these tables but this module (a test checks that): no search and no sharing. The knowledge export asks
history() for the to-dos it carries (machine/export/experience_records.py), with private evidence left out. The
owner's connected AIs read them only through that module's history() and resting_on(), which apply today's rules
(machine/ai/experience.py: get_todo's history, why_not). The owner's own full export has them, as it has every table.

Off with "keep_proposals": false in config.json: nothing new is logged; rows already kept stay, and deletion still
reaches them."""
from __future__ import annotations

import json
import logging
import sqlite3
import uuid

import next_actions
from machine.runs import run_stamp
from machine import talk_live
from machine.kinds import BROWSING
from machine.store import row_sides
from timeutil import now

LOG = logging.getLogger('personal-assistant')

TABLES = ('proposal_revisions', 'proposal_evidence')  # the log's own tables, for a reader that declares what it reads
REASON_CHARS = 2000  # a stated reason is a few lines; the review's tool allows far less
# A presentation signal -> the surface it proves. draft_on_screen: the dashboard page had the whole draft in view long
# enough to read and sent back the text it showed (App.draft_seen), in a browser or inside the desktop or phone app,
# which of those it cannot say. draft_read_aloud: Talk live read the whole draft out in this conversation (Talk.heard).
# draft_on_siri: Siri showed and said the whole draft before its confirmation (machine/app/siri.py, siri_send).
# draft_on_slack: The Machine in Slack posted the whole draft as the to-do's result (machine/bot/run.py, result_text).
# Gemini on the Android app is none of these: the app only hands the draft to a model, which proves no reader.
# draft_on_watch: the watch showed the whole draft to its last line (machine/app/wear_todo.py).
SIGNALS = {'draft_on_screen': 'dashboard', 'draft_on_tasks': 'tasks_extension', 'draft_read_aloud': 'talk', 'draft_on_siri': 'siri', 'draft_on_slack': 'slack', 'draft_on_watch': 'wear'}
WORDS = ('title', 'body', 'next_action', 'reason')


class ProposalConflict(ValueError):
    """A revision that exists was written again with other content: revisions are immutable, so it is refused. Its
    message is the revision's id."""


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS proposal_revisions(id TEXT PRIMARY KEY, suggestion_id TEXT, revision INTEGER NOT NULL, '
               'state TEXT NOT NULL, made_by TEXT NOT NULL, said_by TEXT NOT NULL, run_id TEXT, attempt INTEGER, made_at TEXT, logged_at TEXT NOT NULL, '
               'title TEXT, body TEXT, next_action TEXT, reason TEXT, reason_kind TEXT, gap_state TEXT)')
    have = {r[1] for r in db.execute('PRAGMA table_info(proposal_revisions)')}
    if 'side' not in have:  # Work or Personal when written (machine/store/row_sides.py); nothing reads it yet
        db.execute('ALTER TABLE proposal_revisions ADD COLUMN side TEXT')
    if 'side_by' not in have:
        db.execute('ALTER TABLE proposal_revisions ADD COLUMN side_by TEXT')
    db.execute('CREATE UNIQUE INDEX IF NOT EXISTS proposal_revisions_todo ON proposal_revisions(suggestion_id, revision) WHERE suggestion_id IS NOT NULL')
    db.execute('CREATE TABLE IF NOT EXISTS proposal_evidence(proposal_id TEXT NOT NULL, suggestion_id TEXT, revision INTEGER NOT NULL, '
               'event_id INTEGER NOT NULL, event_version INTEGER, PRIMARY KEY(proposal_id, event_id))')
    db.execute('CREATE INDEX IF NOT EXISTS proposal_evidence_event ON proposal_evidence(event_id)')
    # Whoever deletes a message's evidence rows takes the words of what rested on it, with no call into this module
    db.execute('CREATE TRIGGER IF NOT EXISTS proposal_evidence_gone AFTER DELETE ON proposal_evidence BEGIN '
               "UPDATE proposal_revisions SET title=NULL,body=NULL,next_action=NULL,reason=NULL,gap_state='redacted' "
               'WHERE id=old.proposal_id AND gap_state IS NULL; END')


def keep_out(db, name, kinds_in):
    """Evidence on a message of these kinds (kinds_in: an SQL list of literals, machine/store/browsing_refs.py) is
    never written: a trigger by this name leaves the row out, whoever writes it."""
    db.execute(f'CREATE TRIGGER IF NOT EXISTS {name} BEFORE INSERT ON proposal_evidence '
               f'WHEN (SELECT kind FROM events WHERE id=new.event_id) IN {kinds_in} BEGIN SELECT RAISE(IGNORE); END')


# The kinds as literals, from the constant in machine/kinds.py: the words of browsing_refs.INDEX, so each start uses it
_ON_BROWSING = ('SELECT count(*) FROM proposal_evidence WHERE event_id IN (SELECT id FROM events WHERE kind IN ('
                + ','.join(f"'{k}'" for k in BROWSING) + '))')


def evidence_on_browsing(db):
    """How many evidence rows rest on the owner's browsing (browsing_refs.legacy: counted, never changed)."""
    return db.execute(_ON_BROWSING).fetchone()[0]


def on(db):
    """Whether this Machine keeps proposals (config keep_proposals, on unless false; StoreCore._connect sets it)."""
    return getattr(db, 'keep_proposals', True) is not False


def evidence_became(db, old, new):
    """A message is another one now (machine/app/joined_calls.py): a proposal that rested on both keeps one line. Replaced,
    never deleted: that would take its words (proposal_evidence_gone)."""
    db.execute('UPDATE OR REPLACE proposal_evidence SET event_id=? WHERE event_id=?', (new, old))


def _action(value):
    try:
        return json.loads(value) if isinstance(value, str) and value else None
    except ValueError:
        return value


def _content(row):
    return (row['title'] or '', row['body'] or '', _action(row['next_action']))


def _evidence(db, event_ids, read_now=True):
    """[(event id, the reading it rested on)] for a to-do's evidence. The reading is the message's version as stored
    at this write (events.version, the number its earlier readings are kept under: docs/intelligence.md, "Earlier readings"). No
    version when the message is gone, or when the write is logged after the fact (read_now False: keep), since the
    message may have changed in between and the reading is then not known."""
    ids = [i for i in event_ids if isinstance(i, int) and not isinstance(i, bool)]
    if not ids:
        return []
    if not read_now:
        return [(i, None) for i in dict.fromkeys(ids)]
    versions = dict(db.execute("SELECT id,version FROM events WHERE id IN (SELECT value FROM json_each(?))", (json.dumps(list(ids)),)).fetchall())
    return [(i, versions.get(i)) for i in dict.fromkeys(ids)]


def _drafts(action):
    try:
        return [a['revision'] for a in next_actions.actions(action) if isinstance(a, dict) and a.get('revision')] if action else []
    except (ValueError, TypeError, AttributeError):
        return []


def _same(old, new):
    return all((_action(old[k]) if k == 'next_action' else old[k] or None) == (_action(new.get(k)) if k == 'next_action' else new.get(k) or None)
               for k in ('suggestion_id', 'state', 'title', 'body', 'next_action', 'reason'))


def _side(db, suggestion_id, event_ids, accounts):
    """Work or Personal for a revision: its to-do's (facts.suggestion_scope), else, for one not made, the accounts of
    the messages it rested on, the same way. None when it names neither."""
    if suggestion_id:
        return row_sides.todo_side(db, suggestion_id, accounts)
    ids = [i for i in event_ids if isinstance(i, int)]
    if not ids:
        return None
    from machine.store import facts  # imported late, as row_sides does
    found = [r[0] for r in db.execute("SELECT DISTINCT account_id FROM events WHERE id IN (SELECT value FROM json_each(?))", (json.dumps(list(ids)),))]
    return facts.suggestion_scope(found, accounts) if found else None


def backfill_sides(db, accounts, limit=row_sides.BATCH):
    """One batch of revisions with no stamp (row_sides.backfill): their side by today's config.json, labeled inferred.
    How many."""
    rows = db.execute('SELECT id,suggestion_id FROM proposal_revisions WHERE side_by IS NULL ORDER BY rowid LIMIT ?', (limit,)).fetchall()
    for r in rows:
        events = [e[0] for e in db.execute('SELECT event_id FROM proposal_evidence WHERE proposal_id=?', (r['id'],))]
        db.execute('UPDATE proposal_revisions SET side=?,side_by=? WHERE id=? AND side_by IS NULL',
                   (_side(db, r['suggestion_id'], events, accounts), row_sides.INFERRED, r['id']))
    return len(rows)


def record(db, revision):
    """One revision, written once, with its evidence rows. The same revision again is no second row; one with this id
    and other content is refused (ProposalConflict): what was put forward then is not rewritten. Returns whether a row
    was written."""
    old = db.execute('SELECT * FROM proposal_revisions WHERE id=?', (revision['id'],)).fetchone()
    if old is not None:
        if old['gap_state'] or _same(old, revision):
            return False
        raise ProposalConflict(revision['id'])  # the id only: no words for the owner, nothing calls this from a request
    number = revision.get('revision') or 0
    if revision.get('attempt') is None:  # the run it was written in (the given one, else the call's) and its try then
        revision = {**revision, **dict(zip(('run_id', 'attempt'), run_stamp.stamp(db, revision.get('run_id'))))}
    accounts = row_sides.known(db)
    side = (_side(db, revision.get('suggestion_id'), [e for e, _ in revision.get('evidence') or ()], accounts), row_sides.WRITTEN) if accounts else (None, None)
    db.execute('INSERT INTO proposal_revisions(id,suggestion_id,revision,state,made_by,said_by,run_id,attempt,made_at,logged_at,title,body,next_action,reason,'
               'reason_kind,side,side_by) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
               (revision['id'], revision.get('suggestion_id'), number, revision['state'], revision['made_by'], revision['said_by'],
                revision.get('run_id'), revision.get('attempt'), revision.get('made_at'), now(), revision.get('title') or None,
                revision.get('body') or None, revision.get('next_action') or None, revision.get('reason') or None, revision.get('reason_kind'), *side))
    db.executemany('INSERT OR IGNORE INTO proposal_evidence(proposal_id,suggestion_id,revision,event_id,event_version) VALUES(?,?,?,?,?)',
                   [(revision['id'], revision.get('suggestion_id'), number, event_id, version) for event_id, version in revision.get('evidence') or ()])
    return True


def note(db, suggestion_id, made_by, run=None, said_by=None, made_at=''):
    """The to-do as it reads now, as its next revision. Nothing is added when it reads as its newest revision does and
    no other run made it (a retry, a replay). A to B and back to A is three revisions: only the newest is compared.
    made_at '' is now; None when nobody knows (keep). Returns the revision's number, new or not."""
    if not on(db) or not suggestion_id:
        return None
    row = db.execute('SELECT id,title,body,next_action,event_ids,origin FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if not row:
        return None
    last = db.execute("SELECT * FROM proposal_revisions WHERE suggestion_id=? AND state='made' ORDER BY revision DESC LIMIT 1", (suggestion_id,)).fetchone()
    if last and not last['gap_state'] and _content(last) == _content(row) and (run is None or str(run) == (last['run_id'] or '')):
        return last['revision']
    try:
        event_ids = json.loads(row['event_ids'] or '[]')
    except ValueError:
        event_ids = []
    n = (last['revision'] if last else 0) + 1
    try:
        record(db, {'id': f'{suggestion_id}#{n}', 'suggestion_id': suggestion_id, 'revision': n, 'state': 'made', 'made_by': made_by,
                    'said_by': said_by or ('owner' if row['origin'] == 'owner' and n == 1 else 'machine'), 'run_id': str(run) if run else None,
                    'made_at': now() if made_at == '' else made_at, 'title': row['title'], 'body': row['body'], 'next_action': row['next_action'],
                    'evidence': _evidence(db, event_ids if isinstance(event_ids, list) else [], made_at is not None)})
    except ProposalConflict:  # another writer took this number first: its revision stands, and the to-do's own save goes on
        LOG.warning('proposal conflict made_by=%s', made_by)
        return None
    return n


def keep(db, suggestion_id):
    """Before a to-do is overwritten, decided on or shown: what it reads now is in the log, also when the code that
    wrote it logged nothing (an older release, a writer with no hook). Who made it and when are then unknown."""
    return note(db, suggestion_id, 'unattributed', said_by='unknown', made_at=None)


def refused(db, args, error, run=None):
    """A suggest call that made no to-do (machine/app/review_saves.py): the to-do as the review proposed it, and the
    answer it got, which is the stated reason. The tool call and its answer only."""
    if not on(db) or not isinstance(args, dict):
        return None
    ids = args.get('event_ids') if isinstance(args.get('event_ids'), list) else []
    revision = {'id': 'none:' + uuid.uuid4().hex, 'state': 'not_made', 'made_by': 'review', 'said_by': 'machine',
                'run_id': str(run) if run else None, 'made_at': now(), 'title': str(args.get('title') or '')[:300],
                'body': str(args.get('body') or '')[:5000], 'reason': str(error)[:REASON_CHARS], 'reason_kind': 'refused',
                'evidence': _evidence(db, ids)}
    record(db, revision)
    return revision['id']


def no_todo(db, analysis_id, items, no_todo=None, replies=None):
    """A finished review's lines on why a message got no to-do, or why a reply needs no answer (finish_analysis), one
    row per message and kind, with the version of the message it judged. The review's own summary keeps its short
    form (analyses.whys); here the line is whole. A review finished twice writes them once."""
    if not on(db):
        return 0
    versions = {i['id']: i.get('version') for i in items if isinstance(i, dict) and not i.get('excluded')}
    written = 0
    for kind, said in (('no_todo', no_todo), ('no_reply', replies)):
        for entry in said if isinstance(said, list) else ():
            if not isinstance(entry, dict) or not str(entry.get('event_id') or '').isdigit() or not str(entry.get('why') or '').strip():
                continue
            event_id = int(entry['event_id'])
            if event_id not in versions:
                continue
            try:
                written += record(db, {'id': f'none:{analysis_id}:{kind}:{event_id}', 'state': 'not_made', 'made_by': 'review', 'said_by': 'machine',
                                       'run_id': str(analysis_id), 'made_at': now(), 'reason': ' '.join(str(entry['why']).split())[:REASON_CHARS],
                                       'reason_kind': kind, 'evidence': [(event_id, versions[event_id])]})
            except ProposalConflict:
                LOG.warning('proposal conflict kind=%s', kind)  # refused: the line kept first stands
    return written


def presented(db, suggestion_id, draft_revision):
    """The revision a draft that the client presented belongs to: the newest one holding that draft (the caller has
    checked that what was presented is the draft as it is now). 0 when no revision holds it or nothing is logged. The
    caller hands it to talk_live.saw, which keeps the showing."""
    if not on(db) or not draft_revision:
        return 0
    keep(db, suggestion_id)
    for row in db.execute("SELECT revision,next_action FROM proposal_revisions WHERE suggestion_id=? AND state='made' AND gap_state IS NULL "
                          'ORDER BY revision DESC', (suggestion_id,)).fetchall():
        if draft_revision in _drafts(row['next_action']):
            return row['revision']
    return 0


def newest(db, suggestion_ids):
    """{to-do: its newest revision's number}, for the status: the `rev` a client sends back with a tap (decision_rows)."""
    return dict(db.execute('SELECT suggestion_id,max(revision) FROM proposal_revisions WHERE suggestion_id IN (SELECT value FROM json_each(?)) '
                           'GROUP BY suggestion_id', (json.dumps(list(suggestion_ids)),)).fetchall()) if on(db) else {}


def shown(db, suggestion_id, revision):
    """The revision a client says was on screen, when the log can stand behind it, else None: the to-do has that
    revision, and none after it is one nobody dated (keep). Such a revision was written at a time nobody knows, so the
    screen may have had it under the number before; then what the tap answered is not known, and it is never guessed."""
    if not on(db) or not suggestion_id or not revision:
        return None
    keep(db, suggestion_id)
    rows = db.execute('SELECT revision,made_at FROM proposal_revisions WHERE suggestion_id=? AND revision>=? ORDER BY revision', (suggestion_id, revision)).fetchall()
    if not rows or rows[0]['revision'] != revision or any(r['made_at'] is None for r in rows[1:]):
        return None
    return revision


def read_out(db, suggestion_id, draft_revision):
    """The revision Talk last read this draft out as (talk_live.saw kept it), None when it kept none."""
    said = [r['proposal_revision'] for r in talk_live.showings(db, suggestion_id)
            if r['revision'] == draft_revision and r['signal_kind'] == 'draft_read_aloud' and r['proposal_revision']]
    return said[-1] if said else None


def made(db, suggestion_id, revision=None):
    """A to-do's made revisions that still have their words, oldest first, as (revision, next_action): for
    machine/store/action_outcomes.py, which names the revision an approved draft came from. One revision with
    `revision`. Empty when nothing is logged."""
    try:
        return [(r['revision'], r['next_action']) for r in db.execute(
            "SELECT revision,next_action FROM proposal_revisions WHERE suggestion_id=? AND state='made' AND gap_state IS NULL "
            'AND (? IS NULL OR revision=?) ORDER BY revision', (suggestion_id, revision, revision)).fetchall()]
    except sqlite3.OperationalError:  # no proposal log on this database
        return []


def history(db, suggestion_id, state=None, keep=None):
    """A to-do's revisions, oldest first, as they were: for the owner's own tools and tests. `shown` lists each
    presentation that was proven; shown_state is 'shown' or 'unknown', never "not shown". With `state`, only those;
    with `keep`, only the first and the newest keep-1 of them (count() says how many there are)."""
    where, args = ('suggestion_id=? AND state=?', (suggestion_id, state)) if state else ('suggestion_id=?', (suggestion_id,))
    if keep:
        rows = db.execute(f'SELECT * FROM proposal_revisions WHERE {where} AND (revision=(SELECT min(revision) FROM proposal_revisions WHERE {where}) '
                          f'OR revision IN (SELECT revision FROM proposal_revisions WHERE {where} ORDER BY revision DESC LIMIT ?)) ORDER BY revision',
                          (*args, *args, *args, max(int(keep) - 1, 0))).fetchall()
    else:
        rows = db.execute(f'SELECT * FROM proposal_revisions WHERE {where} ORDER BY revision', args).fetchall()
    seen, rested = {}, {}
    for r in talk_live.showings(db, suggestion_id):
        if r['proposal_revision'] and r['signal_kind'] in SIGNALS:
            seen.setdefault(r['proposal_revision'], []).append({'signal': r['signal_kind'], 'surface': SIGNALS[r['signal_kind']], 'draft_revision': r['revision'],
                                                                'first_at': r['seen_at'], 'last_at': r['last_at'] or r['seen_at'], 'times': r['times']})
    if rows:
        for r in db.execute('SELECT revision,event_id,event_version FROM proposal_evidence WHERE suggestion_id=? AND revision IN '
                            f"({','.join('?' * len(rows))}) ORDER BY rowid", (suggestion_id, *[r['revision'] for r in rows])):
            rested.setdefault(r['revision'], []).append([r['event_id'], r['event_version']])
    return [{'id': r['id'], 'revision': r['revision'], 'state': r['state'], 'made_by': r['made_by'], 'said_by': r['said_by'], 'run': r['run_id'],
             'attempt': r['attempt'], 'made_at': r['made_at'], 'logged_at': r['logged_at'], 'title': r['title'], 'body': r['body'],
             'next_action': _action(r['next_action']), 'reason': r['reason'], 'evidence': rested.get(r['revision'], []), 'drafts': _drafts(r['next_action']),
             'gap': r['gap_state'], 'shown': [] if r['gap_state'] else seen.get(r['revision'], []),
             'shown_state': 'shown' if seen.get(r['revision']) and not r['gap_state'] else 'unknown'}
            for r in rows]


def count(db, suggestion_id, state=None):
    """How many revisions a to-do has in the log (of one state)."""
    where, args = ('suggestion_id=? AND state=?', (suggestion_id, state)) if state else ('suggestion_id=?', (suggestion_id,))
    return db.execute(f'SELECT count(*) FROM proposal_revisions WHERE {where}', args).fetchone()[0]


def resting_on(db, event_ids, limit=200, state=None):
    """Every revision, made or not (or of one `state`), that rested on one of these messages, newest first and at most
    `limit`: one situation across its to-dos, and what a review weighed and made no to-do of. For the owner's own
    read-only tools."""
    ids = sorted({i for i in event_ids or () if isinstance(i, int) and not isinstance(i, bool)})[:500]
    if not ids or not _table(db):
        return []
    rows = db.execute('SELECT * FROM proposal_revisions WHERE id IN (SELECT proposal_id FROM proposal_evidence WHERE event_id IN '
                      f"({','.join('?' * len(ids))})){' AND state=?' if state else ''} ORDER BY coalesce(made_at,logged_at) DESC LIMIT ?",
                      (*ids, *((state,) if state else ()), int(limit))).fetchall()
    rested = {}
    if rows:
        for r in db.execute('SELECT proposal_id,event_id,event_version FROM proposal_evidence WHERE proposal_id IN (SELECT value FROM json_each(?)) '
                            'ORDER BY rowid', (json.dumps([r['id'] for r in rows]),)):
            rested.setdefault(r['proposal_id'], []).append([r['event_id'], r['event_version']])
    return [{'id': r['id'], 'suggestion_id': r['suggestion_id'], 'revision': r['revision'], 'state': r['state'], 'made_by': r['made_by'],
             'said_by': r['said_by'], 'run': r['run_id'], 'made_at': r['made_at'], 'logged_at': r['logged_at'], 'title': r['title'], 'body': r['body'],
             'reason': r['reason'], 'reason_kind': r['reason_kind'], 'evidence': rested.get(r['id'], []), 'gap': r['gap_state']} for r in rows]


# ------------------------------------------------------------------ deletion

def _table(db):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='proposal_revisions'").fetchone())


def _redact(db, ids):
    """These revisions keep their place and times and lose every word and what they rested on."""
    ids = sorted(set(ids))
    for start in range(0, len(ids), 500):
        part = ids[start:start + 500]
        marks = ','.join('?' * len(part))
        db.execute(f"UPDATE proposal_revisions SET title=NULL,body=NULL,next_action=NULL,reason=NULL,gap_state='redacted' WHERE id IN ({marks})", part)
        db.execute(f'DELETE FROM proposal_evidence WHERE proposal_id IN ({marks})', part)
    return len(ids)


def events_gone(db, event_ids):
    """Messages the owner excluded or deleted: every revision that rested on one of them loses its words (deleting the
    evidence rows does it, the trigger in ensure). Returns how many evidence rows went."""
    gone = sorted({int(i) for i in event_ids or () if str(i).lstrip('-').isdigit()})
    if not gone or not _table(db):
        return 0
    done = 0
    for start in range(0, len(gone), 500):
        part = gone[start:start + 500]
        done += db.execute(f"DELETE FROM proposal_evidence WHERE event_id IN ({','.join('?' * len(part))})", part).rowcount
    return done


def todo_gone(db, suggestion_id):
    """Every earlier version of a to-do whose text goes (cards.data_gone) loses its words."""
    return _redact(db, [r[0] for r in db.execute('SELECT id FROM proposal_revisions WHERE suggestion_id=? AND gap_state IS NULL', (suggestion_id,))]) if _table(db) else 0


def person_gone(db, names):
    """Delete permanently (App.delete_person, after graph.delete_person took their messages and with them the words
    of the revisions that rested on those): revisions that name them or their addresses (names(text) says so, as it
    does for the to-dos themselves), and every other version of a to-do with a redacted one, lose their words. That
    last part errs toward deleting: a to-do that lost a version to an earlier exclusion loses the others here too."""
    if not _table(db):
        return 0
    rows = db.execute('SELECT id,suggestion_id,gap_state,title,body,next_action,reason FROM proposal_revisions').fetchall()
    found = {r['id'] for r in rows if not r['gap_state'] and any(names(r[k]) for k in WORDS)}
    todos = {r['suggestion_id'] for r in rows if r['suggestion_id'] and (r['gap_state'] or r['id'] in found)}
    found |= {r['id'] for r in rows if not r['gap_state'] and r['suggestion_id'] in todos}
    return _redact(db, found)
