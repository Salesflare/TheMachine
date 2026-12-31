"""Docs as a connection (connectors/docs.py): Google Docs and Word, faked end to end. Nothing reaches Google, Microsoft or a
broker. It reads with its own scope only (drive.readonly, Files.Read.All), never Gmail's, and writes one thing: a reply
to a comment, only after the owner's Post on that exact text, only with the separate reply consent."""
import io
import json
from pathlib import Path
import tempfile
import types
import unittest
import urllib.error
import urllib.parse
import zipfile
from unittest.mock import patch

from connectors import docs
from machine.graph import core as graph
import machine.cards as machine_cards
import machine.main as machine_main
import machine.sources.connectors as machine_sources_connectors
from machine.sources import mail_grants
import next_actions as n
import onboarding
from machine.shared_graph import core as shared_graph
from machine.sources import reading as sources
from test_connectors import Response
import test_ux as ux

OWNER = 'owner@acme.example'
NOW = '2026-10-27T10:00:00+00:00'
GMAIL = {'id': 'acme-gmail', 'service': 'gmail', 'email': OWNER, 'transport': 'broker', 'boundary': 'work:Acme'}
OUTLOOK = {'id': 'acme-outlook', 'service': 'outlook', 'email': OWNER, 'transport': 'broker', 'boundary': 'work:Acme'}
ACCOUNT = {**docs.SETUP['account'], 'id': 'acme-docs', 'email': OWNER, 'boundary': 'work:Acme'}
OWNED = {'id': 'doc1', 'name': 'Q4 plan', 'mimeType': docs.DOC_MIME, 'webViewLink': 'https://docs.google.com/document/d/doc1/edit',
         'modifiedTime': '2026-10-27T09:00:00.000Z', 'owners': [{'displayName': 'Owner', 'me': True}],
         'lastModifyingUser': {'displayName': 'Robin Reviewer', 'emailAddress': 'robin@partner.example'}}
SHARED = {'id': 'doc2', 'name': 'Partner brief', 'mimeType': docs.DOC_MIME, 'webViewLink': 'https://docs.google.com/document/d/doc2/edit',
          'modifiedTime': '2026-10-27T08:00:00.000Z', 'sharedWithMeTime': '2026-10-27T07:00:00.000Z',
          'sharingUser': {'displayName': 'Sam Sharer', 'emailAddress': 'sam@partner.example'},
          'owners': [{'displayName': 'Sam Sharer', 'emailAddress': 'sam@partner.example'}]}


def comment(cid, author, text, when='2026-10-27T09:30:00.000Z', replies=(), html=None):
    return {'id': cid, 'author': author, 'content': text, 'htmlContent': html or text, 'createdTime': when, 'modifiedTime': when,
            'quotedFileContent': {'value': 'Launch in week 2'}, 'replies': list(replies)}


ROBIN = {'displayName': 'Robin Reviewer', 'emailAddress': 'robin@partner.example'}
SAM = {'displayName': 'Sam Sharer', 'emailAddress': 'sam@partner.example'}
BUSINESS_DRIVE = 'b!3kq8Yw-JmUeKpZ9xT2vL_aQ7rN1cX4fH6sD0gB5iE8oWuMtRyPzVnCjKlAhGdFsS'  # OneDrive for Business: its own '!'
BUSINESS_ITEM = '01BYE5RZ6QN3ZWBTUFOFD3GSPGOHDJD36K'


class GoogleFake:
    """Google's APIs and the broker, faked. Records every request; only the broker sees a refresh token."""

    def __init__(self, test):
        self.test, self.requests, self.granted = test, [], {docs.READ_SCOPE}
        self.comments = {'doc1': [comment('c1', ROBIN, 'Can we move this to week 3?')],
                         'doc2': [comment('c2', SAM, '+owner@acme.example can you check the numbers?',
                                          html='<a href="mailto:owner@acme.example">+owner@acme.example</a> can you check the numbers?'),
                                  comment('c3', SAM, 'Note to self')]}
        self.suggestions = {'s1': 'week 3'}
        self.replies = []
        self.changes, self.texts = [], {'doc1': b'Q4 plan\nLaunch in week 2.', 'doc2': b'Partner brief\nPrices hold until March.'}

    def respond(self, request, data=None, timeout=None):
        url = urllib.parse.urlsplit(request.full_url)
        query = dict(urllib.parse.parse_qsl(url.query))
        body = json.loads(request.data) if request.data else None
        if url.netloc == 'cp.example':
            self.requests.append(('BROKER', body.get('scope'), None))
            if not body.get('scope'):
                return Response(json.dumps({'scopes': sorted(self.granted)}).encode())
            if body['scope'] not in self.granted:
                raise urllib.error.HTTPError(request.full_url, 403, 'no', {}, io.BytesIO(b''))
            self.test.assertEqual(body['refresh_token'], 'refresh-1')
            return Response(json.dumps({'access_token': 'access', 'expires_in': 3600}).encode())
        self.test.assertIn(url.netloc, ('www.googleapis.com', 'docs.googleapis.com'))
        self.test.assertNotIn('refresh', request.full_url)
        self.requests.append((request.get_method(), url.path, query))
        if url.path == '/drive/v3/files':
            return Response(json.dumps({'files': [SHARED] if 'sharedWithMe = true and trashed' in query['q'] else [OWNED, SHARED]}).encode())
        if url.path.endswith('/comments') and request.get_method() == 'GET':
            return Response(json.dumps({'comments': self.comments[url.path.split('/')[4]]}).encode())
        if url.path == '/v1/documents/doc1':
            runs = [{'textRun': {'content': text, 'suggestedInsertionIds': [sid]}} for sid, text in self.suggestions.items()]
            return Response(json.dumps({'body': {'content': [{'paragraph': {'elements': runs}}]}}).encode())
        if url.path == '/drive/v3/changes/startPageToken':
            return Response(json.dumps({'startPageToken': 'c0'}).encode())
        if url.path == '/drive/v3/changes':  # Drive's changes since the token (machine/sources/doc_pages.py)
            if self.changes and isinstance(self.changes[0], list):  # pages: one a call, the next page's token while more wait
                found, self.changes = self.changes[0], self.changes[1:]
                return Response(json.dumps({'changes': found, **({'nextPageToken': 'p' + str(len(self.requests))} if self.changes
                                                                   else {'newStartPageToken': 'c' + str(len(self.requests))})}).encode())
            found, self.changes = self.changes, []
            return Response(json.dumps({'changes': found, 'newStartPageToken': 'c' + str(len(self.requests))}).encode())
        if url.path.endswith('/export') and url.path.split('/')[4] in self.texts:
            text = self.texts[url.path.split('/')[4]]
            if isinstance(text, tuple):  # (status, Google's reason)
                said = json.dumps({'error': {'errors': [{'reason': text[1]}]}}).encode()
                raise urllib.error.HTTPError(request.full_url, text[0], 'no', text[2] if len(text) > 2 else {}, io.BytesIO(said))
            if isinstance(text, int):
                raise urllib.error.HTTPError(request.full_url, text, 'gone', {}, io.BytesIO(b'{}'))
            return Response(text)
        if url.path.startswith('/drive/v3/files/') and url.path.count('/') == 4 and url.path.split('/')[4] in self.texts:
            file_id = url.path.split('/')[4]
            return Response(json.dumps({**(SHARED if file_id == 'doc2' else OWNED), 'id': file_id}).encode())
        if url.path == '/drive/v3/files/doc1/comments/c1' and request.get_method() == 'GET':
            return Response(json.dumps({'id': 'c1', 'replies': self.replies}).encode())
        if url.path == '/drive/v3/files/doc1/comments/c1/replies' and request.get_method() == 'POST':
            self.test.assertEqual(set(body), {'content'})
            reply = {'id': 'r' + str(len(self.replies) + 1), 'author': {'me': True}, 'content': body['content'], 'createdTime': NOW}
            self.replies.append(reply)
            return Response(json.dumps(reply).encode())
        raise AssertionError('unexpected request ' + request.full_url)

    def writes(self):
        return [r for r in self.requests if r[0] == 'POST']


