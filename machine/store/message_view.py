"""How one collected message reads in the message viewer (dashboard/events-email.js), whatever source it came from.

Every event kind reads as one of four views:

- email: a mail (Gmail, Outlook, a CRM's copy of one). The subject is the title, the sender by name with the address
  quiet, To and Cc as their own lines, the text in paragraphs.
- chat: a conversation (Slack, Teams, WhatsApp, Telegram, Intercom, LinkedIn, X messages). Turns by who said them.
- notification: a phone notification or an alert. The app, the time, its title and text once each.
- card: an item with a state (an issue, a task, a deal, a payment, a doc comment, meeting notes). Its title, where it
  is ("owner/repo #12"), a state, who made it, why it reached the owner, the text rendered.

A connector declares the view of each of its kinds in VIEWS (and the app its links open in, APP); a built-in kind is
in BUILT_IN. tests/test_message_view.py fails any connector kind without one, and checks every view against the rules
below on made-up data. The rules (docs/adding-a-source.md, "How a message reads"):

1. No raw ids, Unix timestamps, codes or internal type names on screen (a connector's read_as says its service's codes
   in plain words, also for events stored with them); never an app's package id (android_text_shown).
2. Nothing said twice: the title, the header, the details and the body each say something the others don't.
3. Markup renders: markdown, Slack's mrkdwn and HTML (sanitized). No literal ** or <url|label> brackets.
4. People by name where a name is known, and the real author, not the bot that sent the notification. A bare address
   shows by the Graph's name for it wherever a sender shows (address_names); the address only when no name is known.
   The source's own name for an address comes first (sender_name), and a relay or bot address never shows outside email.
5. A short title, whole, never cut mid-word by the source.
6. Long bodies fold behind Show more (the dashboard does that).
7. "Open in …" sits left, under the content, for every kind that has a link (list rows too: list_row).
8. A meeting transcript reads as speaker turns with times of day, never its raw "[0:00:00]" stamps (transcript_turns).
"""
import datetime as dt
import email.utils
import json
import re
import sqlite3

from machine.graph import core as graph
from machine import own_addresses
from machine import kinds, quotes, reactions, services
from machine.cards import group_sender
from machine.sources.android import android_app_shown, android_text_shown
from machine.sources.slack import slack_plain
from machine.store import graph_identifiers
from machine.text import UNREADABLE, _address, intercom_note
from machine.mail_senders import addresses, chat_named, recipients, relay, shared_address

VIEWS =('email', 'chat', 'notification', 'card')

BUILT_IN = {'gmail.message': 'email', 'ms_graph.message': 'email', 'outlook.message': 'email', 'imap.message': 'email',
            'salesflare.email': 'email', 'fleet.email': 'email',
            'slack.message': 'chat', 'whatsapp.message': 'chat', 'whatsapp.call': 'chat', 'telegram.message': 'chat', 'signal.message': 'chat', 'imessage.message': 'chat', 'fleet.message': 'chat',
            'fleet.intercom': 'chat',
            'android.notification': 'notification', 'android.call': 'notification', 'gateway.alert': 'notification', 'machine.system_log': 'notification',
            'calendar.event': 'card', 'outlook.event': 'card', 'ms_graph.event': 'card', 'salesflare.meeting': 'card',
            'meeting.notes': 'card', 'meeting.transcript': 'card', 'machine.fault': 'card', 'machine.parked_fix': 'card',
            'machine.moved': 'card', 'fleet.request': 'card'}


def text_only(item):
    """An email whose saved text is all there is to show: only Gmail's HTML can be read live (MailApp.email_view), so
    the page doesn't ask for an Outlook or IMAP one's."""
    return {'text_only': True} if 'email' in (item['kind'], item.get('view')) else {}


# The app a built-in kind's link opens in ("Open in Salesflare"); a connector names its own in APP
BUILT_IN_APP = {'gmail': 'Gmail', 'salesflare': 'Salesflare', 'slack': 'Slack', 'whatsapp': 'WhatsApp', 'telegram': 'Telegram',
                'calendar': 'Calendar', 'outlook': 'Outlook', 'ms_graph': 'Outlook'}

# Body formats the dashboard renders (events-email.js msgMarkdown): markdown, or plain text
MARKDOWN_KINDS = {'github.notification', 'github.ci', 'github.check', 'shortcut.move', 'trello.action', 'slack.message', 'whatsapp.message',
                  'telegram.message', 'teams.message', 'fleet.message', 'docs.comment', 'docs.mention', 'docs.suggestion',
                  'notion.comment', 'notion.mention', 'notion.task', 'notion.page', 'linear.issue', 'linear.mention', 'linear.comment',
                  'linear.review', 'linear.triage', 'linear.due', 'todoist.task', 'ticktick.task', 'zoom.summary', 'google_meet.notes', 'teams.notes', 'granola.notes', 'fireflies.notes', 'notion.notes', 'notion.transcript', 'meeting.notes',
                  'obsidian.note'}

# A Markdown task in a note ('- [ ] Call Pat', '- [x] Book the van'): its box, shown as one
TASK_BOX = re.compile(r'(?m)^([^\S\n]*[-*+]\s+)\[([ xX])\]\s+')


def _connector(kind):
    from machine.sources.connectors import load_connector  # here: the store loads before the connector registry
    service = str(kind).split('.')[0] if '.' in str(kind) else ''
    try:
        return load_connector(service) if service else None
    except Exception:  # a broken plugin never stops a message from reading
        return None


def view_of(kind):
    """The view an event kind reads in: BUILT_IN, else its connector's VIEWS, else a card."""
    if kind in BUILT_IN:
        return BUILT_IN[kind]
    plugin = _connector(kind)
    return (getattr(plugin, 'VIEWS', None) or {}).get(kind, 'card')


def app_of(kind, url=''):
    """The app a message's link opens in, by name ("GitHub"), or '' when there is none to name (then "Open original")."""
    service = str(kind).split('.')[0]
    if service == 'gmail' and re.match(r'https://outlook\.', str(url or '')):
        return 'Outlook'
    if service in BUILT_IN_APP:
        return BUILT_IN_APP[service]
    app = getattr(_connector(kind), 'APP', '') or ''
    if isinstance(app, dict):  # by the link's host: {'docs.google.com': 'Google Docs', 'sharepoint.com': 'OneDrive'}
        host = (re.match(r'https://([^/:]+)', str(url or '')) or [None, ''])[1].lower()
        return next((name for end, name in app.items() if host == end or host.endswith('.' + end)), '')
    return str(app)


def same(a, b):
    """Two texts that say the same thing (case, spaces and punctuation aside)."""
    norm = lambda s: re.sub(r'[\W_]+', ' ', str(s or '').casefold()).strip()
    return bool(norm(a)) and norm(a) == norm(b)


# A chat's photo, video or file without a caption is stored as the words "Sent image" (WhatsApp), "Sent a photo"
# (Telegram, Signal): the viewer shows what it is as a media chip instead of those words (media). The body keeps
# them for everything else that reads it (the to-do's chat, the model).
MEDIA = {'image': 'photo', 'photo': 'photo', 'view-once media': 'photo', 'video': 'video', 'gif': 'video', 'video note': 'video',
         'animation': 'video', 'audio': 'audio', 'voice': 'voice', 'ptt': 'voice', 'voice note': 'voice', 'sticker': 'sticker'}
MEDIA_KINDS = {'whatsapp.message', 'telegram.message', 'signal.message', 'imessage.message'}


def media_shown(kind, m, body):
    """{'media': what a chat message sent ('photo', 'video', 'audio', 'voice', 'sticker' or 'file'), 'media_only':
    True when its text is only the source's "Sent …" placeholder for it}, or {} when it sent none. A caption is
    text of its own and reads under the chip."""
    sent = str(m.get('media_type') or '').strip().lower().replace('_', ' ')
    if kind not in MEDIA_KINDS or not sent:
        return {}
    only = bool(re.fullmatch(r'Sent (?:an? )?' + re.escape(sent), str(body or '').strip(), re.I))
    return {'media': MEDIA.get(sent, 'file'), **({'media_only': True} if only else {})}


LINKEDIN_MEDIA_NOTES = {'photo': 'Photo attached', 'video': 'Video attached', 'voice': 'Voice message attached'}


def attachment_notes(kind, metadata):
    """Source words describing what came with the message, for AI readers that don't see its file chips."""
    if kind != 'linkedin.message':
        return []
    labels = {'file': 'File attached', 'post': 'Shared post', 'profile': 'Shared profile', 'forwarded': 'Forwarded message'}
    return [f"{labels[a['kind']]}: {a['name']}" if 'name' in a else LINKEDIN_MEDIA_NOTES[a['kind']]
            for a in metadata.get('attachments', ())]


def chat_caption(kind, body, metadata):
    """The reader's old placeholder is not a caption."""
    if kind == 'linkedin.message' and body:
        if metadata.get('attachment_fallback'):
            return body.split('\n\n', 1)[0] if body.startswith('Subject: ') else ''
        if body == '[attachment]' or body.startswith('Subject: ') and body.endswith('\n\n[attachment]'):
            return body.removesuffix('[attachment]').rstrip()
    return body


def drop_repeats(body, *said):
    """The body without leading lines that repeat something already shown (the title, the sender)."""
    lines = str(body or '').split('\n')
    while lines and (not lines[0].strip() or any(same(lines[0], s) for s in said if s)):
        lines.pop(0)
    return '\n'.join(lines)


# A body that starts with mail headers ("From: Sam Lee <sam@x.example>", "To: …"), as a CRM's copy of an email does: they
# go to the header and leave the text. Only a block of them at the very top with From or To among them, ended by a blank line.
HEADER = re.compile(r'^(From|To|Cc|Bcc|Reply-To|Date|Sent|Subject):[ \t]*(.*)$', re.I)


