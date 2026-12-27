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


def changes(value, key):
    """The calendar changes in a next action (or a list of them) that name people under this key (guests or remove_guests)."""
    items = value if isinstance(value, list) else [value]
    return [i for i in items if isinstance(i, dict) and i.get('kind') == 'calendar' and isinstance(i.get(key), list) and i[key]]


def _addresses(change, key):
    return [str(g).strip().lower() for g in change.get(key) or ()]


def _ms(stamp):
    return int(dt.datetime.fromisoformat(str(stamp).replace('Z', '+00:00')).timestamp() * 1000)


def said(db, suggestion_id, by_talk):
    """(what the owner typed about this to-do, what they said aloud): a request that came through Talk is in the voice model's words
    (its id starts with one of by_talk), so there only the lines of what the owner said count, for names and never for an address."""
    row = db.execute('SELECT owner_words,origin,created_at FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    asked = db.execute("SELECT id,feedback,created_at FROM decisions WHERE suggestion_id=? AND choice='other' AND source IN ('dashboard','telegram')", (suggestion_id,)).fetchall()
    typed, talked = [d['feedback'] for d in asked if not str(d['id']).startswith(by_talk)], [_ms(d['created_at']) for d in asked if str(d['id']).startswith(by_talk)]
    between = lambda a, b: [r['text'] for r in db.execute("SELECT text FROM talk_lines WHERE role='user' AND at BETWEEN ? AND ?", (a, b))]  # noqa: E731
    try:
        aloud = [r['text'] for r in db.execute("SELECT text FROM talk_lines WHERE role='user' AND suggestion_id=?", (suggestion_id,))]
        if row and row['origin'] == 'owner' and row['owner_words']:
            made = _ms(row['created_at'])
            if between(made - SPOKEN_MS, made):
                talked.append(made)
            else:
                typed.append(row['owner_words'])
        for at in talked:
            aloud += between(at - SPOKEN_MS, at)
    except sqlite3.OperationalError:   # no Talk here yet
        aloud, typed = [], typed + [row['owner_words'] or ''] if row and row['origin'] == 'owner' else typed
    return '\n'.join(filter(None, typed)), '\n'.join(filter(None, aloud))


def _on(db, event_ids):
    """({address: names} on the to-do's messages and meetings, the Graph's people on them)."""
    found = {}
    for (kept,) in db.execute('SELECT e.metadata FROM events e JOIN json_each(?) ids ON ids.value=e.id', (event_ids,)):
        m = json.loads(kept or '{}')
        people = [p for k in HEADERS for p in mail_senders.addresses(m.get(k))]
        people += [(str(a.get('displayName') or ''), str(a.get('email') or '').lower()) for a in [*(m.get('attendees') or ()), m.get('organizer')] if isinstance(a, dict) and not a.get('resource')]
        people.append(('', str(m.get('contact_email') or '').lower()))
        for name, address in people:
            if EMAIL.fullmatch(address) and not mail_senders.bulk(address) and not mail_senders.relay(address):
                found.setdefault(address, []).extend([name] if name else [])
    return found, {r[0] for r in db.execute("SELECT g.node_id FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id WHERE n.kind='person' AND g.direct=1 AND g.probable=0 "
                                             'AND g.event_id IN (SELECT value FROM json_each(?))', (event_ids,))}


def _words(name):
    return re.findall(r"[^\W_]+(?:['-][^\W_]+)*", _plain(name)) if '@' not in str(name) else []


def _named(db, node, words):
    """Whether the owner's words name this person: in full, or by a first name that only one person in the Graph has."""
    name, words = _words(node['name']), ' %s ' % ' '.join(_words(words.replace('@', ' ')))
    if not name:
        return False
    everyone = [_words(r[0]) for r in db.execute("SELECT name FROM graph_nodes WHERE kind='person'")]
    if len(name) > 1 and ' %s ' % ' '.join(name) in words:
        return everyone.count(name) == 1
    return f' {name[0]} ' in words and sum(x[:1] == name[:1] for x in everyone) == 1


def _person(db, address):
    return db.execute("SELECT n.id,n.name FROM graph_identifiers i JOIN graph_nodes n ON n.id=i.node_id WHERE i.identifier=? AND n.kind='person'", ('email:' + address,)).fetchall()


def _namesakes(db, address, name, people):
    """The other addresses among these people ({address: names}) that go by a name this one goes by."""
    known = lambda a: {' '.join(_words(n)) for n in (*people.get(a, ()), *(r['name'] for r in _person(db, a)))} - {''}  # noqa: E731
    mine = known(address) | ({' '.join(_words(name))} - {''})
    return {a for a in people if a != address and mine & known(a)}


def _ask_which(name, addresses, verb):
    return ValueError(f'{name} has more than one address: {", ".join(sorted(addresses)[:5])}. Ask the owner which one to {verb}; never pick one. '
                      f'Until then, {"offer the event without that guest" if verb == "invite" else "take nobody of that name off"} and say so.')


def certain(db, event_ids, addresses, typed='', aloud='', guests=()):
    """{address: name, '' when nobody knows one}; ValueError for one the owner has to be asked about. guests: who is on the event
    already, as [{email, name}]."""
    out, (there, people) = {}, _on(db, event_ids)
    given = {m[0].lower().rstrip('.') for m in EMAIL.finditer(typed)}
    around = {a: list(names) for a, names in there.items()}
    for g in guests:
        around.setdefault(g['email'], []).append(g['name'])
    for address in dict.fromkeys(addresses):
        nodes = _person(db, address)
        name = nodes[0]['name'] if len(nodes) == 1 and '@' not in nodes[0]['name'] else next(iter(there.get(address) or ()), '')
        name = ' '.join(name.replace('<', ' ').replace('>', ' ').split())[:80]
        out[address] = '' if '@' in name else name
        if address in given:
            continue
        others = {r[0][6:] for n in nodes for r in db.execute("SELECT identifier FROM graph_identifiers WHERE node_id=? AND identifier LIKE 'email:%'", (n['id'],))} - {address}
        if address in there:
            others &= set(around)
        elif len(nodes) != 1 or nodes[0]['id'] not in people and not _named(db, nodes[0], typed + '\n' + aloud):
            raise ValueError(f'{address[:80]} is no address the owner gave, and not one of this to-do’s people. Ask the owner for the address in this chat; never guess it. '
                             'Until then, offer the event without that guest and say so.')
        if others := others | _namesakes(db, address, name, around):
            raise _ask_which(name or address, [address, *others], 'invite')
    return out


def _there(db, change):
    """Refuses a new event that is on that calendar already with some of its guests, in words that give the event to add the others to."""
    from machine.sources import calendar  # noqa: PLC0415 - it imports this package
    try:
        start, end = (_ms(change[k]) for k in ('start', 'end'))
    except (KeyError, ValueError):   # all day, or not a time: validate says so; the calendar itself is looked at before it is written
        return
    title, asked = ' '.join(str(change.get('title') or '').split()), set(_addresses(change, 'guests'))
    for row in db.execute("SELECT id,title,metadata FROM events WHERE account_id=? AND kind='calendar.event' AND deleted=0", (str(change.get('calendar')),)):
        if row['title'] != title:
            continue
        m = json.loads(row['metadata'])
        first, last, all_day = calendar.calendar_edit_times(m)
        on = asked & {p['email'] for p in calendar.event_guests(m)}
        if all_day or not on or not first or not last or (_ms(first), _ms(last)) != (start, end):
            continue
        if not (m.get('organizer') or {}).get('self'):
            raise ValueError(f'That event is there already (events id {row["id"]}), with {", ".join(sorted(on))}; someone else organizes it. Offer no second one: tell the owner to ask its organizer.')
        raise ValueError(f'That event is there already (events id {row["id"]}), with {", ".join(sorted(on))}. Offer no second one; '
                         + (f"offer to add the others to it: op 'update', event {row['id']}, guests {json.dumps(sorted(asked - on))}, and say it exists." if asked - on else 'tell the owner everyone is invited already.'))


def check(db, suggestion_id, event_ids, value, events, mine, by_talk, own=''):
    """The guests a to-do's calendar changes may invite, {address: name}, for calendar_writes.validate; {} when they name nobody.
    ValueError when the owner has to be asked first: an address that isn't certain, two of one name, or an event that is there already.
    own: what the owner typed in their own chat."""
    invites, removals = changes(value, 'guests'), changes(value, 'remove_guests')
    if not invites and not removals:
        return {}
    typed, aloud = said(db, suggestion_id, by_talk)
    typed, names = '\n'.join(filter(None, (typed, own))), dict.fromkeys(mine, '')
    given = {m[0].lower().rstrip('.') for m in EMAIL.finditer(typed)}
    on = lambda change: (events.get(change['event']) or {}).get('people') or () if isinstance(change.get('event'), int) else ()  # noqa: E731
    for change in invites:
        already = {p['email'] for p in on(change)}
        names |= certain(db, event_ids, [g for g in _addresses(change, 'guests') if g not in names and g not in already], typed, aloud, on(change))
        if change.get('op', 'create') == 'create':
            _there(db, change)
    for change in removals:
        people = {p['email']: [p['name']] for p in on(change)}
        for address in _addresses(change, 'remove_guests'):
            if address in people and address not in given and (others := _namesakes(db, address, '', people)):
                raise _ask_which(people[address][0] or address, [address, *others], 'take off')
    return names
