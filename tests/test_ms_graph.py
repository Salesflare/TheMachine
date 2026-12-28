"""Outlook mail and calendar through Microsoft Graph (machine/sources/ms_graph.py): tokens from a broker or the owner's own app, only
known calls, Gmail-shaped reads for the same sync and cards, sends from an exact-MIME draft, and snooze by folder.
No network: urlopen is replaced by a fake broker, a fake sign-in and a fake Graph. Nothing is ever sent."""
import base64
import collections
import datetime as dt
import io
import json
import tempfile
import threading
import unittest
import urllib.error
import urllib.parse
from pathlib import Path
from unittest import mock

from machine.sources import ms_graph
from machine.fleet import core as fleet
from machine.sending import signatures
import types
import next_actions as n
import onboarding
import test_ux as ux
from seams import patch_everywhere  # noqa: E402
import machine.app.card_actions as machine_app_card_actions
import machine.main as machine_main
import machine.sources.calendar as machine_sources_calendar
import machine.sources.gmail as machine_sources_gmail
import machine.text as machine_text
from machine.sources import reading as sources
import timeutil

BROKER = 'https://cloud.example/api/microsoft/token'
UPLOAD = 'https://outlook.office.com/upload/'
G = 'https://graph.microsoft.com/v1.0'
INBOX, SENT, SNOOZED = 'f-inbox', 'f-sent', 'f-snoozed'
OUTBOX = 'f-outbox'


class Response(io.BytesIO):
    def __enter__(self): return self
    def __exit__(self, *args): self.close()


def mime(subject, sender, to, body, message_id):
    return (f'From: {sender}\r\nTo: {to}\r\nSubject: {subject}\r\nMessage-ID: {message_id}\r\n'
            f'Date: Wed, 21 Oct 2026 08:00:00 +0000\r\nContent-Type: text/plain; charset=iso-8859-1\r\n\r\n{body}\r\n').encode('latin-1')


def http_error(url, status, body=None):
    return urllib.error.HTTPError(url, status, 'no', {}, io.BytesIO(json.dumps(body or {}).encode()))


class FakeGraph:
    """A broker granting `granted`, and a mailbox and calendar answering Graph's calls."""

    def __init__(self):
        self.granted = {'User.Read', 'Mail.Read', 'Calendars.Read'}
        self.calls, self.issued, self.fail = [], 0, {}
        self.broker_fail = None  # (status, headers[, body]) for every token ask
        self.folders = {'inbox': INBOX, 'sentitems': SENT, 'drafts': 'f-drafts', 'outbox': OUTBOX, 'deleteditems': 'f-trash', 'junkemail': 'f-junk'}
        self.snoozed = False
        self.messages = {}
        self.delta = []
        self.sent_html = []
        self.files = {}
        self.uploads = {}
        self.calendars = {}
        self.events = {}  # series masters read by id

    def add(self, mid, folder, received, modified, body=b'', conversation='conv-1', read=True, internet_id='<x@acme.test>'):
        self.messages[mid] = {'id': mid, 'conversationId': conversation, 'internetMessageId': internet_id, 'parentFolderId': folder,
                              'isRead': read, 'isDraft': False, 'receivedDateTime': received, 'lastModifiedDateTime': modified,
                              'bodyPreview': 'preview', 'webLink': 'https://outlook.office365.com/owa/?ItemID=' + mid,
                              'inferenceClassification': 'focused', '_mime': body}
        if folder == SENT:
            self.messages[mid]['sentDateTime'] = received

    def __call__(self, request, timeout=None):
        url, verb = request.full_url, request.get_method()
        self.calls.append((verb, url, request.headers.get('Authorization'), request.data))
        assert not (url.startswith(G) and len(request.data or b'') > 4 * 1024 * 1024), 'Graph refuses a request over 4 MB'
        if url.startswith(UPLOAD):  # a piece of a file: the address carries its own permission, so no token goes along
            assert verb == 'PUT' and not request.headers.get('Authorization'), 'a plain PUT'
            if self.fail.get('PUT'):
                raise http_error(url, self.fail['PUT'])
            draft, name = urllib.parse.unquote(url.removeprefix(UPLOAD)).split('/')
            size, held = self.uploads[url]
            assert request.headers['Content-range'] == f'bytes {len(held)}-{len(held) + len(request.data) - 1}/{size}', 'in order'
            held += request.data
            if len(held) == size:
                self.messages[draft]['_files'].append({'name': name, 'contentBytes': base64.b64encode(held).decode()})
            return Response(b'{}')
        if url == BROKER:
            body = json.loads(request.data)
            if 'scope' not in body:
                return Response(json.dumps({'scopes': sorted(self.granted)}).encode())
            if self.broker_fail:
                raise urllib.error.HTTPError(url, self.broker_fail[0], 'no', self.broker_fail[1],
                                             io.BytesIO(json.dumps(self.broker_fail[2] if len(self.broker_fail) > 2 else {}).encode()))
            if body['scope'] not in self.granted and not ms_graph.ANSWERS[body['scope']] & self.granted:
                raise http_error(url, 403)
            self.issued += 1
            return Response(json.dumps({'access_token': f'access-{self.issued}', 'expires_in': 3600}).encode())
        parts = urllib.parse.urlsplit(url)
        path, query = parts.path.removeprefix('/v1.0'), urllib.parse.parse_qs(parts.query)
        for prefix, status in self.fail.items():
            if verb + ' ' + path == prefix:
                raise http_error(url, status)
        assert request.headers.get('Prefer', '').startswith('IdType="ImmutableId"'), 'every call asks for immutable IDs'
        answer = self.answer(verb, path, query, request.data)
        return Response(answer if isinstance(answer, bytes) else json.dumps(answer).encode())

    def answer(self, verb, path, query, data):
        if path == '/me':
            return {'mail': None, 'userPrincipalName': 'Alex@Acme.test'}
        if path.startswith('/me/mailFolders/') and path.count('/') == 3 and verb == 'GET':
            return {'id': self.folders[path.rsplit('/', 1)[1]]}
        if path == '/me/mailFolders' and verb == 'GET':
            return {'value': [{'id': SNOOZED}] if self.snoozed else []}
        if path == '/me/mailFolders' and verb == 'POST':
            self.snoozed = True
            return {'id': SNOOZED}
        if path == '/me/mailFolders/sentitems/messages' and '$filter' not in query:
            return {'value': [{'uniqueBody': {'contentType': 'html', 'content': h}} for h in self.sent_html]}
        if path.endswith('/attachments') and verb == 'GET':
            return {'value': [{k: v for k, v in f.items() if k != 'data'} for f in self.files.values()]}
        if '/attachments/' in path and path.endswith('/$value'):
            return self.files[urllib.parse.unquote(path.split('/')[5])]['data']
        if path.startswith('/me/calendars/') and path.endswith('/calendarView/delta'):
            answer = self.calendars[urllib.parse.unquote(path.split('/')[3])].pop(0)
            if isinstance(answer, int):
                raise http_error(path, answer)
            return answer
        if path.startswith('/me/calendars/') and path.endswith('/calendarView'):
            return {'value': [], 'note': 'whole'}
        if path == '/me/mailFolders/sentitems/messages':
            wanted = query['$filter'][0].split("'")[1]
            return {'value': [{k: v for k, v in m.items() if k != '_mime'} for m in self.messages.values()
                              if m['parentFolderId'] == SENT and m['internetMessageId'] == wanted]}
        if verb == 'GET' and (path == '/me/messages' or path.startswith('/me/mailFolders/') and path.endswith('/messages')):
            rows = [m for m in self.messages.values()]
            if path != '/me/messages':
                folder = urllib.parse.unquote(path.split('/')[3])
                rows = [m for m in rows if m['parentFolderId'] == self.folders.get(folder, folder)]
            text = query.get('$filter', [''])[0]
            if text.startswith('conversationId'):
                rows = [m for m in rows if m['conversationId'] == text.split("'")[1]]
            elif text.startswith(('lastModifiedDateTime', 'receivedDateTime')):
                def clock(stamp):
                    seconds, _, fraction = stamp.removesuffix('Z').partition('.')
                    return seconds, fraction.ljust(7, '0')
                for clause in text.split(' and '):
                    field, op, stamp = clause.split()
                    ts = clock(stamp)
                    match = {'ge': lambda v: v >= ts, 'gt': lambda v: v > ts, 'eq': lambda v: v == ts, 'lt': lambda v: v < ts}[op]
                    rows = [m for m in rows if match(clock(m[field]))]
                field, direction = query['$orderby'][0].split()
                rows.sort(key=lambda m: clock(m[field]), reverse=direction == 'desc')
            skip = int(query.get('$skip', [0])[0])
            top = int(query.get('$top', [len(rows)])[0])
            fields = set(query.get('$select', [''])[0].split(','))
            values = [{k: v for k, v in m.items() if k != '_mime' and (not fields - {''} or k in fields)}
                      for m in rows[skip:skip + top]]
            page = {'value': values}
            if skip + top < len(rows):
                page['@odata.nextLink'] = G + path + '?' + urllib.parse.urlencode({**query, '$skip': skip + top}, doseq=True)
            return page
        if path == '/me/messages' and verb == 'POST':
            raw = base64.b64decode(data)
            mid = f'draft-{len(self.messages)}'
            internet = next(line.split(':', 1)[1].strip() for line in raw.decode().splitlines() if line.lower().startswith('message-id:'))
            self.add(mid, 'f-drafts', '2026-10-21T09:00:00Z', '2026-10-21T09:00:00Z', raw, internet_id=internet)
            self.messages[mid].update(isDraft=True, _files=[])
            return {'id': mid}
        if path.endswith('/attachments/createUploadSession') and verb == 'POST':
            item = json.loads(data)['AttachmentItem']
            assert item['attachmentType'] == 'file' and item['size'] >= 3 * 1024 * 1024, 'a smaller file is refused here'
            url = UPLOAD + urllib.parse.quote(urllib.parse.unquote(path.split('/')[3]) + '/' + item['name'])
            self.uploads[url] = (item['size'], bytearray())
            return {'uploadUrl': url}
        if path.endswith('/createReply') and verb == 'POST':  # a reply draft in the original's conversation
            original = self.messages.get(urllib.parse.unquote(path.split('/')[3]))
            if not original:
                raise http_error(path, 404)
            mid = f'reply-{len(self.messages)}'
            self.add(mid, 'f-drafts', '2026-10-21T09:00:00Z', '2026-10-21T09:00:00Z', conversation=original['conversationId'],
                     internet_id=f'<{mid}@outlook.test>')
            self.messages[mid].update(isDraft=True, _reply=json.loads(data)['message'], _files=[])
            return {'id': mid, 'conversationId': original['conversationId'], 'internetMessageId': f'<{mid}@outlook.test>'}
        if path.endswith('/attachments') and verb == 'POST':
            self.messages[urllib.parse.unquote(path.split('/')[3])]['_files'].append(json.loads(data))
            return {'id': 'file-1'}
        if verb == 'DELETE' and path.startswith('/me/messages/'):
            del self.messages[urllib.parse.unquote(path.split('/')[3])]
            return b''
        if path.endswith('/send') and verb == 'POST':
            message = self.messages[urllib.parse.unquote(path.split('/')[3])]
            message.update(parentFolderId=SENT, isDraft=False, sentDateTime=message['receivedDateTime'])
            return b''
        if path.endswith('/move'):
            target = json.loads(data)['destinationId']
            self.messages[urllib.parse.unquote(path.split('/')[3])]['parentFolderId'] = self.folders.get(target, target)
            return {}
        if path.endswith('/$value'):
            return self.messages[urllib.parse.unquote(path.split('/')[3])]['_mime']
        if path.startswith('/me/messages/') and verb == 'PATCH':
            self.messages[urllib.parse.unquote(path.split('/')[3])].update(json.loads(data))
            return {}
        if path.startswith('/me/messages/'):
            message = self.messages.get(urllib.parse.unquote(path.split('/')[3]))
            if not message:
                raise http_error(path, 404)
            return {k: v for k, v in message.items() if k != '_mime'}
        if path == '/me/calendar':
            return {'id': 'cal', 'owner': {'address': 'alex@acme.test'}}
        if path == '/me/calendarView/delta':
            return self.delta.pop(0)
        if path.startswith('/me/events/') and verb == 'GET':
            found = self.events.get(urllib.parse.unquote(path.split('/')[3]))
            if not found:
                raise http_error(path, 404)
            return found
        raise AssertionError('unexpected call ' + verb + ' ' + path)


SENT_SIGNED = ('<html><body><div>Reply number {}.</div><div>Cheers,</div><div>Alex</div><div id="Signature"><p><b>Alex Smith</b><br>'
               'Acme | <a href="https://acme.test" onclick="steal()">acme.test</a></p></div></body></html>')


