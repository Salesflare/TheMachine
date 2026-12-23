"""The experience in Knowledge for another AI (machine/knowledge/core.py, schema version 2; docs/knowledge-export.md, "Experience"):
what The Machine proposed, what the owner decided and changed, what was done, what came of it, and what a value was
before it was replaced. On by default, like the rest of the export.

Read from the stores that keep it, never from a copy: `decisions`, `draft_edits`, the proposal log (proposals.history,
with what was shown from `draft_seen`), `action_jobs` with `action_states` and `action_effects`, `outcomes` with
`outcome_links` (machine/store/action_outcomes.py), and `changes` (machine/runs/change_log.py). Each row says whose it is
(`said_by`) and points at the others by id, so a reader can follow one to-do from the proposal shown to the outcome.

The export's rules hold here too, because every row hangs on something the export already decided about:

- A row about a to-do goes in only with its to-do (open or closed); a private to-do keeps its experience out.
- A row that rests on a private message (a proposal's evidence, an outcome's proof, a change's source, an answer the
  owner wrote elsewhere) is left out and counted in `left_out`, as facts are.
- A change goes in only when the record it is about is in the export (a person, organization, project, fact, rule,
  promise, skill, writing style or to-do); a summary's old and new lines lose the lines from private messages.
- Message text stays as before: only with Options.messages (an answer written elsewhere, what an action sent, a
  receipt's link). Draft words are The Machine's and the owner's, not a message, and go in.
- A teammate's words on a decision stay out while a Careful Work Fleet exists, unless Options.private.
- Deletion needs nothing here: what the owner deleted, forgot or removed with a Work Fleet is gone from these stores
  (or kept as a word-free marker, `gap`: redacted) before the export reads them."""
from __future__ import annotations

import datetime as dt
import json
import sqlite3

import next_actions
from machine.action_basis import ai_send
from machine.store import action_outcomes
from machine.store import proposals

FILES = ('closed_todos', 'proposals', 'decisions', 'draft_edits', 'actions', 'outcomes', 'changes')
# decisions.choice -> what the move was, for a reader that knows nothing of The Machine
CHOICES = {'accept': 'do it', 'prepare_next': 'do the next step', 'send': 'approve and send', 'complete': 'done', 'reject': 'not needed',
           'snooze': 'later', 'other': 'words in the to-do\'s chat', 'update': 'the to-do was updated', 'undo': 'undo', 'reopen': 'reopen'}
MACHINE = ('machine', 'machine-rule', 'machine-model')  # decision_rows: The Machine by itself
OWNER_EDITS = ('dashboard', 'telegram', 'owner-chat', 'voice', 'elsewhere')  # draft_edits.source: the owner's own hand
ELSEWHERE = 'elsewhere:'  # draft_edits.new_revision of an answer the owner wrote in their own mail or chat: its message id
OUTCOME_OF = {'action_job': 'action-', 'todo': 'todo-', 'promise': 'promise-'}
LINK_IDS = {'action_job': 'action-', 'decision': 'decision-', 'draft_edit': 'edit-', 'promise': 'promise-'}
TEXT = 20_000


def _rows(db, sql, args=()):
    """[dict] of one read; [] on a database from before that table."""
    try:
        return [dict(r) for r in db.execute(sql, args)]
    except sqlite3.OperationalError:
        return []


def _json(value, default):
    try:
        found = json.loads(value) if isinstance(value, str) and value else value
    except ValueError:
        return default
    return found if isinstance(found, type(default)) else default


def _time(value):
    """draft_seen keeps milliseconds since 1970; everything else is ISO text already."""
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return dt.datetime.fromtimestamp(value / 1000 if value > 1e11 else value, dt.timezone.utc).isoformat(timespec='seconds')
    return value


# ------------------------------------------------------------------ reading

