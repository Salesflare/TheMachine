"""Who sent a mail, for the Graph (machine/graph/core.py): an address that is a system's, never a person (bulk, relay), mail a
program sent (automated), the unsubscribes a mail app sends, a mailing's sender (mass_mail, unless the owner's word or
work is on them: owner_kept), who a message went to (recipients, to_people) and the addresses in a header. machine/graph/core.py imports these names, so graph.bulk and
graph.relay still work."""
import email.utils
import functools
import json
import re
import sqlite3

import i18n
from machine.kinds import CHAT, KINDS
from machine.owner_error import OwnerError

LAYER = 0  # who sent a mail and who it went to (a leaf)

AUTOMATED_PRECEDENCE = frozenset({'bulk', 'junk', 'list'})  # automated: mail a program sent

BULK = re.compile(r'(?:^|[._+-])(?:no[._-]?reply|do[._-]?not[._-]?reply|notifications?|notify|newsletters?|news|mailer-daemon|mailer|bounces?|postmaster|'
                  r'marketing|digest|alerts?|automated|receipts?|invoices?|billing|notetaker)(?:[._+-]|@)|@(?:[\w-]+\.)*(?:mcsv\.net|mcdlv\.net|'
                  r'sendgrid\.net|amazonses\.com|mailgun\.org|bounces?\.[\w.-]+|calendar\.google\.com|resource\.calendar\.google\.com)$'
                  r'|^(?:gemini|meet|calendar|drive|docs|forms|workspace)[\w.+-]*@google\.com$', re.I)  # Gemini's notes, Meet, Drive shares


# To, Cc and Bcc together: what Gmail's API takes in one message, and Outlook.com. A mail server of the owner's own that takes
# fewer names who it refuses, and nothing goes (machine/sending/smtp_mail.py).
MOST_RECIPIENTS = 500


def draft_people(value):
    """An email draft's To, Cc and Bcc, everyone in them, checked. More than one message can go to is said here, before
    anything goes: it is never sent to only some of them."""
    people = {field: value.get(field, []) for field in ('to', 'cc', 'bcc')}
    if any(not isinstance(addresses, list) or any(
            not isinstance(a, str) or len(a) > 254 or not re.fullmatch(r'[^\s<>@,;\r\n]+@[^\s<>@,;\r\n]+\.[^\s<>@,;\r\n]+', a)
            for a in addresses) for addresses in people.values()):
        raise OwnerError('Recipients must be explicit email addresses')
    if (n := sum(map(len, people.values()))) > MOST_RECIPIENTS:
        raise OwnerError(i18n.t('An email goes to at most {} people. This one has {}.', MOST_RECIPIENTS, n))
    return people


LISTED = re.compile(r'\s*\[\s*(?:[\'"{]|\]\s*$)')  # a list kept as text, never a name in brackets ("[Team] Ops <ops@x>")
LISTED_PART = re.compile(r"""'((?:[^'\\]|\\.)*)'?|"((?:[^"\\]|\\.)*)"?""")


def recipients(value):
    """Who a message's `to` (or cc, from) names, each as written ("Sam Lee <sam@x.example>", an address, a name), however
    its source keeps it: a header (one entry, as it is), a list (Teams), people ({name, email}), or such a list kept as
    text, JSON or Python's, cut short or not. Every place that prints or parses the field reads it here, so nobody ever
    sees brackets or quotes (tests/test_recipients.py)."""
    if isinstance(value, dict):
        name, address = ' '.join(str(value.get('name') or '').split()), str(value.get('email') or value.get('address') or '').strip()
        return [f'{name} <{address}>' if name and address else name or address] if name or address else []
    if isinstance(value, (list, tuple)):
        return [one for part in value for one in recipients(part)]
    text = str(value or '')
    if LISTED.match(text):
        try:
            found = json.loads(text)
        except (ValueError, RecursionError):
            found = [single or double for single, double in LISTED_PART.findall(text)]
        return [one for part in found if isinstance(part, (str, dict)) for one in recipients(part)] if isinstance(found, list) else []
    return [text] if text.strip() else []


