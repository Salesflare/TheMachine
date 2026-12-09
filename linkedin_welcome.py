"""LinkedIn welcome: a fixed sequence the owner approves once, then runs by itself for each person it is given (the
MCP tool start_linkedin_welcome, from a sign-up flow): a connection request with a note, and once they accept, a
first message after DM1_HOURS and a second one DM2_DAYS later.

Nothing is written by a model: each step sends one of the owner's three approved texts with only {first_name} filled
in (their first name as LinkedIn shows it). It runs only while the owner's approval holds for exactly these texts,
timings and source (`revision` == `approved`; any change pauses it until approved again), the config flag
"linkedin_welcome" is on, the security level isn't Careful, the LinkedIn connection may do things, and it is within the
owner's work hours. At most `cap` invites a day, one write per step of the worker, through the reader
(integrations/linkedin_inbox.py) that logs each write before it happens and never sends a send id twice.

Every person ends: done after the second message; stopped on any message from them, when the profile's name doesn't
match the name given, when they were already connected or already invited, on a refused or unclear write, or on Stop;
expired when they don't accept within EXPIRE_DAYS. A signed-out browser, a security check or LinkedIn's limit pauses
the whole sequence with its reason, never a retry loop. Each step is a row in linkedin_welcome_steps (who, when,
which approved revision, the exact text, the outcome): the lasting record, and the Activity lines.

LINKEDIN_INBOX_DRY_RUN (config "linkedin_welcome_dry_run": true) runs everything but the writes."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import secrets
import subprocess
import sys
from pathlib import Path

import abilities
import activity_log
import crm
import enrichment
import grant_history
import graph
import i18n
from timeutil import in_hours, is_work_day, local_tz, now as now_iso

READER = Path(__file__).resolve().parent / 'integrations' / 'linkedin_inbox.py'
STEPS = ('invite', 'accept', 'dm1', 'dm2')
DM1_HOURS, DM2_DAYS, EXPIRE_DAYS, CAP = 2, 3, 21, 20
CHECK_MINUTES = 60   # how often pending invites are checked for an accept
NOTE_MAX = 200       # the reader's limit on an invite note
SCHEMA = '''
CREATE TABLE IF NOT EXISTS linkedin_welcome(id INTEGER PRIMARY KEY CHECK(id=1),texts TEXT NOT NULL,cap INTEGER NOT NULL,source TEXT,account TEXT,
  revision INTEGER NOT NULL,approved INTEGER,state TEXT NOT NULL,why TEXT,updated_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS linkedin_welcome_people(id INTEGER PRIMARY KEY,slug TEXT NOT NULL UNIQUE,name TEXT NOT NULL,first_name TEXT,
  source TEXT,step TEXT NOT NULL,state TEXT NOT NULL,due_at TEXT NOT NULL,started_at TEXT NOT NULL,invited_at TEXT,accepted_at TEXT,
  conversation TEXT,member TEXT,token TEXT,why TEXT,updated_at TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS linkedin_welcome_due ON linkedin_welcome_people(state,due_at);
CREATE TABLE IF NOT EXISTS linkedin_welcome_steps(id INTEGER PRIMARY KEY,person_id INTEGER NOT NULL,step TEXT NOT NULL,at TEXT NOT NULL,
  outcome TEXT NOT NULL,why TEXT,text TEXT,revision INTEGER,send_id TEXT)'''
# Why a person stopped or the sequence paused, as the card says it
WHY = {'replied': 'They wrote back', 'name': 'The LinkedIn profile has another name', 'not-found': 'No LinkedIn profile at that link',
       'already-connected': 'Already connected', 'already-invited': 'Already invited', 'refused': 'LinkedIn refused it',
       'unclear': 'Unclear whether it went out', 'expired': 'Didn’t accept within 21 days', 'stopped': 'Sequence stopped',
       'signed-out': 'LinkedIn is signed out in your Machine’s browser', 'security-check': 'LinkedIn asked for a security check',
       'limit': 'LinkedIn’s invite limit was reached', 'failed': 'LinkedIn couldn’t be reached', 'changed': 'Texts or timing changed',
       'off': 'Can do things is off for LinkedIn', 'source': 'Added through a key that isn’t approved',
       'restored': 'Restored from a backup: sends after it aren’t known here'}
PAUSES = {'signed-out', 'security-check', 'limit', 'failed'}


def ensure(db):
    for statement in SCHEMA.split(';'):
        if statement.strip():
            db.execute(statement)


def _at(value):
    return dt.datetime.fromisoformat(str(value))


# ------------------------------------------------------------------ the owner's settings

def settings(db):
    """The sequence as stored: {'texts': {invite, dm1, dm2}, 'cap', 'source', 'account', 'revision', 'approved', 'state',
    'why'}. account: the LinkedIn account it sends from, pinned when approved.
    state: off (never turned on, or stopped), on, or paused (by the owner, a change, or a pause reason in why)."""
    ensure(db)
    r = db.execute('SELECT * FROM linkedin_welcome WHERE id=1').fetchone()
    if not r:
        return {'texts': {'invite': '', 'dm1': '', 'dm2': ''}, 'cap': CAP, 'source': None, 'account': None, 'revision': 0, 'approved': None,
                'state': 'off', 'why': None}
    return {'texts': json.loads(r['texts']), 'cap': r['cap'], 'source': r['source'], 'account': r['account'], 'revision': r['revision'],
            'approved': r['approved'],
            'state': r['state'], 'why': r['why']}


def _put(db, s, at, by):
    db.execute('INSERT OR REPLACE INTO linkedin_welcome(id,texts,cap,source,account,revision,approved,state,why,updated_at) VALUES(1,?,?,?,?,?,?,?,?,?)',
               (json.dumps(s['texts'], ensure_ascii=False, sort_keys=True), s['cap'], s['source'], s.get('account'), s['revision'], s['approved'],
                s['state'], s['why'], at))
    grant_history.note(db, 'linkedin_welcome', by, s['why'] or '')  # a standing approval: on or off, and the hash of what was approved


def approved_hash(s):
    """What the owner approved, as a hash: the texts, the cap and the source. None while the stored ones aren't approved."""
    if s['approved'] is None or s['approved'] != s['revision']:
        return None
    return hashlib.sha256(json.dumps([s['texts'], s['cap'], s['source']], sort_keys=True).encode()).hexdigest()


