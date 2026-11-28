"""The experience behind a to-do (machine/export/experience_inspector.py), held to its contract on the fixture corpus
(tests/experience_fixtures.py): every case gives its expected chain and gaps, a cutoff lets nothing later through,
reading writes nothing, and what today's access rules took out stays out. Made-up data only."""
import contextlib
import datetime as dt
import hashlib
import io
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import experience_fixtures as fx
import cli
import machine.main as machine_main
import timeutil
from machine.export import experience_inspector as experience
from pinned import pinned

ROOT = Path(__file__).resolve().parent.parent
FUTURE_BY_NATURE = ('due', 'send_at')  # a day something is promised or planned for, not a time something was written


def read(world, todo, as_of=None, **more):
    db = experience.connect(world.path)
    try:
        with pinned(world.read_at):
            return experience.experience(db, todo, as_of, world.config, **more)
    finally:
        db.close()


def times(value, key=None):
    """Every stored time in a reading, with the key it sits under."""
    if isinstance(value, dict):
        for k, v in value.items():
            yield from times(v, k)
    elif isinstance(value, list):
        for v in value:
            yield from times(v, key)
    elif isinstance(value, str) and len(value) >= 19 and value[4] == '-' and value[10] == 'T':
        with contextlib.suppress(ValueError):
            yield key, dt.datetime.fromisoformat(value)


def fingerprint(path):
    """The database as it is on disk: its file's bytes, and what waits in its write-ahead log (nothing: every case is
    checkpointed first, and a reader only ever makes that file empty). Any write changes one of the two."""
    log = Path(str(path) + '-wal')
    return hashlib.sha256(Path(path).read_bytes()).hexdigest(), log.stat().st_size if log.exists() else 0


class Case(unittest.TestCase):
    def case(self, build):
        """One case of the corpus, built fresh; its folder goes when the test ends."""
        world, todo = fx.world(build)
        self.addCleanup(world.keep.cleanup)
        return world, todo


class Corpus(Case):
    """Every case of the corpus, against the chain and the gaps it names."""

    def test_every_case_gives_its_chain_and_its_gaps(self):
        for case in fx.FIXTURES:
            with self.subTest(case.name):
                world, todo = self.case(case.build)
                if not case.found:
                    with self.assertRaises(experience.NotFound):
                        read(world, todo)
                    continue
                found = read(world, todo, world.as_of)
                self.assertEqual({step: [i['what'] for i in items] for step, items in found['steps'].items() if items},
                                 {step: whats for step, whats in case.chain.items() if whats})
                self.assertEqual({(g['step'], g['what'], g['kind']) for g in found['gaps']}, case.gaps)
                for gap in found['gaps']:  # a gap always says why, in a known kind, on a known step
                    self.assertIn(gap['kind'], experience.GAPS)
                    self.assertIn(gap['step'], experience.STEPS)
                    self.assertTrue(gap['why'].strip())
                for items in found['steps'].values():
                    for item in items:
                        self.assertIn(item['voice'], ('owner', 'observed', 'machine'))
                        self.assertIn(item['state'], ('recorded', 'current', 'derived'))

    def test_the_corpus_covers_every_kind_of_gap(self):
        seen = {kind for case in fx.FIXTURES for _, _, kind in case.gaps}
        self.assertEqual(set(experience.GAPS) - seen, set())

    def test_the_cases_asked_for_are_all_there(self):
        self.assertLessEqual({'proposal_edit_send_reply', 'dismissal', 'nothing_proposed', 'action_outside', 'conversation_only_learning',
                              'corrected_fact', 'overwritten_evidence', 'work_fleet_removal'}, {case.name for case in fx.FIXTURES})


