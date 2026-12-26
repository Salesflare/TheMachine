"""The experience behind a to-do (machine/export/experience_inspector.py), held to its contract on the fixture corpus
(tests/experience_fixtures.py): every case gives its expected chain and gaps, a cutoff lets nothing later through,
reading writes nothing, and what today's access rules took out stays out. Made-up data only."""
import contextlib
import datetime as dt
import hashlib
import inspect
import io
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import experience_fixtures as fx
import cli
from machine.people import follow_ups
from machine.runs import run_record
from machine.shared_graph import core as shared_graph
import machine.main as machine_main
from machine.export import experience_records
from machine.store import events as event_store
from machine import timeutil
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
        # the delivery outcome stored when it settled (action_outcomes.settled): the payload hashes to the run's revision, no edit
        self.assertEqual((sent['sent'], sent['sent_judged_by']), ('as_written', 'rule:hash_and_no_edit'))
        # A job from before outcomes were kept: worked out from the rows. When the owner had edited an earlier draft,
        # it is not provable either way, so it says so
        world.sql("DELETE FROM outcome_links")
        world.sql("DELETE FROM outcomes")
        self.assertEqual(read(world, todo)['steps']['executed'][0]['sent'], 'as_written')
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
        self.assertEqual([i['what'] for i in found['steps']['proposed']], ['todo', 'proposal.revision', 'run', 'proposal.revision', 'draft'])
        # Its text is known today only from the edit that replaced it, and that edit is later: so then, it is a gap
        self.assertNotIn('text', found['steps']['proposed'][-1])
        self.assertNotIn('The quote is attached', text)
        self.assertIn(('proposed', 'draft.text', 'overwritten'), {(g['step'], g['what'], g['kind']) for g in found['gaps']})
        self.assertEqual(found['steps']['proposed'][-1]['states']['shown'], {'at': '2026-10-05T08:30:00+00:00'})
        self.assertEqual(found['steps']['executed'], [])
        self.assertEqual(found['status'], {'value': 'prepared', 'state': 'recorded'})
        # the to-do's row was rewritten since: what it read then comes from the proposal log, the run's revision
        todo_then, revision = found['steps']['proposed'][0], found['steps']['proposed'][3]
        self.assertEqual((todo_then['revision'], todo_then['text']), (revision['revision'], revision['text']))
        self.assertEqual(revision['made_by'], 'preparation')
        self.assertNotIn(('proposed', 'todo.text', 'overwritten'), {(g['step'], g['what'], g['kind']) for g in found['gaps']})

    def test_a_job_reads_as_its_kept_states_then_and_never_its_later_value(self):
        world, todo = self.case(fx.proposal_edit_send_reply)
        found = read(world, todo, '2026-10-05T08:50:30+00:00')  # approved, the outbox job made, not gone out yet
        job, = found['steps']['executed']
        self.assertEqual((job['status'], [p['state'] for p in job['passed']]), ('queued', ['queued']))  # action_states, as of then
        self.assertNotIn('receipt', job)
        self.assertNotIn('sent', json.dumps(job))
        self.assertNotIn('action.state', {g['what'] for g in found['gaps']})
        # Without the job's kept states (an older Machine), the row of today is not read back: a gap
        world.sql('DELETE FROM action_states')
        found = read(world, todo, '2026-10-05T08:50:30+00:00')
        job, = found['steps']['executed']
        self.assertNotIn('status', job)
        self.assertIn(('executed', 'action.state', 'overwritten'), {(g['step'], g['what'], g['kind']) for g in found['gaps']})

    def test_a_changed_message_reads_as_it_did_then_and_its_earlier_reading_is_listed_today(self):
        world, todo = self.case(fx.overwritten_evidence)
        then, now = read(world, todo, world.as_of), read(world, todo)
        seen, = then['steps']['seen']
        self.assertEqual((seen['version'], seen['text'], seen['built_from_version']), (1, 'The meeting is at ten.', 1))
        self.assertNotIn(fx.LATER, json.dumps(then))
        self.assertEqual(then['steps']['proposed'][0]['text'], 'Robin moved nothing yet.')  # the revision it read as then
        current, = now['steps']['seen']
        self.assertEqual((current['version'], current['state']), (2, 'recorded'))  # the reading before it is kept, so this one is as written
        self.assertEqual([(x['version'], x['text']) for x in current['earlier']], [(1, 'The meeting is at ten.')])
        self.assertNotIn('evidence.earlier_readings', {g['what'] for g in now['gaps']})

    def test_without_kept_readings_a_changed_message_shows_no_text_as_of_before_the_change(self):
        world, todo = self.case(fx.overwritten_evidence_unkept)
        then, now = read(world, todo, world.as_of), read(world, todo)
        self.assertEqual(then['steps']['seen'], [])
        self.assertNotIn('The meeting is at', json.dumps(then))  # neither the old reading (not kept) nor the new one (later)
        self.assertEqual((now['steps']['seen'][0]['version'], now['steps']['seen'][0]['state']), (2, 'current'))
        self.assertIn(('seen', 'evidence.earlier_readings', 'overwritten'), {(g['step'], g['what'], g['kind']) for g in now['gaps']})

    def test_an_earlier_reading_under_an_exclusion_or_of_a_deleted_message_never_shows(self):
        world, todo = self.case(fx.overwritten_evidence)
        world.config = {'accounts': [{**fx.OWN, 'exclude': [{'text': [r'at ten\.']}]}]}
        found = read(world, todo)  # today's reading is not excluded by that rule; the earlier one is
        current, = found['steps']['seen']
        self.assertEqual(current['earlier'], [{'version': 1, 'seen_at': current['earlier'][0]['seen_at'], 'replaced_at': current['earlier'][0]['replaced_at']}])
        self.assertIn(('seen', 'evidence.earlier_readings', 'redacted'), {(g['step'], g['what'], g['kind']) for g in found['gaps']})
        self.assertNotIn('at ten.', json.dumps(found['steps']['seen']))
        world.config = {'accounts': [dict(fx.OWN)]}
        with pinned(world.read_at):
            world.store.commit_page('own', {}, [world.store.tombstone('own', 'm1')])
        for cutoff in (None, world.as_of, world.read_at):
            with self.subTest(cutoff=cutoff):
                found = read(world, todo, cutoff)
                self.assertNotIn('The meeting is at', json.dumps(found))
                revision = next(i for i in found['steps']['proposed'] if i['what'] == 'proposal.revision')
                self.assertNotIn('text', revision)  # the revision that rested on it lost its words too
                if cutoff:  # and so the to-do as it read then; today's to-do row is the app's own, as the owner sees it
                    self.assertNotIn('Robin moved nothing yet', json.dumps(found))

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