def fill(text, first_name):
    return ' '.join(str(text).replace('{first_name}', first_name or '').split()) if '{first_name}' in text else str(text).strip()


def problem(texts, cap):
    """Why these texts and cap can't be approved, or None."""
    if any(not str(texts.get(k) or '').strip() for k in ('invite', 'dm1', 'dm2')):
        return 'Fill in all three texts first.'
    if any('_FN_' in texts[k] for k in ('invite', 'dm1', 'dm2')):  # another tool's placeholder would go out as is
        return 'Write {first_name} where their first name goes, not _FN_.'
    if len(fill(texts['invite'], 'Maximiliana')) > NOTE_MAX:
        return 'The invite note is longer than LinkedIn allows (200 characters).'
    if not isinstance(cap, int) or not 1 <= cap <= 50:
        return 'The daily cap is 1 to 50 invites.'
    return None


def save(db, texts, cap, source, at=None, by='owner'):
    """The owner changed the texts, cap or source: a new revision, paused until approved again when it ran."""
    s = settings(db)
    new = {'texts': {k: str(texts.get(k) or '').strip() for k in ('invite', 'dm1', 'dm2')}, 'cap': int(cap), 'source': source}
    if new == {k: s[k] for k in new}:
        return s
    s.update(new, revision=s['revision'] + 1)
    if s['state'] == 'on':
        s.update(state='paused', why='changed')
    _put(db, s, at or now_iso(), by)
    return s


def approve(db, revision, at=None, by='owner', account=None):
    """Approve and turn on exactly the revision the owner saw, sending from this LinkedIn account (its id; None keeps
    the one approved before). A hash of what was approved goes with the answer."""
    s = settings(db)
    if revision != s['revision']:
        raise ValueError('These texts changed since you looked. Check them again.')
    why = problem(s['texts'], s['cap']) or (None if s['source'] else 'Pick the key connection that adds people.')
    if why:
        raise ValueError(why)
    s.update(approved=s['revision'], state='on', why=None, account=account or s['account'])
    _put(db, s, at or now_iso(), by)
    return approved_hash(s)


def pause(db, why=None, at=None, by='system'):
    s = settings(db)
    if s['state'] == 'on':
        s.update(state='paused', why=why)
        _put(db, s, at or now_iso(), by)


def withdraw(db, at=None):
    """A restore: what the owner changed, stopped or sent after the snapshot isn't known here. The approval goes, so
    only Approve and turn on starts it again (never Resume), and everyone still waiting stops: nothing goes to someone
    the owner may have stopped or already written to since. True when it changed."""
    at = at or now_iso()
    s = settings(db)
    waiting = [r['id'] for r in db.execute("SELECT id FROM linkedin_welcome_people WHERE state='waiting'").fetchall()]
    if s['approved'] is None and not waiting:
        return False
    s.update(approved=None, why='restored' if s['state'] != 'off' else None, state='paused' if s['state'] != 'off' else 'off')
    _put(db, s, at, 'system')
    for person_id in waiting:
        _end(db, person_id, 'stopped', 'restored', at)
    return True


