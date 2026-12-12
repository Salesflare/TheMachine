"""The owner's goals: found in their own words, asked about one question at a time, kept next to what was learned.

An experiment, off by default (config `goals`): with it off nothing here runs, no model is asked and the dashboard shows
nothing of it (state.goals is None).

Found (find), once a week (EVERY_DAYS) on a work day within the owner's hours, after the first look:

- what it reads: the owner's own messages (Store.own_messages: sent mail, their own chat messages, quoted history cut),
  the facts they told about themselves (about no one, with a side) and their recurring to-dos, per area (work,
  personal), never across. Someone else's words never go in: a quote has to be in the owner's own text;
- skipped without a model when an area has fewer than MIN_MESSAGES messages, nothing changed since the last run, or
  WAITING proposals already wait for the owner;
- one turn per area labels what it sees: a goal, an obligation, an interest, someone else's goal, a one-off plan;
- in code, quality or nothing: a goal with confidence 3, at least two quotes that are in the owner's own texts, from two
  messages on different days (or a message and a fact), and not like a goal already kept, declined or removed;
- a second turn checks each one that passed, with only its own messages: the owner's own aim, worked on over time, not
  a duty or an interest. At most one new proposal per area per run.

Nothing found becomes a to-do. A proposal is a question on What I've learned, asked one step at a time and never more
than one a day (ASK_GAP_HOURS): "Is this something you're actively trying to achieve?", then how important it is, then
what success would look like. A No declines it for good. The owner also adds, edits, completes and removes goals there.

Used, once confirmed (active): as context for the review and the weekly opportunities pass, in their own area, and for
one weekly-recap line when an important goal went quiet (neglected), at most one goal every NUDGE_GAP_DAYS and the same
goal at most every NUDGE_AGAIN_DAYS."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import uuid

import timeutil
from machine.owner_error import OwnerError
from machine.store import row_sides
from machine.store.facts import suggestion_scope, terms
from machine.text import quoted_in

SCHEMA = '''
CREATE TABLE IF NOT EXISTS goals(id INTEGER PRIMARY KEY,text TEXT NOT NULL,area TEXT NOT NULL,status TEXT NOT NULL,step TEXT,
  importance TEXT,success TEXT,evidence TEXT NOT NULL DEFAULT '[]',source TEXT NOT NULL,created_at TEXT NOT NULL,updated_at TEXT NOT NULL,
  answered_at TEXT,confirmed_at TEXT,done_at TEXT,nudged_at TEXT);
CREATE TABLE IF NOT EXISTS goal_runs(id TEXT PRIMARY KEY,started_at TEXT NOT NULL,finished_at TEXT,status TEXT NOT NULL,
  read INTEGER,proposed INTEGER,inputs TEXT,error TEXT);
'''
FLAG = 'goals'
AREAS = ('work', 'personal')
EVERY_DAYS = 7
STALE_HOURS = 2
TIMEOUT = 180
MESSAGES = 160          # the owner's own messages read per run (both areas)
MIN_MESSAGES = 8        # fewer in an area: too little to tell a goal from a passing remark
MESSAGE_CHARS = 400
FACTS_SHOWN = 30
RECURRING_SHOWN = 15
WAITING = 2             # proposals waiting for the owner: no new run until they answer
PER_AREA = 1            # new proposals per area per run
TEXT_MAX = 90
ASK_GAP_HOURS = 20      # the next question waits this long after the owner's last answer
STEPS = ('active', 'importance', 'success')
IMPORTANCE = ('high', 'medium', 'low')
DONE_SHOWN_DAYS = 90
SIMILAR = 0.5           # share of words two goals have in common to be the same goal
# The one nudge: an important goal (high) confirmed at least QUIET_DAYS ago, with to-dos on it before and none in the last
# QUIET_DAYS; never the same goal again within NUDGE_AGAIN_DAYS, and no goal at all within NUDGE_GAP_DAYS of the last.
QUIET_DAYS = 21
ACTIVITY_DAYS = 120
ACTIVITY_MIN = 2
NUDGE_AGAIN_DAYS = 42
NUDGE_GAP_DAYS = 14
KINDS = ('goal', 'obligation', 'interest', 'someone_else', 'plan')


def now():
    return timeutil.stamp()


def on(config):
    return (config or {}).get(FLAG) is True


def ensure(db):
    db.executescript(SCHEMA)


def _iso(current):
    return current.isoformat(timespec='seconds')


def due(db, current=None):
    """A run is due: none started in the last EVERY_DAYS, none running (one stuck past STALE_HOURS is closed), and
    fewer than WAITING proposals wait for the owner."""
    ensure(db)
    current = current or timeutil.clock()
    db.execute("UPDATE goal_runs SET status='error',error='stale',finished_at=? WHERE status='running' AND started_at<?",
               (_iso(current), _iso(current - dt.timedelta(hours=STALE_HOURS))))
    if db.execute("SELECT 1 FROM goal_runs WHERE status='running'").fetchone():
        return False
    if db.execute("SELECT count(*) FROM goals WHERE status='proposed'").fetchone()[0] >= WAITING:
        return False
    last = db.execute('SELECT max(started_at) FROM goal_runs').fetchone()[0]
    return not last or last <= _iso(current - dt.timedelta(days=EVERY_DAYS))


def begin(db, current=None):
    ensure(db)
    run_id = uuid.uuid4().hex[:16]
    db.execute("INSERT INTO goal_runs(id,started_at,status) VALUES(?,?,'running')", (run_id, current or now()))
    return run_id


def finish(db, run_id, read, proposed, inputs=None, error=None, status=None):
    db.execute('UPDATE goal_runs SET finished_at=?,status=?,read=?,proposed=?,inputs=?,error=? WHERE id=?',
               (now(), status or ('error' if error else 'done'), read, proposed, inputs, error, run_id))


# What a run reads, in plain code ---------------------------------------------------------------------------------------

def inputs(db, messages, accounts):
    """{area: {'messages': [...], 'facts': [...], 'recurring': [...]}}: the owner's own messages (Store.own_messages
    items) by the area of their account, the facts about the owner themselves with a side, and recurring to-dos."""
    out = {area: {'messages': [], 'facts': [], 'recurring': []} for area in AREAS}
    for m in messages:
        text = ' '.join(str(m.get('text') or '').split())
        if text:
            out[suggestion_scope([m.get('account')], accounts)]['messages'].append(dict(m, text=text[:MESSAGE_CHARS]))
    tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    if {'facts', 'fact_about'} <= tables:
        columns = {r[1] for r in db.execute('PRAGMA table_info(facts)')}
        if 'side' in columns:
            kind = "AND coalesce(f.kind,'fact')='fact' " if 'kind' in columns else ''
            for r in db.execute('SELECT f.id,f.text,f.side,f.suggestion_id FROM facts f WHERE f.removed_at IS NULL ' + kind +
                                'AND NOT EXISTS(SELECT 1 FROM fact_about a WHERE a.fact_id=f.id AND a.removed_at IS NULL) '
                                'ORDER BY f.id DESC LIMIT ?', (FACTS_SHOWN * 4,)):
                side = row_sides.fact_side(db, r, accounts)  # a fact of no known side goes nowhere
                if side in out and len(out[side]['facts']) < FACTS_SHOWN:
                    out[side]['facts'].append({'id': r['id'], 'text': ' '.join(str(r['text']).split())[:300]})
    if 'recurring_series' in tables:
        for r in db.execute('SELECT text,work FROM recurring_series WHERE stopped_at IS NULL ORDER BY updated_at DESC LIMIT 60'):
            items = out['work' if r['work'] else 'personal']['recurring']
            if len(items) < RECURRING_SHOWN:
                items.append(' '.join(str(r['text']).split())[:120])
    return out


def fingerprint(found):
    """What a run read, as one hash: the same as the last run's means nothing new to read."""
    keys = sorted((area, 'm', m['id']) for area, x in found.items() for m in x['messages'])
    keys += sorted((area, 'f', f['id']) for area, x in found.items() for f in x['facts'])
    return hashlib.sha256(json.dumps(keys).encode()).hexdigest()[:24]


