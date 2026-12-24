"""Intercom connector: read-only routes, exact workspace and admin checks, frozen search windows. No live calls."""
import copy
import json
from pathlib import Path
import tempfile
import types
import unittest
import urllib.error
from unittest.mock import Mock, patch

from connectors import intercom
from test_connectors import FOR_ONBOARDING, Response
import machine.main as machine_main
import machine.sources.connectors as machine_sources_connectors
import machine.store.cards as machine_store_cards
from machine.sources import reading as sources

TOKEN = 'fixture-intercom-token'
ACCOUNT = {**intercom.SETUP['account'], 'workspace_id': 'abc123', 'admin_id': '42', 'region': 'us'}
ME = {'type': 'admin', 'id': '42', 'email': 'Owner@example.com', 'app': {'id_code': 'abc123', 'type': 'app', 'name': '  Example   Support '}}


def conversation(cid='1', body='<p>Hello <b>world</b></p><script>secret()</script>', updated=100):
    return {'type': 'conversation', 'id': cid, 'updated_at': updated, 'created_at': 50, 'title': 'Export question',
            'source': {'body': body, 'author': {'email': 'customer@example.com', 'type': 'user'}},
            'conversation_parts': {'conversation_parts': [{'id': 'p1', 'created_at': 90, 'body': '<p>Latest reply</p>',
                                                           'author': {'type': 'admin', 'name': 'Sam'}, 'part_type': 'comment'}],
                                   'total_count': 1}}


class IntercomTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        self.credential = Mock(return_value=TOKEN + '\n')
        self.helpers = types.SimpleNamespace(SourceError=sources.SourceError, Skips=machine_sources_connectors.CONNECTOR_HELPERS.Skips, iso=machine_sources_connectors.CONNECTOR_HELPERS.iso, credential=self.credential)
        self.me = copy.deepcopy(ME)
        self.hosts = {'api.intercom.io'}  # where the token is known
        self.pages = [{'type': 'conversation.list', 'conversations': [{'id': '1'}], 'total_count': 1,
                       'pages': {'type': 'pages', 'page': 1, 'total_pages': 1}}]
        self.details = {'1': conversation()}
        self.requests = []
        patch('urllib.request.OpenerDirector.open', side_effect=self.respond).start()
        self.addCleanup(patch.stopall)

    def respond(self, request, timeout):
        host, path = request.host, request.selector
        self.requests.append((request.get_method(), host, path, json.loads(request.data) if request.data else None))
        self.assertEqual(timeout, 30)
        self.assertTrue(request.full_url.startswith('https://'))
        self.assertEqual(request.get_header('Authorization'), 'Bearer ' + TOKEN)
        self.assertEqual(request.get_header('Intercom-version'), '2.11')
        self.assertNotIn(TOKEN, request.full_url)
        if host not in self.hosts:
            raise urllib.error.HTTPError(request.full_url, 401, 'Unauthorized ' + TOKEN, {}, None)
        if path == '/me':
            return Response(json.dumps(self.me).encode())
        if path == '/conversations/search':
            self.assertEqual(request.get_method(), 'POST')
            page = self.pages.pop(0)
            if isinstance(page, Exception):
                raise page
            return Response(json.dumps(page).encode())
        cid = path.rsplit('/', 1)[1]
        detail = getattr(self, 'contacts', {})[cid] if path.startswith('/contacts/') else self.details[cid]
        if isinstance(detail, Exception):
            raise detail
        return Response(json.dumps(detail).encode())

    def sync(self, account=ACCOUNT):
        return intercom.sync(self.store, {}, account, self.helpers)

    def rows(self):
        return self.store.events([ACCOUNT['id']])

    def test_it_is_a_connector_with_setup(self):
        self.assertIs(machine_sources_connectors.load_connector('intercom'), machine_sources_connectors.load_connector('intercom'))
        self.assertEqual(machine_store_cards.source_kind('intercom.conversation'), 'Intercom')
        setup = intercom.SETUP
        self.assertEqual((setup['label'], setup['secret'], setup.get('ask')), ('Intercom', 'Intercom access token', None))
        self.assertIn('Sign in with Intercom', setup['note'])  # never a token from a developer console
        self.assertEqual(setup['note'].count('. '), 0)  # one line
        for text in (setup['what'], setup['note'], *setup['hints'].values()):
            self.assertNotIn('—', text)

    def test_only_read_routes_are_admitted_before_the_token_is_read(self):
        source = intercom.Source({}, ACCOUNT, self.helpers)
        for method, path in (('POST', '/conversations/1/reply'), ('POST', '/conversations/1/parts'), ('PUT', '/conversations/1'),
                             ('POST', '/conversations/1/tags'), ('DELETE', '/conversations/1'), ('POST', '/messages'),
                             ('GET', '/conversations/1?token=x'), ('GET', '/contacts'), ('POST', '/me'), ('GET', '/conversations/search'),
                             ('GET', '/conversations/../admins')):
            with self.subTest(method=method, path=path), self.assertRaisesRegex(sources.SourceError, '^unsupported_intercom_method$'):
                source.request(method, path, {})
        self.credential.assert_not_called()
        self.assertEqual(self.requests, [])

    def test_connect_reads_the_workspace_from_the_token_and_keeps_it(self):
        account = dict(intercom.SETUP['account'])
        self.assertIsNone(intercom.check({}, account, self.helpers))
        self.assertEqual((account['workspace_id'], account['workspace_name'], account['admin_id'], account['region'], account['email']),
                         ('abc123', 'Example Support', '42', 'us', 'owner@example.com'))
        self.assertEqual([(m, p) for m, _, p, _ in self.requests], [('GET', '/me')])
        self.assertIsNone(self.store.checkpoint(account['id']))
        intercom.check({}, account, self.helpers)  # connecting again with a token of the same workspace
        self.assertEqual(account['workspace_id'], 'abc123')
        # an account keeps its workspace: a token from another one is refused, nothing changes
        other = {**intercom.SETUP['account'], 'workspace_id': 'other1', 'workspace_name': 'Other'}
        with self.assertRaisesRegex(sources.SourceError, '^account_identity_mismatch$'):
            intercom.check({}, other, self.helpers)
        self.assertEqual((other['workspace_id'], other['workspace_name']), ('other1', 'Other'))
        self.assertNotIn('admin_id', other)
        for broken in ({'app': None}, {'app': {'id_code': '../x'}}, {'id': 'x'}):
            with self.subTest(broken=broken):
                self.me = {**copy.deepcopy(ME), **broken}
                with self.assertRaisesRegex(sources.SourceError, '^intercom_invalid_profile$'):
                    intercom.check({}, dict(intercom.SETUP['account']), self.helpers)
        self.me = {**copy.deepcopy(ME), 'app': {'id_code': 'abc123'}}
        unnamed = dict(intercom.SETUP['account'])
        intercom.check({}, unnamed, self.helpers)
        self.assertEqual(unnamed['workspace_name'], 'abc123')  # no name: its ID

    def test_connect_finds_an_eu_workspace(self):
        self.hosts = {'api.eu.intercom.io'}
        account = dict(intercom.SETUP['account'])
        intercom.check({}, account, self.helpers)
        self.assertEqual(account['region'], 'eu')
        self.assertEqual([h for _, h, _, _ in self.requests], ['api.intercom.io', 'api.eu.intercom.io'])
        self.sync(account)
        self.assertTrue(all(h == 'api.eu.intercom.io' for _, h, _, _ in self.requests[2:]))
        self.assertTrue(self.rows()[0]['metadata']['source_url'].startswith('https://app.eu.intercom.com/a/inbox/abc123/'))

    def test_a_rejected_token_says_so_without_the_token(self):
        self.hosts = set()
        with self.assertRaises(sources.SourceError) as caught:
            intercom.check({}, dict(intercom.SETUP['account']), self.helpers)
        self.assertEqual(str(caught.exception), 'intercom:HTTP_401')
        self.assertNotIn(TOKEN, repr(caught.exception.__dict__))
        self.assertIn('intercom:HTTP_401', intercom.SETUP['hints'])

    def test_every_sync_checks_workspace_and_admin_exactly(self):
        for change in ({'id': '43'}, {'app': {'id_code': 'other1'}}, {'app': None}):
            with self.subTest(change=change):
                self.me = {**copy.deepcopy(ME), **change}
                self.requests.clear()
                with self.assertRaisesRegex(sources.SourceError, '^account_identity_mismatch$'):
                    self.sync()
                self.assertEqual([p for _, _, p, _ in self.requests], ['/me'])
        self.me = copy.deepcopy(ME)
        with self.assertRaisesRegex(sources.SourceError, '^account_identity_mismatch$'):
            self.sync({k: v for k, v in ACCOUNT.items() if k != 'admin_id'})
        self.assertEqual(self.rows(), [])

    def test_conversations_are_stored_as_plain_text_once(self):
        self.assertEqual(self.sync()['events'], 1)
        [row] = self.rows()
        self.assertEqual((row['kind'], row['title'], row['source_id']), ('intercom.conversation', 'Export question', '1'))
        self.assertIn('Hello world', row['body'])
        self.assertIn('Sam · comment: Latest reply', row['body'])
        self.assertNotIn('secret()', row['body'])
        self.assertEqual(row['metadata']['from'], 'customer@example.com')
        self.assertEqual(row['metadata']['source_url'], 'https://app.intercom.com/a/inbox/abc123/inbox/shared/all/conversation/1')
        search = next(body for m, _, p, body in self.requests if p == '/conversations/search')
        self.assertEqual(search['sort'], {'field': 'updated_at', 'order': 'descending'})
        checkpoint = self.store.checkpoint(ACCOUNT['id'])
        self.assertNotIn('window', checkpoint)
        self.assertTrue(checkpoint['coverage_complete'])
        self.pages = [{'conversations': [{'id': '1'}], 'total_count': 1, 'pages': {'page': 1, 'total_pages': 1}}]
        self.sync()
        with self.store.connect() as db:
            self.assertEqual(tuple(db.execute('SELECT count(*),max(version) FROM events').fetchone()), (1, 1))

    def test_a_read_only_shared_conversation_keeps_its_paragraphs_without_reviewing_again(self):
        account = {**ACCOUNT, 'shared': {'fleet': 'f1', 'read_only': True}}
        self.store.accounts = [account]
        stamp = 1796983200
        raw = conversation(body='<p>The export stalls.</p>\n<p>It was working yesterday.</p>', updated=stamp)
        raw['created_at'] = stamp - 60
        raw['conversation_parts']['conversation_parts'][0].update(
            created_at=stamp, body='<p>Try the new link.<br>Keep the same filters.</p><p>&nbsp;</p><p>Thanks!</p>')
        self.details['1'] = raw
        event = intercom.event(account, raw, self.helpers)
        old_body = ('The export stalls.\nIt was working yesterday.\n'
                    '1796983200 · Sam · comment: Try the new link.\nKeep the same filters.\nThanks!')
        self.store.commit_page(account['id'], None, [{**event, 'body': old_body}], record_sync=False)
        self.store.read_through(self.rows()[0]['id'])
        with self.store.connect() as db:
            before = dict(db.execute('SELECT * FROM events').fetchone())
        self.sync(account)
        with self.store.connect() as db:
            after = dict(db.execute('SELECT * FROM events').fetchone())
        self.assertEqual(after.pop('body'), old_body.replace('stalls.\n', 'stalls.\n\n').replace('filters.\n', 'filters.\n\n'))
        before.pop('body')
        self.assertNotEqual(after.pop('content_hash'), before.pop('content_hash'))
        self.assertEqual(after, before)
        [view] = self.store.event_views([before['id']])
        self.assertEqual([turn['body'] for turn in view['turns']],
                         ['The export stalls.\n\nIt was working yesterday.', 'Try the new link.\nKeep the same filters.\n\nThanks!'])
        with self.assertRaisesRegex(sources.SourceError, 'intercom_replies_shared'):
            intercom.Replier({}, account, self.helpers)
        self.assertEqual([(m, p) for m, _, p, _ in self.requests],
                         [('GET', '/me'), ('POST', '/conversations/search'), ('GET', '/conversations/1')])
        self.pages = [{'conversations': [{'id': '1'}], 'total_count': 1, 'pages': {'page': 1, 'total_pages': 1}}]
        raw['conversation_parts']['conversation_parts'][0]['body'] = '<p>The new link works now.</p>'
        self.sync(account)
        self.assertEqual(self.rows()[0]['version'], before['version'] + 1)

    def test_a_conversation_the_team_opened_says_so(self):
        # Intercom's source: {author, delivered_as} (API reference, The conversation model)
        raw = conversation(body='<p>The fair’s program is out</p>')
        raw['source'].update(type='conversation', delivered_as='campaigns_initiated', author={'type': 'admin', 'id': '7', 'name': 'Mira Holt', 'email': 'mira@fair.example'})
        raw['conversation_parts']['conversation_parts'][0].update(body='<p>Which day?</p>', author={'type': 'user', 'name': 'Toby Lark', 'email': 'Toby@lark.example'})
        meta = intercom.event(ACCOUNT, raw, self.helpers)['metadata']
        self.assertEqual((meta['delivered_as'], meta['from_name'], meta['contact_name'], meta['contact_email']), ('campaigns_initiated', 'Mira Holt', 'Toby Lark', 'toby@lark.example'))
        self.assertEqual(meta['author_roles'], {'Mira Holt': 'team', 'Toby Lark': 'customer'})
        self.assertEqual(meta['customer_at'], 90)  # the opening isn't theirs
        from machine.store import message_view
        for kind, role in (('bot', 'bot'), ('admin', 'team'), ('user', 'customer')):
            raw['source']['author'] = {'type': kind, 'name': 'Sam Opener', 'email': 'sam@x.example'}
            self.assertEqual(message_view.intercom_opener(intercom.event(ACCOUNT, raw, self.helpers)['metadata'])[0], role)

    def team_opened(self, cid='1', contact='6b1032aa8a78a9e0942b1026'):
        # as a teammate's video message comes (a real one's shape): opened by an admin, delivered automated, the customer
        # never wrote; the conversation names its contact by id only (contacts.contacts[].id)
        raw = conversation(cid, body='<p>Hey Fabiano! Here’s a quick video I made for you</p>')
        raw['source'].update(type='conversation', delivered_as='automated', author={'type': 'admin', 'id': '7', 'name': 'Yuri Vale', 'email': 'yuri@team.example'})
        raw['conversation_parts'] = {'conversation_parts': [], 'total_count': 0}
        raw['contacts'] = {'type': 'contact.list', 'contacts': [{'type': 'contact', 'id': contact, 'external_id': None}]}
        return raw

    def test_a_conversation_the_team_opened_is_named_by_its_contact(self):
        # GET /contacts/{id} (API reference, Contacts): asked once per contact a sync, read-only
        self.details['1'] = self.team_opened()
        self.contacts = {'6b1032aa8a78a9e0942b1026': {'type': 'contact', 'id': '6b1032aa8a78a9e0942b1026', 'role': 'user',
                                                      'name': 'Fabiano Rocha', 'email': 'Fabiano@client.example', 'avatar': None}}
        self.sync()
        meta = self.rows()[0]['metadata']
        self.assertEqual((meta['contact_name'], meta['contact_email'], meta['contact_found']), ('Fabiano Rocha', 'fabiano@client.example', 'recipient'))
        from machine.store import message_view
        self.assertEqual(message_view.intercom_customer(meta), 'Fabiano Rocha')
        self.assertEqual(message_view.intercom_opener(meta)[0], 'team')
        self.assertIn(('GET', 'api.intercom.io', '/contacts/6b1032aa8a78a9e0942b1026', None), self.requests)
        # read again: the same conversation, not a new version to review
        with self.store.connect() as db:
            before = db.execute('SELECT version FROM events').fetchone()[0]
        self.pages.append(copy.deepcopy(self.pages[0]) if self.pages else {'type': 'conversation.list', 'conversations': [{'id': '1'}], 'total_count': 1,
                                                                          'pages': {'type': 'pages', 'page': 1, 'total_pages': 1}})
        self.sync()
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT version FROM events').fetchone()[0], before)

    def test_a_named_contact_found_later_is_no_new_version(self):
        # stored before the contact was asked (Unknown sender), then read again with it: kept beside, not reviewed again
        self.details['1'] = self.team_opened()
        self.contacts = {'6b1032aa8a78a9e0942b1026': {'type': 'contact', 'id': '6b1032aa8a78a9e0942b1026', 'name': 'Fabiano Rocha', 'email': None}}
        self.store.commit_page(ACCOUNT['id'], {}, [intercom.event(ACCOUNT, self.team_opened(), self.helpers)], None)
        with self.store.connect() as db:
            before = db.execute('SELECT version FROM events').fetchone()[0]
        self.sync()
        with self.store.connect() as db:
            row = db.execute('SELECT version,metadata FROM events').fetchone()
        self.assertEqual(row['version'], before)
        self.assertEqual((json.loads(row['metadata'])['contact_name'], json.loads(row['metadata'])['contact_email']), ('Fabiano Rocha', ''))

    def test_conversations_kept_before_their_contact_was_named_are_read_again_once(self):
        # kept while the sign-in couldn't read contacts (Unknown sender): a refusal leaves them be; once a lookup works
        # each is read again once, newest first, REREAD a sync, and named in place (no new version to review)
        page = lambda: {'type': 'conversation.list', 'conversations': [{'id': '3'}], 'total_count': 1, 'pages': {'type': 'pages', 'page': 1, 'total_pages': 1}}
        old = {'1': self.team_opened('1', 'aaa'), '2': self.team_opened('2', 'bbb')}
        self.store.commit_page(ACCOUNT['id'], {}, [intercom.event(ACCOUNT, raw, self.helpers) for raw in old.values()], None)
        self.details = {**old, '3': conversation('3')}
        refused = urllib.error.HTTPError('https://api.intercom.io/contacts/x', 403, 'No', {}, None)
        self.contacts, self.pages = {'aaa': refused, 'bbb': refused}, [page()]
        self.sync()
        state = self.store.checkpoint(ACCOUNT['id'])
        self.assertEqual((state['contacts'], state.get('contacts_named'), state.get('contacts_below')), ('refused', None, None))
        self.assertEqual([p for _, _, p, _ in self.requests if p.startswith('/contacts/')], ['/contacts/bbb'])  # one ask, then it stops

        with self.store.connect() as db:
            versions = {r['source_id']: r['version'] for r in db.execute('SELECT source_id,version FROM events')}
        self.contacts = {'aaa': {'type': 'contact', 'id': 'aaa', 'name': 'Ana Reis', 'email': None},
                         'bbb': {'type': 'contact', 'id': 'bbb', 'name': None, 'email': 'Bo@client.example'}}
        with patch.object(intercom, 'REREAD', 1):
            for _ in range(3):
                self.pages = [page()]
                self.sync()
        with self.store.connect() as db:
            got = {r['source_id']: (r['version'], json.loads(r['metadata'])) for r in db.execute('SELECT source_id,version,metadata FROM events')}
        self.assertEqual({k: (v, m['contact_name'], m['contact_email']) for k, (v, m) in got.items() if k != '3'},
                         {'1': (versions['1'], 'Ana Reis', ''), '2': (versions['2'], '', 'bo@client.example')})
        state = self.store.checkpoint(ACCOUNT['id'])
        self.assertEqual((state['contacts'], state['contacts_named']), ('read', True))
        self.requests.clear()
        self.pages = [page()]
        self.sync()
        self.assertEqual([p for _, _, p, _ in self.requests if p.startswith(('/contacts/', '/conversations/1', '/conversations/2'))], [])  # done: never again

    def test_a_contact_it_may_not_read_leaves_the_conversation_as_it_was(self):
        for status in (403, 404):
            with self.subTest(status=status):
                self.details = {'1': self.team_opened('1', 'aaa'), '2': self.team_opened('2', 'bbb')}
                self.pages = [{'type': 'conversation.list', 'conversations': [{'id': '1'}, {'id': '2'}], 'total_count': 2,
                               'pages': {'type': 'pages', 'page': 1, 'total_pages': 1}}]
                self.contacts = {k: urllib.error.HTTPError('https://api.intercom.io/contacts/' + k, status, 'No', {}, None) for k in ('aaa', 'bbb')}
                self.requests.clear()
                self.sync()
                self.assertEqual([m['metadata']['contact_name'] for m in self.rows()], ['', ''])
                asked = [p for _, _, p, _ in self.requests if p.startswith('/contacts/')]
                self.assertEqual(asked, ['/contacts/aaa'] if status == 403 else ['/contacts/aaa', '/contacts/bbb'])  # a refusal asks once

    def test_a_conversation_its_customer_wrote_in_asks_no_contact(self):
        self.sync()
        self.assertFalse([p for _, _, p, _ in self.requests if p.startswith('/contacts/')])
        self.assertNotIn('contacts', self.store.checkpoint(ACCOUNT['id']))  # nothing known about the permission: no ask either way

    def test_what_the_sign_in_allows_for_contacts_is_kept_for_the_reconnect_ask(self):
        # refused (a sign-in from before the app read contacts), then read after reconnecting; a sync that looks no
        # contact up keeps the last answer (machine/app/reconnect_asks.py intercom)
        page = {'type': 'conversation.list', 'conversations': [{'id': '1'}], 'total_count': 1, 'pages': {'type': 'pages', 'page': 1, 'total_pages': 1}}
        self.details['1'] = self.team_opened()
        self.contacts = {'6b1032aa8a78a9e0942b1026': urllib.error.HTTPError('https://api.intercom.io/contacts/x', 403, 'No', {}, None)}
        self.sync()
        self.assertEqual(self.store.checkpoint(ACCOUNT['id'])['contacts'], 'refused')
        self.details['1'], self.pages = conversation(), [copy.deepcopy(page)]
        self.sync()
        self.assertEqual(self.store.checkpoint(ACCOUNT['id'])['contacts'], 'refused')
        self.details['1'], self.pages = self.team_opened(), [copy.deepcopy(page)]
        self.contacts = {'6b1032aa8a78a9e0942b1026': urllib.error.HTTPError('https://api.intercom.io/contacts/x', 404, 'Gone', {}, None)}
        self.sync()
        self.assertEqual(self.store.checkpoint(ACCOUNT['id'])['contacts'], 'read')  # gone, but the permission is there

    def test_only_a_refused_lookup_asks_to_reconnect_once_and_a_working_one_closes_it(self):
        from machine.app import reconnect_asks
        account = {**ACCOUNT, 'email': 'owner@example.com'}
        page = {'type': 'conversation.list', 'conversations': [{'id': '1'}], 'total_count': 1, 'pages': {'type': 'pages', 'page': 1, 'total_pages': 1}}

        def run(contact, shared=None):
            self.details['1'], self.pages = self.team_opened(), [copy.deepcopy(page)]
            self.contacts = {'6b1032aa8a78a9e0942b1026': contact}
            self.sync(account)
            config = {'accounts': [{**account, 'shared': shared} if shared else account]}
            reconnect_asks.intercom(self.store, config, '2026-12-09T10:00:00+00:00')
            reconnect_asks.todos(self.store, config)
            with self.store.connect() as db:
                cards = [dict(r) for r in db.execute('SELECT * FROM suggestions ORDER BY created_at')]
                self.store.machine_fix_views(db, cards)
            return cards

        named = {'type': 'contact', 'id': '6b1032aa8a78a9e0942b1026', 'name': 'Fabiano Rocha'}
        refused = urllib.error.HTTPError('https://api.intercom.io/contacts/x', 403, 'No', {}, None)
        self.assertEqual(run(named), [])  # a sign-in that reads contacts is never asked
        # nor one from a Fleet grant: someone else's sign-in, shaped as shared_connectors keeps it
        grant = {'fleet': 'fl_1', 'fleet_name': 'Team', 'service': 'intercom', 'grant': 'g1', 'at': '2026-11-08T14:55:45+00:00', 'by': 'fm_2'}
        self.assertEqual(run(refused, shared=grant), [])
        # the owner's own sign-in that they share with their Fleet is theirs to reconnect: asked like any other
        [card] = run(refused, shared={**grant, 'by': 'fm_1', 'origin': True})
        self.assertEqual((card['title'], card['body']), ('Reconnect Intercom to show your customers’ names',
                                                         'Intercom can’t read contacts, so conversations show Unknown sender. '
                                                         'Reconnect owner@example.com to fix it. Read-only.'))
        self.assertEqual((card['reconnect']['provider'], card['reconnect']['email'], card['reconnect']['source']), ('intercom', 'owner@example.com', 'intercom'))
        self.assertEqual(len(run(refused)), 1)  # once, not a to-do per sync
        self.assertEqual([c['status'] for c in run(named)], ['completed'])  # reconnected: done by itself

    def test_how_it_was_opened_is_kept_without_a_new_review(self):
        self.sync()
        with self.store.connect() as db:
            before = db.execute('SELECT version,metadata FROM events').fetchone()
        event = intercom.event(ACCOUNT, conversation(), self.helpers)
        event['metadata']['delivered_as'] = 'admin_initiated'
        self.store.commit_page(ACCOUNT['id'], {}, [event], None)
        with self.store.connect() as db:
            after = db.execute('SELECT version,metadata FROM events').fetchone()
        self.assertEqual(after['version'], before['version'])
        self.assertEqual(json.loads(after['metadata'])['delivered_as'], 'admin_initiated')

    def test_long_conversations_keep_the_opening_and_the_latest_and_say_so(self):
        raw = conversation()
        raw['conversation_parts']['total_count'] = 501
        raw['conversation_parts']['conversation_parts'][0]['body'] = 'old' + 'x' * 45000 + 'LATEST'
        row = intercom.event(ACCOUNT, raw, self.helpers)
        self.assertTrue(row['metadata']['truncated'])
        self.assertTrue(row['body'].startswith('Hello world'))
        self.assertTrue(row['body'].endswith('LATEST'))
        self.assertLessEqual(len(row['body']), 40000)
        raw['source'], raw['title'] = None, None
        self.assertEqual(intercom.event(ACCOUNT, raw, self.helpers)['title'], 'Support conversation')

    def test_cursor_commits_with_its_page_and_expired_cursor_replays_the_window(self):
        self.pages = [{'conversations': [{'id': '1'}], 'total_count': 2,
                       'pages': {'page': 1, 'total_pages': 2, 'next': {'starting_after': 'page2'}}}]
        self.assertTrue(self.sync()['more'])
        first = self.store.checkpoint(ACCOUNT['id'])
        self.assertEqual(first['window']['cursor'], 'page2')
        self.assertNotIn('watermark', first)
        self.assertEqual(len(self.rows()), 1)
        self.pages = [urllib.error.HTTPError('unused', 400, 'expired', {}, None)]
        with self.assertRaisesRegex(sources.SourceError, '^intercom:HTTP_400$'):
            self.sync()
        after = self.store.checkpoint(ACCOUNT['id'])
        self.assertEqual(after['window']['before'], first['window']['before'])
        self.assertNotIn('cursor', after['window'])
        self.assertNotIn('watermark', after)

    def test_a_failed_detail_commits_nothing(self):
        before = {'mode': 'incremental', 'watermark': 100, 'next_full': 9999999999}
        self.store.commit_page(ACCOUNT['id'], before, [], record_sync=False)
        self.details['1'] = urllib.error.HTTPError('unused', 503, 'down', {'Retry-After': '30'}, None)
        with self.assertRaises(sources.SourceError) as caught:
            self.sync()
        self.assertEqual((str(caught.exception), caught.exception.retry_after), ('intercom:HTTP_503', 30))
        self.assertEqual(self.store.checkpoint(ACCOUNT['id']), before)
        self.assertEqual(self.rows(), [])

    def test_a_repeated_or_strange_cursor_drops_the_window_without_advancing(self):
        for cursor in ('repeated', '../../admins'):
            with self.subTest(cursor=cursor):
                self.store.commit_page(ACCOUNT['id'], {}, [], record_sync=False)
                page = {'conversations': [{'id': '1'}], 'total_count': 2,
                        'pages': {'page': 1, 'total_pages': 2, 'next': {'starting_after': cursor}}}
                self.pages = [copy.deepcopy(page), copy.deepcopy(page)]
                if cursor == 'repeated':
                    self.sync()
                with self.assertRaisesRegex(sources.SourceError, '^intercom_invalid_cursor$'):
                    self.sync()
                after = self.store.checkpoint(ACCOUNT['id'])
                self.assertNotIn('window', after)
                self.assertNotIn('watermark', after)

    def workspace(self, updated):
        """Intercom's search over conversations {id: updated_at}, as it pages: newest first when asked, ten a page."""
        self.details = {cid: conversation(cid, updated=at) for cid, at in updated.items()}
        self.asked = []

        def respond(request, timeout):
            if request.selector != '/conversations/search':
                return self.respond(request, timeout)
            query = json.loads(request.data)
            after, before = (v['value'] for v in query['query']['value'])
            self.asked.append((after, before))
            found = sorted((c for c in self.details if after <= self.details[c]['updated_at'] < before),
                           key=lambda c: (self.details[c]['updated_at'], int(c)), reverse=query['sort']['order'] == 'descending')
            start = int(query['pagination'].get('starting_after', 'c0')[1:])
            size = query['pagination']['per_page']
            pages = {'page': start // size + 1, 'total_pages': -(-len(found) // size)}
            if start + size < len(found):
                pages['next'] = {'starting_after': f'c{start + size}'}
            return Response(json.dumps({'conversations': [{'id': c} for c in found[start:start + size]], 'pages': pages}).encode())
        patch('urllib.request.OpenerDirector.open', side_effect=respond).start()

    def run_until_caught_up(self, clock, seconds=20, most=400):
        for n in range(most):
            clock.return_value += seconds
            if not self.sync()['more']:
                return n + 1
        self.fail('never caught up')

    def kept(self):
        with self.store.connect() as db:
            return {r['source_id']: (r['history'], r['analyzed_version'] >= r['version'])
                    for r in db.execute('SELECT source_id,history,analyzed_version,version FROM events')}

    def test_a_busy_workspace_catches_up_newest_first_while_new_ones_keep_coming(self):
        now = 1_800_000_000
        self.workspace({str(n): now - 60 - n * 1000 for n in range(1, 601)})  # 60 pages in the week, more than a window may take
        with patch('time.time', return_value=now) as clock, patch.object(intercom, 'MAX_PAGES', 12):
            self.sync()
            self.assertEqual(set(self.kept()), {str(n) for n in range(1, 11)})  # the newest ones first
            state = self.store.checkpoint(ACCOUNT['id'])
            self.assertFalse(state['coverage_complete'])
            for _ in range(20):
                clock.return_value += 20
                self.sync()
            self.assertEqual(self.store.checkpoint(ACCOUNT['id'])['mode'], 'bootstrap')  # its first week isn't in yet
            self.details['900'] = conversation('900', updated=int(clock.return_value) - 1)  # a new one, while the week still comes in
            for _ in range(20):
                clock.return_value += 20
                self.sync()
            self.assertIn('900', self.kept())
            self.assertNotIn('600', self.kept())
            self.run_until_caught_up(clock)
            self.assertEqual(set(self.kept()), {str(n) for n in range(1, 601)} | {'900'})
            state = self.store.checkpoint(ACCOUNT['id'])
            self.assertTrue(state['coverage_complete'])
            self.assertEqual(state['mode'], 'incremental')
            self.assertLess(len(json.dumps(state)), 2000)

    def test_an_overlap_too_long_for_a_turn_never_holds_up_the_rest(self):
        now = 1_800_000_000
        self.workspace({str(n): now - n * 60 for n in range(1, 1001)})  # over 300 in the six hours each read overlaps
        with patch('time.time', return_value=now) as clock, patch.object(intercom, 'MAX_PAGES', 5):
            self.run_until_caught_up(clock)
        self.assertEqual(len(self.kept()), 1000)

    def test_many_changed_in_one_second_are_all_read(self):
        now = 1_800_000_000
        self.workspace({str(n): now - 500 for n in range(1, 121)})
        with patch('time.time', return_value=now) as clock, patch.object(intercom, 'MAX_PAGES', 3):
            self.run_until_caught_up(clock)
        self.assertEqual(len(self.kept()), 120)

    def test_weeks_without_a_read_are_read_from_where_it_stopped_ninety_days_at_most(self):
        now, day = 1_800_000_000, 86400
        self.workspace({'1': now - 2 * day, '2': now - 12 * day, '3': now - 40 * day, '4': now - 100 * day})
        self.store.commit_page(ACCOUNT['id'], {'mode': 'incremental', 'watermark': now - 20 * day, 'next_full': 0}, [], record_sync=False)
        with patch('time.time', return_value=now) as clock:
            self.run_until_caught_up(clock)
            self.assertEqual(self.kept(), {'1': (0, False), '2': (0, False)})
            self.store.commit_page(ACCOUNT['id'], {'mode': 'incremental', 'watermark': now - 200 * day}, [], record_sync=False)
            self.run_until_caught_up(clock)
        self.assertEqual(self.kept(), {'1': (0, False), '2': (0, False), '3': (1, True)})  # over a month old: history, no to-do

    def test_a_window_begun_oldest_first_starts_again_newest_first(self):
        now = 1_800_000_000
        self.workspace({str(n): now - n * 1000 for n in range(1, 31)})
        self.store.commit_page(ACCOUNT['id'], {'mode': 'bootstrap', 'window': {'after': now - 7 * 86400, 'before': now, 'full': True, 'pages': 2,
                                                                              'cursors': ['c10', 'c20'], 'cursor': 'c20'}}, [], record_sync=False)
        with patch('time.time', return_value=now) as clock:
            self.run_until_caught_up(clock)
        self.assertEqual(len(self.kept()), 30)

    def test_a_conversation_it_cannot_take_is_skipped_and_counted(self):
        self.pages = [{'type': 'conversation.list', 'conversations': [{'id': '1'}, {'id': '2'}], 'total_count': 2,
                       'pages': {'type': 'pages', 'page': 1, 'total_pages': 1}}]
        self.details['2'] = {**conversation('2'), 'conversation_parts': None}  # synthetic: no parts
        result = self.sync()
        self.assertEqual((result['events'], result['skipped']), (1, 1))
        self.assertEqual(len(self.rows()), 1)
        self.assertEqual(self.store.checkpoint(ACCOUNT['id'])['skipped_rows'], {'intercom_missing_parts': 1})

    def test_a_conversation_deleted_since_the_search_is_skipped(self):
        self.pages = [{'type': 'conversation.list', 'conversations': [{'id': '2'}, {'id': '1'}], 'total_count': 2,
                       'pages': {'type': 'pages', 'page': 1, 'total_pages': 1}}]
        self.details['2'] = urllib.error.HTTPError('unused', 404, 'gone', {}, None)
        result = self.sync()
        self.assertEqual((result['events'], result['skipped']), (1, 1))
        state = self.store.checkpoint(ACCOUNT['id'])
        self.assertEqual(state['skipped_rows'], {'intercom_404': 1})
        self.assertIn('watermark', state)

    def test_malformed_answers_never_commit(self):
        for page, label in (({'conversations': {}, 'pages': {}}, 'intercom_invalid_page'),
                            ({'conversations': [{'id': '../me'}], 'pages': {}}, 'intercom_invalid_conversation'),
                            ({'type': 'error.list', 'errors': []}, 'intercom_invalid_response')):
            with self.subTest(label=label):
                self.pages = [page]
                with self.assertRaisesRegex(sources.SourceError, '^' + label + '$'):
                    self.sync()
                self.assertIsNone(self.store.checkpoint(ACCOUNT['id']))
        self.pages = [{'conversations': [{'id': '1'}], 'pages': {}}]
        self.details['1'] = {**conversation(), 'id': '2'}
        with self.assertRaisesRegex(sources.SourceError, '^intercom_conversation_identity_mismatch$'):
            self.sync()
        self.assertEqual(self.rows(), [])

    def test_a_token_in_an_env_file_works_too(self):
        self.credential.return_value = '# saved\nINTERCOM_ACCESS_TOKEN="' + TOKEN + '"\nOTHER=1\n'
        self.sync({**ACCOUNT, 'credential_variable': 'INTERCOM_ACCESS_TOKEN'})
        self.assertEqual(len(self.rows()), 1)
        self.credential.return_value = ''
        with self.assertRaisesRegex(sources.SourceError, '^missing_intercom_credential$'):
            self.sync()

    def test_connect_through_onboarding_saves_the_checked_account(self):
        import onboarding
        folder = Path(self.temp.name)
        config_path = folder / 'config.json'
        config_path.write_text(json.dumps({'database': str(folder / 'db.sqlite'), 'accounts': [], 'credentials': {}}))

        class UI(onboarding.UI):
            interactive, explains = True, False
            def __init__(self):
                self.said, self.asked = [], []
            def say(self, text=''):
                self.said.append(str(text))
            def ask(self, prompt, default=''):
                self.asked.append(prompt)
                return default
            def secret(self, prompt):
                return TOKEN if prompt.startswith('Intercom access token') else ''
            def yes(self, prompt, default=True):
                return default
            def choose(self, prompt, options):
                self.asked.append(prompt)
                return options[0][0]

        ui = UI()
        real = machine_sources_connectors.CONNECTOR_HELPERS.credential
        with patch.object(onboarding, 'assistant', return_value=FOR_ONBOARDING):
            account = onboarding.connect(config_path, 'intercom', ui, restart=False)
        self.assertEqual((account['admin_id'], account['region'], account['workspace_id'], account['workspace_name']),
                         ('42', 'us', 'abc123', 'Example Support'))
        saved = json.loads(config_path.read_text())
        self.assertEqual(saved['accounts'][0]['admin_id'], '42')
        # Always work: no Work or personal question, the company is the workspace (renamed later as any account)
        self.assertEqual(ui.asked, [])
        self.assertEqual(saved['accounts'][0]['boundary'], 'work:Example Support')
        self.assertNotIn(TOKEN, config_path.read_text())
        self.assertNotIn(TOKEN, '\n'.join(ui.said))
        token_file = Path(saved['credentials'][account['credential']])
        self.assertEqual(token_file.read_text().strip(), TOKEN)
        self.assertEqual(token_file.stat().st_mode & 0o777, 0o600)
        self.assertIs(machine_sources_connectors.CONNECTOR_HELPERS.credential, real)


if __name__ == '__main__':
    unittest.main()
