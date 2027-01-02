"""Time drains: what the owner does again and again, counted in plain code (flag `time_drains`, off). No model, no notice,
nothing on any page: `assistant drains` shows the most frequent ones, read-only.

machine/routines/patterns.py works out what is on a rhythm afresh each time and forgets it. This keeps each time something was done
(time_drain_times), so work without a rhythm shows too. Only what the owner did themselves counts:

- chase: they wrote again in a conversation with one person, two days to three weeks after their own last message, nobody in between;
- forward: a mail passed on to one person;
- reply: their first answer in a thread to one person, by subject;
- sent: a new mail, by subject and who it goes to;
- todo: a to-do they closed as done, by its title (not one of a recurring to-do: that is covered already);
- skill: a Do it that followed the same skill.

A message counts once, as the first of these that fits. Everything stays on one account, so Work and Personal never mix.

What is kept is a hash of what recurs, when, and the id of the message or to-do: no name, no word of it. The names `assistant
drains` shows are read from the newest one at that moment. A message or to-do that goes takes its rows along (triggers), so
every delete reaches this. The Team Graph, Family answers and connected AIs have no way to it.

Once a day only what is new since the last time is read (time_drain_mark), in a process of its own (machine/steps_apart.py). The first
time that is all there is: SECONDS of reading every ten minutes until it has caught up. A message that comes in late, before one
already counted (history), has the one after it judged again."""
from __future__ import annotations

import collections
import datetime as dt
import json
import re
import time

from machine import feature_flags, mail_senders
from machine.kinds import CHAT, KINDS as KINDS_KNOWN
from machine.routines import patterns, work_only
from machine.store import findings
from machine.todos import recurring

FLAG = 'time_drains'
TAKEOVER = 'takeover'  # machine/routines/takeover.py sorts what is counted here, so its flag counts too
ALL = ['*']        # counted for every connection
KEEP_WEEKS = 52   # a year: what comes back each month shows itself over that long
SHOWN_DAYS = 56
BATCH = 4000   # message ids passed at a time
SECONDS = 4    # of reading in one step
QUIET = (1, 4)  # local hours the nightly work has to itself
AGAIN = (dt.timedelta(days=2), dt.timedelta(days=21))  # writing again this long after their own message is chasing
OFTEN, OFTEN_CHASE, WEEKS = 5, 3, 3  # how often, chasing, and in how many different weeks, before one would be worth bringing up
KINDS = ('chase', 'forward', 'reply', 'sent', 'todo', 'skill')
MAIL = 'gmail.message'  # Outlook's and IMAP mail are stored as this too
# The key that names a conversation, per kind; Teams' is in the clear too, its kind just doesn't say so
CHATS = {kind: k['conversation_key'] for kind, k in KINDS_KNOWN.items() if k['family'] == CHAT and k['conversation_key'] and k['timeline'] == 'chats'}
CHATS['teams.message'] = 'chat_id'
SCHEMA = (
    'CREATE TABLE IF NOT EXISTS time_drain_times(ref TEXT PRIMARY KEY,key TEXT NOT NULL,kind TEXT NOT NULL,account_id TEXT NOT NULL,at TEXT NOT NULL,'
    'event_id INTEGER,suggestion_id TEXT)',
    'CREATE INDEX IF NOT EXISTS time_drain_times_at ON time_drain_times(at)',
    'CREATE INDEX IF NOT EXISTS time_drain_times_event ON time_drain_times(event_id) WHERE event_id IS NOT NULL',
    'CREATE INDEX IF NOT EXISTS time_drain_times_todo ON time_drain_times(suggestion_id) WHERE suggestion_id IS NOT NULL',
    'CREATE TABLE IF NOT EXISTS time_drain_mark(id INTEGER PRIMARY KEY CHECK(id=1),event_id INTEGER NOT NULL,move_id INTEGER NOT NULL,use_id INTEGER NOT NULL,day TEXT)',
    'CREATE TRIGGER IF NOT EXISTS time_drain_event_deleted AFTER UPDATE OF deleted ON events WHEN new.deleted=1 BEGIN '
    'DELETE FROM time_drain_times WHERE event_id=new.id; END',
    'CREATE TRIGGER IF NOT EXISTS time_drain_event_gone AFTER DELETE ON events BEGIN DELETE FROM time_drain_times WHERE event_id=old.id; END',
    'CREATE TRIGGER IF NOT EXISTS time_drain_todo_gone AFTER DELETE ON suggestions BEGIN DELETE FROM time_drain_times WHERE suggestion_id=old.id; END')

