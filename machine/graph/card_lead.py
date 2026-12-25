"""Who a to-do is about, one rule for its chip, its last-contact line, its area, its project and what Do it reads (about):

- its main source is the first of its events that is somebody's: a message a person wrote, or the meeting that raised it
  (its first event, or one whose guest the title names). A meeting of the owner's own team is nobody's, and one gives way
  to a message whose person or chat the title names: a call that only says when never leads "Confirm where to meet Sam".
  Someone the title names in full goes before anybody it doesn't name, whoever wrote last;
- it is about the people on that source, on the same thread or chat, whoever wrote the owner another message it rests on,
  and any other whose name is in the to-do. Someone only on a meeting counts by the title alone: "after your call with
  Ben" in the text is a time, not a person;
- everybody else is background: Do it still hears of them as that (graph.context_lines), nothing else names them.

By structure and names only: no word lists, nothing stored, so older to-dos follow it too. A person's page asks it for
every to-do around them, so a verdict is kept in memory until something it was made from changes (_judged).

Who comes first: the sender of its main source (its first event, the message the review says the matter is
about), so a colleague of theirs on copy, or a teammate closer to the owner from a meeting on it, never leads its
person chip over who asked (graph.card_people). A to-do about a meeting of the owner's own team (several colleagues,
nobody else) names none of them on its chip, and on a meeting with people from outside a colleague comes after them."""
import json
import re
import sqlite3
import unicodedata

from machine import folding, kinds, stamps
from machine.graph.core import MESSAGE_KINDS, PERSON_ID, addresses, relayed, resolve, thread_key
from machine.mail_senders import automated, bulk
from machine.people_names import address_shown, handle_shown
from machine.sources import phone_chats, phone_threads
from machine.timing import counted, phase

MEETINGS = kinds.of(family=kinds.MEETING)
EVIDENCE = 40  # of a to-do's events, the first this many are judged: one that keeps growing costs the same


def lead_identifiers(kind, m):
    """Who a message is from, as graph identifiers: whoever wrote it to the owner, or for the owner's own message whoever
    it went to. Others on it (cc, the rest of a thread or meeting) are not its sender."""
    m = relayed(kind, m)
    if kind == phone_chats.KIND:
        c = m.get(phone_chats.KEY) or {}
        names = [c['maybe'], c['chat']] if c.get('maybe') else [c.get('name') or '']  # one message can't tell which: the one the Graph has
        return [who for n in names if (who := phone_chats.identifier({**c, 'name': n}))]
    if kind in phone_threads.KINDS:
        return [who] if (who := phone_threads.person(kind, m)[0]) else []
    if kind == 'gmail.message' or (m.get('from') and '@' in str(m.get('from'))):
        own = 'SENT' in (m.get('labels') or ()) or m.get('from_me') is True
        return ['email:' + a for _, a in addresses(m.get('to'))] if own else ['email:' + a for _, a in addresses(m.get('from'))[:1]]
    if kind == 'slack.message' and m.get('user_id'):
        return ['slack:' + str(m['user_id'])]
    if kind == 'teams.message' and m.get('from_email') and m.get('from_me') is not True:
        return ['email:' + str(m['from_email']).lower()]
    prefix = 'wa:' if kind == 'whatsapp.message' else 'tg:' if kind == 'telegram.message' else None
    if prefix:
        sender = str(m.get('sender_id') or '') if m.get('from_me') is not True else ''
        chat = str(m.get('chat_id') or '')
        who = sender or (chat if not chat.endswith('@g.us') else '')
        return [prefix + who.split('@')[0]] if who else []
    return []


def card_lead(db, event_id, first=None):
    """The person a to-do's main source is from (lead_identifiers), as a graph node id, or None. first: that event's
    kind and metadata when the caller read them already (the to-do list reads all at once)."""
    row = first or db.execute('SELECT kind,metadata FROM events WHERE id=?', (event_id,)).fetchone()
    if not row:
        return None
    try:
        m = row['metadata'] if isinstance(row['metadata'], dict) else json.loads(row['metadata'] or '{}')
    except ValueError:
        return None
    for identifier in lead_identifiers(row['kind'], m if isinstance(m, dict) else {}):
        node = resolve(db, identifier)
        if node and node['kind'] == 'person':
            return node['id']
    return None