class Base(unittest.TestCase):
    def setUp(self):
        ms_graph._tokens.clear(); ms_graph._folders.clear(); ms_graph._identities.clear(); ms_graph._series.clear()
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        token = Path(self.temp.name) / 'broker-token'; token.write_text('machine-token\n')
        self.mail = {'id': 'acme-outlook', 'service': 'outlook', 'transport': 'broker', 'email': 'alex@acme.test', 'boundary': 'work:Acme'}
        self.cal = {'id': 'acme-outlook-calendar', 'service': 'outlook_calendar', 'transport': 'broker', 'email': 'alex@acme.test',
                    'calendar_id': 'primary', 'boundary': 'work:Acme'}
        self.config = {'microsoft_broker': {'url': BROKER}, 'credentials': {'microsoft-broker': str(token)},
                       'accounts': [self.mail, self.cal], 'bootstrap_days': 7, 'database': str(Path(self.temp.name) / 'events.sqlite')}
        self.fake = FakeGraph()
        patcher = mock.patch.object(ms_graph.urllib.request, 'urlopen', self.fake); patcher.start(); self.addCleanup(patcher.stop)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')


class Calls(Base):
    def test_only_known_calls_and_links_of_the_same_call(self):
        with self.assertRaises(ms_graph.GraphError):
            ms_graph.url_for('users.list', {})
        with self.assertRaises(ms_graph.GraphError):
            ms_graph.url_for('sendMail', {})  # a write is only reachable through the write list
        with self.assertRaises(ms_graph.GraphError):
            ms_graph.url_for('messages.list', {'$link': 'https://evil.example/v1.0/me/messages?x'})
        with self.assertRaises(ms_graph.GraphError):
            ms_graph.url_for('messages.list', {'$link': G + '/me/mailFolders/inbox/messages?$skip=5'})
        self.assertEqual(ms_graph.url_for('messages.list', {'$link': G + '/me/messages?$skip=5'})[2], G + '/me/messages?$skip=5')
        self.assertEqual(ms_graph.url_for('messages.mime', {'id': 'a/b'})[2], G + '/me/messages/a%2Fb/$value')

    def test_the_broker_gives_one_token_per_scope_and_identity_is_checked(self):
        profile = machine_sources_gmail.Gmail(self.config, self.mail).profile()
        self.assertEqual(profile['emailAddress'], 'alex@acme.test')  # personal accounts: the sign-in name when mail is empty
        machine_sources_gmail.Gmail(self.config, self.mail).profile()
        asks = [json.loads(c[3]) for c in self.fake.calls if c[1] == BROKER]
        self.assertEqual(asks, [{'email': 'alex@acme.test', 'scope': 'User.Read'}])
        self.assertIsNone(onboarding.check(self.config, self.mail))
        self.assertEqual(onboarding.check(self.config, {**self.mail, 'email': 'other@acme.test'}), 'account_identity_mismatch')
        self.fake.granted = {'User.Read'}
        ms_graph._tokens.clear()
        self.assertEqual(onboarding.check(self.config, self.cal), 'microsoft_scope_not_granted:HTTP_403')

    def test_access_and_folder_caches_do_not_cross_independent_connections(self):
        other = {**self.config, 'microsoft_broker': {'url': 'https://other.example/token'}}
        with mock.patch.object(ms_graph, '_broker', side_effect=lambda config, *args: {'access_token': config['microsoft_broker']['url'], 'expires_in': 3600}):
            first = ms_graph.token(self.config, sources.credential, self.mail, 'Mail.Read')
            second = ms_graph.token(other, sources.credential, self.mail, 'Mail.Read')
        self.assertNotEqual(first, second)
        with mock.patch.object(ms_graph, 'call', side_effect=lambda config, *args: {'id': config['microsoft_broker']['url']}):
            self.assertNotEqual(ms_graph.folders(self.config, sources.credential, self.mail), ms_graph.folders(other, sources.credential, self.mail))

    def test_reconnecting_invalidates_the_cached_access(self):
        with mock.patch.object(ms_graph, '_broker', side_effect=[{'access_token': 'first', 'expires_in': 3600}, {'access_token': 'second', 'expires_in': 3600}]):
            first = ms_graph.token(self.config, sources.credential, self.mail, 'Mail.Read')
            second = ms_graph.token(self.config, sources.credential, {**self.mail, 'connected_at': '2026-10-21T09:00:00Z'}, 'Mail.Read')
        self.assertNotEqual(first, second)

    def test_graph_throttle_preserves_the_requested_wait(self):
        with mock.patch.object(ms_graph.urllib.request, 'urlopen', side_effect=urllib.error.HTTPError(G, 429, 'busy', {'Retry-After': '420'}, io.BytesIO())):
            with mock.patch.object(ms_graph, 'token', return_value='test'):
                with self.assertRaises(ms_graph.GraphError) as got:
                    ms_graph.call(self.config, sources.credential, self.mail, 'me')
        self.assertEqual(got.exception.retry_after, 420)

    def test_a_failed_mail_read_names_its_graph_call_without_ids(self):
        with mock.patch.object(ms_graph.urllib.request, 'urlopen', side_effect=urllib.error.HTTPError(G, 504, 'busy', {}, io.BytesIO())):
            with mock.patch.object(ms_graph, 'token', return_value='test'):
                with self.assertRaises(sources.SourceError) as got:
                    sources.gog_read(self.config, self.mail, 'gmail', 'v1', 'gmail.users.messages.get', {'id': 'msg-7f3a'}, 'scope')
        self.assertEqual((got.exception.status, got.exception.route), (504, '/me/messages/{id}'))
        self.assertEqual(str(got.exception), 'outlook:HTTP_504')  # the error feed's message stays the same
        with mock.patch.object(ms_graph.urllib.request, 'urlopen', side_effect=TimeoutError()):
            with mock.patch.object(ms_graph, 'token', return_value='test'):
                with self.assertRaises(ms_graph.GraphError) as got:
                    ms_graph.call(self.config, sources.credential, self.mail, 'messages.mime', {'id': 'msg-7f3a'}, raw=True)
        self.assertEqual(got.exception.route, '/me/messages/{id}/$value')

    def test_oversized_raw_response_never_becomes_a_successful_partial_file(self):
        with mock.patch.object(ms_graph, 'token', return_value='test'), mock.patch.object(ms_graph.urllib.request, 'urlopen', return_value=Response(b'x' * 40_000_001)):
            with self.assertRaises(ms_graph.GraphError):
                ms_graph.call(self.config, sources.credential, self.mail, 'messages.mime', {'id': 'm1'}, raw=True)

    def test_attachment_listing_follows_every_page_and_keeps_call_scope(self):
        link = G + '/me/messages/m1/attachments?$skip=1'
        pages = [{'value': [{'id': 'one', 'name': 'one.pdf'}], '@odata.nextLink': link}, {'value': [{'id': 'two', 'name': 'two.pdf'}]}]
        with mock.patch.object(ms_graph, 'call', side_effect=pages) as called:
            found = ms_graph.attachments(self.config, sources.credential, self.mail, 'm1')
        self.assertEqual([f['id'] for f in found], ['one', 'two'])
        self.assertEqual(called.call_args_list[1].args[4], {'id': 'm1', '$link': link})

    def test_a_refused_sign_in_right_after_connecting_retries_with_backoff(self):
        def ago(seconds):
            return (dt.datetime.now(dt.timezone.utc) - dt.timedelta(seconds=seconds)).isoformat()

        def refused(account):
            ms_graph._tokens.clear()
            with self.assertRaises(ms_graph.GraphError) as caught:
                ms_graph.token(self.config, sources.credential, account, 'User.Read')
            return caught.exception.category, caught.exception.retry_after

        self.fake.broker_fail = (401, {}, {'error': 'access was revoked; connect the account again'})
        # Microsoft may still be taking the new permissions: retried, each wait as long as the account's age
        self.assertEqual(refused({**self.mail, 'connected_at': ago(2)}), ('outlook:microsoft_signin_pending', 30))
        self.assertEqual(refused({**self.mail, 'connected_at': ago(300)})[1], 300)
        error = onboarding.check(self.config, {**self.mail, 'connected_at': ago(2)})
        self.assertTrue(error.startswith(onboarding.BUSY))  # saved anyway; the sync retries it
        # long after connecting, or not knowing when: expired, connect again
        self.assertEqual(refused({**self.mail, 'connected_at': ago(3600)}), ('outlook:microsoft_signin_expired', 3 * 3600))
        self.assertEqual(refused(self.mail), ('outlook:microsoft_signin_expired', 3 * 3600))
        # a 401 that is the broker's own trouble says nothing about the sign-in
        self.fake.broker_fail = (401, {}, {'error': 'unknown machine'})
        self.assertEqual(refused(self.mail), ('microsoft_broker_unreachable', None))
        # the broker itself asks to wait (a grant Microsoft is still settling)
        self.fake.broker_fail = (503, {'Retry-After': '30'})
        self.assertEqual(refused(self.mail), ('microsoft_broker_busy', 30))
        self.assertTrue(onboarding.check(self.config, self.mail).startswith(onboarding.BUSY))

    def test_an_organization_s_rules_are_never_an_expired_sign_in(self):
        self.fake.broker_fail = (503, {'Retry-After': '900'}, {'error': 'refused', 'reason': 'company_rules'})
        just_now = {**self.mail, 'connected_at': dt.datetime.now(dt.timezone.utc).isoformat()}
        for account in (self.mail, just_now):
            ms_graph._tokens.clear()
            with self.assertRaises(ms_graph.GraphError) as caught:
                ms_graph.token(self.config, sources.credential, account, 'User.Read')
            self.assertEqual((caught.exception.category, caught.exception.status, caught.exception.retry_after), ('microsoft_signin_blocked', None, 900))
        error = onboarding.check(self.config, self.mail)
        self.assertEqual(error, 'microsoft_signin_blocked')
        self.assertTrue(error.startswith(onboarding.BUSY))  # the account is saved: it reads once the admin allows it
        self.assertIn('ask your admin', onboarding.hint(error))
        self.fake.broker_fail = None  # allowed now: the next read just works, nothing to connect again
        self.assertIsNone(onboarding.check(self.config, self.mail))

    def test_connecting_again_ends_the_wait(self):
        app = object.__new__(machine_main.App)
        app.config, app.store, app.stop = self.config, self.store, threading.Event()
        self.store.failed(self.mail['id'], sources.SourceError('outlook:microsoft_signin_expired', 401, retry_after=3600))
        with self.store.connect() as db:
            row = db.execute('SELECT retry_at,error,error_at FROM checkpoints WHERE account_id=?', (self.mail['id'],)).fetchone()
        waits = []

        def wait(seconds):
            waits.append(seconds)
            self.mail['connected_at'] = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(seconds=1)).isoformat()
            return False
        app.stop.wait = wait
        self.assertFalse(app.wait_for_retry(self.mail, row))
        self.assertEqual(waits, [15])
        with self.store.connect() as db:
            self.assertIsNone(db.execute('SELECT retry_at FROM checkpoints WHERE account_id=?', (self.mail['id'],)).fetchone()[0])