def last_inputs(db):
    row = db.execute("SELECT inputs FROM goal_runs WHERE status IN ('done','same') AND inputs IS NOT NULL ORDER BY started_at DESC LIMIT 1").fetchone()
    return row['inputs'] if row else None


# The turns ---------------------------------------------------------------------------------------------------------------

DEFINITION = '''A goal here is an outcome the owner themselves chose and is actively working toward over weeks or months, with an
end they can reach: run a first marathon, raise a seed round, learn Spanish well enough to work in it, move house before the
summer, get a certification, launch a product. It shows when the owner, in their own words, comes back to it over time:
plans it, reports progress on it, makes room for it.

Not a goal:
- an obligation: something recurring or owed that never ends (taxes, a weekly report, school runs, paying bills, answering
  customers, a job's normal duties);
- an interest: something the owner likes or follows with no end in view (cycling, AI news, cooking, a favorite team);
- someone else's goal, even when the owner writes about it or cheers them on (a friend's marathon, a client's targets, a
  colleague's promotion, a child's exams);
- a one-off plan or task (book a dentist, send a quote, a single trip), a wish said once in passing, a joke, something
  already done.'''


def _source_blocks(x):
    lines = []
    for n, m in enumerate(x['messages'], 1):
        to = f" to {m['to']}" if m.get('to') else ''
        subject = f" | {m['subject']}" if m.get('subject') else ''
        lines.append(f"M{n} ({m.get('source') or 'message'}, {m.get('date') or ''}{to}{subject}): {m['text']}")
    for n, f in enumerate(x['facts'], 1):
        lines.append(f"F{n} (a fact the owner told): {f['text']}")
    return '\n'.join(lines)