def evidence(db, ids):
    """{event id: {'kind', 'metadata': opened, a phone chat read (phone_chats.KEY)}} for these events, in one read."""
    found = {}
    try:
        rows = db.execute("SELECT id,kind,metadata,CASE WHEN kind=? THEN title END title,CASE WHEN kind=? THEN body END body FROM events "
                          "WHERE id IN (SELECT value FROM json_each(?))", (phone_chats.KIND, phone_chats.KIND, json.dumps(sorted(set(ids)))))
        for r in rows:
            try:
                m = json.loads(r['metadata'] or '{}')
            except ValueError:
                m = {}
            found[r['id']] = {'kind': r['kind'], 'metadata': phone_chats.read(r['kind'], m if isinstance(m, dict) else {}, r['title'], r['body'])}
    except sqlite3.OperationalError:
        pass  # a bare graph without the events table
    return found


def chat_name(row):
    """The name of the chat a phone notification is from, or None."""
    return ((row or {}).get('metadata') or {}).get(phone_chats.KEY, {}).get('chat')


class _Seen:
    """What about() asks again and again for the same names, texts and senders, worked out once for the to-dos judged in one go."""

    def __init__(self, db, nodes=None):
        self.db, self.words, self.nodes, self.colleagues = db, {}, {} if nodes is None else nodes, {}
        self.asked = set()  # the identifiers node() was asked for

    def plain(self, value):
        """The words of a name or text without accents, as _named compares them."""
        found = self.words.get(value)
        if found is None:
            found = self.words[value] = re.findall(r'\w+', folding.ACCENTS.sub('', unicodedata.normalize('NFKD', str(value or ''))))
        return found

    def said(self, value):
        """The same as one line to look a name up in."""
        return f" {' '.join(self.plain(value))} "

    def node(self, identifier):
        """The id of the node this identifier is (resolve), or None."""
        self.asked.add(identifier)
        if identifier not in self.nodes:
            found = resolve(self.db, identifier)
            self.nodes[identifier] = found and found['id']
        return self.nodes[identifier]

    def colleague(self, row):
        if row['id'] not in self.colleagues:
            self.colleagues[row['id']] = colleague(row)
        return self.colleagues[row['id']]


def _wrote(seen, row):
    """Whether a person wrote this message to the owner, or the owner to them, also while the Graph has nobody for it. A
    Slack id the Graph doesn't know is the owner's own, or a bot's."""
    kind, m = row['kind'], row['metadata']
    if m.get('bot_id') or m.get('subtype') == 'bot_message' or automated(m):
        return False
    return bool(chat_name(row)) or any(bool(seen.node(i)) if i.startswith('slack:') else not (i.startswith('email:') and bulk(i[6:]))
                                       for i in lead_identifiers(kind, m))


def _writers(seen, row, there):
    """Who wrote this message to the owner, of the people on it (there): nobody for a meeting, a notice or their own."""
    m = row['metadata']
    if (row['kind'] not in (*MESSAGE_KINDS, phone_chats.KIND) or m.get('from_me') is True or 'SENT' in (m.get('labels') or ())
            or not m.get(phone_chats.KEY, {}).get('said', True) or not _wrote(seen, row)):
        return set()
    found = {n for i in lead_identifiers(row['kind'], m) if (n := seen.node(i))}
    return found or (set(there) if len(there) == 1 else set())  # a kind whose message names its sender only in the Graph


def _thread(row):
    """What makes two messages one conversation: their thread or chat, a phone notification's by its app and chat name."""
    chat = row['metadata'].get(phone_chats.KEY)
    return (chat['app'], phone_chats.fold(chat['chat'])) if chat else thread_key(row['kind'], row['metadata'])[0]


