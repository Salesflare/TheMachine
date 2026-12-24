"""Who is on a thread, for the Shared Graph's rules (shared_graph.Scope, docs/shared-graph.md): the thread and the
conversation a message is part of, the addresses on it, which threads are only automated mail, and which have someone
kept private on any of their messages. Keep private and Only you hold for the whole conversation, so both are asked
per thread, from all its messages (history too), in one read of the accounts' messages per scope."""
import collections
import json
import re
import sqlite3

from machine import forgotten_people
from machine.graph import core as graph
from machine.kinds import of
from machine.shared_graph import series

ADDRESS = re.compile(r'(?<![^@\s<>",;])[^@\s<>",;]+@[^@\s<>",;]+\.[^@\s<>",;]+')
MAIL_KINDS = ('gmail.message', 'ms_graph.message', 'outlook.message', 'salesflare.email', 'intercom.conversation')
# A project's timeline beyond its email threads: meetings and their notes, Intercom conversations and chats. On a board
# the team sees, or one shared with chosen teammates, they count as shared by being on it (visibility).
ITEM_KINDS = (*of(timeline='meetings'), *of(timeline='intercom'), *of(timeline='chats'), *graph.DOC_KINDS)  # machine/kinds.py
MAIL, ITEMS, MEETINGS = frozenset(MAIL_KINDS), frozenset(ITEM_KINDS), frozenset(of(timeline='meetings'))
# Where a message's people are, for what SQLite can see of a sealed message (message_seal.PLAIN_METADATA: from, to, the
# member who wrote it, and the thread, chat and channel it is in; cc, a meeting's guests and what kind of chat it is are
# sealed). A chat's people are its sender and recipients, a Slack message's the member who wrote it (and, in a direct
# message, the other one: sealed, so visibility reads that from the message itself); everything else can have someone
# in a sealed part and is opened.
CHATS = frozenset(of(timeline='chats')) - {'slack.message'}
CHATS_SQL = '(' + ','.join(f"'{k}'" for k in sorted(CHATS)) + ')'
# The domain of every address in a message's metadata (JSON text, lowercased): what follows an @ up to where
# ADDRESS stops. ESCAPED: text that may hold one in another form (an escaped ASCII character, a Kelvin sign).
FEW = 8  # up to this many private domains are looked for one by one, which is faster than finding every domain
DOMAIN = re.compile(r'@([^@\s<>",;\\]+)')
ESCAPED = re.compile(r'\\u(?:00[0-7]|212[aA])')


def thread_of(kind, metadata, event_id):
    key, _ = graph.thread_key(kind, metadata or {})
    return key or f'ev:{event_id}'


def conversation_of(kind, metadata):
    """The ongoing conversation a message is part of, where that is more than its thread: a Slack direct message (each
    of its messages is its own thread) and a Teams one-on-one chat or channel thread (a Teams message has no thread
    key). None for the rest: a mail thread or a WhatsApp chat is one thread already. Only ever read to keep more with
    the owner (Only you on it, or someone kept private in it), never to share more."""
    metadata = metadata or {}
    if kind == 'slack.message' and metadata.get('conversation_type') == 'dm' and metadata.get('channel_id'):
        return 'sl:' + str(metadata['channel_id'])
    if kind == 'teams.message' and metadata.get('chat_id') and metadata.get('chat_kind') in ('oneOnOne', 'channel'):
        return 'teams:' + str(metadata['chat_id'])
    return None


def unit_of(kind, metadata, event_id):
    """What Only you and Keep private hold for as a whole: the conversation, else the thread."""
    return conversation_of(kind, metadata) or thread_of(kind, metadata, event_id)


def _kept_conversations(db):
    """The conversations (conversation_of) the owner chose Only you in: what arrives in them afterwards stays too.
    Decided from the chosen messages themselves as read (a sealed message keeps what kind of chat it is sealed)."""
    found = set()
    for e in db.execute("SELECT e.kind,e.metadata FROM share_threads s JOIN events e ON e.id=s.event_id "
                        "WHERE s.hand='private' AND e.deleted=0 AND e.kind IN ('slack.message','teams.message')"):
        found.add(conversation_of(e[0], _metadata(e[1])))
    return found - {None}


def _metadata(text):
    try:
        value = json.loads(text or '{}')
    except ValueError:
        return {}
    return value if isinstance(value, dict) else {}


def addresses(metadata):
    found = []
    for field in ('from', 'to', 'cc'):
        value = metadata.get(field)
        for part in value if isinstance(value, list) else [value]:
            found += [a.lower() for a in ADDRESS.findall(str(part or ''))]
    return found


AUTOMATED_LABELS = graph.BULK_LABELS | {'SPAM'}  # what Gmail (and ms_graph's mapping) files as not a person writing


