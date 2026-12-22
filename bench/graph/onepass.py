"""Version 1, "one pass": today's full build with the same rules and the same walk over all rows, but no work done twice.

- A history row is opened once. Today each one is parsed, opened, parsed, written out again as text, parsed for the
  first look (who the owner wrote to) and parsed a third time in the main loop.
- What a mail's passes read is kept with its repeated values shared (the same From line is one string), the rest goes.
- Questions about one address or one header (is it a system's, a room, what address does it name) are answered once.

install() puts it in place of today's functions for this process: product code is untouched on this branch."""
import base64
import functools
import gc
import json
import os
import re
import sys

import compact
import graph
import mail_senders
import message_seal
import verified_sender
from machine import people_names
from machine.graph import identities
from machine.store import graph_history

# What the passes read of a mail (identities.py read_identities, graph.py _touches, mail_senders.py, graph_joins.py see)
MAIL = ('from', 'to', 'cc', 'labels', 'message-id', 'list_unsubscribe', 'list_id', 'precedence', 'auto_submitted', 'in-reply-to',
        'reply-to', verified_sender.KEY, 'crm_account', *identities.LATER)


def swap(old, new):
    """Every module that imported `old` by name uses `new`."""
    for module in list(sys.modules.values()):
        names = getattr(module, '__dict__', None)
        for name in [k for k, v in names.items() if v is old] if names else ():
            setattr(module, name, new)


def opener(db):
    """metadata as stored -> its dict, opened once: None when it is no JSON, {} when it is no object (graph._metadata)."""
    sealer, loads, decode = getattr(db, 'sealer', None), json.loads, base64.b64decode
    marker = message_seal.SEALED_KEY

    def opened(text):
        if type(text) is not str:  # a value that was no JSON object, sealed whole
            text = sealer.open(text) if sealer else text
        try:
            m = loads(text)
        except (ValueError, TypeError):
            return None
        if not isinstance(m, dict):
            return {}
        hidden = m.pop(marker, None)
        if hidden is not None:
            m.update(loads(sealer._open(decode(hidden))))
        return m
    return opened


def stream(db, horizon):
    """(id, account, kind, at, dict) of the history rows a build counts, as graph_history.rows picks and orders them."""
    start = graph_history.since(db)
    if not start:
        return
    raw, opened, share = db.cursor(), opener(db), {}
    raw.row_factory = None
    same = share.setdefault
    for event_id, account, kind, at, text in raw.execute(graph_history.COLUMNS + 'occurred_at>=? ORDER BY occurred_at', (max(start, horizon),)):
        m = opened(text)
        if m is None:
            continue
        if kind == 'gmail.message':
            small = {}
            for k in MAIL:
                v = m.get(k)
                if v is not None:  # every reader takes None and a missing key alike
                    if type(v) is str:
                        v = same(v, v) if k != 'message-id' and k != 'thread_id' else v
                    elif k == 'labels' and type(v) is list and all(type(x) is str for x in v):
                        v = same(tuple(v), tuple(v))
                    small[k] = v
            m = [(tuple(small), tuple(small.values()))]  # as a dict only while it is read (_taken)
            m[0] = (same(m[0][0], m[0][0]), m[0][1])
        yield event_id, same(account, account), same(kind, kind), graph.parse_time(at), m


# An ordinary entry of a From, To or Cc line: Name <address>, or an address. No quotes, comments, groups, routes, escapes
# or odd spaces: those go to Python's own parser (email.utils.getaddresses), 10 to 20 times slower.
WORD = r'[^\s()<>@,:;\\"\[\]]+'
ENTRY = re.compile(rf"(?:({WORD}(?: {WORD})*) <([\w+'=-]+(?:\.[\w+'=-]+)*@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*)>|"
                   rf"([\w+'=-]+(?:\.[\w+'=-]+)*@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*))".replace(r'\w', 'A-Za-z0-9_'))


@functools.lru_cache(maxsize=65536)
def entry(text):
    found = ENTRY.fullmatch(text)
    return found and ((found[1], found[2].lower()) if found[1] is not None else ('', found[3].lower()))