def _named(name, text, first_too, seen=None):
    """Whether a text has this name as written: whole, or (first_too) by its first name alone."""
    seen = seen or _Seen(None)
    said, own = seen.said(text), seen.plain(name)
    return bool(own) and (f" {' '.join(own)} " in said or first_too and len(own[0]) > 1 and f' {own[0]} ' in said)


def in_full(name, title, seen=None):
    """Whether the title has this whole name, more than a first name."""
    return ' ' in str(name or '').strip() and _named(name, title, False, seen)


def titled_first(people, card):
    """A to-do's people with whoever its title names in full first, when it doesn't name the one who leads."""
    title = words(card)[0]
    if not people or _named(_shown(people[0]['name']), title, True):
        return people
    return sorted(people, key=lambda r: not in_full(_shown(r['name']), title))


def _shown(name):
    return ('@' in str(name or '') and address_shown('email:' + str(name).lower())) or handle_shown(name) or ''


def words(card):
    """(title, the rest of its words) of a to-do; who it waits on is one of them."""
    try:
        waits = json.loads(card.get('awaiting') or '{}')
    except (ValueError, TypeError):
        waits = {}
    who = str(waits.get('name') or '') if isinstance(waits, dict) else ''
    return f"{card.get('title') or ''} . {who}", str(card.get('body') or '')


def about(db, ids, links, card, rows=None, seen=None):
    """(the people a to-do is not about, the events that are only background, the event its matter came from) for the
    rule above. links: rows of the people on its events (id, name, info, event_id, direct); card: its
    title, body and awaiting; rows: evidence() the caller read already; seen: a _Seen shared by the to-dos judged together."""
    asked = seen or _Seen(db)
    ids = list(dict.fromkeys(ids))
    judged = ids[:EVIDENCE]
    rows = {i: rows[i] for i in judged if i in rows} if rows is not None else evidence(db, judged)
    if not rows:
        return set(), set(), None  # a bare graph: nothing to judge by
    title, body = words(card)
    on, everyone = {}, {}
    for r in links:
        everyone[r['id']] = _shown(r['name'])
        if r['direct']:
            on.setdefault(r['event_id'], {})[r['id']] = r
    firsts = [n.split()[0] for n in everyone.values() if n.split()]
    alone = {node: bool(n.split()) and firsts.count(n.split()[0]) == 1 for node, n in everyone.items()}  # two Sams: only the full name says which

    raised = next((i for i in judged if i in rows and rows[i]['kind'] != 'owner.card'), None)
    titled = {i for i in rows if any(_named(everyone[n], title, alone[n], asked) for n in on.get(i, ())) or _named(chat_name(rows[i]), title, True, asked)}

    def matter(i):
        """Whether an event is somebody's (the rule's first point)."""
        if rows[i]['kind'] in MEETINGS:
            there = on.get(i, {}).values()
            return bool(there) and not (len(there) > 1 and all(asked.colleague(r) for r in there)) and (i == raised or i in titled)
        return bool(on.get(i)) or _wrote(asked, rows[i])
    candidates = [i for i in judged if i in rows and matter(i)]
    main = next(iter(candidates), raised if raised is not None and rows[raised]['kind'] in MEETINGS else None)  # the team's own meeting, with nothing else
    if main is not None and main not in titled:
        meeting = lambda i: rows[i]['kind'] in MEETINGS  # noqa: E731
        fits = titled if meeting(main) else {i for i in titled if any(in_full(everyone[n], title, asked) for n in on.get(i, ())) or in_full(chat_name(rows[i]), title, asked)}
        main = next((i for i in sorted(candidates, key=meeting) if i in fits and not (meeting(i) and meeting(main))), main)
    thread = main is not None and _thread(rows[main])
    core = {i for i in rows if i == main or rows[i]['kind'] == 'owner.card' or thread and _thread(rows[i]) == thread}
    core |= {i for i in judged if i not in rows}  # gone from the store: nothing to judge it by
    met = {i for i in rows if rows[i]['kind'] in MEETINGS}
    kept, seen = set().union(*(_writers(asked, rows[i], on.get(i, ())) for i in rows)), {}
    for r in links:
        seen.setdefault(r['id'], set()).add(r['event_id'])
    whole = f'{title} . {body}'
    for node, events in seen.items():
        if events & core or _named(everyone[node], title if events <= met else whole, alone[node], asked):
            kept.add(node)
    people = {}
    for r in links:
        people.setdefault(r['event_id'], set()).add(r['id'])
    return set(seen) - kept, {i for i in ids if i not in core and i in people and not people[i] & kept}, main


