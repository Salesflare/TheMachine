"""Run detail kept for good: how work was done, so a later, different intelligence can learn from it (keep_experience).

With `"keep_experience"` on in config.json (the default), no clock deletes these any more:
- Do it tool calls (`preparation_calls`), which the nightly retention pass deleted after 90 days (retention.py);
- what a profile or learnings run read (`profile_runs.evidence`), cleared after 90 days (retention.py);
- the log of what prompts read of memory (`memory_use`, ids and numbers only), deleted after 60 days (retention.py);
- the first pass's verdicts (`first_pass`, no message text), deleted after 30 days with each review (machine/store/review.py);
- The Machine's own record of a run (`run_turns`, `run_inputs` and their `runs` and `run_attempts`, machine/runs/run_record.py),
  which goes 60 days after the run started with the flag off (retention.py).
Every security level keeps them the same way: Careful too (machine/security_levels.py), with the same sealing at rest
(machine/message_seal.py) as Standard. `"keep_experience": false` brings back the old clocks, at every level. Nothing is
copied and no model is called: the rows simply stay.
- What came of an action, with its proof (`outcomes`, machine/store/action_outcomes.py) never had a clock: records like
  decisions, they stay at every setting; the deletes below reach their links to messages and the notes those proved.
  So does what an action did (`action_effects`, machine/store/action_effects.py: its effect key and receipt): the
  deletes below clear an anchor that names a message, and a to-do that goes takes its rows.

With no clock to clear them, the owner's deletes reach them here, and deletion always wins over keeping:
- Delete permanently (graph.delete_person): what reaches their messages (forget_messages), the memory-use lines of
  the notes learned about them, the tool calls that name them (any of their names or addresses; on a to-do about them
  a first name too), and the evidence of runs that names them;
- Work Fleet removal (work_removal.purge): the tool calls of the to-dos that go, what reaches the messages that go
  (forget_messages), the memory-use lines of the notes that go, and the evidence of every run that ended;
- an exclusion (core.exclude_sources): what reaches the messages it takes out (forget_messages).
How a row is tied to a message (forget_messages), exact links first:
- the Do it jobs of a to-do made from it, and a run or to-do whose prompt read it (memory_use, kind signal): all their
  tool calls, and that run's evidence;
- a row that names it: its event id under a message key (event_id(s), signal_id(s), or the id of an object shaped
  like a message), or its source id, thread id or Message-ID in the text;
- no exact link (a page a browser read, a command's output, a learnings run's notes): the row goes only when its text
  carries the message. Before the message goes its subject and body are read (opened as the store opens them) into
  fingerprints: the subject's words when there are at least SUBJECT_WORDS of them (not "Re: hi"), and a few runs of
  RUN_WORDS words from its body (case and spacing folded, quoted lines and the last part, where signatures and
  disclaimers sit, left out). A row whose params, result, error or evidence holds one goes; one that holds none
  stays, and so does one that names another message that is still here and says the same (an invoice's subject in two
  mailboxes). Fingerprints (a hash, and the run's longest word, which says where to compare) are kept in
  memory for the delete, here and in the process that matches them, and never logged; stored only without that word, until what
  quotes the message is gone and no run that may have read it still goes on (quotes_left.py). A message with no
  readable text (blanked, an attachment only) has none: then only the exact links reach it.
Only rows that started after the earliest of the messages are read, so a delete never reads older run detail.
Forget a fact only marks it removed (with Undo; the note stays in facts), disconnecting an account keeps what it
brought in, and no to-do is deleted by the owner (Not needed and Done keep it): none of them deletes data, so none
reaches these stores.
Each of the deletes reaches the run record too (machine/runs/run_record.py): the links to the messages go, a turn that names the
person or whose start was given those messages or notes loses its text, and the runs of the to-dos that go, go
whole. And our own engine's working copy of a to-do's session (machine/store/runtime_items.py, which no setting keeps
for good): a session tied to one of them, or that names or carries one, goes whole. Forget takes the text of the starts that read the note. Account deletion wipes the whole Machine. Each
store's owner does the delete (preparation_state.forget_calls, retention.clear_evidence, memory_use.forget_reads,
first_pass.forget, action_outcomes.forget_events, action_effects.forget_events,
run_record.forget_*, learning_loop.forget_* for the learning trail's links to messages and deleted facts). STORES lists what is kept; tests/test_kept_experience.py checks each delete
against every store in it."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import re

from machine.learning import loop as learning_loop
from machine.learning import memory_use
from machine.runs import preparation_state
from machine.runs import run_record

FLAG = 'keep_experience'
STORES = ('preparation_calls', 'profile_runs.evidence', 'memory_use', 'first_pass', 'outcomes', 'action_effects', 'run_turns', 'run_inputs')


def keeps(config):
    """Whether keep_experience is on (the default)."""
    return (config or {}).get(FLAG, True) is not False


def prune_days(db, config, default):
    """Days after which one of STORES is deleted by time, or None when it stays (keep_experience). `default`: the store's
    old time. The same at every security level: a keep_days that Careful stored before (30) no longer shortens it. db:
    kept for the callers, read by nothing."""
    return None if keeps(config) else default


def _has(db, table):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone())


def forget_events(db, event_ids):
    """Messages that were deleted: their first-pass verdicts and the memory-use lines that a prompt read them go.
    Returns how many rows."""
    from machine.store import action_effects, action_outcomes, first_pass, runtime_items  # machine/graph/core.py imports this module, and the store's modules import graph
    ids = {int(i) for i in event_ids or () if str(i).lstrip('-').isdecimal()}
    if runtime_items.any_kept(db):
        runtime_items.forget(db, run_record.given(db, ids))  # before the rows that say which starts were given them go
    kept = run_record.forget_events(db, ids)  # machine/runs/run_record.py: before the memory-use lines that say which starts read them go
    return (kept + first_pass.forget(db, ids) + memory_use.forget_reads(db, ['signal'], ids) + action_outcomes.forget_events(db, ids)
            + action_effects.forget_events(db, ids) + learning_loop.forget_events(db, ids))


MESSAGE_KEYS = ('event_id', 'event_ids', 'signal_id', 'signal_ids')  # keys whose numbers are message ids
# an object with one of these is a message (review_view, profile own_messages); a fact or a to-do has none of them
MESSAGE_SHAPE = ('source_id', 'account', 'account_id', 'occurred_at')
SHORTEST = 8  # a source id, thread id or Message-ID shorter than this is not looked for in text


def _when(text):
    try:
        when = dt.datetime.fromisoformat(str(text).replace('Z', '+00:00'))
    except (TypeError, ValueError):
        return None
    return when if when.tzinfo else when.replace(tzinfo=dt.timezone.utc)


SUBJECT_WORDS = 4  # a subject with fewer words ("Re: hi") is too common to tell a message by
RUN_WORDS = 12  # a run of this many words from a body is the message's own
RUNS = 3  # runs taken from each body, spread over its first BODY_PART
BODY_PART = 0.8  # the last part of a body is often a signature or a disclaimer many messages share
REPLY_WORDS = {'re', 'fw', 'fwd', 'aw', 'sv', 'wg', 'tr'}


def _words(text):
    return re.findall(r'\w+', str(text or '').casefold())


def _fingerprints(title, body):
    """{(word count, digest, its longest word, where in it that is)}: the subject's words without reply prefixes, and RUNS runs
    of RUN_WORDS words from the body without quoted lines. Empty when the message has no text long enough to be its own."""
    subject = _words(title)
    while subject and subject[0] in REPLY_WORDS:
        subject = subject[1:]
    out = {_print(subject)} if len(subject) >= SUBJECT_WORDS else set()
    words = _words(' '.join(line for line in str(body or '').splitlines() if not line.lstrip().startswith('>')))
    room = int(len(words) * BODY_PART) - RUN_WORDS
    if len(words) >= RUN_WORDS:
        starts = {0} if room <= 0 else {room * n // max(RUNS - 1, 1) for n in range(RUNS)}
        out |= {_print(words[s:s + RUN_WORDS]) for s in starts}
    return out


def _said(run):
    return hashlib.blake2b(' '.join(run).encode('utf-8', 'surrogatepass'), digest_size=16).hexdigest()  # the same in every process


def _print(run):
    longest = max(run, key=len)
    return len(run), _said(run), longest, run.index(longest)


def _by_word(prints):
    """{longest word: [(word count, digest, where in the run that word is)]}, for _carries. The word's length instead of
    the word: a fingerprint from a note (quotes_left.py), which keeps no word."""
    found = {}
    for size, value, word, at in prints:
        found.setdefault(word, []).append((size, value, at))
    return found


def _carries(words, by_word):
    """Whether these words hold one of the fingerprints (_by_word)."""
    return next(_carried(words, by_word), None) is not None


def _carried(words, by_word):
    """Each of the fingerprints (_by_word) these words hold, the same way. Only the runs around a fingerprint's longest word are
    compared: every run of every tool call of a month took half a minute of processor for one evening's emptied trash."""
    for word in by_word.keys() & set(words):
        at = -1
        for _ in range(words.count(word)):
            at = words.index(word, at + 1)
            for size, value, inside in by_word[word]:
                start = at - inside
                if start >= 0 and start + size <= len(words) and _said(words[start:start + size]) == value:
                    yield {word: [(size, value, inside)]}
    if any(isinstance(word, int) for word in by_word):
        for at, word in enumerate(words):
            for size, value, inside in by_word.get(len(word), ()):
                start = at - inside
                if start >= 0 and start + size <= len(words) and _said(words[start:start + size]) == value:
                    yield {len(word): [(size, value, inside)]}