class MailSync(Base):
    def test_bootstrap_and_changes_flow_through_the_gmail_sync(self):
        self.fake.add('m1', INBOX, '2099-01-01T08:00:00Z', '2099-01-01T08:00:00Z', mime('Quote', 'Bo <bo@client.test>', 'alex@acme.test', 'Caf\xe9 at 10?', '<m1@client.test>'), read=False)
        self.fake.add('m2', SENT, '2099-01-01T09:00:00Z', '2099-01-01T09:00:00Z', mime('Re: Quote', 'alex@acme.test', 'bo@client.test', 'Yes', '<m2@acme.test>'))
        machine_sources_gmail.sync_gmail(self.store, self.config, self.mail)   # bootstrap page
        machine_sources_gmail.sync_gmail(self.store, self.config, self.mail)   # incremental from here
        with self.store.connect() as db:
            rows = {r['source_id']: r for r in db.execute('SELECT * FROM events')}
        first = json.loads(rows['m1']['metadata'])
        self.assertEqual(rows['m1']['kind'], 'gmail.message')
        self.assertIn('Café at 10?', rows['m1']['body'])  # any charset arrives as text
        self.assertEqual((first['from'], first['message-id'], first['thread_id']), ('Bo <bo@client.test>', '<m1@client.test>', 'conv-1'))
        self.assertEqual(first['labels'], ['INBOX', 'UNREAD'])
        self.assertEqual(first['source_url'], 'https://outlook.office365.com/owa/?ItemID=m1')
        self.assertEqual(json.loads(rows['m2']['metadata'])['labels'], ['SENT'])
        state = self.store.checkpoint('acme-outlook')
        self.assertEqual(state['mode'], 'incremental')
        # Moved to Deleted Items: the same as Gmail's trash label
        self.fake.messages['m1'].update(parentFolderId='f-trash', lastModifiedDateTime='2099-01-02T08:00:00Z')
        machine_sources_gmail.sync_gmail(self.store, self.config, self.mail)
        with self.store.connect() as db:
            labels = json.loads(db.execute("SELECT metadata FROM events WHERE source_id='m1'").fetchone()[0])['labels']
        self.assertIn('TRASH', labels)
        self.assertEqual(self.store.checkpoint('acme-outlook')['history_id'], '2099-01-02T08:00:00Z')

    def test_old_mail_the_change_listing_brings_in_is_history_and_new_mail_still_a_signal(self):
        # an archive run moves mail from years back: Graph lists it as changed now, under a new id
        stamp = lambda d: d.strftime('%Y-%m-%dT%H:%M:%SZ')
        now = timeutil.clock().replace(microsecond=0)
        self.fake.add('m1', INBOX, stamp(now - dt.timedelta(hours=3)), stamp(now - dt.timedelta(hours=3)),
                      mime('Quote', 'Bo <bo@client.test>', 'alex@acme.test', 'Ok?', '<m1@client.test>'))
        machine_sources_gmail.sync_gmail(self.store, self.config, self.mail)   # bootstrap page
        machine_sources_gmail.sync_gmail(self.store, self.config, self.mail)   # incremental from here
        self.fake.add('old', INBOX, stamp(now - dt.timedelta(days=930)), stamp(now - dt.timedelta(minutes=1)),
                      mime('Re: offsite', 'Cy <cy@acme.test>', 'alex@acme.test', 'An extra night?', '<old@acme.test>'), conversation='conv-2')
        self.fake.add('new', INBOX, stamp(now - dt.timedelta(minutes=1)), stamp(now - dt.timedelta(minutes=1)),
                      mime('Invoice', 'Bo <bo@client.test>', 'alex@acme.test', 'Can you pay?', '<new@client.test>'), conversation='conv-3')
        machine_sources_gmail.sync_gmail(self.store, self.config, self.mail)
        with self.store.connect() as db:
            rows = {r['source_id']: dict(r) for r in db.execute('SELECT source_id,history,analyzed_version,version FROM events')}
        self.assertEqual({k: (v['history'], v['analyzed_version']) for k, v in rows.items()},
                         {'m1': (0, 0), 'old': (1, 1), 'new': (0, 0)})

    def test_a_failing_me_does_not_stop_a_mailbox_already_checked(self):
        """Graph's /me can fail for hours while the mailbox reads fine: the identity checked once holds for the connection,
        a reconnect checks again, and a mailbox never checked still fails closed."""
        self.fake.add('m1', INBOX, '2099-01-01T08:00:00Z', '2099-01-01T08:00:00Z', mime('Quote', 'Bo <bo@client.test>', 'alex@acme.test', 'Hi', '<m1@client.test>'))
        machine_sources_gmail.sync_gmail(self.store, self.config, self.mail)
        self.fake.fail['GET /me'] = 504
        machine_sources_gmail.sync_gmail(self.store, self.config, self.mail)  # reads on: no /me asked
        self.assertEqual(self.store.checkpoint('acme-outlook')['mode'], 'incremental')
        with self.assertRaises(sources.SourceError) as got:
            machine_sources_gmail.sync_gmail(self.store, self.config, {**self.mail, 'connected_at': '2099-01-02T09:00:00Z'})
        self.assertEqual(got.exception.status, 504)
        with self.assertRaises(sources.SourceError):
            machine_sources_gmail.Gmail(self.config, {**self.mail, 'email': 'other@acme.test'}).profile()

    def test_the_checked_address_outlives_a_restart_but_not_its_six_hours(self):
        """The checked address is kept with the mailbox's checkpoint: a restart during a /me outage reads on; a checkpoint
        whose time ran out, from another connection, or claiming more than six hours asks /me again."""
        self.fake.add('m1', INBOX, '2099-01-01T08:00:00Z', '2099-01-01T08:00:00Z', mime('Quote', 'Bo <bo@client.test>', 'alex@acme.test', 'Hi', '<m1@client.test>'))
        machine_sources_gmail.sync_gmail(self.store, self.config, self.mail)
        machine_sources_gmail.sync_gmail(self.store, self.config, self.mail)
        kept = self.store.checkpoint('acme-outlook')['identity']
        self.assertEqual(kept['address'], 'alex@acme.test')
        self.assertNotIn('machine-token', json.dumps(kept))  # a hash of the connection, never its credential
        self.fake.fail['GET /me'] = 504
        ms_graph._identities.clear(); ms_graph._tokens.clear()  # a restart
        machine_sources_gmail.sync_gmail(self.store, self.config, self.mail)
        self.assertEqual(self.store.checkpoint('acme-outlook')['identity'], kept)  # never stretched past its first check

        def restarted_with(identity):
            ms_graph._identities.clear()
            with self.store.connect() as db:
                state = {**self.store.checkpoint('acme-outlook'), 'identity': identity}
                db.execute('UPDATE checkpoints SET state=? WHERE account_id=?', (json.dumps(state), 'acme-outlook'))
            with self.assertRaises(sources.SourceError) as got:
                machine_sources_gmail.sync_gmail(self.store, self.config, self.mail)
            self.assertEqual(got.exception.status, 504)
        later = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=7)).isoformat()
        restarted_with({**kept, 'until': (dt.datetime.now(dt.timezone.utc) - dt.timedelta(minutes=1)).isoformat()})
        restarted_with({**kept, 'key': 'another-connection'})
        restarted_with({**kept, 'until': later})
        ms_graph._identities.clear()
        with self.assertRaises(sources.SourceError):  # a reconnect is another connection: its checkpoint's address doesn't count
            machine_sources_gmail.sync_gmail(self.store, self.config, {**self.mail, 'connected_at': '2099-01-02T09:00:00Z'})

    def test_a_card_reads_attachments_from_the_message_itself(self):
        body = (b'From: bo@client.test\r\nTo: alex@acme.test\r\nSubject: Invoice\r\nMIME-Version: 1.0\r\n'
                b'Content-Type: multipart/mixed; boundary=XX\r\n\r\n--XX\r\nContent-Type: text/plain\r\n\r\nSee attached\r\n'
                b'--XX\r\nContent-Type: application/pdf\r\nContent-Disposition: attachment; filename="inv.pdf"\r\n'
                b'Content-Transfer-Encoding: base64\r\n\r\nJVBERi0x\r\n--XX--\r\n')
        self.fake.add('m3', INBOX, '2099-01-01T08:00:00Z', '2099-01-01T08:00:00Z', body)
        message = sources.gog_read(self.config, self.mail, 'gmail', 'v1', 'gmail.users.messages.get', {'userId': 'me', 'id': 'm3', 'format': 'full'}, 'x')
        found = machine_text.message_attachments(message['payload'])
        self.assertEqual([f['name'] for f in found], ['inv.pdf'])
        pdf = message['payload']['parts'][1]['body']['data']
        self.assertEqual(base64.urlsafe_b64decode(pdf + '=' * (-len(pdf) % 4)), b'%PDF-1')

    def test_a_message_too_large_to_read_whole_comes_in_without_its_files(self):
        """A message over MAX_RESPONSE whole (big files) failed every round at that message, so no later mail came in.
        It comes in from Graph's fields: its text, its people and its files by name, never their bytes."""
        self.fake.add('big', INBOX, '2099-01-01T08:00:00Z', '2099-01-01T08:00:00Z', b'x' * 5000)
        self.fake.messages['big'].update(
            subject='Site photos', sentDateTime='2099-01-01T07:59:00Z', internetMessageHeaders=[{'name': 'In-Reply-To', 'value': '<m0@acme.test>'}],
            **{'from': {'emailAddress': {'name': 'Bo Café', 'address': 'bo@client.test'}}},
            toRecipients=[{'emailAddress': {'name': 'alex@acme.test', 'address': 'alex@acme.test'}}],
            body={'contentType': 'html', 'content': '<p>All photos from today attached.</p><p>Start with the front entrance.</p>'})
        self.fake.files = {'a1': {'id': 'a1', 'name': 'photos.zip', 'contentType': 'application/zip', 'size': 4900, 'isInline': False}}
        self.fake.add('next', INBOX, '2099-01-01T09:00:00Z', '2099-01-01T09:00:00Z', mime('Quote', 'Bo <bo@client.test>', 'alex@acme.test', 'Hi', '<n@client.test>'))
        with mock.patch.object(ms_graph, 'MAX_RESPONSE', 4000), self.assertLogs('personal-assistant', 'INFO'):
            machine_sources_gmail.sync_gmail(self.store, self.config, self.mail)
        with self.store.connect() as db:
            rows = {r['source_id']: r for r in db.execute('SELECT * FROM events')}
        self.assertEqual(set(rows), {'big', 'next'})
        meta = json.loads(rows['big']['metadata'])
        self.assertEqual((rows['big']['title'], meta['from'], meta['to'], meta['in-reply-to']),
                         ('Site photos', 'Bo Café <bo@client.test>', 'alex@acme.test', '<m0@acme.test>'))
        self.assertEqual(rows['big']['body'], 'All photos from today attached.\n\nStart with the front entrance.')
        self.assertEqual(meta['attachments'], [{'name': 'photos.zip', 'type': 'application/zip'}])
        self.assertNotIn('waiting', self.store.checkpoint('acme-outlook'))

    def test_a_header_python_cannot_parse_never_stops_the_first_read(self):
        """Python 3.12's header parser raises IndexError on headers such as `Message-ID: <>` or a lone quote in From. A
        mailbox's first read stopped at such a message and failed again every few minutes, so no mail ever came in.
        The message comes in with that header as its own text. (The parser failure is forced here too: newer Pythons
        parse these headers.)"""
        body = (b'Message-ID: <>\r\nFrom: "\r\nTo: alex@acme.test\r\nSubject: =?utf-8?q?Welcome_to_your_mailbox?=\r\n'
                b'MIME-Version: 1.0\r\nContent-Type: multipart/alternative; boundary=B\r\n\r\n--B\r\n'
                b'Content-Type: text/plain; charset=utf-8\r\n\r\nHello there\r\n--B--\r\n')
        self.fake.add('m5', INBOX, '2099-01-01T08:00:00Z', '2099-01-01T08:00:00Z', body)
        self.fake.add('m6', INBOX, '2099-01-01T09:00:00Z', '2099-01-01T09:00:00Z', mime('Quote', 'Bo <bo@client.test>', 'alex@acme.test', 'Hi', '<m6@client.test>'))
        parsed = ms_graph._parsed

        def fails(name, raw):
            if name.lower() in ('message-id', 'from'):
                raise IndexError('list index out of range')
            return parsed(name, raw)
        with mock.patch.object(ms_graph, '_parsed', side_effect=fails):
            machine_sources_gmail.sync_gmail(self.store, self.config, self.mail)
            headers = {h['name']: h['value'] for h in ms_graph.payload(body)['headers']}
        self.assertEqual((headers['Message-ID'], headers['From'], headers['Subject']), ('<>', '"', 'Welcome to your mailbox'))
        with self.store.connect() as db:
            rows = {r['source_id']: r for r in db.execute('SELECT * FROM events')}
            error = db.execute('SELECT error FROM checkpoints WHERE account_id=?', (self.mail['id'],)).fetchone()
        self.assertEqual(set(rows), {'m5', 'm6'})
        self.assertIn('Hello there', rows['m5']['body'])
        self.assertIn('Welcome to your mailbox', rows['m5']['title'] or rows['m5']['body'])
        self.assertFalse(error and error[0])