def fast_addresses():
    slow, listed = mail_senders._addresses, mail_senders.recipients

    @functools.lru_cache(maxsize=16384)
    def parsed(text):
        out = [entry(one) for one in text.split(', ')]
        return tuple(out) if all(out) else slow(text)

    def addresses(value):
        if type(value) is str and '[' not in value:  # a header as it is: recipients() gives it back unchanged
            return list(parsed(value))
        return list(parsed(', '.join(listed(value))))
    return addresses


def signature_pairs(db, senders, best, known):
    """graph.signature_pairs, where every sender is compared with every WhatsApp name. graph.name_match needs the same
    first name, or one that begins with the other, both of two letters or more: the first two letters always agree, so
    only the names that share them are compared. The rest is today's."""
    phones, near, names = {}, {}, {}
    for identifier in known:
        if identifier.startswith('wa:') and identifier[3:].isdigit() and len(identifier) >= 12:
            phones.setdefault(identifier[-9:], []).append(identifier)
            names[identifier] = words = graph.name_words(best(identifier), identifier)
            if words and len(words[0]) >= 2:
                near.setdefault(words[0][:2], []).append(words)
    wanted = {}
    for identifier, mails in senders.items():
        words = graph.name_words(best(identifier), identifier)
        if words and any(graph.name_match(words, w) for w in near.get(words[0][:2], ())):
            wanted[identifier] = (words, [e for _, e in sorted(mails, reverse=True)[:graph.SIGNATURE_MAILS]])
    event_ids, bodies, pairs = sorted({e for _, ids in wanted.values() for e in ids}), {}, []
    for start in range(0, len(event_ids), 500):
        chunk = event_ids[start:start + 500]
        bodies.update({r[0]: r[1] for r in db.execute(f"SELECT id,body FROM events WHERE id IN ({','.join('?' * len(chunk))})", chunk)})
    for identifier, (words, ids) in sorted(wanted.items()):
        numbers = {re.sub(r'\D', '', p)[-9:] for e in ids for p in graph.PHONE.findall(graph.own_text(bodies.get(e))) if len(re.sub(r'\D', '', p)) >= 9}
        pairs += [(identifier, wa) for number in sorted(numbers) for wa in phones.get(number, ()) if graph.name_match(words, names[wa])]
    return pairs


PARTS = ('pairs', 'gc', 'header', 'known', 'once', 'compact')  # ONEPASS=header,known: only these (each one's own gain, parts.sh)


def install():
    parts = os.environ.get('ONEPASS', ','.join(PARTS)).split(',')
    if 'pairs' in parts:
        swap(graph.signature_pairs, signature_pairs)
    # The build's process keeps what it reads until it ends: looking for garbage among it finds nothing. No higher peak
    # (measured). Version "today" keeps the collector; profile_build.py --no-gc shows what it alone gives today's code.
    if 'gc' in parts:
        gc.disable()
    memo = functools.lru_cache(maxsize=65536)
    if 'header' in parts:
        swap(mail_senders.addresses, fast_addresses())
    if 'known' in parts:
        header = mail_senders.header_address
        known = memo(header)
        swap(header, lambda value: known(value) if type(value) is str else header(value))
        for f in (mail_senders.bulk, mail_senders.relay, people_names.room_like):
            swap(f, memo(f))
    if 'compact' in parts:
        compact.install(swap, MAIL, opener)
    if 'once' not in parts:
        return

    def rows(db, horizon):
        return stream(db, horizon)

    def history_rows(found, owner, opened):
        out = []
        for event_id, account, kind, at, m in found:
            now = dict(zip(*m[0])) if type(m) is list else m
            out.append((event_id, account, kind, at, m, mail_senders.unsubscribe_like(kind, now, owner), identities.sent_to(kind, now, owner)))
        return out
    # graph._build_in parses each row's time and passes graph._metadata as the opener: both take what is opened already
    swap(graph.parse_time, _time(graph.parse_time))
    swap(graph._metadata, _taken(graph._metadata))
    graph_history.rows = rows
    identities.history_rows = history_rows


def _time(inner):
    return lambda value: value if type(value) is not str and hasattr(value, 'tzinfo') and value.tzinfo else inner(value)


def _taken(inner):
    def taken(value):
        if type(value) is list:
            return dict(zip(*value.pop()))  # the main loop is its last reader: gone from the rows as it is read
        return value if type(value) is dict else inner(value)
    return taken
