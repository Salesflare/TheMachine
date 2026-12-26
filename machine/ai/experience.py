"""Kept experience for connected AIs (docs/ai-connections.md, "Kept experience"): get_todo's history part and why_not.
No table of its own: it reads what The Machine already keeps, and only through the helpers that apply today's rules.

- A to-do's versions: experience_records.history (the proposal log, with what was shown). A version that rested on a
  message that is gone, deleted at its source, excluded, kept private, from someone deleted permanently or from an
  account that left keeps its number and times, never its words.
- What was known for a version: events.readings, the reading of each message it rested on. One withheld today keeps
  its id and times. Its text goes out only with the connection's Messages on.
- What a review weighed and made no to-do of: experience_records.resting_on (the log's not_made rows), and the
  review's kept reason (missed_work.reviews_said, analyses.whys through review_whys).
- On top of those, the connection's own rules: a message outside its area, or held for it (knowledge.held_check with
  its area: Only you, sensitive, kept private, and for Work only the owner's own life), gives ids and times only.

Never a prompt, a run, a try, a model name, tokens or a decision's words (a teammate's words on a decision never go
out, so a Careful Work Fleet needs nothing more here). Text from other people, or written from their messages, goes
inside <untrusted>. Every part is capped (VERSIONS, KNOWN, the characters), with `more` saying what was left out."""
from __future__ import annotations

import json
import sqlite3

from machine import journal_scrub
from machine.knowledge import core as knowledge
from machine.meetings import meeting_notes
from machine.learning import missed_work
from machine.export import experience_records
from machine.kinds import BROWSING
from machine.store import action_outcomes, browsing_refs
from machine.store import decision_rows
from machine.store import events as event_store
from machine.store import first_pass

VERSIONS = 10          # versions of one to-do: the first and the newest
KNOWN = 5              # messages listed as known for one version
TEXT_CHARS = 600       # of a version's text, a reason, a message's text as known then
TITLE_CHARS = 300
HISTORY_CHARS = 24000  # the history part as JSON, at most: older versions go first
SENDS, RESULTS = 10, 10
REASONS = 3            # a review's kept lines per message in why_not, newest first
CODE = '[One-time security code omitted]'
BY = {'owner': 'owner', 'machine': 'The Machine'}
SHOWN_NOTE = ('shown lists only showings that were proven. A version without it may still have been on screen: that is '
              'unknown, not "not shown".')
NOTHING_YET = 'Nothing has come of it so far. That is not proof nothing will.'


NOTES = frozenset((meeting_notes.NOTES, *(app['notes'] for app in meeting_notes.SOURCES.values())))  # ai_meetings.KINDS


class Rules:
    """What one call may show of a stored message: the connection's accounts and area, Messages on or off, and how
    each kind's text is marked (channels: kind -> its untrusted source; a kind not in it is not a message). codes:
    ai_access.has_code(title, body, meta), the one check for a one-time code."""

    def __init__(self, db, accounts, area, messages, channels, mark, codes):
        self.accounts, self.messages, self.channels, self.mark, self.codes = set(accounts), bool(messages), channels, mark, codes
        self.held, self.area, self.db = knowledge.held_check(db, area), area, db

    def hidden(self, row, by_account=True):
        """Why this connection gets no words of a message (row: its id, kind, account and metadata), or None.
        by_account False: a source of a to-do this connection already sees, judged by meaning (knowledge.held: Only
        you, sensitive, kept private, the owner's own life for Work only, a client's or the team's for Personal only),
        not by the mailbox it came on; for Personal only, a Work mailbox's message only when the review judged its
        thread the owner's own life."""
        if row['kind'] in BROWSING:  # the owner's browsing: never a connected AI's, whatever it is attached to
            return 'It is outside what this connection may see.'
        if by_account and row['account_id'] not in self.accounts:
            return 'It is outside what this connection may see.'
        if row['kind'] in NOTES and (why := self._notes_hidden(row, by_account)):  # only with Messages on, while their meeting may be seen
            return why
        found = {'id': row['id'], 'kind': row['kind'], 'metadata': row['metadata']}
        try:
            if self.held(found):
                return 'It is kept private.'
            if self.area == 'personal' and row['account_id'] not in self.accounts and self.held.verdict(found) != 'personal':
                return 'It is outside what this connection may see.'
            return None
        except (sqlite3.Error, ValueError):
            return 'It is kept private.'  # a check that cannot run hides

    def _notes_hidden(self, row, by_account):
        if not self.messages:
            return 'It is outside what this connection may see.'
        try:
            notes = self.db.execute('SELECT id,kind,source_id,occurred_at,metadata FROM events WHERE id=?', (row['id'],)).fetchone()
            meeting = meeting_notes.match(self.db, dict(notes)) if notes else None
        except (sqlite3.Error, ValueError):
            meeting = None
        if not meeting:
            return 'It is kept private.'  # a meeting that is gone, or none it surely is of
        meeting = self.db.execute('SELECT id,kind,account_id,metadata FROM events WHERE id=?', (meeting['id'],)).fetchone()
        return self.hidden(meeting, by_account) if meeting else 'It is kept private.'

    def coded(self, title, body, meta):
        return self.codes(title, body, meta)

    def text(self, value, source, chars=TEXT_CHARS):
        value = ' '.join(str(value or '').split()) if chars <= TITLE_CHARS else str(value or '').strip()
        value = CODE if self.codes(value) else journal_scrub.without_meeting_passcodes(value)  # ai_access.readable
        value = value[:chars] + ('…' if len(value) > chars else '')
        return self.mark(value, source) if source and value else value


