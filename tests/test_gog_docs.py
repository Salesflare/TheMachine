"""Read my Google Docs (machine/sources/gog_docs.py): a Docs connection on the owner's own computer, with the gog sign-in of a
Gmail account that already covers reading Drive. It is offered only there, asks Google for nothing, only reads, brings in
text and no signals, stays on its Gmail account's side and lets go of what is gone. Google and gog are stand-ins: made-up
people and documents, no sign-in, no program started."""
import io
import json
import subprocess
import tempfile
import types
import unittest
import urllib.error
from pathlib import Path
from unittest.mock import patch

from connectors import docs
from machine import abilities
from machine.graph import core as graph, doc_about, doc_links
from machine.sending import doc_writes
from machine.sources import connectors, doc_pages, gog_docs, google_api, google_lookup, reading
import machine.app.history as app_history
import machine.main as machine_main
import onboarding
import test_connector_docs as base  # its fakes; a module import, so its own tests are not collected again here
from test_connector_docs import OWNED, OWNER, SHARED, GoogleFake, helpers_for

MAIL = {'id': 'acme-gmail', 'service': 'gmail', 'transport': 'gog', 'email': OWNER, 'client': 'mine', 'boundary': 'work:acme'}
DOCS = {'id': 'acme-docs', 'service': 'docs', 'provider': 'google', 'transport': 'gog', 'email': OWNER, 'client': 'mine', 'boundary': 'work:acme',
        'poll_seconds': 900}
FULL, MAILS = gog_docs.FULL, 'https://www.googleapis.com/auth/gmail.readonly'
FILE_ONLY = 'https://www.googleapis.com/auth/drive.file'
LATER, LATEST = '2026-10-27T10:15:00+00:00', '2026-10-27T10:30:00+00:00'


def change(f, **more):
    return {'fileId': f['id'], 'removed': False, 'file': {**f, **more}}


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = machine_main.Store(Path(tmp.name) / 'events.sqlite')
        self.path = Path(tmp.name) / 'config.json'
        self.config = {'database': str(Path(tmp.name) / 'events.sqlite'), 'gog': '/no/such/gog', 'accounts': [MAIL, DOCS]}
        self.scopes = {MAILS, FULL}
        self.fake, self.token = GoogleFake(self), 'access'
        for target, name, new in ((google_lookup, 'granted', lambda config, account: frozenset(self.scopes)),
                                  (reading, 'gog_token', lambda config, account: self.token),
                                  (reading, 'credential', lambda config, name: 'pw'),
                                  (subprocess, 'run', self.program)):
            patch.object(target, name, new).start()
        patch('urllib.request.OpenerDirector.open', side_effect=self.fake.respond).start()
        connectors.GOG_DOCS.clear()
        self.addCleanup(patch.stopall)
        self.ran, self.said = [], None

    def program(self, command, **_):
        self.ran.append(command)
        self.assertIsNotNone(self.said, 'no gog process expected')
        code, out, err = self.said(command)
        return types.SimpleNamespace(returncode=code, stdout=out, stderr=err)

    def sync(self, when='2026-10-27T10:00:00+00:00', account=DOCS):
        return docs.sync(self.store, self.config, account, helpers_for(when))

    def rows(self):
        with self.store.connect() as db:
            return [dict(r) | {'metadata': json.loads(r['metadata'])} for r in db.execute('SELECT * FROM events ORDER BY id')]

    def google(self):
        return docs.Google(self.config, DOCS, helpers_for())


