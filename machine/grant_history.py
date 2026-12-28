"""Grant history: what The Machine was allowed to do, and when (docs/intelligence.md, Grant history).

A record only. Nothing here decides whether something may happen, adds a check or a question, or changes what The
Machine, Do it or a connected AI may do: today's settings stay the only authority, and no code reads this table to
allow or refuse anything (tests/test_grant_history.py holds that). It answers one question later: "was that allowed at
the time, and who allowed it?"

`grant_history` is append-only, one row per change of one setting:
- at: when the change was recorded;
- kind: connection, sharing, ai, security or standing (a standing approval: what may happen without asking each time);
- grantor: owner, admin (a Fleet's admin), system (The Machine itself: a migration, a default), or unknown;
- target_kind, target_id, setting: what it is about (an account, a Fleet, a connected AI, a board, this Machine);
- version: 1, 2, 3 … for that setting of that target;
- scope: work or personal where the target has one;
- change: added, changed or removed; was, now: the value before and after, always a code (on, off, ask, read …);
- until: when it ends by itself, where it does (a connected AI's expiry);
- basis: how the row came to be: the writer's code name, or `baseline` (it held when recording started here: since
  when and by whom is not known) or `found` (seen changed at a later look, such as a config.json edited by hand);
- account_id: the account it is about, so Work Fleet removal's sweep by column reaches it.

It never holds a credential, a token, a key, an address or a name: a reader below copies only the fields it names,
values that are not short codes are stored as `set`, and a Fleet rule's Only about and Never about lists as counts
with a keyed fingerprint. The fingerprints' key is in its own table (grant_lists_key, lists_key), never in a row.

How it is written: every setting it covers has a reader in SOURCES that says how things are now. A writer of such a
setting calls note() after its write, in the same transaction; note() compares the reader with the last recorded state
and appends the difference. config.json has two writers (onboarding.save, save_hours): both call config_saved() with
the file as it was. reconcile() at the service's start records, as `found` by `unknown`, what changed with no writer
telling (a hand edit, a restored file). tests/test_grant_history.py fails when a function writes one of TABLES
without calling note().

`action_grants` links each outbox step (action_jobs) to the rows in force when it was approved: the account it goes
through, the security level, and the standing approval behind a step nobody tapped. A reference is a row with
(grant_kind, grant_id, grant_version), never a JSON list (door-open rule). A connected AI's ledger line (ai_ledger,
machine/ai_access.py) names the connection's access row in force the same way (link_ai_call).

Deletion: an account's rows and links go with its Work Fleet removal (the `account_id` and `suggestion_id` columns,
work_removal.purge), and so do the rows about Work Fleets (forget_work). Account deletion deletes the database."""
from __future__ import annotations

import hashlib
import hmac
import json
import logging
import secrets
import sqlite3
from pathlib import Path

LAYER = 0  # what The Machine was allowed to do, and when

LOG = logging.getLogger('personal-assistant')

KINDS = ('connection', 'sharing', 'ai', 'security', 'standing')
GRANTORS = ('owner', 'admin', 'system', 'unknown')
CHANGES = ('added', 'changed', 'removed')
BASELINE, FOUND = 'baseline', 'found'
SET, ON, OFF = 'set', 'on', 'off'
VALUE_MAX = 80

SCHEMA = '''
CREATE TABLE IF NOT EXISTS grant_history(
  id INTEGER PRIMARY KEY,at TEXT NOT NULL,kind TEXT NOT NULL,grantor TEXT NOT NULL,target_kind TEXT NOT NULL,
  target_id TEXT NOT NULL,setting TEXT NOT NULL,version INTEGER NOT NULL,scope TEXT NOT NULL DEFAULT '',
  change TEXT NOT NULL,was TEXT,now TEXT,until TEXT,basis TEXT NOT NULL DEFAULT '',account_id TEXT NOT NULL DEFAULT '');
CREATE INDEX IF NOT EXISTS grant_history_target ON grant_history(target_kind,target_id,setting,id);
CREATE INDEX IF NOT EXISTS grant_history_account ON grant_history(account_id);
CREATE TABLE IF NOT EXISTS action_grants(
  job_id TEXT NOT NULL,suggestion_id TEXT NOT NULL,grant_kind TEXT NOT NULL,grant_id INTEGER NOT NULL,
  grant_version INTEGER NOT NULL,account_id TEXT NOT NULL DEFAULT '',at TEXT NOT NULL,PRIMARY KEY(job_id,grant_id));
CREATE INDEX IF NOT EXISTS action_grants_todo ON action_grants(suggestion_id);
CREATE INDEX IF NOT EXISTS action_grants_grant ON action_grants(grant_id);
'''
LISTS_KEY_SCHEMA = 'CREATE TABLE IF NOT EXISTS grant_lists_key(id INTEGER PRIMARY KEY CHECK(id=1),key TEXT NOT NULL)'