def _meta(value):
    try:
        found = json.loads(value) if isinstance(value, str) and value else value
    except ValueError:
        return {}
    return found if isinstance(found, dict) else {}


def _rows(db, ids):
    ids = sorted({i for i in ids if isinstance(i, int) and not isinstance(i, bool)})
    out = {}
    for i in range(0, len(ids), 500):
        part = ids[i:i + 500]
        out.update({r['id']: r for r in db.execute(f"SELECT id,kind,account_id,metadata FROM events WHERE id IN ({','.join('?' * len(part))})", part)})
    return out


def _reading(found, version, at):
    """The reading a version rested on: the one it names, else the one that held when it was made."""
    if version:
        return next((x for x in found if x['version'] == version), None)
    for x in reversed(found):
        if at and str(x['seen_at'] or '') <= str(at) and (not x['replaced_at'] or str(x['replaced_at']) > str(at)):
            return x
    return None


def _known(rules, event_id, version, at, readings, rows):
    """One message as it was known for a version: its words as read then, or only its id and times."""
    row, found = rows.get(event_id), readings.get(event_id)
    if row is None or not found:
        return {'id': event_id, 'withheld': 'It is gone.'}
    x = _reading(found, version, at)
    if x is None or x['state'] == 'gap':
        return {'id': event_id, 'withheld': 'The reading of then is not kept.'}
    item = {'id': event_id, 'version': x['version'], 'seen_at': x['seen_at']}
    why = x['withheld'] or rules.hidden(row)
    if why:
        return {**item, 'withheld': why}
    kind = x['kind'] or row['kind']
    source = None if kind == 'owner.card' else rules.channels.get(kind, 'messages')  # the owner's own words go out as they are
    meta = _meta(x['metadata'])
    coded = rules.coded(x['title'], x['body'], meta)
    item.update(at=x['occurred_at'], kind=kind, subject=rules.text(CODE if coded else x['title'], source, TITLE_CHARS),
                **{'from': rules.text(meta.get('sender_display') or meta.get('from'), source, 200)})
    if rules.messages and kind in rules.channels and x['body']:
        item['text'] = rules.text(CODE if coded else x['body'], source)
    return item


def _version(rules, todo_source, v, current, readings, rows):
    item = {'version': v['revision'], 'at': v['made_at'] or v['logged_at'], 'by': BY.get(v['said_by'], 'unknown')}
    if not v['made_at']:
        item['at_known'] = False  # logged before a later write: when it was made is not known
    if v['revision'] == current:
        item['current'] = True
    why = v['withheld'] or ('What it rested on was deleted, so its words went with it.' if v['gap'] else None)
    why = why or next((rules.hidden(rows[e]) for e, _ in v['evidence'] if e in rows and rules.hidden(rows[e])), None)
    if why:
        return {**item, 'withheld': why, 'rested_on': [e for e, _ in v['evidence'] if e not in rows or rows[e]['kind'] not in BROWSING]}
    source = None if v['said_by'] == 'owner' and todo_source is None else (todo_source or 'messages')
    item.update(title=rules.text(v['title'], source, TITLE_CHARS), text=rules.text(v['body'], source), drafts=len(v['drafts']))
    if v['shown']:
        item['shown'] = [{'on': s['surface'], 'at': experience_records._time(s['first_at'])} for s in v['shown']]  # the export's own conversion
    known = [_known(rules, e, n, v['made_at'], readings, rows) for e, n in v['evidence'][:KNOWN]]
    item['known_then'] = known
    if len(v['evidence']) > KNOWN:
        item['more_known'] = f"{len(v['evidence']) - KNOWN} more messages it rested on are left out."
    return item


