"""The experience behind a to-do, read back from what today's stores keep (docs/intelligence.md, "The experience behind
a to-do"; `assistant experience <to-do id> [--as-of <time>]`, `assistant experience-coverage`). Not experience.py, which
keeps run detail for good: this module only reads.

An experience is one situation as a chain of steps (STEPS): what was seen, what The Machine proposed, what was shown,
what the owner decided or changed, what was executed, what came of it and what was learned. This reader rebuilds that
chain from the tables as they are. It adds no table and writes nothing: the database is opened read-only, and the
connection refuses every statement that is not a read (`connect`).

The contract, which later steps keep while they fill the gaps:

- As of a time. With a cutoff, only what was written by then is shown. A row that is rewritten in place and may have
  changed since is left out and named as a gap; a row from after the cutoff is not mentioned at all.
- Every missing piece is a gap with one kind (GAPS) and its reason. Absence is never read as proof: no edit row is
  not "sent as written", no reply is not a no, no outcome is not a failure.
- A draft has four separate states, each with its own time or its own gap: generated, shown, approved, executed.
- Each item says how it is kept (`state`): `recorded` (written then, not changed since, or proven by its hash),
  `current` (today's value of a row that is rewritten in place) or `derived` (worked out now from recorded rows).
- Each item says whose it is (`voice`): `owner` (their tap, words or edit), `observed` (came in from outside) or
  `machine` (written or done by The Machine or another program; `source` says which).
- Today's access rules hold over history: a to-do that is gone is not found, and nothing kept about it elsewhere is
  read; a message that is gone, from an account that left, under an exclusion or from someone deleted permanently is
  a `redacted` gap without its text; a fact the owner removed is not shown.

Adding a store is one function here with `@reads(<tables>)`; adding a case is one entry in tests/experience_fixtures.py."""
import datetime as dt
import hashlib
import json
import sqlite3

import experience as kept
import graph
import memory_use
import message_seal
import next_actions
import notify
import retention
import timeutil
from machine import todo_states
from machine.export import inventory
from machine.sources.exclusions import default_exclusions, excluded_by_rules, routine_rules
from machine.store import coverage_spans

STEPS = ('seen', 'proposed', 'shown', 'decided', 'executed', 'outcome', 'learned')
# Why a piece is not there. The one list: the reader, the coverage counts, the docs and the tests name these.
GAPS = {
    'overwritten': 'a later write replaced it and the earlier value is not kept',
    'expired': 'a timer deleted it',
    'never_recorded': 'no store keeps it',
    'redacted': 'taken out by a deletion, Forget, an exclusion, a source deletion or a Work Fleet removal',
    'openclaw_only': "kept only in OpenClaw's own store, not in The Machine's",
    'unknown': "today's data cannot tell",
    'not_yet': 'nothing observed so far, which is not proof that nothing will come',
}
READERS = []  # [(name, tables, function)], in the order they run
DONE = ('sent', 'done')  # an outbox job that went out or went through


class NotFound(LookupError):
    """No to-do with that id is here now (also one a deletion or a Work Fleet removal took)."""


class Sealed(RuntimeError):
    """The database's message text is sealed and the install's key is not readable here, so nothing is read."""


def reads(*tables):
    """Register one store's reader: a function of a Reading that adds the items and gaps its tables give."""
    def register(function):
        READERS.append((function.__name__, tables, function))
        return function
    return register


def connect(path):
    """The database, read-only: opened with mode=ro (inventory.connect, which also opens sealed text with the install's
    key), set query_only, and with an authorizer that refuses every statement but a read. SQLite itself may make the
    empty -shm and -wal files a database in WAL mode has while it is open; nothing is written to the database."""
    key = message_seal.load_key(path)
    db = inventory.connect(path, key)
    db.execute('PRAGMA query_only=ON')
    reading = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION, sqlite3.SQLITE_RECURSIVE}

    def allow(action, first, second, *_):
        if action in reading or (action == sqlite3.SQLITE_PRAGMA and (first == 'table_info' or (first == 'query_only' and second is None))):
            return sqlite3.SQLITE_OK
        return sqlite3.SQLITE_DENY
    db.set_authorizer(allow)
    if not key and message_seal.is_protected(db):
        db.close()
        raise Sealed(path)
    return db


def when(value):
    """A stored time as an aware datetime: ISO text, or seconds or milliseconds since 1970. None when it is neither."""
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return dt.datetime.fromtimestamp(value / 1000 if value > 1e11 else value, dt.timezone.utc)
    try:
        found = dt.datetime.fromisoformat(str(value))
    except ValueError:
        return None
    return found if found.tzinfo else found.replace(tzinfo=dt.timezone.utc)


def _json(value, default):
    try:
        found = json.loads(value) if isinstance(value, str) and value else default
    except ValueError:
        return default
    return found if isinstance(found, type(default)) else default


def _actions(value):
    """A to-do's next steps (drafts and final steps) as a list of dicts, whatever is stored."""
    found = _json(value, {})
    try:
        return [a for a in next_actions.actions(found) if isinstance(a, dict)]
    except (AttributeError, TypeError):
        return []


def proven(action):
    """An action's text is the text its revision names: the revision is the hash of the rest (next_actions.validate,
    next_actions.revise), so one that still matches was not changed since that revision was made."""
    rest = {k: v for k, v in action.items() if k != 'revision'}
    return bool(action.get('revision')) and hashlib.sha256(next_actions.canonical(rest).encode()).hexdigest()[:12] == action['revision']


def _draft_words(action):
    try:
        text = next_actions.draft_text(action)
    except (KeyError, TypeError):
        text = None
    return {k: v for k, v in (('kind', action.get('kind')), ('to', action.get('to')), ('subject', action.get('subject')), ('text', text)) if v}


def voice_of(source):
    """Whose a decision or an edit is, by its source: the owner's own (notify.OWNER_SOURCES) or The Machine's."""
    return 'owner' if source in notify.OWNER_SOURCES else 'machine'


