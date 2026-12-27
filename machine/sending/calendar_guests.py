"""Who a to-do may invite to an event (machine/sending/calendar_writes.py): only someone the owner gave the address of, a person
of the to-do's own messages, or someone the owner named and the Graph knows as one person. An address that isn't certain is
asked of the owner, never guessed; the owner still sees every name and address before they approve."""
import datetime as dt
import json
import re
import sqlite3

from machine import mail_senders
from machine.readback import _plain
from machine.sending.calendar_writes import EMAIL

HEADERS = ('from', 'to', 'cc')
SPOKEN_MS = 10 * 60 * 1000   # what was said in Talk this long before a request made there


def wanted(value):
    """The addresses that calendar changes in a next action (or a list of them) invite."""
    items = value if isinstance(value, list) else [value]
    return [str(g).strip().lower() for i in items if isinstance(i, dict) and i.get('kind') == 'calendar' and isinstance(i.get('guests'), list) for g in i['guests']]


def _ms(stamp):
    return int(dt.datetime.fromisoformat(str(stamp).replace('Z', '+00:00')).timestamp() * 1000)


def said(db, suggestion_id, by_talk):
    """(what the owner typed about this to-do, what they said aloud): a request that came through Talk is in the voice model's words
    (its id starts with one of by_talk), so there only the lines of what the owner said count, for names and never for an address."""
    row = db.execute('SELECT owner_words,origin,created_at FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    asked = db.execute("SELECT id,feedback,created_at FROM decisions WHERE suggestion_id=? AND choice='other' AND source IN ('dashboard','telegram')", (suggestion_id,)).fetchall()
    typed, talked = [d['feedback'] for d in asked if not str(d['id']).startswith(by_talk)], [_ms(d['created_at']) for d in asked if str(d['id']).startswith(by_talk)]
    lines = lambda where, args: [r['text'] for r in db.execute("SELECT text FROM talk_lines WHERE role='user' AND " + where, args)]  # noqa: E731
    try:
        aloud = lines('suggestion_id=?', (suggestion_id,))
        if row and row['origin'] == 'owner' and row['owner_words']:
            made = _ms(row['created_at'])
            if lines('at BETWEEN ? AND ?', (made - SPOKEN_MS, made)):
                talked.append(made)
            else:
                typed.append(row['owner_words'])
        for at in talked:
            aloud += lines('at BETWEEN ? AND ?', (at - SPOKEN_MS, at))
    except sqlite3.OperationalError:   # no Talk here yet
        aloud, typed = [], typed + [row['owner_words'] or ''] if row and row['origin'] == 'owner' else typed
    return '\n'.join(filter(None, typed)), '\n'.join(filter(None, aloud))


def _on(db, event_ids):
    """({address: name} on the to-do's messages and meetings, the Graph's people on them)."""
    found = {}
    for (kept,) in db.execute('SELECT e.metadata FROM events e JOIN json_each(?) ids ON ids.value=e.id', (event_ids,)):
        m = json.loads(kept or '{}')
        people = [p for k in HEADERS for p in mail_senders.addresses(m.get(k))]
        people += [(str(a.get('displayName') or ''), str(a.get('email') or '').lower()) for a in [*(m.get('attendees') or ()), m.get('organizer')] if isinstance(a, dict) and not a.get('resource')]
        people.append(('', str(m.get('contact_email') or '').lower()))
        for name, address in people:
            if EMAIL.fullmatch(address) and not mail_senders.bulk(address) and not mail_senders.relay(address):
                found[address] = found.get(address) or name
    return found, {r[0] for r in db.execute("SELECT g.node_id FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id WHERE n.kind='person' AND g.direct=1 AND g.probable=0 "
                                             'AND g.event_id IN (SELECT value FROM json_each(?))', (event_ids,))}


def _named(db, node, words):
    """Whether the owner's words name this person: in full, or by a first name that only one person in the Graph has."""
    plain = lambda text: re.findall(r"[^\W_]+(?:['-][^\W_]+)*", _plain(text))  # noqa: E731
    name, words = plain(node['name']), ' %s ' % ' '.join(plain(words))
    if not name or '@' in node['name']:
        return False
    everyone = [plain(r[0]) for r in db.execute("SELECT name FROM graph_nodes WHERE kind='person'")]
    if len(name) > 1 and ' %s ' % ' '.join(name) in words:
        return everyone.count(name) == 1
    return f' {name[0]} ' in words and sum(x[:1] == name[:1] for x in everyone) == 1


def certain(db, event_ids, addresses, typed='', aloud=''):
    """{address: name, '' when nobody knows one}; ValueError for one the owner has to be asked about."""
    out, (there, people) = {}, _on(db, event_ids)
    given = {m[0].lower().rstrip('.') for m in EMAIL.finditer(typed)}
    for address in dict.fromkeys(addresses):
        nodes = db.execute("SELECT n.id,n.name FROM graph_identifiers i JOIN graph_nodes n ON n.id=i.node_id WHERE i.identifier=? AND n.kind='person'", ('email:' + address,)).fetchall()
        name = nodes[0]['name'] if len(nodes) == 1 and '@' not in nodes[0]['name'] else there.get(address) or ''
        name = ' '.join(name.replace('<', ' ').replace('>', ' ').split())[:80]
        out[address] = '' if '@' in name else name
        if address in given:
            continue
        others = {r[0][6:] for n in nodes for r in db.execute("SELECT identifier FROM graph_identifiers WHERE node_id=? AND identifier LIKE 'email:%'", (n['id'],))} - {address}
        if address in there:
            others &= set(there)
        elif len(nodes) != 1 or nodes[0]['id'] not in people and not _named(db, nodes[0], typed + '\n' + aloud):
            raise ValueError(f'{address[:80]} is no address the owner gave, and not one of this to-do’s people. Ask the owner for the address in this chat; never guess it. '
                             'Until then, offer the event without that guest and say so.')
        if others:
            raise ValueError(f'{name or address} has more than one address: {", ".join(sorted([address, *others])[:5])}. Ask the owner which one to invite; never pick one. '
                             'Until then, offer the event without that guest and say so.')
    return out
