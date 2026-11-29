"""OpenClaw's own skills and scheduled jobs, kept as records (docs/intelligence.md#openclaw-skills-and-jobs-as-records).

Someone who used OpenClaw before The Machine may have built skills and scheduled jobs there, and those live only in
OpenClaw. From the service's ten-minute step, once a day at most, this keeps a copy of each in The Machine's own
database, so what was built there is part of what this Machine knows and moves with an export. Read-only: no OpenClaw
file is written, moved or deleted, and OpenClaw's state database is opened read-only (mode=ro), for two tables only
(STATE_TABLES, cron_jobs and skill_workshop_changes; an authorizer refuses any other, so a sign-in, key or token table,
inventory.OPENCLAW_SECRET, is never read).

Skills: each folder with a SKILL.md under the workspace's skills/ (The Machine's own, skills/the-machine/, aside) and
each skill made in OpenClaw's skill workshop (agents/<agent>/agent/workshop-skills/<name>/SKILL.md), with what the
workshop's change log says of it (how many changes, the last one's time, action and actor; never its summary). One row
in `skills` each: origin 'openclaw', status 'record', and `imported` {"from": "openclaw", "key", "source", "file_sha",
"workshop", "clipped", "gone"}. A file is read again only when its hash changes; the earlier name, description and
instructions are kept first (change_log). A folder that went keeps its row, marked gone.

A record is only a record. Status 'record' is none of the statuses Skills acts on (on, off, proposed, incoming):
skills.sync writes only 'on' ones to skills/the-machine/, runs, reviews and routines read only 'on' (or 'on' and 'off')
ones, Settings > Skills does not list it and the knowledge export keeps to 'on' and 'off'. OpenClaw goes on offering
its own skills to its runs exactly as before, from its own files.

Jobs: each scheduled job that routine_imports.py does not take (and that no routine or recurring to-do was sorted from),
in `openclaw_jobs`: its id, name, description, schedule, what it says (an agent turn's message, a script, a command
line; never a command's environment), whether it is on and its agent. One row per version: a job whose text changes in
OpenClaw gets a new row, the first and the newest VERSIONS kept; a job that went keeps its rows, marked gone. A job that
routine_imports takes later loses its rows here: the routine's own row is its record then. No job is run, changed or
turned into a routine from here.

What a job says can name people: its name, description, schedule and text are sealed at rest (message_seal.DERIVED),
Delete permanently takes the person's name and addresses out of them (forget_person), and token-like strings never
get in (routine_imports.scrub)."""
from __future__ import annotations

import contextlib
import datetime as dt
import hashlib
import json
import logging
import sqlite3
from pathlib import Path

import routine_imports
import skills
import timeutil

LOG = logging.getLogger('personal-assistant')

SCHEMA = '''
CREATE TABLE IF NOT EXISTS openclaw_jobs(store_key TEXT NOT NULL,job_id TEXT NOT NULL,version INTEGER NOT NULL,name TEXT NOT NULL,
  description TEXT,schedule TEXT NOT NULL,prompt TEXT NOT NULL,payload_kind TEXT NOT NULL,enabled INTEGER NOT NULL,agent_id TEXT,
  sha TEXT NOT NULL,seen_at TEXT NOT NULL,gone_at TEXT,PRIMARY KEY(store_key,job_id,version));
CREATE TABLE IF NOT EXISTS openclaw_import_state(key TEXT PRIMARY KEY,value TEXT NOT NULL);
'''
STATE_TABLES = ('cron_jobs', 'skill_workshop_changes')  # all this reads of OpenClaw's state database
EVERY_HOURS = 24       # one pass a day at most
MAX_SKILLS = skills.RECORDS_MAX  # skill records kept at most
MAX_JOBS = 500         # jobs one pass reads at most
VERSIONS = 20          # a job's versions kept: its first and the newest ones
FILE_BYTES = 256_000   # a SKILL.md is read up to here
BODY_CHARS = 64_000    # instructions kept up to here ("clipped" says when more was there)
PROMPT_CHARS = 64_000  # what a job says, kept up to here
NAME_CHARS, ABOUT_CHARS = 200, 2000
SCHEDULE_KEYS = ('kind', 'expr', 'tz', 'everyMs', 'anchorMs', 'at', 'staggerMs')