# config.json's switches that are a permission: key -> (kind, default). True/False read as on/off; a consent the
# hosting layer sets, and who the owner is on Telegram or Tailscale, read as set or not (never the value).
CONFIG = {
    'self_fix_auto': ('standing', True), 'self_fix_auto_push': ('standing', False), 'self_fix_push': ('standing', True),
    'prepare_ahead': ('standing', True), 'ai_learnings': ('ai', True), 'browser_exit': ('connection', False),
    'browser_prepare': ('connection', True),
    'docs_consent': ('connection', None), 'docs_write_consent': ('connection', None), 'docs_files_consent': ('connection', None),
    'docs_files_write_consent': ('connection', None), 'teams_consent': ('connection', None),
    'telegram_owner': ('connection', None), 'tailscale_owner': ('connection', None),
}
LEARNING_PREFS = {'auto': 'standing', 'auto_personal': 'standing', 'vote': 'sharing',  # team_learning_prefs keys
                  **dict.fromkeys(('no_learnings', 'no_auto', 'no_vote', 'no_help', 'no_errors'), 'sharing')}  # machine/learning/help_improve.py
NETWORK_SWITCHES = ('find', 'discoverable')  # discovery.SWITCHES, in fleet_meta's 'network'


def _stamp():
    # timeutil reads the time zone when it loads, and the installer loads this (through onboarding) before it checks the
    # time zone: imported here (tests/test_architecture.py LOCAL_TIMEUTIL)
    import timeutil  # noqa: PLC0415
    return timeutil.stamp()


def code(value):
    """A value as the short code it is stored as: on/off for a switch, a word the code chose as is, and `set` for
    anything longer or worded (a name, an address, a list): that it has a value, never the value."""
    if value is None:
        return None
    if isinstance(value, bool):
        return ON if value else OFF
    if isinstance(value, (int, float)):
        return str(value)
    text = str(value)
    plain = text.replace(',', '').replace(':', '').replace('_', '').replace('-', '').replace('/', '')
    return text if text and len(text) <= VALUE_MAX and plain.isascii() and plain.isalnum() else SET


def _has(db, table):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone())


def _item(kind, target_kind, target_id, setting, value, scope='', until=None, account_id='', grantor=None):
    return (str(target_kind), str(target_id), str(setting)), {
        'kind': kind, 'now': code(value), 'scope': scope if scope in ('work', 'personal') else '',
        'until': until, 'account_id': str(account_id or ''), 'grantor': grantor}


def _side(account):
    side = str(account.get('boundary') or '').partition(':')[0]
    return side if side in ('work', 'personal', 'owner') else ''


# ------------------------------------------------------------------ readers: how things are now
# Each returns [(key, item)] for its targets, or None when it can't say (a table that isn't there yet), which is
# never read as "all removed".

