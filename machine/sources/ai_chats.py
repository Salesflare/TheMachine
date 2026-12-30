"""The owner's ordinary ChatGPT and Claude conversations, from the browser extension extension/ai-chats/ (docs/agents.md,
ChatGPT and Claude chats). Behind the flag `ai_chats`. It sends one whole conversation at a time, as the site gave it to its
own page; this keeps only what is newer than what it has, as the same private notes as coding chats (coding_chats.py)."""

import datetime as dt
import json

from machine import feature_flags
from machine.sources import coding_chat_reader as reader, coding_chats

SERVICES = {'chatgpt': 'chatgpt', 'claude': 'claude_ai'}  # the extension's word: the tool in coding_chats.CHAT_KINDS
BODY_MAX = 8 * 1024 * 1024
MESSAGES_MAX = 20_000
PIECE = 3000  # bytes of a message in one turn: a longer one goes on in the next turn, so nothing is cut
ROOM = coding_chats.NOTE_BYTES - 512
LATER = ('active', 'daily_limit', 'session_limit', 'pending_review', 'retry')  # the extension keeps it and sends it again


def pieces(text):
    while text:
        head = text.encode('utf-8')[:PIECE].decode('utf-8', 'ignore')
        if len(head) < len(text):
            at = max(head.rfind('\n'), head.rfind('. '), head.rfind(' '))
            head = head[:at + 1] if at > PIECE // 3 else head
        text = text[len(head):]
        if head.strip():
            yield head.strip()


def messages(chat, current):
    """[(place, time, role, text)] of a conversation, oldest first: a message's place is its time in milliseconds, always
    after the one before it. A message that isn't as expected refuses the whole conversation."""
    rows = chat.get('messages')
    if not isinstance(rows, list) or not 0 < len(rows) <= MESSAGES_MAX:
        raise ValueError('coding_chat_record')
    out, place = [], 0
    for row in rows:
        if not isinstance(row, list) or len(row) != 3 or row[1] not in ('owner', 'ai') or not isinstance(row[2], str):
            raise ValueError('coding_chat_record')
        at = reader.stamp(row[0])
        if not at:
            raise ValueError('coding_chat_record')
        at = min(at.astimezone(dt.timezone.utc), current)
        place = max(place + 1, int(at.timestamp() * 1000))
        out.append((place, at, row[1], row[2]))
    return out


def notes(rows):
    """The new messages in note-sized groups, in order."""
    group, size, last = [], 0, 0
    for place, at, role, text in rows:
        for n, piece in enumerate(pieces(reader.plain(reader.scrub(text)))):
            place = last = max(last + 1, place + n)
            cost = len(piece.encode('utf-8')) + 16
            if group and (size + cost > ROOM or len(group) >= reader.TURNS_MAX):
                yield group
                group, size = [], 0
            group.append([place, at.isoformat(), role, piece])
            size += cost
    if group:
        yield group


def take(store, config, service, chat, current):
    """Keep what is new of one conversation. 'stored', 'nothing', 'erased', 'off', or 'later' when the extension should send
    it again: the owner is still talking, or a limit of coding_chats.intake."""
    tool = SERVICES.get(service)
    sid = chat.get('id') if isinstance(chat, dict) else None
    if not tool or not isinstance(sid, str) or not reader.SESSION_ID.fullmatch(sid) or not isinstance(chat.get('title'), str):
        raise ValueError('coding_chat_record')
    if not coding_chats.enabled(config, tool):
        return 'off'
    sid = sid.lower()
    current = current.astimezone(dt.timezone.utc)
    rows = messages(chat, current)
    if rows[-1][1] > current - dt.timedelta(seconds=reader.QUIET):
        return 'later'
    account, start, stored = 'coding-' + tool, min(r[1] for r in rows).isoformat(), False
    held = coding_chats.received(store, tool, sid)
    groups = list(notes(r for r in rows if r[0] > held))
    for n, turns in enumerate(groups):
        record = {'version': reader.VERSION, 'tool': tool, 'session_id': sid, 'position': turns[-1][0], 'base_position': held,
                  'start': start, 'last': max(t[1] for t in turns), 'title': chat['title'][:reader.TURN_MAX], 'project': '',
                  'turns': turns, 'complete': True,
                  # the site gave only its newest messages, and none of what is here already
                  'shortened': chat.get('partial') is True and n == 0 and rows[0][0] > held}
        outcome = coding_chats.intake(store, config, json.dumps(record, ensure_ascii=False).encode('utf-8'), current,
                                      scan={}, previous=store.checkpoint(account), more=n + 1 < len(groups))
        if outcome in LATER:
            return 'later'
        if outcome in ('erased', 'off'):
            return outcome
        stored = stored or outcome == 'stored'
        held = turns[-1][0]
    return 'stored' if stored else 'nothing'


def gone(store, service, sid):
    """The owner deleted this conversation on the site: all its notes go, and it never comes in again."""
    tool = SERVICES.get(service)
    if not tool or not isinstance(sid, str) or not reader.SESSION_ID.fullmatch(sid):
        raise ValueError('coding_chat_record')
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        return store.exclude_sources(db, 'coding-' + tool, [sid.lower()])


def answer(app, request, current):
    """One request of the paired extension: {'op': 'chat'|'gone'|'forget'|'older', 'service', ...}."""
    op, service = request.get('op'), request.get('service')
    if service not in SERVICES:
        raise ValueError('coding_chat_record')
    if op == 'chat':
        return {'outcome': take(app.store, app.config, service, request.get('chat'), current)}
    if op == 'gone':
        return {'removed': gone(app.store, service, request.get('id'))}
    if op == 'older':  # may the extension open older chats? After Delete what was read, those stay out (coding_chats.erased)
        tool = SERVICES[service]
        state = coding_chats.checkpoint_state(app.store.checkpoint('coding-' + tool))
        return {'on': coding_chats.enabled(app.config, tool) and feature_flags.on(app.config, 'ai_chats_older'),
                'cleared': bool(state.get('cleared_at'))}
    if op == 'forget':
        return {'removed': app.store.clear_coding_chats('coding-' + SERVICES[service])}
    raise ValueError('coding_chat_record')
