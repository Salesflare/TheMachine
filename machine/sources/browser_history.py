"""Browser history from The Machine's browser extension (extension/, extension/STORE.md; docs/sources.md, Browser
history): the extension reads the browser's history (chrome.history) once its owner agreed in the extension's own page,
leaves out what must stay in the browser (extension/sanitize.js), and posts the visits in batches to its Machine. Built
as The Machine app's phone feed is (phone_app.py), with its own token and tables.

- Pairing: Connections, + Add, Browser history (browser_history_pair, an owner action from the dashboard's own origin)
  makes the account the first time and a one-time code (CODE, CODE_SECONDS). The extension sends the code to
  POST /api/browser/pair over the owner's own sign-in there (the hosted gate's, or Tailscale) and gets its token once.
  Only the token's SHA-256 is kept (browser_devices.token_hash); Remove on the card (browser_history_remove) or the
  extension's own Disconnect ("end") ends it, and Disconnect ends every one.
- POST /api/browser/history takes a batch with that token (exactly one X-Browser-Token), sent to the upload host the
  extension stored when pairing (on a hosted Machine its gate's own, GET /_machine/upload-host), without cookies: on a
  Machine of their own over its Tailscale sign-in, on a hosted Machine the token alone as the gate passed it on (gate_passed, X-Machine-Route: browser), as the phone's.
- What reaches the Machine is checked again here (clean, the same rules as extension/sanitize.js and the same cases,
  extension/tests/sanitize-cases.json). Each visit waits in browser_inbox, its address and title sealed (message_seal
  INBOX), and sync turns them into browser.visit and browser.search events marked reviewed: context for search, Talk and
  agents, never a review, a to-do or a model call by itself. The address stays out of ids and checkpoints: source_id is
  the address's hash and the visit's time.
- One visit from two browsers (Chrome syncs the phone's visits to every desktop) is one event: the same address and
  second give the same source_id, whichever browser sent it.
- One ordered stream: the extension sends its visits, removals and clears as operations in the order they happened,
  each with a stable id it keeps until the Machine counts it (accept). An address deleted in the browser (or removed
  from the extension's list) is forgotten up to the removal's time, every visit of it from then or before; all
  history cleared forgets everything before then. That is kept as the address's hash (browser_forgotten) as soon as
  it comes in, so no backfill after pairing again, other browser or batch sent again brings it back, and a visit
  after it stays; a removal the Machine counted outlives the browser's token (revoke keeps it). The inbox is applied
  in its order and leaves with its events in one transaction (_apply, commit_page's consumed). A deleted visit keeps
  no address, title or metadata (_tombstone). Visits and searches are kept like every other source's events, with no
  age limit, until the owner removes them; a removal stays in browser_forgotten for good (one row per address), so
  a backfill of an old visit never brings a removed page back. Delete shared history on the card (forget_all) hides
  all of it from every read at once (browser_hidden: each event stored by then, as it was, never by a clock; SHOWN)
  and purges it in batches after.
- Bounded: a batch is at most BATCH_BYTES and OPS_MAX operations; a browser at most PER_HOUR visits
  and REQUESTS_PER_MINUTE requests; the inbox at most INBOX_MAX rows; BROWSERS_MAX live browsers per Machine. Nothing a
  visit says is logged."""
import datetime as dt
import hashlib
import json
import re
import secrets
import time
import urllib.parse

from machine import kinds
from machine.url_keys import ORIGIN_ROUTES, RULES, SENSITIVE_PATHS, decoded, key_like, token_like, words as _words  # noqa: F401 (extension/sanitize.js: the same tests)
from machine.sources import phone_app
from machine.sources.android import ONE_TIME_CODE
from timeutil import now


SERVICE, TRANSPORT = 'browser', 'extension'
KINDS = kinds.of(service=SERVICE)  # browser.visit, browser.search
IN_KINDS = '(' + ','.join(f"'{k}'" for k in KINDS) + ')'  # SQL: kind IN {IN_KINDS}
Limits, Refused, read_body, AHEAD_MS = phone_app.Limits, phone_app.Refused, phone_app.read_body, phone_app.AHEAD_MS  # the phone's, the same
TOKEN_PREFIX = 'tmbr1_'
TOKEN = re.compile(r'tmbr1_[A-Za-z0-9_-]{43}')  # the hosted gate checks X-Browser-Token against this before it passes one on
DEVICE_ID = re.compile(r'br_[0-9a-f]{16}')
CODE_LETTERS = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'  # no 0/O or 1/I: read off a screen and typed
CODE = re.compile(r'[A-HJ-NP-Z2-9]{8}')
CODE_SECONDS = 600
BATCH_BYTES = 256 * 1024  # the hosted gate passes no more (the cloud repo)
PAIR_BYTES = 2048
OPS_MAX = 500  # visits, removals and clears in one batch
OP_ID = re.compile(r'[A-Za-z0-9_-]{1,40}')
KEY = re.compile(r'[0-9a-f]{32}')  # url_key
PER_HOUR = 5000
REQUESTS_PER_MINUTE = 30
INBOX_MAX = 20000
BROWSERS_MAX = 10
URL_MAX, TITLE_MAX, QUERY_MAX, LABEL_MAX = 2048, 300, 300, 60
READ_ROWS = 500  # inbox rows a read takes; the rest the next one, at once
# A Machine before this one moved a visit stamped ahead back to its clock + AHEAD_MS, so that visit's key isn't the one
# a replay of it gives. Delete shared history keeps such a page or search out by its address for this long past the
# delete (plus AHEAD_MS): a clock more than a day ahead is taken as broken
LEGACY_SHIFT_MS = 24 * 3600 * 1000
LEGACY_MARK = '!old'  # in browser_seen after an address's hash: a visit of it received before the upgrade (sync), at_ms
# its latest time as taken (0: not known). Both of its hashes are marked: its address's and its deletion key's
CANON_ROWS = 1000  # stored visits one read re-keys under new key rules (_canon); the rest the next one, at once
FORGET_ROWS = 1000  # visits one read deletes for a cleared history; the rest the next one, at once
HEARTBEAT_SECONDS = 3600
READ_SECONDS = 600  # the browsers push and each upload wakes the read (App.collector_wake): no 15-second polling

SCHEMA = ('CREATE TABLE IF NOT EXISTS browser_devices(id TEXT PRIMARY KEY,account_id TEXT NOT NULL,token_hash TEXT NOT NULL,'
          'code_hash TEXT,code_until TEXT,label TEXT NOT NULL,created_at TEXT NOT NULL,paired_at TEXT,last_seen TEXT,'
          'received INTEGER NOT NULL DEFAULT 0,synced INTEGER,ended_at TEXT,ended_why TEXT,control INTEGER NOT NULL DEFAULT 0,'
          "control_hash TEXT NOT NULL DEFAULT '')",
          'CREATE INDEX IF NOT EXISTS browser_devices_token ON browser_devices(token_hash)',
          'CREATE TABLE IF NOT EXISTS browser_inbox(id INTEGER PRIMARY KEY AUTOINCREMENT,account_id TEXT NOT NULL,device TEXT NOT NULL,'
          "kind TEXT NOT NULL DEFAULT 'visit',payload TEXT NOT NULL,received_at TEXT NOT NULL)",
          # what was removed, by the address's hash ('*': all history cleared) and until when: a visit of it from then
          # or before never comes in again, whichever browser sends it and in whatever order (a backfill after pairing
          # again too); a later visit does
          'CREATE TABLE IF NOT EXISTS browser_forgotten(account_id TEXT NOT NULL,key TEXT NOT NULL,until_ms INTEGER NOT NULL,'
          'PRIMARY KEY(account_id,key))',
          # each search's own key as it came in (seen_key): one search event stands for every search of its words in its
          # ten minutes, so Delete shared history tombstones each of them, not only the one the event kept (forget_all)
          'CREATE TABLE IF NOT EXISTS browser_seen(account_id TEXT NOT NULL,key TEXT NOT NULL,at_ms INTEGER NOT NULL,'
          'PRIMARY KEY(account_id,key)) WITHOUT ROWID',
          # what Delete shared history took: each event stored by then, at its version then (one changed since, a
          # search of its words made after, stands), never read again (SHOWN) while sync purges it in batches. Kept
          # by the rows themselves, never by a clock: one put back since hides nothing new, misses nothing old
          'CREATE TABLE IF NOT EXISTS browser_hidden(account_id TEXT NOT NULL,event_id INTEGER NOT NULL,version INTEGER NOT NULL,'
          'PRIMARY KEY(account_id,event_id)) WITHOUT ROWID',
          # when this Machine began keeping each search's own key (ensure): what was received before came in on a
          # Machine that may have moved its time (forget_all, LEGACY_SHIFT_MS). Told apart by the rows themselves, never
          # a clock (one put back makes an old visit look new): the highest event and inbox ids given out by then
          # (sqlite_sequence: AUTOINCREMENT never gives one again); `at` only caps the key rules' cutoff (_cutoff)
          'CREATE TABLE IF NOT EXISTS browser_since(id INTEGER PRIMARY KEY CHECK(id=1),at TEXT NOT NULL,'
          'events_upto INTEGER NOT NULL,inbox_upto INTEGER NOT NULL)',
          # the key rules (url_keys.RULES) an account's stored visits are keyed by, and how far their re-keying got
          # (events.id): a change to the rules re-keys them (_canon); cutoff: the last removal kept by a key alone
          # from before, up to which no visit is taken any more (its address has no key under the rules now); old_ids:
          # the events up to this id were kept under rules from before (a deleted one, its address gone, keeps its old
          # key for good: forget_all)
          'CREATE TABLE IF NOT EXISTS browser_canon(account_id TEXT PRIMARY KEY,rules INTEGER NOT NULL,after INTEGER NOT NULL DEFAULT 0,'
          'cutoff INTEGER NOT NULL DEFAULT 0,old_ids INTEGER NOT NULL DEFAULT 0)',
          # an address's key under earlier rules and its key now ('': left out now): a deletion by either matches both
          'CREATE TABLE IF NOT EXISTS browser_alias(account_id TEXT NOT NULL,old TEXT NOT NULL,new TEXT NOT NULL,'
          'PRIMARY KEY(account_id,old)) WITHOUT ROWID',
          'CREATE INDEX IF NOT EXISTS browser_alias_new ON browser_alias(account_id,new)',
          # each stored visit's deletion keys: its original address's key (the address as key rules 1 kept it, before
          # any shortening: the extension's `del`, or the address an extension from before sent), never the address.
          # A removal deletes only the visits it names by that key, never others its shortened address shares (_apply)
          'CREATE TABLE IF NOT EXISTS browser_dkey(account_id TEXT NOT NULL,dkey TEXT NOT NULL,source_id TEXT NOT NULL,'
          'PRIMARY KEY(account_id,dkey,source_id)) WITHOUT ROWID',
          'CREATE INDEX IF NOT EXISTS browser_dkey_source ON browser_dkey(account_id,source_id)',
          # the latest time a visit of each deletion key came in at (inbox_add; one queued before the upgrade as the
          # inbox drains, sync), whatever event it went into: how far a removal of it reaches (_removal_reach)
          'CREATE TABLE IF NOT EXISTS browser_reach(account_id TEXT NOT NULL,dkey TEXT NOT NULL,at_ms INTEGER NOT NULL,'
          'PRIMARY KEY(account_id,dkey)) WITHOUT ROWID',
          # each visit a browser sent stamped ahead of the Machine's clock as it came in (its clock fast), by its event id
          # and time: a clear from that browser, its clock put right since, still reaches each one exactly; kept past the
          # browser's token (one paired again can't be matched to it: a clear says it is partial, _clear_reach)
          'CREATE TABLE IF NOT EXISTS browser_ahead(account_id TEXT NOT NULL,device TEXT NOT NULL,source_id TEXT NOT NULL,'
          'at_ms INTEGER NOT NULL,search INTEGER NOT NULL,PRIMARY KEY(account_id,device,source_id,at_ms)) WITHOUT ROWID',
          # each removal and clear a browser sent, by its operation id: its reach is fixed when it first comes in, and
          # one sent again (its answer lost) is taken as done, never reaching further (a visit after it stays), with
          # the same answer (partial: a clear that may not reach all, _clear_reach)
          'CREATE TABLE IF NOT EXISTS browser_removals(device TEXT NOT NULL,op_id TEXT NOT NULL,partial INTEGER NOT NULL DEFAULT 0,'
          'PRIMARY KEY(device,op_id)) WITHOUT ROWID')