def _read_config(db, config):
    """Connections (config.json accounts) and the switches in CONFIG. Only the fields named here are read."""
    if not isinstance(config, dict):
        return None
    out = []
    for a in config.get('accounts') or []:
        if not isinstance(a, dict) or not a.get('id'):
            continue
        ref, side = str(a['id']), _side(a)
        for setting, value in (('connected', a.get('service') or 'gmail'), ('transport', a.get('transport')), ('side', side or None),
                               ('side_by', a.get('boundary_by') if side else None), ('signals', a.get('signals') is not False),
                               ('actions', a.get('actions') is not False), ('shared', True if a.get('shared') else None),
                               ('replies', True if a.get('reply_credential') else None),
                               ('excluded', len(a['exclude']) if isinstance(a.get('exclude'), list) and a['exclude'] else None)):
            if value is not None:
                out.append(_item('connection', 'account', ref, setting, value, side, account_id=ref))
    for key, (kind, default) in CONFIG.items():
        value = config.get(key, default)
        if default is None:
            value = SET if value not in (None, '', False) else None
        if value is not None:
            out.append(_item(kind, 'machine', 'config', key, value if isinstance(value, bool) or value == SET else SET))
    if isinstance(config.get('credentials'), dict) and config['credentials'].get('fleet'):  # paired: that it is, never the file
        out.append(_item('connection', 'machine', 'config', 'paired', SET))
    brain = config.get('gbrain') if isinstance(config.get('gbrain'), dict) else {}
    if brain:  # the optional second brain, and whether Work goes to it
        out.append(_item('sharing', 'machine', 'config', 'gbrain', brain.get('on') is True))
        out.append(_item('sharing', 'machine', 'config', 'gbrain_work', brain.get('work') is True))
    agents = config.get('agents') if isinstance(config.get('agents'), dict) else {}
    for name in sorted(agents):  # where each coding agent runs: the place, never a session or a device
        if str(name).isalnum() and isinstance(agents[name], dict) and agents[name].get('place'):
            out.append(_item('standing', 'machine', 'config', f'agent:{name}', agents[name]['place']))
    return out


def _read_security(db, config):
    """The owner's own security settings and the level they add up to (machine/security_levels.py)."""
    from machine import security_levels  # noqa: PLC0415 - it imports modules that write here
    out = [_item('security', 'machine', 'security', key, security_levels.pref(db, key)) for key in security_levels.OWN]
    return out + [_item('security', 'machine', 'security', 'level', security_levels.label(db))]


def _read_learnings(db, config):
    # Send error reports is kept with the reports themselves (machine/error_feed.py), whose other keys are no permission
    errors = db.execute("SELECT value FROM error_feed_prefs WHERE key='on'").fetchone() if _has(db, 'error_feed_prefs') else None
    out = [_item('sharing', 'machine', 'learnings', 'errors', errors[0])] if errors else []
    if not _has(db, 'team_learning_prefs'):
        return out or None
    return out + [_item(LEARNING_PREFS[r[0]], 'machine', 'learnings', r[0], r[1])
                  for r in db.execute('SELECT key,value FROM team_learning_prefs').fetchall() if r[0] in LEARNING_PREFS]


def _meta(db, key):
    row = db.execute('SELECT value FROM fleet_meta WHERE key=?', (key,)).fetchone()
    try:
        found = json.loads(row[0]) if row and row[0] else None
    except ValueError:
        found = None
    return found if isinstance(found, dict) else {}


def lists_key(db):
    """The key a Fleet rule's Only about and Never about lists are fingerprinted with, made once (grant_lists_key).
    It lives in the database, so a snapshot carries it and a restored Machine keeps it, while the message key is new
    there: a later journal's fingerprints stay comparable with an older snapshot's. Never in a row or a journal, so
    their reader can't test a guess at a name."""
    db.execute(LISTS_KEY_SCHEMA)
    row = db.execute('SELECT key FROM grant_lists_key WHERE id=1').fetchone()
    if row:
        return bytes.fromhex(row[0])
    made = secrets.token_hex(32)
    db.execute('INSERT OR IGNORE INTO grant_lists_key(id,key) VALUES(1,?)', (made,))
    return bytes.fromhex(db.execute('SELECT key FROM grant_lists_key WHERE id=1').fetchone()[0])


def _lists_mac(key, scope):
    """`<key check>-<fingerprint>`: the check tells a fingerprint made with another key from a changed list."""
    plain = json.dumps([sorted(str(x) for x in scope.get(name) or []) for name in ('only', 'never')], ensure_ascii=False)
    check = hmac.new(key, b'check', hashlib.sha256).hexdigest()[:6]
    return check + '-' + hmac.new(key, plain.encode(), hashlib.sha256).hexdigest()[:16]


