"""The owner's tool servers (mcp.servers in OpenClaw's config) as to-dos' runs used them, for machine/app/tool_servers.py.

Use is read from the journal's tool names (<server>__<tool>, also for calls made in Code Mode), never from what a call
carried. The table `tool_servers` is this module's own, names and times only: when each server was first seen here (scope
''), what a session runs or ran without (scope the session; at '' once it is back on) and what a to-do asked back (scope
'todo:' and its id)."""
import re

from machine.timeutil import now


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS tool_servers(scope TEXT NOT NULL,name TEXT NOT NULL,at TEXT NOT NULL,PRIMARY KEY(scope,name))')


def used(db, names, since):
    """(the names a to-do's run called since, how many runs made calls since, when the first run on record that made any
    started)."""
    # CROSS JOIN: run by run, each one's names from the index (preparation_calls_tool), never the calls' own rows: with
    # what they carried those are hundreds of MB, read whole before every start
    calls = db.execute('SELECT DISTINCT r.job_id,lower(c.tool) FROM preparation_runs r CROSS JOIN preparation_calls c ON c.job_id=r.job_id WHERE r.started_at>=?', (since,)).fetchall()
    first = db.execute('SELECT started_at FROM preparation_runs r WHERE EXISTS(SELECT 1 FROM preparation_calls c WHERE c.job_id=r.job_id) '
                       'ORDER BY started_at LIMIT 1').fetchone()
    tools = {tool for _, tool in calls if '__' in tool}
    found = set()
    for name in names:
        # OpenClaw's own prefix (sanitizeServerName): 30 characters, others than letters, digits, _ and - as -, and a
        # number at the end when two come out the same, which counts for both
        safe = re.sub(r'[^A-Za-z0-9_-]', '-', name.strip()) or 'mcp'
        safe = (safe if safe[0].isalpha() else 'mcp-' + safe)[:30].lower()
        if any(t.startswith(safe + '__') or re.match(re.escape(safe[:27]) + r'-\d+__', t) for t in tools):
            found.add(name)
    return found, len({job for job, _ in calls}), first and first[0]


def first_seen(db, names):
    """{name: when it was first seen here}. Those there at the very first look were there before it: ''."""
    known = {r[0]: r[1] for r in db.execute("SELECT name,at FROM tool_servers WHERE scope=''")}
    fresh = [n for n in names if n not in known]
    if fresh or not known:
        at = now() if known else ''
        db.executemany("INSERT OR IGNORE INTO tool_servers(scope,name,at) VALUES('',?,?)", [(n, at) for n in ('', *fresh)])
        known.update(dict.fromkeys(fresh, at))
    return known


def off(db, session):
    """The servers this session runs without now."""
    return {r[0] for r in db.execute("SELECT name FROM tool_servers WHERE scope=? AND at!=''", (session,))}


def ever_off(db, session):
    return bool(db.execute('SELECT 1 FROM tool_servers WHERE scope=? LIMIT 1', (session,)).fetchone())


def set_off(db, session, names):
    """The session's next turn runs without these, and with every other. What it once ran without stays on record, so
    each later start says so to the Gateway again, also after one that never reached it."""
    db.execute("UPDATE tool_servers SET at='' WHERE scope=?", (session,))
    db.executemany('INSERT OR REPLACE INTO tool_servers(scope,name,at) VALUES(?,?,?)', [(session, n, now()) for n in names])


def ask_back(db, suggestion_id, name):
    db.execute('INSERT OR REPLACE INTO tool_servers(scope,name,at) VALUES(?,?,?)', ('todo:' + suggestion_id, name, now()))


def asked_back(db, suggestion_id, since):
    """What this to-do ever asked back, and any to-do since."""
    return {r[0] for r in db.execute("SELECT name FROM tool_servers WHERE scope=? OR (scope LIKE 'todo:%' AND at>=?)", ('todo:' + suggestion_id, since))}