def _quoted(db, words, by_word, others):
    """Whether these words hold a fingerprint that is not also one of the other messages the row names (others: their ids): an equal
    subject in another mailbox is that message's own, and what a run read of it stays."""
    if not others:
        return _carries(words, by_word)
    said = None
    for one in _carried(words, by_word):
        if said is None:
            said = [_words(f'{r[0]} {r[1]}') for r in db.execute('SELECT title,body FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))',
                                                                (json.dumps(sorted(others)),))]
        if not any(_carries(text, one) for text in said):
            return True
    return False


def messages(db, event_ids):
    """What ties a row to these messages, read before they go: {event id: {'names': {source id, thread id,
    Message-ID}, 'since': when it was sent or came in, whichever is first, 'prints': fingerprints of its text}}."""
    ids, found = sorted({int(i) for i in event_ids or () if str(i).lstrip('-').isdecimal()}), {}
    for i in range(0, len(ids), 500):
        part = ids[i:i + 500]
        for row in db.execute(f"SELECT id,source_id,metadata,occurred_at,ingested_at,title,body FROM events WHERE id IN ({','.join('?' * len(part))})", part):
            try:
                meta = json.loads(row[2] or '{}')
            except (TypeError, ValueError):
                meta = {}
            meta = meta if isinstance(meta, dict) else {}
            names = {row[1], meta.get('thread_id'), meta.get('message-id'), meta.get('message_id')}
            times = [t for t in (_when(row[3]), _when(row[4])) if t]
            found[row[0]] = {'names': {n for n in names if isinstance(n, str) and len(n.strip()) >= SHORTEST},
                             'since': min(times) if times else None, 'prints': _fingerprints(row[5], row[6])}
    return found