# A chat nobody named, as its source calls it ("Teams chat", "WhatsApp group", "X conversation"): not a name to show
UNNAMED_CHAT = re.compile('(?:' + '|'.join(sorted({re.escape(k['via']) for k in KINDS.values() if k['family'] == CHAT and k['via']})) +
                          ') (?:chat|group|conversation)(?:: .+)?')  # with its members' names after it (machine/sources/chat_names.py)
BARE_ADDRESS = re.compile(r'<?[^\s<>@]+@[^\s<>@]+>?')


def chat_named(m):
    """A chat's own name (the other person's in a 1:1, a group's), or '' when nobody named it. m: the message's metadata."""
    name = ' '.join(str(m.get('chat_name') or '').split())
    return '' if UNNAMED_CHAT.fullmatch(name) else name


def chat_said(name):
    """A chat's name as the owner reads it. One nobody named is kept in English ("WhatsApp group", "WhatsApp group: Ana, Yuri"):
    those words come in the owner's language, any other name as it is."""
    name = ' '.join(str(name or '').split())
    found = UNNAMED_CHAT.fullmatch(name)
    if not found:
        return name
    what, _, members = name.partition(': ')
    via, kind = what.rsplit(' ', 1)
    said = i18n.t('{} group', via) if kind == 'group' else i18n.t('{} chat', via)
    return f'{said}: {members}' if members else said


def chat_shown(m):
    """chat_named, or for a group nobody named what it is with a few members ("WhatsApp group: Ana, Yuri, Ivo"); '' for neither."""
    name = ' '.join(str(m.get('chat_name') or '').split())
    return chat_named(m) or (chat_said(name) if ': ' in name else '')


def to_people(m):
    """Who a message went to (recipients of its `to`), for a person or a model to read. A Teams chat keeps its members'
    addresses there, whoever wrote: the sender is left out, and the other person in a 1:1 has the name the chat has."""
    people = recipients(m.get('to'))
    if m.get('chat_kind'):
        if not m.get('from_me') and (sender := str(m.get('from_email') or '').strip().lower()):
            people = [p for p in people if p.strip().lower() != sender]
        name = chat_named(m)
        if m['chat_kind'] == 'oneOnOne' and len(people) == 1 and BARE_ADDRESS.fullmatch(people[0].strip()) and name and '@' not in name:
            people = [f'{name} <{people[0].strip().strip("<>")}>']
    return people


def to_text(m):
    """to_people on one line."""
    return ', '.join(to_people(m))


def addresses(value):
    return list(_addresses(', '.join(recipients(value))))


@functools.lru_cache(maxsize=32768)
def _addresses(text):
    """Parsed once per header: a build reads the same From and To lines thousands of times."""
    return tuple((name.strip().strip('"'), addr.strip().lower()) for name, addr in email.utils.getaddresses([text]) if '@' in addr)


QUOTED_NAME = re.compile(r'"(?:[^"\\]|\\.)*("?)')  # its last mark is empty when it never closes
ANGLE_ADDRESS = re.compile(r'<\s*((?=[^\s<>"\',;]+@[^\s<>"\',;])[^\s<>"\',;]+)\s*>')


def header_address(value):
    """The address a header names, the first of several, read as the Graph reads it (addresses): never one
    written in the name or a comment beside it ('"ann@x.com via Docs" <share@y.com>' is share@y.com), which its sender
    chooses. A header no parser takes: the last address in <> outside a quoted name, else the first thing like one."""
    text = ', '.join(recipients(value))
    first = next((a for _, a in addresses(text)), '')
    if first and first in text.lower() and not re.search(r'[\s<>",;()\[\]]', first):  # "A @ B" is a name, not a@b
        return first
    angled = ANGLE_ADDRESS.findall(QUOTED_NAME.sub(lambda m: ' ' if m[1] else m[0], text))
    found = angled[-1:] or re.findall(r'(?<![^\s<>"\',;()\[\]])[^\s<>"\',;()\[\]]+@[^\s<>"\',;()\[\]]+', text)
    return found[0].lower().removeprefix('mailto:') if found else ''


def owner_sent(m, primary=()):
    """A mailbox's Sent label (also normalized from Outlook and IMAP), or From a primary mailbox address.
    Send-as aliases and other addresses the owner handles do not establish who sent an incoming message."""
    return 'SENT' in (m.get('labels') or ()) or bool(primary) and header_address(m.get('from')) in primary