# Every read of events leaves out what Delete shared history took (browser_hidden), before its purge reaches it:
# Store.events (Search, Ask, Talk, the dashboard), and each id query that picks browsing rows. `{e}`: the events alias.
SHOWN = 'NOT EXISTS (SELECT 1 FROM browser_hidden bh WHERE bh.account_id={e}.account_id AND bh.event_id={e}.id AND {e}.version<=bh.version)'

# The rules of extension/sanitize.js, the same lists (tests/test_browser_history.py compares them)
SENSITIVE_DOMAINS = (
    '1password.com', 'bitwarden.com', 'lastpass.com', 'dashlane.com', 'keepersecurity.com', 'nordpass.com',
    'pass.proton.me', 'account.proton.me', 'accounts.google.com', 'myaccount.google.com', 'passwords.google.com',
    'login.microsoftonline.com', 'login.live.com', 'account.live.com', 'account.microsoft.com', 'appleid.apple.com',
    'okta.com', 'auth0.com', 'onelogin.com', 'duosecurity.com', 'id.atlassian.com',
    'paypal.com', 'wise.com', 'revolut.com', 'n26.com', 'monzo.com', 'chase.com', 'wellsfargo.com', 'citi.com',
    'hsbc.com', 'barclays.co.uk', 'ing.com', 'ing.be', 'ing.nl', 'kbc.be', 'belfius.be', 'bnpparibasfortis.be',
    'rabobank.nl', 'abnamro.nl', 'americanexpress.com', 'capitalone.com', 'schwab.com', 'fidelity.com', 'coinbase.com')
SIGNIN_LABELS = ('login', 'signin', 'auth', 'sso', 'oauth', 'idp', 'accounts', 'account', 'secure', 'passport', 'myaccount')
TOKEN_PARAMS = ('token', 'access_token', 'id_token', 'refresh_token', 'code', 'auth', 'key', 'apikey', 'api_key', 'password',
                'pass', 'pwd', 'session', 'sessionid', 'sid', 'jwt', 'oauth_token', 'oauth_verifier', 'magic', 'signature', 'sig', 'otp', 'ticket')
MACHINE_DOMAINS = ('themachine.computer',)
PRIVATE_SUFFIXES = ('localhost', 'local', 'internal', 'lan', 'home.arpa')
ENGINES = (('Google', re.compile(r'(?:www\.)?google\.(?:[a-z]{2,3}|co\.[a-z]{2}|com\.[a-z]{2})'), ('/search',),
            {'q': None, 'tbm': re.compile(r'[a-z]{2,8}'), 'udm': re.compile(r'\d{1,3}')}),
)  # Google only, as the privacy policy says
KEEP_PARAMS = ((re.compile(r'(?:www\.|m\.)?youtube\.com'), '/watch', {'v': re.compile(r'[A-Za-z0-9_-]{11}')}),
               (re.compile(r'news\.ycombinator\.com'), '/item', {'id': re.compile(r'\d{1,12}')}))


def title_of(text, cleaned=None):
    """A page's title as it may be kept (extension/sanitize.js title, the same rules): '' when its address said so
    (cleaned['titled'] false: a search, a payment page) or when it carries a one-time code; at most TITLE_MAX
    characters."""
    if cleaned is not None and cleaned.get('titled') is False:
        return ''
    line = ' '.join(str(text or '').split())
    return '' if ONE_TIME_CODE.search(line) else line[:TITLE_MAX]


def _allowed(first, keep, q=None):
    return [(k, q if k == 'q' else first.get(k)) for k in keep if (k == 'q' and q) or (k != 'q' and first.get(k) and keep[k].fullmatch(first[k]))]


def _under(host, domain):
    return host == domain or host.endswith('.' + domain)


def _encode(pairs):
    return '&'.join(urllib.parse.quote(k, safe="-_.!~*'()") + '=' + urllib.parse.quote(v, safe="-_.!~*'()").replace('%20', '+')
                    for k, v in pairs)


def clean(raw, exclusions=(), machine_hosts=(), rules=None):
    """A visited address as it may be kept: {'url', 'host', 'search': {'engine', 'q'} | None, 'titled'}, or
    {'drop': reason}. extension/sanitize.js clean, the same rules. The browser checked it already, this checks it
    again. rules: an earlier version of the key rules (url_keys.RULES), for the keys stored under it."""
    rules = RULES if rules is None else rules
    try:
        parts = urllib.parse.urlsplit(str(raw or '').strip())
        port = parts.port
    except ValueError:
        return {'drop': 'unreadable'}
    if not parts.scheme:
        return {'drop': 'unreadable'}
    if parts.scheme.lower() not in ('http', 'https'):
        return {'drop': 'scheme'}
    if parts.username is not None or parts.password is not None:
        return {'drop': 'credentials'}
    host = (parts.hostname or '').rstrip('.')
    if not host:
        return {'drop': 'unreadable'}
    if '.' not in host or ':' in host or re.fullmatch(r'\d{1,3}(?:\.\d{1,3}){3}', host) or any(_under(host, s) for s in PRIVATE_SUFFIXES):
        return {'drop': 'private'}
    if any(_under(host, d) for d in MACHINE_DOMAINS) or any(h and host == h for h in machine_hosts):
        return {'drop': 'machine'}
    if (any(_under(host, d) for d in SENSITIVE_DOMAINS) or host.split('.')[0] in SIGNIN_LABELS
            or any('bank' in label for label in host.split('.')[:-1])):
        return {'drop': 'sensitive'}
    if any(d and _under(host, d) for d in exclusions):
        return {'drop': 'excluded'}
    path = parts.path or '/'
    read = [decoded(p) for p in path.split('/') if p]
    if any(p in SENSITIVE_PATHS for p in read):
        return {'drop': 'sensitive'}
    params = urllib.parse.parse_qsl(parts.query, keep_blank_values=True)
    if any((k := decoded(name)) in TOKEN_PARAMS or k.endswith(('token', '_key', 'password')) for name, _ in params):
        return {'drop': 'token'}
    scheme = parts.scheme.lower()
    default = {'http': 80, 'https': 443}[scheme]
    origin = f'{scheme}://{host}' + (f':{port}' if port and port != default else '')
    segments = path.split('/')
    cut = next((i for i, part in enumerate(segments) if key_like(part, rules)), None)
    kept_path = path if cut is None else '/'.join(segments[:cut]) or '/'
    first = {}
    for k, v in params:
        first.setdefault(k, v)
    for name, pattern, paths, keep in ENGINES if cut is None else ():
        if pattern.fullmatch(host) and path in paths:
            q = ' '.join(first.get('q', '').split())[:QUERY_MAX].rstrip(' ')  # cleaned again, it gives itself (url_key)
            if not q:
                return {'drop': 'empty_search'}
            if any(key_like(w, rules) for w in q.split(' ')):
                return {'drop': 'token'}
            return {'url': origin + kept_path + '?' + _encode(_allowed(first, keep, q)), 'host': host,
                    'search': {'engine': name, 'q': q}, 'titled': False}
    if any(w in ORIGIN_ROUTES for p in read for w in _words(p)):
        return {'url': origin + '/', 'host': host, 'search': None, 'titled': False}
    kept = next((_allowed(first, keep) for pattern, at, keep in KEEP_PARAMS if cut is None and pattern.fullmatch(host) and path == at), [])
    return {'url': origin + kept_path + ('?' + _encode(kept) if kept else ''), 'host': host, 'search': None, 'titled': True}


def readable(accounts):
    """The ids of the accounts a model may read outside Search, Ask and Talk (a review, a to-do's run, the agent's
    events and related, background embeddings): every one but Browser history's. Those three read browsing only
    through their own path (SearchAskApp.search_ask_browsing)."""
    return [a['id'] for a in accounts if a.get('service') != SERVICE]


def token_hash(token):
    return hashlib.sha256(str(token).encode()).hexdigest()


def url_key(url):
    """The address's part of a visit's source_id: its hash, so the address itself stays out of ids."""
    return hashlib.sha256(('browser\n' + url).encode()).hexdigest()[:32]


def label_of(value):
    return ' '.join(re.sub(r'[\x00-\x1f\x7f<>]', ' ', str(value or '')).split())[:LABEL_MAX] or 'Browser'


