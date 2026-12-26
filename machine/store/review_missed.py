"""What reviews missed while OpenClaw cut tool answers (machine/answer_size.py): messages whose text never reached the
model whole, though the review closed them. Found in OpenClaw's own transcripts, read-only, without a model call.

count(): once, at a quiet moment, never beside a review (App.review_missed_step). Which messages they are stays on this
Machine (review_missed); the log and the hosted health report get whole numbers, never an id, a title or a sender.

unread(): only with the flag reread_cut_answers (off). Those still worth a look go back to the review once, the newest
first, at most A_DAY a day; the review drops what it knows already, as for any message."""
import contextlib
import datetime as dt
import json
import re
import sqlite3

from machine.store.review import REVIEW_SESSION_PREFIX, answered, bulk_kind
from machine.store.review_requeue import unpack
from machine import timeutil

BACK_DAYS = 35  # OpenClaw archives a chat after 30 days
FRESH_DAYS = 14  # an older message is no to-do any more
A_DAY = 20
AT_ONCE = 20  # review chats read together: their packed events are opened by one helper process
CUT = re.compile(r'\[\.\.\. \d+ more characters truncated[^\]]*\]\s*$')
EVENT = re.compile(r'"id\\*":\s*(\d+)')
ANALYSIS = re.compile(r'"analysis_id\\*":\s*\\*"([0-9a-f]{32})')


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS review_missed(event_id INTEGER PRIMARY KEY, version INTEGER NOT NULL, found_at TEXT NOT NULL, unread_at TEXT)')
    db.execute('CREATE TABLE IF NOT EXISTS review_missed_counts(first_at TEXT NOT NULL, counted_at TEXT, numbers TEXT)')


def asked(arguments):
    """(event_ids, analysis ids) an events or analysis_page call named, however deep the call itself is wrapped."""
    if isinstance(arguments, dict):
        ids = arguments.get('event_ids')
        found = {int(i) for i in ids if str(i).isdigit()} if isinstance(ids, list) and arguments.get('action') in (None, 'events') else set()
        analyses = {arguments['analysis_id']} if isinstance(arguments.get('analysis_id'), str) else set()
        for value in arguments.values():
            more = asked(value)
            found, analyses = found | more[0], analyses | more[1]
        return found, analyses
    if isinstance(arguments, str) and '{' in arguments:
        listed = re.findall(r"""event_ids["']?\s*:\s*\[([\d\s,]*)\]""", arguments)
        return {int(i) for one in listed for i in re.findall(r'\d+', one)}, set(ANALYSIS.findall(arguments))
    return set(), set()


def not_given(messages, claims):
    """(how many answers were cut, the claimed messages that didn't arrive whole) in one review's chat. claims: {analysis
    id: [event ids in their order]}. A long message read by itself was cut inside it. On a page, the messages in the
    dropped middle appear in no answer; the one before that gap broke off."""
    calls, whole, seen, broken, cut, mine = {}, set(), set(), set(), 0, []
    for message in messages:
        content = message.get('content')
        for part in content if isinstance(content, list) else ():
            if not isinstance(part, dict):
                continue
            if part.get('type') == 'toolCall':
                calls[part.get('id')] = asked(part.get('arguments'))
            elif message.get('role') == 'toolResult' and isinstance(part.get('text'), str):
                text, (ids, analyses) = part['text'], calls.get(message.get('toolCallId'), (set(), set()))
                claim = next((claims[a] for a in [*ANALYSIS.findall(text), *analyses] if a in claims), None)
                shown = [int(i) for i in EVENT.findall(text)]
                mine += [claim] if claim and claim not in mine else []
                if not CUT.search(text):
                    whole |= set(shown) | ids
                    continue
                cut += 1
                seen |= set(shown)
                if ids:
                    broken |= ids
                elif claim:
                    places = [claim.index(i) for i in shown if i in claim]
                    broken |= {claim[a] for a, b in zip(places, places[1:]) if b > a + 1}
    claimed = {i for claim in mine for i in claim}
    return cut, ((broken | claimed - seen) - (whole - broken)) & claimed if cut else set()


def chats(agent_db, since, node='node'):
    """Each review's chat since then: (its key, its messages, or None when nothing of it is left)."""
    with contextlib.closing(sqlite3.connect(f'file:{agent_db}?mode=ro', uri=True, timeout=30)) as db:
        known = db.execute('SELECT session_id,session_key FROM session_windows WHERE session_key LIKE ? AND created_at>=? ORDER BY created_at',
                           (REVIEW_SESSION_PREFIX + '%', int(since.timestamp() * 1000))).fetchall()
        for start in range(0, len(known), AT_ONCE):
            some = known[start:start + AT_ONCE]
            rows = {s: db.execute('SELECT event_json,event_zstd FROM transcript_events WHERE session_id=? ORDER BY seq', (s,)).fetchall() for s, _ in some}
            packed = [(s, n) for s, found in rows.items() for n, (text, blob) in enumerate(found) if text is None and blob is not None]
            opened = dict(zip(packed, unpack([rows[s][n][1] for s, n in packed], node))) if packed else {}
            for session, key in some:
                texts = [text if text is not None else opened.get((session, n)) for n, (text, _) in enumerate(rows[session])]
                yield key, [m for m in (json.loads(t).get('message') for t in texts if t) if isinstance(m, dict)] if texts else None