@functools.lru_cache(maxsize=8192)  # a build asks it of the same few thousand addresses, many times each
def bulk(address):
    return bool(BULK.search(address))


def automated(m):
    """Mail a program sent, not a person: Precedence bulk, junk or list (Gmail's out-of-office reply is "bulk"), or
    Auto-Submitted. The owner's own auto-reply goes to the address the mail came back from, often a bounce address
    (pm_bounces@pm-bounces.example.com): sent from the owner's mailbox, yet nobody they wrote to."""
    return str(m.get('precedence') or '').lower() in AUTOMATED_PRECEDENCE or bool(m.get('auto_submitted'))


def automatic_answer(m):
    """Mail that answers for nobody, whoever's address it has: what a program sent (automated), an out-of-office for one.
    A person's own reply that a list they copied passed on (a Google Group: Precedence list) is still theirs."""
    if str(m.get('precedence') or '').lower() == 'list' and m.get('in-reply-to') and not m.get('auto_submitted'):
        return False
    return automated(m)


def untagged(address):
    """An address without its tag: ann+news@x.com is ann@x.com's, support+id42@x.com the desk's that answers from support@."""
    local, at, domain = str(address or '').lower().rpartition('@')
    return (local.partition('+')[0] or local) + at + domain


def wrote(m, theirs):
    """Whether one of these people (theirs: untagged addresses) wrote this mail themselves, also when a list they sent it
    to passed it on under its own address (X-Original-From). Never an automatic answer or a notice naming them."""
    senders = {untagged(header_address(m.get('from'))), untagged(header_address(m.get('original_from'))) if m.get('list_id') else ''}
    return bool((senders - {''}) & set(theirs)) and not automatic_answer(m)


# System and relay addresses: never a person, also not when the owner wrote to one (a reply through Intercom goes to a
# relay). Intercom's Operator bot and its reply relays, GitHub's noreply and reply addresses, reply+token relays of
# feedback and ticket tools, and the notification senders of Slack, Google Calendar and GitHub.
RELAY = re.compile(r'^operator\+[^@]*@intercom\.io$|@(?:[\w-]+\.)*intercom-mail\.(?:com|eu|io)$'
                   r'|@(?:[\w-]+\.)*(?:no-?reply|reply)\.github\.com$|@(?:[\w-]+\.)*no-?reply\.[\w-]+(?:\.[\w-]+)+$'
                   r'|^(?:reply|replies)[+=][^@]+@'
                   r'|(?:^|[._+-])(?:no[._-]?reply|do[._-]?not[._-]?reply|notifications?)(?:[._+-]|@)'
                   r'|^(?:calendar-notification|calendar-server|notify|feedback|bot)@(?:[\w-]+\.)*(?:google|slack|github)\.com$'
                   # A return path a mailing system makes per message: the recipient written into it (VERP:
                   # bounces+sam=acme.com@), a signed bounce tag (BATV: prvs=, msprvs1=) or a message id (Amazon SES)
                   r'|^[^@]*[+-][^@=]*=[a-z0-9-]+(?:\.[a-z0-9-]+)*\.[a-z]{2,}@|^(?:prvs|msprvs\d*|btv\d*)='
                   r'|^0[0-9a-f]{15}-[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}-0{6}@', re.I)


def unsubscribe_like(kind, m, owner=None):
    """Whether a message could be an unsubscribe the owner's mail app sent (list_unsubscribes reads its subject).
    Without owner, only by their mailbox's SENT label."""
    return (kind == 'gmail.message' and not m.get('in-reply-to') and not m.get('cc')
            and owner_sent(m, owner.mail_primaries if owner is not None else ())
            and len(addresses(m.get('to'))) == 1)


def unsubscribe_subject(title):
    """"unsubscribe" as a mail's whole subject, as a list's List-Unsubscribe link asks."""
    return str(title or '').strip().casefold() == 'unsubscribe'


