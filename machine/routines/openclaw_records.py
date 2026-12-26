"""OpenClaw's own skills and scheduled jobs, kept as records (docs/intelligence.md#openclaw-skills-and-jobs-as-records).

Someone who used OpenClaw before The Machine may have built skills and scheduled jobs there, and those live only in
OpenClaw. From the service's ten-minute step, once a day at most, this keeps a copy of each in The Machine's own
database, so what was built there is part of what this Machine knows and moves with an export. Read-only: no OpenClaw
file is written, moved or deleted, and no file appears in its folders: its state database is opened by
routine_imports.open_state (whole: one read transaction, or a still copy when OpenClaw is stopped), for two tables
only (STATE_TABLES, cron_jobs and skill_workshop_changes; an authorizer refuses any other, so a sign-in, key or token
table, inventory.OPENCLAW_SECRET, is never read).

Skills: each folder with a SKILL.md under the workspace's skills/ (The Machine's own, skills/the-machine/, aside) and
each skill made in OpenClaw's skill workshop (agents/<agent>/agent/workshop-skills/<name>/SKILL.md), with what the
workshop's change log says of it (how many changes, the last one's time, action and actor; never its summary). One row
in `skills` each: origin 'openclaw', status 'record', and `imported` {"from": "openclaw", "key", "source", "file_sha",
"workshop", "clipped", "gone"}. A file is read again only when its hash changes; the earlier name, description and
instructions are kept first (change_log). A folder that went keeps its row, marked gone. The walk is bounded: DEPTH
folders down, VISIT_MAX folder entries looked at, no link followed, MAX_SKILLS files, and only a regular file of at
most FILE_BYTES is opened.

A record is only a record. Status 'record' is none of the statuses Skills acts on (on, off, proposed, incoming):
skills.sync writes only 'on' ones to skills/the-machine/, runs, reviews and routines read only 'on' (or 'on' and 'off')
ones, Learning > Skills does not list it or act on it, the knowledge export keeps to 'on' and 'off' and the learnings
export leaves it out. OpenClaw goes on offering its own skills to its runs exactly as before, from its own files.

Jobs: each scheduled job that machine/routines/routine_imports.py does not take (and that no routine or recurring to-do was sorted from),
in `openclaw_jobs`: its id, name, description, schedule, what it says (an agent turn's message, a script, a command
line; never a command's environment), whether it is on and its agent. One row per version: a job whose text changes in
OpenClaw gets a new row, the first and the newest VERSIONS kept; a job that went keeps its rows, marked gone once two
whole reads in a row miss it (`missed`); a read that fails or is cut marks nothing. A job that
routine_imports takes later (turned on, say) keeps its versions, marked taken, and gets no new one while Routines have
it, so it is not kept twice; one Routines never took is never kept here. No job is run, changed or turned into a
routine from here.

Secrets never get in: every text kept (a skill's name, description and instructions, a job's words) passes
journal_scrub.text, the same scrubber as kept run detail, and routine_imports.scrub; a command keeps its line only when
no argument looks like a key (routine_imports.safe_command). What a job says can name people: its name, description,
schedule and text are sealed at rest (message_seal.DERIVED), and Delete permanently takes the person's name and
addresses out of them (forget_person)."""
from __future__ import annotations

import collections
import contextlib
import datetime as dt
import hashlib
import json
import logging
import os
import sqlite3
import stat
from pathlib import Path

from machine import journal_scrub
from machine.routines import routine_imports
from machine.skills import core as skills
from machine import timeutil

LOG = logging.getLogger('personal-assistant')

SCHEMA = '''
CREATE TABLE IF NOT EXISTS openclaw_jobs(store_key TEXT NOT NULL,job_id TEXT NOT NULL,version INTEGER NOT NULL,name TEXT NOT NULL,
  description TEXT,schedule TEXT NOT NULL,prompt TEXT NOT NULL,payload_kind TEXT NOT NULL,enabled INTEGER NOT NULL,agent_id TEXT,
  sha TEXT NOT NULL,seen_at TEXT NOT NULL,gone_at TEXT,taken_at TEXT,missed INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY(store_key,job_id,version));
CREATE TABLE IF NOT EXISTS openclaw_import_state(key TEXT PRIMARY KEY,at TEXT NOT NULL);
'''
STATE_TABLES = ('cron_jobs', 'skill_workshop_changes')  # all this reads of OpenClaw's state database
EVERY_HOURS = 24       # one pass a day at most
MAX_SKILLS = skills.RECORDS_MAX  # skill records kept at most, and SKILL.md files one pass reads at most
MAX_JOBS = 500         # jobs one pass reads at most
VERSIONS = 20          # a job's versions kept: its first and the newest ones
DEPTH = 3              # folders under skills/ a SKILL.md is looked for in (skills/a/b/c/SKILL.md at most)
VISIT_MAX = 5000       # folder entries one pass looks at, at most
FILE_BYTES = 256_000   # a bigger SKILL.md is not read
BODY_CHARS = 64_000    # instructions kept up to here ("clipped" says when more was there)
PROMPT_CHARS = 64_000  # what a job says, kept up to here
NAME_CHARS, ABOUT_CHARS = 200, 2000
SCHEDULE_KEYS = ('kind', 'expr', 'tz', 'everyMs', 'anchorMs', 'at', 'staggerMs')