class FourStates(Case):
    """Generated, shown, approved and executed are told apart, and a missing row never stands for a fact."""

    def setUp(self):
        self.world, self.todo = self.case(fx.proposal_edit_send_reply)

    def drafts(self, **more):
        found = read(self.world, self.todo, **more)
        return found, [i for i in found['steps']['proposed'] if i['what'] == 'draft']

    def test_each_draft_carries_its_own_four_states(self):
        found, (first, edited) = self.drafts()
        self.assertEqual(first['voice'], 'machine')
        self.assertEqual(first['text'], 'Hi Robin,\n\nThe quote is attached.\n\nOwner')
        self.assertEqual({k: sorted(v) for k, v in first['states'].items()},
                         {'generated': ['at'], 'shown': ['at'], 'approved': ['state'], 'executed': ['state']})
        self.assertEqual(first['states']['approved'], {'state': 'none_recorded'})
        self.assertEqual(edited['voice'], 'owner')
        self.assertEqual(edited['states']['shown'], {'state': 'written_by_owner'})
        self.assertEqual(edited['states']['approved']['by'], 'owner')
        self.assertEqual(edited['states']['executed']['state'], 'sent')
        sent, = found['steps']['executed']
        self.assertEqual((sent['sent'], sent['receipt'][:5], sent['voice']), ('after_edit', 'sent-', 'machine'))

    def test_sent_as_written_needs_proof_and_an_edit_that_left_no_text_makes_it_unknown(self):
        world, todo = self.case(fx.action_outside)
        revision = fx.next_actions.visible_actions(world.sql('SELECT next_action FROM suggestions WHERE id=?', todo)[0][0])[0]['revision']
        world.sql("DELETE FROM draft_edits WHERE suggestion_id=?", todo)
        with pinned(world.read_at):
            world.send(todo, revision)
        world.read_at = '2026-10-06T08:00:00+00:00'
        sent, = read(world, todo)['steps']['executed']
        self.assertEqual(sent['sent'], 'as_written')  # the payload hashes to the revision the run made, and the owner edited nothing
        # The same send, when the owner had edited an earlier draft: not provable either way, so it says so
        world.sql("INSERT INTO draft_edits(id,suggestion_id,old_revision,new_revision,kind,before_body,after_body,source,created_at) "
                  "VALUES('e1',?,'000000000000','111111111111','email','x','y','dashboard',?)", todo, fx.START)
        found = read(world, todo)
        self.assertEqual(found['steps']['executed'][0]['sent'], 'unknown')
        self.assertIn(('executed', 'action.sent_as_written', 'unknown'), {(g['step'], g['what'], g['kind']) for g in found['gaps']})

    def test_missing_run_detail_is_expired_only_when_a_timer_runs_today(self):
        world, todo = self.case(fx.expired_run)
        kinds = lambda found: {g['what']: g['kind'] for g in found['gaps'] if g['what'].startswith('run.')}  # noqa: E731
        self.assertEqual(kinds(read(world, todo)), {'run.tool_calls': 'expired', 'run.memory_read': 'expired'})
        world.config.pop('keep_experience')  # kept for good (the default): no timer, and an earlier one is not recorded
        self.assertEqual(kinds(read(world, todo)), {'run.tool_calls': 'unknown', 'run.memory_read': 'unknown'})
        world.read_at = '2026-10-06T08:00:00+00:00'  # with the timers on, but a day after: not passed yet
        world.config['keep_experience'] = False
        self.assertEqual(kinds(read(world, todo)), {'run.tool_calls': 'unknown', 'run.memory_read': 'unknown'})

    def test_a_draft_nobody_is_recorded_to_have_seen_is_unknown_not_unseen(self):
        self.world.sql('DELETE FROM draft_seen')
        found, (first, _) = self.drafts()
        self.assertEqual(first['states']['shown'], {'gap': 'unknown'})
        self.assertEqual(found['steps']['shown'], [])
        self.assertIn(('shown', 'draft.shown', 'unknown'), {(g['step'], g['what'], g['kind']) for g in found['gaps']})