def ensure(db):
    for statement in SCHEMA:
        db.execute(statement)
    if db.execute('INSERT OR IGNORE INTO browser_since(id,at,events_upto,inbox_upto) VALUES(1,?,'
                  "(SELECT coalesce(max(seq),0) FROM sqlite_sequence WHERE name='events'),"
                  "(SELECT coalesce(max(seq),0) FROM sqlite_sequence WHERE name='browser_inbox'))", (now(),)).rowcount:  # once: the first start with it
        # Each address a removal (or a Delete) forgot before came in on a Machine that may have moved its time: a
        # legacy address (LEGACY_MARK), as a visit received before is (forget_all)
        db.executemany('INSERT INTO browser_seen(account_id,key,at_ms) VALUES(?,?,?) ON CONFLICT(account_id,key) DO UPDATE SET at_ms=max(at_ms,excluded.at_ms)',
                       [(r[0], _address(r[1]) + LEGACY_MARK, r[2]) for r in db.execute(
                           "SELECT account_id,key,until_ms FROM browser_forgotten WHERE key<>'*'").fetchall()])
    if 'legacy_ms' not in {r[1] for r in db.execute('PRAGMA table_info(browser_forgotten)')}:
        # How far a tombstone made under key rules from before (url_keys.RULES) reaches: every one kept until now, and
        # what Delete shared history writes for visits not re-keyed yet (forget_all). Kept apart from until_ms (the
        # latest of either, for the key itself): only this moves the cutoff (_cutoff), so a delete under the rules now
        # never moves it, also of the same key
        db.execute('ALTER TABLE browser_forgotten ADD COLUMN legacy_ms INTEGER NOT NULL DEFAULT 0')
        db.execute("UPDATE browser_forgotten SET legacy_ms=until_ms WHERE key<>'*'")
    if 'control' not in {r[1] for r in db.execute('PRAGMA table_info(browser_devices)')}:
        # Whether the person said yes to browsing in this browser (controls): a browser paired before that, or for
        # its history only, never gets the Machine's browsing until it says so (machine/browser_control.py)
        db.execute('ALTER TABLE browser_devices ADD COLUMN control INTEGER NOT NULL DEFAULT 0')
    if 'control_hash' not in {r[1] for r in db.execute('PRAGMA table_info(browser_devices)')}:
        # Browsing's own key (pair): never the history token, so a history token can't let a browser browse
        db.execute("ALTER TABLE browser_devices ADD COLUMN control_hash TEXT NOT NULL DEFAULT ''")
        db.execute('UPDATE browser_devices SET control=0')
    if 'prefer' not in {r[1] for r in db.execute('PRAGMA table_info(browser_devices)')}:
        # Browse with, as the Machine keeps it (browser_control): what routes its browsing, whatever Chrome says
        db.execute('ALTER TABLE browser_devices ADD COLUMN prefer TEXT')
    # after every column it names exists (a Machine from before has the table without them: SCHEMA leaves it as is)
    db.execute('CREATE INDEX IF NOT EXISTS browser_devices_control ON browser_devices(control_hash)')


def app_account(config):
    """The Browser history account the extension's browsers feed, or None (not set up, or disconnected since)."""
    return next((a for a in config.get('accounts', []) if a.get('service') == SERVICE and a.get('transport') == TRANSPORT), None)


def new_account(config):
    """Browser history's account: 'browser' (or 'browser-2' when that id is taken), Personal until the owner says Work
    on its card (connect_scope): browsing is the owner's own, whatever profile it came from."""
    taken = {a.get('id') for a in config.get('accounts', [])}
    name = next(n for n in ('browser', *(f'browser-{i}' for i in range(2, 100))) if n not in taken)
    return {'id': name, 'service': SERVICE, 'transport': TRANSPORT, 'boundary': 'personal:me', 'poll_seconds': 15}


def new_code(store, account_id):
    """A one-time pairing code for a new browser ('ABCD-EFGH'), good for CODE_SECONDS; an earlier unused one ends."""
    code = ''.join(secrets.choice(CODE_LETTERS) for _ in range(8))
    at = dt.datetime.fromisoformat(now())
    with store.connect() as db:
        db.execute("UPDATE browser_devices SET code_hash=NULL,ended_at=?,ended_why='code_replaced' WHERE paired_at IS NULL AND ended_at IS NULL",
                   (at.isoformat(),))
        db.execute('INSERT INTO browser_devices(id,account_id,token_hash,code_hash,code_until,label,created_at) VALUES(?,?,?,?,?,?,?)',
                   ('br_' + secrets.token_hex(8), account_id, '', token_hash(code), (at + dt.timedelta(seconds=CODE_SECONDS)).isoformat(),
                    'Browser', at.isoformat()))
    return code[:4] + '-' + code[4:]


def pair(store, config, code, label, control=False, token=None):
    """The extension's code for its keys: (device id, token, account id, control token or None); Refused 401
    unknown_code for a code this Machine didn't give, gave over CODE_SECONDS ago, or already took. Beyond BROWSERS_MAX
    the oldest browser ends. control: the person said yes to browsing in it (consent page): the browser gets browsing's
    own key too, never the history token (browser_control's connection takes only that one). A browser paired for its
    history only turns browsing on with a new code, its token given (`token`): the code (the owner's yes, from their
    dashboard) is taken and that browser gets browsing's key; nothing else of it changes. Only a code does: a history
    batch can turn browsing off, never on (accept)."""
    code = str(code or '').upper().replace('-', '').strip()
    if not CODE.fullmatch(code):
        raise Refused(401, 'unknown_code')
    account = app_account(config)
    if not account:
        raise Refused(410, 'turned_off')
    stamp, keys = now(), [TOKEN_PREFIX + secrets.token_urlsafe(32) for _ in range(2)]
    control_token = keys[1] if control is True else None
    with store.connect() as db:
        if token is not None:
            device = device_for(db, token)
            if not device or device['account_id'] != account['id'] or control is not True:
                raise Refused(401, 'unknown_browser')
            # One statement takes the code: of two requests with it at once, only one gets a row back (the other 401)
            if not db.execute("UPDATE browser_devices SET code_hash=NULL,code_until=NULL,ended_at=?,ended_why='used_for_control' "
                              'WHERE code_hash=? AND code_until>? AND paired_at IS NULL AND ended_at IS NULL AND account_id=? RETURNING id',
                              (stamp, token_hash(code), stamp, account['id'])).fetchone():
                raise Refused(401, 'unknown_code')
            db.execute('UPDATE browser_devices SET control=1,control_hash=? WHERE id=? AND ended_at IS NULL', (token_hash(control_token), device['id']))
            return device['id'], token, account['id'], control_token
        row = db.execute('UPDATE browser_devices SET token_hash=?,code_hash=NULL,code_until=NULL,label=?,paired_at=?,control=?,control_hash=? '
                         'WHERE code_hash=? AND code_until>? AND paired_at IS NULL AND ended_at IS NULL AND account_id=? RETURNING id',
                         (token_hash(keys[0]), label_of(label), stamp, int(control is True), token_hash(control_token) if control_token else '',
                          token_hash(code), stamp, account['id'])).fetchone()
        if not row:
            raise Refused(401, 'unknown_code')
        for old in db.execute('SELECT id FROM browser_devices WHERE paired_at IS NOT NULL AND ended_at IS NULL '
                              'ORDER BY paired_at DESC,rowid DESC').fetchall()[BROWSERS_MAX:]:
            revoke(store, old['id'], 'too_many', db)
    return row['id'], keys[0], account['id'], control_token


def kept_prefer(store, device, prefer=None):
    """Browse with for a live browser, as the Machine keeps it: with `prefer`, store it (True once stored; False for a
    browser that isn't live); without, the stored one (None before any)."""
    with store.connect() as db:
        if prefer is not None:
            return bool(db.execute('UPDATE browser_devices SET prefer=? WHERE id=? AND ended_at IS NULL', (prefer, device)).rowcount)
        row = db.execute('SELECT prefer FROM browser_devices WHERE id=? AND ended_at IS NULL', (device,)).fetchone()
        return row['prefer'] if row else None


def revoke(store, device=None, why='removed', db=None):
    """End a browser's token (every browser's, and any code not used yet, with device None): it can't send again, and
    what it sent that wasn't read yet goes too. The row stays (which browser, since when, how much it brought, why it
    ended); what it brought in stays, until the owner removes it."""
    if db is None:
        with store.connect() as db:
            return revoke(store, device, why, db)
    where, args = ('id=? AND ', (device,)) if device is not None else ('', ())
    # its visits not read yet go; what it removed stays and is read (a deletion the Machine acknowledged is never lost)
    db.execute("DELETE FROM browser_inbox WHERE kind='visit'" + (' AND device=?' if device is not None else ''), args)
    db.execute('DELETE FROM browser_removals' + (' WHERE device=?' if device is not None else ''), args)  # it sends none again
    ended = db.execute(f"UPDATE browser_devices SET token_hash='',control_hash='',control=0,code_hash=NULL,ended_at=?,ended_why=? WHERE {where}ended_at IS NULL",
                       (now(), why, *args)).rowcount
    from machine import browser_control  # its live connection too, at once (it imports nothing from here)
    browser_control.revoked(device)
    return ended


def browsers(db, account_id=None):
    """The paired browsers with a live token, for the card: id, name, when it paired and was last heard from, and
    whether it sends the visits it syncs from other devices."""
    rows = db.execute('SELECT id,label,paired_at,last_seen,synced FROM browser_devices WHERE paired_at IS NOT NULL AND ended_at IS NULL '
                      + ('AND account_id=? ' if account_id else '') + 'ORDER BY paired_at', (account_id,) if account_id else ()).fetchall()
    return [{**dict(r), 'synced': None if r['synced'] is None else bool(r['synced'])} for r in rows]


def waiting(rows):
    """No browser has sent anything yet: the card says it waits for one, never Connected."""
    return not any(r['last_seen'] for r in rows)


def token_of(headers):
    """A request's one X-Browser-Token: '' with none, None with more than one (refused, as the hosted gate does)."""
    found = headers.get_all('X-Browser-Token') or []
    return None if len(found) > 1 else (found[0] if found else '')


def gate_passed(config, client, headers, token=None):
    """An upload a hosted Machine's gate passed on without the owner's sign-in (as phone_app.gate_passed): only
    POST /api/browser/history with a well-formed X-Browser-Token, marked X-Machine-Route: browser by this Machine's own
    Caddy. The token is then the only key, checked in admit. Never on a Machine we don't host. `token`: the browser
    control's, from its subprotocol (machine/browser_control.py token_of), instead of the header."""
    from machine.sources.gateway import hosted
    token = token_of(headers) if token is None else token
    return (client == '127.0.0.1' and headers.get('X-Machine-Route') == 'browser' and TOKEN.fullmatch(token or '')
            is not None and hosted(config))


def device_for(db, token, control=False):
    """The live browser a key is for: its history token, or with `control` browsing's own key (pair)."""
    if not TOKEN.fullmatch(str(token or '')):
        return None
    if control:
        return db.execute("SELECT * FROM browser_devices WHERE control_hash=? AND control_hash!='' AND control=1 AND ended_at IS NULL",
                          (token_hash(token),)).fetchone()
    return db.execute('SELECT * FROM browser_devices WHERE token_hash=? AND ended_at IS NULL', (token_hash(token),)).fetchone()