def read(db, todo_ids):
    """Every kept row of the experience of these to-dos, and every change and outcome (filtered in rows())."""
    ids = json.dumps(sorted(todo_ids))
    within = 'WHERE suggestion_id IN (SELECT value FROM json_each(?))'
    jobs = _rows(db, f'SELECT * FROM action_jobs {within} ORDER BY created_at,rowid', (ids,))
    found = {
        'decisions': _rows(db, f'SELECT * FROM decisions {within} ORDER BY created_at,rowid', (ids,)),
        'draft_edits': _rows(db, f'SELECT * FROM draft_edits {within} ORDER BY created_at,rowid', (ids,)),
        'proposals': {},
        'actions': jobs,
        'states': {}, 'effects': {},
        'outcomes': _rows(db, f'SELECT * FROM outcomes o WHERE NOT {action_outcomes.UNPROVEN_SQL} ORDER BY at,rowid'),
        'links': {},
        'changes': _rows(db, 'SELECT id,at,tbl,node_id,other_id,field,old,new,actor,why,event_id,old_event_id,run_id,run_attempt FROM changes ORDER BY at,id'),
    }
    for s in _rows(db, f'SELECT * FROM action_states {within} ORDER BY at,rowid', (ids,)):
        found['states'].setdefault(s['job_id'], []).append(s)
    found['effects'] = {e['job_id']: e for e in _rows(db, f'SELECT * FROM action_effects {within}', (ids,))}
    for link in _rows(db, 'SELECT * FROM outcome_links ORDER BY rowid'):
        found['links'].setdefault(link['outcome_id'], []).append(link)
    for sid in sorted(todo_ids):
        try:
            found['proposals'][sid] = proposals.history(db, sid)
        except sqlite3.OperationalError:  # no proposal log on this database
            break
    return found


# ------------------------------------------------------------------ shown as the app may show them

REVISION_WORDS = {'title': None, 'body': None, 'next_action': None, 'reason': None, 'drafts': []}


def _withheld(db, config, revisions):
    """The revisions as they may be shown today: one that rested on a message that is gone, deleted at its source,
    under an exclusion rule of today, from someone deleted permanently, from an account that left or kept private
    keeps its place, times and message ids, and loses every word ('gap': redacted, 'withheld': why)."""
    from machine.store import events as event_store  # late: keeps the knowledge export's import as it was
    ids = sorted({e for v in revisions for e, _ in v['evidence'] if isinstance(e, int) and not isinstance(e, bool)})
    rows = {}
    for i in range(0, len(ids), 500):
        part = ids[i:i + 500]
        rows.update({r['id']: r for r in db.execute("SELECT * FROM events WHERE id IN (SELECT value FROM json_each(?))", (json.dumps(part),))})
    check, out = event_store.message_check(db, config), []
    for v in revisions:
        why = None
        for e, _ in v['evidence']:
            row = rows.get(e)
            why = ('A message it rested on is gone.' if row is None else 'A message it rested on was deleted at its source.'
                   if row['deleted'] else check(row))
            if why:
                break
        if why or v['gap']:
            v = {**v, **{k: w for k, w in REVISION_WORDS.items() if k in v}, 'gap': v['gap'] or 'redacted'}
        out.append({**v, 'withheld': why})
    return out


def history(db, todo_id, config, state=None, keep=None):
    """One to-do's revisions in the proposal log, oldest first, as they may be shown today (_withheld); None on a
    database without the log. With `state` only those, with `keep` only the first and newest keep-1 (history_count)."""
    try:
        return _withheld(db, config, proposals.history(db, todo_id, state, keep))
    except sqlite3.OperationalError:
        return None


def history_count(db, todo_id, state=None):
    """How many revisions history() would give without `keep`; 0 on a database without the log."""
    try:
        return proposals.count(db, todo_id, state)
    except sqlite3.OperationalError:
        return 0


def resting_on(db, event_ids, config, limit=200, state=None):
    """Every revision, made or not (or of one `state`), that rested on one of these messages, newest first and at most
    `limit`, as they may be shown today (_withheld)."""
    try:
        return _withheld(db, config, proposals.resting_on(db, event_ids, limit, state))
    except sqlite3.OperationalError:
        return []