class AsOf(Case):
    """With a cutoff, nothing observed, written or worked out after it comes through."""

    def moments(self, world):
        """Every moment something was written in this case, and one second before each."""
        found = set()
        with sqlite3.connect(world.path) as db:
            for table, column in (('decisions', 'created_at'), ('draft_edits', 'created_at'), ('action_jobs', 'updated_at'), ('events', 'ingested_at'),
                                  ('todo_moves', 'at'), ('draft_saves', 'saved_at'), ('facts', 'created_at'), ('suggestions', 'created_at')):
                found |= {r[0] for r in db.execute(f'SELECT {column} FROM {table}') if r[0]}
        both = {dt.datetime.fromisoformat(m) for m in found}
        return sorted(both | {m - dt.timedelta(seconds=1) for m in both})

    def test_no_time_after_the_cutoff_is_in_any_reading_of_any_case(self):
        for case in fx.FIXTURES:
            if not case.found:
                continue
            world, todo = self.case(case.build)
            for cutoff in self.moments(world):
                with self.subTest(case.name, cutoff=cutoff.isoformat()):
                    found = read(world, todo, cutoff)
                    self.assertEqual(found['as_of'], cutoff.isoformat())
                    late = [(key, at.isoformat()) for key, at in times({'steps': found['steps'], 'gaps': found['gaps'], 'status': found.get('status')})
                            if key not in FUTURE_BY_NATURE and at > cutoff]
                    self.assertEqual(late, [])
                    if world.as_of and cutoff <= dt.datetime.fromisoformat(world.as_of):
                        self.assertNotIn(fx.LATER, json.dumps(found))

    def test_a_reading_before_the_edit_and_the_send_knows_neither(self):
        world, todo = self.case(fx.proposal_edit_send_reply)
        found = read(world, todo, '2026-10-05T08:35:00+00:00')  # the first draft is there and was seen; nothing else yet
        text = json.dumps(found)
        for later in ('valid until Friday', 'signing it today', 'sent-', 'approval-1', 'completed'):
            self.assertNotIn(later, text)
        self.assertEqual([i['what'] for i in found['steps']['proposed']], ['todo', 'run', 'draft'])
        # Its text is known today only from the edit that replaced it, and that edit is later: so then, it is a gap
        self.assertNotIn('text', found['steps']['proposed'][-1])
        self.assertNotIn('The quote is attached', text)
        self.assertIn(('proposed', 'draft.text', 'overwritten'), {(g['step'], g['what'], g['kind']) for g in found['gaps']})
        self.assertEqual(found['steps']['proposed'][-1]['states']['shown'], {'at': '2026-10-05T08:30:00+00:00'})
        self.assertEqual(found['steps']['executed'], [])
        self.assertEqual(found['status'], {'value': 'prepared', 'state': 'recorded'})
        self.assertNotIn('text', found['steps']['proposed'][0])  # the to-do's row was rewritten since: today's text is not then's
        self.assertIn(('proposed', 'todo.text', 'overwritten'), {(g['step'], g['what'], g['kind']) for g in found['gaps']})

    def test_a_row_rewritten_after_the_cutoff_is_a_gap_and_never_its_later_value(self):
        world, todo = self.case(fx.proposal_edit_send_reply)
        found = read(world, todo, '2026-10-05T08:50:30+00:00')  # approved, the outbox job made, not gone out yet
        job, = found['steps']['executed']
        self.assertNotIn('status', job)
        self.assertNotIn('receipt', job)
        self.assertIn(('executed', 'action.state', 'overwritten'), {(g['step'], g['what'], g['kind']) for g in found['gaps']})

    def test_a_changed_message_shows_no_text_as_of_before_the_change(self):
        world, todo = self.case(fx.overwritten_evidence)
        then, now = read(world, todo, world.as_of), read(world, todo)
        self.assertEqual(then['steps']['seen'], [])
        self.assertNotIn('The meeting is at', json.dumps(then))  # neither the old reading (not kept) nor the new one (later)
        self.assertEqual((now['steps']['seen'][0]['version'], now['steps']['seen'][0]['state']), (2, 'current'))
        self.assertIn(('seen', 'evidence.earlier_readings', 'overwritten'), {(g['step'], g['what'], g['kind']) for g in now['gaps']})

    def test_before_the_to_do_existed_there_is_nothing_at_all(self):
        world, todo = self.case(fx.dismissal)
        found = read(world, todo, '2026-10-01')
        self.assertFalse(found['existed'])
        self.assertEqual((found['gaps'], [i for items in found['steps'].values() for i in items]), ([], []))
        self.assertNotIn('newsletter', json.dumps(found).lower())

    def test_a_day_means_its_end_and_a_time_without_a_zone_is_local(self):
        with pinned(fx.START):
            self.assertEqual(experience.cutoff_of('2026-10-05'), dt.datetime(2026, 10, 5, 23, 59, 59, tzinfo=timeutil.local_tz()))
        self.assertIsNone(experience.cutoff_of(None))