class Reading:
    """One to-do's experience while it is read: the steps, the gaps, and the cutoff every reader asks."""

    def __init__(self, db, config, todo, cutoff, read_at, detail=False, memo=None):
        self.db, self.config, self.todo, self.cutoff, self.detail = db, config or {}, todo, cutoff, detail
        self.read_at = read_at
        self.memo = memo if memo is not None else {}
        self.steps = {step: [] for step in STEPS}
        self.gaps = []
        self.evidence = []  # the messages shown under seen, for the readers after it
        if 'tables' not in self.memo:
            self.memo['tables'] = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}

    def rows(self, query, args=()):
        """The rows of one whole SELECT written out in the reader ('SELECT * FROM <table> WHERE ...', values only as
        parameters), [] for a database from before that table."""
        if query.split()[3] not in self.memo['tables']:
            return []
        return self.db.execute(query, args).fetchall()

    def before(self, value):
        """Whether something written at `value` is inside the cutoff. A time that cannot be read is outside one."""
        if self.cutoff is None:
            return True
        at = when(value)
        return at is not None and at <= self.cutoff

    def add(self, step, what, at, voice, store, state, ref=None, **data):
        item = {'what': what, 'at': at, 'voice': voice, 'state': state, 'store': store}
        if ref:
            item['ref'] = ref
        item.update({k: v for k, v in data.items() if v not in (None, '', [], {})})
        self.steps[step].append(item)
        return item

    def gap(self, step, what, kind, why, ref=None):
        if kind not in GAPS:
            raise ValueError(kind)
        found = {'step': step, 'what': what, 'kind': kind, 'why': why}
        if ref:
            found['ref'] = ref
        if found not in self.gaps:
            self.gaps.append(found)

    def missing(self, ended_at, days):
        """Why run detail that ended at `ended_at` is not there: ('expired', ...) when a timer deletes it today and has
        passed it (`days`: experience.prune_days), else ('unknown', ...). While run
        detail is kept for good (keep_experience) no timer runs, and an old one may have gone before that: not told."""
        ended, keep = when(ended_at), kept.prune_days(self.db, self.config, days)
        if keep is not None and ended is not None and when(self.read_at) - ended > dt.timedelta(days=keep):
            return 'expired', 'The timer that deletes it has passed. What it held is gone.'
        return 'unknown', 'Nothing is kept. Whether there was nothing, or a timer deleted it before run detail was kept for good, is not recorded.'


# ------------------------------------------------------------------ seen

def _receipts(r):
    """{event id: code word}: why a message that is gone was taken out, from the review receipts that keep its id
    (store core exclude_sources, graph.delete_person, work_removal.purge)."""
    if 'receipts' not in r.memo:
        found = {}
        for row in r.rows("SELECT * FROM analyses WHERE items LIKE '%\"excluded\"%'"):
            for item in _json(row['items'], []):
                if isinstance(item, dict) and item.get('excluded') and isinstance(item.get('id'), int):
                    found[item['id']] = ''.join(c for c in str(item['excluded']) if c.isalnum() or c == '_')[:40]
        r.memo['receipts'] = found
    return r.memo['receipts']


def _access(r):
    """Today's rules for a kept message, as a check: row -> why it is not shown, or None. An account that left this
    Machine (a Work Fleet removal takes it out of the configuration before its rows), an exclusion rule of today
    (machine/sources/exclusions.py), someone deleted permanently (graph.from_forgotten). A check that cannot run hides."""
    if 'access' in r.memo:
        return r.memo['access']
    accounts = {a['id']: a for a in r.config.get('accounts') or [] if isinstance(a, dict) and a.get('id')}
    rules = {i: routine_rules((a.get('exclude') or []) + default_exclusions(r.config, a))[0] for i, a in accounts.items()}
    gone = owner = None
    broken = False
    if graph.anyone_forgotten(r.db):
        try:
            gone, owner = graph.forgotten(r.db), graph.Owner(r.config, r.db)
        except sqlite3.Error:
            broken = True

    def check(row):
        meta = _json(row['metadata'], {})
        if row['account_id'] not in accounts:
            return 'Its account is no longer on this Machine.'
        if excluded_by_rules(rules.get(row['account_id']), {'title': row['title'], 'body': row['body'], 'metadata': meta}):
            return 'An exclusion rule covers it.'
        if broken or (gone and graph.from_forgotten(row['kind'], meta, owner, gone)):
            return 'It is from someone deleted permanently.'
        return None
    r.memo['access'] = check
    return check


