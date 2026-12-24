"""Messages search and the palette (api/events with every account), on made-up data. A title typed whole finds its
message even when many others say those words more often in their text, for any kind: a watch recording's notes, an
email. A meeting's notes and transcript are one row that opens the meeting with both, or the notes with the transcript
below when there is no calendar meeting; each such row says what it holds. Zoom, Google Meet, Teams, Granola, a
watch's and notes added to a meeting pair up alike."""
import json
import unittest
import urllib.parse

import test_embeddings as te

emb = te.emb
from machine.meetings import meeting_notes  # noqa: E402
from connectors import notion  # noqa: E402
from machine.web.handler import make_handler  # noqa: E402

START = '2026-11-02T07:58:00+00:00'
WATCH_TITLE = 'Recorded meeting (Nov 02, 08:58)'
NOTES = '## Summary\nThe team asked whether monkeys live north of the equator.\n\n## Action items\n- Read up on it.'
SAID = '[0:00:05] Speaker 1: do monkeys live up north?\n[0:00:20] Speaker 2: some do, I think.'


def at(event, when=START, **meta):
    return {**event, 'occurred_at': when, 'metadata': {'start_at': when, **meta}}


def ask(app, query, words=False):
    """What api/events answers the dashboard's search: (status, rows)."""
    got = []

    handler = make_handler(app)

    class Request:
        events_found = handler.events_found

        def output(self, status, body):
            got.append((status, body))
    url = '/api/events?account=all&q=' + urllib.parse.quote(query) + ('&words=1' if words else '')
    handler.get_api_events(Request(), urllib.parse.urlsplit(url))
    return got[0]