def item_people(metadata):
    """Everyone on a meeting, its notes or a chat, besides addresses(): the organizer and invitees, the host, the contact.
    A meeting room is no one (graph.room_like): an outside room address doesn't make a colleagues-only meeting a client's."""
    found = addresses(metadata)
    for a in [metadata.get('organizer'), *(metadata.get('attendees') or [])]:
        if isinstance(a, dict) and '@' in str(a.get('email') or '') and not a.get('resource') and not graph.room_like(a['email'], a.get('displayName')):
            found.append(str(a['email']).strip().lower())
    for field in ('host_email', 'contact_email'):
        if '@' in str(metadata.get(field) or ''):
            found.append(str(metadata[field]).strip().lower())
    return found


def meets(key, metadata):
    """Whether a rule's key (an address, or '@domain') is on this thread or meeting."""
    return any(a == key or '@' + a.rsplit('@', 1)[-1] == key for a in item_people(metadata))


def whole(scope, event):
    """Whether what was said in this event may be drawn on for the team (brief facts, promises in meeting context,
    learnings): not a meeting, its notes or transcript on no board, which goes to the team as its one line only."""
    return (event['kind'] not in MEETINGS or event['id'] in scope.board_items
            or (event['kind'] in ITEM_KINDS and scope.on_team_board(event['id'])))


def skipped(metadata, mine=()):
    """A meeting that never happened for the owner: canceled, or one they declined."""
    if metadata.get('status') == 'cancelled':
        return True
    return any(isinstance(a, dict) and a.get('responseStatus') == 'declined' and (a.get('self') or str(a.get('email') or '').lower() in mine)
               for a in metadata.get('attendees') or [])


def automated_message(metadata):
    """A message no person wrote to the owner: from a system sender (graph.bulk: no-reply, notifications, receipts,
    invoices, billing; graph.relay) or filed by the mailbox as an update, promotion, social, forum or spam message."""
    if AUTOMATED_LABELS & set(metadata.get('labels') or ()):
        return True
    sender = ADDRESS.findall(str(metadata.get('from') or ''))
    return bool(sender) and (graph.bulk(sender[0].lower()) or graph.relay(sender[0].lower()))