def _named(texts, event_ids, names, leaves=None, others=None):
    """True: a text names one of these messages; False: it names messages, none of these; None: it names none.
    leaves: a list that gets the plain text in them (JSON in a string opened). others: a set that gets the ids it names."""
    seen, stack = set(), [t for t in texts if isinstance(t, str)]
    if any(n in t for t in stack for n in names):
        return True
    while stack:
        value = stack.pop()
        if isinstance(value, str):
            if value[:1] in '[{':  # a tool's output is often JSON in a string
                try:
                    stack.append(json.loads(value))
                    continue
                except ValueError:
                    pass
            if leaves is not None:
                leaves.append(value)
        elif isinstance(value, list):
            stack.extend(value)
        elif isinstance(value, dict):
            for key, item in value.items():
                if key in MESSAGE_KEYS or (key == 'id' and any(k in value for k in MESSAGE_SHAPE)):
                    for v in item if isinstance(item, list) else [item]:
                        if not isinstance(v, bool) and str(v).lstrip('-').isdecimal():
                            seen.add(int(v))
                stack.append(item)
    if others is not None:
        others |= seen
    return bool(seen & event_ids) if seen else None


def _tied(db, event_ids):
    """Exact links: the Do it jobs of to-dos made from these messages, and the runs and to-dos whose prompt read one
    (memory_use, kind signal). Returns the job and run ids."""
    runs, cards = set(), set()
    if _has(db, 'memory_use'):
        part = json.dumps([str(e) for e in sorted(event_ids)])
        for run, card in db.execute("SELECT DISTINCT run_id,suggestion_id FROM memory_use WHERE kind='signal' "
                                    'AND row_id IN (SELECT value FROM json_each(?))', (part,)):
            runs |= {run} if run else set()
            cards |= {card} if card else set()
    from machine.store import list_refs  # noqa: PLC0415 - it reaches this module
    held = list_refs.keys(db, 'suggestions', 'event_ids', [*sorted(event_ids), *map(str, sorted(event_ids))])
    if held is not None:
        cards |= held
    elif _has(db, 'suggestions'):
        cards |= {r[0] for r in db.execute('SELECT DISTINCT s.id FROM suggestions s, json_each(s.event_ids) e WHERE json_valid(s.event_ids) '
                                           'AND e.value IN (SELECT value FROM json_each(?))', (json.dumps([*sorted(event_ids), *map(str, sorted(event_ids))]),))}
    return jobs(db, cards) | runs