def _read_fleet(db, config):
    """The Fleets this Machine is in with each one's level, the sharing rules per kind of question (a Team Graph's
    among them), and the Network's two discovery switches. An Only about or Never about list is stored as counts and
    a keyed fingerprint (lists_key), never its terms."""
    if not _has(db, 'fleet_meta') or not _has(db, 'fleet_rules'):
        return None
    out, sides = [], {}
    for f in _meta(db, 'directory').get('fleets') or []:
        if not isinstance(f, dict) or not f.get('id'):
            continue
        ref, kind = str(f['id']), str(f.get('kind') or '')
        sides[ref] = 'work' if kind == 'work' else 'personal'
        out.append(_item('sharing', 'fleet', ref, 'member', kind or SET, sides[ref], grantor='system'))
        if kind == 'work':
            level = (f.get('security') or {}).get('level') if isinstance(f.get('security'), dict) else None
            out.append(_item('security', 'fleet', ref, 'level', 'careful' if level == 'careful' else 'standard', 'work', grantor='admin'))
    for r in db.execute('SELECT fleet,member_id,kind,rule,details FROM fleet_rules').fetchall():
        tail = f'{r[2]}:{r[1]}'
        out.append(_item('sharing', 'fleet', r[0], 'rule:' + tail, r[3], sides.get(r[0], '')))
        out.append(_item('sharing', 'fleet', r[0], 'details:' + tail, bool(r[4]), sides.get(r[0], '')))
    if _has(db, 'fleet_scopes'):
        for r in db.execute('SELECT fleet,member_id,kind,scope FROM fleet_scopes').fetchall():
            try:
                scope = json.loads(r[3]) if r[3] else {}
            except ValueError:
                scope = {}
            scope = scope if isinstance(scope, dict) else {}
            said = 'only:%d,never:%d,work_only:%s' % (len(scope.get('only') or []), len(scope.get('never') or []),
                                                      OFF if scope.get('work_only') is False else ON)
            if scope.get('only') or scope.get('never'):  # a swap keeps the counts: the fingerprint tells it (backup.apply_journal)
                said += ',lists:' + _lists_mac(lists_key(db), scope)
            out.append(_item('sharing', 'fleet', r[0], f'scope:{r[2]}:{r[1]}', said, sides.get(r[0], '')))
    network = _meta(db, 'network')
    out += [_item('sharing', 'machine', 'network', key, bool(network[key])) for key in NETWORK_SWITCHES if key in network]
    # A Team Graph's switches: an admin's for the whole Fleet, the owner's per connection, and the owner's ask to stop
    asked = {}
    for key, raw in db.execute("SELECT key,value FROM fleet_meta WHERE key LIKE 'graph\\_%' ESCAPE '\\'").fetchall():
        name, _, ref = key.partition(':')
        try:
            value = json.loads(raw) if raw else None
        except ValueError:
            continue
        if name == 'graph_pause' and isinstance(value, dict):
            out.append(_item('sharing', 'fleet', ref, 'team_graph', bool(value.get('on')), 'work', grantor='admin'))
        elif name == 'graph_conn' and isinstance(value, dict):
            out += [_item('sharing', 'fleet', ref, f'team_graph:{account}', bool(on), 'work', account_id=account) for account, on in sorted(value.items())]
        elif name == 'graph_off' and isinstance(value, dict):
            asked.setdefault(ref, {})['asked'] = value.get('at')
        elif name == 'graph_off_ok':
            asked.setdefault(ref, {})['ok'] = value
    for ref, found in asked.items():
        if found.get('asked'):
            out.append(_item('sharing', 'fleet', ref, 'team_graph_mine', OFF if found.get('ok') == found['asked'] else 'asked', 'work'))
    return out


META_BY = {'directory': 'system', 'network': 'owner', 'graph_conn': 'owner', 'graph_off': 'owner', 'graph_pause': 'admin', 'graph_off_ok': 'admin'}


def meta_saved(db, key):
    """Fleet.set_meta wrote this fleet_meta key: when it is one the fleet reader reads, what changed is recorded."""
    by = META_BY.get(str(key).partition(':')[0])
    return note(db, 'fleet', by, 'set_meta') if by else 0


