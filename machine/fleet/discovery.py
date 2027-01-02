"""Finding people you know on the Network, privately, and suggesting a connection only when it would help (docs/network.md).

Two switches, both on by default at the Standard security level and off at Careful (the owner's own level, or a Careful
Work Fleet they are in). A switch the owner set themselves keeps their choice; picking a level again resets both to
its default. A Machine from before, where the owner never touched a switch, turns it on with its next round, and says
so once, quietly: a line in the Fleet log and in the Fleet tab's Network block, never a card.
- Check which of my contacts have a Machine: daily, and soon after someone new turns up in the graph or becomes findable on the Network, the
  Machine checks its strongest contacts against the Network without uploading them. Each address is hashed onto a group and blinded with a secret only this Machine knows; the Network raises
  them to its own secret and returns them with its (blinded) list of people who are findable; the Machine
  compares. Only the matches are then looked up by address, to learn their username and name.
- Let people who have my email find me: the Network adds the owner's account email to that list, and the addresses
  of the mail and calendar accounts this Machine connected (it says which; each can be turned off in the Fleet tab),
  except shared ones (info@, sales@, a team inbox: shared_addresses), which stay off until the owner turns one on.
  The Network keeps those blinded only, and an address that is someone else's sign-in finds nobody.

Phone numbers too, in E.164 (+15550100, the owner's region for a number without its country code). Findable: only
the owner's own numbers: their linked WhatsApp account's (kept in plain form on this Machine only, graph.keep_linked_number),
the ones saved under About you and config owner_phones, never a number seen in a message; each can be turned off like an address. Looked up: the numbers of
the strongest contacts the owner wrote to or met, or added a number to. Numbers are few enough to try them all, so
the Network gives no list of findable people for them: the Machine sends them blinded (match, no buckets), unblinds
H(x)^b and sends its tokens (phone_resolve), and the Network answers only for someone with a mutual reason (they
looked the owner up too, or they are friends). A Network from before without phone lookups: numbers are skipped.

Someone in a Work or Family Fleet with the owner is connected already: never suggested (nor by the Network, which
leaves them out of a lookup), until one of them leaves that Fleet. A friendship with them stays as it is.

A match becomes a card under Suggestions right away when it is new: the contacts found when the owner joins, and
someone who joins later, the strongest few (FRESH_CARDS) for a week. After that only when connecting has a concrete
use now: an open card with them, or a meeting with them soon. Other matches wait quietly in the Fleet tab's Network
block. The card suggests what they are
to the owner from structure only: the same work email domain as the owner's work accounts reads as a colleague;
anyone else is "friend or family", the owner picks. Connect sends an ordinary friend request: nothing connects
until they accept, and what is shared then follows the owner's friend rules (Ask me first by default). Everything
the Machine looked up and sent is in the Fleet log. Leave the Network ends findability and every friendship."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import secrets
import timeutil

from machine.store.graph_history import live
from machine.owner_error import OwnerError
from machine.phone_numbers import PHONE, number  # noqa: F401 (handed out as discovery.<name> too)

# The Network's group (cloud/discovery.py has the same): RFC 3526's 2048-bit MODP prime, its subgroup of squares.
P = int(
    'FFFFFFFFFFFFFFFFC90FDAA22168C234C4C6628B80DC1CD129024E088A67CC74020BBEA63B139B22514A08798E3404DD'
    'EF9519B3CD3A431B302B0A6DF25F14374FE1356D6D51C245E485B576625E7EC6F44C42E9A637ED6B0BFF5CB6F406B7ED'
    'EE386BFB5A899FA5AE9F24117C4B1FE649286651ECE45B3DC2007CB8A163BF0598DA48361C55D39A69163FA8FD24CF5F'
    '83655D23DCA3AD961C62F356208552BB9ED529077096966D670C354E4ABC9804F1746C08CA18217C32905E462E36CE3B'
    'E39E772C180E86039B2783A2EC07A28FB5C55DF06F4C52C9DE2BCBF6955817183995497CEA956AE515D2261898FA0510'
    '15728E5A8AACAA68FFFFFFFFFFFFFFFF', 16)
BYTES = (P.bit_length() + 7) // 8
Q = (P - 1) // 2
MAX_NUMBERS = 500            # the strongest contacts' numbers checked in one lookup (with MAX_CONTACTS within the Network's daily budget)
MAX_OWN_NUMBERS = 5          # the owner's own numbers they can be found by (the Network's limit)
MAX_CONTACTS = 1000          # the strongest contacts checked in one lookup (the Network's limit)
RESOLVE_BATCH = 50
LOOKUP_DAYS = 1              # how often the Machine looks all its contacts up again
NEW_EVERY = 15 * 60          # seconds between looks for contacts not looked up yet (someone new met, someone new findable)
JOINED_EVERY = NEW_EVERY     # seconds between asking the Network in which buckets someone became findable
REFRESH_DAYS = 7             # how often people already found are looked up by address again (name, username)
LATER_DAYS = 30              # "Not now" hides a person this long, unless something new comes up with them
MEETING_DAYS = 14
FRESH_DAYS = 7               # someone just found is suggested right away for this long, with or without a card or meeting
FRESH_CARDS = 5              # at most this many of them at once: the strongest contacts
STATUSES = ('new', 'requested', 'connected', 'later', 'never')
MAILBOXES = ('gog', 'broker', 'graph')  # transports that sign in to the owner's own mailbox or calendar (OAuth)
ADDRESS_DAYS = 7             # how often the findable addresses are sent again (also right away when they change)
SWITCHES = ('find', 'discoverable')  # Check which of my contacts have a Machine; Let people who have my email find me
DEFAULT_RETRY = 3600         # seconds before a default that could not be set (no username yet, the Network away) is tried again
DEFAULT_NOTE_DAYS = 30       # the Network block says it was turned on by default this long

SCHEMA = """
CREATE TABLE IF NOT EXISTS network_people(email TEXT PRIMARY KEY,node_id TEXT,username TEXT NOT NULL,name TEXT NOT NULL,
  hint TEXT NOT NULL,role TEXT,relation TEXT,reasons TEXT NOT NULL DEFAULT '[]',status TEXT NOT NULL,found_at TEXT NOT NULL,
  decided_at TEXT);
