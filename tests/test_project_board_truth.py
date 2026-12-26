"""Board truth on stored signals: one set of evidence for the board, the Graph, Ask, and its review."""
import datetime as dt
import unittest
from unittest.mock import patch

from machine.ai import records as ai_records
from machine.graph import core as graph
from machine.projects import duplicates as project_duplicates
from machine.shared_graph import core as shared_graph
from machine.projects import next as project_next
import test_graph
from machine import timeutil
from machine.app import ask_memory
from machine.store.review import REVIEW_SESSION_PREFIX
from pinned import pinned


WHEN = '2026-10-16T12:00:00+00:00'


class BoardTruth(unittest.TestCase):
    STAGES = test_graph.Boards.STAGES
    def setUp(self):
        test_graph.Boards.setUp(self)

    add, build, mails = test_graph.Boards.add, test_graph.Boards.build, test_graph.Boards.mails

    def event(self, stamp, kind='calendar.event', key='occurrence', **meta):
        self.add({'account_id': 'work', 'source_id': key, 'kind': kind, 'occurred_at': stamp, 'title': 'Project call',
                  'body': 'The test record', 'deleted': False, 'metadata': {'attendees': [{'email': 'ann@partner.example'}], **meta}})
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (key,)).fetchone()[0]

    def place(self, db, event, name='Sample trial', **kw):
        return graph.set_stage(db, name, 'Contacted', 'review', WHEN, board='Listings',
                               reason='Discussed a trial', event_id=event, **kw)['node_id']

    def tile(self, db, node, now=WHEN):
        return next(t for b in graph.boards(db, now) for t in b['projects'] if t['id'] == node)

    def test_readers_use_the_booked_call_until_it_ends_or_is_canceled(self):
        old, _, _ = self.mails()
        start = '2026-10-20T23:30:00+00:00'
        end = '2026-10-21T00:15:00+00:00'
        event = self.event(start, end_at=end, created='2026-10-15T11:00:00+00:00')
        self.event('2026-10-17T12:00:00+00:00', key='unrelated', created='2026-10-16T10:00:00+00:00')
        with self.store.connect() as db:
            node = self.place(db, old, next_step='Await call booking')
            graph.label(db, [event], 'Sample trial', 'review', WHEN)
        self.build()
        with self.store.connect() as db, patch.object(timeutil, 'LOCAL_TZ', dt.timezone(dt.timedelta(hours=2))):
            tile = self.tile(db, node)
            step = tile['next']
            self.assertRegex(step, r'^Call on .*21')
            self.assertEqual(tile['next_event_id'], event)
            self.assertEqual(graph.project_moves(db, node)['next'], step)
            self.assertEqual(graph.page(db, 'projects')['items'][0]['next'], step)
            self.assertIn(step, ask_memory._record(db, {'id': node}, {'accounts': ['work']})[1])
            self.assertNotIn(step, ask_memory._record(db, {'id': node}, {'accounts': ['elsewhere']})[1])
            with patch.object(ai_records, '_evidence', return_value=[{'id': event}]):
                rules = type('Rules', (), {'messages': True, 'text': lambda self, s, *_: s})()
                self.assertEqual(ai_records._project(db, node, rules)['next'], step)
            self.assertIsNone(self.tile(db, node, end)['next'])
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (event,))
            self.assertEqual(self.tile(db, node)['next'], 'Await call booking')
            self.assertNotIn('next_meeting', graph.page(db, 'projects')['items'][0])

    def test_a_call_is_opened_once_and_every_change_of_it_is_followed(self):
        """Each open of Projects opened every sealed calendar event of every project. Held against a read from nothing."""
        old, _, _ = self.mails()
        self.event('2026-10-20T10:00:00+00:00', key='call', created='2026-10-15T11:00:00+00:00')
        with self.store.connect() as db:
            node = self.place(db, old, next_step='Await call booking')
            graph.label(db, [db.execute("SELECT id FROM events WHERE source_id='call'").fetchone()[0]], 'Sample trial', 'review', WHEN)
        self.build()

        def step(fresh=False):
            if fresh:
                project_next._MEETINGS.clear()
            with self.store.connect() as db, patch.object(project_next, '_meeting', wraps=project_next._meeting) as opened:
                return self.tile(db, node)['next'], opened.call_count
        first, _ = step(fresh=True)
        self.assertRegex(first, '^Call on ')
        self.assertEqual(step(), (first, 0))
        for stamp, meta in (('2026-10-22T10:00:00+00:00', {}), ('2026-10-22T10:00:00+00:00', {'status': 'cancelled'}),
                            ('2026-10-22T10:00:00+00:00', {'attendees': []}), ('2026-10-20T10:00:00+00:00', {})):
            self.event(stamp, key='call', created='2026-10-15T11:00:00+00:00', **meta)
            now, opened = step()
            self.assertEqual((opened, now), (1, step(fresh=True)[0]), meta)
        self.assertEqual(now, first)

    def test_a_drag_keeps_stage_and_older_messages_cannot_overwrite_newer_steps(self):
        old, mid, _ = self.mails()
        with self.store.connect() as db:
            node = self.place(db, old, next_step='Await booking')
            graph.set_stage(db, node, 'Live', 'owner', WHEN)
            kept = graph.set_stage(db, node, 'Agreed', 'review', WHEN, reason='They replied', event_id=mid, next_step='Send trial terms')
            self.assertIn('kept', kept)
            graph.set_stage(db, node, 'Agreed', 'review', WHEN, reason='An old ask', event_id=old, next_step='Await booking')
            p = graph.project_row(db, node)
            self.assertEqual((p['stage'], p['next_step'], p['next_step_event_id']), ('Live', 'Send trial terms', mid))

    def test_held_first_in_the_existing_review_and_requires_an_answer(self):
        old, mid, _ = self.mails()
        held = self.event('2026-10-15T09:00:00+00:00', end_at='2026-10-15T10:00:00+00:00')
        with self.store.connect() as db:
            other = self.place(db, old, 'First created', next_step='Send outline')
            node = self.place(db, mid, 'Trial with a meeting', next_step='Await booking')
            graph.label(db, [mid], 'First created', 'review', WHEN)
            graph.label(db, [held], 'Trial with a meeting', 'review', WHEN)
            jobs = project_next.claim(db, 'run', WHEN)
            self.assertEqual([j['project'] for j in jobs], [node, other])
            self.assertIn(held, jobs[0]['event_ids'])
            self.assertIsNone(self.tile(db, node)['next'])
        with self.assertRaisesRegex(ValueError, 'Next steps to check'), self.store.connect() as db:
            project_next.answer(db, 'run', None, WHEN)
        with self.store.connect() as db:
            project_next.answer(db, 'run', [{'project': node, 'next': 'Share pilot scope', 'why': 'Trial call held'},
                                            {'project': other, 'stands': True, 'why': 'Outline still open'}], WHEN)
            self.assertEqual(self.tile(db, node)['next'], 'Share pilot scope')
            self.assertEqual(graph.project_row(db, node)['stage'], 'Contacted')
            self.assertEqual(project_next.pending(db, WHEN), [])

    def test_three_unanswered_checks_stop_until_new_evidence(self):
        old, mid, later = self.mails()
        with self.store.connect() as db:
            node = self.place(db, old)
            graph.label(db, [mid], 'Sample trial', 'review', WHEN)
            for n in range(3):
                self.assertEqual(len(project_next.claim(db, f'run-{n}', WHEN)), 1)
            self.assertEqual(project_next.pending(db, WHEN), [])
            graph.label(db, [later], 'Sample trial', 'review', WHEN)
            self.assertEqual(project_next.claim(db, 'new', WHEN)[0]['project'], node)

    @pinned(WHEN)
    def test_an_existing_service_review_can_claim_and_save_a_step_with_no_new_signals(self):
        old, _, _ = self.mails()
        held = self.event('2026-10-15T09:00:00+00:00', end_at='2026-10-15T10:00:00+00:00')
        run = 'd' * 32
        session = REVIEW_SESSION_PREFIX + run
        with self.store.connect() as db:
            node = self.place(db, old, next_step='Await booking')
            graph.label(db, [held], node, 'review', WHEN)
            db.execute('UPDATE events SET analyzed_version=version')
            project_next.claim(db, run, WHEN)
        batch = self.store.begin_analysis(['work'], owner_session=session)
        self.assertEqual(batch['events'], [])
        aid = batch['analysis_id']
        self.assertTrue(aid)
        with self.assertRaisesRegex(ValueError, 'Next steps to check'):
            self.store.finish_analysis(aid, owner_session=session)
        self.store.finish_analysis(aid, owner_session=session,
                                   next_steps=[{'project': node, 'next': 'Send recap', 'why': 'Call held'}])
        with self.store.connect() as db:
            self.assertEqual(self.tile(db, node)['next'], 'Send recap')
            self.assertEqual(project_next.claimed(db, run, WHEN), [])

    def test_same_people_and_inferred_org_work_at_creation(self):
        old, reply, _ = self.mails()
        self.build()
        with self.store.connect() as db:
            node = self.place(db, old)
            self.assertEqual(graph.project_row(db, node)['org'], 'partner.example')
            with self.assertRaisesRegex(ValueError, f'Sample trial.*{node}'):
                self.place(db, reply, 'Different words')
            self.assertEqual(graph.label(db, [reply], node, 'review', WHEN), int(node[8:]))

    def test_calendar_and_its_notes_identify_the_same_deal_without_an_org(self):
        event = self.event('2026-10-15T09:00:00+00:00', end_at='2026-10-15T10:00:00+00:00')
        notes = self.event('2026-10-15T09:00:00+00:00', 'zoom.summary', 'summary', calendar_event_id='occurrence')
        with self.store.connect() as db:
            first = self.place(db, event)
            with self.assertRaisesRegex(ValueError, f'Sample trial.*{first}'):
                self.place(db, notes, 'Another label')
            self.assertEqual(db.execute("SELECT count(*) FROM projects").fetchone()[0], 1)
            second = self.place(db, notes, 'Separate purchase', separate=True, separate_reason='Different contract')
            self.assertNotEqual(first, second)
            self.assertFalse(self.tile(db, second).get('same'))

    def test_merge_keeps_owner_stage_newer_step_todo_evidence_and_undo(self):
        old, mid, later = self.mails()
        with self.store.connect() as db:
            left = self.place(db, old, 'First', next_step='Await booking', org='paper.example')
            right = self.place(db, mid, 'Second', next_step='Share the link')
            graph.set_stage(db, right, 'Live', 'review', WHEN, reason='It opened', event_id=mid)
            db.execute('UPDATE projects SET org=? WHERE id=?', ('paper.example', int(right[8:])))
            graph.set_stage(db, left, 'Agreed', 'owner', WHEN)
            graph.label(db, [later], 'First', 'review', WHEN)
            self.assertEqual(sum(bool(t.get('same')) for t in graph.boards(db, WHEN)[0]['projects']), 1)
        card = self.store.suggest('individual-item', 'Check the link', 'One review.', [old], project='First')['id']
        with self.store.connect() as db:
            project_duplicates.decide(db, left, right, False, WHEN)
            self.assertFalse(self.tile(db, right).get('same'))
            shared_graph.ensure(db)
            shared_graph.keep_private(db, left)
            merged = project_duplicates.decide(db, left, right, True, WHEN)
            kept = lambda: {r[0] for r in db.execute('SELECT node_id FROM share_private')}  # noqa: E731
            self.assertEqual(kept(), {left, right})  # what was kept from the team stays kept in the one that stays
            item = self.tile(db, right)
            self.assertEqual((item['stage'], item['next'], item['todos']), ('Agreed', 'Share the link', 1))
            self.assertEqual(len(graph.boards(db, WHEN)[0]['projects']), 1)
            self.assertEqual({e['id'] for e in graph.project_events(db, int(right[8:]), 20)}, {old, mid, later})
            self.assertGreaterEqual(len(graph.project_moves(db, right)['moves']), 3)
            project_duplicates.undo(db, merged['undo'], WHEN)
            self.assertEqual(kept(), {left})
            self.assertEqual(self.tile(db, left)['todos'], 1)
            self.assertEqual(self.tile(db, right)['stage'], 'Live')
            self.assertEqual(db.execute('SELECT project FROM suggestions WHERE id=?', (card,)).fetchone()[0], 'First')

    def test_no_reply_uses_the_last_contact_in_both_directions(self):
        old, reply, _ = self.mails()
        future = '2026-11-16T12:00:00+00:00'
        with self.store.connect() as db:
            node = self.place(db, old)
            self.assertIn(node, graph.waiting_ids(db, future))
            graph.set_stage(db, node, 'Agreed', 'review', WHEN, reason='They replied', event_id=reply)
            self.assertIsNone(self.tile(db, node, future)['no_reply_days'])
            self.assertNotIn(node, graph.waiting_ids(db, future))