def _read_ai(db, config):
    """Each connected AI's permissions and expiry. Never its name, key or tokens."""
    if not _has(db, 'ai_connections'):
        return None
    out = []
    rows = db.execute('SELECT * FROM ai_connections')
    names = [column[0] for column in rows.description]
    for row in rows.fetchall():
        r = dict(zip(names, row))
        ref, area, until = r['id'], r['area'], r['expires_at']
        for setting, value in (('signin', r['kind']), ('level', r['level']), ('area', area),
                               ('messages', bool(r['messages']) if 'messages' in r else None),
                               ('events', (r['events'] or OFF) if 'events' in r else None),
                               ('send_when_asked', bool(r['send_when_asked']) if 'send_when_asked' in r else None),
                               ('coding_upload', bool(r['coding_upload']) if 'coding_upload' in r else None),
                               ('upload_only', bool(r['upload_only']) if 'upload_only' in r else None)):
            if value is not None:
                out.append(_item('ai', 'ai_connection', ref, setting, value, area, until=until if setting == 'level' else None))
    return out


def _read_follow_ups(db, config):
    """Automated follow-ups per board or project: on, and Send without asking (the standing approval)."""
    if not _has(db, 'follow_up_rules'):
        return None
    out = []
    for r in db.execute('SELECT scope,ref,settings FROM follow_up_rules').fetchall():
        try:
            settings = json.loads(r[2]) if r[2] else {}
        except ValueError:
            settings = {}
        settings = settings if isinstance(settings, dict) else {}
        out.append(_item('standing', r[0], r[1], 'follow_ups', settings.get('on') is True))
        out.append(_item('standing', r[0], r[1], 'follow_ups_auto', settings.get('auto') is True))
    return out


def _read_linkedin_sequences(db, config):
    """Each LinkedIn sequence's standing approval (linkedin_sequences.py): on, and the hash of the steps it approved.
    The welcome kept its own target from before sequences, so its history goes on where it was."""
    if not _has(db, 'linkedin_sequences'):
        return None
    import linkedin_sequences  # noqa: PLC0415
    out = []
    for s in linkedin_sequences.sequences(db):
        on = s['state'] == 'on' and s['approved'] == s['revision']
        kind, ref, setting = ('machine', 'linkedin_welcome', 'linkedin_welcome') if s['id'] == 1 and s['preset'] == 'welcome' else \
            ('linkedin_sequence', str(s['id']), 'linkedin_sequence')
        out += [_item('standing', kind, ref, setting, on), _item('standing', kind, ref, setting + '_texts', linkedin_sequences.approved_hash(s))]
    return out


# source -> (reader, the (target_kind, target_id or None for any) pairs it owns, sources to look at with it)
SOURCES = {
    'config': (_read_config, (('account', None), ('machine', 'config')), ()),
    'security': (_read_security, (('machine', 'security'),), ()),
    'learnings': (_read_learnings, (('machine', 'learnings'),), ('security',)),   # Offer to share learnings is a security setting
    'fleet': (_read_fleet, (('fleet', None), ('machine', 'network')), ('security',)),  # the level counts Family and Friends rules
    'ai': (_read_ai, (('ai_connection', None),), ()),
    'follow_ups': (_read_follow_ups, (('board', None), ('project', None)), ()),
    'linkedin_sequences': (_read_linkedin_sequences, (('machine', 'linkedin_welcome'), ('linkedin_sequence', None)), ()),
}
DB_SOURCES = tuple(s for s in SOURCES if s != 'config')
# The tables behind the readers: a function that writes one calls note() (tests/test_grant_history.py)
TABLES = {'ai_connections': 'ai', 'fleet_rules': 'fleet', 'fleet_scopes': 'fleet', 'follow_up_rules': 'follow_ups',
          'security_prefs': 'security', 'team_learning_prefs': 'learnings', 'enrich_prefs': 'security', 'linkedin_sequences': 'linkedin_sequences'}


# ------------------------------------------------------------------ writing

def ensure(db):
    """The tables. On the day they are first made, what holds already is recorded once as `baseline` by `unknown`."""
    fresh = not _has(db, 'grant_history')
    for statement in SCHEMA.split(';'):  # one by one: never commits what the caller has open
        if statement.strip():
            db.execute(statement)
    if fresh:
        for source in DB_SOURCES:
            try:
                _apply(db, source, SOURCES[source][0](db, None), 'unknown', BASELINE, _stamp())
            except sqlite3.Error as error:  # a table of an older shape: reconcile looks again at the next start
                LOG.warning('grant history baseline source=%s error=%s', source, type(error).__name__)