def ensure(db):
    for statement in SCHEMA.split(';'):
        if statement.strip():
            db.execute(statement)


def _state(db, key):
    row = db.execute('SELECT value FROM openclaw_import_state WHERE key=?', (key,)).fetchone()
    return row[0] if row else None


def due(db, current=None):
    """Whether a pass may run: not within EVERY_HOURS of the last one."""
    ensure(db)
    last = _state(db, 'last_pass')
    current = current or timeutil.clock()
    return not last or current - dt.datetime.fromisoformat(last) >= dt.timedelta(hours=EVERY_HOURS)


def home(config):
    """OpenClaw's home folder (~/.openclaw): the one its state database is in."""
    return routine_imports.state_path(config).parent.parent


# -- Reading OpenClaw (never writing) ---------------------------------------------------------------------------------
def _inside(path, root):
    """The path is under root with no link on the way: a link could lead anywhere."""
    try:
        parts = path.relative_to(root).parts
    except ValueError:
        return False
    return not any((root.joinpath(*parts[:n])).is_symlink() for n in range(1, len(parts) + 1))


def _skill(path, key, source):
    """One SKILL.md as a record, or None when it can't be read. Reads only."""
    try:
        with path.open('rb') as handle:
            raw = handle.read(FILE_BYTES + 1)
    except OSError:
        return None
    text = raw[:FILE_BYTES].decode('utf-8', 'replace')
    name, description, body = skills.from_skill_md(text)
    name = skills.one_line(name, NAME_CHARS) or skills.one_line(path.parent.name, NAME_CHARS)
    return {'key': key, 'source': source, 'file_sha': hashlib.sha256(raw).hexdigest(), 'name': name,
            'description': skills.one_line(description, ABOUT_CHARS), 'body': body[:BODY_CHARS],
            'clipped': len(raw) > FILE_BYTES or len(body) > BODY_CHARS, 'folder': path.parent.name}


def read_skills(workspace, config):
    """The skills OpenClaw has of its own: ([record], the roots that could be read). The workspace's skill folders
    first, then the workshop's, at most MAX_SKILLS."""
    found, roots = [], []
    root = Path(workspace) / 'skills'
    if root.is_dir():
        roots.append('workspace')
        for path in sorted(root.rglob('SKILL.md')):
            rel = path.relative_to(root)
            if rel.parts[0] == skills.FOLDER or len(rel.parts) > 4 or not _inside(path, root):
                continue
            got = _skill(path, 'openclaw:workspace/' + rel.parent.as_posix(), 'skills/' + rel.parent.as_posix())
            if got:
                found.append(got)
    agents = home(config) / 'agents'
    if agents.is_dir():
        roots.append('workshop')
        for path in sorted(agents.glob('*/agent/workshop-skills/*/SKILL.md')):
            if not _inside(path, agents):
                continue
            agent = path.relative_to(agents).parts[0]
            got = _skill(path, f'openclaw:workshop/{agent}/{path.parent.name}', f'workshop-skills/{agent}/{path.parent.name}')
            if got:
                found.append({**got, 'agent': agent})
    return found[:MAX_SKILLS], roots


def _only_these(action, table, *_):
    """The state database's authorizer: reads of STATE_TABLES only (and SQLite's own schema)."""
    if action == sqlite3.SQLITE_READ and table not in STATE_TABLES and table not in ('sqlite_master', 'sqlite_schema'):
        return sqlite3.SQLITE_DENY
    return sqlite3.SQLITE_OK


