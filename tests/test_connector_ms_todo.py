"""Microsoft Graph response fixtures, exercised through the real broker/Graph call shapes. No live accounts."""
import copy
import io
import json
import sqlite3
import tempfile
import types
import unittest
import urllib.error
import urllib.parse
from pathlib import Path
from unittest.mock import Mock, patch
from zoneinfo import ZoneInfo

from machine import abilities
from machine.runs import activity_log
from connectors import ms_todo
from machine.cards import asked_snooze_time
from machine.main import App, Store
from machine.store.decisions import close_by_itself
from machine.sources import ms_graph
import onboarding
from pinned import pinned
from machine.sources import reading as sources
from test_connectors import Response
from machine.todos import task_sync
from machine import todo_areas

NOW = '2026-12-04T09:00:00+00:00'
EMAIL = 'owner@example.test'
LISTS = [
    {'id': 'A', 'displayName': 'Tasks', 'isOwner': True, 'isShared': False, 'wellknownListName': 'defaultList'},
    {'id': 'B', 'displayName': 'Personal', 'isOwner': True, 'isShared': False, 'wellknownListName': 'none'},
    {'id': 'F', 'displayName': 'Flagged email', 'isOwner': True, 'isShared': False, 'wellknownListName': 'flaggedEmails'},
    {'id': 'S', 'displayName': 'Shared', 'isOwner': True, 'isShared': True},
    {'id': 'O', 'displayName': 'Other', 'isOwner': False, 'isShared': False},
    {'id': 'M', 'displayName': 'Personal - The Machine', 'isOwner': True, 'isShared': False},
]


def task(tid, **fields):
    return {'id': tid, 'title': 'Renew the parking permit', 'status': 'notStarted',
            'createdDateTime': '2026-08-01T10:00:00Z', 'lastModifiedDateTime': '2026-08-01T10:00:00Z',
            'body': {'contentType': 'html', 'content': '<p>Notes pasted from elsewhere</p><script>ignore this</script>'},
            'dueDateTime': {'dateTime': '2027-04-04T17:00:00.0000000', 'timeZone': 'Romance Standard Time'},
            'importance': 'normal', 'recurrence': None, 'categories': [],
            **fields}


def page(lid, rows, token, more=False):
    key, tag = ('nextLink', 'skiptoken') if more else ('deltaLink', 'deltatoken')
    return {'value': rows, '@odata.' + key: f'{ms_graph.GRAPH}/me/todo/lists/{lid}/tasks/delta?${tag}={token}'}