def list_unsubscribes(db, signals, owner, more=()):
    """Event ids of the unsubscribes the owner's mail app sent for them: a new mail (no reply) from the owner to one
    address, with "unsubscribe" as its whole subject, as a list's List-Unsubscribe link asks. It goes to an address
    made for that one list and recipient (unsub-4cca9a1c.z83o@bnc3.mail.example): nobody they wrote to. Only those
    few mails' subjects are read. more: ids already found unsubscribe_like (history, machine/graph/identities.py)."""
    ids = [e for e, _, kind, _, m in signals if unsubscribe_like(kind, m, owner)] + list(more)
    found = set()
    for start in range(0, len(ids), 500):
        chunk = ids[start:start + 500]
        found |= {r[0] for r in db.execute(f"SELECT id,title FROM events WHERE id IN ({','.join('?' * len(chunk))})", chunk)
                  if unsubscribe_subject(r[1])}
    return found


def relay(address):
    """A system or relay address: never a person, whoever wrote to it."""
    return _relay(str(address or '').lower())


@functools.lru_cache(maxsize=8192)
def _relay(address):
    return bool(RELAY.search(address))


# A name written like a person's: "Jane Doe", "Peeters Lieve", "PEETERS Lieve". Not one word ("Paperbox"), not
# shouted whole ("ALIEXPRESS DEALS"), no digits.
NAME_WORD = re.compile(r"[^\W\d_](?:[^\W\d_]|['’.-](?=[^\W\d_]))*\.?")


def person_shaped(name):
    words = str(name or '').split()
    return 2 <= len(words) <= 3 and all(NAME_WORD.fullmatch(w) and w[0].isupper() for w in words) and not all(w.isupper() for w in words)


# A shared inbox: an organization's address that whoever is on duty answers (info@, klantenservice@, bookings@), in the
# languages the app speaks. machine/graph/core.py reads it together with the name the mail came with and what the address sent
# (shared_inbox), never from the word alone.
SHARED_WORDS = frozenset('''info infos contact contacts hello hallo hi hey support help helpdesk service services customerservice customercare care
    klantenservice klantendienst kundenservice kundendienst servicio atencion atencionalcliente atendimento assistenza sav serviceclient serviceclients
    sales verkoop vente ventes vendas ventas vertrieb office kantoor bureau buero admin administratie administration administracion amministrazione
    team orders order bestelling bestellingen bestellung commandes pedidos ordini shop store webshop winkel boutique tienda loja negozio
    booking bookings reservations reservation reservering reserveringen reserveren reservierung reservas prenotazioni verhuur rental vermietung
    events mail email post inbox webmaster postmaster enquiries inquiries enquiry kontakt contacto contato contatto contactos
    accounts accounting finance boekhouding buchhaltung billing facturatie invoices hr jobs careers vacatures press pers partners
    receptie reception rezeption accueil onthaal secretariaat sekretariat secretariat secretaria segreteria welcome welkom general algemeen'''.split())


def shared_address(address, label=''):
    """Whether an address is shaped like a shared inbox: its local part only words of SHARED_WORDS (a country code or a
    number may stand next to them: info.nl@, sales2@), or the organization's own name (oakhollow@oakhollow.example). label: the
    domain's name part, without its ending."""
    local = str(address or '').lower().partition('@')[0].partition('+')[0]
    words = [w for w in (t.rstrip('0123456789') for t in re.split(r'[._-]+', local)) if w and (len(w) > 2 or w in SHARED_WORDS)]
    if words and all(w in SHARED_WORDS for w in words):
        return True
    letters = re.sub(r'[^a-z0-9]', '', local)
    return len(letters) >= 4 and letters == re.sub(r'[^a-z0-9]', '', str(label or '').lower())


def address_name(address, firsts):
    """A name read from an address that came with none, else '': its local part when it reads as one. A first and last
    name (jane.doe@ is "Jane Doe"; two letters are no surname: kim.lv@ is "Kim", as graph.address_shown reads it); one
    word only when it is clearly a first name, one people in the Graph go by (ayla@ is "Ayla" when there is an Ayla;
    jdoe@ stays the address). Never a shared inbox's (info@) or a mailing system's (noreply@). firsts: the folded first
    names of the Graph's people."""
    local, _, domain = str(address or '').lower().partition('@')
    words = re.split(r'[._-]+', local.partition('+')[0])
    if len(words) > 3 or len(words[0]) < 3 or not all(re.fullmatch(r'[a-z]{2,}', w) for w in words) or shared_address(address, domain.split('.')[0]) or bulk(address):
        return ''
    if len(words) == 1 and words[0] not in firsts:
        return ''
    return ' '.join(w.capitalize() for w in words[:1] + [w for w in words[1:] if len(w) >= 3])