def find_prompt(area, x, kept, language='English'):
    """The labeling turn for one area: what in the owner's own words is a goal, and what is something else."""
    recurring = '\n'.join(f'- {r}' for r in x['recurring']) or '- none'
    known = '\n'.join(f'- {g}' for g in kept) or '- none'
    shape = ('{"items": [{"kind": "goal", "text": "the goal, verb first, at most 80 characters", "confidence": 3, '
             '"quotes": [{"source": "M4", "quote": "exact words"}, {"source": "M17", "quote": "exact words"}]}, '
             '{"kind": "interest", "text": "...", "confidence": 2, "quotes": [...]}]}')
    return f'''Weekly background task of a personal assistant. Below are messages its owner wrote themselves ({area} side only),
and facts they told about themselves. Find the goals the owner is actively pursuing, and label what only looks like one.
{DEFINITION}

Precision matters far more than recall: a wrong goal is worse than a missed one. Use confidence 3 only when the owner's
own words in at least two separate messages (or a message and a fact) show them working toward it themselves.
Every item quotes its sources with exact words copied from them (M or F numbers). Skip anything already known.
Write text in {language}, about the owner without "you" or "I" (for example "Run a first marathon"). No em dashes.
Answer JSON only: {shape}

Recurring to-dos the owner has (obligations, not goals):
{recurring}

Goals already known or turned down:
{known}

The owner's own words:
{_source_blocks(x)}'''


def check_prompt(area, items, language='English'):
    """The second turn: each candidate with only the messages it quotes."""
    blocks = []
    for n, (item, said) in enumerate(items, 1):
        lines = '\n'.join(f'  - {s}' for s in said)
        blocks.append(f'G{n}: {item["text"]}\n  The owner wrote:\n{lines}')
    shape = '{"G1": {"goal": true, "owner": true, "why": "at most 120 characters"}, "G2": {"goal": false, "owner": true, "why": "..."}}'
    return f'''Check for a personal assistant ({area} side). Each candidate below was read from messages its owner wrote.
{DEFINITION}

For each: goal is true only when it is a goal as defined (not an obligation, interest, one-off plan or passing wish), and
owner is true only when it is the owner's own aim, not someone they write to or about. When unsure, say false.
Write why in {language}. Answer JSON only: {shape}

{chr(10).join(blocks)}'''


def answers(text):
    text = str(text or '')
    try:
        data = json.loads(text[text.find('{'):text.rfind('}') + 1])
    except ValueError:
        return {}
    return data if isinstance(data, dict) else {}


def _words(text):
    return set(terms(text))


def similar(a, b):
    one, two = _words(a), _words(b)
    return bool(one and two) and len(one & two) / min(len(one), len(two)) >= SIMILAR


