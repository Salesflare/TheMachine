"""OpenClaw's own skills and scheduled jobs kept as records (openclaw_records.py, docs/intelligence.md): read once a day
at most, again only when a file's or job's hash changes; OpenClaw's files and state database are never written, its
sign-in and token tables never read; the jobs routine_imports takes are not kept twice; a record is never synced,
listed or offered. A made-up OpenClaw home and workspace in a temporary folder, no model call, no send."""
import datetime as dt
import hashlib
import json
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
import openclaw_records as oc
import skills
from machine.export import inventory

TODAY = dt.date(2026, 11, 29)
NOW = dt.datetime(2026, 11, 29, 9, 0, tzinfo=dt.timezone.utc)
TAKEN = 'a1b2c3d4-0000-4000-8000-000000000001'      # on, a model turn, once a day: routine_imports takes it
OFF = 'a1b2c3d4-0000-4000-8000-000000000002'        # off: kept here
HOURLY = 'a1b2c3d4-0000-4000-8000-000000000003'     # more than once a day: kept here
COMMAND = 'a1b2c3d4-0000-4000-8000-000000000004'    # a command, with an environment that never comes along
SORTED = 'a1b2c3d4-0000-4000-8000-000000000005'     # qualifies, but a recurring to-do offer was sorted from it already


def skill_md(name, description, body):
    return f'---\nname: {name}\ndescription: {description}\nmetadata: {{"env": ["SECRET"]}}\n---\n\n{body}\n'


def job(job_id, name, kind, payload, schedule, enabled=1, order=0, description=None):
    return ('main', job_id, name, description, enabled, 'main', kind,
            json.dumps({'id': job_id, 'schedule': schedule, 'payload': {'kind': kind, **payload}, 'state': {'lastRunAtMs': 1}}), order)


def cron(expr):
    return {'kind': 'cron', 'expr': expr, 'tz': 'Europe/Brussels'}


# Made-up secrets the way a job's text can hold them: none may be kept
SECRETS = {'export X_TOKEN=': 'ab12cd34ef56gh78ij90', '-H "X-Api-Key: ': 'k3y9Wq2Lm8Zp4Rt6', '--token=': 'zz12yy34xx56ww78vv90',
           'Authorization: Basic ': 'dXNlcjpwYXNzd29yZDE', 'https://ops:': 'gl4ss-H0use', 'with password ': 'hunter2x',
           'aws ': 'AK' + 'IA' + 'Q3EXAMPLE7KEY9AB', 'key ': 'sk' + '-abcdefghijklmnop1234'}
SWEEP = ('Sweep the inbox for anything urgent. ' + ' '.join(k + v + ('"' if k.startswith('-H') else '@ops.example.com' if k.startswith('https') else '')
                                                           for k, v in SECRETS.items()) + '.')

JOBS = [
    job(TAKEN, 'Morning brief', 'agentTurn', {'message': 'Write the morning brief from the inbox and calendar.'}, cron('0 7 * * *')),
    job(OFF, 'Lee check-in', 'agentTurn', {'message': 'Ask Lee Parker how the Globex renewal is going.'}, cron('0 9 * * 1'), enabled=0, order=1),
    job(HOURLY, 'Inbox sweep', 'agentTurn', {'message': SWEEP}, cron('0 * * * *'), order=2),
    job(COMMAND, 'Collector', 'command', {'argv': ['python3', '/opt/collect.py', '--out', '/tmp/c.json'], 'cwd': '/opt',
                                          'env': {'API_TOKEN': 'env-secret-never-kept'}}, cron('45 6 * * *'), order=3),
    job(SORTED, 'Weekly bills', 'agentTurn', {'message': 'Pay the weekly bills that are due this week.'}, cron('0 8 * * 5'), order=4),
]


def files_digest(root):
    """Every file under root, by path, with its bytes' hash: what this must never change."""
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(root.rglob('*')) if p.is_file()}


