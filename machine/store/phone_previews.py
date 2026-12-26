"""Temporary conversation previews, read from the original Android evidence. No new stored copies."""
import datetime as dt
import json
import re

from machine import abilities
from machine.graph import core as graph
from machine.services import PHONE_READ_KINDS, android_apps
from machine.sources.android import android_app_shown
from machine.sources.exclusions import account_names
from machine.text import shown_body
from machine.timeutil import now

NOTE = 'android.notification'
PACKAGES = android_apps()
ROLLUP = re.compile(r'^\d+ new messages?:\s*', re.I)
SEPARATOR = re.compile(r'\s+[-–—]\s+')
MAX_NOTES = 80
MAX_CHATS = 500
SKEW = dt.timedelta(minutes=10)
# +account_id and +kind: by the conversation's own index, never by reading the account
NATIVE_SQL = (
    "SELECT id,account_id,kind,occurred_at,metadata,body FROM events WHERE +account_id=? AND +kind=? "
    "AND deleted=0 AND json_extract(metadata,'$.conversation_id')=? ORDER BY occurred_at DESC,id DESC LIMIT 40",
    "SELECT id,account_id,kind,occurred_at,metadata,body FROM events WHERE +account_id=? AND +kind=? "
    "AND deleted=0 AND json_extract(metadata,'$.chat_id')=? ORDER BY occurred_at DESC,id DESC LIMIT 40",
)


def meta(row):
    m = row['metadata']
    return m if isinstance(m, dict) else json.loads(m or '{}')


def unpack(note):
    """A named message preview. Feed rows store 'title - body' together; snapshots keep the two apart."""
    m = meta(note)
    if m.get('security_code_omitted') or m.get('is_ongoing'):
        return '', []
    body = note['body'] or ''
    line = m.get('account_line')
    if line and body.endswith('\n' + line):
        body = body[:-len(line)-1]
    title = note['title'] or ''
    raw = body if m.get('transport') in ('existing_openclaw_feed', 'machine_app') or ROLLUP.match(body) else ' - '.join(filter(None, (title, body)))
    raw = raw.strip()
    prefix, *content = SEPARATOR.split(raw, maxsplit=1)
    if content and fold(prefix) == fold(android_app_shown(m.get('package_name'), m.get('app_name'))) and ROLLUP.match(content[0]):
        raw = content[0]
    if not ROLLUP.match(raw) and m.get('category') != 'msg':
        return '', []
    raw = ROLLUP.sub('', raw, count=1)
    name, *rest = SEPARATOR.split(raw, maxsplit=1)
    if not rest or not 0 < len(name) <= 200 or '\n' in name:
        return '', []
    parts = []
    for text in rest[0].splitlines()[:20]:
        other, *said = SEPARATOR.split(text.strip(), maxsplit=1)
        if said:
            if fold(other) == fold(name):
                text = said[0]
            elif same_name(other, other):
                break  # the rest of a summary might be another person or group
        text = shown_body(text.strip())[0]
        if text:
            parts.append(text)
    return name.strip(), parts