def resume(db, at=None, by='owner'):
    """Back on after a pause, when the approval still holds for what is stored now."""
    s = settings(db)
    if s['state'] == 'paused' and s['approved'] == s['revision']:
        s.update(state='on', why=None)
        _put(db, s, at or now_iso(), by)
    return s['state'] == 'on'


def stop(db, at=None, by='owner'):
    """Off, and everyone still in it stops: nothing more goes to them."""
    at = at or now_iso()
    s = settings(db)
    s.update(state='off', why=None)
    _put(db, s, at, by)
    for r in db.execute("SELECT id FROM linkedin_welcome_people WHERE state='waiting'").fetchall():
        _end(db, r['id'], 'stopped', 'stopped', at)


def running(db, config):
    """Why it doesn't run now (a code), or None."""
    s = settings(db)
    if not (config or {}).get('linkedin_welcome'):
        return 'flag'
    if s['state'] != 'on' or s['approved'] != s['revision']:
        return s['why'] or s['state']
    import follow_ups
    if follow_ups.careful(db):
        return 'careful'
    return None


# ------------------------------------------------------------------ people

def slug_of(url):
    """The profile slug in a LinkedIn profile link (linkedin.com/in/<slug>), or None."""
    import urllib.parse
    key = graph.linkedin_key(url)
    return urllib.parse.unquote(key) if key and 2 <= len(key) <= 100 else None


def add(db, name, slug, source, at=None):
    """A person to welcome: 'added', or why not ('exists': they are or were in it already, any state)."""
    at = at or now_iso()
    ensure(db)
    if db.execute('SELECT 1 FROM linkedin_welcome_people WHERE slug=?', (slug.casefold(),)).fetchone():
        return 'exists'
    # token: the root of their send ids, random, so a later person never gets the send id of one deleted before
    db.execute("INSERT INTO linkedin_welcome_people(slug,name,source,token,step,state,due_at,started_at,updated_at) "
               "VALUES(?,?,?,?,'invite','waiting',?,?,?)", (slug.casefold(), ' '.join(str(name).split())[:200], source, secrets.token_hex(8), at, at, at))
    return 'added'


def _log(db, person_id, step, outcome, at, why=None, text=None, revision=None, send_id=None):
    db.execute('INSERT INTO linkedin_welcome_steps(person_id,step,at,outcome,why,text,revision,send_id) VALUES(?,?,?,?,?,?,?,?)',
               (person_id, step, at, outcome, why, text, revision, send_id))
    if outcome == 'sent' and step in ('invite', 'dm1', 'dm2'):
        _page_line(db, person_id, step, at)


def _end(db, person_id, state, why, at):
    db.execute("UPDATE linkedin_welcome_people SET state=?,why=?,updated_at=? WHERE id=? AND state='waiting'", (state, why, at, person_id))
    _log(db, person_id, 'end', state, at, why)


def _move(db, person_id, step, due, at, **cols):
    sets = ''.join(f',{k}=?' for k in cols)
    db.execute(f'UPDATE linkedin_welcome_people SET step=?,due_at=?,updated_at=?{sets} WHERE id=?', (step, due, at, *cols.values(), person_id))


def folded(name):
    return graph.folded_words(name or '').split()


def same_person(given, shown):
    """The profile LinkedIn shows is the person given: their first and their last name word are both in it."""
    given, shown = folded(given), set(folded(shown))
    return bool(given) and given[0] in shown and given[-1] in shown


def _known(db, slug):
    """The Graph's facts about whoever has this LinkedIn profile: {identifier: facts}."""
    facts = enrichment.people_facts(db, ('linkedin_url', 'linkedin_since'))
    return {i: f for i, f in facts.items() if graph.linkedin_key((f.get('linkedin_url') or ('',))[0]) == slug}


def connected_in_graph(db, slug):
    """The Graph already knows them as a LinkedIn connection (linkedin_connections.py keeps since when)."""
    return any(f.get('linkedin_since') for f in _known(db, slug).values())