# + before a column: read by the ids or the conversation, never by kind, account or time
NEW = ("SELECT id,account_id,kind,occurred_at,json_extract(metadata,'$.labels') labels,json_extract(metadata,'$.from_me') from_me,"
       "json_extract(metadata,'$.user_id') user_id,json_extract(metadata,'$.from') sender,json_extract(metadata,'$.thread_id') thread_id,"
       "json_extract(metadata,'$.chat_id') chat_id,json_extract(metadata,'$.channel_id') channel_id,json_extract(metadata,'$.conversation_id') conversation_id "
       "FROM events WHERE id>:after AND id<=:last AND deleted=0 AND +kind IN (SELECT value FROM json_each(:kinds)) AND +occurred_at>=:since "
       'AND (:work IS NULL OR +account_id IN (SELECT value FROM json_each(:work)))')
OPENED = 'SELECT id,account_id,kind,occurred_at,title,metadata FROM events WHERE id=? AND deleted=0'
THREAD = ("SELECT id,occurred_at,json_extract(metadata,'$.labels') labels,NULL from_me,NULL user_id,json_extract(metadata,'$.from') sender FROM events "
          "WHERE json_extract(metadata,'$.thread_id')=:key AND +account_id=:account AND deleted=0 ORDER BY +occurred_at,+id")
BEFORE = {
    'chat_id': "SELECT id,occurred_at,json_extract(metadata,'$.labels') labels,json_extract(metadata,'$.from_me') from_me,json_extract(metadata,'$.user_id') user_id,NULL sender "
               "FROM events WHERE json_extract(metadata,'$.chat_id')=:key AND +account_id=:account AND deleted=0 AND occurred_at<:at ORDER BY occurred_at DESC LIMIT 1",
    'channel_id': "SELECT id,occurred_at,json_extract(metadata,'$.labels') labels,json_extract(metadata,'$.from_me') from_me,json_extract(metadata,'$.user_id') user_id,NULL sender "
                  "FROM events WHERE json_extract(metadata,'$.channel_id')=:key AND +account_id=:account AND deleted=0 AND occurred_at<:at ORDER BY occurred_at DESC LIMIT 1",
    'conversation_id': "SELECT id,occurred_at,json_extract(metadata,'$.labels') labels,json_extract(metadata,'$.from_me') from_me,json_extract(metadata,'$.user_id') user_id,NULL sender "
                       "FROM events WHERE json_extract(metadata,'$.conversation_id')=:key AND +account_id=:account AND deleted=0 AND +occurred_at<:at ORDER BY +occurred_at DESC LIMIT 1"}
AFTER = {
    'chat_id': "SELECT id,occurred_at,json_extract(metadata,'$.labels') labels,json_extract(metadata,'$.from_me') from_me,json_extract(metadata,'$.user_id') user_id,NULL sender "
               "FROM events WHERE json_extract(metadata,'$.chat_id')=:key AND +account_id=:account AND deleted=0 AND occurred_at>:at ORDER BY occurred_at LIMIT 1",
    'channel_id': "SELECT id,occurred_at,json_extract(metadata,'$.labels') labels,json_extract(metadata,'$.from_me') from_me,json_extract(metadata,'$.user_id') user_id,NULL sender "
                  "FROM events WHERE json_extract(metadata,'$.channel_id')=:key AND +account_id=:account AND deleted=0 AND occurred_at>:at ORDER BY occurred_at LIMIT 1",
    'conversation_id': "SELECT id,occurred_at,json_extract(metadata,'$.labels') labels,json_extract(metadata,'$.from_me') from_me,json_extract(metadata,'$.user_id') user_id,NULL sender "
                       "FROM events WHERE json_extract(metadata,'$.conversation_id')=:key AND +account_id=:account AND deleted=0 AND +occurred_at>:at ORDER BY +occurred_at LIMIT 1"}
