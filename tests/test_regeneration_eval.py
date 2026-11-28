"""The R0 regeneration eval harness (evals/regeneration/): its trust rules hold in code, on the made-up fixture with
the stub model. No real data, no network, no tokens.

- Nothing happens without an explicit data folder; the live folder is never changed; the copy is read-only.
- The allowlist refuses any other table, column or time; nothing after the cutoff reaches a prompt (canaries).
- The token cap, the judge's reserve and the stop rule are enforced; a stopped run refuses every command.
- The arms are matched (twins identical, C is B plus its experience block); the owner's page is blinded.
- The report holds counts only; purge leaves only the report; the verdict rules are as frozen."""
import contextlib
import datetime as dt
import hashlib
import importlib.util
import io
import json
import os
import re
import shutil
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import timeutil

ROOT = Path(__file__).resolve().parent.parent
NOW = dt.datetime(2026, 11, 28, 12, 0, tzinfo=dt.timezone.utc)


def _load():
    spec = importlib.util.spec_from_file_location('r0_run', ROOT / 'evals' / 'regeneration' / 'run.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


r0 = _load()
A, F = r0.allowlist, r0.fixture


def quiet(*argv):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        code = r0.main(list(argv))
    return code, out.getvalue()


def folder_state(path):
    """Every file's hash. A WAL database read with mode=ro gets SQLite's own -shm index and an empty -wal beside it
    (a live Machine has both already): those are left out, and the -wal must stay empty."""
    files = sorted(p for p in Path(path).iterdir() if p.is_file())
    for p in files:
        assert not p.name.endswith('-wal') or p.stat().st_size == 0, 'a write reached the live database'
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in files if not p.name.endswith(('-wal', '-shm'))}


class RegenerationEvalTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix='r0-test-'))
        cls.pinned, cls.env = timeutil.PINNED, dict(os.environ)
        timeutil.pin(NOW)
        os.environ['R0_HOME'] = str(cls.tmp / 'home')
        for name in ('OPENAI_API_KEY', 'OPENAI_BASE_URL'):
            os.environ.pop(name, None)
        cls.data = F.build(cls.tmp / 'data', now=NOW)
        cls.live = folder_state(cls.data)
        cls.cutoff = F.cutoff_of(NOW)
        # The whole chain once, as the dry run does it.
        cls.said = {}
        for step in (('freeze', '--data', str(cls.data), '--run', 'full', '--model', 'fake'), ('units', '--run', 'full'),
                     *(('read', '--run', 'full', '--arm', a, '--model', 'fake') for a in r0.ARMS), ('heldout', '--run', 'full'),
                     ('review', '--run', 'full', '--no-serve')):
            code, out = quiet(*step)
            assert code == 0, (step, out)
            cls.said[step[0]] = out
        cls.full = r0.Run('full')
        cls.page = (cls.full.folder / 'review.html').read_text()
        cls.key_before_labels = None
        try:
            r0.arm_key(cls.full)
        except SystemExit as refused:
            cls.key_before_labels = str(refused)
        positions = [p for (p,) in cls.full.db.execute('SELECT pos FROM r0_review WHERE pos IS NOT NULL')]
        labels = cls.tmp / 'labels.json'
        labels.write_text(json.dumps({str(p): r0.LABELS[p % len(r0.LABELS)] for p in positions}))
        assert quiet('review', '--run', 'full', '--labels', str(labels))[0] == 0
        code, cls.report = quiet('report', '--run', 'full')
        assert code == 0, cls.report

    @classmethod
    def tearDownClass(cls):
        cls.full.db.close()
        timeutil.PINNED = cls.pinned
        os.environ.clear()
        os.environ.update(cls.env)
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def prompts_of(self, run, part=None, arm=None):
        sql, args = 'SELECT part,arm,prompt FROM r0_calls WHERE 1', []
        if part:
            sql, args = sql + ' AND part=?', args + [part]
        if arm:
            sql, args = sql + ' AND arm=?', args + [arm]
        return [run.open(p) for _, _, p in run.db.execute(sql + ' ORDER BY id', args)]

    def fresh(self, name, **kw):
        return r0.freeze(self.data, name, 'fake', **kw)

    # -------------------------------------------------------------- a data folder, read-only

    def test_nothing_happens_without_an_explicit_data_folder(self):
        for argv in ([], ['freeze', '--run', 'x'], ['read', '--run', 'x'], ['preflight']):
            with self.assertRaises(SystemExit) as raised, contextlib.redirect_stderr(io.StringIO()):
                quiet(*argv)
            self.assertEqual(raised.exception.code, 2, argv)
        with self.assertRaisesRegex(SystemExit, 'freeze one with --data'):
            quiet('units', '--run', 'never')
        self.assertFalse((Path(os.environ['R0_HOME']) / 'never').exists())

    def test_the_live_folder_is_never_changed(self):
        self.assertEqual(folder_state(self.data), self.live)

    def test_the_copy_is_read_only(self):
        reader = self.full.reader()
        try:
            for sql in ('CREATE TABLE r0_x(a)', 'DELETE FROM events', "UPDATE events SET title='x'"):
                with self.assertRaises(A.Refused):
                    reader.write(sql)
        finally:
            reader.close()
        self.assertEqual(r0.sha256(self.full.copy), self.full.get('copy_sha'))

    def test_the_run_folder_may_not_sit_in_the_data_folder(self):
        with mock.patch.dict(os.environ, {'R0_HOME': str(self.data / 'inside')}):
            with self.assertRaisesRegex(SystemExit, 'data folder'):
                r0.freeze(self.data, 'inside', 'fake')
        self.assertEqual(folder_state(self.data), self.live)

    def test_the_cap_is_never_raised(self):
        with self.assertRaisesRegex(SystemExit, 'at most'):
            r0.freeze(self.data, 'big', 'fake', cap=r0.CAP + 1)

    # -------------------------------------------------------------- the allowlist and the cutoff

    def test_the_allowlist_refuses_other_tables_columns_and_times(self):
        reader = self.full.reader()
        try:
            for purpose, table, columns, kw in (
                    (A.B, 'suggestions', ('id',), {}), (A.C, 'suggestions', ('title',), {}), (A.C, 'suggestions', ('body',), {}),
                    (A.B, 'decisions', ('choice',), {}), (A.C, 'promises', ('status',), {}), (A.C, 'events', ('deleted',), {}),
                    (A.C, 'preparation_runs', ('params',), {}), (A.C, 'preparation_calls', ('result',), {}),
                    (A.C, 'analyses', ('summary',), {}), (A.B, 'facts', ('text',), {}), (A.C, 'facts', ('text',), {}),
                    (A.HELDOUT, 'decisions', ('choice',), {}), (A.SCORER, 'events', ('body',), {}),
                    (A.B, 'events', ('id',), {'when': 'any'}), (A.C, 'events', ('id',), {'when': 'after'}),
                    (A.B, 'events', ('id',), {'where': {'deleted': 0}}), ('other', 'events', ('id',), {})):
                with self.assertRaises(A.Refused, msg=(purpose, table, columns, kw)):
                    reader.rows(purpose, table, columns, **kw)
        finally:
            reader.close()

    def test_nothing_after_the_cutoff_reaches_a_prompt(self):
        every = self.prompts_of(self.full)
        self.assertGreater(len(every), 200)
        for prompt in every:
            self.assertNotIn(F.CANARY, prompt)
        for prompt in self.prompts_of(self.full, 'read') + self.prompts_of(self.full, 'findings') + self.prompts_of(self.full, 'heldout'):
            self.assertNotIn(F.FACT_MARK, prompt)  # the Machine's facts: the judge only
        for (ids,) in self.full.db.execute("SELECT ids FROM r0_calls WHERE part IN ('read','findings')"):
            for day in json.loads(ids).values():
                self.assertLess(day, self.cutoff.date().isoformat())
        left = {(t, r) for t, r in self.full.db.execute('SELECT DISTINCT tbl,reason FROM r0_left_out')}
        for kept_out in (('events', 'after_cutoff'), ('events', 'deleted'), ('events', 'rewritten'), ('decisions', 'after_cutoff'),
                         ('draft_edits', 'after_cutoff')):
            self.assertIn(kept_out, left)  # the fixture's late rows were there, and were left out

    def test_a_canary_in_a_prompt_stops_the_run(self):
        run = self.fresh('canary')
        with self.assertRaises(r0.Stop) as stopped:
            r0.ask(run, 'read', 'B1', 0, f'Messages (oldest first):\n{F.CANARY}-LATE-1')
        self.assertEqual(stopped.exception.reason, 'canary')
        self.assertEqual(run.db.execute('SELECT count(*) FROM r0_calls').fetchone()[0], 0)
        with self.assertRaisesRegex(SystemExit, 'stopped'):
            r0.Run('canary').check()

    def test_a_stopped_run_refuses_commands_but_reports_void(self):
        run = self.fresh('void')
        with self.assertRaises(r0.Stop):
            r0.ask(run, 'read', 'B1', 0, F.CANARY)
        for argv in (('units', '--run', 'void'), ('read', '--run', 'void', '--arm', 'B1'), ('heldout', '--run', 'void'),
                     ('review', '--run', 'void', '--no-serve')):
            with self.assertRaisesRegex(SystemExit, 'one round only'):
                quiet(*argv)
        code, out = quiet('report', '--run', 'void')
        self.assertEqual(code, 0)
        self.assertIn('Verdict: void', out)

    def test_a_changed_copy_stops_the_run(self):
        run = self.fresh('hash')
        with open(run.copy, 'ab') as f:
            f.write(b'\0')
        with self.assertRaises(r0.Stop) as stopped:
            r0.Run('hash').check()
        self.assertEqual(stopped.exception.reason, 'hash')

    # -------------------------------------------------------------- the cap, the reserve and the stop rule

    def test_the_cap_stops_the_run_before_it_is_passed(self):
        self.fresh('cap', cap=20_000)
        self.assertEqual(quiet('units', '--run', 'cap')[0], 0)
        for arm in r0.ARMS:
            if quiet('read', '--run', 'cap', '--arm', arm, '--model', 'fake')[0] == 3:
                break
        else:
            self.fail('the cap never stopped the run')
        run = r0.Run('cap')
        self.assertEqual(run.get('stopped'), 'cap')
        self.assertLessEqual(run.get('used'), 20_000 - r0.reserve(20_000))
        code, out = quiet('report', '--run', 'cap')
        self.assertIn('Verdict: stopped', out)
        self.assertNotIn('void', out)

    def test_the_judge_reserve_is_held_back_from_the_arms(self):
        self.assertEqual(r0.JUDGE_RESERVE, 100_800)
        cap = 100_000
        big = 'x' * 3 * (cap - r0.reserve(cap) - r0.OUT['read'] + 50)  # fits the cap, not the cap less the reserve
        run = self.fresh('reserve', cap=cap)
        self.assertIsNotNone(r0.ask(run, 'judge', 'all', 0, big[:len(big) - 3 * r0.OUT['judge']]))
        run = self.fresh('reserve2', cap=cap)
        with self.assertRaises(r0.Stop) as stopped:
            r0.ask(run, 'read', 'B1', 0, big)
        self.assertEqual(stopped.exception.reason, 'cap')

    def test_the_planned_round_fits_the_cap(self):
        units = sum(r0.UNITS.values())
        planned = (4 * units * (r0.MESSAGE_TOKENS + r0.EXPERIENCE_TOKENS + r0.OUT['read']) + 4 * (16_000 + r0.OUT['findings'])
                   + 30_000 + len(r0.HELDOUT_SETS) * r0.HELDOUT_TODOS * (r0.HELDOUT_MESSAGE_TOKENS + 200) + r0.JUDGE_RESERVE)
        self.assertLessEqual(planned, r0.CAP)

    def test_failed_calls_stop_the_run(self):
        run = self.fresh('fail')
        with mock.patch.object(r0, 'fake_model', side_effect=OSError('down')):
            with self.assertRaises(r0.Stop) as stopped:
                for n in range(10):
                    self.assertIsNone(r0.ask(run, 'read', 'B1', n, 'a prompt'))
        self.assertEqual(stopped.exception.reason, 'failures')
        self.assertEqual(run.db.execute('SELECT count(*) FROM r0_calls WHERE ok=0').fetchone()[0], 3)  # over 10% of 20

    def test_three_hours_stop_the_run(self):
        run = self.fresh('slow')
        run.set('first_call_at', (NOW - dt.timedelta(hours=3, minutes=1)).isoformat())
        with self.assertRaises(r0.Stop) as stopped:
            r0.ask(run, 'read', 'B1', 0, 'a prompt')
        self.assertEqual(stopped.exception.reason, 'time')

    def test_no_calls_in_the_nightly_window(self):
        run = self.fresh('night')
        night = dt.datetime.combine(NOW.date(), dt.time(2, 0)).astimezone()
        with mock.patch.object(timeutil, 'PINNED', night):
            with self.assertRaisesRegex(SystemExit, '01:30'):
                r0.ask(run, 'read', 'B1', 0, 'a prompt')
        self.assertFalse(run.get('stopped'))

    def test_the_route_refuses_any_other_host(self):
        run = self.fresh('host')
        run.set('model', 'some-model')
        run.set('route_host', 'fixture-route.invalid')
        with mock.patch.dict(os.environ, {'OPENAI_BASE_URL': 'https://elsewhere.invalid/v1', 'OPENAI_API_KEY': 'k'}):
            with self.assertRaises(r0.Stop) as stopped:
                r0.ask(run, 'read', 'B1', 0, 'a prompt')
        self.assertEqual(stopped.exception.reason, 'host')

    def test_one_round_no_rerun_of_an_arm(self):
        with self.assertRaisesRegex(SystemExit, 'one round'):
            r0.read(self.full, 'B1')

    # -------------------------------------------------------------- matched arms and the noise control

    def test_the_arms_are_matched(self):
        b1, b2 = self.prompts_of(self.full, 'read', 'B1'), self.prompts_of(self.full, 'read', 'B2')
        c1, c2 = self.prompts_of(self.full, 'read', 'C1'), self.prompts_of(self.full, 'read', 'C2')
        self.assertEqual(len(b1), sum(r0.UNITS.values()))
        self.assertEqual(b1, b2)  # the identical-arms control: twins see exactly the same
        self.assertEqual(c1, c2)
        opener = r0.prompts.EXPERIENCE.split('{')[0]
        with_experience = 0
        for b, c in zip(b1, c1):
            if opener in c:
                with_experience += 1
                c = c[:c.index(opener)] + c[c.rindex('\nNotes:'):]
            self.assertEqual(b, c)  # C is B plus its experience block, nothing else
        self.assertGreater(with_experience, 10)
        calls = {a: self.full.db.execute("SELECT count(*) FROM r0_calls WHERE arm=? AND part IN ('read','findings')", (a,)).fetchone()[0]
                 for a in r0.ARMS}
        self.assertEqual(len(set(calls.values())), 1)
        self.assertIn('arms matched (same calls, none failed): yes', self.report)

    # -------------------------------------------------------------- the judge and the blinded page

    def test_the_judge_is_blinded_and_reads_the_facts(self):
        judged = self.prompts_of(self.full, 'judge')
        clusters = self.full.db.execute('SELECT count(DISTINCT cluster) FROM r0_clusters').fetchone()[0]
        self.assertEqual(len(judged), clusters)
        self.assertTrue(any(F.FACT_MARK in p for p in judged))
        for prompt in judged:
            self.assertIsNone(re.search(r'\b[BC][12]\b|\barm\b', prompt))
        self.assertEqual(self.full.db.execute('SELECT count(*) FROM r0_review WHERE judge IS NULL').fetchone()[0], 0)

    def test_the_owner_page_is_blinded(self):
        self.assertIsNone(re.search(r'\b[BC][12]\b|\barms?\b|\bfull\b', self.page))
        self.assertLessEqual(self.page.count('<li data-pos='), r0.PAGE_MOST)
        self.assertIn('arm key opens only after the labels', self.key_before_labels)
        self.assertFalse((self.full.folder / 'review.html').exists())  # removed once the labels were saved
        self.assertNotIn(F.CANARY, self.page)

    def test_the_page_holds_the_judges_useful_ones_and_three_spot_checks(self):
        class Fake:
            db = sqlite3.connect(':memory:')
        Fake.db.executescript(r0.SCHEMA)
        Fake.db.executemany('INSERT INTO r0_review(cluster,finding_id,judge) VALUES(?,?,?)',
                            [(c, c, 'new_useful' if c < 25 else 'known') for c in range(30)])
        self.assertEqual(r0.draw_page(Fake), r0.PAGE_MOST)
        shown = Fake.db.execute('SELECT judge,count(*) FROM r0_review WHERE pos IS NOT NULL GROUP BY 1').fetchall()
        self.assertEqual(dict(shown), {'new_useful': r0.PAGE_MOST - r0.SPOT_CHECK, 'known': r0.SPOT_CHECK})
        Fake.db.execute('UPDATE r0_review SET pos=NULL,judge=CASE WHEN cluster<2 THEN \'new_useful\' ELSE \'wrong\' END')
        self.assertEqual(r0.draw_page(Fake), 2 + r0.SPOT_CHECK)

    def test_labels_are_the_owners_where_given_else_the_judges(self):
        rows = self.full.db.execute('SELECT judge,label,pos FROM r0_review').fetchall()
        self.assertTrue(all((label is None) == (pos is None) for _, label, pos in rows))
        page = [(j, o) for j, o, p in rows if p is not None]
        agreed = sum(1 for j, o in page if j == o)
        self.assertIn(f"on the owner's page: {len(page)}; owner agreed: {agreed}; owner changed: {len(page) - agreed}", self.report)
        self.assertIn('| judge said | owner said | count |', self.report)

    def test_saved_labels_need_one_known_label_each(self):
        run = self.fresh('labels')
        run.db.execute("INSERT INTO r0_review(cluster,finding_id,judge,pos) VALUES(0,1,'known',1),(1,2,'wrong',2)")
        for bad in ({'1': 'known'}, {'1': 'known', '2': 'nice'}, {'1': 'known', '2': 'wrong', '3': 'known'}, None):
            self.assertTrue(r0.save_labels(run, bad))
        self.assertIsNone(r0.save_labels(run, {'1': 'known', '2': 'new_useful'}))

    def test_the_page_escapes_what_it_shows(self):
        run = self.fresh('escape')
        body = {'claim': '<script>alert(1)</script>', 'about': '<b>', 'scope': 'x', 'basis': 'observed', 'dates': []}
        run.db.execute('INSERT INTO r0_findings(id,arm,body,supported) VALUES(1,?,?,1)', ('B1', run.seal(json.dumps(body))))
        run.db.execute("INSERT INTO r0_review(cluster,finding_id,judge,pos) VALUES(0,1,'known',1)")
        page = r0.review_page(run)
        self.assertNotIn('<script>alert', page)
        self.assertIn('&lt;script&gt;', page)

    # -------------------------------------------------------------- the report and purge

    def test_the_report_holds_counts_only(self):
        self.assertIn('## Verdict:', self.report)
        self.assertIsNone(re.search(r'\d{4}-\d{2}-\d{2}|\[[a-z]\d+|@|\bR0CANARY|R0FACTMARK', self.report))
        for name, mail in [F.OWNER, *F.PEOPLE]:
            self.assertNotIn(name.split()[0], self.report)
        for topic in F.TOPICS:
            self.assertNotIn(topic, self.report)
        for _, _, f in r0.findings_of(self.full):
            self.assertNotIn(f['claim'], self.report)
        self.assertEqual((self.full.folder / 'report.md').stat().st_mode & 0o777, 0o600)
        self.assertEqual(self.full.folder.stat().st_mode & 0o777, 0o700)

    def test_the_text_in_the_run_is_sealed(self):
        raw = (self.full.folder / 'run.sqlite').read_bytes()
        self.assertNotIn(b'Messages (oldest first)', raw)
        self.assertNotIn(b'The owner', raw)

    def test_purge_leaves_only_the_report(self):
        run = self.fresh('gone')
        run.write_private('report.md', '# R0 report\n')
        run.db.close()
        self.assertEqual(quiet('purge', '--run', 'gone')[0], 0)
        home = Path(os.environ['R0_HOME'])
        self.assertFalse((home / 'gone').exists())
        self.assertTrue((home / 'reports' / 'gone.md').exists())

    def test_a_run_purges_itself_after_fourteen_days(self):
        self.fresh('old')
        with mock.patch.object(timeutil, 'PINNED', NOW + r0.LIFETIME):
            with self.assertRaisesRegex(SystemExit, 'purged'):
                r0.Run('old').check()
        self.assertFalse((Path(os.environ['R0_HOME']) / 'old').exists())

    def test_the_fixture_writes_only_names_its_schema_has(self):
        db = sqlite3.connect(':memory:')
        db.execute('CREATE TABLE facts(id INTEGER PRIMARY KEY,text TEXT NOT NULL)')
        for table, row in (('facts; DROP TABLE facts', {'text': 'a'}), ('facts', {'text) VALUES(1);--': 'a'})):
            with self.assertRaises(ValueError):
                F.put(db, table, row)
        F.put(db, 'facts', {})
        self.assertEqual(db.execute('SELECT text FROM facts').fetchall(), [('x',)])

    def test_the_prompts_are_frozen(self):
        self.assertEqual(r0.prompts.digest(), r0.prompts.FROZEN, 'a prompt changed: that is a decision before a run, '
                         'update prompts.FROZEN in the same reviewed change')

    def test_the_dry_run_prints_counts(self):
        self.assertRegex(self.said['units'], r'^units: edited_sent \d+, sent \d+, dismissed \d+, snoozed_open \d+, no_todo \d+ '
                         r'\(filled from another group: [1-9]\d*\); held-out to-dos: 20\n$')
        self.assertRegex(self.said['read'], r'^C2: findings kept \d+, unsupported \d+, left out \d+; tokens used \d+ of 1000000\n$')
        self.assertRegex(self.said['review'], r'clusters: \d+; judged new and useful: \d+; on the owner\'s page: \d+')

    # -------------------------------------------------------------- the verdict, as fixed before the run

    def test_the_verdict_rules(self):
        twin = lambda b, c, b2=None, c2=None: {'B1': b, 'B2': b if b2 is None else b2, 'C1': c, 'C2': c if c2 is None else c2}
        held = twin(10, 10)
        self.assertEqual(r0.verdict(twin(1, 5), twin(1, 1), held, 20, 6)[0], 'keep')
        self.assertEqual(r0.verdict(twin(1, 5), twin(1, 1), held, 20, 6, trust=False), ('void', ['trust']))
        self.assertEqual(r0.verdict(twin(1, 5), twin(1, 1), held, 20, 6, matched=False)[0], 'extend')
        noisy = r0.verdict(twin(1, 6, 1, 2), twin(1, 1), held, 20, 6)  # gain 3, twin gap 4: within the noise
        self.assertEqual(noisy[0], 'extend')
        self.assertIn('gain_within_noise', noisy[1])
        self.assertIn('more_harm_in_c', r0.verdict(twin(1, 5), twin(1, 3), held, 20, 6)[1])
        lower = r0.verdict(twin(1, 5), twin(1, 1), twin(12, 8), 20, 6)
        self.assertIn('heldout_lower', lower[1])
        self.assertEqual(r0.verdict(twin(1, 5), twin(1, 1), twin(12, 8), 10, 6)[0], 'keep')  # under 15: inconclusive
        self.assertEqual(r0.verdict(twin(1, 1), twin(0, 0), held, 20, 2)[0], 'stop')
        self.assertEqual(r0.verdict(twin(3, 4), twin(0, 0), held, 20, 7)[0], 'extend')
        self.assertEqual(r0.verdict(twin(3, 4), twin(0, 0), held, 20, 7, second_round=True)[0], 'stop')
        self.assertEqual(r0.verdict(twin(1, 2), twin(0, 3), held, 20, 3)[0], 'stop')  # harm in C above its use


if __name__ == '__main__':
    unittest.main()
