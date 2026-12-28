"""LinkedIn sequences: steps the owner approves once, then runs by itself for each person added to it. Each sequence
has a name, an area, the LinkedIn account it sends from, its own limits and send hours, who may add people, and ordered
steps: a connection request (with an optional note) or a message, each with a condition (always, only if connected,
only if not connected) and a timing (right away, or minutes, hours or days after the step before or after they
accept). The LinkedIn welcome (machine/people/linkedin_welcome.py) is one of them: the preset "Welcome new sign-ups".

Nothing is written by a model here: each step sends one of the owner's approved texts with only {first_name}, {name},
{company} and {personal_line} filled in. A person whose text would miss one of them is stopped with that reason, never
sent a broken text. The personal line is one line about one person, given by whoever adds them (the owner, or a key or
connected AI the owner let add people) and sent without an approval of its own, as Approve says. It is outside text:
checked when it comes in (clean_line), put into that person's texts once and never read as a placeholder or anything
else. People shows it with the message it makes; the owner can change it until it went, which is no new revision.
A sequence runs only while the owner's approval holds for exactly these steps and sources (`revision` == `approved`;
a change pauses it until approved again), its flag is on ("linkedin_sequences", or "linkedin_welcome" for the welcome),
the security level isn't Careful, the LinkedIn connection may do things, and it is within its send hours. One write per
pass of the worker, through the reader (integrations/linkedin_inbox.py) that logs each write before it happens, never
sends a send id twice, and shares the browser lease with Inbox replies and reactions (busy: next pass).

Pacing: a sequence starts at most `cap` new people a day and `hourly` an hour, spread evenly over its send hours with a
little jitter; across all sequences on an account (and the owner's Inbox sends, counted, never held), invites and
messages each have their own daily and hourly limit (linkedin_limits), spread over the owner's work hours. A send over
a limit waits for the next window: never dropped, never an error.

Every person ends: done after the last step; stopped on any message from them, when the profile's name doesn't match
the name given, when they were already invited, on a refused or unclear write, on Stop, or a missing template value;
expired when they don't accept an invite within EXPIRE_DAYS. A signed-out browser, a security check, LinkedIn's limit or
a full working day of failures pauses the whole sequence with its reason, and most of those end by themselves
(machine/people/linkedin_trouble.py); the owner gets a to-do about it (machine/app/sequence_stops.py). Each step is a row in linkedin_welcome_steps (who, when, which approved
revision, the exact text, the outcome): the lasting record, and the Activity lines. The people and step tables keep
the welcome's names; the welcome's own settings table became the first row of linkedin_sequences.

LINKEDIN_INBOX_DRY_RUN (config "linkedin_welcome_dry_run": true) runs everything but the writes."""
from __future__ import annotations

import csv
import datetime as dt
import hashlib
import io
import itertools
import json
import os
import re
import secrets
import subprocess
import sys
import unicodedata
from bisect import bisect_left, insort
from heapq import heappop, heappush
from pathlib import Path

from machine import abilities, services
from machine.runs import activity_log
from machine.people import crm, linkedin_check, linkedin_trouble
from machine.sources import enrichment
from machine import grant_history
from machine.graph import core as graph
import i18n
import timeutil
from machine import feature_flags, reader_browser
from machine.config import LOG
from machine.owner_error import OwnerError
from machine.people.linkedin_trouble import PAUSES
from machine import table_names
from timeutil import in_hours, is_work_day, local_tz, now as now_iso

READER = Path(__file__).resolve().parent / 'integrations' / 'linkedin_inbox.py'
EXPIRE_DAYS, CAP, HOURLY = 21, 20, 5
PASS_SECONDS = 120
SCAN_PAGES, SCAN_OVERLAP_MS = 6, 3600000  # reads for an answer before a message, and how far before the sync's last whole scan
SEND_ORDER = 'due_at,id'
CHECK_MINUTES = 30   # how often pending invites are checked for an accept
EXPIRE_LOOKS = 3     # profiles looked at before they expire, per check
NOTE_MAX = 200       # the reader's limit on an invite note
TEXT_MAX = 2000
VARS = ('first_name', 'name', 'company', 'personal_line')
LINE_MAX = 300       # a personal line, one or two sentences
# a link in a personal line: a scheme, www., an email address, or a domain or address with something after it. A name that
# only looks like a domain (Booking.com) is a word
LINK = re.compile(r'\w://|\bwww\.|\b(?:mailto|tel):|\S@[\w-]+\.\w|(?:[\w-]+\.[^\W\d_]{2,}|\d{1,3}(?:\.\d{1,3}){3})(?:/|[?#:]\w)', re.I)
LINE_ROOM = 20       # an invite note leaves at least this much for one
# A placeholder typed without its braces would go out as that word. name and company are words of their own: not told apart.
BARE = re.compile(r'(?<!\w)(' + '|'.join(v for v in VARS if '_' in v) + r')(?!\w)', re.I)
LONG = {'first_name': 'Maximiliana', 'name': 'Maximiliana Oppenheimer-Llewellyn', 'company': 'Northwind Consolidated',
        'personal_line': 'x' * LINE_ROOM}
UNITS = {'minutes': 1, 'hours': 60, 'days': 1440}
# Account-wide limits (linkedin_limits), conservative by default: LinkedIn is strictest with invites
LIMITS = {'invites_day': 20, 'invites_hour': 5, 'messages_day': 50, 'messages_hour': 10}
LIMIT_MAX = {'invites_day': 100, 'invites_hour': 20, 'messages_day': 150, 'messages_hour': 30}
SENT = "('sent','uncertain','dry-run')"  # outcomes that count as a send (a dry run too, as the welcome counted it)
SCHEMA = '''
CREATE TABLE IF NOT EXISTS linkedin_sequences(id INTEGER PRIMARY KEY,name TEXT NOT NULL,area TEXT NOT NULL,preset TEXT,steps TEXT NOT NULL,
  cap INTEGER NOT NULL,hourly INTEGER NOT NULL,hours TEXT,sources TEXT NOT NULL,account TEXT,revision INTEGER NOT NULL,approved INTEGER,
  state TEXT NOT NULL,why TEXT,created_at TEXT NOT NULL,updated_at TEXT NOT NULL,trouble TEXT);
CREATE TABLE IF NOT EXISTS linkedin_limits(account TEXT PRIMARY KEY,limits TEXT NOT NULL,updated_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS linkedin_welcome_people(id INTEGER PRIMARY KEY,sequence INTEGER NOT NULL DEFAULT 1,slug TEXT NOT NULL,name TEXT NOT NULL,
  first_name TEXT,company TEXT,source TEXT,step TEXT NOT NULL,invited_step TEXT,state TEXT NOT NULL,due_at TEXT NOT NULL,started_at TEXT NOT NULL,
  invited_at TEXT,accepted_at TEXT,conversation TEXT,member TEXT,token TEXT,why TEXT,updated_at TEXT NOT NULL,personal_line TEXT,failures INTEGER,
  send_id TEXT,UNIQUE(sequence,slug));
CREATE TABLE IF NOT EXISTS linkedin_welcome_steps(id INTEGER PRIMARY KEY,person_id INTEGER NOT NULL,step TEXT NOT NULL,at TEXT NOT NULL,
  outcome TEXT NOT NULL,why TEXT,text TEXT,revision INTEGER,send_id TEXT,kind TEXT)'''
PEOPLE_COLUMNS = ('id,slug,name,first_name,source,step,state,due_at,started_at,invited_at,accepted_at,conversation,member,token,why,'
                  'updated_at')
# Why a person stopped or the sequence paused, as the dashboard says it
WHY = {'replied': 'They wrote back', 'name': 'The LinkedIn profile has another name', 'not-found': 'No LinkedIn profile at that link',
       'double': 'In this sequence already, with another link', 'already-connected': 'Already connected', 'already-invited': 'Already invited', 'refused': 'LinkedIn refused it',
       'unreachable': 'Couldn’t be reached, 2 tries', 'gone': 'Its LinkedIn account is no longer connected',
       'unclear': 'Unclear whether it went out', 'expired': 'Didn’t accept within 21 days', 'stopped': 'Sequence stopped',
       'signed-out': 'LinkedIn is signed out in your Machine’s browser', 'security-check': 'LinkedIn asked for a security check',
       'limit': 'LinkedIn’s invite limit was reached', 'failed': 'LinkedIn couldn’t be reached', 'changed': 'Texts or timing changed',
       'off': '“Send messages you approve” is off for LinkedIn', 'source': 'Added through a key that isn’t approved',
       'restored': 'Restored from a backup: sends after it aren’t known here', 'owner': 'Stopped by you',
       'missing-first_name': 'No first name known', 'missing-name': 'No name known', 'missing-company': 'No company known',
       'missing-personal_line': 'No personal line', 'note-long': 'The invite note is too long with their personal line'}
LINE_STOPS = ('missing-personal_line', 'note-long')  # a new line lets them go on (set_line)
# Short forms people go by that aren't the start of their full name (Alex for Alexander, Rod for Rodney pass by themselves):
# short -> full names, folded
NICKNAMES = {'bob': ('robert',), 'bobby': ('robert',), 'bill': ('william',), 'billy': ('william',), 'jim': ('james',), 'jimmy': ('james',),
             'dick': ('richard',), 'rick': ('richard', 'frederick', 'eric'), 'peggy': ('margaret',), 'maggie': ('margaret',),
             'meg': ('margaret',), 'liz': ('elizabeth',), 'beth': ('elizabeth',), 'betty': ('elizabeth',), 'kate': ('katherine', 'catherine', 'kathryn'),
             'katie': ('katherine', 'catherine', 'kathryn'), 'tony': ('anthony', 'antonio', 'antoine'), 'ted': ('edward', 'theodore'),
             'ned': ('edward',), 'jack': ('john',), 'sasha': ('alexander', 'alexandra', 'aleksandr', 'aleksandra'), 'hans': ('johannes',),
             'nick': ('nicholas', 'nicolas', 'nikolaus'), 'joe': ('joseph',), 'dave': ('david',), 'steve': ('stephen',), 'andy': ('andrew',),
             'jenny': ('jennifer',), 'becky': ('rebecca',), 'chuck': ('charles',), 'hank': ('henry',), 'harry': ('henry',),
             'molly': ('mary',), 'sally': ('sarah',), 'wim': ('willem',), 'sandy': ('alexandra', 'sandra')}


def _step_def(kind, text='', when='always', after=0, unit='minutes', start='previous', key=None):
    return {'key': key or secrets.token_hex(3), 'type': kind, 'when': when, 'after': after, 'unit': unit, 'from': start, 'text': text}


def preset_steps(preset, texts=None):
    """The steps a new sequence starts with. welcome keeps the keys its people and send ids always had."""
    t = texts or {}
    if preset == 'welcome':
        return [_step_def('invite', t.get('invite', ''), key='invite'),
                _step_def('message', t.get('dm1', ''), after=2, unit='hours', start='accept', key='dm1'),
                _step_def('message', t.get('dm2', ''), after=3, unit='days', key='dm2')]
    if preset == 'connect':
        return [_step_def('message', when='connected'), _step_def('invite', when='not-connected'),
                _step_def('message', start='accept')]
    return [_step_def('message'), _step_def('message')]


PRESETS = {'existing': 'Message existing connections (2 messages)', 'connect': 'Connect or message, thank on accept',
           'welcome': 'Welcome new sign-ups'}


def _has(db, table):
    return db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone() is not None


def ensure(db):
    """The tables, and the welcome's own (before sequences) moved in once: its settings become the first sequence,
    its people that sequence's, and each sent step gets its kind (invite or message)."""
    old_people = _has(db, 'linkedin_welcome_people') and 'sequence' not in {r[1] for r in db.execute('PRAGMA table_info(linkedin_welcome_people)')}
    if old_people:
        db.execute('ALTER TABLE linkedin_welcome_people RENAME TO linkedin_welcome_people_before')
    old_steps = _has(db, 'linkedin_welcome_steps') and 'kind' not in {r[1] for r in db.execute('PRAGMA table_info(linkedin_welcome_steps)')}
    for statement in SCHEMA.split(';'):
        if statement.strip():
            db.execute(statement)
    if old_people:
        db.execute(f'INSERT INTO linkedin_welcome_people({PEOPLE_COLUMNS},sequence) SELECT {PEOPLE_COLUMNS},1 FROM linkedin_welcome_people_before')
        db.execute('DROP TABLE linkedin_welcome_people_before')
    if old_steps:
        db.execute('ALTER TABLE linkedin_welcome_steps ADD COLUMN kind TEXT')
        db.execute("UPDATE linkedin_welcome_steps SET kind=CASE step WHEN 'invite' THEN 'invite' ELSE 'message' END WHERE step IN ('invite','dm1','dm2')")
    if 'personal_line' not in {r[1] for r in db.execute('PRAGMA table_info(linkedin_welcome_people)')}:
        db.execute('ALTER TABLE linkedin_welcome_people ADD COLUMN personal_line TEXT')
    if 'failures' not in {r[1] for r in db.execute('PRAGMA table_info(linkedin_welcome_people)')}:  # unknown failures at their step (_on_person)
        db.execute('ALTER TABLE linkedin_welcome_people ADD COLUMN failures INTEGER')
    if 'send_id' not in {r[1] for r in db.execute('PRAGMA table_info(linkedin_welcome_people)')}:  # the write it is at (_writing)
        db.execute('ALTER TABLE linkedin_welcome_people ADD COLUMN send_id TEXT')
    if 'trouble' not in {r[1] for r in db.execute('PRAGMA table_info(linkedin_sequences)')}:
        db.execute('ALTER TABLE linkedin_sequences ADD COLUMN trouble TEXT')
    db.execute('CREATE INDEX IF NOT EXISTS linkedin_welcome_due ON linkedin_welcome_people(state,due_at)')
    if _has(db, 'linkedin_welcome'):
        _move_welcome(db)