CLOSED = ("SELECT m.suggestion_id,m.at,s.title,s.account_ids FROM todo_moves m CROSS JOIN suggestions s ON s.id=m.suggestion_id "
          "WHERE m.id>:after AND m.id<=:last AND m.to_status='completed' AND m.at>=:since "
          "AND EXISTS(SELECT 1 FROM decisions d WHERE d.suggestion_id=s.id AND d.actor='owner') "
          "AND NOT EXISTS(SELECT 1 FROM recurring_cards c WHERE c.suggestion_id=s.id) "
          f'AND (:work IS NULL OR {work_only.TODO})')
FOLLOWED = ("SELECT u.suggestion_id,u.row_id,u.at,s.account_ids FROM memory_use u CROSS JOIN suggestions s ON s.id=u.suggestion_id "
            "WHERE u.id>:after AND u.id<=:last AND +u.purpose='run' AND +u.kind='skill' AND u.how='opened' AND +u.at>=:since "
            f'AND (:work IS NULL OR {work_only.TODO})')


def ensure(db):
    for sql in SCHEMA:
        db.execute(sql)


def _json(value, empty):
    try:
        found = json.loads(value) if isinstance(value, str) else value
    except ValueError:
        return empty
    return found if isinstance(found, type(empty)) else empty


def _utc(stamp):
    try:
        when = dt.datetime.fromisoformat(str(stamp).replace('Z', '+00:00'))
    except ValueError:
        return None
    return (when if when.tzinfo else when.replace(tzinfo=dt.timezone.utc)).astimezone(dt.timezone.utc)


def topic(text):
    """What a subject or title is about, without its dates and numbers; in any script (recurring.title_key keeps Latin letters only)."""
    text = str(text or '')
    if re.search(r'[^\W\d_\u0000-\u024f]', text):
        return ' '.join(re.findall(r'[^\W\d_]+', text.casefold()))
    found = recurring.title_key(text)
    return found if len(found) >= 4 else ''


