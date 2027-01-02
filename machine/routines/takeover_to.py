"""Who a piece of work that comes back may go to (flag `takeover`, off; takeover_offer.py): someone on the messages it is about or in their
conversation, someone the owner sent this same work to before, or an address the owner typed on that to-do. Any other is left out, and the owner is
asked: an address that only stands in the text of a message or a file is nobody's word."""
from __future__ import annotations

import json
from typing import NamedTuple

from machine import mail_senders
from machine.routines import drains, patterns, takeover, work_only

THREAD = ("SELECT metadata FROM events WHERE json_extract(metadata,'$.thread_id')=? AND account_id=? AND kind=? AND deleted=0 ORDER BY occurred_at DESC LIMIT 100")
SAID = "SELECT feedback FROM decisions WHERE suggestion_id=? AND choice='other' AND source IN ('dashboard','telegram')"
BEFORE = 60  # of the times the owner did it, the newest
SOURCE, SENT = ('reply-to', 'from', 'to', 'cc'), ('to', 'cc')
GOES_TO = ('user_id', 'to_email', 'chat_id', 'conversation_id', 'profile')  # what names a step's person or chat (next_actions.py)
TIED = ('intercom', 'doc_reply', 'x')  # only ever in a conversation of the to-do's own messages
NOBODY = ('This to-do prepares work that comes back, so it goes only to someone on its messages or to someone who got this work before. Leave that step out, '
          'and ask the owner who gets it (outcome needs_you).')


class People(NamedTuple):
    addresses: list  # the newest first
    ids: set         # of chats and of people in them
    names: set


def known(db, event_ids, kind_id):
    """People who may get it. event_ids: the messages it is about."""
    work, addresses, ids, names = work_only.here(db), {}, set(), set()

    def take(meta, kind, fields):
        if kind == drains.MAIL:
            for name, address in [x for f in fields for x in mail_senders.addresses(meta.get(f))]:
                addresses.setdefault(address)
                names.add(name.casefold())
        elif kind in drains.CHATS:
            ids.update(str(meta.get(k)) for k in (drains.CHATS[kind], *(('user_id',) if fields is SOURCE else ())) if meta.get(k))
            names.add(mail_senders.chat_named(meta).casefold())

    past = [t['event_id'] for t in takeover.times_of(db, work, kind_id, BEFORE) if t['event_id'] is not None]
    for event_id, fields in [*((i, SOURCE) for i in event_ids), *((i, SENT) for i in past)]:
        event = db.execute(takeover.MESSAGE, (event_id,)).fetchone()
        if not event or event['account_id'] not in work:
            continue
        meta = drains._json(event['metadata'], {})
        take(meta, event['kind'], fields)
        if fields is SOURCE and event['kind'] == drains.MAIL and meta.get('thread_id'):
            for (other,) in db.execute(THREAD, (meta['thread_id'], event['account_id'], event['kind'])).fetchall():
                take(drains._json(other, {}), event['kind'], fields)
    return People(list(addresses), ids, names - {''})


def typed(db, suggestion_id):
    """What the owner typed on this to-do, in small letters."""
    return '\n'.join(str(r[0] or '') for r in db.execute(SAID, (suggestion_id,))).casefold()


def of_draft(to, people):
    """Who a run's draft goes to as it says it, '' when that is nobody known."""
    to = ' '.join(str(to or '').split())
    found = patterns._addresses(to)
    return to if found and set(found) <= set(people.addresses) or not found and to.casefold() in people.names | {i.casefold() for i in people.ids} else ''


def of_steps(value, people, own, said):
    """The steps a run saves, with nobody else on an email (without anyone left the owner picks). ValueError for another step that goes to somebody else."""
    if isinstance(value, list):
        return [of_steps(v, people, own, said) for v in value]
    if not isinstance(value, dict):
        return value
    if isinstance(value.get('actions'), list):
        return {**value, 'actions': of_steps(value['actions'], people, own, said)}
    may = lambda a: str(a).casefold() in people.addresses or str(a).casefold() in own or str(a).casefold() in patterns._addresses(said)  # noqa: E731
    if value.get('kind') == 'email':
        return {**value, **{f: [a for a in value[f] if may(a)] for f in ('to', 'cc', 'bcc') if isinstance(value.get(f), list)}}
    if value.get('kind') in TIED:
        return value
    to = [str(value[f]) for f in GOES_TO if value.get(f)]
    guests = value['guests'] if isinstance(value.get('guests'), list) else []
    name = ' '.join(str(value.get('to_name') or '').split()).casefold()
    if not all(t in people.ids or may(t) or name and name in said for t in to) or not all(may(g) for g in guests) \
            or not to and name and value.get('kind') not in ('finish', 'open') and name not in people.names and name not in said:
        raise ValueError(NOBODY)
    return value


def messages(db, suggestion_id):
    row = db.execute('SELECT event_ids FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    return json.loads(row[0] or '[]') if row else []
