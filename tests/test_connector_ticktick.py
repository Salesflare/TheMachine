import datetime as dt
import io
import json
import os
from pathlib import Path
import tempfile
import threading
import types
import unittest
import urllib.error
from urllib.parse import parse_qs, urlsplit
from unittest.mock import patch

from machine import abilities
from machine.sources import reading as sources
from machine.todos import task_sync
from machine import timeutil
from connectors import ticktick
from machine import main
from machine.app.sync import read_has_more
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
    def __init__(self, inbox='inbox-one', project='alpha'):
        self.inbox = inbox
        self.projects = {project: {'id': project, 'name': 'Home', 'kind': 'TASK'}}
        self.tasks, self.members, self.calls = {}, {}, []
        self.completed_history = []
        self.completed_cut = self.no_inbox_data = False
        self.hide_open = set()
        self.lose = None
        self.error = None
        self.creates = 0

    def add(self, tid, pid='alpha', **changes):
        created = dt.datetime(2026, 12, 1, tzinfo=dt.timezone.utc) + dt.timedelta(milliseconds=len(self.tasks))
        self.tasks[tid] = {'id': tid, 'projectId': pid, 'title': 'Check the garden gate', 'kind': 'TEXT', 'status': 0,
                           'createdTime': created.isoformat(timespec='milliseconds'), **changes}
        return self.tasks[tid]

    def complete(self, tid):
        item = self.tasks[tid]
        if not item.get('repeatFlag'):
            item.update(status=2, completedTime=timeutil.now())
            return tid
        occurrence = f'occurrence-{len(self.completed_history)}'
        finished = {**item, 'id': occurrence, 'status': 2, 'completedTime': timeutil.now()}
        del finished['repeatFlag']
        self.completed_history.append(finished)
        step = 2 if 'INTERVAL=2' in item['repeatFlag'] else 1
        day = ticktick.stamp(item['dueDate']) + dt.timedelta(days=step)
        item.update(startDate=ticktick.api_time(day), dueDate=ticktick.api_time(day))
        return occurrence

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
                start, end = map(ticktick.stamp, (body['startDate'], body['endDate']))
                return Reply([t for t in rows + self.completed_history if t['status'] == 2 and t['projectId'] in ids
                              and start <= ticktick.stamp(t['completedTime']) <= end][:200])
            return Reply([t for t in rows if t['status'] == 0 and t['id'] not in self.hide_open][:200])
        if endpoint == 'task/batch':
            if self.lose == 'before-add' and 'add' in body:
                self.lose = None
                raise TimeoutError()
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
                self.complete(tid)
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
                tasks = [t for t in self.tasks.values() if t['projectId'] == pid and t['status'] == 0]
                if pid == self.inbox:
                    return Reply({'tasks': tasks, 'columns': []})  # the real service sends no project for the Inbox
                return Reply({'project': {'id': pid}, 'tasks': tasks})
            if parts[2] == 'task':
                item = self.tasks.get(parts[3])
                if item is None or item['projectId'] != pid:
                    self.fail(req, 404)
                if len(parts) == 5 and parts[4] == 'complete':
                    self.complete(parts[3])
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

    def connect(self, token, another=False):
        path = self.dir / 'config.json'
        if not path.exists():
            onboarding.save(path, self.config)
        return onboarding.connect_delivered(path, {'source': 'ticktick', 'another': another,
                                                   'secrets': {'TickTick API token': token}})

    def test_reconnect_without_proof_never_replaces_live_token_after_read(self):
        self.api.no_inbox_data = self.second.no_inbox_data = True
        self.api.projects.clear()
        self.second.projects.clear()
        self.sync()  # an empty read, but enough for this connection to have started
        original = self.respond

        def check_before_use(request, timeout):
            self.assertEqual(self.cred.read_text(), TOKEN)
            return original(request, timeout)

        with patch('urllib.request.OpenerDirector.open', side_effect=check_before_use):
            with self.assertRaisesRegex(onboarding.SetupError, 'add it as another TickTick account'):
                self.connect(SECOND)
        self.assertEqual(self.cred.read_text(), TOKEN)
        self.assertTrue(self.connect(TOKEN)['ok'])  # the exact same saved token is sufficient

    def test_an_empty_inbox_connects_and_syncs(self):
        self.api.projects.clear()
        self.assertTrue(self.connect(TOKEN)['ok'])
        self.sync()
        self.assertFalse(self.events())
        self.api.add('first', self.api.inbox)
        self.sync()
        self.assertEqual([e['title'] for e in self.events().values()], ['Check the garden gate'])
        self.api.tasks['first'].update(status=2, completedTime=timeutil.now())
        self.sync()  # the Inbox is empty again, and the task in it was done

    def test_replacement_without_proof_before_first_read_is_allowed(self):
        self.second.no_inbox_data = True
        self.second.projects.clear()
        self.assertTrue(self.connect(SECOND)['ok'])
        self.assertEqual(self.cred.read_text().strip(), SECOND)

    def test_reconnect_without_inbox_can_prove_identity_by_known_private_project(self):
        self.api.no_inbox_data = self.second.no_inbox_data = True
        self.api.add('known')
        self.sync()
        self.api.tasks.clear()
        self.second.projects = {'beta': {'id': 'beta', 'name': 'Home'}}
        with self.assertRaisesRegex(onboarding.SetupError, 'add it as another TickTick account'):
            self.connect(SECOND)
        self.second.projects.update(self.api.projects)
        self.assertTrue(self.connect(SECOND)['ok'])

    def test_reconnect_can_prove_identity_by_self_on_a_shared_project(self):
        self.api.no_inbox_data = self.second.no_inbox_data = True
        ours = {'self': True, 'username': 'owner@example.test'}
        peer = {'self': False, 'username': 'peer@example.test'}
        self.api.members['alpha'] = [ours, peer]
        self.sync()
        self.second.members['alpha'] = [dict(ours, self=False), dict(peer, self=True)]
        with self.assertRaisesRegex(onboarding.SetupError, 'add it as another TickTick account'):
            self.connect(SECOND)
        self.second.members['alpha'] = [ours, peer]
        self.assertTrue(self.connect(SECOND)['ok'])
        self.assertFalse(self.events())

    def test_add_another_starts_fresh_and_refuses_duplicate(self):
        self.api.add('mine', self.api.inbox)
        self.second.add('theirs', self.second.inbox)
        self.assertTrue(self.connect(TOKEN)['ok'])
        self.assertTrue(self.connect(SECOND, another=True)['ok'])
        with self.assertRaisesRegex(onboarding.SetupError, 'That TickTick account is already connected'):
            self.connect(TOKEN, another=True)
        with self.assertRaisesRegex(onboarding.SetupError, 'That TickTick account is already connected'):
            self.connect('fake-token-three', another=True)  # a different token for the first account
        config = onboarding.load(self.dir / 'config.json')
        self.assertEqual(len(config['accounts']), 2)
        self.assertEqual([ticktick.credential(config, a, self.helpers)['access_token'] for a in config['accounts']],
                         [TOKEN, SECOND])

    def test_prior_occurrence_on_partial_read_needs_a_current_lookup(self):
        self.api.add('repeat', dueDate='2026-12-16T12:00:00+0000', repeatFlag='RRULE:FREQ=DAILY')
        self.sync()
        self.app.task_sync_step()
        sid = self.tie('repeat')['suggestion_id']
        with pinned('2026-12-16T12:00:15+00:00'):
            self.api.complete('repeat')
        self.api.hide_open.add('repeat')
        self.api.no_inbox_data = True
        with pinned('2026-12-16T12:01:00+00:00'):
            self.sync()
        self.assertIn(('GET', 'project/alpha/task/repeat', None), self.api.calls)
        self.assertFalse(self.events()[ticktick.key_of('repeat')]['meta']['done'])
        self.app.task_sync_step()
        self.assertEqual(self.card(sid)['status'], 'completed')
        del self.api.tasks['repeat']
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(self.card(sid)['status'], 'completed')

    def test_observed_private_move_keeps_link_when_old_project_changes(self):
        self.api.projects['beta'] = {'id': 'beta'}
        self.api.projects['gamma'] = {'id': 'gamma'}
        archived = self.api.add('archived', dueDate=NOW)
        shared = self.api.add('shared', 'beta', dueDate=NOW)
        self.sync()
        self.app.task_sync_step()
        original = [self.tie(tid)['suggestion_id'] for tid in ('archived', 'shared')]
        self.api.projects['alpha']['closed'] = True
        self.api.members['beta'] = [{'self': False, 'username': 'peer@example.test'}]
        archived['projectId'] = shared['projectId'] = 'gamma'
        self.sync()
        self.app.task_sync_step()
        for tid, sid in zip(('archived', 'shared'), original):
            self.assertEqual(self.tie(tid)['suggestion_id'], sid)
            self.assertIsNone(self.tie(tid)['unlinked_at'])
            self.assertEqual(self.events()[ticktick.key_of(tid)]['meta']['project_id'], 'gamma')

    def test_archive_pauses_task_and_unarchive_resumes(self):
        item = self.api.add('t', dueDate=NOW)
        self.sync()
        self.app.task_sync_step()
        sid = self.tie('t')['suggestion_id']
        self.api.projects['alpha']['closed'] = True
        self.store.decide(sid, 'complete', '', 'fixture-archived', 'dashboard')
        self.sync()
        self.assertIsNone(self.tie('t')['unlinked_at'])
        self.assertFalse(self.events()[ticktick.key_of('t')]['deleted'])
        self.assertEqual(item['status'], 0)
        self.api.projects['alpha']['closed'] = False
        self.sync()
        self.assertEqual(item['status'], 2)

    def test_snooze_keeps_ticktick_schedule_and_restores_it_exactly(self):
        sid = self.store.owner_card('Water the fern', self.account['id'], due='2026-12-16')['id']
        self.sync()
        item = next(iter(self.api.tasks.values()))
        custom = {'startDate': '2026-12-15T21:00:00+0000', 'dueDate': '2026-12-16T21:00:00+0000',
                  'timeZone': 'Asia/Tokyo', 'isAllDay': True}
        item.update(custom)
        self.sync()
        self.app.task_sync_step()
        self.store.decide(sid, 'snooze', '', 'fixture-custom-snooze', 'dashboard',
                          snoozed_until='2026-12-20T15:00:00+00:00')
        self.sync()
        self.assertEqual({k: item[k] for k in custom if k != 'dueDate'},
                         {k: v for k, v in custom.items() if k != 'dueDate'})
        self.assertEqual(ticktick.day_time(item), ('2026-12-20', None))
        self.sync()
        self.app.task_sync_step()
        with pinned('2026-12-20T16:00:00+00:00'):
            self.store.wake_snoozed()
            self.sync()
        self.assertEqual({k: item[k] for k in custom}, custom)

    def test_partial_read_recovers_lost_create_by_direct_id_and_exact_marker(self):
        sid = self.new_todo()
        self.api.lose = 'add'
        with self.assertRaisesRegex(sources.SourceError, 'ticktick_network'):
            self.sync()
        item = next(iter(self.api.tasks.values()))
        tid, pid = item['id'], item['projectId']
        note = item['content']
        item['content'] = 'tm:00000000-0000-0000-0000-000000000000'
        self.api.hide_open.add(tid)
        self.api.no_inbox_data = True
        self.sync()
        self.assertIn(('GET', f'project/{pid}/task/{tid}', None), self.api.calls)
        self.assertIsNone(self.tie(tid))
        item['content'] = note
        self.sync()
        self.assertEqual(self.tie(tid)['suggestion_id'], sid)
        self.assertEqual(self.api.creates, 1)

    def test_unresolved_batch_does_not_use_new_copies_slots(self):
        for i in range(task_sync.COPY_MAX):
            self.new_todo(f'Fill jug {i}')
        self.api.lose = 'before-add'
        with self.assertRaisesRegex(sources.SourceError, 'ticktick_network'):
            self.sync()
        self.api.no_inbox_data = True
        with pinned('2026-12-17T12:00:00+00:00'):
            self.new_todo('Sweep the steps')
            self.sync()
        self.assertEqual([t['title'] for t in self.api.tasks.values()], ['Sweep the steps'])

    def test_every_taken_over_token_uses_the_normal_actions_switch(self):
        for kind in ('plain', 'env', 'oauth'):
            with self.subTest(kind=kind):
                account = {**self.account, 'id': kind, 'service': 'ticktic', 'credential': kind}
                path = self.dir / kind
                self.config['accounts'].append(account)
                self.config['credentials'][kind] = str(path)
                if kind == 'env':
                    account['credential_variable'] = 'TICKTIC_TOKEN'
                path.write_text({'plain': TOKEN, 'env': f'TICKTIC_TOKEN={TOKEN}\n',
                                 'oauth': ticktick.seal_signin(self.config, {'access_token': TOKEN})}[kind])
                self.new_todo()
                main.upgrade_connectors(self.config, self.store)
                self.sync(account)
                self.assertEqual(self.api.creates, 0)
                self.assertIs(account.get('actions'), False)
                self.assertIn('actions', abilities.view(account)['ability_switches'])
        account = self.config['accounts'][2]
        status = lambda: next(c for c in self.app.status_connectors() if c['id'] == account['id'])
        self.assertIn('Add and close tasks', status()['ticktick_reconnect'])
        config_path = self.dir / 'config.json'
        onboarding.save(config_path, self.config)
        view = onboarding.set_abilities(config_path, account['id'], {'signals': True, 'actions': True})
        self.assertTrue(view['actions'])
        loaded = onboarding.load(config_path)
        updated = next(a for a in loaded['accounts'] if a['id'] == account['id'])
        account.clear()
        account.update(updated)
        self.assertNotIn('ticktick_reconnect', status())
        self.sync(account)
        self.assertGreater(self.api.creates, 0)  # the switch works with a legacy env token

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
            self.assertEqual(self.card(sid)['status'], 'completed')
            self.assertTrue(self.events()[ticktick.key_of('occurrence-0')]['meta']['completion_by_machine'])
            self.assertEqual(self.events()[ticktick.key_of('repeat')]['meta']['completions'], 0)
        self.assertEqual(len(self.api.completed_history), 1)
        self.assertEqual(item['status'], 0)
        with pinned('2026-12-18T12:00:00+00:00'):
            self.sync()
            self.app.task_sync_step()
        self.assertEqual(self.card(sid)['status'], 'pending')

    def add_repeat(self, key, day=16, project='alpha', **extra):
        return self.api.add(key, project, dueDate=f'2026-12-{day}T12:00:00+0000', repeatFlag='RRULE:FREQ=DAILY', **extra)

    def test_two_completions_count_once_across_restart_and_keep_their_evidence(self):
        self.account['actions'] = False
        self.add_repeat('series', day=15)
        with pinned('2026-12-15T12:00:00+00:00'):
            earlier = self.api.complete('series')
        self.sync()
        self.app.task_sync_step()
        sid = self.tie('series')['suggestion_id']
        with pinned('2026-12-16T12:00:15.321+00:00'):
            first = self.api.complete('series')
        with pinned('2026-12-16T12:00:45.321+00:00'):
            second = self.api.complete('series')
        self.store = self.app.store = main.Store(self.path, protect=True)
        self.store.config = self.config
        with pinned('2026-12-16T12:01:00+00:00'):
            self.sync()
            self.assertEqual(self.store.follow_tasks('ticktick')['closed'], 1)
            self.assertEqual(self.card(sid)['status'], 'completed')
            key = ticktick.key_of('series')
            events = self.events()
            self.assertEqual(events[key]['meta']['completions'], 2)
            for copy in (earlier, first, second):
                self.assertEqual(events[ticktick.key_of(copy)]['meta']['occurrence_of'], key)
                self.assertTrue(events[ticktick.key_of(copy)]['meta']['done'])
                self.assertIsNone(self.tie(copy))
            self.assertEqual(self.sync()['events'], 0)
            self.assertEqual(self.app.task_sync_step(), 0)
            self.api.add(first, dueDate=NOW)  # a finished ID does not become a second task even if read open later
            self.sync()
            self.assertEqual(self.app.task_sync_step(), 0)
            self.assertIsNone(self.tie(first))
        self.assertFalse(any(method == 'POST' and endpoint not in ('task/filter', 'task/completed', 'task/undone')
                             for method, endpoint, _ in self.api.calls))

    def test_creation_collisions_need_a_distinct_previous_due_date(self):
        self.account['actions'] = False
        created = '2026-12-01T09:00:00.123+0000'
        self.add_repeat('series', createdTime=created)
        self.add_repeat('other-date', day=18, createdTime=created)
        ambiguous = '2026-12-01T09:00:00.124+0000'
        self.add_repeat('unclear', createdTime=ambiguous)
        self.add_repeat('same-date', createdTime=ambiguous)
        self.sync()
        with pinned('2026-12-16T12:01:00+00:00'):
            first = self.api.complete('series')
            second = self.api.complete('unclear')
            self.sync()
        events = self.events()
        self.assertEqual(events[ticktick.key_of('series')]['meta']['completions'], 1)
        for name in ('other-date', 'unclear', 'same-date'):
            self.assertEqual(events[ticktick.key_of(name)]['meta']['completions'], 0)
        self.assertIn('occurrence_of', events[ticktick.key_of(first)]['meta'])
        self.assertNotIn('occurrence_of', events[ticktick.key_of(second)]['meta'])

    def test_moved_series_does_not_inherit_completion_from_its_old_list(self):
        self.account['actions'] = False
        self.api.projects['beta'] = {'id': 'beta'}
        item = self.add_repeat('series')
        self.add_repeat('collision-in-old-list', day=18, createdTime=item['createdTime'])
        self.sync()
        self.app.task_sync_step()
        sid = self.tie('series')['suggestion_id']
        with pinned('2026-12-16T12:01:00+00:00'):
            copy = self.api.complete('series')
            item['projectId'] = 'beta'
            self.sync()
            self.store.follow_tasks('ticktick')
            self.sync()
        self.assertEqual(self.card(sid)['status'], 'pending')
        self.assertEqual(self.tie('series')['list_id'], 'beta')
        self.assertEqual(self.events()[ticktick.key_of('collision-in-old-list')]['meta']['completions'], 0)
        self.assertNotIn('occurrence_of', self.events()[ticktick.key_of(copy)]['meta'])

    def test_reschedule_without_a_completion_only_updates_the_date(self):
        self.account['actions'] = False
        item = self.add_repeat('series')
        self.sync()
        self.app.task_sync_step()
        item['dueDate'] = '2026-12-20T12:00:00+0000'
        with pinned('2026-12-16T12:01:00+00:00'):
            self.sync()
            self.assertEqual(self.store.follow_tasks('ticktick')['closed'], 0)
        row = self.card(self.tie('series')['suggestion_id'])
        self.assertEqual((row['status'], row['due']), ('pending', '2026-12-20'))

    def test_old_checkpoint_does_not_replay_pre_upgrade_history(self):
        self.account['actions'] = False
        self.add_repeat('series')
        self.sync()
        self.app.task_sync_step()
        key = ticktick.key_of('series')
        old = {k: v for k, v in self.events()[key]['meta'].items()
               if k not in ('created_at', 'scheduled_at', 'repeat_seen_at', 'seen_open')}
        checkpoint = {k: v for k, v in self.store.checkpoint('ticktick').items() if k not in ('completion_projects', 'repeat_tracking_since')}
        checkpoint.update(coverage_complete=False, partial_open_cycle=True)
        self.store.commit_page('ticktick', checkpoint, [{
            'account_id': 'ticktick', 'source_id': 'task:' + key, 'kind': 'ticktick.task', 'title': 'Check the garden gate',
            'body': '', 'metadata': old, 'occurred_at': NOW, 'deleted': False, 'reviewed': True,
        }])
        self.assertFalse(read_has_more('ticktick', checkpoint, False))
        with pinned('2026-12-16T12:01:00+00:00'):
            self.api.complete('series')
        with pinned('2026-12-16T12:02:00+00:00'):
            self.sync()
            self.assertEqual(self.store.follow_tasks('ticktick')['closed'], 0)
        with pinned('2026-12-16T12:03:00+00:00'):
            self.api.complete('series')
            self.sync()
            self.assertEqual(self.store.follow_tasks('ticktick')['closed'], 1)
        self.assertEqual(self.events()[key]['meta']['completions'], 1)

    def run_collector(self, seconds, during_rest=None):
        self.app.stop = threading.Event()
        elapsed, waits = 0, []

        def rest(_aid, delay):
            nonlocal elapsed
            waits.append(delay)
            if during_rest:
                during_rest(elapsed)
            elapsed += delay
            pin.move(seconds=delay)
            if elapsed >= seconds:
                self.app.stop.set()

        with pinned(NOW) as pin, patch('machine.app.sync.time.monotonic', side_effect=lambda: 1000 + elapsed):
            with patch.object(self.app, 'collector_rest', side_effect=rest):
                self.app.collector(self.account)
        return waits

    def test_large_cycle_rests_with_unreadable_list_and_follows_done_during_rest(self):
        self.account['actions'] = False
        for i in range(12):
            self.api.projects[f'list-{i:02d}'] = {'id': f'list-{i:02d}'}
        self.api.members['list-11'] = 'unavailable'
        self.add_repeat('series')
        gone = self.api.add('missing', dueDate=NOW)
        self.sync()
        self.app.task_sync_step()
        sid = self.tie('series')['suggestion_id']
        self.sync()  # finish the initial two-slice cycle
        del self.api.tasks[gone['id']]

        def during_rest(elapsed):
            if elapsed == 5:  # full cycle has ended
                self.assertEqual(self.card(sid)['status'], 'pending')
                self.api.complete('series')
            elif elapsed == 65:
                self.assertEqual(self.card(sid)['status'], 'completed')
                self.assertEqual(self.store.follow_tasks('ticktick')['reopened'], 0)

        self.api.calls.clear()
        waits = self.run_collector(125, during_rest)
        self.assertEqual(waits, [5, 60, 60])
        self.assertFalse(self.store.checkpoint('ticktick')['coverage_complete'])
        self.assertFalse(self.events()[ticktick.key_of('missing')]['deleted'])
        last = self.api.calls[-1]
        self.assertEqual(last[:2], ('POST', 'task/completed'))
        self.assertEqual(last[2]['projectIds'], ['alpha'])

    def test_idle_25_list_account_makes_no_completion_peeks(self):
        self.account['actions'] = False
        for i in range(24):
            self.api.projects[f'list-{i:02d}'] = {'id': f'list-{i:02d}'}
        self.run_collector(3600)
        self.assertEqual(len(self.api.calls), 516)
        self.assertEqual(sum(endpoint == 'task/completed' for _, endpoint, _ in self.api.calls), 36)

    def test_ordinary_completion_closes_on_the_completion_peek(self):
        self.account['actions'] = False
        self.api.add('once', dueDate=NOW)
        self.sync()
        self.app.task_sync_step()
        sid = self.tie('once')['suggestion_id']

        def during_rest(elapsed):
            if elapsed == 0:
                self.api.complete('once')
            elif elapsed == 60:
                self.assertEqual(self.card(sid)['status'], 'completed')

        self.api.calls.clear()
        self.assertEqual(self.run_collector(120, during_rest), [60, 60])
        self.assertEqual(self.api.calls[-1][1], 'task/completed')

    def test_completion_peek_obeys_rate_limit_without_retrying(self):
        self.account['actions'] = False
        self.api.add('once', dueDate=NOW)
        self.sync()
        self.app.task_sync_step()

        def during_rest(elapsed):
            if elapsed == 0:
                self.api.error = (429, {'Retry-After': '90'})

        self.api.calls.clear()
        self.assertEqual(self.run_collector(150, during_rest), [60, 90])
        self.assertEqual(self.api.calls[-1][1], 'task/completed')
        self.assertEqual(sum(endpoint == 'task/completed' for _, endpoint, _ in self.api.calls), 2)
        with self.store.connect() as db:
            self.assertEqual(ticktick.stamp(db.execute('SELECT retry_at FROM checkpoints').fetchone()[0]),
                             ticktick.stamp(NOW) + dt.timedelta(seconds=150))

    def test_successful_local_repeat_close_does_not_reopen_before_the_next_date_is_read(self):
        self.add_repeat('repeat')
        self.sync()
        self.app.task_sync_step()
        sid = self.tie('repeat')['suggestion_id']
        self.store.decide(sid, 'complete', '', 'fixture-repeat', 'dashboard')
        with pinned('2026-12-17T12:01:00+00:00'):
            self.sync()
            self.assertEqual(len(self.api.completed_history), 1)
            self.assertEqual(self.store.follow_tasks('ticktick')['reopened'], 0)
            self.sync()
            self.assertEqual(self.store.follow_tasks('ticktick')['reopened'], 1)
            self.assertEqual(self.events()[ticktick.key_of('repeat')]['meta']['completions'], 0)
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
        self.assertTrue(self.connect(TOKEN)['ok'])
        config = onboarding.load(self.dir / 'config.json')
        account = config['accounts'][0]
        self.assertTrue(abilities.actions_on(account))
        self.assertIn('writes_since', account)
        self.assertNotIn('credential_variable', account)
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
