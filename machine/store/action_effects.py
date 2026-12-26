"""What an action did in the world, so the same effect can be recognized later: its effect key and its receipt
(docs/intelligence.md, "Outcomes with proof"; the outcomes themselves are in action_outcomes.py).

`action_effects(job_id, suggestion_id, at, kind, effect_key, anchor_kind, anchor_id, provider_id, rfc_message_id, url,
earlier_id)`: one row per outbox job (`action_jobs`) the provider confirmed, written as the job is marked sent
(machine/app/action_runs.py: a send, or a reconcile that found it).

- `effect_key`: a hash of where the action landed and what it answered, never of its words, so another draft for the
  same effect gets the same key (key()):
  - a message (kinds.SEND): its kind, the account it goes from, where it goes (recipients, a chat, a conversation, a
    comment) and what it answers: the email it replies to (In-Reply-To) or the post (X); else, for an email, its
    subject without Re: or Fwd:; else the newest message the to-do was made from. `anchor_kind` and `anchor_id` say which
    ('in_reply_to', 'reply_to', 'subject' with no id, 'event' with its id), so the key can be made again from the job.
  - a change (CHANGES: a calendar change, a Linear change, a doc write, a change in Drive): the whole change as approved.
  - a final step (Pay, Book, Submit, Sign…) that names its `ref`: what it does (its label's verb) and the one numbered
    thing it acts on, as the other side numbered it: who issued it and their number (an invoice, order, booking,
    contract). Never its amount, payee or words alone. Written once its run saved it completed, which needs a
    verified receipt or new state (decisions.prepare).
  - anything else (a merge of The Machine's own fix, a final step without a ref, a demo): no key.
- the receipt: what the provider gave back, kept as it was when the job went: its id for the message or change
  (`provider_id`), the email's Message-ID, and a link when it gave one (`url`, sealed).
- `earlier_id`: the job of an earlier action with the same key from another draft, when there was one.

Repeats are logged after provider confirmation. A pre-approval note (reply_note()) shows only with such a record of another
action with the same key: an email reply to the exact message and recipients ("Already replied"); a change that adds
a new copy each time (ADDS: a calendar event, a Linear issue or comment, a new doc) or a final step with its ref
("Already done"). A final step with the same ref whose outcome another to-do couldn't confirm (finish_uncertain) says
"Tried …, outcome unknown", and its Confirm run checks the source first (preparation.py, as for its own unknown
attempt). Changes that set a state (an update, a delete, a status or assignee) are checked against the provider when
they run and get no note. No note for occurrences of one recurring to-do: a repeat is their point. A note never
holds, asks about or cancels a send the owner approved (I10).
earlier() is the one lookup, for a draft not sent yet too. The key proves nothing about exactly-once: an unclear
provider result is still reconciled before any retry (action_runs: uncertain), as before.

Deletion: every row carries suggestion_id (Work Fleet removal deletes by it). A message that goes
(experience.forget_events: Delete permanently, Work Fleet removal, an exclusion) clears an anchor that names it; the
key stays, a hash of ids. Nothing is pruned by time. Off with "outcomes": false in config.json: nothing new is written."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import re

from machine import i18n
from machine import journal_scrub
from machine import locale_prefs
from machine import kinds
from machine.config import LOG
from machine.store import action_outcomes
import next_actions
from machine.timeutil import local_tz, now

CHANGES = ('calendar', 'linear', 'doc_write', 'drive')  # approved changes whose whole content is the effect
WHERE = ('account_id', 'to', 'to_email', 'chat_id', 'conversation_id', 'profile', 'user_id', 'comment_id')  # where a message lands
ANSWERS = ('in_reply_to', 'reply_to')  # what a message answers, when it names it
ADDRESSES = ('to', 'to_email')  # compared without case
NAMES = ('label', 'revision', 'proof', 'finish_result')  # a change's name and marks, not the change
ADDS = {'calendar': ('create',), 'linear': ('create', 'comment'), 'doc_write': ('create',), 'drive': ('folder', 'upload', 'reply')}  # changes that add a copy each time
REPLY_PREFIX = re.compile(r'^(?:\s*(?:re|fwd?|aw|wg|tr|sv|vs)\s*:\s*)+', re.I)


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS action_effects(job_id TEXT PRIMARY KEY, suggestion_id TEXT, at TEXT NOT NULL, kind TEXT NOT NULL, '
               'effect_key TEXT, anchor_kind TEXT, anchor_id TEXT, provider_id TEXT, rfc_message_id TEXT, url TEXT, earlier_id TEXT)')
    db.execute('CREATE INDEX IF NOT EXISTS action_effects_key ON action_effects(effect_key)')
    db.execute('CREATE INDEX IF NOT EXISTS action_effects_todo ON action_effects(suggestion_id)')


def _has(db):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='action_effects'").fetchone())


def _where(name, value):
    if name in ADDRESSES:
        found = value if isinstance(value, list) else [value]
        return sorted(str(v).strip().lower() for v in found if str(v or '').strip())
    return str(value).strip()


def newest(db, suggestion_id):
    """The newest message a to-do was made from (its highest event id), or None."""
    row = db.execute('SELECT event_ids FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    try:
        ids = [int(i) for i in json.loads(row[0] or '[]') if str(i).lstrip('-').isdigit()] if row else []
    except (TypeError, ValueError):
        ids = []
    return max(ids) if ids else None


def finish_ref(action):
    """[issuer, number] of a final step's ref, compared without case, spacing or punctuation in the number; None
    without both."""
    ref = action.get('ref')
    if not isinstance(ref, dict):
        return None
    by = ' '.join(str(ref.get('by') or '').split()).lower()
    number = re.sub(r'[\W_]', '', str(ref.get('id') or '')).lower()
    return [by, number] if by and number else None


def key(action, anchor=None):
    """(effect key, anchor kind, anchor id) of an action as approved; anchor: the newest message its to-do was made from.
    (None, None, None) when it has no effect to recognize."""
    if not isinstance(action, dict):
        return None, None, None
    kind = action.get('kind')
    if kind in kinds.SEND:
        where = {k: _where(k, action[k]) for k in WHERE if action.get(k) not in (None, '', [])}
        answered = next((k for k in ANSWERS if str(action.get(k) or '').strip()), None)
        subject = REPLY_PREFIX.sub('', ' '.join(str(action.get('subject') or '').split())).lower()
        if answered:
            ref = (answered, str(action[answered]).strip())
        elif kind == 'email' and subject:
            ref = ('subject', subject)
        elif anchor is not None:
            ref = ('event', str(anchor))
        else:
            return None, None, None
        said = {'kind': kind, 'where': where, 'answers': list(ref)}
        anchor_kind, anchor_id = ref[0], None if ref[0] == 'subject' else ref[1]
    elif kind in CHANGES:
        said, anchor_kind, anchor_id = {'kind': kind, 'change': {k: v for k, v in action.items() if k not in NAMES}}, None, None
    elif kind == 'finish' and (ref := finish_ref(action)):
        said, anchor_kind, anchor_id = {'kind': kind, 'does': str(action.get('label') or '').split()[:1], 'ref': ref}, None, None
    else:
        return None, None, None
    return hashlib.sha256(next_actions.canonical(said).encode()).hexdigest()[:32], anchor_kind, anchor_id


def _earlier(db, effect, but, reply=None):
    """The latest carried-out action with this key other than job `but`: {job_id, suggestion_id, at, kind}, or None."""
    rows = db.execute('SELECT job_id,suggestion_id,at,kind FROM action_effects WHERE effect_key=? AND job_id IS NOT ? ORDER BY at DESC,rowid DESC',
                      (effect, but))
    for row in rows:
        if reply is not None:  # Legacy keys cover To but not Cc/Bcc. Compare copies on the approved job, too.
            job = db.execute('SELECT payload FROM action_jobs WHERE id=?', (row['job_id'],)).fetchone()
            if not job:
                continue
            sent = json.loads(job[0])
            if any(_where('to', sent.get(k)) != _where('to', reply.get(k)) for k in ('cc', 'bcc')):
                continue
        return dict(row)
    return None


def earlier(db, suggestion_id, action, *, exact_reply=False):
    """The action already carried out for the same effect as this draft, from another draft: {job_id, suggestion_id,
    at, kind}, or None. For telling the owner only: it never holds, asks about or cancels a send."""
    if not _has(db):
        return None
    effect = key(action, None if exact_reply else newest(db, suggestion_id))[0]
    if not effect:
        return None
    own = db.execute('SELECT id FROM action_jobs WHERE suggestion_id=? AND revision=?', (suggestion_id, (action or {}).get('revision'))).fetchone()
    return _earlier(db, effect, own[0] if own else None, action if exact_reply else None)


def unsure(db, suggestion_id, action):
    """Another to-do's same final step (the same ref) whose run couldn't confirm its outcome (finish_uncertain):
    {suggestion_id, at}, or None."""
    effect = key(action)[0] if (action or {}).get('kind') == 'finish' else None
    if not effect:
        return None
    for row in db.execute("SELECT suggestion_id,updated_at,payload FROM action_jobs WHERE status='finish_uncertain' AND suggestion_id IS NOT ? "
                          "ORDER BY updated_at DESC", (suggestion_id,)):
        payload = json.loads(row['payload'])
        if key(payload)[0] == effect:
            return {'suggestion_id': row['suggestion_id'], 'at': (payload.get('finish_result') or {}).get('at') or row['updated_at']}
    return None


def _adds(action):
    kind = action.get('kind')
    return action.get('op') in ADDS.get(kind, ()) or kind == 'finish' and bool(finish_ref(action))


def _one_series(db, sid, other):
    """Both occurrences of one recurring to-do (machine/todos/recurring.py): doing it again is the point."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='recurring_cards'").fetchone():
        return False
    return bool(db.execute('SELECT 1 FROM recurring_cards a JOIN recurring_cards b ON a.series_id=b.series_id '
                           'WHERE a.suggestion_id=? AND b.suggestion_id=?', (sid, other)).fetchone())


