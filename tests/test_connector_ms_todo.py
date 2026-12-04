"""Microsoft Graph response fixtures, exercised through the real broker/Graph call shapes. No live accounts."""
import copy
import json
import sqlite3
import tempfile
import types
import unittest
import urllib.error
import urllib.parse
from pathlib import Path
from unittest.mock import Mock, patch

import activity_log
from connectors import ms_todo
from machine.main import App, Store
import ms_graph
import onboarding
from pinned import pinned
import sources
from test_connectors import Response
import task_sync

NOW = '2026-12-04T09:00:00+00:00'
EMAIL = 'owner@example.test'
LISTS = [
    {'id': 'A', 'displayName': 'Tasks', 'isOwner': True, 'isShared': False, 'wellknownListName': 'defaultList'},
    {'id': 'B', 'displayName': 'Personal', 'isOwner': True, 'isShared': False, 'wellknownListName': 'none'},
    {'id': 'F', 'displayName': 'Flagged email', 'isOwner': True, 'isShared': False, 'wellknownListName': 'flaggedEmails'},
    {'id': 'S', 'displayName': 'Shared', 'isOwner': True, 'isShared': True},
    {'id': 'O', 'displayName': 'Other', 'isOwner': False, 'isShared': False},
    {'id': 'M', 'displayName': 'The Machine', 'isOwner': True, 'isShared': False},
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
        self.graph_calls, self.broker_calls = [], []
        self.responses = {('A', ''): page('A', [], 'a'), ('B', ''): page('B', [], 'b'), ('F', ''): page('F', [], 'f'),
                          ('A', 'a'): page('A', [], 'a'), ('B', 'b'): page('B', [], 'b'), ('F', 'f'): page('F', [], 'f')}
        self.mail_result = None
        self.owner = 'owner-uuid'
        self.enterContext(pinned(NOW))
        self.enterContext(patch('urllib.request.urlopen', side_effect=self.respond))
        self.enterContext(patch('ms_graph._broker', side_effect=self.broker))
        self.enterContext(patch('ms_graph._tokens', {}))
        self.enterContext(patch('mail_grants.get', return_value=None))
        self.enterContext(patch.dict('os.environ', {'MESSAGE_SEAL_AUDIT': '1'}))

    def broker(self, config, credential, payload):
        self.broker_calls.append(payload)
        return {'access_token': 'graph-test-fixture', 'expires_in': 3600}

    def respond(self, request, timeout):
        self.assertEqual(request.get_method(), 'GET')
        self.assertEqual(request.get_header('Authorization'), 'Bearer graph-test-fixture')
        url = urllib.parse.urlsplit(request.full_url)
        self.assertEqual(url.netloc, 'graph.microsoft.com')
        query = dict(urllib.parse.parse_qsl(url.query))
        path = url.path.removeprefix('/v1.0')
        self.graph_calls.append((path, query))
        if path == '/me':
            result = {'id': self.owner, 'mail': EMAIL}
        elif path == '/me/todo/lists':
            result = {'value': LISTS[3:] if '$skiptoken' in query else LISTS[:3], **({} if '$skiptoken' in query
                      else {'@odata.nextLink': ms_graph.GRAPH + '/me/todo/lists?$skiptoken=lists2'})}
        elif path == '/me/messages/message':
            result = self.mail_result
        else:
            lid = path.split('/')[4]
            cursor = query.get('$skiptoken') or query.get('$deltatoken') or ''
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
        with patch.object(ms_todo, 'MAX_PAGES', 1):
            self.assertTrue(self.sync()['more'])
            self.assertEqual(self.app.task_sync_step(), 10)
            self.assertIn('migrate_until', self.store.checkpoint(self.account['id']))
        self.assertFalse(self.sync()['more'])
        self.assertEqual(self.app.task_sync_step(), len(open_rows) - 10)
        self.assertEqual(self.app.task_sync_step(), 0)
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
        self.sync()
        saved = self.store.checkpoint(self.account['id'])
        self.assertNotIn('migrate_until', saved)
        self.assertEqual(saved['ms_todo_import']['count'], len(open_rows))
        self.assertEqual(set(saved['delta_links']), {'A', 'B', 'F'})
        self.assertEqual(self.app.task_sync_step(), 1)
        self.assertIsNone(self.card('stale'))
        self.assertIsNotNone(self.card('new'))
        with self.store.connect() as db:
            lines = activity_log.page(db, self.config, 'connections')
        self.assertEqual(sum(line['what'] == f'Brought in {len(open_rows)} to-dos from Microsoft To Do' for line in lines['items']), 1)
        self.assertEqual({p['scope'] for p in self.broker_calls}, {'User.Read', 'Tasks.ReadWrite'})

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
        self.sync()
        self.assertEqual(json.loads(self.row('repeat')['metadata'])['completions'], 1)
        self.app.task_sync_step()
        self.assertEqual(self.card('repeat')['status'], 'pending')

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
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(self.card('permit')['status'], 'completed')
        self.change('A', 'a2', [task('permit', title='Bring the permit', dueDateTime={
            'dateTime': '2026-12-10T00:00:00', 'timeZone': 'UTC'})], 'a3')
        self.change('B', 'b2', [], 'b3')
        self.change('F', 'f2', [], 'f3')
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
        with patch('onboarding.load', return_value=config), patch('fleet.settings', return_value={'url': 'https://example.test/network'}), \
                patch('mail_grants.put'), patch('onboarding.check', wraps=lambda config, account: ms_todo.check(config, account, self.helpers)), \
                patch('onboarding.save'):
            with self.assertRaisesRegex(onboarding.SetupError, "didn't allow access"):
                onboarding.connect_delivered('fixture.json', args)
            args['grant']['scopes'].append('Tasks.ReadWrite')
            self.assertTrue(onboarding.connect_delivered('fixture.json', args)['ok'])
        todo = next(a for a in config['accounts'] if a['service'] == 'ms_todo')
        self.app.config, self.app.fleet = config, Mock()
        with patch('mail_grants.forget') as forget:
            self.app.forget_device_grant(todo)
            forget.assert_not_called()
        self.app.fleet.relay.call.assert_called_once_with('POST', '/grant-forget',
                                                         {'provider': 'microsoft', 'email': EMAIL, 'service': 'ms_todo'}, timeout=30)


if __name__ == '__main__':
    unittest.main()
