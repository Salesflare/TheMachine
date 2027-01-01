"""Recordings on no meeting in the Calendar (machine/meetings/conversations.py): on the day they began, once, never one that is
on a meeting, never anything that is busy or counted; and Delete, which takes the notes and the transcript and stays done."""
import json
import unittest

import test_wear
from test_wear import NOTES
from machine import actions
from machine.meetings import conversations, meeting_notes


class ConversationsTest(unittest.TestCase):
    setUp = test_wear.WearBackendTest.setUp
    act = test_wear.WearBackendTest.act
    listen_piece = test_wear.WearBackendTest.listen_piece

    def record(self, n, text, start, end):
        self.app.config['wear_listen_all_day'] = True
        if not getattr(self.app, 'notes_model', None):
            self.app.notes_model = lambda config, prompt: NOTES
        return self.listen_piece(f'listen_{n:016d}', text, start, end)

    def day(self, day='2026-12-07', end='2026-12-08', zone='+00:00'):
        return self.app.calendar_conversations(f'{day}T00:00:00{zone}', f'{end}T00:00:00{zone}')

    def originals(self, event_id):
        return self.app.originals('', event_id)[0]

    def test_it_shows_on_its_day_under_its_notes_title_without_the_time(self):
        self.app.config['listen_richer_notes'] = True
        self.app.notes_model = lambda config, prompt: '{"summary": "Talked about a trip.", "title": "Winter trip plans"}'
        self.record(1, 'Chat about a warm place for a trip.', '2026-12-07T12:00:00+00:00', '2026-12-07T12:10:00+00:00')
        talk, = self.day()
        self.assertEqual((talk['title'], talk['start'], talk['end']), ('Winter trip plans', '2026-12-07T12:00:00+00:00', '2026-12-07T12:10:00+00:00'))
        self.assertEqual(self.originals(talk['id'])['source'], meeting_notes.NOTES)
        self.assertEqual((self.day('2026-12-06', '2026-12-07'), self.day('2026-12-08', '2026-12-09')), ([], []))

    def test_over_midnight_it_is_once_on_the_day_it_began_in_the_owners_zone(self):
        self.record(1, 'A late talk.', '2026-12-07T22:55:00+00:00', '2026-12-07T23:20:00+00:00')  # 23:55 to 00:20 in Brussels
        self.assertEqual(len(self.day(zone='+01:00')), 1)
        self.assertEqual(self.day('2026-12-08', '2026-12-09', '+01:00'), [])

    def test_twelve_in_a_day_come_in_order(self):
        for n in range(12):
            self.record(n, f'Talk {n}.', f'2026-12-07T{8 + n:02d}:00:00+00:00', f'2026-12-07T{8 + n:02d}:05:00+00:00')
        starts = [t['start'] for t in self.day()]
        self.assertEqual((len(starts), starts), (12, sorted(starts)))

    def test_one_on_a_meeting_stays_there_and_none_is_ever_an_event(self):
        window = {'from': '2026-12-07T00:00:00+00:00', 'to': '2026-12-08T00:00:00+00:00'}, [], set()
        before = self.app.calendar_window(*window)
        self.record(1, 'Chat on its own.', '2026-12-07T09:00:00+00:00', '2026-12-07T09:10:00+00:00')
        self.assertEqual(self.app.calendar_window(*window), before)  # no meeting, so not busy, counted or next
        with self.store.connect() as db:
            calendar = next(x['id'] for x in self.app.config['accounts'] if x['service'] == 'calendar')
            db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) "
                       "VALUES(?,'c1','calendar.event','2026-12-07T14:00:00+00:00','Design review','',?,'h','2026-12-07T08:00:00+00:00')",
                       (calendar, json.dumps({'end_at': '2026-12-07T15:00:00+00:00', 'status': 'confirmed'})))
        done = self.record(2, 'What was said in the review.', '2026-12-07T14:05:00+00:00', '2026-12-07T14:15:00+00:00')
        self.assertTrue(done['matched'])
        self.assertEqual([t['start'] for t in self.day()], ['2026-12-07T09:00:00+00:00'])
        with self.store.connect() as db:
            kept = db.execute("SELECT id FROM events WHERE kind='meeting.transcript' AND source_id NOT LIKE 'wear:%'").fetchone()['id']
            self.assertIsNone(conversations.halves(db, kept))
        self.assertNotIn('recording', self.originals(kept))  # no Delete here: the meeting's own Remove is for it
        with self.assertRaisesRegex(ValueError, 'not there anymore'):
            self.act('conversation_delete', {'event_id': kept})

    def test_its_notes_open_with_the_transcript_below(self):
        self.record(1, 'We paint the shed on Saturday.', '2026-12-07T12:00:00+00:00', '2026-12-07T12:10:00+00:00')
        notes = self.originals(self.day()[0]['id'])
        self.assertTrue(notes['recording'])
        self.assertIn('We paint the shed on Saturday.', notes['context'])

    def test_delete_takes_both_halves_and_what_it_left_and_stays_done(self):
        said = 'We paint the shed on Saturday.'
        piece = 1, said, '2026-12-07T12:00:00+00:00', '2026-12-07T12:10:00+00:00'
        self.record(*piece)
        talk, = self.day()
        self.assertIn('conversation_delete', actions.OWNER_ACTIONS)
        self.assertIn('conversation_delete', actions.DASHBOARD_ACTIONS)
        with self.assertRaisesRegex(ValueError, 'Only the owner'):
            self.app.action('conversation_delete', {'event_id': talk['id']}, owner_dashboard=False)
        self.assertEqual(len(self.act('conversation_delete', {'event_id': talk['id']})['deleted']), 2)
        self.assertEqual(self.day(), [])
        self.record(*piece)  # the phone asks again after a lost answer
        self.assertEqual(self.day(), [])
        with self.store.connect() as db:
            rows = db.execute("SELECT title,body,deleted FROM events WHERE source_id LIKE 'wear:listen_%'").fetchall()
            self.assertEqual([(r['title'], r['body'], r['deleted']) for r in rows], [('', '', 1)] * 2)
            self.assertEqual(db.execute('SELECT count(*) FROM event_versions WHERE body LIKE ?', (f'%{said}%',)).fetchone()[0], 0)
        with self.assertRaisesRegex(ValueError, 'not there anymore'):
            self.act('conversation_delete', {'event_id': talk['id']})

    def test_notes_still_being_written_never_bring_a_deleted_one_back(self):
        def model(config, prompt):
            if talks := self.day():
                self.act('conversation_delete', {'event_id': talks[0]['id']})
            return NOTES
        self.app.notes_model = model
        self.record(1, 'We paint the shed on Saturday.', '2026-12-07T12:00:00+00:00', '2026-12-07T12:10:00+00:00')
        self.assertEqual(self.day(), [])
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM events WHERE kind='meeting.notes' AND deleted=0").fetchone()[0], 0)

    def test_it_reads_by_the_day_through_an_index(self):
        seen = []
        with self.store.connect() as db:
            db.set_trace_callback(seen.append)
            conversations.listed(db, '2026-12-07T00:00:00+00:00', '2026-12-08T00:00:00+00:00')
            db.set_trace_callback(None)
            plan = ' / '.join(r['detail'] for r in db.execute('EXPLAIN QUERY PLAN ' + next(s for s in seen if 'meeting.transcript' in s)))
        self.assertIn('events_kind_meeting_transcript (occurred_at>? AND occurred_at<?)', plan)
        self.assertRegex(plan, r'SEARCH n .*account_id=\? AND source_id=\?')


if __name__ == '__main__':
    unittest.main()
