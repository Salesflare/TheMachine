import datetime as dt
import io
import json
import os
from pathlib import Path
import tempfile
import types
import unittest
import urllib.error
from urllib.parse import parse_qs, urlsplit
from unittest.mock import patch

import sources
import task_sync
import timeutil
from connectors import ticktick
from machine import main
from machine.sources import connectors
import onboarding
from pinned import pinned

NOW = '2026-12-16T12:00:00+00:00'
TOKEN = 'fake-token-one'
SECOND = 'fake-token-two'


class Reply(io.BytesIO):
    def __init__(self, value):
        super().__init__(json.dumps(value).encode() if value is not None else b'')


class Fake:
    """Only documented endpoints. Faults happen at the HTTP boundary, including after a write."""
    def __init__(self, inbox='inbox-one'):
        self.inbox = inbox
        self.projects = {'alpha': {'id': 'alpha', 'name': 'Home', 'kind': 'TASK'}}
        self.tasks, self.members, self.calls = {}, {}, []
        self.completed_history = []
        self.completed_cut = self.no_inbox_data = False
        self.lose = None
        self.error = None
        self.creates = 0

    def add(self, tid, pid='alpha', **changes):
        self.tasks[tid] = {'id': tid, 'projectId': pid, 'title': 'Check the garden gate', 'kind': 'TEXT', 'status': 0, **changes}
        return self.tasks[tid]

    @staticmethod
    def fail(req, code, headers=None):
        raise urllib.error.HTTPError(req.full_url, code, 'Fixture', headers or {}, Reply({'message': 'not for logs'}))

    def respond(self, req, timeout=20):
        path = urlsplit(req.full_url)
        endpoint = path.path.removeprefix('/open/v1/')
        body = json.loads(req.data) if req.data else None
        self.calls.append((req.method, endpoint, body))
        if self.error:
            code, headers = self.error
            self.fail(req, code, headers)
        if endpoint == 'project':
            if req.method == 'GET':
                query = parse_qs(path.query)
                start = int(query['offset'][0])
                return Reply(list(self.projects.values())[start:start+200])
            pid = f'copy-list-{len(self.projects)}'
            self.projects[pid] = {'id': pid, **body}
            return Reply(self.projects[pid])
        if endpoint in ('task/filter', 'task/completed', 'task/undone'):
            ids = {self.inbox if p == 'inbox' else p for p in body['projectIds']}
            rows = [t for t in self.tasks.values() if t['projectId'] in ids]
            if endpoint == 'task/completed':
                if self.completed_cut:
                    return Reply([{'id': f'completed-{i}', 'projectId': self.inbox, 'status': 2} for i in range(200)])
                return Reply([t for t in rows + self.completed_history if t['status'] == 2 and t['projectId'] in ids][:200])
            return Reply([t for t in rows if t['status'] == 0][:200])
        if endpoint == 'task/batch':
            sent = {}
            for row in body.get('add', []):
                self.assert_new(row['id'])
                self.creates += 1
                self.tasks[row['id']] = {'status': 0, **row}
                sent[row['id']] = 'new'
            for row in body.get('update', []):
                self.tasks[row['id']].update(row)
                sent[row['id']] = 'changed'
            if self.lose and self.lose in body:
                self.lose = None
                raise TimeoutError()
            return Reply({'id2etag': sent, 'id2error': {}})
        if endpoint == 'task/move':
            for move in body:
                self.tasks[move['taskId']]['projectId'] = move['toProjectId']
            return Reply([])
        if endpoint == 'task/completeTasks':
            for tid in body['taskIds']:
                self.tasks[tid].update(status=2, completedTime=timeutil.now())
            if self.lose == 'complete':
                self.lose = None
                raise TimeoutError()
            return Reply(body['taskIds'])
        parts = endpoint.split('/')
        if parts[0] == 'project':
            pid = self.inbox if parts[1] == 'inbox' else parts[1]
            if parts[2] == 'members':
                if self.members.get(pid) == 'unavailable':
                    self.fail(req, 403)
                return Reply(self.members.get(pid, []))
            if parts[2] == 'data':
                if pid == self.inbox and self.no_inbox_data:
                    self.fail(req, 404)
                return Reply({'project': {'id': pid}, 'tasks': [t for t in self.tasks.values() if t['projectId'] == pid and t['status'] == 0]})
            if parts[2] == 'task':
                item = self.tasks.get(parts[3])
                if item is None or item['projectId'] != pid:
                    self.fail(req, 404)
                if len(parts) == 5 and parts[4] == 'complete':
                    if item.get('repeatFlag'):
                        self.completed_history.append({**item, 'status': 2, 'completedTime': timeutil.now()})
                        day = ticktick.stamp(item['dueDate']) + dt.timedelta(days=2)
                        item.update(startDate=ticktick.api_time(day), dueDate=ticktick.api_time(day))
                    else:
                        item.update(status=2, completedTime=timeutil.now())
                    if self.lose == 'complete':
                        self.lose = None
                        raise TimeoutError()
                    return Reply(None)
                return Reply(item)
        raise AssertionError(f'Unexpected endpoint: {endpoint}')

    def assert_new(self, tid):
        if tid in self.tasks:
            raise AssertionError('The connector retried a create without finding the existing task')


class TickTickTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dir = Path(temp.name)
        self.path = self.dir / 'events.sqlite'
        self.store = main.Store(self.path, protect=True)
        self.account = {**ticktick.SETUP['account']}
        self.cred = self.dir / 'secret'
        self.cred.write_text(TOKEN)
        self.config = {'accounts': [self.account], 'credentials': {'ticktick': str(self.cred)}, 'database': str(self.path)}
        self.store.config = self.config
        self.helpers = types.SimpleNamespace(SourceError=sources.SourceError, now=timeutil.now, credential=sources.credential)
        self.api, self.second = Fake(), Fake('inbox-two')
        self.app = object.__new__(main.App)
        self.app.store, self.app.config = self.store, self.config
        self.enterContext(pinned(NOW))
        self.enterContext(patch.dict(os.environ, {'MESSAGE_SEAL_AUDIT': '1'}))
        self.enterContext(patch('urllib.request.OpenerDirector.open', side_effect=self.respond))

    def respond(self, request, timeout):
        self.assertEqual(urlsplit(request.full_url).netloc, 'api.ticktick.com')
        return (self.second if request.get_header('Authorization') == 'Bearer ' + SECOND else self.api).respond(request, timeout)

    def sync(self, account=None):
        return ticktick.sync(self.store, self.config, account or self.account, self.helpers)

    def events(self, account='ticktick'):
        with self.store.connect() as db:
            return {r['source_id'].removeprefix('task:'): {**dict(r), 'meta': json.loads(r['metadata'])} for r in db.execute(
                'SELECT * FROM events WHERE account_id=? ORDER BY id', (account,))}

    def tie(self, tid, account='ticktick'):
        with self.store.connect() as db:
            return task_sync.of_task(db, 'ticktick', account, ticktick.key_of(tid))

    def card(self, sid):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())

    def new_todo(self, title='Water the fern'):
        return self.store.owner_card(title, self.account['id'])['id']

    def test_all_dates_privacy_and_steady_read(self):
        self.api.projects.update({'crew': {'id': 'crew', 'name': 'Shared'}, 'notes': {'id': 'notes', 'kind': 'NOTE'}})
        self.api.members['crew'] = [{'self': True, 'username': 'a@example.test'}, {'self': False, 'username': 'b@example.test'}]
        self.api.add('old', dueDate='2025-01-01T00:00:00+0000')
        self.api.add('future', self.api.inbox, dueDate='2027-08-01T00:00:00+0000')
        self.api.add('undated', self.api.inbox, content='Please keep the gate shut.')
        self.api.add('shared', 'crew')
        self.api.add('note', kind='NOTE')
        self.api.add('assigned', assigneeUsername='b@example.test')
        self.sync()
        self.assertEqual(set(self.events()), set(map(ticktick.key_of, ('old', 'future', 'undated'))))
        self.assertFalse(any(endpoint == 'task/filter' and ('crew' in body['projectIds'] or 'startDate' in body)
                             for _, endpoint, body in self.api.calls))
        self.assertEqual(self.app.task_sync_step(), 0)
        self.api.add('new')
        self.sync()
        self.assertEqual(self.app.task_sync_step(), 1)
        with pinned('2026-12-17T12:00:00+00:00'):
            self.assertEqual(self.sync()['events'], 0)

    def test_capped_filter_recovers_all_uncapped_project_data(self):
        for x in range(205):
            self.api.add(f'dated-{x}', self.api.inbox if x % 2 else 'alpha')
            self.api.add(f'undated-{x}', self.api.inbox if x % 2 else 'alpha')
        self.sync()
        self.assertEqual(len(self.events()), 410)
        self.assertIn(('GET', 'project/alpha/data', None), self.api.calls)
        self.assertIn(('GET', 'project/inbox-one/data', None), self.api.calls)

    def test_partial_reads_do_not_delete_or_mark_done(self):
        self.api.add('t', dueDate='2026-12-16T00:00:00+0000')
        self.sync()
        self.app.task_sync_step()
        sid = self.tie('t')['suggestion_id']
        del self.api.tasks['t']
        self.api.completed_cut = True
        self.sync()
        self.app.task_sync_step()
        self.assertFalse(self.store.checkpoint('ticktick')['coverage_complete'])
        self.assertFalse(self.events()[ticktick.key_of('t')]['deleted'])
        self.assertIsNone(self.tie('t')['unlinked_at'])
        self.assertEqual(self.card(sid)['status'], 'pending')
        self.api.completed_cut = False
        self.sync()
        self.app.task_sync_step()
        self.assertTrue(self.events()[ticktick.key_of('t')]['deleted'])
        self.assertIsNotNone(self.tie('t')['unlinked_at'])
        self.assertEqual(self.card(sid)['status'], 'pending')

    def test_capped_inbox_with_no_full_endpoint_leaves_missing_tasks_alone(self):
        self.api.add('t', self.api.inbox, dueDate='2026-12-16T00:00:00+0000')
        self.sync()
        del self.api.tasks['t']
        self.api.no_inbox_data = True
        for x in range(201):
            self.api.add(f't-{x}', self.api.inbox)
        self.sync()
        self.assertTrue(any(endpoint == 'task/undone' for _, endpoint, _ in self.api.calls))
        self.assertFalse(self.events()[ticktick.key_of('t')]['deleted'])

    def test_inaccessible_membership_is_not_proof_of_a_move_or_deletion(self):
        self.api.add('t', dueDate='2026-12-16T00:00:00+0000')
        self.sync()
        self.app.task_sync_step()
        self.api.members['alpha'] = 'unavailable'
        self.sync()
        self.assertFalse(self.events()[ticktick.key_of('t')]['deleted'])
        self.assertIsNone(self.tie('t')['unlinked_at'])

    def test_named_copy_projects_move_and_order_without_making_another_copy(self):
        self.api.projects['personal-list'] = {'id': 'personal-list', 'name': task_sync.PLACES['personal'], 'kind': 'TASK'}
        area = ([self.account['id']], 'work:Example')
        soon = self.store.owner_card('Fill the water jug', self.account['id'], due='2026-12-16', placed=area)['id']
        later = self.store.owner_card('Sweep the steps', self.account['id'], placed=area)['id']
        self.sync()
        self.sync()
        items = {t['title']: t for t in self.api.tasks.values()}
        first, second = items['Fill the water jug'], items['Sweep the steps']
        self.assertEqual(first['projectId'], second['projectId'])
        self.assertEqual(self.api.projects[first['projectId']]['name'], task_sync.PLACES['work'])
        self.assertLess(first['sortOrder'], second['sortOrder'])
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET area=? WHERE id=?', ('personal', later))
        self.sync()
        self.sync()
        self.assertEqual(second['projectId'], 'personal-list')
        self.assertEqual(self.tie(first['id'])['suggestion_id'], soon)
        self.assertEqual(self.api.creates, 2)

    def test_lost_create_is_read_back_and_copies_never_surface(self):
        sid = self.new_todo()
        self.api.lose = 'add'
        with self.assertRaisesRegex(sources.SourceError, 'ticktick_network'):
            self.sync()
        self.assertEqual(self.api.creates, 1)
        tid = next(iter(self.api.tasks))
        self.sync()
        self.assertEqual(self.api.creates, 1)
        self.assertTrue(self.events()[ticktick.key_of(tid)]['meta']['machine'])
        self.assertEqual(self.tie(tid)['suggestion_id'], sid)
        self.assertEqual(self.app.task_sync_step(), 0)
        self.assertNotIn(TOKEN, json.dumps(self.store.checkpoint('ticktick')))

    def test_remote_done_reopen_rename_date_and_shared_move(self):
        item = self.api.add('t', dueDate='2026-12-16T12:00:00+0000')
        self.sync()
        self.app.task_sync_step()
        sid = self.tie('t')['suggestion_id']
        item.update(status=2, completedTime=NOW)
        self.sync()
        self.assertEqual(self.store.follow_tasks('ticktick')['closed'], 1)
        item.update(status=0, title='Check the shed')
        self.sync()
        self.assertEqual(self.store.follow_tasks('ticktick')['reopened'], 1)
        item.update(title='Lock the shed', dueDate='2026-12-18T00:00:00+0000', isAllDay=True)
        self.sync()
        self.store.follow_tasks('ticktick')
        row = self.card(sid)
        self.assertEqual((row['status'], row['title'], row['due'], row['due_at']), ('snoozed', 'Lock the shed', '2026-12-18', None))
        self.api.members['alpha'] = [{'self': False, 'username': 'b@example.test'}]
        self.sync()
        self.assertIsNotNone(self.tie('t')['unlinked_at'])
        self.assertEqual(self.card(sid)['status'], 'snoozed')

    def test_done_and_undo_here_write_and_a_deleted_copy_is_not_needed(self):
        sid = self.new_todo()
        self.sync()
        self.sync()
        self.app.task_sync_step()
        tid = next(iter(self.api.tasks))
        self.store.decide(sid, 'complete', '', 'fixture-done', 'dashboard')
        self.sync()
        self.assertEqual(self.api.tasks[tid]['status'], 2)
        self.sync()
        self.store.decide(sid, 'undo', '', 'fixture-undo', 'dashboard')
        self.sync()
        self.assertEqual(self.api.tasks[tid]['status'], 0)
        self.sync()
        del self.api.tasks[tid]
        self.sync()
        self.app.task_sync_step()
        self.assertTrue(self.card(sid)['closed_decision_id'].startswith('task-deleted:'))
        self.assertTrue(self.card(sid)['expired_at'])  # displayed as Not needed
        self.assertFalse(any(method == 'DELETE' for method, _, _ in self.api.calls))

    def test_lost_recurring_completion_never_finishes_the_next_occurrence(self):
        item = self.api.add('repeat', dueDate='2026-12-16T12:00:00+0000', repeatFlag='RRULE:FREQ=DAILY;INTERVAL=2')
        self.sync()
        self.app.task_sync_step()
        sid = self.tie('repeat')['suggestion_id']
        self.store.decide(sid, 'complete', '', 'fixture-repeat', 'dashboard')
        self.sync()
        self.assertFalse(self.api.completed_history)  # the Undo window is still open
        self.api.lose = 'complete'
        with pinned('2026-12-17T18:00:00+00:00'):
            with self.assertRaises(sources.SourceError):
                self.sync()
            self.sync()
            self.app.task_sync_step()
        self.assertEqual(len(self.api.completed_history), 1)
        self.assertEqual(item['status'], 0)
        with pinned('2026-12-18T12:00:00+00:00'):
            self.sync()
            self.app.task_sync_step()
        self.assertEqual(self.card(sid)['status'], 'pending')

    def test_all_day_stays_in_task_zone(self):
        self.api.add('t', self.api.inbox, dueDate='2026-12-15T10:00:00+0000', isAllDay=True, timeZone='Pacific/Kiritimati')
        self.sync()
        self.app.task_sync_step()
        row = self.card(self.tie('t')['suggestion_id'])
        self.assertEqual((row['due'], row['due_at']), ('2026-12-16', None))

    def test_snooze_and_restore_dates_without_echo_after_a_lost_write(self):
        sid = self.store.owner_card('Water the fern', self.account['id'], due='2026-12-16')['id']
        self.sync()
        self.sync()
        self.app.task_sync_step()
        item = next(iter(self.api.tasks.values()))
        self.assertTrue(item['isAllDay'])
        self.store.decide(sid, 'snooze', '', 'fixture-snooze', 'dashboard', snoozed_until='2026-12-18T09:00:00+00:00')
        self.api.lose = 'update'
        with self.assertRaises(sources.SourceError):
            self.sync()
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(ticktick.day_time(item)[0], '2026-12-18')
        self.assertIn('Due 2026-12-16', item['content'])
        self.assertEqual(self.card(sid)['due'], '2026-12-16')
        with pinned('2026-12-18T12:00:00+00:00'):
            self.store.wake_snoozed()
            self.sync()
        self.assertEqual(ticktick.day_time(item), ('2026-12-16', None))
        self.assertNotIn('Due 2026-12-16', item['content'])

    def test_lost_ordinary_completion_still_allows_undo(self):
        sid = self.new_todo()
        self.sync()
        self.sync()
        self.app.task_sync_step()
        self.store.decide(sid, 'complete', '', 'fixture-done', 'dashboard')
        self.api.lose = 'complete'
        with self.assertRaises(sources.SourceError):
            self.sync()
        self.sync()
        self.app.task_sync_step()
        self.store.decide(sid, 'undo', '', 'fixture-undo', 'dashboard')
        self.sync()
        self.assertEqual(next(iter(self.api.tasks.values()))['status'], 0)

    def test_legacy_env_token_is_read_only_until_reconnected(self):
        self.account.update(service='ticktic', credential_variable='TICKTIC_TOKEN')
        self.cred.write_text('TICKTIC_TOKEN=' + TOKEN + '\n')
        self.api.add('t', dueDate='2026-12-16T00:00:00+0000')
        self.new_todo()
        main.upgrade_connectors(self.config, self.store)
        self.sync()
        self.assertIn(ticktick.key_of('t'), self.events())
        self.assertEqual(self.api.creates, 0)
        self.assertEqual(self.cred.read_text(), 'TICKTIC_TOKEN=' + TOKEN + '\n')

    def test_401_and_retry_after(self):
        self.api.error = (401, {})
        with self.assertRaisesRegex(sources.SourceError, 'ticktick_unauthorized'):
            self.sync()
        self.api.error = (429, {'Retry-After': 'Wed, 16 Dec 2026 12:01:11 GMT'})
        with self.assertRaises(sources.SourceError) as caught:
            self.sync()
        self.assertEqual((caught.exception.status, caught.exception.retry_after), (429, 71))
        self.assertFalse(self.events())

    def test_oauth_is_sealed_and_401_asks_to_sign_in(self):
        config_path = self.dir / 'config.json'
        onboarding.save(config_path, self.config)
        blob = json.dumps({'access_token': TOKEN, 'token_type': 'Bearer', 'expires_in': 100, 'scope': 'tasks:read tasks:write',
                           'refresh_token': 'unused-fake'}, separators=(',', ':')).replace(' ', r'\u0020')
        result = onboarding.connect_delivered(config_path, {'source': 'ticktick', 'secrets': {'TickTick API token': blob}})
        self.assertTrue(result['ok'])
        self.assertTrue(self.cred.read_text().startswith('sealed:'))
        self.assertNotIn(TOKEN, self.cred.read_text())
        self.sync()
        self.assertTrue(self.store.checkpoint('ticktick')['ticktick_expires_at'])
        self.api.error = (401, {})
        with self.assertRaisesRegex(sources.SourceError, 'ticktick_signin_expired'):
            self.sync()

    def test_migration_preserves_ids_and_existing_todos_without_reviving_removed_account(self):
        self.account.update(id='old', service='ticktic')
        self.account.pop('credential')
        self.config['credentials']['old'] = self.config['credentials'].pop('ticktick')
        for aid in ('old', 'removed'):
            rows = [{'account_id': aid, 'source_id': 'task:' + ticktick.key_of(tid), 'kind': 'ticktic.task',
                     'occurred_at': NOW, 'title': 'Fix the fence', 'body': 'Keep the original evidence.',
                     'metadata': {'task_id': tid, 'from_me': True}, 'reviewed': True, 'deleted': False} for tid in ('kept', 'new')]
            self.store.commit_page(aid, {}, rows)
        old = self.events('old')
        sid = self.store.owner_card('Fix the fence', 'old', attach=[old[ticktick.key_of('kept')]['id']])['id']
        main.upgrade_connectors(self.config, self.store)
        self.assertEqual((self.account['id'], self.account['service'], self.account['credential']), ('old', 'ticktick', 'old'))
        self.assertEqual(self.tie('kept', 'old')['suggestion_id'], sid)
        self.assertEqual(self.app.task_sync_step(), 0)
        for tid in ('kept', 'new'):
            self.api.add(tid, dueDate='2026-12-16T00:00:00+0000')
        self.sync()
        self.assertEqual(self.app.task_sync_step(), 1)
        self.assertEqual(self.tie('kept', 'old')['suggestion_id'], sid)
        self.assertEqual({key: row['id'] for key, row in self.events('old').items() if row['kind'] == 'ticktick.task'},
                         {key: row['id'] for key, row in old.items()})
        self.assertEqual({r['kind'] for r in self.events('removed').values()}, {'ticktic.task'})

    def disconnect(self, kept):
        self.cred.write_text(kept)
        path = self.dir / 'config.json'
        path.write_text(json.dumps(self.config))
        onboarding.disconnect(path, 'ticktick')
        self.assertEqual(json.loads(path.read_text())['accounts'], [])
        self.assertFalse(self.cred.exists())

    def test_disconnect_withdraws_only_a_sign_in_and_never_waits_on_the_answer(self):
        asked = []

        def answer(req, timeout=None):
            asked.append((req.full_url, req.data, req.get_header('Authorization'), req.get_header('Content-type')))
            self.assertLessEqual(timeout, 5)
            raise TimeoutError

        with patch('urllib.request.OpenerDirector.open', side_effect=answer):
            self.disconnect(TOKEN)  # a pasted token is the owner's: it stays valid at TickTick
            self.assertEqual(asked, [])
            self.disconnect(ticktick.seal_signin(self.config, {'access_token': TOKEN, 'scope': 'tasks:read tasks:write'}))
        [(url, body, auth, kind)] = asked
        self.assertEqual(url, 'https://api.ticktick.com/oauth/revoke')
        self.assertIsNone(auth)
        line = kind.removeprefix('multipart/form-data; boundary=')
        self.assertEqual(body.decode(), f'--{line}\r\nContent-Disposition: form-data; name="token"\r\n\r\n{TOKEN}\r\n--{line}--\r\n')

    def test_two_accounts_keep_distinct_tasks_and_reject_changed_identity(self):
        self.api.add('same-id', self.api.inbox, title='Read a book', dueDate='2026-12-16T00:00:00+0000')
        self.second.add('same-id', self.second.inbox, title='Clean the bike', dueDate='2026-12-16T00:00:00+0000')
        other = {**self.account, 'id': 'ticktick-2', 'credential': 'ticktick-2'}
        self.config['accounts'].append(other)
        other_file = self.dir / 'second'
        other_file.write_text(SECOND)
        self.config['credentials']['ticktick-2'] = str(other_file)
        self.sync()
        self.sync(other)
        self.app.task_sync_step()
        self.assertNotEqual(self.tie('same-id')['suggestion_id'], self.tie('same-id', 'ticktick-2')['suggestion_id'])
        self.cred.write_text(SECOND)
        with self.assertRaisesRegex(sources.SourceError, 'account_identity_mismatch'):
            self.sync()

    def test_replacement_stays_off_even_if_the_custom_file_is_replayed(self):
        for service in ('ticktic', 'ticktick', 'my_other_connector'):
            (self.dir / f'{service}.py').touch()
        with patch.object(connectors, 'CONNECTORS', self.dir):
            self.assertEqual(connectors.connector_services(), ['my_other_connector', 'ticktick'])
            self.assertIsNone(connectors.load_connector('ticktic'))


if __name__ == '__main__':
    unittest.main()