def _move_welcome(db):
    r = db.execute('SELECT * FROM linkedin_welcome WHERE id=1').fetchone()
    if r and not db.execute('SELECT 1 FROM linkedin_sequences WHERE id=1').fetchone():
        texts = json.loads(r['texts'])
        db.execute('INSERT INTO linkedin_sequences(id,name,area,preset,steps,cap,hourly,hours,sources,account,revision,approved,state,why,'
                   "created_at,updated_at) VALUES(1,'LinkedIn welcome','work','welcome',?,?,?,NULL,?,?,?,?,?,?,?,?)",
                   (json.dumps(preset_steps('welcome', texts), ensure_ascii=False), r['cap'], HOURLY,
                    json.dumps([r['source']] if r['source'] else []), r['account'], r['revision'], r['approved'], r['state'], r['why'],
                    r['updated_at'], r['updated_at']))
        if r['account'] and r['cap'] > LIMITS['invites_day']:  # its cap stays allowed: the account's invite limit follows it
            db.execute('INSERT OR IGNORE INTO linkedin_limits(account,limits,updated_at) VALUES(?,?,?)',
                       (r['account'], json.dumps({**LIMITS, 'invites_day': r['cap']}), r['updated_at']))
    db.execute('DROP TABLE linkedin_welcome')


def _at(value):
    return dt.datetime.fromisoformat(str(value))


def _utc(value):
    return value.astimezone(dt.timezone.utc).isoformat()


# ------------------------------------------------------------------ sequences

def _row(r):
    return {'id': r['id'], 'name': r['name'], 'area': r['area'], 'preset': r['preset'], 'steps': json.loads(r['steps']), 'cap': r['cap'],
            'hourly': r['hourly'], 'hours': json.loads(r['hours']) if r['hours'] else None, 'sources': json.loads(r['sources']),
            'account': r['account'], 'revision': r['revision'], 'approved': r['approved'], 'state': r['state'], 'why': r['why'],
            'trouble': json.loads(r['trouble']) if r['trouble'] else None}


def sequences(db):
    if not _has(db, 'linkedin_sequences'):
        return []
    return [_row(r) for r in db.execute('SELECT * FROM linkedin_sequences ORDER BY id')]


def known(db, connection):
    """The sequences a connected AI may know of: in its area, or the owner picked it to add people to them."""
    return [s for s in sequences(db) if connection['area'] in ('both', s['area']) or connection['id'] in s['sources']]


def get(db, sid):
    if not _has(db, 'linkedin_sequences'):
        return None
    r = db.execute('SELECT * FROM linkedin_sequences WHERE id=?', (sid,)).fetchone()
    return _row(r) if r else None


def _new_id(db):
    """Never the number of a deleted sequence: its people stay as the record of what went out, and would be the new one's."""
    return db.execute('SELECT 1+MAX((SELECT COALESCE(MAX(id),0) FROM linkedin_sequences),'
                      '(SELECT COALESCE(MAX(sequence),0) FROM linkedin_welcome_people))').fetchone()[0]


def _put(db, s, at, by):
    if s.get('id') is None:
        s['id'] = _new_id(db)
    db.execute('INSERT OR REPLACE INTO linkedin_sequences(id,name,area,preset,steps,cap,hourly,hours,sources,account,revision,approved,state,'
               'why,trouble,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,COALESCE((SELECT created_at FROM linkedin_sequences WHERE id=?),?),?)',
               (s.get('id'), s['name'], s['area'], s.get('preset'), json.dumps(s['steps'], ensure_ascii=False, sort_keys=True), s['cap'],
                s['hourly'], json.dumps(s['hours']) if s.get('hours') else None, json.dumps(s['sources']), s.get('account'), s['revision'],
                s.get('approved'), s['state'], s.get('why'), json.dumps(s['trouble']) if s.get('trouble') else None, s.get('id'), at, at))
    grant_history.note(db, 'linkedin_sequences', by, s.get('why') or '')  # a standing approval: on or off, and the hash of what was approved
    return s


def create(db, name, preset='existing', area='work', at=None, by='owner', texts=None, cap=CAP, sources=(), account=None):
    """A new sequence from a preset, off until approved, its limits within the account's."""
    ensure(db)
    s = {'id': None, 'name': ' '.join(str(name or '').split())[:80] or i18n.t(PRESETS.get(preset, PRESETS['existing'])), 'area': area,
         'preset': preset if preset in PRESETS else 'existing', 'steps': preset_steps(preset, texts), 'cap': cap, 'hourly': HOURLY,
         'hours': None, 'sources': sorted(sources), 'account': account, 'revision': 1, 'approved': None, 'state': 'off', 'why': None}
    if account:
        day, hour = allowed(s, limits(db, account))
        s.update(cap=min(s['cap'], day), hourly=min(s['hourly'], hour))
    return _put(db, s, at or now_iso(), by)


def _pair(x, y):
    """Whether two stored steps are one Message or invite: a message if connected, then right away the same text as an
    invite if not. Only one of the two ever goes to a person (advance skips the other)."""
    return (y is not None and x['type'] == 'message' and x['when'] == 'connected' and y['type'] == 'invite' and y['when'] == 'not-connected'
            and y['text'] == x['text'] and y['after'] == 0 and y['from'] == 'previous')


def joined(steps):
    """The steps as the editor shows them: each pair (_pair) as one step of type 'either', its invite's key in 'pair'.
    Storage, people and send ids keep the two steps, so showing them joined changes nothing for anyone."""
    out, i = [], 0
    while i < len(steps):
        x, y = steps[i], steps[i + 1] if i + 1 < len(steps) else None
        out.append({**x, 'type': 'either', 'when': 'always', 'pair': y['key']} if _pair(x, y) else x)
        i += 2 if _pair(x, y) else 1
    return out


def shown_at(steps, i):
    """The editor's index of stored step i."""
    return len(joined(steps[:i + 1])) - 1


def clean_steps(raw, before=()):
    """The steps as the owner sent them, checked for shape: keys kept for steps that had one, new ones made. A Message
    or invite ('either') is stored as its two steps (joined), with the keys they had."""
    if not isinstance(raw, list) or not 1 <= len(raw) <= 10:
        raise OwnerError('A sequence has 1 to 10 steps.')
    known, out = {s['key']: s for s in before}, []
    for i, r in enumerate(raw):
        either = isinstance(r, dict) and r.get('type') == 'either'
        if either:
            r = {**r, 'type': 'message', 'when': 'connected'}
        if not isinstance(r, dict) or r.get('type') not in ('invite', 'message') or r.get('when', 'always') not in ('always', 'connected', 'not-connected') \
                or r.get('unit', 'minutes') not in UNITS or r.get('from', 'previous') not in ('previous', 'accept'):
            raise OwnerError('Each step needs a type, a condition and a timing.')
        after = r.get('after', 0)
        if not isinstance(after, int) or isinstance(after, bool) or not 0 <= after <= 999:
            raise OwnerError('A wait is 0 to 999.', field=f'step:{i}:after')
        text = str(r.get('text') or '').strip()
        if len(text) > TEXT_MAX:
            raise OwnerError('Keep each message under 2000 characters.', field=f'step:{i}:text')
        key = r.get('key') if r.get('key') in known else None
        if not either and r['type'] == 'invite' and r.get('pair') in known:  # a Message or invite made an Invite: its invite half goes on, with who waits for an accept
            key = r['pair']
        out.append(_step_def(r['type'], text, r.get('when', 'always'), after, r.get('unit', 'minutes'), r.get('from', 'previous'), key))
        if either:
            pair = known.get(r.get('pair'))
            out.append(_step_def('invite', text, 'not-connected', 0, pair['unit'] if pair else 'minutes', 'previous', pair and pair['key']))
    if len(out) > 10:
        raise OwnerError('A sequence has 1 to 10 steps.')
    return out


def clean_hours(raw):
    """Send hours: None for the owner's work hours, else {days, start, end} checked as timeutil checks work hours."""
    if raw in (None, {}):
        return None
    try:
        checked = timeutil.work_hours({**(raw if isinstance(raw, dict) else {'days': 'x'}), 'morning': '08:00'})
    except ValueError as error:
        raise OwnerError(str(error), field='day' if 'day' in str(error) else 'start') from None
    return {k: checked[k] for k in ('days', 'start', 'end')}


def save(db, sid, changes, at=None, by='owner', check=True):
    """The owner changed a sequence. A change to its steps or sources is a new revision, paused until approved again
    when it ran; its name, area, limits and send hours apply as they are."""
    s = get(db, sid)
    if not s:
        raise OwnerError('That sequence is gone.')
    new = dict(s)
    if 'steps' in changes:
        new['steps'] = clean_steps(changes['steps'], s['steps'])
    if 'sources' in changes:
        new['sources'] = sorted({str(x) for x in changes['sources'] or () if x})
    if 'hours' in changes:
        new['hours'] = clean_hours(changes['hours'])
    if 'name' in changes:
        new['name'] = ' '.join(str(changes['name'] or '').split())[:80] or s['name']
    if changes.get('area') in ('work', 'personal'):
        new['area'] = changes['area']
    lim = limits(db, s['account'])
    for k in ('cap', 'hourly'):
        if k in changes:
            v = changes[k]
            if not isinstance(v, int) or isinstance(v, bool) or v < 1:
                raise OwnerError('A limit is a whole number from 1.', field=k)
            new[k] = v
    if check and ('cap' in changes or 'hourly' in changes):
        top_day, top_hour = allowed(new, lim)
        if new['cap'] > top_day:
            raise OwnerError(i18n.t('The account allows at most {} a day. Raise it with Limits on the LinkedIn card.', top_day), field='cap')
        if new['hourly'] > top_hour:
            raise OwnerError(i18n.t('The account allows at most {} an hour. Raise it with Limits on the LinkedIn card.', top_hour), field='hourly')
    if new == s:
        return s
    if [_strip(x) for x in new['steps']] != [_strip(x) for x in s['steps']] or new['sources'] != s['sources']:
        new['revision'] = s['revision'] + 1
        if s['state'] == 'on':
            new.update(state='paused', why='changed', trouble=None)
    _put(db, new, at or now_iso(), by)
    return new


def _strip(step):
    return {k: v for k, v in step.items() if k != 'key'}


def allowed(s, lim):
    """The most a sequence may start a day and an hour: never more than the account allows for the kinds it sends."""
    kinds = {x['type'] for x in s['steps']} or {'message'}
    return min(lim[k + 's_day'] for k in kinds), min(lim[k + 's_hour'] for k in kinds)


def approved_hash(s):
    """What the owner approved, as a hash: the steps and sources. None while the stored ones aren't approved."""
    if s['approved'] is None or s['approved'] != s['revision']:
        return None
    return hashlib.sha256(json.dumps([[_strip(x) for x in s['steps']], s['sources']], sort_keys=True).encode()).hexdigest()


def variables(text):
    return re.findall(r'\{([^{}]*)\}', str(text))


def fill(text, person):
    """The text with its placeholders filled in, and the first one it misses (or None). Each is filled once: what a
    value says is never read as a placeholder, and one with a brace in it counts as missing."""
    values = {var: ' '.join(str((person or {}).get(var) or '').split()) for var in variables(text)}
    missing = next((var for var, v in values.items() if not v or '{' in v or '}' in v), None)
    if missing is not None:
        return None, missing
    out = re.sub(r'\{([^{}]*)\}', lambda m: values[m[1]], str(text))
    return '\n'.join(' '.join(line.split()) for line in out.strip().split('\n')), None


def size(text):
    """A note's length as LinkedIn counts it: an emoji is two."""
    return len(text.encode('utf-16-le')) // 2


def clean_line(raw):
    """A personal line as it may go out, or None without one: one line of plain text, no placeholder or link in it, at most
    LINE_MAX characters. It is put in a message as it is, so anything else is refused where it comes in."""
    line = raw.strip() if isinstance(raw, str) else raw
    if not line and not isinstance(line, (bool, int, float)):
        return None
    plain = isinstance(line, str) and not line.startswith('-') and not re.search(r'</?[a-z!][^<>]*>', line, re.I) and not any(
        unicodedata.category(c) in ('Cc', 'Cs', 'Zl', 'Zp') or '\u202a' <= c <= '\u202e' or '\u2066' <= c <= '\u2069' for c in line)
    if not plain:
        raise OwnerError('A personal line is one line of plain text, and doesn’t start with a dash.', field='line')
    if '{' in line or '}' in line or '_FN_' in line or BARE.search(line):
        raise OwnerError('A personal line can’t have placeholders in it.', field='line')
    if LINK.search(unicodedata.normalize('NFKC', line)):
        raise OwnerError('A personal line can’t have a link in it.', field='line')
    line = ' '.join(line.split())
    if size(line) > LINE_MAX:
        raise OwnerError(i18n.t('A personal line is at most {} characters. This one has {}.', LINE_MAX, size(line)), field='line')
    return line