class Records(Case):
    """The newer records fill what the older rows lost: the run record, and outcomes joined with their proof."""

    def gaps(self, found):
        return {(g['step'], g['what'], g['kind']) for g in found['gaps']}

    def test_a_kept_run_names_its_model_and_its_conversation_and_only_what_had_happened_by_then(self):
        world, todo = self.case(fx.run_with_its_own_record)
        found = read(world, todo, detail=True)
        run = next(i for i in found['steps']['proposed'] if i['what'] == 'run')
        self.assertEqual((run['kind'], run['code_version'], run['tries'][0]['model'], run['inputs']), ('preparation', 'v-test', 'model-ran', 1))
        said = {i['what']: i.get('text') for items in found['steps'].values() for i in items if i['store'] == 'run_turns'}
        self.assertEqual(said, {'run.start': 'Look at the to-do and the message it rests on.', 'chat.owner': 'Keep it short, please.',
                                'run.reply': 'The team plan fits five people.'})
        self.assertNotIn('run.start', {i['what']: i.get('text') for i in read(world, todo)['steps']['proposed'] if i.get('text')})  # start text: detail only
        self.assertFalse({'proposal.model_and_prompt', 'proposal.model_exchange'} & {g['what'] for g in found['gaps']})
        then = read(world, todo, '2026-10-05T08:10:30+00:00')  # started, before the owner's word and the reply
        self.assertEqual([i['what'] for i in then['steps']['proposed'] if i['store'] == 'run_turns'], ['run.start'])
        self.assertEqual(then['steps']['decided'], [])
        self.assertNotIn('five people', json.dumps(then))
        self.assertNotIn('status', next(i for i in then['steps']['proposed'] if i['what'] == 'run'))
        # what ran is filled in while the try runs, with no time of its own: a try still running then names no model
        try_then, = next(i for i in then['steps']['proposed'] if i['what'] == 'run')['tries']
        self.assertFalse({'provider', 'model', 'basis'} & set(try_then))
        self.assertNotIn('model-ran', json.dumps(then))

    def test_a_follow_up_that_went_out_reads_how_it_ended(self):
        world, todo = self.case(fx.nothing_proposed)
        with world.store.connect() as db:
            follow_ups.ensure(db)
        first = world.sql("SELECT id FROM events WHERE source_id='m1'")[0][0]
        world.sql("INSERT INTO follow_up_cards(suggestion_id,project_id,n,of_max,channel,after_event,after_at,state,created_at,closed_at) "
                  "VALUES(?,1,1,3,'email',?,?,'sent',?,?)", todo, first, fx.START, fx.START, fx.START)
        step, = [i for i in read(world, todo)['steps']['outcome'] if i['what'] == 'follow_up']
        self.assertEqual((step['state'], step['number'], step['ended_as']), ('recorded', 1, 'sent'))
        world.sql('UPDATE follow_up_cards SET closed_at=NULL')
        step, = [i for i in read(world, todo)['steps']['outcome'] if i['what'] == 'follow_up']
        self.assertNotIn('ended_as', step)  # still open: no end to read

    def test_a_run_whose_message_was_deleted_keeps_the_owners_words_only(self):
        world, todo = self.case(fx.run_with_its_own_record)
        first = world.sql("SELECT id FROM events WHERE source_id='m1'")[0][0]
        with world.store.connect() as db:  # a real deletion: the input rows go and the start loses its text
            run_record.forget_events(db, [first])
        self.assertEqual(world.sql('SELECT count(*) FROM run_inputs')[0][0], 0)
        found = read(world, todo, detail=True)
        self.assertNotIn('team plan fits', json.dumps(found))
        self.assertIn('Keep it short, please.', json.dumps(found))
        self.assertIn(('proposed', 'run.turn', 'redacted'), self.gaps(found))

    def test_a_run_given_a_message_hidden_today_keeps_the_owners_words_only(self):
        world, todo = self.case(fx.run_with_its_own_record)
        world.config = {'accounts': [{**fx.OWN, 'exclude': [{'senders': ['robin@client.example']}]}]}
        found = read(world, todo, detail=True)
        text = json.dumps(found)
        for gone in ('team plan fits', 'message it rests on', 'Which plan fits'):
            self.assertNotIn(gone, text)
        self.assertIn('Keep it short, please.', text)
        self.assertIn(('proposed', 'run.turn', 'redacted'), self.gaps(found))

    def test_a_reply_joined_to_the_send_is_its_result_and_goes_with_the_message(self):
        world, todo = self.case(fx.reply_joined_to_the_send)
        reply = next(i for i in read(world, todo)['steps']['outcome'] if i['what'] == 'reply')
        self.assertEqual((reply['certainty'], reply['judged_by']), ('likely', 'rule:same_thread'))
        self.assertTrue(any(p.startswith('event:') for p in reply['proof']))
        self.assertNotIn('reply', [i['what'] for i in read(world, todo, '2026-10-05T09:00:00+00:00')['steps']['outcome']])
        with pinned(world.read_at):  # the answer is deleted at its source: its link goes, the reply stays a bare fact
            world.store.commit_page('own', {}, [world.store.tombstone('own', 'm2')])
        found = read(world, todo)
        reply = next(i for i in found['steps']['outcome'] if i['what'] == 'reply')
        self.assertFalse(any(p.startswith('event:') for p in reply['proof']))
        self.assertNotIn('signing it today', json.dumps(found))