# The last row of each setting of one target, and whether a target has any row: of a whole kind (no id), or of one id
_LAST = 'SELECT id,target_kind,target_id,setting,version,scope,change,now,until FROM grant_history WHERE id IN '
LAST_OF_KIND = _LAST + '(SELECT max(id) FROM grant_history WHERE target_kind=? GROUP BY target_id,setting)'
LAST_OF_ONE = _LAST + '(SELECT max(id) FROM grant_history WHERE target_kind=? AND target_id=? GROUP BY setting)'
ANY_OF_KIND = 'SELECT 1 FROM grant_history WHERE target_kind=? LIMIT 1'
ANY_OF_ONE = 'SELECT 1 FROM grant_history WHERE target_kind=? AND target_id=? LIMIT 1'


def _rows(db, source, of_kind, of_one):
    """The rows of this source's targets, each target read with the query that fits it."""
    return [r for kind, ref in SOURCES[source][1] for r in db.execute(*((of_kind, (kind,)) if ref is None else (of_one, (kind, ref))))]


def _known(db, source):
    """{key: its last row} for this source's targets, removed ones included (their version counts on). Oldest row first."""
    rows = sorted(_rows(db, source, LAST_OF_KIND, LAST_OF_ONE), key=lambda r: r[0])
    return {(r[1], r[2], r[3]): {'id': r[0], 'version': r[4], 'scope': r[5], 'change': r[6], 'now': r[7], 'until': r[8]} for r in rows}


def _apply(db, source, items, by, basis, at):
    """Append what differs between the last recorded state of this source and `items`. Returns how many rows."""
    if items is None:
        return 0
    known, now, rows = _known(db, source), dict(items), []
    for key, item in now.items():
        last = known.get(key)
        held = last if last and last['change'] != 'removed' else None
        if held and (held['now'], held['until'], held['scope']) == (item['now'], item['until'], item['scope']):
            continue
        rows.append((at, item['kind'], item['grantor'] if by not in ('unknown',) and item['grantor'] else by, *key,
                     (last['version'] if last else 0) + 1, item['scope'], 'changed' if held else 'added',
                     held['now'] if held else None, item['now'], item['until'], basis, item['account_id']))
    for key, last in known.items():
        if key not in now and last['change'] != 'removed':
            kind, account = db.execute('SELECT kind,account_id FROM grant_history WHERE id=?', (last['id'],)).fetchone()
            rows.append((at, kind, by, *key, last['version'] + 1, last['scope'], 'removed', last['now'], None, None, basis, account))
    db.executemany('INSERT INTO grant_history(at,kind,grantor,target_kind,target_id,setting,version,scope,change,was,now,until,basis,account_id) '
                   'VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)', rows)
    return len(rows)


def note(db, source, by='unknown', basis='', config=None, at=None):
    """A writer of a setting SOURCES[source] reads calls this after its write, on the same connection: what changed
    is appended, by `by` (owner, admin, system). Never raises and never changes the setting: a failure is logged and
    the next look (reconcile) records the change as `found`."""
    try:
        if by not in GRANTORS or not _has(db, 'grant_history'):
            return 0
        at, done = at or _stamp(), 0
        for name in (source, *SOURCES[source][2]):
            done += _apply(db, name, SOURCES[name][0](db, config), by, basis, at)
        return done
    except Exception as error:  # noqa: BLE001 - a record only: it never stops the change it records
        LOG.warning('grant history note source=%s error=%s', source, type(error).__name__)
        return 0


def _first(db, source):
    return not _rows(db, source, ANY_OF_KIND, ANY_OF_ONE)


def _config_change(db, before, after, by, basis, at):
    done = 0
    if isinstance(before, dict):  # what the file said before this save and was never recorded: nobody told
        done += _apply(db, 'config', _read_config(db, before), 'unknown', BASELINE if _first(db, 'config') else FOUND, at)
    return done + _apply(db, 'config', _read_config(db, after), by, basis, at)