class SearchTitles(unittest.TestCase):
    embed_all, ids = te.Embeddings.embed_all, te.Embeddings.ids

    def setUp(self):
        te.Embeddings.setUp(self)
        # Notes that say "recorded" and "meeting" over and over, titled by their day: the word match ranks them first
        chatter = [te.event(f'n{i}', f'2026-04-{10 + i:02d}', 'Recorded meeting. Meeting recorded. ' * 3 + f'Day {i}.', account='notes',
                            kind='obsidian.note', metadata={}) for i in range(12)]
        mails = [te.event(f'm{i}', f'Re: thread {i}', 'The quarterly planning review moved; quarterly planning review notes and the '
                          'quarterly planning review agenda follow. ' * 2, account='work') for i in range(12)]
        self.store.commit_page('notes', {}, chatter)
        self.store.commit_page('work', {}, [*mails, te.event('qpr', 'Quarterly planning review', 'See you all there at ten.', account='work')])
        watch = {'account_id': 'cal', 'title': WATCH_TITLE, 'deleted': False}
        self.store.commit_page('cal', {}, [
            at({**watch, 'source_id': 'wear:sess_a:transcript', 'kind': 'meeting.transcript', 'body': SAID}, field='transcript', via='wear'),
            at({**watch, 'source_id': 'wear:sess_a:notes', 'kind': 'meeting.notes', 'body': NOTES}, field='notes', via='wear'),
            at({'account_id': 'cal', 'source_id': 'sync', 'kind': 'calendar.event', 'title': 'Weekly sync', 'body': '', 'deleted': False},
               '2026-11-03T09:00:00+00:00', end_at='2026-11-03T09:30:00+00:00')])
        self.store.commit_page('zoom', {}, [
            at({'account_id': 'zoom', 'source_id': 'summary:abc', 'kind': 'zoom.summary', 'title': 'Weekly sync', 'deleted': False,
                'body': 'The sync covered the lighthouse rota.'}, '2026-11-03T09:01:00+00:00', end_at='2026-11-03T09:29:00+00:00'),
            at({'account_id': 'zoom', 'source_id': 'transcript:abc', 'kind': 'zoom.transcript', 'title': 'Weekly sync', 'deleted': False,
                'body': 'Speaker 1: who has the lighthouse rota this week?'}, '2026-11-03T09:01:00+00:00', end_at='2026-11-03T09:29:00+00:00'),
            at({'account_id': 'zoom', 'source_id': 'transcript:lone', 'kind': 'zoom.transcript', 'title': 'Ad hoc call', 'deleted': False,
                'body': 'Speaker 1: the lighthouse keys are at reception.'}, '2026-11-20T15:00:00+00:00')])
        self.app.config = {'accounts': [{'id': a} for a in ('work', 'notes', 'cal', 'zoom')], 'embeddings': te.SETTINGS}
        self.embed_all()

    def row_of(self, rows, account, source):
        return next((r for r in rows if r['id'] == self.ids(account, source)), None)

    def test_a_title_typed_whole_is_in_the_first_rows(self):
        for query, account, source in ((WATCH_TITLE.split(' (')[0].lower(), 'cal', 'wear:sess_a:notes'),
                                       ('quarterly planning review', 'work', 'qpr')):
            with self.subTest(query=query):
                with self.store.connect() as db:  # as it was: the word match alone buries the title under the chatter
                    self.assertNotIn(self.ids(account, source), emb.fts_ids(db, ['work', 'notes', 'cal', 'zoom'], query, 40)[:4])
                for words in (True, False):  # the palette shows the first four of each step
                    status, rows = ask(self.app, query, words)
                    self.assertEqual(status, 200)
                    self.assertIn(self.ids(account, source), [r['id'] for r in rows[:4]], (words, [r['title'] for r in rows[:6]]))

    def test_a_recordings_notes_and_transcript_are_one_row(self):
        status, rows = ask(self.app, 'monkeys')
        self.assertEqual(status, 200)
        mine = [r for r in rows if r['account_id'] == 'cal']
        self.assertEqual(len(mine), 1, [(r['kind'], r['title']) for r in mine])
        self.assertEqual(mine[0]['id'], self.ids('cal', 'wear:sess_a:notes'))  # the notes, the transcript below them when opened
        notes, said = self.ids('cal', 'wear:sess_a:notes'), self.ids('cal', 'wear:sess_a:transcript')
        self.assertEqual(mine[0]['record'], {'notes': notes, 'transcript': said, 'meeting': None, 'open': f'{said},{notes}',
                                             'label': 'Notes and transcript'})

    def test_an_apps_pair_opens_its_calendar_meeting_and_a_lone_transcript_says_so(self):
        status, rows = ask(self.app, 'lighthouse')
        self.assertEqual(status, 200)
        zoom = [r for r in rows if r['account_id'] == 'zoom']
        self.assertEqual(len(zoom), 2, [(r['kind'], r['title']) for r in zoom])
        notes, said, lone, meeting = (self.ids('zoom', 'summary:abc'), self.ids('zoom', 'transcript:abc'), self.ids('zoom', 'transcript:lone'),
                                      self.ids('cal', 'sync'))
        paired = {'notes': notes, 'transcript': said, 'meeting': meeting, 'open': f'{said},{notes}', 'label': 'Notes and transcript'}
        self.assertEqual(self.row_of(zoom, 'zoom', 'summary:abc')['record'], paired)
        self.assertEqual(self.row_of(zoom, 'zoom', 'transcript:lone')['record'], {'notes': None, 'transcript': lone, 'meeting': None, 'open': str(lone), 'label': 'Transcript'})
        # the meeting itself listed too: one row, the meeting's, with what it holds
        status, rows = ask(self.app, 'weekly sync')
        self.assertEqual([(r['kind'], r['record']) for r in rows if r['title'] == 'Weekly sync'], [('calendar.event', paired)])

    def test_every_meeting_app_pairs_its_notes_with_its_transcript(self):
        def key(kind, source_id, **meta):
            return meeting_notes.record_key({'account_id': 'a', 'kind': kind, 'source_id': source_id, 'metadata': json.dumps(meta)})
        pairs = [(('meeting.notes', 'notes:12'), ('meeting.transcript', 'transcript:12')),
                 (('meeting.notes', 'wear:sess_b:notes'), ('meeting.transcript', 'wear:sess_b:transcript')),
                 (('zoom.summary', 'summary:9f'), ('zoom.transcript', 'transcript:9f')),
                 (('teams.notes', 'teams-notes:m1'), ('teams.transcript', 'teams-transcript:m1')),
                 (('granola.notes', 'notes:7e'), ('granola.transcript', 'transcript:7e')),
                 # Notion AI meeting notes: its notes and transcript, keyed by the meeting block as connectors/notion.py writes them
                 *[tuple((kind, notion.event({'id': 'a'}, kind, 'b1' * 16, '2026-12-08T09:00:00+00:00', 'Sync', 'x', {})['source_id'])
                         for kind in ('notion.notes', 'notion.transcript'))]]
        for notes, said in pairs:
            with self.subTest(kind=notes[0]):
                (one, field), (other, other_field) = key(*notes), key(*said)
                self.assertEqual((one, field, other_field), (other, 'notes', 'transcript'))
        meet = [key('google_meet.notes', 'h1', conference='conferenceRecords/c1'), key('google_meet.transcript', 'h2', conference='conferenceRecords/c1')]
        self.assertEqual(meet[0][0], meet[1][0])
        self.assertNotEqual(key('meeting.notes', 'notes:12')[0], key('granola.notes', 'notes:12')[0])  # another app: another recording
        self.assertNotEqual(key('zoom.summary', 'summary:9f')[0], key('zoom.transcript', 'transcript:aa')[0])
        self.assertIsNone(key('gmail.message', 'notes:1'))


if __name__ == '__main__':
    unittest.main()