def check(item, x, kept, dropped):
    """The candidate as kept ({'text', 'evidence': [{'source', 'quote', 'date'}], 'said': [their messages]}), or None.
    In code: a goal with confidence 3, two or more quotes in the owner's own texts from two messages on different days
    (or a message and a fact), and not like a goal already known."""
    def drop(why):
        dropped[why] = dropped.get(why, 0) + 1
    if not isinstance(item, dict) or item.get('kind') != 'goal':
        if isinstance(item, dict) and item.get('kind') in KINDS:
            drop(str(item['kind']))
        return None
    if item.get('confidence') != 3:
        return drop('confidence')
    text = ' '.join(str(item.get('text') or '').split()).rstrip('.')
    if not 6 <= len(text) <= TEXT_MAX:
        return drop('text')
    sources = {f'M{n}': m for n, m in enumerate(x['messages'], 1)} | {f'F{n}': f for n, f in enumerate(x['facts'], 1)}
    evidence, said, seen = [], [], set()
    for q in item.get('quotes') or []:
        if not isinstance(q, dict):
            continue
        source = str(q.get('source') or '').strip()
        where = sources.get(source)
        found = quoted_in(q.get('quote'), where['text']) if where else None
        if not found:
            return drop('quote')  # a quote not in the owner's own text: maybe someone else's words
        if source in seen:
            continue
        seen.add(source)
        evidence.append({'source': source[0], 'quote': found, 'date': where.get('date') if source[0] == 'M' else None})
        said.append(where['text'])
    days = {e['date'] for e in evidence if e['source'] == 'M'}
    facts = sum(e['source'] == 'F' for e in evidence)
    if len(evidence) < 2 or not (len(days) >= 2 or days and facts):
        return drop('thin')
    if any(similar(text, k) for k in kept):
        return drop('known')
    return {'text': text, 'evidence': [{'quote': e['quote'], 'date': e['date']} for e in evidence], 'said': said}


def find(found, kept, ask, language='English', dropped=None):
    """[{'area', 'text', 'evidence'}]: at most PER_AREA new proposals per area. found: inputs(); kept: known(), each
    area's goals kept, declined or removed; ask(prompt) -> the model's answer."""
    dropped = {} if dropped is None else dropped
    out = []
    for area in AREAS:
        x = found.get(area)
        if not x or len(x['messages']) < MIN_MESSAGES:
            continue
        mine = kept.get(area, [])
        labeled = answers(ask(find_prompt(area, x, mine, language))).get('items')
        passed = []
        for item in labeled if isinstance(labeled, list) else []:
            p = check(item, x, mine + [c['text'] for c in passed], dropped)
            if p:
                passed.append(p)
        if not passed:
            continue
        verdict = answers(ask(check_prompt(area, [(p, p['said']) for p in passed], language)))
        made = 0
        for n, p in enumerate(passed, 1):
            v = verdict.get(f'G{n}')
            if not (isinstance(v, dict) and v.get('goal') is True and v.get('owner') is True):
                dropped['second_check'] = dropped.get('second_check', 0) + 1
                continue
            if made < PER_AREA:
                out.append({'area': area, 'text': p['text'], 'evidence': p['evidence']})
                made += 1
    return out


# Kept ----------------------------------------------------------------------------------------------------------------

def known(db):
    """{area: [text]} of every goal there is, whatever its status: never proposed again in its area. Each area only
    sees its own, so a Work goal never reaches the Personal turn or blocks a Personal goal."""
    ensure(db)
    out = {area: [] for area in AREAS}
    for area, text in db.execute('SELECT area,text FROM goals ORDER BY id'):
        out.setdefault(area, []).append(text)
    return out


def propose(db, found, current=None):
    """Keeps what find found as proposals; returns how many."""
    ensure(db)
    at = current or now()
    have = known(db)
    made = 0
    for p in found:
        if any(similar(p['text'], k) for k in have.get(p['area'], [])):
            continue
        db.execute("INSERT INTO goals(text,area,status,step,evidence,source,created_at,updated_at) VALUES(?,?,'proposed','active',?,'found',?,?)",
                   (p['text'], p['area'], json.dumps(p['evidence'][:4], ensure_ascii=False), at, at))
        have.setdefault(p['area'], []).append(p['text'])
        made += 1
    return made


def _row(db, goal_id):
    try:
        goal_id = int(goal_id)
    except (TypeError, ValueError):
        raise OwnerError('That goal is gone') from None
    row = db.execute('SELECT * FROM goals WHERE id=?', (goal_id,)).fetchone()
    if not row or row['status'] == 'removed':
        raise OwnerError('That goal is gone')
    return row