def forget_messages(db, found):
    """Messages that go (found: messages(), read before they went): their verdicts and memory-use lines, and the tool
    calls and run evidence tied to them, or whose text carries one (the module's notes). Returns {'calls', 'evidence',
    'lines'}: counts only."""
    found = found or {}
    if not found:
        return {'calls': 0, 'evidence': 0, 'lines': 0}
    gone = quoting(db, found, _tied(db, set(found)))
    done = _forget_quoting(db, gone)
    return {'calls': done['calls'], 'evidence': done['evidence'], 'lines': forget_events(db, set(found))}


def ties(db, found):
    """The exact links of these messages (found: messages()) to Do it jobs and runs, read in the transaction that removes
    them, before the memory-use lines and to-dos that hold those links go: for forget_quoting after it commits."""
    return _tied(db, set(found or {}))


APART_ROWS = 1000  # from this many kept tool calls and items on, matching them is seconds of work: in a process of its own


def forget_quoting(connect, found, tied, batch=200, apart=None):
    """forget_messages's tool calls and run evidence, after the transaction that removed the messages committed (their
    verdicts and memory-use lines went in it, forget_events; tied: ties(), read there). The matching opens every sealed
    tool call since the oldest of them and reads its words, which takes a minute on a large history: it runs on a read
    of its own, which holds no write lock, and what it found goes `batch` rows per short write. apart(found, tied):
    quoting's answer from a process of its own (machine/steps_apart.py), or None: then it is matched here, so nothing that
    quotes a deleted message is ever left for want of one. When the app stops on the way, quotes_left.py's note brings the
    rest back here: so the calls go last, as they say which starts and sessions go with them (_handed). Returns
    {'calls', 'evidence'}: counts only."""
    if not found:
        return {'calls': 0, 'evidence': 0, 'items': 0}
    with connect() as db:  # SELECTs only: no write transaction begins, so every other writer goes on meanwhile
        gone = None if apart and _many(db, found) else quoting(db, found, tied)
    if gone is None:
        gone = apart(found, tied)
    if gone is None:
        with connect() as db:
            gone = quoting(db, found, tied)
    done = {'calls': 0, 'evidence': 0}
    nothing = dict.fromkeys(gone, [])
    for name in sorted(gone, key=lambda k: k == 'calls'):
        for start in range(0, len(gone[name]), batch):
            with connect() as db:
                part = _forget_quoting(db, {**nothing, name: gone[name][start:start + batch]})
            done = {k: done[k] + part[k] for k in done}
    return done