LIMITS = Limits(REQUESTS_PER_MINUTE, PER_HOUR)
UNKNOWN_PER_MINUTE = 20
UNKNOWN = Limits(UNKNOWN_PER_MINUTE, 1)  # unknown tokens and wrong codes, all together


def refuse_unknown(unknown, reason, clock=time.monotonic):
    unknown.take('unknown', 0, clock)
    raise Refused(401, reason)


def admit(store, config, token, limits=LIMITS, unknown=UNKNOWN, control=False):
    """Before the body is read (machine/web/handler.py browser_upload): the browser's row, its request counted, or
    Refused. An unknown token gets 401 at once, under UNKNOWN's small allowance (429 past it). control: browsing's
    key (machine/web/handler.py browser_control), never the history token."""
    with store.connect() as db:
        device = device_for(db, token, control)
    if not device:
        refuse_unknown(unknown, 'unknown_browser')
    if not app_account(config) or app_account(config)['id'] != device['account_id']:
        raise Refused(410, 'turned_off')
    limits.take(device['id'], 0)
    return device


def _at(value, clock, visit=False):
    """An operation's time as sent. A visit stamped further ahead than AHEAD_MS is left out (ValueError), never moved:
    a visit keeps its own time, so it keeps its key (event_of's source_id) whenever it comes in again (forget_all). A
    removal stamped ahead counts from then (dropping it would lose a deletion)."""
    if not isinstance(value, int) or isinstance(value, bool) or not 0 < value < 10 ** 14:
        raise ValueError('time')
    limit = int(clock() * 1000) + AHEAD_MS
    if visit and value > limit:
        raise ValueError('ahead')
    return min(value, limit)


def _entry(op, machine_hosts, clock):
    """One operation from the extension as browser_inbox keeps it, or None for one that stays out (a page the rules
    leave out). ValueError: malformed, left out on its own (the rest of the batch comes in)."""
    if not isinstance(op, dict) or not isinstance(op.get('id'), str) or not OP_ID.fullmatch(op['id']):
        raise ValueError('op')
    kind = op.get('op')
    at_ms = _at(op.get('at_ms'), clock, visit=kind not in ('clear', 'remove'))
    if kind == 'clear':
        return {'kind': 'removed_all', 'at_ms': at_ms, 'op': op['id']}
    if kind == 'remove' and 'url' not in op:  # by its key alone (url_key, as the extension keeps what it sent)
        if not isinstance(op.get('key'), str) or not KEY.fullmatch(op['key']):
            raise ValueError('key')
        return {'kind': 'removed', 'key': op['key'], 'del': _del(op, op['key']), 'at_ms': at_ms, 'op': op['id']}
    url = op.get('url')
    if not isinstance(url, str) or not 0 < len(url) <= URL_MAX:
        raise ValueError('url')
    if kind == 'remove':
        kept = clean(url)
        return {'kind': 'removed', 'url': kept['url'], 'del': _del(op, original_key(url, kept)), 'at_ms': at_ms, 'op': op['id']} if 'url' in kept else None
    title, transition, synced = op.get('title', ''), op.get('transition', ''), op.get('synced', False)
    if (kind != 'visit' or not isinstance(title, str) or len(title) > 4 * TITLE_MAX or not isinstance(transition, str)
            or not re.fullmatch(r'[a-z_]{0,40}', transition) or not isinstance(synced, bool)):
        raise ValueError('visit')
    kept = clean(url, machine_hosts=machine_hosts)
    if 'drop' in kept:
        return None
    title = title_of(title, kept)  # a search is its words; a title with a one-time code never comes in
    return {'kind': 'visit', 'url': kept['url'], 'title': title, 'at_ms': at_ms, 'transition': transition, 'synced': synced,
            'del': _del(op, original_key(url, kept, machine_hosts))}


def original_key(url, kept, machine_hosts=()):
    """An address's deletion key (browser_dkey): its key as key rules 1 cleaned it, before any shortening since (the
    extension's `del` is the same; one from before sent it so cleaned), or its key now when those rules leave it out."""
    first = clean(url, machine_hosts=machine_hosts, rules=1)
    return url_key(first['url'] if 'url' in first else kept['url'])


def _del(op, sent):
    """An operation's deletion key (browser_dkey): the extension's own `del` (its original address under key rules 1),
    or for an extension from before, the key of the address as it sent it (its rules were those)."""
    return op['del'] if isinstance(op.get('del'), str) and KEY.fullmatch(op['del']) else sent


def deletion_key(row):
    """An inbox row's deletion key; one queued on a Machine from before keeps the address as that extension sent it."""
    return row.get('del') or row.get('key') or url_key(row['url'])


def accept(store, config, token, body, device, limits=LIMITS, clock=time.time):
    """A batch from a browser (POST /api/browser/history): {'ops': [...], 'synced': bool, 'end': bool}, one ordered
    stream of the browser's own operations, each with its stable id: {'id', 'op': 'visit', 'url', 'title', 'at_ms',
    'transition', 'synced'}, {'id', 'op': 'remove', 'key' (url_key) or 'url', 'at_ms'} (that address forgotten up to then) or {'id', 'op':
    'clear', 'at_ms'} (all history cleared then). An empty one says the browser is still there; "end" is the extension's
    Disconnect; "control": false is the person's no to browsing in it (its browsing key ends); true changes nothing, as
    only a new code turns browsing on (pair). A malformed operation is left out on its own. Returns {'accepted': n, 'left_out': n, 'removed': [ids]}, adding up to the
    operations sent; raises Refused, whose 401 and 410 make the extension forget its token. device: the row admit gave
    before the body was read (its request already counted)."""
    if len(body) > BATCH_BYTES:
        raise Refused(413, 'too_big')
    account = app_account(config)
    if not account or account['id'] != device['account_id']:
        raise Refused(410, 'turned_off')
    hosts = [str(h).split(':')[0].lower() for h in (config.get('dashboard_host'), *config.get('dashboard_aliases', [])) if h]
    try:
        batch = json.loads(body)
        ops, synced, end, control = batch.get('ops', []), batch.get('synced'), batch.get('end', False), batch.get('control')
        if not isinstance(ops, list) or len(ops) > OPS_MAX or synced not in (None, True, False) or not isinstance(end, bool) \
                or control not in (None, True, False):
            raise ValueError('batch')
    except (ValueError, TypeError, AttributeError):
        raise Refused(400, 'invalid_batch') from None
    entries, removed = [], []
    for op in ops:
        try:
            if entry := _entry(op, hosts, clock):
                entries.append(entry)
            if op.get('op') in ('remove', 'clear'):
                removed.append(op['id'])  # taken (one whose address the rules leave out has nothing to forget)
        except (ValueError, TypeError, AttributeError):
            continue  # this one only: the rest comes in
    limits.take(device['id'], sum(e['kind'] == 'visit' for e in entries), request=False)
    if control is False:  # off at once; on only with a new code from the owner (pair), never from this token
        with store.connect() as db:
            db.execute("UPDATE browser_devices SET control=0,control_hash='' WHERE id=? AND ended_at IS NULL", (device['id'],))
        from machine import browser_control
        browser_control.revoked(device['id'])
    partial = []
    taken = inbox_add(store, account['id'], device['id'], entries, synced, end, now_ms=int(clock() * 1000), partial=partial)
    if taken is False:
        raise Refused(401, 'unknown_browser')  # removed or disconnected while this batch came in: nothing of it kept
    if taken is None:
        raise Refused(503, 'inbox_full', 300)
    # `removed` says this Machine takes a removal by its key, and which it took: the extension sends removals only to
    # such a Machine, and keeps any not named here
    # `partial`: a clear that may have left visits stored on this Machine before its update (_clear_reach): the
    # extension points to Delete shared history
    # `others`: another browser is paired, or one shared history and some is still stored: a deletion this browser
    # can't send (never sent from here) may still be on the Machine from it (the extension points to Delete shared history)
    return {'accepted': len(entries), 'left_out': len(ops) - len(entries), 'removed': removed, **({'partial': partial} if partial else {}),
            'others': others(store, account['id'], device['id'])}


def others(store, account_id, device):
    """Whether a browser other than `device` is paired, or shared history and some of it is still stored."""
    with store.connect() as db:
        return _others(db, account_id, device)


def _others(db, account_id, device):
    return bool(db.execute(
        'SELECT 1 FROM browser_devices WHERE account_id=? AND id<>? AND (ended_at IS NULL AND paired_at IS NOT NULL OR received>0 '
        f"AND EXISTS (SELECT 1 FROM events WHERE account_id=? AND deleted=0 AND kind IN {IN_KINDS})) LIMIT 1",
        (account_id, device, account_id)).fetchone())


def forgotten_key(entry):
    """An inbox removal's key in browser_forgotten and how far it reaches: all history cleared ('*'), a removal's
    deletion key (only the visits it names, _apply), or one visit a clear reached exactly (removed_visit: its event id,
    to the end of its second; a search's own key, _clear_reach)."""
    if entry['kind'] == 'removed_all':
        return '*', entry['at_ms']
    if entry['kind'] == 'removed_visit':
        sid = entry['source_id']
        return (seen_key(sid, entry['at_ms']), entry['at_ms']) if entry['search'] else (sid, _visit_until(sid, 'browser.visit', entry['at_ms'], 0))
    return deletion_key(entry), entry['at_ms']


def _named(dkey):
    """The stored events a deletion key names (SQL on `events`, and its arguments): those browser_dkey links to it, and
    one stored from before with none whose address is that key. A removal's reach and its purge both use it."""
    return ('(source_id IN (SELECT source_id FROM browser_dkey WHERE account_id=events.account_id AND dkey=?) OR source_id>=? '
            'AND source_id<? AND NOT EXISTS (SELECT 1 FROM browser_dkey d WHERE d.account_id=events.account_id AND '
            'd.source_id=events.source_id))', (dkey, dkey + ':', dkey + ';'))


def _taken(db, account_id, device, row, clock_ms):
    """A visit taken from a browser: its time by its deletion key (browser_reach), and, stamped ahead of the Machine's
    clock then (clock_ms), the visit itself (browser_ahead)."""
    db.execute('INSERT INTO browser_reach(account_id,dkey,at_ms) VALUES(?,?,?) ON CONFLICT(account_id,dkey) DO UPDATE '
               'SET at_ms=max(at_ms,excluded.at_ms)', (account_id, deletion_key(row), row['at_ms']))
    if row['at_ms'] > clock_ms and (event := event_of({'id': account_id}, row)):
        db.execute('INSERT OR IGNORE INTO browser_ahead(account_id,device,source_id,at_ms,search) VALUES(?,?,?,?,?)',
                   (account_id, device or '', event['source_id'], row['at_ms'], int(event['kind'] == 'browser.search')))


