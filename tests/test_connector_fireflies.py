"""Fireflies tests (connectors/fireflies.py): every HTTP answer is a recorded-shape fixture (tests/fixtures/fireflies.json,
made-up data); no live calls. It sends only its three fixed queries to Fireflies' GraphQL API, never a mutation, treats
the key as opaque, asks for a new one on auth_failed, waits as a 429 says, keeps only meetings the owner was in, and
lands each meeting on its Calendar meeting through meeting_notes."""
import copy
import datetime as dt
import io
import json
from pathlib import Path
import tempfile
import types
import unittest
import urllib.error
import urllib.parse
from unittest.mock import Mock, patch

from connectors import fireflies
from test_connectors import Response
import machine.main as machine_main
import machine.sources.connectors as machine_sources_connectors
from machine.sources import reading as sources

FIXTURES = json.loads((Path(__file__).resolve().parent / 'fixtures' / 'fireflies.json').read_text(encoding='utf-8'))
NOW = '2026-11-16T12:00:00+00:00'
ACCOUNT = {**fireflies.SETUP['account'], 'email': 'owner@example.com'}
ID = '01KFIXTUREMEETING01'


def meeting(meeting_id=ID, **extra):
    found = copy.deepcopy(FIXTURES['one']['data']['transcript'])
    return {**found, 'id': meeting_id, **extra}


class FirefliesTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        self.credential = Mock(return_value='test-key')
        self.helpers = types.SimpleNamespace(SourceError=sources.SourceError, Skips=machine_sources_connectors.CONNECTOR_HELPERS.Skips,
                                             now=lambda: NOW, credential=self.credential)
        self.meetings = {ID: meeting()}
        self.pages = None  # [[{id, date}], ...] the listing answers in turn; None: every meeting in self.meetings, 50 a page by skip
        self.errors = {}  # query name -> (HTTP status, fixture name)
        self.requests = []
        patch.object(fireflies, 'GAP', 0).start()
        patch('urllib.request.OpenerDirector.open', side_effect=self.respond).start()
        self.addCleanup(patch.stopall)

    def respond(self, request, timeout):
        self.assertEqual(timeout, 30)
        self.assertEqual(request.get_method(), 'POST')
        self.assertEqual(request.full_url, 'https://api.fireflies.ai/graphql')
        self.assertEqual(request.get_header('Authorization'), 'Bearer ' + self.credential.return_value)
        sent = json.loads(request.data)
        name = next(k for k, q in fireflies.QUERIES.items() if q == sent['query'])  # only the fixed queries
        self.assertNotIn('mutation', sent['query'].lower())
        self.requests.append((name, sent['variables']))
        if name in self.errors:
            status, fixture = self.errors[name]
            raise urllib.error.HTTPError(request.full_url, status, 'error', {'Retry-After': '120'} if status == 429 else {},
                                         io.BytesIO(json.dumps(FIXTURES[fixture]).encode()))
        if name == 'me':
            return Response(json.dumps(FIXTURES['me']).encode())
        if name == 'list':
            if self.pages is not None:
                page = self.pages.pop(0) if self.pages else []
            else:
                listed = [{'id': i, 'date': m['date']} for i, m in self.meetings.items()]
                page = listed[sent['variables']['skip']:sent['variables']['skip'] + sent['variables']['limit']]
            return Response(json.dumps({'data': {'transcripts': page}}).encode())
        found = self.meetings.get(sent['variables']['id'])
        if found is None:
            raise urllib.error.HTTPError(request.full_url, 404, 'error', {}, io.BytesIO(json.dumps(FIXTURES['object_not_found']).encode()))
        return Response(json.dumps({'data': {'transcript': found}}).encode())

    def sync(self, config=None, account=None):
        return fireflies.sync(self.store, config or {}, account or ACCOUNT, self.helpers)

    def rows(self):
        with self.store.connect() as db:
            return {r['kind']: dict(r) for r in db.execute("SELECT * FROM events WHERE account_id='fireflies' AND deleted=0")}

    def reads(self):
        return [v['id'] for name, v in self.requests if name == 'one']

    def test_summary_and_transcript_come_in_for_the_meeting_with_its_event_and_people(self):
        result = self.sync()
        self.assertEqual((result['events'], result['read'], result['more']), (2, 1, False))
        rows = self.rows()
        notes, spoken = rows['fireflies.notes'], rows['fireflies.transcript']
        self.assertEqual(notes['body'], '## Overview\n\nThe team reviewed the quarter. Pricing for next year is still open.\n\n'
                                        '## Action items\n\n**Owner Example**\nSend the pricing by Friday (01:00)\n\n**Dana Client**\nSend the deck (01:08)\n\n'
                                        'Keywords: pricing, quarterly review, deck')
        self.assertEqual(spoken['body'], "Owner Example: I'll send the pricing by Friday.\n"
                                         'Dana Client: Great. And the deck from us. The password: [omitted] is for the room.\nSpeaker: Thanks all.')
        meta = json.loads(notes['metadata'])
        self.assertEqual((meta['calendar_event_id'], meta['calendar_series_id'], meta['meeting_link'], meta['start_at'], meta['host_email'], meta['from_me']),
                         ('fixtureseries01_20261115T090000Z', 'fixtureseries01', 'https://meet.google.com/abc-defg-hij',
                          '2026-11-15T09:00:00+00:00', 'owner@example.com', True))
        self.assertEqual(meta['end_at'][:19], '2026-11-15T09:44:36')
        self.assertEqual([p['email'] for p in meta['attendees']], ['owner@example.com', 'dana@client.example', 'lee@client.example'])
        self.assertEqual(meta['attendees'][1], {'email': 'dana@client.example', 'name': 'Dana Client'})
        self.assertEqual(meta['source_url'], 'https://app.fireflies.ai/view/Quarterly-review::01KFIXTUREMEETING01')
        self.assertEqual(notes['occurred_at'], '2026-11-15T09:00:00+00:00')
        self.assertEqual([n for n, _ in self.requests], ['me', 'list', 'one'])
        self.assertEqual(self.requests[1][1], {'fromDate': '2026-11-09T12:00:00.000Z', 'toDate': '2026-11-16T12:00:00.000Z', 'limit': 50, 'skip': 0})
        self.assertEqual(self.store.checkpoint('fireflies')['owner'], 'owner@example.com')

    def test_a_zoom_link_gives_the_zoom_meeting_id(self):
        self.meetings[ID] = meeting(meeting_link='https://us02web.zoom.us/j/81234567890?pwd=x', cal_id=None, calendar_id=None)
        self.sync()
        meta = json.loads(self.rows()['fireflies.notes']['metadata'])
        self.assertEqual(meta['meeting_id'], '81234567890')
        self.assertNotIn('calendar_event_id', meta)

    def test_a_read_meeting_is_not_read_again_and_the_next_run_overlaps_six_hours(self):
        self.sync()
        self.requests.clear()
        self.helpers.now = lambda: '2026-11-16T12:15:00+00:00'
        self.assertEqual(self.sync()['read'], 0)
        self.assertEqual(self.requests, [('list', {'fromDate': '2026-11-16T06:00:00.000Z', 'toDate': '2026-11-16T12:15:00.000Z', 'limit': 50, 'skip': 0})])

    def test_more_meetings_than_one_run_reads_are_each_read_once_and_the_window_moves_on(self):
        ids = [f'01KFIXTURE{i:09d}' for i in range(fireflies.PAGE * 2 + 7)]
        self.meetings = {i: meeting(i) for i in ids}
        runs = []
        for _ in range(len(ids) // fireflies.MAX_READS + 5):
            runs.append(self.sync())
            if not runs[-1]['more']:
                break
        self.assertFalse(runs[-1]['more'])
        self.assertEqual(sorted(self.reads()), ids)  # each meeting read once
        skips = [v['skip'] for n, v in self.requests if n == 'list']
        self.assertEqual(skips, [0, 50, 100])  # one window, each page once
        checkpoint = self.store.checkpoint('fireflies')
        self.assertIsNone(checkpoint['cycle'])
        self.assertEqual(checkpoint['since'], NOW)

    def test_a_meeting_from_someone_else_is_skipped(self):
        self.meetings[ID] = meeting(organizer_email='someone@client.example', participants=['someone@client.example'],
                                    meeting_attendees=[{'email': 'someone@client.example'}])
        self.assertEqual(self.sync()['events'], 0)
        self.assertEqual(self.rows(), {})

    def test_a_meeting_still_being_summarized_waits_and_holds_the_window_back(self):
        self.meetings[ID] = meeting(summary={'overview': None, 'action_items': None, 'keywords': None}, sentences=[],
                                    meeting_info={'summary_status': 'processing'}, date=1794826800000)  # 11:00 on the 16th
        self.assertEqual(self.sync()['events'], 0)
        state = self.store.checkpoint('fireflies')
        self.assertNotIn('since', state)
        self.assertNotIn(ID, state['seen'])
        self.meetings[ID] = meeting(date=1794826800000)
        self.assertEqual(self.sync()['events'], 2)
        self.assertIn(ID, self.store.checkpoint('fireflies')['seen'])

    def test_a_refused_key_asks_for_a_new_one_and_a_429_waits_as_fireflies_says(self):
        self.errors = {'me': (500, 'auth_failed')}  # Fireflies answers a refused key with 500 and auth_failed
        with self.assertRaises(sources.SourceError) as caught:
            self.sync()
        self.assertEqual((caught.exception.category, caught.exception.status), ('fireflies_key_rejected', 401))
        self.assertFalse(sources.transient(caught.exception))  # the owner's to fix: never retried quietly
        self.assertIn('fireflies_key_rejected', fireflies.SETUP['hints'])
        self.errors = {'me': (429, 'too_many_requests')}
        with self.assertRaises(sources.SourceError) as caught:
            self.sync()
        self.assertEqual((caught.exception.category, caught.exception.status, caught.exception.retry_after), ('fireflies_http', 429, 120))
        self.assertTrue(sources.transient(caught.exception))  # calm: retried after the wait
        self.assertIsNone(self.store.checkpoint('fireflies'))

    def test_offline_and_a_busy_fireflies_are_calm(self):
        with patch('urllib.request.OpenerDirector.open', side_effect=urllib.error.URLError('down')):
            with self.assertRaises(sources.SourceError) as caught:
                self.sync()
        self.assertEqual(caught.exception.category, 'fireflies_network')
        self.assertTrue(sources.transient(caught.exception))
        self.errors = {'me': (502, '_about')}  # a gateway's page, not Fireflies' JSON
        with self.assertRaises(sources.SourceError) as caught:
            self.sync()
        self.assertEqual((caught.exception.category, caught.exception.status), ('fireflies_http', 502))
        self.assertTrue(sources.transient(caught.exception))

    def test_a_meeting_closed_to_this_key_is_skipped_but_a_plan_without_the_api_still_says_so(self):
        for code, skips in (('forbidden', True), ('require_elevated_privilege', True), ('paid_required', False), ('account_cancelled', False)):
            with self.subTest(code=code):
                self.store = machine_main.Store(Path(self.temp.name) / f'{code}.sqlite')
                refused = urllib.error.HTTPError('unused', 403, 'no', {}, io.BytesIO(json.dumps({'errors': [{'code': code}]}).encode()))

                def respond(request, timeout):
                    if json.loads(request.data)['variables'].get('id') == 'CLOSEDFIXTURE001':
                        raise refused
                    return self.respond(request, timeout)
                self.pages = [[{'id': 'CLOSEDFIXTURE001', 'date': 1794733200000}, {'id': ID, 'date': self.meetings[ID]['date']}]]
                with patch('urllib.request.OpenerDirector.open', side_effect=respond):
                    if skips:
                        result = self.sync()
                        self.assertEqual((result['events'], result['skipped'], result['more']), (2, 1, False))
                        self.assertEqual(self.store.checkpoint('fireflies')['since'], NOW)
                    else:
                        with self.assertRaisesRegex(sources.SourceError, '^fireflies_http:HTTP_403$'):
                            self.sync()

    def test_a_meeting_gone_before_it_was_read_is_passed(self):
        self.pages = [[{'id': 'GONEFIXTURE0001', 'date': 1794733200000}]]
        self.assertEqual(self.sync()['events'], 0)
        self.assertIn('GONEFIXTURE0001', self.store.checkpoint('fireflies')['seen'])

    def test_the_key_is_opaque_and_only_fixed_queries_go_out(self):
        for key in ('test-key', 'another-test-key', 'x' * 400):
            self.credential.return_value = key
            fireflies.check({}, {**ACCOUNT}, self.helpers)
        for bad in ('', 'short', 'has a space in it', 'x' * 5000):
            self.credential.return_value = bad
            with self.assertRaises(sources.SourceError) as caught:
                fireflies.check({}, ACCOUNT, self.helpers)
            self.assertEqual(caught.exception.category, 'fireflies_credential_unavailable')
        self.credential.return_value = 'test-key'
        source = fireflies.Source({}, ACCOUNT, self.helpers)
        with self.assertRaises(sources.SourceError) as caught:
            source.ask('mutation { deleteTranscript(id: "x") { id } }')
        self.assertEqual(caught.exception.category, 'fireflies_query_not_allowed')
        self.assertTrue(all('mutation' not in q.lower() for q in fireflies.QUERIES.values()))
        self.assertTrue(any(isinstance(h, fireflies.NoRedirect) for h in source.opener.handlers))

    def test_the_form_asks_only_for_the_key_and_the_card_is_named_by_its_address(self):
        import onboarding
        form = onboarding.web_form({'accounts': []}, 'fireflies')
        self.assertEqual((form['secret'], form['token_url'], form['ask']), ('Fireflies API key', fireflies.KEY_URL, []))
        account = {**ACCOUNT, 'email': ''}
        self.assertIsNone(fireflies.check({}, account, self.helpers))
        self.assertEqual(account['email'], 'owner@example.com')
        self.assertEqual([n for n, _ in self.requests], ['me', 'list'])
        self.assertEqual(self.requests[1][1]['limit'], 1)

    def test_only_fireflies_links_are_kept(self):
        for n, link in enumerate(('https://evil.example/fireflies.ai', 'https://evilfireflies.ai/view/x', 'http://app.fireflies.ai/view/x')):
            with self.subTest(link=link):
                self.store.commit_page('fireflies', {}, [])
                self.meetings = {f'LINKFIXTURE{n:04d}': meeting(f'LINKFIXTURE{n:04d}', transcript_url=link)}
                self.sync()
                with self.store.connect() as db:
                    meta = json.loads(db.execute("SELECT metadata FROM events WHERE kind='fireflies.notes' ORDER BY id DESC").fetchone()[0])
                self.assertNotIn('source_url', meta)

    def test_people_in_the_meeting_link_to_the_graph(self):
        from machine.graph import core as graph
        owner = types.SimpleNamespace(mine=lambda a: a == 'owner@example.com', emails={'owner@example.com'})
        self.sync()
        meta = json.loads(self.rows()['fireflies.notes']['metadata'])
        on_calendar = graph.touches('fireflies.notes', meta, owner, set())
        self.assertEqual([(t[0], t[1], t[3]) for t in on_calendar][:1], [('email:dana@client.example', 'Dana Client', 'seen')])
        alone = graph.touches('fireflies.notes', {**meta, 'calendar_event_id': None}, owner, set())  # a call with no invite
        self.assertEqual(alone[0][3], 'met')

    def test_it_lands_on_its_calendar_meeting_by_event_id_then_meet_link_then_series_never_a_guess(self):
        from machine.meetings import meeting_notes
        from machine.sources.calendar import calendar_event
        cal = {'id': 'cal', 'email': 'owner@example.com', 'service': 'calendar', 'boundary': 'work:Example'}

        def raw(source_id, start, end, **extra):
            return {'id': source_id, 'summary': 'Quarterly review', 'start': {'dateTime': start}, 'end': {'dateTime': end}, 'status': 'confirmed', **extra}
        self.store.commit_page('cal', {}, [calendar_event(cal, raw(*args, **extra), 'UTC') for args, extra in (
            (('fixtureseries01_20261115T090000Z', '2026-11-15T09:00:00Z', '2026-11-15T09:45:00Z'), {'recurringEventId': 'fixtureseries01'}),
            (('fixtureseries01_20261108T090000Z', '2026-11-08T09:00:00Z', '2026-11-08T09:45:00Z'), {'recurringEventId': 'fixtureseries01'}),
            (('other-same-time', '2026-11-15T09:00:00Z', '2026-11-15T09:30:00Z'), {'hangoutLink': 'https://meet.google.com/zzz-zzzz-zzz'}),
            (('meet-only', '2026-11-15T09:05:00Z', '2026-11-15T09:50:00Z'), {'hangoutLink': 'https://meet.google.com/abc-defg-hij'}))])
        self.sync()

        def landed(**meta):
            row = dict(self.rows()['fireflies.notes'])
            row['metadata'] = {**json.loads(row['metadata']), **meta}
            with self.store.connect() as db:
                found = meeting_notes.match(db, row)
            return found and found['source_id']
        self.assertEqual(landed(), 'fixtureseries01_20261115T090000Z')  # the occurrence Fireflies names
        self.assertEqual(landed(calendar_event_id=None, calendar_series_id=None), 'meet-only')  # its Google Meet link, over two at the same time
        self.assertEqual(landed(calendar_event_id=None, meeting_link=None), 'fixtureseries01_20261115T090000Z')  # its series, that day only
        self.assertIsNone(landed(calendar_event_id=None, meeting_link=None, calendar_series_id=None))  # by time: three fit, none is picked

    def test_its_kinds_are_meeting_records_for_promises(self):
        from machine.meetings import meeting_notes
        import machine.kinds as kinds
        from machine.app import promise_checks
        self.assertEqual(meeting_notes.SOURCES['fireflies'], {'notes': 'fireflies.notes', 'transcript': 'fireflies.transcript'})
        for kind in fireflies.KINDS:
            self.assertEqual(kinds.KINDS[kind]['family'], kinds.MEETING)
            self.assertIn(kind, promise_checks.ELSEWHERE_KINDS)


if __name__ == '__main__':
    unittest.main()