def _summary_lines(value):
    return [line for line in _json(value, []) if isinstance(line, dict) and line.get('text')]


def _line_events(line):
    return [int(s[1:]) for s in map(str, line.get('sources') or ()) if s[:1] == 'E' and s[1:].isdigit()]


def _elsewhere(edit):
    ref = str(edit.get('new_revision') or '')
    return int(ref[len(ELSEWHERE):]) if ref.startswith(ELSEWHERE) and ref[len(ELSEWHERE):].isdigit() else None


written_elsewhere = _elsewhere  # the message id of an answer the owner wrote in their own mail or chat, else None


def event_ids(raw):
    """The messages these rows rest on, for the export to read (and to check against what is kept private)."""
    out = set()
    for history in raw['proposals'].values():
        for revision in history:
            out.update(e for e, _ in revision['evidence'] if isinstance(e, int))
    for links in raw['links'].values():
        out.update(int(l['id']) for l in links if l['kind'] == 'event' and str(l['id']).isdigit())
    for c in raw['changes']:
        out.update(e for e in (c['event_id'], c['old_event_id']) if isinstance(e, int))
        if c['tbl'] == 'person_summaries':
            for value in (c['old'], c['new']):
                for line in _summary_lines(value):
                    out.update(_line_events(line))
    out.update(e for e in map(_elsewhere, raw['draft_edits']) if e)
    return out


# ------------------------------------------------------------------ rows

def _drafts(action):
    """What a proposal put forward to send or do, as a reader needs it: each draft's name, kind, recipients, subject and
    words."""
    out = []
    try:
        steps = next_actions.actions(action) if action else []
    except (ValueError, TypeError, AttributeError):
        steps = []
    for a in steps:
        if not isinstance(a, dict):
            continue
        try:
            text = next_actions.draft_text(a)
        except (KeyError, TypeError):
            text = None
        item = {'draft': a.get('revision'), 'kind': a.get('kind'), 'to': a.get('to'), 'subject': a.get('subject'), 'text': text,
                'response_options': a.get('response_options')}
        out.append({k: v for k, v in item.items() if v not in (None, '', [])})
    return out


def _decision_by(row):
    actor = row.get('actor')
    if not actor:
        from machine.store import decision_rows  # a database from before the column: typed as the store types old rows
        actor = decision_rows.named(row.get('source'), row.get('id'))[0]
    if actor == 'owner' or str(actor).startswith('ai:') or actor in ('teammate', 'unknown'):
        return actor, actor
    return actor, 'the-machine' if actor in MACHINE else 'unknown'


