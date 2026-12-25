"""Messages newer than what a to-do is about, in its own conversations: who wrote, and when. The app's checks and the
follow-ups read them here, so they judge one conversation alike."""
import itertools
import json

from machine import bounce_reports, own_addresses
from machine.store import action_outcomes, thread_rows
from machine.store.evidence_moments import Moments, conversation_of
from machine.store.review import own_message
from machine.text import _address

OWNER_WHO = 'the owner'  # activity_who: a message the owner wrote
WINDOW_ROWS = 400  # rows read per conversation when they are filtered (keep) before the limit: a window's narrowed rows, at most
NEWER_KINDS = ('gmail.message', 'slack.message', 'teams.message', 'whatsapp.message', 'telegram.message', 'signal.message', 'imessage.message', 'messenger.message', 'instagram.message', 'linkedin.message', 'x.dm')
# One fixed query per conversation key, way to find its messages (thread_rows: by the key's index, '+' keeps SQLite off
# the others, or a walk of the account in time order) and whether only what a Mark done may still read counts
ROWS = {(field, by_key, judged): 'SELECT e.id,e.account_id,e.kind,e.occurred_at,e.metadata,e.version FROM events e WHERE '
        + ('+e.account_id=? AND +e.kind=?' if by_key else 'e.account_id=? AND e.kind=?')
        + f" AND e.deleted=0 AND e.occurred_at>? AND e.occurred_at<=? AND json_extract(e.metadata,'$.{field}')=?"
        + (action_outcomes.UNJUDGED if judged else '') + ' ORDER BY e.occurred_at DESC LIMIT ?'
        for field in thread_rows.KEYS for by_key in (True, False) for judged in (True, False)}


def newer_activity(db, event_ids, owner_slack_ids=(), teammates=(), domains=(), limit=5, after='', moments=None, until='9999', keep=None, only=None):
    """Messages already synced into a to-do's own conversations (its email thread, Slack thread or DM, chat) after its
    newest evidence in each (evidence_moments.py): someone may have answered or handled it since. Only who and when, from
    what is stored; no model call and no message text. Newest last, at most `limit`, shared between
    the conversations (a busy one doesn't hide the answer in another), each {'id', 'at', 'channel', 'who'}.
    after: nothing up to this moment in any of them (a follow-up's: it is about the whole exchange). until: nothing
    after it. keep(event, who): only what it keeps counts, before the limit (done_elsewhere.py: the owner's own, and it
    keeps what it ruled out, so the next read goes past it). only: applied
    with the window (as action_outcomes.unjudged does; done_elsewhere.py: the accounts it may read, and what it judged already)."""
    ids = [i for i in event_ids or [] if isinstance(i, int)]
    if not ids:
        return []
    moments = moments or Moments(db, ids)
    found, seen = [], set(ids)
    teammates = {str(e).lower(): name for e, name in dict(teammates).items()} if teammates else {}
    for row, m in moments.rows:
        if row['kind'] not in NEWER_KINDS:
            continue
        if only is not None and row['account_id'] not in only[0]:
            continue  # its conversation is in this same account, which the caller may not read
        key = conversation_of(row['kind'], m)
        if not key or row['kind'] == 'slack.message' and not m.get('thread_ts') and not key.startswith('D'):
            continue  # a channel message outside a thread: the channel holds many other matters
        field = 'thread_id' if row['kind'] == 'gmail.message' else 'channel_id' if row['kind'] == 'slack.message' else 'chat_id' if m.get('chat_id') else 'conversation_id'
        latest, found_here = max(moments.of(row['account_id'], row['kind'], m), after), []
        for e in db.execute(ROWS[field, thread_rows.short(db, field, key), only is not None],
                            (row['account_id'], row['kind'], latest, until, key, *(() if only is None else only[1:]), 50 if keep is None else WINDOW_ROWS)):
            if e['id'] in seen:
                continue
            em = json.loads(e['metadata'] or '{}')
            # A Slack channel holds many matters: only the same thread counts there (a DM is one conversation).
            if row['kind'] == 'slack.message' and m.get('thread_ts') and em.get('thread_ts') != m['thread_ts'] and em.get('ts') != m['thread_ts']:
                continue
            seen.add(e['id'])
            if row['kind'] == 'gmail.message' and bounce_reports.system_sender(em.get('from')):
                continue  # a delivery report answers nothing (machine/people/bounces.py tells what bounced)
            who = activity_who(e, em, owner_slack_ids, teammates, domains)
            if keep is None or keep(e, who):
                found_here.append({'id': e['id'], 'at': e['occurred_at'], 'channel': e['kind'].split('.')[0], 'who': who})
        found.append(found_here)  # newest first
    shared = [x for turn in itertools.zip_longest(*found) for x in turn if x]
    return sorted(shared[:limit], key=lambda x: x['at'])


def activity_who(event, m, owner_slack_ids=(), teammates=(), domains=()):
    """Who wrote a newer message, in a few words: the owner, a teammate, someone at the same company, or their address."""
    address = _address(m.get('from'))
    if own_message(dict(event), owner_slack_ids):
        return OWNER_WHO
    if address and address in teammates:
        return f"{teammates[address] or address} (a teammate)"
    if address and own_addresses.email_domain(address) in domains:
        return f"{address} (same company)"
    return address or str(m.get('sender_name') or m.get('user_name') or m.get('from') or 'someone else')[:80]