CREATE TABLE IF NOT EXISTS network_looked(email TEXT PRIMARY KEY,at TEXT NOT NULL);
"""


def normal(email):
    return str(email or '').strip().lower()


def bucket(email):
    return hashlib.sha256(normal(email).encode()).digest()[0]


def to_group(email):
    seed = normal(email).encode()
    wide = b''.join(hashlib.sha512(b'the-machine-network-discovery:%d:' % i + seed).digest() for i in range(5))
    return pow(int.from_bytes(wide, 'big') % P, 2, P)


def hexed(n):
    return format(n, 'x').rjust(BYTES * 2, '0')


def blind(emails, secret=None):
    """H(x)^a for each address, with one fresh secret a; and the set of their buckets (not which is whose)."""
    a = secret or (secrets.randbits(256) | 1)
    return a, [hexed(pow(to_group(e), a, P)) for e in emails], sorted({bucket(e) for e in emails})


def matches(emails, items, a, answer):
    """The addresses whose H(x)^ab the Network returned equal one of its people raised to our secret, H(y)^ba."""
    raised = answer.get('items') if isinstance(answer, dict) else None
    if not isinstance(raised, list) or len(raised) != len(items):
        return []
    found = set()
    for y in answer.get('found') or []:
        try:
            found.add(hexed(pow(int(str(y), 16), a, P)))
        except ValueError:
            continue
    return [e for e, x in zip(emails, raised) if isinstance(x, str) and x in found]


def phone_token(element):
    """A number as the Network keeps it: SHA-256 of H(n)^b (cloud/discovery.py has the same)."""
    return hashlib.sha256(b'the-machine-network-phone:' + element.encode()).hexdigest()


def tokens(raised, a):
    """The tokens of H(x)^ab the Network returned: raised to 1/a, that is H(x)^b, then hashed. None when incomplete."""
    inverse = pow(a, -1, Q)
    try:
        return [phone_token(hexed(pow(int(str(x), 16), inverse, P))) for x in raised]
    except ValueError:
        return None


def now():
    return timeutil.stamp()


def ensure(db):
    db.executescript(SCHEMA)
    if 'gone_at' not in {r[1] for r in db.execute('PRAGMA table_info(network_people)')}:
        db.execute('ALTER TABLE network_people ADD COLUMN gone_at TEXT')  # the last lookup no longer found them: no Machine shown


class Discovery:
    """Mixed into fleet.Fleet: the owner's Network discovery on their own Machine."""

    def network_settings(self):
        found = self.meta('network', {})
        return found if isinstance(found, dict) else {}

    def _set_network(self, **values):
        found = self.network_settings()
        found.update(values)
        self.set_meta('network', found)
        return found

    def fleet_mates(self):
        """Who is in a Work or Family Fleet with the owner, by username and by address: connected already, so never
        suggested as a friend. From the directory, so someone who leaves the Fleet is suggestable again."""
        names, emails = set(), set()
        for f in self.fleets().values():
            if f.get('kind') == 'friends':
                continue
            for m in f.get('members') or []:
                if m.get('me'):
                    continue
                if isinstance(m.get('username'), str) and m['username']:
                    names.add(m['username'].lower())
                emails |= {normal(e) for e in m.get('emails') or [] if isinstance(e, str)} | {normal(m.get('account_email'))}
        return names, emails - {''}

    def in_my_fleet(self, mates, username, email=''):
        names, emails = mates
        return str(username or '').lower() in names or normal(email) in emails

    def network_contacts(self, db):
        """The strongest people in the relationship graph with an address, the owner's own addresses left out: the ones
        the messages show and the ones the owner added to them (Edit), such as the address someone signed up with."""
        from machine.fleet.core import _emails
        mine = {normal(a.get('email')) for a in self.config.get('accounts', [])} | {normal(e) for e in self.my_emails()}
        out, seen = [], set()
        for row in db.execute(f"SELECT * FROM graph_nodes WHERE kind='person' AND quiet=0 AND {live()}>0 ORDER BY {live()} DESC LIMIT 3000"):  # never from history alone
            added = {normal(e.get('value')) for e in json.loads(row['info'] or '{}').get('emails') or () if isinstance(e, dict) and e.get('by') == 'owner'}
            for email in sorted(_emails(row) | {e for e in added if '@' in e}):
                if email in mine or email in seen:
                    continue
                seen.add(email)
                out.append((email, row['id'], row['name']))
                if len(out) >= MAX_CONTACTS:
                    return out
        return out

    def _region_code(self):
        from machine.people import crm_fixes
        return crm_fixes.calling_code(self.config)

    def own_number_sources(self):
        """{number: 'whatsapp' | 'about_you' | 'config'}: where each of the owner's own numbers came from."""
        out = {}
        try:
            with self.connect() as db:
                if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='owner_numbers'").fetchone():
                    code = self._region_code()
                    for value, source in db.execute('SELECT number,source FROM owner_numbers'):
                        found = number(value, code)
                        if found:
                            out[found] = source
        except Exception:  # noqa: BLE001 - no graph tables yet
            pass
        return out

    def own_numbers(self):
        """The owner's own numbers in E.164: the ones they entered (config owner_phones, top level or per account; About
        you) and from an account they linked. Never a number only seen in a message."""
        raw = [*(self.config.get('owner_phones') or ()), *(p for a in self.config.get('accounts', []) if isinstance(a, dict) for p in a.get('owner_phones') or ())]
        try:
            with self.connect() as db:
                if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='owner_numbers'").fetchone():
                    raw += [r[0] for r in db.execute('SELECT number FROM owner_numbers ORDER BY at')]
        except Exception:  # noqa: BLE001 - no graph tables yet
            pass
        code, out = self._region_code(), []
        for value in raw:
            found = number(value, code)
            if found and found not in out:
                out.append(found)
        return out[:MAX_OWN_NUMBERS]

    def network_numbers(self, db):
        """[(number, node_id, name)] for the strongest people in the graph the owner wrote to or met, or added a number to:
        the numbers the messages show (WhatsApp) and the ones the owner added (Edit). A stranger who only wrote to the
        owner is not looked up by number, nor a number only the phone's calls show. The owner's own numbers left out."""
        code, mine = self._region_code(), set(self.own_numbers())
        out, seen = [], set()
        for row in db.execute(f"SELECT id,name,info FROM graph_nodes WHERE kind='person' AND quiet=0 AND {live()}>0 ORDER BY {live()} DESC LIMIT 3000"):
            try:
                info = json.loads(row['info'] or '{}')
            except ValueError:
                continue
            added = [number(p.get('value'), code) for p in info.get('phones') or () if isinstance(p, dict) and p.get('by') == 'owner']
            calls = set(info.get('call_only') or ())  # a number only the phone's calls show goes to nobody: calls stay on the Machine
            found = [number('+' + i[3:]) for i in info.get('identifiers') or () if str(i).startswith('wa:') and i[3:].isdigit() and i not in calls] \
                if info.get('wrote') or info.get('met') else []
            for n in [*added, *found]:
                if not n or n in mine or n in seen:
                    continue
                seen.add(n)
                out.append((n, row['id'], row['name']))
                if len(out) >= MAX_NUMBERS:
                    return out
        return out

    def _hint(self, email):
        """colleague: the same work email domain as one of the owner's work accounts (not a free mail domain); else
        personal, and the owner says whether friend or family. Nothing is read from what anyone wrote."""
        from machine.graph import core as graph
        from machine.fleet.core import account_emails
        own = self.own_domains() if hasattr(self, 'own_domains') else set()
        domains = ({e.rsplit('@', 1)[1] for e in account_emails(self.config)} | own) - set(graph.FREEMAIL)
        return 'colleague' if email.rsplit('@', 1)[-1] in domains else 'personal'

    def _role(self, db, node_id, email):
        row = db.execute("SELECT role FROM person_roles WHERE identifier IN (?,?) AND source='owner'", (node_id or '', 'email:' + email)).fetchone() \
            if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='person_roles'").fetchone() else None
        return row['role'][:60] if row else None

    def network_reasons(self, db, node_id):
        """What connecting would help with now: an open card with them, a meeting with them soon. Empty: no card."""
        from machine.fleet.core import OPEN_CARD
        if not node_id:
            return []
        ids = {r[0] for r in db.execute('SELECT event_id FROM graph_events WHERE node_id=? ORDER BY at DESC LIMIT 500', (node_id,))}
        out = []
        if ids:
            for card in db.execute(f"SELECT id,title,event_ids FROM suggestions WHERE status IN ({','.join('?' * len(OPEN_CARD))}) "
                                   'ORDER BY created_at DESC LIMIT 300', OPEN_CARD):
                if ids & set(json.loads(card['event_ids'] or '[]')):
                    out.append({'kind': 'card', 'card': card['id'], 'title': card['title'][:120]})
                    break
        start = timeutil.clock()
        meeting = db.execute("SELECT e.occurred_at,e.title FROM graph_events g JOIN events e ON e.id=g.event_id WHERE g.node_id=? "
                             "AND e.kind='calendar.event' AND e.deleted=0 AND e.occurred_at>=? AND e.occurred_at<=? ORDER BY e.occurred_at LIMIT 1",
                             (node_id, start.isoformat(timespec='seconds'), (start + dt.timedelta(days=MEETING_DAYS)).isoformat(timespec='seconds'))).fetchone()
        if meeting:
            out.append({'kind': 'meeting', 'at': meeting['occurred_at'], 'title': meeting['title'][:120]})
        return out

    def fresh_people(self, db):
        """{email: reason} for the people just found on the Network (FRESH_DAYS), the strongest FRESH_CARDS of them: suggested
        right away, not only once there is a card or meeting with them. Found in the owner's first lookup: in their
        contacts; found later: they joined since."""
        settings = self.network_settings()
        since = (timeutil.clock() - dt.timedelta(days=FRESH_DAYS)).isoformat(timespec='seconds')
        rows = db.execute("SELECT p.email,p.found_at FROM network_people p LEFT JOIN graph_nodes g ON g.id=p.node_id "
                          "WHERE p.status='new' AND p.found_at>=? ORDER BY COALESCE(g.strength,0) DESC,p.found_at DESC LIMIT ?",
                          (since, FRESH_CARDS)).fetchall()
        first = settings.get('first_done') or ''
        return {r['email']: {'kind': 'contact' if not first or r['found_at'] <= first else 'joined', 'at': r['found_at']} for r in rows}

    # -- the owner's own addresses
    def own_addresses(self):
        """The addresses of the mail and calendar accounts this Machine signed in to: the owner's, verifiably."""
        found = []
        for account in self.config.get('accounts', []):
            email = normal(account.get('email'))
            if '@' in email and ' ' not in email and email not in found and \
                    (account.get('transport') in MAILBOXES or account.get('service') in ('gmail', 'calendar', 'outlook', 'outlook_calendar', 'icloud_calendar', 'caldav', 'exchange')):
                found.append(email)
        return found

    def shared_addresses(self):
        """The connected addresses other people read too, so not findable unless the owner turns one on: a role or team
        inbox by its name (info@, sales@, support@: own_addresses.ROLE), a mailbox shared from a Fleet, an address a
        Fleet teammate also has, and one the owner or the Machine marked as the team's or shared (Settings, Account)."""
        from machine import own_addresses as known
        from machine.shared_accounts import received  # noqa: PLC0415
        out = {e for e in self.own_addresses() if known.role_like(e)}
        out |= {normal(a.get('email')) for a in self.config.get('accounts', []) if isinstance(a, dict) and received(a)}
        out |= self.fleet_mates()[1]
        try:
            with self.connect() as db:
                known.ensure(db)
                out |= known.team(db, self.config)
                out |= {r[0] for r in db.execute("SELECT address FROM own_addresses WHERE state='shared'")}
        except Exception:  # noqa: BLE001 - no address table yet: by name and Fleet only
            pass
        return out & set(self.own_addresses())

    def _findable_wanted(self):
        """The connected addresses to be findable by: each one the owner turned on, and the rest unless turned off or shared."""
        found = self.network_settings()
        off, on, shared = set(found.get('address_off') or []), set(found.get('address_on') or []), self.shared_addresses()
        return [e for e in self.own_addresses() if e in on or (e not in off and e not in shared)]

    def _numbers_wanted(self):
        """The owner's own numbers to be findable by: each one unless they turned it off."""
        off = set(self.network_settings().get('address_off') or [])
        return [n for n in self.own_numbers() if n not in off]

    def send_findable(self):
        """Tell the Network which connected addresses and own numbers the owner can be found by (the ones not turned
        off). A Network from before that doesn't take numbers says nothing about them: none findable."""
        wanted, numbers = self._findable_wanted(), self._numbers_wanted()
        body = {'action': 'discoverable', 'on': True, 'emails': wanted}
        if numbers or self.network_settings().get('numbers_sent'):
            body['phones'] = numbers  # none any more: [] takes the last one off
        found = self.relay.call('POST', '/discover', body, timeout=30) or {}
        addresses = [a for a in found.get('addresses') or [] if isinstance(a, dict) and isinstance(a.get('email'), str)]
        account = next((normal(a['email']) for a in addresses if a.get('source') == 'account'), self.network_settings().get('account_email'))
        phones = [p for p in found.get('phones') or [] if isinstance(p, str) and p in numbers] if isinstance(found.get('phones'), list) else []
        self._set_network(discoverable=bool(found.get('discoverable')), findable=[normal(a['email']) for a in addresses] + phones,
                          findable_sent=wanted, numbers_sent=numbers, findable_at=now(), account_email=account)
        return found

    def _findable_due(self):
        found = self.network_settings()
        return bool(found.get('discoverable')) and (found.get('findable_sent') != self._findable_wanted() or
                                                     found.get('numbers_sent', []) != self._numbers_wanted() or not found.get('findable_at') or
                                                     found['findable_at'] < (timeutil.clock() - dt.timedelta(days=ADDRESS_DAYS)).isoformat(timespec='seconds'))

    # -- the defaults: on at Standard, off at Careful, the owner's own choice kept
    def network_chosen(self):
        """The switches the owner set themselves. Before the defaults, a switch only had a value once the owner set it
        (and Not now on the card was their answer to checking contacts), so that is what counts there."""
        found = self.network_settings()
        if isinstance(found.get('chosen'), list):
            return set(found['chosen'])
        return {k for k in SWITCHES if k in found} | ({'find'} if found.get('asked') else set())

    def _choose(self, *switches):
        self._set_network(chosen=sorted(self.network_chosen() | set(switches)))

    def network_default(self):
        """What both switches are when the owner hasn't chosen: off at Careful (their own level or a Careful Work Fleet's), else on."""
        from machine import security_levels
        with self.connect() as db:
            return not (security_levels.label(db) == 'careful' or security_levels.careful_fleets(db))

    def network_defaults(self):
        """Set each switch the owner hasn't chosen to its default; one quiet line in the Fleet log when that changes something.
        Returns the switches it changed."""
        found, chosen = self.network_settings(), self.network_chosen()
        if not isinstance(found.get('chosen'), list):
            self._set_network(chosen=sorted(chosen))
        todo = [k for k in SWITCHES if k not in chosen]
        if not todo:
            return []
        on, changed = self.network_default(), []
        if 'find' in todo and bool(found.get('find')) != on:
            self._set_network(find=on)
            changed.append('find')
        if 'discoverable' in todo and bool(found.get('discoverable')) != on and self._ago(found.get('default_failed'), DEFAULT_RETRY):
            try:
                if on:
                    self.send_findable()
                else:
                    answer = self.relay.call('POST', '/discover', {'action': 'discoverable', 'on': False}, timeout=30)
                    self._set_network(discoverable=bool((answer or {}).get('discoverable')), findable=[], findable_sent=None)
            except Exception:  # noqa: BLE001 - no username yet, or the Network away: tried again within the hour
                self._set_network(default_failed=now())
            if bool(self.network_settings().get('discoverable')) == on:
                changed.insert(0, 'discoverable')
        if changed:
            self._set_network(default_at=now(), default_on=on, **({'default_failed': None} if 'discoverable' in changed else {}))
            what = {(True, ('discoverable', 'find')): 'Now findable by people who have your email, and checking your contacts privately',
                    (True, ('discoverable',)): 'Now findable by people who have your email',
                    (True, ('find',)): 'Now checking your contacts privately',
                    (False, ('discoverable', 'find')): 'Careful level: not findable by email, contacts not checked',
                    (False, ('discoverable',)): 'Careful level: not findable by email',
                    (False, ('find',)): 'Careful level: contacts not checked'}[(on, tuple(changed))]
            with self.connect() as db:
                self.log(db, 'out', self.friends_ref() or 'friends', None, 'Network', 'discover', what, 'default')
        return changed

    # -- the lookups
    def _ago(self, value, seconds):
        return not value or value < (timeutil.clock() - dt.timedelta(seconds=seconds)).isoformat(timespec='seconds')

    def _joined(self):
        """The buckets someone became findable in since the last time this Machine asked (hourly); kept until a lookup
        of the contacts in them went through. A Network from before that doesn't say: none."""
        found = self.network_settings()
        pending = set(found.get('joined_buckets') or [])
        if self._ago(found.get('joined_checked'), JOINED_EVERY):
            since = found.get('joined_since') or found.get('last')
            answer = self.relay.call('POST', '/discover', {'action': 'status', 'joined_since': since}, timeout=30) or {}
            new = {b for b in answer.get('joined') or [] if isinstance(b, int) and 0 <= b < 256}
            pending |= new
            self._set_network(joined_checked=now(), joined_since=answer.get('at') if isinstance(answer.get('at'), str) else since,
                              joined_buckets=sorted(pending))
        return pending

    def discovery_round(self, force=False):
        """With "Check which of my contacts have a Machine" on: look all the contacts up daily (or now, when forced), and every NEW_EVERY the ones
        not looked up yet or in a bucket where someone became findable; every time, bring the reasons of the people
        found up to date, and mark the ones who became friends."""
        self.network_defaults()
        if self._findable_due():
            try:
                self.send_findable()  # a new or removed account, or a week on
            except Exception:  # the next round tries again
                pass
        found = self.network_settings()
        if not found.get('find'):
            return 0
        full = force or self._ago(found.get('last'), LOOKUP_DAYS * 86400)
        looked = 0
        if full or self._ago(found.get('new_at'), NEW_EVERY):
            with self.connect() as db:
                ensure(db)
                contacts = self.network_contacts(db)
                done = {r[0] for r in db.execute('SELECT email FROM network_looked')}
            if not full:
                self._set_network(new_at=now())
                joined = self._joined() if contacts else set()
                contacts = [c for c in contacts if c[0] not in done or bucket(c[0]) in joined]
            if contacts:
                looked = self._lookup(contacts, full, found)
            looked += self._number_lookup(full)
            if full:
                self._set_network(last=now(), new_at=now())
            self._set_network(joined_buckets=[])
        if full and not found.get('first_done'):
            self._set_network(first_done=now())  # the lookup when the owner joined: what it found is "in your contacts"
        friends = self.network_friends()
        mates = self.fleet_mates()
        with self.connect() as db:
            ensure(db)
            fresh = self.fresh_people(db)
            for row in db.execute("SELECT * FROM network_people WHERE status IN ('new','requested','later')").fetchall():
                if row['status'] != 'requested' and row['username'] not in friends and self.in_my_fleet(mates, row['username'], row['email']):
                    # In a Fleet together: connected already, no friend suggestion. Found again once one of them leaves it
                    db.execute('DELETE FROM network_people WHERE email=?', (row['email'],))
                    continue
                status = 'connected' if row['username'] in friends else row['status']
                if status == 'later' and row['decided_at'] and row['decided_at'] < (timeutil.clock() - dt.timedelta(days=LATER_DAYS)).isoformat(timespec='seconds'):
                    status = 'new'
                reasons = self.network_reasons(db, row['node_id'])
                if not reasons and row['email'] in fresh:  # just found: suggested now, not only once there is a card or meeting
                    reasons.append(fresh[row['email']])
                if status == 'later' and reasons and json.dumps(reasons) != row['reasons'] and \
                        {r.get('card') or r.get('at') for r in reasons} - {r.get('card') or r.get('at') for r in json.loads(row['reasons'] or '[]')}:
                    status = 'new'  # something new came up with them
                db.execute('UPDATE network_people SET status=?,reasons=? WHERE email=?', (status, json.dumps(reasons), row['email']))
        return looked

    def _number_lookup(self, full):
        """One lookup of the contacts' numbers (all daily, else the ones not looked up yet): blinded through match with
        no buckets, then the tokens. Only someone with a mutual reason comes back. Never fails the round: a Network
        without phone lookups (or one away, or the day's budget spent) leaves the numbers for the next one."""
        with self.connect() as db:
            ensure(db)
            contacts = self.network_numbers(db)
            done = {r[0] for r in db.execute("SELECT email FROM network_looked WHERE email LIKE '+%'")}
        if not full:
            contacts = [c for c in contacts if c[0] not in done]
        if not contacts:
            return 0
        numbers = [c[0] for c in contacts]
        a, items, _ = blind(numbers)
        try:
            answer = self.relay.call('POST', '/discover', {'action': 'match', 'items': items, 'buckets': []}, timeout=120)
            raised = answer.get('items') if isinstance(answer, dict) else None
            sent = tokens(raised, a) if isinstance(raised, list) and len(raised) == len(items) else None
            result = self.relay.call('POST', '/discover', {'action': 'phone_resolve', 'tokens': sent}, timeout=60) if sent else None
        except Exception:  # noqa: BLE001 - the Network away, the day's budget spent, or a Network from before
            return 0
        if not isinstance(result, dict) or not isinstance(result.get('people'), list):
            self._set_network(numbers_unsupported=now())
            return 0
        by_token = dict(zip(sent, contacts))
        people = [(by_token[p['token']], p) for p in result['people'] if isinstance(p, dict) and p.get('token') in by_token and isinstance(p.get('username'), str)]
        with self.connect() as db:
            known = {r[0] for r in db.execute("SELECT email FROM network_people WHERE email LIKE '+%'")}
            by_name = {r[0] for r in db.execute("SELECT username FROM network_people WHERE email NOT LIKE '+%'")}
            db.executemany('INSERT OR REPLACE INTO network_looked(email,at) VALUES(?,?)', [(n, now()) for n in numbers])
            gone = 'gone_at' in {r[1] for r in db.execute('PRAGMA table_info(network_people)')}
            hits = {c[0] for c, _ in people}
            if gone:  # found again or not: whether they still have a Machine follows this lookup (graph.network_marks)
                db.executemany('UPDATE network_people SET gone_at=NULL WHERE email=?', [(n,) for n in hits])
                db.executemany('UPDATE network_people SET gone_at=coalesce(gone_at,?) WHERE email=?', [(now(), n) for n in set(numbers) - hits])
            new = 0
            for (n, node_id, name), p in people:
                if p['username'][:40] in by_name:
                    continue  # found by an address already: one suggestion per person
                new += n not in known
                db.execute('INSERT INTO network_people(email,node_id,username,name,hint,role,status,found_at) VALUES(?,?,?,?,?,?,?,?) '
                           "ON CONFLICT(email) DO UPDATE SET username=excluded.username,name=excluded.name,node_id=excluded.node_id,"
                           "status=CASE WHEN excluded.status='connected' THEN 'connected' ELSE network_people.status END",
                           (n, node_id, p['username'][:40], str(p.get('name') or name)[:80], 'personal', None,
                            'connected' if p.get('friends') else 'new', now()))
            if full or new:
                self.log(db, 'out', self.friends_ref() or 'friends', None, 'Network', 'discover',
                         f'Checked {len(numbers)} numbers privately; {len(people) if full else new} {"on the Network" if full else "newly found on the Network"}', 'done')
        self._set_network(numbers_unsupported=None)
        return len(numbers)

    def _lookup(self, contacts, full, found):
        """One blinded lookup of these contacts; then the matches not found before are looked up by address (and, once
        every REFRESH_DAYS, the ones found before too: a new name or username). The Fleet log says what was checked:
        every daily lookup, and a small one when it found someone."""
        emails = [c[0] for c in contacts]
        a, items, buckets = blind(emails)
        answer = self.relay.call('POST', '/discover', {'action': 'match', 'items': items, 'buckets': buckets}, timeout=120)
        if not isinstance(answer, dict) or not isinstance(answer.get('items'), list) or len(answer['items']) != len(items) or not isinstance(answer.get('found'), list):
            raise OwnerError('The Network match response was incomplete; contacts remain pending')
        hits = matches(emails, items, a, answer)
        with self.connect() as db:
            known = {r[0] for r in db.execute('SELECT email FROM network_people')}
            looked = {r[0] for r in db.execute('SELECT email FROM network_looked')}
        refresh = full and self._ago(found.get('refreshed'), REFRESH_DAYS * 86400)
        # A positive match is not finished until its resolve response was committed. In an incremental pass,
        # a known-but-unchecked address is an unfinished refresh, not a reason to skip it for another day.
        todo = [h for h in hits if h not in known] + [h for h in hits if h in known and (refresh or (not full and h not in looked))]
        by_email = {c[0]: c for c in contacts}
        people, resolved = [], set()
        for i in range(0, min(len(todo), 100), RESOLVE_BATCH):
            batch = todo[i:min(i + RESOLVE_BATCH, 100)]
            try:
                result = self.relay.call('POST', '/discover', {'action': 'resolve', 'emails': batch}, timeout=60) or {}
                if not isinstance(result.get('people'), list):
                    break  # an incomplete response is not an empty successful lookup
                people += result['people']
                resolved.update(batch)
            except ValueError:  # enough for today (429): the rest stay eligible on the next incremental pass
                break
        pending = set(todo) - resolved
        with self.connect() as db:
            if full:
                db.execute("DELETE FROM network_looked WHERE email NOT LIKE '+%'")
            # Remove pending hits from an older full lookup too. Store progress with the returned people, never
            # before the resolve call: a restart or failed response then safely repeats only a read.
            db.executemany('DELETE FROM network_looked WHERE email=?', [(e,) for e in pending])
            db.executemany('INSERT OR REPLACE INTO network_looked(email,at) VALUES(?,?)', [(e, now()) for e in emails if e not in pending])
            # Found again or not: whether they still have a Machine (graph.network_marks) follows this lookup
            db.executemany('UPDATE network_people SET gone_at=NULL WHERE email=?', [(e,) for e in hits])
            db.executemany('UPDATE network_people SET gone_at=coalesce(gone_at,?) WHERE email=?', [(now(), e) for e in set(emails) - set(hits)])
            for p in people:
                email = normal(p.get('email'))
                if email not in by_email or not isinstance(p.get('username'), str):
                    continue
                node_id = by_email[email][1]
                status = 'connected' if p.get('friends') else 'new'
                db.execute('INSERT INTO network_people(email,node_id,username,name,hint,role,status,found_at) VALUES(?,?,?,?,?,?,?,?) '
                           "ON CONFLICT(email) DO UPDATE SET username=excluded.username,name=excluded.name,node_id=excluded.node_id,"
                           "status=CASE WHEN excluded.status='connected' THEN 'connected' ELSE network_people.status END",
                           (email, node_id, p['username'][:40], str(p.get('name') or by_email[email][2])[:80], self._hint(email),
                            self._role(db, node_id, email), status, now()))
            new = len([p for p in people if normal(p.get('email')) not in known])
            if full or new:
                self.log(db, 'out', self.friends_ref() or 'friends', None, 'Network', 'discover',
                         f'Checked {len(emails)} contacts privately; {len(people) if full else new} {"on the Network" if full else "newly found on the Network"}', 'done')
        refresh_pending = pending if refresh else set(found.get('refresh_pending') or []) - resolved
        values = {'checked': now(), 'refresh_pending': sorted(refresh_pending)}
        if (refresh or found.get('refresh_pending')) and not refresh_pending:
            values['refreshed'] = now()
        self._set_network(**values)
        return len(emails)

    # -- the owner's own
    def network_action(self, do, email='', relation=''):
        """find_on / find_off, discoverable_on / discoverable_off, address_on / address_off (one connected address),
        connect (as friend, family or colleague), later, never, leave."""
        email = normal(email)
        if do in ('find_on', 'find_off'):
            self._set_network(find=do == 'find_on', asked=True)
            self._choose('find')
            with self.connect() as db:
                self.log(db, 'out', self.friends_ref() or 'friends', None, 'Network', 'discover',
                         'Check which of my contacts have a Machine: ' + ('on' if do == 'find_on' else 'off'), 'done')
            if do == 'find_on':
                try:
                    self.discovery_round(force=True)
                except Exception as error:  # the next round tries again
                    return {'find': True, 'note': f'Looking up later ({type(error).__name__})'}
            return {'find': do == 'find_on'}
        if do in ('address_on', 'address_off'):
            if email not in self.own_addresses() and email not in self.own_numbers():
                raise OwnerError('Not one of your connected addresses or numbers')
            found = self.network_settings()  # the owner's word on this address, kept whatever it looks like
            off = set(found.get('address_off') or []) - {email} | ({email} if do == 'address_off' else set())
            on = set(found.get('address_on') or []) - {email} | ({email} if do == 'address_on' else set())
            self._set_network(address_off=sorted(off), address_on=sorted(on))
            if self.network_settings().get('discoverable'):
                self.send_findable()
            with self.connect() as db:
                self.log(db, 'out', self.friends_ref() or 'friends', None, 'Network', 'discover',
                         f'Findable by {email}: ' + ('on' if do == 'address_on' else 'off'), 'done')
            return {'email': email, 'findable': email in (self.network_settings().get('findable') or [])}
        if do in ('discoverable_on', 'discoverable_off'):
            self._choose('discoverable')
            if do == 'discoverable_on':
                self.send_findable()
            else:
                found = self.relay.call('POST', '/discover', {'action': 'discoverable', 'on': False}, timeout=30)
                self._set_network(discoverable=bool((found or {}).get('discoverable')), findable=[], findable_sent=None)
            with self.connect() as db:
                self.log(db, 'out', self.friends_ref() or 'friends', None, 'Network', 'discover',
                         'Findable by my email: ' + ('on' if do == 'discoverable_on' else 'off'), 'done')
            return {'discoverable': self.network_settings().get('discoverable', False)}
        if do == 'leave':
            self.relay.call('POST', '/discover', {'action': 'leave'}, timeout=60)
            self._set_network(find=False, discoverable=False, asked=True, findable=[], findable_sent=None)
            self._choose(*SWITCHES)
            with self.connect() as db:
                ensure(db)
                db.execute('DELETE FROM network_people')
                db.execute('DELETE FROM network_looked')
                self.log(db, 'out', self.friends_ref() or 'friends', None, 'Network', 'discover', 'Left the Network: friends removed, not findable', 'done')
            self.directory(refresh=True)
            return {'left': True}
        if do == 'asked':
            self._set_network(asked=True)
            self._choose('find')
            return {'asked': True}
        with self.connect() as db:
            ensure(db)
            row = db.execute('SELECT * FROM network_people WHERE email=?', (email,)).fetchone()
        if not row:
            raise OwnerError('Not someone found on the Network')
        if do == 'connect':
            relation = relation if relation in ('friend', 'family', 'colleague') else ('colleague' if row['hint'] == 'colleague' else 'friend')
            if row['username'] in self.network_friends():
                return self._connected_already(email, relation)
            try:
                self.friend_action('add', row['username'])
            except ValueError as error:
                if getattr(error, 'code', None) != 409:
                    raise
                self.directory(refresh=True)  # friends already since the last directory (they accepted, or it was theirs)
                if row['username'] not in self.network_friends():
                    raise
                return self._connected_already(email, relation)
            with self.connect() as db:
                db.execute("UPDATE network_people SET status='requested',relation=?,decided_at=? WHERE email=?", (relation, now(), email))
            return {'status': 'requested', 'relation': relation}
        if do in ('later', 'never'):
            with self.connect() as db:
                db.execute('UPDATE network_people SET status=?,decided_at=? WHERE email=?', (do, now(), email))
            return {'status': do}
        raise ValueError('Unknown Network action')

    def network_friends(self):
        """The usernames of the owner's friends, from the directory's friends group."""
        ref = self.friends_ref()
        return {m.get('username') for m in self.teammates(ref) if m.get('username')} if ref else set()

    def _connected_already(self, email, relation):
        with self.connect() as db:
            db.execute("UPDATE network_people SET status='connected',relation=?,decided_at=? WHERE email=?", (relation, now(), email))
            self.log(db, 'out', self.friends_ref() or 'friends', None, 'Network', 'discover', 'Friends already: nothing sent', 'done')
        return {'status': 'connected', 'relation': relation}

    def network_view(self):
        """Read only: a view never waits on another step's write lock (a long history import holds it for minutes).
        Someone found who is a friend already (their request accepted, added from the Fleet tab) shows as connected
        here; the next discovery round stores it."""
        found = self.network_settings()
        friends, mates = self.network_friends(), self.fleet_mates()
        with self.connect() as db:
            ensure(db)
            rows = db.execute("SELECT * FROM network_people WHERE status<>'never' ORDER BY found_at DESC LIMIT 200").fetchall()
        people = []
        for r in rows:
            status = 'connected' if r['status'] in ('new', 'requested', 'later') and r['username'] in friends else r['status']
            if status in ('new', 'later') and self.in_my_fleet(mates, r['username'], r['email']):
                continue
            people.append({**{k: r[k] for k in ('email', 'username', 'name', 'hint', 'role', 'relation', 'found_at')}, 'status': status,
                           'reasons': json.loads(r['reasons'] or '[]')})
        findable, off, account = set(found.get('findable') or []), set(found.get('address_off') or []), found.get('account_email')
        addresses = [{'email': account, 'account': True, 'on': True, 'findable': account in findable}] if account else []
        wanted, shared = set(self._findable_wanted()), self.shared_addresses()
        addresses += [{'email': e, 'account': False, 'on': e in wanted, 'findable': e in findable, 'shared': e in shared}
                      for e in self.own_addresses() if e != account]
        numbers = set(self._numbers_wanted())
        sources = self.own_number_sources()
        addresses += [{'email': n, 'account': False, 'on': n in numbers, 'findable': n in findable, 'shared': False, 'phone': True,
                       'source': sources.get(n, 'config')} for n in self.own_numbers()]
        # Turned on by default (not by the owner) in the last DEFAULT_NOTE_DAYS: the Network block says so, with Turn off
        note = found.get('default_at') if found.get('default_on') and found.get('discoverable') and 'discoverable' not in self.network_chosen() \
            and not self._ago(found.get('default_at'), DEFAULT_NOTE_DAYS * 86400) else None
        # The question "Which of your contacts have a Machine?": only where the default leaves it off (Careful). At Standard the
        # next round turns it on by itself (network_defaults), so a question shown before that went away without an answer.
        # App.fleet_view holds it back on someone's first day.
        ask = found.get('find') is None and not found.get('asked') and not self.network_default()
        return {'find': found.get('find'), 'discoverable': found.get('discoverable'), 'asked': bool(found.get('asked')), 'ask': ask, 'default_at': note,
                'last': max(filter(None, (found.get('last'), found.get('checked'))), default=None), 'people': people, 'addresses': addresses}
