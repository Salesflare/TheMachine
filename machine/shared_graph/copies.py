"""Match Timeline copies already visible to the owner."""
import collections
import json
import re

import timeutil
from machine.store import message_view
from machine.shared_graph.lines import event_key


def page(items, source, cursor, limit, now, most=100):
    from machine.graph.core import parse_time

    counts = collections.Counter(i['source'] for i in items)
    if source and source != 'all':
        wanted = {source} if isinstance(source, str) else set(source)
        items = [i for i in items if i['source'] in wanted]
    current = parse_time(now) if now else timeutil.clock()

    def when(i):
        try:
            return parse_time(i['at'])
        except (TypeError, ValueError):
            return current

    upcoming = sorted((i for i in items if when(i) > current), key=lambda i: (when(i), str(i['id'])))
    items = sorted((i for i in items if when(i) <= current), key=lambda i: (when(i), str(i['id'])), reverse=True)
    offset, limit = max(0, int(cursor or 0)), max(1, min(int(limit or 40), most))
    return {'items': items[offset:offset + limit], 'next': str(offset + limit) if len(items) > offset + limit else None,
            'upcoming': upcoming[:50] if not offset else [], 'sources': dict(counts), 'total': sum(counts.values())}


def thread_rows(body, thread_id, via):
    """A keyed message is its own row. Legacy threads without keys still open and read as before."""
    messages = body.get('messages') or [{}]
    keyed = any(m.get('ref') for m in messages)
    for idx, msg in enumerate(messages) if keyed else [(len(messages) - 1, messages[-1])]:
        origin = body.get('kind') or 'email'
        kind = {'intercom': 'intercom.conversation', 'chats': 'slack.message'}.get(origin, 'gmail.message')
        sender = message_view.sender_name(kind, {'from': msg.get('from')})
        if re.fullmatch(r'(?:[UW][A-Z0-9]{8,11}|[0-9]+)', sender):
            sender = ''
        text = str(msg.get('body') or '')
        if origin == 'intercom':
            text = next((line for line in text.splitlines() if line.strip()), '')
        yield {'id': thread_id, 'subject': body.get('subject'), 'at': msg.get('at') or body.get('at'), 'type': 'shared',
               'messages': 1 if keyed else len(messages), 'via': [via], 'kind': origin,
               'from': sender, 'preview': ' '.join(text.split())[:200],
               **({'message': idx, 'ref': msg.get('ref')} if keyed else {})}


def named(db, rows):
    addresses = message_view.bare_addresses(*(r.get('from') for r in rows))
    names = message_view.address_names(db, addresses)
    for row in rows:
        sender = row.get('from') or ''
        row['from'] = names.get(sender.lower()) or sender


def grouped(rows, local=None):
    """Keep one displayed copy per verified identity, adding each visible sharer to the representative."""
    out, by_ref = [], dict(local or {})
    for row in rows:
        ref = row.pop('ref', None)
        if ref and ref in by_ref:
            kept = by_ref[ref]
            kept['via'] = list(dict.fromkeys([*kept.get('via', ()), *row['via']]))
        else:
            out.append(row)
            if ref:
                by_ref[ref] = row
    return out


_identities, KEPT = {}, 50_000  # event id -> (mark, event_key), in this process: at most about 15 MB


def _identity(db, event_id, kind, stored, at, account, source_id):
    """event_key of a message, from its stored metadata, still sealed. Kept, so a busy person's Timeline opens only what
    is new or changed: the mark is of all it is made from."""
    mark = hash((kind, stored, at, source_id, account.get('team_id'), account.get('workspace_id')))
    kept = _identities.get(event_id)
    if not kept or kept[0] != mark:
        metadata = db.sealer.open_json_object(stored) if getattr(db, 'sealer', None) else json.loads(stored or '{}')
        kept = mark, event_key(kind, metadata, at, account, source_id)
        if len(_identities) >= KEPT:
            _identities.clear()
        _identities[event_id] = kept
    return kept[1]


def combine(db, items, accounts, section, fleet, team_view):
    """Deduplicate local messages first, then prefer them over shared copies in the same Work Fleet."""
    from machine.graph import core as graph
    from machine.shared_graph.core import keyed

    by_account = {a['id']: a for a in accounts}
    refs = {row['ref'] for row in (section or {}).get('rows', ()) if row.get('ref')}
    fleets = {f for f, _ in refs}
    work = {f: {c['id'] for c in fleet.graph_connections(f) if not c['personal'] and (c['company'] or c['on'])}
            for f in fleets}
    keys = {f: [k['key'] for k in fleet.graph_keys(f).values()] for f in fleets}
    signals = {i['id']: i for i in items if i['type'] == 'event' and i['kind'] in graph.MESSAGE_KINDS}
    seen, remove, local = {}, set(), {}
    if signals:
        sql = ('SELECT id,kind,account_id,source_id,occurred_at,metadata,side FROM events WHERE id IN '
               '(SELECT value FROM json_each(?)) ORDER BY id DESC')
        stored = db.cursor()
        stored.row_factory = None  # as stored: a message is opened once, not on every page of every Timeline it is on
        for event_id, kind, account_id, source_id, at, metadata, row_side in stored.execute(sql, (json.dumps(list(signals)),)):
            account = by_account.get(account_id)
            if account is None:
                continue
            try:
                identity = _identity(db, event_id, kind, metadata, at, account, source_id)
            except (AttributeError, TypeError, ValueError):
                continue
            if not identity:
                continue
            side = 'personal' if row_side == 'personal' else graph.account_side(account) or row_side
            group = side, account.get('boundary'), identity
            item = signals[event_id]
            kept = seen.setdefault(group, item)
            if item is not kept:
                remove.add(item['id'])
            if team_view and side != 'personal' and row_side != 'personal':
                for f in fleets:
                    if account_id in work[f]:
                        local.update((ref, kept) for k in keys[f] if (ref := (f, keyed(k, 'event|' + identity))) in refs)
    out = [i for i in items if i['type'] != 'event' or i['id'] not in remove]
    if team_view and section:
        out.extend(grouped([dict(i) for i in section['rows']], local))
    return out
