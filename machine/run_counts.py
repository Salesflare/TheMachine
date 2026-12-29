"""How the to-do runs went per local day and per engine (The Machine's own, or OpenClaw), for the hosted health report
(activity_report's `todo_runs`): whole numbers and fixed codes only, never a title, a name, an address, an id, a model's or an error's words.

    [{'day': '2026-12-23', 'engine': 'own', 'runs': 6, 'failed': 1, 'empty': 0, 'median_s': 14, 'slowest_s': 40, ...}, ...]

- runs, failed, empty, median_s, slowest_s: runs that ended that day; empty: ended well but saved nothing.
- handed: runs of ours that gave their to-do to OpenClaw, which can do something ours can't (machine/engine/tools/hand_over.py):
  neither run nor failed, since the to-do goes on there at once.
- browser, browser_failed: runs of ours that used the browser, and how many of them failed or saved nothing.
- endings: how those failed and empty runs of ours ended, as {code: runs}; a day without any has none. The code is the one runtime_runs keeps
  (not_saved: it left its to-do open without a result), else how the run ended; settled: it left no words, and its to-do wasn't open anymore.
- held: how often a look in code held a save back once (machine/engine/checks.py); own engine only.
- changed, edited, dismissed, undone, sent, sent_as_is: what the owner did that day with a to-do, counted under the engine
  of the last run that ended on it before. edited: drafts they changed by hand; sent_as_is: sent without that.

A day on which nothing was counted for an engine is left out.

doctor() says the same of every kind of work for `assistant doctor`, which people send along with a bug report."""
from __future__ import annotations

import contextlib
import datetime as dt
import re
import sqlite3
import statistics
from collections import Counter
from pathlib import Path

import timeutil
from machine import feature_flags, openclaw_off
from machine.kinds import SEND

LAYER = 2
DAYS = 7
BACK = 30  # days: an owner's press on a to-do whose last run is older says nothing about the engine now
COUNTS = ('runs', 'failed', 'empty', 'median_s', 'slowest_s', 'handed', 'browser', 'browser_failed', 'held', 'changed', 'edited', 'dismissed', 'undone', 'sent', 'sent_as_is')
CHOICES = {'other': 'changed', 'reject': 'dismissed', 'undo': 'undone', 'reopen': 'undone', 'not_done': 'undone'}
OURS, OPENCLAW = 'own', 'openclaw'


CODE = re.compile('[a-z_]{1,40}')


def code(error, status):
    """How a run ended, as a code: anything else that was kept there never leaves."""
    return next((str(c) for c in (error, status) if CODE.fullmatch(str(c or ''))), 'other')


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
    days, seconds, last, endings = {}, {}, {}, {}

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
        if engine == OURS and (status != 'ok' or not saved) and b.astimezone(tz).date() <= today:
            endings.setdefault((b.astimezone(tz).date().isoformat(), engine), Counter())[code(ours[run_id], 'settled' if status == 'ok' else status)] += 1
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
    return [{'day': day, 'engine': engine, **counts, **({'endings': dict(endings[day, engine])} if (day, engine) in endings else {})} for (day, engine), counts in sorted(days.items()) if any(counts.values())]


KINDS = {'preparation': 'to-dos', 'review': 'new messages', 'profile': 'learning about you', 'skills': 'Find my skills', 'routine': 'routines', 'page': 'pages', 'connector': 'connectors'}


def by_kind(db, now, since, alone=False):
    """{kind: {'done', 'failed', 'openclaw', 'median_s', 'why'}} of the runs that ended since then. openclaw: done there, also those
    ours gave away. why: our failures' codes, the most common first. alone: OpenClaw was never
    here, so a run without a row of our engine's is one that never got to it."""
    tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    if not {'runs', 'runtime_runs'} <= tables:
        return {}
    found, took, why = {}, {}, {}
    for kind, began, ended, status, ours, error in db.execute(
            'SELECT r.kind,r.started_at,r.finished_at,r.status,o.id IS NOT NULL,o.error FROM runs r LEFT JOIN runtime_runs o ON o.id=r.id '
            'WHERE datetime(r.finished_at)>=datetime(?) AND datetime(r.finished_at)<=datetime(?)', (since.isoformat(), now.isoformat())):
        a, b = _at(began), _at(ended)
        if kind not in KINDS or not a or not b or status == 'aborted' or error == 'handed_over':  # that one ran on as another run, OpenClaw's
            continue
        entry = found.setdefault(kind, {'done': 0, 'failed': 0, 'openclaw': 0})
        if not ours and not alone:
            entry['openclaw'] += 1
        elif status == 'ok':
            entry['done'] += 1
            took.setdefault(kind, []).append((b - a).total_seconds())
        else:
            entry['failed'] += 1
            why.setdefault(kind, Counter())[code(error, status)] += 1
    for kind, entry in found.items():
        entry['median_s'] = round(statistics.median(took[kind])) if kind in took else None
        entry['why'] = [code for code, _ in why.get(kind, Counter()).most_common(2)]
    return found


def short_calls(db, since):
    """The one-shot calls from that day on, as by_kind has them; their time is the average. None without any."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='model_use'").fetchone():
        return None
    rows = {way: (calls, failed, ms) for way, calls, failed, ms in db.execute(
        'SELECT way,sum(calls),sum(failed),sum(whole_ms) FROM model_use WHERE day>=? GROUP BY way', (since.date().isoformat(),))}
    if not rows:
        return None
    calls, failed, ms = rows.get('engine', (0, 0, 0))
    return {'done': calls - failed, 'failed': failed, 'openclaw': rows.get('gateway', (0,))[0] + rows.get('cli', (0,))[0], 'median_s': round(ms / calls) // 1000 if calls else None, 'why': []}


def said(name, entry):
    took = '' if entry['median_s'] is None else f" (usually {entry['median_s']} s)" if entry['median_s'] else ' (usually under 1 s)'
    parts = [f"{entry['done']} done{took}", f"{entry['failed']} failed{' (' + ', '.join(entry['why']) + ')' if entry['why'] else ''}", f"{entry['openclaw']} by OpenClaw"]
    return f"{name}: {', '.join(p for p, n in zip(parts, (entry['done'], entry['failed'], entry['openclaw'])) if n) or '0'}"


def doctor(config, now=None):
    """`assistant doctor`'s lines on our own engine, in the last day and the last week: numbers and fixed words only, as people send them to
    us. Nothing while it is off."""
    path = Path((config or {}).get('database') or '').expanduser()
    if not feature_flags.on(config, 'own_loop') or not path.is_file():
        return
    now = now or timeutil.clock()
    try:
        with contextlib.closing(sqlite3.connect(f'file:{path}?mode=ro', uri=True, timeout=5)) as db:
            for words, days in (('last day', 1), ('last 7 days', 7)):
                since = now - dt.timedelta(days=days)
                runs, short = by_kind(db, now, since, openclaw_off.never(config)), short_calls(db, since.astimezone(dt.timezone.utc))
                parts = [said(name, runs[kind]) for kind, name in KINDS.items() if kind in runs] + ([said('short questions', short)] if short else [])
                failed, done = (sum(e[k] for e in (*runs.values(), *([short] if short else ()))) for k in ('failed', 'done'))
                yield ('!' if failed > 2 and failed * 4 > done else '✓', f"The Machine's own engine, {words}: {'; '.join(parts) or 'no work'}",
                       'send this in a bug report (Settings, or the dashboard footer)' if failed > 2 and failed * 4 > done else '')
    except sqlite3.Error as error:
        yield ('!', f"The Machine's own engine: its runs can't be read ({type(error).__name__})", '')