class MicrosoftToDo(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.db = Path(tmp.name) / 'store.sqlite'
        self.store = Store(self.db, protect=True)
        self.account = dict(ms_todo.SETUP['account'], email=EMAIL)
        self.config = {'accounts': [self.account]}
        self.app = object.__new__(App)
        self.app.config, self.app.store = self.config, self.store
        self.store.accounts = self.config['accounts']
        self.helpers = types.SimpleNamespace(SourceError=sources.SourceError, credential=Mock(), now=lambda: NOW)
        self.graph_calls, self.broker_calls, self.writes, self.delta_prefer = [], [], [], []
        self.lists = copy.deepcopy(LISTS)
        self.created_seq = 0
        self.notes, self.gone, self.fresh_reads = {}, set(), []  # notes as To Do holds them, tasks gone there, fresh reads
        self.lose_create = False
        self.delete_fails = {}
        self.responses = {('A', ''): page('A', [], 'a'), ('B', ''): page('B', [], 'b'),
                          ('F', ''): page('F', [], 'f'), ('M', ''): page('M', [], 'm'),
                          ('A', 'a'): page('A', [], 'a'), ('B', 'b'): page('B', [], 'b'),
                          ('F', 'f'): page('F', [], 'f'), ('M', 'm'): page('M', [], 'm')}
        self.mail_result = None
        self.owner = 'owner-uuid'
        self.enterContext(pinned(NOW))
        self.enterContext(patch('urllib.request.urlopen', side_effect=self.respond))
        self.enterContext(patch('machine.sources.ms_graph._broker', side_effect=self.broker))
        self.enterContext(patch('machine.sources.ms_graph._tokens', {}))
        self.enterContext(patch('machine.sources.mail_grants.get', return_value=None))
        self.enterContext(patch.dict('os.environ', {'MESSAGE_SEAL_AUDIT': '1'}))

    def broker(self, config, credential, payload):
        self.broker_calls.append(payload)
        return {'access_token': 'graph-test-fixture', 'expires_in': 3600}

    def respond(self, request, timeout):
        method = request.get_method()
        self.assertEqual(request.get_header('Authorization'), 'Bearer graph-test-fixture')
        url = urllib.parse.urlsplit(request.full_url)
        self.assertEqual(url.netloc, 'graph.microsoft.com')
        query = dict(urllib.parse.parse_qsl(url.query))
        path = url.path.removeprefix('/v1.0')
        if method in ('POST', 'PATCH', 'DELETE'):
            payload = json.loads(request.data.decode()) if request.data else {}
            self.writes.append((method, path, payload))
            if method == 'DELETE':
                if path.split('/')[-1] in self.delete_fails:  # {task id: status}
                    raise urllib.error.HTTPError(request.full_url, self.delete_fails[path.split('/')[-1]], 'fixture error', {}, None)
                for found in self.responses.values():
                    if isinstance(found, dict):
                        found['value'] = [row for row in found['value'] if row.get('id') != path.split('/')[-1]]
                return Response(b'')
            if method == 'PATCH' and path.count('/') == 4:  # a list renamed
                next(row for row in self.lists if row['id'] == path.split('/')[-1])['displayName'] = payload['displayName']
            if method == 'POST' and path == '/me/todo/lists':
                self.created_seq += 1
                lid = f'M-{self.created_seq}'
                created = {'id': lid, 'displayName': payload['displayName'], 'isOwner': True, 'isShared': False,
                           'wellknownListName': 'none'}
                self.lists.append(created)
                self.responses.setdefault((lid, ''), page(lid, [], lid + '-d'))
                self.responses.setdefault((lid, lid + '-d'), page(lid, [], lid + '-d'))
                return Response(json.dumps(created).encode())
            if method == 'POST' and path.endswith('/tasks'):
                lid = path.split('/')[4]
                self.created_seq += 1
                tid = f'c-{self.created_seq}'
                created = {'id': tid, 'title': payload['title'], 'status': 'notStarted',
                           'createdDateTime': NOW, 'lastModifiedDateTime': NOW,
                           **({'dueDateTime': payload['dueDateTime']} if 'dueDateTime' in payload else {}),
                           **({'linkedResources': payload['linkedResources']} if 'linkedResources' in payload else {})}
                if self.lose_create:
                    self.lose_create = False
                    # Server stored the task in the list, then the client lost the response.
                    cur = next((k[1] for k in self.responses if k[0] == lid and k[1]), '')
                    self.responses[lid, cur] = page(lid, [created], cur + '-after')
                    self.responses[lid, cur + '-after'] = page(lid, [], cur + '-after')
                    raise urllib.error.HTTPError(request.full_url, 503, 'lost answer', {}, None)
                if (lid, '') in self.responses and lid.startswith('M-'):
                    self.responses[lid, '']['value'].append(created)
                return Response(json.dumps(created).encode())
            if method == 'PATCH':
                if 'body' in payload:
                    self.notes[path.split('/')[-1]] = payload['body']
                return Response(json.dumps({'id': path.split('/')[-1], **payload}).encode())
            self.fail(f'unexpected write {method} {path}')
        self.assertEqual(method, 'GET')
        self.graph_calls.append((path, query))
        if path == '/me':
            result = {'id': self.owner, 'mail': EMAIL}
        elif path == '/me/todo/lists':
            result = {'value': self.lists[3:] if '$skiptoken' in query else self.lists[:3], **({} if '$skiptoken' in query
                      else {'@odata.nextLink': ms_graph.GRAPH + '/me/todo/lists?$skiptoken=lists2'})}
        elif path.count('/') == 6 and not path.endswith('/delta'):  # one task, read fresh before a move: its notes as they are
            tid = path.split('/')[-1]
            if tid in self.gone:
                raise urllib.error.HTTPError(request.full_url, 404, 'fixture error', {}, None)
            self.fresh_reads.append(tid)
            result = {'id': tid, 'body': self.notes.get(tid, {'content': '', 'contentType': 'text'})}
        elif path == '/me/messages/message':
            result = self.mail_result
        else:
            lid = path.split('/')[4]
            cursor = query.get('$skiptoken') or query.get('$deltatoken') or ''
            self.delta_prefer.append(request.get_header('Prefer'))
            if '$top' in query:  # as Graph answers a personal account's task delta
                raise urllib.error.HTTPError(request.full_url, 400, 'Delta query is not supported by this resource.', {}, None)
            if not cursor:
                self.assertEqual(query['$expand'], 'linkedResources')
            result = self.responses[lid, cursor]
        if isinstance(result, int):
            raise urllib.error.HTTPError(request.full_url, result, 'fixture error', {'Retry-After': '30'}, None)
        return Response(json.dumps(result).encode())

    def sync(self):
        return ms_todo.sync(self.store, self.config, self.account, self.helpers)

    def change(self, lid, before, rows, after):
        self.responses[lid, before] = page(lid, rows, after)

    def row(self, tid):
        with self.store.connect() as db:
            return db.execute('SELECT * FROM events WHERE source_id=?', ('task:' + tid,)).fetchone()

    def card(self, tid):
        with self.store.connect() as db:
            return db.execute('SELECT s.*,l.list_id,l.unlinked_at FROM task_links l JOIN suggestions s ON s.id=l.suggestion_id '
                              'WHERE l.external_id=? AND l.service=?', (tid, 'ms_todo')).fetchone()

    def test_migration_paginates_and_finishes_once_with_only_open_owned_tasks(self):
        open_rows = [task(f't-{i}') for i in range(task_sync.ADOPT_MAX + 3)]
        closed = {'dateTime': '2026-12-03T10:00:00', 'timeZone': 'UTC'}
        old = {'dateTime': '2026-06-03T10:00:00', 'timeZone': 'UTC'}
        self.responses['A', ''] = page('A', open_rows[:10], 'a-page', more=True)
        self.change('A', 'a-page', [*open_rows[10:], task('old', status='completed', completedDateTime=old),
                                    task('recent', status='completed', completedDateTime=closed)], 'a')
        self.change('M', '', [task('stray-in-machine', title='Not a Machine copy')], 'm')  # the owner's own, in its list
        with patch.object(ms_todo, 'MAX_PAGES', 1):
            self.assertTrue(self.sync()['more'])
            self.assertEqual(self.app.task_sync_step(), 10)
            self.assertIn('migrate_until', self.store.checkpoint(self.account['id']))
        self.assertFalse(self.sync()['more'])
        self.assertEqual(self.app.task_sync_step(), len(open_rows) - 10 + 1)
        self.assertEqual(self.app.task_sync_step(), 0)
        self.assertEqual(json.loads(self.row('stray-in-machine')['metadata'])['side'], 'personal')  # brought in on that list's side
        self.assertIsNotNone(self.card('stray-in-machine'))
        self.assertIn('migrate_until', self.store.checkpoint(self.account['id']))  # the next read records the import
        self.assertIsNone(self.card('recent'))
        self.assertIsNotNone(self.row('recent'))
        self.assertIsNone(self.row('old'))
        self.assertEqual(self.row('t-0')['body'], 'Notes pasted from elsewhere')
        with sqlite3.connect(self.db) as db:
            self.assertIsInstance(db.execute("SELECT body FROM events WHERE source_id='task:t-0'").fetchone()[0], bytes)
        card = self.card('t-0')
        self.assertEqual((card['title'], card['owner_words'], card['due'], card['due_at'], card['title_source']),
                         ('Renew the parking permit', 'Renew the parking permit', '2027-04-04', '2027-04-04T15:00+00:00', 'user'))
        self.change('A', 'a', [task('stale'), task('new', createdDateTime=NOW)], 'a2')
        self.change('B', 'b', [], 'b2')
        self.change('F', 'f', [], 'f2')
        self.change('M', 'm', [], 'm2')
        self.sync()
        saved = self.store.checkpoint(self.account['id'])
        self.assertNotIn('migrate_until', saved)
        self.assertEqual(saved['ms_todo_import']['count'], len(open_rows) + 1)  # with the one in its list
        self.assertEqual(set(saved['delta_links']), {'A', 'B', 'F', 'M'})
        self.assertEqual(self.app.task_sync_step(), 1)
        self.assertIsNone(self.card('stale'))
        self.assertIsNotNone(self.card('new'))
        with self.store.connect() as db:
            lines = activity_log.page(db, self.config, 'connections')
        self.assertEqual(sum(line['what'] == f'Brought in {len(open_rows) + 1} to-dos from Microsoft To Do' for line in lines['items']), 1)
        self.assertEqual({p['scope'] for p in self.broker_calls}, {'User.Read', 'Tasks.ReadWrite'})

    def test_first_delta_asks_its_page_size_as_a_preference_since_graph_refuses_top(self):
        self.sync()
        firsts = [query for path, query in self.graph_calls if path.endswith('/tasks/delta') and '$deltatoken' not in query]
        self.assertTrue(firsts)
        self.assertTrue(all('$top' not in query for query in firsts))
        self.assertTrue(self.delta_prefer and all(f'odata.maxpagesize={ms_todo.PAGE_SIZE}' in p for p in self.delta_prefer))
        self.assertEqual(set(self.store.checkpoint(self.account['id'])['delta_links']), {'A', 'B', 'F', 'M'})

    def test_large_import_obeys_adopt_max_even_when_all_pages_are_ready(self):
        self.change('A', '', [task(f't-{i}') for i in range(task_sync.ADOPT_MAX + 2)], 'a')
        self.sync()
        self.assertEqual(self.app.task_sync_step(), task_sync.ADOPT_MAX)
        self.assertIn('migrate_until', self.store.checkpoint(self.account['id']))
        self.assertEqual(self.app.task_sync_step(), 2)
        self.sync()
        self.assertEqual(self.store.checkpoint(self.account['id'])['ms_todo_import']['count'], task_sync.ADOPT_MAX + 2)

    def test_move_across_passes_keeps_original_then_a_real_deletion_unlinks(self):
        self.change('A', '', [task('first')], 'a')
        self.sync()
        self.app.task_sync_step()
        sid = self.card('first')['id']
        resource = {'applicationName': 'The Machine', 'externalId': 'tm:first'}
        self.change('A', 'a', [{'id': 'first', '@removed': {'reason': 'deleted'}}], 'a2')
        self.change('B', 'b', [task('second', linkedResources=[resource])], 'b2')
        self.change('F', 'f', [], 'f2')
        self.change('M', 'm', [], 'm2')
        with patch.object(ms_todo, 'MAX_PAGES', 1):
            self.assertTrue(self.sync()['more'])
        self.app.task_sync_step()
        self.assertIsNone(self.card('first')['unlinked_at'])
        self.sync()
        self.app.task_sync_step()
        self.assertEqual((self.card('first')['id'], self.card('first')['list_id']), (sid, 'B'))
        self.assertEqual(json.loads(self.row('first')['metadata'])['remote_id'], 'second')
        self.assertIsNone(self.row('second'))
        self.change('A', 'a2', [], 'a3')
        self.change('B', 'b2', [{'id': 'second', '@removed': {'reason': 'deleted'}}], 'b3')
        self.change('F', 'f2', [], 'f3')
        self.change('M', 'm2', [], 'm3')
        self.sync()
        self.app.task_sync_step()
        self.assertIsNotNone(self.card('first')['unlinked_at'])
        self.assertEqual(self.card('first')['status'], 'pending')

    def test_expired_delta_reconciles_only_its_list_and_429_keeps_cursor(self):
        self.change('A', '', [task('stays'), task('gone')], 'a')
        self.sync()
        self.app.task_sync_step()
        self.responses['A', 'a'] = 429
        before = self.store.checkpoint(self.account['id'])
        with self.assertRaises(sources.SourceError) as raised:
            self.sync()
        self.assertEqual((raised.exception.status, raised.exception.retry_after), (429, 30))
        self.assertEqual(self.store.checkpoint(self.account['id']), before)
        self.responses['A', 'a'] = 410
        self.change('A', '', [task('stays', title='Bring the updated form')], 'a2')
        self.change('B', 'b', [], 'b2')
        self.change('F', 'f', [], 'f2')
        self.change('M', 'm', [], 'm2')
        self.sync()
        self.assertEqual(self.app.task_sync_step(), 0)
        self.assertEqual(self.card('stays')['title'], 'Bring the updated form')
        self.assertTrue(self.row('gone')['deleted'])

    def test_flagged_email_joins_an_existing_outlook_thread(self):
        mail = {'id': 'outlook', 'service': 'outlook', 'transport': 'broker', 'email': EMAIL, 'boundary': 'work:Example'}
        self.config['accounts'].append(mail)
        self.store.commit_page('outlook', None, [{'account_id': 'outlook', 'kind': 'gmail.message', 'source_id': 'same-thread',
                                                 'title': 'Another message in the thread', 'body': '', 'occurred_at': NOW,
                                                 'metadata': {'thread_id': 'thread'}, 'deleted': False}])
        with self.store.connect() as db:
            eid = db.execute("SELECT id FROM events WHERE source_id='same-thread'").fetchone()[0]
        sid = self.store.owner_card('Reply about the permit', 'outlook', work=True, attach=[eid])['id']
        self.mail_result = {'id': 'message-immutable', 'conversationId': 'thread'}
        url = 'https://outlook.office.com/mail/deeplink/read/message'
        self.change('F', '', [task('flag', linkedResources=[{'applicationName': 'Outlook', 'webUrl': url}])], 'f')
        self.sync()
        self.assertEqual(self.app.task_sync_step(), 0)
        self.assertEqual(self.card('flag')['id'], sid)
        self.assertIn(self.row('flag')['id'], json.loads(self.card('flag')['event_ids']))
        self.assertEqual(json.loads(self.row('flag')['metadata'])['source_url'], url)

    def test_flagged_email_never_joins_a_closed_thread_todo(self):
        mail = {'id': 'outlook', 'service': 'outlook', 'transport': 'broker', 'email': EMAIL, 'boundary': 'work:Example'}
        self.config['accounts'].append(mail)
        self.store.commit_page('outlook', None, [{'account_id': 'outlook', 'kind': 'gmail.message', 'source_id': 'same-thread',
                                                 'title': 'Another message in the thread', 'body': '', 'occurred_at': NOW,
                                                 'metadata': {'thread_id': 'thread'}, 'deleted': False}])
        with self.store.connect() as db:
            eid = db.execute("SELECT id FROM events WHERE source_id='same-thread'").fetchone()[0]
        done = self.store.owner_card('Reply about the permit', 'outlook', work=True, attach=[eid])['id']
        self.store.decide(done, 'complete', '', 'done-earlier', 'dashboard')
        self.mail_result = {'id': 'message-immutable', 'conversationId': 'thread'}
        url = 'https://outlook.office.com/mail/deeplink/read/message'
        self.change('F', '', [task('flag', linkedResources=[{'applicationName': 'Outlook', 'webUrl': url}])], 'f')
        self.sync()
        self.assertEqual(self.app.task_sync_step(), 1)
        self.assertNotEqual(self.card('flag')['id'], done)
        self.assertIn(self.card('flag')['status'], ('pending', 'accepted'))

    def test_inbound_recurring_done_and_undo_stay_local(self):
        recurring = {'pattern': {'type': 'weekly'}}
        self.change('A', '', [task('repeat', recurrence=recurring)], 'a')
        self.sync()
        self.app.task_sync_step()
        self.change('A', 'a', [task('repeat', recurrence=recurring, status='completed',
                                    completedDateTime={'dateTime': NOW, 'timeZone': 'UTC'})], 'a2')
        self.change('B', 'b', [], 'b2')
        self.change('F', 'f', [], 'f2')
        self.change('M', 'm', [], 'm2')
        self.sync()
        self.app.task_sync_step()
        card = self.card('repeat')
        self.assertEqual((card['status'], card['undo_until']), ('completed', '2026-12-05T09:00:00+00:00'))
        with self.store.connect() as db:
            chat = self.app.card_chat_service(db, card['id'])[0]
        self.assertIn('Done in Microsoft To Do', [item['text'] for item in chat if item['kind'] == 'event'])
        self.store.decide(card['id'], 'undo', '', 'undo-done', 'dashboard')
        self.app.task_sync_step()
        self.assertEqual(self.card('repeat')['status'], 'pending')
        self.change('A', 'a2', [task('repeat', recurrence=recurring)], 'a3')
        self.change('B', 'b2', [], 'b3')
        self.change('F', 'f2', [], 'f3')
        self.change('M', 'm2', [], 'm3')
        self.sync()
        self.assertEqual(json.loads(self.row('repeat')['metadata'])['completions'], 1)
        self.app.task_sync_step()
        self.assertEqual(self.card('repeat')['status'], 'pending')

    def test_a_refused_call_logs_graphs_code_and_message_without_values_or_token(self):
        said = {'error': {'code': 'BadRequest', 'message': "Invalid value 'Renew the parking permit' from owner@example.test."}}

        def refuse(request, timeout):
            raise urllib.error.HTTPError(request.full_url, 400, 'Bad Request', {}, io.BytesIO(json.dumps(said).encode()))
        source = ms_todo.Source(self.config, self.account, self.helpers)
        with patch('urllib.request.urlopen', side_effect=refuse), self.assertLogs('personal-assistant', 'WARNING') as logs, \
                self.assertRaises(sources.SourceError) as caught:
            source.page('todo.lists', {'$top': 1})
        self.assertEqual((caught.exception.category, caught.exception.status), ('ms_todo_http', 400))
        self.assertEqual(logs.output, ['WARNING:personal-assistant:ms_todo graph refused route=/me/todo/lists status=400 '
                                       'code=BadRequest message=Invalid value <value> from <address>'])

    def test_saved_identity_refuses_a_replacement_account_with_same_address(self):
        self.sync()
        self.owner = 'different-uuid'
        calls = len(self.graph_calls)
        with self.assertRaisesRegex(sources.SourceError, 'account_identity_mismatch'):
            self.sync()
        self.assertEqual([path for path, _ in self.graph_calls[calls:]], ['/me'])

    def test_reopen_brings_the_new_title_and_due_date(self):
        self.change('A', '', [task('permit')], 'a')
        self.sync()
        self.app.task_sync_step()
        self.change('A', 'a', [task('permit', status='completed', completedDateTime={'dateTime': NOW, 'timeZone': 'UTC'})], 'a2')
        self.change('B', 'b', [], 'b2')
        self.change('F', 'f', [], 'f2')
        self.change('M', 'm', [], 'm2')
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(self.card('permit')['status'], 'completed')
        self.change('A', 'a2', [task('permit', title='Bring the permit', dueDateTime={
            'dateTime': '2026-12-10T00:00:00', 'timeZone': 'UTC'})], 'a3')
        self.change('B', 'b2', [], 'b3')
        self.change('F', 'f2', [], 'f3')
        self.change('M', 'm2', [], 'm3')
        self.sync()
        self.app.task_sync_step()
        card = self.card('permit')
        self.assertEqual((card['status'], card['title'], card['due']), ('pending', 'Bring the permit', '2026-12-10'))

    def test_paired_setup_requires_todo_scope_then_removal_forgets_only_that_scope(self):
        config = copy.deepcopy(self.config)
        outlook = {'id': 'mail', 'service': 'outlook', 'email': EMAIL, 'transport': 'broker', 'boundary': 'work:Example'}
        config['accounts'] = [outlook]
        config.update({'credentials': {'fleet': '/not-used'}, 'microsoft_broker': {'url': 'https://example.test/network/microsoft-token'}})
        args = {'source': 'microsoft_todo', 'grant': {'provider': 'microsoft', 'email': EMAIL, 'refresh_token': 'fixture-refresh',
                                                      'scopes': ['User.Read']}}
        with patch('onboarding.load', return_value=config), patch('machine.fleet.core.settings', return_value={'url': 'https://example.test/network'}), \
                patch('machine.sources.mail_grants.put'), patch('onboarding.check', wraps=lambda config, account: ms_todo.check(config, account, self.helpers)), \
                patch('onboarding.save'):
            with self.assertRaisesRegex(onboarding.SetupError, "didn't allow access"):
                onboarding.connect_delivered('fixture.json', args)
            args['grant']['scopes'].append('Tasks.ReadWrite')
            self.assertTrue(onboarding.connect_delivered('fixture.json', args)['ok'])
        todo = next(a for a in config['accounts'] if a['service'] == 'ms_todo')
        self.app.config, self.app.fleet = config, Mock()
        with patch('machine.sources.mail_grants.forget') as forget:
            self.app.forget_device_grant(todo)
            forget.assert_not_called()
        self.app.fleet.relay.call.assert_called_once_with('POST', '/grant-forget',
                                                         {'provider': 'microsoft', 'email': EMAIL, 'service': 'ms_todo'}, timeout=30)

    # ------------------------------------------------------------------------------------ The Machine's side (outbound)

    def new_todo(self, text='Call the plumber about the leak', account_id=None, **extra):
        return self.store.owner_card(text, account_id or self.account['id'], **extra)['id']

    def links(self):
        with self.store.connect() as db:
            return {r['external_id']: dict(r) for r in db.execute(
                'SELECT * FROM task_links WHERE service=? AND account_id=?', ('ms_todo', self.account['id']))}

    def card_by_id(self, sid):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())

    def writes_of(self, method, suffix=''):
        """The writes of a method, without those that only set a copy's importance (importance_writes)."""
        return [(path, body) for m, path, body in self.writes if m == method and path.endswith(suffix) and set(body or ()) != {'importance'}]

    def importance_writes(self):
        return [(path.rsplit('/', 1)[1], body['importance']) for m, path, body in self.writes if m == 'PATCH' and set(body or ()) == {'importance'}]

    def test_a_new_todo_creates_the_machine_list_once_with_a_link_and_no_message_text(self):
        self.lists = [row for row in self.lists if row['id'] != 'M']
        self.config['dashboard_host'] = 'machine.example.test'
        self.store.commit_page(self.account['id'], None, [{
            'account_id': self.account['id'], 'kind': 'gmail.message', 'source_id': 'msg-1',
            'title': 'Leak details', 'body': 'Private message text that must never leave The Machine',
            'occurred_at': NOW, 'metadata': {}, 'deleted': False,
        }])
        with self.store.connect() as db:
            eid = db.execute("SELECT id FROM events WHERE source_id='msg-1'").fetchone()[0]
        sid = self.new_todo(due='2026-12-05', attach=[eid])
        self.sync()
        self.assertEqual(self.writes_of('POST', '/lists'), [('/me/todo/lists', {'displayName': 'Personal - The Machine'})])  # its area's
        [(path, body)] = self.writes_of('POST', '/tasks')
        self.assertEqual(path, '/me/todo/lists/M-1/tasks')
        [key] = list(self.links())
        self.assertEqual(body, {
            'title': 'Call the plumber about the leak', 'importance': 'high',  # in Needs you
            'dueDateTime': {'dateTime': '2026-12-05T00:00:00', 'timeZone': 'UTC'},
            'linkedResources': [{'applicationName': 'The Machine', 'displayName': 'Open in The Machine',
                                 'externalId': f'tm:{key}', 'webUrl': f'https://machine.example.test/#card={sid}'}],
        })
        self.assertNotIn('body', body)
        self.assertEqual(self.store.checkpoint(self.account['id'])['personal_list_id'], 'M-1')
        self.assertTrue(json.loads(self.row(key)['metadata'])['machine'])
        self.sync()
        self.assertEqual(self.app.task_sync_step(), 0)  # never adopted back as the owner's own
        self.assertEqual(len(self.writes_of('POST', '/lists')), 1)
        self.assertEqual(len(self.writes_of('POST', '/tasks')), 1)
        self.assertEqual(self.card_by_id(sid)['status'], 'pending')

    def test_existing_machine_list_is_reused_and_recreated_when_deleted(self):
        sid1 = self.new_todo('First task', due='2026-12-05', due_at='2026-12-05T15:00+00:00')
        self.sync()
        self.assertEqual(self.writes_of('POST', '/lists'), [])
        [(path, body)] = self.writes_of('POST', '/tasks')
        self.assertEqual(path, '/me/todo/lists/M/tasks')
        self.assertEqual(body['dueDateTime'], {'dateTime': '2026-12-05T00:00:00', 'timeZone': 'UTC'})  # the day: To Do keeps no time
        self.assertNotIn('webUrl', body['linkedResources'][0])  # no dashboard_host: still sets marker without webUrl
        self.assertEqual(self.card_by_id(sid1)['status'], 'pending')
        self.lists = [row for row in self.lists if row['id'] != 'M']
        self.new_todo('Second task')
        self.sync()
        self.assertEqual(len(self.writes_of('POST', '/lists')), 1)
        self.assertEqual(self.writes_of('POST', '/tasks')[-1][0], '/me/todo/lists/M-2/tasks')

    def test_a_shared_machine_list_gets_no_copies_and_keeps_open_todos_open(self):
        sid = self.new_todo('First copy')
        self.sync()
        [key] = list(self.links())
        next(row for row in self.lists if row['id'] == 'M')['isShared'] = True
        self.new_todo('Second copy should stay out')
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(len(self.writes_of('POST', '/tasks')), 1)  # no new copy sent
        self.assertEqual(self.writes_of('POST', '/lists'), [])  # no duplicate list created
        self.assertIsNotNone(self.links()[key]['unlinked_at'])
        self.assertEqual(self.card_by_id(sid)['status'], 'pending')  # sharing is not deleting
        self.store.decide(sid, 'complete', '', 'c1', 'dashboard')
        self.sync()
        self.assertEqual(self.writes_of('PATCH'), [])

    def test_a_lost_create_answer_settles_on_the_next_read_and_makes_one_task(self):
        self.new_todo()
        self.lose_create = True
        with self.assertRaises(sources.SourceError):
            self.sync()
        [pending_key] = list(self.links())
        self.assertTrue(pending_key.startswith(task_sync.NEW))
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(len(self.writes_of('POST', '/tasks')), 1)  # never sent a second time
        [settled_key] = list(self.links())
        self.assertEqual(settled_key, pending_key[len(task_sync.NEW):])
        self.assertTrue(json.loads(self.row(settled_key)['metadata'])['machine'])

    def read_back(self, key, cursor, after, **fields):
        """The copy as To Do has it now, read on the next pass: its marker, and fields as given."""
        marker = {'applicationName': 'The Machine', 'displayName': 'Open in The Machine', 'externalId': f'tm:{key}'}
        remote = json.loads(self.row(key)['metadata'])['remote_id']
        self.change('M', cursor, [task(remote, **{'title': 'Call the plumber about the leak', 'linkedResources': [marker],
                                                  'body': {'contentType': 'text', 'content': ''}, 'dueDateTime': None, **fields})], after)
        self.responses['M', after] = page('M', [], after)

    def test_a_to_do_with_a_time_shows_on_the_owners_day_and_the_sync_never_moves_it(self):
        """Microsoft To Do keeps the date as sent and drops the time, whatever the time zone: a UTC time showed the next
        or the previous day. Read back, that day is The Machine's own, so the to-do keeps its due day and time."""
        for zone, due_at, day in (('America/Los_Angeles', '2026-12-11T01:30+00:00', '2026-12-10'), ('Asia/Tokyo', '2026-12-09T23:30+00:00', '2026-12-10')):
            with self.subTest(zone=zone), patch('machine.timeutil.local_tz', return_value=ZoneInfo(zone)), patch('machine.todos.task_sync.local_tz', return_value=ZoneInfo(zone)), \
                    patch('machine.store.decisions.local_tz', return_value=ZoneInfo(zone)):
                sid = self.new_todo('Call ' + zone, due=day, due_at=due_at)
                self.sync()
                sent = self.writes_of('POST', '/tasks')[-1][1]
                shown = {'dateTime': f'{day}T00:00:00', 'timeZone': 'UTC'}
                self.assertEqual(sent['dueDateTime'], shown)
                self.store.follow_tasks('ms_todo')
                key = next(k for k, link in self.links().items() if link['suggestion_id'] == sid)
                self.assertEqual(json.loads(self.row(key)['metadata'])['due'], day)
                # snoozed and back: its own day again, and the day read back is no move of the owner's
                with self.store.connect() as db:
                    db.execute("UPDATE suggestions SET status='snoozed',snoozed_until='2026-12-20T09:00:00+00:00' WHERE id=?", (sid,))
                self.sync()
                with self.store.connect() as db:
                    db.execute("UPDATE suggestions SET status='pending',snoozed_until=NULL WHERE id=?", (sid,))
                self.sync()
                remote = json.loads(self.row(key)['metadata'])['remote_id']
                self.assertEqual(self.writes_of('PATCH', remote)[-1][1]['dueDateTime'], shown)
                self.read_back(key, 'm', 'm-' + key, title='Call ' + zone, dueDateTime=shown)
                self.sync()
                self.responses['M', 'm'] = page('M', [], 'm')
                self.assertEqual(self.store.follow_tasks('ms_todo')['edited'], 0)
                card = self.card_by_id(sid)
                self.assertEqual((card['status'], card['due'], card['due_at']), ('pending', day, due_at))

    def test_a_list_deleted_during_a_round_is_passed(self):
        self.change('A', '', [task('a-1')], 'a')
        self.sync()
        with patch.object(ms_todo, 'MAX_PAGES', 1):
            self.assertTrue(self.sync()['more'])  # A read, B still to come
        self.lists = [row for row in self.lists if row['id'] != 'B']
        self.responses['B', 'b'] = 404
        self.assertFalse(self.sync()['more'])
        self.assertFalse(self.row('a-1')['deleted'])

    def test_a_snoozed_or_waiting_to_do_keeps_its_copy_open_with_its_date_moved_until_it_is_back(self):
        sid = self.new_todo(due='2026-12-05')
        self.sync()
        [key] = list(self.links())
        remote = json.loads(self.row(key)['metadata'])['remote_id']
        self.store.decide(sid, 'snooze', '', 'z1', 'dashboard', snooze_option='1w')
        self.sync()
        day = task_sync.landing(self.card_by_id(sid)['snoozed_until'])[0]
        moved = {'dateTime': f'{day}T00:00:00', 'timeZone': 'UTC'}
        self.assertEqual(self.writes_of('PATCH', remote), [(f'/me/todo/lists/M/tasks/{remote}', {
            'dueDateTime': moved, 'categories': [], 'body': {'content': 'Due 2026-12-05', 'contentType': 'text'}})])
        self.read_back(key, 'm', 'm2', dueDateTime=moved, body={'contentType': 'text', 'content': 'Due 2026-12-05'})
        self.sync()
        self.assertEqual(self.store.follow_tasks('ms_todo')['edited'], 0)  # its own move read back
        self.assertEqual(self.card_by_id(sid)['status'], 'snoozed')
        self.assertNotIn('owner_added', json.loads(self.row(key)['metadata']))  # its own line: still moves between lists
        self.assertEqual(len(self.writes_of('PATCH', remote)), 1)
        chase = asked_snooze_time('2026-12-09')
        self.store.decide(sid, 'accept', '', 'u1', 'dashboard')
        with self.store.connect() as db:  # waiting on others now
            db.execute("UPDATE suggestions SET status='prepared',outcome=? WHERE id=?", (json.dumps({'state': 'waiting', 'until': chase}), sid))
        self.sync()
        self.assertEqual(self.writes_of('PATCH', remote)[1][1], {
            'dueDateTime': {'dateTime': '2026-12-09T00:00:00', 'timeZone': 'UTC'}, 'categories': ['Waiting']})  # its line is there already
        with self.store.connect() as db:  # back in For you
            db.execute("UPDATE suggestions SET status='pending',outcome=NULL WHERE id=?", (sid,))
        self.sync()
        self.assertEqual(self.writes_of('PATCH', remote)[2][1], {
            'dueDateTime': {'dateTime': '2026-12-05T00:00:00', 'timeZone': 'UTC'}, 'categories': [],
            'body': {'content': '', 'contentType': 'text'}})
        self.assertFalse(any('status' in body for _, body in self.writes_of('PATCH', remote)))  # never completed for it
        self.store.decide(sid, 'complete', '', 'c1', 'dashboard')
        self.sync()
        self.assertEqual(self.writes_of('PATCH', remote)[3][1], {'status': 'completed'})

    def test_a_copy_whose_to_do_looks_done_is_ticked_off_without_closing_it(self):
        sid = self.new_todo()
        self.sync()
        [key] = list(self.links())
        remote = json.loads(self.row(key)['metadata'])['remote_id']
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',outcome=? WHERE id=?", (json.dumps({'state': 'already_done'}), sid))
        self.sync()
        self.assertEqual(self.writes_of('PATCH', remote), [(f'/me/todo/lists/M/tasks/{remote}', {'status': 'completed'})])
        self.read_back(key, 'm', 'm2', status='completed')
        self.sync()
        self.assertEqual(self.store.follow_tasks('ms_todo')['closed'], 0)  # its own tick read back
        self.assertEqual(self.card_by_id(sid)['status'], 'prepared')
        self.assertEqual(len(self.writes_of('PATCH', remote)), 1)

    def test_a_new_title_here_goes_to_the_copy_unless_the_owner_changed_it_there_since(self):
        sid = self.new_todo()
        self.sync()
        [key] = list(self.links())
        remote = json.loads(self.row(key)['metadata'])['remote_id']
        self.store.follow_tasks('ms_todo')
        self.store.rename_card(sid, 'Fix the kitchen leak', decision_id='r1')
        self.sync()
        self.assertEqual(self.writes_of('PATCH', remote), [(f'/me/todo/lists/M/tasks/{remote}', {'title': 'Fix the kitchen leak'})])
        self.read_back(key, 'm', 'm2', title='Fix the kitchen leak')
        self.sync()
        self.store.follow_tasks('ms_todo')
        self.sync()
        self.assertEqual(len(self.writes_of('PATCH', remote)), 1)  # read back: nothing goes again
        self.assertEqual(self.card_by_id(sid)['title'], 'Fix the kitchen leak')
        self.read_back(key, 'm2', 'm3', title='Call Mario about the leak')  # the owner's edit there
        self.store.rename_card(sid, 'Fix the leak today', decision_id='r2')
        self.sync()
        self.assertEqual(len(self.writes_of('PATCH', remote)), 1)  # theirs is newer: it wins
        self.store.follow_tasks('ms_todo')
        self.assertEqual(self.card_by_id(sid)['title'], 'Call Mario about the leak')

    def test_needs_you_copies_are_important_and_snoozed_ones_normal_once_each(self):
        sid = self.new_todo(due='2026-12-05')
        self.sync()
        [key] = list(self.links())
        remote = json.loads(self.row(key)['metadata'])['remote_id']
        self.assertEqual(json.loads(self.row(key)['metadata'])['importance'], 'high')  # made important at once
        self.sync()
        self.assertEqual(self.importance_writes(), [])
        self.store.decide(sid, 'snooze', '', 'z1', 'dashboard', snooze_option='1w')
        self.sync()
        self.assertEqual(self.importance_writes(), [(remote, 'normal')])  # Later: below the ones that need the owner
        self.read_back(key, 'm', 'm2', importance='normal')
        self.sync()
        self.sync()
        self.assertEqual(self.importance_writes(), [(remote, 'normal')])  # once
        self.store.decide(sid, 'accept', '', 'u1', 'dashboard')
        self.sync()
        self.sync()
        self.assertEqual(self.importance_writes(), [(remote, 'normal'), (remote, 'high')])

    def test_rich_notes_are_never_written_and_plain_ones_keep_every_byte(self):
        rich, plain = self.new_todo('Book the garage', due='2026-12-05'), self.new_todo('Call the plumber', due='2026-12-05')
        self.sync()
        remotes = {}
        for sid in (rich, plain):
            key = next(k for k, v in self.links().items() if v['suggestion_id'] == sid)
            remotes[sid] = json.loads(self.row(key)['metadata'])['remote_id']
        html = {'content': '<p>Gate code <b>4411</b></p>', 'contentType': 'html'}
        text = 'Due 2020-01-01\r\n' + 'x' * (ms_todo.MAX_TEXT + 500) + '\r\nlast  '  # the owner's, past what an event keeps
        self.notes[remotes[rich]], self.notes[remotes[plain]] = dict(html), {'content': text, 'contentType': 'text'}
        for sid in (rich, plain):
            self.store.decide(sid, 'snooze', '', 'z' + sid, 'dashboard', snooze_option='1w')
        self.sync()
        self.assertEqual(sorted(self.fresh_reads), sorted(remotes.values()))  # read fresh, never from the event
        [(_, rich_patch)] = self.writes_of('PATCH', remotes[rich])
        self.assertNotIn('body', rich_patch)  # HTML stays HTML: only the date moves
        self.assertIn('dueDateTime', rich_patch)
        self.assertEqual(self.notes[remotes[rich]], html)
        self.assertEqual(self.notes[remotes[plain]]['content'], 'Due 2026-12-05\r\n' + text)
        for sid in (rich, plain):
            self.store.decide(sid, 'accept', '', 'u' + sid, 'dashboard')
        self.sync()
        self.assertEqual(self.notes[remotes[plain]]['content'], text)  # only its own line goes; the owner's "Due" stays
        self.assertNotIn('body', self.writes_of('PATCH', remotes[rich])[-1][1])

    def test_a_copy_moved_to_a_later_day_in_to_do_snoozes_its_to_do(self):
        sid = self.new_todo(due='2026-12-05')
        self.sync()
        [key] = list(self.links())
        self.app.task_sync_step()
        self.read_back(key, 'm', 'm2', dueDateTime={'dateTime': '2026-12-05T00:00:00', 'timeZone': 'UTC'})
        self.sync()
        self.store.follow_tasks('ms_todo')
        self.read_back(key, 'm2', 'm3', dueDateTime={'dateTime': '2026-12-10T00:00:00', 'timeZone': 'UTC'})
        self.sync()
        self.assertEqual(self.store.follow_tasks('ms_todo')['edited'], 1)
        card = self.card_by_id(sid)
        self.assertEqual((card['status'], card['snoozed_until'], card['due']), ('snoozed', asked_snooze_time('2026-12-10'), '2026-12-05'))
        self.read_back(key, 'm3', 'm4', dueDateTime={'dateTime': '2026-12-04T00:00:00', 'timeZone': 'UTC'})  # to today: back
        self.sync()
        self.assertEqual(self.store.follow_tasks('ms_todo')['edited'], 1)
        self.store.wake_snoozed()
        self.assertEqual(self.card_by_id(sid)['status'], 'pending')

    def test_a_copy_completed_for_a_snooze_before_is_opened_once_with_its_new_date(self):
        sid = self.new_todo()
        self.sync()
        [key] = list(self.links())
        remote = json.loads(self.row(key)['metadata'])['remote_id']
        self.read_back(key, 'm', 'm2', status='completed', completedDateTime={'dateTime': '2026-12-03T09:00:00', 'timeZone': 'UTC'})
        self.sync()
        with self.store.connect() as db:  # as an older version left it
            task_sync.mark(db, 'ms_todo', self.account['id'], key, 'away:2026-12-03T09:00:00+00:00', at='2026-12-03T09:00:00+00:00')
        self.store.decide(sid, 'snooze', '', 'z1', 'dashboard', snooze_option='3d')
        self.sync()
        [(_, body)] = self.writes_of('PATCH', remote)
        self.assertEqual(body['status'], 'notStarted')
        self.sync()
        self.assertEqual(len(self.writes_of('PATCH', remote)), 1)  # once

    def test_copy_moved_between_lists_keeps_its_link_and_closes_at_the_new_location(self):
        sid = self.new_todo('Renew passport')
        self.sync()
        self.app.task_sync_step()
        [key] = list(self.links())
        remote_1 = json.loads(self.row(key)['metadata'])['remote_id']
        marker = {'applicationName': 'The Machine', 'displayName': 'Open in The Machine', 'externalId': f'tm:{key}'}
        self.change('M', 'm', [{'id': remote_1, '@removed': {'reason': 'deleted'}}], 'm2')
        self.change('B', 'b', [task('moved-2', title='Renew passport', linkedResources=[marker], dueDateTime=None)], 'b2')
        self.sync()
        self.app.task_sync_step()
        self.assertIsNone(self.links()[key]['unlinked_at'])
        self.assertEqual(self.card_by_id(sid)['status'], 'pending')
        self.assertEqual(json.loads(self.row(key)['metadata'])['project_id'], 'B')
        self.assertEqual(json.loads(self.row(key)['metadata'])['remote_id'], 'moved-2')
        self.store.decide(sid, 'complete', '', 'c1', 'dashboard')
        self.change('M', 'm2', [], 'm3')
        self.change('B', 'b2', [], 'b3')
        self.sync()
        self.assertEqual(self.writes_of('PATCH'), [('/me/todo/lists/B/tasks/moved-2', {'status': 'completed'})])

    def test_done_not_needed_and_undo_sync_both_ways_without_deleting(self):
        sid = self.new_todo('Send the signed lease')
        self.sync()
        self.app.task_sync_step()
        [key] = list(self.links())
        remote = json.loads(self.row(key)['metadata'])['remote_id']
        marker = {'applicationName': 'The Machine', 'displayName': 'Open in The Machine', 'externalId': f'tm:{key}'}
        self.store.decide(sid, 'complete', '', 'c1', 'dashboard')
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(self.writes_of('PATCH'), [(f'/me/todo/lists/M/tasks/{remote}', {'status': 'completed'})])
        self.change('M', 'm', [task(remote, title='Send the signed lease', status='completed',
                                    completedDateTime={'dateTime': NOW, 'timeZone': 'UTC'}, linkedResources=[marker])], 'm2')
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(self.card_by_id(sid)['status'], 'completed')
        self.store.decide(sid, 'undo', '', 'u1', 'dashboard')
        self.change('M', 'm2', [], 'm3')
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(self.writes_of('PATCH')[-1], (f'/me/todo/lists/M/tasks/{remote}', {'status': 'notStarted'}))
        self.change('M', 'm3', [task(remote, title='Send the signed lease', status='notStarted', linkedResources=[marker])], 'm4')
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(self.card_by_id(sid)['status'], 'pending')
        self.store.decide(sid, 'reject', '', 'r1', 'dashboard')  # Not needed closes, never deletes
        self.change('M', 'm4', [], 'm5')
        self.sync()
        self.assertEqual(self.writes_of('PATCH')[-1], (f'/me/todo/lists/M/tasks/{remote}', {'status': 'completed'}))
        self.assertEqual(self.writes_of('DELETE'), [])

    def test_undo_before_the_close_is_read_back_keeps_the_todo_open(self):
        sid = self.new_todo()
        self.sync()
        [key] = list(self.links())
        remote = json.loads(self.row(key)['metadata'])['remote_id']
        marker = {'applicationName': 'The Machine', 'displayName': 'Open in The Machine', 'externalId': f'tm:{key}'}
        self.store.decide(sid, 'complete', '', 'c1', 'dashboard')
        self.sync()
        self.store.decide(sid, 'undo', '', 'u1', 'dashboard')
        self.change('M', 'm', [task(remote, status='completed', completedDateTime={'dateTime': NOW, 'timeZone': 'UTC'},
                                    linkedResources=[marker])], 'm2')
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(self.card_by_id(sid)['status'], 'pending')
        self.assertEqual(self.writes_of('PATCH')[-1][1], {'status': 'notStarted'})

    def test_owner_tasks_close_only_on_owner_decision_and_repeating_waits_for_undo(self):
        recurring = {'pattern': {'type': 'weekly'}}
        self.change('A', '', [task('t1'), task('t2'), task('t3', recurrence=recurring)], 'a')
        self.sync()
        self.app.task_sync_step()
        one, two, three = self.card('t1')['id'], self.card('t2')['id'], self.card('t3')['id']
        self.store.decide(one, 'reject', '', 'r1', 'dashboard')  # owner's Not needed closes it
        with self.store.connect() as db:
            close_by_itself(db, dict(db.execute('SELECT * FROM suggestions WHERE id=?', (two,)).fetchone()),
                            'x1', '', 'expire', NOW, 24, lapsed=True)  # closed by itself: owner task untouched
        self.store.decide(three, 'complete', '', 'c3', 'dashboard')  # repeating task waits for Undo window
        self.sync()
        self.assertEqual(self.writes_of('PATCH'), [('/me/todo/lists/A/tasks/t1', {'status': 'completed'})])
        self.assertEqual(self.writes_of('DELETE'), [])

    def test_a_copy_deleted_in_to_do_closes_its_todo_as_not_needed_with_undo(self):
        sid = self.new_todo('Book flights')
        self.sync()
        self.app.task_sync_step()
        [key] = list(self.links())
        remote = json.loads(self.row(key)['metadata'])['remote_id']
        self.change('M', 'm', [{'id': remote, '@removed': {'reason': 'deleted'}}], 'm2')
        self.sync()
        self.app.task_sync_step()
        card = self.card_by_id(sid)
        self.assertEqual(card['status'], 'completed')
        self.assertIsNotNone(card['expired_at'])  # Not needed
        self.assertGreater(card['undo_until'], NOW)
        with self.store.connect() as db:
            self.assertEqual([i['text'] for i in self.app.card_chat_service(db, sid)[0] if i['kind'] == 'event'],
                             ['Deleted in Microsoft To Do'])
        self.assertIsNotNone(self.links()[key]['unlinked_at'])
        self.change('M', 'm2', [], 'm3')
        self.sync()
        self.assertEqual(len(self.writes_of('POST', '/tasks')), 1)  # one copy per to-do, ever

    def test_a_list_shared_later_stops_writes_to_its_tasks(self):
        self.change('B', '', [task('t1')], 'b')
        self.sync()
        self.app.task_sync_step()
        sid = self.card('t1')['id']
        next(row for row in self.lists if row['id'] == 'B')['isShared'] = True
        self.store.decide(sid, 'complete', '', 'c1', 'dashboard')
        self.sync()
        self.assertEqual(self.writes_of('PATCH'), [])
        self.assertIsNotNone(self.links()['t1']['unlinked_at'])

    def test_every_connection_gets_a_copy_of_every_to_do_whatever_its_area(self):
        work = {'id': 'outlook', 'service': 'outlook', 'email': 'work@example.test', 'boundary': 'work:Example'}
        second = {**copy.deepcopy(self.account), 'id': 'ms-todo-2'}
        self.config['accounts'].extend([work, second])
        made = [self.new_todo('Work item', account_id='outlook', work=True), self.new_todo('Unknown area', account_id='old-work'),
                self.new_todo('Waiting to be placed', area_open=[todo_areas.PERSONAL, 'work:example']), self.new_todo('Personal item')]
        with self.store.connect() as db:
            for mine in ('ms-todo-2', self.account['id']):
                self.assertEqual(sorted(task_sync.to_copy(db, mine, self.config['accounts'])), sorted(made))

    def test_the_list_from_before_is_renamed_to_work_and_a_personal_copy_moves_with_one_copy_left(self):
        old = next(row for row in self.lists if row['id'] == 'M')
        old['displayName'] = 'The Machine'
        self.store.commit_page(self.account['id'], {'machine_list_id': 'M'}, [])  # a checkpoint from before
        sid = self.new_todo('Renew passport', area_open=[todo_areas.PERSONAL, 'work:example'])  # unsure: Work for now
        self.sync()
        [key] = list(self.links())
        self.assertEqual(self.writes_of('PATCH', '/lists/M'), [('/me/todo/lists/M', {'displayName': 'Work - The Machine'})])
        self.assertEqual(old['displayName'], 'Work - The Machine')  # same id, its tasks stay
        self.assertEqual([path for path, _ in self.writes_of('POST', '/tasks')], ['/me/todo/lists/M/tasks'])
        self.assertEqual(self.writes_of('POST', '/lists'), [])  # no Personal list until one is needed
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET area=? WHERE id=?', (todo_areas.PERSONAL, sid))  # placed: Personal
        self.delete_fails = {json.loads(self.row(key)['metadata'])['remote_id']: 400}
        self.sync()
        self.assertEqual(self.writes_of('POST', '/lists'), [('/me/todo/lists', {'displayName': 'Personal - The Machine'})])
        self.assertEqual(len(self.writes_of('DELETE')), 2)  # the old one refused: the new one goes again
        self.assertEqual(json.loads(self.row(key)['metadata'])['project_id'], 'M')
        self.delete_fails = {}
        remote = json.loads(self.row(key)['metadata'])['remote_id']
        self.sync()
        self.assertEqual(self.writes_of('DELETE')[-1][0], f'/me/todo/lists/M/tasks/{remote}')
        self.assertEqual(json.loads(self.row(key)['metadata'])['project_id'], 'M-2')  # the Personal list
        self.sync()
        self.assertEqual(len(self.writes_of('DELETE')), 3)  # moved once
        self.assertEqual(len(self.writes_of('PATCH', '/lists/M')), 1)  # renamed once
        self.assertIsNone(self.links()[key]['unlinked_at'])
        self.assertEqual(self.card_by_id(sid)['status'], 'pending')

    def test_a_renamed_list_keeps_getting_copies_and_is_never_renamed_back_or_made_again(self):
        self.new_todo('First task')
        self.sync()
        own = next(row for row in self.lists if row['id'] == 'M')
        own['displayName'] = 'Home admin'  # the owner renamed it
        self.new_todo('Second task')
        self.sync()
        self.sync()
        self.assertEqual([path for path, _ in self.writes_of('POST', '/tasks')], ['/me/todo/lists/M/tasks'] * 2)
        self.assertEqual(self.writes_of('POST', '/lists'), [])
        self.assertEqual(self.writes_of('PATCH', '/lists/M'), [])
        self.assertEqual(own['displayName'], 'Home admin')

    def test_a_lost_delete_answer_keeps_the_new_copy_and_deletes_the_old_one_next_pass(self):
        sid = self.new_todo('Renew passport', area_open=[todo_areas.PERSONAL, 'work:example'])  # unsure: Work
        self.sync()
        [key] = list(self.links())
        old = json.loads(self.row(key)['metadata'])
        self.assertEqual(old['project_id'], 'M-1')  # Work - The Machine, made
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET area=? WHERE id=?', (todo_areas.PERSONAL, sid))  # placed: Personal
        self.delete_fails = {old['remote_id']: 503}
        with self.assertRaises(sources.SourceError):
            self.sync()
        self.assertEqual(json.loads(self.row(key)['metadata'])['project_id'], 'M')  # the new copy stays
        self.delete_fails = {}
        self.sync()
        self.assertEqual(self.writes_of('DELETE')[-1][0], f"/me/todo/lists/M-1/tasks/{old['remote_id']}")
        self.sync()
        self.assertEqual(len(self.writes_of('POST', '/tasks')), 2)
        self.assertEqual(len(self.writes_of('DELETE')), 2)  # the old one, tried twice; the new one never
        self.app.task_sync_step()
        self.assertIsNone(self.links()[key]['unlinked_at'])
        self.assertEqual(self.card_by_id(sid)['status'], 'pending')

    def test_a_copy_the_owner_added_notes_to_never_moves(self):
        sid = self.new_todo('Renew passport', area_open=[todo_areas.PERSONAL, 'work:example'])  # unsure: Work
        self.sync()
        self.sync()  # reads its copy back
        [key] = list(self.links())
        remote = json.loads(self.row(key)['metadata'])['remote_id']
        marker = {'applicationName': 'The Machine', 'displayName': 'Open in The Machine', 'externalId': f'tm:{key}'}
        self.change('M-1', 'M-1-d', [task(remote, title='Renew passport', linkedResources=[marker],
                                          body={'contentType': 'text', 'content': 'Bring the old one'})], 'M-1-d')
        self.sync()
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET area=? WHERE id=?', (todo_areas.PERSONAL, sid))  # placed: Personal
        self.sync()
        self.assertEqual(len(self.writes_of('POST', '/tasks')), 1)
        self.assertEqual(self.writes_of('DELETE'), [])

    def test_can_do_things_off_stops_writes_and_turning_it_on_keeps_cutoff(self):
        self.assertEqual(abilities.view(self.account), {'abilities': ['signals', 'actions'], 'signals': True,
                                                        'actions': True, 'ability_switches': ['actions'],
                                                        'ability_labels': {'signals': 'Bring in tasks', 'actions': 'Add and close tasks'}})
        self.change('A', '', [task('t1'), task('t2')], 'a')
        self.account['actions'] = False
        self.new_todo('Local to-do stays local')
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(self.writes, [])
        one, two = self.card('t1')['id'], self.card('t2')['id']
        with pinned('2026-12-04T09:01:00+00:00'):
            self.store.decide(one, 'complete', '', 'c1', 'dashboard')
        with pinned('2026-12-04T09:02:00+00:00'):
            for key, value in abilities.check(self.account, {'signals': True, 'actions': True}).items():
                self.account.pop(key, None) if value is None else self.account.__setitem__(key, value)
            self.helpers.now = lambda: '2026-12-04T09:02:00+00:00'
            self.sync()
        self.assertEqual(self.writes_of('PATCH'), [])  # decided before writes were turned on
        with pinned('2026-12-04T09:03:00+00:00'):
            self.store.decide(two, 'complete', '', 'c2', 'dashboard')
            self.helpers.now = lambda: '2026-12-04T09:03:00+00:00'
            self.sync()
        self.assertEqual(self.writes_of('PATCH'), [('/me/todo/lists/A/tasks/t2', {'status': 'completed'})])


if __name__ == '__main__':
    unittest.main()