class Situation(Case):
    """A situation read from a message: across the to-dos of its conversation, and what never became a to-do."""

    def situation(self, world, event_id, as_of=None):
        db = experience.connect(world.path)
        try:
            with pinned(world.read_at):
                return experience.situation(db, event_id, as_of, world.config)
        finally:
            db.close()

    def test_one_conversation_gives_both_to_dos_and_what_made_none_and_nothing_from_another(self):
        world, first = self.case(fx.one_conversation_two_todos)
        found = self.situation(world, first)
        self.assertEqual([m['event'] for m in found['thread']], [first, first + 1, first + 2])
        self.assertEqual([t['steps']['proposed'][0]['title'] for t in found['todos']], ['Send Robin the pilot quote', 'Send Robin the contract'])
        made_none, = found['not_made']
        self.assertEqual((made_none['kind'], made_none['reason']), ('no_todo', 'A thank-you needs no to-do.'))
        self.assertNotIn('Another conversation', json.dumps(found))
        self.assertIn('Made no to-do of', experience.situation_text(found))
        # As of before the second message: one to-do, and nothing weighed yet
        then = self.situation(world, first, '2026-10-05T08:05:00+00:00')
        self.assertEqual(([m['event'] for m in then['thread']], len(then['todos']), then['not_made']), ([first], 1, []))
        self.assertNotIn('contract', json.dumps(then))
        self.assertFalse(self.situation(world, first, '2026-10-01')['existed'])

    def test_a_message_hidden_today_is_not_found_and_takes_the_words_that_rested_on_it(self):
        world, first = self.case(fx.one_conversation_two_todos)
        world.config = {'accounts': [{**fx.OWN, 'exclude': [{'text': ['good weekend']}]}]}
        found = self.situation(world, first)
        self.assertEqual((len(found['thread']), found['not_made']), (2, []))  # what rested on it alone is not read at all
        self.assertNotIn('thank-you', json.dumps(found))
        self.assertNotIn('good weekend', json.dumps(found))
        self.assertIn(('seen', 'evidence.message', 'redacted'), {(g['step'], g['what'], g['kind']) for g in found['gaps']})
        with self.assertRaises(experience.NotFound):
            self.situation(world, first + 2)
        for missing in ('999', 'abc', ''):
            with self.subTest(missing), self.assertRaises(experience.NotFound):
                self.situation(world, missing)

    def test_a_past_read_names_each_message_as_it_read_then(self):
        world, first = self.case(fx.one_conversation_two_todos)
        at = world.sql('SELECT occurred_at FROM events WHERE id=?', first + 1)[0][0]
        with pinned(world.read_at):  # the second message changes after the cutoff: new subject, new sender
            world.arrive(fx.mail('m2', at, f'{fx.LATER} Something else.', sender=f'{fx.LATER} Name <later@client.example>', title=f'{fx.LATER} subject'))
        self.assertIn(fx.LATER, json.dumps(self.situation(world, first)['thread']))
        then = self.situation(world, first, '2026-10-05T08:15:00+00:00')
        second = next(m for m in then['thread'] if m['event'] == first + 1)
        self.assertEqual((second.get('title'), second.get('sender')), ('Quote for the pilot', 'Robin Vale <robin@client.example>'))
        self.assertNotIn(fx.LATER, json.dumps(then))
        # a rule of today that covers the reading of then: its words and sender stay out, the message itself stays listed
        world.config = {'accounts': [{**fx.OWN, 'exclude': [{'text': ['contract too']}]}]}
        then = self.situation(world, first, '2026-10-05T08:15:00+00:00')
        second = next(m for m in then['thread'] if m['event'] == first + 1)
        self.assertFalse({'title', 'sender'} & set(second))
        self.assertNotIn(fx.LATER, json.dumps(then['thread']))

    def test_runs_of_no_to_do_are_capped(self):
        world, first = self.case(fx.one_conversation_two_todos)
        with pinned(world.read_at), world.store.connect() as db:
            run_record.ensure(db)
            for n in range(3):
                run_record.open_run(db, f'run-free-{n}', 'chat', timeutil.now(), code_version='v-test')
                run_record.add_input(db, f'run-free-{n}', 'event', first, timeutil.now(), 1, 'related', first, None)
        with mock.patch.object(experience, 'RUNS_LIMIT', 2):
            found = self.situation(world, first)
        self.assertEqual(len(found['runs']), 2)
        self.assertIn(('proposed', 'situation.runs', 'unknown'), {(g['step'], g['what'], g['kind']) for g in found['gaps']})