def history(db, config, todo, rules, todo_source):
    """get_todo's history part: why the to-do was made, its versions (the first and the newest, oldest first) with
    what was known for each and which were shown, and what came of it."""
    # only the versions it can list are loaded (the first and the newest), and only their messages read
    made = experience_records.history(db, todo['id'], config, state='made', keep=VERSIONS) or []
    total = experience_records.history_count(db, todo['id'], 'made') if made else 0
    out = {'made': {'at': todo['created_at'], 'by': {None: 'owner', 'ai': 'a connected AI'}.get(todo_source, 'The Machine')}}
    if not made:
        out['versions'] = []
        out['note'] = 'No versions of this to-do are kept: the log began later, or this Machine keeps none.'
    else:
        ids = [e for v in made for e, _ in v['evidence'][:KNOWN]]  # each version's words also need every message it rested on allowed
        readings, rows = event_store.readings(db, ids, config), _rows(db, [e for v in made for e, _ in v['evidence']])
        current = made[-1]['revision']
        items = {v['revision']: _version(rules, todo_source, v, current, readings, rows) for v in [made[0], *made[-(VERSIONS - 1):]]}
        first = items[made[0]['revision']]
        out['made'].update({'why': first['text']} if first.get('text') else {'withheld': first['withheld']} if first.get('withheld') else {})
        out['made']['rested_on'] = browsing_refs.kept(db, [e for e, _ in made[0]['evidence']])
        chosen, size = [first], len(json.dumps(first, ensure_ascii=False))
        for number in sorted(items, reverse=True):  # the newest first, while they fit
            if number == made[0]['revision']:
                continue
            size += len(json.dumps(items[number], ensure_ascii=False))
            if size > HISTORY_CHARS:
                break
            chosen.append(items[number])
        chosen.sort(key=lambda x: x['version'])
        listed, seen = len(chosen), set()
        for item in chosen:  # a message known the same way as for an earlier version is named, not repeated
            for i, k in enumerate(item.get('known_then') or ()):
                key = (k['id'], k.get('version'))
                if key in seen and 'withheld' not in k:
                    item['known_then'][i] = {'id': k['id'], 'version': k.get('version'), 'same_as_before': True}
                seen.add(key)
        out['versions'] = chosen
        if listed < total:
            out['more'] = f'{total - listed} versions between the first and the newest are left out.'
        if made[0]['made_at'] is None:
            out['note'] = 'Versions are kept from when the log began. What the to-do said before that is not kept.'
        out['shown_note'] = SHOWN_NOTE
    out['outcome'] = outcome(db, todo)
    return out


def _by(source, decision_id):
    actor = str(decision_rows.named(source, decision_id)[0] or '')
    return 'owner' if actor == 'owner' else 'a connected AI' if actor.startswith('ai:') else 'a teammate' if actor == 'teammate' \
        else 'The Machine' if actor.startswith('machine') else 'unknown'


def _results(db, of_kind, of_id):
    return [{'kind': o['kind'], 'certainty': o['certainty'], 'at': o['at']} for o in action_outcomes.of(db, of_kind, of_id)[:RESULTS]]


def outcome(db, todo):
    """What came of a to-do: its status, how it closed and by whom, what it sent and the kept results. Kinds, times and
    certainty only: never a decision's words, a note or a message."""
    out = {'status': todo['status']}
    if todo['closed_decision_id']:
        d = db.execute('SELECT id,choice,source,created_at FROM decisions WHERE id=? AND suggestion_id=?', (todo['closed_decision_id'], todo['id'])).fetchone()
        if d:
            out['closed'] = {'how': experience_records.CHOICES.get(d['choice'], d['choice']), 'by': _by(d['source'], d['id']), 'at': d['created_at']}
    results = _results(db, 'todo', todo['id'])
    if results:
        out['results'] = results
    try:
        jobs = db.execute("SELECT id,payload,updated_at FROM action_jobs WHERE suggestion_id=? AND status IN ('sent','done') ORDER BY created_at,rowid LIMIT ?",
                          (todo['id'], SENDS)).fetchall()
    except sqlite3.OperationalError:
        jobs = []
    sends = []
    for job in jobs:
        kind = _meta(job['payload']).get('kind')
        if kind in ('finish', 'prepare'):
            continue
        sends.append({'kind': str(kind or 'action')[:40], 'at': job['updated_at'], **({'results': r} if (r := _results(db, 'action_job', job['id'])) else {})})
    if sends:
        out['sends'] = sends
    if not results and not sends and 'closed' not in out:
        out['note'] = NOTHING_YET
    return out