def header_lines(body):
    """({'from': [...], 'to': [...], ...}, the rest of the body) or ({}, body) when it doesn't start with header lines."""
    lines = str(body or '').replace('\r\n', '\n').split('\n')
    found, n = {}, 0
    for line in lines:
        m = HEADER.match(line)
        if not m:
            break
        found.setdefault(m[1].lower(), []).append(m[2].strip())
        n += 1
    if not n or not {'from', 'to'} & set(found) or (n < len(lines) and lines[n].strip()):
        return {}, body
    return found, '\n'.join(lines[n:]).strip('\n')


# A name-less address: "ann@client.com" or "<ann@client.com>", nothing else
BARE = re.compile(r'\s*<?([\w.+-]+@[\w-]+(?:\.[\w-]+)+)>?\s*')


def _local_part_name(name, address):
    local, at, domain = address.partition('@')
    # Shared inbox labels may be capitalized; keep a real one-word name such as "Sam" at sam@.
    return bool(at and name and (name == local or
                name.casefold() == local.casefold() and shared_address(address, domain.split('.')[0])))


def _unnamed_address(part):
    # A bare address or a header repeating its local part as its name. Leave quoted names with commas alone.
    if m := BARE.fullmatch(part):
        return m[1]
    name, angle, tail = part.rpartition('<')
    if angle and (m := BARE.fullmatch(angle + tail)) and name.count('"') != 1 and _local_part_name(name.strip().strip('"'), m[1]):
        return m[1]
    return ''


def bare_addresses(*values):
    """The addresses in these From/To/Cc fields (or source lines' who) that carry no name, lowercased."""
    return {a.lower() for v in values for part in str(v or '').split(',') if (a := _unnamed_address(part))}


def address_names(db, addresses, *, people=None):
    """The Graph's name for each of these addresses (lowercased), for the people one is known for: never an address,
    nor a source's own name ("Slack", "Stripe": graph.SOURCE_NAMES), as the name. Empty without a Graph. Used wherever
    a sender shows: the viewer, a to-do's source line, the rows of "Checked N messages". When the caller already
    found unique Graph people for these addresses (address_people), their owner-added contact addresses work too."""
    addresses = sorted({str(a).lower() for a in addresses if a})
    if not addresses:
        return {}
    wanted = sorted({'email:' + a for a in addresses})
    asked = (json.dumps(wanted),)
    contacts = {}
    for address, person in (people or {}).items():
        contacts.setdefault(person['node'], []).append(address)
    try:
        rows = [*db.execute("SELECT * FROM graph_nodes WHERE kind='person' AND id IN (SELECT value FROM json_each(?))", asked),
                *graph_identifiers.rows(db, 'n.*', wanted, "SELECT n.* FROM graph_nodes n, json_each(n.info,'$.identifiers') j "
                                        "WHERE n.kind='person' AND j.value IN (SELECT value FROM json_each(?))", asked)]
        if extra := contacts.keys() - {r['id'] for r in rows}:
            rows.extend(db.execute("SELECT * FROM graph_nodes WHERE kind='person' AND id IN (SELECT value FROM json_each(?))",
                                   (json.dumps(sorted(extra)),)))
    except sqlite3.OperationalError:
        return {}  # no graph yet
    names, contact_names = {}, {}
    for row in rows:
        name = str(row['name'] or '').strip()
        if not display_name(name) or name in graph.SOURCE_NAMES:
            continue
        try:
            info = json.loads(row['info'] or '{}')
            if info.get('name_from_address'):
                continue
            ids = {row['id'], *(info.get('identifiers') or ())}
        except (ValueError, AttributeError):
            ids = {row['id']}
        if any(_local_part_name(name, i[6:]) for i in ids if i.startswith('email:')):
            continue
        for i in ids & set(wanted):
            names.setdefault(i[6:], name)
        for address in contacts.get(row['id'], ()):
            if display_name(name, address):
                contact_names[address] = name
    return {**contact_names, **names}


# Where a source puts a sender's name when its `from` is an address (or empty), in the order they are read
NAME_KEYS = ('sender_display', 'from_name', 'contact_name', 'sender_name', 'user_name', 'customer_name')


# A service's id for a person or a thing: 24 hex digits (Trello), a uuid (Shortcut)
RAW_ID = re.compile(r'[0-9a-f]{24}|[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}', re.I)


def display_name(name, address=''):
    """A supplied name, or '' for an address, a connector ID or a label repeating the email's local part."""
    name = ' '.join(str(name or '').split())
    return name if '@' not in name and not RAW_ID.fullmatch(name) and not _local_part_name(name, address) else ''


def address_label(name, address, names):
    """An email participant's supplied name, known Graph name, or whole address."""
    return display_name(name, address) or names.get(address.lower()) or address


def sender_name(kind, m):
    """Who sent a message, by name (rule 4), for every source: the name in `from` ("Sam Lee <sam@x.example>"), else
    the name the source gives beside it (NAME_KEYS: Intercom's from_name, a chat's sender_display), the address only
    when there is no name. A relay or bot address (Intercom's operator+…@intercom.io, a noreply) stands in for someone
    and never shows outside email: the conversation's customer by name when the source names one, else the bot or
    teammate by the name the source gives ("Fin"), else nothing."""
    raw = ' '.join(str(m.get('from') or '').split())
    if RAW_ID.fullmatch(raw):  # a service's own id for someone (Trello, Shortcut): never a name
        raw = ''
    if kind in INTERCOM_KINDS and not m.get('sender_display') and (customer := intercom_customer(m)):
        return customer  # also when a teammate or a bot opened it
    name, address = email.utils.parseaddr(raw) if '@' in raw or '<' in raw else (raw, '')
    address = address or _address(m.get('from_email'))
    name = display_name(name.strip().strip('"'), address)
    other = next((n for k in NAME_KEYS if (n := display_name(m.get(k), address))), '')
    if relay(address) and view_of(kind) != 'email':
        contact = _address(m.get('contact_email'))
        return display_name(m.get('contact_name'), contact) or (contact if not relay(contact) else '') or name or other
    return name or other or (address if '@' in address else '')


def went_to(kind, m, names=None):
    """Who the owner's own message went to, by name, for every source: a chat by its own name (the other person's, a
    group's), a mail by the first person in To, else the people in `to` (three at most, then "+2"). names:
    {address: name} known from elsewhere; an address only when there is no name, '' when nothing says who."""
    names, chat, mail = names or {}, chat_named(m), view_of(kind) == 'email'
    if chat and view_of(kind) == 'chat':
        return chat
    said = [address_label(n, a, names) for n, a in addresses(m.get('to'))]
    if mail:
        first = _address(m.get('to'))
        return said[0] if said and addresses(m.get('to'))[0][1] == first else names.get(first) or first or chat
    if not said and view_of(kind) == 'chat':
        said = [' '.join(p.split()) for p in recipients(m.get('to'))]
    return ', '.join(said[:3] + ([f'+{len(said) - 3}'] if len(said) > 3 else [])) or chat


def row_names(rows):
    """{address: name} as the senders of these messages give it, beside it or in their From."""
    names = {}
    for r in rows:
        m = r['metadata'] if isinstance(r['metadata'], dict) else json.loads(r['metadata'] or '{}')
        shown = re.sub(r'\s*<[^>]+>', '', str(m.get('from') or '')).strip().strip('"')
        address = _address(m.get('from')) or _address(m.get('from_email'))
        if address and shown and '@' not in shown:
            names[address] = shown
    return names


def named(value, names):
    """A From/To/Cc field for display: "Name <address>" when the Graph names an otherwise unnamed address;
    the address alone when a placeholder was the only name."""
    def one(part):
        address = _unnamed_address(part)
        if not address:
            return part
        name = names.get(address.lower())
        shown = f'{name} <{address}>' if name else address
        return part if not name and BARE.fullmatch(part) else (' ' if part.startswith(' ') else '') + shown
    return ','.join(one(part) for part in str(value or '').split(',')) if value else value


def _person(node_id, info):
    """{'node': a Graph person's id, 'pic': their photo as their Graph page shows it (one saved on this Machine,
    api/person-photo), left out when they have none or only one from outside}."""
    try:
        photo = str(((json.loads(info or '{}') or {}).get('profile') or {}).get('photo') or '')
    except (ValueError, AttributeError):
        photo = ''
    return {'node': node_id, **({'pic': photo} if graph.PICTURE.fullmatch(photo) else {})}


# A conversation's id at its source (each with an index on it, core.py) and who wrote a message in it
_CONVERSATION, _SENDER = ('channel_id', 'chat_id'), ('user_id', 'sender_id')


def _earlier_person(db, row, m):
    """The people the Graph linked the latest earlier message in the same conversation to: in a one-to-one chat any of
    them (the owner's own too: it is with them), in a group or channel one from the same sender (its latest 200 linked
    ones at most). One read by the conversation's index alone (the +s keep SQLite off the account's, a walk over all its
    messages); [] for a conversation the Graph has linked nothing in yet (a new one)."""
    key = next((k for k in _CONVERSATION if isinstance(m.get(k), str) and m[k]), None)
    sender = next((m[k] for k in _SENDER if isinstance(m.get(k), str) and m[k]), None)
    group = in_group(row['kind'], m)
    if not key or group and not sender:
        return []
    # the sender is compared here, as each row opens: a sealed Machine's SQL sees only the plain keys (message_seal)
    for earlier in db.execute(f"SELECT e.id,e.metadata FROM events e WHERE json_extract(e.metadata,'$.{key}')=? AND +e.account_id=? "
                              "AND e.id<>? AND +e.occurred_at<=? AND e.deleted=0 AND EXISTS(SELECT 1 FROM graph_events x JOIN graph_nodes y "
                              "ON y.id=x.node_id AND y.kind='person' WHERE x.event_id=e.id AND x.probable=0) "
                              "ORDER BY e.occurred_at DESC,e.id DESC LIMIT 200", (m[key], row['account_id'], row['id'], row['occurred_at'])):
        if group:
            try:
                theirs = json.loads(earlier['metadata'] or '{}')
            except (TypeError, ValueError):
                continue
            if not isinstance(theirs, dict) or next((theirs[k] for k in _SENDER if isinstance(theirs.get(k), str) and theirs[k]), None) != sender:
                continue
        return db.execute("SELECT n.id,n.info FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id AND n.kind='person' "
                          'WHERE g.event_id=? AND g.probable=0', (earlier['id'],)).fetchall()
    return []