class Reads(Base):
    def test_text_comes_in_as_knowledge_and_no_comment_share_or_mention_does(self):
        self.sync()
        self.assertEqual(self.rows(), [])
        self.fake.changes = [change(OWNED), change(SHARED)]
        self.sync(LATER)
        rows = self.rows()
        self.assertEqual({r['kind'] for r in rows}, {doc_pages.KIND})
        self.assertEqual({r['metadata']['file_id']: r['body'] for r in rows},
                         {'doc1': 'Q4 plan\nLaunch in week 2.', 'doc2': 'Partner brief\nPrices hold until March.'})
        self.assertTrue(all(r['analyzed_version'] == r['version'] for r in rows))  # reviewed: never a to-do
        paths = {p for _, p, _ in self.fake.requests}
        self.assertFalse([p for p in paths if 'comments' in p or p.startswith('/v1/documents') or 'permissions' in p])
        self.assertEqual({m for m, _, _ in self.fake.requests}, {'GET'})  # and no broker asked
        self.assertEqual(self.ran, [])

    def test_a_doc_deleted_or_no_longer_shared_goes(self):
        self.sync()
        self.fake.changes = [change(OWNED), change(SHARED)]
        self.sync(LATER)
        self.fake.changes = [{'fileId': 'doc2', 'removed': True}, change(OWNED, trashed=True)]
        self.sync(LATEST)
        self.assertEqual({(r['deleted'], r['title'], r['body']) for r in self.rows()}, {(1, '', '')})

    def test_older_docs_come_in_as_history(self):
        self.sync()
        events, _ = docs.history_page(self.config, DOCS, helpers_for(), {}, '2026-10-27T10:00:00+00:00', '2026-01-01T00:00:00+00:00', self.store)
        self.assertEqual({e['kind'] for e in events}, {doc_pages.KIND})
        self.assertTrue(events)

    def test_every_call_is_one_of_its_reads_whatever_the_sign_in_may_do(self):
        google = self.google()
        for method, params, more in (('drive.files.create', {}, {'write': True, 'body': {'name': 'x'}}), ('drive.files.get', {'fileId': 'doc1'}, {'body': {'a': 1}}),
                                     ('drive.files.get', {'fileId': 'doc1'}, {'write': True}), ('docs.documents.get', {'documentId': 'doc1'}, {}),
                                     ('drive.comments.list', {'fileId': 'doc1'}, {}), ('gmail.users.messages.list', {'userId': 'me'}, {})):
            with self.subTest(method=method), self.assertRaisesRegex(reading.SourceError, 'docs_read_only'):
                google.call(method, params, **more)
        self.assertEqual(self.fake.requests, [])
        self.assertTrue(gog_docs.READS <= google_api.READ.keys())

    def test_it_cannot_act_reply_write_or_be_shared_as_an_action_target(self):
        helpers = helpers_for()
        self.assertFalse(abilities.can_act(DOCS))
        self.assertFalse(abilities.actions_on(DOCS))
        self.assertFalse(docs.replies_on(self.config, DOCS, helpers))
        self.assertFalse(docs.writes_on(self.config, DOCS, helpers))
        self.assertEqual(set(docs.reads_files(self.config, DOCS, helpers)), set())
        for made in (docs.Writer, docs.Replier):
            with self.subTest(made=made.__name__), self.assertRaises(reading.SourceError):
                made(self.config, DOCS, helpers)
        self.assertNotIn(DOCS['id'], doc_writes.targets(self.config, docs, helpers, check=False))
        self.assertEqual(self.fake.requests, [])