class ReadOnly(Case):
    """Zero writes: the files are the same after, and the connection refuses anything but a read."""

    def test_reading_every_case_and_counting_changes_no_byte(self):
        for case in fx.FIXTURES:
            with self.subTest(case.name):
                world, todo = self.case(case.build)
                with world.store.connect() as db:
                    db.execute('PRAGMA wal_checkpoint(TRUNCATE)')
                before = fingerprint(world.path)
                db = experience.connect(world.path)
                with pinned(world.read_at):
                    with contextlib.suppress(experience.NotFound):
                        experience.experience(db, todo, None, world.config, detail=True)
                        experience.experience(db, todo, fx.START, world.config)
                    experience.coverage(db, None, world.config)
                self.assertEqual(db.total_changes, 0)
                db.close()
                self.assertEqual(fingerprint(world.path), before)

    def test_the_connection_refuses_every_write(self):
        world, todo = self.case(fx.dismissal)
        db = experience.connect(world.path)
        for statement in ("UPDATE suggestions SET title='x'", 'DELETE FROM decisions', "INSERT INTO decisions(id,suggestion_id,choice,source,created_at) VALUES('a','b','c','d','e')",
                          'CREATE TABLE made_here(x)', 'DROP TABLE events', 'PRAGMA query_only=OFF', 'PRAGMA journal_mode=DELETE', "ATTACH DATABASE ':memory:' AS other"):
            with self.subTest(statement), self.assertRaises(sqlite3.Error):
                db.execute(statement)
        self.assertEqual(db.execute('PRAGMA query_only').fetchone()[0], 1)
        db.close()
        self.assertEqual(world.sql('SELECT title FROM suggestions')[0][0], 'Read the vendor newsletter')

    def test_the_module_has_no_statement_that_writes(self):
        source = (ROOT / 'machine' / 'export' / 'experience_inspector.py').read_text()
        for word in ('INSERT ', 'UPDATE ', 'DELETE ', 'CREATE ', 'DROP ', 'ALTER ', 'REPLACE INTO', '.commit(', 'write_text', 'write_bytes'):
            self.assertNotIn(word, source)

    def test_sealed_message_text_is_read_with_the_installs_key_and_the_file_stays_sealed(self):
        with pinned(fx.START):
            folder = tempfile.TemporaryDirectory()
            self.addCleanup(folder.cleanup)
            path = Path(folder.name) / 'events.sqlite'
            store = machine_main.Store(path, protect=True)
            store.commit_page('own', {}, [fx.mail('m1', fx.START, 'Zanzibarquill is the word.')])
            todo = store.suggest('word', 'A to-do with a sealed message', 'About a word.', [1])['id']
            db = experience.connect(path)
            found = experience.experience(db, todo, None, {'accounts': [dict(fx.OWN)]})
            db.close()
        self.assertEqual(found['steps']['seen'][0]['text'], 'Zanzibarquill is the word.')
        self.assertNotIn(b'Zanzibarquill', path.read_bytes())


