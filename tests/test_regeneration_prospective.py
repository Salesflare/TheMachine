"""The R0b prospective check (evals/regeneration/prospective.py and heldout_rule.py): a snapshot frozen at T0, the
owner's next decisions held out by a rule fixed before them. On the made-up fixture with the stub model: no real
data, no network, no tokens.

- The rule is frozen (its hash), picks the next decisions in order, the owner's only, one per to-do, and waits until
  they settle; before that nothing is drawn and no model is called.
- Nothing from after T0 reaches a reader's prompt; a deletion after T0 reaches no prompt and no judge.
- Arm C reads the richer record (proposal versions, outcomes); arm B never does; the round fits R0's cap."""
import contextlib
import datetime as dt
import importlib.util
import io
import json
import os
import re
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from machine import timeutil

ROOT = Path(__file__).resolve().parent.parent
NOW = dt.datetime(2026, 11, 28, 12, 0, tzinfo=dt.timezone.utc)


def _load():
    spec = importlib.util.spec_from_file_location('r0b_prospective', ROOT / 'evals' / 'regeneration' / 'prospective.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


P = _load()
r0, rule, A, F = P.r0, P.rule, P.allowlist, P.r0.fixture


def quiet(*argv):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        code = P.main(list(argv))
    return code, out.getvalue()


def at(day, hour=12):
    return dt.datetime(2026, 12, day, hour, tzinfo=dt.timezone.utc).isoformat()


class HeldOutRuleTest(unittest.TestCase):
    T0 = dt.datetime(2026, 12, 1, tzinfo=dt.timezone.utc)

    def test_the_rule_is_frozen(self):
        self.assertEqual(rule.digest(), rule.FROZEN, 'heldout_rule.py changed: a rule is fixed before a snapshot, '
                         'never after one; a new rule needs a new snapshot')

    def test_the_next_decisions_in_order_the_owners_only_one_per_todo(self):
        rows = [{'id': 'old', 'suggestion_id': 's0', 'choice': 'accept', 'actor': 'owner', 'created_at': at(2)},  # in the snapshot
                {'id': 'early', 'suggestion_id': 's1', 'choice': 'accept', 'actor': 'owner', 'created_at': '2026-11-30T23:00:00+00:00'},
                {'id': 'b', 'suggestion_id': 's2', 'choice': 'reject', 'actor': 'owner', 'created_at': at(3)},
                {'id': 'a', 'suggestion_id': 's3', 'choice': 'send', 'actor': 'owner', 'created_at': at(2)},
                {'id': 'm', 'suggestion_id': 's4', 'choice': 'accept', 'actor': 'machine-rule', 'created_at': at(2)},
                {'id': 'n', 'suggestion_id': 's5', 'choice': 'accept', 'actor': None, 'created_at': at(2)},
                {'id': 'c', 'suggestion_id': 's6', 'choice': 'complete', 'actor': 'owner', 'created_at': at(2)},
                {'id': 'again', 'suggestion_id': 's3', 'choice': 'snooze', 'actor': 'owner', 'created_at': at(4)},
                {'id': 'g', 'suggestion_id': 'gone', 'choice': 'snooze', 'actor': 'owner', 'created_at': at(2)}]
        usable = lambda sid, when: 'gone' if sid == 'gone' else None
        found, counts = rule.candidates(self.T0, rows, {'old'}, usable)
        self.assertEqual([d['id'] for d in found], ['a', 'b'])
        self.assertEqual(counts, {'not_owner': 2, 'other_choice': 1, 'later_on_same_todo': 1, 'gone': 1})

    def test_ready_only_with_all_of_them_settled(self):
        rows = [{'id': f'd{n:02}', 'suggestion_id': f's{n}', 'choice': 'reject', 'actor': 'owner',
                 'created_at': (self.T0 + dt.timedelta(hours=n)).isoformat()} for n in range(rule.HELDOUT_N + 5)]
        last = self.T0 + dt.timedelta(hours=rule.HELDOUT_N - 1)
        chosen, _, ready, ready_at = rule.select(self.T0, last + rule.SETTLE - dt.timedelta(seconds=1), rows, set(), lambda *_: None)
        self.assertEqual(len(chosen), rule.HELDOUT_N)
        self.assertEqual(chosen[-1]['id'], f'd{rule.HELDOUT_N - 1:02}')  # the next ones, not a sample
        self.assertFalse(ready)
        self.assertEqual(ready_at, last + rule.SETTLE)
        self.assertTrue(rule.select(self.T0, last + rule.SETTLE, rows, set(), lambda *_: None)[2])
        self.assertEqual(rule.select(self.T0, self.T0 + dt.timedelta(days=99), rows[:5], set(), lambda *_: None)[2:], (False, None))

    def test_the_answers(self):
        sent = {'choice': 'send', 'created_at': at(2)}
        self.assertEqual(rule.answer({'choice': 'reject', 'created_at': at(2)}, [], []), ('not_needed', 'decision'))
        self.assertEqual(rule.answer({'choice': 'snooze', 'created_at': at(2)}, [], []), ('snooze', 'decision'))
        self.assertEqual(rule.answer(sent, [], []), ('send_as_proposed', 'draft_edits'))
        self.assertEqual(rule.answer(sent, [{'source': 'dashboard', 'created_at': '2026-11-20T00:00:00+00:00'}], []),
                         ('edit', 'draft_edits'))  # an edit from before the snapshot still counts
        self.assertEqual(rule.answer(sent, [{'source': 'agent', 'created_at': at(2)}], []), ('send_as_proposed', 'draft_edits'))
        self.assertEqual(rule.answer(sent, [{'source': 'dashboard', 'created_at': at(9)}], []), ('send_as_proposed', 'draft_edits'))
        self.assertEqual(rule.answer(sent, [{'source': 'dashboard', 'created_at': at(2)}], [{'kind': 'sent_as_written', 'at': at(2, 13)}]),
                         ('send_as_proposed', 'outcome'))  # the outcome's proof wins
        self.assertEqual(rule.answer({'choice': 'accept', 'created_at': at(2)}, [], [{'kind': 'sent_after_edit', 'at': at(3)}]),
                         ('edit', 'outcome'))
        self.assertEqual(rule.outcome(sent, [{'kind': 'replied', 'at': at(3)}, {'kind': 'sent', 'at': at(2, 13)}, {'kind': 'done', 'at': at(20)}]),
                         ['delivery', 'reply'])
        self.assertEqual(rule.outcome(sent, []), ['none'])


class ProspectiveRunTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix='r0b-test-'))
        cls.pinned, cls.env = timeutil.PINNED, dict(os.environ)
        timeutil.pin(NOW)
        os.environ['R0_HOME'] = str(cls.tmp / 'home')
        for name in ('OPENAI_API_KEY', 'OPENAI_BASE_URL'):
            os.environ.pop(name, None)
        cls.data = F.build(cls.tmp / 'data', now=NOW, prospective=True)
        cls.t0 = F.cutoff_of(NOW)
        timeutil.pin(cls.t0)
        cls.said = {'freeze': quiet('freeze', '--data', str(cls.data), '--run', 'full')}
        assert cls.said['freeze'][0] == 0, cls.said['freeze']
        cls.later = F.build_later(cls.data, cls.t0)
        timeutil.pin(cls.t0 + dt.timedelta(days=2))
        cls.said['early'] = quiet('collect', '--data', str(cls.data), '--run', 'full', '--model', 'fake')
        cls.said['early_units'] = cls._refused('units', '--run', 'full')
        cls.run_at = cls.t0 + dt.timedelta(days=10, hours=12)
        timeutil.pin(cls.run_at)
        for step in (('collect', '--data', str(cls.data), '--run', 'full', '--model', 'fake'), ('units', '--run', 'full'),
                     *(('read', '--run', 'full', '--arm', a) for a in r0.ARMS), ('heldout', '--run', 'full'),
                     ('review', '--run', 'full', '--no-serve')):
            code, out = quiet(*step)
            assert code == 0, (step, out)
            cls.said[step[0]] = out
        cls.full = P.ProspectiveRun('full')
        positions = [p for (p,) in cls.full.db.execute('SELECT pos FROM r0_review WHERE pos IS NOT NULL')]
        labels = cls.tmp / 'labels.json'
        labels.write_text(json.dumps({str(p): r0.LABELS[p % len(r0.LABELS)] for p in positions}))
        assert quiet('review', '--run', 'full', '--labels', str(labels))[0] == 0
        code, cls.report = quiet('report', '--run', 'full')
        assert code == 0, cls.report

    @classmethod
    def _refused(cls, *argv):
        try:
            quiet(*argv)
        except SystemExit as refused:
            return str(refused)
        return None

    @classmethod
    def tearDownClass(cls):
        cls.full.db.close()
        timeutil.PINNED = cls.pinned
        os.environ.clear()
        os.environ.update(cls.env)
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def prompts(self, *parts, arm=None):
        sql = 'SELECT prompt FROM r0_calls WHERE part IN (%s)' % ','.join('?' * len(parts)) + (' AND arm LIKE ?' if arm else '')
        return [self.full.open(p) for (p,) in self.full.db.execute(sql + ' ORDER BY id', [*parts, *([arm + '%'] if arm else [])])]

    def test_freeze_records_the_rule_before_any_held_out_decision(self):
        self.assertEqual(self.full.get('rule'), rule.FROZEN)
        self.assertEqual(self.full.get('frozen_at'), self.t0.isoformat())
        self.assertEqual(self.full.get('cutoff'), self.t0.isoformat())
        self.assertIsNone(self.full.get('stopped'))
        self.assertRegex(self.said['freeze'][1], r'^frozen: run full at T0, copy hashed, rule [0-9a-f]{12} recorded; ')

    def test_nothing_is_drawn_before_the_set_is_ready(self):
        code, out = self.said['early']
        self.assertEqual(code, 5)
        self.assertIn('not ready: nothing drawn, no model called, the second copy deleted', out)
        self.assertRegex(out, r'held-out decisions so far: \d+ of 30')
        self.assertIn('the held-out set is not collected yet', self.said['early_units'])
        self.assertEqual(len(self.full.get('checks')), 2)

    def test_the_held_out_set_is_the_rules(self):
        held = self.full.db.execute("SELECT suggestion_id,answer FROM r0_units WHERE kind='heldout' ORDER BY n").fetchall()
        self.assertEqual(len(held), rule.HELDOUT_N)
        self.assertTrue(all(sid.startswith('later-todo-') for sid, _ in held))  # never a decision the snapshot had
        self.assertNotIn('later-todo-3', {sid for sid, _ in held})  # its only message was deleted
        counts = self.full.get('heldout_counts')
        self.assertEqual(counts['left_out'], {'not_owner': 1, 'other_choice': 2, 'later_on_same_todo': 1, 'no_messages': 1})
        self.assertEqual(sum(counts['answers'].values()), rule.HELDOUT_N)
        self.assertGreater(counts['proof'].get('outcome', 0), 0)
        self.assertTrue(self.full.later.exists())
        self.assertEqual(self._refused('collect', '--data', str(self.data), '--run', 'full', '--model', 'fake'),
                         'collected already: the held-out set is fixed')

    def test_nothing_after_t0_reaches_a_reader(self):
        readers = self.prompts('read', 'findings')
        self.assertGreater(len(readers), 100)
        for prompt in readers:
            for mark in (F.CANARY, F.FUTURE_MARK, F.ANSWER_MARK, F.FACT_MARK):
                self.assertNotIn(mark, prompt)
        for (ids,) in self.full.db.execute("SELECT ids FROM r0_calls WHERE part IN ('read','findings')"):
            for day in json.loads(ids).values():
                self.assertLess(day, self.t0.date().isoformat())
        held = self.prompts('heldout')
        self.assertEqual(len(held), rule.HELDOUT_N * len(r0.HELDOUT_SETS))
        self.assertTrue(all(F.FUTURE_MARK in p for p in held))  # a held-out to-do's own messages, from the later copy
        for prompt in self.prompts('read', 'findings', 'heldout', 'merge', 'judge'):
            self.assertNotIn(F.ANSWER_MARK, prompt)  # the decisions' words never; their choice only reaches the scorer
            self.assertNotIn(F.CANARY, prompt)

    def test_a_deletion_after_t0_reaches_no_prompt_and_no_judge(self):
        gone = self.later['gone_events']
        self.assertEqual(len(gone), 2)
        self.assertEqual(self.full.get('heldout_counts')['gone']['events'], 2)  # the thread's two; a later message deleted was never in the snapshot
        every = '\n'.join(self.prompts('read', 'findings', 'heldout', 'merge', 'judge'))
        for event_id in gone:
            self.assertNotIn(f'[e{event_id}]', every)
        reader = self.full.reader()
        bare = A.Reader(self.full.copy, self.t0, self.full.sealer, rewritten=True)
        try:
            self.assertEqual(reader.rows(A.B, 'events', ('id',), {'id': gone}), [])
            self.assertEqual(len(bare.rows(A.B, 'events', ('id',), {'id': gone})), 2)  # the snapshot still has them
            facts = [f[0] for f in r0.known_facts(self.full, A.JUDGE)]
            self.assertFalse(any('answers within a day' in t for t in facts))  # forgotten after T0: the judge never sees it
            self.assertTrue(any('keeps drafts' in t for t in facts))
        finally:
            reader.close()
            bare.close()
        self.assertIn(('events', 'deleted_since'), {tuple(r) for r in self.full.db.execute('SELECT DISTINCT tbl,reason FROM r0_left_out')})

    def test_arm_c_reads_the_richer_record_and_b_never(self):
        self.assertTrue(any(F.PROPOSAL_MARK in p for p in self.prompts('read', arm='C')))
        self.assertTrue(any('outcome done (likely' in p for p in self.prompts('read', arm='C')))
        self.assertFalse(any(F.PROPOSAL_MARK in p for p in self.prompts('read', arm='B')))
        b1, c1 = self.prompts('read', arm='B1'), self.prompts('read', arm='C1')
        self.assertEqual(len(b1), len(c1))
        for b, c in zip(b1, c1):
            self.assertEqual(b.split('Notes:')[0].split('What the owner and their assistant did')[0].strip(),
                             c.split('What the owner and their assistant did')[0].split('Notes:')[0].strip())

    def test_a_message_rewritten_before_t0_is_read_as_it_stood(self):
        self.assertTrue(any(F.REWRITTEN_MARK in p for p in self.prompts('read', arm='B')))

    def test_the_planned_round_fits_r0s_cap(self):
        units = sum(P.PLAN.values())
        planned = (4 * units * (r0.MESSAGE_TOKENS + r0.EXPERIENCE_TOKENS + r0.OUT['read']) + 4 * (16_000 + r0.OUT['findings'])
                   + 30_000 + len(r0.HELDOUT_SETS) * rule.HELDOUT_N * (P.HELDOUT_TOKENS + 200) + r0.JUDGE_RESERVE)
        self.assertLessEqual(planned, r0.CAP)
        self.assertEqual(self.full.get('cap'), r0.CAP)

    def test_the_report_holds_counts_only(self):
        self.assertTrue(self.report.startswith('# R0b report\n'))
        self.assertIn('## Verdict:', self.report)
        self.assertIn('- held-out left out by the rule: later_on_same_todo 1, no_messages 1, not_owner 1, other_choice 2', self.report)
        self.assertIn('rule hash recorded at freeze, unchanged: yes', self.report)
        self.assertIsNone(re.search(r'\d{4}-\d{2}-\d{2}|\[[a-z]\d+|@|R0CANARY|R0FACTMARK|R0B[A-Z]+', self.report))
        for name, _ in [F.OWNER, *F.PEOPLE]:
            self.assertNotIn(name.split()[0], self.report)

    def test_a_changed_rule_voids_the_run(self):
        timeutil.pin(self.t0)
        try:
            self.assertEqual(quiet('freeze', '--data', str(self.data), '--run', 'moved')[0], 0)
        finally:
            timeutil.pin(self.run_at)
        with mock.patch.object(rule, 'digest', return_value='0' * 64):
            with self.assertRaises(r0.Stop) as stopped:
                P.ProspectiveRun('moved').check()
        self.assertEqual(stopped.exception.reason, 'rule')
        self.assertEqual(P.ProspectiveRun('moved').get('stopped'), 'rule')

    def test_a_frozen_snapshot_refuses_a_rule_that_moved(self):
        with mock.patch.object(rule, 'digest', return_value='0' * 64):
            with self.assertRaisesRegex(SystemExit, 'heldout_rule.py differs'):
                P.freeze(self.data, 'other')

    def test_the_snapshot_lives_until_its_purge_date_not_r0s_fourteen_days(self):
        timeutil.pin(self.t0)
        try:
            self.assertEqual(quiet('freeze', '--data', str(self.data), '--run', 'long')[0], 0)
        finally:
            timeutil.pin(self.run_at)
        with mock.patch.object(timeutil, 'PINNED', self.t0 + r0.LIFETIME + dt.timedelta(days=1)):
            P.ProspectiveRun('long').check()
        with mock.patch.object(timeutil, 'PINNED', self.t0 + P.LIFETIME):
            with self.assertRaisesRegex(SystemExit, 'purged'):
                P.ProspectiveRun('long').check()
        self.assertFalse((Path(os.environ['R0_HOME']) / 'long').exists())

    def test_an_r0_run_is_not_opened_as_r0b(self):
        timeutil.pin(NOW)
        try:
            r0.freeze(self.data, 'plain', 'fake')
        finally:
            timeutil.pin(self.run_at)
        with self.assertRaisesRegex(SystemExit, 'not an R0b run'):
            P.ProspectiveRun('plain')

    def test_collect_reads_only_the_machine_the_snapshot_came_from(self):
        other = F.build(self.tmp / 'other', now=NOW)
        timeutil.pin(self.t0)
        try:
            quiet('freeze', '--data', str(self.data), '--run', 'same')
        finally:
            timeutil.pin(self.run_at)
        with self.assertRaisesRegex(SystemExit, 'same Machine'):
            P.collect(other, 'same', model='fake')


if __name__ == '__main__':
    unittest.main()