def config_saved(before, after, by='owner', basis=''):
    """config.json was saved (onboarding.save, save_hours): `before` is the file as it was (its text, a dict, or None
    for a new file), `after` what was written. Opens the database the config names for a moment; when that isn't there
    yet, or is busy, nothing is recorded and the service's next start records the change as `found`. Never raises."""
    try:
        if isinstance(before, (str, bytes)):
            try:
                before = json.loads(before)
            except ValueError:
                before = None
        path = Path(str((after or {}).get('database') or '')).expanduser()
        if by not in GRANTORS or not isinstance(after, dict) or not after.get('database') or not path.is_file():
            return 0
        db = sqlite3.connect(path, timeout=1)
        try:
            if not _has(db, 'grant_history'):
                return 0  # the store makes it, with its baseline, at its next start
            with db:
                return _config_change(db, before, after, by, basis, _stamp())
        finally:
            db.close()
    except Exception as error:  # noqa: BLE001 - a record only: it never stops a save
        LOG.warning('grant history config error=%s', type(error).__name__)
        return 0


def reconcile(connect, config):
    """At the service's start: what changed with no writer telling (config.json edited by hand, a restored file, a
    writer that failed to note) is recorded now, as `found` by `unknown`; a source seen for the first time as
    `baseline`. Returns how many rows."""
    done = 0
    with connect() as db:
        if not _has(db, 'grant_history'):
            return 0
        at = _stamp()
        for source, (reader, _, _) in SOURCES.items():
            try:
                done += _apply(db, source, reader(db, config), 'unknown', BASELINE if _first(db, source) else FOUND, at)
            except sqlite3.Error as error:
                LOG.warning('grant history reconcile source=%s error=%s', source, type(error).__name__)
    return done


# ------------------------------------------------------------------ what was in force for a step

def _in_force(db, target_kind, target_id, settings=None):
    rows = db.execute('SELECT id,kind,version,change,setting,account_id FROM grant_history WHERE id IN (SELECT max(id) FROM grant_history '
                      'WHERE target_kind=? AND target_id=? GROUP BY setting)', (str(target_kind), str(target_id))).fetchall()
    return [r for r in rows if r[3] != 'removed' and (settings is None or r[4] in settings)]


def link_ai_call(db, connection_id, link):
    """A connected AI's call got its ledger line (machine/ai_access.py, ai_ledger): hand the connection's access row in force
    now to `link(grant_id, grant_version)`, which ai_access writes on the line (it owns the table). None recorded (or
    removed): no call, unknown stays unknown. Record only, never a check: nothing comes back to the caller; never
    raises."""
    try:
        if not _has(db, 'grant_history'):
            return
        found = _in_force(db, 'ai_connection', connection_id, ('level',))
        if found:
            link(found[0][0], found[0][2])
    except sqlite3.Error as error:  # a record only: it never stops the call
        LOG.warning('grant history ai link error=%s', type(error).__name__)


def link_action(db, job_id, suggestion_id, action, basis, at=None):
    """An outbox step was approved (its action_jobs row is written): link it to the grants in force now. The account it
    goes through, the security level, and for a step nobody tapped the standing approval behind it (automated
    follow-ups, a fix merged by itself). A setting with no recorded row is not linked: unknown stays unknown. Record
    only, never a check; never raises. Returns how many links."""
    try:
        if not _has(db, 'grant_history') or not _has(db, 'action_grants'):
            return 0
        try:
            basis = json.loads(basis) if isinstance(basis, str) else basis
        except ValueError:
            basis = None
        how = basis.get('kind') if isinstance(basis, dict) else None
        account = str((action or {}).get('account_id') or '') if isinstance(action, dict) else ''
        found = _in_force(db, 'machine', 'security', ('level',))
        if account:
            found += _in_force(db, 'account', account)
        if how == 'follow_up' and _has(db, 'follow_up_cards'):
            card = db.execute('SELECT project_id,board_id FROM follow_up_cards WHERE suggestion_id=?', (str(suggestion_id),)).fetchone()
            for target_kind, ref in (('project', card[0]), ('board', card[1])) if card else ():
                if ref is not None:
                    found += _in_force(db, target_kind, ref)
        elif how == 'self_fix':
            found += _in_force(db, 'machine', 'config', ('self_fix_auto', 'self_fix_auto_push', 'self_fix_push'))
        elif how == 'ahead':
            found += _in_force(db, 'machine', 'config', ('prepare_ahead',))
        elif how == 'ai_approval':
            found += _in_force(db, 'ai_connection', basis['connection'], ('level', 'area', 'messages', 'send_when_asked'))
        at = at or _stamp()
        db.executemany('INSERT OR IGNORE INTO action_grants(job_id,suggestion_id,grant_kind,grant_id,grant_version,account_id,at) VALUES(?,?,?,?,?,?,?)',
                       [(str(job_id), str(suggestion_id), r[1], r[0], r[2], r[5], at) for r in found])
        return len(found)
    except Exception as error:  # noqa: BLE001 - a record only: it never stops a step
        LOG.warning('grant history link error=%s', type(error).__name__)
        return 0