def reply_note(db, sid, action, *, visible=None):
    """The pre-approval note (module docstring), under earlier_reply for every kind: {} without one. Presentation only.
    Never put this on the saved action or in its approval digest."""
    if not action or not action_outcomes.on(db):
        return {}
    mail = action.get('kind') == 'email'
    if mail and (action.get('to_options') or not action.get('account_id') or not action.get('to')
                 or not next_actions.MESSAGE_ID.fullmatch(str(action.get('in_reply_to') or ''))):
        return {}
    if not mail and not _adds(action):
        return {}
    try:
        prior, tried = earlier(db, sid, action, exact_reply=mail), False
        if not prior and not mail:
            prior, tried = unsure(db, sid, action), True
        if not prior or not (other := prior['suggestion_id']) or (visible and not visible(other)) or _one_series(db, sid, other):
            return {}
        when = dt.datetime.fromisoformat(prior['at']).astimezone(local_tz())
        stamp = locale_prefs.day_text(when, weekday=False, year=True) + ', ' + locale_prefs.clock_text(when)
        warning = (i18n.t('Already replied {}', stamp) if mail else i18n.t('Tried {}, outcome unknown', stamp) if tried
                   else i18n.t('Already done {}', stamp))
        return {'earlier_reply': {'warning': warning, 'id': other}}
    except Exception as error:  # an unavailable receipt or to-do must not stop review
        LOG.debug('Earlier reply unavailable: %s', type(error).__name__)
        return {}