def rows(raw, todos, ref, held, leave, options, careful, targets, gone=frozenset()):
    """{file: [row]} of the experience. todos: {to-do id: its row id} of the to-dos in the export; ref(event id) -> its
    source id, or None when it is gone or private; held: the private event ids; targets: {stored record id: export id}
    of everything else in the export (records, facts, rules, promises, skills, writing styles); gone: messages
    excluded, forgotten or deleted at their source, whose proposals lose their words (as proposals.events_gone does)."""
    out = {name: [] for name in FILES if name != 'closed_todos'}

    def private(event_ids):
        return bool(held & {e for e in event_ids if isinstance(e, int)})

    # proposals: every revision of every exported to-do, with the drafts it offered, what it rested on, and when shown
    for sid, history in raw['proposals'].items():
        if sid not in todos:
            continue
        for r in history:
            if private([e for e, _ in r['evidence']]):
                leave('private_proposals')
                continue
            if gone & {e for e, _ in r['evidence'] if isinstance(e, int)}:  # rested on a message that went: no words
                r = {**r, 'title': None, 'body': None, 'next_action': None, 'reason': None, 'gap': 'redacted', 'evidence': [], 'shown': [],
                     'shown_state': 'unknown'}
            said = {'machine': 'the-machine', 'owner': 'owner'}.get(r['said_by'], 'unknown')
            row = {'id': f'proposal-{sid}#{r["revision"]}', 'todo': todos[sid], 'revision': r['revision'], 'state': r['state'], 'said_by': said,
                   'made_by': r['made_by'], 'run': r['run'], 'attempt': r['attempt'], 'made_at': r['made_at'], 'logged_at': r['logged_at'],
                   'title': r['title'], 'text': r['body'], 'drafts': _drafts(r['next_action']), 'reason': r['reason'], 'gap': r['gap'],
                   'evidence': [{'source': ref(e), 'version': v} for e, v in r['evidence'] if ref(e)],
                   'shown': [{'surface': s['surface'], 'draft': s['draft_revision'], 'first_at': _time(s['first_at']), 'last_at': _time(s['last_at']),
                              'times': s['times']} for s in r['shown']],
                   'shown_state': r['shown_state']}
            out['proposals'].append({k: v for k, v in row.items() if v not in (None, '', [])} | {'id': row['id'], 'todo': row['todo']})

    # decisions: every move on an exported to-do, by whom, where, on which revision
    with_words = options.private or not careful
    for d in raw['decisions']:
        if d['suggestion_id'] not in todos:
            continue
        actor, said = _decision_by(d)
        words = None if ai_send(d['source'], d['id']) else d['feedback'] or None
        if words and said == 'teammate' and not with_words:
            leave('careful_decision_words')
            words = None
        on = d.get('on_revision')
        row = {'id': 'decision-' + str(d['id']), 'todo': todos[d['suggestion_id']], 'choice': d['choice'], 'meaning': CHOICES.get(d['choice']),
               'words': words, 'said_by': said, 'actor': actor, 'surface': d.get('surface'), 'on_proposal': f"proposal-{d['suggestion_id']}#{on}" if on else None,
               'until': d.get('until'), 'at': d['created_at']}
        out['decisions'].append({k: v for k, v in row.items() if v not in (None, '')})

    # draft edits: before and after, by whom; an answer written elsewhere keeps its words only with message text on
    for e in raw['draft_edits']:
        if e['suggestion_id'] not in todos:
            continue
        message = _elsewhere(e)
        if message is not None and (message in held or not ref(message)):
            leave('private_draft_edits')
            continue
        after = {'subject': e['after_subject'], 'text': e['after_body']}
        if message is not None and not options.messages:
            after = {}
        row = {'id': 'edit-' + str(e['id']), 'todo': todos[e['suggestion_id']], 'kind': e['kind'],
               'how': 'written_elsewhere' if message is not None else 'edited',
               'said_by': 'owner' if e['source'] in OWNER_EDITS else 'the-machine', 'from_draft': e['old_revision'] or None,
               'to_draft': None if message is not None else e['new_revision'],
               'before': {k: v for k, v in (('subject', e['before_subject']), ('text', e['before_body'])) if v},
               'after': {k: v for k, v in after.items() if v}, 'at': e['created_at'], 'sources': [ref(message)] if message is not None else []}
        out['draft_edits'].append({k: v for k, v in row.items() if v not in (None, '', [], {})})

    # actions: what was queued, approved by which decision, every state it passed, and the provider's receipt
    for j in raw['actions']:
        if j['suggestion_id'] not in todos:
            continue
        payload = _json(j['payload'], {})
        effect = raw['effects'].get(j['id']) or {}
        receipt = {'effect_key': effect.get('effect_key'), 'provider_id': effect.get('provider_id'), 'message_id': effect.get('rfc_message_id'),
                   'url': effect.get('url') if options.messages else None, 'repeat_of': 'action-' + effect['earlier_id'] if effect.get('earlier_id') else None}
        row = {'id': 'action-' + str(j['id']), 'todo': todos[j['suggestion_id']], 'draft': j['revision'], 'approved_by': 'decision-' + str(j['approval_id']) if j.get('approval_id') else None,
               'kind': payload.get('kind'), 'to': payload.get('to'), 'subject': payload.get('subject'), 'status': j['status'], 'queued_by': j['source'],
               'created_at': j['created_at'], 'updated_at': j['updated_at'], 'error': j.get('error'),
               'states': [{k: v for k, v in (('state', s['state']), ('at', s['at']), ('detail', s['detail'])) if v} for s in raw['states'].get(j['id'], [])],
               'receipt': {k: v for k, v in receipt.items() if v}}
        if options.messages:
            try:
                row['text'] = str(next_actions.draft_text(payload) or '')[:TEXT] or None
            except (KeyError, TypeError):
                pass
        out['actions'].append({k: v for k, v in row.items() if v not in (None, '', [], {})})

    # outcomes: what came of an action, a to-do or a promise, and the proof it rests on
    exported = set(targets.values())
    for o in raw['outcomes']:
        if (o['suggestion_id'] and o['suggestion_id'] not in todos) or (o['of_kind'] == 'todo' and o['of_id'] not in todos):
            continue  # its to-do is private, or not here
        of = f"{OUTCOME_OF.get(o['of_kind'], o['of_kind'] + '-')}{o['of_id']}"
        if o['of_kind'] == 'promise' and of not in exported:
            continue
        links = raw['links'].get(o['id'], [])
        if private([int(l['id']) for l in links if l['kind'] == 'event' and str(l['id']).isdigit()]):
            leave('private_outcomes')
            continue
        proof = []
        for l in links:
            if l['kind'] in ('proposal', 'proposal_first'):
                proof.append(f"proposal-{l['id']}#{l['version']}")
            elif l['kind'] in LINK_IDS:
                proof.append(LINK_IDS[l['kind']] + str(l['id']))  # an event is a source, below
        row = {'id': 'outcome-' + str(o['id']), 'of': of, 'todo': todos.get(o['suggestion_id']), 'kind': o['kind'],
               'class': action_outcomes.KINDS.get(o['kind']), 'at': o['at'], 'latency_seconds': o['latency'], 'judged_by': o['judged_by'],
               'certainty': o['certainty'], 'note': o['note'], 'proof': proof,
               'sources': [ref(int(l['id'])) for l in links if l['kind'] == 'event' and str(l['id']).isdigit() and ref(int(l['id']))],
               # the version of each message that was read when it was judged (a later edit is another version)
               'source_versions': {ref(int(l['id'])): int(l['version']) for l in links if l['kind'] == 'event' and str(l['id']).isdigit()
                                   and ref(int(l['id'])) and str(l['version'] or '').isdigit()}}
        out['outcomes'].append({k: v for k, v in row.items() if v not in (None, '', [])})

    # changes: what a value was before it was replaced, on records the export has
    for c in raw['changes']:
        record = targets.get(c['node_id'])
        other = targets.get(c['other_id']) if c['other_id'] else None
        if not record or (c['other_id'] and not other):
            leave('changes_elsewhere')  # on a record the export leaves out (private, or not knowledge)
            continue
        if private([c['event_id'], c['old_event_id']]):
            leave('private_changes')
            continue
        old, new = c['old'], c['new']
        if c['tbl'] == 'person_summaries':  # the lines, without those from private messages
            old, new = ([line['text'] for line in _summary_lines(v) if not private(_line_events(line))] if v else None for v in (old, new))
        actor = str(c['actor'] or '')
        row = {'id': 'change-' + str(c['id']), 'at': c['at'], 'record': record, 'other': other, 'table': c['tbl'], 'field': c['field'],
               'old': old, 'new': new, 'why': c['why'], 'actor': actor,
               'said_by': 'owner' if actor == 'owner' else actor if actor.startswith('ai:') else 'the-machine',
               'run': c['run_id'], 'attempt': c['run_attempt'], 'source': ref(c['event_id']) if c['event_id'] else None,
               'old_source': ref(c['old_event_id']) if c['old_event_id'] else None}
        out['changes'].append({k: v for k, v in row.items() if v not in (None, '')})
    return out