def answer(db, goal_id, step, value, current=None):
    """The owner's answer to the question on a goal. step must be the one asked (a second tap on an old question does
    nothing). active: yes or no; importance: high, medium or low; success: their words, or empty to skip."""
    ensure(db)
    row = _row(db, goal_id)
    at = current or now()
    if row['step'] != step or step not in STEPS:
        return dict(row)
    if step == 'active':
        if value not in ('yes', 'no'):
            raise OwnerError('Answer yes or no')
        if value == 'no':
            db.execute("UPDATE goals SET status='declined',step=NULL,answered_at=?,updated_at=? WHERE id=?", (at, at, row['id']))
        else:
            db.execute("UPDATE goals SET status='active',step='importance',answered_at=?,confirmed_at=?,updated_at=? WHERE id=?",
                       (at, at, at, row['id']))
    elif step == 'importance':
        if value not in IMPORTANCE:
            raise OwnerError('Pick how important it is')
        db.execute("UPDATE goals SET importance=?,step='success',answered_at=?,updated_at=? WHERE id=?", (value, at, at, row['id']))
    else:
        text = ' '.join(str(value or '').split())[:240] or None
        db.execute('UPDATE goals SET success=?,step=NULL,answered_at=?,updated_at=? WHERE id=?', (text, at, at, row['id']))
    return dict(db.execute('SELECT * FROM goals WHERE id=?', (row['id'],)).fetchone())


def change(db, op, args, current=None):
    """The owner's own change: add (text, area), edit (id, text, and success when given), done, reopen or remove (id)."""
    ensure(db)
    at = current or now()
    if op == 'add':
        text = ' '.join(str(args.get('text') or '').split())[:TEXT_MAX * 2]
        if not text:
            raise OwnerError('Write the goal first')
        area = args.get('area') if args.get('area') in AREAS else 'personal'
        # theirs from the start: confirmed, and how important it is asked later, as for one found
        cur = db.execute("INSERT INTO goals(text,area,status,step,source,created_at,updated_at,confirmed_at) VALUES(?,?,'active','importance','owner',?,?,?)",
                         (text, area, at, at, at))
        return cur.lastrowid
    row = _row(db, args.get('id'))
    if op == 'edit':
        text = ' '.join(str(args.get('text') or '').split())[:TEXT_MAX * 2]
        if not text:
            raise OwnerError('Write the goal first')
        success = (' '.join(str(args['success'] or '').split())[:240] or None) if 'success' in args else row['success']
        area = args.get('area') if args.get('area') in AREAS else row['area']
        db.execute('UPDATE goals SET text=?,success=?,area=?,updated_at=? WHERE id=?', (text, success, area, at, row['id']))
    elif op == 'done':
        db.execute("UPDATE goals SET status='done',step=NULL,done_at=?,updated_at=? WHERE id=?", (at, at, row['id']))
    elif op == 'reopen':
        db.execute("UPDATE goals SET status='active',done_at=NULL,updated_at=? WHERE id=?", (at, row['id']))
    elif op == 'remove':
        db.execute("UPDATE goals SET status='removed',step=NULL,updated_at=? WHERE id=?", (at, row['id']))  # kept: never proposed again
    else:
        raise ValueError('unknown goal change')  # not a request the page sends
    return row['id']


def asking(db, current=None):
    """The one question to ask now, or None: the oldest goal with a step, not within ASK_GAP_HOURS of the last answer."""
    ensure(db)
    current = current or timeutil.clock()
    last = db.execute('SELECT max(answered_at) FROM goals').fetchone()[0]
    if last and last > _iso(current - dt.timedelta(hours=ASK_GAP_HOURS)):
        return None
    row = db.execute("SELECT * FROM goals WHERE step IS NOT NULL AND status IN ('proposed','active') "
                     "ORDER BY status='proposed',created_at,id LIMIT 1").fetchone()
    if not row:
        return None
    quotes = [e['quote'] for e in json.loads(row['evidence'] or '[]')[:2]] if row['step'] == 'active' else []
    return {'id': row['id'], 'text': row['text'], 'area': row['area'], 'step': row['step'], 'quotes': quotes}