class MailChangePages(Base):
    first = '2099-01-01T00:00:00Z'
    old = '2000-01-01T00:00:00Z'

    def setUp(self):
        super().setUp()
        self.sync()  # bootstrap an empty mailbox

    def sync(self):
        return machine_sources_gmail.sync_gmail(self.store, self.config, self.mail)

    def cursor(self):
        return self.store.checkpoint(self.mail['id'])['history_id']

    def add(self, mid, changed, received=None):
        self.fake.add(mid, INBOX, received or self.old, changed,
                      mime('Example', 'Bo <bo@client.test>', 'alex@acme.test', 'A full message.', f'<{mid}@client.test>'))

    def at(self, seconds):
        return (dt.datetime.fromisoformat(self.first) + dt.timedelta(seconds=seconds)).isoformat().replace('+00:00', 'Z')

    def rows(self):
        with self.store.connect() as db:
            return {r['source_id']: r for r in db.execute('SELECT * FROM events WHERE account_id=?', (self.mail['id'],))}

    def test_moving_changes_are_taken_once_each_and_the_cursor_advances_every_round(self):
        wanted = {(f'm{i}', self.at(i)) for i in range(1000)}
        for mid, stamp in sorted(wanted):
            self.add(mid, stamp)
        original = self.fake.answer
        changed, processed = {}, collections.Counter()

        def moving(verb, path, query, data):
            page = original(verb, path, query, data)
            if path == '/me/messages' and query.get('$filter', [''])[0].startswith('lastModifiedDateTime'):
                self.assertNotIn('$skip', query)
                if '@odata.nextLink' not in page:
                    return page  # the bulk job stopped as the listing caught up
                # The listed item moves to the end after Graph has built this page. Offsets would skip an unread row.
                for row in page['value']:
                    mid = row['id']
                    if mid not in changed and (mid, row['lastModifiedDateTime']) not in processed:
                        stamp = changed[mid] = self.at(2000 + len(changed))
                        self.fake.messages[mid].update(lastModifiedDateTime=stamp, isRead=False)
                        break
            return page

        copy = machine_sources_gmail.outlook_copy

        def count(source, ref, row):
            processed[ref['id'], ref['stamp']] += 1
            return copy(source, ref, row)

        with mock.patch.object(self.fake, 'answer', side_effect=moving), \
                mock.patch.object(machine_sources_gmail, 'outlook_copy', side_effect=count):
            for _ in range(15):
                before = self.cursor()
                result = self.sync()
                self.assertGreater(self.cursor(), before)
                self.assertLessEqual(result['events'], 100)
                if not result.get('more'):
                    break
            else:
                self.fail('Change listing did not finish')
            self.assertEqual(self.sync()['events'], 0)
        self.assertGreater(len(changed), 1)
        self.assertEqual(processed, collections.Counter(wanted | set(changed.items())))
        rows = self.rows()
        self.assertEqual(len(rows), 1000)
        for mid in changed:
            self.assertIn('UNREAD', json.loads(rows[mid]['metadata'])['labels'])

    def test_more_than_a_boundary_page_at_one_timestamp_is_drained(self):
        stamp = '2099-01-01T00:00:00.0000001Z'
        for i in range(521):
            self.add(f'm{i}', stamp)
        self.add('later', '2099-01-01T00:00:00.0000002Z')
        for _ in range(12):
            if not self.sync().get('more'):
                break
        else:
            self.fail('The equal timestamp listing did not finish')
        self.assertEqual(set(self.rows()), {'later', *(f'm{i}' for i in range(521))})
        self.assertEqual(self.cursor(), '2099-01-01T00:00:00.0000002Z')
        self.assertEqual(len([url for verb, url, *_ in self.fake.calls if url.endswith('/$value')]), 522)
        queries = [urllib.parse.parse_qs(urllib.parse.urlsplit(url).query) for _, url, *_ in self.fake.calls]
        offsets = [q for q in queries if '$skip' in q]
        self.assertTrue(offsets)
        self.assertEqual({q['$filter'][0] for q in offsets}, {f'lastModifiedDateTime eq {stamp}'})
        self.assertEqual(self.sync()['events'], 0)

    def test_new_mail_arrives_on_the_next_round_with_a_large_change_backlog(self):
        for i in range(5000):
            self.add(f'm{i}', self.at(i))
        self.assertTrue(self.sync()['more'])
        self.add('new', self.at(6000), self.at(6000))
        self.fake.calls.clear()
        self.assertTrue(self.sync()['more'])
        first_mime = next(url for _, url, *_ in self.fake.calls if url.endswith('/$value'))
        self.assertTrue(first_mime.endswith('/new/$value'))
        self.assertIn('new', self.rows())
        self.assertLess(self.cursor(), self.at(6000))
        self.assertEqual(len(self.rows()), 200)

    def test_known_folder_and_read_changes_reuse_text_but_unknown_and_drafts_get_mime(self):
        for mid in ('folder', 'read', 'draft'):
            self.add(mid, self.first)
        self.fake.messages['draft'].update(isDraft=True, parentFolderId='f-drafts')
        self.sync()
        before = self.rows()
        self.fake.messages['folder'].update(parentFolderId='f-trash', lastModifiedDateTime=self.at(1))
        self.fake.messages['read'].update(isRead=False, lastModifiedDateTime=self.at(1))
        self.fake.messages['draft'].update(isDraft=False, parentFolderId=SENT, lastModifiedDateTime=self.at(1),
                                           _mime=mime('Sent version', 'alex@acme.test', 'bo@client.test', 'Changed.', '<draft@client.test>'))
        self.add('unknown', self.at(1))
        self.fake.calls.clear()
        self.sync()
        self.assertEqual([urllib.parse.urlsplit(url).path for _, url, *_ in self.fake.calls if url.endswith('/$value')],
                         ['/v1.0/me/messages/draft/$value', '/v1.0/me/messages/unknown/$value'])
        after = self.rows()
        for mid, labels in (('folder', ['TRASH']), ('read', ['INBOX', 'UNREAD'])):
            self.assertEqual(after[mid]['body'], before[mid]['body'])
            self.assertEqual(after[mid]['title'], before[mid]['title'])
            self.assertEqual(json.loads(after[mid]['metadata']), {**json.loads(before[mid]['metadata']), 'labels': labels})
        self.assertEqual(after['draft']['title'], 'Sent version')

    def test_a_message_changed_between_the_two_listings_keeps_the_new_change(self):
        self.add('new', self.first, self.first)
        source = machine_sources_gmail.Gmail(self.config, self.mail)
        event = machine_sources_gmail.message_event(self.mail, source.get('messages/new'), self.config)
        self.store.keep_found(self.mail['id'], [event])  # a mailbox lookup found it before sync
        original = self.fake.answer

        def changed(verb, path, query, data):
            page = original(verb, path, query, data)
            if path == '/me/messages' and query.get('$filter', [''])[0].startswith('receivedDateTime'):
                self.fake.messages['new'].update(isRead=False, lastModifiedDateTime=self.at(1))
            return page

        self.fake.calls.clear()
        with mock.patch.object(self.fake, 'answer', side_effect=changed):
            self.sync()
        self.assertIn('UNREAD', json.loads(self.rows()['new']['metadata'])['labels'])
        self.assertEqual(self.cursor(), self.at(1))
        self.assertFalse(any(url.endswith('/$value') for _, url, *_ in self.fake.calls))

    def test_an_old_offset_resumes_from_the_saved_time(self):
        self.add('older', self.first)
        self.add('wanted', self.at(2))
        state = self.store.checkpoint(self.mail['id'])
        state.update(history_id=self.at(1), page_token=G + '/me/messages?$skip=500 ' + self.at(3))
        self.store.commit_page(self.mail['id'], state, [], record_sync=False)
        self.sync()
        self.assertEqual(set(self.rows()), {'wanted'})
        self.assertEqual(self.cursor(), self.at(2))
        self.assertNotIn('page_token', self.store.checkpoint(self.mail['id']))
        self.assertFalse(any('%24skip' in url or '$skip' in url for _, url, *_ in self.fake.calls))