def ensure(db):
    for statement in SCHEMA.split(';'):
        if statement.strip():
            db.execute(statement)


def _state(db, key):
    row = db.execute('SELECT at FROM openclaw_import_state WHERE key=?', (key,)).fetchone()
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
def clean(text):
    """A text as kept here: secrets in any shape journal_scrub knows, and token-like strings, taken out."""
    return journal_scrub.text(routine_imports.scrub(text))


def _skill(path, key, source):
    """One SKILL.md as a record, or None when it can't be read. Reads only; the caller checked it is a regular file of
    at most FILE_BYTES."""
    try:
        with path.open('rb') as handle:
            raw = handle.read(FILE_BYTES + 1)
    except OSError:
        return None
    if len(raw) > FILE_BYTES:  # grew since it was looked at
        return None
    name, description, body = skills.from_skill_md(raw.decode('utf-8', 'replace'))
    name = skills.one_line(clean(name), NAME_CHARS) or skills.one_line(path.parent.name, NAME_CHARS)
    return {'key': key, 'source': source, 'file_sha': hashlib.sha256(raw).hexdigest(), 'name': name,
            'description': skills.one_line(clean(description), ABOUT_CHARS), 'body': clean(body)[:BODY_CHARS],
            'clipped': len(body) > BODY_CHARS, 'folder': path.parent.name}


class _Walk:
    """What one pass may still look at: VISIT_MAX folder entries and MAX_SKILLS files, links never followed."""

    def __init__(self):
        self.left, self.files, self.cut = VISIT_MAX, 0, False  # cut: a bound was reached, so not everything was seen

    def entries(self, folder):
        """A folder's entries by name, at most what is left to look at (none when it can't be read or is a link)."""
        if self.left <= 0:
            self.cut = True
            return []
        if Path(folder).is_symlink():
            return []
        try:
            with os.scandir(folder) as it:
                got = [e for _, e in zip(range(self.left + 1), it)]
        except OSError:
            return []
        if len(got) > self.left:
            got, self.cut = got[:self.left], True
        self.left -= len(got)
        return sorted(got, key=lambda e: e.name)

    def skill(self, folder):
        """folder/SKILL.md when it is a regular file of at most FILE_BYTES (checked before it is opened), else None."""
        if self.files >= MAX_SKILLS:
            self.cut = True
            return None
        path = Path(folder) / 'SKILL.md'
        try:
            info = path.lstat()
        except OSError:
            return None
        if not stat.S_ISREG(info.st_mode) or info.st_size > FILE_BYTES:
            return None
        self.files += 1
        return path

    def done(self):
        return self.left <= 0 or self.files >= MAX_SKILLS

    @staticmethod
    def folders(entries):
        return [e for e in entries if e.is_dir(follow_symlinks=False)]


def read_skills(workspace, config):
    """The skills OpenClaw has of its own: ([record], the roots that could be read). The workspace's skill folders
    first (breadth first, DEPTH down), then the workshop's; the walk stops at its bounds (_Walk)."""
    found, roots, walk, queue = [], [], _Walk(), collections.deque()
    root = Path(workspace) / 'skills'
    if root.is_dir():
        roots.append('workspace')
        queue.extend((Path(e.path), 1) for e in walk.folders(walk.entries(root)) if e.name != skills.FOLDER)
        while queue and not walk.done():
            folder, depth = queue.popleft()
            path = walk.skill(folder)
            if path:
                rel = folder.relative_to(root).as_posix()
                got = _skill(path, 'openclaw:workspace/' + rel, 'skills/' + rel)
                if got:
                    found.append(got)
            elif depth < DEPTH:  # a skill's own folder is not looked into
                queue.extend((Path(e.path), depth + 1) for e in walk.folders(walk.entries(folder)))
    agents = home(config) / 'agents'
    if agents.is_dir():
        roots.append('workshop')
        for agent in walk.folders(walk.entries(agents)):
            if (Path(agent.path) / 'agent').is_symlink():
                continue
            for skill in walk.folders(walk.entries(Path(agent.path) / 'agent' / 'workshop-skills')):
                path = None if walk.done() else walk.skill(skill.path)
                got = path and _skill(path, f'openclaw:workshop/{agent.name}/{skill.name}', f'workshop-skills/{agent.name}/{skill.name}')
                if got:
                    found.append({**got, 'agent': agent.name})
    # a walk cut short did not see everything: what it missed is not gone, so no root counts as read in full
    return found, [] if walk.cut or queue else roots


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
        with routine_imports.open_state(path) as db:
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
        record = {'store_key': str(store_key), 'job_id': str(job_id), 'name': clean(' '.join(str(name or '').split()))[:NAME_CHARS],
                  'description': clean(str(description or ''))[:ABOUT_CHARS] or None,
                  'schedule': json.dumps({k: schedule[k] for k in SCHEDULE_KEYS if k in schedule}, sort_keys=True),
                  'prompt': clean(text)[:PROMPT_CHARS], 'payload_kind': str(kind or ''), 'enabled': 1 if enabled else 0,
                  'agent_id': str(agent_id or job.get('agentId') or '') or None}
        record['sha'] = hashlib.sha256(json.dumps(record, sort_keys=True).encode()).hexdigest()
        jobs.append(record)
    return (jobs, len(rows) > MAX_JOBS), workshop