def helpers_for(now=NOW):
    return types.SimpleNamespace(SourceError=sources.SourceError, now=lambda: now, iso=machine_sources_connectors.CONNECTOR_HELPERS.iso,
                                 credential=lambda config, name: 'machine-token' if name in ('google-broker', 'microsoft-broker') else 1 / 0)


class Google(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = machine_main.Store(Path(tmp.name) / 'events.sqlite')
        self.config = {'database': str(Path(tmp.name) / 'events.sqlite'), 'google_broker': {'url': 'https://cp.example/api/google/token'},
                       'accounts': [GMAIL, ACCOUNT]}
        mail_grants.put(self.config, 'google', OWNER, 'refresh-1')
        from machine.sources import google_api
        google_api._tokens.clear()
        self.fake = GoogleFake(self)
        patch('urllib.request.OpenerDirector.open', side_effect=self.fake.respond).start()
        self.addCleanup(patch.stopall)

    def events(self):
        with self.store.connect() as db:
            return [dict(r) | {'metadata': json.loads(r['metadata'])} for r in db.execute('SELECT * FROM events ORDER BY id')]

    def test_comments_mentions_and_shares_come_in_once_with_the_docs_scope_only(self):
        docs.sync(self.store, self.config, ACCOUNT, helpers_for())
        found = {(e['kind'], e['metadata'].get('comment_id')) for e in self.events()}
        # a comment on the owner's doc, the @mention on someone else's, the share; not a comment on another's doc that
        # doesn't mention them, and no suggestion on the first run (it only learns what is already there)
        self.assertEqual(found, {('docs.comment', 'c1'), ('docs.mention', 'c2'), ('docs.shared', None)})
        mention = next(e for e in self.events() if e['kind'] == 'docs.mention')
        self.assertEqual((mention['title'], mention['metadata']['from'], mention['metadata']['source_url']),
                         ('Partner brief', 'Sam Sharer <sam@partner.example>', 'https://docs.google.com/document/d/doc2/edit?disco=c2'))
        self.assertIn('On: “Launch in week 2”', mention['body'])
        asked = {r[1] for r in self.fake.requests if r[0] == 'BROKER' and r[1]}
        self.assertEqual(asked, {docs.READ_SCOPE})  # never a Gmail scope, never drive (write)
        self.assertEqual(self.fake.writes(), [])
        self.assertTrue(all(r[0] in ('GET', 'BROKER') for r in self.fake.requests))
        # the next run: nothing twice, and a new suggestion on the owner's doc comes in
        self.fake.suggestions['s2'] = 'and week 4'
        docs.sync(self.store, self.config, ACCOUNT, helpers_for('2026-10-27T10:15:00+00:00'))
        suggestion = [e for e in self.events() if e['kind'] == 'docs.suggestion']
        self.assertEqual(len(self.events()), 4)
        self.assertEqual(len(suggestion), 1)
        self.assertIn('1 new suggested edit on “Q4 plan”, by Robin Reviewer', suggestion[0]['body'])
        self.assertIn('Add: and week 4', suggestion[0]['body'])

    def test_a_comment_edited_since_moves_to_the_newest_end_so_the_trim_keeps_it(self):
        docs.sync(self.store, self.config, ACCOUNT, helpers_for())
        self.fake.comments['doc1'] = [comment('c1', ROBIN, 'Can we move this to week 4?', when='2026-10-27T10:10:00.000Z')]
        docs.sync(self.store, self.config, ACCOUNT, helpers_for('2026-10-27T10:15:00+00:00'))
        seen = self.store.checkpoint(ACCOUNT['id'])['seen']
        self.assertEqual(list(seen)[-1], docs.short_id('doc1', 'c1', ''))

    def test_an_active_doc_first_marked_long_ago_keeps_its_suggestions_past_200_docs(self):
        docs.sync(self.store, self.config, ACCOUNT, helpers_for())
        state = self.store.checkpoint(ACCOUNT['id'])
        state['suggested'] = {'doc1': state['suggested']['doc1'], **{f'other{i}': [] for i in range(200)}}  # doc1 oldest
        self.store.commit_page(ACCOUNT['id'], state, [])
        self.fake.suggestions['s2'] = 'and week 4'
        docs.sync(self.store, self.config, ACCOUNT, helpers_for('2026-10-27T10:15:00+00:00'))
        docs.sync(self.store, self.config, ACCOUNT, helpers_for('2026-10-27T10:30:00+00:00'))
        suggestions = [e for e in self.events() if e['kind'] == 'docs.suggestion']
        self.assertEqual(len(suggestions), 1)  # s2 once; the old s1 never again as new
        self.assertNotIn('week 3', suggestions[0]['body'])

    def test_google_pages_beyond_40_are_not_skipped(self):
        original = self.fake.respond
        def pages(request, data=None, timeout=None):
            url = urllib.parse.urlsplit(request.full_url)
            q = dict(urllib.parse.parse_qsl(url.query))
            if url.path == '/drive/v3/files':
                if 'sharedWithMe = true and trashed' in q['q']:
                    result = {'files': []}
                else:
                    start = int(q.get('pageToken', '0'))
                    result = {'files': [dict(OWNED, id=f'page{i}') for i in range(start, min(start + 40, 45))]}
                    if start == 0:
                        result['nextPageToken'] = '40'
                return Response(json.dumps(result).encode())
            if url.path.startswith('/v1/documents/page'):
                return Response(b'{}')
            if url.path.startswith('/drive/v3/files/page') and url.path.endswith('/comments'):
                return Response(json.dumps({'comments': [comment('c1', ROBIN, f'Check {url.path}')] }).encode())
            return original(request, data, timeout)
        with patch('urllib.request.OpenerDirector.open', side_effect=pages):
            docs.sync(self.store, self.config, ACCOUNT, helpers_for())
            state = self.store.checkpoint(ACCOUNT['id'])
            self.assertFalse(state['coverage_complete'])
            self.assertNotIn('since', state)
            self.assertEqual(len(self.events()), 40)
            self.store = machine_main.Store(Path(self.config['database']))  # collector restart, same committed checkpoint
            docs.sync(self.store, self.config, ACCOUNT, helpers_for('2026-10-27T10:15:00+00:00'))
        self.assertEqual(len(self.events()), 45)
        state = self.store.checkpoint(ACCOUNT['id'])
        self.assertTrue(state['coverage_complete'])
        self.assertEqual(state['since'], NOW)

    def test_shared_with_me_pages_stop_at_the_window_not_the_whole_drive_history(self):
        original, asked = self.fake.respond, []
        def pages(request, data=None, timeout=None):
            url = urllib.parse.urlsplit(request.full_url)
            q = dict(urllib.parse.parse_qsl(url.query))
            if url.path == '/drive/v3/files' and 'sharedWithMe = true and trashed' in q['q']:
                asked.append(q.get('pageToken'))
                old = '2025-01-01T00:00:00.000Z'  # years of shares, newest first: this page already ends before the window
                return Response(json.dumps({'files': [dict(SHARED, id=f's{i}', sharedWithMeTime=old) for i in range(25)],
                                            'nextPageToken': 'older'}).encode())
            if url.path == '/drive/v3/files':
                return Response(b'{"files": []}')
            return original(request, data, timeout)
        with patch('urllib.request.OpenerDirector.open', side_effect=pages):
            docs.sync(self.store, self.config, ACCOUNT, helpers_for())
        self.assertEqual(asked, [None])
        self.assertTrue(self.store.checkpoint(ACCOUNT['id'])['coverage_complete'])

    def test_without_the_docs_consent_it_says_to_connect_google_docs(self):
        self.fake.granted = {'https://www.googleapis.com/auth/gmail.readonly'}
        with self.assertRaises(sources.SourceError) as caught:
            docs.sync(self.store, self.config, ACCOUNT, helpers_for())
        self.assertEqual(caught.exception.category, 'docs_not_connected')
        self.assertEqual(self.events(), [])

    def test_only_the_owners_own_broker_sign_in(self):
        for accounts in ([{**GMAIL, 'transport': 'gog'}], [{**GMAIL, 'shared': {'fleet': 'f1'}}], []):
            config = {**self.config, 'accounts': accounts + [{**ACCOUNT, 'transport': 'gog'}]}
            with self.assertRaises(sources.SourceError) as caught:
                docs.signin(config, {**ACCOUNT, 'transport': 'gog'}, helpers_for())
            self.assertEqual(caught.exception.category, 'docs_no_signin')
        self.assertEqual(onboarding.missing({'accounts': []}, {**ACCOUNT, 'transport': 'gog'}), 'no Google or Microsoft sign-in for this address yet')
        self.assertEqual(onboarding.missing(self.config, ACCOUNT), '')

    def test_reading_a_docs_text(self):
        found = docs.read_text(self.config, ACCOUNT, 'doc1', helpers_for())
        self.assertEqual((found['title'], found['text']), ('Q4 plan', 'Q4 plan\nLaunch in week 2.'))
        export = next(r for r in self.fake.requests if r[1] == '/drive/v3/files/doc1/export')
        self.assertEqual(export[2], {'mimeType': 'text/plain'})

    def test_replies_need_the_separate_reply_consent(self):
        self.assertFalse(docs.replies_on(self.config, ACCOUNT, helpers_for()))
        self.fake.granted.add(docs.REPLY_SCOPE)
        self.assertTrue(docs.replies_on(self.config, ACCOUNT, helpers_for()))
        self.assertFalse(docs.replies_on(self.config, {**ACCOUNT, 'shared': {'fleet': 'f1'}}, helpers_for()))
        self.assertFalse(docs.replies_on({**self.config, 'accounts': [OUTLOOK]}, {**ACCOUNT, 'provider': 'microsoft'}, helpers_for()))


def docx(comments=(), changes=(), mention=None):
    """A small .docx: its comments (with a mailto link for an @mention) and tracked changes."""
    w = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
    r = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
    body = ''.join(f'<w:ins w:id="{i}" w:author="{who}" w:date="2026-10-27T09:00:00Z"><w:r><w:t>{text}</w:t></w:r></w:ins>'
                   for i, who, text in changes)
    notes = ''.join(f'<w:comment w:id="{i}" w:author="{who}" w:date="2026-10-27T09:10:00Z"><w:p>'
                    + (f'<w:hyperlink r:id="rId1"><w:r><w:t>@Owner</w:t></w:r></w:hyperlink>' if mention and i == mention else '')
                    + f'<w:r><w:t> {text}</w:t></w:r></w:p></w:comment>' for i, who, text in comments)
    data = io.BytesIO()
    with zipfile.ZipFile(data, 'w') as z:
        z.writestr('word/document.xml', f'<w:document xmlns:w="{w}"><w:body><w:p><w:r><w:t>Statement of work</w:t></w:r>{body}</w:p></w:body></w:document>')
        z.writestr('word/comments.xml', f'<w:comments xmlns:w="{w}" xmlns:r="{r}">{notes}</w:comments>')
        z.writestr('word/_rels/comments.xml.rels', '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   f'<Relationship Id="rId1" Type="hyperlink" Target="mailto:{OWNER}" TargetMode="External"/></Relationships>')
    return data.getvalue()


class Microsoft(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = machine_main.Store(Path(tmp.name) / 'events.sqlite')
        self.config = {'database': str(Path(tmp.name) / 'events.sqlite'), 'microsoft_broker': {'url': 'https://cp.example/api/microsoft/token'},
                       'accounts': [OUTLOOK, ACCOUNT]}
        mail_grants.put(self.config, 'microsoft', OWNER, 'refresh-1')
        from machine.sources import ms_graph
        ms_graph._tokens.clear()
        self.requests, self.changes, self.retired = [], [], None
        self.file = docx(comments=[('0', 'Robin Reviewer', 'Is this final?')], changes=[('1', 'Robin Reviewer', 'net 30')])
        patch('urllib.request.OpenerDirector.open', side_effect=self.respond).start()
        self.addCleanup(patch.stopall)

    def respond(self, request, data=None, timeout=None):
        url = urllib.parse.urlsplit(request.full_url)
        query = dict(urllib.parse.parse_qsl(url.query))
        if url.netloc == 'cp.example':
            body = json.loads(request.data)
            self.requests.append(('BROKER', body.get('scope')))
            return Response(json.dumps({'access_token': 'access', 'expires_in': 3600}).encode())
        if url.netloc == 'acme-my.sharepoint.com':
            self.assertIsNone(request.get_header('Authorization'))  # a pre-signed link: no token goes along
            self.requests.append(('DOWNLOAD', url.path))
            return Response(self.file)
        self.assertEqual((url.netloc, request.get_method()), ('graph.microsoft.com', 'GET'))
        self.requests.append(('GET', url.path))
        if url.path == '/v1.0/me/drive/sharedWithMe' and self.retired is not None:
            if isinstance(self.retired, int):
                raise urllib.error.HTTPError(request.full_url, self.retired, 'retired', {}, io.BytesIO(b'{}'))
            return Response(json.dumps(self.retired).encode())
        if url.path == '/v1.0/me/drive/sharedWithMe':
            return Response(json.dumps({'value': [{'remoteItem': {
                'id': 'i9', 'name': 'Pricing.xlsx', 'webUrl': 'https://partner.sharepoint.com/x', 'parentReference': {'driveId': 'd9'},
                'lastModifiedDateTime': '2026-10-27T08:00:00Z',
                'shared': {'sharedDateTime': '2026-10-27T08:00:00Z', 'sharedBy': {'user': {'displayName': 'Sam Sharer', 'email': 'sam@partner.example'}}}}}]}).encode())
        if url.path == '/v1.0/me/drive/root/delta':
            if query.get('token') == 'latest':
                return Response(json.dumps({'value': [], '@odata.deltaLink': "https://graph.microsoft.com/v1.0/me/drive/root/delta(token='t1')"}).encode())
            return Response(json.dumps({'value': self.changes, '@odata.deltaLink': "https://graph.microsoft.com/v1.0/me/drive/root/delta(token='t2')"}).encode())
        if url.path == '/v1.0/drives/d1/items/i1':
            return Response(json.dumps({'id': 'i1', 'name': 'SOW.docx', 'size': len(self.file), 'webUrl': 'https://acme-my.sharepoint.com/sow',
                                        'lastModifiedDateTime': '2026-10-27T09:20:00Z',
                                        'lastModifiedBy': {'user': {'displayName': 'Robin Reviewer', 'email': 'robin@partner.example'}},
                                        '@microsoft.graph.downloadUrl': 'https://acme-my.sharepoint.com/download/sow?tempauth=x'}).encode())
        if url.path.startswith('/v1.0/me/drive/root/search('):
            return Response(json.dumps({'value': self.found}).encode())
        if url.path == '/v1.0/drives/d1/items/f1' or urllib.parse.unquote(url.path) == f'/v1.0/drives/{BUSINESS_DRIVE}/items/{BUSINESS_ITEM}':
            return Response(json.dumps(self.found[0] | {'@microsoft.graph.downloadUrl': 'https://acme-my.sharepoint.com/download/f1?tempauth=x'}).encode())
        raise AssertionError('unexpected request ' + request.full_url)

    @staticmethod
    def drive_file(name, **more):
        return {'id': 'f1', 'name': name, 'size': 900, 'webUrl': 'https://acme-my.sharepoint.com/' + name.replace(' ', '%20'),
                'parentReference': {'driveId': 'd1'}, 'lastModifiedDateTime': '2026-10-27T09:20:00Z', 'file': {'mimeType': 'x/y'}, **more}

    def test_a_business_drives_file_id_splits_at_its_second_exclamation_mark(self):
        self.assertEqual(docs.file_parts(BUSINESS_DRIVE + '!' + BUSINESS_ITEM), (BUSINESS_DRIVE, BUSINESS_ITEM))
        self.assertEqual(docs.file_parts('d4648f06c91d9d3d!D4648F06C91D9D3D!54927'), ('d4648f06c91d9d3d', 'D4648F06C91D9D3D!54927'))  # personal
        self.found, self.file = [self.drive_file('SOW.docx')], docx()
        read = docs.read_text(self.config, ACCOUNT, BUSINESS_DRIVE + '!' + BUSINESS_ITEM, helpers_for())
        self.assertIn('Statement of work', read['text'])

    def test_finds_files_of_any_kind_with_the_same_scope(self):
        folder = {k: v for k, v in self.drive_file('Offers').items() if k != 'file'} | {'folder': {'childCount': 2}}
        self.found = [folder] + [self.drive_file(n) for n in ('Offer.pdf', 'Rates.xlsx', 'Deck.pptx', 'SOW.docx', 'Photo.JPG', 'Floor plan')]
        found = docs.find(self.config, ACCOUNT, "Sam's offer", helpers_for())
        self.assertEqual([(d['title'], d['type']) for d in found], [('Offer.pdf', 'pdf'), ('Rates.xlsx', 'xlsx'), ('Deck.pptx', 'pptx'),
                                                                    ('SOW.docx', 'docx'), ('Photo.JPG', 'jpg'), ('Floor plan', 'x/y')])
        self.assertEqual(found[0]['url'], 'https://acme-my.sharepoint.com/Offer.pdf')
        self.assertEqual(found[0]['file_id'], 'd1!f1')
        self.assertIn('/v1.0/me/drive/root/search(q=%27Sam%27%27s%20offer%27)', {p.replace("'", '%27') for _, p in self.requests})
        self.assertEqual({s for k, s in self.requests if k == 'BROKER' and s}, {'Files.Read.All'})
        self.found = [self.drive_file(f'Offer {i}.pdf') for i in range(30)]
        self.assertEqual(len(docs.find(self.config, ACCOUNT, 'offer', helpers_for())), docs.MAX_FOUND)

    def test_reads_word_pdf_and_text_files_and_only_links_the_rest(self):
        from test_file_text import two_pages
        for name, data, text in (('Offer.pdf', two_pages(True), 'Total due: EUR 255.00'), ('SOW.docx', docx(), 'Statement of work'),
                                 ('SOW.docm', docx(), 'Statement of work'), ('rates.csv', b'day,900', 'day,900')):
            self.found, self.file = [self.drive_file(name)], data
            read = docs.read_text(self.config, ACCOUNT, 'd1!f1', helpers_for())
            self.assertIn(text, read['text'])
            self.assertEqual((read['title'], read['url']), (name, 'https://acme-my.sharepoint.com/' + name))
        self.requests.clear()
        for item, why in ((self.drive_file('Rates.xlsx'), 'docs_text_unsupported'), (self.drive_file('setup.exe'), 'docs_text_unsupported'),
                          (self.drive_file('Big.pdf', size=docs.MAX_PDF + 1), 'docs_file_too_large')):
            self.found = [item]
            with self.assertRaises(sources.SourceError) as caught:
                docs.read_text(self.config, ACCOUNT, 'd1!f1', helpers_for())
            self.assertEqual(caught.exception.category, why)
        self.assertNotIn('DOWNLOAD', {k for k, _ in self.requests})  # nothing fetched that it can't read
        self.found, self.file = [self.drive_file('Scan.pdf')], b'%PDF-1.4\nno text'
        with self.assertRaises(sources.SourceError) as caught:
            docs.read_text(self.config, ACCOUNT, 'd1!f1', helpers_for())
        self.assertEqual(caught.exception.category, 'docs_text_unsupported')

    def events(self):
        with self.store.connect() as db:
            return [dict(r) | {'metadata': json.loads(r['metadata'])} for r in db.execute('SELECT * FROM events ORDER BY id')]

    def test_an_expired_word_delta_says_so_instead_of_failing_every_round(self):
        """A 410 is (None, None): the sync lists the drive again, or with the doc_pages flag off starts over from a new
        starting point (test_doc_pages Word)."""
        asked = []

        def call(method, params):
            asked.append(params['token'])
            if params['token'] == 'old-token':
                raise sources.SourceError('docs_microsoft', 410)  # resync required: Microsoft no longer serves it
            return {'value': [{'id': 'i1'}], '@odata.deltaLink': "https://graph.microsoft.com/v1.0/me/drive/root/delta(token='fresh')"}
        me = types.SimpleNamespace(call=call, helpers=types.SimpleNamespace(SourceError=sources.SourceError))
        me.delta = lambda token: docs.Microsoft.delta(me, token)
        self.assertEqual(docs.Microsoft.delta(me, 'old-token'), (None, None))
        self.assertEqual(asked, ['old-token'])
        me.call = lambda method, params: (_ for _ in ()).throw(sources.SourceError('docs_microsoft', 410))
        with self.assertRaises(sources.SourceError):  # a 410 on the starting point itself is no loop
            docs.Microsoft.delta(me, None)

    def test_word_delta_waits_until_all_45_items_are_processed(self):
        changes = [{'id': f'i{i}', 'name': 'SOW.docx', 'parentReference': {'driveId': 'd1'}} for i in range(45)]
        with patch.object(docs.Microsoft, 'shared', return_value=[]), patch.object(docs.Microsoft, 'delta', return_value=(changes, 'next-token')) as delta, \
             patch.object(docs.Microsoft, 'item', return_value={'name': 'SOW.docx', 'lastModifiedDateTime': '2026-10-27T09:30:00Z'}), \
             patch.object(docs.Microsoft, 'download', return_value=self.file):
            docs.sync(self.store, self.config, ACCOUNT, helpers_for())
            state = self.store.checkpoint(ACCOUNT['id'])
            self.assertFalse(state['coverage_complete'])
            self.assertIsNone(state['delta'])
            self.assertEqual(len(state['word_pending']), 5)
            docs.sync(self.store, self.config, ACCOUNT, helpers_for('2026-10-27T10:15:00+00:00'))
            self.assertEqual(delta.call_count, 1)
        state = self.store.checkpoint(ACCOUNT['id'])
        self.assertEqual(state['delta'], 'next-token')
        self.assertTrue(state['coverage_complete'])
        self.assertEqual(len([e for e in self.events() if e['kind'] == 'docs.comment']), 45)

    def test_shares_comments_and_tracked_changes_with_files_read_all_only(self):
        docs.sync(self.store, self.config, ACCOUNT, helpers_for())
        self.assertEqual([e['kind'] for e in self.events()], ['docs.shared'])
        self.assertEqual(self.events()[0]['metadata']['from'], 'Sam Sharer <sam@partner.example>')
        self.changes = [{'id': 'i1', 'name': 'SOW.docx', 'parentReference': {'driveId': 'd1'}}]
        docs.sync(self.store, self.config, ACCOUNT, helpers_for('2026-10-27T10:15:00+00:00'))
        kinds = [e['kind'] for e in self.events()]
        self.assertEqual(kinds, ['docs.shared', 'docs.page', 'docs.comment', 'docs.suggestion'])  # its own text kept by default
        self.assertEqual(self.events()[2]['body'], 'Robin Reviewer: Is this final?')
        self.assertIn('Add: net 30', self.events()[3]['body'])
        self.assertEqual({s for k, s in self.requests if k == 'BROKER' and s}, {'Files.Read.All'})  # tokens; None asks which were granted
        # the same file again: nothing twice
        docs.sync(self.store, self.config, ACCOUNT, helpers_for('2026-10-27T10:30:00+00:00'))
        self.assertEqual(len(self.events()), 4)

    def test_an_active_word_file_first_marked_long_ago_keeps_its_tracked_changes_past_200_files(self):
        docs.sync(self.store, self.config, ACCOUNT, helpers_for())
        self.changes = [{'id': 'i1', 'name': 'SOW.docx', 'parentReference': {'driveId': 'd1'}}]
        docs.sync(self.store, self.config, ACCOUNT, helpers_for('2026-10-27T10:15:00+00:00'))
        state = self.store.checkpoint(ACCOUNT['id'])
        (file_id, marks), = state['suggested'].items()
        state['suggested'] = {file_id: marks, **{f'other{i}': [] for i in range(200)}}  # the file oldest
        self.store.commit_page(ACCOUNT['id'], state, [])
        self.changes = [{'id': 'i1', 'name': 'SOW.docx', 'parentReference': {'driveId': 'd1'}}]
        docs.sync(self.store, self.config, ACCOUNT, helpers_for('2026-10-27T10:30:00+00:00'))  # read again
        kept = self.store.checkpoint(ACCOUNT['id'])['suggested']
        self.assertEqual((list(kept)[-1], len(kept)), (file_id, 200))  # its marks kept, the oldest other one gone
        self.assertEqual(len([e for e in self.events() if e['kind'] == 'docs.suggestion']), 1)

    def asks(self):
        return len([p for k, p in self.requests if p == '/v1.0/me/drive/sharedWithMe'])

    def test_the_retired_shared_list_is_no_problem_of_the_connection(self):
        docs.sync(self.store, self.config, ACCOUNT, helpers_for())
        self.assertEqual([e['kind'] for e in self.events()], ['docs.shared'])
        before = self.events()[0]
        self.changes = [{'id': 'i1', 'name': 'SOW.docx', 'parentReference': {'driveId': 'd1'}}]
        hour = 10
        for gone in ({'value': []}, {}, [], 400, 403, 404, 410, 429, 501, 503):
            hour += 2
            self.retired = gone
            docs.sync(self.store, self.config, ACCOUNT, helpers_for(f'2026-10-{27 + hour // 24}T{hour % 24:02}:15:00+00:00'))
            state = self.store.checkpoint(ACCOUNT['id'])
            self.assertEqual((state['coverage'], state['coverage_complete']), ('Word and OneDrive caught up.', True), gone)
        # the share from before stays as it was, and the owner's own files are read as before
        self.assertEqual([e['kind'] for e in self.events()], ['docs.shared', 'docs.page', 'docs.comment', 'docs.suggestion'])
        self.assertEqual(self.events()[0], before)
        # an outage or a lost consent is still one: the owner's own files say so
        with patch.object(docs.Microsoft, 'delta', side_effect=sources.SourceError('docs_not_connected', 403)), \
                self.assertRaises(sources.SourceError) as caught:
            docs.sync(self.store, self.config, ACCOUNT, helpers_for('2026-10-29T10:15:00+00:00'))
        self.assertEqual(caught.exception.category, 'docs_not_connected')

    def test_a_refused_shared_list_is_asked_again_an_hour_later_and_misses_no_share(self):
        self.retired = {'value': []}
        docs.sync(self.store, self.config, ACCOUNT, helpers_for('2026-10-27T07:30:00+00:00'))
        self.retired = 503
        asked = self.asks()
        for minute in ('08:15', '08:30', '08:45', '09:00'):  # a share comes in at 08:00, while the list fails
            docs.sync(self.store, self.config, ACCOUNT, helpers_for(f'2026-10-27T{minute}:00+00:00'))
        self.assertEqual(self.asks(), asked + 1)
        self.assertEqual(self.events(), [])
        self.retired = None
        docs.sync(self.store, self.config, ACCOUNT, helpers_for('2026-10-27T09:20:00+00:00'))
        self.assertEqual([e['kind'] for e in self.events()], ['docs.shared'])
        self.assertIsNone(self.store.checkpoint(ACCOUNT['id'])['shared_again'])

    def test_docs_alone_reads_with_its_own_sign_in_and_mail_and_calendar_ignore_it(self):
        from machine import own_addresses
        alone = {**ACCOUNT, 'provider': 'microsoft', 'transport': 'broker', 'own_grant': True}
        config = {**self.config, 'accounts': [alone]}  # no Outlook on this Machine at all
        self.assertEqual(docs.signin(config, alone, helpers_for()), {'id': 'acme-docs', 'email': OWNER, 'transport': 'broker'})
        docs.sync(self.store, config, alone, helpers_for())
        self.assertEqual([e['kind'] for e in self.events()], ['docs.shared'])
        self.assertEqual(own_addresses.mail_accounts(config), [])  # no mail or calendar source comes with it
        self.assertEqual({s for k, s in self.requests if k == 'BROKER' and s}, {'Files.Read.All'})  # files only, never Mail

    def test_a_word_mention_and_text(self):
        data = docx(comments=[('0', 'Sam Sharer', 'please look')], mention='0')
        self.assertEqual(docs.word_comments(data)[0]['mailto'], {OWNER})
        self.assertEqual(docs.word_text(docx(changes=[('1', 'R', ' net 30')])), 'Statement of work net 30')
        self.assertEqual(docs.link_token("https://graph.microsoft.com/v1.0/me/drive/root/delta(token='abc')"), 'abc')
        self.assertEqual(docs.link_token('https://graph.microsoft.com/v1.0/me/drive/root/delta?token=xyz&$top=5'), 'xyz')

    def test_a_word_file_with_a_dtd_or_entities_is_refused(self):
        bomb = io.BytesIO()
        with zipfile.ZipFile(bomb, 'w') as z:
            z.writestr('word/document.xml', '<?xml version="1.0"?><!DOCTYPE d [<!ENTITY a "aaaaaaaa"><!ENTITY b "&a;&a;&a;&a;">]>'
                       '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:r><w:t>&b;</w:t></w:r></w:p></w:body></w:document>')
        self.assertEqual(docs.word_text(bomb.getvalue()), '')
        with self.assertRaises(docs.ElementTree.ParseError):
            docs.parse_xml(b'<!DOCTYPE x SYSTEM "file:///etc/passwd"><x/>')

    def test_a_failed_call_names_its_endpoint_without_ids(self):
        from machine.sources import ms_graph
        source = docs.Microsoft(self.config, ACCOUNT, helpers_for())
        with patch.object(ms_graph, 'call', side_effect=ms_graph.GraphError('outlook', 400)), self.assertRaises(sources.SourceError) as raised:
            source.item('d1', 'i1')
        self.assertEqual((str(raised.exception), raised.exception.route), ('docs_microsoft:HTTP_400', '/drives/{drive}/items/{id}'))
        with patch.object(ms_graph, 'call', side_effect=ms_graph.GraphError('outlook', 403)), self.assertRaises(sources.SourceError) as raised:
            source.delta('t1')
        self.assertEqual((raised.exception.category, raised.exception.route), ('docs_not_connected', '/me/drive/root/delta'))

    def test_downloads_only_from_microsofts_file_hosts(self):
        source = docs.Microsoft(self.config, ACCOUNT, helpers_for())
        for link in ('https://evil.example/f', 'http://acme-my.sharepoint.com/f', 'https://sharepoint.com.evil.example/f'):
            with self.assertRaises(sources.SourceError):
                source.download({'@microsoft.graph.downloadUrl': link, 'size': 10})


class People(unittest.TestCase):
    def test_doc_events_link_their_author_like_mail(self):
        owner = types.SimpleNamespace(emails={OWNER}, mine=lambda x: x == OWNER)
        found = graph.touches('docs.mention', {'from': 'Sam Sharer <sam@partner.example>'}, owner, set())
        self.assertEqual(found, [('email:sam@partner.example', 'Sam Sharer', graph.WEIGHTS['them'], 'them')])
        self.assertEqual(graph.touches('docs.comment', {'from': 'Robin Reviewer'}, owner, set()), [])  # no address shown: nobody to link
        self.assertEqual(graph.touches('docs.comment', {'from': OWNER}, owner, set()), [])
        self.assertEqual(graph.thread_key('docs.comment', {'file_id': 'doc1', 'comment_id': 'c1'}), ('doc:doc1:c1', True))
        self.assertIn('docs.comment', shared_graph.ITEM_KINDS)  # shared only as a project's item, under the same rules as mail
        self.assertEqual(shared_graph.ITEM_WORDS[shared_graph._source('docs.mention')], 'Doc')


class Reply(unittest.TestCase):
    """From a card: drafted, seen, Post, then the one write. Never before the owner's Post, never without the consent."""
    row = ux.UX.row
    decide = ux.UX.decide

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = machine_main.Store(Path(tmp.name) / 'events.sqlite')
        self.config = {'database': str(Path(tmp.name) / 'events.sqlite'), 'google_broker': {'url': 'https://cp.example/api/google/token'},
                       'accounts': [GMAIL, ACCOUNT]}
        mail_grants.put(self.config, 'google', OWNER, 'refresh-1')
        from machine.sources import google_api
        google_api._tokens.clear()
        self.fake = GoogleFake(self)
        patch('urllib.request.OpenerDirector.open', side_effect=self.fake.respond).start()
        patch.object(machine_sources_connectors.CONNECTOR_HELPERS, 'credential', lambda config, name: 'machine-token').start()
        self.addCleanup(patch.stopall)
        docs.sync(self.store, self.config, ACCOUNT, helpers_for())
        with self.store.connect() as db:
            ids = [r[0] for r in db.execute("SELECT id FROM events WHERE kind='docs.comment'")]
        self.sid = self.store.suggest('doc-task', 'Answer Robin', 'Robin asks to move the launch.', ids)['id']

    def app(self):
        app = object.__new__(machine_main.App)
        app.store, app.config = self.store, self.config
        return app

    def save(self, **draft):
        action = {'kind': 'doc_reply', 'label': 'Post reply', 'account_id': 'acme-docs', 'comment_id': 'c1',
                  'body': 'Week 3 works, moving it.', **draft}
        return self.app().action('prepare', {'suggestion_id': self.sid, 'body': 'Reply ready.', 'next_action': action})

    def transport(self):
        return n.ActionTransport(None, None, docs=n.DocReplyTransport(self.config, machine_sources_connectors.load_connector('docs'), machine_sources_connectors.CONNECTOR_HELPERS))

    def job(self):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM action_jobs ORDER BY created_at DESC LIMIT 1').fetchone())

    def test_without_the_reply_consent_it_stays_text(self):
        self.decide('accept')
        with self.assertRaises(ValueError) as caught:
            self.save()
        self.assertIn('Give the reply text in the body', str(caught.exception))
        self.assertEqual(self.fake.writes(), [])

    def test_an_approved_reply_is_posted_once_after_the_owners_post(self):
        self.fake.granted.add(docs.REPLY_SCOPE)
        self.decide('accept')
        for bad in ({'comment_id': 'c9'}, {'resolve': True}, {'body': ' '}, {'account_id': 'acme-gmail'}):
            with self.assertRaises(ValueError, msg=bad):
                self.save(**bad)
        self.save()
        action = self.row()['next_action']
        self.assertEqual(n.preview(action), 'Reply to Robin Reviewer’s comment on “Q4 plan”\n\nWeek 3 works, moving it.')
        self.app().action_step(self.transport())
        self.assertEqual(self.fake.writes(), [])  # nothing before the owner's Post
        with self.assertRaises(ValueError):  # the agent can't approve it
            self.app().action('confirm_action', {'suggestion_id': self.sid, 'revision': action['revision'], 'approval_id': 'x'})
        for key in ('owner-approval', 'second-click'):
            self.app().action('confirm_action', {'suggestion_id': self.sid, 'revision': action['revision'], 'approval_id': key},
                              owner_dashboard=True)
        self.app().action_step(self.transport())
        self.app().action_step(self.transport())
        self.assertEqual([r[1] for r in self.fake.writes()], ['/drive/v3/files/doc1/comments/c1/replies'])
        self.assertEqual(self.fake.replies[0]['content'], 'Week 3 works, moving it.')
        self.assertEqual((self.job()['status'], self.job()['message_id']), ('sent', 'doc:c1:r1'))
        self.assertIn('✓ Reply posted in the doc', str(machine_cards.card(self.row())))


if __name__ == '__main__':
    unittest.main()


class Hosted(unittest.TestCase):
    """Until a hosted Machine's account page offers the Docs consent: no Docs under Add, no card, no link to nowhere."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = machine_main.Store(Path(tmp.name) / 'events.sqlite')
        self.hosted = {'database': str(Path(tmp.name) / 'events.sqlite'), 'manage_url': 'https://cp.example/account',
                       'google_broker': {'url': 'https://cp.example/api/google/token'}, 'accounts': [GMAIL, ACCOUNT]}

    def offered(self, config):
        return 'docs' in {s['service'] for s in onboarding.catalog(config)}

    def test_add_offers_docs_only_where_its_consent_can_be_given(self):
        self.assertFalse(self.offered(self.hosted))
        self.assertTrue(self.offered({**self.hosted, 'docs_consent': True}))
        self.assertTrue(self.offered({k: v for k, v in self.hosted.items() if k != 'manage_url'}))  # self-hosted: Add checks the sign-in

    def test_a_docs_connection_without_its_consent_has_no_card(self):
        with self.store.connect() as db:
            db.execute('INSERT INTO checkpoints(account_id,state,error,failures) VALUES(?,?,?,?)', ('acme-docs', '{}', 'docs_not_connected', 1))
        app = object.__new__(machine_main.App)
        app.store, app.config = self.store, self.hosted
        connectors = [c['id'] for c in app.action('status', {})['connectors']]
        self.assertIn(GMAIL['id'], connectors)
        self.assertNotIn('acme-docs', connectors)
        self.assertTrue(machine_sources_connectors.docs_unset({'service': 'docs', 'error': 'docs_not_connected'}))
        self.assertFalse(machine_sources_connectors.docs_unset({'service': 'docs', 'error': 'docs_not_connected', 'last_success': '2026-10-27T08:00:00Z'}))  # it worked: say so
        self.assertFalse(machine_sources_connectors.docs_unset({'service': 'gmail', 'error': 'docs_not_connected'}))

    def test_every_hosted_link_away_opens_its_own_row_by_the_word_on_its_button(self):
        # HOSTED_LEAVING: the control plane's own test (tests/test_remove_links.py there) holds the same anchors and words
        # and finds the row and its button behind each
        hosted_leaving = {
            '#google': ({'service': 'gmail'}, False), '#microsoft': ({'service': 'outlook'}, False),
            '#google-docs': ({'service': 'docs', 'provider': 'google'}, True), '#docs': ({'service': 'docs', 'provider': 'microsoft'}, True),
            '#teams': ({'service': 'teams', 'provider': 'microsoft'}, True), '#ms-todo': ({'service': 'ms_todo', 'provider': 'microsoft'}, True)}
        for anchor, (account, remove) in hosted_leaving.items():
            found = machine_sources_connectors.reconnect_help({'id': 'x', 'transport': 'broker', **account}, 'https://cp.example/setup', True)
            self.assertEqual((found['account_page'], found['disconnect_with'], found['disconnect_here']),
                             ('https://cp.example/setup' + anchor, 'own' if remove else 'signin', True), anchor)

    def test_no_link_to_a_consent_the_account_page_does_not_offer(self):
        manage = self.hosted['manage_url']
        self.assertNotIn('account_page', machine_sources_connectors.reconnect_help(ACCOUNT, manage, machine_sources_connectors.docs_offered(self.hosted)))
        self.assertEqual(machine_sources_connectors.reconnect_help(ACCOUNT, manage, machine_sources_connectors.docs_offered({**self.hosted, 'docs_consent': True}))['account_page'],
                         'https://cp.example/account#docs')

    def test_an_account_page_that_offers_microsoft_only_links_microsoft_docs_only(self):
        microsoft = {**self.hosted, 'docs_consent': ['microsoft']}
        self.assertTrue(self.offered(microsoft))
        self.assertTrue(machine_sources_connectors.docs_offered(microsoft, 'microsoft'))
        self.assertFalse(machine_sources_connectors.docs_offered(microsoft, 'google'))
        self.assertFalse(machine_sources_connectors.docs_offered({**self.hosted, 'docs_consent': []}))
        self.assertTrue(machine_sources_connectors.docs_offered({k: v for k, v in microsoft.items() if k != 'manage_url'}, 'google'))  # self-hosted
        # + Add on a hosted Machine opens the account page's Docs tile, where the consent is
        [docs] = [s for s in onboarding.catalog(microsoft) if s['service'] == 'docs']
        self.assertEqual(docs['account_page'], 'docs')

    def test_a_card_waiting_for_the_consent_links_to_where_it_is_given(self):
        with self.store.connect() as db:
            db.execute('INSERT INTO checkpoints(account_id,state,error,failures,last_success) VALUES(?,?,?,?,?)',
                       ('acme-docs', '{}', 'docs_not_connected', 1, '2026-10-26T08:00:00+00:00'))
        app = object.__new__(machine_main.App)
        app.store = self.store
        def card(config):
            app.config = config
            return next(c for c in app.action('status', {'full': True})['connectors'] if c['id'] == 'acme-docs')
        hosted = {**self.hosted, 'accounts': [OUTLOOK, ACCOUNT], 'docs_consent': ['microsoft']}
        self.assertEqual(card(hosted)['account_page'], 'https://cp.example/account#docs')  # its account page's Docs tile
        self.assertEqual(card(hosted)['hosted_signin'], 'microsoft_docs')  # Connect: the sign-in form on the dashboard itself
        self.assertNotIn('account_page', card({**hosted, 'accounts': [GMAIL, ACCOUNT]}))  # Google Docs: not offered there
        own = {k: v for k, v in hosted.items() if k not in ('manage_url', 'docs_consent')}
        self.assertEqual((card(own)['connect_name'], card(own)['signin']), ('docs', 'microsoft_docs'))  # self-hosted: Sign in with Microsoft
        self.assertNotIn('signin', card({**own, 'accounts': [GMAIL, ACCOUNT]}))