def why_not(db, config, rows, rules, todo_ok, todo_source, now):
    """why_not for messages this connection may read (rows, as Store.events gives them): for each, the to-dos built on
    it, or why none came of it: the latest review's kept reason, the first pass setting it aside, or that no finished
    review read it yet; and the review's kept lines from the proposal log, newest first. todo_ok(row) -> whether this
    connection may see a to-do; todo_source(row) -> how its title is marked (get_todo's own). A to-do prepared ahead
    (deliver_after after `now`) is not on the owner's screen yet, so it counts as none, as list_todos hides it."""
    ids = [r['id'] for r in rows]
    said = missed_work.reviews_said(db, ids, TEXT_CHARS)
    logged = {}
    for v in experience_records.resting_on(db, ids, config, limit=REASONS * max(len(ids), 1) * 2, state='not_made'):
        for e, _ in v['evidence']:
            if e in ids:
                logged.setdefault(e, []).append(v)
    todos = {}
    if ids:
        for t in db.execute('SELECT s.*,j.value event_id FROM suggestions s, json_each(s.event_ids) j WHERE j.value IN (SELECT value FROM json_each(?)) '
                            "AND NOT (coalesce(s.deliver_after,'')>?) ORDER BY s.created_at", (json.dumps(ids), now)):
            todos.setdefault(t['event_id'], []).append(t)
    out = []
    for r in rows:
        meta = r['metadata'] if isinstance(r['metadata'], dict) else _meta(r['metadata'])
        source = rules.channels.get(r['kind'], 'messages')
        # a message with a one-time code: its subject, and what reviews said of it (they may quote it), stay out too
        coded = rules.coded(r.get('title'), r.get('body'), meta)
        said_of = (lambda value, chars=TEXT_CHARS: rules.text(CODE if coded and value else value, 'messages', chars))
        item = {'id': r['id'], 'at': r['occurred_at'], 'from': rules.text(meta.get('sender_display') or meta.get('from'), source, 200),
                'subject': rules.text(CODE if coded else r.get('title'), source, TITLE_CHARS)}
        made = [t for t in todos.get(r['id'], []) if t['status'] != 'rejected']
        dismissed = len(todos.get(r['id'], [])) - len(made)
        seen = [t for t in made if todo_ok(t)]
        if made:
            item['answer'] = 'A to-do came of it.'
            if seen:
                item['todos'] = [{'id': t['id'], 'title': rules.text(t['title'], todo_source(t), TITLE_CHARS)} for t in seen[:REASONS]]
        elif dismissed:
            item['answer'] = 'A to-do came of it, and it was dismissed.'
        elif r['id'] in said:
            item['answer'] = 'A review read it and said why no to-do.' if said[r['id']] else 'A review read it and made no to-do. It gave no reason.'
            if said[r['id']]:
                item['why'] = said_of(said[r['id']])
        else:
            skipped = first_pass.missed(db, r['id'])
            if skipped:
                item['answer'] = 'The first pass set it aside, so no review read it.'
                item['why'] = said_of(skipped['what'], 60)
            else:
                item['answer'] = 'No finished review has read it yet.'
        lines = []
        for v in logged.get(r['id'], [])[:REASONS]:
            why = v['withheld'] or ('What it rested on was deleted, so its words went with it.' if v['gap'] else None)
            line = {'kind': v['reason_kind'], 'at': v['made_at'] or v['logged_at']}
            if why:
                line['withheld'] = why
            else:
                line.update({k: w for k, w in (('reason', said_of(v['reason'])), ('title', said_of(v['title'], TITLE_CHARS))) if w})
            lines.append(line)
        if lines:
            item['kept'] = lines
        if len(logged.get(r['id'], [])) > REASONS:
            item['more_kept'] = f"{len(logged[r['id']]) - REASONS} older lines are left out."
        out.append(item)
    return out