def _key_waiting(store, db, account_id):
    """Visits queued before the upgrade (no deletion key kept) get theirs, as _apply keys them (deletion_key), and are
    taken (_taken, against the Machine's clock when they came in): before a removal or clear decides how far it reaches."""
    for r in db.execute("SELECT id,device,payload,received_at FROM browser_inbox WHERE account_id=? AND kind='visit' "
                        "AND json_extract(payload,'$.del') IS NULL", (account_id,)).fetchall():
        row = _opened(store, r['payload'])
        db.execute("UPDATE browser_inbox SET payload=json_set(payload,'$.del',?) WHERE id=?", (deletion_key(row), r['id']))
        _taken(db, account_id, r['device'], row, _ms(r['received_at']))


def _clear_reach(db, account_id, device, entry, pending=()):
    """A browser's clear of all its history: its own time for every browser's visits (the clear itself), and each visit
    already taken from that browser stamped later (its clock was ahead), exactly that visit or search (removed_visit).
    Whether the clear is partial is decided as the purge decides (_apply): by each visit, and each search a search event
    groups (_searches_left), never the event's own time. Any one taken by now (stored, in the inbox, or earlier in this
    batch: pending), at any time after the clear's (no cap: the Machine's clock may have been put back since) and not
    reached exactly, stays: it came in before the clear, so a clock was off (this browser's, set back since, or
    another's) or its browser isn't known (from before the upgrade, or one paired again). The extension then points to
    Delete shared history. A later visit of the same page stays, from any browser. (the removals, partial)"""
    after = entry['at_ms']
    gone = [{'kind': 'removed_visit', 'source_id': r['source_id'], 'at_ms': r['at_ms'], 'search': bool(r['search'])}
            for r in db.execute('SELECT source_id,at_ms,search FROM browser_ahead WHERE account_id=? AND device=? AND at_ms>?',
                                (account_id, device, after))]
    db.execute('DELETE FROM browser_ahead WHERE account_id=? AND device=?', (account_id, device))
    exact = {(g['source_id'], g['at_ms']) for g in gone}
    times = {g['at_ms'] for g in gone}  # (this browser's own, still in the inbox: by their time)

    def stays():
        for r in db.execute(f'SELECT source_id,kind,occurred_at FROM events WHERE account_id=? AND deleted=0 AND kind IN {IN_KINDS} '
                            f"AND occurred_at>? AND {SHOWN.format(e='events')}", (account_id, _iso(after - 600_000))):  # (hidden: Delete shared history purges it)
            sid = r['source_id']
            if r['kind'] != 'browser.search':
                if _ms(r['occurred_at']) > after and not any(g == sid for g, _ in exact):
                    return True
                continue
            left = _searches_left(db, account_id, sid, [])
            if any(ms > after and (sid, ms) not in exact for ms in ([_ms(r['occurred_at'])] if left is None else left)):
                return True
        for r in db.execute("SELECT device,json_extract(payload,'$.at_ms') AS at FROM browser_inbox WHERE account_id=? "
                            "AND kind='visit' AND json_extract(payload,'$.at_ms')>?", (account_id, after)):
            if not (r['device'] == device and r['at'] in times):
                return True
        return any(v['at_ms'] > after and v['at_ms'] not in times for v in pending)

    return gone, stays()


def _removal_reach(store, db, account_id, entry):
    """How far a removal reaches: the later of its own time (the extension's: its click, or the row's time) and the
    latest visit of the page it names that came in (browser_reach; one stored or queued before it was kept: its
    event, and the inbox's rows, keyed now), whatever its time: each came in before the removal (the skew limits only
    what comes in; the Machine's clock may have been put back since). A browser clock set back since the visit still
    reaches it, and a backfill of it stays out. Another page's never: by its deletion key only."""
    dkey = deletion_key(entry)
    sql, args = _named(dkey)
    stored = db.execute(f"SELECT max(occurred_at) FROM events WHERE account_id=? AND kind IN {IN_KINDS} AND {sql}",
                        (account_id, *args)).fetchone()[0]
    reach = db.execute('SELECT max(at_ms) FROM browser_reach WHERE account_id=? AND dkey=?', (account_id, dkey)).fetchone()[0] or 0
    return max(entry['at_ms'], _ms(stored) if stored else 0, reach)


def inbox_add(store, account_id, device, entries, synced=None, end=False, now_ms=None, partial=None):
    """A browser's batch into browser_inbox, in its order, each address and title sealed (message_seal INBOX); its
    removals into browser_forgotten at once, in the same transaction. False, writing nothing, when the browser's
    token ended after its request was let in (the check is this transaction's first write, so a Disconnect lands
    wholly before or after it); None, writing nothing, past INBOX_MAX. end: its token ends after. now_ms: the
    Machine's clock (a removal's reach, _removal_reach). partial: gets each clear's op id that may not reach all
    (_clear_reach)."""
    stamp = now()
    with store.connect() as db:
        if not db.execute('UPDATE browser_devices SET received=received WHERE id=? AND ended_at IS NULL', (device,)).rowcount:
            return False
        if entries and db.execute('SELECT count(*) FROM browser_inbox').fetchone()[0] + len(entries) > INBOX_MAX:
            return None
        clock_ms = now_ms or _ms(stamp)
        added = []
        for entry in entries:
            if entry['kind'] == 'visit':
                _taken(db, account_id, device, entry, clock_ms)
                added.append(entry)
                continue
            # A removal or clear decides its reach once, as it first comes in, from what was taken by then; one sent
            # again (its answer lost) is taken as done, never reaching further (browser_removals)
            op = entry.pop('op', None)
            if op and not db.execute('INSERT OR IGNORE INTO browser_removals(device,op_id) VALUES(?,?)', (device, op)).rowcount:
                if partial is not None and db.execute('SELECT partial FROM browser_removals WHERE device=? AND op_id=?', (device, op)).fetchone()[0]:
                    partial.append(op)
                continue
            _key_waiting(store, db, account_id)
            if entry['kind'] == 'removed':
                added.append({**entry, 'at_ms': _removal_reach(store, db, account_id, entry)})
            else:
                gone, incomplete = _clear_reach(db, account_id, device, entry, [e for e in added if e['kind'] == 'visit'])
                # another browser (the answer's `others`): a visit it still holds may come in later, stamped past this
                # clear by its clock, so the clear can't say it reached everything
                incomplete = incomplete or _others(db, account_id, device)
                added += [entry, *gone]
                if incomplete and op:
                    db.execute('UPDATE browser_removals SET partial=1 WHERE device=? AND op_id=?', (device, op))
                    if partial is not None:
                        partial.append(op)
        for entry in added:
            sealed = {**entry, **{k: store.sealer.seal_inbox(entry[k]) for k in ('url', 'title') if k in entry}} if store.sealer else entry
            db.execute('INSERT INTO browser_inbox(account_id,device,kind,payload,received_at) VALUES(?,?,?,?,?)',
                       (account_id, device, entry['kind'], json.dumps(sealed), stamp))
            if entry['kind'] != 'visit':
                db.execute('INSERT INTO browser_forgotten(account_id,key,until_ms) VALUES(?,?,?) ON CONFLICT(account_id,key) '
                           'DO UPDATE SET until_ms=max(until_ms,excluded.until_ms)', (account_id, *forgotten_key(entry)))
        db.execute('UPDATE browser_devices SET last_seen=?,received=received+?,synced=coalesce(?,synced) WHERE id=?',
                   (stamp, sum(e['kind'] == 'visit' for e in added), None if synced is None else int(synced), device))
        if end:
            revoke(store, device, 'disconnected_in_browser', db)
    return len(entries)


def _address(key):
    """The address's hash in a key of browser_forgotten or browser_seen: the address itself, a visit's (address:second)
    or a search's own (address@ms)."""
    return re.split('[:@!]', key, maxsplit=1)[0]


def _since(db):
    """When this Machine began keeping each search's own key (browser_since), or None: not known, all is from before."""
    row = db.execute('SELECT at FROM browser_since WHERE id=1').fetchone()
    return row[0] if row else None


def _before(db):
    """What came in on the Machine from before (browser_since): (whether an event id, whether an inbox id is from then),
    by the rows there were then, never a clock. Not known: all of it."""
    row = db.execute('SELECT events_upto,inbox_upto FROM browser_since WHERE id=1').fetchone()
    events, inbox = (row[0], row[1]) if row else (float('inf'), float('inf'))
    return (lambda i: i <= events), (lambda i: i <= inbox)


def _second(source_id):
    """A visit's or search's second (address:second, or address:second:original for a page whose address shortens)."""
    return int(source_id.split(':')[1])


def visit_id(address, second, dkey, search=False):
    """A visit's event id: its address's hash and its second; when its address was shortened (its deletion key isn't its
    address's), the start of its deletion key too, so two pages that shorten to one address in the same second stay
    two visits, each removed alone. A search: its ten minutes' own, never split."""
    return f'{address}:{second}' if search or dkey == address else f'{address}:{second}:{dkey[:16]}'


def seen_key(source_id, at_ms):
    """A search's own key, whichever event it went into: its address's hash and its own millisecond."""
    return f"{source_id.split(':')[0]}@{at_ms}"


def _ms(iso):
    return int(dt.datetime.fromisoformat(iso).timestamp() * 1000)


def _visit_until(source_id, kind, at_ms, deleted_ms, whole=False):
    """How far a deleted visit's tombstone reaches: its own second; for a search (its key the start of its ten
    minutes, event_of) its ten minutes, though never past the delete, so a search made after it still comes in.
    whole: all its ten minutes, for a search first seen before each one's own key was kept (it may stand for one
    stamped later that left no key)."""
    start_s = _second(source_id)
    end_ms = start_s * 1000 + 999 if kind != 'browser.search' else (start_s + 600) * 1000 - 1 if whole else min((start_s + 600) * 1000 - 1, deleted_ms)
    return max(end_ms, at_ms)