class Access(Case):
    """Today's access rules hold over history: what was deleted, forgotten, excluded or removed is not shown."""

    def test_a_work_fleet_removal_leaves_a_labeled_gap_and_none_of_its_text(self):
        world, todo = self.case(fx.work_fleet_removal)
        found = read(world, todo, detail=True)
        gap, = [g for g in found['gaps'] if g['what'] == 'evidence.message']
        self.assertEqual((gap['kind'], gap['why']), ('redacted', 'Taken out (work_removed).'))
        self.assertNotIn('REMOVED', json.dumps(found))
        self.assertEqual([i['account'] for i in found['steps']['seen']], ['own'])

    def test_a_to_do_that_went_with_the_removal_is_not_found_and_what_outlived_it_is_not_read(self):
        world, todo = self.case(fx.work_fleet_removal_whole_todo)
        with self.assertRaises(experience.NotFound) as raised:
            read(world, todo, detail=True)
        self.assertNotIn('REMOVED', str(raised.exception))
        db = experience.connect(world.path)
        with pinned(world.read_at):
            self.assertNotIn('REMOVED', json.dumps(experience.coverage(db, None, world.config)))
        db.close()

    def test_a_removed_fact_is_a_gap_without_its_words_and_an_edited_one_does_not_claim_its_old_wording(self):
        world, todo = self.case(fx.corrected_fact)
        found = read(world, todo)
        fact, = found['steps']['learned']
        self.assertEqual((fact['text'], fact['state'], fact['voice']), ('You keep Tuesday mornings free for deep work.', 'current', 'owner'))
        self.assertNotIn('REMOVED', json.dumps(found))
        self.assertNotIn('Tuesdays free', json.dumps(found))
        self.assertEqual(sorted(g['kind'] for g in found['gaps'] if g['step'] == 'learned'), ['redacted', 'unknown'])

    def test_a_message_under_an_exclusion_rule_of_today_or_from_an_account_that_left_is_hidden(self):
        world, todo = self.case(fx.nothing_proposed)
        self.assertIn('lease', json.dumps(read(world, todo)['steps']['seen']).lower())
        for config in ({'accounts': [{**fx.OWN, 'exclude': [{'senders': ['robin@client.example']}]}]}, {'accounts': [dict(fx.TEAM)]}, {}):
            with self.subTest(config=config):
                world.config = config
                found = read(world, todo)
                self.assertEqual(found['steps']['seen'], [])
                self.assertEqual([(g['what'], g['kind']) for g in found['gaps'] if g['step'] == 'seen'], [('evidence.message', 'redacted')])
                self.assertNotIn('renews in March. No action', json.dumps(found))

    def test_a_message_deleted_at_its_source_shows_without_its_text(self):
        world, todo = self.case(fx.nothing_proposed)
        world.sql("UPDATE events SET deleted=1, body=''")
        found = read(world, todo)
        self.assertNotIn('text', found['steps']['seen'][0])
        self.assertIn(('evidence.text', 'redacted'), {(g['what'], g['kind']) for g in found['gaps']})

    def test_a_message_that_is_gone_without_a_receipt_is_unknown_not_guessed(self):
        world, todo = self.case(fx.nothing_proposed)
        world.sql('DELETE FROM events')
        found = read(world, todo)
        self.assertEqual([(g['what'], g['kind']) for g in found['gaps'] if g['step'] == 'seen'], [('evidence.message', 'unknown')])

    def test_the_to_do_is_found_by_its_id_or_a_unique_start_of_it(self):
        world, todo = self.case(fx.dismissal)
        self.assertEqual(read(world, todo[:6])['todo'], todo)
        for other in ('', 'zz', todo[:3], 'nope-not-here'):
            with self.subTest(other), self.assertRaises(experience.NotFound):
                read(world, other)