class CalendarSync(Base):
    def test_an_all_day_event_stays_on_its_date_east_and_west_of_utc(self):
        """Outlook, asked for UTC, may give an all-day event's midnight in UTC: Dec 4 23:00 for Dec 5 in Brussels, Dec 5 05:00
        in New York. It is stored on Dec 5 either way, at midnight in the owner's zone, so every page shows Dec 5."""
        import timeutil
        zone = timeutil.LOCAL_TZ
        self.addCleanup(setattr, timeutil, 'LOCAL_TZ', zone)
        day = lambda start, end, tz: {'id': 'bday', 'subject': 'Birthday party', 'isAllDay': True, 'originalStartTimeZone': tz,
                                      'start': {'dateTime': start, 'timeZone': 'UTC'}, 'end': {'dateTime': end, 'timeZone': 'UTC'},
                                      'organizer': {'emailAddress': {'address': 'alex@acme.test'}}, 'lastModifiedDateTime': '2099-01-01T00:00:00Z'}
        for owner, raw, midnight in (
                ('Europe/Brussels', day('2099-12-04T23:00:00.0000000', '2099-12-05T23:00:00.0000000', 'Europe/Brussels'), '2099-12-04T23:00:00+00:00'),
                ('America/New_York', day('2099-12-05T05:00:00.0000000', '2099-12-06T05:00:00.0000000', 'America/New_York'), '2099-12-05T05:00:00+00:00'),
                ('Europe/Brussels', day('2099-12-05T00:00:00.0000000', '2099-12-06T00:00:00.0000000', 'UTC'), '2099-12-04T23:00:00+00:00'),
                ('Europe/Brussels', day('2099-12-04T23:00:00.0000000', '2099-12-05T23:00:00.0000000', 'W. Europe Standard Time'), '2099-12-04T23:00:00+00:00')):
            with self.subTest(owner=owner, zone=raw['originalStartTimeZone']):
                timeutil.set_timezone(owner)
                item = ms_graph.calendar_item(raw, 'alex@acme.test')
                self.assertEqual((item['start'], item['end']), ({'date': '2099-12-05'}, {'date': '2099-12-06'}))
                event = machine_sources_calendar.calendar_event({'id': 'cal', 'email': 'alex@acme.test'}, item, 'UTC')
                self.assertEqual(event['occurred_at'], midnight)  # midnight on Dec 5 where the owner is, not in UTC
                self.assertEqual(timeutil.local_day(event['occurred_at'], event['metadata']), dt.date(2099, 12, 5))
                self.assertEqual(machine_sources_calendar.all_day_span(event['metadata']), ('2099-12-05', '2099-12-06'))

    def test_delta_window_then_changes_and_removals(self):
        self.fake.delta = [
            {'value': [{'id': 'e1', 'subject': 'Demo with Bo', 'start': {'dateTime': '2099-01-03T09:00:00.0000000', 'timeZone': 'UTC'},
                        'end': {'dateTime': '2099-01-03T10:00:00.0000000', 'timeZone': 'UTC'}, 'isAllDay': False,
                        'organizer': {'emailAddress': {'address': 'alex@acme.test', 'name': 'Alex'}},
                        'attendees': [{'emailAddress': {'address': 'Bo@client.test', 'name': 'Bo'}, 'status': {'response': 'accepted'}},
                                      {'type': 'resource', 'emailAddress': {'address': 'room4@acme.test', 'name': 'Room 4'}, 'status': {'response': 'accepted'}}],
                        'webLink': 'https://outlook.office365.com/owa/?itemid=e1', 'lastModifiedDateTime': '2099-01-01T00:00:00Z'}],
             '@odata.deltaLink': G + '/me/calendarView/delta?$deltatoken=one'},
            {'value': [{'id': 'e1', '@removed': {'reason': 'deleted'}}], '@odata.deltaLink': G + '/me/calendarView/delta?$deltatoken=two'}]
        with patch_everywhere(timeutil, 'now', return_value='2099-01-01T00:00:00+00:00'):
            machine_sources_calendar.sync_calendar(self.store, self.config, self.cal)
            with self.store.connect() as db:
                row = db.execute("SELECT * FROM events WHERE source_id='e1'").fetchone()
            meta = json.loads(row['metadata'])
            self.assertEqual((row['kind'], row['occurred_at'], meta['end_at']), ('calendar.event', '2099-01-03T09:00:00+00:00', '2099-01-03T10:00:00+00:00'))
            self.assertEqual(meta['attendees'][0], {'email': 'bo@client.test', 'displayName': 'Bo', 'responseStatus': 'accepted'})
            self.assertTrue(meta['attendees'][1]['resource'])  # a booked room: never a person on the Graph or in Calendar
            self.assertEqual(meta['source_url'], 'https://outlook.office365.com/owa/?itemid=e1')
            self.assertEqual(self.store.checkpoint(self.cal['id'])['sync_token'], G + '/me/calendarView/delta?$deltatoken=one')
            machine_sources_calendar.sync_calendar(self.store, self.config, self.cal)
            with self.store.connect() as db:
                self.assertEqual(db.execute("SELECT deleted FROM events WHERE source_id='e1'").fetchone()[0], 1)
        delta = [c for c in self.fake.calls if '/calendarView/delta' in c[1]]
        self.assertIn('startDateTime=', delta[0][1])
        self.assertEqual(delta[1][1], G + '/me/calendarView/delta?$deltatoken=one')


    def test_recurring_occurrences_take_their_series_title_and_exceptions_keep_their_own(self):
        """Graph's calendar view delta gives an occurrence only its id, type, times and seriesMasterId: the title, place
        and people are on the series master (on this page, or read by id), which is never an event of its own."""
        def when(day, hour):
            return {'dateTime': f'2099-01-{day:02d}T{hour:02d}:00:00.0000000', 'timeZone': 'UTC'}
        master = {'id': 'S1', 'type': 'seriesMaster', 'subject': 'Weekly sync', 'location': {'displayName': 'Room 4'},
                  'organizer': {'emailAddress': {'address': 'alex@acme.test', 'name': 'Alex'}},
                  'attendees': [{'emailAddress': {'address': 'bo@client.test', 'name': 'Bo'}, 'status': {'response': 'accepted'}}],
                  'webLink': 'https://outlook.office365.com/owa/?itemid=S1', 'lastModifiedDateTime': '2098-12-01T00:00:00Z',
                  'start': when(3, 9), 'end': when(3, 10), 'isAllDay': False}
        self.fake.events['S2'] = {'id': 'S2', 'subject': 'Private 1:1', 'sensitivity': 'private', 'isAllDay': False,
                                  'location': {'displayName': 'Cafe'}}
        self.fake.delta = [{'value': [
            {'id': 'o1', 'type': 'occurrence', 'seriesMasterId': 'S1', 'start': when(3, 9), 'end': when(3, 10)},
            master,
            {'id': 'o2', 'type': 'exception', 'seriesMasterId': 'S1', 'subject': 'Weekly sync: moved', 'start': when(10, 14), 'end': when(10, 15),
             'location': {'displayName': 'Room 7'}, 'isAllDay': False, 'lastModifiedDateTime': '2098-12-02T00:00:00Z'},
            {'id': 'p1', 'type': 'occurrence', 'seriesMasterId': 'S2', 'start': when(4, 16), 'end': when(4, 17)}],
            '@odata.deltaLink': G + '/me/calendarView/delta?$deltatoken=one'}]
        with patch_everywhere(timeutil, 'now', return_value='2099-01-01T00:00:00+00:00'):
            machine_sources_calendar.sync_calendar(self.store, self.config, self.cal)
        with self.store.connect() as db:
            rows = {r['source_id']: r for r in db.execute("SELECT source_id,title,metadata FROM events WHERE kind='calendar.event'")}
        self.assertEqual(sorted(rows), ['o1', 'o2', 'p1'])  # the series master is no event of its own
        self.assertEqual((rows['o1']['title'], json.loads(rows['o1']['metadata'])['location']), ('Weekly sync', 'Room 4'))
        self.assertEqual(json.loads(rows['o1']['metadata'])['recurring_event_id'], 'S1')
        self.assertEqual(json.loads(rows['o1']['metadata'])['attendees'][0]['email'], 'bo@client.test')
        self.assertEqual((rows['o2']['title'], json.loads(rows['o2']['metadata'])['location']), ('Weekly sync: moved', 'Room 7'))
        self.assertEqual((rows['p1']['title'], json.loads(rows['p1']['metadata'])['location']), ('Private 1:1', 'Cafe'))  # the owner's own private event
        reads = [c[1] for c in self.fake.calls if '/me/events/' in c[1]]
        self.assertEqual(len(reads), 1)  # only the master not on the page, read once
        self.assertIn('/me/events/S2?', reads[0])
        self.assertIn('subject', urllib.parse.parse_qs(urllib.parse.urlsplit(reads[0]).query)['$select'][0])

    def test_an_outlook_calendar_read_before_series_titles_is_read_again(self):
        self.fake.delta = [{'value': [], '@odata.deltaLink': G + '/me/calendarView/delta?$deltatoken=two'}]
        with patch_everywhere(timeutil, 'now', return_value='2099-01-01T00:00:00+00:00'):
            self.store.commit_page(self.cal['id'], {'mode': 'incremental', 'sync_token': G + '/me/calendarView/delta?$deltatoken=old',
                                                    'refresh_at': '2099-01-02T00:00:00+00:00', 'time_min': '2098-12-25T00:00:00+00:00',
                                                    'time_max': '2099-01-31T00:00:00+00:00'}, [], record_sync=False)
            machine_sources_calendar.sync_calendar(self.store, self.config, self.cal)
        delta = [c[1] for c in self.fake.calls if '/calendarView/delta' in c[1]]
        self.assertIn('startDateTime=', delta[0])  # the whole window again, not the old delta
        self.assertEqual(self.store.checkpoint(self.cal['id'])['outlook_read'], ms_graph.CALENDAR_READ)

    @staticmethod
    def invite(event_id='i1', day=3, **extra):
        return {'id': event_id, 'type': 'singleInstance', 'subject': 'Pilot review', 'isAllDay': False, 'bodyPreview': 'The numbers',
                'start': {'dateTime': f'2099-01-{day:02d}T09:00:00.0000000', 'timeZone': 'UTC'},
                'end': {'dateTime': f'2099-01-{day:02d}T10:00:00.0000000', 'timeZone': 'UTC'},
                'organizer': {'emailAddress': {'address': 'bo@client.test', 'name': 'Bo'}},
                'attendees': [{'emailAddress': {'address': a, 'name': ''}, 'status': {'response': 'none'}} for a in ('alex@acme.test', 'cy@client.test')],
                'lastModifiedDateTime': '2099-01-01T00:00:00Z', **extra}

    def sync_at(self, moment, *values):
        self.fake.delta = [{'value': list(values), '@odata.deltaLink': G + '/me/calendarView/delta?$deltatoken=next'}]
        with patch_everywhere(timeutil, 'now', return_value=moment):
            machine_sources_calendar.sync_calendar(self.store, self.config, self.cal)

    def event_rows(self):
        with self.store.connect() as db:
            return {r['source_id']: {**dict(r), 'metadata': json.loads(r['metadata'])}
                    for r in db.execute("SELECT * FROM events WHERE kind='calendar.event'")}

    def test_the_owners_own_answer_is_the_events_not_their_line_in_the_guest_list(self):
        me = lambda item: next((a for a in item['attendees'] if a.get('self')), None)
        for said, answer in (('declined', 'declined'), ('accepted', 'accepted'), ('tentativelyAccepted', 'tentative'), ('notResponded', 'needsAction')):
            item = ms_graph.calendar_item(self.invite(isOrganizer=False, responseStatus={'response': said}), 'alex@acme.test')
            self.assertEqual((me(item)['responseStatus'], item['organizer']['self'], len(item['attendees'])), (answer, False, 2))
        group = self.invite(isOrganizer=False, responseStatus={'response': 'accepted'},
                            attendees=[{'emailAddress': {'address': 'team@acme.test', 'name': 'Team'}, 'status': {'response': 'none'}}])
        self.assertEqual(me(ms_graph.calendar_item(group, 'alex@acme.test')),  # invited through a group: still their answer
                         {'email': 'alex@acme.test', 'displayName': '', 'responseStatus': 'accepted', 'self': True})
        mine = ms_graph.calendar_item(self.invite(isOrganizer=True, responseStatus={'response': 'organizer'}, attendees=[]), 'alex@acme.test')
        self.assertEqual((mine['organizer']['self'], mine['attendees']), (True, []))
        shared = ms_graph.calendar_item(self.invite(isOrganizer=True, responseStatus={'response': 'organizer'}), 'alex@acme.test', own=False)
        self.assertNotIn('self', shared['organizer'])  # someone else's calendar: its owner's answer, not this owner's
        self.assertEqual(me(shared)['responseStatus'], 'needsAction')

    def test_a_declined_outlook_meeting_leaves_the_calendar_and_a_series_has_the_answer_of_its_master(self):
        answer = {'isOrganizer': False, 'responseStatus': {'response': 'declined'}}
        occurrence = {'id': 'o1', 'type': 'occurrence', 'seriesMasterId': 'S1', 'start': self.invite(day=4)['start'], 'end': self.invite(day=4)['end']}
        self.sync_at('2099-01-01T00:00:00+00:00', self.invite(**answer), {**self.invite('S1'), 'type': 'seriesMaster', **answer}, occurrence)
        self.assertEqual([a['responseStatus'] for a in self.event_rows()['o1']['metadata']['attendees']], ['declined', 'needsAction'])
        self.assertEqual(self.store.calendar([self.cal['id']], '2099-01-01T00:00:00+00:00', '2099-01-08T00:00:00+00:00'), [])

    def test_a_teams_meeting_has_its_join_link(self):
        from machine.meetings import video_links
        link = 'https://teams.microsoft.com/l/meetup-join/19%3ameeting_abc%40thread.v2/0?context=%7b%22Tid%22%3a%22t1%22%7d'
        call = {'isOnlineMeeting': True, 'onlineMeeting': {'joinUrl': link}}
        occurrence = {'id': 'o1', 'type': 'occurrence', 'seriesMasterId': 'S1', 'start': self.invite(day=4)['start'], 'end': self.invite(day=4)['end']}
        self.sync_at('2099-01-01T00:00:00+00:00', self.invite(), {**self.invite('S1'), 'type': 'seriesMaster', **call}, occurrence)
        self.assertIsNone(video_links.join_link(self.event_rows()['i1']['metadata']))
        self.assertEqual(video_links.join_link(self.event_rows()['o1']['metadata']), link)
        self.sync_at('2099-01-02T01:00:00+00:00', self.invite(**call))  # one kept without it gets it, and isn't reviewed again
        self.assertEqual((video_links.join_link(self.event_rows()['i1']['metadata']), self.event_rows()['i1']['version']), (link, 1))
        odd = ms_graph.calendar_item(self.invite(onlineMeeting={'joinUrl': 'javascript:alert(1)'}), 'alex@acme.test')
        self.assertNotIn('hangoutLink', odd)

    def test_a_past_meeting_edited_in_outlook_stays_and_one_in_the_window_goes(self):
        """Graph's event delta also answers @removed for an event outside its days that was added, deleted or updated."""
        self.sync_at('2099-01-01T00:00:00+00:00', self.invite('past', day=3), self.invite('soon', day=20))
        self.sync_at('2099-01-15T00:00:00+00:00', self.invite('soon', day=20))  # the days read moved on: Jan 3 is before them
        gone = {'@removed': {'reason': 'deleted'}}
        self.sync_at('2099-01-15T00:10:00+00:00', {'id': 'past', **gone}, {'id': 'soon', **gone})
        rows = self.event_rows()
        self.assertEqual((rows['past']['deleted'], rows['past']['title'], rows['past']['metadata']['status']), (0, 'Pilot review', 'confirmed'))
        self.assertIn('The numbers', rows['past']['body'])
        self.assertEqual(rows['soon']['deleted'], 1)

    def test_answers_read_for_the_first_time_never_have_kept_meetings_reviewed_again(self):
        told = {'isOrganizer': False, 'responseStatus': {'response': 'accepted'}}
        group = {'attendees': [{'emailAddress': {'address': 'team@acme.test', 'name': 'Team'}, 'status': {'response': 'none'}}]}
        alone = {'attendees': []}
        invites = lambda **more: [self.invite('i1', **more), self.invite('i2', **group, **more), self.invite('i3', **alone, **more)]
        self.sync_at('2099-01-01T00:00:00+00:00', *invites())  # as an older version read them: nothing said about the owner
        self.sync_at('2099-01-02T01:00:00+00:00', *invites(**told))
        rows = self.event_rows()
        for row in rows.values():
            self.assertEqual(row['version'], 1)
            self.assertEqual([a['responseStatus'] for a in row['metadata']['attendees'] if a.get('self')], ['accepted'])
        self.sync_at('2099-01-03T02:00:00+00:00', *invites(**told))  # read once more: still the same
        self.assertEqual({r['version'] for r in self.event_rows().values()}, {1})
        self.sync_at('2099-01-04T03:00:00+00:00', *invites(isOrganizer=False, responseStatus={'response': 'declined'}))
        self.assertEqual({r['version'] for r in self.event_rows().values()}, {2})  # an answer that changes is news, as on Google