def with_fleet(db, suggestion_id):
    """Whether a to-do was given to or by a teammate or the family, or is out for review or here for one (now or before).
    Fleet tables may not exist on a Machine that has never been paired."""
    sid = str(suggestion_id)
    checks = (
        ('fleet_out', 'SELECT 1 FROM fleet_out WHERE context IN (?, ?) LIMIT 1', ('handoff:' + sid, 'review:' + sid)),
        ('fleet_requests', 'SELECT 1 FROM fleet_requests WHERE card_id=? LIMIT 1', (sid,)),
        ('fleet_reviews', 'SELECT 1 FROM fleet_reviews WHERE card_id=? LIMIT 1', (sid,)),
        ('handoff_mails', 'SELECT 1 FROM handoff_mails WHERE card_id=? AND state!=? LIMIT 1', (sid, 'drafted')),
    )
    tables = {r[0] for r in db.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name IN ('fleet_out','fleet_requests','fleet_reviews','handoff_mails')")}
    return any(db.execute(sql, args).fetchone() for table, sql, args in checks if table in tables)


class Private(set):
    """The addresses and '@domain's kept private, and with them (gone: forgotten_people.private) those of someone who was
    deleted permanently while kept private, of whom only hashes are left: asked by address, never listed."""

    def __init__(self, keys=(), gone=None):
        super().__init__(keys)
        self.gone = gone

    def __contains__(self, key):
        return super().__contains__(key) or self.gone is not None and key[:1] != '@' and self.gone(key)

    def __bool__(self):
        return len(self) > 0 or self.gone is not None


def stored(db):
    """{who is kept private by hand (share_private's node id): the identifiers kept with the choice, their own left out}."""
    if 'identifiers' not in {r[1] for r in db.execute('PRAGMA table_info(share_private)')}:
        return {r[0]: set() for r in db.execute('SELECT node_id FROM share_private')}  # before this version's first start of it
    out = {}
    for node, text in db.execute('SELECT node_id,identifiers FROM share_private'):
        try:
            kept = json.loads(text or '[]')
        except ValueError:
            kept = []
        out[node] = {str(i) for i in kept if i} - {node} if isinstance(kept, list) else set()
    return out


def on_now(db, identifiers):
    """{identifier: the person in the Graph who has it now} of these."""
    return {r[1]: r[0] for r in db.execute(
        "SELECT n.id,i.value FROM graph_nodes n, json_each(json_insert(coalesce(json_extract(n.info,'$.identifiers'),'[]'),'$[#]',n.id)) i "
        "WHERE n.kind='person' AND i.value IN (SELECT value FROM json_each(?))", (json.dumps(sorted(identifiers)),))}


def by_side(db):
    """Of share_private, who isn't there by the owner's Keep private: people of their own life, or at an organization kept
    private, whose record left the Graph (store): `by` is 'side', or that organization's id, and they are let go of with its
    Keep private. Private toward the team as they were; back in the Graph, their record says."""
    if 'by' not in {r[1] for r in db.execute('PRAGMA table_info(share_private)')}:
        return set()
    return {r[0] for r in db.execute("SELECT node_id FROM share_private WHERE by IS NOT NULL")}


def store(db, others=None, mine=None):
    """After a build: each person kept private with the identifiers they have now, and those they had before that are on
    nobody else, kept with the choice. A choice under an id that is somebody's other identifier now is theirs: folded
    into it, or gone with it when the owner switched it off. others: {person: (identifiers, why)} of who was private before this
    build for another reason (join_keys.private_otherwise): one who left is kept too (by_side), until they are back.
    mine: whether an identifier is the owner's own by now, which is nobody's to keep private. Writes only what changed."""
    if 'by' not in {r[1] for r in db.execute('PRAGMA table_info(share_private)')}:
        return  # added by shared_graph.ensure, at its next use
    rows, sided, mine = stored(db), by_side(db), mine or (lambda i: False)
    whys = {n: why for n, (_, why) in (others or {}).items() if n not in rows}
    others = {n: ids for n, (ids, _) in (others or {}).items() if n not in rows}
    people = {n for n in rows if not n.startswith(('org:', 'project:'))}
    if not people and not others:
        return
    has = {r[0]: {str(i) for i in json.loads(r[1] or '[]')} for r in db.execute(
        "SELECT id,json_extract(info,'$.identifiers') FROM graph_nodes WHERE kind='person' AND id IN (SELECT value FROM json_each(?))",
        (json.dumps(sorted(people)),))}
    on = on_now(db, people.union(others, *(rows[n] for n in people), *others.values()))
    new = {n: rows[n] | has.get(n, set()) for n in people if not (n in sided and n in on)}
    for n in sorted(set(new) - set(has)):
        # under the person who has it now, else (they left, and are back) under the one who has another of theirs
        back = on.get(n) or next((on[i] for i in sorted(new[n]) if on.get(i) in new and on[i] in has), None)
        if back:
            if back in new:
                new[back] |= new[n] | {n}
            del new[n]
    new.update((n, ids) for n, ids in others.items() if n not in on)
    new = {n: {i for i in ids if on.get(i, n) == n and not mine(i)} - {n} for n, ids in new.items() if not mine(n)}
    from machine.shared_graph import core as shared_graph  # noqa: PLC0415 - it imports this module, and owns the table
    shared_graph.write_private(db, people - set(new), {n: ids for n, ids in new.items() if n in rows and ids != rows[n]},
                               {n: ids for n, ids in new.items() if n not in rows and any(i.startswith('email:') for i in ids | {n})}, whys)


def left_the_graph(db, nodes):
    """The addresses and '@domain's of those kept private (nodes: share_private's ids) that are on nobody in the Graph now:
    they were silent longer than it reads back (graph.HORIZON_DAYS), were deleted, or no longer use that address. The
    owner's choice outlives the record: their old threads and what comes with them on it from now on stay private, also
    before the next build. An address that is on someone in the Graph follows that person's own choice instead. With
    those kept with the choice (stored), and the ones the owner joined to theirs by hand."""
    rows = {n: ids for n, ids in stored(db).items() if n in nodes}
    asked = {n for n in {*rows, *nodes}.union(*rows.values()) if n.startswith(('email:', 'org:')) and not n.startswith('org:named:')}
    lost = asked - {r[0] for r in db.execute('SELECT id FROM graph_nodes WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(asked)),))}
    if not lost:
        return Private(gone=forgotten_people.private(db))
    joined, more = [tuple(r) for r in db.execute('SELECT a,b FROM graph_merges WHERE same=1')], True
    while more:
        more = {x for pair in joined if lost.intersection(pair) for x in pair if x.startswith('email:')} - lost
        lost |= more
    lost -= set(on_now(db, lost))
    lost -= {'org:' + str(r[0]) for r in db.execute("SELECT json_extract(info,'$.domain') FROM graph_nodes WHERE kind='org' "
                                                    "AND 'org:'||json_extract(info,'$.domain') IN (SELECT value FROM json_each(?))", (json.dumps(sorted(lost)),))}
    return Private((n[6:].lower() if n.startswith('email:') else '@' + n[4:].lower() for n in lost), forgotten_people.private(db))


def kept_by_hand(db, accounts=()):
    """row -> whether someone the owner always keeps private is on this message or on another of its thread or
    conversation (as the Team Graph has it: Kept): a person or organization with Keep private (share_private), or an
    address or domain with that rule (share_rules). For a few rows: a Scope reads far more. accounts: the Machine's own."""
    try:
        rules = {r[0] for r in db.execute("SELECT key FROM share_rules WHERE choice='private'")}
        nodes = {r[0] for r in db.execute('SELECT node_id FROM share_private')} - by_side(db)
    except sqlite3.OperationalError:
        return lambda row: False  # no Shared Graph here
    keys = left_the_graph(db, nodes)
    keys |= rules
    if nodes:
        marks = json.dumps(sorted(nodes))
        for r in db.execute("SELECT id,info FROM graph_nodes WHERE kind IN ('person','org') AND (id IN (SELECT value FROM json_each(?1)) "
                            "OR json_extract(info,'$.org') IN (SELECT value FROM json_each(?1)))", (marks,)).fetchall():
            info = _metadata(r[1])
            nodes.add(r[0])
            keys |= {str(i)[6:].lower() for i in (r[0], *(info.get('identifiers') or ())) if str(i).startswith('email:')}
            if info.get('domain'):
                keys.add('@' + str(info['domain']).lower())
    if not keys and not nodes:
        return lambda row: False
    marks, threads = json.dumps(sorted(nodes)), {}

    def kept(row):
        meta = row['metadata'] if isinstance(row['metadata'], dict) else _metadata(row['metadata'])
        if (any(a in keys or '@' + a.rsplit('@', 1)[-1] in keys for a in item_people(meta))
                or bool(nodes) and bool(db.execute('SELECT 1 FROM graph_events WHERE event_id=? AND node_id IN (SELECT value FROM json_each(?)) LIMIT 1',
                                                   (row['id'], marks)).fetchone())):
            return True
        unit = unit_of(row['kind'], meta, row['id'])
        if unit.startswith('ev:'):
            return False  # a thread of its own
        if unit not in threads:
            if None not in threads:
                threads[None] = _ByHand(db, {*accounts, row['account_id']}, keys, nodes)
            threads[None].accounts.add(row['account_id'])
            threads[unit] = any(unit in part for part in threads[None].private_among({unit}, {row['account_id']}))
        return threads[unit]
    return kept


# In these accounts (a JSON list, argument ?1): by their index, or reading the table through (the + keeps SQLite off it)
BY_ACCOUNT = 'account_id IN (SELECT value FROM json_each(?1))'
THROUGH = '+account_id IN (SELECT value FROM json_each(?1))'


# What Scope._unit_rows finds by a key of its own. A message that is its own thread (ev:) is read by visibility itself.
FOUND_BY_KEY = ('gm:', 'sf:', 'ic:', 'xc:', 'sl:', 'wa:', 'tg:', 'sig:', 'teams:', 'cal:', 'ev:', 'linkedin.message:', 'x.dm:')


class _Automated:
    """Scope.automated for a scope that reads a thread when it is asked about (as_asked)."""

    def __init__(self, scope):
        self.scope = scope

    def __contains__(self, thread):
        asked = self.scope._asked['automated']
        if thread not in asked:
            asked[thread] = thread in self.scope.automated_of({thread})
        return asked[thread]


class Kept:
    """What a Scope reads from the messages themselves: mixed into shared_graph.Scope."""

    def life_domain(self, db, people, domain):
        """Whether a project's organization is where someone of the owner's own life on it is (their mail's domain or their
        organization). A project on a shared board goes without them, and without an organization that would tell who."""
        for p in [p for p in people if p in self.private]:
            row = db.execute('SELECT info FROM graph_nodes WHERE id=?', (p,)).fetchone()
            info = json.loads(row[0] or '{}') if row else {}
            ids = [p, *info.get('identifiers', [])]
            if info.get('org') == 'org:' + domain or any(str(i).lower().endswith('@' + domain) for i in ids if str(i).startswith('email:')):
                return True
        return False

    def hand(self, thread, kind, metadata):
        """The owner's choice for a thread: its own, else Only you when they chose that for the conversation it is in
        (kept_conversations), so a message that arrives there later stays with them too."""
        return self._hand(thread, conversation_of(kind, metadata) if self.kept_conversations else None)

    def _hand(self, thread, conversation):
        hand = (self.calls.get(thread) or (None, None))[1]
        if hand is None and self.kept_conversations and conversation in self.kept_conversations:
            return 'private'
        return hand

    def may_be_held(self, thread, conversation):
        """Whether the held-back list (SharedGraph.held_back) can have a message of this thread (and conversation_of it): it
        was called sensitive, or the owner chose Only you for it. visibility() says 'sensitive' only for the first and
        held_back lists no other 'private'."""
        return (self.calls.get(thread) or (None,))[0] == 'sensitive' or self._hand(thread, conversation) == 'private'

    def _field_private(self, value, memo):
        """Whether a from, to or cc value (as addresses reads it) has someone kept private on it. memo: by its text,
        since most messages repeat a few."""
        for part in value if isinstance(value, list) else (value,):
            text = str(part or '')
            hit = memo.get(text)
            if hit is None:
                hit = memo[text] = any(self.private_address(a.lower()) for a in ADDRESS.findall(text))
            if hit:
                return True
        return False

    def _mark(self, e, metadata, found, memo):
        """Adds this message's unit (unit_of) to found (by address, by an item's people, by link) when someone kept
        private is on it, read the way visibility reads one message."""
        kind = e['kind']
        tied = e['id'] in self.private_events
        hit = any(self._field_private(metadata.get(f), memo) for f in ('from', 'to', 'cc')) or (
            kind == 'slack.message' and any(self.private_address(a) for a in self.slack_people(metadata)))
        on_item = hit or (kind in ITEMS and any(self.private_address(a) for a in item_people(metadata)))
        if not (tied or on_item):
            return
        unit = unit_of(kind, metadata, e['id'])
        plain, items, linked = found
        if tied:
            linked.add(unit)
        if hit:
            plain.add(unit)
        if on_item:
            items.add(unit)

    def _private_marks(self, rows, found):
        memo = {}
        for e in rows:
            self._mark(e, json.loads(e['metadata'] or '{}'), found, memo)
        return found

    def _anyone_private(self):
        return bool(self.accounts and (self.private_ids or self.private_events))

    def _members(self):
        """The Slack members kept private, as a JSON list."""
        return json.dumps(sorted(u for u, mail in self.slack_email.items() if self.private_address(mail)))

    def _chat_maybe(self, e, memo):
        """Whether someone kept private can be on a chat message, from its sender and recipients as SQLite gave them
        (plain keys, so nothing is opened for the many they are not on). Never no for one they are on: _mark decides."""
        for text in (e['sender'], e['recipients']):
            if type(text) is not str or ('@' not in text and '\\' not in text):
                continue
            hit = memo.get(text)
            if hit is None:  # a list comes as JSON text: an escaped character in it could be anything
                hit = memo[text] = '\\' in text or any(self.private_address(x.lower()) for x in ADDRESS.findall(text))
            if hit:
                return True
        return False

    def _domains(self):
        """The domains of everyone kept private, to tell from a message's stored metadata that none of them is on it
        (_maybe): as '@domain' texts to look for when they are few, else as a set. None when one of them can't be
        looked for that way: every message is checked then."""
        found = {n.rsplit('@', 1)[-1] for n in self.private_ids if '@' in n}
        if not all(d.isascii() and DOMAIN.fullmatch('@' + d) for d in found):
            return None
        return tuple('@' + d for d in sorted(found)) if len(found) <= FEW else found

    @staticmethod
    def _maybe(raw, domains):
        """Whether someone at one of these domains can be on a message, from its metadata as stored: no JSON read, no
        address parsed for the many they are not on. Never no for one they are on (_mark decides)."""
        if domains is None or ('\\u' in raw and ESCAPED.search(raw)):
            return True
        low = raw.lower()
        if isinstance(domains, tuple):
            for text in domains:
                if text in low:
                    return True
            return False
        return not domains.isdisjoint(DOMAIN.findall(low))

    def _gone_on(self, raw):
        """_maybe for someone deleted while kept private: only their address, whole, can be looked up (Private.gone)."""
        return bool(ESCAPED.search(raw)) or any(self.private_ids.gone(a.lower()) for a in ADDRESS.findall(raw))

    def _most(self, accounts):
        """Whether these accounts (a JSON list) hold a good part of all messages, as the accounts a Machine shares do:
        reading the table through (THROUGH) is then a few times faster than going account by account through the index
        (BY_ACCOUNT). The same rows either way."""
        asked = getattr(self, '_asked', None)
        found = asked['most'].get(accounts) if asked is not None else None
        if found is None:
            found = self._db.execute('SELECT (SELECT count(*) FROM events WHERE account_id IN (SELECT value FROM json_each(?)))*4 >= (SELECT count(*) FROM events)',
                                     (accounts,)).fetchone()[0]
            if asked is not None:  # which way it reads, never what it finds: counted once a question
                asked['most'][accounts] = found
        return found

    def _read(self):
        """automated and private_units in one read of the accounts' messages (whichever is still asked for). All mail
        is opened, as before: it decides both (someone kept private can be in cc, which is sealed). Of the rest, for
        private_units: a chat message only when its sender or recipients can be one of them (_chat_maybe), a Slack
        message only when one of them wrote it or it is linked to them, and every other one (a meeting's guests are
        sealed). Opening a message is what costs, and a year of history is most of what a Machine holds."""
        units = self._private_found.get('units')
        auto, private = self._automated is None, units is None and self._anyone_private()
        found, spoken, marks, memo, seen, later = set(), set(), (set(), set(), set()), {}, {}, []
        if self.accounts and (auto or private):
            mine = json.dumps(sorted(self.accounts))
            within = THROUGH if self._most(mine) else BY_ACCOUNT
            if private:
                domains, linked = self._domains(), self.private_events
                rows = self._db.execute(
                    f'SELECT id,kind,CASE WHEN kind IN {CHATS_SQL} AND id NOT IN (SELECT value FROM json_each(?2)) THEN NULL ELSE metadata END AS metadata,'
                    f"CASE WHEN kind IN {CHATS_SQL} THEN json_extract(metadata,'$.from') END AS sender,"
                    f"CASE WHEN kind IN {CHATS_SQL} THEN json_extract(metadata,'$.to') END AS recipients "
                    f"FROM events WHERE deleted=0 AND {within} AND (kind<>'slack.message' OR id IN (SELECT value FROM json_each(?2)) "
                    "OR json_extract(metadata,'$.user_id') IN (SELECT value FROM json_each(?3)))", (mine, json.dumps(sorted(linked)), self._members()))
            else:
                rows = self._db.execute(f'SELECT id,kind,metadata FROM events WHERE deleted=0 AND {within} '
                                        'AND kind IN (SELECT value FROM json_each(?2))', (mine, json.dumps(sorted(MAIL_KINDS))))
            for e in rows:
                kind, raw = e['kind'], e['metadata']
                if raw is None:
                    if private and kind in CHATS and self._chat_maybe(e, seen):
                        later.append(e['id'])
                    continue
                mail = auto and kind in MAIL
                maybe = private and (kind == 'slack.message' or e['id'] in linked or self._maybe(raw, domains)
                                     or self.private_ids.gone is not None and self._gone_on(raw))
                if not (mail or maybe):
                    continue
                metadata = json.loads(raw)
                if mail:
                    thread = thread_of(kind, metadata, e['id'])
                    if thread not in spoken:
                        if self.owner_side(metadata) or not automated_message(metadata):
                            spoken.add(thread)
                            found.discard(thread)
                        else:
                            found.add(thread)
                if maybe:
                    self._mark(e, metadata, marks, memo)
            if later:
                self._private_marks(self._opened(later), marks)
        if auto:
            self._automated = found
        if units is None:
            self._private_found['units'] = marks

    def _opened(self, ids):
        return self._db.execute('SELECT id,kind,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(ids)),)).fetchall()

    def _private_full(self):
        """private_units by opening and checking every message: what _read's narrower one is measured against (tests,
        measurements). They differ only where a message keeps people where its kind never has them (cc on a chat), and
        for a Slack direct message with someone who never wrote in it: visibility reads that one from the message."""
        found = (set(), set(), set())
        if self._anyone_private():
            self._private_marks(self._db.execute('SELECT id,kind,metadata FROM events WHERE deleted=0 AND account_id IN (SELECT value FROM json_each(?))',
                                                 (json.dumps(sorted(self.accounts)),)), found)
        return found

    @property
    def private_units(self):
        """(by address, by an item's people, by link): the threads and conversations (unit_of) with someone kept private
        on any of their messages, history too. Keep private is for the whole thread: a later reply without them stays
        with the owner too. Worked out once per scope (_read), not once per message; nothing is read when nobody is
        private."""
        if self._private_found.get('units') is None:
            self._read()
        return self._private_found['units']

    def private_among(self, units, accounts=()):
        """private_units for just these units, from their own messages (a unit's answer depends only on those), so a
        page reads its own threads and not every message. accounts: where the chats and channels among them are. The
        scope then answers for these units only, so it is for a scope made for one call (thread_labels, held_back)."""
        memo = self._private_memo
        asked = {u for u in units if u}
        wanted = asked - set(memo) if memo is not None else asked
        found = (set(), set(), set())
        if wanted and self.accounts and (self.private_ids or self.private_events):
            found = tuple(part & wanted for part in self._units_private(wanted, accounts))
        if memo is not None:
            memo.update((u, tuple(u in part for part in found)) for u in wanted)
            found = tuple({u for u in asked if (memo.get(u) or (0, 0, 0))[i]} for i in range(3))
        self._private_found['units'] = found
        return found

    def _units_private(self, wanted, accounts=()):
        """private_units for these units, read now; the calendars' series from what is kept of each meeting (series.py)."""
        meetings = {u for u in wanted if u.startswith('cal:')}
        kept = series.private_on(self, self._db, meetings) if meetings else None
        if kept is None:
            return self._private_marks(self._unit_rows(wanted, accounts), (set(), set(), set()))
        rows = self._unit_rows(wanted - meetings, accounts) if wanted - meetings else []
        alone = [int(u[3:]) for u in wanted if u.startswith('ev:') and u[3:].isdigit()]
        if alone:  # meetings that repeat nothing: with every meeting read, they were among them
            rows += self._db.execute("SELECT id,kind,metadata FROM events WHERE +kind='calendar.event' AND +deleted=0 AND +account_id IN (SELECT value FROM json_each(?)) "
                                     'AND id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(self.accounts)), json.dumps(alone))).fetchall()
        return tuple(a | b for a, b in zip(self._private_marks(rows, (set(), set(), set())), kept))

    def _unit_rows(self, wanted, accounts=()):
        """Every message whose unit can be one of these and that someone kept private can be on, opened (a superset:
        _private_marks keeps the exact ones), found by the plain keys graph.thread_key and conversation_of read. A mail
        thread and a conversation by their own index, all of it; a chat or a channel by its id, and of it what _read
        opens; a recurring meeting from the calendar's meetings (which one it repeats is sealed). A message that is
        its own thread (ev:) is read by visibility itself."""
        rest = collections.defaultdict(set)
        for unit in wanted:
            prefix, _, value = unit.partition(':')
            if unit.startswith(('linkedin.message:', 'x.dm:')):
                prefix, value = 'conversation', unit.split(':', 1)[1]
            rest[{'gm': 'thread', 'sf': 'thread', 'ic': 'conversation', 'xc': 'conversation', 'sl': 'channel', 'wa': 'chat', 'tg': 'chat', 'sig': 'chat',
                  'teams': 'chat', 'cal': 'meeting'}.get(prefix, prefix)].add(value.split(':')[0] if prefix == 'sl' else value)
        # a key is asked as text and as a number, as json_extract gives either
        both = lambda name: json.dumps(sorted({v for x in rest.get(name, ()) for v in ((x, int(x)) if x.isdigit() else (x,))}, key=str))
        mine = json.dumps(sorted(self.accounts))
        ids, rows = set(), []
        if rest.get('thread'):
            ids |= {r[0] for r in self._db.execute("SELECT id FROM events WHERE json_extract(metadata,'$.thread_id') IN (SELECT value FROM json_each(?)) "
                                                   "AND +kind IN ('gmail.message','salesflare.email')", (both('thread'),))}
        if rest.get('conversation'):
            ids |= {r[0] for r in self._db.execute("SELECT id FROM events WHERE json_extract(metadata,'$.conversation_id') IN (SELECT value FROM json_each(?))",
                                                   (both('conversation'),))}
        if rest.get('channel') or rest.get('chat'):
            where = json.dumps(sorted(set(accounts) & self.accounts or self.accounts))
            within = THROUGH if self._most(where) else BY_ACCOUNT
            linked = json.dumps(sorted(self.private_events))
        if rest.get('channel'):
            ids |= {r[0] for r in self._db.execute(
                "SELECT id FROM events WHERE kind='slack.message' AND json_extract(metadata,'$.channel_id') IN (SELECT value FROM json_each(?2)) AND "
                f"{within} AND (id IN (SELECT value FROM json_each(?3)) OR json_extract(metadata,'$.user_id') IN (SELECT value FROM json_each(?4)))",
                (where, both('channel'), linked, self._members()))}
        if rest.get('chat'):
            seen = {}
            for e in self._db.execute(
                    "SELECT id,id IN (SELECT value FROM json_each(?3)) AS tied,json_extract(metadata,'$.from') AS sender,json_extract(metadata,'$.to') AS recipients "
                    "FROM events WHERE kind IN ('whatsapp.message','telegram.message','signal.message','imessage.message','teams.message') AND json_extract(metadata,'$.chat_id') IN (SELECT value FROM json_each(?2)) "
                    f'AND {within}', (where, both('chat'), linked)):
                if e['tied'] or self._chat_maybe(e, seen):
                    ids.add(e['id'])
        if rest.get('meeting'):
            rows += self._db.execute("SELECT id,kind,metadata FROM events WHERE kind='calendar.event' AND deleted=0 AND +account_id IN (SELECT value FROM json_each(?))",
                                     (mine,)).fetchall()
        if ids:
            rows += self._db.execute('SELECT id,kind,metadata FROM events WHERE deleted=0 AND account_id IN (SELECT value FROM json_each(?)) '
                                     'AND id IN (SELECT value FROM json_each(?))', (mine, json.dumps(sorted(ids)))).fetchall()
        return rows

    def private_on(self, unit, item=False):
        """Whether someone kept private is on any message of this thread or conversation (item: read as a board's
        meeting or chat, with its organizer, invitees, host and contact)."""
        return self._private_of(unit)[1 if item else 0]

    def private_linked(self, unit):
        """Whether a message of this thread or conversation is linked to someone of the owner's own life."""
        return self._private_of(unit)[2]

    def as_asked(self):
        """This scope reads the messages of a thread when that thread is asked about, each once, in place of every message
        of the accounts at the first question (_read, some 18 s of the app's own time on a big mailbox). For a teammate's
        question (Fleet.team_gate), which is about a few threads. Nothing is kept past this scope, so each question goes by
        what is stored then: a change (someone kept private, a message in or out, another account) needs no telling here."""
        self._asked = {'automated': {}, 'private': {}, 'groups': {}, 'most': {}}
        return self

    def _private_of(self, unit):
        """(by address, by an item's people, by link): whether someone kept private is on this unit (private_units)."""
        asked = getattr(self, '_asked', None)
        if asked is not None and not self._anyone_private():
            return False, False, False
        if asked is None or not unit.startswith(FOUND_BY_KEY):  # another kind of thread: never a guess, all of it is read
            return tuple(unit in part for part in self.private_units)
        if unit not in asked['private']:
            # A Slack thread is found by its channel: all of it is read once, whichever of its threads is asked about next
            # (and all meetings, where series.py can't keep them)
            group = ':'.join(unit.split(':')[:2]) if unit.startswith('sl:') else 'cal' if unit.startswith('cal:') else None
            found = asked['groups'].get(group) if group else None
            if found is None and group == 'cal':
                found = series.private_on(self, self._db, {unit})
                group = None if found is not None else group
            if found is None:
                found = self._private_marks(self._unit_rows({unit}), (set(), set(), set()))
                if group:
                    asked['groups'][group] = found
            asked['private'][unit] = tuple(unit in part for part in found)
        return asked['private'][unit]

    @property
    def automated(self):
        """Threads that are only automated mail: nobody on the owner's side wrote in them, and every message in them comes
        from a system sender (no-reply, notifications, receipts, billing, relays) or is one the mailbox itself filed as
        an update, promotion, social, forum or spam message. Never a client conversation, whatever the review said: their
        receipts, invoices, alerts and newsletters never go (automated_message)."""
        if self._automated is None:
            if getattr(self, '_asked', None) is not None:
                return _Automated(self)
            self._read()
        return self._automated

    def automated_only(self, threads):
        """`automated` for just these threads, from their own messages: a thread's answer depends only on its own
        messages, so it is the same as the full set's for them. Reading every mail message (and opening each sealed
        one) took seconds on each person's page; this reads a page's threads only. The scope then answers for these
        threads only, so it is for a scope made for one call (thread_labels)."""
        memo = getattr(self, '_automated_memo', None)
        asked = {t for t in threads if t}
        wanted = asked - set(memo) if memo is not None else asked  # a page asks twice (timeline, labels): once each
        found = self.automated_of(wanted)
        if memo is not None:
            memo.update((t, t in found) for t in wanted)
            found = {t for t in asked if memo.get(t)}
        self._automated = found
        return found

    def automated_of(self, wanted):
        """Which of these threads are only automated mail, read from their own messages now."""
        found = set()
        if self.accounts and wanted:
            ids = [t[3:] for t in wanted if t.startswith('ev:') and t[3:].isdigit()]
            # every message whose thread can be one of these, by the plain keys graph.thread_key reads (a superset:
            # thread_of below keeps the exact ones)
            spoken, seen = set(), set()
            # each part by its own index (events_thread_id, events_conversation: Store; +kind keeps SQLite off the kind
            # index), never a pass over all mail;
            # a key is asked as text and as a number, as json_extract gives either
            keyed_as = lambda prefixes: json.dumps(sorted({v for t in wanted if t.startswith(prefixes)
                                                           for v in ((t[3:], int(t[3:])) if t[3:].isdigit() else (t[3:],))}, key=str))
            for e in self._db.execute(
                    'SELECT id,kind,metadata FROM events WHERE deleted=0 AND kind IN (SELECT value FROM json_each(?)) '
                    'AND account_id IN (SELECT value FROM json_each(?)) AND id IN ('
                    "SELECT id FROM events WHERE json_extract(metadata,'$.thread_id') IN (SELECT value FROM json_each(?)) "
                    "AND +kind IN ('gmail.message','salesflare.email') UNION "
                    "SELECT id FROM events WHERE json_extract(metadata,'$.conversation_id') IN (SELECT value FROM json_each(?)) "
                    "AND +kind='intercom.conversation' UNION "
                    'SELECT value FROM json_each(?))',
                    (json.dumps(sorted(MAIL_KINDS)), json.dumps(sorted(self.accounts)), keyed_as(('gm:', 'sf:')), keyed_as(('ic:',)),
                     json.dumps([int(i) for i in ids]))):
                metadata = json.loads(e['metadata'] or '{}')
                thread = thread_of(e['kind'], metadata, e['id'])
                if thread not in wanted:
                    continue
                seen.add(thread)
                if self.owner_side(metadata) or not automated_message(metadata):
                    spoken.add(thread)
            found = seen - spoken
        return found


class _ByHand(Kept):
    """What Kept reads a thread's messages for (private_among), for kept_by_hand: no Fleet, only who is private by hand."""

    def __init__(self, db, accounts, keys, nodes):
        from machine.shared_graph import kept as shared_graph_kept  # noqa: PLC0415 - it imports this module
        self._db, self.accounts, self.private_ids = db, set(accounts), keys
        self._private_found, self._private_memo, self._counted = {}, {}, {}
        self.slack_email = shared_graph_kept.slack_places(db, self.accounts)[2]
        self.private_events = {r[0] for r in db.execute('SELECT event_id FROM graph_events WHERE probable=0 AND node_id IN (SELECT value FROM json_each(?))',
                                                        (json.dumps(sorted(n for n in nodes if not n.startswith('project:'))),))}

    def _most(self, accounts):
        if accounts not in self._counted:  # which way it reads, never what it finds: counted once
            self._counted[accounts] = super()._most(accounts)
        return self._counted[accounts]

    def private_address(self, address):
        return address in self.private_ids or '@' + address.rsplit('@', 1)[-1] in self.private_ids

    def slack_people(self, metadata):
        return [self.slack_email[u] for u in graph.slack_members_on(metadata) if self.slack_email.get(u)]