def _many(db, found):
    """Whether so many tool calls or session items came since the oldest of these messages that matching them is worth a
    process of its own. Only a guess at the cost: what is matched is quoting's to say."""
    times = [f['since'] for f in found.values()]
    since = min(times).astimezone(dt.timezone.utc).isoformat() if all(times) else ''
    return any(_has(db, table) and db.execute(sql, (since, APART_ROWS - 1)).fetchone() for table, sql in (
        ('preparation_calls', 'SELECT 1 FROM preparation_calls WHERE started_at>=? LIMIT 1 OFFSET ?'),
        ('runtime_items', 'SELECT 1 FROM runtime_items WHERE at>=? LIMIT 1 OFFSET ?')))


def _forget_quoting(db, gone):
    import retention  # it imports this module
    from machine.store import runtime_items
    preparation_state.forget_calls(db, rowids=gone['calls'])
    run_record.forget_starts(db, gone['starts'])
    return {'calls': len(gone['calls']), 'items': runtime_items.forget_rows(db, gone['items']),
            'evidence': retention.clear_evidence(db, gone['evidence']) if gone['evidence'] else 0}


def quoting(db, found, tied):
    """The tool calls and run evidence of the jobs and runs in tied, or whose text names or carries one of these
    messages (found: messages()): {'calls': rowids, 'evidence': rowids, 'items': rowids of our own engine's sessions}. Reads only."""
    event_ids, names = set(found), {n for f in found.values() for n in f['names']}
    prints = _by_word({p for f in found.values() for p in f['prints']})
    times = [f['since'] for f in found.values() if f['since']]
    first = min(times) if len(times) == len(found) else None  # one with no time: every row is read
    gone = {'calls': [], 'evidence': [], 'items': [], 'starts': []}
    tables = (('calls', 'preparation_calls', 'job_id', 'params,result,error', 'started_at'), ('evidence', 'profile_runs', 'run_id', 'evidence', 'started_at'),
              ('items', 'runtime_items', 'run_id', 'item', 'at'))
    for name, table, key, columns, began in tables:
        if not _has(db, table) or columns.split(',')[0] not in {r[1] for r in db.execute(f'PRAGMA table_info({table})')}:
            continue
        rest = []
        for rowid, owner, started in db.execute(f'SELECT rowid,{key},{began} FROM {table}').fetchall():
            when = _when(started)
            if first is not None and when is not None and when < first:
                continue  # it ran before any of them existed
            if owner in tied:
                gone[name].append(rowid)
            else:
                rest.append(rowid)
        for i in range(0, len(rest), 500):
            part = rest[i:i + 500]
            for row in db.execute(f"SELECT rowid,{columns} FROM {table} WHERE rowid IN ({','.join('?' * len(part))})", part):
                texts, leaves, others = [t for t in tuple(row)[1:] if isinstance(t, str) and t], [], set()
                if texts and (_named(texts, event_ids, names, leaves, others) or (prints and _quoted(db, _words(' '.join(leaves)), prints, others))):
                    gone[name].append(row[0])
        if name == 'calls':  # what a one-turn reply looked up is also in the start of the run that took over, inside its text
            gone['starts'] = sorted(_handed(db, gone['calls']))
            tied = tied | set(gone['starts'])
    return gone


def quotes(db, texts, found):
    """Whether these texts name or carry one of these messages (found: messages()), as quoting looks at a row."""
    leaves, others = [], set()
    return bool(_named(texts, set(found), {n for f in found.values() for n in f['names']}, leaves, others)
                or _quoted(db, _words(' '.join(leaves)), _by_word({p for f in found.values() for p in f['prints']}), others))