def executed(db, job_id, result=None):
    """The receipt and effect key of a job the provider just confirmed, once per job. Returns the earlier action with the
    same effect (recorded and logged). It never raises: what went out stays sent whatever
    happens here."""
    if not action_outcomes.on(db):
        return None
    try:
        return _executed(db, job_id, result if isinstance(result, dict) else {})
    except Exception as error:  # noqa: BLE001 - a record only: the send it describes already went
        LOG.warning('action effect not kept job=%s error=%s', job_id, type(error).__name__)
        return None


def _executed(db, job_id, result):
    if not _has(db):
        return None
    job = db.execute('SELECT suggestion_id,payload,message_id,rfc_message_id FROM action_jobs WHERE id=?', (job_id,)).fetchone()
    if not job:
        return None
    try:
        action = json.loads(job['payload']) if isinstance(job['payload'], str) else {}
    except (TypeError, ValueError):
        action = {}
    action = action if isinstance(action, dict) else {}
    effect, anchor_kind, anchor_id = key(action, newest(db, job['suggestion_id']))
    url = str(result.get('url') or '')
    if not db.execute('INSERT OR IGNORE INTO action_effects(job_id,suggestion_id,at,kind,effect_key,anchor_kind,anchor_id,provider_id,rfc_message_id,url) '
                      'VALUES(?,?,?,?,?,?,?,?,?,?)',
                      (job_id, job['suggestion_id'], now(), str(action.get('kind') or ''), effect, anchor_kind, anchor_id,
                       str(result.get('message_id') or job['message_id'] or '') or None, str(job['rfc_message_id'] or '') or None,
                       journal_scrub.kept(db, url) if url.startswith('https://') else None)).rowcount:
        return None
    found = _earlier(db, effect, job_id) if effect else None
    if found:
        db.execute('UPDATE action_effects SET earlier_id=? WHERE job_id=?', (found['job_id'], job_id))
        LOG.info('action effect repeat kind=%s', action.get('kind'))
    return found


def forget_events(db, event_ids):
    """Messages that go: an anchor that names one is cleared. Returns how many."""
    ids = sorted({str(int(i)) for i in event_ids or () if str(i).lstrip('-').isdigit()})
    if not ids or not _has(db):
        return 0
    gone = 0
    for i in range(0, len(ids), 500):
        part = ids[i:i + 500]
        gone += db.execute(f"UPDATE action_effects SET anchor_id=NULL WHERE anchor_kind='event' AND anchor_id IN ({','.join('?' * len(part))})", part).rowcount
    return gone


NOT_TAKEN = "('failed','blocked','undone','needs_input','not_sent','retryable')"  # an action job that didn't take its step


def ready_steps(db, suggestion_id):
    """The to-do's own drafts and steps that still wait for the owner: not sent, done or refused by them. One waiting to
    be sent counts: a new result cancels that send (prepare) and leaves the draft."""
    row = db.execute('SELECT next_action FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    left = {r[0] for r in db.execute("SELECT revision FROM action_jobs WHERE suggestion_id=? AND status IN ('queued','cancelled','paused')", (suggestion_id,))}
    taken = {r[0] for r in db.execute(f"SELECT revision FROM action_jobs WHERE suggestion_id=? AND status NOT IN {NOT_TAKEN}", (suggestion_id,))} - left
    return [a for a in next_actions.actions(row['next_action'] if row else None)
            if a['kind'] in next_actions.WAITING_KINDS and a.get('revision') not in taken]