class Look:
    """One reading, of a database it only reads."""

    def __init__(self, db, since, own, owner_ids, work=None):
        self.work = None if work is None else json.dumps(work)  # only these connections, for the takeover's flag alone
        self.db, self.since, self.own, self.owner_ids = db, since, {a.lower() for a in own}, set(owner_ids)
        self.judged, self.threads = {}, {}

    def mine(self, kind, r):
        labels = _json(r['labels'], [])
        if kind == MAIL:
            return 'DRAFT' not in labels and mail_senders.owner_sent({'labels': labels, 'from': r['sender']}, self.own)
        return bool(r['from_me']) or 'SENT' in labels or bool(r['user_id']) and r['user_id'] in self.owner_ids

    def thread(self, account, key):
        if (account, key) not in self.threads:
            self.threads[account, key] = self.db.execute(THREAD, {'account': account, 'key': key}).fetchall() if key else []
        return self.threads[account, key]

    def messages(self, after, last):
        self.threads.clear()
        for r in self.db.execute(NEW, {'after': after, 'last': last, 'kinds': json.dumps([MAIL, *CHATS]), 'since': self.since, 'work': self.work}).fetchall():
            if not self.mine(r['kind'], r):
                continue
            self.judge(r['id'])
            # Older than one that was counted before (history): the owner's next one there is judged again
            if r['kind'] == MAIL:
                later = [n for n in self.thread(r['account_id'], r['thread_id']) if (n['occurred_at'], n['id']) > (r['occurred_at'], r['id'])]
            else:
                column = CHATS[r['kind']]
                later = self.db.execute(AFTER[column], {'key': r[column], 'account': r['account_id'], 'at': r['occurred_at']}).fetchall() if r[column] else []
            for n in later:
                if n['id'] < r['id'] and self.mine(r['kind'], n):
                    self.judge(n['id'])

    def judge(self, event_id):
        """What this message of the owner's is one more of, or None: kept either way, so a message judged again loses what it was."""
        r = self.db.execute(OPENED, (event_id,)).fetchone()
        when = r and _utc(r['occurred_at'])
        if not when:
            return
        meta = _json(r['metadata'], {})
        found = self.mail(r, meta, when) if r['kind'] == MAIL else self.chat(r, meta, when)
        self.judged['e:%d' % event_id] = found and (patterns._key(found[0], r['account_id'], *found[1:]), found[0], r['account_id'], when.isoformat(timespec='seconds'), event_id, None)

    def again(self, before, when):
        at = _utc(before['occurred_at'])
        return bool(at) and AGAIN[0] <= when - at <= AGAIN[1]

    def mail(self, r, meta, when):
        to, copied = patterns._addresses(meta.get('to')), patterns._addresses(meta.get('cc'))
        others = [a for a in to if a not in self.own]
        if not others or mail_senders.automated(meta):
            return None
        one = others[0] if len(to) == 1 else None
        earlier = [n for n in self.thread(r['account_id'], meta.get('thread_id')) if (n['occurred_at'], n['id']) < (r['occurred_at'], r['id'])]
        if one and earlier and self.mine(MAIL, earlier[-1]) and self.again(earlier[-1], when):
            return 'chase', one
        title = str(r['title'] or '')
        if patterns._FWD.match(title):
            return ('forward', one) if one else None
        about = topic(patterns._RE.sub('', title))
        if not about:
            return None
        if patterns._RE.match(title) or meta.get('in-reply-to') or earlier:
            return ('reply', one, about) if one and not any(self.mine(MAIL, n) for n in earlier) else None
        return ('sent', about, *sorted({*to, *copied}))

    def chat(self, r, meta, when):
        """Only writing again counts in a chat, and only where there is one other person."""
        column = CHATS[r['kind']]
        key = str(meta.get(column) or '')
        if not key or meta.get('group') or meta.get('chat_kind') in ('group', 'meeting', 'channel') or key.endswith(('@g.us', '@broadcast', '@newsletter')) \
                or r['kind'] == 'slack.message' and not key.startswith('D'):
            return None
        before = self.db.execute(BEFORE[column], {'key': meta[column], 'account': r['account_id'], 'at': r['occurred_at']}).fetchone()
        return ('chase', key) if before and self.mine(r['kind'], before) and self.again(before, when) else None

    def todo(self, r, kind, ref, about):
        when, accounts = _utc(r['at']), _json(r['account_ids'], [])
        if when and about:
            account = str(accounts[0]) if accounts else ''
            self.judged[ref] = (patterns._key(kind, account, about), kind, account, when.isoformat(timespec='seconds'), None, r['suggestion_id'])

    def todos(self, moves, uses):
        """moves, uses: (after, last) ids of the to-dos' history and of the skills runs opened."""
        for r in self.db.execute(CLOSED, {'after': moves[0], 'last': moves[1], 'since': self.since, 'work': self.work}).fetchall():
            self.todo(r, 'todo', 't:' + r['suggestion_id'], topic(r['title']))
        for r in self.db.execute(FOLLOWED, {'after': uses[0], 'last': uses[1], 'since': self.since, 'work': self.work}).fetchall():
            self.todo(r, 'skill', f"s:{r['suggestion_id']}:{r['row_id']}", r['row_id'])


def look(db, mark, since, own, owner_ids, work=None, seconds=SECONDS):
    """What the owner did since mark ({'event_id', 'move_id', 'use_id'}), for at most this many seconds of reading (work: on these connections only):
    {'judged': {ref: a row's values, or None}, 'mark': where it got, 'done': whether that is everything}. Only reads."""
    until, it = time.monotonic() + seconds, Look(db, since, own, owner_ids, work)
    top = db.execute('SELECT max(id) FROM events').fetchone()[0] or 0
    at = min(mark['event_id'], top)
    while at < top:
        last = min(top, at + BATCH)
        it.messages(at, last)
        at = last
        if time.monotonic() >= until:
            break
    moved = db.execute('SELECT max(id) FROM todo_moves').fetchone()[0] or 0
    used = db.execute('SELECT max(id) FROM memory_use').fetchone()[0] or 0
    it.todos((mark['move_id'], moved), (mark['use_id'], used))
    return {'judged': it.judged, 'mark': {'event_id': at, 'move_id': moved, 'use_id': used}, 'done': at >= top}


