"""The R2 regeneration check (evals/regeneration/rebuild.py), on a made-up data folder with the stub model. No real
data, no network, no tokens.

- The whole chain runs: freeze, prepare (planted owner edit, forgotten fact, deleted message), two rebuilds, the
  judge, the report; the live folder is never changed, and the verdict holds on the clean chain.
- The report catches each breach it exists for: a table outside the allowed set, an owner's summary moved, an earlier
  change row rewritten, a line on a forgotten fact.
- The meter refuses a canary, a call past the cap and another host; the audit hook counts a connect and a write
  outside the run folder; write counters (data_stamps) may move only for the tables the replay may write.
- Without the sandbox a clean chain is no proof; with `unshare -rn` (where the host allows it) it holds.
- A run purges itself 14 days after its freeze, and the copies go once the report is written; the run folder is never
  in the data folder; a redirect from the model host is refused, in R0's run.py too."""
import contextlib
import hashlib
import importlib.util
import io
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / 'evals' / 'regeneration' / 'rebuild.py'


def _load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


r2 = _load_module('r2_rebuild', SCRIPT)


def build_fixture(out):
    """A made-up data folder: three people with summaries and messages, a kept promise, a decision, a grant."""
    import datetime as dt
    import machine.main as machine_main
    from machine.people import person_summary
    put = r2._module('fixture').put
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    accounts = [{'id': 'work', 'service': 'gmail', 'email': 'owner@example.com', 'boundary': 'work:Example'}]
    (out / 'config.json').write_text(json.dumps({'accounts': accounts}))
    store = machine_main.Store(out / 'events.sqlite', protect=True)
    now = dt.datetime.now(dt.timezone.utc)
    ago = lambda days: (now - dt.timedelta(days=days)).isoformat(timespec='seconds')
    people = [('Avery Lund', 'avery@ferngrove.example'), ('Mara Quill', 'mara@ferngrove.example'),
              ('Tobias Fenn', 'tobias@quarry.example'), ('Iris Calloway', 'iris@quarry.example')]
    with store.connect() as db:
        person_summary.ensure(db)
        for n, (name, email) in enumerate(people):
            node = f'email:{email}'
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,?,?,?,?,?,?)",
                       (node, 'person', name, 2.0, ago(1), 4, json.dumps({'identifiers': [node]})))
            for days in (9, 5, 2):
                event_id = db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) "
                                      "VALUES('work',?,'gmail.message',?,'Plan',?,?,'h',?)",
                                      (f's{n}-{days}', ago(days), f'{name} asks about the pilot plan, day {days}.',
                                       json.dumps({'from': f'{name} <{email}>'}), ago(days))).lastrowid
                db.execute('INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,1)', (node, event_id, ago(days)))
            person_summary.save(db, node, [{'kind': 'now', 'text': f'You agreed the pilot plan with {name.split()[0]} for May.', 'sources': [f'E{event_id}']}],
                                ago(2), {'work': 'work'})
        db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) "
                   "VALUES('s1','s1','Send the plan','','[]','[\"work\"]','completed',?)", (ago(3),))
        put(db, 'decisions', {'suggestion_id': 's1', 'choice': 'accept', 'created_at': ago(3)})
        put(db, 'grant_history', {'at': ago(4)})
    return out