def forget_all(store, account_id, at_ms):
    """Delete shared history on the Machine's card: everything every browser shared goes, kept or still waiting in
    the inbox, as all history cleared in a browser does (a 'removed_all' row, read in order by sync, reaching as far
    ahead as a visit's time may be: AHEAD_MS). For a deletion the extension couldn't see (made while sharing was off).
    Each visit it deletes keeps a tombstone of its key (event_of's source_id, in browser_forgotten next to the
    removals' address keys): that same visit sent again, by a backfill or another browser, never comes back. A visit
    made after the delete has a key of its own, and comes in. A search's event stands for each search of its words in
    its ten minutes: each one's own key (browser_seen) is tombstoned too. In the same transaction, each event stored by
    now is hidden from every read (browser_hidden, SHOWN), so nothing of it is read again while sync purges it, those
    same rows (_apply). Stored history goes whatever its time: no clock (the Machine's may have been put back since)
    limits it; AHEAD_MS limits only what comes in after."""
    account = {'id': account_id}
    with store.connect() as db:
        since, (old_event, old_row) = _since(db), _before(db)
        db.execute('DELETE FROM browser_hidden WHERE account_id=?', (account_id,))  # (a delete before: purged, or hidden again here)
        db.execute('INSERT INTO browser_hidden(account_id,event_id,version) SELECT account_id,id,version FROM events '
                   f'WHERE account_id=? AND deleted=0 AND kind IN {IN_KINDS}', (account_id,))
        gone, whole = {}, set()  # whole: searches from before their own keys were kept: all their ten minutes
        # keys made under key rules from before (_cutoff): what isn't re-keyed yet (_canon: events past `after`, and
        # browser_seen's keys and marks, written by the syncs before it), and an event kept then with only its key
        # left (deleted: no address to re-key), also after re-keying is done (browser_canon.old_ids)
        canon = db.execute('SELECT rules,after,old_ids FROM browser_canon WHERE account_id=?', (account_id,)).fetchone()
        rekeying = (canon['rules'] if canon else 1) < RULES
        after = canon['after'] if canon and rekeying else 0
        old_ids = canon['old_ids'] if canon else float('inf')
        old_keys = set()
        moved = []  # a visit's key under earlier rules and its key now (_canon's alias)
        dkeys = {}  # each visit's deletion keys (browser_dkey): a legacy visit stays out by them too
        for r in db.execute('SELECT dkey,source_id FROM browser_dkey WHERE account_id=?', (account_id,)):
            dkeys.setdefault(r['source_id'], set()).add(r['dkey'])

        def legacy(source_id, ms=0):  # received on a Machine from before: its time may have been moved back to that
            # Machine's clock + AHEAD_MS, from as far as LEGACY_SHIFT_MS past it, so its address stays out that far past
            # the delete's reach or its time as kept, whichever is later (a clock put back since), and a search's whole
            # ten minutes
            whole.add(source_id)
            address = source_id.split(':')[0]
            gone[address] = ('', max(gone.get(address, ('', 0))[1], max(at_ms + AHEAD_MS, ms) + LEGACY_SHIFT_MS))

        for r in db.execute("SELECT id,payload FROM browser_inbox WHERE kind='visit' AND account_id=?", (account_id,)).fetchall():
            row = _opened(store, r['payload'])
            if event := event_of(account, row):
                gone[event['source_id']] = (event['kind'], max(gone.get(event['source_id'], ('', 0))[1], row['at_ms']))
                dkeys.setdefault(event['source_id'], set()).add(deletion_key(row))
                if event['kind'] == 'browser.search':
                    gone[seen_key(event['source_id'], row['at_ms'])] = ('', row['at_ms'])
                if old_row(r['id']):  # still queued from before the upgrade
                    legacy(event['source_id'], row['at_ms'])
                    legacy(deletion_key(row), row['at_ms'])  # sent again by its deletion key too
        # A removal still queued from before the upgrade (its address forgotten up to that Machine's clock only)
        for r in db.execute("SELECT id,payload FROM browser_inbox WHERE kind='removed' AND account_id=?", (account_id,)).fetchall():
            if old_row(r['id']):
                row = _opened(store, r['payload'])
                legacy(row.get('key') or url_key(row['url']), row['at_ms'])
        # Every place an address's hash is kept from before: the inbox (above), browser_seen's marks (sync; and ensure:
        # what browser_forgotten had at the upgrade), the events in any state (below; source_deletions goes with its
        # event), and browser_forgotten itself when the upgrade's moment isn't known
        if not since:
            for r in db.execute("SELECT key,until_ms FROM browser_forgotten WHERE account_id=? AND key<>'*'", (account_id,)).fetchall():
                legacy(_address(r['key']), r['until_ms'])
        old = {}  # hashes of visits received before the upgrade and collected after, kept or not (sync: LEGACY_MARK)
        for r in db.execute('SELECT key,at_ms FROM browser_seen WHERE account_id=?', (account_id,)).fetchall():
            if r['key'].endswith(LEGACY_MARK):
                old[r['key'][:-len(LEGACY_MARK)]] = r['at_ms']
            else:
                gone[r['key']] = ('', r['at_ms'])
            if rekeying:
                old_keys.add(_address(r['key']))
        db.execute('DELETE FROM browser_seen WHERE account_id=?', (account_id,))
        for address, ms in old.items():  # also when its event is gone by now (removed since, or never kept)
            legacy(address, ms)
        # A removed one too, by its key alone: removed on a Machine from before, its tombstone ends at the time that
        # Machine moved it to, and the same visit sent again at its own time would come back
        for r in db.execute("SELECT id,source_id,kind,occurred_at,first_seen_at,deleted,metadata FROM events WHERE account_id=? "
                            f"AND kind IN {IN_KINDS}", (account_id,)):
            address, url = r['source_id'].split(':')[0], json.loads(r['metadata'] or '{}').get('source_url')
            kept = clean(url) if url else None
            if kept is None and (rekeying and r['id'] > after or r['id'] <= old_ids):
                old_keys.add(address)
            elif kept is not None and rekeying and r['id'] > after and ('drop' in kept or url_key(kept['url']) != address):
                moved.append((account_id, address, '' if 'drop' in kept else url_key(kept['url'])))
            if not r['deleted']:
                gone[r['source_id']] = (r['kind'], max(gone.get(r['source_id'], ('', 0))[1], _ms(r['occurred_at'])))
            if old_event(r['id']) or r['source_id'].split(':')[0] in old:
                legacy(r['source_id'], _ms(r['occurred_at']))
                for dkey in dkeys.get(r['source_id'], ()):
                    legacy(dkey, _ms(r['occurred_at']))
        tombstones = [(sid, _visit_until(sid, kind, ms, at_ms, sid in whole) if kind else ms) for sid, (kind, ms) in gone.items()]
        db.executemany('INSERT INTO browser_forgotten(account_id,key,until_ms,legacy_ms) VALUES(?,?,?,?) ON CONFLICT(account_id,key) '
                       'DO UPDATE SET until_ms=max(until_ms,excluded.until_ms),legacy_ms=max(legacy_ms,excluded.legacy_ms)',
                       [(account_id, sid, until, until if _address(sid) in old_keys else 0) for sid, until in tombstones])
        db.executemany('INSERT OR IGNORE INTO browser_alias(account_id,old,new) VALUES(?,?,?)', moved)
        db.execute("DELETE FROM browser_inbox WHERE kind='visit' AND account_id=?", (account_id,))
        db.execute('INSERT INTO browser_inbox(account_id,device,kind,payload,received_at) VALUES(?,?,?,?,?)',
                   (account_id, '', 'removed_all', json.dumps({'kind': 'removed_all', 'at_ms': at_ms + AHEAD_MS, 'hidden': True}), now()))
        # The tombstones above changed: a key made under the rules from before whose key now isn't known moves the cutoff
        # (_cutoff) in this same transaction, once re-keying is done (until then it sets the cutoff when it is)
        db.execute(f"UPDATE browser_canon SET cutoff=max(cutoff,?) WHERE account_id=? AND rules>={RULES}", (_cutoff(db, account_id), account_id))


def _opened(store, payload):
    row = json.loads(payload)
    if store.sealer:
        from message_seal import open_inbox
        row.update({k: open_inbox(store.sealer, row[k]) for k in ('url', 'title') if k in row})
    return row


def _iso(ms):
    return dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).isoformat()


def event_of(account, row, label=None):
    """A visit from the inbox as its event: a search (browser.search, its words as the title) or a page
    (browser.visit). source_id: the address's hash and the second (a search's ten minutes: its pages are one search),
    the same whichever browser sent it. Reviewed: context, never news."""
    kept = clean(row['url'])
    if 'drop' in kept:
        return None
    at_s = row['at_ms'] // 1000
    search = kept['search']
    metadata = {'source_url': kept['url'], 'host': kept['host'], 'from_me': True, 'synced': bool(row.get('synced'))}
    if row.get('transition'):
        metadata['transition'] = row['transition']
    if label:
        metadata['browser'] = label
    if search:
        metadata['engine'] = search['engine']
    source_id = visit_id(url_key(kept['url']), at_s - at_s % 600 if search else at_s, deletion_key(row), bool(search))
    return {'account_id': account['id'], 'source_id': source_id,
            'kind': 'browser.search' if search else 'browser.visit', 'occurred_at': _iso(row['at_ms']),
            'title': search['q'] if search else (row.get('title') or kept['host'].removeprefix('www.')),
            'body': '' if search else kept['url'], 'metadata': metadata, 'deleted': False, 'reviewed': True}


def forget_waiting(db):
    """In a copy for an export without Browser history (moving._without_browsing): no browser, token or visit waiting."""
    for table in ('browser_inbox', 'browser_devices', 'browser_forgotten', 'browser_seen', 'browser_hidden', 'browser_alias', 'browser_dkey',
                  'browser_reach', 'browser_removals', 'browser_ahead'):
        if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone():
            db.execute(f'DELETE FROM {table}')


def _tombstone(account, source_id, kind, occurred_at):
    """A deleted visit or search as it stays: its id, kind and time, never its address, title or metadata, and marked
    reviewed (a deletion is never news)."""
    return {'account_id': account['id'], 'source_id': source_id, 'kind': kind, 'occurred_at': occurred_at, 'title': '',
            'body': '', 'metadata': {}, 'deleted': True, 'gone': 'deleted', 'reviewed': True}


def _stored(db, account, sql, args):
    return [_tombstone(account, r['source_id'], r['kind'], r['occurred_at'])
            for r in db.execute('SELECT source_id,kind,occurred_at FROM events WHERE account_id=? AND deleted=0 AND ' + sql, (account['id'], *args))]


def _until(db, account_id, keys):
    """How far back these exact keys are forgotten: their removals, all history cleared ('*'), a deleted visit's own key
    (forget_all). Never another address's: browser_alias only moves the cutoff (_cutoff)."""
    keys = tuple({k for k in keys if k})
    marks = ','.join('?' * len(keys))
    return max([r[0] for r in db.execute(f"SELECT until_ms FROM browser_forgotten WHERE account_id=? AND key IN ({marks},'*')",
                                          (account_id, *keys))] or [0])