def view(db, current=None):
    """What I've learned's Goals: {'items': the active goals (important first) and those done lately, 'ask': the one
    question for now or None}."""
    ensure(db)
    current = current or timeutil.clock()
    since = _iso(current - dt.timedelta(days=DONE_SHOWN_DAYS))
    rank = {'high': 0, 'medium': 1, None: 2, 'low': 3}
    rows = [dict(r) for r in db.execute("SELECT id,text,area,status,importance,success,done_at,created_at FROM goals "
                                        "WHERE status='active' OR status='done' AND done_at>=?", (since,))]
    rows.sort(key=lambda r: (r['status'] == 'done', rank.get(r['importance'], 2), r['created_at']))
    items = [{k: r[k] for k in ('id', 'text', 'area', 'status', 'importance', 'success', 'done_at')} for r in rows]
    return {'items': items, 'ask': asking(db, current)}


def confirmed(db, area=None):
    """The active goals, important first: [{'text', 'area', 'importance', 'success'}]; area: only that area's."""
    ensure(db)
    rank = {'high': 0, 'medium': 1, None: 2, 'low': 3}
    rows = [dict(r) for r in db.execute("SELECT text,area,importance,success FROM goals WHERE status='active'")
            if area is None or r['area'] == area]
    return sorted(rows, key=lambda r: rank.get(r['importance'], 2))


def _line(g):
    weight = {'high': 'very important', 'medium': 'somewhat important', 'low': 'not very important'}.get(g['importance'])
    extra = '; '.join(filter(None, (weight, g['success'] and f"success: {g['success']}")))
    return f"- [{'Work' if g['area'] == 'work' else 'Personal'}] {g['text']}" + (f' ({extra})' if extra else '')


def review_text(db):
    """The confirmed goals for the review's context, or '' without any."""
    goals = confirmed(db)
    if not goals:
        return ''
    return ('Goals the owner confirmed. Context for what matters most when ranking and wording to-dos in the same area. '
            'Never make a to-do only because a goal exists, never write a goal into a to-do, draft or anything shared, '
            'and a Work goal never weighs on Personal work or the other way round:\n' + '\n'.join(_line(g) for g in goals[:8]))


def area_text(db, area):
    """The area's confirmed goals for the opportunities pass, or ''."""
    goals = confirmed(db, area)
    return '\n'.join(_line(g) for g in goals[:6])


# The one nudge -------------------------------------------------------------------------------------------------------

def neglected(db, accounts, current=None):
    """The one goal to mention in the weekly recap, or None: important (high), confirmed QUIET_DAYS ago or more, with
    ACTIVITY_MIN to-dos on it (sharing two words with it) before the last QUIET_DAYS and none since, in its own area;
    not mentioned in NUDGE_AGAIN_DAYS, and no goal mentioned in NUDGE_GAP_DAYS."""
    ensure(db)
    current = current or timeutil.clock()
    quiet = _iso(current - dt.timedelta(days=QUIET_DAYS))
    last = db.execute('SELECT max(nudged_at) FROM goals').fetchone()[0]
    if last and last > _iso(current - dt.timedelta(days=NUDGE_GAP_DAYS)):
        return None
    again = _iso(current - dt.timedelta(days=NUDGE_AGAIN_DAYS))
    candidates = [dict(r) for r in db.execute(
        "SELECT id,text,area FROM goals WHERE status='active' AND importance='high' AND confirmed_at<=? AND (nudged_at IS NULL OR nudged_at<=?) "
        'ORDER BY confirmed_at', (quiet, again))]
    if not candidates:
        return None
    todos = [(r['title'], r['created_at'], suggestion_scope(json.loads(r['account_ids'] or '[]'), accounts))
             for r in db.execute('SELECT title,created_at,account_ids FROM suggestions WHERE created_at>=?',
                                 (_iso(current - dt.timedelta(days=ACTIVITY_DAYS)),))]
    for g in candidates:
        words = _words(g['text'])
        on = [at for title, at, area in todos if area == g['area'] and len(words & _words(title)) >= 2]
        if len(on) >= ACTIVITY_MIN and all(at < quiet for at in on):
            return {'id': g['id'], 'text': g['text']}
    return None


def nudged(db, goal_id, current=None):
    db.execute('UPDATE goals SET nudged_at=? WHERE id=?', (current or now(), goal_id))