def keep(db, found, day, now):
    """What a look found, written: a message or to-do that went meanwhile is left out. A time judged again is changed in place, so it stays
    the kind of work it was sorted under (machine/routines/takeover.py), which a delete would take along; one that is none any more goes."""
    db.execute('DELETE FROM time_drain_times WHERE ref IN (SELECT value FROM json_each(?))', (json.dumps([ref for ref, values in found['judged'].items() if not values]),))
    rows = [dict(zip(('ref', 'key', 'kind', 'account', 'at', 'event', 'todo'), (ref, *values))) for ref, values in found['judged'].items() if values]
    db.executemany('INSERT INTO time_drain_times(ref,key,kind,account_id,at,event_id,suggestion_id) SELECT :ref,:key,:kind,:account,:at,:event,:todo '
                   'WHERE EXISTS(SELECT 1 FROM events WHERE id=:event AND deleted=0) OR EXISTS(SELECT 1 FROM suggestions WHERE id=:todo) '
                   'ON CONFLICT(ref) DO UPDATE SET key=excluded.key,kind=excluded.kind,account_id=excluded.account_id,at=excluded.at,'
                   'event_id=excluded.event_id,suggestion_id=excluded.suggestion_id', rows)
    db.execute('DELETE FROM time_drain_times WHERE at<?', ((now - dt.timedelta(weeks=KEEP_WEEKS)).astimezone(dt.timezone.utc).isoformat(timespec='seconds'),))
    mark = found['mark']
    db.execute('INSERT OR REPLACE INTO time_drain_mark(id,event_id,move_id,use_id,day) VALUES(1,?,?,?,?)',
               (mark['event_id'], mark['move_id'], mark['use_id'], day if found['done'] else None))
    return len(rows)


def step(store, config, now, owner_ids=(), look_apart=None):
    """The day's count, or the next piece of the first one; None when there is nothing to do now. now: the owner's local time.
    look_apart: steps_apart.time_drains, which gives None when it couldn't look this time."""
    if not any(feature_flags.on(config, flag) for flag in (FLAG, TAKEOVER)) or QUIET[0] <= now.hour < QUIET[1]:
        return None
    day, work = now.date().isoformat(), None if feature_flags.on(config, FLAG) else work_only.accounts(config.get('accounts'))  # work that comes back is Work only
    with store.connect() as db:
        had = findings.state(db, TAKEOVER, 'year')
        counts = json.dumps(ALL if work is None else work)
        if (had or feature_flags.on(config, TAKEOVER)) and had != counts:  # which connections it counts is another thing now
            db.execute('BEGIN IMMEDIATE')
            if _wider(had, work):
                db.execute('UPDATE time_drain_mark SET event_id=0,move_id=0,use_id=0,day=NULL')
            findings.set_state(db, TAKEOVER, 'year', counts)
        row = db.execute('SELECT event_id,move_id,use_id,day FROM time_drain_mark WHERE id=1').fetchone()
    if row and row['day'] == day:
        return None
    mark = {name: row[name] if row else 0 for name in ('event_id', 'move_id', 'use_id')}
    given = (mark, (now - dt.timedelta(weeks=KEEP_WEEKS)).astimezone(dt.timezone.utc).isoformat(timespec='seconds'),
             sorted({str(a['email']).lower() for a in config.get('accounts') or [] if a.get('email')}), sorted(owner_ids), work)
    found = look_apart(store, *given) if look_apart else look_here(store, *given)
    if found is None:
        return None
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        return keep(db, found, day, now)