def taken(db, config, today, tz=None):
    """The ids of the jobs routine_imports takes: the ones it offers now, and the ones a routine or a recurring to-do
    was sorted from (routines.sorted_origins, recurring_offers), the same checks machine.app.routines makes."""
    from machine.routines import core as routines
    ids = {j['id'] for j in routine_imports.jobs(config, today, tz, strict=True)}  # unread: sqlite3.Error, not "none taken"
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
    for job_id in sorted(taken_ids):  # routine_imports has it now: its versions stay, marked taken, and none is added
        done['taken'] += db.execute('UPDATE openclaw_jobs SET taken_at=? WHERE job_id=? AND taken_at IS NULL AND version=('
                                    'SELECT max(o.version) FROM openclaw_jobs o WHERE o.store_key=openclaw_jobs.store_key AND o.job_id=openclaw_jobs.job_id)',
                                    (stamp, job_id)).rowcount
    seen = set()
    for job in jobs:
        key = (job['store_key'], job['job_id'])
        seen.add(key)
        if job['job_id'] in taken_ids:
            continue
        last = db.execute('SELECT version,sha,gone_at,taken_at,missed FROM openclaw_jobs WHERE store_key=? AND job_id=? ORDER BY version DESC LIMIT 1', key).fetchone()
        if last and last['taken_at']:  # Routines let it go (turned off again, say): a record here again
            db.execute('UPDATE openclaw_jobs SET taken_at=NULL WHERE store_key=? AND job_id=?', key)
        if last and (last['gone_at'] or last['missed']):
            db.execute('UPDATE openclaw_jobs SET gone_at=NULL,missed=0 WHERE store_key=? AND job_id=? AND version=?', (*key, last['version']))
        if last and last['sha'] == job['sha']:
            continue
        version = (last['version'] + 1) if last else 1
        db.execute('INSERT INTO openclaw_jobs(store_key,job_id,version,name,description,schedule,prompt,payload_kind,enabled,agent_id,sha,seen_at) '
                   'VALUES(?,?,?,?,?,?,?,?,?,?,?,?)', (*key, version, job['name'], job['description'], job['schedule'], job['prompt'],
                                                       job['payload_kind'], job['enabled'], job['agent_id'], job['sha'], stamp))
        done['changed' if last else 'new'] += 1
        db.execute('DELETE FROM openclaw_jobs WHERE store_key=? AND job_id=? AND version>1 AND version<=?', (*key, version - VERSIONS + 1))
    if not more:  # every job was read: one missing from two whole reads in a row went (one read alone never says so)
        for store_key, job_id, version in db.execute('SELECT store_key,job_id,max(version) FROM openclaw_jobs GROUP BY store_key,job_id').fetchall():
            if (store_key, job_id) not in seen:
                where = (store_key, job_id, version)
                done['gone'] += db.execute('UPDATE openclaw_jobs SET gone_at=? WHERE store_key=? AND job_id=? AND version=? AND gone_at IS NULL '
                                           'AND missed>=1', (stamp, *where)).rowcount
                db.execute('UPDATE openclaw_jobs SET missed=1 WHERE store_key=? AND job_id=? AND version=? AND gone_at IS NULL', where)
    return done


def run(connect, config, workspace, today, tz=None, current=None):
    """One pass when one is due: read OpenClaw outside any transaction, then keep what changed. Returns what it did,
    or None when it was not due."""
    with connect() as db:
        db.execute('BEGIN IMMEDIATE')
        if not due(db, current):
            return None
        stamp = timeutil.stamp()
        db.execute('INSERT INTO openclaw_import_state(key,at) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET at=excluded.at',
                   ('last_pass', (current or timeutil.clock()).isoformat()))
    found, roots = read_skills(workspace, config)
    state, workshop = read_state(config)
    with connect() as db:
        try:
            ids = taken(db, config, today, tz) if state else set()
        except sqlite3.Error:  # OpenClaw's jobs could not be read whole a second time: no job changes this round
            state, ids = None, set()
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
