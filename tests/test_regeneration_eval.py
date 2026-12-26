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

from machine import timeutil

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
        code, cls.provisional = quiet('report', '--run', 'full')  # before the owner's labels: the judge's alone
        assert code == 0, cls.provisional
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
        run.set('run_seconds', dt.timedelta(hours=3, minutes=1).total_seconds())  # run time kept from earlier commands
        with self.assertRaises(r0.Stop) as stopped:
            r0.ask(run, 'read', 'B1', 0, 'a prompt')
        self.assertEqual(stopped.exception.reason, 'time')
        run = self.fresh('slow2')
        self.assertIsNotNone(r0.ask(run, 'read', 'B1', 0, 'a prompt'))
        with mock.patch.object(timeutil, 'PINNED', NOW + dt.timedelta(hours=3, minutes=1)):  # within one command too
            with self.assertRaises(r0.Stop) as stopped:
                r0.ask(run, 'read', 'B1', 1, 'a prompt')
        self.assertEqual(stopped.exception.reason, 'time')

    def test_no_calls_in_the_nightly_window(self):
        run = self.fresh('night')
        night = dt.datetime.combine(NOW.date(), dt.time(2, 0)).astimezone()
        with mock.patch.object(timeutil, 'PINNED', night):
            with self.assertRaises(r0.Paused):
                r0.ask(run, 'read', 'B1', 0, 'a prompt')
        self.assertFalse(run.get('stopped'))
        self.assertEqual(run.db.execute('SELECT count(*) FROM r0_calls').fetchone()[0], 0)
        waits = []
        run.wait_window = True  # --wait-window: waits until 03:30, then makes the call
        with mock.patch.object(timeutil, 'PINNED', night), \
                mock.patch.object(r0, 'sleep', side_effect=lambda s: (waits.append(s), timeutil.pin(night + dt.timedelta(seconds=s)))):
            self.assertIsNotNone(r0.ask(run, 'read', 'B1', 0, 'a prompt'))
        self.assertEqual(waits, [90 * 60])

    def test_a_call_cut_off_mid_way_is_kept_on_the_meter_and_made_once_more(self):
        run = self.fresh('cutoff')
        with mock.patch.object(r0, 'fake_model', side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                r0.ask(run, 'read', 'B1', 0, 'a prompt')
        held = r0.worst_case('a prompt', r0.OUT['read'])
        self.assertEqual(r0.Run('cutoff').get('used'), held)  # it may have been paid: its worst case stays
        again = r0.Run('cutoff')
        self.assertIsNotNone(r0.ask(again, 'read', 'B1', 0, 'a prompt'))
        rows = again.db.execute('SELECT ok,tokens_in+tokens_out FROM r0_calls ORDER BY id').fetchall()
        self.assertEqual([ok for ok, _ in rows], [-1, 1])
        self.assertEqual(again.get('used'), held + rows[1][1])
        self.assertIsNotNone(r0.ask(again, 'read', 'B1', 0, 'a prompt'))  # finished now: never made again
        self.assertEqual(again.db.execute('SELECT count(*) FROM r0_calls').fetchone()[0], 2)

    def test_a_resumed_call_must_be_the_same_call(self):
        run = self.fresh('same')
        r0.ask(run, 'read', 'B1', 0, 'a prompt')
        with self.assertRaises(r0.Stop) as stopped:
            r0.ask(run, 'read', 'B1', 0, 'another prompt')
        self.assertEqual(stopped.exception.reason, 'prompts')

    def test_a_paused_or_crashed_run_resumes_to_the_same_result(self):
        """Stopped mid-arm (the window, a crash), mid-held-out and mid-judge, then resumed: the same calls, replies,
        findings, page and verdict as the uninterrupted run, and no finished call made twice."""
        night = dt.datetime.combine(NOW.date(), dt.time(2, 0)).astimezone()
        made, real, trip = [], r0.fake_model, {}

        def model(part, prompt):
            made.append((part, prompt))
            trip['left'] = trip.get('left', 0) - 1
            if trip['left'] == 0 and trip['how'] == 'crash':
                raise KeyboardInterrupt  # cut off in the middle of a call
            reply = real(part, prompt)
            if trip['left'] == 0:
                timeutil.pin(night)  # the window begins after this call
            return reply

        def go(*argv, after=0, how='night', code=0):
            trip.update(left=after, how=how)
            if how == 'crash':
                with self.assertRaises(KeyboardInterrupt):
                    quiet(*argv)
            else:
                self.assertEqual(quiet(*argv)[0], code, argv)
            timeutil.pin(NOW)

        with mock.patch.object(r0, 'fake_model', side_effect=model):
            go('freeze', '--data', str(self.data), '--run', 'again', '--model', 'fake')
            go('units', '--run', 'again')
            go('read', '--run', 'again', '--arm', 'B1', after=10, code=4)  # paused by the window
            go('read', '--run', 'again', '--arm', 'B1')
            go('read', '--run', 'again', '--arm', 'B2', after=28, code=4)  # paused right before the findings call
            go('read', '--run', 'again', '--arm', 'B2')
            go('read', '--run', 'again', '--arm', 'C1', after=5, how='crash')
            go('read', '--run', 'again', '--arm', 'C1')
            with mock.patch.object(r0, 'sleep', side_effect=lambda s: timeutil.pin(NOW)) as waited:
                go('read', '--run', 'again', '--arm', 'C2', '--wait-window', after=3)  # waits it out instead
            self.assertEqual(waited.call_count, 1)
            go('heldout', '--run', 'again', after=7, code=4)
            go('heldout', '--run', 'again')
            go('review', '--run', 'again', '--no-serve', after=3, code=4)  # paused while the judge labels
            go('review', '--run', 'again', '--no-serve')
        run = r0.Run('again')

        def calls(r):
            return {(p, a, u): (r.open(q), r.open(y), i, o) for p, a, u, q, y, i, o in
                    r.db.execute('SELECT part,arm,unit,prompt,reply,tokens_in,tokens_out FROM r0_calls WHERE ok>=0')}
        mine, theirs = calls(run), calls(self.full)
        self.assertEqual(sorted(mine), sorted(theirs))
        for k in mine:
            self.assertEqual(mine[k], theirs[k], k)
        cut = run.db.execute('SELECT part,arm,unit,tokens_in+tokens_out FROM r0_calls WHERE ok<0').fetchall()
        self.assertEqual(len(cut), 1)
        self.assertEqual(len(made), len(mine) + 1)  # each call made once; only the one cut off mid-way twice
        self.assertEqual(run.get('used'), self.full.get('used') + cut[0][3])  # carried over, the cut-off call at its worst
        for sql in ('SELECT arm,body FROM r0_findings ORDER BY id', 'SELECT finding_id,cluster FROM r0_clusters ORDER BY 1',
                    'SELECT cluster,finding_id,known,judge,pos FROM r0_review ORDER BY 1', 'SELECT * FROM r0_heldout ORDER BY 1,2'):
            got = [tuple(run.open(v) if isinstance(v, bytes) else v for v in row) for row in run.db.execute(sql)]
            want = [tuple(self.full.open(v) if isinstance(v, bytes) else v for v in row) for row in self.full.db.execute(sql)]
            self.assertEqual(got, want, sql)
        labels = {str(p): l for p, l in self.full.db.execute('SELECT pos,label FROM r0_review WHERE pos IS NOT NULL')}
        path = self.tmp / 'labels-again.json'
        path.write_text(json.dumps(labels))
        self.assertEqual(quiet('review', '--run', 'again', '--labels', str(path))[0], 0)
        report = quiet('report', '--run', 'again')[1]
        self.assertIn('arms matched (same calls, none failed): yes', report)
        self.assertEqual(report[report.index('## Verdict'):], self.report[self.report.index('## Verdict'):])
        run.db.close()

    def test_the_route_refuses_any_other_host(self):
        run = self.fresh('host')
        run.set('model', 'some-model')
        run.set('route_host', 'fixture-route.invalid')
        with mock.patch.dict(os.environ, {'OPENAI_BASE_URL': 'https://elsewhere.invalid/v1', 'OPENAI_API_KEY': 'k'}):
            with self.assertRaises(r0.Stop) as stopped:
                r0.ask(run, 'read', 'B1', 0, 'a prompt')
        self.assertEqual(stopped.exception.reason, 'host')

    def test_the_key_is_the_whole_authorization_value_as_in_the_other_evals(self):
        run = self.fresh('auth')
        run.set('route_host', 'fixture-route.invalid')
        sent = {}

        class Reply(io.BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

        def urlopen(request, timeout):
            sent.update(url=request.full_url, auth=request.get_header('Authorization'))
            return Reply(json.dumps({'output': [{'content': [{'text': 'ok'}]}], 'usage': {'input_tokens': 3, 'output_tokens': 1}}).encode())
        with mock.patch.dict(os.environ, {'OPENAI_BASE_URL': 'https://fixture-route.invalid/openai/v1', 'OPENAI_API_KEY': 'fixture-key'}), \
                mock.patch.object(r0.OPENER, 'open', urlopen):
            self.assertEqual(r0.route_call(run, 'fixture-model', 'a prompt', 20), ('ok', 3, 1))
        self.assertEqual(sent, {'url': 'https://fixture-route.invalid/openai/v1/responses', 'auth': 'fixture-key'})

    # -------------------------------------------------------------- preflight: each refusal says what failed and what passes

    def machine(self, name, model, providers=None):
        """A copy of the fixture's data folder whose openclaw.json has `model` (a ref or {primary, fallbacks})."""
        folder = self.tmp / name
        shutil.copytree(self.data, folder)
        (folder / 'openclaw.json').write_text(json.dumps({'agents': {'defaults': {'model': model}}, 'models': {'providers': providers or {
            'salesflare-openai': {'baseUrl': 'https://fixture-route.invalid/openai/v1'}}}}))
        (folder / 'config.json').write_text(json.dumps({'message_protection': True, 'openclaw_config': str(folder / 'openclaw.json')}))
        return folder

    ROUTE_ENV = {'OPENAI_BASE_URL': 'https://fixture-route.invalid/openai/v1', 'OPENAI_API_KEY': 'not-a-real-key-123'}

    def preflight(self, data, approved=None, load=1.0, env=None, wait=False):
        with mock.patch.dict(os.environ, env if env is not None else self.ROUTE_ENV), \
                mock.patch.object(os, 'getloadavg', side_effect=lambda: (load() if callable(load) else load, 0, 0)):
            ok, lines, picked = r0.preflight(data, approved, wait)
        said = dict(line.split(': ', 1) for line in lines)
        self.assertNotIn('not-a-real-key', '\n'.join(lines))
        return ok, said, picked

    def test_preflight_names_each_failed_check_and_what_passes(self):
        ok, said, _ = self.preflight(self.data)
        self.assertTrue(ok, said)
        self.assertEqual(said['route'], "yes (salesflare-openai/fixture-model, the reviews' main route)")
        ok, said, _ = self.preflight(self.data, env={}, load=10.6)
        self.assertFalse(ok)
        self.assertEqual(said['base URL'], "no (OPENAI_BASE_URL must be set to the route's https baseUrl (host fixture-route.invalid))")
        self.assertIn('OPENAI_API_KEY is not set: set it to the key of provider salesflare-openai', said['key'])
        self.assertEqual(said['load'], 'no (1-minute load 10.6, the limit is under 6: wait for a quieter moment, or pass --wait-for-load)')
        _, said, _ = self.preflight(self.data, env={**self.ROUTE_ENV, 'OPENAI_BASE_URL': 'https://elsewhere.invalid/v1'})
        self.assertTrue(said['base URL'].startswith('no ('))
        empty = self.tmp / 'nowhere'
        empty.mkdir()
        (empty / 'config.json').write_text(json.dumps({'openclaw_config': str(self.data / 'openclaw.json')}))
        _, said, _ = self.preflight(empty)
        self.assertIn('no events.sqlite in', said['database'])
        with mock.patch.object(timeutil, 'PINNED', dt.datetime.combine(NOW.date(), dt.time(2, 5)).astimezone()):
            _, said, _ = self.preflight(self.data)
        self.assertEqual(said['clock'], 'no (it is 02:05; no calls 01:30-03:30, run it outside that window)')

    def test_preflight_waits_for_the_load_when_asked(self):
        loads = iter((9.0, 8.0, 2.0))
        with mock.patch.object(r0, 'sleep') as waited:
            ok, said, _ = self.preflight(self.data, load=lambda: next(loads), wait=True)
        self.assertTrue(ok, said)
        self.assertEqual(said['load'], 'yes (1-minute load 2.0, under 6)')
        self.assertEqual(waited.call_count, 2)
        with mock.patch.object(r0, 'sleep') as waited:
            ok, said, _ = self.preflight(self.data, load=9.0, wait=True)
        self.assertFalse(ok)
        self.assertEqual(waited.call_count, r0.LOAD_WAIT.total_seconds() // r0.LOAD_POLL)  # bounded: 6 hours
        self.assertIn('after waiting up to 6 hours', said['load'])
        with mock.patch.object(r0, 'sleep') as waited:
            ok, _, _ = self.preflight(self.data, load=9.0, env={}, wait=True)
        self.assertEqual(waited.call_count, 0)  # no wait when another check fails anyway

    def test_a_fallback_route_needs_the_owners_yes_by_name(self):
        fallback = 'salesflare-openai/fixture-model'
        data = self.machine('fallback', {'primary': 'anthropic/claude-test', 'fallbacks': [fallback]},
                            {'salesflare-openai': {'baseUrl': 'https://fixture-route.invalid/openai/v1'}, 'elsewhere': {'baseUrl': 'https://x.invalid'}})
        ok, said, _ = self.preflight(data)  # unchanged without the option
        self.assertFalse(ok)
        self.assertIn('the reviews run on anthropic/claude-test', said['route'])
        self.assertIn('--route-approved PROVIDER/MODEL', said['route'])
        self.assertIn(f'(configured: {fallback})', said['route'])
        ok, said, picked = self.preflight(data, fallback)
        self.assertTrue(ok, said)
        self.assertEqual(said['route'], f'yes ({fallback}, approved by the owner by name)')
        self.assertEqual(picked, ('salesflare-openai', 'fixture-model', 'fixture-route.invalid', fallback))
        for other in ('elsewhere/some-model', 'anthropic/claude-test'):  # not configured as a fallback: the main one is not either
            ok, said, picked = self.preflight(data, other)
            self.assertFalse(ok)
            self.assertIn(f'{other} is not a fallback for reviews', said['route'])
            self.assertIsNone(picked[3])
        bare = self.machine('nourl', {'primary': 'anthropic/claude-test', 'fallbacks': ['plain/m']}, {'plain': {'baseUrl': 'http://plain.invalid'}})
        ok, said, _ = self.preflight(bare, 'plain/m')
        self.assertFalse(ok)
        self.assertIn('no https baseUrl for provider plain', said['route'])
        with mock.patch.dict(os.environ, self.ROUTE_ENV), mock.patch.object(os, 'getloadavg', return_value=(1.0, 0, 0)):
            with self.assertRaisesRegex(SystemExit, 'preflight says no'):
                r0.freeze(data, 'unapproved')
            run = r0.freeze(data, 'approved', approved=fallback)
        self.assertEqual((run.get('route_approved'), run.get('model'), run.get('route_host')), (fallback, 'fixture-model', 'fixture-route.invalid'))
        with mock.patch.dict(os.environ, {'OPENAI_BASE_URL': 'https://elsewhere.invalid/v1', 'OPENAI_API_KEY': 'k'}):
            with self.assertRaises(r0.Stop) as stopped:  # and still no other host at call time
                r0.ask(run, 'read', 'B1', 0, 'a prompt')
        self.assertEqual(stopped.exception.reason, 'host')
        self.assertIn(f'- model: {fallback}, a fallback route the owner approved by name', r0.report(run))
        run.db.close()

    # -------------------------------------------------------------- the provisional verdict

    def test_a_provisional_verdict_from_the_judges_labels_until_the_owners_are_saved(self):
        self.assertIn("## Provisional verdict, from the judge's labels alone: ", self.provisional)
        self.assertIn('PROVISIONAL: not the result', self.provisional)
        for final_only in ('## Verdict:', 'owner agreed', 'labeled clusters', 'owner minutes'):
            self.assertNotIn(final_only, self.provisional)
        self.assertNotIn('Provisional', self.report)
        self.assertIsNone(re.search(r'\d{4}-\d{2}-\d{2}|\[[a-z]\d+|@|R0CANARY|R0FACTMARK', self.provisional))
        key = r0._arms(self.full)
        judged = self.full.db.execute('SELECT cluster,judge FROM r0_review').fetchall()
        useful = {a: sum(1 for c, j in judged if j == 'new_useful' and a in key[c]) for a in r0.ARMS}
        self.assertIn(f'- useful per arm (twins averaged): B {(useful["B1"] + useful["B2"]) / 2}, C {(useful["C1"] + useful["C2"]) / 2}',
                      self.provisional)
        with self.assertRaisesRegex(SystemExit, 'run `review` first'):
            r0.report(self.fresh('unjudged'))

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

    def test_too_specific_is_a_label_everywhere_labels_are_defined(self):
        self.assertEqual(r0.LABELS.index('too_specific'), r0.LABELS.index('too_broad') + 1)
        self.assertEqual(r0.LABEL_WORDS['too_specific'], 'Too specific')
        self.assertIn('\n- too_specific: ', r0.prompts.JUDGE)
        for reply, label in (('too_specific', 'too_specific'), (' Too_Specific.\n', 'too_specific'), ('too_broad', 'too_broad'),
                             ('wrong_person', 'wrong_person'), ('wrong', 'wrong'), ('no idea', None), (None, None)):
            self.assertEqual(r0.judge_label(reply), label, reply)
        run = self.fresh('specific-page')
        run.db.execute('INSERT INTO r0_findings(id,arm,body,supported) VALUES(1,?,?,1)', ('B1', run.seal(json.dumps({'claim': 'x'}))))
        run.db.execute("INSERT INTO r0_review(cluster,finding_id,judge,pos) VALUES(0,1,'too_specific',1)")
        page = r0.review_page(run)
        self.assertIn('value="too_broad"> Too broad</label><label><input type="radio" name="p1" value="too_specific" checked> Too specific', page)
        header = next(line for line in self.report.splitlines() if line.startswith('| arm | new_useful'))
        self.assertIn('| too_broad | too_specific | outdated |', header)
        self.assertIsNone(r0.save_labels(run, {'1': 'too_specific'}))

    def test_label_files_from_before_too_specific_still_load(self):
        run = self.fresh('old-labels')
        run.db.execute("INSERT INTO r0_review(cluster,finding_id,judge,pos) VALUES(0,1,'known',1),(1,2,'too_broad',2),(2,3,'wrong',3)")
        old = self.tmp / 'labels-old.json'
        old.write_text(json.dumps({'1': 'known', '2': 'too_broad', '3': 'duplicate'}))  # as the first round saved them
        self.assertIsNone(r0.save_labels(run, json.loads(old.read_text())))
        self.assertEqual(run.db.execute('SELECT pos,label FROM r0_review ORDER BY pos').fetchall(),
                         [(1, 'known'), (2, 'too_broad'), (3, 'duplicate')])

    def test_too_specific_counts_as_not_useful_and_not_harmful(self):
        self.assertNotIn('too_specific', r0.HARMFUL)
        self.assertIn('too_broad', r0.HARMFUL)
        home = Path(os.environ['R0_HOME'])
        shutil.copytree(home / 'full', home / 'specific')
        run = r0.Run('specific')
        try:
            for label, useful, harmful in (('too_specific', '0.0', '0.0'), ('too_broad', '0.0', None)):
                run.db.execute('UPDATE r0_review SET label=?', (label,))
                report = r0.report(run)
                self.assertIn(f'- useful per arm (twins averaged): B {useful}, C {useful}; harmful: B ', report)
                said = re.search(r'harmful: B ([\d.]+), C ([\d.]+)', report).groups()
                if harmful:
                    self.assertEqual(said, (harmful, harmful))
                else:
                    self.assertGreater(float(said[0]) + float(said[1]), 0)
                row = next(line for line in report.splitlines() if line.startswith('| B1 | 0 | 0 | 0 | 0 |'))
                cells = row.split(' | ')
                self.assertGreater(int(cells[1 + r0.LABELS.index(label)]), 0, row)
        finally:
            run.db.close()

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
