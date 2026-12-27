"""How the to-do runs went per local day and per engine (The Machine's own, or OpenClaw), for the hosted health report
(activity_report's `todo_runs`): whole numbers only, never a title, a name, an address, an id, a model's or an error's words.

    [{'day': '2026-12-23', 'engine': 'own', 'runs': 6, 'failed': 1, 'empty': 0, 'median_s': 14, 'slowest_s': 40, ...}, ...]

- runs, failed, empty, median_s, slowest_s: runs that ended that day; empty: ended well but saved nothing.
- handed: runs of ours that gave their to-do to OpenClaw, which can do something ours can't (machine/engine/tools/hand_over.py):
  neither run nor failed, since the to-do goes on there at once.
- browser, browser_failed: runs of ours that used the browser, and how many of them failed or saved nothing.
- held: how often a look in code held a save back once (machine/engine/checks.py); own engine only.
- changed, edited, dismissed, undone, sent, sent_as_is: what the owner did that day with a to-do, counted under the engine
  of the last run that ended on it before. edited: drafts they changed by hand; sent_as_is: sent without that.

A day on which nothing was counted for an engine is left out."""
from __future__ import annotations

import datetime as dt
import statistics

from machine.kinds import SEND

LAYER = 2
DAYS = 7
BACK = 30  # days: an owner's press on a to-do whose last run is older says nothing about the engine now
COUNTS = ('runs', 'failed', 'empty', 'median_s', 'slowest_s', 'handed', 'browser', 'browser_failed', 'held', 'changed', 'edited', 'dismissed', 'undone', 'sent', 'sent_as_is')
CHOICES = {'other': 'changed', 'reject': 'dismissed', 'undo': 'undone', 'reopen': 'undone', 'not_done': 'undone'}
OURS, OPENCLAW = 'own', 'openclaw'


def _at(stamp):
    try:
        at = dt.datetime.fromisoformat(str(stamp))
    except ValueError:
        return None
    return at if at.tzinfo else at.replace(tzinfo=dt.timezone.utc)


def report(db, tz, current):
    """`db`: a plain sqlite3 connection to the events database; nothing sealed is read. current: ISO time."""
    tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    if not {'runs', 'run_turns'} <= tables:
        return []
    today = _at(current).astimezone(tz).date()
    first = today - dt.timedelta(days=DAYS - 1)
    since = dt.datetime.combine(first, dt.time(), tz).astimezone(dt.timezone.utc)
    ours = dict(db.execute('SELECT id,error FROM runtime_runs')) if 'runtime_runs' in tables else {}
    looked = {r[0] for r in db.execute("SELECT DISTINCT run_id FROM runtime_calls WHERE tool='browser' AND at>=?", (since.isoformat(),))} if 'runtime_calls' in tables else set()
    days, seconds, last = {}, {}, {}

    def add(at, engine, what, n=1):
        day = at.astimezone(tz).date()
        if first <= day <= today:
            entry = days.setdefault((day.isoformat(), engine), dict.fromkeys(COUNTS, 0))
            entry[what] += n

    for run_id, todo, began, ended, status, saved in db.execute(
            "SELECT id,suggestion_id,started_at,finished_at,status,EXISTS(SELECT 1 FROM run_turns t WHERE t.run_id=runs.id AND t.role IN ('reply','asked')) "
            "FROM runs WHERE kind='preparation' AND finished_at>=? ORDER BY finished_at", ((since - dt.timedelta(days=BACK)).isoformat(),)):
        a, b, engine = _at(began), _at(ended), OURS if run_id in ours else OPENCLAW
        if not a or not b:
            continue
        last.setdefault(todo, []).append((b, a, engine))
        if b < since or status == 'aborted':  # stopped by the owner, or overtaken by their next message: neither good nor bad
            continue
        if ours.get(run_id) == 'handed_over':
            add(b, engine, 'handed')
            continue
        add(b, engine, 'runs')
        add(b, engine, 'failed', int(status != 'ok'))
        add(b, engine, 'empty', int(status == 'ok' and not saved))
        if run_id in looked:
            add(b, engine, 'browser')
            add(b, engine, 'browser_failed', int(status != 'ok' or not saved))
        if status == 'ok':
            seconds.setdefault((b.astimezone(tz).date().isoformat(), engine), []).append((b - a).total_seconds())
    for key, took in seconds.items():
        days[key]['median_s'], days[key]['slowest_s'] = round(statistics.median(took)), round(max(took))

    def before(todo, at):
        """The last run that ended on it before that moment: (its end, its start, its engine), or None."""
        return next((r for r in reversed(last.get(todo, ())) if r[0] <= at), None)

    start, edits = since.isoformat(), {}
    if 'decisions' in tables:
        for todo, choice, stamp in db.execute(f"SELECT suggestion_id,choice,created_at FROM decisions WHERE created_at>=? AND source IN ('dashboard','telegram') "
                                              f"AND choice IN ({','.join('?' * len(CHOICES))})", (start, *CHOICES)):
            if (at := _at(stamp)) and (ran := before(todo, at)):
                add(at, ran[2], CHOICES[choice])
    if 'draft_edits' in tables:
        for todo, stamp in db.execute("SELECT suggestion_id,created_at FROM draft_edits WHERE source='dashboard' AND created_at>=? ORDER BY created_at",
                                      ((since - dt.timedelta(days=BACK)).isoformat(),)):
            if (at := _at(stamp)) and (ran := before(todo, at)):
                if (todo, ran[0]) not in edits:  # one draft, however often they typed in it
                    add(at, ran[2], 'edited')
                edits.setdefault((todo, ran[0]), at)
    if 'action_jobs' in tables:
        for todo, stamp in db.execute("SELECT suggestion_id,updated_at FROM action_jobs WHERE status='sent' AND updated_at>=? AND json_extract(payload,'$.kind') "
                                      f"IN ({','.join('?' * len(SEND))})", (start, *SEND)):
            if (at := _at(stamp)) and (ran := before(todo, at)):
                add(at, ran[2], 'sent')
                add(at, ran[2], 'sent_as_is', int((todo, ran[0]) not in edits or edits[todo, ran[0]] > at))
    if 'runtime_calls' in tables:
        for (stamp,) in db.execute("SELECT at FROM runtime_calls WHERE tool='held' AND at>=?", (start,)):
            if at := _at(stamp):
                add(at, OURS, 'held')
    return [{'day': day, 'engine': engine, **counts} for (day, engine), counts in sorted(days.items()) if any(counts.values())]
