"""Todoist tests: a made-up account served by a fake Todoist Sync API, in the shapes Todoist documents (POST /api/v1/sync
with sync_token and resource_types, answering sync_token, full_sync, user, projects and items; the control plane's
refresh answering access_token, expires_in, scope and a rotated refresh_token, or none on a retry). No live calls;
nothing is written to Todoist."""
import copy
import json
import os
from pathlib import Path
import stat
import tempfile
import time
import types
import unittest
import urllib.error
import urllib.parse
from unittest.mock import patch

from connectors import todoist
from pinned import pinned
from test_connectors import Response
import machine.main as machine_main
import machine.sources.connectors as machine_sources_connectors
from machine.export import inventory
from machine.store import action_outcomes
from machine.cards import asked_snooze_time
from machine.sources import reading as sources
from machine.todos import task_sync

NOW = '2026-12-04T09:00:00+00:00'
OWNER, OTHER = '2671355', '2671362'
SIGNIN = {'access_token': 'td_access_fixture', 'refresh_token': 'td_refresh_fixture', 'expires_at': 4102444800, 'scope': 'data:read_write'}
USER = {'id': OWNER, 'email': 'owner@example.com', 'full_name': 'Owner Example', 'inbox_project_id': 'p-inbox', 'tz_info': {'timezone': 'Europe/Brussels'}}
PROJECTS = [{'id': 'p-inbox', 'name': 'Inbox', 'inbox_project': True, 'shared': False, 'is_deleted': False, 'is_archived': False},
            {'id': 'p-home', 'name': 'Home', 'shared': False, 'is_deleted': False, 'is_archived': False},
            {'id': 'p-team', 'name': 'Offsite crew', 'shared': True, 'is_deleted': False, 'is_archived': False},
            {'id': 'p-machine', 'name': 'Personal - The Machine', 'shared': False, 'is_deleted': False, 'is_archived': False}]


def item(tid, content, project='p-inbox', due=None, recurring=False, added='2026-11-01T10:00:00.000000Z', by=OWNER, labels=(), checked=False,
         deleted=False, description='', responsible=None, count=0):
    """One task as the Sync API gives it."""
    return {'id': tid, 'user_id': OWNER, 'project_id': project, 'section_id': None, 'parent_id': None, 'added_by_uid': by,
            'assigned_by_uid': None, 'responsible_uid': responsible, 'labels': list(labels), 'checked': checked, 'is_deleted': deleted,
            'added_at': added, 'completed_at': '2026-12-04T08:30:00.000000Z' if checked else None, 'updated_at': '2026-12-04T08:00:00.000000Z',
            'due': {'date': due, 'timezone': None, 'string': due, 'lang': 'en', 'is_recurring': recurring} if due else None,
            'priority': 1, 'completed_count': count, 'child_order': 1, 'content': content, 'description': description, 'note_count': 0, 'day_order': -1, 'is_collapsed': False}


def tasks():
    return {
        't1': item('t1', 'Send the Q4 numbers', due='2026-12-04', description='Before the board call: revenue and churn.'),  # due today
        't2': item('t2', 'Renew passport', 'p-home', due='2026-11-25'),  # nine days overdue
        't3': item('t3', 'Learn Italian', 'p-home', added='2026-06-01T10:00:00.000000Z'),  # backlog
        't4': item('t4', 'Plan the offsite agenda', 'p-team', due='2026-12-04'),  # a shared project
        't5': item('t5', 'Review their contract', due='2026-12-04', by=OTHER),  # someone else added it
        't6': item('t6', 'Reply to Sam about the deck', 'p-machine', due='2026-12-04', labels=['machine']),  # The Machine's own
        't7': item('t7', 'Water the plants', 'p-home', due='2026-12-04T18:00:00', recurring=True),
        't8': item('t8', 'Old idea for the garden', 'p-home', due='2026-10-01'),  # due long ago: backlog
        't9': item('t9', 'Book the dentist', added='2026-12-02T10:00:00.000000Z'),  # new, no due date
    }


class Todoist:
    """The fake Sync API: what it holds, what changed since the last answer, and every request it got. Commands run once
    per uuid, as Todoist runs them; project_limit: a free plan with no room for another project."""

    def __init__(self, test):
        self.test = test
        self.items, self.changed, self.calls, self.refreshes = tasks(), [], [], []
        self.token, self.fail, self.rotate, self.revoked, self.turn = 'Bearer td_access_fixture', None, True, False, 0
        self.projects, self.new_projects, self.sent, self.ran, self.project_limit, self.lose = copy.deepcopy(PROJECTS[:3]), [], [], {}, False, False
        self.premium = False  # Todoist Free: no deadlines
        self.sections, self.new_sections = [], []
        self.reads, self.cleared = [], []  # one task read fresh (GET), deadlines cleared (POST deadline_date null)

    def task_api(self, request):
        """Todoist's one-task API: GET a task (open ones only), POST to clear its deadline."""
        if request.get_header('Authorization') != self.token:
            raise urllib.error.HTTPError(request.full_url, 401, 'Unauthorized', {}, None)
        tid = request.full_url[len(todoist.TASKS):]
        task = self.items.get(tid)
        if not task or task['checked'] or task['is_deleted']:
            raise urllib.error.HTTPError(request.full_url, 404, 'Not Found', {}, None)
        if request.get_method() == 'GET':
            self.reads.append(tid)
        else:
            self.test.assertEqual((request.get_method(), request.get_header('Content-type'), json.loads(request.data)),
                                  ('POST', 'application/json', {'deadline_date': None}))
            self.cleared.append(tid)
            self.change(tid, deadline=None)
        return Response(json.dumps({'deadline': None, **self.items[tid]}).encode())

    def run(self, command):
        """One command: (status, the real id of its temp_id)."""
        kind, args = command['type'], command['args']
        if kind == 'project_add':
            if self.project_limit:
                return {'error_tag': 'MAX_PROJECTS_LIMIT_REACHED', 'error_code': 49, 'error': 'Maximum number of projects reached', 'http_code': 403}, None
            self.projects.append({'id': 'p-made', 'name': args['name'], 'shared': False, 'is_deleted': False, 'is_archived': False})
            self.new_projects.append(self.projects[-1])
            return 'ok', 'p-made'
        if kind == 'item_add':
            tid = f'c{len(self.ran) + 1}'
            self.items[tid] = {**item(tid, args['content'], args.get('project_id', 'p-inbox'), labels=args.get('labels', ()), description=args.get('description', '')),
                               'due': {**args['due'], 'is_recurring': False} if args.get('due') else None, 'section_id': args.get('section_id')}
            self.changed.append(tid)
            return 'ok', tid
        if kind == 'project_update':
            project = next(p for p in self.projects if p['id'] == args['id'])
            project['name'] = args['name']
            self.new_projects.append(project)
            return 'ok', None
        if kind == 'section_add':
            sid = f's{len(self.sections) + 1}'
            self.sections.append({'id': sid, 'name': args['name'], 'project_id': args['project_id'], 'section_order': args.get('section_order', 1),
                                  'is_deleted': False, 'is_archived': False})
            self.new_sections.append(self.sections[-1])
            return 'ok', sid
        if kind == 'item_reorder':
            for row in args['items']:
                self.change(row['id'], child_order=row['child_order'])
            return 'ok', None
        if args['id'] not in self.items:
            return {'error_tag': 'ITEM_NOT_FOUND', 'error_code': 22, 'error': 'Task not found', 'http_code': 404}, None
        task = self.items[args['id']]
        if kind == 'item_move':  # to a project (no section), or to a section (its project): last in it
            section = next((s for s in self.sections if s['id'] == args.get('section_id')), None)
            self.change(args['id'], **({'project_id': section['project_id'], 'section_id': section['id']} if section else
                                       {'project_id': args['project_id'], 'section_id': None}))
            return 'ok', None
        if kind == 'item_update':
            if 'deadline' in args and not self.premium:
                return {'error_tag': 'PREMIUM_ONLY', 'error_code': 32, 'error': 'Premium only feature', 'http_code': 403}, None
            fields = {k: args[k] for k in ('labels', 'description', 'deadline', 'content') if k in args}
            if 'due' in args:
                fields['due'] = {**args['due'], 'is_recurring': False} if args['due'] else None
            self.change(args['id'], **fields)
            return 'ok', None
        if kind == 'item_close' and (task['due'] or {}).get('is_recurring'):
            self.change(args['id'], completed_count=task['completed_count'] + 1, due={**task['due'], 'date': '2026-12-05T18:00:00'})
        else:
            self.change(args['id'], **{'item_close': {'checked': True, 'completed_at': '2026-12-04T09:00:00.000000Z'}, 'item_uncomplete': {'checked': False}}[kind])
        return 'ok', None

    def commands(self, form):
        status, mapping = {}, {}
        for command in json.loads(form['commands']):
            self.sent.append(command)
            # a temp_id made earlier in the same request stands for its real id, as in Todoist
            command = {**command, 'args': {k: mapping.get(v, v) if isinstance(v, str) else v for k, v in command['args'].items()}}
            if command['uuid'] not in self.ran:
                self.ran[command['uuid']] = self.run(command)
            status[command['uuid']], real = self.ran[command['uuid']]
            if real and command.get('temp_id'):
                mapping[command['temp_id']] = real
        if self.lose:  # it ran, the answer got lost
            self.lose = False
            raise urllib.error.URLError('connection reset')
        return Response(json.dumps({'sync_status': status, 'temp_id_mapping': mapping, 'full_sync': False}).encode())

    def change(self, tid, **fields):
        self.items[tid] = {**self.items[tid], **fields}
        self.changed.append(tid)

    def respond(self, request, timeout):
        self.test.assertEqual(timeout, 30)
        if request.full_url.startswith(todoist.TASKS):
            return self.task_api(request)
        if request.full_url != todoist.API:  # the control plane's refresh: the refresh token only, with this Machine's own key
            self.test.assertEqual(request.full_url, 'https://app.example.test/api/todoist/token')
            self.test.assertEqual(request.get_header('Authorization'), 'Bearer broker-fixture')
            self.refreshes.append(json.loads(request.data))
            if self.revoked:
                raise urllib.error.HTTPError(request.full_url, 400, 'Bad Request', {}, None)  # invalid_grant
            self.token = 'Bearer td_access_new'
            return Response(json.dumps({'access_token': 'td_access_new', 'token_type': 'Bearer', 'expires_in': 3600, 'scope': 'data:read_write',
                                        **({'refresh_token': 'td_refresh_rotated'} if self.rotate else {})}).encode())
        self.test.assertEqual(request.get_method(), 'POST')
        self.test.assertEqual(request.get_header('Content-type'), 'application/x-www-form-urlencoded')
        form = dict(urllib.parse.parse_qsl(request.data.decode()))
        if 'commands' in form:
            self.test.assertEqual(set(form), {'commands'})
            if request.get_header('Authorization') != self.token:
                raise urllib.error.HTTPError(todoist.API, 401, 'Unauthorized', {}, None)
            return self.commands(form)
        self.test.assertEqual(set(form), {'sync_token', 'resource_types'})
        self.calls.append(form)
        if self.fail:
            status, self.fail = self.fail, None
            raise urllib.error.HTTPError(todoist.API, status, 'error', {'Retry-After': '7'} if status == 429 else {}, None)
        if request.get_header('Authorization') != self.token:
            raise urllib.error.HTTPError(todoist.API, 401, 'Unauthorized', {}, None)
        full = form['sync_token'] == '*'
        wanted = json.loads(form['resource_types'])
        self.turn += 1
        found = [i for i in self.items.values() if not i['checked'] and not i['is_deleted']] if full else [self.items[t] for t in dict.fromkeys(self.changed)]
        self.changed = []
        answer = {'sync_token': f'token-{self.turn}', 'full_sync': full, 'temp_id_mapping': {}}
        if 'user' in wanted and full:  # as Todoist: the user again only when it changed
            answer['user'] = {**USER, 'is_premium': self.premium}
        if 'projects' in wanted:
            answer['projects'] = copy.deepcopy(self.projects if full else self.new_projects)
            self.new_projects = []
        if 'items' in wanted:
            answer['items'] = copy.deepcopy(found)
        if 'sections' in wanted:
            answer['sections'] = copy.deepcopy(self.sections if full else self.new_sections)
            self.new_sections = []
        return Response(json.dumps(answer).encode())


class TodoistTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.dir = Path(self.temp.name)
        self.store = machine_main.Store(self.dir / 'events.sqlite')
        self.cred = self.dir / 'todoist'
        self.cred.write_text(json.dumps(SIGNIN))
        (self.dir / 'broker').write_text('broker-fixture')
        self.account = copy.deepcopy(todoist.SETUP['account'])
        self.config = {'accounts': [self.account], 'credentials': {'todoist': str(self.cred), 'google-broker': str(self.dir / 'broker')},
                       'manage_url': 'https://app.example.test/account', 'database': str(self.dir / 'events.sqlite')}
        self.helpers = types.SimpleNamespace(SourceError=sources.SourceError, now=lambda: NOW,
                                             iso=machine_sources_connectors.CONNECTOR_HELPERS.iso, credential=sources.credential)
        self.api = Todoist(self)
        patch('urllib.request.OpenerDirector.open', side_effect=self.api.respond).start()
        patch.dict(os.environ, {'MESSAGE_SEAL_AUDIT': '1'}).start()
        os.environ.pop('CREDENTIALS_DIRECTORY', None)
        self.addCleanup(patch.stopall)
        pin = pinned(NOW)
        pin.__enter__()
        self.addCleanup(pin.__exit__, None, None, None)
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config = self.store, self.config

    def sync(self):
        return todoist.sync(self.store, self.config, self.account, self.helpers)

    def events(self):
        with self.store.connect() as db:
            return {r['source_id']: {**dict(r), 'metadata': json.loads(r['metadata'])} for r in db.execute('SELECT * FROM events ORDER BY id')}

    def todos(self):
        with self.store.connect() as db:
            return {r['external_id']: dict(r) for r in db.execute(
                'SELECT l.external_id,l.unlinked_at,s.id,s.title,s.status,s.due,s.due_at,s.origin,s.title_source FROM task_links l '
                'JOIN suggestions s ON s.id=l.suggestion_id')}

    def card(self, sid):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())

    def test_only_the_owners_own_tasks_come_in_and_no_project_name_is_kept(self):
        self.assertEqual(self.sync()['mode'], 'full')
        found = self.events()
        self.assertEqual(sorted(found), ['task:t1', 'task:t2', 'task:t3', 'task:t7', 'task:t8', 'task:t9'])
        first = found['task:t1']
        self.assertEqual((first['kind'], first['title'], first['body']), ('todoist.task', 'Send the Q4 numbers', 'Before the board call: revenue and churn.'))
        self.assertEqual({k: first['metadata'][k] for k in ('task_id', 'project_id', 'inbox', 'due', 'done', 'from_me', 'source_url')},
                         {'task_id': 't1', 'project_id': 'p-inbox', 'inbox': True, 'due': '2026-12-04', 'done': False, 'from_me': True,
                          'source_url': 'https://app.todoist.com/app/task/t1'})
        self.assertEqual((found['task:t7']['metadata']['due_at'], found['task:t7']['metadata']['recurring']), ('2026-12-04T18:00:00', True))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM events WHERE analyzed_version<version').fetchone()[0], 0)  # never reviewed alone
            state = db.execute('SELECT state FROM checkpoints').fetchone()[0]
        for name in ('Home', 'Offsite crew', 'Inbox'):
            self.assertNotIn(name, state)
        self.assertEqual((self.account['member_id'], self.account['email']), (OWNER, 'owner@example.com'))
        self.assertEqual(self.api.calls[0], {'sync_token': '*', 'resource_types': json.dumps(['user', 'projects', 'items', 'sections'])})

    def test_later_syncs_are_incremental_and_a_deleted_task_leaves_a_tombstone(self):
        self.sync()
        self.api.change('t2', content='Renew passport and ID')
        self.api.change('t3', is_deleted=True)
        self.api.change('t4', content='Plan the offsite agenda, day two')  # shared: still out
        self.assertEqual(self.sync()['mode'], 'incremental')
        self.assertEqual(self.api.calls[-1]['sync_token'], 'token-1')
        found = self.events()
        self.assertEqual((found['task:t2']['title'], found['task:t2']['version']), ('Renew passport and ID', 2))
        self.assertEqual(found['task:t3']['deleted'], 1)
        self.assertNotIn('task:t4', found)

    def test_an_expired_sign_in_refreshes_once_and_keeps_only_the_rotated_token(self):
        self.cred.write_text(json.dumps({**SIGNIN, 'expires_at': int(time.time()) - 10}))
        self.sync()
        self.assertEqual(self.api.refreshes, [{'refresh_token': 'td_refresh_fixture'}])
        kept = json.loads(self.cred.read_text())
        self.assertEqual((kept['access_token'], kept['refresh_token']), ('td_access_new', 'td_refresh_rotated'))
        self.assertGreater(kept['expires_at'], time.time() + 3000)
        self.assertEqual(stat.S_IMODE(self.cred.stat().st_mode), 0o600)
        self.assertTrue((self.dir / '.todoist.lock').exists())

    def test_a_refresh_without_a_new_token_never_sends_the_spent_one_again(self):
        self.api.rotate = False  # Todoist's answer to a retry within the minute: an access token, no refresh token
        self.cred.write_text(json.dumps({**SIGNIN, 'expires_at': int(time.time()) - 10}))
        self.sync()
        kept = json.loads(self.cred.read_text())
        self.assertEqual(kept['access_token'], 'td_access_new')
        self.assertNotIn('refresh_token', kept)
        self.cred.write_text(json.dumps({**kept, 'expires_at': int(time.time()) - 10}))
        with self.assertRaises(sources.SourceError) as caught:
            self.sync()
        self.assertEqual(caught.exception.category, 'todoist_signin_expired')
        self.assertEqual(len(self.api.refreshes), 1)

    def test_a_refused_refresh_asks_to_sign_in_again_and_rate_limits_wait_as_todoist_says(self):
        self.api.token, self.api.revoked = 'Bearer something-else', True
        with self.assertRaises(sources.SourceError) as caught:
            self.sync()
        self.assertEqual(caught.exception.category, 'todoist_signin_expired')
        self.api.token, self.api.revoked, self.api.fail = 'Bearer td_access_fixture', False, 429
        with self.assertRaises(sources.SourceError) as caught:
            self.sync()
        self.assertEqual((caught.exception.status, caught.exception.retry_after), (429, 7))

    def test_a_pasted_token_works_and_a_strange_one_is_refused(self):
        self.cred.write_text('0123456789abcdef0123456789abcdef01234567')
        self.api.token = 'Bearer 0123456789abcdef0123456789abcdef01234567'
        self.sync()
        self.assertEqual(self.api.refreshes, [])
        self.cred.write_text('not a token')
        with self.assertRaises(sources.SourceError) as caught:
            self.sync()
        self.assertEqual(caught.exception.category, 'todoist_credential_unavailable')

    def test_tasks_that_matter_now_become_the_owners_to_dos_once(self):
        self.sync()
        self.assertEqual(self.app.task_sync_step(), 4)
        made = self.todos()
        self.assertEqual(sorted(made), ['t1', 't2', 't7', 't9'])  # due today, overdue, repeating today, new; not the backlog
        first = made['t1']
        self.assertEqual((first['title'], first['due'], first['origin'], first['title_source']), ('Send the Q4 numbers', '2026-12-04', 'owner', 'user'))
        self.assertEqual(made['t7']['due_at'], '2026-12-04T17:00+00:00')  # 18:00 on the owner's clock (Europe/Amsterdam)
        with self.store.connect() as db:
            words = db.execute('SELECT owner_words FROM suggestions WHERE id=?', (first['id'],)).fetchone()[0]
            self.assertEqual(words, 'Send the Q4 numbers')  # the title only: a description can hold others' text
            self.assertEqual(task_sync.card_for(db, 'todoist', 't1'), first['id'])
            self.assertIsNone(task_sync.card_for(db, 'todoist', 't3'))
        self.assertEqual(self.app.task_sync_step(), 0)
        self.sync()
        self.assertEqual(self.app.task_sync_step(), 0)
        self.assertEqual(len(self.todos()), 4)
        self.api.change('t8', due={'date': '2026-12-04', 'is_recurring': False})  # a backlog task comes due: it surfaces then
        self.sync()
        self.assertEqual(self.app.task_sync_step(), 1)

    def test_done_in_todoist_closes_its_to_do_with_undo_and_reopened_there_opens_it(self):
        self.sync()
        self.app.task_sync_step()
        sid = self.todos()['t1']['id']
        self.api.change('t1', checked=True)
        self.sync()
        self.assertEqual(self.store.follow_tasks()['closed'], 1)
        self.assertEqual(self.card(sid)['status'], 'completed')
        with self.store.connect() as db:
            self.assertEqual([i['text'] for i in self.app.card_chat_service(db, sid)[0] if i['kind'] == 'event'], ['Done in Todoist'])
            done = action_outcomes.of(db, 'todo', sid)
            self.assertEqual([(o['kind'], o['judged_by'], o['certainty']) for o in done], [('done', 'rule:todoist_done', 'proven')])
        self.assertEqual(self.store.follow_tasks()['closed'], 0)
        self.assertEqual(self.store.decide(sid, 'undo', '', 'u1', 'dashboard')['status'], 'pending')
        self.assertEqual(self.store.follow_tasks()['closed'], 0)  # the same done never closes it again
        self.store.decide(sid, 'complete', '', 'c1', 'dashboard')
        self.api.change('t1', checked=False)  # done by the owner here, reopened there: this to-do stays theirs to reopen
        self.sync()
        self.assertEqual(self.store.follow_tasks()['reopened'], 0)
        self.assertEqual(self.card(sid)['status'], 'completed')

    def test_reopened_in_todoist_reopens_a_to_do_it_closed(self):
        self.sync()
        self.app.task_sync_step()
        sid = self.todos()['t2']['id']
        self.api.change('t2', checked=True)
        self.sync()
        self.store.follow_tasks()
        self.api.change('t2', checked=False)
        self.sync()
        self.assertEqual(self.store.follow_tasks()['reopened'], 1)
        self.assertNotIn(self.card(sid)['status'], ('completed', 'rejected'))
        with self.store.connect() as db:
            self.assertEqual([i['text'] for i in self.app.card_chat_service(db, sid)[0] if i['kind'] == 'event'], ['Done in Todoist', 'Reopened in Todoist'])

    def test_a_repeating_task_done_there_closes_its_to_do_for_that_time(self):
        self.sync()
        self.app.task_sync_step()
        sid = self.todos()['t7']['id']
        # done today: Todoist moves it to tomorrow and counts the time it was done
        self.api.change('t7', due={'date': '2026-12-05T18:00:00', 'is_recurring': True}, completed_count=1)
        self.sync()
        self.assertEqual(self.store.follow_tasks()['closed'], 1)
        self.assertEqual(self.card(sid)['status'], 'completed')
        self.assertEqual(self.store.follow_tasks()['reopened'], 0)  # not due again yet
        with pinned('2026-12-05T09:00:00+00:00'):  # due again: the same to-do comes back, once
            self.assertEqual(self.store.follow_tasks()['reopened'], 1)
            self.assertEqual(self.store.follow_tasks()['reopened'], 0)
        self.assertNotEqual(self.card(sid)['status'], 'completed')
        self.assertEqual(self.card(sid)['due'], '2026-12-05')

    def test_a_repeating_task_rescheduled_there_only_moves_its_due_date(self):
        self.sync()
        self.app.task_sync_step()
        sid = self.todos()['t7']['id']
        self.api.change('t7', due={'date': '2026-12-05T18:00:00', 'is_recurring': True})  # moved to tomorrow, not done
        self.sync()
        out = self.store.follow_tasks()
        self.assertEqual((out['closed'], out['edited']), (0, 1))
        card = self.card(sid)
        self.assertNotEqual(card['status'], 'completed')
        self.assertEqual(card['due'], '2026-12-05')

    def test_a_merged_to_do_hands_its_task_to_the_one_that_stays(self):
        self.sync()
        self.app.task_sync_step()
        own, other = self.todos()['t1']['id'], self.todos()['t2']['id']
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET merge_offer=? WHERE id=?', (json.dumps({'card_id': other, 'at': NOW}), own))
        self.assertTrue(self.store.merge_answer(own, True, 'm1')['merged'])
        self.assertEqual(self.todos()['t1']['id'], other)
        self.api.change('t1', checked=True)
        self.sync()
        self.assertEqual(self.store.follow_tasks()['closed'], 1)
        self.assertEqual(self.card(other)['status'], 'completed')

    def test_the_work_list_stays_work_among_several_companies_and_a_move_between_lists_moves_its_to_do(self):
        from machine.store import facts
        from machine import todo_areas
        self.config['accounts'][:0] = [{'id': 'home', 'service': 'gmail', 'email': 'me@home.test', 'boundary': 'personal:me'},
                                       {'id': 'acme', 'service': 'gmail', 'email': 'me@acme.test', 'boundary': 'work:Acme'},
                                       {'id': 'beta', 'service': 'gmail', 'email': 'me@beta.test', 'boundary': 'work:Beta'}]
        self.store.accounts = self.config['accounts']
        self.api.projects += [PROJECTS[3], {'id': 'p-work', 'name': task_sync.PLACES['work'], 'shared': False, 'is_deleted': False, 'is_archived': False}]
        # its words point to Personal (a Personal mailbox's address): in the Work project, it stays Work
        self.api.items['t20'] = item('t20', 'Pick up the kids, tell me@home.test', 'p-work', due='2026-12-04')
        self.sync()
        self.app.task_sync_step()
        sid = self.todos()['t20']['id']
        card = self.card(sid)
        self.assertLessEqual(set(json.loads(card['account_ids'])), {'acme', 'beta'})
        self.assertEqual(facts.suggestion_scope(card['account_ids'], self.config['accounts'], card['area']), 'work')
        from machine.store.decisions import owner_area_open
        with self.store.connect() as db:  # placement picks among the Work companies only
            self.assertLessEqual(set(owner_area_open(db, sid) or ()), {'work:Acme', 'work:Beta'})
        # the owner moves it to The Machine's Personal project: its to-do goes to Personal, once
        self.api.change('t20', project_id='p-machine', updated_at='2026-12-04T08:10:00.000000Z')
        self.sync()
        self.assertEqual(self.store.follow_tasks()['moved'], 1)
        self.assertEqual((json.loads(self.card(sid)['account_ids']), self.card(sid)['area']), (['home'], todo_areas.PERSONAL))
        self.assertEqual(self.store.follow_tasks()['moved'], 0)
        # and back to Work: the company it was in before, never Personal
        self.api.change('t20', project_id='p-work', updated_at='2026-12-04T08:20:00.000000Z')
        self.sync()
        self.assertEqual(self.store.follow_tasks()['moved'], 1)
        self.assertIn(self.card(sid)['area'], ('work:Acme', 'work:Beta'))
        self.assertEqual(facts.suggestion_scope(self.card(sid)['account_ids'], self.config['accounts'], self.card(sid)['area']), 'work')

    def test_a_work_list_task_with_no_work_connection_never_goes_to_a_personal_one(self):
        self.config['accounts'][:0] = [{'id': 'home', 'service': 'gmail', 'email': 'me@home.test', 'boundary': 'personal:me'}]
        self.api.projects.append({'id': 'p-work', 'name': task_sync.PLACES['work'], 'shared': False, 'is_deleted': False, 'is_archived': False})
        self.api.items['t21'] = item('t21', 'Send the deck', 'p-work', due='2026-12-04')
        self.sync()
        self.app.task_sync_step()
        from machine.store import facts
        from machine import todo_areas
        sid = self.todos()['t21']['id']
        card = self.card(sid)
        self.assertEqual((json.loads(card['account_ids']), card['area']), ([self.account['id']], todo_areas.WORK))  # pinned Work
        self.assertEqual(facts.suggestion_scope(card['account_ids'], self.config['accounts'], card['area']), 'work')
        self.assertEqual(todo_areas.current(card['account_ids'], self.config['accounts'], card['area']), todo_areas.WORK)

    def test_a_move_between_lists_moves_its_to_do_also_with_nothing_connected_on_that_side(self):
        from machine.store import facts
        from machine import todo_areas
        self.account.update(boundary='work:Example', boundary_by='owner')  # Todoist set Work; no Personal connection
        self.store.accounts = self.config['accounts']
        self.api.projects += [PROJECTS[3], {'id': 'p-work', 'name': task_sync.PLACES['work'], 'shared': False, 'is_deleted': False, 'is_archived': False}]
        self.api.items['t22'] = item('t22', 'Send the deck', 'p-work', due='2026-12-04')
        self.sync()
        self.app.task_sync_step()
        sid = self.todos()['t22']['id']
        scope = lambda: facts.suggestion_scope(self.card(sid)['account_ids'], self.config['accounts'], self.card(sid)['area'])
        self.assertEqual(scope(), 'work')
        self.api.change('t22', project_id='p-machine', updated_at='2026-12-04T08:10:00.000000Z')  # into Personal
        self.sync()
        self.assertEqual(self.store.follow_tasks()['moved'], 1)
        self.assertEqual((self.card(sid)['area'], scope()), (todo_areas.PERSONAL, 'personal'))
        self.api.change('t22', project_id='p-work', updated_at='2026-12-04T08:20:00.000000Z')  # and back
        self.sync()
        self.assertEqual(self.store.follow_tasks()['moved'], 1)
        self.assertEqual(scope(), 'work')

    def test_the_review_places_a_work_list_task_only_among_the_companies_it_was_left_open_to(self):
        from machine import todo_areas
        self.config['accounts'][:0] = [{'id': 'home', 'service': 'gmail', 'email': 'me@home.test', 'boundary': 'personal:me'},
                                       {'id': 'acme', 'service': 'gmail', 'email': 'me@acme.test', 'boundary': 'work:Acme'},
                                       {'id': 'beta', 'service': 'gmail', 'email': 'me@beta.test', 'boundary': 'work:Beta'}]
        self.store.accounts = self.config['accounts']
        self.api.projects.append({'id': 'p-work', 'name': task_sync.PLACES['work'], 'shared': False, 'is_deleted': False, 'is_archived': False})
        self.api.items['t23'] = item('t23', 'Sort out the thing', 'p-work', due='2026-12-04')
        self.sync()
        self.app.task_sync_step()
        sid = self.todos()['t23']['id']
        from machine.store.decisions import owner_area_open
        with self.store.connect() as db:
            self.assertEqual(sorted(owner_area_open(db, sid)), ['work:Acme', 'work:Beta'])
            owner_event = db.execute("SELECT e.id FROM events e JOIN json_each(?) j ON j.value=e.id WHERE e.kind='owner.card'",
                                     (self.card(sid)['event_ids'],)).fetchone()[0]
        # the review's word for Personal never takes it out of Work
        self.store.suggest('k1', 'Sort out the thing', 'body', [owner_event], personal=True, match=True)
        self.assertEqual((self.card(sid)['area'], json.loads(self.card(sid)['account_ids'])), (None, ['acme']))  # unmoved
        # a company it was left open to places it
        self.store.suggest('k2', 'Sort out the thing', 'body', [owner_event], company='work:Beta', match=True)
        self.assertEqual((self.card(sid)['area'], json.loads(self.card(sid)['account_ids'])), ('work:Beta', ['beta']))

    def test_a_task_goes_to_work_or_personal_by_what_it_says_or_by_the_list_of_the_machines_it_is_in(self):
        # Todoist holds Work and Personal alike: its own Work setting chooses nothing
        self.account.update(boundary='work:Example', boundary_by='owner')
        self.config['accounts'][:0] = [{'id': 'home', 'service': 'gmail', 'email': 'me@home.test', 'boundary': 'personal:me'},
                                       {'id': 'work-mail', 'service': 'gmail', 'email': 'me@example.test', 'boundary': 'work:Example'}]
        self.api.projects.append(PROJECTS[3])  # Personal - The Machine
        self.api.items['t10'] = item('t10', 'Ask anna@example.test for the deck', due='2026-12-04')
        with self.store.connect() as db:  # its words name family by first name, as in a New to-do
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('email:milo@home.test','person','Milo Vance',2,1,?)", (json.dumps({'role': 'brother'}),))
        self.api.items['t12'] = item('t12', 'Buy a present for Milo', due='2026-12-04')
        self.api.items['t11'] = item('t11', 'Send anna@example.test the invoice', 'p-machine', due='2026-12-04')  # put there by the owner
        self.sync()
        self.app.task_sync_step()
        accounts = lambda tid: json.loads(self.card(self.todos()[tid]['id'])['account_ids'])
        self.assertEqual(accounts('t10'), ['work-mail'])  # its words name the company
        self.assertEqual(accounts('t12'), ['home'])
        self.assertEqual(accounts('t11'), ['home'])  # in The Machine's Personal project: Personal, whatever it says
        from machine.store.decisions import owner_area_open
        with self.store.connect() as db:  # "Renew passport" points nowhere: the review places it by meaning, as a New to-do
            self.assertTrue(owner_area_open(db, self.todos()['t2']['id']))
        self.assertIn('t6', self.api.items)
        self.assertNotIn('t6', self.todos())  # The Machine's own copy (its label) never comes in

    def test_a_send_on_its_way_holds_the_close(self):
        self.sync()
        self.app.task_sync_step()
        sid = self.todos()['t1']['id']
        with self.store.connect() as db:
            db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id) "
                       "VALUES('j1',?,'r1','{\"kind\":\"email\"}','sending',?,?,'a1','dashboard','')", (sid, NOW, NOW))
        self.api.change('t1', checked=True)
        self.sync()
        self.assertEqual(self.store.follow_tasks()['closed'], 0)
        with self.store.connect() as db:
            db.execute("UPDATE action_jobs SET status='sent' WHERE id='j1'")
        self.assertEqual(self.store.follow_tasks()['closed'], 1)

    def test_their_new_title_and_due_date_win_and_a_delete_only_ends_the_tie(self):
        self.sync()
        self.app.task_sync_step()
        sid = self.todos()['t2']['id']
        self.api.change('t2', content='Renew passport and ID card', due={'date': '2026-12-08', 'is_recurring': False})
        self.sync()
        self.assertEqual(self.store.follow_tasks()['edited'], 3)  # renamed, snoozed (a later day) and its date
        card = self.card(sid)
        self.assertEqual((card['title'], card['due'], card['title_source']), ('Renew passport and ID card', '2026-12-08', 'user'))
        self.assertEqual((card['status'], card['snoozed_until']), ('snoozed', asked_snooze_time('2026-12-08')))
        self.api.change('t2', is_deleted=True)
        self.sync()
        self.assertEqual(self.store.follow_tasks()['unlinked'], 1)
        self.assertNotIn(self.card(sid)['status'], ('completed', 'rejected'))  # the to-do stays
        self.assertIsNotNone(self.todos()['t2']['unlinked_at'])
        self.assertEqual(self.app.task_sync_step(), 0)  # never brought in again

    def test_a_refused_redo_keeps_the_working_sign_in(self):
        import onboarding
        config_path = self.dir / 'config.json'
        config_path.write_text(json.dumps(self.config))
        before = self.cred.read_text()

        class UI(onboarding.UI):
            interactive, explains = True, False
            def say(self, text=''):
                pass
            def secret(self, prompt):
                return 'td_mistyped_token'  # Todoist refuses it
            def choose(self, prompt, options):
                return options[0][0]

        with self.assertRaises(onboarding.SetupError):
            onboarding.connect(config_path, 'todoist', UI(), account_id=self.account['id'], restart=False)
        self.assertEqual(self.cred.read_text(), before)
        self.sync()  # the connection reads as before
        self.assertTrue(self.events())

    # ------------------------------------------------------------------------------------ The Machine's side

    def new_todo(self, text='Call the plumber about the leak', account_id=None, **extra):
        return self.store.owner_card(text, account_id or self.account['id'], **extra)['id']

    def sent(self, kind):
        return [c for c in self.api.sent if c['type'] == kind]

    def project_moves(self):
        return [c['args'] for c in self.sent('item_move') if 'project_id' in c['args']]

    def test_a_new_to_do_gets_one_copy_in_its_own_project_with_links_back(self):
        self.config['dashboard_host'] = 'machine.example.test'
        sid = self.new_todo(due='2026-12-05')
        self.sync()
        self.assertEqual([c['args'] for c in self.sent('project_add')], [{'name': 'Personal - The Machine'}])  # its area's
        [add] = self.sent('item_add')
        self.assertEqual(add['uuid'], add['temp_id'])
        self.assertEqual(add['args'], {'content': self.card(sid)['title'], 'labels': [], 'project_id': 'p-made', 'due': {'date': '2026-12-05'},
                                       'description': f'[Open in The Machine](https://machine.example.test/#card={sid})'})  # its one link marks it
        made = self.todos()
        self.assertEqual(list(made), ['c2'])  # its real id
        self.assertEqual(made['c2']['id'], sid)
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(len(self.sent('item_add')), 1)  # once
        self.assertEqual(len(self.sent('project_add')), 1)
        found = self.events()['task:c2']
        self.assertTrue(found['metadata']['machine'])
        self.assertEqual(self.app.task_sync_step(), 0)  # never brought in as the owner's own
        self.assertEqual(self.card(sid)['status'], 'pending')

    def test_a_lost_answer_sends_the_same_uuid_and_makes_one_task(self):
        self.api.projects.append(copy.deepcopy(PROJECTS[3]))
        self.new_todo()
        self.api.lose = True
        with self.assertRaises(sources.SourceError):
            self.sync()
        self.assertTrue(next(iter(self.todos())).startswith('new:'))  # still on its way
        self.sync()
        adds = self.sent('item_add')
        self.assertEqual(len(adds), 2)
        self.assertEqual(adds[0]['uuid'], adds[1]['uuid'])
        self.assertEqual([k for k in self.api.items if k.startswith('c')], ['c1'])  # made once
        self.assertEqual(list(self.todos()), ['c1'])

    def test_on_a_plan_with_no_room_for_a_project_copies_go_to_the_inbox(self):
        self.api.project_limit = True
        self.new_todo()
        self.sync()
        [add] = self.sent('item_add')
        self.assertNotIn('project_id', add['args'])  # Todoist's default: the Inbox
        self.assertNotIn('description', add['args'])  # no dashboard address here: no links
        self.new_todo('Order printer ink')
        self.sync()
        self.assertEqual(len(self.sent('project_add')), 1)  # asked once
        self.assertEqual(len(self.sent('item_add')), 2)
        self.app.task_sync_step()
        self.assertEqual(self.app.task_sync_step(), 0)  # its label keeps the Inbox copy out

    def test_an_existing_machine_project_is_used(self):
        self.api.projects.append(copy.deepcopy(PROJECTS[3]))
        self.new_todo()
        self.sync()
        self.assertEqual(self.sent('project_add'), [])
        self.assertEqual(self.sent('item_add')[0]['args']['project_id'], 'p-machine')

    def test_done_here_closes_the_copy_and_undo_opens_it_again(self):
        sid = self.new_todo()
        self.sync()
        tid = next(iter(self.todos()))
        self.store.decide(sid, 'complete', '', 'c1', 'dashboard')
        self.sync()
        self.app.task_sync_step()
        self.assertEqual([c['args'] for c in self.sent('item_close')], [{'id': tid}])
        self.assertTrue(self.api.items[tid]['checked'])
        self.sync()  # read back: its own close, nothing more
        self.app.task_sync_step()
        self.assertEqual(self.card(sid)['status'], 'completed')
        self.assertEqual(len(self.sent('item_close')), 1)
        self.store.decide(sid, 'undo', '', 'u1', 'dashboard')
        self.sync()
        self.app.task_sync_step()
        self.assertEqual([c['args'] for c in self.sent('item_uncomplete')], [{'id': tid}])
        self.assertFalse(self.api.items[tid]['checked'])
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(self.card(sid)['status'], 'pending')
        self.api.change(tid, checked=True, completed_at='2026-12-04T09:30:00.000000Z')  # then done there: done here
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(self.card(sid)['status'], 'completed')

    def test_undo_before_the_close_is_read_back_keeps_the_to_do_open(self):
        sid = self.new_todo()
        self.sync()
        self.store.decide(sid, 'complete', '', 'c1', 'dashboard')
        self.sync()  # closed there
        self.store.decide(sid, 'undo', '', 'u1', 'dashboard')
        self.sync()  # reads the close, then opens it again there
        self.app.task_sync_step()
        self.assertEqual(self.card(sid)['status'], 'pending')
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(self.card(sid)['status'], 'pending')

    def test_not_needed_closes_the_copy_like_done_and_nothing_is_deleted(self):
        sid = self.new_todo()
        self.sync()
        tid = next(iter(self.todos()))
        self.store.decide(sid, 'reject', '', 'r1', 'dashboard')
        self.sync()
        self.app.task_sync_step()
        self.assertEqual([c['args'] for c in self.sent('item_close')], [{'id': tid}])
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(self.card(sid)['status'], 'rejected')
        self.assertEqual(self.sent('item_delete'), [])

    def test_an_undone_add_closes_its_copy_once_and_never_comes_back(self):
        sid = self.new_todo()
        self.sync()
        tid = next(iter(self.todos()))
        self.assertTrue(self.store.take_back_owner_card(sid, 10))  # the watch's Undo of its add
        self.sync()
        self.app.task_sync_step()
        self.assertEqual([c['args'] for c in self.sent('item_close')], [{'id': tid}])
        self.assertTrue(self.api.items[tid]['checked'])
        self.sync()  # read back: nothing more, and no to-do from it
        self.assertEqual(self.app.task_sync_step(), 0)
        self.assertEqual(len(self.sent('item_close')), 1)
        self.assertEqual(self.sent('item_delete'), [])
        self.assertNotIn(tid, self.todos())  # its tie ended with the close
        with self.store.connect() as db:
            self.assertIsNone(db.execute('SELECT 1 FROM suggestions WHERE id=?', (sid,)).fetchone())
            self.assertIsNotNone(db.execute('SELECT unlinked_at FROM task_links WHERE external_id=?', (tid,)).fetchone()[0])

    def test_a_shared_project_gets_no_copies_and_copies_go_to_the_inbox(self):
        self.new_todo()
        self.sync()
        made = self.api.projects[-1]
        made['shared'] = True  # the owner shared The Machine's project
        self.api.new_projects.append(made)
        self.new_todo('Order printer ink')
        self.sync()
        adds = self.sent('item_add')
        self.assertEqual(len(adds), 2)
        self.assertEqual(adds[0]['args']['project_id'], 'p-made')
        self.assertNotIn('project_id', adds[1]['args'])
        self.assertEqual(len(self.sent('project_add')), 1)

    def test_a_task_moved_to_a_shared_project_or_given_away_is_never_written_to(self):
        self.sync()
        self.app.task_sync_step()
        one, two = self.todos()['t1']['id'], self.todos()['t2']['id']
        self.api.change('t1', project_id='p-team')
        self.api.change('t2', responsible_uid=OTHER)
        self.sync()
        self.store.decide(one, 'complete', '', 'c1', 'dashboard')
        self.store.decide(two, 'complete', '', 'c2', 'dashboard')
        self.sync()
        self.assertEqual(self.api.sent, [])
        made = self.todos()
        self.assertIsNotNone(made['t1']['unlinked_at'])
        self.assertIsNotNone(made['t2']['unlinked_at'])

    def test_a_to_do_whose_area_is_not_known_for_sure_goes_to_work_also_with_several_connections(self):
        self.new_todo(account_id='old-work')  # its work source was disconnected: it would only read as Personal
        self.sync()
        self.assertEqual([c['args']['project_id'] for c in self.sent('item_add')], ['p-made'])
        self.assertEqual([c['args'] for c in self.sent('project_add')], [{'name': 'Work - The Machine'}])
        self.config['accounts'].append({**copy.deepcopy(self.account), 'id': 'todoist-2', 'boundary': 'work:Example'})
        self.new_todo('Another unsure one', account_id='old-work')
        self.sync()
        self.assertEqual([c['args']['project_id'] for c in self.sent('item_add')], ['p-made'] * 2)  # several task apps: each gets every one

    def test_decisions_from_before_writes_were_on_never_go_out(self):
        self.account['actions'] = False
        self.sync()
        self.app.task_sync_step()
        sid = self.todos()['t1']['id']
        self.store.decide(sid, 'complete', '', 'c1', 'dashboard')
        self.sync()
        self.account['actions'] = True
        with pinned('2026-12-04T09:05:00+00:00'):
            self.helpers.now = lambda: '2026-12-04T09:05:00+00:00'
            self.sync()
            self.assertEqual(self.sent('item_close'), [])
            other = self.todos()['t2']['id']
            self.store.decide(other, 'complete', '', 'c2', 'dashboard')
            self.sync()
        self.assertEqual([c['args'] for c in self.sent('item_close')], [{'id': 't2'}])

    def test_an_unplaced_to_do_goes_to_work_and_moves_once_placed_without_a_second_copy(self):
        from machine import todo_areas
        self.api.projects.append(copy.deepcopy(PROJECTS[3]))  # Personal - The Machine
        sid = self.new_todo(area_open=[todo_areas.PERSONAL, 'work:example.test'])  # added with no area: the review places it
        self.sync()
        [add] = self.sent('item_add')
        self.assertEqual([c['args'] for c in self.sent('project_add')], [{'name': 'Work - The Machine'}])
        self.assertEqual(add['args']['project_id'], 'p-made')
        tid = next(iter(self.todos()))
        self.sync()
        self.assertEqual(self.project_moves(), [])  # still unsure: it stays
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET area=? WHERE id=?', (todo_areas.PERSONAL, sid))  # placed: Personal
        self.sync()
        self.assertEqual(self.project_moves(), [{'id': tid, 'project_id': 'p-machine'}])
        self.sync()
        self.sync()
        self.assertEqual(len(self.project_moves()), 1)  # read back there: moved once
        self.assertEqual(self.api.items[tid]['section_id'], self.api.sections[-1]['id'])  # then into its new project's Needs you
        self.assertEqual(len(self.sent('item_add')), 1)
        self.assertEqual(self.api.items[tid]['project_id'], 'p-machine')
        self.assertEqual(self.card(sid)['status'], 'pending')

    def test_a_copy_the_owner_moved_elsewhere_stays_there(self):
        sid = self.new_todo()
        self.sync()
        tid = next(iter(self.todos()))
        self.api.change(tid, project_id='p-home')
        self.sync()
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET area='work:example.test' WHERE id=?", (sid,))
        self.sync()
        self.assertEqual(self.project_moves(), [])

    def test_the_project_from_before_is_renamed_to_work_and_keeps_its_tasks(self):
        self.api.projects.append({**copy.deepcopy(PROJECTS[3]), 'name': 'The Machine'})
        self.config['accounts'].append({'id': 'work', 'service': 'gmail', 'email': 'me@example.test', 'boundary': 'work:Example'})
        work = self.new_todo('Send the quote', account_id='work', work=True)
        self.sync()
        self.assertEqual([c['args'] for c in self.sent('project_update')], [{'id': 'p-machine', 'name': 'Work - The Machine'}])
        self.assertEqual(self.sent('project_add'), [])  # no Personal one until a Personal to-do needs it
        self.assertEqual(self.sent('item_add')[0]['args']['project_id'], 'p-machine')
        self.assertEqual(self.todos()[next(iter(self.todos()))]['id'], work)
        self.new_todo('Water the plants')  # Personal
        self.sync()
        self.assertEqual([c['args'] for c in self.sent('project_add')], [{'name': 'Personal - The Machine'}])
        self.assertEqual(self.sent('item_add')[1]['args']['project_id'], 'p-made')
        self.sync()
        self.assertEqual(len(self.sent('project_update')), 1)  # renamed once

    def test_a_renamed_project_keeps_its_copies_and_is_made_again_only_once_deleted(self):
        self.new_todo()
        self.sync()
        made = self.api.projects[-1]
        made['name'] = 'Home admin'  # the owner renamed it
        self.api.new_projects.append(made)
        self.new_todo('Order printer ink')
        self.sync()
        self.sync()
        self.assertEqual([c['args']['project_id'] for c in self.sent('item_add')], ['p-made', 'p-made'])
        self.assertEqual(len(self.sent('project_add')), 1)  # not made again
        self.assertEqual(self.sent('project_update'), [])  # never renamed back
        made['is_deleted'] = True  # the owner deleted it
        self.api.new_projects.append(made)
        self.new_todo('Book the dentist again')
        self.sync()
        self.assertEqual([c['args'] for c in self.sent('project_add')], [{'name': 'Personal - The Machine'}] * 2)

    def test_a_copy_on_its_way_still_goes_when_another_app_is_turned_on(self):
        self.config['accounts'].append({'id': 'work', 'service': 'gmail', 'email': 'me@example.test', 'boundary': 'work:Example'})
        sid = self.new_todo('Send the quote', account_id='work', work=True)
        accounts = self.config['accounts']
        with self.store.connect() as db:
            self.assertEqual(task_sync.to_copy(db, 'todoist', accounts), [sid])
            task_sync.reserve(db, 'todoist', 'todoist', sid)
        accounts.insert(0, {'service': 'ms_todo', 'id': 'ms-todo', 'boundary': 'work:Example'})  # one before it turned on
        with self.store.connect() as db:
            self.assertEqual([link['suggestion_id'] for link in task_sync.pending(db, 'todoist', 'todoist', accounts)], [sid])  # kept here
            self.assertEqual(task_sync.to_copy(db, 'ms-todo', accounts), [sid])  # and one there too

    def test_a_to_do_back_before_its_close_is_read_stays_open(self):
        mine = self.new_todo('Call the plumber')
        self.sync()
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',outcome=? WHERE id=?", (json.dumps({'state': 'waiting'}), mine))
        self.sync()  # closed there
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='pending',outcome=NULL WHERE id=?", (mine,))
        self.sync()  # reads its own close, then opens it again
        self.app.task_sync_step()
        self.assertEqual(self.card(mine)['status'], 'pending')

    def test_every_task_app_that_can_do_things_gets_every_to_do(self):
        todo = {'service': 'ms_todo', 'id': 'ms-todo', 'boundary': 'work:Example'}
        tasks_ = {'service': 'google_tasks', 'id': 'g-tasks', 'boundary': 'personal'}
        accounts = [self.account, todo, tasks_, {'service': 'gmail', 'id': 'mail'}]
        self.assertEqual(task_sync.copiers(accounts), ['todoist', 'ms-todo', 'g-tasks'])
        todo['actions'] = False  # Can do things off: it gets none
        self.assertEqual(task_sync.copiers(accounts), ['todoist', 'g-tasks'])
        sid = self.new_todo()
        with self.store.connect() as db:
            self.assertEqual(task_sync.to_copy(db, 'ms-todo', accounts), [])
            self.assertEqual(task_sync.to_copy(db, 'g-tasks', accounts), [sid])

    def test_every_task_app_is_work_and_personal_alike_on_its_card(self):
        from machine import names, services
        self.assertEqual(set(services.of(flag='both')), set(task_sync.SERVICES))
        self.assertEqual(names.account_card({**self.account, 'boundary': 'work:Example', 'email': 'me@example.test'})['card_subtitle'],
                         'Work and personal')

    def test_every_open_to_do_gets_a_copy_a_few_at_a_pass(self):
        made = [self.new_todo(f'Old thing {n}') for n in range(task_sync.COPY_MAX + 3)]
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET created_at='2026-01-01T09:00:00+00:00'")  # long before the connection
        self.sync()
        self.assertEqual(len(self.sent('item_add')), task_sync.COPY_MAX)
        self.sync()
        self.assertEqual(len(self.sent('item_add')), len(made))
        self.sync()
        self.assertEqual(len(self.sent('item_add')), len(made))

    def updates(self):
        return [c['args'] for c in self.sent('item_update')]

    def copy_of(self, sid):
        return next(k for k, v in self.todos().items() if v['id'] == sid)

    def test_later_and_waiting_to_dos_get_dated_copies_and_one_that_looks_done_is_ticked_off_until_it_is_back(self):
        waiting = self.new_todo('Hear back from the landlord')
        snoozed = self.new_todo('Book the garage')
        done = self.new_todo('Pay the window cleaner')
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',outcome=? WHERE id=?",
                       (json.dumps({'state': 'waiting', 'until': asked_snooze_time('2026-12-11')}), waiting))
            db.execute("UPDATE suggestions SET status='snoozed',snoozed_until=? WHERE id=?", (asked_snooze_time('2026-12-10'), snoozed))
            db.execute("UPDATE suggestions SET status='prepared',outcome=? WHERE id=?", (json.dumps({'state': 'already_done'}), done))
        self.sync()
        self.assertEqual(len(self.sent('item_add')), 2)  # Later and waiting ones too: not one listed under Done
        self.sync()  # then dated for when they are back
        self.assertEqual(sorted((u['due']['date'], u['labels']) for u in self.updates()),
                         [('2026-12-10', ['machine']), ('2026-12-11', ['machine'])])  # their Later and Waiting sections say why
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='pending',outcome=NULL WHERE id IN (?,?)", (waiting, snoozed))
        self.sync()  # both back: their dates go back
        self.sync()
        self.assertEqual(self.store.follow_tasks()['edited'], 0)
        self.assertEqual(len(self.updates()), 4)
        self.assertEqual(self.sent('item_close'), [])
        with self.store.connect() as db:  # the done one is out of Done again: it gets its copy
            db.execute("UPDATE suggestions SET status='pending',outcome=NULL WHERE id=?", (done,))
        self.sync()
        self.assertEqual(len(self.sent('item_add')), 3)
        for sid in (waiting, snoozed, done):
            self.store.decide(sid, 'complete', '', 'c-' + sid, 'dashboard')
        self.sync()
        self.assertEqual(len(self.sent('item_close')), 3)
        mine = self.new_todo('Call the plumber')
        self.sync()
        tid = self.copy_of(mine)
        self.api.sent.clear()
        chase = asked_snooze_time('2026-12-09')  # when it is time to chase them
        with self.store.connect() as db:  # the plumber answers: waiting on them now
            db.execute("UPDATE suggestions SET status='prepared',outcome=? WHERE id=?", (json.dumps({'state': 'waiting', 'until': chase}), mine))
        self.sync()
        self.assertEqual(self.sent('item_close'), [])  # stays open there
        self.assertEqual(self.updates(), [{'id': tid, 'due': {'date': '2026-12-09'}, 'labels': ['machine']}])  # its Waiting section says why
        self.assertFalse(self.api.items[tid]['checked'])
        self.sync()
        self.assertEqual(self.store.follow_tasks()['edited'], 0)  # its own move read back: not the owner's
        self.assertEqual(self.card(mine)['status'], 'prepared')
        self.assertEqual(len(self.updates()), 1)
        with self.store.connect() as db:  # back in For you
            db.execute("UPDATE suggestions SET status='pending',outcome=NULL WHERE id=?", (mine,))
        self.sync()
        self.assertEqual(self.updates()[1], {'id': tid, 'due': None, 'labels': ['machine']})  # its date and label back
        self.assertEqual(self.sent('item_uncomplete'), [])
        self.sync()
        self.assertEqual(self.store.follow_tasks()['edited'], 0)
        self.assertEqual(self.card(mine)['status'], 'pending')
        self.assertEqual(len(self.updates()), 2)
        self.store.decide(mine, 'complete', '', 'c1', 'dashboard')  # only a real done closes it
        self.sync()
        self.assertEqual([c['args'] for c in self.sent('item_close')], [{'id': tid}])

    def test_a_copy_whose_to_do_looks_done_is_ticked_off_without_closing_it_and_opens_when_it_is_back(self):
        sid = self.new_todo('Pay the window cleaner')
        self.sync()
        tid = self.copy_of(sid)
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',outcome=? WHERE id=?", (json.dumps({'state': 'already_done'}), sid))
        self.sync()
        self.assertEqual([c['args'] for c in self.sent('item_close')], [{'id': tid}])
        self.assertTrue(self.api.items[tid]['checked'])
        self.sync()  # read back: The Machine's own tick, not the owner's Done
        self.app.task_sync_step()
        self.assertEqual(self.card(sid)['status'], 'prepared')
        self.sync()
        self.assertEqual(len(self.sent('item_close')), 1)  # once
        with self.store.connect() as db:  # new work on it: open again here, so there too
            db.execute("UPDATE suggestions SET status='pending',outcome=NULL WHERE id=?", (sid,))
        self.sync()
        self.assertEqual([c['args'] for c in self.sent('item_uncomplete')], [{'id': tid}])
        self.assertFalse(self.api.items[tid]['checked'])
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(self.card(sid)['status'], 'pending')
        self.store.decide(sid, 'complete', '', 'c1', 'dashboard')
        self.sync()
        self.assertEqual(len(self.sent('item_close')), 2)  # a real Done closes it as ever

    def test_a_held_copy_stays_open_and_dated_until_the_to_do_closes(self):
        sid = self.new_todo('Send the workshop directions')
        hold = asked_snooze_time('2026-12-07')
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET deliver_after=? WHERE id=?', (hold, sid))
        self.sync()
        tid = self.copy_of(sid)
        self.sync()
        self.assertEqual(self.api.items[tid]['due']['date'], '2026-12-07')
        self.assertFalse(self.api.items[tid]['checked'])
        event = json.loads(self.card(sid)['event_ids'])[0]
        self.store.looks_handled(sid, 'Sent the directions by email', [event])
        self.sync()  # the hint alone does not complete this held copy
        self.assertEqual(self.sent('item_close'), [])
        self.assertFalse(self.api.items[tid]['checked'])

        self.api.change(tid, checked=True, completed_at=NOW)  # an existing copy the old release ticked off
        with self.store.connect() as db:
            task_sync.mark(db, 'todoist', self.account['id'], tid, task_sync.LOOKS_DONE + ':' + NOW, at=NOW)
        self.sync()
        self.assertFalse(self.api.items[tid]['checked'])
        self.assertEqual(self.api.items[tid]['due']['date'], '2026-12-07')
        self.sync()
        self.assertEqual(self.store.follow_tasks()['edited'], 0)
        self.assertEqual(self.card(sid)['status'], 'pending')
        self.assertEqual(self.store.close_looks_done(), [])  # its day starts at the planned notification
        with pinned('2026-12-08T09:00:00+00:00'):
            self.assertEqual(self.store.close_looks_done(), [sid])
        self.sync()
        self.assertTrue(self.api.items[tid]['checked'])
        self.store.decide(sid, 'undo', '', 'restore-workshop', 'dashboard')
        self.helpers.now = lambda: '2026-12-04T09:01:00+00:00'
        self.sync()
        self.assertFalse(self.api.items[tid]['checked'])
        self.assertEqual(self.api.items[tid]['due']['date'], '2026-12-07')

    def test_a_new_title_here_goes_to_the_copy_unless_the_owner_changed_it_there_since(self):
        sid = self.new_todo('Call the plumber')
        self.sync()
        tid = self.copy_of(sid)
        self.sync()
        self.app.task_sync_step()  # followed once: its title there is known
        self.store.rename_card(sid, 'Call the plumber about the leak', decision_id='r1')
        self.sync()
        self.assertEqual([u for u in self.updates() if 'content' in u], [{'id': tid, 'content': 'Call the plumber about the leak'}])
        self.assertEqual(self.api.items[tid]['content'], 'Call the plumber about the leak')
        self.sync()  # read back: the to-do's own title, nothing changes here and nothing goes again
        self.app.task_sync_step()
        self.sync()
        self.assertEqual(len([u for u in self.updates() if 'content' in u]), 1)
        self.assertEqual(self.card(sid)['title'], 'Call the plumber about the leak')
        self.api.change(tid, content='Call Mario about the leak')  # the owner's edit there
        self.store.rename_card(sid, 'Fix the kitchen leak', decision_id='r2')  # and one here before it was followed
        self.sync()
        self.assertEqual(len([u for u in self.updates() if 'content' in u]), 1)  # theirs is newer: not overwritten
        self.app.task_sync_step()
        self.assertEqual(self.card(sid)['title'], 'Call Mario about the leak')
        self.sync()
        self.assertEqual(len([u for u in self.updates() if 'content' in u]), 1)
        self.store.decide(sid, 'complete', '', 'c1', 'dashboard')
        self.store.rename_card(sid, 'Called Mario', decision_id='r3')
        self.sync()
        self.assertEqual(len([u for u in self.updates() if 'content' in u]), 1)  # a closed one's copy keeps its title

    def test_a_snooze_moves_the_copys_date_and_leaves_its_description_alone(self):
        self.config['dashboard_host'] = 'machine.example.test'
        sid = self.new_todo(due='2026-12-05')
        self.sync()
        tid = self.copy_of(sid)
        links = self.api.items[tid]['description']
        self.store.decide(sid, 'snooze', '', 'z1', 'dashboard', snooze_option='1w')
        self.sync()
        until = self.card(sid)['snoozed_until']
        day, time = task_sync.landing(until)
        self.assertIsNone(time)  # a week lands at the "Snoozes land at" time: the day alone
        self.assertEqual(self.updates(), [{'id': tid, 'due': {'date': day}, 'labels': []}])
        self.assertEqual(self.api.items[tid]['description'], links)
        self.assertNotIn('deadline', self.updates()[0])  # Todoist Free: no deadlines
        self.sync()
        self.assertEqual(self.store.follow_tasks()['edited'], 0)
        self.assertEqual((self.card(sid)['status'], self.card(sid)['due'], self.card(sid)['snoozed_until']), ('snoozed', '2026-12-05', until))
        self.store.decide(sid, 'accept', '', 'u1', 'dashboard')  # unsnoozed early: its date goes back
        self.sync()
        self.assertEqual(self.updates()[1], {'id': tid, 'due': {'date': '2026-12-05'}, 'labels': []})
        self.sync()
        self.assertEqual(self.store.follow_tasks()['edited'], 0)
        self.assertEqual(len(self.updates()), 2)
        self.assertEqual(self.card(sid)['due'], '2026-12-05')

    def test_a_second_snooze_before_the_first_date_was_read_back_is_never_taken_as_a_move_there(self):
        sid = self.new_todo(due='2026-12-05')
        self.sync()
        tid = self.copy_of(sid)
        self.sync()
        self.store.follow_tasks()  # read back once
        self.store.decide(sid, 'snooze', '', 'z1', 'dashboard', snooze_option='1w')
        first = self.card(sid)['snoozed_until']
        self.sync()  # its date moves there
        self.store.follow_tasks()
        self.store.decide(sid, 'snooze', '', 'z2', 'dashboard', snooze_option='3d')  # the owner changes their mind
        until = self.card(sid)['snoozed_until']
        for _ in range(4):  # the next sync reads the first date back, then writes the second: never an echo loop
            self.sync()
            self.assertEqual(self.store.follow_tasks()['edited'], 0)
        self.assertEqual((self.card(sid)['status'], self.card(sid)['snoozed_until']), ('snoozed', until))
        self.assertEqual([u['due'] for u in self.updates()], [{'date': task_sync.landing(first)[0]}, {'date': task_sync.landing(until)[0]}])
        self.assertEqual(self.api.items[tid]['due']['date'], task_sync.landing(until)[0])
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM decisions WHERE suggestion_id=? AND source='todoist'", (sid,)).fetchone()[0], 0)
        self.api.change(tid, due={'date': '2026-12-11', 'is_recurring': False})  # the owner's own move there still counts
        self.sync()
        self.assertEqual(self.store.follow_tasks()['edited'], 1)
        self.assertEqual(self.card(sid)['snoozed_until'], asked_snooze_time('2026-12-11'))

    def test_on_todoist_pro_the_due_date_stays_as_its_deadline(self):
        self.api.premium = True
        sid = self.new_todo(due='2026-12-05')
        self.sync()
        tid = self.copy_of(sid)
        self.store.decide(sid, 'snooze', '', 'z1', 'dashboard', snooze_option='1w')
        self.sync()
        [update] = self.updates()
        self.assertEqual(update['deadline'], {'date': '2026-12-05'})
        self.assertNotIn('description', update)
        self.assertEqual(self.api.items[tid]['deadline'], {'date': '2026-12-05'})

    def test_a_plan_without_deadlines_after_all_gets_the_line_next_pass(self):
        self.api.premium = True
        sid = self.new_todo(due='2026-12-05')
        self.sync()
        self.api.premium = False  # moved to Free since: Todoist refuses the deadline
        self.store.decide(sid, 'snooze', '', 'z1', 'dashboard', snooze_option='1w')
        self.sync()
        self.assertIn('deadline', self.updates()[0])
        self.assertFalse(self.store.checkpoint(self.account['id'])['deadlines'])
        self.sync()
        self.assertNotIn('deadline', self.updates()[1])
        self.assertEqual(self.updates()[1]['description'], 'Due 2026-12-05')
        self.sync()
        self.assertEqual(len(self.updates()), 2)

    def test_a_copy_moved_to_a_later_day_there_snoozes_its_to_do_and_moved_back_brings_it_back(self):
        sid = self.new_todo(due='2026-12-05')
        self.sync()
        tid = self.copy_of(sid)
        self.sync()
        self.store.follow_tasks()  # read back once
        self.api.change(tid, due={'date': '2026-12-10', 'is_recurring': False})  # the owner moves it in Todoist
        self.sync()
        self.assertEqual(self.store.follow_tasks()['edited'], 1)
        card = self.card(sid)
        self.assertEqual((card['status'], card['snoozed_until'], card['due']), ('snoozed', asked_snooze_time('2026-12-10'), '2026-12-05'))
        self.sync()  # its copy keeps that day, the due date in its description
        self.assertEqual(self.updates(), [{'id': tid, 'due': {'date': '2026-12-10'}, 'labels': ['machine'], 'description': 'Due 2026-12-05'}])
        self.sync()
        self.assertEqual(self.store.follow_tasks()['edited'], 0)  # no loop
        self.assertEqual(len(self.updates()), 1)
        self.api.change(tid, due={'date': '2026-12-04', 'is_recurring': False})  # moved to today there: back
        self.sync()
        self.assertEqual(self.store.follow_tasks()['edited'], 1)
        self.store.wake_snoozed()
        card = self.card(sid)
        self.assertEqual((card['status'], card['due']), ('pending', '2026-12-05'))
        with self.store.connect() as db:
            self.assertEqual([(t['text'], t.get('task_snooze', False)) for t in self.app.card_chat_service(db, sid)[0] if t['kind'] == 'event'],
                             [('Snoozed in Todoist', True), ('Brought back in Todoist', False)])
        self.sync()
        self.assertEqual(self.updates()[1], {'id': tid, 'due': {'date': '2026-12-05'}, 'labels': ['machine'], 'description': ''})
        self.sync()
        self.assertEqual(self.store.follow_tasks()['edited'], 0)
        self.assertEqual(self.card(sid)['status'], 'pending')

    def test_the_owners_own_task_moved_later_snoozes_its_to_do_and_a_repeating_one_only_moves(self):
        self.sync()
        self.app.task_sync_step()
        own, repeating = self.todos()['t1']['id'], self.todos()['t7']['id']
        self.api.change('t1', due={'date': '2026-12-07', 'is_recurring': False})
        self.api.change('t7', due={'date': '2026-12-06T18:00:00', 'is_recurring': True})
        self.api.change('t3', due={'date': '2026-12-09', 'is_recurring': False})  # not a to-do: nothing happens to it
        self.sync()
        self.store.follow_tasks()
        self.assertEqual((self.card(own)['status'], self.card(own)['due']), ('snoozed', '2026-12-07'))
        self.assertNotEqual(self.card(repeating)['status'], 'snoozed')
        self.assertEqual(self.card(repeating)['due'], '2026-12-06')
        self.assertNotIn('t3', self.todos())
        self.sync()
        self.assertEqual(self.updates(), [])  # the owner's own tasks never move for a snooze

    def test_a_copy_closed_for_a_snooze_before_is_opened_once_with_its_new_date(self):
        snoozed, back = self.new_todo('Book the garage'), self.new_todo('Call the plumber')
        self.sync()
        for sid in (snoozed, back):  # as an older version left them: closed there while away
            tid = self.copy_of(sid)
            self.api.change(tid, checked=True)
            with self.store.connect() as db:
                task_sync.mark(db, 'todoist', 'todoist', tid, 'away:2026-12-03T09:00:00+00:00', at='2026-12-03T09:00:00+00:00')
        self.store.decide(snoozed, 'snooze', '', 'z1', 'dashboard', snooze_option='3d')
        self.sync()
        self.assertEqual(sorted(c['args']['id'] for c in self.sent('item_uncomplete')), sorted([self.copy_of(snoozed), self.copy_of(back)]))
        self.assertEqual(sorted(u['id'] for u in self.updates()), sorted([self.copy_of(snoozed), self.copy_of(back)]))
        self.assertFalse(any(self.api.items[self.copy_of(s)]['checked'] for s in (snoozed, back)))
        self.sync()
        self.assertEqual(self.store.follow_tasks()['closed'], 0)
        self.sync()
        self.assertEqual(len(self.sent('item_uncomplete')), 2)  # once
        self.assertEqual(len(self.updates()), 2)
        self.assertEqual(self.card(back)['status'], 'pending')

    def test_a_long_description_is_read_whole_and_only_the_machines_line_comes_and_goes(self):
        sid = self.new_todo(due='2026-12-05')
        self.sync()
        tid = self.copy_of(sid)
        long = 'Due 2020-01-01\n' + 'x' * (todoist.MAX_TEXT + 500) + '\n  ends with spaces  '  # the owner's, past what an event keeps
        self.api.change(tid, description=long)
        self.sync()
        self.store.decide(sid, 'snooze', '', 'z1', 'dashboard', snooze_option='1w')
        self.sync()
        self.assertEqual(self.api.reads, [tid])  # read fresh, never from the clipped event
        self.assertEqual(self.api.items[tid]['description'], 'Due 2026-12-05\n' + long)
        self.store.decide(sid, 'accept', '', 'u1', 'dashboard')
        self.sync()
        self.assertEqual(self.api.items[tid]['description'], long)  # the owner's own "Due" line stays

    def test_on_todoist_pro_the_deadline_the_machine_set_goes_when_the_to_do_is_back(self):
        self.api.premium = True
        sid = self.new_todo(due='2026-12-05')
        self.sync()
        tid = self.copy_of(sid)
        self.store.decide(sid, 'snooze', '', 'z1', 'dashboard', snooze_option='1w')
        self.sync()
        self.assertEqual(self.api.items[tid]['deadline'], {'date': '2026-12-05'})
        self.store.decide(sid, 'accept', '', 'u1', 'dashboard')
        self.sync()
        self.assertEqual((self.api.cleared, self.api.items[tid]['deadline']), ([tid], None))  # POST deadline_date null
        self.sync()
        self.assertEqual(self.store.follow_tasks()['edited'], 0)
        self.assertEqual(self.api.cleared, [tid])  # once

    def test_on_todoist_pro_a_deadline_of_the_owners_is_never_changed_or_cleared(self):
        self.api.premium = True
        sid = self.new_todo(due='2026-12-05')
        self.sync()
        tid = self.copy_of(sid)
        self.api.change(tid, deadline={'date': '2026-12-20'})  # the owner's own
        self.sync()
        self.store.decide(sid, 'snooze', '', 'z1', 'dashboard', snooze_option='1w')
        self.sync()
        [update] = self.updates()
        self.assertNotIn('deadline', update)
        self.assertEqual(update['description'].split('\n')[0], 'Due 2026-12-05')  # a line instead
        self.store.decide(sid, 'accept', '', 'u1', 'dashboard')
        self.sync()
        self.assertEqual((self.api.cleared, self.api.items[tid]['deadline']), ([], {'date': '2026-12-20'}))

    def test_another_time_on_the_same_day_there_is_the_owners_move(self):
        sid = self.new_todo(due='2026-12-05')
        self.sync()
        tid = self.copy_of(sid)
        self.store.decide(sid, 'snooze', '', 'z1', 'dashboard', snooze_option='1w')
        self.sync()
        self.sync()
        self.assertEqual(self.store.follow_tasks()['edited'], 0)  # its own date, read back
        day = self.api.items[tid]['due']['date']
        self.api.change(tid, due={'date': f'{day}T15:00:00', 'is_recurring': False})  # the same day, at 15:00
        self.sync()
        self.assertEqual(self.store.follow_tasks()['edited'], 1)
        self.assertEqual(task_sync.landing(self.card(sid)['snoozed_until']), (day, f'{day}T15:00:00'))  # snoozed to that time

    def test_a_to_do_with_a_send_later_is_never_moved_by_its_tasks_date(self):
        sid = self.new_todo(due='2026-12-05')
        self.sync()
        tid = self.copy_of(sid)
        self.sync()
        self.store.follow_tasks()
        send_at = '2026-12-08T09:00:00+00:00'
        with self.store.connect() as db:  # the owner approved a Send later: the to-do sleeps until then
            db.execute("INSERT INTO scheduled_sends(id,suggestion_id,revision,payload,send_at,approved_at,approval_id,source,basis,state,"
                       "from_id,updated_at) VALUES('w1',?,1,'{}',?,?,'a1','dashboard','','waiting',0,?)", (sid, send_at, NOW, NOW))
            db.execute("UPDATE suggestions SET status='snoozed',snoozed_until=?,resume_status='prepared' WHERE id=?", (send_at, sid))
        self.sync()
        for there in ('2026-12-10', '2026-12-04'):  # later, then today
            self.api.change(tid, due={'date': there, 'is_recurring': False})
            self.sync()
            self.assertEqual(self.store.follow_tasks()['edited'], 0)
            card = self.card(sid)
            self.assertEqual((card['status'], card['snoozed_until'], card['due']), ('snoozed', send_at, '2026-12-05'))
        self.sync()
        self.assertEqual(self.store.follow_tasks()['edited'], 0)  # no loop
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT state FROM scheduled_sends WHERE id='w1'").fetchone()[0], 'waiting')

    def test_waiting_without_a_chase_time_gets_the_usual_one_once(self):
        sid = self.new_todo('Call the plumber')
        self.sync()
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',outcome=? WHERE id=?", (json.dumps({'state': 'waiting'}), sid))
        self.sync()
        [update] = self.updates()
        self.assertEqual(update['labels'], ['machine'])
        self.assertGreater(update['due']['date'], '2026-12-04')  # never left without a date
        with pinned('2026-12-05T09:00:00+00:00'):
            self.helpers.now = lambda: '2026-12-05T09:00:00+00:00'
            self.sync()
            self.sync()
        self.assertEqual(len(self.updates()), 1)  # the same while it waits

    def test_a_project_shared_later_stops_writes_to_its_tasks(self):
        self.sync()
        self.app.task_sync_step()
        sid = self.todos()['t2']['id']  # in Home
        home = next(p for p in self.api.projects if p['id'] == 'p-home')
        home['shared'] = True
        self.api.new_projects.append(home)  # only the project changed: its tasks aren't listed
        self.sync()
        self.store.decide(sid, 'complete', '', 'c1', 'dashboard')
        self.sync()
        self.assertEqual(self.sent('item_close'), [])
        self.assertIsNotNone(self.todos()['t2']['unlinked_at'])

    def test_turning_writes_on_again_never_sends_what_was_decided_while_off(self):
        from machine import abilities
        self.sync()
        self.app.task_sync_step()
        sid = self.todos()['t1']['id']
        with pinned('2026-12-04T09:01:00+00:00'):
            self.account.update({k: v for k, v in abilities.check(self.account, {'signals': True, 'actions': False}).items() if v is not None})
            self.store.decide(sid, 'complete', '', 'c1', 'dashboard')
        with pinned('2026-12-04T09:02:00+00:00'):
            for key, value in abilities.check(self.account, {'signals': True, 'actions': True}).items():
                self.account.pop(key, None) if value is None else self.account.__setitem__(key, value)
        self.sync()  # no read in between
        self.assertEqual(self.sent('item_close'), [])
        with pinned('2026-12-04T09:03:00+00:00'):
            self.store.decide(sid, 'undo', '', 'u1', 'dashboard')
            self.store.decide(sid, 'complete', '', 'c2', 'dashboard')
        self.sync()
        self.assertEqual([c['args'] for c in self.sent('item_close')], [{'id': 't1'}])

    def test_with_two_connections_in_one_area_each_gets_its_own_copy_once(self):
        second = {**copy.deepcopy(self.account), 'id': 'todoist-2'}
        self.config['accounts'].append(second)
        self.new_todo()
        todoist.sync(self.store, self.config, second, self.helpers)
        self.assertEqual(len(self.sent('item_add')), 1)
        self.sync()
        self.sync()
        todoist.sync(self.store, self.config, second, self.helpers)
        self.assertEqual(len(self.sent('item_add')), 2)
        self.assertEqual({link['account_id'] for link in self.links()}, {'todoist', 'todoist-2'})

    # ---------------------------------------------------------------- several task apps: Todoist and Google Tasks

    def other_app(self, sid, done=False, recurring=False):
        """A Google Tasks connection with Can do things on and The Machine's copy of the to-do there, read in."""
        other = {'service': 'google_tasks', 'id': 'g-tasks', 'actions': True, 'writes_since': '2026-01-01T00:00:00+00:00'}
        if other not in self.config['accounts']:
            self.config['accounts'].append(other)
        with self.store.connect() as db:
            if not task_sync.of_task(db, 'google_tasks', 'g-tasks', 'g1'):
                task_sync.link(db, 'google_tasks', 'g-tasks', 'g1', sid, 'machine')
        meta = {'done': done, 'recurring': recurring, 'project_id': 'L', 'machine': True}
        self.store.commit_page('g-tasks', {}, [{'account_id': 'g-tasks', 'source_id': task_sync.SOURCE + 'g1', 'kind': 'google_tasks.task',
                                                'occurred_at': NOW, 'title': 'Copy', 'body': '', 'metadata': meta, 'deleted': False, 'reviewed': True}])

    def pushes(self, service, account_id):
        with self.store.connect() as db:
            return [(link['external_id'], ask, mark.partition(':')[0]) for link, ask, mark in
                    task_sync.to_push(db, service, account_id, NOW, '2026-01-01T00:00:00+00:00')]

    def links(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT * FROM task_links')]

    def decisions(self, sid):
        with self.store.connect() as db:
            return [r[0] for r in db.execute('SELECT choice FROM decisions WHERE suggestion_id=? ORDER BY created_at,rowid', (sid,))]

    def test_a_to_do_copied_to_one_app_gets_a_copy_in_an_app_turned_on_later(self):
        sid = self.new_todo()
        self.sync()
        self.assertEqual(len(self.sent('item_add')), 1)
        other = {'service': 'google_tasks', 'id': 'g-tasks', 'actions': False}
        self.config['accounts'].append(other)
        with self.store.connect() as db:
            self.assertEqual(task_sync.to_copy(db, 'g-tasks', self.config['accounts']), [])
        other['actions'] = True
        with self.store.connect() as db:
            self.assertEqual(task_sync.to_copy(db, 'g-tasks', self.config['accounts']), [sid])
            self.assertEqual(task_sync.to_copy(db, 'todoist', self.config['accounts']), [])  # one each, once

    def test_ticked_off_in_one_app_closes_the_to_do_and_the_copy_in_the_other_once(self):
        sid = self.new_todo()
        self.sync()
        tid = next(iter(self.todos()))
        self.other_app(sid)
        self.api.change(tid, checked=True)
        self.sync()
        self.store.follow_tasks('todoist')
        self.assertEqual(self.card(sid)['status'], 'completed')
        self.assertEqual(self.pushes('google_tasks', 'g-tasks'), [('g1', 'close', 'close')])
        self.assertEqual(self.pushes('todoist', 'todoist'), [])  # never back to the app it came from
        with self.store.connect() as db:
            for link, _, mark in task_sync.to_push(db, 'google_tasks', 'g-tasks', NOW, '2026-01-01T00:00:00+00:00'):
                task_sync.mark(db, 'google_tasks', 'g-tasks', link['external_id'], mark)
        self.other_app(sid, done=True)  # its close read back
        self.assertEqual(self.store.follow_tasks('google_tasks')['closed'], 0)
        self.sync()
        self.assertEqual(self.store.follow_tasks('todoist'), dict.fromkeys(('closed', 'reopened', 'edited', 'unlinked', 'moved'), 0))
        self.assertEqual(self.decisions(sid), ['complete'])  # one decision: no echo, no loop
        self.assertEqual(self.pushes('google_tasks', 'g-tasks'), [])
        self.assertEqual(self.sent('item_close'), [])
        self.store.decide(sid, 'undo', '', 'u1', 'dashboard')
        self.assertEqual(self.pushes('google_tasks', 'g-tasks'), [('g1', 'reopen', 'open')])  # Undo reopens the other app's copy

    def test_done_here_closes_the_copy_in_every_app_and_undo_opens_them_all(self):
        sid = self.new_todo()
        self.sync()
        tid = next(iter(self.todos()))
        self.other_app(sid)
        self.store.decide(sid, 'complete', '', 'c1', 'dashboard')
        self.sync()
        self.assertEqual([c['args'] for c in self.sent('item_close')], [{'id': tid}])
        self.assertEqual(self.pushes('google_tasks', 'g-tasks'), [('g1', 'close', 'close')])
        self.store.decide(sid, 'undo', '', 'u1', 'dashboard')
        self.sync()
        self.assertEqual([c['args'] for c in self.sent('item_uncomplete')], [{'id': tid}])

    def test_the_owners_own_task_closes_on_a_done_in_another_app_and_a_repeating_one_never_twice(self):
        self.sync()
        self.app.task_sync_step()
        one, water = self.todos()['t1']['id'], self.todos()['t7']['id']
        self.other_app(one, done=True)  # ticked off in Google Tasks
        self.store.follow_tasks('google_tasks')
        self.assertEqual(self.card(one)['status'], 'completed')
        self.assertEqual(self.pushes('todoist', 'todoist'), [('t1', 'close', 'close')])
        self.api.change('t7', completed_count=1, due={'date': '2026-12-05T18:00:00', 'is_recurring': True})  # the repeating one, done in Todoist
        self.sync()
        self.store.follow_tasks('todoist')
        self.assertEqual(self.card(water)['status'], 'completed')
        with pinned('2026-12-06T09:00:00+00:00'):  # its Undo is over: still never closed again in Todoist, where it was done
            with self.store.connect() as db:
                self.assertNotIn('t7', [link['external_id'] for link, _, _ in task_sync.to_push(db, 'todoist', 'todoist', '2026-12-06T09:00:00+00:00', NOW)])

    def test_a_copy_deleted_in_one_app_closes_the_others_but_not_the_owners_own_task(self):
        self.sync()
        self.app.task_sync_step()
        one = self.todos()['t1']['id']
        self.other_app(one)
        self.store.commit_page('g-tasks', {}, [{'account_id': 'g-tasks', 'source_id': task_sync.SOURCE + 'g1', 'kind': 'google_tasks.task',
                                                'occurred_at': NOW, 'title': '', 'body': '', 'metadata': {}, 'deleted': True, 'reviewed': True}])
        self.store.follow_tasks('google_tasks')
        self.assertEqual(self.card(one)['status'], 'completed')
        self.assertEqual(self.pushes('todoist', 'todoist'), [])  # Not needed by a delete there is not the owner's Done

    def test_the_owners_own_task_is_closed_never_deleted_and_not_by_a_to_do_closing_by_itself(self):
        self.sync()
        self.app.task_sync_step()
        one, two = self.todos()['t1']['id'], self.todos()['t2']['id']
        self.store.decide(one, 'reject', '', 'r1', 'dashboard')
        with self.store.connect() as db:
            from machine.store.decisions import close_by_itself
            close_by_itself(db, dict(db.execute('SELECT * FROM suggestions WHERE id=?', (two,)).fetchone()), 'x1', '', 'expire', NOW, 24, lapsed=True)
        self.sync()
        self.assertEqual([c['args'] for c in self.api.sent], [{'id': 't1'}])
        self.assertEqual(self.sent('item_close')[0]['args'], {'id': 't1'})
        self.assertFalse(self.api.items['t2']['checked'])

    def test_a_copy_deleted_there_closes_its_to_do_as_not_needed_with_undo(self):
        sid = self.new_todo()
        self.sync()
        tid = next(iter(self.todos()))
        self.api.change(tid, is_deleted=True)
        self.sync()
        self.app.task_sync_step()
        card = self.card(sid)
        self.assertEqual(card['status'], 'completed')
        self.assertIsNotNone(card['expired_at'])  # Not needed
        self.assertGreater(card['undo_until'], NOW)
        with self.store.connect() as db:
            self.assertEqual([i['text'] for i in self.app.card_chat_service(db, sid)[0] if i['kind'] == 'event'], ['Deleted in Todoist'])
        self.assertIsNotNone(self.todos()[tid]['unlinked_at'])
        self.sync()
        self.assertEqual(len(self.sent('item_add')), 1)  # one copy per to-do, ever

    def test_with_can_do_things_off_nothing_is_written(self):
        self.account['actions'] = False
        self.new_todo()
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(self.api.sent, [])
        self.assertEqual(sorted(self.todos()), ['t1', 't2', 't7', 't9'])  # the owner's own tasks still come in, no copies

    def test_disconnect_forgets_the_sign_in(self):
        import onboarding
        config_path = self.dir / 'config.json'
        config_path.write_text(json.dumps(self.config))
        onboarding.disconnect(config_path, self.account['id'])
        self.assertFalse(self.cred.exists())
        self.assertNotIn('todoist', json.loads(config_path.read_text())['credentials'])

    # ------------------------------------------------------------------------------------ order and sections

    def section_items(self, project='p-made'):
        """{section name: [task ids by child_order]} of a project's open tasks, as Todoist shows them."""
        names = {s['id']: s['name'] for s in self.api.sections if not s['is_deleted']}
        out = {}
        for t in sorted(self.api.items.values(), key=lambda t: (t['child_order'], t['id'])):
            if t['project_id'] == project and not t['checked'] and not t['is_deleted']:
                out.setdefault(names.get(t['section_id']), []).append(t['id'])
        return out

    def three_todos(self):
        self.config['dashboard_host'] = 'machine.example.test'
        old, new, due = self.new_todo('Order printer ink'), self.new_todo('Call the plumber'), self.new_todo('Pay the invoice', due='2026-12-05')
        with self.store.connect() as db:
            for sid, at in ((old, '2026-12-01T09:00:00+00:00'), (new, '2026-12-03T09:00:00+00:00'), (due, '2026-11-20T09:00:00+00:00')):
                db.execute('UPDATE suggestions SET created_at=? WHERE id=?', (at, sid))
        self.sync()  # the copies go
        self.sync()  # read back: in their section, in order
        return old, new, due

    def test_copies_stand_in_sections_in_the_dashboards_order(self):
        old, new, due = self.three_todos()
        self.assertEqual([(c['args']['name'], c['args']['section_order']) for c in self.sent('section_add')], [('Needs you', 1)])
        # due by tomorrow first, then newest first: as For you lists them
        self.assertEqual(self.section_items(), {'Needs you': [self.copy_of(due), self.copy_of(new), self.copy_of(old)]})
        waiting, snoozed = self.copy_of(new), self.copy_of(old)
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',outcome=? WHERE id=?", (json.dumps({'state': 'waiting', 'until': asked_snooze_time('2026-12-09')}), new))
        self.store.decide(old, 'snooze', '', 'z1', 'dashboard', snooze_option='1w')
        self.sync()
        self.sync()
        self.assertEqual([c['args']['name'] for c in self.sent('section_add')], ['Needs you', 'Waiting', 'Later'])  # each made once, in order
        self.assertEqual(self.section_items(), {'Needs you': [self.copy_of(due)], 'Waiting': [waiting], 'Later': [snoozed]})
        self.assertEqual(self.api.items[waiting]['due']['date'], '2026-12-09')  # dated for when it is back
        self.assertEqual(self.api.items[waiting]['labels'], [])  # no waiting label: its section says it
        sent = len(self.api.sent)
        self.sync()
        self.sync()
        self.assertEqual(len(self.api.sent), sent)  # nothing changed: nothing goes

    def test_a_copy_the_owner_moved_stays_until_its_group_changes_and_sections_are_never_deleted(self):
        old, new, due = self.three_todos()
        mine = {'id': 'own1', 'name': 'Errands', 'project_id': 'p-made', 'section_order': 9, 'is_deleted': False, 'is_archived': False}
        self.api.sections.append(mine)
        self.api.change(self.copy_of(old), section_id='own1')
        self.sync()
        self.sync()
        self.assertEqual(self.api.items[self.copy_of(old)]['section_id'], 'own1')  # the owner's move stands
        self.store.decide(old, 'snooze', '', 'z1', 'dashboard', snooze_option='1w')
        self.sync()
        self.sync()
        self.assertEqual(self.section_items()['Later'], [self.copy_of(old)])  # its group changed: it goes in
        self.assertTrue(all(c['type'] in ('item_add', 'item_update', 'item_move', 'item_reorder', 'section_add', 'project_add') for c in self.api.sent))
        needs = next(s for s in self.api.sections if s['name'] == 'Needs you')
        for tid in self.section_items()['Needs you']:
            self.api.change(tid, section_id=None)
        needs['is_deleted'] = True  # the owner deleted it: made again, its copies back in
        self.api.new_sections.append(needs)
        self.sync()
        self.sync()
        self.assertEqual(len([s for s in self.api.sections if s['name'] == 'Needs you']), 2)
        self.assertEqual(self.section_items()['Needs you'], [self.copy_of(due), self.copy_of(new)])

    def test_an_owners_section_named_needs_you_is_used(self):
        self.api.projects.append(copy.deepcopy(PROJECTS[3]))
        self.api.sections.append({'id': 'own2', 'name': 'Needs you', 'project_id': 'p-machine', 'section_order': 1, 'is_deleted': False, 'is_archived': False})
        self.new_todo()
        self.sync()
        self.sync()
        self.assertEqual(self.sent('section_add'), [])
        sid = next(v['id'] for v in self.todos().values())
        self.assertEqual(self.section_items('p-machine')['Needs you'], [self.copy_of(sid)])

    def test_copies_from_before_get_one_link_and_lose_the_machines_labels_once(self):
        self.config['dashboard_host'] = 'machine.example.test'
        sid = self.new_todo()
        self.sync()
        tid = self.copy_of(sid)
        root = 'https://machine.example.test/'
        before = f'Due 2026-12-05\n[Open in The Machine]({root}#card={sid}) · [Chat]({root}#chat={sid})\nMy own note'
        self.api.change(tid, description=before, labels=['machine', 'waiting', 'errand'])  # as an older version left it
        self.sync()
        self.sync()
        [tidy] = [u for u in self.updates() if 'description' in u]
        self.assertEqual(tidy, {'id': tid, 'description': f'Due 2026-12-05\n[Open in The Machine]({root}#card={sid})\nMy own note', 'labels': ['errand']})
        self.assertEqual(self.api.reads, [tid])  # read whole first
        self.sync()
        self.sync()
        self.assertEqual(len(self.updates()), 1)  # once
        self.app.task_sync_step()
        self.assertEqual(self.app.task_sync_step(), 0)  # its link keeps it from coming in as the owner's own
        with self.store.connect() as db:  # also once its tie ended
            db.execute('UPDATE task_links SET unlinked_at=?', (NOW,))
        self.api.change(tid, content='Call the plumber again')
        self.sync()
        self.assertEqual(self.app.task_sync_step(), 0)

    def test_task_links_are_in_the_export_and_deletion_inventory(self):
        self.assertEqual(inventory.part_of('task_links'), 'todos')
        self.assertEqual(inventory.LINKS['task_links'], ('todo:suggestion_id', 'account:account_id'))


if __name__ == '__main__':
    unittest.main()