class SignIn(Base):
    def test_without_drive_access_nothing_is_read(self):
        for scopes in ({MAILS}, {MAILS, FILE_ONLY}):
            self.scopes = scopes
            with self.assertRaisesRegex(reading.SourceError, 'docs_not_connected'):
                self.google().call('drive.files.list', {})
        self.scopes = set()  # gog could not say: tried again, never "no access"
        with self.assertRaisesRegex(reading.SourceError, 'docs_gog'):
            self.google().call('drive.files.list', {})
        self.assertEqual(self.fake.requests, [])

    def test_no_token_means_one_read_only_gog_process(self):
        self.token = None
        self.said = lambda command: (0, '{"files": []}', '')
        self.google().call('drive.files.list', {'q': 'x'})
        self.assertIn('--readonly', self.ran[0])
        self.assertEqual(self.ran[0][1:6], ['api', 'call', 'drive', 'v3', 'drive.files.list'])
        self.said = lambda command: (0, 'Launch plan, week 2', '')
        self.assertEqual(self.google().call('drive.files.export', {'fileId': 'doc1', 'mimeType': 'text/plain'}, raw=True, limit=1000), b'Launch plan, week 2')
        with self.assertRaisesRegex(reading.SourceError, 'docs_response_too_large'):
            self.google().call('drive.files.export', {'fileId': 'doc1', 'mimeType': 'text/plain'}, raw=True, limit=5)
        self.assertEqual(self.fake.requests, [])

    def test_a_gog_process_that_fails_never_removes_a_document(self):
        self.token = None
        for status in (403, 404, 410):
            self.said = lambda command, status=status: (1, '', f'HTTP {status}')
            with self.assertRaises(reading.SourceError) as caught:
                self.google().call('drive.files.get', {'fileId': 'doc1'})
            self.assertEqual(caught.exception.category, 'docs_gog')
            self.assertFalse(doc_pages.refused(caught.exception))
        self.said = lambda command: (1, '', 'invalid_grant for ' + OWNER)
        with self.assertRaises(reading.SourceError) as caught:
            self.google().call('drive.files.get', {'fileId': 'doc1'})
        self.assertEqual((str(caught.exception), caught.exception.retry_after), ('docs:google_signin_expired_run_gog_auth_add', 3600))

    def test_googles_refusals_by_what_they_mean(self):
        def refuse(status, reason):
            said = json.dumps({'error': {'errors': [{'reason': reason}]}}).encode()
            return patch('urllib.request.OpenerDirector.open', side_effect=urllib.error.HTTPError('https://www.googleapis.com/drive/v3/files/doc1', status, 'no', {}, io.BytesIO(said)))
        for status, reason, label, gone in ((404, 'notFound', 'docs', True), (403, 'accessNotConfigured', 'docs_api_off', False),
                                            (403, 'userRateLimitExceeded', 'docs', False)):
            with self.subTest(reason=reason), refuse(status, reason), self.assertRaises(reading.SourceError) as caught:
                self.google().call('drive.files.get', {'fileId': 'doc1'})
            self.assertTrue(caught.exception.category.startswith(label))
            self.assertEqual(bool(doc_pages.refused(caught.exception)), gone)
        self.assertEqual(caught.exception.status, 429)


class Connect(Base):
    def setUp(self):
        super().setUp()
        self.config['accounts'] = [MAIL]
        self.path.write_text(json.dumps(self.config))
        respond = self.fake.respond
        patch('urllib.request.OpenerDirector.open', side_effect=lambda request, *a, **k: base.Response(json.dumps({'user': {'emailAddress': OWNER}}).encode())
              if '/drive/v3/about' in request.full_url else respond(request, *a, **k)).start()

    def connect(self, account='acme-gmail'):
        return gog_docs.connect(onboarding, self.path, account, helpers_for(), docs)

    def saved(self):
        return json.loads(self.path.read_text())['accounts']

    def test_one_press_adds_it_on_the_gmail_accounts_side_and_twice_adds_one(self):
        made = self.connect()
        self.assertEqual((made['id'], made['transport'], made['email'], made['client'], made['boundary']), ('acme-docs', 'gog', OWNER, 'mine', 'work:acme'))
        self.assertTrue(gog_docs.reads_here(made))
        self.assertEqual(self.connect(), made)
        self.assertEqual([a['id'] for a in self.saved()], ['acme-gmail', 'acme-docs'])
        self.assertEqual(self.saved()[0], MAIL)  # Gmail stays as it was

    def test_without_the_access_or_on_another_account_nothing_is_saved(self):
        self.scopes = {MAILS, FILE_ONLY}
        with self.assertRaisesRegex(onboarding.SetupError, 'no access to your Drive'):
            self.connect()
        for other in ('nobody', None):
            with self.assertRaises(onboarding.SetupError):
                self.connect(other)
        self.assertEqual(self.saved(), [MAIL])

    def test_it_is_offered_only_to_a_gog_sign_in_that_reads_drive(self):
        [found] = connectors.gog_docs_sources(self.config)
        self.assertEqual((found['offers'], found['via']), (['acme-gmail'], ['acme-gmail']))
        [found] = connectors.gog_docs_sources({**self.config, 'accounts': [MAIL, DOCS]})
        self.assertEqual((found.get('offers'), found['via']), (None, ['acme-docs']))
        for account in ({**MAIL, 'transport': 'broker'}, {**MAIL, 'shared': {'fleet_name': 'Acme'}}):
            self.assertEqual(connectors.gog_docs_sources({**self.config, 'accounts': [account]}), [])
        self.scopes = {MAILS}
        self.assertEqual(connectors.gog_docs_sources(self.config), [])