def worth_a_look(db, row, now):
    """Why this message needs no second look any more, or None when it does."""
    metadata = json.loads(row['metadata'] or '{}')
    if db.execute('SELECT 1 FROM suggestions s, json_each(s.event_ids) j WHERE j.value=? LIMIT 1', (row['id'],)).fetchone():
        return 'todo'
    if answered(db, row):
        return 'answered'
    if dt.datetime.fromisoformat(row['occurred_at']) < now - dt.timedelta(days=FRESH_DAYS):
        return 'old'
    if row['kind'].startswith('calendar') or db.execute("SELECT 1 FROM promises WHERE event_id=? AND due IS NOT NULL AND substr(due,1,10)<?",
                                                        (row['id'], now.date().isoformat())).fetchone():
        return 'past'
    if bulk_kind(row['kind'], metadata, row['title']):
        return 'newsletter'
    return None


def count(store, agent_db, node='node'):
    """The whole numbers, and the messages worth a look noted here (review_missed)."""
    now = timeutil.clock()
    numbers = dict.fromkeys(('reviews', 'gone', 'cut_answers', 'messages', 'todo', 'answered', 'old', 'past', 'newsletter', 'left'), 0)
    found = set()
    for key, messages in chats(agent_db, now - dt.timedelta(days=BACK_DAYS), node) if agent_db.exists() else ():
        numbers['reviews'] += 1
        if messages is None:
            numbers['gone'] += 1
            continue
        with store.connect() as db:
            claims = {r['id']: [i['id'] for i in json.loads(r['items'])] for r in
                      db.execute("SELECT id,items FROM analyses WHERE owner_session=? AND status='complete'", (key,))}
        cut, ids = not_given(messages, claims)
        numbers['cut_answers'] += cut
        found |= ids
    with store.connect() as db:
        ensure(db)
        for i in sorted(found):
            row = db.execute('SELECT * FROM events WHERE id=? AND deleted=0 AND analyzed_version>=version', (i,)).fetchone()
            if not row:
                continue  # gone, or waiting for a review anyway
            numbers['messages'] += 1
            why = worth_a_look(db, row, now)
            numbers[why or 'left'] += 1
            if not why:
                db.execute('INSERT OR IGNORE INTO review_missed VALUES(?,?,?,NULL)', (i, row['version'], timeutil.now()))
        db.execute('DELETE FROM review_missed_counts')
        db.execute('INSERT INTO review_missed_counts VALUES(?,?,?)', (now.isoformat(), timeutil.now(), json.dumps(numbers)))
    return numbers


def counted(db):
    """The numbers for the health report, or None before the count."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE name='review_missed_counts'").fetchone():
        return None
    row = db.execute('SELECT numbers FROM review_missed_counts').fetchone()
    return json.loads(row[0]) if row and row[0] else None


def due(db, now, local, quiet_hours):
    """Whether to count now: once, in a quiet hour, or two days after the update on a Machine that is off at night."""
    ensure(db)
    row = db.execute('SELECT first_at,counted_at FROM review_missed_counts').fetchone()
    if not row:
        db.execute('INSERT INTO review_missed_counts VALUES(?,NULL,NULL)', (now.isoformat(),))
        row = (now.isoformat(), None)
    late = now - dt.datetime.fromisoformat(row[0]) >= dt.timedelta(days=2)
    return row[1] is None and (late or quiet_hours[0] <= local.hour < quiet_hours[1])


def unread(store, now):
    """Today's share of the noted messages goes back to the review. Each is looked at again first: what got a to-do or an
    answer since, or grew too old, stays read. Returns how many went back."""
    with store.connect() as db:
        ensure(db)
        db.execute('BEGIN IMMEDIATE')
        day = (now - dt.timedelta(hours=20)).isoformat()
        room = A_DAY - db.execute('SELECT count(*) FROM review_missed WHERE unread_at>?', (day,)).fetchone()[0]
        back = []
        for row in db.execute('SELECT e.*,m.version AS then_version FROM review_missed m JOIN events e ON e.id=m.event_id '
                              'WHERE m.unread_at IS NULL ORDER BY e.occurred_at DESC').fetchall():
            if len(back) >= room:
                break
            if row['deleted'] or row['version'] != row['then_version'] or row['analyzed_version'] < row['version'] or worth_a_look(db, row, now):
                db.execute('DELETE FROM review_missed WHERE event_id=?', (row['id'],))
                continue
            back.append(row['id'])
        store.unread_again(db, back)
        db.executemany('UPDATE review_missed SET unread_at=? WHERE event_id=?', [(now.isoformat(), i) for i in back])
    return len(back)