def forget_call(db, rowid):
    """One tool call goes, with the start its run was given of it."""
    _forget_quoting(db, {'starts': sorted(_handed(db, [rowid])), 'evidence': [], 'items': [], 'calls': [rowid]})


def _handed(db, calls):
    """The jobs of the one-turn lookups among these tool calls (machine/app/one_turn_lookup.py)."""
    return {r[0] for r in db.execute("SELECT DISTINCT job_id FROM preparation_calls WHERE call_id GLOB 'one-turn-lookup-*' "
                                     'AND rowid IN (SELECT value FROM json_each(?))', (json.dumps(calls),))} if calls else set()


def forget_facts(db, fact_ids):
    """Notes that were deleted: the memory-use lines that a prompt read them go. Returns how many."""
    from machine.store import runtime_items
    if runtime_items.any_kept(db):
        runtime_items.forget(db, run_record.given(db, facts=fact_ids))
    return run_record.forget_facts(db, fact_ids) + memory_use.forget_reads(db, ['fact', 'rule'], fact_ids) + learning_loop.forget_facts(db, fact_ids)


def jobs(db, suggestion_ids):
    """The Do it job ids of these to-dos (preparations and preparation_runs, a run's own job and its session's)."""
    found, cards = set(), sorted(set(suggestion_ids or ()))
    for table in ('preparations', 'preparation_runs'):
        if not cards or not _has(db, table):
            continue
        columns = {r[1] for r in db.execute(f'PRAGMA table_info({table})')}
        picked = 'job_id,session_job_id' if 'session_job_id' in columns else 'job_id'
        for i in range(0, len(cards), 500):
            part = cards[i:i + 500]
            for row in db.execute(f"SELECT {picked} FROM {table} WHERE suggestion_id IN ({','.join('?' * len(part))})", part):
                found |= {v for v in tuple(row) if v}
    return found


def forget_jobs(db, job_ids):
    """The tool calls of these Do it jobs go. Returns how many."""
    from machine.store import runtime_items
    runtime_items.forget(db, job_ids)
    return preparation_state.forget_calls(db, job_ids=job_ids) + run_record.forget_runs(db, job_ids)


def forget_mentions(db, about, cards=None):
    """Tool calls and run evidence that name what was deleted. about(text) -> True when a text names it; cards:
    {suggestion_id: about} for to-dos about it, whose tool calls go on a looser test (a first name). The texts are
    sealed at rest, so they are read through this connection and tested here. Returns {'calls', 'evidence'}."""
    import retention  # it imports this module
    from machine.store import runtime_items
    loose = {job: test for card, test in (cards or {}).items() for job in jobs(db, [card])}
    calls, evidence = [], []
    if _has(db, 'preparation_calls'):
        for row in db.execute('SELECT rowid,job_id,params,result,error FROM preparation_calls').fetchall():
            test = loose.get(row[1])
            if any(about(text) or (test and test(text)) for text in row[2:] if isinstance(text, str)):
                calls.append(row[0])
    if _has(db, 'profile_runs') and 'evidence' in {r[1] for r in db.execute('PRAGMA table_info(profile_runs)')}:
        for row in db.execute('SELECT rowid,evidence FROM profile_runs WHERE evidence IS NOT NULL').fetchall():
            if isinstance(row[1], str) and about(row[1]):
                evidence.append(row[0])
    preparation_state.forget_calls(db, rowids=calls)
    if evidence:
        retention.clear_evidence(db, evidence)
    runtime_items.forget_mentions(db, about, loose)
    return {'calls': len(calls), 'evidence': len(evidence), 'turns': run_record.forget_mentions(db, about, cards)}


def clear_evidence(db):
    """The evidence of every run that isn't going goes (the run, its times and its result stay). Returns how many."""
    import retention  # it imports this module
    return retention.clear_evidence(db) if _has(db, 'profile_runs') else 0
