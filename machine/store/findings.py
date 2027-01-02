"""What the proactive work found before it is a to-do: one memory for the look back (machine/routines/look_further.py), what follows from
a change (machine/routines/consequences.py) and recurring work to take over (machine/routines/takeover.py).

To-dos already remember what was shown and what the owner said to it. This keeps the rest: what was found and not shown, why, and what rests.
Nothing in here is shown anywhere, and none of it has a way to the Team Graph, a Fleet, Family answers or a connected AI.

- findings: one matter. `state`: found (to check), waiting (passed, no room yet), shown (suggestion_id is its to-do; shown_at empty: that one was there already), dropped (the gate said
  no, `reason` says why in a code), resting (the owner's no). `text` is sealed JSON ({'title', 'why', 'step', 'line', 'quotes', ...}), gone as soon as
  a finding is dropped. `matter` is a hash of what it is about. `noes` counts the owner's noes, `no_at` the last.
- finding_events: the messages it rests on. `role`: NULL for what it was found in, RESTS for what the gate's words rest on besides, in other conversations.
- finding_state: how far each connection was looked at, the month's purse and which veins rest: a code by maker, connection and name.

- finding_parts: what a change affects, one row each. `id` is the part's own and never moves to another part; `n`, its place, can change with
  a new look. `text` sealed, `sure` certain or maybe, the message (`event_id`) or the record (`ref`: a code and an id) that says so, which
  version of its step was made (`revision`) and where it stands (`state`: PART_STATES). A part goes with its finding, and with its message.

Two tables more stand with who writes them: work_kinds and work_kind_items (takeover.py).

A message that goes takes its finding_events row along, and with it every finding not shown yet that rested on it; a shown one loses its
words, which may quote that message, and goes when no message of it is left. A to-do that goes takes its finding."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import logging
import re
import sqlite3
import uuid

import i18n
import timeutil
from machine import todo_areas, todo_states
from machine.mail_senders import addresses
from machine.store import row_sides, thread_rows
from machine.store.newer_messages import ROWS

LOG = logging.getLogger('personal-assistant')
FLAG = 'findings'  # doubles, caps and the gate for the three that run already (Connect the dots, What changed?, Discoveries)
FLAGS = ('look_further', 'consequences', 'takeover')  # one per finder
MAKERS = (*FLAGS, 'dots', 'what_changed', 'discover')
STATES = ('found', 'waiting', 'shown', 'dropped', 'resting')
OPEN_MOST = 3           # shown and not decided on: until the owner does, nothing new comes
FIRST_DAY, A_DAY, A_WEEK = 3, 1, 4
CHANGES_A_DAY = 2       # of maker consequences, outside the week's count: it has a date
CHANGES_OPEN = 4        # of maker consequences, not decided on: the next ones wait
OFFERS_A_WEEK = 1       # of maker takeover
STALE_DAYS = 7          # judged longer ago than this: judged again before it is shown
REST_AFTER, REST_DAYS = 3, 90  # so many noes in a row rest a vein
FORGET_DAYS = 400       # what was dropped or refused is remembered this long, as a hash and a code
UNCHECKED_DAYS = 60     # found, and never got its turn
CONVERSATION = 200      # messages of one conversation that are looked at for a to-do on it
PEOPLE_DAYS = 120       # closed to-dos with the same people count this far back
INCLUDED_MONTH, KEY_MONTH = 2.0, 1.5  # dollars a month for the three together: on Included AI, on a key paid per use
CHECKS_SHARE = 0.4      # of it, which reading older conversations never takes
LINE_CHARS = 140
RESTS = 'rests'
PART_STATES = ('open', 'sent', 'waiting', 'done', 'skipped')
SCHEMA = (
    'CREATE TABLE IF NOT EXISTS findings(id TEXT PRIMARY KEY,maker TEXT NOT NULL,vein TEXT NOT NULL,area TEXT NOT NULL,matter TEXT NOT NULL,'
    'state TEXT NOT NULL,value INTEGER,sure INTEGER,tie INTEGER NOT NULL DEFAULT 0,due TEXT,text TEXT,newest_at TEXT,found_at TEXT NOT NULL,'
    'looked_at TEXT,looks INTEGER NOT NULL DEFAULT 0,mark TEXT,shown_at TEXT,suggestion_id TEXT,reason TEXT,noes INTEGER NOT NULL DEFAULT 0,'
    'no_at TEXT,tokens INTEGER NOT NULL DEFAULT 0)',
    'CREATE INDEX IF NOT EXISTS findings_matter ON findings(matter)',
    'CREATE INDEX IF NOT EXISTS findings_state ON findings(state,maker)',
    'CREATE INDEX IF NOT EXISTS findings_todo ON findings(suggestion_id) WHERE suggestion_id IS NOT NULL',
    'CREATE TABLE IF NOT EXISTS finding_events(finding_id TEXT NOT NULL,event_id INTEGER NOT NULL,role TEXT,PRIMARY KEY(finding_id,event_id)) WITHOUT ROWID',
    'CREATE INDEX IF NOT EXISTS finding_events_event ON finding_events(event_id)',
    "CREATE TABLE IF NOT EXISTS finding_state(maker TEXT NOT NULL,account_id TEXT NOT NULL DEFAULT '',name TEXT NOT NULL,value TEXT,at TEXT NOT NULL,"
    'PRIMARY KEY(maker,account_id,name)) WITHOUT ROWID',
    'CREATE TRIGGER IF NOT EXISTS finding_event_deleted AFTER UPDATE OF deleted ON events WHEN new.deleted=1 BEGIN '
    'DELETE FROM finding_events WHERE event_id=new.id; END',
    'CREATE TRIGGER IF NOT EXISTS finding_event_gone AFTER DELETE ON events BEGIN DELETE FROM finding_events WHERE event_id=old.id; END',
    'CREATE TRIGGER IF NOT EXISTS finding_loses_event AFTER DELETE ON finding_events BEGIN '
    "DELETE FROM findings WHERE id=old.finding_id AND (state IN ('found','waiting') OR NOT EXISTS(SELECT 1 FROM finding_events WHERE finding_id=old.finding_id)); "
    'UPDATE findings SET text=NULL WHERE id=old.finding_id; END',
    'CREATE TRIGGER IF NOT EXISTS finding_gone AFTER DELETE ON findings BEGIN DELETE FROM finding_events WHERE finding_id=old.id; END',
    'CREATE TRIGGER IF NOT EXISTS finding_todo_gone AFTER DELETE ON suggestions BEGIN DELETE FROM findings WHERE suggestion_id=old.id; END',
    'CREATE TABLE IF NOT EXISTS finding_parts(id TEXT PRIMARY KEY,finding_id TEXT NOT NULL,n INTEGER NOT NULL,text TEXT,sure TEXT NOT NULL,event_id INTEGER,'
    "ref TEXT,revision INTEGER NOT NULL DEFAULT 1,state TEXT NOT NULL DEFAULT 'open',at TEXT NOT NULL)",
    'CREATE INDEX IF NOT EXISTS finding_parts_finding ON finding_parts(finding_id,n)',
    'CREATE INDEX IF NOT EXISTS finding_parts_event ON finding_parts(event_id) WHERE event_id IS NOT NULL',
    'CREATE TRIGGER IF NOT EXISTS finding_part_event_deleted AFTER UPDATE OF deleted ON events WHEN new.deleted=1 BEGIN '
    'DELETE FROM finding_parts WHERE event_id=new.id; END',
    'CREATE TRIGGER IF NOT EXISTS finding_part_event_gone AFTER DELETE ON events BEGIN DELETE FROM finding_parts WHERE event_id=old.id; END',
    'CREATE TRIGGER IF NOT EXISTS finding_parts_gone AFTER DELETE ON findings BEGIN DELETE FROM finding_parts WHERE finding_id=old.id; END')


def ensure(db):
    for sql in SCHEMA:
        db.execute(sql)


def _rows(db, event_ids):
    return [(r, json.loads(r['metadata'] or '{}')) for r in db.execute(
        'SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at,id',
        (json.dumps([int(i) for i in event_ids or ()]),))]


def _conversation(row, m):
    """(its key, its Slack thread) where one conversation is one matter: an email thread, a Slack thread. None for a chat, which holds everything
    two people talk about: there only the same messages are the same matter."""
    if row['kind'] == 'gmail.message' and m.get('thread_id'):
        return str(m['thread_id']), ''
    if row['kind'] == 'slack.message' and m.get('channel_id') and m.get('thread_ts'):
        return str(m['channel_id']), str(m['thread_ts'])
    return None


def _together(db, rows):
    """The messages in the same conversations as these, without them: the newest CONVERSATION of each."""
    out, read = set(), set()
    for row, m in rows:
        place = _conversation(row, m)
        if not place or (row['account_id'], *place) in read:
            continue
        read.add((row['account_id'], *place))
        field = 'channel_id' if place[1] else 'thread_id'
        for e in db.execute(ROWS[field, thread_rows.short(db, field, place[0]), False], (row['account_id'], row['kind'], '', '9999', place[0], CONVERSATION)):
            theirs = json.loads(e['metadata'] or '{}') if place[1] else {}
            if not place[1] or place[1] in (theirs.get('thread_ts'), theirs.get('ts')):
                out.add(e['id'])
    return out - {row['id'] for row, _ in rows}


def known(db, area, event_ids, people=()):
    """What is there already on the matter of these messages, in any state: [{'what': 'todo' or 'finding', 'id', 'status', 'at', 'same':
    'event', 'conversation' or 'people', 'area'}], the closest first. Look here before any model is asked. people: graph ids it is about; a to-do that
    only shares those (open, or closed lately) may be another matter: that is for the judge, never for code.
    area: only of that one, as Work and Personal never mix. None: of any, to know that the matter is taken, never to show or to add to."""
    return [k for k in _known(db, area, event_ids, people) if area is None or k['area'] in (None, area)]


def _known(db, area, event_ids, people):
    rows = _rows(db, event_ids)
    found, accounts = {}, row_sides.known(db)
    side = lambda todo: row_sides.todo_side(db, todo, accounts) if accounts else None  # noqa: E731
    for same, ids in (('event', [row['id'] for row, _ in rows]), ('conversation', _together(db, rows))):
        asked = json.dumps(sorted(ids))
        for r in db.execute('SELECT DISTINCT s.id,s.status,s.created_at FROM ref_suggestion_events r CROSS JOIN suggestions s ON s.id=r.suggestion_id '
                            'WHERE r.ref IN (SELECT value FROM json_each(?))', (asked,)):
            found.setdefault(('todo', r['id']), {'what': 'todo', 'id': r['id'], 'status': r['status'], 'at': r['created_at'], 'same': same, 'area': side(r['id'])})
        for r in db.execute('SELECT DISTINCT f.id,f.state,f.area,coalesce(f.no_at,f.shown_at,f.looked_at,f.found_at) at FROM finding_events x CROSS JOIN findings f ON f.id=x.finding_id '
                            'WHERE x.event_id IN (SELECT value FROM json_each(?))', (asked,)):
            found.setdefault(('finding', r['id']), {'what': 'finding', 'id': r['id'], 'status': r['state'], 'at': r['at'], 'same': same, 'area': r['area']})
    if people:
        since = (_time(_now()) - dt.timedelta(days=PEOPLE_DAYS)).isoformat()
        for r in db.execute('SELECT s.id,s.status,s.created_at FROM suggestions s WHERE (s.status IN (SELECT value FROM json_each(?)) OR s.created_at>=?) AND EXISTS('
                            'SELECT 1 FROM ref_suggestion_events r CROSS JOIN events e ON e.id=r.ref WHERE r.suggestion_id=s.id AND (e.side IS NULL OR e.side=?) AND ('
                            'EXISTS(SELECT 1 FROM graph_events g WHERE g.node_id IN (SELECT value FROM json_each(?)) AND g.event_id=r.ref AND g.direct=1) OR '
                            'EXISTS(SELECT 1 FROM graph_history_events g WHERE g.node_id IN (SELECT value FROM json_each(?)) AND g.event_id=r.ref AND g.direct=1))) '
                            'ORDER BY s.created_at DESC LIMIT 40', (json.dumps(todo_states.OPEN), since, area, *[json.dumps(list(people))] * 2)):
            found.setdefault(('todo', r['id']), {'what': 'todo', 'id': r['id'], 'status': r['status'], 'at': r['created_at'], 'same': 'people', 'area': side(r['id'])})
    return list(found.values())


def _now():
    return timeutil.now()


def _time(text):
    return dt.datetime.fromisoformat(str(text))


def _later(row, than):
    """Whether this message came after that moment. Older mail that is only now brought in says nothing new."""
    return not than or _time(row['occurred_at']) > _time(than)


def _matter(rows, said):
    """A hash of what it is about: what its maker says, else the first thread among its messages, else the oldest message."""
    place = next(((row['account_id'], row['kind'], *at) for row, m in rows if (at := _conversation(row, m))), None)
    return hashlib.sha256(json.dumps(said or place or rows[0][0]['id'], default=str).encode()).hexdigest()[:32]


def add(db, maker, vein, area, text, event_ids, value, sure, matter=None, due=None, tie=False):
    """Keeps a finding (state `found`) and gives its id, or None when the matter rests, was refused for good or is there already.
    text: {'title', 'why', 'step', 'line' (the gate's one sentence), 'quotes': [{'event_id', 'quote'}], ...}. matter: what it is about, when the
    messages alone don't say it (a change's own key). due: the day it is tied to. In the caller's write transaction.

    After a no, of the owner (Not needed) or of the gate, a matter comes back only with a message newer than that no, and after a second
    no of the owner never. Whether that message gives a new reason is the judge's to say."""
    event_ids = list(dict.fromkeys(int(i) for i in event_ids))
    rows = _rows(db, event_ids)
    settle(db)
    if maker not in MAKERS or not rows or len(rows) != len(event_ids) or resting(db, maker, vein):
        return None
    key, newest = _matter(rows, matter), rows[-1][0]
    old = db.execute('SELECT * FROM findings WHERE matter=? AND maker=? ORDER BY found_at DESC LIMIT 1', (key, maker)).fetchone()
    there = [] if matter else [k for k in known(db, None, event_ids) if not old or k['id'] not in (old['id'], old['suggestion_id'])]
    for k in there:
        if k['what'] == 'todo' and k['status'] in todo_states.CLOSED:
            shut = db.execute("SELECT max(created_at) FROM decisions WHERE suggestion_id=? AND choice IN ('complete','reject')", (k['id'],)).fetchone()[0]
            if not _later(newest, shut or k['at']):
                return None
        elif k['what'] == 'finding':
            other = db.execute('SELECT state,noes FROM findings WHERE id=?', (k['id'],)).fetchone()
            if other['state'] in ('found', 'waiting', 'shown') or other['noes'] > 1 or not _later(newest, k['at']):
                return None
    if old:
        if old['state'] in ('found', 'waiting') or old['noes'] > 1:
            return None
        if not _later(newest, old['no_at'] or old['looked_at'] or old['shown_at'] or old['found_at']):
            return None
        if old['state'] == 'shown' and old['reason'] is None:  # the owner still has to look at it: its to-do is the place for news
            return None
    stamp, fid = _now(), old['id'] if old else uuid.uuid4().hex[:16]
    values = (vein, area, 'found', int(value or 0), int(bool(sure)), int(bool(tie)), due, json.dumps(text, ensure_ascii=False), newest['occurred_at'])
    if old:  # the same matter again: its noes stay with it
        db.execute('UPDATE findings SET vein=?,area=?,state=?,value=?,sure=?,tie=?,due=?,text=?,newest_at=?,found_at=?,looked_at=NULL,shown_at=NULL,'
                   'suggestion_id=NULL,reason=NULL WHERE id=?', (*values, stamp, fid))
    else:
        db.execute('INSERT INTO findings(vein,area,state,value,sure,tie,due,text,newest_at,id,maker,matter,found_at) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)',
                   (*values, fid, maker, key, stamp))
    db.executemany('INSERT OR IGNORE INTO finding_events(finding_id,event_id) VALUES(?,?)', [(fid, i) for i in event_ids])
    return fid


def looked(db, finding_id, ok, value=None, sure=None, reason=None, text=None, tokens=0):
    """What the gate said of a finding: waiting for room, or dropped, when its words go at once and a code stays."""
    if ok:
        row = db.execute('SELECT text FROM findings WHERE id=?', (finding_id,)).fetchone()
        if not row:
            return
        kept = {**json.loads(row['text'] or '{}'), **(text or {})}
        db.execute("UPDATE findings SET state='waiting',value=?,sure=?,reason=NULL,text=?,looked_at=?,looks=looks+1,tokens=tokens+? WHERE id=?",
                   (int(value or 0), int(bool(sure)), json.dumps(kept, ensure_ascii=False), _now(), tokens, finding_id))
    else:
        db.execute("UPDATE findings SET state='dropped',reason=?,text=NULL,looked_at=?,looks=looks+1,tokens=tokens+? WHERE id=?",
                   (str(reason or 'no')[:40], _now(), tokens, finding_id))


def settle(db):
    """Takes over what the owner said to the to-dos made from findings. `reason` of a shown one: NULL while it waits for them, else `taken`, or
    `closed` when it ended without their word. Not needed rests the matter, and so many in a row (REST_AFTER) rest their vein; an Undo of
    it counts as if it was never said."""
    rows = db.execute("SELECT f.id,f.maker,f.vein,f.state,f.noes,f.shown_at,s.id todo,s.status FROM findings f LEFT JOIN suggestions s ON s.id=f.suggestion_id "
                      "WHERE f.suggestion_id IS NOT NULL AND (f.state='shown' AND f.reason IS NULL OR f.state='resting' OR f.state='shown' AND s.status=?)",
                      (todo_states.REJECTED,)).fetchall()
    for r in rows:
        count = _count if r['shown_at'] else lambda *_: None  # what joined a to-do that was there: the owner's word is on that one, not on this vein
        if r['state'] == 'resting':
            if r['status'] != todo_states.REJECTED:
                db.execute("UPDATE findings SET state='shown',reason=NULL,noes=max(0,noes-1),no_at=NULL WHERE id=?", (r['id'],))
                count(db, r['maker'], r['vein'], -1)
            continue
        if r['status'] == todo_states.REJECTED:
            said = db.execute("SELECT created_at FROM decisions WHERE suggestion_id=? AND choice='reject' ORDER BY rowid DESC LIMIT 1", (r['todo'],)).fetchone()
            if said:
                db.execute("UPDATE findings SET state='resting',reason='not_needed',noes=noes+1,no_at=? WHERE id=?", (said['created_at'], r['id']))
                count(db, r['maker'], r['vein'], 1)
            else:
                db.execute("UPDATE findings SET reason='closed' WHERE id=?", (r['id'],))
        elif not unasked(db, r['todo']):
            db.execute("UPDATE findings SET reason='taken' WHERE id=?", (r['id'],))
            count(db, r['maker'], r['vein'], 0)
        elif r['status'] == todo_states.COMPLETED:
            done = db.execute("SELECT 1 FROM decisions WHERE suggestion_id=? AND choice='complete' AND source<>'assistant' LIMIT 1", (r['todo'],)).fetchone()
            db.execute('UPDATE findings SET reason=? WHERE id=?', ('taken' if done else 'closed', r['id']))
            if done:
                count(db, r['maker'], r['vein'], 0)


def state(db, maker, name, account_id=''):
    """A value of finding_state, None without."""
    row = db.execute('SELECT value FROM finding_state WHERE maker=? AND account_id=? AND name=?', (maker, account_id, name)).fetchone()
    return row['value'] if row else None


def set_state(db, maker, name, value, account_id=''):
    db.execute('INSERT INTO finding_state(maker,account_id,name,value,at) VALUES(?,?,?,?,?) ON CONFLICT(maker,account_id,name) DO UPDATE SET '
               'value=excluded.value,at=excluded.at', (maker, account_id, name, None if value is None else str(value), _now()))


def drop_state(db, maker, name, account_id=''):
    db.execute('DELETE FROM finding_state WHERE maker=? AND account_id=? AND name=?', (maker, account_id, name))


def _count(db, maker, vein, step):
    """Noes in a row of a vein: 1 more, 1 back (an Undo, which also ends a rest it began), 0 after a yes."""
    noes = 0 if not step else max(0, int(state(db, maker, 'noes:' + vein) or 0) + step)
    set_state(db, maker, 'noes:' + vein, noes)
    if step > 0 and noes >= REST_AFTER:
        set_state(db, maker, 'rest:' + vein, (_time(_now()) + dt.timedelta(days=REST_DAYS)).isoformat())
    elif step < 0 and noes < REST_AFTER:
        set_state(db, maker, 'rest:' + vein, None)


def resting(db, maker, vein):
    until = state(db, maker, 'rest:' + vein)
    if not until:
        return False
    if _time(until) > _time(_now()):
        return True
    set_state(db, maker, 'rest:' + vein, None)
    set_state(db, maker, 'noes:' + vein, 0)
    return False


def room(db, maker, now):
    """How many more this maker may show now. What follows from a change has its own counts, as it has a date: a day's, and how many
    may wait for the owner. The rest share one: so many
    waiting for the owner at most, the first day FIRST_DAY, after that A_DAY and A_WEEK, where the week also has the to-dos of Connect the dots,
    What changed? and Discoveries."""
    day, seven = ((_time(now) - dt.timedelta(days=n)).astimezone(dt.timezone.utc).isoformat() for n in (1, 7))
    n = db.execute("SELECT sum(maker='consequences' AND shown_at>=:day) AS changes,sum(maker<>'consequences' AND shown_at>=:day) AS today,"
                   "sum(maker<>'consequences' AND shown_at>=:week) AS week,sum(maker='takeover' AND shown_at>=:week) AS offers,"
                   "sum(maker<>'consequences' AND state='shown' AND reason IS NULL) AS waiting,min(CASE WHEN maker<>'consequences' THEN shown_at END) AS first,sum(maker='consequences' AND state='shown' AND reason IS NULL) AS changes_open "
                   'FROM findings WHERE shown_at IS NOT NULL', {'day': day, 'week': seven}).fetchone()
    if maker == 'consequences':
        return max(0, min(CHANGES_A_DAY - (n['changes'] or 0), CHANGES_OPEN - (n['changes_open'] or 0)))
    left_open = OPEN_MOST - (n['waiting'] or 0)
    if not n['first'] or _time(n['first']) > _time(now) - dt.timedelta(days=1):
        rest = FIRST_DAY - (n['today'] or 0)
    else:
        there = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name IN ('opportunity_items','discover_finds')")}  # made when they first run
        week = n['week'] or 0
        if 'opportunity_items' in there:
            week += db.execute('SELECT count(*) FROM opportunity_items WHERE created_at>=?', (seven,)).fetchone()[0]
        if 'discover_finds' in there:
            week += db.execute('SELECT count(*) FROM discover_finds WHERE created_at>=?', (seven,)).fetchone()[0]
        rest = min(A_DAY - (n['today'] or 0), A_WEEK - week)
    if maker == 'takeover':
        rest = min(rest, OFFERS_A_WEEK - (n['offers'] or 0))
        left_open -= bool(soon(db, 'look_further', now))  # the last place is for what has a day
    return max(0, min(left_open, rest))


def shown_since(db, since):
    """To-dos made from findings since then that share the week's count."""
    return db.execute("SELECT count(*) FROM findings WHERE maker<>'consequences' AND shown_at>=?", (since,)).fetchone()[0]


def covered(db, event_ids):
    """Whether one to-do or finding already has the thread or the message of every one of these: then it is the same matter and not a tie between
    several. What came back after the owner's no or Done with something newer isn't covered by that."""
    rows, left = _rows(db, event_ids), None
    for row, m in rows:
        here = {(k['what'], k['id']) for k in known(db, None, [row['id']]) if k['status'] not in (*todo_states.CLOSED, 'resting', 'dropped') or not _later(rows[-1][0], k['at'])}
        left = here if left is None else left & here
    return bool(left)


def _purse(config):
    """Dollars a month, or None where words cost nothing."""
    import models
    from machine.admin import cost
    if models.included(config):
        return INCLUDED_MONTH
    return None if cost.free(config, None, models.openclaw_model(config) or '') else KEY_MONTH


def left(db, config):
    """Dollars left in this month's purse, the three together; infinite on a plan or a model at home, where the week's share holds them back."""
    most = _purse(config)
    return float('inf') if most is None else max(0.0, most - float(state(db, 'all', 'purse:' + _now()[:7]) or 0))


def kept_for_checks(db, config):
    """Whether what is left this month is the part that checks and shows what was found already: reading on then waits for the next month."""
    return left(db, config) <= CHECKS_SHARE * (_purse(config) or 0)


def reserve(db, config, tokens_in, tokens_out, model):
    """Takes what a turn may cost from the purse before it is asked: the dollars, or None when there is no room for it. In a write transaction, so two at
    once never share the last of it. `spend` settles it (held); what nobody settles, as the app stopped halfway, stays counted as spent."""
    dollars = _dollars(config, tokens_in, tokens_out, model)
    if dollars and left(db, config) < dollars:
        return None
    _take(db, dollars)
    return dollars


def spend(db, config, tokens_in, tokens_out, model, held=0.0):
    """Takes a turn's tokens from the purse, less what was held for it (reserve); gives the dollars it was. In a write transaction."""
    dollars = _dollars(config, tokens_in, tokens_out, model)
    _take(db, dollars - held)
    return dollars


def _dollars(config, tokens_in, tokens_out, model):
    from machine.admin import cost
    price = cost.price(config, model or '') if _purse(config) is not None else (0, 0)
    return (tokens_in * price[0] + tokens_out * price[1]) / 1e6


def _take(db, dollars):
    if dollars:
        name = 'purse:' + _now()[:7]
        set_state(db, 'all', name, round(max(0.0, float(state(db, 'all', name) or 0) + dollars), 6))
        db.execute("DELETE FROM finding_state WHERE maker='all' AND name LIKE 'purse:%' AND name<>?", (name,))


def from_run(db, maker, vein, area, event_ids, suggestion_id, matter):
    """A to-do that came from a run of its own (machine/routines/takeover_offer.py), not through `show`: it counts as shown, in the same caps. Its finding's id."""
    key, stamp = hashlib.sha256(json.dumps(matter).encode()).hexdigest()[:32], _now()
    old = db.execute('SELECT id FROM findings WHERE matter=? AND maker=?', (key, maker)).fetchone()
    fid = old['id'] if old else uuid.uuid4().hex[:16]
    if not old:
        db.execute("INSERT INTO findings(vein,area,state,value,sure,tie,newest_at,id,maker,matter,found_at) VALUES(?,?,'shown',3,1,0,?,?,?,?,?)", (vein, area, stamp, fid, maker, key, stamp))
    db.execute("UPDATE findings SET state='shown',reason=NULL,shown_at=?,suggestion_id=?,looked_at=? WHERE id=?", (stamp, suggestion_id, stamp, fid))
    db.executemany('INSERT OR IGNORE INTO finding_events(finding_id,event_id) VALUES(?,?)', [(fid, i) for i in event_ids])
    return fid


def show(app, finding_id, key, steps=None, quiet=True, ahead=True):
    """Makes the to-do of a finding that passed the gate, or adds its messages to the open one on the same matter: its id, or None when there is
    no room or it isn't true any more. The only way from a finding to a to-do, which is in the finding's own area; one of the other area on the
    same matter gets nothing added, and then there is no second. key: the to-do's own dedupe key. quiet: no notification.
    ahead: prepared by itself, in the budget for that. Pressed twice or cut off halfway, it makes one: all of it is one transaction."""
    store = app.store
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        settle(db)
        row = db.execute("SELECT * FROM findings WHERE id=? AND state='waiting'", (finding_id,)).fetchone()
        if not row or not row['text'] or _time(row['looked_at']) < _time(_now()) - dt.timedelta(days=STALE_DAYS) or resting(db, row['maker'], row['vein']):
            return None
        ids = [r[0] for r in db.execute('SELECT x.event_id FROM finding_events x JOIN events e ON e.id=x.event_id WHERE x.finding_id=? ORDER BY e.occurred_at DESC,e.id DESC', (finding_id,))]
        text = json.loads(row['text'])
        is_open = _on_a_todo(db, finding_id, ids)
        there = next((k for k in is_open if k['area'] in (None, row['area'])), None)
        if is_open and not there and row['maker'] != 'consequences':  # the owner has it on a to-do of the other area. A change has a date: it gets its own
            looked(db, finding_id, False, reason='has_todo')
            return None
        if not there and room(db, row['maker'], _now()) < 1:
            return None
        db.execute('SAVEPOINT shown')
        try:
            if there:
                card = db.execute('SELECT title,body,event_ids FROM suggestions WHERE id=?', (there['id'],)).fetchone()
                sid = there['id']
                if not set(ids) <= set(json.loads(card['event_ids'] or '[]')):
                    store.suggest(key, card['title'][:90], card['body'][:700], ids, match=True, card_id=sid, quiet=True, _db=db)
                if row['maker'] == 'consequences':  # its parts hang on that to-do. No shown_at: it made none, so it counts in no cap
                    db.execute("UPDATE findings SET state='shown',shown_at=NULL,suggestion_id=?,reason=NULL,looked_at=? WHERE id=?", (sid, _now(), finding_id))
                else:
                    db.execute("UPDATE findings SET state='dropped',reason='has_todo',text=NULL,looked_at=? WHERE id=?", (_now(), finding_id))
            else:
                body = '\n'.join(x for x in (text.get('why'), text.get('step')) if x)
                made = store.suggest(key, text['title'], body, ids, due=row['due'], ahead=ahead, quiet=quiet, **_placed(app, db, row['area'], ids), _db=db)
                sid = made['id']
                db.execute("UPDATE findings SET state='shown',shown_at=?,suggestion_id=?,reason=NULL WHERE id=?", (_now(), sid, finding_id))
            db.execute('RELEASE shown')
        except (sqlite3.Error, ValueError, KeyError, TypeError) as error:  # OwnerError is one: evidence the owner keeps out of to-dos
            db.execute('ROLLBACK TO shown')
            db.execute('RELEASE shown')
            LOG.warning('finding not shown error=%s', type(error).__name__)
            looked(db, finding_id, False, reason='refused')
            return None
        return sid


def _on_a_todo(db, finding_id, ids):
    """The open to-dos on this matter: on a conversation it was found in, or on the very message its words rest on. Not that last one when it is another
    finding's to-do: two matters may rest on a third message."""
    rests = {r[0] for r in db.execute('SELECT event_id FROM finding_events WHERE finding_id=? AND role=?', (finding_id, RESTS))}
    todos = lambda of: [k for k in known(db, None, of) if k['what'] == 'todo' and k['status'] in todo_states.OPEN]  # noqa: E731
    out = todos([i for i in ids if i not in rests])
    return out + [k for k in (todos(sorted(rests)) if rests else ()) if k['same'] == 'event' and k['id'] not in {o['id'] for o in out}
                  and not db.execute('SELECT 1 FROM findings WHERE suggestion_id=?', (k['id'],)).fetchone()]


def _placed(app, db, area, ids):
    """Store.suggest's own words for the area: Personal, the one company of its messages, or Work."""
    if area == todo_areas.PERSONAL:
        return {'personal': True}
    accounts = getattr(app.store, 'accounts', None) or []
    came = {r[0] for r in db.execute('SELECT DISTINCT account_id FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))}
    firms = {todo_areas.area_of_account(a) for a in accounts if a.get('id') in came} & {c['id'] for c in todo_areas.owner_companies(accounts)}
    return {'company': firms.pop()} if len(firms) == 1 else {'private_area': todo_areas.WORK}


def best(db, maker=None, state='waiting'):
    """The ids of what waits for room (or, `found`, for the gate), the best first: its value, a day within two weeks, a tie, then one
    that comes with something finished (the gate's `ready`, which never outweighs a bigger matter), then the newest. `ready` is read here and not in
    SQL, which sees `text` only sealed (machine/message_seal.py); so is a `day` in `soon`."""
    near = (_time(_now()) + dt.timedelta(days=14)).date().isoformat()
    rows = db.execute("SELECT id,text,value*4+(due IS NOT NULL AND due<=?2)*4+tie*2 AS worth,sure FROM findings WHERE state=?3 AND (?1 IS NULL OR maker=?1) ORDER BY sure DESC,newest_at DESC,id", (maker, near, state))
    return [r['id'] for r in sorted(rows, key=lambda r: -(r['worth'] + bool(_text(r).get('ready'))))]


def _text(row):
    return json.loads(row['text'] or '{}')


def soon(db, maker, now, days=14, state='waiting', area=None):
    """The ids of those whose own day (`day` in their text) is near: from today, the nearest first."""
    today = _time(now).date()
    first, last = today.isoformat(), (today + dt.timedelta(days=days)).isoformat()
    rows = db.execute('SELECT id,text FROM findings WHERE maker=?1 AND state=?2 AND (?3 IS NULL OR area=?3) ORDER BY value DESC,newest_at DESC,id', (maker, state, area))
    dated = [(day, r['id']) for r in rows if (day := _text(r).get('day')) and first <= day <= last]
    return [i for _, i in sorted(dated, key=lambda d: d[0])]


def belongs(db, finding_id, event_ids):
    """Messages of other conversations that its words rest on, which the gate saw: part of it from now on. It goes with them, its to-do opens them, and it is as
    new as the newest of them. In the caller's write transaction."""
    asked = json.dumps([int(i) for i in event_ids])
    db.execute('INSERT OR IGNORE INTO finding_events(finding_id,event_id,role) SELECT ?,id,? FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (finding_id, RESTS, asked))
    db.execute('UPDATE findings SET newest_at=max(newest_at,(SELECT max(e.occurred_at) FROM finding_events x CROSS JOIN events e ON e.id=x.event_id WHERE x.finding_id=?1)) WHERE id=?1', (finding_id,))


def part_of_another(db, finding_id):
    """The id of another matter, waiting or shown, that is this one from its other side: what one was found in is part of the other. None when there is none:
    two matters may both rest on a third message."""
    row = db.execute("SELECT f.id FROM finding_events x JOIN finding_events y ON y.event_id=x.event_id JOIN findings f ON f.id=y.finding_id JOIN findings own ON own.id=x.finding_id "
                     "WHERE x.finding_id=? AND f.id<>own.id AND f.maker=own.maker AND f.area=own.area AND f.state IN ('waiting','shown') AND (x.role IS NULL OR y.role IS NULL) "
                     "ORDER BY f.state='waiting',f.id LIMIT 1", (finding_id,)).fetchone()
    return row[0] if row else None


def one_of(db, finding_id, other):
    """This finding is another one from its other side (part_of_another): that one keeps its messages, while it still waits, and this one goes."""
    if db.execute("SELECT 1 FROM findings WHERE id=? AND state='waiting'", (other,)).fetchone():
        belongs(db, other, [r[0] for r in db.execute('SELECT event_id FROM finding_events WHERE finding_id=?', (finding_id,))])
    looked(db, finding_id, False, reason='has_todo')


def gives_way(db, maker, vein, event_ids):
    """Takes out a guess of this vein nobody looked at yet, for something that says more about one of its messages."""
    db.execute("DELETE FROM findings WHERE maker=? AND vein=? AND state='found' AND id IN (SELECT finding_id FROM finding_events WHERE event_id IN (SELECT value FROM json_each(?)))",
               (maker, vein, json.dumps(list(event_ids))))


def people_of(db, event_ids, most=8):
    """The graph people these messages are directly with, the closest first."""
    asked = json.dumps(list(event_ids))
    return [r[0] for r in db.execute("SELECT n.id FROM graph_nodes n WHERE n.kind='person' AND n.id IN (SELECT node_id FROM graph_events WHERE direct=1 AND event_id IN (SELECT value FROM json_each(?)) "
                                     'UNION SELECT node_id FROM graph_history_events WHERE direct=1 AND event_id IN (SELECT value FROM json_each(?))) ORDER BY n.strength DESC,n.id LIMIT ?',
                                     (asked, asked, most))]


def addresses_of(db, finding_ids, own, most=20):
    """The mail addresses these findings' messages are from and to, without the owner's own."""
    out = {}
    for (meta,) in db.execute('SELECT e.metadata FROM json_each(?) f JOIN finding_events x ON x.finding_id=f.value JOIN events e ON e.id=x.event_id ORDER BY f.key,e.occurred_at DESC',
                              (json.dumps(list(finding_ids)),)):
        meta = json.loads(meta or '{}')
        out.update({a.lower(): 1 for key in ('from', 'to') for _, a in addresses(meta.get(key)) if re.fullmatch(r'[^\s{}()"]+@[^\s{}()"]+', a)})
    return [a for a in out if a not in {str(o).lower() for o in own}][:most]


def beside(db, area, finding_id, people, most=8):
    """[{'title', 'status'}] of the other findings with these people that passed the gate and wait for room: to-dos in all but name."""
    asked = json.dumps(list(people))
    rows = db.execute("SELECT f.text FROM findings f WHERE f.state='waiting' AND f.area=? AND f.id<>? AND EXISTS(SELECT 1 FROM finding_events x WHERE x.finding_id=f.id AND ("
                      'EXISTS(SELECT 1 FROM graph_events g WHERE g.event_id=x.event_id AND g.direct=1 AND +g.node_id IN (SELECT value FROM json_each(?))) OR '
                      'EXISTS(SELECT 1 FROM graph_history_events g WHERE g.event_id=x.event_id AND g.direct=1 AND +g.node_id IN (SELECT value FROM json_each(?))))) '
                      'ORDER BY f.looked_at DESC LIMIT ?', (area, finding_id, asked, asked, most)).fetchall()
    return [{'title': title, 'status': 'open'} for r in rows if (title := json.loads(r['text'] or '{}').get('title'))]


def prune(db):
    """The nightly cleaning: a no is forgotten after FORGET_DAYS, and what was found and never got its turn goes after UNCHECKED_DAYS."""
    at = _time(_now())
    db.execute("DELETE FROM findings WHERE state IN ('dropped','resting') AND coalesce(no_at,looked_at,found_at)<?", ((at - dt.timedelta(days=FORGET_DAYS)).isoformat(),))
    db.execute("DELETE FROM findings WHERE state IN ('found','waiting') AND found_at<?", ((at - dt.timedelta(days=UNCHECKED_DAYS)).isoformat(),))


def keep_parts(db, finding_id, parts):
    """Writes what a change affects after a look: [{'id' (None for a new one), 'text', 'sure', 'event_id', 'ref'}], in the order to show them.
    One that keeps its id keeps its state; one sent, done or skipped is never taken away. Gives their ids. In the caller's write transaction."""
    old = {r['id']: r for r in db.execute('SELECT * FROM finding_parts WHERE finding_id=? ORDER BY n', (finding_id,))}
    ids, stamp = [], _now()
    for n, part in enumerate(parts, 1):
        pid, text = part.get('id'), json.dumps(part['text'], ensure_ascii=False)
        was = old.pop(pid, None) if pid else None
        if pid and not was:
            raise ValueError('part_id')
        if was:
            db.execute('UPDATE finding_parts SET n=?,text=?,sure=?,event_id=?,ref=?,revision=revision+?,at=? WHERE id=?',
                       (n, text, part['sure'], part.get('event_id'), part.get('ref'), int(was['text'] != text), stamp, pid))
        else:
            pid = uuid.uuid4().hex[:16]
            db.execute('INSERT INTO finding_parts(id,finding_id,n,text,sure,event_id,ref,at) VALUES(?,?,?,?,?,?,?,?)',
                       (pid, finding_id, n, text, part['sure'], part.get('event_id'), part.get('ref'), stamp))
        ids.append(pid)
    for pid, was in old.items():
        if was['state'] == 'open':
            db.execute('DELETE FROM finding_parts WHERE id=?', (pid,))
        else:
            ids.append(pid)
            db.execute('UPDATE finding_parts SET n=? WHERE id=?', (len(ids), pid))
    return ids


def clear(store, maker, do=False, a_time=100):
    """Takes away what a finder made and the owner never touched, for good: its to-dos close as The Machine's own (with Undo for a day), what
    it found goes, and where it was, so a next look begins anew. What the owner decided on stays, with their noes and what rests. Counts only:
    {'todos', 'found', 'left_out', 'kept_todos', 'kept_noes', 'done'}. do: without it nothing is written. In short writes, each whole by itself."""
    out = {'todos': 0, 'found': 0, 'left_out': 0, 'kept_todos': 0, 'kept_noes': 0, 'done': do}
    with store.connect() as db:
        if do:
            db.execute('BEGIN IMMEDIATE')
            settle(db)
        rows = db.execute('SELECT id,state,noes,suggestion_id,shown_at FROM findings WHERE maker=?', (maker,)).fetchall()
    for r in rows:
        if r['state'] != 'shown' or not r['shown_at']:
            continue
        with store.connect() as db:
            if do:
                db.execute('BEGIN IMMEDIATE')
            if do and store.clash_gone(db, r['suggestion_id'], 'cleared', kind=maker.replace('_', '-'), reason=i18n.t('The Machine took back what it found in older messages')):
                db.execute('DELETE FROM findings WHERE id=?', (r['id'],))
                out['todos'] += 1
            else:
                out['todos' if not do and store.clash_untouched(db, r['suggestion_id']) else 'kept_todos'] += 1
    out['kept_noes'] = sum(r['state'] == 'resting' or r['state'] == 'dropped' and r['noes'] > 0 for r in rows)
    for name, states in (('found', ('found', 'waiting')), ('left_out', ('dropped',))):
        ids = [r['id'] for r in rows if r['state'] in states and not r['noes']]
        out[name] = len(ids)
        for n in range(0, len(ids) if do else 0, a_time):
            with store.connect() as db:
                db.execute("DELETE FROM findings WHERE id IN (SELECT value FROM json_each(?)) AND state IN ('found','waiting','dropped') AND noes=0", (json.dumps(ids[n:n + a_time]),))
    if do:
        with store.connect() as db:
            db.execute("DELETE FROM finding_state WHERE maker=? AND name NOT LIKE 'noes:%' AND name NOT LIKE 'rest:%'", (maker,))
    return out


def part_state(db, part_id, state):
    """Where a part stands now (PART_STATES); True when it changed. A skip goes through skip_part."""
    if state not in PART_STATES:
        raise ValueError('state is one of PART_STATES')
    return db.execute('UPDATE finding_parts SET state=?,at=? WHERE id=? AND state<>?', (state, _now(), part_id, state)).rowcount > 0


# What Chat, the welcome and the robot read of a to-do that was made from a finding

def _of(db, suggestion_id):
    return db.execute("SELECT * FROM findings WHERE suggestion_id=? ORDER BY found_at DESC LIMIT 1", (suggestion_id,)).fetchone()


def made(db, suggestion_ids):
    """Which of these to-dos `show` made: their own words say what was last said and when, and nobody asked the owner yet. Not work that comes back: that is prepared as the owner does it."""
    return {r[0] for r in db.execute('SELECT suggestion_id FROM findings WHERE shown_at IS NOT NULL AND maker<>? AND suggestion_id IN (SELECT value FROM json_each(?))',
                                     ('takeover', json.dumps(list(suggestion_ids))))}


def parts(db, suggestion_id):
    """[{'id', 'n', 'text', 'sure', 'state'}] in their order, [] for a to-do without. Keep the id, never the place: a new look can change it."""
    return [{**dict(r), 'text': json.loads(r['text'] or 'null')} for r in db.execute(
        'SELECT p.id,p.n,p.text,p.sure,p.state FROM findings f CROSS JOIN finding_parts p ON p.finding_id=f.id WHERE f.suggestion_id=? ORDER BY p.n', (suggestion_id,))]


def skip_part(app, part_id):
    """The one way to skip a part, for a tap, voice and typing alike. Cancels nothing that was sent and approves nothing. True when it is skipped."""
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        db.execute("UPDATE finding_parts SET state='skipped',at=? WHERE id=? AND state='open'", (_now(), part_id))
        return db.execute("SELECT 1 FROM finding_parts WHERE id=? AND state='skipped'", (part_id,)).fetchone() is not None


def line(db, suggestion_id):
    """One sentence of at most 140 characters that says the finding, in the owner's language, or None. It goes with the finding's words."""
    row = _of(db, suggestion_id)
    said = json.loads(row['text']).get('line') if row and row['text'] else None
    return said if isinstance(said, str) and 0 < len(said) <= LINE_CHARS else None


def unasked(db, suggestion_id):
    """True for a to-do `show` made, until the owner presses Do it or Start preparing on it."""
    made = db.execute('SELECT 1 FROM findings WHERE suggestion_id=? AND shown_at IS NOT NULL LIMIT 1', (suggestion_id,)).fetchone()
    return bool(made) and not db.execute(
        "SELECT 1 FROM decisions WHERE suggestion_id=? AND choice IN ('accept','other') AND source<>'assistant' LIMIT 1", (suggestion_id,)).fetchone()