class Sending(Base):
    def action(self, **extra):
        value = {'kind': 'email', 'label': 'Send reply', 'account_id': 'acme-outlook', 'to': ['bo@client.test'], 'subject': 'Re: Quote',
                 'body': 'Yes, 10 works.\n\nAlex', 'thread_id': 'AAQkADAwATM0MDAAMS1iZDZi+LTI5=', 'in_reply_to': '<m1@client.test>', **extra}
        return n.validate(value, self.config, ['acme-outlook'])

    def test_an_outlook_reply_validates_without_a_signature_and_goes_out_from_a_draft(self):
        action = self.action()
        self.assertEqual((action['from'], action['signature'], action['snooze_days']), ('alex@acme.test', True, 3))
        self.fake.sent_html = [SENT_SIGNED.format(n) for n in range(4)]
        email = n.EmailTransport(self.config, sources.credential, sources.gog_read)
        with self.assertRaisesRegex(ValueError, 'Outlook is connected read-only'):
            email.preflight(action)
        self.fake.granted |= {'Mail.ReadWrite', 'Mail.Send'}
        email.preflight(action)
        job = {'rfc_message_id': '<job-1@acme.test>'}
        result = email.send(action, job)
        draft = self.fake.messages[result['message_id']]
        self.assertEqual(draft['parentFolderId'], SENT)
        sent = base64.b64decode(next(c[3] for c in self.fake.calls if c[0] == 'POST' and c[1] == G + '/me/messages')).decode()
        self.assertIn('In-Reply-To: <m1@client.test>', sent)
        self.assertIn('Message-ID: <job-1@acme.test>', sent)
        self.assertIn('Alex Smith', sent)  # the signature found in the sent mail, below the body
        self.assertEqual(signatures.get(self.config, 'acme-outlook')['source'], 'detected')
        self.assertEqual(email.reconcile(action, job), {'message_id': result['message_id']})
        original_time = '2026-10-21T08:00:00Z'
        self.fake.add('original', INBOX, original_time, original_time, conversation=action['thread_id'])
        self.assertNotEqual(draft['conversationId'], action['thread_id'])  # a MIME reply may land in another conversation
        snooze = n.ThreadSnooze(self.config, sources.credential, sources.gog_read)
        self.assertEqual(snooze.snooze('acme-outlook', action['thread_id'], draft['id']), 'snoozed')
        self.assertEqual(self.fake.messages['original']['parentFolderId'], SNOOZED)
        self.fake.fail['POST /me/messages'] = 400
        self.assertEqual(email.send(action, job), {'rejected': 400})
        self.fake.fail = {'POST /me/messages/draft-0/send': 500}  # the next draft after clearing
        self.fake.messages.clear()
        self.assertEqual(email.send(action, {'rfc_message_id': '<job-2@acme.test>'}), {})  # unknown: never sent twice
        self.fake.fail = {'POST /me/messages': 503}
        self.assertEqual(email.send(action, job), {'not_sent': True})  # no draft, so nothing went out: tried again later

    def test_a_gmail_style_thread_id_rule_still_holds_for_gmail(self):
        self.config['accounts'].append({'id': 'acme-gmail', 'service': 'gmail', 'transport': 'broker', 'email': 'alex@acme.test', 'boundary': 'work:Acme'})
        with self.assertRaisesRegex(ValueError, 'Save again without thread_id'):
            n.validate({'kind': 'email', 'account_id': 'acme-gmail', 'to': ['bo@client.test'], 'subject': 'Re', 'body': 'x',
                        'thread_id': 'AAQk+=', 'in_reply_to': '<m1@client.test>'}, self.config, ['acme-gmail'])


