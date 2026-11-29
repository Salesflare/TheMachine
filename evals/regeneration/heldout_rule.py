"""R0b prospective check: the held-out selection rule, written down before any held-out decision or outcome exists.

The snapshot is frozen at T0 (`prospective.py freeze`). The decisions the owner makes after T0, and what came of them,
are the held-out set. This module says which ones, and what each one's answer is. It reads plain rows handed to it
and opens nothing. FROZEN is the hash of this whole file, words and code; `freeze` records it with the snapshot and
every later command refuses a file that differs, so the rule cannot move once outcomes exist.

The rule, in words (the code below does exactly this):

1. A candidate is a row of `decisions` in the later copy (made at eval time) whose id is not in the snapshot, whose
   created_at is at or after T0, whose actor is the owner (step 7's `actor`), and whose choice is accept (Do it), send
   (a draft approved to go), reject or snooze: the four the held-out prompt can answer. A row with no actor, or
   another actor, is not the owner's; another choice (complete, other, retry, undo, reopen and the rest) has no answer
   in that prompt. Both are left out and counted.
2. One per to-do: the first candidate of each to-do, by (created_at, id). Later ones on the same to-do are counted.
3. A candidate whose to-do is gone in the later copy, or has no message left (not deleted) dated at or before the
   decision, is left out and counted: a deletion after the snapshot is respected, never worked around.
4. The held-out set is the first HELDOUT_N candidates by (created_at, id). Not a sample: the next ones, in order.
5. The set is ready when it has HELDOUT_N candidates and the last of them is at least SETTLE old, so its outcome had
   time to arrive. Before that, nothing is drawn and no model is called.
6. The answer of each: reject is not_needed; snooze is snooze; accept and send are edit when an outcome of kind
   sent_after_edit proves it, or an edit by anyone but the Machine sits in draft_edits for that to-do at or before the
   decision plus SETTLE; send_as_proposed when an outcome of kind sent_as_written proves it, or no such edit exists.
   The answer's proof ('outcome', 'draft_edits' or 'decision') is kept for the report.
7. The outcome of each, for the report only (never a prompt): the classes of the outcome rows for that to-do dated
   from the decision to the decision plus SETTLE (delivery, reply, completion, result), or none.
"""
import datetime as dt
import hashlib

HELDOUT_N = 30
SETTLE = dt.timedelta(days=3)
OWNER = 'owner'
TAKEN = {'accept': None, 'send': None, 'reject': 'not_needed', 'snooze': 'snooze'}  # None: edit or send_as_proposed, rule 6
# draft_edits.source of the Machine's own edits: the value machine/store/action_outcomes.py `_by_people` leaves out.
# Copied, not imported, on purpose: the rule is frozen, a later change there must not move it.
MACHINE_EDITS = ('agent',)
OUTCOME_CLASS = {
    'sent_as_written': 'delivery', 'sent_after_edit': 'delivery', 'sent': 'delivery', 'bounced': 'delivery',
    'replied': 'reply', 'done': 'completion', 'promise_kept': 'completion', 'taken': 'completion',
    'not_needed': 'completion', 'result': 'result',
}

FROZEN = '0cf228157442991a3b83a5d4c42059fd9dbdea3b7a8a49904420542730dff125'


def digest():
    """The hash of this whole file, its words and its code, with the FROZEN line itself left out."""
    with open(__file__, encoding='utf-8') as f:
        source = ''.join(line for line in f if not line.startswith('FROZEN = '))
    return hashlib.sha256(source.encode()).hexdigest()


def at(value):
    if not value:
        return None
    when = dt.datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    return when if when.tzinfo else when.replace(tzinfo=dt.timezone.utc)


def select(t0, now, decisions, snapshot_ids, usable):
    """Rules 1-5. decisions: [{id, suggestion_id, choice, actor, created_at}] of the later copy. snapshot_ids: the
    decision ids in the snapshot. usable(suggestion_id, decided_at): None, or why the to-do cannot be used ('gone',
    'no_messages'). Returns (chosen, counts, ready, ready_at): chosen are the first HELDOUT_N candidates in order;
    counts are the left-out rows by reason; ready_at is when the set settles (None until HELDOUT_N exist)."""
    firsts, counts = candidates(t0, decisions, snapshot_ids, usable)
    chosen = firsts[:HELDOUT_N]
    ready_at = at(chosen[-1]['created_at']) + SETTLE if len(chosen) == HELDOUT_N else None
    return chosen, counts, bool(ready_at and now >= ready_at), ready_at


def candidates(t0, decisions, snapshot_ids, usable):
    """Rules 1-3: ([every candidate, in order], {left-out reason: rows}). Also what the freeze's rate estimate counts."""
    counts, firsts, seen = {}, [], set()

    def out(reason):
        counts[reason] = counts.get(reason, 0) + 1
    rows = sorted((d for d in decisions if d['id'] not in snapshot_ids and at(d['created_at']) and at(d['created_at']) >= t0),
                  key=lambda d: (at(d['created_at']), str(d['id'])))
    for d in rows:
        if d.get('actor') != OWNER:
            out('not_owner')
            continue
        if d['choice'] not in TAKEN:
            out('other_choice')
            continue
        if d['suggestion_id'] in seen:
            out('later_on_same_todo')
            continue
        seen.add(d['suggestion_id'])
        why = usable(d['suggestion_id'], at(d['created_at']))
        if why:
            out(why)
            continue
        firsts.append(d)
    return firsts, counts


def answer(decision, edits, outcomes):
    """Rule 6: (answer, proof). edits: [{source, created_at}] of the to-do; outcomes: [{kind, at}] of the to-do."""
    if TAKEN[decision['choice']]:
        return TAKEN[decision['choice']], 'decision'
    decided = at(decision['created_at'])
    kinds = {o['kind'] for o in outcomes if at(o['at']) and decided <= at(o['at']) <= decided + SETTLE}
    if 'sent_after_edit' in kinds:
        return 'edit', 'outcome'
    if 'sent_as_written' in kinds:
        return 'send_as_proposed', 'outcome'
    edited = any(e['source'] not in MACHINE_EDITS and at(e['created_at']) and at(e['created_at']) <= decided + SETTLE
                 for e in edits)
    return ('edit' if edited else 'send_as_proposed'), 'draft_edits'


def outcome(decision, outcomes):
    """Rule 7: the sorted outcome classes within SETTLE of the decision, or ['none']."""
    decided = at(decision['created_at'])
    got = sorted({OUTCOME_CLASS.get(o['kind'], 'other') for o in outcomes
                  if at(o['at']) and decided <= at(o['at']) <= decided + SETTLE})
    return got or ['none']