def mass_mail(m, sender, name, company, wrote_to):
    """Why a mail is one a mailing system sent in a sender's name, not a person writing to the owner, else '':
    'list' (List-Unsubscribe or List-Id), 'reply_to' (replies asked to go to another address, unless a person's name
    sent it as a plain mail: no bulk address, nothing automated) or 'company' (their company's name, the one the
    address's domain spells, is the whole display name: "Paperbox" at paperbox.example, never a person's name like "Jane Doe" at
    janedoe.com; company is what graph.org_from_name read from it). Never once the owner wrote to them, and never a
    reply. sender: the From address; any other is no sender of this mail."""
    if sender in wrote_to or m.get('in-reply-to') or [a for _, a in addresses(m.get('from'))[:1]] != [sender]:
        return ''
    if m.get('list_unsubscribe') or m.get('list_id'):
        return 'list'
    replies = [a for _, a in addresses(m.get('reply-to'))]
    if replies and sender not in replies and not (person_shaped(name) and not bulk(sender) and not automated(m)):
        return 'reply_to'
    folded = lambda text: ' '.join(str(text or '').casefold().split())
    return 'company' if company and folded(company) == folded(name) and not person_shaped(name) else ''


# What the owner said or keeps on someone: they stay a person whatever their mail looks like. person_facts is left out:
# enrichment fills it for anyone.
KEPT = ('SELECT identifier FROM person_roles', 'SELECT identifier FROM person_edits', 'SELECT node_id FROM graph_names',
        'SELECT identifier FROM manual_nodes', 'SELECT identifier FROM contact_marks', 'SELECT node_id FROM record_owners',
        'SELECT a FROM graph_merges UNION SELECT b FROM graph_merges', 'SELECT a FROM graph_relations UNION SELECT b FROM graph_relations',
        'SELECT event_id FROM promises', 'SELECT identifier FROM mail_shown',
        'SELECT j.value FROM suggestions s, json_each(s.event_ids) j')


def owner_kept(db):
    """Identifiers and event ids the owner's word or work is on (a role, an edit, a name, a note, a merge, an owner, a
    promise or a to-do): a mailing that carries one still counts its sender."""
    found = set()
    for sql in KEPT:
        try:
            found |= {r[0] for r in db.execute(sql)}
        except sqlite3.OperationalError:
            pass  # a table this database doesn't have yet
    return found


# The senders the last build left out as mailings (mail_hidden), and the ones the owner showed as a person (mail_shown):
# those never are again.
SCHEMA = ('''CREATE TABLE IF NOT EXISTS mail_hidden(identifier TEXT PRIMARY KEY,name TEXT,why TEXT NOT NULL,mails INTEGER NOT NULL,last_at TEXT)''',
          '''CREATE TABLE IF NOT EXISTS mail_shown(identifier TEXT PRIMARY KEY,created_at TEXT NOT NULL)''')


def ensure(db):
    for sql in SCHEMA:
        db.execute(sql)