def uses_line(steps):
    return any('personal_line' in variables(x['text']) for x in steps)


def invited(s, row):
    """The key of the invite step someone waiting for an accept was sent."""
    return row['invited_step'] or next((x['key'] for x in s['steps'] if x['type'] == 'invite'), None)


def ahead(s, row):
    """The steps this person may still get, the one they are at first."""
    i = _index(s, row['step'])
    if row['step'] == 'accept':
        sent = _index(s, invited(s, row))
        i = None if sent is None else sent + 1
    return [] if i is None else s['steps'][i:]


def _needs_line(s, row):
    return not row['personal_line'] and uses_line(ahead(s, row))


def _approved_source(s, row):
    return row['source'] == 'owner' or row['source'] in s['sources']


def _given(person):
    """What is known about someone for their texts; their first name from their name until LinkedIn shows it."""
    got = {k: ' '.join(str(dict(person).get(k) or '').split()) for k in VARS}
    return {**got, 'first_name': got['first_name'] or got['name'].split(' ')[0]}


def _fit(steps, person, line):
    """Refuse a line that makes an invite note longer than LinkedIn allows: said now, not when it is due."""
    known = {k: v or LONG[k] for k, v in _given(person).items()}
    for x in steps:
        if x['type'] == 'invite' and 'personal_line' in variables(x['text']):
            over = size(fill(x['text'], {**known, 'personal_line': line})[0]) - NOTE_MAX
            if over > 0:
                raise OwnerError(i18n.t('This personal line is too long for the invite note: at most {} characters. It has {}.',
                                        max(size(line) - over, 0), size(line)), field='line')


def problem(s):
    """Why this sequence's steps can't be approved, as an OwnerError with the field it is about, or None."""
    steps = s['steps']
    if not steps:
        return OwnerError('Add a step first.')
    for i, x in enumerate(steps):
        text, at = x['text'], f'step:{shown_at(steps, i)}:'
        if x['type'] == 'message' and not text:
            return OwnerError('Write every message first.', field=at + 'text')
        rest = re.sub('|'.join(r'\{' + v + r'\}' for v in VARS), ' ', text)  # what goes out as it is written
        bare = BARE.search(rest)
        if bare and bare[1].lower() in VARS and '{' not in rest and '}' not in rest:
            return OwnerError(i18n.t('Type {} with the curly braces. Without them, that word goes out as it is.', '{' + bare[1].lower() + '}'), field=at + 'text')
        if bare or '{' in rest or '}' in rest or '_FN_' in rest:  # another tool's placeholder, or half of one, would go out as is
            return OwnerError(i18n.t('Use only {} in the texts.', ', '.join('{' + v + '}' for v in VARS)), field=at + 'text')
        if x['type'] == 'invite' and 'personal_line' in variables(text) and len(fill(text, LONG)[0]) > NOTE_MAX:
            return OwnerError('The invite note leaves too little room for a personal line. Make it shorter.', field=at + 'text')
        if x['type'] == 'invite' and text and len(fill(text, LONG)[0]) > NOTE_MAX:
            return OwnerError('The invite note is longer than LinkedIn allows (200 characters).', field=at + 'text')
        if x['type'] == 'invite' and x['when'] == 'connected' or x['type'] == 'message' and x['when'] == 'not-connected':
            return OwnerError('An invite goes only to people not connected, a message only to connections.', field=at + 'when')
        if x['from'] == 'accept' and not any(y['type'] == 'invite' for y in steps[:i]):
            return OwnerError('A step after they accept needs an invite before it.', field=at + 'from')
    return None


def approve(db, sid, revision, at=None, by='owner', account=None):
    """Approve and turn on exactly the revision the owner saw, sending from this LinkedIn account (its id; None keeps
    the one approved before). A hash of what was approved goes with the answer."""
    s = get(db, sid)
    if not s or revision != s['revision']:
        raise OwnerError('These texts changed since you looked. Check them again.')
    why = problem(s)
    if why:
        raise why
    s.update(approved=s['revision'], state='on', why=None, trouble=None, account=account or s['account'])
    _put(db, s, at or now_iso(), by)
    return approved_hash(s)


PAUSED_ITSELF = (*PAUSES, 'off')


def _alone(db):
    """Nobody else changes a sequence between reading it here and writing it."""
    if not db.in_transaction:
        db.execute('BEGIN IMMEDIATE')


def pause(db, sid, why=None, at=None, by='system', trouble=None):
    """why: it stopped by itself. The owner's own Pause has none, and replaces one that did: only they resume it."""
    _alone(db)
    s, at = get(db, sid), at or now_iso()
    if s and (s['state'] == 'on' or by == 'owner' and s['state'] == 'paused' and s['why'] in PAUSED_ITSELF):
        s.update(state='paused', why=why, trouble=trouble)
        _put(db, s, at, by)
        if why == 'security-check':  # nothing else of this account goes out either (step)
            linkedin_check.met(db, s['account'], at)


def resume(db, sid, at=None, by='owner'):
    """Back on after a pause, when the approval still holds for what is stored now. After a security check, the owner's Resume
    says it is finished."""
    _alone(db)
    s, at = get(db, sid), at or now_iso()
    if s and s['state'] == 'paused' and s['approved'] == s['revision']:
        if by == 'owner' and s['why'] == 'security-check':
            linkedin_check.finished(db, s['account'], at)
        s.update(state='on', why=None, trouble=None)
        _put(db, s, at, by)
    return bool(s) and s['state'] == 'on'


def resume_all(db, account, why, at=None):
    """The owner's Resume on a to-do about sequences that stopped: every one of this account that paused for this reason."""
    return [s['id'] for s in sequences(db) if s['account'] == account and s['why'] == why and s['state'] == 'paused' and resume(db, s['id'], at)]


def keep_trouble(db, sid, trouble):
    """How its reads go, beside its settings: no change of the sequence, so its approval and history stay as they are."""
    db.execute('UPDATE linkedin_sequences SET trouble=? WHERE id=?', (json.dumps(trouble) if trouble else None, sid))


def stop(db, sid, at=None, by='owner'):
    """Off, and everyone still in it stops: nothing more goes to them."""
    at = at or now_iso()
    s = get(db, sid)
    if not s:
        return
    s.update(state='off', why=None, trouble=None)
    _put(db, s, at, by)
    for r in db.execute("SELECT id FROM linkedin_welcome_people WHERE sequence=? AND state='waiting'", (sid,)).fetchall():
        _end(db, r['id'], 'stopped', 'stopped', at)


def delete(db, sid, by='owner'):
    """Gone with its people. Their sent steps stay as the record of what went out (Activity) until Delete permanently."""
    stop(db, sid, by=by)
    db.execute('DELETE FROM linkedin_sequences WHERE id=?', (sid,))
    grant_history.note(db, 'linkedin_sequences', by)


def withdraw(db, at=None):
    """A restore: what the owner changed, stopped or sent after the snapshot isn't known here. Every approval goes, so
    only Approve starts a sequence again (never Resume), and everyone still waiting stops. True when it changed."""
    ensure(db)  # also withdraw approvals from a backup with the legacy welcome table
    at, changed = at or now_iso(), False
    for s in sequences(db):
        waiting = [r['id'] for r in db.execute("SELECT id FROM linkedin_welcome_people WHERE sequence=? AND state='waiting'", (s['id'],))]
        if s['approved'] is None and not waiting:
            continue
        s.update(approved=None, trouble=None, why='restored' if s['state'] != 'off' else None, state='paused' if s['state'] != 'off' else 'off')
        _put(db, s, at, 'system')
        for person_id in waiting:
            _end(db, person_id, 'stopped', 'restored', at)
        changed = True
    return changed


def flag_on(s, config):
    return feature_flags.linkedin_welcome_on(config) if s['preset'] == 'welcome' else feature_flags.on(config, 'linkedin_sequences')


def running(db, s, config):
    """Why this sequence doesn't run now (a code), or None."""
    if not flag_on(s, config):
        return 'flag'
    if s['state'] != 'on' or s['approved'] != s['revision']:
        return s['why'] or s['state']
    from machine.people import follow_ups
    if follow_ups.careful(db):
        return 'careful'
    return None


# ------------------------------------------------------------------ account-wide limits

def limits(db, account):
    r = db.execute('SELECT limits FROM linkedin_limits WHERE account=?', (account,)).fetchone() if account and _has(db, 'linkedin_limits') else None
    stored = json.loads(r['limits']) if r else {}
    return {k: int(stored.get(k, v)) for k, v in LIMITS.items()}


def save_limits(db, account, values, at=None):
    """The account-wide limits; a sequence above one comes down to it (a sequence never exceeds its account)."""
    new = {}
    for k, most in LIMIT_MAX.items():
        v = values.get(k, LIMITS[k])
        if not isinstance(v, int) or isinstance(v, bool) or not 1 <= v <= most:
            raise OwnerError(i18n.t('Each limit is 1 to {}.', most))
        new[k] = v
    if new['invites_hour'] > new['invites_day'] or new['messages_hour'] > new['messages_day']:
        raise OwnerError('An hourly limit can’t be more than the daily one.')
    ensure(db)
    at = at or now_iso()
    db.execute('INSERT OR REPLACE INTO linkedin_limits(account,limits,updated_at) VALUES(?,?,?)', (account, json.dumps(new), at))
    for s in sequences(db):
        if s['account'] in (account, None):
            day, hour = allowed(s, new)
            if s['cap'] > day or s['hourly'] > hour:
                db.execute('UPDATE linkedin_sequences SET cap=?,hourly=? WHERE id=?', (min(s['cap'], day), min(s['hourly'], hour), s['id']))
    grant_history.note(db, 'linkedin_sequences', 'owner', 'limits')  # limits only: no approval changes, so it records nothing
    return new


# ------------------------------------------------------------------ send hours and pacing

def hours_of(s):
    return s.get('hours') or timeutil.WORK_HOURS


def in_window(hours, local):
    return is_work_day(local, hours) and in_hours(local, hours)


def window_minutes(hours):
    (h1, m1), (h2, m2) = timeutil.hour_minute(hours['start']), timeutil.hour_minute(hours['end'])
    return ((h2 * 60 + m2) - (h1 * 60 + m1)) % 1440 or 1440


def next_open(hours, local):
    """`local` when it's within these hours, else when they next start."""
    if in_window(hours, local):
        return local
    h, m = timeutil.hour_minute(hours['start'])
    for days in range(8):
        start = (local + dt.timedelta(days=days)).replace(hour=h, minute=m, second=0, microsecond=0)
        if start > local and in_window(hours, start):
            return start
    return local


def _jitter(seed):
    """0.8 to 1.2, the same for the same seed: even spacing that doesn't look like a clock."""
    return 0.8 + 0.4 * int(hashlib.sha256(str(seed).encode()).hexdigest()[:8], 16) / 0xFFFFFFFF


def _day_start(local):
    return _utc(local.replace(hour=0, minute=0, second=0, microsecond=0))


_SEND_ROWS = ('FROM linkedin_welcome_steps s JOIN linkedin_welcome_people p ON p.id=s.person_id '
              f'WHERE s.outcome IN {SENT}')
_FIRST_SENDS = f'SELECT p.sequence,s.person_id,MIN(s.at) AS at {_SEND_ROWS} AND s.kind IS NOT NULL'
_INBOX_SENDS = ("FROM action_jobs WHERE json_extract(payload,'$.kind')='linkedin' "
                "AND status IN ('sent','sending','uncertain') AND updated_at>=?")


def _sends(db, account, kind, since):
    """Sends of this kind on this account since then, newest first: (count, latest time). A deleted sequence's count too:
    LinkedIn counts them."""
    r = db.execute(f'SELECT COUNT(*),MAX(s.at) {_SEND_ROWS} AND s.kind=? AND s.at>=? '
                   'AND p.sequence NOT IN (SELECT id FROM linkedin_sequences WHERE account IS NOT ?)',
                   (kind, since, account)).fetchone()
    count = r[0]
    if kind == 'message' and _has(db, 'action_jobs'):  # the owner's own Inbox sends count too (never held for it)
        count += db.execute(f'SELECT COUNT(*) {_INBOX_SENDS}', (since,)).fetchone()[0]
    return count, r[1]


def _starts(db, sid, since):
    """People this sequence sent a first step to since then: (count, latest first send)."""
    r = db.execute(f'SELECT COUNT(*),MAX(at) FROM ({_FIRST_SENDS} AND p.sequence=? GROUP BY s.person_id) WHERE at>=?',
                   (sid, since)).fetchone()
    return r[0], r[1]


def gate(db, s, kind, first, at):
    """Whether a send of this kind (first: a person's first step) may go now: None, or (why, from when) with why
    'hours' (outside its send hours), 'day' (tomorrow's limit), 'hour' (the hourly limit) or 'pace' (spread out)."""
    return _gate(s, kind, first, _at(at), lambda: limits(db, s['account']),
                 lambda since: _sends(db, s['account'], kind, since), lambda since: _starts(db, s['id'], since))