class Coverage(Case):
    """The baseline: how many of each kind of gap, in numbers only."""

    def test_the_summary_counts_gaps_by_kind_and_carries_no_text(self):
        world, todo = self.case(fx.corrected_fact)
        with pinned(world.read_at):
            other = world.todo('second', 'Another to-do', 'Second.', world.arrive(fx.mail('m9', fx.START, 'Another message.')))
        db = experience.connect(world.path)
        with pinned(world.read_at):
            found = experience.coverage(db, None, world.config)
            one = experience.experience(db, todo, None, world.config)
            two = experience.experience(db, other, None, world.config)
            self.assertEqual(experience.coverage(db, None, world.config), found)  # a second run counts the same
            self.assertEqual(experience.coverage(db, None, world.config, limit=1)['todos'], 1)
            self.assertEqual(experience.coverage(db, '2026-10-01', world.config)['todos'], 0)
        db.close()
        self.assertEqual(found['todos'], 2)
        self.assertEqual(list(found['gaps']), list(experience.GAPS))
        for kind in experience.GAPS:
            self.assertEqual(found['gaps'][kind], one['gap_kinds'].get(kind, 0) + two['gap_kinds'].get(kind, 0))
        self.assertEqual(found['todos_with']['redacted'], 1)
        self.assertEqual(sum(found['gaps'].values()), sum(n for kinds in found['pieces'].values() for n in kinds.values()))

        def leaves(value):
            if isinstance(value, dict):
                for k, v in value.items():
                    yield from leaves(v)
            elif isinstance(value, list):
                yield from value
            else:
                yield value
        names = set(experience.GAPS) | set(experience.STEPS) | {t for _, tables, _ in experience.READERS for t in tables}
        for leaf in leaves(found):
            self.assertTrue(leaf is None or isinstance(leaf, int) or leaf in names, leaf)
        for piece in found['pieces']:  # a piece is a code word from the reader, never a to-do's own text
            self.assertRegex(piece, r'^[a-z_]+(\.[a-z_]+)?$')

    def test_every_reader_names_tables_a_store_has(self):
        world, _ = self.case(fx.dismissal)  # the case that has the first pass's table, made on first use
        there = {r[0] for r in world.sql("SELECT name FROM sqlite_master WHERE type='table'")}
        self.assertEqual(len({name for name, _, _ in experience.READERS}), len(experience.READERS))
        for name, tables, _ in experience.READERS:
            self.assertTrue(tables, name)
            self.assertEqual(set(tables) - there, set(), name)


class Cli(Case):
    """`assistant experience <to-do id> [--as-of <time>]` and `assistant experience-coverage`."""

    def run_cli(self, world, *args):
        out = io.StringIO()
        with mock.patch.object(cli, 'load_config', return_value=world.config), contextlib.redirect_stdout(out), pinned(world.read_at):
            cli.main(list(args))
        return out.getvalue()

    def test_the_command_prints_the_chain_and_every_gap_with_its_kind(self):
        world, todo = self.case(fx.proposal_edit_send_reply)
        before = fingerprint(world.path)
        text = self.run_cli(world, 'experience', todo[:8])
        for line in ('Seen', 'Proposed', 'Shown', 'Decided', 'Executed', 'Outcome', 'Learned', 'Not there (9)', '[never recorded]', '[only in OpenClaw]',
                     'sent after the owner edited it', 'Hi Robin,'):
            self.assertIn(line, text)
        self.assertEqual(json.loads(self.run_cli(world, 'experience', todo, '--json'))['todo'], todo)
        then = self.run_cli(world, 'experience', todo, '--as-of', '2026-10-05T08:35:00+00:00')
        self.assertIn('As of 2026-10-05T08:35:00+00:00', then)
        self.assertNotIn('valid until Friday', then)
        self.assertEqual(fingerprint(world.path), before)

    def test_coverage_prints_numbers_and_an_unknown_to_do_is_an_error(self):
        world, todo = self.case(fx.corrected_fact)
        text = self.run_cli(world, 'experience-coverage')
        self.assertIn('1 to-do', text)
        self.assertIn('redacted', text)
        self.assertNotIn('Tuesday', text)
        self.assertEqual(json.loads(self.run_cli(world, 'experience-coverage', '--json'))['todos'], 1)
        with self.assertRaises(SystemExit) as stopped:
            self.run_cli(world, 'experience', 'nope-not-here')
        self.assertIn('No to-do', str(stopped.exception))
        with self.assertRaises(SystemExit):
            self.run_cli(world, 'experience', todo, '--as-of', 'last week')


if __name__ == '__main__':
    unittest.main()