def _page_line(db, person_id, step, at):
    """A sent step as a dated line on the person's page (crm.changes), when the Graph knows their LinkedIn profile."""
    if db.execute("SELECT count(*) FROM sqlite_master WHERE type='table' AND name IN ('record_changes','graph_identifiers')").fetchone()[0] < 2:
        return
    slug = db.execute('SELECT slug FROM linkedin_welcome_people WHERE id=?', (person_id,)).fetchone()[0]
    known = sorted(_known(db, slug))
    nodes = {r[0] for r in db.execute('SELECT node_id FROM graph_identifiers WHERE identifier IN (SELECT value FROM json_each(?))',
                                      (json.dumps(known),))} if known else ()
    for node in sorted(nodes)[:1]:
        crm.change(db, node, 'linkedin_welcome', None, json.dumps({'step': step}), at)


# ------------------------------------------------------------------ Delete permanently

def whose(db, node_id):
    """What ties a Graph person to the sequence, read before Delete permanently takes their Graph rows:
    {'slugs': their LinkedIn profiles, 'conversations': their LinkedIn conversations}."""
    row = db.execute("SELECT id,info FROM graph_nodes WHERE id=?", (str(node_id or ''),)).fetchone()
    if not row:
        return {'slugs': [], 'conversations': []}
    ids = {str(i) for i in (json.loads(row['info'] or '{}').get('identifiers') or ())} | {row['id']}
    facts = enrichment.people_facts(db, ('linkedin_url',), ids)
    slugs = {graph.linkedin_key((f.get('linkedin_url') or ('',))[0]) for f in facts.values()} | {graph.linkedin_key(i) for i in ids}
    return {'slugs': sorted(s for s in slugs if s), 'conversations': sorted(i[3:] for i in ids if i.startswith('li:'))}