def _gate(s, kind, first, now, limits_for_account, sends, starts):
    here = now.astimezone(local_tz())
    hours = hours_of(s)
    if not in_window(hours, here):
        return 'hours', _utc(next_open(hours, here))
    lim, day, hour_ago = limits_for_account(), _day_start(here), _utc(now - dt.timedelta(hours=1))
    def tomorrow():
        return _utc(next_open(hours, (here + dt.timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)))
    used, last = sends(day)
    if used >= lim[kind + 's_day']:
        return 'day', tomorrow()
    used_hour, _ = sends(hour_ago)
    if used_hour >= lim[kind + 's_hour']:
        return 'hour', _utc(now + dt.timedelta(minutes=10))
    work = timeutil.WORK_HOURS
    if last:
        due = _at(last) + dt.timedelta(minutes=window_minutes(work) / lim[kind + 's_day'] * _jitter(last + kind))
        if due > now:
            return 'pace', _utc(due)
    if first:
        started, last_start = starts(day)
        if started >= s['cap']:
            return 'day', tomorrow()
        if starts(hour_ago)[0] >= s['hourly']:
            return 'hour', _utc(now + dt.timedelta(minutes=10))
        if last_start:
            due = _at(last_start) + dt.timedelta(minutes=window_minutes(hours) / s['cap'] * _jitter(last_start + str(s['id'])))
            if due > now:
                return 'pace', _utc(due)
    return None


# ------------------------------------------------------------------ people

# A profile link can hold LinkedIn's own id for them instead of their name in links; its capitals count
MEMBER_ID = re.compile(r'ACoAA[\w-]{20,60}')


def slug_key(slug):
    """The slug as it is kept: in lower case, but LinkedIn's own id as it is."""
    return slug if MEMBER_ID.fullmatch(slug) else slug.casefold()


def slug_of(url):
    """The profile slug in a LinkedIn profile link (linkedin.com/in/<slug>), or None."""
    import urllib.parse
    key = graph.linkedin_key(url)
    own = MEMBER_ID.search(str(url)) if key and key.startswith('acoaa') else None
    return own[0] if own and own[0].casefold() == key else urllib.parse.unquote(key) if key and 2 <= len(key) <= 100 else None


def parse_people(text):
    """A pasted list or a CSV file's text: a line per person with their profile link and, beside it (comma, semicolon
    or tab), their name and company if given. Lines without a profile link (a header) are left out. A CSV whose header
    names a personal_line column is read by its header. [(slug, name, company, personal line)]"""
    text = str(text or '').lstrip('\ufeff')
    header = next((line for line in text.splitlines() if line.strip()), '')
    if re.search(r'(?:^|[,;\t])\s*"?personal[ _]line"?\s*(?:[,;\t]|$)', header, re.I):
        return _parse_csv(text, max(',;\t', key=header.count))
    out, seen = [], set()
    for line in text.splitlines()[:2000]:
        cells = [c.strip().strip('"').strip() for c in re.split(r'[,;\t]', line)]
        slug = next((slug_of(c) for c in cells if slug_of(c)), None)
        if not slug or slug.casefold() in seen:
            continue
        seen.add(slug.casefold())
        rest = [c for c in cells if c and not slug_of(c)]
        out.append((slug, rest[0] if rest else '', rest[1] if len(rest) > 1 else '', None))
    return out


def _parse_csv(text, comma):
    """A CSV file read by its header (name, company and personal_line, the link in any other column). A line that can't
    go out refuses the file with its row, so nobody is added with half a line."""
    rows = csv.reader(io.StringIO(text), delimiter=comma)
    out, seen, head = [], set(), None
    try:
        for row in itertools.islice(rows, 2000):
            cells = [c.strip() for c in row]
            if not any(cells):
                continue
            if head is None:
                head = [re.sub(r'[ _]+', '_', c.casefold()) for c in cells]
                continue
            slug = next((slug_of(c) for k, c in zip(head, cells) if k != 'personal_line' and slug_of(c)), None)
            if not slug or slug.casefold() in seen:
                continue
            if any(cells[len(head):]):
                raise OwnerError(i18n.t('Row {} has more columns than the header. Put a text with a comma in quotes.', rows.line_num), field='text')
            seen.add(slug.casefold())
            cell = dict(zip(head, cells))
            try:
                line = clean_line(cell.get('personal_line'))
            except OwnerError as error:
                raise OwnerError(i18n.t('Row {}: {}', rows.line_num, error), field='text') from None
            out.append((slug, cell.get('name') or cell.get('full_name') or '', cell.get('company') or '', line))
    except csv.Error:
        raise OwnerError('This CSV file can’t be read.', field='text') from None
    return out


def add(db, sid, name, slug, source, at=None, company=None, line=None):
    """A person into a sequence: 'added', 'no-line' (in the list but stopped: its texts need a personal line and none
    was given), 'resumed' (stopped before because the profile had another name, or couldn't be reached: they go on where
    they were, with the name given now), or 'exists' (they are or were in it already, any other state: nothing changes, their line neither)."""
    at = at or now_iso()
    s = get(db, sid)
    old = db.execute('SELECT * FROM linkedin_welcome_people WHERE sequence=? AND slug=?', (sid, slug_key(slug))).fetchone()
    if old is not None and (old['state'] != 'stopped' or old['why'] not in ('name', 'unreachable') or s is None):
        return 'exists'
    line, steps = clean_line(line), s['steps'] if s else []
    name, company = ' '.join(str(name or '').split())[:200], ' '.join(str(company or '').split())[:200] or None
    if old is not None:
        return _again(db, s, old, name, company, line, at)
    if line:
        _fit(steps, {'name': name, 'company': company}, line)
    first = steps[0] if steps else None
    due = _utc(_at(at) + dt.timedelta(minutes=first['after'] * UNITS[first['unit']])) if first else at
    # token: the root of their send ids, random, so a later person never gets the send id of one deleted before
    db.execute("INSERT INTO linkedin_welcome_people(sequence,slug,name,company,source,token,step,state,due_at,started_at,updated_at,personal_line) "
               "VALUES(?,?,?,?,?,?,?,'waiting',?,?,?,?)", (sid, slug_key(slug), name, company, source, secrets.token_hex(8),
                                                           first['key'] if first else 'done', due if first else at, at, at, line))
    if line or not uses_line(steps):
        return 'added'
    _end(db, db.execute('SELECT last_insert_rowid()').fetchone()[0], 'stopped', 'missing-personal_line', at)
    return 'no-line'


def _again(db, s, row, name, company, line, at):
    """Someone stopped because LinkedIn's name for them didn't match, or who couldn't be reached, goes on at the step they were at, with the name
    given now (checked again before anything goes). What went to them stays sent: their step never goes back, and that
    step's send id is the one it had, since nothing went out at it (the name is checked before each write)."""
    name, line, company = name or row['name'], line or row['personal_line'], company or row['company']
    rest = ahead(s, row)
    if line and line != row['personal_line']:
        _fit(rest, {'name': name, 'company': company}, line)
    first = row['first_name'] if folded(name) == folded(row['name']) else None  # a new name: its first name, or LinkedIn's
    db.execute("UPDATE linkedin_welcome_people SET name=?,first_name=?,company=?,personal_line=?,state='waiting',why=NULL,failures=0,"
               "due_at=MAX(due_at,?),updated_at=? WHERE id=?", (name, first, company, line, _utc(_at(at)), at, row['id']))
    _log(db, row['id'], 'again', 'waiting', at)
    if not line and uses_line(rest):
        _end(db, row['id'], 'stopped', 'missing-personal_line', at)
        return 'no-line'
    return 'resumed'


def set_line(db, sid, person_id, raw, at=None):
    """The owner writes or changes one person's line, for what still goes to them. It is no change to the sequence, so
    nothing pauses. Someone stopped for want of one, or for one too long, goes on where they were."""
    at, s = at or now_iso(), get(db, sid)
    row = db.execute('SELECT * FROM linkedin_welcome_people WHERE id=? AND sequence=?', (person_id, sid)).fetchone()
    again = row is not None and row['state'] == 'stopped' and row['why'] in LINE_STOPS
    if row is None or row['state'] != 'waiting' and not again:
        raise OwnerError('Nothing more goes to this person.', field='line')
    line = clean_line(raw)
    if not line:
        raise OwnerError('Write their personal line first.', field='line')
    _fit(ahead(s, row), row, line)
    db.execute('UPDATE linkedin_welcome_people SET personal_line=?,updated_at=? WHERE id=?', (line, at, person_id))
    if again:
        db.execute("UPDATE linkedin_welcome_people SET state='waiting',why=NULL,due_at=MAX(due_at,?) WHERE id=?", (_utc(_at(at)), person_id))
        _log(db, person_id, 'again', 'waiting', at)


def stop_person(db, sid, person_id, at=None):
    at = at or now_iso()
    _end(db, person_id, 'stopped', 'owner', at, sid)


def remove_person(db, sid, person_id):
    """Out of the list. What was sent to them stays in Activity until Delete permanently."""
    stop_person(db, sid, person_id)
    db.execute('DELETE FROM linkedin_welcome_people WHERE id=? AND sequence=? AND NOT EXISTS (SELECT 1 FROM linkedin_welcome_steps '
               'WHERE person_id=? AND kind IS NOT NULL)', (person_id, sid, person_id))


def _log(db, person_id, step, outcome, at, why=None, text=None, revision=None, send_id=None, kind=None):
    db.execute('INSERT INTO linkedin_welcome_steps(person_id,step,at,outcome,why,text,revision,send_id,kind) VALUES(?,?,?,?,?,?,?,?,?)',
               (person_id, step, at, outcome, why, text, revision, send_id, kind))
    if outcome == 'sent' and kind:
        _page_line(db, person_id, kind, at)


def _end(db, person_id, state, why, at, sid=None):
    if db.execute("UPDATE linkedin_welcome_people SET state=?,why=?,updated_at=? WHERE id=? AND state='waiting'" + (' AND sequence=?' if sid else ''),
                  (state, why, at, person_id, *((sid,) if sid else ()))).rowcount:
        _log(db, person_id, 'end', state, at, why)


def _move(db, person_id, step, due, at, **cols):
    sets = ''.join(f',{k}=?' for k in cols)
    db.execute(f'UPDATE linkedin_welcome_people SET step=?,due_at=?,updated_at=?{sets} WHERE id=?', (step, due, at, *cols.values(), person_id))


def folded(name):
    return graph.folded_words(name or '').split()


def _goes_by(short, full):
    """`short` is a short form of the first name `full` (folded words): its start, of at least 3 letters (Alex for
    Alexander, Rod for Rodney), or a common one that isn't (Bob for Robert)."""
    return short != full and (len(short) >= 3 and full.startswith(short) or full in NICKNAMES.get(short, ()))


def same_first(a, b):
    """Two first names (folded words) one person goes by: the same, or one a short form of the other."""
    return a == b or _goes_by(a, b) or _goes_by(b, a)


def same_person(given, shown):
    """The profile LinkedIn shows is the person given: their last name word is in it, and their first name word or a
    short form of it (Alex Doe for Alexander Doe, Bob Doe for Robert Doe). Al is too short to tell."""
    given, shown = folded(given), folded(shown)
    if not given or given[-1] not in shown:
        return False
    return given[0] in shown or any(same_first(given[0], w) for w in shown if w != given[-1])


def first_name(given, shown_first):
    """The first name for their texts: LinkedIn's, or the one given when it is a short form of it they go by
    (Hi Alex, not Hi Alexander)."""
    mine, theirs = str(given or '').split(' ')[0], str(shown_first or '')
    words, shown = folded(mine), folded(theirs)
    return mine if len(words) == 1 and len(shown) == 1 and _goes_by(words[0], shown[0]) else theirs


def _known(db, slug):
    """The Graph's facts about whoever has this LinkedIn profile: {identifier: facts}."""
    facts = enrichment.people_facts(db, ('linkedin_url', 'linkedin_since', 'company'))
    return {i: f for i, f in facts.items() if graph.linkedin_key((f.get('linkedin_url') or ('',))[0]) == slug}


def connected_in_graph(db, slug):
    """The Graph already knows them as a LinkedIn connection (machine/people/linkedin_connections.py keeps since when)."""
    return any(f.get('linkedin_since') for f in _known(db, slug).values())


def company_in_graph(db, slug):
    return next((f['company'][0] for f in _known(db, slug).values() if f.get('company')), None)


def _page_line(db, person_id, kind, at):
    """A sent step as a dated line on the person's page (crm.changes), when the Graph knows their LinkedIn profile."""
    if db.execute("SELECT count(*) FROM sqlite_master WHERE type='table' AND name IN ('record_changes','graph_identifiers')").fetchone()[0] < 2:
        return
    row = db.execute('SELECT p.slug,q.name,q.preset FROM linkedin_welcome_people p LEFT JOIN linkedin_sequences q ON q.id=p.sequence '
                     'WHERE p.id=?', (person_id,)).fetchone()
    known = sorted(_known(db, row['slug']))
    nodes = {r[0] for r in db.execute('SELECT node_id FROM graph_identifiers WHERE identifier IN (SELECT value FROM json_each(?))',
                                      (json.dumps(known),))} if known else ()
    said = {'step': kind, **({'sequence': row['name']} if row['preset'] != 'welcome' and row['name'] else {})}
    for node in sorted(nodes)[:1]:
        crm.change(db, node, 'linkedin_welcome', None, json.dumps(said), at)


# ------------------------------------------------------------------ Delete permanently