def _apply(db, account, opened, labels, received_before=()):
    """The inbox rows in their order into the events to keep. A removal forgets its address up to its time, and all
    history cleared everything up to then (browser_forgotten, written when they came in): a visit from then or before
    is never kept, whenever it arrives (a backfill after pairing again, another browser's copy, a batch sent again),
    and one kept before is deleted (FORGET_ROWS at a time for a clear: a row it didn't finish stays, with every row
    after it); a later visit of it stays. An old visit is kept like a new one: no age limit. (events by source_id,
    the inbox ids done, whether more waits)."""
    final, done, seen, dkeys = {}, [], [], []
    cutoff = (db.execute('SELECT cutoff FROM browser_canon WHERE account_id=?', (account['id'],)).fetchone() or [0])[0]  # _canon

    def drop(dkey, older):
        named = {sid for k, sid in [(d[1], d[2]) for d in dkeys] if k == dkey} if dkey is not None else None
        for sid, event in list(final.items()):
            if not event['deleted'] and (named is None or sid in named) and event['occurred_at'] <= older:
                del final[sid]  # never kept: nothing to delete; kept before: the stored one is read below

    for inbox_id, device, row in opened:
        if row['kind'] == 'visit':
            event = event_of(account, row, labels.get(device))
            search = event and event['kind'] == 'browser.search'
            own = (seen_key(event['source_id'], row['at_ms']),) if search else ()
            if event and inbox_id in received_before:  # received before the upgrade: forget_all treats it as such, also
                # when it isn't kept (a removal reached it first: as far as that Machine's clock only), by both its
                # hashes (a backfill is kept out by its deletion key) and its time as taken (LEGACY_MARK)
                seen += [(k + LEGACY_MARK, row['at_ms']) for k in {event['source_id'].split(':')[0], deletion_key(row)}]
            # Kept out by its own keys only (exact): its deletion key (a removal, also one from before the upgrade, and
            # Delete shared history's), its id and its id under that key, its search's own; never by another address
            # its shortened one shares
            dkey = deletion_key(row)
            if event and row['at_ms'] > max(cutoff, _until(db, account['id'], [dkey, f"{dkey}:{_second(event['source_id'])}",
                                                                              event['source_id'], *own])):
                final[event['source_id']] = event
                dkeys.append((account['id'], dkey, event['source_id']))
                seen += [(own[0], row['at_ms'])] if search else []
        elif row['kind'] == 'removed_visit':  # one visit a clear reached exactly (_clear_reach)
            sid = row['source_id']
            if row['search'] and _searches_left(db, account['id'], sid, seen, seen_key(sid, row['at_ms']), dkeys):
                seen = [k for k in seen if k[0] != seen_key(sid, row['at_ms'])]
                done.append(inbox_id)
                continue  # another search of its words in its ten minutes stays: so does their event
            if sid in final and not final[sid]['deleted']:
                del final[sid]
            for gone in _stored(db, account, 'source_id=?', (sid,)):
                final.setdefault(sid, gone)
        elif row['kind'] == 'removed':
            # Only the visits it names, by their deletion key (browser_dkey); one stored from before with none is its
            # own old address's key
            older, dkey = _iso(row['at_ms']), deletion_key(row)
            drop(dkey, older)
            sql, args = _named(dkey)
            for gone in _stored(db, account, f'{sql} AND occurred_at<=?', (*args, older)):
                final.setdefault(gone['source_id'], gone)
        elif row.get('hidden'):
            # Delete shared history: the events it hid (browser_hidden), whatever their time; one changed since (a search
            # of its words made after) stands. In batches, as they are found
            found = [_tombstone(account, r['source_id'], r['kind'], r['occurred_at']) for r in db.execute(
                'SELECT e.source_id,e.kind,e.occurred_at FROM browser_hidden bh JOIN events e ON e.id=bh.event_id '
                'AND e.account_id=bh.account_id AND e.deleted=0 AND e.version<=bh.version WHERE bh.account_id=? LIMIT ?',
                (account['id'], FORGET_ROWS + len(final) + 1))]
            found = [g for g in found if g['source_id'] not in final][:FORGET_ROWS + 1]
            for gone in found[:FORGET_ROWS]:
                final[gone['source_id']] = gone
            if len(found) > FORGET_ROWS:
                return final, done, seen, dkeys, True
        else:
            # Up to its time. A search event whose ten minutes reach past it is decided by its searches, never its own
            # time: it stays, at its first search left, while one made after the clear stands (_searches_left)
            cut, older = row['at_ms'], _iso(row['at_ms'])

            def straddles(sid, kind):
                return kind == 'browser.search' and cut - 600_000 < _second(sid) * 1000 <= cut

            def decided(sid, event):  # the event to keep (its time its first search left), or None
                left = _searches_left(db, account['id'], sid, seen, dkeys=dkeys)
                if left is None:
                    return event if event['occurred_at'] > older else None
                return {**event, 'occurred_at': _iso(min(left))} if left else None

            for sid, event in list(final.items()):
                if event['deleted']:
                    continue
                kept = decided(sid, event) if straddles(sid, event['kind']) else event if event['occurred_at'] > older else None
                if kept:
                    final[sid] = kept
                else:
                    del final[sid]
            near = set()
            for r in db.execute("SELECT source_id,kind,occurred_at,title,body,metadata FROM events WHERE account_id=? AND deleted=0 "
                                "AND kind='browser.search' AND occurred_at>? AND occurred_at<?",
                                (account['id'], _iso(cut - 600_000), _iso(cut + 600_000))).fetchall():
                if not straddles(r['source_id'], r['kind']):
                    continue
                near.add(r['source_id'])
                if r['source_id'] in final:
                    continue
                event = {'account_id': account['id'], 'source_id': r['source_id'], 'kind': r['kind'], 'occurred_at': r['occurred_at'],
                         'title': r['title'], 'body': r['body'], 'metadata': json.loads(r['metadata'] or '{}'), 'deleted': False, 'reviewed': True}
                kept = decided(r['source_id'], event)
                if not kept:
                    final[r['source_id']] = _tombstone(account, r['source_id'], r['kind'], r['occurred_at'])
                elif kept['occurred_at'] != r['occurred_at']:
                    final[r['source_id']] = kept
            found = [g for g in _stored(db, account, 'occurred_at<=? LIMIT ?', (older, FORGET_ROWS + len(final) + len(near) + 1))
                     if g['source_id'] not in final and g['source_id'] not in near][:FORGET_ROWS + 1]
            for gone in found[:FORGET_ROWS]:
                final[gone['source_id']] = gone
            if len(found) > FORGET_ROWS:
                return final, done, seen, dkeys, True
        done.append(inbox_id)
    return final, done, seen, dkeys, False


def _survives(db, account_id, sid, key, ms, dkeys=()):
    """Whether one search (its own key and time) in a search event still stands: kept out by none of the keys its
    coming in is checked by (_apply): its own key (a clear's exact tombstone), the event's id, its address and each
    deletion key the event has (a removal, browser_dkey, and this read's), all history cleared, the key rules' cutoff."""
    cutoff = (db.execute('SELECT cutoff FROM browser_canon WHERE account_id=?', (account_id,)).fetchone() or [0])[0]
    named = [r[0] for r in db.execute('SELECT dkey FROM browser_dkey WHERE account_id=? AND source_id=?', (account_id, sid))]
    named += [d[1] for d in dkeys if d[2] == sid]
    return ms > max(cutoff, _until(db, account_id, [key, sid, sid.split(':')[0], *named]))


def _searches_left(db, account_id, sid, seen, gone=None, dkeys=()):
    """The times of the searches a search event (its ten minutes) still stands for: each one's own key, taken in this
    read (seen) or before (browser_seen), that still stands (_survives), other than `gone`. None when none of its
    searches has its own key (kept from before they had one: its own time decides)."""
    address, start = sid.split(':')[0], _second(sid) * 1000
    keys = [(k, ms) for k, ms in seen if k.startswith(address + '@')]
    keys += [(r['key'], r['at_ms']) for r in db.execute('SELECT key,at_ms FROM browser_seen WHERE account_id=? AND key>? AND key<?',
                                                         (account_id, address + '@', address + 'A'))]
    keys = [(k, ms) for k, ms in keys if start <= ms < start + 600_000]
    if not keys:
        return None
    return [ms for k, ms in keys if k != gone and _survives(db, account_id, sid, k, ms, dkeys)]


def _rekeyed(event, kept):
    """A stored visit or search as the key rules now keep its address (clean's `kept`), under that address's key."""
    address, at, *original = event['source_id'].split(':')
    metadata = {**event['metadata'], 'source_url': kept['url'], 'host': kept['host']}
    search = event['kind'] == 'browser.search'
    # its deletion key: the one its id kept, or its address stored under the rules before (key rules 1's own)
    new = url_key(kept['url'])
    source_id = f'{new}:{at}:{original[0]}' if original and not search else visit_id(new, at, address, search)
    title = event['title'] if search or kept['titled'] else kept['host'].removeprefix('www.')
    return {**event, 'source_id': source_id, 'title': title, 'body': '' if search else kept['url'],
            'metadata': metadata, 'deleted': False, 'reviewed': True}