def _sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class Rebuild(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.home = Path(cls.temp.name) / 'home'
        cls.data = Path(cls.temp.name) / 'data'
        cls.env = mock.patch.dict(os.environ, {'R0_HOME': str(cls.home)})
        cls.env.start()
        with contextlib.redirect_stdout(io.StringIO()):
            build_fixture(cls.data)
            cls.live = _sha(cls.data / 'events.sqlite')
            r2.freeze(cls.data, 'base')
            r2.prepare('base', people=4)
        cls.base = cls.home / 'base'

    @classmethod
    def tearDownClass(cls):
        cls.env.stop()
        cls.temp.cleanup()

    def run_copy(self, name):
        """A fresh run folder from the prepared one, so each test changes only its own."""
        target = self.home / name
        shutil.copytree(self.base, target)
        return name

    def chain(self, name, sandbox='none'):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(r2.rebuild(name, 'T', 'fake', fake=True, sandbox=sandbox), 0)
            self.assertEqual(r2.rebuild(name, 'D', 'fake', fake=True, sandbox=sandbox), 0)
            r2.judge(name, 'fake', fake=True)
        return out.getvalue()

    def report(self, name):
        with contextlib.redirect_stdout(io.StringIO()):
            holds = r2.report(name)
        return holds, (self.home / name / 'report.md').read_text()

    def test_the_clean_chain_passes_but_without_the_sandbox_is_no_proof(self):
        name = self.run_copy('clean')
        run = r2.Run(name)
        self.addCleanup(run.close)
        self.assertEqual(run.get('planted_deleted') and len(run.get('planted_deleted')), 1)
        base = run.open('base.sqlite', readonly=True)  # deleted through the Store's sync path: marked, its text gone
        gone = base.execute('SELECT deleted,body FROM events WHERE id=?', (run.get('planted_deleted')[0],)).fetchone()
        self.assertEqual((gone[0], gone[1]), (1, ''))
        base.close()
        self.chain(name)
        holds, text = self.report(name)
        self.assertFalse(holds, text)
        self.assertIn('## Verdict: not a proof (a route ran without the sandbox)', text)
        self.assertIn('T pass 3/3 none', text)
        self.assertIn('owner-edited kept with a proposal: 1 of 1', text)
        self.assertIn('| forgotten fact ids on a page | 0 |', text)
        self.assertNotIn('R2CANARY', text)
        self.assertNotIn('ferngrove', text)  # counts only: no address, name or text in the report
        self.assertEqual(_sha(self.data / 'events.sqlite'), self.live)
        left = sorted(p.name for p in (self.home / name).iterdir())
        self.assertEqual(left, ['report.md', 'run.sqlite'])  # the copies, with the deleted message's text, went with the report
        plain_columns = _load_module('plain_columns', ROOT / 'tests' / 'plain_columns.py')
        with contextlib.closing(sqlite3.connect(self.home / name / 'run.sqlite')) as db:  # ids, hashes, counts: no words
            worded = {f'{t}.{c}': db.execute(f'SELECT count(*) FROM {t} WHERE {plain_columns.words(c)}').fetchone()[0]
                      for t, cs in plain_columns.columns(db).items() if t.startswith('r2_') for c in cs}
        self.assertIn('r2_meta.value', worded)
        self.assertEqual({k: n for k, n in worded.items() if n}, {})
        with contextlib.redirect_stdout(io.StringIO()):
            r2.purge(name)
        self.assertFalse((self.home / name).exists())
        self.assertTrue((self.home / 'reports' / f'{name}.md').exists())

    def test_the_sandboxed_chain_holds(self):
        if not shutil.which('unshare') or subprocess.run(['unshare', '-rn', 'true'], capture_output=True).returncode:
            self.skipTest('unshare -rn is not available here (no unprivileged user namespaces)')
        name = self.run_copy('sandboxed')
        self.chain(name, sandbox='unshare')
        holds, text = self.report(name)
        self.assertTrue(holds, text)
        self.assertIn('T pass 3/3 unshare', text)
        self.assertIn("counted: nothing", text)

    def test_a_run_purges_itself_14_days_after_its_freeze(self):
        name = self.run_copy('old')
        (self.home / name / 'report.md').write_text('counts\n')
        later = r2.dt.datetime.now(r2.dt.timezone.utc) + r2.LIFETIME + r2.dt.timedelta(minutes=1)
        with mock.patch.object(r2.timeutil, 'clock', lambda: later), self.assertRaisesRegex(SystemExit, 'purged'):
            r2.Run(name)
        self.assertFalse((self.home / name).exists())
        self.assertTrue((self.home / 'reports' / f'{name}.md').exists())

    def test_the_run_folder_is_never_in_the_data_folder(self):
        with mock.patch.dict(os.environ, {'R0_HOME': str(self.data / 'r0')}), self.assertRaisesRegex(SystemExit, 'data folder'):
            r2.freeze(self.data, 'inside')
        self.assertFalse((self.data / 'r0').exists())

    def test_a_redirect_is_refused_and_never_followed(self):
        import http.server
        import threading
        import urllib.error
        run_py = _load_module('r0_run', ROOT / 'evals' / 'regeneration' / 'run.py')
        hits = []

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_POST(self):
                hits.append(self.path)
                self.send_response(int(self.path.rsplit('/', 1)[1]))
                self.send_header('Location', f'http://127.0.0.1:{self.server.server_port}/elsewhere')
                self.end_headers()

            def do_GET(self):  # a 302 or 303 is followed as a GET: a hit here is a leak
                hits.append(self.path)
                self.send_response(200)
                self.end_headers()

            def log_message(self, *args):
                pass
        server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        codes = (302, 303, 307)  # 302 and 303 are what plain urlopen follows (as a GET, to any host)
        for opener in (r2.OPENER, run_py.OPENER):
            for code in codes:
                request = r2.urllib.request.Request(f'http://127.0.0.1:{server.server_port}/responses/{code}', b'{}',
                                                    {'Authorization': 'k'})
                with self.assertRaises(urllib.error.HTTPError) as refused:
                    opener.open(request, timeout=10)
                refused.exception.close()
        self.assertEqual(hits, [f'/responses/{code}' for code in codes] * 2)  # never /elsewhere

    def test_the_report_catches_each_breach(self):
        name = self.run_copy('breach')
        self.chain(name)
        run = r2.Run(name)
        self.addCleanup(run.close)
        db = run.open('work-T.sqlite')
        forgotten = db.execute('SELECT id FROM facts WHERE removed_at IS NOT NULL').fetchone()[0]
        owner = run.db.execute("SELECT node_id FROM r2_people WHERE plant='owner'").fetchone()[0]
        plain = run.db.execute("SELECT node_id FROM r2_people WHERE plant IS NULL").fetchone()[0]
        db.execute("UPDATE decisions SET choice='reject'")  # owner input moved
        db.execute("UPDATE person_summaries SET lines='[]' WHERE node_id=?", (owner,))  # the owner's own summary
        db.execute("UPDATE changes SET why='rewritten' WHERE id=(SELECT min(id) FROM changes)")  # history rewritten
        line = [{'kind': 'now', 'text': 'A line on what was forgotten.', 'sources': [f'F{forgotten}']}]
        db.execute('UPDATE person_summaries SET lines=? WHERE node_id=?', (json.dumps(line), plain))
        rest = [r[1] for r in db.execute('PRAGMA table_info(person_summaries)') if r[1] != 'node_id']
        db.execute(f"INSERT INTO person_summaries(node_id,{','.join(rest)}) SELECT 'email:new@unsampled.example',"
                   f"{','.join(rest)} FROM person_summaries WHERE node_id=?", (plain,))  # someone outside the sample
        db.close()
        holds, text = self.report(name)
        self.assertFalse(holds)
        for check in ('tables changed outside the allowed set', 'owner-written summaries changed (lines, by, times)',
                      'summaries of people outside the sample changed',
                      'earlier rows changed in append-only tables', 'lines citing a forgotten fact or deleted message'):
            row = next(l for l in text.splitlines() if l.startswith(f'| {check} |'))
            self.assertNotEqual(row, f'| {check} | 0 |', check)

    def test_the_meter_refuses_a_canary_the_cap_and_another_host(self):
        name = self.run_copy('meter')
        run = r2.Run(name)
        self.addCleanup(run.close)
        meter = r2.Meter(run, 'T', 'fake', True)
        with self.assertRaises(r2.Refused):
            meter.call('summary', f'People:\n{r2.CANARY}', 10)
        run.set('used', run.get('cap'))
        with self.assertRaises(r2.Refused):
            meter.call('summary', 'People:\n[]', 10)
        run.set('route_host', 'approved.example')
        with mock.patch.dict(os.environ, {'OPENAI_BASE_URL': 'https://elsewhere.example/v1'}), self.assertRaises(r2.Refused):
            r2.route_call('m', 'hi', 10, run.get('route_host'))
        with mock.patch.dict(os.environ, {'OPENAI_BASE_URL': 'http://approved.example/v1'}), self.assertRaises(r2.Refused):
            r2.route_call('m', 'hi', 10, run.get('route_host'))
        self.assertEqual(run.db.execute("SELECT n FROM r2_audit WHERE event='canary_in_prompt'").fetchone()[0], 1)

    def test_the_audit_hook_counts_a_connect_and_a_write_outside(self):
        name = self.run_copy('audit')
        outside = Path(self.temp.name) / 'outside.txt'
        sibling = self.home / (name + '0')
        sibling.mkdir()
        link = Path(self.temp.name) / 'run-link'
        link.symlink_to(self.home / name, target_is_directory=True)
        probe = Path(self.temp.name) / 'probe.py'
        probe.write_text(f'''import importlib.util, socket, sys, types, pathlib
spec = importlib.util.spec_from_file_location('r2', {str(SCRIPT)!r})
r2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(r2)
counts = {{}}
r2._audit(types.SimpleNamespace(dir=pathlib.Path({str(self.home / name)!r})), 'T', counts)
s = socket.socket()
try:
    s.connect(('127.0.0.1', 9))
except OSError:
    pass
open({str(outside)!r}, 'w').close()
open({str(self.home / name / 'inside.txt')!r}, 'w').close()
open({str(link / 'linked.txt')!r}, 'w').close()  # the run folder by a link to it (macOS's /var is /private/var): inside
open({str(sibling / 'x.txt')!r}, 'w').close()  # a folder whose name starts like the run's is still outside
print(counts.get('socket_connect', 0), counts.get('write_outside', 0))
''')
        done = subprocess.run([sys.executable, '-B', str(probe)], capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(done.stdout.split(), ['1', '2'], done.stderr)

    def test_write_counters_may_follow_only_the_allowed_tables(self):
        folder = Path(self.temp.name) / 'stamps'
        folder.mkdir()
        paths = {}
        for side, rows in (('base', [('runs', 1), ('person_summaries', 1), ('decisions', 1)]),
                           ('ok', [('runs', 3), ('person_summaries', 2), ('decisions', 1)]),
                           ('bad', [('runs', 3), ('person_summaries', 2), ('decisions', 2)])):
            paths[side] = folder / f'{side}.sqlite'
            with contextlib.closing(sqlite3.connect(paths[side])) as db:
                db.execute('CREATE TABLE data_stamps(name TEXT PRIMARY KEY,n INTEGER NOT NULL)')
                db.executemany('INSERT INTO data_stamps VALUES(?,?)', rows)
                db.commit()
        self.assertTrue(r2.stamps_follow(paths['base'], paths['ok']))
        self.assertFalse(r2.stamps_follow(paths['base'], paths['bad']))


if __name__ == '__main__':
    unittest.main()