def read_state(config):
    """OpenClaw's jobs and the workshop's changes, read-only: (jobs or None when there is no state to read,
    {(agent, skill name): what the workshop's log says}). A job: its fields as kept here, with `sha`."""
    path = routine_imports.state_path(config)
    if not path.is_file():
        return None, {}
    jobs, workshop = [], {}
    try:
        with contextlib.closing(sqlite3.connect(f'file:{path}?mode=ro', uri=True, timeout=2)) as db:
            db.set_authorizer(_only_these)
            rows = db.execute('SELECT store_key,job_id,name,description,enabled,agent_id,payload_kind,job_json FROM cron_jobs '
                              'ORDER BY store_key,sort_order,job_id LIMIT ?', (MAX_JOBS + 1,)).fetchall()
            with contextlib.suppress(sqlite3.Error):  # an OpenClaw without the workshop
                # the newest change's action, actor and version come with max() (SQLite's bare columns)
                for agent, name, n, at, action, actor, version in db.execute(
                        'SELECT agent_id,skill_name,count(*),max(created_at_ms),action,actor,version_id FROM skill_workshop_changes '
                        'GROUP BY agent_id,skill_name').fetchall():
                    workshop[(str(agent), str(name))] = {'changes': n, 'last_at': at, 'last_action': action, 'last_actor': actor,
                                                         **({'version_id': str(version)} if version else {})}
    except sqlite3.Error as error:
        LOG.info('openclaw records: the state database could not be read error=%s', type(error).__name__)
        return None, {}
    for store_key, job_id, name, description, enabled, agent_id, kind, job_json in rows[:MAX_JOBS]:
        try:
            job = json.loads(job_json or '{}')
        except ValueError:
            job = {}
        job = job if isinstance(job, dict) else {}
        payload = job.get('payload') if isinstance(job.get('payload'), dict) else {}
        if kind == 'command':  # the command line only: never its environment, and no argument that looks like a key
            text = routine_imports.safe_command(payload.get('argv')) or '[removed]'
            if payload.get('cwd'):
                text += '\n(in ' + str(payload['cwd']) + ')'
        elif kind == 'script':
            text = str(payload.get('script') or '')
        else:
            text = str(payload.get('message') or payload.get('text') or payload.get('prompt') or '')
        schedule = job.get('schedule') if isinstance(job.get('schedule'), dict) else {}
        record = {'store_key': str(store_key), 'job_id': str(job_id), 'name': routine_imports.scrub(' '.join(str(name or '').split()))[:NAME_CHARS],
                  'description': routine_imports.scrub(str(description or ''))[:ABOUT_CHARS] or None,
                  'schedule': json.dumps({k: schedule[k] for k in SCHEDULE_KEYS if k in schedule}, sort_keys=True),
                  'prompt': routine_imports.scrub(text)[:PROMPT_CHARS], 'payload_kind': str(kind or ''), 'enabled': 1 if enabled else 0,
                  'agent_id': str(agent_id or job.get('agentId') or '') or None}
        record['sha'] = hashlib.sha256(json.dumps(record, sort_keys=True).encode()).hexdigest()
        jobs.append(record)
    return (jobs, len(rows) > MAX_JOBS), workshop


def taken(db, config, today, tz=None):
    """The ids of the jobs routine_imports takes: the ones it offers now, and the ones a routine or a recurring to-do
    was sorted from (routines.sorted_origins, recurring_offers), the same checks routines_app makes."""
    import routines
    ids = {j['id'] for j in routine_imports.jobs(config, today, tz)}
    with contextlib.suppress(sqlite3.OperationalError):  # a database without routines yet
        ids |= {o[9:] for o in routines.sorted_origins(db) if str(o).startswith('openclaw:')}
    with contextlib.suppress(sqlite3.OperationalError):
        ids |= {k[9:] for (k,) in db.execute("SELECT key FROM recurring_offers WHERE key LIKE 'openclaw:%'")}
    return ids


# -- Keeping them here ------------------------------------------------------------------------------------------------
def _keep_skills(db, found, roots, workshop, stamp):
    """The skills read, as records (skills.keep_record writes them); one whose root was read but is not there any more
    is marked gone."""
    done = {'new': 0, 'changed': 0, 'gone': 0}
    for item in found:
        agent = item.get('agent', '')
        info = workshop.get((agent, item['folder'])) or workshop.get((agent, item['name']))
        imported = {'from': skills.RECORD_ORIGIN, 'key': item['key'], 'source': item['source'], 'file_sha': item['file_sha'],
                    **({'workshop': info} if info else {}), **({'clipped': True} if item['clipped'] else {})}
        what = skills.keep_record(db, item['key'], item['folder'], item['name'], item['description'], item['body'], imported, stamp)
        if what:
            done[what] += 1
    if len(found) < MAX_SKILLS:  # every skill was read: one not among them went
        keys = {f['key'] for f in found}
        for skill_id, imported in skills.records(db).items():
            where = str(imported.get('key', '')).split(':', 1)[-1].split('/', 1)[0]
            if imported.get('key') not in keys and where in roots and skills.record_gone(db, skill_id, stamp):
                done['gone'] += 1
    return done