def of_action(db, job_id):
    """The grants that were in force for one outbox step, as dicts: for a person reading back, never for a check."""
    rows = db.execute('SELECT g.id,g.at,g.kind,g.grantor,g.target_kind,g.target_id,g.setting,g.version,g.scope,g.change,g.now,g.until,g.basis '
                      'FROM action_grants a JOIN grant_history g ON g.id=a.grant_id WHERE a.job_id=? ORDER BY g.id', (str(job_id),)).fetchall()
    names = ('id', 'at', 'kind', 'grantor', 'target_kind', 'target_id', 'setting', 'version', 'scope', 'change', 'now', 'until', 'basis')
    return [dict(zip(names, r)) for r in rows]


def held_at(db, target_kind, target_id, setting, at):
    """The value one setting had at a time, as the row that said so, or None (not recorded, or removed by then)."""
    row = db.execute('SELECT id,at,grantor,change,now,until,basis FROM grant_history WHERE target_kind=? AND target_id=? AND setting=? AND at<=? '
                     'ORDER BY id DESC LIMIT 1', (str(target_kind), str(target_id), str(setting), str(at))).fetchone()
    if not row or row[3] == 'removed':
        return None
    return dict(zip(('id', 'at', 'grantor', 'change', 'now', 'until', 'basis'), row))


# ------------------------------------------------------------------ deletion

def forget_work(db, fleets=None):
    """Work Fleet removal (work_removal.purge): the rows about the Work Fleets left go (their ids; with them the rows
    keyed by a kind, from before Fleet ids; None: every Work Fleet's), and the links to rows that are gone (the removed
    accounts' rows go by their account_id column in the same sweep). Another Work Fleet's rows stay. Whether a minimal
    ledger of what a removed company was allowed may stay is not decided, so it does not. Returns how many rows."""
    if not _has(db, 'grant_history'):
        return 0
    left = None if fleets is None else json.dumps(list(fleets))
    gone = db.execute("DELETE FROM grant_history WHERE target_kind='fleet' AND target_id IN "
                      "(SELECT target_id FROM grant_history WHERE target_kind='fleet' AND scope='work' "
                      "AND (?1 IS NULL OR target_id NOT GLOB 'fl_*' OR target_id IN (SELECT value FROM json_each(?1))))", (left,)).rowcount
    return gone + db.execute('DELETE FROM action_grants WHERE grant_id NOT IN (SELECT id FROM grant_history)').rowcount


# ------------------------------------------------------------------ a backup's journal (machine/backup/core.py)
# The one reader outside this module, and only for a restore: a snapshot brings back settings older than the history
# says, so a restore takes back what the newest row says was removed or turned off (never turns anything on), then
# notes what it did. Today's settings still decide everything else (tests/test_grant_history.py NotAnAuthority).

def newest(db):
    """The newest row of each setting, as codes: no credential, address or name (what a backup journal carries)."""
    if not _has(db, 'grant_history'):
        return []
    names = ('target_kind', 'target_id', 'setting', 'change', 'now', 'at', 'until')
    return [dict(zip(names, r)) for r in db.execute(
        'SELECT target_kind,target_id,setting,change,now,at,until FROM grant_history WHERE id IN '
        '(SELECT max(id) FROM grant_history GROUP BY target_kind,target_id,setting) ORDER BY id')]


def held(db, config):
    """Today's settings as the readers see them: {(target_kind, target_id, setting): item}."""
    out = {}
    for reader, _, _ in SOURCES.values():
        try:
            out.update(dict(reader(db, config) or []))
        except sqlite3.Error:
            continue
    return out


def config_default(setting):
    """(known, default) of a config.json setting the history records."""
    return (setting in CONFIG, CONFIG.get(setting, (None, None))[1])


def note_restore(db, config, basis='backup.restore'):
    """After a restore applied a journal: every database source noted, by the owner."""
    for source in DB_SOURCES:
        note(db, source, 'owner', basis, config)