class Hidden:
    """What one build leaves out: {identifier: [name, why, mails, last_at, strength]}, the latest mail's name and
    reason. The strength adds up per day and fades like a person's, and one faded below floor would be nobody anyway.
    day_of(at): the owner's day; units(weight): whole units; faded({day: units}): the faded total (machine/graph/units.py)."""

    def __init__(self, floor, day_of, units, faded):
        self.floor, self.day_of, self.units, self.faded, self.found = floor, day_of, units, faded, {}
        self.days, self.latest, self.named = {}, {}, {}

    def add(self, found, why, at):
        """found: the mail's touches, its sender first. Returns the rest."""
        sender, name, when = found[0][0], found[0][1] or '', at.isoformat()
        row = self.found.setdefault(sender, [name, why, 0, '', 0.0])
        row[2] += 1
        days, day = self.days.setdefault(sender, {}), self.day_of(at)
        days[day] = days.get(day, 0) + self.units(found[0][2])
        # The latest mail's reason, and the latest name any mail gave: at the same time, the same one in any order
        self.latest[sender] = max(self.latest.get(sender, ('',)), (when, why))
        if name:
            self.named[sender] = max(self.named.get(sender, ('',)), (when, name))
        row[1], row[3] = self.latest[sender][1], self.latest[sender][0]
        row[0] = self.named[sender][1] if sender in self.named else row[0]
        return found[1:]

    def settle(self):
        """The strengths, once every mail is in."""
        for identifier, days in self.days.items():
            self.found[identifier][4] = self.faded(days)
        self.days, self.latest, self.named = {}, {}, {}

    def hidden(self, nodes):
        """The ones nobody's a person by, as mail_hidden's rows: another mail (or the owner) may have made them one anyway."""
        people = set()
        for n in nodes:
            info = n[9] if isinstance(n[9], dict) else json.loads(n[9] or '{}')
            people |= {n[0], *(info.get('identifiers') or ())}
        return [(i, *row[:4]) for i, row in self.found.items() if i not in people and row[4] >= self.floor]

    def publish(self, db, rows, only=None):
        """Keep the list (hidden): only the rows that changed. only: of these identifiers."""
        have = {r[0]: tuple(r) for r in db.execute('SELECT identifier,name,why,mails,last_at FROM mail_hidden') if only is None or r[0] in only}
        db.executemany('DELETE FROM mail_hidden WHERE identifier=?', [(i,) for i in have.keys() - {row[0] for row in rows}])
        db.executemany('INSERT OR REPLACE INTO mail_hidden(identifier,name,why,mails,last_at) VALUES(?,?,?,?,?)',
                       [row for row in rows if have.get(row[0]) != row])


def hidden_count(db):
    try:
        return db.execute('SELECT COUNT(*) FROM mail_hidden').fetchone()[0]
    except sqlite3.OperationalError:
        return 0


def hidden_page(db, cursor=0, limit=30):
    """Hidden senders, the latest first, a page at a time."""
    offset, limit = max(0, int(cursor or 0)), max(1, min(int(limit), 50))
    rows = db.execute('SELECT identifier,name,why,mails,last_at FROM mail_hidden ORDER BY last_at DESC,identifier LIMIT ? OFFSET ?',
                      (limit + 1, offset)).fetchall()
    items = [{'id': r[0], 'address': r[0].removeprefix('email:'), 'name': r[1] or r[0].removeprefix('email:'), 'why': r[2], 'mails': r[3],
              'last_at': r[4]} for r in rows[:limit]]
    return {'items': items, 'next': str(offset + limit) if len(rows) > limit else None, 'total': hidden_count(db)}


def show(db, identifier, now):
    """The owner's "Show as a person": their mail counts from the next build on, whatever it looks like."""
    identifier = str(identifier or '').strip().lower()
    if not identifier.startswith('email:') or '@' not in identifier:
        raise ValueError('identifier is a hidden sender, email:<address>')
    db.execute('INSERT OR IGNORE INTO mail_shown(identifier,created_at) VALUES(?,?)', (identifier, now))
    db.execute('DELETE FROM mail_hidden WHERE identifier=?', (identifier,))
    return {'identifier': identifier, 'shown': True}


def shared_inbox(group, name, domain, listed, kept, company, registrable):
    """Whether someone is an organization's shared inbox, not a person (machine/graph/core.py): every identifier an email address at
    the organization's domain shaped like a shared inbox (shared_address), and either no person's full name on it
    ("Klantenservice", "INFO", "Wes", the company's name: company, as graph.org_from_name read it, or no name) or
    mailings sent from it (listed: List-Unsubscribe, List-Id, Precedence bulk), a shop's newsletter in someone's name.
    "Jane Doe" answering from info@ stays a person, and so does anyone the owner's word or work is on (kept: a role, an
    edit, a name, a merge, Show as a person). registrable: the domain without its subdomains (enrichment.registrable)."""
    if not group or set(group) & set(kept) or not all(i.startswith('email:') and i.rsplit('@', 1)[1] == domain for i in group):
        return False
    if not all(shared_address(i[6:], str(registrable or domain).split('.')[0]) for i in group):
        return False
    return not person_shaped(name) or bool(company) or all(i in listed for i in group)
