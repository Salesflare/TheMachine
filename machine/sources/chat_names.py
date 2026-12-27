"""What a chat is called: never by its address. A source that doesn't know a chat's name yet gives its raw id (a WhatsApp
group's "…@g.us") or nothing, and learns the name later: a group's subject once it is fetched, a person once they are in
the contacts. The name is kept on every message (its title and chat_name), so once known it goes on the older ones too.
That is the same message, never a new version of it, and it is not reviewed again (Store.commit_page asks same_but_name).

A name found takes the place of nothing, an address, "WhatsApp group", a bare number or the members' names. It never
takes the place of a name a chat really had. Without one, a group is "WhatsApp group: Ana, Yuri, Ivo" (its members), a
chat with one person their number: mail_senders.chat_named still says such a chat has no name of its own.

The chats still without a name wait in the connection's checkpoint (`unnamed`: {chat id: how many members its messages
name now}); messages from before this are looked back over once, newest first, LOOK ids a read (`names_back`)."""
import json
import logging
import re

from machine import kinds, mail_senders, quotes
from machine.sources import doc_shared

LOG = logging.getLogger('personal-assistant')
KINDS = kinds.of(service='whatsapp') + kinds.of(service='signal') + kinds.of(service='telegram')  # messages and calls: both have their chat's name
ADDRESS = re.compile(r'(?<![^\s@])[^\s@]{1,80}@(?:g\.us|s\.whatsapp\.net|c\.us|lid|newsletter|broadcast)')
NUMBER = re.compile(r'\+?[0-9][0-9 ().-]{4,}')
NOTHING, PLAIN, PARTLY, NAMED = range(4)
MEMBERS = 3
LOOK = 5000  # message ids one read looks back over
WAITING = 500  # chats without a name kept in the checkpoint
NOT_SAID = ('chat_name', 'from', 'sender_display')  # what a name learned changes in a message's metadata
BESIDE = ('sent_job', 'reaction_counts', 'reaction_observed_at', quotes.KEY, doc_shared.DOCUMENTS)  # kept beside a message: commit_page
UNKNOWN = ('Unknown sender', 'Unknown caller')


def rank(name):
    """How much of a name this is: nothing or an address, "WhatsApp group", a number or the members' names, a name."""
    name = ' '.join(str(name or '').split())
    if not name or name in UNKNOWN or ADDRESS.fullmatch(name):
        return NOTHING
    if mail_senders.UNNAMED_CHAT.fullmatch(name):
        return PARTLY if ':' in name else PLAIN
    return PARTLY if NUMBER.fullmatch(name) else NAMED


def whatsapp(name, jid):
    """A WhatsApp chat's name as it is kept: the source's, else what can be said without one."""
    if rank(name) != NOTHING:
        return name
    if jid.endswith('@g.us'):
        return 'WhatsApp group'
    return '+' + re.split('[:@]', jid)[0] if jid.endswith('@s.whatsapp.net') else 'WhatsApp chat'


def person(name):
    """A sender's name as the source has it, '' for their address."""
    return '' if rank(name) == NOTHING else name


def named(title, meta, name):
    """(title, metadata) of a message with its chat's better name, else None. In a chat with one person it is their
    name too, where the message had none for them."""
    old = meta.get('chat_name')
    if rank(name) <= rank(old) and not (rank(name) == rank(old) == PARTLY and name != old):
        return None
    out = {**meta, 'chat_name': name}
    group = str(meta.get('chat_id') or '').endswith('@g.us') or meta.get('chat_kind') == 'group'
    if not group and meta.get('from_me') is False and rank(meta.get('from')) < NAMED:
        out.update({'from': name, 'sender_display': name})
    return name[:1000], out


def same_but_name(old, event):
    """The metadata a stored message goes on with when this reading of it says the same but for what its chat or sender
    is called, else None: another reading. The better name of the two stays."""
    if event['kind'] not in KINDS:
        return None
    before, after = json.loads(old['metadata']), event['metadata']
    said = lambda m: {k: v for k, v in m.items() if k not in NOT_SAID and k not in BESIDE}
    if (old['body'], old['occurred_at'], bool(old['deleted'])) != (event['body'], event['occurred_at'], bool(event['deleted'])) or said(before) != said(after):
        return None
    if rank(after.get('chat_name')) < rank(before.get('chat_name')):
        return before
    names = {k: after[k] for k in NOT_SAID if k in after and not (k != 'chat_name' and rank(after[k]) < rank(before.get(k)))}
    return {**before, **names}