class Helpers(Case):
    """The named helpers that read earlier readings and the proposal log are safe for any caller: they apply today's
    rules themselves (deletion, deleted at the source, exclusion, an account that left, a thread kept private) and
    return no words of what the app may not show. No flag turns that off."""

    def readings(self, world, event_id, config=None):
        db = experience.connect(world.path)
        try:
            return event_store.readings(db, [event_id], world.config if config is None else config).get(event_id, [])
        finally:
            db.close()

    def test_today_s_private_rules_load_once_per_call_however_many_messages(self):
        world, first = self.case(fx.one_conversation_two_todos)
        loads = []
        db = experience.connect(world.path)
        db.set_trace_callback(lambda sql: loads.append(sql) if 'FROM share_threads' in sql else None)
        try:
            with world.store.connect() as w:
                shared_graph.ensure(w)
                shared_graph.set_hand(w, first + 3, 'private')  # another conversation, kept private
            ids = [i for i, in world.sql('SELECT id FROM events ORDER BY id')]
            for many in ([first], ids):
                loads.clear()
                found = event_store.readings(db, many, world.config)
                self.assertEqual((len(found), len(loads)), (len(many), 1))
            self.assertTrue(found[first + 3][-1]['withheld'])
            loads.clear()
            check = event_store.message_check(db, world.config)
            for row in db.execute('SELECT * FROM events').fetchall() * 5:
                check(row)
            self.assertEqual(len(loads), 1)
            for todo, in world.sql('SELECT id FROM suggestions'):
                loads.clear()
                experience_records.history(db, todo, world.config)
                self.assertEqual(len(loads), 1)
            loads.clear()
            experience_records.resting_on(db, ids, world.config)
            self.assertEqual(len(loads), 1)
            # a situation: the same loads with one message as with a longer conversation
            counts = []
            for extra in (0, 8):
                with pinned(world.read_at):
                    for n in range(extra):
                        world.arrive(fx.mail(f'more-{n}', world.read_at, f'Follow-up {n}.'))
                loads.clear()
                with pinned(world.read_at):
                    experience.situation(db, first, None, world.config)
                counts.append(len(loads))
            self.assertEqual(counts[0], counts[1])
        finally:
            db.close()

    def revisions(self, world, todo=None, events=None, config=None):
        db = experience.connect(world.path)
        try:
            config = world.config if config is None else config
            return experience_records.history(db, todo, config) if todo else experience_records.resting_on(db, events, config)
        finally:
            db.close()

    def test_no_raw_flag_and_no_table_name_to_go_around_them(self):
        for helper in (event_store.readings, experience_records.history, experience_records.resting_on):
            with self.subTest(helper.__name__):
                params = inspect.signature(helper).parameters
                self.assertIs(params['config'].default, inspect.Parameter.empty)
                self.assertFalse({'raw', 'private', 'all', 'unsafe'} & set(params))
        self.assertFalse(hasattr(event_store, 'VERSIONS'))

    def test_readings_of_a_message_changed_then_excluded_deleted_or_private(self):
        world, todo = self.case(fx.overwritten_evidence)
        first = world.sql("SELECT id FROM events WHERE source_id='m1'")[0][0]
        found = self.readings(world, first)
        self.assertEqual([(x['body'], x['withheld']) for x in found], [('The meeting is at ten.', None), (f'{fx.LATER} The meeting is at two, not ten.', None)])
        # a rule of today on the earlier wording only
        earlier, now = self.readings(world, first, {'accounts': [{**fx.OWN, 'exclude': [{'text': [r'is at ten\.']}]}]})
        self.assertEqual((earlier['body'], earlier['title'], bool(earlier['withheld']), now['withheld']), (None, None, True, None))
        # an account that left, a thread kept private: nothing of it
        for config, private in (({}, False), (None, True)):
            if private:
                with world.store.connect() as db:
                    shared_graph.ensure(db)
                    shared_graph.set_hand(db, first, 'private')
            found = self.readings(world, first, config)
            self.assertTrue(all(x['withheld'] for x in found))
            self.assertNotIn('meeting', json.dumps(found).lower())
        self.assertIn('private', self.readings(world, first)[0]['withheld'])
        # deleted at its source: no reading keeps its text
        with world.store.connect() as db:
            db.execute('DELETE FROM share_threads')
        with pinned(world.read_at):
            world.store.commit_page('own', {}, [world.store.tombstone('own', 'm1')])
        found = self.readings(world, first)
        self.assertNotIn('meeting', json.dumps([{k: x[k] for k in ('body', 'metadata')} for x in found]).lower())
        self.assertTrue(all(x['withheld'] for x in found[:-1]))
        self.assertEqual(self.readings(world, 999999), [])
        self.assertEqual(self.readings(world, 'abc'), [])

    def test_revisions_resting_on_an_excluded_private_or_deleted_message_have_no_words(self):
        world, first = self.case(fx.one_conversation_two_todos)
        contract = world.sql("SELECT id FROM suggestions WHERE title='Send Robin the contract'")[0][0]
        self.assertIn('Send Robin the contract', json.dumps(self.revisions(world, contract)))
        self.assertEqual(self.revisions(world, events=[first + 2])[0]['reason'], 'A thank-you needs no to-do.')
        for config in ({'accounts': [{**fx.OWN, 'exclude': [{'text': ['contract too', 'good weekend']}]}]}, {}):
            with self.subTest(config=config):
                made, = self.revisions(world, contract, config=config)
                weighed, = self.revisions(world, events=[first + 2], config=config)
                for v in (made, weighed):
                    self.assertEqual((v['gap'], v['title'], v['body'], v['reason']), ('redacted', None, None, None))
                    self.assertTrue(v['withheld'])
                self.assertEqual(made['evidence'], [[first + 1, 1]])  # where it stood stays: ids only
        with world.store.connect() as db:
            shared_graph.ensure(db)
            shared_graph.set_hand(db, first + 2, 'private')
        weighed, = self.revisions(world, events=[first + 2])
        self.assertEqual((weighed['reason'], weighed['withheld']), (None, 'It is kept private.'))
        with pinned(world.read_at):
            world.store.commit_page('own', {}, [world.store.tombstone('own', 'm2')])
        made, = self.revisions(world, contract)
        self.assertNotIn('contract', json.dumps({k: made[k] for k in ('title', 'body', 'reason', 'next_action', 'drafts')}).lower())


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
                    for event_id, in world.sql('SELECT id FROM events ORDER BY id'):
                        with contextlib.suppress(experience.NotFound):
                            experience.situation(db, event_id, None, world.config, detail=True)
                            experience.situation(db, event_id, fx.START, world.config)
                self.assertEqual(db.total_changes, 0)
                db.close()
                self.assertEqual(fingerprint(world.path), before)

    def test_a_situation_and_its_command_change_no_byte(self):
        world, first = self.case(fx.one_conversation_two_todos)
        with world.store.connect() as db:
            db.execute('PRAGMA wal_checkpoint(TRUNCATE)')
        before = fingerprint(world.path)
        db = experience.connect(world.path)
        with pinned(world.read_at):
            for as_of in (None, '2026-10-05T08:15:00+00:00'):
                self.assertTrue(experience.situation(db, first, as_of, world.config, detail=True)['todos'])
        self.assertEqual(db.total_changes, 0)
        db.close()
        out = io.StringIO()
        with mock.patch.object(cli, 'load_config', return_value=world.config), contextlib.redirect_stdout(out), pinned(world.read_at):
            cli.main(['experience-situation', str(first)])
            cli.main(['experience-situation', str(first), '--as-of', '2026-10-05T08:15:00+00:00', '--detail'])
        self.assertIn('Made no to-do of', out.getvalue())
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

    def test_a_removed_fact_is_a_gap_without_its_words_and_an_edited_one_shows_its_old_wording_from_the_change_log(self):
        world, todo = self.case(fx.corrected_fact)
        found = read(world, todo)
        fact, reworded = found['steps']['learned']
        self.assertEqual((fact['text'], fact['state'], fact['voice']), ('You keep Tuesday mornings free for deep work.', 'current', 'owner'))
        self.assertEqual((reworded['before'], reworded['after'], reworded['by']),
                         ('You keep Tuesdays free for deep work.', 'You keep Tuesday mornings free for deep work.', 'owner'))
        self.assertNotIn('REMOVED', json.dumps(found))
        self.assertEqual(sorted(g['kind'] for g in found['gaps'] if g['step'] == 'learned'), ['redacted'])
        # As of before the edit, with a change log that starts after then: an unlogged rewording could have come first,
        # so the wording then is not known, and the first logged "before" is not claimed for it
        then = read(world, todo, '2026-10-05T12:00:00+00:00')
        self.assertEqual([(i['what'], i.get('text')) for i in then['steps']['learned']], [('fact', None)])
        self.assertIn(('learned', 'fact.text', 'unknown'), {(g['step'], g['what'], g['kind']) for g in then['gaps']})
        self.assertNotIn('Tuesday', json.dumps(then['steps']['learned']))
        # The log ran by then (a change of another record before it): the fact reads as it did then, without the edit
        world.sql("INSERT INTO changes(at,tbl,node_id,field,old,new,actor,why) VALUES(?,'promises','promise:other','due','a','b','machine','test')", fx.START)
        then = read(world, todo, '2026-10-05T12:00:00+00:00')
        self.assertEqual([(i['what'], i.get('text')) for i in then['steps']['learned']], [('fact', 'You keep Tuesdays free for deep work.')])
        self.assertNotIn('mornings', json.dumps(then))
        # Without the change log (an older Machine), the earlier wording is not claimed
        world.sql('DELETE FROM changes')
        found = read(world, todo)
        self.assertNotIn('Tuesdays free', json.dumps(found))
        self.assertIn(('learned', 'fact.earlier_wording', 'unknown'), {(g['step'], g['what'], g['kind']) for g in found['gaps']})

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