def _keep_jobs(db, jobs, more, taken_ids, stamp):
    done = {'new': 0, 'changed': 0, 'gone': 0, 'taken': 0}
    for job_id in sorted(taken_ids):  # routine_imports has it now: the routine's row is its record
        done['taken'] += db.execute('DELETE FROM openclaw_jobs WHERE job_id=?', (job_id,)).rowcount
    seen = set()
    for job in jobs:
        if job['job_id'] in taken_ids:
            continue
        key = (job['store_key'], job['job_id'])
        seen.add(key)
        last = db.execute('SELECT version,sha,gone_at FROM openclaw_jobs WHERE store_key=? AND job_id=? ORDER BY version DESC LIMIT 1', key).fetchone()
        if last and last['sha'] == job['sha']:
            if last['gone_at']:
                db.execute('UPDATE openclaw_jobs SET gone_at=NULL WHERE store_key=? AND job_id=? AND version=?', (*key, last['version']))
            continue
        version = (last['version'] + 1) if last else 1
        db.execute('INSERT INTO openclaw_jobs(store_key,job_id,version,name,description,schedule,prompt,payload_kind,enabled,agent_id,sha,seen_at) '
                   'VALUES(?,?,?,?,?,?,?,?,?,?,?,?)', (*key, version, job['name'], job['description'], job['schedule'], job['prompt'],
                                                       job['payload_kind'], job['enabled'], job['agent_id'], job['sha'], stamp))
        done['changed' if last else 'new'] += 1
        db.execute('DELETE FROM openclaw_jobs WHERE store_key=? AND job_id=? AND version>1 AND version<=?', (*key, version - VERSIONS + 1))
    if not more:  # every job was read: one that is not there any more went
        for store_key, job_id, version in db.execute('SELECT store_key,job_id,max(version) FROM openclaw_jobs GROUP BY store_key,job_id').fetchall():
            if (store_key, job_id) not in seen:
                done['gone'] += db.execute('UPDATE openclaw_jobs SET gone_at=? WHERE store_key=? AND job_id=? AND version=? AND gone_at IS NULL',
                                           (stamp, store_key, job_id, version)).rowcount
    return done


def run(connect, config, workspace, today, tz=None, current=None):
    """One pass when one is due: read OpenClaw outside any transaction, then keep what changed. Returns what it did,
    or None when it was not due."""
    with connect() as db:
        db.execute('BEGIN IMMEDIATE')
        if not due(db, current):
            return None
        stamp = timeutil.stamp()
        db.execute('INSERT INTO openclaw_import_state(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value',
                   ('last_pass', (current or timeutil.clock()).isoformat()))
    found, roots = read_skills(workspace, config)
    state, workshop = read_state(config)
    with connect() as db:
        ids = taken(db, config, today, tz) if state else set()
        db.execute('BEGIN IMMEDIATE')
        skills.ensure(db)
        out = {'skills': _keep_skills(db, found, roots, workshop, stamp)}
        if state:
            out['jobs'] = _keep_jobs(db, state[0], state[1], ids, stamp)
    LOG.info('openclaw records %s', json.dumps(out, sort_keys=True))
    return out


def forget_person(db, about, scrub):
    """Delete permanently: a job's words that name the person lose their name and addresses. about(text) -> True when a
    text names them; scrub(text) -> the text without them. The texts are sealed at rest, so they are read through this
    connection and tested here. Returns how many rows changed."""
    with contextlib.suppress(sqlite3.OperationalError):  # no records yet
        rows = db.execute('SELECT store_key,job_id,version,name,description,schedule,prompt FROM openclaw_jobs').fetchall()
        done = 0
        for r in rows:
            if any(about(r[c]) for c in ('name', 'description', 'schedule', 'prompt')):
                db.execute('UPDATE openclaw_jobs SET name=?,description=?,schedule=?,prompt=? WHERE store_key=? AND job_id=? AND version=?',
                           (scrub(r['name']), scrub(r['description']), scrub(r['schedule']), scrub(r['prompt']), r['store_key'], r['job_id'], r['version']))
                done += 1
        return done
    return 0
