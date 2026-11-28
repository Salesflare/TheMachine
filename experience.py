"""Run detail kept for good: how work was done, so a later, different intelligence can learn from it (keep_experience).

With `"keep_experience"` on in config.json (the default), no clock deletes these any more:
- Do it tool calls (`preparation_calls`), which the nightly retention pass deleted after 90 days (retention.py);
- what a profile or learnings run read (`profile_runs.evidence`), cleared after 90 days (retention.py);
- the log of what prompts read of memory (`memory_use`, ids and numbers only), deleted after 60 days (retention.py);
- the first pass's verdicts (`first_pass`, no message text), deleted after 30 days with each review (machine/store/review.py).
The Careful security level keeps its shorter time (security_levels.py, keep_days: 30), and `"keep_experience": false`
brings back the old clocks. Nothing is copied and no model is called: the rows simply stay.

With no clock to clear them, the owner's deletes reach them here, and deletion always wins over keeping:
- Delete permanently (graph.delete_person): the verdicts and memory-use lines of their messages and of the notes
  learned about them, the tool calls that name them (any of their names or addresses; on a to-do about them a first
  name too), and the evidence of runs that names them;
- Work Fleet removal (work_removal.purge): the tool calls of the to-dos that go, the verdicts and memory-use lines of
  the messages and notes that go, and the evidence of every run that ended (it may have read the company's messages);
- an exclusion (core.exclude_sources): the verdicts and memory-use lines of the messages it takes out.
Account deletion wipes the whole Machine. Each store's owner does the delete (preparation_state.forget_calls,
retention.clear_evidence, memory_use.forget_reads, first_pass.forget). STORES lists what is kept;
tests/test_kept_experience.py checks each delete against every store in it."""
from __future__ import annotations

import sqlite3

import memory_use
import preparation_state
import security_levels

FLAG = 'keep_experience'
STORES = ('preparation_calls', 'profile_runs.evidence', 'memory_use', 'first_pass')


def keeps(config):
    """Whether keep_experience is on (the default)."""
    return (config or {}).get(FLAG, True) is not False


def prune_days(db, config, default):
    """Days after which one of STORES is deleted by time, or None when it stays (keep_experience). `default`: the store's
    old time. Careful's keep_days (fewer than Standard's) always holds; with the flag off, keep_days caps the default."""
    try:
        row = db.execute("SELECT value FROM security_prefs WHERE key='keep_days'").fetchone()
    except sqlite3.Error:
        row = None
    days = int(row[0]) if row and str(row[0]).isdigit() and int(row[0]) > 0 else None
    if keeps(config):
        return min(default, days) if days and days < int(security_levels.OWN['keep_days'][0]) else None
    return min(default, days) if days else default


def _has(db, table):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone())


def forget_events(db, event_ids):
    """Messages that were deleted: their first-pass verdicts and the memory-use lines that a prompt read them go.
    Returns how many rows."""
    from machine.store import first_pass  # graph.py imports this module, and the store's modules import graph
    ids = {int(i) for i in event_ids or () if str(i).lstrip('-').isdigit()}
    return first_pass.forget(db, ids) + memory_use.forget_reads(db, ['signal'], ids)


def forget_facts(db, fact_ids):
    """Notes that were deleted: the memory-use lines that a prompt read them go. Returns how many."""
    return memory_use.forget_reads(db, ['fact', 'rule'], fact_ids)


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
    return preparation_state.forget_calls(db, job_ids=job_ids)


def forget_mentions(db, about, cards=None):
    """Tool calls and run evidence that name what was deleted. about(text) -> True when a text names it; cards:
    {suggestion_id: about} for to-dos about it, whose tool calls go on a looser test (a first name). The texts are
    sealed at rest, so they are read through this connection and tested here. Returns {'calls', 'evidence'}."""
    import retention  # it imports this module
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
    return {'calls': len(calls), 'evidence': len(evidence)}


def clear_evidence(db):
    """The evidence of every run that isn't going goes (the run, its times and its result stay). Returns how many."""
    import retention  # it imports this module
    return retention.clear_evidence(db) if _has(db, 'profile_runs') else 0