def links(db, ids):
    """The people on these events, as about reads them."""
    return db.execute("SELECT n.id,n.name,n.info,g.event_id,g.direct FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id "
                      "WHERE n.kind='person' AND g.event_id IN (SELECT value FROM json_each(?))", (json.dumps(ids),)).fetchall()


def not_background(db, ids, card):
    """These events without the ones that are only background to the to-do."""
    away = apart(db, ids, card)[1]
    return [i for i in ids if i not in away]


def apart(db, ids, card, rows=None):
    """about, for a caller that has only the to-do's events and words: (people, events) that are only background."""
    ids = [i for i in ids if isinstance(i, int)]
    return about(db, ids, links(db, ids), card, rows)[:2] if ids and card else (set(), set())


# {to-do id: (mark, the people it is only background to, the identifiers looked up for it, whose they were)}, of the to-dos
# judged in this process. A verdict holds while all it was made from is the same (_marks, _whose), so a changed to-do,
# message or person is judged again and the rest is not, also after a Graph build that changed other people.
_JUDGED, JUDGED_MOST = {}, 5000
# {to-do id: (its words and messages, everybody on it, everybody it is only background to)} as long as nothing changed in
# what they are read from besides (READ): a page asks twice, for the record and its timeline, and a page opened again asks
# the same. A new message leaves it: it can't be on a to-do that was there before without the to-do changing.
# Stamp and answers are one value, so a page on another thread never puts an older answer under a newer stamp.
_SURE = {'now': (None, {})}
READ = ('events_told', 'graph_events', 'graph_who', 'graph_identifiers')
_WHOSE = {'now': (None, {})}  # {identifier: node id or None} (resolve), of the Graph's people as they are now


def _stored(db, sql, *args):
    """The rows of a read as they are stored: nothing sealed is opened."""
    cursor = db.cursor()
    cursor.row_factory = None
    return cursor.execute(sql, args).fetchall()


def _marks(db, cards, held, on, people):
    """({to-do id: a mark of what its verdict is made from}, the to-dos resting on a message that is not here): its words, who
    is on its messages with their names and whether they are a colleague, and those messages as stored."""
    try:
        said = {r[0]: hash(r[1:]) for r in _stored(
            db, 'SELECT id,kind,metadata,CASE WHEN kind=? THEN title END,CASE WHEN kind=? THEN body END FROM events WHERE id IN (SELECT value FROM json_each(?))',
            phone_chats.KIND, phone_chats.KIND, json.dumps(sorted({i for card in cards for i in held[card['id']][:EVIDENCE]})))}
    except sqlite3.OperationalError:
        return {}, {card['id'] for card in cards}  # a bare graph without the events table
    who = {node: (r['name'], colleague(r)) for node, r in people.items()}
    there = {i: hash(tuple((node, direct, who[node]) for node, direct in rows if node in who)) for i, rows in on.items()}
    gone = {card['id'] for card in cards if any(i not in said for i in held[card['id']][:EVIDENCE])}
    return {card['id']: hash((card['title'], card['body'], card['awaiting'], tuple(held[card['id']]), tuple(said.get(i) for i in held[card['id']][:EVIDENCE]),
                              tuple(there.get(i) for i in held[card['id']]))) for card in cards}, gone