def forget(db, tied, names=()):
    """Delete permanently: the people the sequence has for this person (by profile, conversation or full name) go,
    with every step and text sent to them; a step still due goes with them, so nothing more is sent.
    Returns the send ids of what was sent to them, for the reader's log to forget (forget_sends)."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='linkedin_welcome_people'").fetchone():
        return []
    slugs, conversations = set(tied.get('slugs') or ()), set(tied.get('conversations') or ())
    # by name only when the Graph knew no LinkedIn profile or conversation of theirs: never someone else of that name
    wanted = set() if slugs or conversations else {tuple(folded(n)) for n in names if len(folded(n)) > 1}
    ids = [r['id'] for r in db.execute('SELECT id,slug,name,conversation FROM linkedin_welcome_people').fetchall()
           if r['slug'] in slugs or (r['conversation'] and r['conversation'] in conversations) or tuple(folded(r['name'])) in wanted]
    sent = [r[0] for i in ids for r in db.execute('SELECT send_id FROM linkedin_welcome_steps WHERE person_id=? AND send_id IS NOT NULL', (i,))]
    for person_id in ids:
        db.execute('DELETE FROM linkedin_welcome_steps WHERE person_id=?', (person_id,))
        db.execute('DELETE FROM linkedin_welcome_people WHERE id=?', (person_id,))
    return sent


SENDS_OWED = 'linkedin-sends'  # a Delete permanently owed to the reader's send log (graph_actions.forget_in_chats)


def send_keys(tokens=(), slugs=(), names=()):
    """What picks one person's sends in the reader's log: their send ids, their LinkedIn profiles, and their full names
    (more than one word: never a first or last name alone). {(kind, value)}."""
    return ({('token', str(t)) for t in tokens if t} | {('slug', str(s).casefold()) for s in slugs if s}
            | {('name', ' '.join(folded(n))) for n in names if len(folded(n)) > 1})


def owed_keys(salt, keys):
    """The same keys as an owed deletion keeps them: salted hashes, never the name, profile or send id itself."""
    return {f'{SENDS_OWED}:' + hashlib.sha256(f'{salt}|{kind}|{value}'.encode()).hexdigest() for kind, value in keys}


def forget_sends(config, gone, keys=(), salt=None, owed=()):
    """Delete permanently in the LinkedIn reader's own send log: every send with one of these keys (send_keys), or
    with one of the owed ones (owed_keys with this salt, when a deletion is retried), or into a conversation the
    Machine now keeps out (gone), keeps only when, its outcome and a salted id, so it is still never sent twice.
    Returns how many sends were forgotten, or None when the reader couldn't be run or read its log (the deletion
    owes it: graph_actions.forget_in_chats)."""
    reader = str((config or {}).get('linkedin_inbox', READER))
    program = [sys.executable, reader] if reader.endswith('.py') else [reader]  # no file runs by itself on Windows

    def run(*args, given=None):
        try:
            r = subprocess.run([*program, *args], input=json.dumps(given) if given is not None else None, capture_output=True, text=True, timeout=60)
            return json.loads(r.stdout) if r.returncode == 0 else None
        except (OSError, ValueError, subprocess.TimeoutExpired):
            return None

    listed = run('send-people')
    if not isinstance(listed, dict):
        return None
    keys, owed = set(keys), {o for o in owed if str(o).startswith(SENDS_OWED + ':')}

    def theirs(s):
        mine = send_keys([s['token']], s.get('slugs') or (), s.get('names') or ())
        return bool(mine & keys or salt and owed_keys(salt, mine) & owed or any(gone('li:' + c) for c in s.get('conversations') or ()))
    chosen = sorted(s['token'] for s in listed.get('sends') or () if isinstance(s, dict) and isinstance(s.get('token'), str) and theirs(s))
    if not chosen:
        return 0
    done = run('forget-sends', given={'tokens': chosen})
    return done.get('forgotten', 0) if isinstance(done, dict) else None


def replied(db, rows):
    """The ones of these people who wrote on LinkedIn since they were added: in the conversation the first message went
    into, or a one-to-one conversation from someone of their name. One read of the messages since the oldest start."""
    if not rows:
        return set()
    out = set()
    for r in db.execute("SELECT occurred_at,metadata FROM events WHERE kind='linkedin.message' AND deleted=0 AND occurred_at>=?",
                        (min(r['started_at'] for r in rows),)):
        m = json.loads(r['metadata'] or '{}')
        if m.get('from_me') or m.get('group'):
            continue
        out |= {p['id'] for p in rows if r['occurred_at'] >= p['started_at'] and (
            p['conversation'] and m.get('conversation_id') == p['conversation'] or folded(m.get('from')) == folded(p['name']))}
    return out


# ------------------------------------------------------------------ one step of the worker

class Reader:
    """The reader, run for the LinkedIn account (its own browser when it has one). Returns (exit code, JSON or None,
    stderr in lower case)."""
    def __init__(self, config, account, dry=False):
        self.config, self.account, self.dry = config, account, dry

    def __call__(self, *args):
        import next_actions
        env = next_actions.browser_env(self.config, {'account_id': self.account['id']}, 'LINKEDIN_INBOX') or dict(os.environ)
        if self.dry:
            env = {**env, 'LINKEDIN_INBOX_DRY_RUN': '1'}
        try:
            r = subprocess.run([self.config.get('linkedin_inbox', str(READER)), *args], capture_output=True, text=True, timeout=300, env=env)
        except subprocess.TimeoutExpired:
            return 124, None, 'the reader did not answer in time'
        try:
            out = json.loads(r.stdout) if r.stdout.strip() else None
        except ValueError:
            out = None
        return r.returncode, out if isinstance(out, dict) else None, r.stderr.lower()


def account(config, pinned=None):
    """The LinkedIn account it can send from: the pinned one when given (None when that one is gone), else the first."""
    return next((a for a in (config or {}).get('accounts') or () if a.get('service') == 'linkedin'
                 and a.get('transport', 'linkedin-inbox') == 'linkedin-inbox' and not a.get('shared')
                 and (pinned is None or a.get('id') == pinned)), None)


def trouble(code, out, err):
    """What a reader run's failure means for the whole sequence: 'busy' (the browser is in use: next time), a pause
    reason (PAUSES), or None (only about this person)."""
    if code == 124 or code == 2 and any(w in err for w in ('busy', 'could not claim the browser lease', 'did not answer in time')):
        return 'busy'
    said = (out or {}).get('error')
    if 'signed out' in err or said == 'signed-out':
        return 'signed-out'
    if 'security check' in err or said == 'security-check':
        return 'security-check'
    if said == 'limit':
        return 'limit'
    return None


def step(connect, config, reader=None, current=None):
    """One pass: stops people who wrote back, checks pending invites for an accept (one read for all of them, at most
    hourly each), then at most one write: the person due first. Returns what it did, for the service log."""
    at = _at(current or now_iso()).astimezone(dt.timezone.utc).isoformat()  # one form, so stored times compare as text
    here = _at(at).astimezone(local_tz())
    with connect() as db:
        ensure(db)
        s = settings(db)
        li = account(config, s['account']) if s['account'] else None  # only the account approved: none, when it changed
        why = running(db, config) or (None if li else 'no-account')
        if not why and abilities.refuse(config, li['id']):
            pause(db, 'off', at)
            why = 'off'
        if why:
            return {'wait': why}
        if not (is_work_day(here) and in_hours(here)):
            return {'wait': 'hours'}
        for r in db.execute("SELECT id FROM linkedin_welcome_people WHERE state='waiting' AND source IS NOT ?", (s['source'],)).fetchall():
            _end(db, r['id'], 'stopped', 'source', at)  # only people added through the approved key are sent anything
        waiting = db.execute("SELECT * FROM linkedin_welcome_people WHERE state='waiting'").fetchall()
        for person_id in replied(db, waiting):
            _end(db, person_id, 'stopped', 'replied', at)
    reader = reader or Reader(config, li, bool(config.get('linkedin_welcome_dry_run')))
    did = accepts(connect, reader, at)
    if did.get('pause'):
        return did
    with connect() as db:
        due = "SELECT * FROM linkedin_welcome_people WHERE state='waiting' AND step IN ({}) AND due_at<=? ORDER BY due_at,id LIMIT 1"
        day = here.replace(hour=0, minute=0, second=0, microsecond=0).astimezone(dt.timezone.utc).isoformat()  # the local date, as stored
        invited = db.execute("SELECT COUNT(*) FROM linkedin_welcome_steps WHERE step='invite' AND outcome IN ('sent','uncertain','dry-run') "
                             'AND at>=?', (day,)).fetchone()[0]
        row = db.execute(due.format("'invite','dm1','dm2'" if invited < s['cap'] else "'dm1','dm2'"), (at,)).fetchone()
        if row and row['step'] == 'invite' and connected_in_graph(db, row['slug']):
            _end(db, row['id'], 'stopped', 'already-connected', at)
            return {**did, 'stopped': row['id']}
    if not row:
        return did
    def still():
        """Right before the write, read again: still on, the same approval, source and account, that account's Can do
        things still on, Careful off, in hours, and this
        person still waiting at this step. Pause, Stop, an edit or Delete permanently during the reads before wins."""
        now = _at(now_iso()).astimezone(local_tz()) if current is None else here
        with connect() as db:
            fresh, person = settings(db), db.execute('SELECT state,step,source FROM linkedin_welcome_people WHERE id=?', (row['id'],)).fetchone()
            return not running(db, config) and fresh['approved'] == s['approved'] and fresh['source'] == s['source'] \
                and fresh['account'] == s['account'] and not abilities.refuse(config, li['id']) \
                and is_work_day(now) and in_hours(now) and person is not None and person['state'] == 'waiting' \
                and person['step'] == row['step'] and person['source'] == s['source']
    write = invite if row['step'] == 'invite' else message
    return {**did, **write(connect, reader, row, s, at, still)}


def _paused(connect, why, at):
    with connect() as db:
        pause(db, why, at)
    return {'pause': why}


def accepts(connect, reader, at):
    """Pending invites, checked for an accept with one read of the newest connections; ones past EXPIRE_DAYS end."""
    with connect() as db:
        rows = db.execute("SELECT * FROM linkedin_welcome_people WHERE state='waiting' AND step='accept' AND due_at<=?", (at,)).fetchall()
        old = {r['id'] for r in rows if _at(r['invited_at']) + dt.timedelta(days=EXPIRE_DAYS) <= _at(at)}
        for person_id in old:
            _end(db, person_id, 'expired', 'expired', at)
    rows = [r for r in rows if r['id'] not in old]
    if not rows:
        return {}
    code, out, err = reader('relationship', *[a for r in rows for a in ('--profile', r['slug'])])
    if code or out is None:
        why = trouble(code, out, err)
        return {} if why == 'busy' else _paused(connect, why or 'failed', at)
    seen = 0
    with connect() as db:
        for r in rows:
            got = out.get(r['slug']) or {}
            if got.get('connected'):
                when = dt.datetime.fromtimestamp(got['connected_at'] / 1000, dt.timezone.utc) if got.get('connected_at') else _at(at)
                _move(db, r['id'], 'dm1', max(_at(at), when + dt.timedelta(hours=DM1_HOURS)).isoformat(), at, accepted_at=when.isoformat())
                _log(db, r['id'], 'accept', 'connected', at)
                seen += 1
            else:
                _move(db, r['id'], 'accept', (_at(at) + dt.timedelta(minutes=CHECK_MINUTES)).isoformat(), at)
    return {'checked': len(rows), 'accepted': seen}


def _send_id(db, row):
    """welcome:<person>:<step>:<try>. A new try only follows a definite refusal (nothing went out) after a pause the
    owner ended; an unclear one never gets another."""
    tries = db.execute('SELECT COUNT(*) FROM linkedin_welcome_steps WHERE person_id=? AND step=?', (row['id'], row['step'])).fetchone()[0]
    return f"welcome:{row['token'] or row['id']}:{row['step']}:{tries}"


def _failed(connect, row, code, out, err, at):
    """A write that didn't go through. Nothing was written when the reader stopped before its write (no answer) or
    LinkedIn refused it: a reason about the browser or LinkedIn pauses the whole sequence and this person waits;
    anything else about this person stops them. An unclear one stops them, never sent again."""
    sent, why = (out or {}).get('sent'), trouble(code, out, err)
    if why == 'busy' and sent is None:
        return {'wait': 'busy'}
    if why and sent in (None, 'failed'):
        return _paused(connect, why, at)
    reason = ('not-found' if 'no linkedin profile' in err or 'no recipient' in err else 'unclear' if 'already attempted' in err else None) \
        if sent is None else 'refused' if sent == 'failed' else 'unclear'
    if reason is None:
        return _paused(connect, 'failed', at)  # the reader failed for another reason: the owner looks, nothing loops
    with connect() as db:
        _end(db, row['id'], 'stopped', reason, at)
    return {'stopped': row['id'], 'why': reason}


def invite(connect, reader, row, s, at, still=lambda: True):
    code, out, err = reader('invite', '--profile', row['slug'], '--json')
    preview = (out or {}).get('preview')
    if code or not preview:
        return _failed(connect, row, code, out, err, at)
    with connect() as db:
        stop = 'name' if not same_person(row['name'], preview.get('name')) else \
            'already-' + preview['relationship'] if preview.get('relationship') else None
        if stop:
            _end(db, row['id'], 'stopped', stop, at)
            return {'stopped': row['id'], 'why': stop}
        first = preview.get('first') or str(preview.get('name') or '').split(' ')[0]
        db.execute('UPDATE linkedin_welcome_people SET first_name=?,name=?,member=? WHERE id=?',
                   (first, preview.get('name') or row['name'], preview.get('member'), row['id']))
        send_id = _send_id(db, row)
    note = fill(s['texts']['invite'], first)
    if not still():
        return {'wait': 'changed'}
    code, out, err = reader('invite', '--profile', row['slug'], '--note', note, '--send-id', send_id, '--yes', '--json')
    sent = (out or {}).get('sent')
    with connect() as db:
        if sent:
            _log(db, row['id'], 'invite', sent, at, out.get('reason') or out.get('error'), note, s['approved'], send_id)
        if sent == 'dry-run':  # a preview only: the person stays at this step, looked at again tomorrow
            _move(db, row['id'], row['step'], (_at(at) + dt.timedelta(days=1)).isoformat(), at)
            return {'dry-run': row['id']}
        if sent in ('sent', 'uncertain'):
            # An unclear invite is never sent again: if it went, their accept still shows; if not, it expires.
            _move(db, row['id'], 'accept', (_at(at) + dt.timedelta(minutes=CHECK_MINUTES)).isoformat(), at, invited_at=at)
            why = trouble(code, out, err) if sent == 'uncertain' else None
            if why in PAUSES:  # e.g. a security check came with it: nothing more goes out until the owner looks
                pause(db, why, at)
            return {'invited': row['id'], 'outcome': sent}
        if sent == 'skipped':
            _end(db, row['id'], 'stopped', out.get('reason') or 'already-invited', at)
            return {'stopped': row['id'], 'why': out.get('reason')}
    return _failed(connect, row, code, out, err, at)


def theirs(p, m):
    """A message LinkedIn shows (the reader's sync) is this person writing since they were added: in the conversation
    the first message went into, or a one-to-one conversation from someone of their name."""
    started = int(_at(p['started_at']).timestamp() * 1000)
    return (isinstance(m, dict) and m.get('fromMe') is False and not m.get('group') and isinstance(m.get('at'), int)
            and m['at'] >= started and bool(p['conversation'] and m.get('conversation') == p['conversation'] or folded(m.get('from')) == folded(p['name'])))


def message(connect, reader, row, s, at, still=lambda: True):
    # what they wrote since they were added, read fresh on the account it sends from: a reply stops it, and a read
    # that doesn't complete means no message now
    code, out, err = reader('sync', '--since', str(int(_at(row['started_at']).timestamp() * 1000)), '--state', '{}')
    if code or not isinstance((out or {}).get('messages'), list):
        why = trouble(code, out, err)
        return _paused(connect, why, at) if why in PAUSES else {'wait': 'busy'}
    if any(theirs(row, m) for m in out['messages']):
        with connect() as db:
            _end(db, row['id'], 'stopped', 'replied', at)
        return {'stopped': row['id'], 'why': 'replied'}
    text = fill(s['texts'][row['step']], row['first_name'])
    with connect() as db:
        send_id = _send_id(db, row)
    target = ['--conversation', row['conversation']] if row['conversation'] else ['--profile', row['slug']]
    if not row['conversation']:  # the profile again: the one invited (pinned at the invite), or nothing goes
        code, out, err = reader('send', *target, '--text', text, '--json')
        preview = (out or {}).get('preview')
        if code or not preview:
            return _failed(connect, row, code, out, err, at)
        if not row['member'] or preview.get('recipientUrn') != row['member'] or not same_person(row['name'], preview.get('name')):
            with connect() as db:
                _end(db, row['id'], 'stopped', 'name', at)
            return {'stopped': row['id'], 'why': 'name'}
    if not still():
        return {'wait': 'changed'}
    code, out, err = reader('send', *target, '--text', text, '--send-id', send_id, '--yes', '--json')
    sent = (out or {}).get('sent')
    with connect() as db:
        if sent:
            _log(db, row['id'], row['step'], sent, at, out.get('error'), text, s['approved'], send_id)
        if sent == 'dry-run':  # a preview only: the person stays at this step, looked at again tomorrow
            _move(db, row['id'], row['step'], (_at(at) + dt.timedelta(days=1)).isoformat(), at)
            return {'dry-run': row['id']}
        if sent == 'sent':
            if row['step'] == 'dm2':
                db.execute("UPDATE linkedin_welcome_people SET state='done',why=NULL,updated_at=? WHERE id=?", (at, row['id']))
                _log(db, row['id'], 'end', 'done', at)
            else:
                _move(db, row['id'], 'dm2', (_at(at) + dt.timedelta(days=DM2_DAYS)).isoformat(), at,
                      conversation=out.get('conversationUrn') or row['conversation'])
            return {'sent': row['id'], 'step': row['step'], 'outcome': sent}
    return _failed(connect, row, code, out, err, at)


# ------------------------------------------------------------------ what the owner sees

def people(db, limit=100):
    """The people in it, newest first: name, step, state, next time, why stopped."""
    ensure(db)
    return [dict(r) for r in db.execute('SELECT id,slug,name,step,state,due_at,started_at,invited_at,accepted_at,why '
                                        'FROM linkedin_welcome_people ORDER BY started_at DESC,id DESC LIMIT ?', (limit,))]


def view(db, connections=()):
    """The card on the LinkedIn connection: the texts, cap and source, whether it runs and why not, who is in it.
    connections: [(id, name)] of the key connections that may add people (Read & edit)."""
    s = settings(db)
    return {'texts': s['texts'], 'cap': s['cap'], 'source': s['source'], 'revision': s['revision'],
            'approved': s['approved'] == s['revision'], 'state': s['state'], 'why': i18n.t(WHY[s['why']]) if s['why'] in WHY else None,
            'connections': [{'id': c, 'name': n} for c, n in connections], 'note_max': NOTE_MAX,
            'people': [{**p, 'why': i18n.t(WHY[p['why']]) if p['why'] in WHY else None} for p in people(db, 50)]}


def activity_lines(db, limit):
    """Activity: each invite and message it sent, or tried to, with how it went."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='linkedin_welcome_steps'").fetchone():
        return []
    out = []
    for r in db.execute("SELECT s.*,p.name FROM linkedin_welcome_steps s JOIN linkedin_welcome_people p ON p.id=s.person_id "
                        "WHERE s.step IN ('invite','dm1','dm2') ORDER BY s.at DESC,s.id DESC LIMIT ?", (limit,)):
        outcome, status = {'sent': ('done', i18n.t('Sent')), 'dry-run': ('done', i18n.t('Dry run')),
                           'skipped': ('refused', i18n.t(WHY.get(r['why'], 'Not needed'))), 'failed': ('failed', i18n.t('Failed'))}.get(
                               r['outcome'], ('failed', i18n.t('Unclear whether it went out')))
        what = i18n.t('LinkedIn invite to {}', r['name']) if r['step'] == 'invite' else i18n.t('LinkedIn message to {}', r['name'])
        out.append(activity_log._line('messages', f"welcome:{r['id']}", r['at'], what, outcome, status, where='LinkedIn',
                                      by=i18n.t('LinkedIn welcome, approved once'), detail=activity_log._clip(r['text'] or '', 160) or None))
    return out


activity_log.register('messages', activity_lines)