class Records(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dir = Path(temp.name)
        self.home = self.dir / 'openclaw'
        self.workspace = self.dir / 'workspace'
        self.state = self.home / 'state' / 'openclaw.sqlite'
        self.state.parent.mkdir(parents=True)
        own = self.workspace / 'skills'
        self.write(own / 'release-notes' / 'SKILL.md', skill_md('release-notes', 'When a release is cut: write its notes.', 'Read the merged PRs, then write.'))
        self.write(own / 'invoices' / 'SKILL.md', skill_md('invoices', 'When an invoice arrives: file it.', 'Save the PDF to the invoices folder.'))
        self.write(own / skills.FOLDER / 'mine' / 'SKILL.md', skill_md('mine', 'The Machine\'s own skill.', 'Never read as an OpenClaw one.'))
        self.write(own / skills.FOLDER / skills.MARKER, 'Kept by The Machine.\n')
        self.write(self.home / 'agents' / 'main' / 'agent' / 'workshop-skills' / 'triage' / 'SKILL.md',
                   skill_md('triage', 'When the inbox is full: sort it.', 'Sort by sender, then by date.'))
        with closing(sqlite3.connect(self.state)) as db, db:
            db.execute('CREATE TABLE cron_jobs(store_key TEXT NOT NULL,job_id TEXT NOT NULL,name TEXT NOT NULL,description TEXT,enabled INTEGER NOT NULL,'
                       'agent_id TEXT,payload_kind TEXT NOT NULL,job_json TEXT NOT NULL,sort_order INTEGER NOT NULL DEFAULT 0,PRIMARY KEY(store_key,job_id))')
            db.executemany('INSERT INTO cron_jobs VALUES(?,?,?,?,?,?,?,?,?)', JOBS)
            db.execute('CREATE TABLE skill_workshop_changes(cursor_id INTEGER,change_id TEXT PRIMARY KEY,agent_id TEXT,skill_name TEXT,action TEXT,'
                       'actor TEXT,summary TEXT,version_id TEXT,session_key TEXT,run_id TEXT,created_at_ms INTEGER)')
            db.executemany('INSERT INTO skill_workshop_changes VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                           [(1, 'c1', 'main', 'triage', 'create', 'agent', 'made it', 'v1', None, None, 1000),
                            (2, 'c2', 'main', 'triage', 'patch', 'review', 'tightened it', 'v2', None, None, 2000)])
            for secret in ('auth_profiles', 'device_tokens', 'credential_store'):
                db.execute(f'CREATE TABLE {secret}(id TEXT,value TEXT)')
                db.execute(f"INSERT INTO {secret} VALUES('x','secret-value')")
        self.config = {'openclaw_state': str(self.state)}
        self.store = machine_main.Store(self.dir / 'events.sqlite')
        with self.store.connect() as db:
            db.execute("INSERT INTO recurring_offers(key,source,title,text,rule,anchor,created_at) VALUES(?,?,?,?,?,?,?)",
                       ('openclaw:' + SORTED, 'openclaw', 'Weekly bills', 'Pay the bills', '{}', '2026-11-27', NOW.isoformat()))

    @staticmethod
    def write(path, text):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def run_pass(self, at=NOW):
        return oc.run(self.store.connect, self.config, self.workspace, TODAY, current=at)

    def rows(self, sql, *args):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute(sql, args)]

    def records(self):
        return {json.loads(r['imported'])['key']: r for r in self.rows("SELECT * FROM skills WHERE origin='openclaw' ORDER BY id")}

    def test_once_then_only_a_change_comes_again(self):
        before = files_digest(self.home) | files_digest(self.workspace)
        done = self.run_pass()
        self.assertEqual(done['skills'], {'new': 3, 'changed': 0, 'gone': 0})
        self.assertEqual(done['jobs'], {'new': 3, 'changed': 0, 'gone': 0, 'taken': 0})
        found = self.records()
        self.assertEqual(sorted(found), ['openclaw:workshop/main/triage', 'openclaw:workspace/invoices', 'openclaw:workspace/release-notes'])
        notes = found['openclaw:workspace/release-notes']
        self.assertEqual((notes['name'], notes['description'], notes['body'], notes['status'], notes['version']),
                         ('release-notes', 'When a release is cut: write its notes.', 'Read the merged PRs, then write.', 'record', 1))
        self.assertNotIn('SECRET', notes['body'])  # OpenClaw's metadata never comes along
        workshop = json.loads(found['openclaw:workshop/main/triage']['imported'])['workshop']
        self.assertEqual(workshop, {'changes': 2, 'last_at': 2000, 'last_action': 'patch', 'last_actor': 'review', 'version_id': 'v2'})
        # The same day: not due. A day later, nothing changed: nothing written again.
        self.assertIsNone(self.run_pass(NOW + dt.timedelta(hours=3)))
        self.assertEqual(self.run_pass(NOW + dt.timedelta(days=1))['skills'], {'new': 0, 'changed': 0, 'gone': 0})
        self.assertEqual(self.records()['openclaw:workspace/release-notes']['version'], 1)
        self.assertEqual(files_digest(self.home) | files_digest(self.workspace), before)  # OpenClaw's files: untouched
        # A changed file comes again as a new version, the old words kept first (change_log); a removed one is marked gone.
        self.write(self.workspace / 'skills' / 'release-notes' / 'SKILL.md',
                   skill_md('release-notes', 'When a release is cut: write its notes.', 'Read the merged PRs and the changelog, then write.'))
        (self.workspace / 'skills' / 'invoices' / 'SKILL.md').unlink()
        self.assertEqual(self.run_pass(NOW + dt.timedelta(days=2))['skills'], {'new': 0, 'changed': 1, 'gone': 1})
        found = self.records()
        self.assertEqual((found['openclaw:workspace/release-notes']['version'], found['openclaw:workspace/release-notes']['body']),
                         (2, 'Read the merged PRs and the changelog, then write.'))
        self.assertEqual(self.rows("SELECT field,old,actor,why FROM changes WHERE tbl='skills'"),
                         [{'field': 'body', 'old': 'Read the merged PRs, then write.', 'actor': 'openclaw', 'why': 'import'}])
        self.assertTrue(json.loads(found['openclaw:workspace/invoices']['imported'])['gone'])

    def test_a_job_once_a_change_as_a_new_version_and_one_that_went(self):
        self.run_pass()
        jobs = {r['job_id']: r for r in self.rows('SELECT * FROM openclaw_jobs')}
        self.assertEqual(sorted(jobs), sorted([OFF, HOURLY, COMMAND]))  # TAKEN and SORTED are routine_imports' own
        off = jobs[OFF]
        self.assertEqual((off['name'], off['enabled'], off['agent_id'], off['payload_kind'], json.loads(off['schedule'])),
                         ('Lee check-in', 0, 'main', 'agentTurn', cron('0 9 * * 1')))
        self.assertEqual(off['prompt'], 'Ask Lee Parker how the Globex renewal is going.')
        for value in SECRETS.values():  # a secret in any of its shapes never gets in (journal_scrub.text)
            self.assertNotIn(value, jobs[HOURLY]['prompt'])
        self.assertIn('Sweep the inbox for anything urgent.', jobs[HOURLY]['prompt'])
        self.assertEqual(jobs[COMMAND]['prompt'], 'python3 /opt/collect.py --out /tmp/c.json\n(in /opt)')
        self.assertNotIn('env-secret', json.dumps(jobs))
        with closing(sqlite3.connect(self.state)) as db, db:  # OpenClaw ran it (state only) and its owner edited another
            db.execute("UPDATE cron_jobs SET job_json=replace(job_json,'\"lastRunAtMs\": 1','\"lastRunAtMs\": 2') WHERE job_id=?", (OFF,))
            db.execute("UPDATE cron_jobs SET job_json=replace(job_json,'anything urgent','anything urgent or overdue') WHERE job_id=?", (HOURLY,))
            db.execute('DELETE FROM cron_jobs WHERE job_id=?', (COMMAND,))
        self.assertEqual(self.run_pass(NOW + dt.timedelta(days=1))['jobs'], {'new': 0, 'changed': 1, 'gone': 1, 'taken': 0})
        self.assertEqual([(r['job_id'], r['version'], bool(r['gone_at'])) for r in self.rows('SELECT * FROM openclaw_jobs ORDER BY job_id,version')],
                         [(OFF, 1, False), (HOURLY, 1, False), (HOURLY, 2, False), (COMMAND, 1, True)])
        # Turned on in OpenClaw: routine_imports takes it now. Its versions stay, marked taken, and no new one is added
        # while Routines have it, so it is not kept twice; turned off again, it is a record here again.
        with closing(sqlite3.connect(self.state)) as db, db:
            db.execute('UPDATE cron_jobs SET enabled=1 WHERE job_id=?', (OFF,))
        self.assertEqual(self.run_pass(NOW + dt.timedelta(days=2))['jobs']['taken'], 1)
        self.assertEqual([(r['version'], r['enabled'], bool(r['taken_at'])) for r in self.rows('SELECT * FROM openclaw_jobs WHERE job_id=?', OFF)],
                         [(1, 0, True)])
        self.assertEqual(self.run_pass(NOW + dt.timedelta(days=3))['jobs']['taken'], 0)  # once
        with closing(sqlite3.connect(self.state)) as db, db:
            db.execute('UPDATE cron_jobs SET enabled=0 WHERE job_id=?', (OFF,))
        self.run_pass(NOW + dt.timedelta(days=4))
        self.assertEqual([(r['version'], bool(r['taken_at'])) for r in self.rows('SELECT * FROM openclaw_jobs WHERE job_id=?', OFF)], [(1, False)])
        self.assertEqual(self.rows('SELECT job_id FROM openclaw_jobs WHERE job_id IN (?,?)', TAKEN, SORTED), [])  # never recorded

    def test_a_skills_secrets_stay_out_and_no_record_leaves_by_the_learnings_export(self):
        import learnings
        path = self.workspace / 'skills' / 'deploy' / 'SKILL.md'
        self.write(path, skill_md('deploy', 'When a release is ready: deploy it.', 'Run deploy --token ab12cd34ef56gh78ij90 then check.'))
        self.run_pass()
        body = self.records()['openclaw:workspace/deploy']['body']
        self.assertNotIn('ab12cd34ef56gh78ij90', body)
        self.assertIn('Run deploy --token', body)
        self.write(path, skill_md('deploy', 'When a release is ready: deploy it.', 'Run deploy, then check the logs.'))
        self.run_pass(NOW + dt.timedelta(days=1))
        self.assertNotIn('ab12cd34ef56gh78ij90', json.dumps(self.rows("SELECT * FROM changes WHERE tbl='skills'")))  # the older words too
        exported = learnings.export(self.dir / 'events.sqlite')['tables'].get('skills', [])
        self.assertFalse([r for r in exported if r['status'] == 'record' or r['origin'] == 'openclaw'], exported)

    def test_a_stopped_openclaws_folder_gets_no_new_file(self):
        """A WAL database with OpenClaw stopped has no -wal next to it; reading it must not make one (or a -shm)."""
        import routine_imports
        with closing(sqlite3.connect(self.state)) as db:
            db.execute('PRAGMA journal_mode=WAL')
        everything = lambda: sorted(str(p.relative_to(self.dir)) for p in self.dir.rglob('*') if 'events.sqlite' not in p.name)  # noqa: E731
        before = everything()
        self.assertNotIn(self.state.name + '-wal', [p.name for p in self.state.parent.iterdir()])
        self.assertTrue(oc.read_state(self.config)[0][0])
        routine_imports.jobs(self.config, TODAY)
        self.run_pass()
        self.assertEqual(everything(), before)  # no file appeared in OpenClaw's folders
        with closing(sqlite3.connect(self.state)) as writer:  # OpenClaw running: its -wal is there, read as it is
            writer.execute('PRAGMA journal_mode=WAL')
            writer.execute("UPDATE cron_jobs SET name='Inbox sweep, hourly' WHERE job_id=?", (HOURLY,))
            writer.commit()
            self.assertIn('Inbox sweep, hourly', [j['name'] for j in oc.read_state(self.config)[0][0]])

    def test_the_walk_is_bounded(self):
        own = self.workspace / 'skills'
        for n in range(oc.MAX_SKILLS + 20):
            self.write(own / f'extra-{n:03}' / 'SKILL.md', skill_md(f'extra-{n:03}', 'When it is asked for: do it.', 'Do it.'))
        self.write(own / 'a' / 'b' / 'c' / 'd' / 'deep' / 'SKILL.md', skill_md('deep', 'Too deep to look for.', 'Never read.'))
        self.write(own / 'huge' / 'SKILL.md', skill_md('huge', 'Too big to read.', 'x' * (oc.FILE_BYTES + 10)))
        read = []
        real = oc._skill
        with patch.object(oc, '_skill', lambda path, *a: read.append(path) or real(path, *a)):
            found, _ = oc.read_skills(self.workspace, self.config)
        self.assertEqual(len(found), oc.MAX_SKILLS)
        self.assertLessEqual(len(read), oc.MAX_SKILLS)  # it stops looking once it has enough
        self.assertNotIn('huge', [p.parent.name for p in read])  # the size is checked before reading
        self.assertNotIn('deep', [p.parent.name for p in read])
        with patch.object(oc, 'VISIT_MAX', 10):  # and it looks at a bounded number of entries
            found, _ = oc.read_skills(self.workspace, self.config)
        self.assertLess(len(found), 10)

    def test_only_its_two_tables_are_read_and_nothing_is_written(self):
        read, real = [], sqlite3.connect

        def connect(*args, **kwargs):
            db = real(*args, **kwargs)
            if str(args[0]).startswith('file:') and 'mode=ro' in str(args[0]):
                db.set_trace_callback(read.append)
            return db
        before = hashlib.sha256(self.state.read_bytes()).hexdigest()
        with patch.object(oc.sqlite3, 'connect', connect):
            oc.read_state(self.config)
        self.assertTrue(read)
        self.assertTrue(all(' cron_jobs ' in q or 'skill_workshop_changes' in q for q in read), read)
        self.assertFalse([q for q in read if inventory.OPENCLAW_SECRET.search(q)])
        self.assertEqual(hashlib.sha256(self.state.read_bytes()).hexdigest(), before)
        # The authorizer refuses any other table, whatever the query
        with closing(sqlite3.connect(f'file:{self.state}?mode=ro', uri=True)) as db:
            db.set_authorizer(oc._only_these)
            with self.assertRaises(sqlite3.DatabaseError):
                db.execute('SELECT * FROM auth_profiles').fetchall()
            self.assertEqual(len(db.execute('SELECT job_id FROM cron_jobs').fetchall()), len(JOBS))
        with closing(sqlite3.connect(self.state)) as db:  # and it never asked for it
            self.assertEqual(db.execute('SELECT value FROM auth_profiles').fetchone(), ('secret-value',))
        self.assertFalse(any(inventory.OPENCLAW_SECRET.search(t) for t in oc.STATE_TABLES))

    def test_a_record_is_never_synced_listed_or_offered(self):
        self.run_pass()
        app = skills.Skills(self.store.connect, self.workspace)
        app.save(None, 'Weekly report', 'When the week ends: write the report.', 'Collect the numbers, then write the report.')
        self.assertEqual(app.sync(), ['weekly-report'])  # only The Machine's own 'on' skill is written
        self.assertEqual(sorted(p.name for p in (self.workspace / 'skills' / skills.FOLDER).iterdir() if p.is_dir()), ['weekly-report'])
        self.assertEqual([s['name'] for s in app.view()['skills']], ['Weekly report'])
        self.assertEqual(app.mine(), {'weekly-report'})
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute("SELECT name FROM skills WHERE status IN ('on','off')")], ['Weekly report'])
        # An OpenClaw skill's very words, proposed by the agent: still a proposal of its own, not a duplicate of a record
        found = app.propose('invoices', 'When an invoice arrives: file it.', 'Save the PDF to the invoices folder.', new=True)
        self.assertNotIn('duplicate', found)
        # Nor is a record the owner's to open, turn on or delete by its id: it stays as found
        with self.store.connect() as db:
            before = skills.records(db)
        record = sorted(before)[0]
        for act in (lambda: app.get(record), lambda: app.toggle(record, True), lambda: app.delete(record)):
            with self.assertRaises(skills.OwnerError):
                act()
        with self.store.connect() as db:
            self.assertEqual(skills.records(db), before)

    def test_no_openclaw_no_records(self):
        self.config = {'openclaw_state': str(self.dir / 'none' / 'openclaw.sqlite')}
        done = oc.run(self.store.connect, self.config, self.dir / 'no-workspace', TODAY, current=NOW)
        self.assertEqual(done, {'skills': {'new': 0, 'changed': 0, 'gone': 0}})


if __name__ == '__main__':
    unittest.main()