def _not_linked_yet(db, event_ids):
    """event_people's rows for messages the Graph hasn't linked yet (it links each one on its next build, so a
    conversation's newest has none and opened without its person): the person the Graph linked on the conversation's
    earlier messages (_earlier_person); in a conversation it linked nothing in yet, the people whose identifiers its
    parties are, read as the build reads them (graph.event_parties, every source's), so a Slack member matched by their
    email, a chat number or an address finds the same person the build will. Never a guess; a message it linked to
    nobody stays so."""
    ids = [int(i) for i in event_ids]
    if not ids:
        return []
    # linked to a person: one tied to a project or organization alone (the owner's send kept before its synced copy) is
    # still with the conversation's person
    linked = {r[0] for r in db.execute("SELECT DISTINCT g.event_id FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id AND n.kind='person' "
                                       'WHERE g.event_id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))}
    found, out = {}, []
    nobody = graph.Owner({})  # the owner's own identities are no person in the Graph: they find no one either way
    for row in db.execute('SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE id IN (SELECT value FROM json_each(?)) AND deleted=0', (json.dumps(ids),)):
        if row['id'] in linked:
            continue
        try:
            m = json.loads(row['metadata'] or '{}')
        except (TypeError, ValueError):
            continue
        if not isinstance(m, dict):
            continue
        earlier = _earlier_person(db, row, m)
        if earlier:
            out += [{'event_id': row['id'], 'id': p['id'], 'info': p['info']} for p in earlier]
        else:
            found[row['id']] = graph.event_parties(row['kind'], m, nobody)[1]
    every = sorted({i for got in found.values() for i in got})
    if not every:
        return out
    try:
        people = db.execute("SELECT g.identifier,n.id,n.info FROM graph_identifiers g JOIN graph_nodes n ON n.id=g.node_id "
                            "WHERE g.identifier IN (SELECT value FROM json_each(?)) AND n.kind='person'", (json.dumps(every),)).fetchall()
    except sqlite3.OperationalError:  # a database without the lookup table: their next build links them
        return out
    by = {}
    for p in people:
        by.setdefault(p['identifier'], {})[p['id']] = p['info']
    return out + [{'event_id': event_id, 'id': node, 'info': info}
            for event_id, got in found.items() for node, info in {n: i for a in got for n, i in by.get(a, {}).items()}.items()]


QUOTE_REACH = 500  # a chat's messages before a reply that its quote is looked for in, newest first


def quoted_messages(db, rows):
    """{event id: {'to', 'from', 'said', 'event_id'}} for the chat messages among `rows` that quote an earlier one kept
    here (machine/quotes.py): who said it ('You' for the owner) and its first line, for the block on top of the bubble.
    Looked for in the same account and chat, among the QUOTE_REACH messages up to the reply (one read per chat, by the
    events_chat index). A quote of a message not kept here, or deleted, is left out."""
    wanted = {}
    for r in rows:
        m = json.loads(r['metadata']) if isinstance(r['metadata'], str) else r['metadata']
        to = quotes.of(r['kind'], m)
        if to and m.get('chat_id'):
            wanted.setdefault((r['account_id'], r['kind'], str(m['chat_id'])), []).append((r['id'], r['occurred_at'], to))
    found = {}
    for (account, kind, chat), asks in wanted.items():
        near = db.execute("SELECT id,body,metadata,deleted FROM events WHERE json_extract(metadata,'$.chat_id')=? AND account_id=? "
                          'AND kind=? AND occurred_at<=? ORDER BY occurred_at DESC LIMIT ?',
                          (chat, account, kind, max(at for _, at, _ in asks), QUOTE_REACH)).fetchall()
        kept = [(row, json.loads(row['metadata'])) for row in near]
        for event_id, _, to in asks:
            hit = next(((row, m) for row, m in kept if row['id'] != event_id and quotes.same(kind, reactions.key_of(m), to)), None)
            if hit and not hit[0]['deleted'] and (said := quotes.line(hit[0]['body'])):
                found[event_id] = {'to': to, 'from': 'You' if hit[1].get('from_me') else str(hit[1].get('sender_display') or hit[1].get('from') or '')[:300],
                                   'said': said, 'event_id': hit[0]['id']}
    return found


def event_people(db, event_ids):
    """{event id: _person} for the messages that are with one person the Graph knows (not a guess): the Inbox's rows and
    the reply window's head (their photo, their Graph page). A message newer than the Graph's last build finds them by
    its identities (_not_linked_yet). None for a group, someone the Graph doesn't know yet, or before the Graph is built."""
    try:
        rows = db.execute("SELECT DISTINCT g.event_id,n.id,n.info FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id "
                          "WHERE g.event_id IN (SELECT value FROM json_each(?)) AND g.probable=0 AND n.kind='person'",
                          (json.dumps([int(i) for i in event_ids]),)).fetchall()
    except sqlite3.OperationalError:  # no Graph built yet
        return {}
    rows = [*rows, *_not_linked_yet(db, set(event_ids) - {row['event_id'] for row in rows})]
    team = intercom_team(db, {row['event_id'] for row in rows})
    people = {}
    for row in rows:
        if row['id'] not in team.get(row['event_id'], ()):
            people.setdefault(row['event_id'], []).append(row)
    return {event_id: _person(found[0]['id'], found[0]['info']) for event_id, found in people.items() if len(found) == 1}


def intercom_team(db, event_ids):
    """{event id: Graph person ids of the teammates on it} for the Intercom conversations among these: a conversation a
    teammate opened is linked to them too (its first author), but it is with its customer, never the teammate, so their
    photo and page are not its. By the teammates' addresses (admin_emails, and the opener's when the team opened it)."""
    if not event_ids:
        return {}
    found = db.execute('SELECT id,metadata FROM events WHERE id IN (SELECT value FROM json_each(?)) AND kind IN (?,?)',
                       (json.dumps(sorted(event_ids)), *INTERCOM_KINDS)).fetchall()
    addresses_of = {}
    for row in found:
        try:
            m = json.loads(row['metadata'] or '{}')
        except ValueError:
            continue
        if not isinstance(m, dict):
            continue
        admins = m.get('admin_emails') if isinstance(m.get('admin_emails'), dict) else {}
        mine = {str(a).strip().lower() for a in admins.values() if '@' in str(a)}
        if intercom_opener(m)[0] != 'customer':
            mine.add(email.utils.parseaddr(str(m.get('from') or ''))[1].lower())
        mine.discard(str(m.get('contact_email') or '').strip().lower())
        addresses_of[row['id']] = {'email:' + a for a in mine if '@' in a}
    every = sorted({a for got in addresses_of.values() for a in got})
    if not every:
        return {}
    try:
        nodes = db.execute('SELECT identifier,node_id FROM graph_identifiers WHERE identifier IN (SELECT value FROM json_each(?))',
                           (json.dumps(every),)).fetchall()
    except sqlite3.OperationalError:  # no index yet: as before
        return {}
    by = {}
    for identifier, node in nodes:
        by.setdefault(identifier, set()).add(node)
    return {event_id: {n for a in got for n in by.get(a, ())} for event_id, got in addresses_of.items()}


def event_photos(db, event_ids):
    """{event id: photo} of event_people's, for the ones with a photo."""
    return {k: v['pic'] for k, v in event_people(db, event_ids).items() if 'pic' in v}


def chat_person(kind, m):
    """Stable address of a chat sender. A WhatsApp hidden ID is a key, never a phone number."""
    sender = str(m.get('sender_id') or '')
    if kind == 'whatsapp.message':
        jid = re.fullmatch(r'([0-9]{5,20})(?::[0-9]+)?@(s\.whatsapp\.net|lid)', sender)
        if jid:
            return {'key': jid[1] + '@' + jid[2], **({'addr': '+' + jid[1]} if jid[2] == 's.whatsapp.net' else {})}
    if kind == 'telegram.message' and sender.isdigit():
        return {'key': sender}
    if kind == 'slack.message' and re.fullmatch(r'[UW][A-Z0-9]{6,20}', str(m.get('user_id') or '')):
        return {'key': m['user_id']}
    return {}


def mail_people(db, items, own):
    """The Graph target (if unique) and owner flag for the addresses that appear in each email header."""
    fields = ('from', 'to', 'cc', 'bcc', 'reply_to')
    collected = [{a for k in fields for _, a in addresses(o.get(k))} for o in items]
    nodes = address_people(db, {a for got in collected for a in got})
    for o, got in zip(items, collected):
        people = {a: {'mine': True} if a in own else nodes[a] for a in got if a in own or a in nodes}
        if people:
            o['people'] = people


def slack_mentions(db, user_ids):
    """A native Slack mention links only to a unique Graph identity, including the member's known email."""
    if not user_ids:
        return {}
    args = (json.dumps(['slack:' + i for i in sorted(user_ids)]),)
    try:
        rows = db.execute("WITH ids AS (SELECT value id FROM json_each(?)), aliases AS (SELECT id,id AS alias FROM ids "
                          "UNION SELECT id,'email:'||lower(email) FROM ids JOIN identity_names ON identifier=id WHERE email<>'') "
                          "SELECT a.id,n.id FROM aliases a JOIN graph_identifiers i ON i.identifier=a.alias "
                          "JOIN graph_nodes n ON n.id=i.node_id AND n.kind='person'", args)
        nodes = {}
        for identifier, node in rows:
            nodes.setdefault(identifier[6:], set()).add(node)
        return {i: next(iter(found)) for i, found in nodes.items() if len(found) == 1}
    except sqlite3.OperationalError:
        return {}


def whatsapp_mention_nodes(db, metadatas):
    """{'wa:<number>': Graph person} for the WhatsApp mentions (metadata 'mentions') a unique person has."""
    ids = sorted({str(x.get('id')) for m in metadatas for x in (m.get('mentions') or ()) if isinstance(x, dict) and x.get('id')})
    if not ids:
        return {}
    try:
        rows = db.execute("SELECT i.identifier,n.id FROM graph_identifiers i JOIN graph_nodes n ON n.id=i.node_id AND n.kind='person' "
                          'WHERE i.identifier IN (SELECT value FROM json_each(?))', (json.dumps(ids),))
        nodes = {}
        for identifier, node in rows:
            nodes.setdefault(identifier, set()).add(node)
        return {i: next(iter(found)) for i, found in nodes.items() if len(found) == 1}
    except sqlite3.OperationalError:
        return {}


def whatsapp_mention_view(body, mentions, nodes):
    """A WhatsApp message's display body with its mentions ("@Name", as the sync named them) in numbered slots, each
    shown as a mention: their Graph page when one person has their number (nodes), else the name styled alone."""
    named = {'@' + str(x['name']): x for x in mentions or () if isinstance(x, dict) and x.get('name')}
    if not named or '@' not in body:
        return {}
    people = []

    def slot(m):
        x = named[m[0]]
        people.append({'label': m[0], **({'node': nodes[x['id']]} if x.get('id') in nodes else {})})
        return f'{len(people) - 1}'

    clipped = body[:20000].replace('', '').replace('', '')
    shown = re.sub('|'.join(re.escape(n) for n in sorted(named, key=len, reverse=True)), slot, clipped)
    return {'mention_body': shown, 'mentions': people} if people else {}


def mention_view(body, names, nodes):
    """An alternate display body with numbered slots for native mentions. Source text can't supply those slots."""
    if not nodes or '<@' not in body:
        return {}
    people = []

    def mention(user, label):
        if user not in nodes:
            return label
        people.append({'node': nodes[user], 'label': label})
        return f'\ue000{len(people) - 1}\ue001'

    clipped = body[:20000].replace('\ue000', '').replace('\ue001', '')
    # Code examples keep the existing display text without gaining an interactive control.
    chunks = re.split(r'(```[\s\S]*?(?:```|$)|`[^`\n]+`)', clipped)
    shown = ''.join(graph.slack_text_named(chunk, names, mention=mention if i % 2 == 0 else None)
                    for i, chunk in enumerate(chunks))
    return {'mention_body': mrkdwn(shown)[:20000], 'mentions': people} if people else {}


def intercom_people(db, items, rows, own, intercom_ids):
    """Identify Intercom turns where their address is available from the source."""
    for o, row in zip(items, rows):
        if row['kind'] not in INTERCOM_KINDS or not o.get('turns'):
            continue
        m = json.loads(row['metadata'])
        contact = str(m.get('contact_email') or '').lower()
        admins = m.get('admin_emails') or {}
        addresses = m.get('author_addresses') or {}
        owner = own | {email for admin, email in admins.items() if admin in intercom_ids}
        people = address_people(db, {contact, *addresses.values()} - {''})
        for turn in o['turns']:
            name = turn['from']
            addr = addresses.get(name, contact if turn['role'] == 'customer' and name in {m.get('contact_name'), contact} else '')
            if addr in owner:
                turn['from'] = 'You'
            elif addr:
                turn['person'] = {'addr': addr, 'key': addr, **people.get(addr, {})}


def address_people(db, addresses):
    """{address: _person} for the email addresses one Graph person has (graph.people_by_email): the reply window's
    people, each opening their Graph page. An address two people share opens neither; one the Graph doesn't know is left
    out (shown without a link)."""
    try:
        found = graph.people_by_email(db, addresses)
    except sqlite3.OperationalError:  # no Graph built yet
        return {}
    nodes = {}
    for node_id, address in found:
        nodes.setdefault(address, set()).add(node_id)
    one = {a: next(iter(n)) for a, n in nodes.items() if len(n) == 1}
    info = dict(db.execute('SELECT id,info FROM graph_nodes WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(set(one.values()))),)).fetchall())
    return {a: _person(n, info.get(n)) for a, n in one.items()}


def _salesflare_fields(text, metadata):
    """A stored CRM email's envelope."""
    headers, _ = header_lines(text)
    return {k: headers.get(k) or metadata.get(k) for k in ('from', 'to', 'cc', 'bcc')}


def salesflare_people(db, rows, accounts, own):
    """Read the CRM's team mail headers already kept in the body. Return the other person's name, address and Graph
    link. Match by address, never by a display name or a Graph event link (an event can link several participants).
    The Inbox and the conversation viewer use the same person."""
    rows = [r for r in rows if r['kind'] == 'salesflare.email']
    if not rows:
        return {}
    config = {'accounts': accounts, 'owner_emails': own}
    domains = own_addresses.detected_domains(None, config) | own_addresses.domains(db)
    team = own_addresses.team(db, config)
    parsed = {}
    for r in rows:
        m = r['metadata'] if isinstance(r['metadata'], dict) else json.loads(r['metadata'] or '{}')
        fields = _salesflare_fields(r['body'], m)
        sender = next(iter(addresses(fields['from'])), ('', ''))
        recipients = [p for k in ('to', 'cc', 'bcc') for p in addresses(fields[k])]
        contacts = {str(c.get('email') or '').strip().lower(): c.get('name')
                    for c in m.get('contacts') or () if isinstance(c, dict)}
        outside = [p for p in (sender, *recipients) if p[1] and p[1] not in own and p[1] not in team
                   and own_addresses.email_domain(p[1]) not in domains]
        fallback = next((p for p in recipients if p[1] not in own), sender) if r['mine'] else sender
        other = next((p for p in outside if p[1] in contacts), outside[0] if outside else fallback)
        parsed[r['id']] = (contacts.get(other[1]) or other[0], other[1])
    found = {address for _, address in parsed.values() if address}
    names = address_names(db, found)
    nodes = address_people(db, found)
    return {
        event_id: {'name': address_label(name, address, names), 'line': address, **nodes.get(address, {})}
        for event_id, (name, address) in parsed.items()
    }


def salesflare_participants(db, event_id, own):
    """The collected CRM email's sender and recipients by address, excluding the owner's addresses."""
    row = db.execute("SELECT body,metadata FROM events WHERE id=? AND kind='salesflare.email' AND deleted=0", (event_id,)).fetchone()
    if not row:
        return {}
    fields = _salesflare_fields(row['body'], json.loads(row['metadata'] or '{}'))
    people = {}
    for value in fields.values():
        for name, address in addresses(value):
            if address not in own:
                people.setdefault(address, name)
    return people


def conversation_info(db, event_ids, limit=20):
    """The reply window's Conversation info, from the links the Graph already has for these messages (a conversation's),
    never a guess (probable): 'people' as a to-do's chip names them (graph.card_people: role, organization, photo), the
    'orgs' and open 'projects' they and the messages are on, and the to-dos on these messages or on their people's
    ('todos', open ones newest first, then the latest done ones with 'done'). A part with nothing is left out."""
    ids = sorted({int(i) for i in event_ids})
    if not ids:
        return {}
    try:
        people = graph.card_people(db, ids, limit)[0]
        nodes = db.execute("SELECT DISTINCT n.id,n.kind,n.name,n.info FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id "
                           "WHERE g.probable=0 AND g.event_id IN (SELECT value FROM json_each(?)) AND (n.kind='org' OR n.kind='project' "
                           "AND json_extract(n.info,'$.closed_at') IS NULL) ORDER BY n.strength DESC", (json.dumps(ids),)).fetchall()
    except sqlite3.OperationalError:  # no Graph built yet
        return {}
    orgs = {p['org']['id']: p['org'] for p in people if p.get('org')}
    for n in nodes:
        if n['kind'] == 'org':
            logo = graph.enrichment.node_picture(n['info'], 'logo')
            orgs.setdefault(n['id'], {'id': n['id'], 'name': n['name'], **({'logo': logo} if logo else {})})
    projects = {n['id']: {'id': n['id'], 'name': n['name']} for n in nodes if n['kind'] == 'project'}
    try:  # and the ones its messages were filed under
        for pid, name in db.execute('SELECT DISTINCT p.id,p.name FROM event_projects e JOIN projects p ON p.id=e.project_id '
                                    'WHERE p.closed_at IS NULL AND e.event_id IN (SELECT value FROM json_each(?))', (json.dumps(ids),)):
            projects.setdefault(f'project:{pid}', {'id': f'project:{pid}', 'name': name})
    except sqlite3.OperationalError:
        pass
    todos = []
    try:
        on = ('EXISTS(SELECT 1 FROM json_each(s.event_ids) j WHERE j.value IN (SELECT value FROM json_each(?)) OR j.value IN '
              '(SELECT event_id FROM graph_events WHERE node_id IN (SELECT value FROM json_each(?))))')
        args = (json.dumps(ids), json.dumps([p['id'] for p in people]))
        marks = ','.join('?' for _ in graph.OPEN_CARD)
        todos = [dict(r) for r in db.execute(f'SELECT s.id,s.title FROM suggestions s WHERE s.status IN ({marks}) AND {on} '
                                             'ORDER BY s.created_at DESC LIMIT ?', (*graph.OPEN_CARD, *args, limit))]
        todos += [{**dict(r), 'done': True} for r in db.execute(f"SELECT s.id,s.title FROM suggestions s WHERE s.status='completed' AND {on} "
                                                                'ORDER BY s.created_at DESC LIMIT ?', (*args, limit))]
    except sqlite3.OperationalError:
        pass  # a bare graph without the assistant's tables
    found = {'people': people, 'orgs': list(orgs.values()), 'projects': list(projects.values()), 'todos': todos}
    return {k: v[:limit] for k, v in found.items() if v}


GROUP_CHATS = ('group', 'meeting', 'channel')  # a chat_kind with more than one other person (Telegram, Signal, Teams)


def in_group(kind, m):
    """Whether a chat message is in a group or a channel, not with one person: the reply window's head then shows the
    group, never one member's photo or page (an email's: by the people its reply goes to, message_reply)."""
    if kind == 'slack.message':
        return not str(m.get('channel_id') or '').startswith('D')
    return m.get('chat_kind') in GROUP_CHATS or str(m.get('chat_id') or '').endswith('@g.us') or m.get('group') is True


def graph_person(db, node, pic=None):
    """{'id', 'name', 'role', 'pic'} of a Graph person as Conversation info lists them (their photo as their page shows
    it when no `pic` is given), None when the Graph lacks them."""
    row = db.execute("SELECT name,info FROM graph_nodes WHERE id=? AND kind='person'", (node,)).fetchone()
    if not row:
        return None
    role = (json.loads(row['info'] or '{}') or {}).get('role')
    pic = pic or _person(node, row['info']).get('pic')
    return {'id': node, 'name': graph.handle_shown(row['name']), **({'role': role} if role else {}), **({'pic': pic} if pic else {})}


def sender_ids(db, event_ids):
    """{event id: the sender's identifier at its source} for chat messages: 'wa:<number>' (WhatsApp's JID or hidden
    id), 'tg:<user id>', 'slack:<user id>', as chat_groups keeps a group's members. Missing when the source says none."""
    out = {}
    rows = db.execute('SELECT id,kind,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))',
                      (json.dumps([int(i) for i in event_ids]),)).fetchall() if event_ids else ()
    for row in rows:
        try:
            m = json.loads(row['metadata'] or '{}')
        except (TypeError, ValueError):
            continue
        service = str(row['kind']).split('.', 1)[0]
        if service == 'whatsapp':
            found = re.fullmatch(r'([0-9]{5,20})(?::[0-9]+)?@(?:s\.whatsapp\.net|lid)', str(m.get('sender_id') or ''))
            value = found and 'wa:' + found[1]
        elif service == 'telegram':
            value = str(m.get('sender_id') or '').isdigit() and 'tg:' + str(m['sender_id'])
        elif service == 'slack':
            value = re.fullmatch(r'[UW][A-Z0-9]{6,20}', str(m.get('user_id') or '')) and 'slack:' + m['user_id']
        else:
            value = None
        if value:
            out[row['id']] = value
    return out


def with_members(db, info, views, listed=()):
    """Conversation info for a group: everyone seen writing in it (views: its messages as event_views shows them, newest
    last), the newest writer first, each as the Graph has them (event_people: a group message links its sender alone),
    else by name with no page; then the rest by name: the members its source lists (`listed`, chat_groups.members:
    {'name', 'identifier', 'node'}) and the people conversation_info found. A listed member is a writer only by their
    identifier at the source or their Graph person, never by name: two people may share one. Never the owner."""
    ids = [v['event_id'] for v in views if isinstance(v.get('event_id'), int)]
    senders = sender_ids(db, ids)
    known = {p['id']: p for p in info.get('people') or () if p.get('id')}
    members, seen, writers = [], set(), {}
    for v in reversed(views):
        name, found = str(v.get('from') or '').strip(), v.get('person') or {}
        source = senders.get(v.get('event_id'))
        if not name or name == 'You':
            continue
        node = found.get('node')
        key = node or source or 'name:' + name.casefold()  # by name only where the source gives no id
        if key in seen:
            continue
        seen |= {key, *([source] if source else ())}
        person = node and (known.get(node) or graph_person(db, node, v.get('pic')))
        members.append({**(person or {'name': name}), **{k: found[k] for k in ('addr', 'key') if found.get(k)}})
        if source:
            writers[source] = len(members) - 1
    rest = []
    for m in listed:
        identifier = str(m.get('identifier') or '')
        person = m.get('node') and (known.get(m['node']) or graph_person(db, m['node']))
        if identifier in writers:
            at = writers[identifier]
            if person and not members[at].get('id') and person['id'] not in seen:
                members[at].update(person)  # a writer the Graph had no link for: the source's list names their node
                seen.add(person['id'])
            continue
        if (person and person['id'] in seen) or (identifier and identifier in seen):
            continue
        person = person or ({'name': m['name']} if m.get('name') else None)
        if person:
            seen |= {x for x in (person.get('id'), identifier) if x}
            service, _, key = identifier.partition(':')
            handle = str(m.get('handle') or '')
            if service == 'wa' and handle == '+' + key and key.isdigit():
                person = {**person, 'key': key + '@s.whatsapp.net', 'addr': handle}
            elif service in ('tg', 'slack'):
                person = {**person, 'key': key}
                if service == 'tg' and handle.startswith('@'):
                    person['addr'] = handle
            rest.append(person)
    rest += [p for p in info.get('people') or () if p.get('id') not in seen]
    rest.sort(key=lambda p: str(p.get('name') or '').casefold())
    return {**info, 'people': members + rest} if members or rest else info


def with_orgs(db, info):
    """Conversation info's organizations: every one the Graph has for its people (the one on their page and each they are
    a member of) and for its messages (conversation_info's), with each one's domain and logo as its node has them, so one
    named as a person is (a personal domain) listed too. One the Graph doesn't have is never shown."""
    people = [p['id'] for p in info.get('people') or () if p.get('id')]
    ids = [o['id'] for o in info.get('orgs') or ()] + [p['org']['id'] for p in info.get('people') or () if p.get('org')]
    try:
        ids += [r[0] for r in db.execute("SELECT b FROM graph_links WHERE kind='member' AND a IN (SELECT value FROM json_each(?)) "
                                         'ORDER BY strength DESC', (json.dumps(people),))]
        rows = {r['id']: r for r in db.execute("SELECT id,name,info FROM graph_nodes WHERE kind='org' AND id IN (SELECT value FROM json_each(?))",
                                               (json.dumps(ids),))}
    except sqlite3.OperationalError:  # no Graph built yet
        return info
    orgs = []
    for i in dict.fromkeys(ids):
        if i in rows:
            domain = (json.loads(rows[i]['info'] or '{}') or {}).get('domain')
            logo = graph.enrichment.node_picture(rows[i]['info'], 'logo')
            orgs.append({'id': i, 'name': rows[i]['name'], **({'domain': domain} if domain else {}), **({'logo': logo} if logo else {})})
    rest = {k: v for k, v in info.items() if k != 'orgs'}
    return {**rest, 'orgs': orgs} if orgs else rest


LINK = re.compile(r'https://[^\s<>"\'`]+')


def conversation_files(db, views, most=30):
    """{'media', 'files', 'links'}: what a conversation's messages carry (views: as event_views shows them, newest last),
    the newest first, a part with nothing left out. Its photos the Machine kept ('media', as the viewer has them), an
    email's attachments by name and type ('files', each with its message's 'event'), and the links a chat's messages say
    ('links'; an email's are mostly its sender's tracking and footer). Only what they carry; nothing is fetched."""
    media, links, ids = [], [], []
    for v in reversed(views):
        if isinstance(v.get('event_id'), int):
            ids.append(v['event_id'])
        if v.get('photo'):
            media.append(v['photo'])
        if v.get('view') != 'email':
            for u in LINK.findall(str(v.get('body') or '')):
                u = u.rstrip('.,;:!?)*_')
                if u not in links:
                    links.append(u)
    files = []
    rows = {r['id']: r for r in db.execute('SELECT id,kind,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))}
    for i in dict.fromkeys(ids):
        if i in rows and view_of(rows[i]['kind']) == 'email':
            kept = json.loads(rows[i]['metadata'] or '{}').get('attachments')
            files += [{'name': str(a['name'])[:120], 'type': str(a.get('type') or '')[:80], 'event': i}
                      for a in kept if isinstance(a, dict) and a.get('name')] if isinstance(kept, list) else []
    found = {'media': media[:most], 'files': files[:most], 'links': links[:most]}
    return {k: v for k, v in found.items() if v}


WHATSAPP_NUMBER = re.compile(r'(\d{6,15})@s\.whatsapp\.net')


def head_line(db, kind, m, node):
    """The one line under the name at the top of Conversation info: the person's number or address, as this chat has it
    (a WhatsApp chat's number) or else as the Graph knows them (node: their Graph person), an address before a number.
    None when neither has one: then the top says only the channel."""
    phone = WHATSAPP_NUMBER.fullmatch(str(m.get('chat_id') or '')) if kind == 'whatsapp.message' else None
    if phone:
        return '+' + phone[1]
    row = node and db.execute("SELECT info FROM graph_nodes WHERE id=? AND kind='person'", (node,)).fetchone()
    known = [str(i) for i in (json.loads(row['info'] or '{}') or {}).get('identifiers') or ()] if row else []
    found = next((i[6:] for i in known if i.startswith('email:')), None) or next(('+' + i[3:] for i in known if re.fullmatch(r'wa:\d{6,15}', i)), None)
    return found


def with_head_person(db, info, event_id):
    """Conversation info with the one person the reply window's head shows (event_people) first among its people, so
    their page stays a tap away now that the head opens the info: conversation_info's people leave out some (a teammate,
    card_lead.ordered)."""
    head = event_people(db, [event_id]).get(event_id)
    people = info.get('people') or []
    if not head or any(p.get('id') == head['node'] for p in people):
        return info
    person = graph_person(db, head['node'], head.get('pic'))
    return {**info, 'people': [person, *people]} if person else info


def name_only(value, names):
    """A sender outside email (a chat's, a payment's) that is only an address, by the name the graph knows for it
    (`names`, from address_names); the address when none is known."""
    m = BARE.fullmatch(str(value or ''))
    return names.get(m[1].lower(), value) if m else value


def shape_email(o, m, title):
    found, body = header_lines(o['body'])
    if found:
        o['body'] = body
        froms = found.get('from') or []
        if froms and (not o.get('from') or '<' not in o['from'] or _address(froms[0]) == _address(o['from'])):
            o['from'] = froms[0][:300]
        for key, head in (('to', 'to'), ('cc', 'cc'), ('bcc', 'bcc'), ('reply_to', 'reply-to')):
            if found.get(head) and not o.get(key):
                o[key] = ', '.join(found[head])[:500]
    # A Google Group's "'Sam Lee' via Sales" <sales@…> as people say it: Sam Lee via Sales <sales@…>
    name, cut, rest = str(o.get('from') or '').partition('<')
    shown = group_sender(name.strip().strip('"'))
    if shown != name.strip().strip('"'):
        o['from'] = shown + (' <' + rest if cut else '')
    if m.get('unreadable') in UNREADABLE:  # said in one line instead (events-message.js)
        o['unreadable'] = 'Read it in your mail app.'
    if 'UNREAD' in (m.get('labels') or ()):  # unread in the mailbox when it was collected: the reply window opens it, as Gmail does
        o['unread'] = True
    o['body'] = drop_repeats(o['body'], title)
    details_only(o)


def _domain(address):
    """The domain a mail service sends from, as Gmail's "via" says it: mail1.mcsv.example is mcsv.example."""
    host = _address(address).partition('@')[2].split('.')
    return '.'.join(host[-3:] if len(host) > 2 and len(host[-2]) <= 3 and len(host[-1]) == 2 else host[-2:])


def details_only(o):
    """An email's Details hold only what its header doesn't show (rule 2): a Reply-To only when it goes somewhere other
    than the sender, and the service it was sent through (sent_via, from the Sender header) only when that isn't the
    sender's own domain and the From doesn't already say it. Bcc stays (the header never shows it); To and Cc are the
    dashboard's to judge (mailHead), as their header line is drawn there."""
    sender = _address(o.get('from'))
    replies = {_address(part) for part in str(o.get('reply_to') or '').split(',')} - {''}
    if not replies or replies <= {sender}:
        o.pop('reply_to', None)
    via = _domain(o.pop('sender', '') or '')
    if via and sender and via != _domain(sender) and via not in str(o.get('from') or '').lower():
        o['sent_via'] = via


# Slack's mrkdwn (and WhatsApp's, which writes bold, italic and strike the same way) as markdown the dashboard renders:
# links without their brackets, channels and groups by name, never an id.
SLACK_SPECIAL = re.compile(r'<(!subteam\^[A-Z0-9]+|!here|!channel|!everyone|!date\^[^|>]*|#[CG][A-Z0-9]+|@[UW][A-Z0-9]+)(?:\|([^>]*))?>')
SLACK_LINK = re.compile(r'<((?:https?|mailto):[^|>\s]+)(?:\|([^>]*))?>')


def _slack_special(m):
    what, label = m[1], (m[2] or '').strip()
    if what in ('!here', '!channel', '!everyone'):
        return '@' + what[1:]
    if what.startswith('!subteam'):
        return label if label.startswith('@') else '@' + (label or 'team')
    if what.startswith('!date'):
        return label
    if what.startswith('#'):
        return '#' + (label or 'channel')
    return '@' + (label or 'someone on Slack')


def mrkdwn(text, slack=True):
    """Slack mrkdwn as markdown: *bold* **bold**, _italic_ *italic*, ~strike~ ~~strike~~, <url|label> [label](url)."""
    keep = []

    def hold(s):
        keep.append(s)
        return f'\u0000{len(keep) - 1}\u0001'
    text = re.sub(r'```[\s\S]*?```|`[^`\n]+`', lambda m: hold(m[0]), str(text or ''))  # code stays as written
    if slack:
        text = SLACK_SPECIAL.sub(_slack_special, text)
        text = SLACK_LINK.sub(lambda m: hold(f'[{m[2].strip()}]({m[1]})' if m[2] and m[2].strip() and m[2].strip() != m[1]
                                             else (m[1][7:] if m[1].startswith('mailto:') else m[1])), text)
    text = re.sub(r'https?://\S+', lambda m: hold(m[0]), text)  # an address's _ and * are not markup
    text = re.sub(r'(?<![\w*])\*(?=\S)([^*\n]+?)(?<=\S)\*(?![\w*])', r'**\1**', text)
    text = re.sub(r'(?<![\w_])_(?=\S)([^_\n]+?)(?<=\S)_(?![\w_])', r'*\1*', text)
    text = re.sub(r'(?<![\w~])~(?=\S)([^~\n]+?)(?<=\S)~(?![\w~])', r'~~\1~~', text)
    text = re.sub(r'^&gt;', '>', text, flags=re.M)
    return re.sub(r'\u0000(\d+)\u0001', lambda m: keep[int(m[1])], text)


# GitHub: "Issue in owner/repo (open); why you got it: author." on top, the issue's text, then "Latest comment by X:" and
# the comment (connectors/github.py). Newer events carry the same in metadata too.
GITHUB_HEAD = re.compile(r'^(\w[\w ]*?) in ([\w.-]+/[\w.-]+)(?: \((\w+)\))?; why you got it: ([\w ]+)\.\s*(?:\n|$)')
GITHUB_COMMENT = re.compile(r'(?:^|\n\n)Latest comment by ([^\n:]*):\n')
GITHUB_REASONS = {'author': 'author', 'mention': 'mention', 'team mention': 'team_mention', 'review requested': 'review_requested',
                  'assign': 'assign', 'comment': 'comment', 'state change': 'state_change', 'ci activity': 'ci_activity',
                  'subscribed': 'subscribed', 'manual': 'subscribed', 'security alert': 'security_alert', 'invitation': 'invitation'}
BOT = re.compile(r'\[bot\]$|-bot$|^(?:dependabot|renovate|github-actions)$', re.I)


def shape_github(o, m):
    o['title'] = re.sub(r'^\[[^\]\n]{1,100}\]\s*', '', o['title'])
    body = o['body']
    head = GITHUB_HEAD.match(body)
    repo = m.get('repo') or (head[2] if head else '')
    if head:
        body = body[head.end():].lstrip('\n')
    state = m.get('state') or (head[3] if head else '')
    reason = str(m.get('reason') or (head[4] if head else '')).replace('_', ' ')
    comment = GITHUB_COMMENT.search(body)
    by = comment[1].strip() if comment else ''
    said = body[comment.end():] if comment else ''
    issue = body[:comment.start()] if comment else body
    author = m.get('author') or ('' if comment else m.get('from') or '')
    number = m.get('number')
    o['card'] = {'ref': repo + (f' #{number}' if isinstance(number, int) else ''), 'state': str(state or '').lower(),
                 'type': str(m.get('type') or (head[1] if head else '')), 'reason': GITHUB_REASONS.get(reason, ''),
                 'author': author, 'bot': bool(author and BOT.search(author))}
    if comment:  # a comment: the comment is what's new; the issue's own text is context, folded
        o['card'].update(comment_by=by, comment_bot=bool(BOT.search(by)))
        o['body'] = said.strip()
        if issue.strip():
            o['context'] = issue.strip()
    else:
        o['body'] = issue.strip()
    o['from'] = author


def shape_notification(o, m, title):
    app = m.get('app_name') or ''
    o['app_name'] = app
    package = m.get('package_name') or ''
    raw_id = lambda text: bool(package) and not android_text_shown(text, package)  # a package id is no text (rule 1)
    if raw_id(title):
        o['title'] = title = ''
    lines = [line for line in str(o['body'] or '').split('\n') if line.strip() and not raw_id(line)]
    text = lines[0] if lines else ''
    sub = '\n'.join(lines[1:]) if len(lines) > 1 else ''
    if same(title, app):
        o['title'] = ''
    if same(text, o['title']) or same(text, app):
        text = ''
    if same(sub, o['title']) or same(sub, app) or same(sub, text):
        sub = ''
    o['body'], o['sub'] = text, sub
    o['from'] = ''


# Intercom: the opening message, then "<unix time> · <author> · <part type>: <text>" lines (connectors/intercom.py). Who
# wrote each part: the connector keeps author_roles (name -> customer, team or bot); older events are read by name.
INTERCOM_CHANNELS = {'facebook': 'Facebook', 'instagram': 'Instagram', 'whatsapp': 'WhatsApp', 'twitter': 'X', 'sms': 'SMS',
                     'email': 'Email', 'telegram': 'Telegram', 'line': 'LINE'}
INTERCOM_BOTS = re.compile(r'^(?:fin|operator|.*\bbot)$', re.I)


INTERCOM_KINDS = ('intercom.conversation', 'fleet.intercom')
# An author Intercom names by no more than its type
INTERCOM_TYPES = {'user': 'customer', 'lead': 'customer', 'contact': 'customer', 'visitor': 'customer', 'admin': 'team', 'team': 'team', 'bot': 'bot'}


def intercom_opener(m):
    """(role, name) of who wrote a conversation's first message: the customer, or 'team' or 'bot' when a teammate, a
    campaign sent as one, or Intercom's bot did. By the stored author roles; a conversation from before they were kept
    by whether its author is its customer. '' for a name Intercom doesn't give."""
    roles = m.get('author_roles') if isinstance(m.get('author_roles'), dict) else {}
    name = ' '.join(str(m.get('from_name') or '').split())
    raw = email.utils.parseaddr(str(m.get('from') or ''))[1].lower()
    address, contact = raw if '@' in raw else '', str(m.get('contact_email') or '').lower()
    admins = m.get('admin_emails') if isinstance(m.get('admin_emails'), dict) else {}
    if address and address == contact:
        role = 'customer'
    elif relay(address):
        role = 'bot'
    elif name in roles or address in roles:
        role = roles.get(name) or roles[address]
    elif not name and not address:
        role = next((INTERCOM_TYPES[k] for k in INTERCOM_TYPES if k in roles), 'customer')
    elif INTERCOM_BOTS.match(name):
        role = 'bot'
    else:
        role = 'team' if address and (contact or address in admins.values()) else 'customer'
    if role == 'customer':
        address = address or contact
        return role, (display_name(m.get('contact_name'), contact or address) or display_name(name, address or contact)
                      or ('' if relay(address) else address))
    return role, name or ('' if relay(address) else address)


def intercom_customer(m):
    """A conversation's customer, whoever opened it: by name when Intercom gives one, else by address, else ''."""
    role, name = intercom_opener(m)
    contact = _address(m.get('contact_email'))
    return (display_name(m.get('contact_name'), contact or _address(m.get('from'))) or
            (name if role == 'customer' else '') or (contact if not relay(contact) else ''))


def intercom_body(kind, m, body):
    """A conversation's stored text for someone who reads it as text (a review, a teammate it is handed to): a first
    message that is not the customer's gets its author, as the parts after it have ("1794488400 · Mira Holt ·
    opening: Hi"; "automated" for a campaign or another automatic message). Any other text as it is."""
    role, name = intercom_opener(m) if kind in INTERCOM_KINDS else ('customer', '')
    at, body = m.get('created_at'), str(body or '')
    if role == 'customer' or type(at) is not int or not body.split('\n', 1)[0].strip() or INTERCOM_PART.match(body.split('\n', 1)[0]):
        return body
    sent = 'automated' if m.get('delivered_as') in ('automated', 'campaigns_initiated') else 'opening'
    return f"{at} · {name.replace('·', ' ') or role} · {sent}: {body}"


def intercom_role(name, m):
    roles = m.get('author_roles') if isinstance(m.get('author_roles'), dict) else {}
    if name in roles:
        return roles[name]
    keys = ('contact_name', 'contact_email') + (('from_name', 'from') if intercom_opener(m)[0] == 'customer' else ())
    customer = {str(m.get(k) or '').casefold() for k in keys} - {''}
    if name in INTERCOM_TYPES:
        return INTERCOM_TYPES[name]
    if str(name).casefold() in customer:
        return 'customer'
    return 'bot' if INTERCOM_BOTS.match(str(name).strip()) else 'team'


INTERCOM_PART = re.compile(r'^(\d{9,11}) · (.*?) · ([a-z_]+): ?(.*)$')


def intercom_turns(m, body, occurred_at):
    """The conversation as turns: [{'from', 'occurred_at', 'body', 'role', 'note'?}]. Parts with no text (assignments,
    attribute updates, state changes) are left out; a part's raw time and type never show."""
    role, who = intercom_opener(m)
    turns, opening = [], []
    for line in str(body or '').split('\n'):
        part = INTERCOM_PART.match(line)
        if part:
            turns.append({'from': part[2].strip(), 'at': int(part[1]), 'type': part[3], 'body': part[4]})
        elif turns:
            turns[-1]['body'] += '\n' + line
        else:
            opening.append(line)
    # The contact's own fields that some channels put on top of the opening message (their name, "Facebook"): not said
    noise = {str(m.get(k) or '').casefold() for k in ('contact_name', 'from_name', 'from', 'contact_email')} | {
        v.casefold() for v in INTERCOM_CHANNELS.values()}
    first = '\n'.join(line for line in opening if line.strip().casefold() not in noise - {''}).strip()
    start = m.get('created_at') if type(m.get('created_at')) is int else None
    out = [{'from': who, 'role': role, 'body': first,
            'occurred_at': dt.datetime.fromtimestamp(start, dt.timezone.utc).isoformat() if start else occurred_at}] if first else []
    for t in turns:
        if not t['body'].strip():
            continue
        role = intercom_role(t['from'], m)
        said_by = (intercom_customer(m) if role == 'customer' else '') if t['from'] in INTERCOM_TYPES else t['from']  # never the bare type
        out.append({'from': said_by[:300], 'role': role, 'body': t['body'].strip(),
                    'occurred_at': dt.datetime.fromtimestamp(t['at'], dt.timezone.utc).isoformat(),
                    **({'note': True} if intercom_note(t['type']) else {})})
    return out


# A meeting transcript's turn, as Zoom, Teams, Meet and pasted ones write it: "[0:01:02] Dana: words", "00:01:02 Dana:
# words", "Dana (00:01): words", "Dana 0:01: words" or "Dana: words". A WebVTT cue's timing line ("00:00:01.000 -->
# 00:00:04.000") gives the next turn its time. The stamp is when in the meeting it was said (h:mm:ss or m:ss).
_STAMP = r'[\[(]?((?:\d{1,2}:)?\d{1,2}:\d{2})(?:[.,]\d{1,3})?[\])]?'
TURN_STAMP_FIRST = re.compile(r'^\s*(?:[-*]\s+)?' + _STAMP + r'\s*[-–|]?\s*([^\s:\[(][^:\n]{0,60}?)\s*:\s*(.*)$')
TURN_STAMP_AFTER = re.compile(r'^\s*(?:[-*]\s+)?([^\s:\[(][^:\n]{0,60}?)[\s,–-]+' + _STAMP + r'\s*:\s*(.*)$')
TURN_PLAIN = re.compile(r'^\s*(?:[-*]\s+)?([^\s:\[(\d][^:\n]{0,60}?):\s+(\S.*)$')
CUE = re.compile(r'^\s*' + _STAMP + r'\s+-->\s')


def transcript_kind(kind):
    """Whether an event kind is a meeting transcript (meeting.transcript, zoom.transcript, teams.transcript, a future
    connector's *.transcript)."""
    return str(kind or '').endswith('.transcript')


def _seconds(stamp):
    parts = [int(p) for p in str(stamp).split(':')]
    return parts[0] * 3600 + parts[1] * 60 + parts[2] if len(parts) == 3 else parts[0] * 60 + parts[1]


def session_turns(metadata, name):
    """A note of the owner's conversation with an AI (coding_chats.py) as turns, oldest first: the owner's and the AI's. []
    when parts of it are missing or it was uploaded unverified: then its text says so."""
    if metadata.get('shortened') or metadata.get('coding_remote'):
        return []
    turns = []
    for _, at, role, said in sorted(metadata.get('coding_turns') or ()):
        who = 'You' if role == 'owner' else name
        if turns and (turns[-1]['from'], turns[-1]['occurred_at']) == (who, at):  # one long message, kept in pieces
            turns[-1]['body'] += '\n' + said
        else:
            turns.append({'from': who, 'body': said, 'occurred_at': at})
    return turns


def transcript_turns(body, start=None):
    """A transcript as speaker turns, [{'from', 'body', 'occurred_at'}], without its raw stamps: a speaker's run is one
    turn, said at the meeting's start (`start`, ISO) plus its first stamp. A turn without a stamp keeps the time before
    it and is `untimed` (no time shown: never the same time over and over). [] when speaker lines aren't most of the
    text (then it reads as written)."""
    try:
        began = dt.datetime.fromisoformat(str(start)) if start else None
    except ValueError:
        began = None
    at = lambda secs: (began + dt.timedelta(seconds=secs)).isoformat() if began else (start or '')
    turns, cue, total, covered, last = [], None, 0, 0, 0
    for line in str(body or '').replace('\r\n', '\n').split('\n'):
        bare = line.strip()
        if not bare or bare == 'WEBVTT' or bare.isdigit():
            continue
        timing = CUE.match(line)
        if timing:
            cue = _seconds(timing[1])
            continue
        total += len(bare)
        hit = TURN_STAMP_FIRST.match(line)
        who, said, secs = (hit[2], hit[3], _seconds(hit[1])) if hit else (None, None, None)
        if not hit and (hit := TURN_STAMP_AFTER.match(line)):
            who, said, secs = hit[1], hit[3], _seconds(hit[2])
        if not hit and (hit := TURN_PLAIN.match(line)):
            who, said, secs = hit[1], hit[2], cue
        cue = None
        if not hit:
            if turns:  # a turn's words that went on to the next line
                turns[-1]['body'] += ' ' + bare
                covered += len(bare)
            continue
        covered += len(bare)
        who, said = ' '.join(who.split())[:120], said.strip()
        if turns and turns[-1]['from'] == who:
            turns[-1]['body'] = (turns[-1]['body'] + ' ' + said).strip()
        else:
            turns.append({'from': who, 'body': said, 'occurred_at': at(last if secs is None else secs)}
                         | ({'untimed': True} if secs is None else {}))
        last = last if secs is None else secs
    turns = [t for t in turns if t['body']]
    return turns if turns and covered >= 0.6 * total else []


def list_row(kind, title, body, m, occurred_at=''):
    """How one message reads as a row in a list of them (Messages, events-list.js), by the same rules as the viewer:
    {'title', 'who', 'text', 'url', 'app'}. `who` is who it's from by name (never an address, a package or
    the title again), `text` its words without raw stamps, ids or markup, `url` where it opens outside (https only,
    else ''), and `app` the app that is ("Gmail"; '' is "Open original"). Every kind with a link gets it, the same way."""
    m = m if isinstance(m, dict) else {}
    view = view_of(kind)
    title, text = ' '.join(str(title or '').split()), str(body or '')
    who, turns = '', []
    if view == 'notification':
        package = str(m.get('package_name') or '')
        app = android_app_shown(package, m.get('app_name')) if package else str(m.get('app_name') or '')
        o = {'title': title, 'body': text}
        shape_notification(o, {**m, 'app_name': app}, title)
        title = o['title'] or app
        text = '\n'.join(s for s in (o['body'], o['sub']) if s and not same(s, title))
        who = app
    elif transcript_kind(kind) and (turns := transcript_turns(text[:6000], m.get('start_at') or occurred_at)):  # its start is enough
        text = '\n'.join(f"{t['from']}: {t['body']}" for t in turns)
    elif kind in INTERCOM_KINDS and (said := intercom_turns(m, text, occurred_at)):
        # a support conversation by who said what, never its parts' raw times and types; the customer's own words
        # without their name again (the meta line says it)
        who = sender_name(kind, m)
        text = '\n'.join(t['body'] if t['from'] in ('', who) else f"{t['from']}: {t['body']}" for t in said)
    else:  # as the viewer shapes it (shape): mail headers out of the text, GitHub's head line and its comment's author
        o = shape(kind, {'title': title, 'body': text, 'from': str(m.get('from') or ''), 'occurred_at': occurred_at, 'url': None}, dict(m))
        title, text = ' '.join(str(o.get('title') or title).split()), o.get('body') or ''
        if o['format'] == 'markdown':  # a row is plain words: no ** or [label](url)
            text = plain_markdown(text[:6000])  # the row keeps 2,000 characters
        if kind != 'calendar.event' and kind not in kinds.FIGURE_KINDS:  # a meeting's row says when, not who; numbers have no sender
            card = o.get('card') or {}
            # a Google Group's "'Sam Lee' via Sales" is Sam Lee
            raw = str(o.get('from') or '')
            person = (raw.partition('<')[0] if '<' in raw else '').strip().strip('"').split(' via ')[0].strip().strip("'\"")
            # the owner's own: a chat row says "From You" (events-list.js); anything else of theirs needs no sender
            who = ('You' if kind in ('whatsapp.message', 'linkedin.message') else '') if m.get('from_me') else card.get('comment_by') or (person if view == 'email' and '@' not in person else '') \
                or sender_name(kind, {**m, 'from': o.get('from') or m.get('from')}) or str(m.get('channel_name') or m.get('chat_name') or '')
            who = re.sub(r'\[bot\]$', '', who, flags=re.I)  # "sweeper", as the viewer names a bot
    who = ' '.join(who.split())
    if who and (words_in(who) <= words_in(title)):  # the title says it already ("Jamie Morgan", "#general: Tomasz Nowak")
        who = ''
    url = m.get('source_url')
    url = url if isinstance(url, str) and re.match(r'https://[^\s/]+', url) else ''
    row = {'title': title, 'who': who, 'text': text.strip()[:2000], 'url': url, 'app': app_of(kind, url) if url else ''}
    if turns:  # a transcript's first turns, each by its speaker (the row shows three lines)
        row['turns'] = [{'from': t['from'], 'body': t['body'][:300]} for t in turns[:6]]
    return row


def plain_markdown(text):
    """Markdown as the plain words a list row shows: [label](url) as label, no ** _ ` or # marks, code as its text."""
    text = re.sub(r'```[^\n]*\n?([\s\S]*?)```', r'\1', str(text or ''))
    text = re.sub(r'!?\[([^\]\n]*)\]\((?:[^()\s]|\([^()\s]*\))+\)', r'\1', text)
    text = re.sub(r'(?m)^\s{0,3}#{1,6}\s+', '', text)
    text = re.sub(r'(\*\*|__|~~)(?=\S)(.+?)(?<=\S)\1', r'\2', text)
    text = re.sub(r'(?<![\w*])\*(?=\S)([^*\n]+?)(?<=\S)\*(?![\w*])', r'\1', text)
    return re.sub(r'`([^`\n]+)`', r'\1', text)


def list_rows(db, events):
    """list_row for each event (dicts with kind, title, body, metadata, occurred_at), a sender known only by address
    by the Graph's name for it (rule 4); the address only when no name is known."""
    rows = [list_row(e.get('kind'), e.get('title'), e.get('body'), e.get('metadata'), e.get('occurred_at')) for e in events]
    names = address_names(db, bare_addresses(*(r['who'] for r in rows)))
    for r in rows:
        r['who'] = name_only(r['who'], names)
    return rows


def words_in(text):
    return set(re.findall(r'[^\W_]+', str(text or '').casefold()))


CHANGE_MARKS = {'− ': 'was', '+ ': 'now'}


def shape_page_change(o, m):
    """A watched page's change (connectors/web_page.py: '− ' a line it had, '+ ' a line it has, the rest around them):
    its site and path in the header, its lines as `changes` ({'kind': 'same', 'was' or 'now', 'text'}) that the viewer
    strikes through or highlights, and as the body (a list row, search) what the page says now, never the marks."""
    page_name = getattr(_connector('web_page.change'), 'page_name', None)
    url = str(m.get('source_url') or '')
    if page_name and url.startswith('https://'):
        o['card'] = {'ref': page_name(url)}
    changes = []
    for line in str(o.get('body') or '').split('\n'):
        mark = CHANGE_MARKS.get(line[:2], 'same')
        changes.append({'kind': mark, 'text': line if mark == 'same' else line[2:]})
    if any(c['kind'] != 'same' for c in changes):
        o['changes'] = changes
        o['body'] = '\n'.join(c['text'] for c in changes if c['kind'] != 'was')


def shape(kind, o, m):
    """Add the viewer's fields to one original (Store.event_views): view, app, format, and per view what it needs,
    following the rules in this module's docstring."""
    view = view_of(kind)
    o['view'] = view
    o['source'] = kind
    o['app'] = app_of(kind, o.get('url'))
    o['format'] = 'markdown' if kind in MARKDOWN_KINDS else 'text'
    title = o.get('title') or ''
    if kind in kinds.FIGURE_KINDS:
        o.pop('from', None)  # the first day of what it covers (its `from`), never a sender
        o['figures'] = True  # its days read as dates (events-message.js figureDays)
    if kind == 'linkedin.message':
        o['body'] = chat_caption(kind, o['body'], m)
        if not o.get('deleted') and m.get('attachments'):
            o['attachments'] = m['attachments']
    if kind == 'obsidian.note' or m.get('provider') == 'notion':  # a task list's boxes read as boxes, never a raw "[ ]" or "[x]"
        o['body'] = TASK_BOX.sub(lambda x: x[1] + ('☐ ' if x[2] == ' ' else '☑ '), str(o.get('body') or ''))
    if view == 'email':
        shape_email(o, m, title)
    elif view == 'notification':
        shape_notification(o, m, title)
    elif kind == 'github.notification':
        shape_github(o, m)
    elif kind in kinds.of(service='github'):  # "[repo] CI failed on main": the repo in the header, who pushed once
        o['title'] = re.sub(r'^\[[^\]\n]{1,100}\]\s*', '', o['title'])
        actor = str(m.get('from') or '')
        o['card'] = {'ref': str(m.get('repo') or ''), 'author': actor, 'bot': bool(actor and BOT.search(actor))}
        o['body'] = '\n'.join(line for line in o['body'].split('\n') if not (actor and line.strip() == 'By: ' + actor))
        o['from'] = actor
    elif kind == 'web_page.change':
        shape_page_change(o, m)
    elif kind in kinds.CODING_SESSIONS:
        o['app'] = services.SERVICES[kinds.KINDS[kind]['service']]['name']
        o['card'] = {'ref': ' · '.join(x for x in (o['app'], m.get('project_folder', '')) if x)}
        if turns := session_turns(m, o['app']):
            o['turns'], o['chat'] = turns, title
    elif view == 'card':
        read_as = getattr(_connector(kind), 'read_as', None)
        if read_as:  # the connector's own words for its codes, also in events stored with them
            o.update(read_as(kind, title, o['body'], {**m, 'from': o.get('from') or ''}))
        o['body'] = drop_repeats(o['body'], title, o['title'], o.get('from'))
    if transcript_kind(kind) and (turns := transcript_turns(o['body'], m.get('start_at') or o.get('occurred_at'))):
        # a transcript reads as who said what, in turns, at the time of day they said it (chatThreadHTML), never "[0:00:00]"
        o['turns'], o['chat'] = turns, title
    if kind == 'slack.message':  # the title is plain words: a link by its label, an address without "<mailto:…|…>"
        o['title'] = slack_plain(o['title'])
    if kind in ('slack.message', 'whatsapp.message', 'fleet.message'):
        o['body'] = mrkdwn(o['body'], slack=kind != 'whatsapp.message')
        for turn in o.get('turns') or ():
            turn['body'] = mrkdwn(turn['body'], slack=kind != 'whatsapp.message')
    if kind in INTERCOM_KINDS:
        channel = INTERCOM_CHANNELS.get(str(m.get('channel') or '').lower())
        if channel and channel != 'Email':
            o['via'] = channel
        if m.get('subject'):  # the conversation's own title, when it has one; else it reads by the customer's name
            o['subject'] = str(m['subject'])[:300]
    o.update(reactions.shown(kind, m, o.get('body')))  # a reaction is a badge on its message (events-message.js reactsIn)
    return o