def _whose(db, identifiers):
    """{identifier: node id or None} (resolve) for at least these, kept until the Graph's people change; None in a
    transaction or without that counter (stamps.py): then nothing is kept."""
    at = stamps.stamp(db, ('graph_nodes',))
    if at is None:
        return None
    kept, nodes = _WHOSE['now']
    if kept != at:
        nodes = {}
        _WHOSE['now'] = (at, nodes)
    asked = json.dumps(sorted(set(identifiers) - nodes.keys()))
    found = {i: None for i in json.loads(asked)}
    if found:
        try:
            for identifier, node in _stored(db, 'SELECT i.identifier,n.id FROM graph_identifiers i JOIN graph_nodes n ON n.id=i.node_id '
                                                "WHERE n.kind='person' AND i.identifier IN (SELECT value FROM json_each(?)) ORDER BY n.rowid DESC", asked):
                found[identifier] = node if PERSON_ID.fullmatch(identifier) else None  # as resolve: the first of them
        except sqlite3.OperationalError:
            return nodes  # a database without the table: asked one by one (resolve)
        found.update({r[0]: r[0] for r in _stored(db, 'SELECT id FROM graph_nodes WHERE id IN (SELECT value FROM json_each(?))', asked)})
        nodes.update(found)
    return nodes


def not_theirs(db, cards, nodes):
    """Of these to-dos (id, title, body, awaiting, event_ids), the ids that only touch these people as background."""
    return {card for card, (there, away) in _judged(db, cards, set(nodes)).items() if there <= away}