def whose(db, node_id):
    """What ties a Graph person to the sequences, read before Delete permanently takes their Graph rows:
    {'slugs': their LinkedIn profiles, 'conversations': their LinkedIn conversations}."""
    row = db.execute("SELECT id,info FROM graph_nodes WHERE id=?", (str(node_id or ''),)).fetchone()
    if not row:
        return {'slugs': [], 'conversations': []}
    ids = {str(i) for i in (json.loads(row['info'] or '{}').get('identifiers') or ())} | {row['id']}
    facts = enrichment.people_facts(db, ('linkedin_url',), ids)
    slugs = {graph.linkedin_key((f.get('linkedin_url') or ('',))[0]) for f in facts.values()} | {graph.linkedin_key(i) for i in ids}
    return {'slugs': sorted(s for s in slugs if s), 'conversations': sorted(i[3:] for i in ids if i.startswith('li:'))}


def forget(db, tied, names=()):
    """Delete permanently: the people every sequence has for this person (by profile, conversation or full name) go,
    with every step and text sent to them; a step still due goes with them, so nothing more is sent.
    Returns the send ids of what was sent to them, for the reader's log to forget (forget_sends)."""
    if not _has(db, 'linkedin_welcome_people'):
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
    """The ones of these people who wrote on LinkedIn since they were added: in the conversation a message went
    into, or a one-to-one conversation from someone of their name. One read of the messages since the oldest start."""
    if not rows:
        return set()
    out = set()
    for r in db.execute(f"SELECT occurred_at,metadata FROM events WHERE account_id IN {table_names.ACCOUNTS} "
                        "AND kind='linkedin.message' AND deleted=0 AND occurred_at>=?",
                        (min(r['started_at'] for r in rows),)):
        m = json.loads(r['metadata'] or '{}')
        if m.get('from_me') or m.get('group'):
            continue
        out |= {p['id'] for p in rows if r['occurred_at'] >= p['started_at'] and (
            p['conversation'] and m.get('conversation_id') == p['conversation'] or p['name'] and folded(m.get('from')) == folded(p['name']))}
    return out


# ------------------------------------------------------------------ one pass of the worker

class Reader:
    """The reader, run for the LinkedIn account (its own browser when it has one). Returns (exit code, JSON or None,
    stderr in lower case)."""
    def __init__(self, config, account, dry=False):
        self.config, self.account, self.dry = config, account, dry

    def __call__(self, *args):
        env = reader_browser.own(self.account, 'LINKEDIN_INBOX') or dict(os.environ)
        if self.dry:
            env = {**env, 'LINKEDIN_INBOX_DRY_RUN': '1'}
        try:
            with reader_browser.env(self.config, self.account, 'LINKEDIN_INBOX', env) as env:
                r = subprocess.run([self.config.get('linkedin_inbox', str(READER)), *args], capture_output=True, text=True, timeout=300, env=env)
        except reader_browser.Away:
            return 2, None, 'the browser is busy'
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


def _index(s, key):
    return next((i for i, x in enumerate(s['steps']) if x['key'] == key), None)


def _skipped(db, person_id, x, at):
    """A step left out for this person because its condition doesn't apply, for People (detail): never as if sent."""
    _log(db, person_id, x['key'], 'skipped', at, 'connected' if x['when'] == 'not-connected' else 'not-connected')


def _following(s, person, done_key, at):
    """Steps passed over, then the next step and its due time."""
    i = _index(s, done_key)
    skipped = []
    connected = person.get('conversation') or person.get('accepted_at')  # a message went to them, or they accepted
    for x in s['steps'][(i + 1 if i is not None else len(s['steps'])):]:
        if x['when'] == 'not-connected' and connected:
            skipped.append(x)
            continue
        wait = dt.timedelta(minutes=x['after'] * UNITS[x['unit']])
        if x['from'] == 'accept':
            if not person.get('invited_at'):
                continue  # not invited by this sequence: a step after their accept isn't theirs
            if not person.get('accepted_at'):
                return skipped, 'accept', _utc(_at(at) + dt.timedelta(minutes=CHECK_MINUTES))
            return skipped, x['key'], _utc(max(_at(at), _at(person['accepted_at']) + wait))
        return skipped, x['key'], _utc(_at(at) + wait)
    return skipped, 'done', None


def advance(db, s, row, done_key, at, **cols):
    """After the step `done_key` (sent or skipped): the next one that applies, when it is due, or done."""
    skipped, key, due = _following(s, {**dict(row), **cols}, done_key, at)
    for x in skipped:
        _skipped(db, row['id'], x, at)
    if key != 'done':
        _move(db, row['id'], key, due, at, **cols)
        return key
    if cols:
        _move(db, row['id'], done_key, row['due_at'], at, **cols)
    db.execute("UPDATE linkedin_welcome_people SET state='done',why=NULL,updated_at=? WHERE id=?", (at, row['id']))
    _log(db, row['id'], 'end', 'done', at)
    return 'done'


def step(connect, config, reader=None, current=None):
    """One pass over the sequences: stops people who wrote back, checks pending invites for an accept (one read for
    all of a sequence's, at most every CHECK_MINUTES each), then at most one write: the person due first whose limits
    allow it. Returns what it did, for the service log."""
    at = _at(current or now_iso()).astimezone(dt.timezone.utc).isoformat()  # one form, so stored times compare as text
    here = _at(at).astimezone(local_tz())
    live, idle, paused = [], [], []
    with connect() as db:
        for s in sequences(db):
            li = account(config, s['account']) if s['account'] else None  # only the account approved: none, when it changed
            why = running(db, s, config) or (None if li else 'no-account')
            if not why and abilities.refuse(config, li['id']):
                pause(db, s['id'], 'off', at, trouble={'paused': at})
                why = 'off'
            check = linkedin_check.state(db, li['id']) if li else None
            if not why and check:  # whichever sequence or read met it
                if check == 'asked':
                    pause(db, s['id'], 'security-check', at, trouble=linkedin_trouble.stopped('security-check', at))
                why = 'security-check'
            if not why and not in_window(hours_of(s), here):
                why = 'hours'
            if not why and ((s['trouble'] or {}).get('next') or '') > at:
                why = 'failed'  # its next try
            if why and not check and _may_look(db, s, config, li, here, at):
                paused.append((s, li))
            if why:
                idle.append(why)
                continue
            for r in db.execute("SELECT id,source FROM linkedin_welcome_people WHERE sequence=? AND state='waiting'", (s['id'],)).fetchall():
                if not _approved_source(s, r):
                    _end(db, r['id'], 'stopped', 'source', at)  # only people added through an approved source are sent anything
            if uses_line(s['steps']):  # the owner put {personal_line} in after they were added: nothing half goes to them
                for r in db.execute("SELECT * FROM linkedin_welcome_people WHERE sequence=? AND state='waiting'", (s['id'],)).fetchall():
                    if _needs_line(s, r):
                        _end(db, r['id'], 'stopped', 'missing-personal_line', at)
            waiting = db.execute("SELECT * FROM linkedin_welcome_people WHERE sequence=? AND state='waiting'", (s['id'],)).fetchall()
            for person_id in replied(db, waiting):
                _end(db, person_id, 'stopped', 'replied', at)
            live.append((s, li))
    for s, li in paused:  # what stopped it may be over: it goes on with the next pass
        if _go_on(connect, reader or Reader(config, li), s, at):
            return {'resumed': s['id']}
        with connect() as db:
            if linkedin_check.state(db, li['id']):  # met just now
                return {'wait': 'security-check'}
    if not live:
        return {'wait': idle[0] if idle else 'off'}
    readers = {s['id']: reader or Reader(config, li, bool(config.get('linkedin_welcome_dry_run'))) for s, li in live}
    did = {}
    for s, _ in live:
        got = _receipts(connect, readers[s['id']], s, at)
        if got:
            return got
    for s, _ in live:
        got = accepts(connect, readers[s['id']], s, at)
        if got.get('pause') or got.get('wait'):
            return got
        for k, v in got.items():
            did[k] = did.get(k, 0) + v
    with connect() as db:
        ids = [s['id'] for s, _ in live]
        rows = db.execute("SELECT * FROM linkedin_welcome_people WHERE state='waiting' AND step!='accept' AND due_at<=? "
                          f"AND sequence IN ({','.join('?' * len(ids))}) ORDER BY {SEND_ORDER}", (at, *ids)).fetchall()
        by_id = {s['id']: (s, li) for s, li in live}
        held = {}  # the limits are the same for everyone at the same kind of step, so a long line costs one check each
        for row in rows:
            s, li = by_id[row['sequence']]
            i = _index(s, row['step'])
            if i is None:
                _end(db, row['id'], 'stopped', 'changed', at)
                continue
            x = s['steps'][i]
            first = not db.execute(f'SELECT 1 FROM linkedin_welcome_steps WHERE person_id=? AND kind IS NOT NULL AND outcome IN {SENT}',
                                   (row['id'],)).fetchone()
            k = s['id'], x['type'], first
            if k not in held:
                held[k] = gate(db, s, x['type'], first, at)
            if held[k]:
                continue
            if x['type'] == 'invite' and not _other_half(db, s, row, x) and connected_in_graph(db, row['slug']):
                if x['when'] == 'not-connected':
                    _skipped(db, row['id'], x, at)
                    advance(db, s, row, x['key'], at)
                    return {**did, 'skipped': row['id']}
                _end(db, row['id'], 'stopped', 'already-connected', at)
                return {**did, 'stopped': row['id']}
            if row['company'] is None and any('company' in variables(y['text']) for y in s['steps']):
                found = company_in_graph(db, row['slug'])
                if found:
                    db.execute('UPDATE linkedin_welcome_people SET company=? WHERE id=?', (found, row['id']))
                    row = db.execute('SELECT * FROM linkedin_welcome_people WHERE id=?', (row['id'],)).fetchone()
            break
        else:
            return did

    def still():
        """Right before the write, read again: still on, the same approval, sources and account, that account's Can do
        things still on, Careful off, in its hours, and this person still waiting at this step with the same line. Pause, Stop, an edit or
        Delete permanently during the reads before wins."""
        now = _at(now_iso()).astimezone(local_tz()) if current is None else here
        with connect() as db:
            fresh, person = get(db, s['id']), db.execute('SELECT state,step,source,personal_line FROM linkedin_welcome_people WHERE id=?', (row['id'],)).fetchone()
            return fresh is not None and not running(db, fresh, config) and fresh['approved'] == s['approved'] \
                and fresh['sources'] == s['sources'] and fresh['account'] == s['account'] and not abilities.refuse(config, li['id']) \
                and not linkedin_check.state(db, li['id']) \
                and in_window(hours_of(fresh), now) and person is not None and person['state'] == 'waiting' \
                and person['step'] == row['step'] and person['source'] == row['source'] \
                and person['personal_line'] == row['personal_line']
    write = invite if x['type'] == 'invite' else message
    got = write(connect, readers[s['id']], row, s, x, at, still)
    if not got.get('pause') and not got.get('wait') and got.get('why') not in ('unclear', 'unreachable'):  # LinkedIn answered
        _worked(connect, s, x['type'], row['id'])
    return {**did, **got}


def _tomorrow(s, at):
    """When this sequence's next working day starts."""
    return _utc(next_open(hours_of(s), (_at(at).astimezone(local_tz()) + dt.timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)))


def _trouble(connect, s, read, got, at):
    """A run of the reader that didn't work, and nothing went out: the sequence tries again later or pauses
    (linkedin_trouble.met). got: (exit code, JSON, stderr)."""
    why, failure = linkedin_trouble.meaning(*got) or 'failed', linkedin_trouble.failure(read, *got)
    with connect() as db:
        _alone(db)
        fresh = get(db, s['id'])
        if fresh is None or fresh['state'] != 'on':  # paused, stopped or deleted during the read
            return {'wait': 'changed'}
        trouble, stops = linkedin_trouble.met(fresh['trouble'], why, read, at, _tomorrow(fresh, at), failure)
        if stops:
            pause(db, s['id'], stops, at, trouble=_paced(db, fresh, stops, read, trouble))
        else:
            keep_trouble(db, s['id'], trouble)
    if stops or why != 'busy' or trouble['since'] == at:
        LOG.warning('linkedin sequence=%s %s means=%s try=%s%s', s['id'], linkedin_trouble.line(failure), why, trouble.get('tries', 0), ' paused' if stops else '')
    return {'pause': stops} if stops else {'wait': why}