def _canon(store, account):
    """Stored visits re-keyed under the key rules now (url_keys.RULES), CANON_ROWS at a time from where the last read
    stopped: one whose address is kept shorter goes under its new key (its old one, its deletion key, in its id:
    visit_id), one now left out is deleted, and each old key maps to its new one (browser_alias, '' for one left out:
    the cutoff's own); a removal by its old key reaches it by browser_dkey. Removals and Delete shared history waiting in the inbox go first (sync reads them), and a
    visit hidden, deleted or forgotten by then keeps its alias alone: never a copy under its new key (checked again in
    the write's own transaction). A removal kept by its key alone (its visit deleted: no address to re-key) can't be
    matched under the new rules: once done, no visit up to the last of those is taken any more (browser_canon.cutoff;
    a backfill of older history, the only one that sends them, leaves them out), also when no visit is stored at all.
    True when more waits, None when it waits for the inbox's removals. Once per change of the rules: browser_canon
    keeps which."""
    pending = "SELECT 1 FROM browser_inbox WHERE account_id=? AND kind IN ('removed','removed_all') LIMIT 1"
    shown = SHOWN.format(e='events')
    with store.connect() as db:
        row = db.execute('SELECT rules,after FROM browser_canon WHERE account_id=?', (account['id'],)).fetchone()
        rules, after = (row['rules'], row['after']) if row else (1, 0)  # 1: the rules from before they had a version
        live = f"account_id=? AND deleted=0 AND kind IN {IN_KINDS}"
        empty = row is None and not db.execute(f'SELECT 1 FROM events WHERE {live} LIMIT 1', (account['id'],)).fetchone()
        if rules >= RULES:
            return False
        # A removal waiting by its address: its old key maps to its key now, so it matches both, and its tombstone in
        # browser_forgotten isn't one kept by its key alone (the cutoff)
        waiting = [_opened(store, r['payload']) for r in db.execute(
            "SELECT payload FROM browser_inbox WHERE account_id=? AND kind='removed'", (account['id'],))]
        db.executemany('INSERT OR IGNORE INTO browser_alias(account_id,old,new) VALUES(?,?,?)',
                       [(account['id'], url_key(w['url']), '' if 'drop' in (kept := clean(w['url'])) else url_key(kept['url']))
                        for w in waiting if w.get('url')])
        if not empty and db.execute(pending, (account['id'],)).fetchone():  # with none stored: the cutoff now
            return None
        rows = db.execute(f'SELECT id,source_id,kind,occurred_at,title,body,metadata,first_seen_at,{shown} AS shown FROM events WHERE {live} '
                          'AND id>? ORDER BY id LIMIT ?',
                          (account['id'], after, CANON_ROWS)).fetchall()
        final, aliases, moving, dkeys = {}, [], [], []
        for r in rows:
            event = {'account_id': account['id'], 'source_id': r['source_id'], 'kind': r['kind'], 'occurred_at': r['occurred_at'],
                     'title': r['title'], 'body': r['body'], 'metadata': json.loads(r['metadata'] or '{}')}
            url, address = event['metadata'].get('source_url'), r['source_id'].split(':')[0]
            if not url:
                continue
            kept = clean(url)
            if 'drop' in kept:
                final[r['source_id']] = _tombstone(account, r['source_id'], r['kind'], r['occurred_at'])
                aliases.append((account['id'], address, ''))
            elif (new := url_key(kept['url'])) != address:
                # when it was first stored goes with it (a clear asks: _clear_reach), as its browser_ahead row does
                moved = _rekeyed({**event, 'metadata': {'first_seen': r['first_seen_at'], **event['metadata']}}, kept)
                final[r['source_id']] = _tombstone(account, r['source_id'], r['kind'], r['occurred_at'])
                aliases.append((account['id'], address, new))
                # by its own keys only: its old address (its deletion key) and both ids, never another original's
                if r['shown'] and _ms(r['occurred_at']) > _until(db, account['id'], [address, r['source_id'], moved['source_id'],
                                                                                    f"{address}:{_second(moved['source_id'])}"]):
                    final.setdefault(moved['source_id'], moved)
                    moving.append(r['id'])
                    dkeys.append((account['id'], address, moved['source_id'], r['source_id']))
            else:
                dkeys.append((account['id'], address, r['source_id'], r['source_id']))
    more = len(rows) >= CANON_ROWS
    stale = []

    def guard(db):  # a removal or Delete shared history came in meanwhile: only the aliases now, the rest after it
        marks = ','.join('?' * len(moving))
        if rows and db.execute(pending, (account['id'],)).fetchone() or moving and db.execute(
                f'SELECT count(*) FROM events WHERE id IN ({marks}) AND deleted=0 AND {shown}', moving).fetchone()[0] < len(moving):
            db.executemany('INSERT OR REPLACE INTO browser_alias(account_id,old,new) VALUES(?,?,?)', aliases)
            stale.append(True)
            return False
        return True

    def consumed(db):
        db.executemany('INSERT OR REPLACE INTO browser_alias(account_id,old,new) VALUES(?,?,?)', aliases)
        # a visit's deletion keys go with it: its old address, and those its old id had
        db.executemany('INSERT OR IGNORE INTO browser_dkey(account_id,dkey,source_id) VALUES(?,?,?)', [d[:3] for d in dkeys])
        db.executemany('INSERT OR IGNORE INTO browser_dkey(account_id,dkey,source_id) SELECT account_id,dkey,? FROM browser_dkey '
                       'WHERE account_id=? AND source_id=?', [(d[2], d[0], d[3]) for d in dkeys if d[2] != d[3]])
        db.executemany('UPDATE OR IGNORE browser_ahead SET source_id=? WHERE account_id=? AND source_id=?',
                       [(d[2], d[0], d[3]) for d in dkeys if d[2] != d[3]])
        cutoff = 0 if more else _cutoff(db, account['id'])
        # old_ids: as re-keying starts (no visit comes in while it runs: sync), every event kept by then
        old_ids = db.execute(f"SELECT coalesce(max(id),0) FROM events WHERE account_id=? AND kind IN {IN_KINDS}",
                             (account['id'],)).fetchone()[0]
        db.execute('INSERT INTO browser_canon(account_id,rules,after,cutoff,old_ids) VALUES(?,?,?,?,?) ON CONFLICT(account_id) DO UPDATE SET '
                   'old_ids=CASE WHEN browser_canon.after=0 AND browser_canon.rules<? THEN max(old_ids,excluded.old_ids) ELSE old_ids END,'
                   'rules=excluded.rules,after=excluded.after,cutoff=max(cutoff,excluded.cutoff)',
                   (account['id'], rules if more else RULES, rows[-1]['id'] if more else 0, cutoff, old_ids, RULES))

    store.commit_page(account['id'], store.checkpoint(account['id']) or {}, list(final.values()), record_sync=False,
                      guard=guard, consumed=consumed)
    return more or bool(stale)


def _cutoff(db, account_id):
    """How far back no visit is taken any more after new key rules (browser_canon.cutoff): to the last removal kept by
    a key made under the rules from before them (browser_forgotten.legacy_ms; never one made under the rules now, which
    matches its own key alone) that no stored visit re-keyed (no alias, no visit stored under it now), whose key under the
    rules now isn't known. Never past what a visit from before the rules could be stamped: the upgrade's moment (its
    first start, browser_since; now when not known) and as far as a Machine from before moved a visit (LEGACY_SHIFT_MS)
    and a clock may run ahead (AHEAD_MS)."""
    since = _since(db)
    cap = (_ms(since) if since else int(time.time() * 1000)) + LEGACY_SHIFT_MS + AHEAD_MS
    last = db.execute(
        "SELECT coalesce(max(legacy_ms),0) FROM browser_forgotten f WHERE account_id=? AND key<>'*' AND NOT EXISTS "
        '(SELECT 1 FROM browser_alias a WHERE a.account_id=f.account_id AND (a.old=substr(f.key,1,32) OR a.new=substr(f.key,1,32))) '
        'AND NOT EXISTS (SELECT 1 FROM browser_dkey k WHERE k.account_id=f.account_id AND k.dkey=substr(f.key,1,32)) '
        f"AND NOT EXISTS (SELECT 1 FROM events e WHERE e.account_id=f.account_id AND e.deleted=0 AND e.kind IN {IN_KINDS} "
        "AND e.source_id>=substr(f.key,1,32)||':' AND e.source_id<substr(f.key,1,32)||';')", (account_id,)).fetchone()[0]
    return min(last, cap)


def sync(store, config, account):
    """The browsers' visits and removals into events, READ_ROWS inbox rows at a time, in their order (_apply). The
    rows read leave the inbox in the same transaction as their events (commit_page's consumed): a read cut off keeps
    both, and reads them again."""
    canon = _canon(store, account)
    if canon:  # stored visits re-keyed first, before anything new is read against their keys
        return {'mode': 'incremental', 'events': 0, 'more': True}
    state = store.checkpoint(account['id']) or {}
    with store.connect() as db:
        old_row = _before(db)[1]
        # Re-keying waits for removals (_canon None): only they are read now; visits stay in the inbox until the re-keying
        # and its cutoff are done, so none comes in under a key the cutoff or an alias would have kept out
        held = " AND kind<>'visit'" if canon is None else ''
        rows = db.execute(f'SELECT id,device,payload,received_at FROM browser_inbox WHERE account_id=?{held} ORDER BY id LIMIT ?',
                          (account['id'], READ_ROWS)).fetchall()
        labels = {r['id']: r['label'] for r in db.execute('SELECT id,label FROM browser_devices')}
        live = browsers(db, account['id'])
        old = {r['id'] for r in rows if old_row(r['id'])}  # queued on a Machine from before
        read = [(r['id'], r['device'], _opened(store, r['payload'])) for r in rows]
        received = {r['id']: r['received_at'] for r in rows}
        final, done, seen, dkeys, unfinished = _apply(db, account, read, labels, old)
    state.update(mode='incremental', transport=TRANSPORT, browsers=len(live),
                 coverage='Pages and searches in the browsers that run The Machine extension, after its own filters. Incognito stays out.')

    def consumed(db):
        db.executemany('DELETE FROM browser_inbox WHERE id=?', [(i,) for i in done])
        for i, d, r in read:  # one queued before the upgrade (no deletion key kept) is taken as it leaves the inbox
            if i in done and r['kind'] == 'visit' and not r.get('del'):
                _taken(db, account['id'], d, r, _ms(received[i]))
        db.executemany('INSERT INTO browser_seen(account_id,key,at_ms) VALUES(?,?,?) ON CONFLICT(account_id,key) DO UPDATE SET '
                       f"at_ms=CASE WHEN key LIKE '%{LEGACY_MARK}' THEN max(at_ms,excluded.at_ms) ELSE at_ms END",
                       [(account['id'], k, ms) for k, ms in seen])
        db.executemany('INSERT OR IGNORE INTO browser_dkey(account_id,dkey,source_id) VALUES(?,?,?)',
                       [d for d in dkeys if d[2] in final and not final[d[2]]['deleted']])

    stale = []

    def guard(db):  # Delete shared history took these rows from the inbox meanwhile: none of what was read is kept
        if done and db.execute(f"SELECT count(*) FROM browser_inbox WHERE id IN ({','.join('?' * len(done))})", done).fetchone()[0] < len(done):
            stale.append(True)
            return False
        return True

    store.commit_page(account['id'], state, list(final.values()), empty_receipt=False, guard=guard, consumed=consumed)
    return {'mode': 'incremental', 'events': 0 if stale else len(final),
            'more': len(rows) >= READ_ROWS or unfinished or bool(stale) or canon is None}


def step(config, account, ui):
    """`assistant connect browser` (onboarding.STEPS): Browser history pairs from the dashboard, where the extension
    gets its code."""
    import onboarding
    raise onboarding.SetupError('Browser history connects from the dashboard',
                                'install The Machine’s browser extension, then open Connections, + Add, Browser history for its code')