@reads('events', 'analyses', 'source_deletions')
def evidence(r):
    ids = [i for i in _json(r.todo['event_ids'], []) if isinstance(i, int) and not isinstance(i, bool)]
    if not ids:
        r.gap('seen', 'evidence', 'unknown', 'No message is on this to-do. Whether it had one that was taken off is not kept.')
        return
    if r.cutoff:
        r.gap('seen', 'evidence.list', 'overwritten', 'A to-do keeps one list of its messages, rewritten as they arrive, '
              'merge or move. The list as it stood then is not kept.')
    built_from = {} if r.cutoff else _json(r.todo['evidence_versions'], {})
    if not r.cutoff and not built_from:
        r.gap('seen', 'evidence.version_used', 'never_recorded', 'Which version of each message this to-do was built from was not noted.')
    rows = {row['id']: row for row in r.rows('SELECT * FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))}
    hidden = _access(r)
    for i in ids:
        ref, row = f'event:{i}', rows.get(i)
        if row is None:
            word = _receipts(r).get(i)
            r.gap('seen', 'evidence.message', 'redacted' if word else 'unknown',
                  f'Taken out ({word}).' if word else 'The message is gone and no receipt says why.', ref)
            continue
        why = hidden(row)
        if why:
            r.gap('seen', 'evidence.message', 'redacted', why, ref)
            continue
        first = row['version'] == 1
        gone = next(iter(r.rows('SELECT * FROM source_deletions WHERE event_id=?', (i,))), None) if row['deleted'] else None
        seen_at = row['first_seen_at'] if 'first_seen_at' in row.keys() else None
        if gone and r.cutoff and seen_at and r.before(seen_at) and not r.before(gone['deleted_at']):
            # seen by then and deleted at its source since: what it said then went with it (deletion wins over keeping).
            # When is after the cutoff, so it is not told
            r.add('seen', 'evidence', seen_at, 'observed', 'events', 'recorded', ref, kind=row['kind'], account=row['account_id'],
                  occurred_at=row['occurred_at'])
            r.evidence.append((row, _json(row['metadata'], {})))
            r.gap('seen', 'evidence.text', 'redacted', 'Deleted at its source later, so what it said then is gone here too.', ref)
            continue
        if not r.before(row['ingested_at']):
            if not first:  # read again since: was it there then, and how did it read? One row, so neither is kept
                r.gap('seen', 'evidence.reading', 'overwritten', 'A message keeps its latest reading only. This one was read '
                      'again later, so how it read then, and whether it had been seen at all, is not kept.', ref)
            continue  # first read after the cutoff: not seen yet
        meta = _json(row['metadata'], {})
        item = r.add('seen', 'evidence', row['ingested_at'], 'observed', 'events', 'recorded' if first else 'current', ref,
                     kind=row['kind'], account=row['account_id'], occurred_at=row['occurred_at'], version=row['version'],
                     title=row['title'], text=row['body'], thread=meta.get('thread_id'), sender=meta.get('from'),
                     built_from_version=built_from.get(str(i)))
        r.evidence.append((row, meta))
        if row['deleted']:
            item.pop('text', None)
            if meta.get('status') == 'cancelled' and row['kind'] == 'calendar.event':
                r.gap('seen', 'evidence.text', 'redacted', 'Canceled at its source, a change of status: its title and time stay, '
                      'its text was cleared here.', ref)
            elif gone:
                item['deleted_at_source'] = {'at': gone['deleted_at'], 'kind': gone['deletion_kind']}
                r.gap('seen', 'evidence.text', 'redacted', f"Deleted at its source ({gone['deletion_kind']}, {gone['deleted_at']}), "
                      'so its text was cleared here.', ref)
            else:
                r.gap('seen', 'evidence.text', 'redacted', 'Deleted at its source, so its text was blanked here. When is not '
                      'recorded: it went before deletions were.', ref)
        if not first:
            r.gap('seen', 'evidence.earlier_readings', 'overwritten', 'A change replaces the reading before it and the '
                  'time it was first seen. Only the latest version is kept.', ref)


@reads('first_pass')
def first_pass(r):
    """What the first pass made of each message shown: set aside or sent to the review, and by what (no message text)."""
    for row, _ in r.evidence:
        for verdict in r.rows('SELECT * FROM first_pass WHERE event_id=? ORDER BY version', (row['id'],)):
            if r.before(verdict['at']):
                r.add('seen', 'first_pass', verdict['at'], 'machine', 'first_pass', 'recorded', f"event:{row['id']}", verdict=verdict['verdict'],
                      sort=verdict['what'], by=verdict['by'], version=verdict['version'])


COVERAGE_GAPS = 5  # per account, the latest; a to-do with years of messages does not list every pause


def _coverage_end(r):
    """Until when the accounts of a to-do's messages matter: the cutoff, else when it closed, else now."""
    end = r.cutoff or when(r.read_at)
    if not r.cutoff and r.todo['status'] in todo_states.CLOSED and r.todo['closed_decision_id']:
        closed = [when(d['created_at']) for d in r.rows('SELECT * FROM decisions WHERE id=?', (r.todo['closed_decision_id'],))]
        end = min([end, *(c for c in closed if c)])
    return end


@reads('coverage_spans', 'decisions')
def read_coverage(r):
    """Whether each account the shown messages came from was read from the first of them until the to-do closed (the
    cutoff, or now): every stretch its coverage spans do not cover, with its kind. A pause between two spans was not
    read then: what came in was not seen then (never_recorded). Before spans were kept, which periods were read is
    not kept (never_recorded); before an account's first span, whether it was connected is not known (unknown).
    Since its last span: not read so far (not_yet)."""
    if not r.evidence:
        return
    end = _coverage_end(r)
    if 'kept_since' not in r.memo:
        first = r.rows("SELECT * FROM coverage_spans WHERE mode='live' ORDER BY started_at LIMIT 1")
        r.memo['kept_since'] = when(first[0]['started_at']) if first else None
    since = r.memo['kept_since']
    starts = {}
    for row, _ in r.evidence:
        at = when(row['occurred_at'])
        if at:
            starts[row['account_id']] = min(at, starts.get(row['account_id'], at))
    for account, start in sorted(starts.items()):
        if start >= end:
            continue
        ref, quiet = 'account:' + str(account), coverage_spans.quiet(r.config, account)
        found = [{**dict(s), 'ended_at': min(when(s['ended_at']), end).isoformat()}  # read until then, as of a cutoff
                 for s in r.rows("SELECT * FROM coverage_spans WHERE account_id=? AND mode='live' ORDER BY started_at,id", (account,))
                 if r.before(s['started_at']) and when(s['ended_at'])]
        for began, ended, where in coverage_spans.gaps(found, start, end, quiet)[-COVERAGE_GAPS:]:
            until = ended.isoformat(timespec='minutes')
            stretch = f"{began.isoformat(timespec='minutes')} to {until}"
            if where == 'between':
                r.gap('seen', 'coverage.pause', 'never_recorded', f'This account was not read from {stretch}. What came in then '
                      'was not seen then; a message from then that is here was read later.', ref)
            elif where == 'since':
                r.gap('seen', 'coverage.since_last_read', 'not_yet', f'This account was not read from {stretch}. Nothing read '
                      'so far is not proof that nothing came.', ref)
            elif since is None or (ended - since).total_seconds() <= quiet:
                r.gap('seen', 'coverage.before_kept', 'never_recorded', f'Which periods were read was not kept before {until}.', ref)
            elif not found:
                r.gap('seen', 'coverage.before_first_read', 'unknown', f'No read of this account is kept up to {until}. '
                      'Whether it was connected then is not kept.', ref)
            else:
                r.gap('seen', 'coverage.before_first_read', 'unknown', f'This account was first read at {until}. '
                      'Whether it was connected before is not kept.', ref)


# ------------------------------------------------------------------ proposed, shown, approved, executed

@reads('suggestions', 'preparations', 'preparation_runs', 'decisions')
def proposal(r):
    todo = r.todo
    own = todo['origin'] == 'owner'
    if r.cutoff:
        r.add('proposed', 'todo', todo['created_at'], 'owner' if own else 'machine', 'suggestions', 'recorded', origin=todo['origin'])
        r.gap('proposed', 'todo.text', 'overwritten', 'A to-do is one row whose title and text are rewritten in place. How it read then is not kept.')
    else:
        r.add('proposed', 'todo', todo['created_at'], 'owner' if own else 'machine', 'suggestions', 'current', origin=todo['origin'],
              title=todo['title'], text=todo['body'], machine_title=todo['title_suggested'], title_by=todo['title_source'])
        writes = len(r.rows("SELECT * FROM preparations WHERE suggestion_id=? AND status='done'", (todo['id'],))) + \
            len(r.rows('SELECT * FROM preparation_runs WHERE suggestion_id=? AND saved_at IS NOT NULL', (todo['id'],))) + \
            len(r.rows("SELECT * FROM decisions WHERE suggestion_id=? AND choice='update'", (todo['id'],)))
        if writes:
            r.gap('proposed', 'todo.earlier_text', 'overwritten', 'Later runs and updates wrote over the to-do. Its earlier texts are not kept.')
    if not own:
        r.gap('proposed', 'proposal.model_and_prompt', 'never_recorded', 'No row names the model, prompt or code version that wrote it.')
        r.gap('proposed', 'proposal.model_exchange', 'openclaw_only', "The prompt as sent and the model's reply are kept only in OpenClaw's session store.")
        r.gap('proposed', 'proposal.options_left_out', 'never_recorded', 'What a review or a run weighed and left out is kept nowhere.')


def _sent_as(revision, job, payload, edits):
    """How what went out relates to what The Machine wrote: 'after_edit' when an owner's edit made this revision,
    'as_written' when the payload is proven to be this revision and the owner edited nothing on this to-do before,
    else 'unknown'. Never from a missing row alone."""
    owners = [e for e in edits if voice_of(e['source']) == 'owner' or e['source'] == 'elsewhere']
    if any(e['new_revision'] == revision for e in owners):
        return 'after_edit'
    earlier = [e for e in owners if (when(e['created_at']) or when(job['created_at'])) <= when(job['created_at'])]
    return 'as_written' if proven(payload) and payload.get('revision') == revision and not earlier else 'unknown'


@reads('draft_saves', 'draft_edits', 'draft_seen', 'action_jobs', 'scheduled_sends', 'decisions')
def drafts(r):
    sid = r.todo['id']
    current = {a['revision']: a for a in _actions(r.todo['next_action']) if a.get('revision')}
    saves = {s['revision']: s['saved_at'] for s in r.rows('SELECT * FROM draft_saves WHERE suggestion_id=?', (sid,)) if r.before(s['saved_at'])}
    edits = [e for e in r.rows('SELECT * FROM draft_edits WHERE suggestion_id=? ORDER BY created_at,rowid', (sid,)) if r.before(e['created_at'])]
    seen = [s for s in r.rows('SELECT * FROM draft_seen WHERE suggestion_id=? ORDER BY seen_at', (sid,)) if r.before(s['seen_at'])]
    jobs = [j for j in r.rows('SELECT * FROM action_jobs WHERE suggestion_id=? ORDER BY created_at,rowid', (sid,)) if r.before(j['created_at'])]
    later = [s for s in r.rows('SELECT * FROM scheduled_sends WHERE suggestion_id=? ORDER BY approved_at', (sid,)) if r.before(s['approved_at'])]
    choices = {d['id']: d for d in r.rows("SELECT * FROM decisions WHERE suggestion_id=? AND choice IN ('send','prepare_next')", (sid,)) if r.before(d['created_at'])}
    revisions = list(dict.fromkeys(
        [*saves, *(x for e in edits for x in (e['old_revision'], e['new_revision']) if x and not x.startswith('elsewhere:')),
         *(s['revision'] for s in seen), *(j['revision'] for j in jobs), *(s['revision'] for s in later),
         *([] if r.cutoff else current)]))
    revisions.sort(key=lambda revision: (revision not in saves, saves.get(revision) or ''))  # in the order they were made
    if r.cutoff and any(revision not in revisions for revision in current):
        r.gap('proposed', 'draft.first_shown', 'never_recorded', 'When a next step that is not a message first showed on a to-do is not noted.')
    if not revisions and not r.cutoff:
        r.gap('proposed', 'draft', 'unknown', 'No draft or next step is kept for this to-do. One that a later result replaced leaves no trace.')
    for revision in revisions:
        ref = f'draft:{revision}'
        made_by = next((e for e in edits if e['new_revision'] == revision), None)
        job = next((j for j in jobs if j['revision'] == revision), None)
        settled = bool(job) and r.before(job['updated_at'])  # the job row as it is now is the row as it was then
        payload = _json(job['payload'], {}) if job else {}
        words = {}
        if revision in current and proven(current[revision]):
            words = _draft_words(current[revision])
        elif job and proven(payload) and payload.get('revision') == revision:
            words = _draft_words(payload)
        elif made_by:
            words = {'kind': made_by['kind'], 'subject': made_by['after_subject'], 'text': made_by['after_body']}
        else:
            before = next((e for e in edits if e['old_revision'] == revision), None)
            if before:
                words = {'kind': before['kind'], 'subject': before['before_subject'], 'text': before['before_body']}
        # The four states, each a time, a gap, or "none recorded" (the outbox has no row for it)
        states = {'generated': {'at': saves[revision]} if revision in saves else {'gap': 'never_recorded'}}
        shown = next((s for s in seen if s['revision'] == revision), None)
        by_owner = bool(made_by) and voice_of(made_by['source']) == 'owner'  # their own words: no question of having seen them
        states['shown'] = {'at': when(shown['seen_at']).isoformat()} if shown else {'state': 'written_by_owner'} if by_owner else {'gap': 'unknown'}
        wait = next((s for s in later if s['revision'] == revision), None)
        bound = choices.get(job['approval_id']) if job else None
        if bound:
            states['approved'] = {'at': bound['created_at'], 'by': voice_of(bound['source']), 'decision': bound['id']}
        elif wait:
            states['approved'] = {'at': wait['approved_at'], 'by': voice_of(wait['source']), 'send_at': wait['send_at']}
        elif job:
            states['approved'] = {'gap': 'overwritten' if not settled else 'unknown'}
        else:
            states['approved'] = {'state': 'none_recorded'}
        if not job:
            states['executed'] = {'state': 'none_recorded'}
        elif not settled:
            states['executed'] = {'gap': 'overwritten'}
        else:
            states['executed'] = {'state': job['status'], 'at': job['updated_at']}
        voice = voice_of(made_by['source']) if made_by else 'machine'
        r.add('proposed', 'draft', saves.get(revision), voice, 'draft_saves', 'recorded', ref, revision=revision,
              written_by=made_by['source'] if made_by else 'run', states=states, **words)
        if not words.get('text'):
            r.gap('proposed', 'draft.text', 'overwritten', 'A later draft replaced it. Only when it first showed is kept, not what it said.', ref)
        if revision not in saves:
            r.gap('proposed', 'draft.generated', 'never_recorded', 'When this draft or step first showed on the to-do was not noted.', ref)
        if shown:
            r.add('shown', 'draft.shown', states['shown']['at'], 'observed', 'draft_seen', 'recorded', ref, revision=revision)
        elif not by_owner:
            r.gap('shown', 'draft.shown', 'unknown', 'No record says the owner had this draft in front of them in full. That is not proof they did not.', ref)
        if job:
            _job(r, job, payload, settled, states, edits, ref)
    if not r.cutoff or r.before(r.todo['created_at']):
        r.gap('shown', 'todo.opened', 'never_recorded', 'Nothing records that the owner opened or read a to-do.')
    for e in edits:
        ref, pair = f"draft:{e['old_revision']}", {'kind': e['kind'], 'before_subject': e['before_subject'], 'before': e['before_body'],
                                                  'after_subject': e['after_subject'], 'after': e['after_body'], 'source': e['source']}
        if e['source'] == 'elsewhere':
            _outside(r, e, pair, ref)
        elif voice_of(e['source']) == 'owner':
            r.add('decided', 'draft.edit', e['created_at'], 'owner', 'draft_edits', 'recorded', ref, new_revision=e['new_revision'], **pair)
        else:
            r.add('proposed', 'draft.rewrite', e['created_at'], 'machine', 'draft_edits', 'recorded', ref, new_revision=e['new_revision'], **pair)


def _job(r, job, payload, settled, states, edits, ref):
    """One outbox job under executed: the step as approved, its receipt, and how it relates to what was written."""
    basis = _json(job['basis'], {}).get('kind')
    if not settled:
        r.add('executed', 'action', job['created_at'], 'machine', 'action_jobs', 'recorded', ref, job=job['id'], revision=job['revision'])
        r.gap('executed', 'action.state', 'overwritten', 'An outbox job is one row that keeps its latest status. How it stood then is not kept.', ref)
        return
    done = job['status'] in DONE
    item = r.add('executed', 'action', job['created_at'], 'machine', 'action_jobs', 'recorded', ref, job=job['id'],
                 revision=job['revision'], status=job['status'], status_at=job['updated_at'], allowed_by=basis,
                 approved_through=job['source'], receipt=job['message_id'], error=job['error'], result=payload.get('finish_result'),
                 **_draft_words(payload))
    if states['approved'].get('gap'):
        r.gap('executed', 'action.approval', 'unknown', 'No decision row carries this job\'s approval id.', ref)
    if not done:
        return
    if not job['message_id'] and payload.get('kind') != 'finish':
        r.gap('executed', 'action.receipt', 'unknown', 'It is marked as gone out without a provider id to prove it.', ref)
    item['sent'] = _sent_as(job['revision'], job, payload, edits)
    if item['sent'] == 'unknown':
        r.gap('executed', 'action.sent_as_written', 'unknown', 'Whether this went out as The Machine wrote it cannot be told: '
              'its text is not proven by its revision, or the owner edited an earlier draft whose text a later one replaced.', ref)


def _outside(r, edit, pair, ref):
    """The owner answered outside The Machine: their own message, kept beside the draft it replaced (voices.py)."""
    target = edit['new_revision'].partition(':')[2]
    shown = {str(row['id']) for row, _ in r.evidence}
    row = r.rows('SELECT * FROM events WHERE id=?', (target,)) if target.isdigit() else []
    if not row or _access(r)(row[0]) or (r.cutoff and target not in shown and not (row[0]['version'] == 1 and r.before(row[0]['ingested_at']))):
        r.gap('executed', 'outside.action', 'redacted' if not row or _access(r)(row[0]) else 'overwritten',
              'The owner answered outside The Machine. That message is not readable here now.', ref)
        return
    r.add('executed', 'outside.action', row[0]['occurred_at'], 'owner', 'draft_edits', 'recorded', f'event:{target}', noticed_at=edit['created_at'], **pair)


# ------------------------------------------------------------------ decided

@reads('decisions', 'decision_annotations', 'todo_moves', 'talk_lines')
def decisions(r):
    sid = r.todo['id']
    rows = [d for d in r.rows('SELECT * FROM decisions WHERE suggestion_id=? ORDER BY created_at,rowid', (sid,)) if r.before(d['created_at'])]
    notes = {} if r.cutoff else {a['decision_id']: a for a in r.rows('SELECT * FROM decision_annotations WHERE decision_id IN (SELECT id FROM decisions WHERE suggestion_id=?)', (sid,))}
    bound = {j['approval_id'] for j in r.rows('SELECT * FROM action_jobs WHERE suggestion_id=?', (sid,)) if r.before(j['created_at'])}
    typed = lambda d, name: d[name] if name in d.keys() else None  # a database from before these columns has none
    for d in rows:
        note = notes.get(d['id'])
        r.add('decided', 'decision', d['created_at'], voice_of(d['source']), 'decisions', 'recorded', 'decision:' + d['id'],
              choice=d['choice'], words=d['feedback'], source=d['source'], marked=note['status'] if note else None,
              actor=typed(d, 'actor'), surface=typed(d, 'surface'), until=typed(d, 'until'),
              on_revision=f"{sid}#{typed(d, 'on_revision')}" if typed(d, 'on_revision') else None)
    owners = [d for d in rows if voice_of(d['source']) == 'owner']
    if any(d['id'] not in bound and not typed(d, 'on_revision') for d in owners):
        r.gap('decided', 'decision.what_was_on_screen', 'never_recorded', 'This decision does not name the version of the to-do or the draft the owner was looking at.')
    if any(d['choice'] == 'other' and d['feedback'] for d in owners):
        r.gap('decided', 'conversation.machine_side', 'openclaw_only', "The Machine's side of this to-do's chat is kept only in OpenClaw's session store.")
    if not owners:
        r.gap('decided', 'decision', 'not_yet' if not r.cutoff and r.todo['status'] not in todo_states.CLOSED else 'unknown',
              'No decision of the owner is recorded. That is not proof they agreed, disagreed or saw it.')
    moves = [m for m in r.rows('SELECT * FROM todo_moves WHERE suggestion_id=? ORDER BY id', (sid,)) if r.before(m['at'])]
    for m in moves:
        r.add('decided', 'todo.moved', m['at'], 'machine', 'todo_moves', 'recorded', **{'from': m['from_status']}, to=m['to_status'], reason=m['reason'])
    if r.cutoff and not moves:
        r.gap('decided', 'todo.status', 'never_recorded', 'No status move is kept up to then, so the status it had is not known.')
    for line in r.rows('SELECT * FROM talk_lines WHERE suggestion_id=? ORDER BY at,id', (sid,)):
        if r.before(line['at']):
            r.add('decided', 'talk.line', when(line['at']).isoformat(), 'owner' if line['role'] == 'user' else 'machine', 'talk_lines', 'recorded', text=line['text'])


# ------------------------------------------------------------------ how the work was done

@reads('preparation_runs', 'preparation_calls', 'memory_use')
def runs(r):
    sid = r.todo['id']
    found = [run for run in r.rows('SELECT * FROM preparation_runs WHERE suggestion_id=? ORDER BY started_at', (sid,)) if r.before(run['started_at'])]
    closed = r.todo['status'] in todo_states.CLOSED
    for run in found:
        ref, ended = 'run:' + run['job_id'], run['finished_at'] if run['finished_at'] and r.before(run['finished_at']) else None
        calls = [c for c in r.rows('SELECT * FROM preparation_calls WHERE job_id IN (?,?) ORDER BY started_at', (run['job_id'], run['session_job_id']))
                 if r.before(c['started_at']) and (when(c['started_at']) or when(run['started_at'])) >= when(run['started_at'])
                 and (not run['finished_at'] or (when(c['started_at']) or when(run['started_at'])) <= when(run['finished_at']))]
        tools = {}
        for c in calls:
            tools[c['tool']] = tools.get(c['tool'], 0) + 1
        r.add('proposed', 'run', run['started_at'], 'machine', 'preparation_runs', 'recorded', ref, finished_at=ended,
              status=run['status'] if ended or not run['finished_at'] and not r.cutoff else None,
              allowed_by=_json(run['basis'], {}).get('kind'), tool_calls=len(calls), tools=tools,
              calls=[{'tool': c['tool'], 'at': c['started_at'], 'params': c['params'],
                      **({'result': c['result'], 'error': c['error']} if c['finished_at'] and r.before(c['finished_at']) else {})}
                     for c in calls] if r.detail else None)
        if run['finished_at'] and not ended:
            r.gap('proposed', 'run.state', 'overwritten', 'A run is one row with its latest status. How it stood then is not kept.', ref)
        if not calls and run['finished_at']:
            kind, why = r.missing(run['finished_at'], retention.PREPARATION_DAYS) if closed else ('unknown', 'No tool call is kept for '
                                                                                              'this run. Whether it made none is not recorded.')
            r.gap('proposed', 'run.tool_calls', kind, why, ref)
    if not found:
        return
    used = [m for m in r.rows('SELECT * FROM memory_use WHERE suggestion_id=? ORDER BY id', (sid,)) if r.before(m['at'])]
    if used:
        kinds = {}
        for m in used:
            kinds[m['kind']] = kinds.get(m['kind'], 0) + 1
        r.add('proposed', 'run.memory_read', used[0]['at'], 'machine', 'memory_use', 'recorded', pieces=len(used), kinds=kinds,
              rows=[{'at': m['at'], 'purpose': m['purpose'], 'kind': m['kind'], 'row': m['row_id'], 'how': m['how']} for m in used] if r.detail else None)
    else:
        r.gap('proposed', 'run.memory_read', *r.missing(found[-1]['started_at'], memory_use.KEEP_DAYS))


# ------------------------------------------------------------------ outcome

_SPOT = ('thread_id', 'conversation_id', 'chat_id', 'channel_id')


@reads('action_jobs', 'events', 'email_bounce_events', 'promises', 'promise_log', 'follow_up_cards', 'decisions')
def outcome(r):
    todo, sid = r.todo, r.todo['id']
    before = len(r.steps['outcome'])
    jobs = [j for j in r.rows('SELECT * FROM action_jobs WHERE suggestion_id=? ORDER BY created_at,rowid', (sid,))
            if r.before(j['created_at']) and r.before(j['updated_at']) and j['status'] in DONE]
    for job in jobs:
        payload, ref = _json(job['payload'], {}), 'job:' + job['id']
        if payload.get('kind') in ('finish', 'prepare'):
            continue
        spots = {payload.get(k) for k in _SPOT} - {None, ''}
        after = [(row, meta) for row, meta in r.evidence if spots & {meta.get(k) for k in _SPOT}
                 and (when(row['occurred_at']) or when(job['updated_at'])) > when(job['updated_at'])]
        for row, meta in after:
            r.add('outcome', 'message_after_send', row['occurred_at'], 'observed', 'events', 'derived', f"event:{row['id']}",
                  after=ref, sender=meta.get('from'), title=row['title'])
        r.gap('outcome', 'reply.link', 'never_recorded', 'No row joins a send to the reply it got. Later messages in the same '
              'conversation are listed as that, not as its result.', ref)
        if not after:
            r.gap('outcome', 'reply', 'not_yet', 'No later message in that conversation is on this to-do so far. That is not a no.', ref)
        ids = [i for i in (job['rfc_message_id'], job['message_id']) if i]
        for b in r.rows('SELECT * FROM email_bounce_events WHERE original_id IN (SELECT value FROM json_each(?))', (json.dumps(ids),)) if ids else []:
            if r.before(b['at']):
                r.add('outcome', 'bounce', b['at'], 'observed', 'email_bounce_events', 'recorded', f"event:{b['event_id']}", after=ref, bounce=b['kind'], code=b['status'])
    for p in r.rows('SELECT * FROM promises WHERE suggestion_id=? ORDER BY id', (sid,)):
        if not r.before(p['created_at']):
            continue
        ref, settled = f"promise:{p['id']}", r.before(p['updated_at'])
        r.add('outcome', 'promise', p['created_at'], 'machine', 'promises', 'current' if settled else 'recorded', ref, direction=p['direction'],
              **({'who': p['who'], 'promised': p['what'], 'due': p['due'], 'status': p['status'], 'status_at': p['updated_at']} if settled else {}))
        if not settled:
            r.gap('outcome', 'promise.state', 'overwritten', 'A promise is one row. Its wording, day and status as they stood then are not kept.', ref)
        for line in r.rows('SELECT * FROM promise_log WHERE promise_id=? ORDER BY id', (p['id'],)):
            if r.before(line['at']):
                r.add('outcome', 'promise.log', line['at'], 'machine', 'promise_log', 'recorded', ref, kind=line['kind'], detail=line['detail'])
                if line['kind'] in ('kept', 'dropped') and not str(line['detail'] or '').startswith('check:'):
                    r.gap('outcome', 'promise.proof', 'never_recorded', 'It was closed without the message that proves it being named.', ref)
    for f in r.rows('SELECT * FROM follow_up_cards WHERE suggestion_id=?', (sid,)):
        if r.before(f['created_at']):
            ended = f['closed_at'] if f['closed_at'] and r.before(f['closed_at']) else None
            r.add('outcome', 'follow_up', f['created_at'], 'machine', 'follow_up_cards', 'recorded', number=f['n'], closed_at=ended,
                  state=f['state'] if ended else None, why=f['why'] if ended else None)
    closing = r.rows('SELECT * FROM decisions WHERE id=? AND suggestion_id=?', (todo['closed_decision_id'], sid)) if todo['closed_decision_id'] else []
    for d in closing:
        if r.before(d['created_at']):
            r.add('outcome', 'todo.closed', d['created_at'], voice_of(d['source']), 'decisions', 'recorded', 'decision:' + d['id'], choice=d['choice'])
            if d['id'].startswith('handled:'):
                r.gap('outcome', 'closed.proof', 'never_recorded', 'It closed by itself on newer messages. Their ids were only '
                      'hashed into the decision\'s id, so which ones they were is not readable.', 'decision:' + d['id'])
    if len(r.steps['outcome']) == before:
        still_open = not r.cutoff and todo['status'] not in todo_states.CLOSED
        r.gap('outcome', 'outcome', 'not_yet' if still_open else 'unknown', 'Nothing has come of it so far. That is not proof nothing will.'
              if still_open else 'No outcome is recorded. That is not proof there was none, or that it failed.')
    if r.cutoff:
        r.gap('outcome', 'result.state', 'overwritten', 'What a to-do waits for and its result line are single values rewritten in place. How they stood then is not kept.')
    else:  # where it stands now: not something that came of it, so it does not fill the gap above
        waits = {k: v for k, v in (('done_when', todo['done_when']), ('result', _json(todo['outcome'], {}).get('state')),
                                   ('waiting_since', _json(todo['awaiting'], {}).get('since'))) if v}
        if waits:
            r.add('outcome', 'result.state', None, 'machine', 'suggestions', 'current', **waits)


# ------------------------------------------------------------------ learned

@reads('facts', 'rule_changes', 'learning_changes', 'learning_signals', 'learning_change_signals', 'profile_runs', 'decisions', 'draft_edits')
def learned(r):
    sid = r.todo['id']
    choices = [d['id'] for d in r.rows('SELECT * FROM decisions WHERE suggestion_id=?', (sid,)) if r.before(d['created_at'])]
    edits = [e['id'] for e in r.rows('SELECT * FROM draft_edits WHERE suggestion_id=?', (sid,)) if r.before(e['created_at'])]
    before = len(r.steps['learned'])
    for f in r.rows('SELECT * FROM facts WHERE suggestion_id=? OR decision_id IN (SELECT value FROM json_each(?)) ORDER BY id', (sid, json.dumps(choices))):
        ref = f"fact:{f['id']}"
        if not r.before(f['created_at']):
            continue
        if f['removed_at'] and not f['merged_into']:
            r.gap('learned', 'fact', 'redacted', 'The owner removed what was learned here. It is not shown.', ref)
            continue
        changes = [c for c in r.rows('SELECT * FROM rule_changes WHERE ref=? ORDER BY id', (str(f['id']),)) if r.before(c['at'])]
        if r.cutoff:
            r.add('learned', 'fact', f['created_at'], 'machine', 'facts', 'recorded', ref, kind=f['kind'], from_decision=f['decision_id'])
            r.gap('learned', 'fact.text', 'overwritten', 'A fact is one row. Its wording and standing then are not kept.', ref)
            continue
        r.add('learned', 'fact', f['created_at'], 'owner' if f['kept_at'] else 'machine', 'facts', 'current', ref, kind=f['kind'], text=f['text'],
              owner_words=f['quote'], source=f['source'], from_decision=f['decision_id'], kept_at=f['kept_at'],
              ended='ended' if str(f['merged_into'] or '').startswith('expired:') else 'replaced' if f['merged_into'] else None)
        for c in changes:
            r.add('learned', 'fact.change', c['at'], 'machine', 'rule_changes', 'recorded', ref, kind=c['kind'], text=c['text'])
        if any(str(c['text']).startswith('Edited') for c in changes):
            r.gap('learned', 'fact.earlier_wording', 'overwritten', 'The owner reworded it. The log keeps the new words only.', ref)
        elif f['kept_at']:
            r.gap('learned', 'fact.earlier_wording', 'unknown', 'The owner kept or reworded it. A fact logs no earlier wording, so whether it read otherwise is not known.', ref)
    fixes = ['fix:' + d for d in choices] + ['chat:' + d for d in choices]
    for c in r.rows('SELECT * FROM learning_changes WHERE run_id IN (SELECT value FROM json_each(?)) ORDER BY id', (json.dumps(fixes),)) if fixes else []:
        if r.before(c['at']):
            as_it_is = not c['undone_at'] or r.before(c['undone_at'])  # an Undo after the cutoff rewrote its status
            r.add('learned', 'change', c['at'], 'owner', 'learning_changes', 'recorded', f"change:{c['id']}", kind=c['kind'],
                  before=c['before'], after=c['after'], why=c['why'], status=c['status'] if as_it_is else None,
                  undone_at=c['undone_at'] if as_it_is else None)
            if not as_it_is:
                r.gap('learned', 'change.state', 'overwritten', 'A change keeps its latest status only. How it stood then is not kept.', f"change:{c['id']}")
    signals = [s for kind, refs in (('decision', choices), ('edit', edits)) if refs
               for s in r.rows('SELECT * FROM learning_signals WHERE kind=? AND ref IN (SELECT value FROM json_each(?))', (kind, json.dumps(refs))) if r.before(s['at'])]
    for s in signals:
        read = r.before(s['updated_at'])
        r.add('learned', 'signal', s['at'], 'machine', 'learning_signals', 'recorded', f"{s['kind']}:{s['ref']}",
              status=s['status'] if read else None, run=s['run_id'] if read else None)
        run = r.rows('SELECT * FROM profile_runs WHERE run_id=?', (s['run_id'],)) if read and s['run_id'] else []
        if run and run[0]['finished_at'] and 'evidence' in run[0].keys() and run[0]['evidence'] is None:
            r.gap('learned', 'run.evidence', *r.missing(run[0]['finished_at'], retention.PROFILE_EVIDENCE_DAYS), 'learning_run:' + s['run_id'])
    trail = [t for s in signals for t in r.rows('SELECT t.*,c.at FROM learning_change_signals t JOIN learning_changes c ON c.id=t.change_id '
                                                'WHERE t.kind=? AND t.ref=? ORDER BY t.change_id', (s['kind'], s['ref'])) if r.before(t['at'])] \
        if signals else []
    for t in trail:  # the change a signal of this to-do went into (learning_loop.trail)
        r.add('learned', 'change.from_signal', t['at'], 'machine', 'learning_change_signals', 'recorded', f"change:{t['change_id']}",
              signal=f"{t['kind']}:{t['ref']}", basis=t['basis'])
    if signals and not trail:
        r.gap('learned', 'change.from_signal', 'never_recorded', 'No learning change names the signals of this to-do: none was learned from them, '
              'or it was learned before changes kept the signals they came from.')
    if len(r.steps['learned']) == before:
        r.gap('learned', 'learned', 'unknown', 'Nothing learned is linked to this to-do. A rule learned from it would not say so.')


# ------------------------------------------------------------------ the whole experience

def find(db, todo_id):
    """The to-do by its id or a unique start of it, as today's database has it. NotFound for none or several."""
    start = str(todo_id or '').strip()
    rows = db.execute("SELECT * FROM suggestions WHERE id=? OR (length(?)>=4 AND substr(id,1,length(?))=?) LIMIT 3", (start, start, start, start)).fetchall()
    exact = [row for row in rows if row['id'] == start]
    if len(exact or rows) != 1:
        raise NotFound(start)
    return (exact or rows)[0]


def cutoff_of(as_of):
    """--as-of as an aware datetime: a day means its end. None for no cutoff."""
    if as_of in (None, ''):
        return None
    if isinstance(as_of, dt.datetime):
        found = as_of
    else:
        text = str(as_of).strip()
        found = dt.datetime.fromisoformat(text + 'T23:59:59') if len(text) == 10 else dt.datetime.fromisoformat(text)
    return found if found.tzinfo else found.replace(tzinfo=timeutil.local_tz())


def experience(db, todo_id, as_of=None, config=None, detail=False, memo=None):
    """One to-do's experience from a connection made by `connect`: {'todo', 'as_of', 'read_at', 'existed', 'status',
    'steps': {step: [item]}, 'gaps': [{'step', 'what', 'kind', 'why', 'ref'}], 'gap_kinds': {kind: count}}.
    as_of: an aware datetime, ISO text or a day. detail: also each tool call's and memory read's own rows."""
    todo, cutoff = find(db, todo_id), cutoff_of(as_of)
    r = Reading(db, config, todo, cutoff, timeutil.now(), detail, memo)
    out = {'todo': todo['id'], 'as_of': cutoff.isoformat() if cutoff else None, 'read_at': r.read_at, 'existed': r.before(todo['created_at'])}
    if out['existed']:
        for _, _, reader in READERS:
            reader(r)
        for items in r.steps.values():  # each step in the order it happened; what has no time comes last
            items.sort(key=lambda item: (item['at'] is None, when(item['at']) or dt.datetime.max.replace(tzinfo=dt.timezone.utc)))
        if not cutoff:
            out['status'] = {'value': todo['status'], 'state': 'current'}
        else:
            moves = [i for i in r.steps['decided'] if i['what'] == 'todo.moved']
            out['status'] = {'value': moves[-1]['to'], 'state': 'recorded'} if moves else {'gap': 'never_recorded'}
    kinds = {}
    for found in r.gaps:
        kinds[found['kind']] = kinds.get(found['kind'], 0) + 1
    return {**out, 'steps': r.steps, 'gaps': r.gaps, 'gap_kinds': kinds}


def coverage(db, as_of=None, config=None, limit=None):
    """How much of every to-do's experience today's stores give back, numbers only: {'todos', 'gaps': {kind: count},
    'todos_with': {kind: to-dos}, 'by_step': {step: {kind: count}}, 'pieces': {what: {kind: count}}, 'items': {step:
    count}}. limit: only the newest that many. One pass, read-only; a second run counts the same."""
    ids = [r[0] for r in db.execute('SELECT id FROM suggestions ORDER BY created_at DESC,id LIMIT ?', (int(limit) if limit else -1,))]
    out = {'todos': 0, 'gaps': dict.fromkeys(GAPS, 0), 'todos_with': dict.fromkeys(GAPS, 0), 'by_step': {s: {} for s in STEPS}, 'pieces': {}, 'items': dict.fromkeys(STEPS, 0)}
    memo = {}
    for todo_id in ids:
        found = experience(db, todo_id, as_of, config, memo=memo)
        if not found['existed']:
            continue
        out['todos'] += 1
        for kind in found['gap_kinds']:
            out['todos_with'][kind] += 1
        for g in found['gaps']:
            out['gaps'][g['kind']] += 1
            out['by_step'][g['step']][g['kind']] = out['by_step'][g['step']].get(g['kind'], 0) + 1
            piece = out['pieces'].setdefault(g['what'], {})
            piece[g['kind']] = piece.get(g['kind'], 0) + 1
        for step, items in found['steps'].items():
            out['items'][step] += len(items)
    out['as_of'] = found['as_of'] if ids else None
    out['stores'] = sorted({t for _, tables, _ in READERS for t in tables})
    return out


# ------------------------------------------------------------------ as text, for the command line

TITLES = {'seen': 'Seen', 'proposed': 'Proposed', 'shown': 'Shown', 'decided': 'Decided', 'executed': 'Executed', 'outcome': 'Outcome', 'learned': 'Learned'}
KIND_WORDS = {'overwritten': 'overwritten', 'expired': 'expired', 'never_recorded': 'never recorded', 'redacted': 'redacted',
              'openclaw_only': 'only in OpenClaw', 'unknown': 'unknown', 'not_yet': 'not yet'}
SENT_WORDS = {'after_edit': 'sent after the owner edited it', 'as_written': 'sent as The Machine wrote it',
              'unknown': 'cannot tell whether it went out as written'}
_QUIET = ('what', 'at', 'voice', 'state', 'store', 'ref', 'states', 'calls', 'rows', 'sent')


def _short(value, limit=160):
    text = ' '.join((value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)).split())
    return text if len(text) <= limit else text[:limit - 1] + '…'


def text(found):
    """A reading as lines for a terminal: each step's items in order, then every gap with its kind and reason."""
    out = [f"To-do {found['todo']}" + (f"  ·  As of {found['as_of']}" if found['as_of'] else '')]
    if not found['existed']:
        return '\n'.join(out + ['It did not exist yet at that time.'])
    status = found.get('status') or {}
    out.append('Status: ' + (f"{status['value']} ({status['state']})" if status.get('value') else 'not known then [never recorded]'))
    for step in STEPS:
        out += ['', TITLES[step]]
        for item in found['steps'][step]:
            out.append(f"  {item['at'] or '-':<25}  {item['what']}  ({item['voice']}, {item['state']}, {item['store']})" + (f"  {item['ref']}" if item.get('ref') else ''))
            for name, state in (item.get('states') or {}).items():
                said = state.get('at') or state.get('state') or '[' + KIND_WORDS[state['gap']] + ']'
                out.append(f"      {name}: {said}" + (f" by {state['by']}" if state.get('by') else ''))
            if item.get('sent'):
                out.append('      ' + SENT_WORDS[item['sent']])
            out += [f"      {key}: {_short(value)}" for key, value in item.items() if key not in _QUIET]
        if not found['steps'][step]:
            out.append('  (nothing kept)')
        out += [f"  [{KIND_WORDS[g['kind']]}] {g['what']}: {g['why']}" + (f"  {g['ref']}" if g.get('ref') else '') for g in found['gaps'] if g['step'] == step]
    counts = ', '.join(f"{n} {KIND_WORDS[kind]}" for kind, n in found['gap_kinds'].items())
    return '\n'.join(out + ['', f"Not there ({len(found['gaps'])}): {counts or 'nothing'}"])


def coverage_text(found):
    """The coverage counts as lines for a terminal: numbers only."""
    out = [f"{found['todos']} to-do{'' if found['todos'] == 1 else 's'}" + (f", as of {found['as_of']}" if found['as_of'] else ''),
           '', f"{'Gap kind':<18}{'gaps':>8}{'to-dos':>8}"]
    out += [f"{kind:<18}{found['gaps'][kind]:>8}{found['todos_with'][kind]:>8}" for kind in GAPS]
    out += ['', 'Kept, by step: ' + ', '.join(f"{step} {found['items'][step]}" for step in STEPS), '', 'Missing pieces:']
    pieces = sorted(found['pieces'].items(), key=lambda piece: (-sum(piece[1].values()), piece[0]))
    return '\n'.join(out + [f"  {sum(kinds.values()):>6}  {what}  ({', '.join(f'{kind} {n}' for kind, n in kinds.items())})" for what, kinds in pieces])