def better(old, event):
    """This reading of a stored message, with the name its chat has already when the source just gave none."""
    if event['kind'] not in KINDS:
        return event
    found = named(event['title'], event['metadata'], json.loads(old['metadata']).get('chat_name'))
    return {**event, 'title': found[0], 'metadata': found[1]} if found else event


def members_label(db, store, account, chat_id, service):
    """("WhatsApp group: Ana, Yuri, Ivo", 3) from the members its source lists, else who wrote in it lately."""
    from machine.sources import chat_groups  # noqa: PLC0415
    names = [m['name'] for m in chat_groups.members(db, account['id'], chat_id, owner=chat_groups.owner_check(store.config, db))]
    names += [json.loads(r[0]).get('from') for r in db.execute(NEWEST, (chat_id, account['id']))] if len(names) < MEMBERS else []
    names = list(dict.fromkeys(' '.join(str(n).split())[:60] for n in names if n != 'You' and rank(n) == NAMED))[:MEMBERS]
    return (f"{service} group: {', '.join(names)}" if names else f'{service} group'), len(names)


NEWEST = ("SELECT metadata FROM events WHERE json_extract(metadata,'$.chat_id')=? AND +account_id=? AND deleted=0 "
          'ORDER BY occurred_at DESC LIMIT 200')
BACK = 'SELECT id,kind,title,body,metadata,occurred_at FROM events WHERE id>? AND id<=? AND +account_id=? AND +kind IN (SELECT value FROM json_each(?)) ORDER BY id DESC'


def settle(store, account, state, events, names, ask, day, service, seen=None):
    """A read's page (events, changed in place) and the older messages, with the names known now. names: {chat id: name}
    this read brought; ask(chat ids): the names the source has for them, asked once a day (day) and for a chat first
    seen without one. seen(row): each older message looked back over, for its source's own use."""
    waiting = dict(state.get('unnamed') or {})
    new = []
    for e in events:
        chat = e['metadata'].get('chat_id')
        if chat and rank(e['metadata'].get('chat_name')) < NAMED and rank(names.get(chat)) < NAMED and chat not in waiting:
            waiting[chat] = -1
            new.append(chat)
    new += [c for c in _look_back(store, account, state, seen) if c not in waiting]
    waiting = {**dict.fromkeys(new, -1), **waiting}
    due = list(waiting) if state.get('names_day') != day else new
    known = {c: n for c, n in names.items() if c in waiting and rank(n) == NAMED}
    asked = [c for c in due if c not in known]
    if asked:
        known.update({c: n for c, n in ask(asked).items() if c in waiting and rank(n) >= PARTLY})
    state['names_day'] = day
    labels, renamed = {}, 0
    with store.connect() as db:
        for chat in {*due, *(e['metadata'].get('chat_id') for e in events)} & waiting.keys() - known.keys():
            if chat.endswith('@g.us') or chat.startswith(('g:', '-')):
                labels[chat] = members_label(db, store, account, chat, service)
    for chat in due:
        if chat in labels and labels[chat][1] > waiting[chat]:
            renamed += store.rename_chat(account['id'], chat, labels[chat][0])
            waiting[chat] = labels[chat][1]
    for chat, name in known.items():
        if rank(name) == NAMED or waiting[chat] < 1:
            renamed += store.rename_chat(account['id'], chat, name)
        waiting[chat] = 1
        if rank(name) == NAMED:
            waiting.pop(chat)
    known = {**{c: n for c, (n, _) in labels.items()}, **known}
    for e in events:
        found = named(e['title'], e['metadata'], known.get(e['metadata'].get('chat_id')))
        if found:
            e['title'], e['metadata'] = found
    state['unnamed'] = dict(list(waiting.items())[:WAITING])
    if renamed:
        LOG.info('chat names service=%s messages=%d unnamed_chats=%d', service, renamed, len(waiting))


def _look_back(store, account, state, seen):
    """The chats without a name among the next LOOK older message ids, once over all there are."""
    top = state.get('names_back')
    if top == 0:
        return []
    with store.connect() as db:
        if top is None:
            top = db.execute('SELECT coalesce(max(id),0) FROM events').fetchone()[0]
        rows = db.execute(BACK, (max(0, top - LOOK), top, account['id'], json.dumps(KINDS))).fetchall()
    found = {}
    for row in rows:
        meta = json.loads(row['metadata'])
        if rank(meta.get('chat_name')) < NAMED and meta.get('chat_id'):
            found[str(meta['chat_id'])] = None
        if seen:
            seen(row, meta)
    state['names_back'] = max(0, top - LOOK)
    return list(found)
