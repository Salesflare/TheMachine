"""Zoom fixture tests: every HTTP request is faked, nothing reaches Zoom or a broker. Only GETs go to Zoom; the sign-in
goes to the broker only, never into a URL, an event or an error."""
import datetime as dt
import email.message
import io
import json
from pathlib import Path
import tempfile
import types
import unittest
import urllib.error
import urllib.parse
import urllib.response
from unittest.mock import patch

from test_connectors import Response
from connectors import zoom
from machine.sources import mail_grants
import machine.main as machine_main
import machine.sources.connectors as machine_sources_connectors
from machine.sources import reading as sources

NOW = '2026-10-23T12:00:00+00:00'
ACCOUNT = {**zoom.SETUP['account'], 'email': 'owner@acme.example'}
UUID = 'aBc/123//xyz=='
SUMMARY = {'meeting_host_id': 'h1', 'meeting_host_email': 'owner@acme.example', 'meeting_uuid': UUID, 'meeting_id': 81234567890,
           'meeting_topic': 'Sprint prep week 1: issues', 'meeting_start_time': '2026-10-23T08:00:00Z',
           'meeting_end_time': '2026-10-23T08:45:00Z', 'summary_created_time': '2026-10-23T08:50:00Z',
           'summary_last_modified_time': '2026-10-23T08:50:00Z', 'summary_doc_url': 'https://docs.zoom.us/doc/abc',
           'summary_overview': 'The team went over the open issues for week 1.',
           'summary_details': [{'label': 'Login bug', 'summary': 'Robin will look at the login bug.'}],
           'next_steps': ['Robin fixes the login bug by Monday.', 'Owner sends the release notes.']}
VTT = 'WEBVTT\n\n1\n00:00:01.000 --> 00:00:03.000\nRobin: I can take the login bug.\n\n2\n00:00:03.000 --> 00:00:05.000\nRobin: By Monday.\n'


class ZoomTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = machine_main.Store(Path(tmp.name) / 'events.sqlite')
        self.config = {'database': str(Path(tmp.name) / 'events.sqlite'), 'zoom_broker': {'url': 'https://cp.example/api/zoom/token'}}
        mail_grants.put(self.config, 'zoom', 'owner@acme.example', 'refresh-1')
        zoom._tokens.clear()
        self.helpers = types.SimpleNamespace(SourceError=sources.SourceError, Skips=machine_sources_connectors.CONNECTOR_HELPERS.Skips, now=lambda: NOW, iso=machine_sources_connectors.CONNECTOR_HELPERS.iso,
                                             credential=lambda config, name: 'app-token' if name == 'zoom-broker' else 1 / 0)
        self.listed = {'summaries': [{'meeting_uuid': UUID, 'summary_last_modified_time': '2026-10-23T08:50:00Z'}], 'next_page_token': ''}
        self.summary, self.transcript, self.list_status, self.instances_status = dict(SUMMARY), True, 200, 200
        self.previous = [{'id': 81234567890, 'start_time': '2026-10-23T08:00:00Z'}]
        self.calls, self.broker_calls, self.scopes, self.notes, self.asked = [], [], None, {}, []
        patch('urllib.request.urlopen', side_effect=self.respond).start()
        patch.object(zoom, 'fetch', side_effect=self.respond, create=True).start()  # a transcript's download
        self.addCleanup(patch.stopall)

    def respond(self, request, timeout):
        url = urllib.parse.urlsplit(request.full_url)
        if url.netloc == 'cp.example':
            self.assertEqual(request.get_method(), 'POST')
            self.assertEqual(request.get_header('Authorization'), 'Bearer app-token')
            sent = json.loads(request.data)
            self.broker_calls.append(sent)
            return Response(json.dumps({'access_token': 'access-' + sent['refresh_token'], 'expires_in': 3600,
                                        'refresh_token': 'refresh-' + str(len(self.broker_calls) + 1),
                                        **({'scopes': self.scopes} if self.scopes is not None else {})}).encode())
        self.assertEqual(request.get_method(), 'GET')  # nothing is ever written to Zoom
        self.assertTrue(url.netloc.endswith('zoom.us'))
        self.assertNotIn('refresh', request.full_url)
        self.assertTrue(request.get_header('Authorization').startswith('Bearer access-'))
        self.calls.append(url.path)
        if url.path == '/v2/meetings/meeting_summaries':
            if self.list_status != 200:
                raise urllib.error.HTTPError(request.full_url, self.list_status, 'no', {}, None)
            return Response(json.dumps(self.listed).encode())
        if url.path == '/v2/users/me':
            return Response(json.dumps({'id': 'h1', 'email': 'owner@acme.example'}).encode())
        if url.path == '/v2/users/me/meetings':
            return Response(json.dumps({'meetings': self.previous}).encode())
        if url.path == '/v2/my_notes/notes':
            meeting = urllib.parse.parse_qs(url.query)['meeting_id'][0]
            return Response(json.dumps({'notes': [n for n, _ in self.notes.get(meeting, [])]}).encode())
        if url.path.startswith('/v2/my_notes/notes/') and url.path.endswith('/content'):
            note = url.path.split('/')[4]
            self.asked.append((note, urllib.parse.parse_qs(url.query)))
            return Response(json.dumps(next(c for ns in self.notes.values() for n, c in ns if n['note_id'] == note)).encode())
        if url.path == '/v2/past_meetings/81234567890':
            return Response(json.dumps({'uuid': UUID, 'start_time': '2026-10-23T08:00:00Z'}).encode())
        if url.path == '/v2/past_meetings/81234567890/instances':
            if self.instances_status != 200:
                raise urllib.error.HTTPError(request.full_url, self.instances_status, 'no', {}, None)
            return Response(json.dumps({'meetings': [{'uuid': UUID, 'start_time': '2026-10-23T08:00:00Z'}]}).encode())
        encoded = urllib.parse.quote(urllib.parse.quote(UUID, safe=''), safe='')  # starts with / or holds //: twice
        if request.full_url == f'https://api.zoom.us/v2/meetings/{encoded}/meeting_summary':
            return Response(json.dumps(self.summary).encode())
        if request.full_url == f'https://api.zoom.us/v2/meetings/{encoded}/transcript':
            if not self.transcript:
                raise urllib.error.HTTPError(request.full_url, 404, 'none', {}, None)
            return Response(json.dumps({'can_download': True, 'download_url': self.transcript if isinstance(self.transcript, str)
                                        else 'https://us02web.zoom.us/rec/download/t1'}).encode())
        if url.path == '/rec/download/t1':
            return Response(VTT.encode())
        raise AssertionError('unexpected request ' + request.full_url)

    def sync(self):
        return zoom.sync(self.store, self.config, ACCOUNT, self.helpers)

    def rows(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT kind,source_id,title,body,metadata,occurred_at,version FROM events ORDER BY kind')]

    def test_more_summaries_than_one_run_reads_are_each_read_once_and_the_window_moves_on(self):
        # The cap was taken before the read ones were left out: past MAX_MEETINGS listed, the ones after it never came
        # and every run listed the same ones again
        many = [f'many-{i}' for i in range(zoom.MAX_MEETINGS + 15)]
        self.listed = {'summaries': [{'meeting_uuid': u, 'summary_last_modified_time': '2026-10-23T08:50:00Z'} for u in many], 'next_page_token': ''}
        read = []

        def respond(request, timeout):
            parts = urllib.parse.urlsplit(request.full_url).path.split('/')
            if len(parts) == 5 and parts[2] == 'meetings' and parts[3].startswith('many-'):
                read.append((parts[3], parts[4]))
                if parts[4] == 'transcript':
                    raise urllib.error.HTTPError(request.full_url, 404, 'none', {}, None)
                return Response(json.dumps({**SUMMARY, 'meeting_uuid': parts[3]}).encode())
            return self.respond(request, timeout)
        patch('urllib.request.urlopen', side_effect=respond).start()
        runs = []
        for _ in range(5):
            runs.append(self.sync())
            if not runs[-1]['more']:
                break
        self.assertEqual([r['more'] for r in runs], [True, False])
        summaries = [u for u, what in read if what == 'meeting_summary']
        self.assertEqual(sorted(summaries), sorted(many))  # each read once
        checkpoint = self.store.checkpoint(ACCOUNT['id'])
        self.assertEqual(checkpoint['since'], NOW)
        self.assertTrue(checkpoint['coverage_complete'])

    def test_listed_summaries_zoom_has_no_summary_for_are_tried_once_per_catch_up(self):
        # Listed, but answered 404 (not ready, or gone): never marked read, so without the catch-up's own list of what
        # it tried the same ones filled every run again and the rest never came
        many = [f'gone-{i}' for i in range(zoom.MAX_MEETINGS + 15)]
        self.listed = {'summaries': [{'meeting_uuid': u, 'summary_last_modified_time': '2026-10-23T08:50:00Z'} for u in many], 'next_page_token': ''}
        tried = []

        def respond(request, timeout):
            parts = urllib.parse.urlsplit(request.full_url).path.split('/')
            if len(parts) == 5 and parts[2] == 'meetings' and parts[3].startswith('gone-'):
                tried.append(parts[3])
                raise urllib.error.HTTPError(request.full_url, 404, 'none', {}, None)
            return self.respond(request, timeout)
        patch('urllib.request.urlopen', side_effect=respond).start()
        runs = []
        for _ in range(5):
            runs.append(self.sync())
            if not runs[-1]['more']:
                break
        self.assertEqual([r['more'] for r in runs], [True, False])
        self.assertEqual(sorted(tried), sorted(many))  # each tried once
        checkpoint = self.store.checkpoint(ACCOUNT['id'])
        self.assertEqual(checkpoint['since'], NOW)
        self.assertEqual(checkpoint['tried'], [])  # the next catch-up tries them again

    def test_a_checkpoint_keeps_its_order_so_the_trim_drops_the_oldest_reads(self):
        keys = sorted((zoom.source_id('summary', f'old-{i}') for i in range(3)), reverse=True)  # oldest first, names falling
        self.store.commit_page(ACCOUNT['id'], {'since': NOW, 'mode': 'incremental', 'seen': dict.fromkeys(keys, 'read')}, [])
        self.assertEqual(list(self.store.checkpoint(ACCOUNT['id'])['seen']), keys)  # saved as it was, not by name
        with patch.object(zoom, 'SEEN_KEEP', 3):
            self.sync()
        self.assertEqual(list(self.store.checkpoint(ACCOUNT['id'])['seen']), keys[1:] + [zoom.source_id('summary', UUID)])

    def test_a_checkpoint_saved_without_a_read_keeps_its_order_too(self):
        keys = sorted((zoom.source_id('summary', f'old-{i}') for i in range(3)), reverse=True)
        self.store.commit_page(ACCOUNT['id'], {'seen': dict.fromkeys(keys, 'read')}, [], record_sync=False)
        self.assertEqual(list(self.store.checkpoint(ACCOUNT['id'])['seen']), keys)

    def test_a_summary_read_again_moves_to_the_newest_end(self):
        key = zoom.source_id('summary', UUID)
        others = [zoom.source_id('summary', f'old-{i}') for i in range(2)]
        self.store.commit_page(ACCOUNT['id'], {'since': NOW, 'mode': 'incremental',
                                              'seen': {key: '2026-10-23T08:00:00Z', **dict.fromkeys(others, 'read')}}, [])
        with patch.object(zoom, 'SEEN_KEEP', 2):  # edited since: read again, and kept by the trim
            self.sync()
        self.assertEqual(list(self.store.checkpoint(ACCOUNT['id'])['seen']), [others[1], key])

    def test_the_sign_in_never_follows_a_download_off_zoom(self):
        # Zoom may answer a transcript's link with a redirect to where the file is kept
        patch.stopall()
        asked = []

        def answer(handler, request):
            url = request.full_url
            asked.append((url, request.get_header('Authorization')))
            to = {'https://us02web.zoom.us/rec/1': 'https://files.zoom.us/1', 'https://files.zoom.us/1': 'https://storage.example/1?signature=x'}.get(url)
            headers = email.message.Message()
            if to:
                headers['Location'] = to
            body = json.dumps({'access_token': 'access-1', 'expires_in': 3600}) if 'cp.example' in url else VTT
            found = urllib.response.addinfourl(io.BytesIO(body.encode()), headers, url, 302 if to else 200)
            found.msg = 'Found'
            return found
        with patch('urllib.request.HTTPSHandler.https_open', answer):
            got = zoom.Source(self.config, ACCOUNT, self.helpers).get('', url='https://us02web.zoom.us/rec/1', raw=True)
        self.assertEqual(got.decode(), VTT)
        self.assertEqual(asked[-3:], [('https://us02web.zoom.us/rec/1', 'Bearer access-1'), ('https://files.zoom.us/1', 'Bearer access-1'),
                                      ('https://storage.example/1?signature=x', None)])

    def test_a_summary_it_cannot_take_is_skipped_and_counted(self):
        self.summary = {k: v for k, v in SUMMARY.items() if k not in ('meeting_start_time', 'summary_start_time')}  # no start
        result = self.sync()
        self.assertEqual((result['events'], result['skipped']), (0, 1))
        self.assertEqual(self.store.checkpoint(ACCOUNT['id'])['skipped_rows'], {'zoom_invalid_summary': 1})
        self.assertEqual(self.sync()['read'], 0)  # passed: not read again on every poll

    def test_a_summary_closed_to_this_sign_in_is_skipped_and_the_window_moves_on(self):
        def respond(request, timeout):
            if request.full_url.endswith('/meeting_summary'):
                raise urllib.error.HTTPError(request.full_url, 403, 'no', {}, None)
            return self.respond(request, timeout)
        with patch('urllib.request.urlopen', side_effect=respond):
            result = self.sync()
        self.assertEqual((result['events'], result['skipped'], result['more']), (0, 1, False))
        state = self.store.checkpoint(ACCOUNT['id'])
        self.assertEqual((state['since'], state['skipped_rows']), (NOW, {'zoom_http_403': 1}))

    def test_a_summary_and_its_transcript_are_stored_once_and_the_rotated_sign_in_kept(self):
        self.assertEqual(self.sync()['events'], 2)
        summary, transcript = self.rows()
        self.assertEqual((summary['kind'], summary['title']), ('zoom.summary', 'Sprint prep week 1: issues'))
        self.assertIn('Next steps\n- Robin fixes the login bug by Monday.\n- Owner sends the release notes.', summary['body'])
        meta = json.loads(summary['metadata'])
        self.assertEqual((meta['meeting_id'], meta['start_at'], meta['source_url']),
                         ('81234567890', '2026-10-23T08:00:00+00:00', 'https://docs.zoom.us/doc/abc'))
        self.assertNotIn(UUID, summary['source_id'] + transcript['source_id'])  # ids are hashes
        self.assertEqual(transcript['body'], 'Robin: I can take the login bug. By Monday.')
        # Zoom rotates the sign-in on each refresh: the new one is kept here, sealed
        self.assertEqual(self.broker_calls, [{'email': 'owner@acme.example', 'refresh_token': 'refresh-1'}])
        self.assertEqual(mail_grants.get(self.config, 'zoom', 'owner@acme.example'), 'refresh-2')
        self.assertNotIn('refresh-2', Path(mail_grants.path(self.config)).read_text())
        # A second run: nothing new, no second read of the summary, no new refresh while the access token is good
        self.calls.clear()
        self.assertEqual(self.sync()['events'], 0)
        self.assertEqual(self.calls, ['/v2/meetings/meeting_summaries'])
        self.assertEqual(len(self.broker_calls), 1)

    def test_an_edited_summary_is_read_again_and_the_newest_steps_win(self):
        self.sync()
        self.listed['summaries'][0]['summary_last_modified_time'] = '2026-10-23T10:00:00Z'
        self.summary.update(summary_last_modified_time='2026-10-23T10:00:00Z',
                            edited_summary={'next_steps': ['Sam fixes the login bug.']})
        self.sync()
        summary = next(r for r in self.rows() if r['kind'] == 'zoom.summary')
        self.assertEqual(summary['version'], 2)
        self.assertEqual(json.loads(summary['metadata'])['next_steps'], ['Sam fixes the login bug.'])

    def test_full_markdown_wins_and_no_transcript_is_fine(self):
        self.summary['summary_content'] = '## Quick recap\nIssues.\n\n## Next steps\n- Robin: the login bug'
        self.transcript = False
        self.assertEqual(self.sync()['events'], 1)
        self.assertEqual(self.rows()[0]['body'], '## Quick recap\nIssues.\n\n## Next steps\n- Robin: the login bug')

    def test_past_meetings_stand_in_when_the_summaries_list_is_closed_to_this_sign_in(self):
        self.list_status = 403
        self.assertEqual(self.sync()['events'], 2)
        self.assertIn('/v2/past_meetings/81234567890/instances', self.calls)
        self.assertEqual(self.store.checkpoint('zoom')['listed_by'], 'past_meetings')
        # Caught up: the collector waits poll_seconds, not the few seconds of a catch-up (it read every 11 s, 2026-10-28)
        self.assertEqual(self.store.checkpoint('zoom')['mode'], 'incremental')

    def test_without_the_instances_list_the_latest_instance_of_each_past_meeting_is_read(self):
        self.list_status, self.instances_status = 403, 400
        self.previous.append({'id': 99, 'type': 2, 'start_time': '2026-09-01T08:00:00Z'})  # a one-off from long before
        self.assertEqual(self.sync()['events'], 2)
        self.assertIn('/v2/past_meetings/81234567890', self.calls)
        self.assertFalse([c for c in self.calls if c.startswith('/v2/past_meetings/99')])

    def test_a_download_link_off_zoom_is_never_followed_with_the_token(self):
        self.transcript = 'https://evil.example/steal'
        with self.assertRaises(sources.SourceError) as caught:
            self.sync()
        self.assertEqual(caught.exception.category, 'zoom_unexpected_host')

    def test_a_refused_sign_in_asks_to_connect_again_without_saying_more(self):
        def refuse(request, timeout):
            raise urllib.error.HTTPError(request.full_url, 401, 'revoked', {}, None)
        with patch('urllib.request.urlopen', side_effect=refuse), self.assertRaises(sources.SourceError) as caught:
            self.sync()
        self.assertEqual(caught.exception.category, 'zoom_signin_expired')
        self.assertNotIn('refresh', repr(caught.exception))
        mail_grants.forget(self.config, 'zoom', 'owner@acme.example')
        zoom._tokens.clear()
        with self.assertRaises(sources.SourceError) as caught:
            self.sync()
        self.assertEqual(caught.exception.category, 'zoom_signin_expired')

    def test_rate_limits_and_errors_are_content_free(self):
        self.list_status = 429
        with self.assertRaises(sources.SourceError) as caught:
            self.sync()
        self.assertEqual((caught.exception.category, caught.exception.status), ('zoom_http', 429))

    def test_check_reads_who_is_signed_in_and_stores_nothing(self):
        self.assertIsNone(zoom.check(self.config, ACCOUNT, self.helpers))
        self.assertEqual(self.rows(), [])
        with self.assertRaises(sources.SourceError) as caught:
            zoom.check(self.config, {**ACCOUNT, 'email': 'someone@else.example'}, self.helpers)
        self.assertIn(caught.exception.category, ('account_identity_mismatch', 'zoom_signin_expired'))

    def test_without_a_broker_it_says_so(self):
        with self.assertRaises(sources.SourceError) as caught:
            zoom.sync(self.store, {'database': self.config['database']}, ACCOUNT, self.helpers)
        self.assertEqual(caught.exception.category, 'zoom_broker_not_configured')

    def test_zoom_is_offered_where_a_hosting_page_signs_it_in(self):
        import onboarding
        found = {s['name']: s for s in onboarding.catalog({'accounts': []})}
        self.assertTrue(found['zoom']['broker'])
        self.assertEqual(onboarding.missing({'credentials': {}}, ACCOUNT), 'zoom_broker url is not set')


class MatonFake:
    """A Maton Zoom connection: GET only, and the Maton key only ever goes to api.maton.ai. Maton does not grant the
    summaries list or past-meeting instances: the latest instance of each past meeting stands in."""
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.config = {'database': str(Path(tmp.name) / 'events.sqlite'), 'credentials': {'maton-zoom': str(Path(tmp.name) / 'maton.env')}}
        Path(self.config['credentials']['maton-zoom']).write_text('MATON_ZOOM_KEY=maton-secret\n')
        self.store = machine_main.Store(Path(self.config['database']))
        self.account = {**ACCOUNT, 'transport': 'maton', 'credential': 'maton-zoom', 'credential_variable': 'MATON_ZOOM_KEY'}
        self.helpers = types.SimpleNamespace(SourceError=sources.SourceError, Skips=machine_sources_connectors.CONNECTOR_HELPERS.Skips, now=lambda: NOW, iso=machine_sources_connectors.CONNECTOR_HELPERS.iso,
                                             credential=lambda config, name: Path(config['credentials'][name]).read_text())
        self.calls = []
        patch('urllib.request.urlopen', side_effect=self.respond).start()
        self.addCleanup(patch.stopall)

    def respond(self, request, timeout):
        url = urllib.parse.urlsplit(request.full_url)
        self.assertEqual((request.get_method(), url.netloc), ('GET', 'api.maton.ai'))
        self.assertEqual(request.get_header('Authorization'), 'Bearer maton-secret')
        self.calls.append(url.path)
        path = url.path.removeprefix('/zoom/v2')
        if path in ('/meetings/meeting_summaries', '/past_meetings/81234567890/instances'):
            raise urllib.error.HTTPError(request.full_url, 400, 'scope', {}, None)
        if path == '/users/me':
            return Response(json.dumps({'id': 'h1', 'email': 'owner@acme.example'}).encode())
        if path == '/users/me/meetings':
            return Response(json.dumps({'meetings': [{'id': 81234567890, 'type': 2, 'start_time': '2026-10-23T08:00:00Z'},
                                                     {'id': 11111111111, 'type': 2, 'start_time': '2026-09-01T07:00:00Z'}]}).encode())
        if path == '/past_meetings/81234567890':
            return Response(json.dumps({'uuid': UUID, 'start_time': '2026-10-23T08:00:00Z'}).encode())
        encoded = urllib.parse.quote(urllib.parse.quote(UUID, safe=''), safe='')
        if path == f'/meetings/{encoded}/meeting_summary':
            return Response(json.dumps(SUMMARY).encode())
        raise AssertionError('unexpected request ' + request.full_url)


class ZoomThroughMaton(MatonFake, unittest.TestCase):
    def test_the_latest_instance_gives_the_summary_and_no_transcript_is_fetched(self):
        result = zoom.sync(self.store, self.config, self.account, self.helpers)
        self.assertEqual(result['events'], 1)
        with self.store.connect() as db:
            kinds = [r['kind'] for r in db.execute('SELECT kind FROM events')]
        self.assertEqual(kinds, ['zoom.summary'])
        self.assertNotIn('/zoom/v2/past_meetings/11111111111/instances', self.calls)  # a one-off from long before: skipped
        self.assertFalse(any('transcript' in c or 'recordings' in c for c in self.calls))

    def test_a_download_link_never_gets_the_maton_key(self):
        source = zoom.Source(self.config, self.account, self.helpers)
        with self.assertRaises(sources.SourceError) as caught:
            source.get('', url='https://us02web.zoom.us/rec/download/t1', raw=True)
        self.assertEqual(caught.exception.category, 'zoom_unexpected_host')
        self.assertEqual(self.calls, [])

    def test_check_reads_who_is_signed_in_without_a_broker(self):
        self.assertIsNone(zoom.check(self.config, self.account, self.helpers))
        self.assertIn('/zoom/v2/users/me', self.calls)


class RecurringAndPersonalRoom(MatonFake, unittest.TestCase):
    """Zoom's previous meetings list holds scheduled one-offs only: a weekly team meeting (recurring, no fixed time) and
    a call in the owner's personal room never show in it. Their latest instances are read too, and the first run that
    lists them looks back as far as a first run, so a summary from before the update still comes in."""
    WEEKLY, ROOM = 82222222222, 3333333333
    LATEST = {WEEKLY: ('weekly-uuid==', '2026-10-20T13:00:00Z'), ROOM: ('room-uuid==', '2026-10-21T09:00:00Z')}

    def setUp(self):
        super().setUp()
        self.pmi, self.scheduled_status = self.ROOM, 200
        self.more_scheduled, self.room_status = [], 200
        self.one_offs, self.weekly_status, self.instances_status, self.limit_all = 0, 200, None, False

    def respond(self, request, timeout):
        url = urllib.parse.urlsplit(request.full_url)
        path, query = url.path.removeprefix('/zoom/v2'), urllib.parse.parse_qs(url.query)
        slow = {'Retry-After': '30'}
        if self.limit_all and path.startswith('/past_meetings/'):  # Zoom slows the whole sign-in down for a while
            self.calls.append('429 ' + path)
            raise urllib.error.HTTPError(request.full_url, 429, 'slow down', slow, None)
        if path == '/users/me/meetings' and query.get('type') == ['previous_meetings'] and self.one_offs:
            return Response(json.dumps({'meetings': [{'id': 87000000000 + i, 'type': 2, 'start_time': '2026-10-22T08:00:00Z'}
                                                     for i in range(self.one_offs)]}).encode())
        if path.startswith('/past_meetings/87'):  # a busy week's one-off meetings, each with a summary
            self.calls.append(url.path)
            if path.endswith('/instances'):
                raise urllib.error.HTTPError(request.full_url, 400, 'scope', {}, None)
            return Response(json.dumps({'uuid': f"o{path.split('/')[2]}==", 'start_time': '2026-10-22T08:00:00Z'}).encode())
        if path.startswith('/meetings/o87'):
            self.calls.append(url.path)
            if getattr(self, 'companion_off', False):  # no AI Companion summary for these meetings
                raise urllib.error.HTTPError(request.full_url, 404, 'no summary', {}, None)
            uuid = urllib.parse.unquote(urllib.parse.unquote(path.split('/')[2]))
            return Response(json.dumps({**SUMMARY, 'meeting_uuid': uuid, 'meeting_topic': 'one-off'}).encode())
        if path == f'/past_meetings/{self.WEEKLY}/instances' and self.instances_status:
            raise urllib.error.HTTPError(request.full_url, self.instances_status, 'slow down', slow, None)
        if path == f'/past_meetings/{self.WEEKLY}' and self.weekly_status != 200:
            self.calls.append(url.path)
            raise urllib.error.HTTPError(request.full_url, self.weekly_status, 'slow down', slow, None)
        if path == '/users/me/meetings' and query.get('type') == ['scheduled']:
            self.calls.append(url.path + '?scheduled')
            if self.scheduled_status != 200:
                raise urllib.error.HTTPError(request.full_url, self.scheduled_status, 'scope', {}, None)
            if self.more_scheduled and query.get('next_page_token') == ['page-2']:
                return Response(json.dumps({'meetings': self.more_scheduled}).encode())
            return Response(json.dumps({**({'next_page_token': 'page-2'} if self.more_scheduled else {}), 'meetings': [
                {'id': self.WEEKLY, 'type': 3, 'topic': 'Team meeting'},  # recurring, no fixed time: no start_time at all
                {'id': 84444444444, 'type': 8, 'start_time': '2026-10-30T09:00:00Z'},  # recurring, next one still to come
                {'id': 85555555555, 'type': 2, 'start_time': '2026-10-30T09:00:00Z'}]}).encode())  # a one-off to come: not read
        if path == '/users/me':
            self.calls.append(url.path)
            return Response(json.dumps({'id': 'h1', 'email': 'owner@acme.example', **({'pmi': self.pmi} if self.pmi else {})}).encode())
        if path.startswith('/past_meetings/') and path.split('/')[2] in {str(self.WEEKLY), str(self.ROOM)}:
            self.calls.append(url.path)
            if path.endswith('/instances'):
                raise urllib.error.HTTPError(request.full_url, 400, 'scope', {}, None)
            uuid, at = self.LATEST[int(path.split('/')[2])]
            return Response(json.dumps({'uuid': uuid, 'start_time': at}).encode())
        if path == '/past_meetings/84444444444' or path == '/past_meetings/84444444444/instances':
            self.calls.append(url.path)
            raise urllib.error.HTTPError(request.full_url, 404, 'none yet', {}, None)
        if path.startswith('/past_meetings/86'):  # more recurring meetings, each with its latest instance
            self.calls.append(url.path)
            if path.endswith('/instances'):
                raise urllib.error.HTTPError(request.full_url, 400, 'scope', {}, None)
            meeting = path.split('/')[2]
            self.LATEST = {**self.LATEST, int(meeting): (f'r{meeting}-uuid==', '2026-10-22T09:00:00Z')}
            return Response(json.dumps({'uuid': f'r{meeting}-uuid==', 'start_time': '2026-10-22T09:00:00Z'}).encode())
        for uuid, at in self.LATEST.values():
            if path == f'/meetings/{zoom.meeting_path(uuid)}/meeting_summary':
                self.calls.append(url.path)
                if uuid == 'room-uuid==' and self.room_status != 200:
                    raise urllib.error.HTTPError(request.full_url, self.room_status, 'slow down', {}, None)
                return Response(json.dumps({**SUMMARY, 'meeting_uuid': uuid, 'meeting_id': 1, 'meeting_topic': uuid.split('-')[0],
                                            'meeting_start_time': at, 'meeting_end_time': at.replace(':00:00Z', ':45:00Z')}).encode())
        return super().respond(request, timeout)

    def stored(self):
        with self.store.connect() as db:
            return sorted(r[0] for r in db.execute("SELECT title FROM events WHERE kind='zoom.summary'"))

    def test_a_recurring_meeting_and_the_personal_room_bring_their_summaries(self):
        result = zoom.sync(self.store, self.config, self.account, self.helpers)
        self.assertEqual(result['events'], 3)
        self.assertEqual(self.stored(), ['Sprint prep week 1: issues', 'room', 'weekly'])
        self.assertNotIn('/zoom/v2/past_meetings/85555555555', self.calls)  # a one-off still to come
        self.assertTrue(self.store.checkpoint(self.account['id'])['rooms_listed'])

    def test_the_first_run_that_lists_them_looks_back_once(self):
        # A Machine that synced before this change: its window starts a day before its last run, after both meetings
        self.store.commit_page(self.account['id'], {'since': NOW, 'mode': 'incremental', 'seen': {}}, [])
        zoom.sync(self.store, self.config, self.account, self.helpers)
        self.assertEqual(self.stored(), ['Sprint prep week 1: issues', 'room', 'weekly'])
        # Next run: the normal window again, so the latest instance of a meeting from before it is not read again
        with self.store.connect() as db:
            db.execute("DELETE FROM events WHERE kind='zoom.summary'")
        self.store.commit_page(self.account['id'], {**self.store.checkpoint(self.account['id']), 'since': NOW, 'seen': {}}, [])
        zoom.sync(self.store, self.config, self.account, self.helpers)
        self.assertEqual(self.stored(), ['Sprint prep week 1: issues'])

    def test_without_the_scheduled_list_or_a_personal_room_the_past_meetings_still_come(self):
        self.scheduled_status, self.pmi = 403, None
        self.assertEqual(zoom.sync(self.store, self.config, self.account, self.helpers)['events'], 1)
        self.assertEqual(self.stored(), ['Sprint prep week 1: issues'])

    def test_a_recurring_meeting_whose_start_is_its_next_one_is_still_read(self):
        # Type 8 lists its next occurrence as its start, after now: its past instance has a summary all the same
        self.more_scheduled = [{'id': 86000000001, 'type': 8, 'start_time': '2026-11-06T09:00:00Z'}]
        zoom.sync(self.store, self.config, self.account, self.helpers)
        self.assertIn('r86000000001', self.stored())

    def test_a_run_that_fails_before_the_end_keeps_the_look_back(self):
        self.store.commit_page(self.account['id'], {'since': NOW, 'mode': 'incremental', 'seen': {}}, [])
        self.room_status = 429
        with self.assertRaises(sources.SourceError):
            zoom.sync(self.store, self.config, self.account, self.helpers)
        self.assertFalse(self.store.checkpoint(self.account['id']).get('rooms_listed'))
        self.room_status = 200
        zoom.sync(self.store, self.config, self.account, self.helpers)
        self.assertEqual(self.stored(), ['Sprint prep week 1: issues', 'room', 'weekly'])
        self.assertTrue(self.store.checkpoint(self.account['id'])['rooms_listed'])

    def test_over_the_cap_the_room_comes_first_and_the_rest_take_turns(self):
        self.more_scheduled = [{'id': 86000000000 + i, 'type': 8, 'start_time': '2026-10-30T09:00:00Z'} for i in range(zoom.MAX_ROOMS + 5)]
        self.store.commit_page(self.account['id'], {'since': NOW, 'mode': 'incremental', 'seen': {}}, [])
        zoom.sync(self.store, self.config, self.account, self.helpers)
        read = lambda: {c.split('/')[-1] for c in self.calls if c.startswith('/zoom/v2/past_meetings/') and not c.endswith('/instances')}
        self.assertIn(str(self.ROOM), read())
        self.assertEqual(len(read()), zoom.MAX_ROOMS)
        self.assertFalse(self.store.checkpoint(self.account['id']).get('rooms_listed'))  # not every one has had a turn yet
        self.calls.clear()
        zoom.sync(self.store, self.config, self.account, self.helpers)
        self.assertIn(str(self.ROOM), read())
        self.assertIn(str(86000000000 + zoom.MAX_ROOMS + 4), read())  # the last one, cut before, gets its turn
        stored = self.stored()
        self.assertEqual(len([s for s in stored if s.startswith('r86')]), zoom.MAX_ROOMS + 5)  # each one's summary, looked back for
        self.assertTrue(self.store.checkpoint(self.account['id'])['rooms_listed'])

    def test_a_busy_week_of_one_offs_never_starves_the_rooms_or_the_other_way_round(self):
        self.one_offs = zoom.MAX_MEETINGS + 10
        self.store.commit_page(self.account['id'], {'since': NOW, 'mode': 'incremental', 'seen': {}}, [])
        zoom.sync(self.store, self.config, self.account, self.helpers)
        self.assertTrue({'room', 'weekly'} <= set(self.stored()))  # the room and the recurring meeting come first
        self.assertFalse(self.store.checkpoint(self.account['id'])['coverage_complete'])  # cut at the cap: the rest next run
        self.assertFalse(self.store.checkpoint(self.account['id']).get('rooms_listed'))
        zoom.sync(self.store, self.config, self.account, self.helpers)  # summaries already read don't count toward the cap
        self.assertTrue(self.store.checkpoint(self.account['id'])['rooms_listed'])
        self.assertTrue(self.store.checkpoint(self.account['id'])['coverage_complete'])
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM events WHERE kind='zoom.summary' AND title='one-off'").fetchone()[0], self.one_offs)

    def test_more_meetings_without_a_summary_than_the_cap_are_each_tried_once_per_catch_up(self):
        # AI Companion off: none of them has a summary. They were never marked read, so the same first MAX_MEETINGS
        # came back cut on every run and the window never moved on.
        self.one_offs, self.companion_off = zoom.MAX_MEETINGS + 10, True
        self.store.commit_page(self.account['id'], {'since': NOW, 'mode': 'incremental', 'seen': {}}, [])
        runs = []
        for _ in range(5):
            runs.append(zoom.sync(self.store, self.config, self.account, self.helpers))
            if not runs[-1]['more']:
                break
        self.assertEqual([r['more'] for r in runs], [True, False])
        tried = [c for c in self.calls if c.startswith('/zoom/v2/meetings/o87')]
        self.assertEqual(len(tried), self.one_offs)
        self.assertEqual(len(set(tried)), self.one_offs)  # each tried once
        checkpoint = self.store.checkpoint(self.account['id'])
        self.assertTrue(checkpoint['coverage_complete'])
        self.assertEqual(checkpoint['tried'], [])  # the next catch-up tries them again, in case a summary came after all

    def at(self, minutes):
        when = (dt.datetime.fromisoformat(NOW) + dt.timedelta(minutes=minutes)).isoformat()
        self.helpers.now = lambda: when
        return when

    def test_a_rate_limit_backs_the_run_off_keeps_what_was_found_and_counts_against_no_meeting(self):
        for where in ('instances', 'latest'):
            with self.subTest(where):
                self.setUp()
                self.store.commit_page(self.account['id'], {'since': NOW, 'mode': 'incremental', 'seen': {}}, [])
                self.instances_status, self.weekly_status = (429, 200) if where == 'instances' else (None, 429)
                with self.assertRaises(sources.SourceError) as raised:
                    zoom.sync(self.store, self.config, self.account, self.helpers)
                self.assertEqual((raised.exception.status, raised.exception.retry_after), (429, 30))  # the collector waits that out
                checkpoint = self.store.checkpoint(self.account['id'])
                self.assertEqual(self.stored(), ['room'])  # the room came before it, and is kept
                self.assertFalse(checkpoint['coverage_complete'])  # not caught up: since and the turn stay
                self.assertEqual(checkpoint['since'], NOW)
                self.assertFalse(checkpoint.get('rooms_listed'))
                self.assertEqual(checkpoint['failing'], {})  # a rate limit is nothing wrong with the meeting
                self.instances_status, self.weekly_status = None, 200
                zoom.sync(self.store, self.config, self.account, self.helpers)
                checkpoint = self.store.checkpoint(self.account['id'])
                self.assertEqual(self.stored(), ['Sprint prep week 1: issues', 'room', 'weekly'])  # the meeting is not lost
                self.assertTrue(checkpoint['rooms_listed'])

    def test_a_minute_long_rate_limit_on_the_whole_sign_in_loses_nothing(self):
        self.store.commit_page(self.account['id'], {'since': NOW, 'mode': 'incremental', 'seen': {}}, [])
        self.limit_all = True
        for second in range(0, 60, 5):  # however often it is tried meanwhile
            self.helpers.now = (lambda v: lambda: v)(self.at(second / 60))
            with self.assertRaises(sources.SourceError):
                zoom.sync(self.store, self.config, self.account, self.helpers)
        self.assertEqual(self.store.checkpoint(self.account['id'])['failing'], {})
        self.limit_all = False
        for minutes in (1, 60, 25 * 60, 49 * 60):
            self.at(minutes)
            zoom.sync(self.store, self.config, self.account, self.helpers)
        self.assertEqual(self.stored(), ['Sprint prep week 1: issues', 'room', 'weekly'])

    def test_a_meeting_zoom_keeps_failing_on_is_passed_goes_last_and_rests_a_day(self):
        self.store.commit_page(self.account['id'], {'since': NOW, 'mode': 'incremental', 'seen': {}}, [])
        self.weekly_status = 500
        weekly = f'/zoom/v2/past_meetings/{self.WEEKLY}'
        for minutes, count in ((0, 1), (0.1, 1), (10, 2), (20, 3)):  # tries closer than ten minutes count once
            self.at(minutes)
            self.calls.clear()
            zoom.sync(self.store, self.config, self.account, self.helpers)
            checkpoint = self.store.checkpoint(self.account['id'])
            self.assertEqual(self.stored(), ['Sprint prep week 1: issues', 'room'])  # the others come in all along
            self.assertEqual(checkpoint['failing'][str(self.WEEKLY)][0], count)
            self.assertTrue(checkpoint['coverage_complete'])  # passed, not waited on
            self.assertFalse(checkpoint.get('rooms_listed'))  # its turn isn't done
            self.assertIn(weekly, self.calls)
            if minutes:  # tried last, after the room and the one-offs
                self.assertEqual([c for c in self.calls if '/past_meetings/' in c][-1], weekly)
        self.at(12 * 60)
        self.calls.clear()
        zoom.sync(self.store, self.config, self.account, self.helpers)
        self.assertNotIn(weekly, self.calls)  # resting
        self.assertFalse(self.store.checkpoint(self.account['id']).get('rooms_listed'))  # a resting meeting isn't read
        self.at(24 * 60 + 21)
        self.calls.clear()
        zoom.sync(self.store, self.config, self.account, self.helpers)
        self.assertIn(weekly, self.calls)  # a day on, it is tried again

    def test_a_meeting_back_from_a_rest_is_read_from_where_its_reading_stopped(self):
        self.LATEST = {**self.LATEST, self.WEEKLY: ('weekly-uuid==', '2026-10-23T11:00:00Z')}  # just before it started failing
        self.store.commit_page(self.account['id'], {'since': NOW, 'mode': 'incremental', 'seen': {}, 'rooms_listed': True}, [])
        self.weekly_status = 500
        for minutes in (0, 10, 20, 12 * 60, 24 * 60):
            self.at(minutes)
            zoom.sync(self.store, self.config, self.account, self.helpers)
        self.weekly_status = 200
        self.at(30 * 60)  # its rest is over; the run's own window now starts after that summary
        zoom.sync(self.store, self.config, self.account, self.helpers)
        self.assertIn('weekly', self.stored())
        self.assertEqual(self.store.checkpoint(self.account['id'])['failing'], {})

    def test_a_meeting_that_fails_again_is_kept_when_the_failures_are_trimmed(self):
        failing = {str(self.WEEKLY): [1, '2026-10-22T12:00:00+00:00', NOW]}
        failing.update({str(90000000000 + i): [1, '2026-10-22T13:00:00+00:00', NOW] for i in range(zoom.FAILING_KEEP)})  # gone since
        failing['10000000000'] = [1, '2026-10-23T11:00:00+00:00', NOW]  # a recent failure, of a meeting not in this run
        self.store.commit_page(self.account['id'], {'since': NOW, 'mode': 'incremental', 'seen': {}, 'failing': failing}, [])
        self.weekly_status = 500
        zoom.sync(self.store, self.config, self.account, self.helpers)
        kept = self.store.checkpoint(self.account['id'])['failing']
        self.assertEqual(len(kept), zoom.FAILING_KEEP)
        self.assertEqual(kept[str(self.WEEKLY)][:2], [2, NOW])  # its newest failure keeps it in
        self.assertIn('10000000000', kept)  # the oldest go, whatever their order in the saved checkpoint

    def test_a_meeting_back_from_failing_is_read_back_thirty_days_at_most(self):
        for days, bootstrap, comes_in in ((20, None, True), (40, None, False), (40, 60, True)):
            with self.subTest(days=days, bootstrap_days=bootstrap):
                self.setUp()
                if bootstrap:
                    self.config['bootstrap_days'] = bootstrap  # a longer first look-back: that far, then
                at = (dt.datetime.fromisoformat(NOW) - dt.timedelta(days=days)).strftime('%Y-%m-%dT%H:%M:%SZ')
                self.LATEST = {**self.LATEST, self.WEEKLY: ('weekly-uuid==', at)}
                failing = {str(self.WEEKLY): [3, '2026-10-21T12:00:00+00:00', '2026-07-01T00:00:00+00:00']}  # failing since July
                self.store.commit_page(self.account['id'], {'since': NOW, 'mode': 'incremental', 'seen': {},
                                                            'rooms_listed': True, 'failing': failing}, [])
                zoom.sync(self.store, self.config, self.account, self.helpers)
                self.assertEqual('weekly' in self.stored(), comes_in)
                self.assertEqual(self.store.checkpoint(self.account['id'])['failing'], {})

    def test_after_a_long_gap_a_meeting_back_from_failing_reads_as_far_back_as_the_others(self):
        ago = lambda days: (dt.datetime.fromisoformat(NOW) - dt.timedelta(days=days))
        at = ago(45).strftime('%Y-%m-%dT%H:%M:%SZ')
        self.LATEST = {self.WEEKLY: ('weekly-uuid==', at), self.ROOM: ('room-uuid==', at)}
        failing = {str(self.WEEKLY): [1, ago(50).isoformat(), ago(50).isoformat()]}
        self.store.commit_page(self.account['id'], {'since': ago(50).isoformat(), 'mode': 'incremental', 'seen': {},
                                                    'rooms_listed': True, 'failing': failing}, [])
        zoom.sync(self.store, self.config, self.account, self.helpers)
        self.assertIn('weekly', self.stored())
        self.assertIn('room', self.stored())

    def test_a_meeting_broken_for_good_stops_holding_up_the_look_back_from_its_third_rest(self):
        for errors, done in ((3, False), (4, False), (5, True)):  # its first, second and third rest
            with self.subTest(errors=errors):
                self.setUp()
                self.store.commit_page(self.account['id'], {'since': NOW, 'mode': 'incremental', 'seen': {},
                                                            'failing': {str(self.WEEKLY): [errors, NOW, NOW]}}, [])
                zoom.sync(self.store, self.config, self.account, self.helpers)
                self.assertEqual(bool(self.store.checkpoint(self.account['id']).get('rooms_listed')), done)
        with self.subTest('fails again into its third rest'):
            self.setUp()
            self.weekly_status = 500
            self.store.commit_page(self.account['id'], {'since': NOW, 'mode': 'incremental', 'seen': {},
                                                        'failing': {str(self.WEEKLY): [4, '2026-10-22T09:00:00+00:00', NOW]}}, [])
            zoom.sync(self.store, self.config, self.account, self.helpers)
            checkpoint = self.store.checkpoint(self.account['id'])
            self.assertEqual(checkpoint['failing'][str(self.WEEKLY)][0], 5)
            self.assertTrue(checkpoint['rooms_listed'])

    def test_a_run_cut_at_the_cap_before_only_resting_meetings_is_caught_up(self):
        self.one_offs = 2
        self.store.commit_page(self.account['id'], {'since': NOW, 'mode': 'incremental', 'seen': {},
                                                    'failing': {str(self.WEEKLY): [3, NOW]}}, [])
        with patch.object(zoom, 'MAX_MEETINGS', 3):  # the room and the two one-offs fill it; only the resting meeting is left
            zoom.sync(self.store, self.config, self.account, self.helpers)
        self.assertTrue(self.store.checkpoint(self.account['id'])['coverage_complete'])


JOINED = '85550001111'  # a meeting on someone else's Zoom account that the owner joined
NOTE = {'note_id': 'note-1', 'note_name': 'Intro call', 'note_link': 'https://docs.zoom.us/doc/note-1',
        'created_time': '2026-10-22T14:01:00Z', 'modified_time': '2026-10-22T14:40:00Z'}
CONTENT = {'note_id': 'note-1', 'note_name': 'Intro call', 'note_url': 'https://docs.zoom.us/doc/note-1',
           'manual_note_content': 'Ask about the pilot price.', 'generated_note_content': '## Quick recap\n\nThey agreed on a pilot.',
           'transcript': {'items': [{'text': 'Shall we start', 'speaker_id': 's1'}, {'text': 'with a pilot?', 'speaker_id': 's1'},
                                    {'text': 'Yes.', 'speaker_id': 's2'}],
                          'speakers': [{'speaker_id': 's1', 'display_name': 'Robin'}, {'speaker_id': 's2', 'display_name': 'Sam'}]}}


class MyNotesTests(unittest.TestCase):
    """The owner's own My Notes, read for their calendar's Zoom meetings: also those someone else hosted, which have no
    meeting summary the owner may read."""
    respond, sync, rows = ZoomTests.respond, ZoomTests.sync, ZoomTests.rows

    def setUp(self):
        ZoomTests.setUp(self)
        self.notes = {JOINED: [(NOTE, CONTENT)],
                      # the same meeting ID used days before (a recurring meeting): not this meeting's note
                      JOINED + '-old': []}
        self.notes[JOINED].append(({**NOTE, 'note_id': 'note-0', 'created_time': '2026-10-15T14:01:00Z'}, {**CONTENT, 'note_id': 'note-0'}))
        meeting = lambda source, start, end, where: {
            'account_id': 'cal', 'source_id': source, 'kind': 'calendar.event', 'occurred_at': start, 'title': 'Intro call',
            'body': 'Join: ' + where, 'metadata': {'end_at': end, 'location': where, 'organizer': {'email': 'host@other.example'},
                                                  'attendees': [{'email': 'owner@acme.example', 'self': True}]}, 'deleted': False}
        self.store.commit_page('cal', {}, [
            meeting('intro', '2026-10-22T14:00:00+00:00', '2026-10-22T14:30:00+00:00', f'https://other.zoom.us/j/{JOINED}'),
            # the meeting the owner hosted: its summary is read, so My Notes is not asked for it
            meeting('sprint', '2026-10-23T08:00:00+00:00', '2026-10-23T08:45:00+00:00', 'https://acme.zoom.us/j/81234567890')])

    def test_without_the_my_notes_scopes_nothing_more_is_asked(self):
        self.scopes = ['user:read:user', 'meeting:read:summary']
        self.sync()
        self.assertFalse([c for c in self.calls if 'my_notes' in c])
        self.assertEqual([r['kind'] for r in self.rows() if 'notes:' in r['source_id']], [])

    def test_the_owners_notes_of_a_meeting_they_joined_become_its_notes_and_transcript(self):
        from machine.meetings import meeting_notes
        self.scopes = ['user:read:user', 'meeting:read:summary', 'my_notes:read:note', 'my_notes:read:content']
        self.sync()
        self.assertEqual([c for c in self.calls if 'my_notes' in c], ['/v2/my_notes/notes', '/v2/my_notes/notes/note-1/content'])
        with self.store.connect() as db:
            intro = db.execute("SELECT id FROM events WHERE source_id='intro'").fetchone()['id']
            found = meeting_notes.read(db, intro)
        self.assertEqual(found['zoom']['notes']['text'], '## Quick recap\n\nThey agreed on a pilot.\n\nAsk about the pilot price.')
        self.assertEqual(found['zoom']['transcript']['text'], 'Robin: Shall we start with a pilot?\nSam: Yes.')
        self.assertEqual(found['zoom']['url'], 'https://docs.zoom.us/doc/note-1')
        meta = json.loads(next(r for r in self.rows() if r['kind'] == 'zoom.summary' and 'pilot' in r['body'])['metadata'])
        self.assertEqual((meta['calendar_event_id'], meta['meeting_id'], meta['host_email']), ('intro', JOINED, 'host@other.example'))
        # the next run reads it again only when Zoom says it was edited
        self.calls.clear()
        self.sync()
        self.assertEqual([c for c in self.calls if 'my_notes' in c], ['/v2/my_notes/notes'])
        self.notes[JOINED][0] = ({**NOTE, 'modified_time': '2026-10-23T09:00:00Z'}, {**CONTENT, 'manual_note_content': 'Pilot price: ask.'})
        self.calls.clear()
        self.sync()
        self.assertEqual([c for c in self.calls if 'my_notes' in c], ['/v2/my_notes/notes', '/v2/my_notes/notes/note-1/content'])
        with self.store.connect() as db:
            self.assertTrue(meeting_notes.read(db, intro)['zoom']['notes']['text'].endswith('Pilot price: ask.'))
        self.assertEqual({str(q) for _, q in self.asked}, {str({'include': ['transcript']})})

    SCOPES = ['user:read:user', 'meeting:read:summary', 'my_notes:read:note', 'my_notes:read:content']

    def meeting(self, source, start, end, room):
        self.store.commit_page('cal', {}, [{
            'account_id': 'cal', 'source_id': source, 'kind': 'calendar.event', 'occurred_at': start, 'title': 'Call ' + source,
            'body': f'Join: https://other.zoom.us/j/{room}', 'deleted': False,
            'metadata': {'end_at': end, 'location': f'https://other.zoom.us/j/{room}', 'organizer': {'email': 'host@other.example'},
                         'attendees': [{'email': 'owner@acme.example', 'self': True}]}}])

    def kept(self):
        return {r['source_id']: json.loads(r['metadata'])['calendar_event_id'] for r in self.rows() if r['kind'] == 'zoom.summary'
                and json.loads(r['metadata']).get('my_notes')}

    def test_with_transcripts_off_my_notes_asks_for_no_transcript_and_keeps_none(self):
        self.scopes, self.config['zoom_transcripts'] = self.SCOPES, False
        self.sync()
        self.assertEqual(self.asked, [('note-1', {})])
        self.assertTrue(self.kept())
        self.assertFalse([r for r in self.rows() if r['kind'] == 'zoom.transcript'])

    def test_back_to_back_meetings_in_one_room_each_get_the_note_made_in_them(self):
        # The next call in the same Zoom room claimed the note made during the one before it
        self.scopes = self.SCOPES
        self.meeting('next', '2026-10-22T14:30:00+00:00', '2026-10-22T15:00:00+00:00', JOINED)
        made = lambda note, at: ({**NOTE, 'note_id': note, 'created_time': at}, {**CONTENT, 'note_id': note})
        self.notes[JOINED] += [made('note-2', '2026-10-22T14:40:00Z'),
                               made('note-3', '2026-10-22T16:00:00Z')]  # after both: not clear whose, so neither's
        self.sync()
        kept = self.kept()
        self.assertEqual((kept[zoom.source_id('notes', 'note-1')], kept[zoom.source_id('notes', 'note-2')]), ('intro', 'next'))
        self.assertNotIn(zoom.source_id('notes', 'note-3'), kept)
        self.assertEqual([c for c in self.calls if c == '/v2/my_notes/notes'], ['/v2/my_notes/notes'])  # the room is listed once

    def test_the_first_look_back_keeps_on_until_every_meeting_had_its_turn(self):
        # The first run asked for the newest meetings only, and the next runs only for the last day's
        self.scopes = self.SCOPES
        rooms = [f'8555100{i:04d}' for i in range(7)]
        for i, room in enumerate(rooms):
            day = f'2026-10-{17 + i // 2:02d}T{9 + i % 2 * 3:02d}'
            self.meeting(f'old-{i}', day + ':00:00+00:00', day + ':30:00+00:00', room)
            self.notes[room] = [({**NOTE, 'note_id': f'old-{i}', 'created_time': day + ':05:00Z'}, {**CONTENT, 'note_id': f'old-{i}'})]
        runs = []
        with patch.object(zoom, 'NOTES_MEETINGS', 3):
            for _ in range(5):
                before = len(self.calls)
                self.sync()
                runs.append(len([c for c in self.calls[before:] if c == '/v2/my_notes/notes']))
        self.assertEqual(runs[:3], [3, 3, 2])
        self.assertEqual({f'old-{i}' for i in range(7)} | {'intro'}, set(self.kept().values()))
        self.assertNotIn('notes_back', self.store.checkpoint(ACCOUNT['id']))


if __name__ == '__main__':
    unittest.main()