def judge(db, ids):
    """These to-dos judged ahead (App.graph_ready), so opening a person right after a start or a Graph build finds them done."""
    _judged(db, db.execute('SELECT id,title,body,awaiting,event_ids FROM suggestions WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),)).fetchall())


@phase('page_todos')
def _judged(db, cards, nodes=None):
    """{to-do id: (which of these people are on it, everybody it is only background to)} of the to-dos any of them is on
    (nodes None: anybody). A to-do is judged once, until something it was judged by changes."""
    at, out = stamps.stamp(db, READ), {}
    kept, sure = _SURE['now']
    if at is None or kept != at or len(sure) > JUDGED_MOST:
        sure = {}
        if at is not None:
            _SURE['now'] = (at, sure)
    here = lambda everyone: everyone if nodes is None else everyone & nodes  # noqa: E731
    cards = list(cards)
    said = {card['id']: hash((card['title'], card['body'], card['awaiting'], card['event_ids'])) for card in cards}
    known = {i: found for i, mark in said.items() if (found := sure.get(i)) and found[0] == mark}
    out.update({i: (here(on), away) for i, (_, on, away) in known.items() if here(on)})
    counted(todos_kept=len(known), todos_looked_at=len(cards) - len(known))
    cards = [card for card in cards if card['id'] not in known]
    if not cards:
        return out
    held = {}
    for card in cards:
        try:
            held[card['id']] = [i for i in json.loads(card['event_ids'] or '[]') if isinstance(i, int)]
        except (ValueError, TypeError):
            held[card['id']] = []
    on, people = {}, {}  # event id -> its (node, direct) rows; node id -> the person
    for event, node, direct in _stored(db, 'SELECT event_id,node_id,direct FROM graph_events WHERE event_id IN (SELECT value FROM json_each(?)) ORDER BY event_id,node_id',
                                       json.dumps(sorted({i for ids in held.values() for i in ids}))):
        on[event] = (*on.get(event, ()), (node, direct))
    for r in db.execute("SELECT id,name,info FROM graph_nodes WHERE kind='person' AND id IN (SELECT value FROM json_each(?))",
                        (json.dumps(sorted({node for rows in on.values() for node, _ in rows})),)):
        people[r['id']] = {'id': r['id'], 'name': r['name'], 'info': r['info']}
    everyone = {card: frozenset(people.keys() & {node for i in ids for node, _ in on.get(i, ())}) for card, ids in held.items()}
    there = {card: here(found) for card, found in everyone.items()}
    cards = [dict(card) for card in cards if there[card['id']]]
    known = [_JUDGED[card['id']] for card in cards if card['id'] in _JUDGED]
    nodes_of = _whose(db, {i for kept in known for i in kept[2]})
    marks, gone = ({}, ()) if nodes_of is None else _marks(db, cards, held, on, people)
    away = {}
    for card, mark in marks.items():
        kept = _JUDGED.get(card)
        if kept and kept[0] == mark and kept[3] == tuple(nodes_of.get(i, '') for i in kept[2]):
            away[card] = kept[1]
    new = [card for card in cards if card['id'] not in away]
    if new:
        counted(todos_judged=len(new))
        rows, seen = evidence(db, {i for card in new for i in held[card['id']][:EVIDENCE]}), _Seen(db, nodes_of)
        judged = {}
        for card in new:
            ids = held[card['id']]
            seen.asked = set()
            found = [{**people[node], 'event_id': i, 'direct': direct} for i in dict.fromkeys(ids) for node, direct in on.get(i, ()) if node in people]
            away[card['id']] = frozenset(about(db, ids, found, card, rows, seen)[0])
            if marks:
                asked = tuple(sorted(seen.asked))
                judged[card['id']] = (marks[card['id']], away[card['id']], asked, tuple(seen.nodes[i] for i in asked))
        if len(_JUDGED) + len(judged) > JUDGED_MOST:
            _JUDGED.clear()
        _JUDGED.update(judged)
    # not one on a message that is gone: put back, it can be the newest again, and then nothing says so (events_told)
    sure.update({card: (said[card], everyone[card], found) for card, found in away.items() if card not in gone})
    return {**out, **{card: (there[card], found) for card, found in away.items()}}


def is_meeting(db, event_id, first=None):
    """Whether an event is a meeting (its calendar event or its notes). first: its row when the caller read it."""
    try:
        row = first or db.execute('SELECT kind FROM events WHERE id=?', (event_id,)).fetchone()
    except sqlite3.OperationalError:
        return False  # a bare graph without the events table
    return bool(row) and row['kind'] in MEETINGS


def colleague(row):
    """Whether a person row is one of the owner's colleagues (the graph's colleague mark)."""
    try:
        info = json.loads(row['info'] or '{}')
    except ValueError:
        return False
    return isinstance(info, dict) and info.get('colleague') in (True, 1)


def ordered(db, ids, found, first=None, unlinked=False):
    """A to-do's people (graph.card_people's rows, each person once): the sender of its first event first, then the
    people of each message in the review's order of its evidence, closest first within one. The owner's own post first
    names nobody, so the next message's people lead, not a teammate closer to the owner from an internal meeting.
    first: the first event's kind and metadata when the caller read them ({} when it is gone). unlinked: the sender
    leads also before the graph links their message to them (the to-do's chip; a same-matter check keeps to links)."""
    try:
        lead = None if first == {} else card_lead(db, ids[0], first)
    except sqlite3.OperationalError:
        lead = None  # a bare graph without the events table
    apart = set()  # colleagues on the meeting it is about: after anyone from outside on it, and none when only they are
    if not lead and unlinked and first != {} and is_meeting(db, ids[0], first):
        on = {r['id']: colleague(r) for r in found if r['event_id'] == ids[0]}
        if len(on) > 1 and all(on.values()):
            found = [r for r in found if r['event_id'] != ids[0]]  # a meeting of the owner's own team: the chip names no one
        apart = {i for i, mark in on.items() if mark}
    if lead and unlinked and not any(r['id'] == lead for r in found):
        found = db.execute("SELECT n.id,n.name,n.strength,n.info,o.id org_id,o.name org_name,o.info org_info,? event_id FROM graph_nodes n "
                           "LEFT JOIN graph_nodes o ON o.id=json_extract(n.info,'$.org') WHERE n.id=?", (ids[0], lead)).fetchall() + list(found)
    order = {e: n for n, e in reversed(list(enumerate(ids)))}
    return list({r['id']: r for r in sorted(found, key=lambda r: (r['id'] != lead, order.get(r['event_id'], len(ids)), r['id'] in apart))}.values())