def _paced(db, s, why, read, trouble):
    """LinkedIn's limit: half of what the account may send a day now is what it goes on with (_go_on)."""
    if why != 'limit':
        return trouble
    kind = 'invites_day' if read == 'invite' else 'messages_day'
    return {**trouble, 'pace': {kind: max(1, limits(db, s['account'])[kind] // 2)}}


def _on_person(connect, reader, s, row, read, got, at):
    """An unknown failure while reading or writing for one person, and nothing went out. The first puts them back, so
    others go first; the next sets them aside when LinkedIn answers otherwise. Failing for two people in a row, or
    while the sequence is in trouble already, is the sequence's own."""
    with connect() as db:
        _alone(db)
        fresh = get(db, s['id'])
        if fresh is None or fresh['state'] != 'on':
            return {'wait': 'changed'}
        was, tries = fresh['trouble'] or {}, (row['failures'] or 0) + 1
        theirs = not was.get('tries') and was.get('person') in (None, row['id'])
        _move(db, row['id'], row['step'], _utc(_at(at) + linkedin_trouble.PERSON_WAIT), at, **({'failures': tries} if theirs else {}))
        if theirs and tries < linkedin_trouble.PERSON_TRIES:
            keep_trouble(db, s['id'], {'person': row['id'], 'at': at, 'read': read, 'failure': linkedin_trouble.failure(read, *got)})
    if not theirs:
        return _trouble(connect, s, read, got, at)
    LOG.warning('linkedin sequence=%s person=%s %s try=%s', s['id'], row['id'], linkedin_trouble.line(linkedin_trouble.failure(read, *got)), tries)
    if tries < linkedin_trouble.PERSON_TRIES:
        return {'wait': 'failed'}
    code, out, err = _newest(reader)
    if code or out is None:  # LinkedIn doesn't answer for anyone: nobody is set aside
        return _trouble(connect, s, 'connections', (code, out, err), at)
    with connect() as db:
        _end(db, row['id'], 'stopped', 'unreachable', at)
        keep_trouble(db, s['id'], None)
    return {'stopped': row['id'], 'why': 'unreachable'}


def _worked(connect, s, read, person_id=None):
    if person_id:
        with connect() as db:
            db.execute('UPDATE linkedin_welcome_people SET failures=0 WHERE id=? AND failures>0', (person_id,))
    if s['trouble']:
        with connect() as db:
            _alone(db)
            fresh = get(db, s['id'])
            if fresh and fresh['state'] == 'on' and linkedin_trouble.over(fresh['trouble'], read):
                keep_trouble(db, s['id'], None)


def _may_look(db, s, config, li, here, at):
    """Whether a sequence that paused by itself looks now if it can go on: its reason can end without the owner, their
    approval still holds, and it could run. Signed out: only once LinkedIn's own sync read again after the pause."""
    from machine.people import follow_ups
    if s['state'] != 'paused' or s['why'] not in linkedin_trouble.LIFTS or not li or not flag_on(s, config) or s['approved'] != s['revision']:
        return False
    if not in_window(hours_of(s), here) or abilities.refuse(config, li['id']) or follow_ups.careful(db):
        return False
    known = s['trouble'] or {}
    if s['why'] == 'off':  # Can do things is on again (above). One from before this was kept waits for the owner
        return bool(known.get('paused'))
    since = known.get('paused') or db.execute('SELECT updated_at FROM linkedin_sequences WHERE id=?', (s['id'],)).fetchone()[0]
    if (known.get('look') or linkedin_trouble.stopped(s['why'], since)['look']) > at:
        return False
    if s['why'] != 'signed-out':
        return True
    r = db.execute('SELECT error,last_success FROM checkpoints WHERE account_id=?', (li['id'],)).fetchone() if _has(db, 'checkpoints') else None
    return bool(r) and not r['error'] and _at(r['last_success'] or since) > _at(since)


def _look(connect, reader, s, at):
    """The read that didn't work, once more and never a write: (exit code, JSON, stderr). Nobody left to look at: the
    newest connection."""
    read = (s['trouble'] or {}).get('read')
    with connect() as db:
        row = db.execute("SELECT * FROM linkedin_welcome_people WHERE sequence=? AND state='waiting' AND step!='accept' "
                         f'ORDER BY COALESCE(failures,0),{SEND_ORDER} LIMIT 1', (s['id'],)).fetchone()
    x = next((x for x in s['steps'] if row and x['key'] == row['step']), None)
    if x and read == 'sync':
        return reader('sync', '--since', str(int(_at(at).timestamp() * 1000)), '--state', '{}')
    if x and read == 'send' and x['type'] == 'message':
        return reader('send', *_target(row), '--text', x['text'], '--json')
    if x and read in ('invite', 'send'):
        return reader('invite', '--profile', row['slug'], '--json')
    return _newest(reader)


def _newest(reader):
    """A read that is about nobody we send to: the newest connection."""
    return reader('connections', '--start', '0', '--count', '1')


def _target(row):
    return ['--conversation', row['conversation']] if row['conversation'] else ['--profile', row['slug']]


def _still_stopped(s, fresh):
    """Whether it is still in the pause it was in when it was looked at, by itself: not the owner's Pause, nor a later one."""
    return fresh is not None and fresh['state'] == 'paused' and fresh['why'] == s['why'] \
        and (fresh['trouble'] or {}).get('paused') == (s['trouble'] or {}).get('paused')


def _go_on(connect, reader, s, at):
    """A sequence that paused by itself goes on when what stopped it is over. LinkedIn's limit: its time is up, and the
    account's daily limit comes down first. Whether it runs again."""
    if s['why'] not in ('limit', 'off'):
        code, out, err = _look(connect, reader, s, at)
        answered = not code and out is not None or 'no linkedin profile' in err or 'no recipient' in err  # about that person: LinkedIn itself works
        why = None if answered else linkedin_trouble.meaning(code, out, err) or 'failed'
        LOG.info('linkedin sequence=%s looked %s', s['id'], 'ok' if answered else linkedin_trouble.line(linkedin_trouble.failure('look', code, out, err)))
        if not answered:
            with connect() as db:
                _alone(db)
                fresh = get(db, s['id'])
                if not _still_stopped(s, fresh):
                    return False
                if why in ('signed-out', 'security-check') and why != s['why']:  # what it needs now is something else
                    _put(db, {**fresh, 'why': why, 'trouble': linkedin_trouble.stopped(why, at, read=(s['trouble'] or {}).get('read'))}, at, 'system')
                    if why == 'security-check':
                        linkedin_check.met(db, s['account'], at)
                else:
                    keep_trouble(db, s['id'], {**(fresh['trouble'] or {}), 'look': _utc(_at(at) + linkedin_trouble.LOOK_EVERY[s['why']])})
            return False
    with connect() as db:
        _alone(db)
        fresh = get(db, s['id'])
        if not _still_stopped(s, fresh):  # the owner was faster
            return False
        if s['why'] == 'limit' and fresh['account']:
            now = limits(db, fresh['account'])
            slower = {k: min(now[k], v) for k, v in ((fresh['trouble'] or {}).get('pace') or {'invites_day': max(1, now['invites_day'] // 2)}).items()}
            new = {**now, **slower}
            save_limits(db, fresh['account'], {**new, **{k + '_hour': min(new[k + '_hour'], new[k + '_day']) for k in ('invites', 'messages')}}, at)
        return resume(db, s['id'], at, 'system')


def accepts(connect, reader, s, at):
    """Pending invites, checked for an accept with one read of the connections made since the last check (after a long
    pause too). One past EXPIRE_DAYS ends only once LinkedIn, asked about them alone, still says they aren't connected."""
    with connect() as db:
        rows = db.execute("SELECT * FROM linkedin_welcome_people WHERE sequence=? AND state='waiting' AND step='accept' AND due_at<=?",
                          (s['id'], at)).fetchall()
    if not rows:
        return {}
    last = min(_at(r['due_at']) for r in rows) - dt.timedelta(minutes=2 * CHECK_MINUTES)  # a check sets the next one CHECK_MINUTES on
    code, out, err = reader('relationship', *[a for r in rows for a in ('--profile', r['slug'])], '--since', str(int(last.timestamp() * 1000)))
    if code or out is None:
        met = _trouble(connect, s, 'relationship', (code, out, err), at)
        return {} if met.get('wait') == 'busy' else met
    _worked(connect, s, 'relationship')
    seen, late = 0, []
    first_invite = next((x['key'] for x in s['steps'] if x['type'] == 'invite'), None)
    with connect() as db:
        for r in rows:
            got = out.get(r['slug']) or {}
            if got.get('connected'):
                when = dt.datetime.fromtimestamp(got['connected_at'] / 1000, dt.timezone.utc) if got.get('connected_at') else _at(at)
                _log(db, r['id'], 'accept', 'connected', at)
                advance(db, s, r, r['invited_step'] or first_invite, at, accepted_at=when.isoformat())
                seen += 1
                continue
            if _at(r['invited_at']) + dt.timedelta(days=EXPIRE_DAYS) <= _at(at):
                late.append(r)
            _move(db, r['id'], 'accept', _utc(_at(at) + dt.timedelta(minutes=CHECK_MINUTES)), at)
    for r in late[:EXPIRE_LOOKS]:  # the others with the next check
        preview, met = _profile(connect, reader, s, r, at)
        if met and (met.get('pause') or met.get('wait')):
            return {} if met.get('wait') == 'busy' else met
        with connect() as db:
            if not met and preview.get('relationship') == 'connected':
                _log(db, r['id'], 'accept', 'connected', at)
                advance(db, s, db.execute('SELECT * FROM linkedin_welcome_people WHERE id=?', (r['id'],)).fetchone(),
                        r['invited_step'] or first_invite, at, accepted_at=_at(at).isoformat())
                seen += 1
            elif not met:
                _end(db, r['id'], 'expired', 'expired', at)
    return {'checked': len(rows), 'accepted': seen}


def _send_id(db, row):
    """welcome:<person>:<step>:<try> (the first sequence's form, kept for all). A new try only follows a definite
    refusal (nothing went out) after a pause; an unclear one never gets another."""
    tries = db.execute("SELECT COUNT(*) FROM linkedin_welcome_steps WHERE person_id=? AND step=? AND outcome!='skipped'", (row['id'], row['step'])).fetchone()[0]
    return f"welcome:{row['token'] or row['id']}:{row['step']}:{tries}"


def _receipts(connect, reader, s, at):
    """A crash between the write and noting it here: the person is still at that step with its send id kept. The reader's own
    log tells what became of it, before anything is read or sent for them: confirmed goes on to the next step, unclear
    stops them (never sent again), and nothing known means it never went out."""
    with connect() as db:
        rows = [r for r in db.execute("SELECT * FROM linkedin_welcome_people WHERE sequence=? AND state='waiting' AND send_id IS NOT NULL", (s['id'],))
                if _index(s, r['step']) is not None and r['send_id'] == _send_id(db, r)]
    for row in rows:
        x = s['steps'][_index(s, row['step'])]
        code, out, err = reader('receipt', '--send-id', row['send_id'])
        if code or out is None:
            return _failed(connect, reader, s, row, x['type'] if x['type'] == 'invite' else 'send', code, out, err, at)
        sent = out.get('sent')
        with connect() as db:
            if not sent:
                db.execute('UPDATE linkedin_welcome_people SET send_id=NULL WHERE id=?', (row['id'],))
                continue
            when = _utc(_at(out.get('at') or at))
            _log(db, row['id'], x['key'], sent, when, None, out.get('text') or None, s['approved'], row['send_id'], x['type'])
            if sent != 'sent':
                _end(db, row['id'], 'stopped', 'unclear', at)
                return {'stopped': row['id'], 'why': 'unclear'}
            advance(db, s, row, x['key'], when, **({'invited_at': when, 'invited_step': x['key']} if x['type'] == 'invite' else
                                                   {'conversation': out.get('conversationUrn') or row['conversation']}))
            return {'known': row['id'], 'step': row['step']}
    return None


def _failed(connect, reader, s, row, read, code, out, err, at):
    """A write that didn't go through. Nothing was written when the reader stopped before its write (no answer) or
    LinkedIn refused it: a reason about the browser or LinkedIn holds the whole sequence (_trouble) and this person
    waits; an unknown one is theirs first (_on_person); anything else about this person stops them. An unclear one stops
    them, never sent again."""
    sent, why = (out or {}).get('sent'), linkedin_trouble.meaning(code, out, err)
    if why and (sent is None or sent == 'failed' and why != 'busy'):
        return _trouble(connect, s, read, (code, out, err), at)
    reason = ('not-found' if 'no linkedin profile' in err or 'no recipient' in err else 'unclear' if 'already attempted' in err else None) \
        if sent is None else 'refused' if sent == 'failed' else 'unclear'
    if reason is None:
        return _on_person(connect, reader, s, row, read, (code, out, err), at)
    with connect() as db:
        _end(db, row['id'], 'stopped', reason, at)
        stops = _stops(db, s, read, code, out, err, at) if sent == 'uncertain' else None
    return {'stopped': row['id'], 'why': reason, **({'pause': stops} if stops else {})}


def _stops(db, s, read, code, out, err, at):
    """An unclear send that came with a reason only the owner or time ends, e.g. a security check: nothing more goes out."""
    why = linkedin_trouble.meaning(code, out, err)
    if why not in PAUSES:
        return None
    known = linkedin_trouble.stopped(why, at, read=read, failure=linkedin_trouble.failure(read, code, out, err))
    pause(db, s['id'], why, at, trouble=_paced(db, s, why, read, known))
    LOG.warning('linkedin sequence=%s %s means=%s paused', s['id'], linkedin_trouble.line(known['failure']), why)
    return why


def _double(db, row, member):
    """Whether this LinkedIn member is in the sequence already, through another link: nothing goes to them twice."""
    return bool(member and db.execute("SELECT 1 FROM linkedin_welcome_people p WHERE p.sequence=? AND p.member=? AND p.id!=? AND (p.state!='stopped' OR EXISTS "
                                      '(SELECT 1 FROM linkedin_welcome_steps s WHERE s.person_id=p.id AND s.kind IS NOT NULL)) LIMIT 1',
                                      (row['sequence'], member, row['id'])).fetchone())


def _named(db, row, slug):
    """Someone added by LinkedIn's own id is kept by their name in links from the first look on, as everyone is (Delete
    permanently finds them by it); by the id while somebody in the sequence has that name."""
    if slug and MEMBER_ID.fullmatch(row['slug']):
        db.execute('UPDATE OR IGNORE linkedin_welcome_people SET slug=? WHERE id=?', (slug_key(slug), row['id']))


def _profile(connect, reader, s, row, at):
    """The profile as LinkedIn shows it (the invite preview, no write): (preview, None) or (None, what happened)."""
    code, out, err = reader('invite', '--profile', row['slug'], '--json')
    preview = (out or {}).get('preview')
    if code or not preview:
        return None, _failed(connect, reader, s, row, 'invite', code, out, err, at)
    with connect() as db:
        if row['name'] and not same_person(row['name'], preview.get('name')):
            _end(db, row['id'], 'stopped', 'name', at)
            return None, {'stopped': row['id'], 'why': 'name'}
        if _double(db, row, preview.get('member')):
            _end(db, row['id'], 'stopped', 'double', at)
            return None, {'stopped': row['id'], 'why': 'double'}
        first = first_name(row['first_name'] or row['name'], preview.get('first') or str(preview.get('name') or '').split(' ')[0])
        db.execute('UPDATE linkedin_welcome_people SET first_name=?,name=?,member=? WHERE id=?',
                   (first, preview.get('name') or row['name'], preview.get('member'), row['id']))
        _named(db, row, preview.get('slug'))
    return preview, None


def _other_half(db, s, row, x):
    """The message half of the Message or invite whose invite half `x` is, while no message of it went to this person
    (or may have): None for any other step. LinkedIn's own answer at send time picks the half, not the Graph's."""
    i = _index(s, x['key'])
    y = s['steps'][i - 1] if i else None
    if y is None or not _pair(y, x) or row['conversation'] or db.execute(
            f'SELECT 1 FROM linkedin_welcome_steps WHERE person_id=? AND step=? AND outcome IN {SENT}', (row['id'], y['key'])).fetchone():
        return None
    return y


def _skip(connect, s, row, x, at):
    with connect() as db:
        _skipped(db, row['id'], x, at)
        advance(db, s, row, x['key'], at)
    return {'skipped': row['id']}


def _text(connect, row, x, person, at):
    """The step's text for this person, or None after stopping them for the value it misses."""
    text, missing = fill(x['text'], person)
    if missing:
        with connect() as db:
            _end(db, row['id'], 'stopped', 'missing-' + missing, at)
    return text


def _writing(connect, row, send_id):
    """Kept before the write, so a crash in the middle of it asks the reader's log first (_receipts)."""
    with connect() as db:
        db.execute('UPDATE linkedin_welcome_people SET send_id=? WHERE id=?', (send_id, row['id']))


def invite(connect, reader, row, s, x, at, still=lambda: True):
    preview, done = _profile(connect, reader, s, row, at)
    if done:
        return done
    relationship = preview.get('relationship')
    if relationship == 'connected' and x['when'] == 'not-connected':
        with connect() as db:
            other = _other_half(db, s, row, x)
            if other:  # connected since the message half was left out: the same text as a message, with a message's limits and checks
                db.execute("UPDATE linkedin_welcome_people SET step=?,due_at=?,updated_at=? WHERE id=? AND step=? AND state='waiting'",
                           (other['key'], at, at, row['id'], x['key']))
                return {'connected': row['id']}
        return _skip(connect, s, row, x, at)
    if relationship:
        with connect() as db:
            _end(db, row['id'], 'stopped', 'already-' + relationship, at)
        return {'stopped': row['id'], 'why': 'already-' + relationship}
    with connect() as db:
        fresh = db.execute('SELECT * FROM linkedin_welcome_people WHERE id=?', (row['id'],)).fetchone()
        if fresh is None:  # deleted (Delete permanently) during the reads
            return {'wait': 'changed'}
        send_id = _send_id(db, fresh)
    note = _text(connect, row, x, dict(fresh), at) if x['text'] else ''
    if note is None:
        return {'stopped': row['id'], 'why': 'missing'}
    if size(note) > NOTE_MAX and 'personal_line' in variables(x['text']):  # LinkedIn's name for them is longer: only they stop
        with connect() as db:
            _end(db, row['id'], 'stopped', 'note-long', at)
        return {'stopped': row['id'], 'why': 'note-long'}
    if not still():
        return {'wait': 'changed'}
    _writing(connect, row, send_id)
    code, out, err = reader('invite', '--profile', row['slug'], *(('--note', note) if note else ()), '--send-id', send_id, '--yes', '--json')
    sent = (out or {}).get('sent')
    with connect() as db:
        if sent:
            _log(db, row['id'], x['key'], sent, at, out.get('reason') or out.get('error'), note or None, s['approved'], send_id, 'invite')
        if sent == 'dry-run':  # a preview only: the person stays at this step, looked at again tomorrow
            _move(db, row['id'], row['step'], _utc(_at(at) + dt.timedelta(days=1)), at)
            return {'dry-run': row['id']}
        if sent in ('sent', 'uncertain'):
            # An unclear invite is never sent again: if it went, their accept still shows; if not, it expires.
            advance(db, s, fresh, x['key'], at, invited_at=at, invited_step=x['key'])
            if sent == 'uncertain':
                _stops(db, s, 'invite', code, out, err, at)
            return {'invited': row['id'], 'outcome': sent}
        if sent == 'skipped':
            _end(db, row['id'], 'stopped', out.get('reason') or 'already-invited', at)
            return {'stopped': row['id'], 'why': out.get('reason')}
    return _failed(connect, reader, s, row, 'invite', code, out, err, at)


def theirs(p, m):
    """A message LinkedIn shows (the reader's sync) is this person writing since they were added: in the conversation
    a message went into, or a one-to-one conversation from someone of their name."""
    started = int(_at(p['started_at']).timestamp() * 1000)
    return (isinstance(m, dict) and m.get('fromMe') is False and not m.get('group') and isinstance(m.get('at'), int)
            and m['at'] >= started and bool(p['conversation'] and m.get('conversation') == p['conversation']
                                            or p['name'] and folded(m.get('from')) == folded(p['name'])))


def _wrote(connect, reader, s, row, at):
    """What stops a message right before it goes: they wrote since they were added, or a read that didn't complete; else
    None. What LinkedIn's own sync has is read here; from its last whole scan on, LinkedIn is, every page of it."""
    since = int(_at(row['started_at']).timestamp() * 1000)
    with connect() as db:
        known = db.execute('SELECT state FROM checkpoints WHERE account_id=?', (s['account'],)).fetchone() if _has(db, 'checkpoints') else None
        whole = (json.loads(known[0] or '{}') if known else {}).get('completed_ms')
        wrote = bool(replied(db, [row]))
    since, state = max(since, whole - SCAN_OVERLAP_MS) if type(whole) is int else since, {}
    for _ in range(SCAN_PAGES):
        if wrote:
            break
        code, out, err = reader('sync', '--since', str(since), '--state', json.dumps(state))
        if code or not isinstance((out or {}).get('messages'), list):
            return _trouble(connect, s, 'sync', (code, out, err), at)
        wrote, state = any(theirs(row, m) for m in out['messages']), out.get('state') or {}
        if not wrote and not out.get('more'):
            return None
    if not wrote:  # more than that to read: their answer may be in what is left
        return _trouble(connect, s, 'sync', (0, None, ''), at)
    with connect() as db:
        _end(db, row['id'], 'stopped', 'replied', at)
    return {'stopped': row['id'], 'why': 'replied'}


def message(connect, reader, row, s, x, at, still=lambda: True):
    if x['when'] == 'connected':
        preview, done = _profile(connect, reader, s, row, at)
        if done:
            return done
        if preview.get('relationship') == 'invited' and not row['invited_at']:
            with connect() as db:
                _end(db, row['id'], 'stopped', 'already-invited', at)
            return {'stopped': row['id'], 'why': 'already-invited'}
        if preview.get('relationship') != 'connected':
            return _skip(connect, s, row, x, at)
        with connect() as db:
            row = db.execute('SELECT * FROM linkedin_welcome_people WHERE id=?', (row['id'],)).fetchone()
    # what they wrote since they were added, read fresh on the account it sends from: a reply stops it, and a read
    # that doesn't complete means no message now
    if done := _wrote(connect, reader, s, row, at):
        return done
    target, person = _target(row), dict(row)
    if not row['conversation']:  # the profile again: the one invited (pinned at the invite), or nothing goes
        code, out, err = reader('send', *target, '--text', x['text'], '--json')
        preview = (out or {}).get('preview')
        if code or not preview:
            return _failed(connect, reader, s, row, 'send', code, out, err, at)
        pinned = row['member'] or (preview.get('recipientUrn') if not row['invited_at'] else None)
        if not pinned or preview.get('recipientUrn') != pinned or row['name'] and not same_person(row['name'], preview.get('name')):
            with connect() as db:
                _end(db, row['id'], 'stopped', 'name', at)
            return {'stopped': row['id'], 'why': 'name'}
        shown = str(preview.get('name') or '')
        person.update(name=row['name'] or shown, first_name=row['first_name'] or first_name(row['name'], shown.split(' ')[0]))
        with connect() as db:
            double = _double(db, row, pinned)
            if double:
                _end(db, row['id'], 'stopped', 'double', at)
            else:
                db.execute('UPDATE linkedin_welcome_people SET name=?,first_name=?,member=? WHERE id=?',
                           (person['name'], person['first_name'], pinned, row['id']))
                _named(db, row, preview.get('slug'))
        if double:
            return {'stopped': row['id'], 'why': 'double'}
    text = _text(connect, row, x, person, at)
    if text is None:
        return {'stopped': row['id'], 'why': 'missing'}
    with connect() as db:
        send_id = _send_id(db, row)
    if not still():
        return {'wait': 'changed'}
    _writing(connect, row, send_id)
    code, out, err = reader('send', *target, '--text', text, '--send-id', send_id, '--yes', '--json')
    sent = (out or {}).get('sent')
    with connect() as db:
        if sent:
            _log(db, row['id'], row['step'], sent, at, out.get('error'), text, s['approved'], send_id, 'message')
        if sent == 'dry-run':  # a preview only: the person stays at this step, looked at again tomorrow
            _move(db, row['id'], row['step'], _utc(_at(at) + dt.timedelta(days=1)), at)
            return {'dry-run': row['id']}
        if sent == 'sent':
            advance(db, s, row, x['key'], at, conversation=out.get('conversationUrn') or row['conversation'])
            return {'sent': row['id'], 'step': row['step'], 'outcome': sent}
    return _failed(connect, reader, s, row, 'send', code, out, err, at)


# ------------------------------------------------------------------ what the owner sees

PREVIEW_PEOPLE = 1000
PREVIEW_SEQUENCES = 24
PREVIEW_HISTORY = 4096
_FIRST_OF = _FIRST_SENDS + ' AND p.sequence IN (SELECT value FROM json_each(?)) GROUP BY s.person_id'
_BEGUN = f'SELECT sequence,at FROM ({_FIRST_OF}) WHERE at>=? ORDER BY at LIMIT ?'
_WAITING = (f'WITH first_sends AS ({_FIRST_OF}) SELECT p.*,f.at AS first_at FROM linkedin_welcome_people p '
            "LEFT JOIN first_sends f ON p.id=f.person_id WHERE p.sequence IN (SELECT value FROM json_each(?)) AND p.state='waiting' "
            f"AND p.step!='accept' AND p.due_at<? ORDER BY {SEND_ORDER} LIMIT ?")


def _scheduled(db, target, at, config):
    """Forecast successful sends from the current queue, including known follow-up steps, for one account."""
    account_id = target['account']
    if not account_id or running(db, target, config) or (config is not None and (
            not account(config, account_id) or abilities.refuse(config, account_id)
            or config.get('linkedin_welcome_dry_run'))):
        return {}, None
    candidates = db.execute("SELECT * FROM linkedin_sequences WHERE account=? AND state='on' AND approved=revision LIMIT ?",
                            (account_id, PREVIEW_SEQUENCES + 1)).fetchall()
    if len(candidates) > PREVIEW_SEQUENCES:
        return {}, None
    live = {s['id']: s for s in map(_row, candidates) if flag_on(s, config)}
    start = _at(at).astimezone(dt.timezone.utc)
    end = start + dt.timedelta(days=7)
    end_at = _utc(end)
    ids = json.dumps(list(live))
    rows = db.execute(_WAITING, (ids, ids, end_at, PREVIEW_PEOPLE + 1)).fetchall()
    if not rows or len(rows) > PREVIEW_PEOPLE:
        return {}, None
    lanes = {}
    remaining = set()

    def queue(person, first):
        s = live[person['sequence']]
        i = _index(s, person['step'])
        if i is None or person['due_at'] >= end_at:
            return False
        kind = s['steps'][i]['type']
        heappush(lanes.setdefault((s['id'], kind, first), []), (person['due_at'], person['id'], i, person))
        return True

    for r in rows:
        s = live[r['sequence']]
        if _approved_source(s, r) and not _needs_line(s, r):
            if queue(dict(r), r['first_at'] is None) and s['id'] == target['id']:
                remaining.add(r['id'])
    if not remaining:
        return {}, None

    # Midnight may be less than an hour ago; both windows need the same history as gate.
    since = min(_day_start(start.astimezone(local_tz())), _utc(start - dt.timedelta(hours=1)))
    sent = {'invite': [], 'message': []}
    started = {sid: [] for sid in live}
    history = db.execute(f"SELECT s.kind,s.at {_SEND_ROWS} AND s.kind IN ('invite','message') AND s.at>=? "
                         'AND p.sequence NOT IN (SELECT id FROM linkedin_sequences WHERE account IS NOT ?) ORDER BY s.at LIMIT ?',
                         (since, account_id, PREVIEW_HISTORY + 1)).fetchall()
    begins = db.execute(_BEGUN, (ids, since, PREVIEW_HISTORY + 1)).fetchall()
    inbox = db.execute(f'SELECT updated_at {_INBOX_SENDS} ORDER BY updated_at LIMIT ?',
                       (since, PREVIEW_HISTORY + 1)).fetchall() if _has(db, 'action_jobs') else []
    if len(history) + len(begins) + len(inbox) > PREVIEW_HISTORY:
        return {}, None
    for kind, stamp in history:
        sent[kind].append(stamp)
    for sid, stamp in begins:
        started[sid].append(stamp)
    inbox = [r[0] for r in inbox]
    lim = limits(db, account_id)

    def read(times, after, extra=()):
        n = len(times) - bisect_left(times, after)
        return n + len(extra) - bisect_left(extra, after), times[-1] if n else None

    times, next_id, now = {}, None, start
    gap = dt.timedelta(seconds=PASS_SECONDS)
    opens = {sid: s['trouble']['next'] for sid, s in live.items() if (s['trouble'] or {}).get('next')}  # its next try
    while lanes and remaining and now < end:
        stamp = _utc(now)
        next_at, best = end, None
        # Held sends don't block another lane. The first eligible lane head wins by the worker's due_at,id order.
        for lane, pending in lanes.items():
            sid, kind, first = lane
            head = pending[0]
            due = max(head[0], opens.get(sid, ''))
            if due > stamp:
                next_at = min(next_at, _at(due))
                continue
            if best is not None and best[0][:2] <= head[:2]:
                continue
            held = _gate(live[sid], kind, first, now, lambda: lim,
                         lambda since: read(sent[kind], since, inbox if kind == 'message' else ()),
                         lambda since: read(started[sid], since))
            if not held:
                best = head, lane
            elif held[0] == 'hours' and held[1] > stamp:
                opens[sid] = held[1]
                next_at = min(next_at, _at(held[1]))
            else:
                next_at = now + gap
        if best is None:
            now += max(1, -((now - next_at) // gap)) * gap
            continue
        (_, pid, i, person), lane = best
        sid, kind, first = lane
        heappop(lanes[lane])
        if not lanes[lane]:
            del lanes[lane]
        if next_id is None:
            next_id = pid
        if pid in remaining:
            times[pid] = stamp
            remaining.remove(pid)
        insort(sent[kind], stamp)
        if first:
            insort(started[sid], stamp)
        if kind == 'message':
            person['conversation'] = person['conversation'] or True
        else:
            person['invited_at'] = stamp
        s = live[sid]
        _, person['step'], person['due_at'] = _following(s, person, s['steps'][i]['key'], stamp)
        if person['step'] not in ('done', 'accept'):
            queue(person, False)
        now += gap
    return times, next_id


def gone(s, config):
    """Whether the LinkedIn account it was approved on isn't connected any more: it sends nothing until it is approved again."""
    return bool(config is not None and s['account'] and s['state'] != 'off' and not account(config, s['account']))


def _goes_on(s):
    """When a sequence that paused by itself goes on, in a sentence, or None when it waits for the owner (_may_look)."""
    why, known, t = s['why'], s['trouble'] or {}, i18n.t
    if s['state'] != 'paused' or why not in linkedin_trouble.LIFTS or s['approved'] != s['revision']:
        return None
    if why == 'signed-out':
        return t('It goes on by itself once LinkedIn is signed in.')
    if why == 'off':
        return t('It goes on by itself once {} is on.', '“' + t(services.SERVICES['linkedin']['does']) + '”') if known.get('paused') else None
    if not known.get('look'):
        return None
    when = i18n.locale_prefs.at_text(next_open(hours_of(s), max(_at(known['look']), _at(now_iso())).astimezone(local_tz())))
    return t('It goes on by itself {}.', when) if why == 'limit' else t('It tries again {}.', when)


def _shown(s, config):
    """Its state as the dashboard shows it: one whose account is gone waits for the owner's approval."""
    if not flag_on(s, config):
        return {'state': 'off', 'why': _why(s['why']), 'approved': s['approved'] == s['revision']}
    if gone(s, config):
        return {'state': 'paused', 'why': _why('gone'), 'approved': False}
    return {'state': s['state'], 'why': _why(s['why']), 'approved': s['approved'] == s['revision'], 'goes_on': _goes_on(s)}


def counts(db, sid):
    got = dict(db.execute('SELECT state,COUNT(*) FROM linkedin_welcome_people WHERE sequence=? GROUP BY state', (sid,)).fetchall())
    return {'waiting': got.get('waiting', 0), 'done': got.get('done', 0), 'stopped': got.get('stopped', 0) + got.get('expired', 0)}


def paused(db, account_id, config=None):
    """How many sequences this account's card says wait for the owner: paused with a reason, not by their own Pause, and
    those whose own account is gone."""
    return sum(flag_on(s, config) and (gone(s, config) or s['state'] == 'paused' and bool(s['why']) and s['account'] == account_id)
               for s in sequences(db))


def _next_send(db, s, at=None):
    """The overview's next planned send for one sequence, without forecasting the queue after it."""
    if s['state'] != 'on':
        return None
    at = max(_utc(_at(at or now_iso())), (s['trouble'] or {}).get('next') or '')
    cache, soonest = {}, None
    rows = db.execute(f'WITH first_sends AS ({_FIRST_SENDS} AND p.sequence=? GROUP BY s.person_id) '
                      'SELECT p.step,p.due_at,f.at IS NULL AS first FROM linkedin_welcome_people p LEFT JOIN first_sends f ON p.id=f.person_id '
                      f"WHERE p.sequence=? AND p.state='waiting' AND p.step!='accept' ORDER BY {SEND_ORDER} LIMIT 1000",
                      (s['id'], s['id']))
    for r in rows:
        i = _index(s, r['step'])
        if i is None:
            continue
        when = max(r['due_at'], at)
        if soonest is not None and when >= soonest:
            break
        kind, first = s['steps'][i]['type'], bool(r['first'])
        key = kind, first, when
        if key not in cache:
            cache[key] = gate(db, s, kind, first, when)
        held = cache[key]
        planned = held[1] if held else when
        soonest = min(soonest or planned, planned)
    return soonest


def people(db, sid, limit=200, order='started_at DESC,id DESC', values=()):
    """The people in it, newest first: name, step, state, next time, why stopped."""
    return [dict(r) for r in db.execute('SELECT id,slug,name,first_name,company,step,state,due_at,started_at,invited_at,accepted_at,why,invited_step,personal_line '
                                        f'FROM linkedin_welcome_people WHERE sequence=? ORDER BY {order} LIMIT ?', (sid, *values, limit))]


def in_order(db, sid, limit=1000):
    """The People window's order: who needs a personal line from the owner, then who goes next (the ones waiting for
    their accept after them), then who is done or stopped, the last one first."""
    asks = [r['id'] for r in db.execute("SELECT id,why FROM linkedin_welcome_people WHERE sequence=? AND state='stopped'", (sid,))
            if r['why'] in LINE_STOPS]
    return people(db, sid, limit, "CASE WHEN id IN (SELECT value FROM json_each(?)) THEN 0 WHEN state='waiting' THEN 1 ELSE 2 END,"
                                  "CASE WHEN state='waiting' THEN step='accept' END,CASE WHEN state='waiting' THEN due_at END,"
                                  "CASE WHEN state!='waiting' THEN updated_at END DESC,id", (json.dumps(asks),))


def _why(code):
    return i18n.t(WHY[code]) if code in WHY else None


def overview(db, connections=(), account_id=None, at=None, config=None):
    """The Sequences list: each with its counts and next send, the account-wide limits, and who may add people."""
    out = []
    for s in sequences(db):
        sends = flag_on(s, config) and not gone(s, config)
        out.append({'id': s['id'], 'name': s['name'], 'area': s['area'], **_shown(s, config),
                    'counts': counts(db, s['id']), 'next_at': _next_send(db, s, at) if sends else None})
    return {'sequences': out, 'limits': limits(db, account_id), 'limit_max': LIMIT_MAX,
            'connections': [{'id': c, 'name': n} for c, n in connections],
            'presets': [{'id': k, 'name': i18n.t(v)} for k, v in PRESETS.items()]}


def _messages(s, p):
    """What still goes to this person with their line in it, as it will be sent, for the People list: [{type, when, text}].
    What isn't known yet (LinkedIn's first name for them) stays in braces. Empty once nothing more goes."""
    if p['state'] != 'waiting' and p['why'] not in LINE_STOPS:
        return []
    known = {k: v or '{' + k + '}' for k, v in _given(p).items()}
    return [{'type': x['type'], 'when': x['when'], 'text': re.sub(r'\{([^{}]*)\}', lambda m: known.get(m[1], m[0]), x['text'])}
            for x in ahead(s, p) if 'personal_line' in variables(x['text'])]


def detail(db, sid, connections=(), at=None, config=None):
    """One sequence for its editor and people list."""
    s = get(db, sid)
    if not s:
        raise OwnerError('That sequence is gone.')
    times, next_id = _scheduled(db, s, at or now_iso(), config)
    if gone(s, config):
        times, next_id = {}, None
    plist, skips, steps = [], {}, s['steps']
    both = {k for x in joined(steps) if x.get('pair') for k in (x['key'], x['pair'])}  # one of the two always skips: no news
    no = lambda key: shown_at(steps, _index(s, key)) + 1 if _index(s, key) is not None else None  # noqa: E731
    for r in db.execute("SELECT w.person_id,w.step,w.why FROM linkedin_welcome_steps w JOIN linkedin_welcome_people p ON p.id=w.person_id "
                        "WHERE p.sequence=? AND w.outcome='skipped' AND w.kind IS NULL ORDER BY w.id", (sid,)):
        if no(r['step']) and r['step'] not in both:
            skips.setdefault(r['person_id'], []).append({'step_no': no(r['step']), 'why': r['why']})
    for p in in_order(db, sid):
        shown = {k: v for k, v in p.items() if k not in ('first_name', 'invited_step')}
        plist.append({**shown, 'messages': _messages(s, p), 'why': _why(p['why']),
                      'send_at': times.get(p['id']), 'sends_next': p['id'] == next_id,
                      'skipped': skips.get(p['id'], []),
                      'needs_line': p['state'] == 'waiting' and _needs_line(s, p),
                      **({'step_type': 'invite', 'step_no': no(invited(s, p))} if p['step'] == 'accept' else
                         {'step_type': next((x['type'] for x in joined(steps) + steps if x['key'] == p['step']), None), 'step_no': no(p['step'])})})
    plist.sort(key=lambda p: (0, '') if p['needs_line'] or p['why'] and p['messages'] else
               (1, p['send_at']) if p['send_at'] else (2, ''))
    return {**{k: v for k, v in s.items() if k != 'trouble'}, 'steps': joined(steps), **_shown(s, config),
            'counts': counts(db, sid), 'next_at': min(times.values(), default=None),
            'people': plist, 'limits': limits(db, s['account']), 'allowed': allowed(s, limits(db, s['account'])),
            'work_hours': {k: timeutil.WORK_HOURS[k] for k in ('days', 'start', 'end')}, 'note_max': NOTE_MAX, 'line_max': LINE_MAX, 'vars': VARS,
            'connections': [{'id': c, 'name': n} for c, n in connections]}


def activity_lines(db, limit):
    """Activity: each invite and message a sequence sent, or tried to, with how it went."""
    if not _has(db, 'linkedin_welcome_steps') or not _has(db, 'linkedin_sequences'):
        return []
    out = []
    for r in db.execute("SELECT s.*,p.name,p.slug,q.name seq FROM linkedin_welcome_steps s JOIN linkedin_welcome_people p ON p.id=s.person_id "
                        "LEFT JOIN linkedin_sequences q ON q.id=p.sequence WHERE s.kind IS NOT NULL ORDER BY s.at DESC,s.id DESC LIMIT ?", (limit,)):
        outcome, status = {'sent': ('done', i18n.t('Sent')), 'dry-run': ('done', i18n.t('Dry run')),
                           'skipped': ('refused', i18n.t(WHY.get(r['why'], 'Not needed'))), 'failed': ('failed', i18n.t('Failed'))}.get(
                               r['outcome'], ('failed', i18n.t('Unclear whether it went out')))
        who = r['name'] or r['slug']
        what = i18n.t('LinkedIn invite to {}', who) if r['kind'] == 'invite' else i18n.t('LinkedIn message to {}', who)
        out.append(activity_log._line('messages', f"welcome:{r['id']}", r['at'], what, outcome, status, where='LinkedIn',
                                      by=i18n.t('{}, approved once', r['seq']) if r['seq'] else i18n.t('A deleted LinkedIn sequence, approved once'),
                                      detail=activity_log._clip(r['text'] or '', 160) or None,
                                      # exactly what went, when the line above cuts it: a personal line may be in it
                                      **({'sent': {'log': r['text']}} if len(r['text'] or '') > 160 else {})))
    return out


activity_log.register('messages', activity_lines)