def candidates(accounts, note):
    """Only account metadata routes wakes. An exact account line narrows the list; an opaque line doesn't."""
    m = meta(note)
    services = PACKAGES.get(m.get('package_name'), ())
    configured = [a for a in accounts if a.get('service') in services and a['service'] in PHONE_READ_KINDS
                  and not a.get('shared') and abilities.signals_on(a)]
    line = fold(m.get('account_line'))
    named = [a for a in configured if line in account_names(a)]
    return named or ([] if re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+', line) else configured)


def wake_accounts(accounts, note):
    m = meta(note)
    if m.get('is_active') is False or m.get('security_code_omitted') or m.get('is_ongoing'):
        return ()
    # The old feed has no category. Its English message rollup is still distinguishable from general app alerts.
    if m.get('category') not in ('msg', None, '') or m.get('category') != 'msg' and not unpack(note)[1]:
        return ()
    return tuple(a['id'] for a in candidates(accounts, note))


def fold(text):
    return ' '.join(str(text or '').casefold().split())


def notes(db, accounts, start):
    phones = [a['id'] for a in accounts if a.get('service') == 'android' and not a.get('shared') and abilities.signals_on(a)]
    if not phones:
        return []
    return db.execute("SELECT id,title,body,metadata,occurred_at,account_id,kind FROM events WHERE kind='android.notification' "
                      "AND deleted=0 AND account_id IN (SELECT value FROM json_each(?)) "
                      "AND (occurred_at>=? OR ingested_at>=?) ORDER BY ingested_at DESC,id DESC LIMIT ?",
                      (json.dumps(phones), start, start, MAX_NOTES)).fetchall()


def same_name(a, b):
    return graph.name_match(graph.name_words(a), graph.name_words(b)) == 'same'


def note_time(note):
    m = meta(note)
    if m.get('is_active') and isinstance(posted := m.get('last_notification_event_ms'), int):
        return dt.datetime.fromtimestamp(posted / 1000, dt.timezone.utc).isoformat()
    return note['occurred_at']


def resolve(db, accounts, note, name):
    """One possible conversation or nothing. Never project a member's name onto a group."""
    scope = candidates(accounts, note)
    if not scope or not name:
        return None
    rows = db.execute(
        "SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE id IN ("
        "SELECT max(id) FROM events WHERE deleted=0 AND account_id IN (SELECT value FROM json_each(?)) "
        "AND kind IN (SELECT value FROM json_each(?)) "
        "GROUP BY account_id,kind,coalesce(json_extract(metadata,'$.conversation_id'),json_extract(metadata,'$.chat_id')) LIMIT ?)",
        (json.dumps([a['id'] for a in scope]), json.dumps([PHONE_READ_KINDS[a['service']] for a in scope]), MAX_CHATS + 1)
    ).fetchall()
    if len(rows) > MAX_CHATS:
        return None
    found = []
    for row in rows:
        m = meta(row)
        group = bool(m.get('group') or m.get('chat_kind') not in (None, 'oneOnOne', 'private'))
        label = m.get('chat_name')
        if not label or not (m.get('conversation_id') or m.get('chat_id')):
            continue
        if fold(name) == fold(label) if group else same_name(name, label):
            found.append((row, group, label))
            if len(found) > 1:
                return None
    return found[0] if found else None


def same_chat(a, b):
    if (a['account_id'], a['kind']) != (b['account_id'], b['kind']):
        return False
    x, y = (meta(row) for row in (a, b))
    key = 'chat_id' if a['kind'] == 'teams.message' else 'conversation_id'
    return bool(x.get(key) and x[key] == y.get(key))


def parts_of(group, name, parts):
    """A named group must also name the sender. A direct chat's other person is already known."""
    for text in parts:
        sender, sep, body = text.partition(': ')
        if group:
            if sep and body and same_name(sender, sender):
                yield sender, body
        else:
            yield name, text


def echo(native, note, sender, preview):
    m = meta(native)
    if m.get('from_me') or not same_name(sender, m.get('sender_display') or m.get('from') or m.get('chat_name')):
        return False
    if abs(dt.datetime.fromisoformat(native['occurred_at']) - dt.datetime.fromisoformat(note_time(note))) > SKEW:
        return False
    said = fold(native['body'])
    text = fold(preview)
    head = text.rstrip('.…').rstrip()
    return text == said and len(text) >= 4 or len(head) >= 16 and text.endswith(('…', '...')) and said.startswith(head)


def joined(native, note, pieces):
    """{index of a piece: (its message, the pieces it took)} for one message an app's notification shows over several
    lines ("Hi Sam,", then the start of the next paragraph): together they are that message, or how it starts."""
    found, start = {}, 0
    while start < len(pieces):
        for end in range(len(pieces), start + 1, -1):
            run = pieces[start:end]
            if any(not same_name(run[0][0], sender) for sender, _ in run):
                continue
            match = next((r for r in native if echo(r, note, run[0][0], ' '.join(body for _, body in run))), None)
            if match:
                found.update((i, match) for i in range(start, end))
                start = end - 1
                break
        start += 1
    return found


def current_notes(db, accounts):
    return notes(db, accounts, (dt.datetime.fromisoformat(now()) - dt.timedelta(hours=12)).isoformat())


def thread(db, accounts, anchor):
    """Previews newer than the native thread's tip, plus native IDs replacing those previews."""
    teams = anchor['kind'] == 'teams.message'
    identifier = meta(anchor).get('chat_id' if teams else 'conversation_id')
    if not identifier:
        return [], {}
    recent = current_notes(db, accounts)
    if not recent:
        return [], {}
    native = db.execute(NATIVE_SQL[teams], (anchor['account_id'], anchor['kind'], identifier)).fetchall()
    if not native:
        return [], {}
    previews, matches, checked, last = [], {}, {}, {}
    for note in sorted(recent, key=note_time, reverse=True):
        at = note_time(note)
        name, parts = unpack(note)
        if not parts:
            continue
        scope = tuple(a['id'] for a in candidates(accounts, note))
        label = meta(anchor).get('chat_name')
        if anchor['account_id'] not in scope or not (fold(name) == fold(label) or same_name(name, label)):
            continue
        cache_key = scope, name
        if cache_key not in checked:
            checked[cache_key] = resolve(db, accounts, note, name)
        resolved = checked[cache_key]
        if not resolved or not same_chat(anchor, resolved[0]):
            continue
        _, group, label = resolved
        pieces = list(parts_of(group, label, parts))
        whole = joined(native, note, pieces)
        for match in {r['id']: r for r in whole.values()}.values():
            matches.setdefault(match['id'], []).append(note['id'])
        available = [r for r in native if r['id'] not in {m['id'] for m in whole.values()}]
        for sender, body in reversed([piece for i, piece in enumerate(pieces) if i not in whole]):
            match = next((r for r in available if echo(r, note, sender, body)), None)
            if match:
                matches.setdefault(match['id'], []).append(note['id'])
                available.remove(match)
            elif at > native[0]['occurred_at'] and len(previews) < 20:
                part = fold(sender), fold(body)
                prior = last.get(part)
                if prior and prior['phone'] != note['id'] and dt.datetime.fromisoformat(prior['occurred_at']) - dt.datetime.fromisoformat(at) <= SKEW:
                    prior.setdefault('phone_match', []).append(note['id'])
                    continue
                item = {'phone': note['id'], 'from': sender, 'chat': label, 'body': body, 'occurred_at': at}
                last[part] = item
                previews.append(item)
    return previews[::-1], matches


def card_echo(db, accounts, rows, requested):
    """If a review only re-suggests copies of evidence on one to-do, keep that evidence without a new proposal."""
    kinds = set(PHONE_READ_KINDS.values()) - {'intercom.conversation'}
    if not rows or any(r['kind'] not in kinds | {NOTE} for r in rows):
        return None
    possible = None
    for row in rows:
        row = db.execute('SELECT * FROM events WHERE id=? AND deleted=0', (row['id'],)).fetchone()
        if row['kind'] == NOTE:
            name, parts = unpack(row)
            resolved = resolve(db, accounts, row, name) if parts else None
            if not resolved:
                return None
            anchor, group, label = resolved
            _, matches = thread(db, accounts, anchor)
            ids = [i for i, copies in matches.items() if row['id'] in copies]
            # A rollup can still contain another message the direct connection hasn't brought in. Lines of one
            # message count once.
            pieces = list(parts_of(group, label, parts))
            native = db.execute('SELECT * FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),)).fetchall()
            whole = joined(native, row, pieces)
            if len(ids) != len(pieces) - len(whole) + len({r['id'] for r in whole.values()}):
                return None
        else:
            _, matches = thread(db, accounts, row)
            ids = matches.get(row['id'], [])
        if not ids:
            return None
        # An explicit target, if supplied by the reviewer, must be the same to-do. Existing status stays untouched.
        matching = db.execute("SELECT suggestion_id FROM ref_suggestion_events "
                              "WHERE ref IN (SELECT value FROM json_each(?)) AND (? IS NULL OR suggestion_id=?) "
                              "GROUP BY suggestion_id HAVING count(*)>=? LIMIT 3",
                              (json.dumps(ids), requested, requested, len(ids) if row['kind'] == NOTE else 1)).fetchall()
        found = {r[0] for r in matching}
        possible = found if possible is None else possible & found
        if not possible:
            return None
    return next(iter(possible)) if len(possible) == 1 else None