class ReplyInItsConversation(Base):
    """A reply goes into the conversation of the email it answers: createReply on that email when it is in this
    mailbox, the MIME draft with In-Reply-To and References when it isn't (seen by an owner, 2026-10-30)."""

    def setUp(self):
        super().setUp()
        self.fake.granted |= {'Mail.ReadWrite', 'Mail.Send'}
        self.fake.sent_html = [SENT_SIGNED.format(i) for i in range(3)]
        self.fake.add('in1', INBOX, '2099-01-01T08:00:00Z', '2099-01-01T08:00:00Z', conversation='conv-9', internet_id='<m1@client.test>')

    def email(self, account_id='acme-outlook'):
        return {'metadata': json.dumps({'from': 'Bo <bo@client.test>', 'to': 'alex@acme.test', 'message-id': '<m1@client.test>',
                                        'thread_id': 'conv-9' if account_id == 'acme-outlook' else 'beef01', 'labels': ['INBOX']}),
                'account_id': account_id, 'source_id': 'in1' if account_id == 'acme-outlook' else 'g1', 'title': 'Quote'}

    def reply(self, rows, allowed=('acme-outlook',)):
        replied = machine_app_card_actions.replied_to(rows)
        value = {'kind': 'email', 'label': 'Send reply', 'account_id': 'acme-outlook', 'to': ['bo@client.test'],
                 'subject': 'Re: Quote', 'body': 'Yes, 10 works.\n\nAlex'}
        return n.validate(n.fill_reply(value, replied), self.config, list(allowed), replied=replied)

    def posted(self, path):
        return [c for c in self.fake.calls if c[0] == 'POST' and c[1] == G + path]

    def test_a_reply_in_the_same_mailbox_goes_out_with_create_reply(self):
        action = self.reply([self.email()])
        self.assertEqual((action['in_reply_to'], action['thread_id'], action['reply_to_id']), ('<m1@client.test>', 'conv-9', 'in1'))
        email = n.EmailTransport(self.config, sources.credential, sources.gog_read)
        email.preflight(action)
        result = email.send(action, {'rfc_message_id': '<job-1@acme.test>'})
        self.assertEqual(result['rfc_message_id'], f"<{result['message_id']}@outlook.test>")  # Outlook's own, kept on the job
        sent = self.fake.messages[result['message_id']]
        self.assertEqual((sent['parentFolderId'], sent['conversationId']), (SENT, 'conv-9'))
        self.assertEqual((sent['_reply']['subject'], sent['_reply']['toRecipients']), ('Re: Quote', [{'emailAddress': {'address': 'bo@client.test'}}]))
        self.assertIn('Yes, 10 works.', sent['_reply']['body']['content'])
        self.assertIn('Alex Smith', sent['_reply']['body']['content'])  # the signature found in the sent mail
        self.assertEqual(self.posted('/me/messages'), [])  # never a new message

    def test_snooze_confirms_the_reply_after_it_is_moved_out_of_sent_items(self):
        action = self.reply([self.email()])
        # The original arrived before the reply draft's send time in FakeGraph.
        self.fake.messages['in1']['receivedDateTime'] = '2026-10-21T08:00:00Z'
        email = n.EmailTransport(self.config, sources.credential, sources.gog_read)
        result = email.send(action, {'rfc_message_id': '<job-1@acme.test>'})
        sent = self.fake.messages[result['message_id']]
        self.assertEqual(sent['parentFolderId'], SENT)
        sent['parentFolderId'] = 'f-archive'
        snooze = n.ThreadSnooze(self.config, sources.credential, sources.gog_read)
        self.assertEqual(snooze.snooze('acme-outlook', action['thread_id'], sent['id']), 'snoozed')
        self.assertEqual((self.fake.messages['in1']['parentFolderId'], sent['parentFolderId']), (SNOOZED, 'f-archive'))

    def test_files_go_on_the_reply_draft_and_a_failed_one_leaves_no_draft(self):
        root = Path(self.temp.name)
        (root / 'files').mkdir()
        (root / 'files' / 'receipt.pdf').write_bytes(b'%PDF receipt')
        self.config.update(attachment_sources=[str(root / 'files')], attachment_dir=str(root / 'store'))
        action = self.reply([self.email()])
        action = {**action, 'attachments': n.store_attachments([str(root / 'files' / 'receipt.pdf')], self.config)}
        email = n.EmailTransport(self.config, sources.credential, sources.gog_read)
        result = email.send(action, {'rfc_message_id': '<job-4@acme.test>'})
        files = self.fake.messages[result['message_id']]['_files']
        self.assertEqual((files[0]['name'], base64.b64decode(files[0]['contentBytes'])), ('receipt.pdf', b'%PDF receipt'))
        self.fake.fail = {f'POST /me/messages/reply-{len(self.fake.messages)}/attachments': 503}
        self.assertEqual(email.send(action, {'rfc_message_id': '<job-5@acme.test>'}), {'not_sent': True})
        self.assertFalse([m for m in self.fake.messages.values() if m['isDraft']])  # the half-filled draft is gone

    def with_files(self, action, *sizes):
        root = Path(self.temp.name) / 'files'
        root.mkdir(exist_ok=True)
        for size in sizes:
            (root / f'f{size}.pdf').write_bytes(bytes(range(256)) * (size // 256) + b'x' * (size % 256))
        self.config.update(attachment_sources=[str(root)], attachment_dir=str(Path(self.temp.name) / 'store'))
        return {**action, 'attachments': n.store_attachments([str(root / f'f{size}.pdf') for size in sizes], self.config)}

    def test_big_files_go_out_with_a_new_email_and_a_reply(self):
        sizes = (2_000_000, 3 * 1024 * 1024, 10_000_000)
        reply = self.with_files(self.reply([self.email()]), *sizes)
        new = {k: v for k, v in reply.items() if k not in ('reply_to_id', 'thread_id', 'in_reply_to', 'references')}
        email = n.EmailTransport(self.config, sources.credential, sources.gog_read)
        for action, start in ((new, 'draft-'), (reply, 'reply-')):
            with self.subTest(start):
                result = email.send(action, {'rfc_message_id': '<job-6@acme.test>'})
                self.assertTrue(result['message_id'].startswith(start))
                sent = self.fake.messages[result['message_id']]
                self.assertEqual(sent['parentFolderId'], SENT)
                self.assertEqual([(f['name'], len(base64.b64decode(f['contentBytes']))) for f in sent['_files']], [(f'f{s}.pdf', s) for s in sizes])
                self.assertEqual(base64.b64decode(sent['_files'][2]['contentBytes'])[:256 * 20000], bytes(range(256)) * 20000)

    def test_a_failed_upload_deletes_the_draft_and_nothing_goes(self):
        reply = self.with_files(self.reply([self.email()]), 4_000_000)
        new = {k: v for k, v in reply.items() if k not in ('reply_to_id', 'thread_id', 'in_reply_to', 'references')}
        email = n.EmailTransport(self.config, sources.credential, sources.gog_read)
        for action in (new, reply):
            for status, result in ((413, {'rejected': 413}), (503, {'not_sent': True})):
                self.fake.fail = {'PUT': status}
                self.assertEqual(email.send(action, {'rfc_message_id': '<job-7@acme.test>'}), result)
                self.assertEqual(set(self.fake.messages), {'in1'})
        self.assertFalse([c for c in self.fake.calls if c[1].endswith('/send')])

    def test_a_reply_whose_answer_got_lost_is_found_by_outlooks_own_message_id(self):
        action, kept = self.reply([self.email()]), []
        email = n.EmailTransport(self.config, sources.credential, sources.gog_read)

        def keep(message_id):
            self.assertFalse([c for c in self.fake.calls if c[1].endswith('/send')])  # known before anything can go
            kept.append(message_id)
        answer = self.fake.answer

        def lost(verb, path, query, data):
            out = answer(verb, path, query, data)
            if path.endswith('/send'):
                raise TimeoutError
            return out
        with mock.patch.object(self.fake, 'answer', lost):
            self.assertEqual(email.send(action, {'rfc_message_id': '<job-8@acme.test>'}, keep_id=keep), {})
        sent, = [m for m in self.fake.messages.values() if m['parentFolderId'] == SENT]
        self.assertEqual(kept, [sent['internetMessageId']])
        self.assertEqual(email.reconcile(action, {'rfc_message_id': kept[0]}), {'message_id': sent['id']})
        # Its id couldn't be kept: it doesn't go, and no draft stays behind
        self.fake.messages = {'in1': self.fake.messages['in1']}
        self.assertEqual(email.send(action, {'rfc_message_id': '<job-9@acme.test>'}, keep_id=mock.Mock(side_effect=OSError)), {'not_sent': True})
        self.assertEqual(set(self.fake.messages), {'in1'})

    def test_an_original_gone_from_the_mailbox_still_threads_by_its_headers(self):
        action = self.reply([self.email()])
        del self.fake.messages['in1']
        result = n.EmailTransport(self.config, sources.credential, sources.gog_read).send(action, {'rfc_message_id': '<job-2@acme.test>'})
        self.assertTrue(result['message_id'].startswith('draft-'))
        sent = base64.b64decode(self.posted('/me/messages')[0][3]).decode()
        self.assertIn('In-Reply-To: <m1@client.test>', sent)
        self.assertIn('References: <m1@client.test>', sent)

    def test_a_reply_to_mail_that_came_in_elsewhere_keeps_its_headers_and_says_so(self):
        gmail = {'id': 'acme-gmail', 'service': 'gmail', 'transport': 'broker', 'email': 'alex@acme.example', 'boundary': 'work:Acme'}
        self.config['accounts'].append(gmail)
        action = self.reply([self.email('acme-gmail')], ('acme-gmail', 'acme-outlook'))
        self.assertEqual((action['in_reply_to'], action['reply_elsewhere']), ('<m1@client.test>', 'alex@acme.example'))
        self.assertNotIn('thread_id', action)
        self.assertNotIn('reply_to_id', action)
        result = n.EmailTransport(self.config, sources.credential, sources.gog_read).send(action, {'rfc_message_id': '<job-3@acme.test>'})
        self.assertTrue(result['message_id'].startswith('draft-'))
        self.assertEqual([c for c in self.fake.calls if c[1].endswith('/createReply')], [])
        self.assertIn('In-Reply-To: <m1@client.test>', base64.b64decode(self.posted('/me/messages')[0][3]).decode())


class Snooze(Base):
    def test_snooze_moves_the_inbox_messages_and_wake_brings_them_back_unread(self):
        snooze = n.ThreadSnooze(self.config, sources.credential, sources.gog_read)
        self.fake.add('in1', INBOX, '2099-01-01T08:00:00Z', '2099-01-01T08:00:00Z')
        self.fake.add('out1', SENT, '2099-01-01T09:00:00Z', '2099-01-01T09:00:00Z')
        self.assertEqual(snooze.snooze('acme-outlook', 'conv-1', 'out1'), 'no_permission')
        self.fake.granted |= {'Mail.ReadWrite', 'Mail.Send'}
        self.assertEqual(snooze.snooze('acme-outlook', 'conv-1', 'unknown'), 'sending')  # not listed yet: asked again
        sent = self.fake.messages['out1']
        for folder, draft in [('f-drafts', True), ('f-archive', True), (OUTBOX, False)]:
            sent.update(parentFolderId=folder, isDraft=draft)
            self.assertEqual(snooze.snooze('acme-outlook', 'conv-1', 'out1'), 'sending')
        self.assertEqual(self.fake.messages['in1']['parentFolderId'], INBOX)
        self.assertFalse(self.fake.snoozed)
        sent.update(parentFolderId=SENT, isDraft=False)
        self.assertEqual(snooze.snooze('acme-outlook', 'conv-1', 'out1'), 'snoozed')
        self.assertEqual(self.fake.messages['in1']['parentFolderId'], SNOOZED)
        self.assertEqual(self.fake.messages['out1']['parentFolderId'], SENT)
        self.assertEqual(snooze.wake('acme-outlook', 'conv-1'), 'returned')
        self.assertEqual((self.fake.messages['in1']['parentFolderId'], self.fake.messages['in1']['isRead']), (INBOX, False))
        self.assertEqual(snooze.wake('acme-outlook', 'conv-1'), 'returned')  # already back: left alone

    def test_large_conversation_checks_the_later_page_before_moving_anything(self):
        self.fake.granted |= {'Mail.ReadWrite', 'Mail.Send'}
        for i in range(51):
            self.fake.add(f'in{i}', INBOX, '2099-01-01T08:00:00Z', '2099-01-01T08:00:00Z')
        self.fake.add('out1', SENT, '2099-01-01T09:00:00Z', '2099-01-01T09:00:00Z')
        self.fake.add('reply', INBOX, '2099-01-01T10:00:00Z', '2099-01-01T10:00:00Z')
        snooze = n.ThreadSnooze(self.config, sources.credential, sources.gog_read)
        self.assertEqual(snooze.snooze('acme-outlook', 'conv-1', 'out1'), 'returned')
        self.assertFalse(self.fake.snoozed)
        del self.fake.messages['reply']
        self.assertEqual(snooze.snooze('acme-outlook', 'conv-1', 'out1'), 'snoozed')
        self.assertEqual(self.fake.messages['in50']['parentFolderId'], SNOOZED)
        self.assertEqual(snooze.wake('acme-outlook', 'conv-1'), 'returned')
        self.assertEqual(self.fake.messages['in50']['parentFolderId'], INBOX)

    def test_an_incomplete_conversation_scan_never_moves_messages(self):
        self.fake.granted |= {'Mail.ReadWrite', 'Mail.Send'}
        self.fake.add('out1', SENT, '2099-01-01T09:00:00Z', '2099-01-01T09:00:00Z')
        for i in range(500):
            self.fake.add(f'in{i}', INBOX, '2099-01-01T08:00:00Z', '2099-01-01T08:00:00Z')
        snooze = n.ThreadSnooze(self.config, sources.credential, sources.gog_read)
        with self.assertRaisesRegex(RuntimeError, 'outlook_conversation_read_failed'):
            snooze.snooze('acme-outlook', 'conv-1', 'out1')
        self.assertFalse(self.fake.snoozed)
        queries = [c for c in self.fake.calls if c[0] == 'GET' and c[1].startswith(G + '/me/messages?')]
        self.assertEqual(len(queries), 10)

    def test_a_reply_already_in_never_gets_hidden_and_keeps_its_read_state(self):
        snooze = n.ThreadSnooze(self.config, sources.credential, sources.gog_read)
        self.fake.granted |= {'Mail.ReadWrite', 'Mail.Send'}
        self.fake.add('in1', INBOX, '2099-01-01T08:00:00Z', '2099-01-01T08:00:00Z')
        self.fake.add('out1', SENT, '2099-01-01T09:00:00Z', '2099-01-01T09:00:00Z')
        self.fake.add('reply', INBOX, '2099-01-01T10:00:00Z', '2099-01-01T10:00:00Z')
        self.assertEqual(snooze.snooze('acme-outlook', 'conv-1', 'out1'), 'returned')
        self.assertFalse(self.fake.snoozed)
        del self.fake.messages['reply']
        snooze.snooze('acme-outlook', 'conv-1', 'out1')
        self.fake.add('reply', INBOX, '2099-01-02T10:00:00Z', '2099-01-02T10:00:00Z')
        snooze.wake('acme-outlook', 'conv-1')
        self.assertEqual((self.fake.messages['in1']['parentFolderId'], self.fake.messages['in1']['isRead']), (INBOX, True))


class Signatures(Base):
    def test_cleaning_keeps_formatting_and_drops_anything_active(self):
        cleaned = signatures.clean('<script>alert(1)</script><b onclick="x()">Alex</b><a href="javascript:x()">a</a>'
                                   '<img src="http://plain.test/t.png"><img src="cid:logo"><div style="background:url(x)">t</div><iframe>in</iframe>')
        self.assertEqual(cleaned, '<b>Alex</b><a>a</a><img><img src="cid:logo"><div>t</div>')

    def test_dropped_void_elements_do_not_swallow_the_signature(self):
        for tag in ('meta', 'link', 'base', 'input', 'embed'):
            self.assertEqual(signatures.clean(f'<{tag}><b>Alex</b>'), '<b>Alex</b>')
        self.assertEqual(signatures.clean('<head><meta></head><body>Alex</body>'), 'Alex')
        self.assertEqual(signatures.clean('<script/><b>Alex</b>'), '<b>Alex</b>')

    def test_found_only_when_it_repeats_and_without_the_closing(self):
        plain = [f'<div>Note {n}.</div><div>Cheers,</div><div>Alex</div><div><b>Alex Smith</b></div><div>Acme</div>'
                 '<div id="appendonsend"></div><div>quoted <b>Someone Else</b></div>' for n in range(3)]
        self.assertEqual(signatures.detect(plain, 'Alex'), '<div><b>Alex Smith</b></div><div>Acme</div>')
        self.assertEqual(signatures.detect(plain[:2], 'Alex'), '')  # twice is not enough
        self.assertIn('Alex Smith', signatures.detect([SENT_SIGNED.format(n) for n in range(3)], 'Alex'))
        self.assertNotIn('steal', signatures.detect([SENT_SIGNED.format(n) for n in range(3)], 'Alex'))

    def test_the_owners_own_is_never_replaced_and_overrides_gmail(self):
        signatures.save(self.config, 'acme-outlook', '<b>Mine</b>', 'owner')
        self.assertEqual(signatures.save(self.config, 'acme-outlook', '<b>Found</b>', 'detected')['html'], '<b>Mine</b>')
        gmail = {'id': 'acme-gmail', 'service': 'gmail', 'transport': 'broker', 'email': 'alex@acme.test', 'boundary': 'work:Acme'}
        self.config['accounts'].append(gmail)
        reads = []
        email = n.EmailTransport(self.config, sources.credential, lambda *args: reads.append(args) or {'signature': '<i>Gmail</i>'})
        action = {'kind': 'email', 'account_id': 'acme-gmail', 'from': 'alex@acme.test', 'signature': True}
        self.assertEqual(email.signature(action, gmail), '<i>Gmail</i>')  # empty: Gmail's own
        signatures.save(self.config, 'acme-gmail', '<b>Override</b>', 'owner')
        email.signatures.clear()
        self.assertEqual(email.signature(action, gmail), '<b>Override</b>')
        self.assertEqual(len(reads), 1)
        self.assertEqual(email.signature({**action, 'signature': False}, gmail), '')

    def settings_app(self, read):
        app = types.SimpleNamespace(config=self.config, mail_read=read)
        for name in ('mailbox_signature', 'signature_view', 'signature_action'):
            setattr(app, name, getattr(machine_main.App, name).__get__(app))
        return app

    def test_settings_imports_each_mailboxs_own_cleaned_and_keeps_the_owners(self):
        gmail = {'id': 'acme-gmail', 'service': 'gmail', 'transport': 'broker', 'email': 'alex@acme.test', 'boundary': 'work:Acme'}
        self.config['accounts'].append(gmail)
        reads = []
        app = self.settings_app(lambda *args: reads.append(args) or {'signature': '<b onclick="x()">Alex</b><script>steal()</script><img src="http://plain.test/t.png">'})
        found = app.signature_action('detect_signature', {'account_id': 'acme-gmail'})
        self.assertEqual((found['html'], found['found'], found['source']), ('<b>Alex</b><img>', True, 'imported'))
        self.assertEqual(reads[0][4:], ('gmail.users.settings.sendAs.get', {'userId': 'me', 'sendAsEmail': 'alex@acme.test'},
                                        'https://www.googleapis.com/auth/gmail.readonly'))  # the read-only scope it already has
        self.assertEqual(signatures.get(self.config, 'acme-gmail')['source'], 'imported')
        # Outlook: from the sent mail, through Graph (no send).
        self.fake.sent_html = [SENT_SIGNED.format(n) for n in range(3)]
        found = app.signature_action('detect_signature', {'account_id': 'acme-outlook'})
        self.assertIn('Alex Smith', found['html']); self.assertNotIn('steal', found['html'])
        self.assertEqual(signatures.get(self.config, 'acme-outlook')['source'], 'detected')
        self.assertFalse([c for c in self.fake.calls if c[0] == 'POST' and c[1].startswith(G)])  # read only: nothing sent
        # The owner's own stays through an import, is cleaned when saved, and "Use mailbox signature" brings Gmail's back.
        app.signature_action('set_signature', {'account_id': 'acme-gmail', 'html': '<i>Mine</i><script>x()</script>'})
        self.assertEqual(signatures.get(self.config, 'acme-gmail'), {**signatures.get(self.config, 'acme-gmail'), 'html': '<i>Mine</i>', 'source': 'owner'})
        app.signature_action('detect_signature', {'account_id': 'acme-gmail'})
        self.assertEqual(signatures.get(self.config, 'acme-gmail')['html'], '<i>Mine</i>')
        # One pasted from Outlook: longer than what is kept, all of it Word markup that cleaning drops; saved whole.
        word = ('<!--[if gte mso 9]><xml><o:OfficeDocumentSettings><o:AllowPNG/></o:OfficeDocumentSettings></xml><![endif]-->'
                '<p class="MsoNormal x_MsoNormal" lang="EN-US"><span class="x_MsoHyperlink"><o:p>&nbsp;</o:p></span></p>') * 150 + '<b>Alex Smith</b>'
        self.assertGreater(len(word), signatures.MAX_HTML)
        app.signature_action('set_signature', {'account_id': 'acme-outlook', 'html': word})
        self.assertTrue(signatures.get(self.config, 'acme-outlook')['html'].endswith('<b>Alex Smith</b>'))
        with self.assertRaisesRegex(ValueError, 'too long'):  # too long once cleaned: refused, never stored cut short
            app.signature_action('set_signature', {'account_id': 'acme-outlook', 'html': '<b>x</b>' * 3000})
        app.signature_action('set_signature', {'account_id': 'acme-outlook', 'use_mailbox': True})
        view = app.signature_action('set_signature', {'account_id': 'acme-gmail', 'use_mailbox': True})
        self.assertEqual(next(v for v in view if v['account_id'] == 'acme-gmail')['source'], 'imported')
        self.assertEqual(signatures.get(self.config, 'acme-gmail')['html'], '<b>Alex</b><img>')
        # A mailbox that can't be read now says so; nothing is kept.
        signatures.remove(self.config, 'acme-gmail')
        app.mail_read = lambda *args: (_ for _ in ()).throw(sources.SourceError('network'))
        with self.assertRaisesRegex(ValueError, 'Gmail could not be read now'):
            app.signature_action('detect_signature', {'account_id': 'acme-gmail'})
        self.assertIsNone(signatures.get(self.config, 'acme-gmail'))


class Attachments(Base):
    def test_a_preparation_lists_and_saves_outlook_attachments(self):
        self.fake.add('m4', INBOX, '2099-01-01T08:00:00Z', '2099-01-01T08:00:00Z', mime('Invoice', 'bo@client.test', 'alex@acme.test', 'Attached', '<m4@client.test>'))
        self.fake.files = {'a1': {'@odata.type': '#microsoft.graph.fileAttachment', 'id': 'a1', 'name': '../inv.pdf', 'contentType': 'application/pdf',
                                  'size': 6, 'isInline': False, 'data': b'%PDF-1'},
                           'a2': {'@odata.type': '#microsoft.graph.referenceAttachment', 'id': 'a2', 'name': 'Deck', 'size': 0},
                           'a3': {'@odata.type': '#microsoft.graph.itemAttachment', 'id': 'a3', 'name': 'Fwd: older mail', 'size': 900}}
        machine_sources_gmail.sync_gmail(self.store, self.config, self.mail)
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE source_id='m4'").fetchone()[0]
        app = types.SimpleNamespace(config=self.config, store=self.store)
        listed = machine_main.App.mail_attachment(app, {'event_id': event})['attachments']
        self.assertEqual([(x['name'], x['kind']) for x in listed], [('../inv.pdf', 'file'), ('Deck', 'link'), ('Fwd: older mail', 'item')])
        self.assertIn('browser', listed[1]['note'])
        folder = Path(self.temp.name) / 'attachments'
        saved = machine_main.App.mail_attachment(app, {'event_id': event, 'save': 'a1', 'job_id': 'job-1', '_folder': str(folder)})
        self.assertEqual(Path(saved['saved']), folder / 'job-1' / '_inv.pdf')  # no way out of the folder
        self.assertEqual(Path(saved['saved']).read_bytes(), b'%PDF-1')
        with self.assertRaisesRegex(ValueError, 'Only file attachments'):
            machine_main.App.mail_attachment(app, {'event_id': event, 'save': 'a2', 'job_id': 'job-1', '_folder': str(folder)})
        with self.assertRaisesRegex(ValueError, 'job_id'):
            machine_main.App.mail_attachment(app, {'event_id': event, 'save': 'a1', 'job_id': '../x', '_folder': str(folder)})
        self.fake.files['a1']['size'] = n.MAX_ATTACHMENT_BYTES + 1
        with self.assertRaisesRegex(ValueError, '18 MB'):
            machine_main.App.mail_attachment(app, {'event_id': event, 'save': 'a1', 'job_id': 'job-1', '_folder': str(folder)})
        with self.assertRaisesRegex(ValueError, 'Gmail or Outlook mailbox'):
            machine_main.App.mail_attachment(app, {'account_id': 'acme-outlook-calendar', 'message_id': 'm4'})


class BriefLinks(Base):
    def test_outlook_mail_opens_in_outlook_on_the_web(self):
        self.assertEqual(ms_graph.open_link(self.mail, 'AA/k='), 'https://outlook.office.com/mail/deeplink/read/AA%2Fk%3D')
        self.assertEqual(ms_graph.open_link({'email': 'sam@hotmail.co.uk'}, 'AA'), 'https://outlook.live.com/mail/0/deeplink/read/AA')
        self.assertEqual(ms_graph.open_link(self.mail, 'AA', 'https://outlook.office365.com/owa/?ItemID=AA'), 'https://outlook.office365.com/owa/?ItemID=AA')
        self.assertFalse(ms_graph.personal({'email': 'sam@live.nation.test'}))
        self.fake.add('m1', INBOX, '2099-01-01T08:00:00Z', '2099-01-01T08:00:00Z', mime('Quote', 'Bo <bo@client.test>', 'alex@acme.test', 'Hi', '<m1@client.test>'))
        machine_sources_gmail.sync_gmail(self.store, self.config, self.mail)
        opener = fleet.Fleet.brief_opener(types.SimpleNamespace(config=self.config, connect=self.store.connect))
        self.assertEqual(opener('client.test'), 'https://outlook.office365.com/owa/?ItemID=m1')
        self.assertTrue(opener('other.test').startswith('https://mail.google.com/'))
        view = {'unanswered': [{'org': 'Client', 'domain': 'client.test', 'count': 1, 'since': '2099-01-01', 'who': ['You'], 'shared': ['sales']}]}
        items = fleet.brief_items(view, fleet.dt.date(2099, 1, 5), (), opener)
        self.assertEqual(items[0]['open'], 'https://outlook.office365.com/owa/?ItemID=m1')
        self.assertTrue(fleet.brief_items(view, fleet.dt.date(2099, 1, 5))[0]['open'].startswith('https://mail.google.com/'))


class OtherCalendars(Base):
    def test_a_shared_calendar_has_its_own_delta_or_is_read_whole(self):
        shared = {**self.cal, 'id': 'acme-team-calendar', 'calendar_id': 'team'}
        self.fake.calendars = {'team': [{'value': [], '@odata.deltaLink': G + '/me/calendars/team/calendarView/delta?$deltatoken=t1'},
                                        {'value': [], '@odata.deltaLink': G + '/me/calendars/team/calendarView/delta?$deltatoken=t2'}],
                               'other': [404]}
        first = ms_graph.calendar_call(self.config, sources.credential, shared, 'events.list', {'timeMin': '2099-01-01T00:00:00Z', 'timeMax': '2099-02-01T00:00:00Z'})
        self.assertEqual(first['nextSyncToken'], G + '/me/calendars/team/calendarView/delta?$deltatoken=t1')
        again = ms_graph.calendar_call(self.config, sources.credential, shared, 'events.list', {'syncToken': first['nextSyncToken']})
        self.assertEqual(again['nextSyncToken'], G + '/me/calendars/team/calendarView/delta?$deltatoken=t2')
        with self.assertRaises(ms_graph.GraphError):  # another calendar's link is never followed
            ms_graph.calendar_call(self.config, sources.credential, {**shared, 'calendar_id': 'other'}, 'events.list', {'syncToken': first['nextSyncToken']})
        whole = ms_graph.calendar_call(self.config, sources.credential, {**shared, 'calendar_id': 'other'}, 'events.list',
                                       {'timeMin': '2099-01-01T00:00:00Z', 'timeMax': '2099-02-01T00:00:00Z'})
        self.assertEqual(whole['nextSyncToken'], 'none')  # no delta for this one: read whole each round
        with self.assertRaises(ms_graph.GraphError) as caught:
            ms_graph.calendar_call(self.config, sources.credential, shared, 'events.list', {'syncToken': 'none'})
        self.assertEqual(caught.exception.status, 410)


class OwnApp(unittest.TestCase):
    """Self-hosted: the owner's own app registration, a device-code sign-in, and a rotating refresh token."""

    def setUp(self):
        ms_graph._tokens.clear(); ms_graph._folders.clear(); ms_graph._identities.clear()
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'microsoft-alex-acme-test'
        self.account = {'id': 'acme-outlook', 'service': 'outlook', 'transport': 'graph', 'email': 'alex@acme.test',
                        'credential': 'microsoft-alex-acme-test', 'boundary': 'work:Acme'}
        self.config = {'microsoft_graph': {'client_id': '11111111-2222-3333-4444-555555555555', 'tenant': 'common'},
                       'credentials': {'microsoft-alex-acme-test': str(self.path)}, 'accounts': [self.account]}
        self.posts = []

    def login(self, answers):
        def urlopen(request, timeout=None):
            if request.full_url.startswith(ms_graph.LOGIN):
                form = dict(urllib.parse.parse_qsl(request.data.decode()))
                self.posts.append((request.full_url, form))
                status, body = answers.pop(0)
                if status != 200:
                    raise http_error(request.full_url, status, body)
                return Response(json.dumps(body).encode())
            return Response(json.dumps({'mail': 'alex@acme.test'}).encode())
        return mock.patch.object(ms_graph.urllib.request, 'urlopen', urlopen)

    def test_device_code_sign_in_then_rotating_refresh_tokens(self):
        said = []
        with self.login([(200, {'device_code': 'dc', 'user_code': 'ABCD', 'verification_uri': 'https://microsoft.com/devicelogin', 'interval': 1, 'expires_in': 60}),
                         (400, {'error': 'authorization_pending'}),
                         (200, {'access_token': 'a1', 'refresh_token': 'r1', 'scope': 'https://graph.microsoft.com/Mail.Read https://graph.microsoft.com/User.Read offline_access'})]):
            refresh, granted, who = ms_graph.device_signin(self.config['microsoft_graph'], ['User.Read', 'Mail.Read'], said.append, poll=lambda s: None)
        self.assertEqual((refresh, granted, who), ('r1', {'Mail.Read', 'User.Read'}, 'alex@acme.test'))
        self.assertIn('ABCD', said[0])
        self.assertEqual(self.posts[0][1]['scope'], 'offline_access https://graph.microsoft.com/User.Read https://graph.microsoft.com/Mail.Read')
        ms_graph.save_signin(self.path, refresh, granted)
        self.assertEqual(self.path.stat().st_mode & 0o777, 0o600)
        with self.login([(200, {'access_token': 'a2', 'refresh_token': 'r2', 'expires_in': 3600, 'scope': 'https://graph.microsoft.com/Mail.Read https://graph.microsoft.com/User.Read'})]):
            self.assertEqual(ms_graph.token(self.config, sources.credential, self.account, 'Mail.Read'), 'a2')
        self.assertEqual(self.posts[-1][1]['refresh_token'], 'r1')
        self.assertEqual(json.loads(self.path.read_text())['refresh_token'], 'r2')  # rotated, saved
        with self.assertRaises(ms_graph.GraphError) as caught:
            ms_graph.token(self.config, sources.credential, self.account, 'Mail.Send')
        self.assertEqual(caught.exception.category, 'microsoft_scope_not_granted')
        ms_graph._tokens.clear()
        with self.login([(400, {'error': 'invalid_grant'})]):
            with self.assertRaises(ms_graph.GraphError) as caught:
                ms_graph.token(self.config, sources.credential, self.account, 'Mail.Read')
        self.assertTrue(caught.exception.category.startswith('outlook:microsoft_signin_expired'))
        self.assertEqual(caught.exception.retry_after, 3600)

    def test_an_organization_s_rules_on_an_own_app(self):
        ms_graph.save_signin(self.path, 'r1', ['User.Read'])
        blocked = (400, {'error': 'invalid_grant', 'suberror': 'message_only', 'error_codes': [53003]})
        with self.login([blocked]), self.assertRaises(ms_graph.GraphError) as caught:
            ms_graph.token(self.config, sources.credential, self.account, 'User.Read')
        self.assertEqual((caught.exception.category, caught.exception.retry_after), ('microsoft_signin_blocked', 900))
        self.assertEqual(ms_graph._saved(self.path)['refresh_token'], 'r1')  # kept: it works again once allowed
        with self.login([(200, {'device_code': 'dc', 'user_code': 'ABCD', 'interval': 1, 'expires_in': 60}), blocked]), \
                self.assertRaises(ms_graph.GraphError) as caught:
            ms_graph.device_signin(self.config['microsoft_graph'], ['User.Read'], lambda line: None, poll=lambda s: None)
        self.assertEqual(caught.exception.category, 'microsoft_signin_blocked')

    def test_owner_reconnect_wins_over_inflight_refresh(self):
        ms_graph.save_signin(self.path, 'old-refresh', ['User.Read'])
        started, finished = threading.Event(), threading.Event()
        blocked, workers = [], []
        def reconnect():
            started.set()
            ms_graph.save_signin(self.path, 'owner-reconnect', ['User.Read'])
            finished.set()
        def answer(*args, **kwargs):
            worker = threading.Thread(target=reconnect)
            workers.append(worker)
            worker.start()
            self.assertTrue(started.wait(1))
            blocked.append(not finished.wait(.05))
            return {'access_token': 'test-access', 'refresh_token': 'late-rotation'}
        try:
            with mock.patch.object(ms_graph, '_post_form', side_effect=answer):
                ms_graph._direct(self.config, self.account, 'User.Read')
        finally:
            for worker in workers:
                worker.join(2)
        self.assertEqual(blocked, [True])
        self.assertTrue(finished.is_set())
        self.assertEqual(ms_graph._saved(self.path)['refresh_token'], 'owner-reconnect')

    def test_signin_save_does_not_follow_an_old_temporary_symlink(self):
        elsewhere = Path(self.temp.name) / 'unrelated'
        elsewhere.write_text('leave me')
        self.path.with_name(self.path.name + '.tmp').symlink_to(elsewhere)
        ms_graph.save_signin(self.path, 'new-test-refresh', ['User.Read'])
        self.assertEqual(elsewhere.read_text(), 'leave me')
        self.assertEqual(self.path.stat().st_mode & 0o777, 0o600)

    def test_setup_names_what_is_missing(self):
        self.assertEqual(onboarding.missing(self.config, self.account), 'no microsoft-alex-acme-test credential yet')
        ms_graph.save_signin(self.path, 'r1', {'User.Read', 'Mail.Read'})
        self.assertEqual(onboarding.missing(self.config, self.account), '')
        self.assertEqual(onboarding.missing({**self.config, 'microsoft_graph': {}}, self.account), 'microsoft_graph client_id is not set')
        broker = {**self.account, 'transport': 'broker'}
        self.assertEqual(onboarding.missing({'credentials': {}}, broker), 'microsoft_broker url is not set')
        self.assertEqual(onboarding.label('outlook'), 'Outlook')
        self.assertEqual(onboarding.label('outlook_calendar'), 'Outlook Calendar')
        account = onboarding.new_account({'accounts': [], 'credentials': {}, 'database': str(Path(self.temp.name) / 'x.sqlite')}, 'outlook_calendar')
        self.assertEqual((account['service'], account['calendar_id']), ('outlook_calendar', 'primary'))


if __name__ == '__main__':
    unittest.main()