class Pace(Base):
    def app(self):
        app = object.__new__(app_history.HistoryApp)
        app.config, app.store = self.config, self.store
        return app

    def test_documents_vectors_wait_for_mail_still_coming_in(self):
        app = self.app()
        with patch.object(app, 'history_depths', lambda: {'acme-gmail': 365, 'acme-docs': 365}):
            self.assertTrue(app.mail_before_docs())
            walk = {'done_at': None, 'depth_days': 365, 'state': {}}
            with patch.object(app_history.history, 'get', lambda db, i: walk):
                self.assertTrue(app.mail_before_docs())
                walk['state'] = {'error_at': '2999-01-01T00:00:00+00:00'}
                self.assertFalse(app.mail_before_docs())  # a mailbox that keeps failing holds nothing up
                walk.update(state={}, done_at='2026-10-27T10:00:00+00:00')
                self.assertFalse(app.mail_before_docs())
            self.config['accounts'] = [MAIL]
            self.assertFalse(app.mail_before_docs())  # any other Machine: as before


class InTheGraph(Base):
    def test_a_doc_lands_on_its_people_and_on_the_project_that_links_it_on_its_own_side_only(self):
        ann, file_id, at = 'ann@client.example', 'W' * 30, '2026-10-26T10:00:00+00:00'
        link = f'https://docs.google.com/document/d/{file_id}/edit'
        home = {'id': 'home-gmail', 'service': 'gmail', 'transport': 'gog', 'email': 'sam@home.example', 'client': 'mine', 'boundary': 'personal:home'}

        def mail(account, n):
            return {'account_id': account['id'], 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': at, 'title': 'Plan', 'body': 'The plan: ' + link,
                    'deleted': False, 'metadata': {'from': f'Ann Example <{ann}>', 'to': account['email'], 'cc': '', 'labels': ['INBOX'], 'message-id': f'<m{n}@x>',
                                                   'thread_id': f't{n}'}}
        self.config['accounts'] = [MAIL, home, DOCS]
        self.store.commit_page(MAIL['id'], {}, [mail(MAIL, 1)])
        self.store.commit_page(home['id'], {}, [mail(home, 2)])
        file = {**SHARED, 'id': file_id, 'name': 'Harbor pilot', 'owners': [{'emailAddress': ann, 'displayName': 'Ann Example'}], 'webViewLink': link}
        self.fake.texts[file_id] = b'Harbor pilot with Ann Example. We start in March.'
        respond = self.fake.respond
        patch('urllib.request.OpenerDirector.open', side_effect=lambda request, *a, **k: base.Response(json.dumps(file).encode())
              if request.full_url.split('?')[0].endswith('/files/' + file_id) else respond(request, *a, **k)).start()
        self.sync()
        self.fake.changes = [change(file)]
        self.sync(LATER)
        [page] = [r for r in self.rows() if r['kind'] == doc_pages.KIND]
        self.assertEqual((page['account_id'], page['title']), (DOCS['id'], 'Harbor pilot'))
        with self.store.connect() as db:
            ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
            work = graph.label(db, [ids['m1']], 'Harbor', 'review', LATER)
            mine = graph.label(db, [ids['m2']], 'Home move', 'review', LATER)
        with self.store.connect() as db:
            graph.build(db, self.config, LATER)
        doc_links.step(self.store, self.config, LATER)
        self.assertEqual(doc_about.step(self.store, self.config, pause=0), 1)  # what it is about is read, as for every document
        with self.store.connect() as db:
            graph.build(db, self.config, LATER)
            listed = {node: [d['title'] for d in doc_links.for_record(db, node, self.config) if d['title']] for node in ('email:' + ann, f'project:{work}', f'project:{mine}')}
        self.assertEqual(listed, {'email:' + ann: ['Harbor pilot'], f'project:{work}': ['Harbor pilot'], f'project:{mine}': []})


if __name__ == '__main__':
    unittest.main()