def _wider(had, work):
    """Whether a year back has to be looked at once more: never done (before it was 26 weeks), or not for all of these connections."""
    had = _json(had, []) if had else None
    return had is None or ALL != had and (work is None or not set(work) <= set(had))


def look_here(store, *given):
    with store.connect() as db:
        return look(db, *given)


# --- assistant drains ------------------------------------------------------------------------------------------------------

def _name(db, kind, r):
    """What the newest of these was, in its own words."""
    if r['suggestion_id']:
        if kind == 'skill':
            row = db.execute('SELECT name FROM skills WHERE slug=?', (r['ref'].rsplit(':', 1)[1],)).fetchone()
        else:
            row = db.execute('SELECT title FROM suggestions WHERE id=?', (r['suggestion_id'],)).fetchone()
        return ' '.join(str(row[0] if row else '').split())
    row = db.execute(OPENED, (r['event_id'],)).fetchone()
    if not row:
        return ''
    meta = _json(row['metadata'], {})
    if row['kind'] != MAIL:
        return ' '.join(str(meta.get('chat_name') or row['title'] or '').split())
    if kind == 'sent':
        return ' '.join(str(row['title'] or '').split())
    who = patterns._person(meta.get('to'))[1]
    return who if kind != 'reply' else f"{who}: {' '.join(patterns._RE.sub('', str(row['title'] or '')).split())}"


def report(db, now, tz, limit=10):
    """The most frequent of the last SHOWN_DAYS: {'days', 'ready' (the first count is done), 'counts': {kind: {times: how many
    recur that often}}, 'drains': [{kind, name, times, weeks, first, last, enough}]}. enough: often enough, in enough
    different weeks, to be worth bringing up. Only reads."""
    since = (now - dt.timedelta(days=SHOWN_DAYS)).astimezone(dt.timezone.utc).isoformat(timespec='seconds')
    groups = collections.defaultdict(list)
    for r in db.execute('SELECT ref,key,kind,at,event_id,suggestion_id FROM time_drain_times WHERE at>=? ORDER BY at', (since,)):
        groups[r['key']].append(r)
    counts, found = {kind: collections.Counter() for kind in KINDS}, []
    for rows in groups.values():
        kind, days = rows[0]['kind'], [_utc(r['at']).astimezone(tz).date() for r in rows]
        counts[kind][len(rows)] += 1
        weeks = len({d.isocalendar()[:2] for d in days})
        found.append({'kind': kind, 'times': len(rows), 'weeks': weeks, 'first': days[0].isoformat(), 'last': days[-1].isoformat(),
                      'enough': len(rows) >= (OFTEN_CHASE if kind == 'chase' else OFTEN) and weeks >= WEEKS, 'newest': rows[-1]})
    found.sort(key=lambda f: (f['enough'], f['times'], f['last']), reverse=True)
    mark = db.execute('SELECT day FROM time_drain_mark WHERE id=1').fetchone()
    return {'days': SHOWN_DAYS, 'ready': bool(mark and mark['day']), 'counts': {k: dict(sorted(c.items())) for k, c in counts.items() if c},
            'drains': [{'name': _name(db, f['kind'], f.pop('newest')), **f} for f in found[:limit]]}


SAID = {'chase': 'Wrote again to', 'forward': 'Forwarded to', 'reply': 'Answered', 'sent': 'Sent', 'todo': 'Did', 'skill': 'Do it with'}


def lines(found):
    if not found['drains']:
        return ['Nothing counted yet.']
    out = [f"The last {found['days']} days" + ('' if found['ready'] else ' (still counting: not everything is in yet)') + '. * = often enough to bring up']
    out += [f"{'*' if d['enough'] else ' '} {d['times']:>3} times in {d['weeks']} week{'s' if d['weeks'] != 1 else ''}, last {d['last']}  {SAID[d['kind']]} {d['name'][:80]}"
            for d in found['drains']]
    out += ['', 'How often things came back (times: how many):']
    return out + [f"  {kind:<8}" + ', '.join(f'{n}: {many}' for n, many in c.items()) for kind, c in found['counts'].items()]
