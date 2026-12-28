"""Google Tasks (connectors/google_tasks.py), faked end to end: its own token broker and the Google Tasks API, through the
real google_api call shapes. No live accounts."""
import copy
import json
import tempfile
import types
import unittest
import urllib.error
import urllib.parse
from pathlib import Path
from unittest.mock import Mock, patch

from machine.runs import activity_log
from machine.sources import google_api
from connectors import google_tasks
from machine.cards import asked_snooze_time
from machine.main import App, Store
import onboarding
from pinned import pinned
from machine.sources import reading as sources
from test_connectors import Response
from machine.todos import task_sync
from machine import todo_areas
from machine.store import facts

NOW = '2026-12-04T09:00:00+00:00'
EMAIL = 'owner@example.test'
API = '/tasks/v1'
GMAIL = {'id': 'gmail-1', 'service': 'gmail', 'email': EMAIL, 'transport': 'broker', 'boundary': 'personal:me'}


def task(tid, **fields):
    return {'id': tid, 'title': 'Renew the parking permit', 'status': 'needsAction', 'updated': '2026-08-01T10:00:00.000Z',
            'notes': 'Notes pasted from elsewhere', 'due': '2027-04-04T00:00:00.000Z', **fields}


class GoogleTasks(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = Store(Path(tmp.name) / 'store.sqlite', protect=True)
        self.account = dict(google_tasks.SETUP['account'], email=EMAIL)
        self.config = {'accounts': [self.account]}
        self.app = object.__new__(App)
        self.app.config, self.app.store = self.config, self.store
        self.store.accounts = self.config['accounts']
        self.helpers = types.SimpleNamespace(SourceError=sources.SourceError, credential=Mock(), now=lambda: NOW)
        self.lists = {'A': {'title': 'My Tasks', 'tasks': {}}, 'B': {'title': 'Errands', 'tasks': {}}}
        self.writes, self.reads, self.broker_calls = [], [], []
        self.seq, self.lose_create, self.fail_create, self.clock = 0, False, False, 0
        self.enterContext(pinned(NOW))
        self.enterContext(patch('urllib.request.urlopen', side_effect=self.respond))
        self.enterContext(patch('machine.sources.google_api._broker', side_effect=self.broker))
        self.enterContext(patch('machine.sources.google_api._tokens', {}))
        self.enterContext(patch('machine.sources.mail_grants.get', return_value=None))
        self.enterContext(patch.dict('os.environ', {'MESSAGE_SEAL_AUDIT': '1'}))

    def broker(self, config, credential, payload, timeout=20, provider='google'):
        self.broker_calls.append((provider, payload.get('scope')))
        return {'access_token': 'tasks-test-fixture', 'expires_in': 3600}

    def stamp(self):
        self.clock += 1
        return f'2026-12-04T09:00:{self.clock:02d}.000Z'

    def put(self, lid, item):
        """A task as Google keeps it: its update time moves on with each change."""
        self.lists[lid]['tasks'][item['id']] = {**item, 'updated': self.stamp()}

    def respond(self, request, timeout):
        self.assertEqual(request.get_header('Authorization'), 'Bearer tasks-test-fixture')
        url = urllib.parse.urlsplit(request.full_url)
        self.assertEqual(url.netloc, 'tasks.googleapis.com')
        path, query, method = url.path.removeprefix(API), dict(urllib.parse.parse_qsl(url.query)), request.get_method()
        if method in ('POST', 'PATCH'):
            body = json.loads(request.data.decode()) if request.data else dict(query)
            self.writes.append((method, path, body))
            self.seq += 1
            if path.endswith('/move'):  # Google's own move between lists (the same task, its id kept), or after `previous` in its list
                lid, tid, target = path.split('/')[2], path.split('/')[4], query.get('destinationTasklist', path.split('/')[2])
                if tid not in self.lists.get(lid, {}).get('tasks', {}):
                    raise urllib.error.HTTPError(request.full_url, 404, 'not found', {}, None)
                self.put(target, self.lists[lid]['tasks'].pop(tid))
                if 'destinationTasklist' not in query:
                    order = [k for k in self.lists[lid]['tasks'] if k != tid]
                    order.insert(order.index(query['previous']) + 1 if query.get('previous') else 0, tid)
                    self.lists[lid]['tasks'] = {k: self.lists[lid]['tasks'][k] for k in order}
                return Response(json.dumps(self.lists[target]['tasks'][tid]).encode())
            if path == '/users/@me/lists':
                lid = f'M-{self.seq}'
                self.lists[lid] = {'title': body['title'], 'tasks': {}}
                return Response(json.dumps({'id': lid, 'title': body['title']}).encode())
            lid = path.split('/')[2]
            if method == 'POST' and self.fail_create:
                raise urllib.error.HTTPError(request.full_url, 503, 'unavailable', {}, None)
            if method == 'POST':
                created = {'id': f'c-{self.seq}', 'status': 'needsAction', **body}
                self.put(lid, created)
                if self.lose_create:
                    self.lose_create = False
                    raise urllib.error.HTTPError(request.full_url, 503, 'lost answer', {}, None)
                return Response(json.dumps(self.lists[lid]['tasks'][created['id']]).encode())
            tid = path.split('/')[-1]
            if tid not in self.lists.get(lid, {}).get('tasks', {}):
                raise urllib.error.HTTPError(request.full_url, 404, 'not found', {}, None)
            current = self.lists[lid]['tasks'][tid]
            self.put(lid, {**current, **{k: v for k, v in body.items() if v is not None}}
                     if body.get('completed', 1) is not None else {k: v for k, v in {**current, **body}.items() if k != 'completed'})
            return Response(json.dumps(self.lists[lid]['tasks'][tid]).encode())
        self.reads.append((path, query))
        if path.count('/') == 4:  # one task, read fresh before a move: its notes whole
            lid, tid = path.split('/')[2], path.split('/')[4]
            if tid not in self.lists.get(lid, {}).get('tasks', {}):
                raise urllib.error.HTTPError(request.full_url, 404, 'not found', {}, None)
            return Response(json.dumps(self.lists[lid]['tasks'][tid]).encode())
        if path == '/users/@me/lists':
            items = [{'id': lid, 'title': info['title']} for lid, info in self.lists.items()]
        else:
            lid = path.split('/')[2]
            if self.lists[lid].get('vanished'):  # deleted after the round listed it
                raise urllib.error.HTTPError(request.full_url, 404, 'not found', {}, None)
            items = [t for t in self.lists[lid]['tasks'].values()
                     if (not t.get('deleted') or query.get('showDeleted') == 'true')
                     and (not query.get('updatedMin') or t['updated'] >= query['updatedMin'])]
        return Response(json.dumps({'items': items}).encode())

    def checked(self, config, account):
        """onboarding.check, with these helpers: the redacted error, or None."""
        try:
            return google_tasks.check(config, account, self.helpers)
        except sources.SourceError as error:
            return str(error)

    def sync(self, account=None):
        return google_tasks.sync(self.store, self.config, account or self.account, self.helpers)

    def links(self):
        with self.store.connect() as db:
            return {r['external_id']: dict(r) for r in db.execute(
                'SELECT * FROM task_links WHERE service=? AND account_id=?', ('google_tasks', self.account['id']))}

    def card(self, external_id):
        with self.store.connect() as db:
            return db.execute('SELECT s.* FROM task_links l JOIN suggestions s ON s.id=l.suggestion_id WHERE l.external_id=? '
                              'AND l.service=?', (external_id, 'google_tasks')).fetchone()

    def card_by_id(self, sid):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())

    def meta(self, key):
        with self.store.connect() as db:
            return json.loads(db.execute('SELECT metadata FROM events WHERE source_id=?', ('task:' + key,)).fetchone()[0])

    def writes_of(self, method, suffix=''):
        return [(path, body) for m, path, body in self.writes if m == method and path.endswith(suffix)]

    def list_moves(self):
        """Moves to another list (Google's own move), not those in order within one (arrange)."""
        return [(path, body) for path, body in self.writes_of('POST', '/move') if 'destinationTasklist' in body]

    def order_moves(self):
        return [(path.split('/')[4], body.get('previous')) for path, body in self.writes_of('POST', '/move') if 'destinationTasklist' not in body]

    def test_an_empty_row_never_becomes_a_to_do(self):
        # Google Tasks keeps the rows people leave empty in a list: each became a to-do called "Google Tasks task"
        self.put('A', task('blank', title='', notes=''))
        self.put('A', task('only-notes', title=''))
        self.put('A', task('real'))
        self.sync()
        self.app.task_sync_step()
        with self.store.connect() as db:
            self.assertEqual(sorted(r[0] for r in db.execute('SELECT title FROM suggestions')), ['Google Tasks task', 'Renew the parking permit'])

    def new_todo(self, text='Call the plumber about the leak', **extra):
        return self.store.owner_card(text, self.account['id'], **extra)['id']

    # ------------------------------------------------------------------------------------------------- snoozed and waiting

    def copy_there(self, key):
        """(list id, task id) of a copy there."""
        meta = self.meta(key)
        return meta['project_id'], meta['remote_id']

    def owner_moves(self, key, **fields):
        lid, tid = self.copy_there(key)
        self.put(lid, {**self.lists[lid]['tasks'][tid], **fields})

    def test_a_snoozed_or_waiting_to_do_keeps_its_copy_open_with_its_date_moved_until_it_is_back(self):
        sid = self.new_todo(due='2026-12-05')
        self.sync()
        [key] = list(self.links())
        lid, tid = self.copy_there(key)
        self.store.decide(sid, 'snooze', '', 'z1', 'dashboard', snooze_option='1w')
        self.sync()
        day = task_sync.landing(self.card_by_id(sid)['snoozed_until'])[0]
        self.assertEqual(self.writes_of('PATCH', tid), [(f'/lists/{lid}/tasks/{tid}', {'due': f'{day}T00:00:00.000Z', 'notes': f'Due 2026-12-05\ntm:{key}'})])
        self.sync()
        self.assertEqual(self.store.follow_tasks('google_tasks')['edited'], 0)  # its own move read back
        self.assertEqual(self.card_by_id(sid)['status'], 'snoozed')
        self.assertEqual(len(self.writes_of('PATCH', tid)), 1)
        self.store.decide(sid, 'accept', '', 'u1', 'dashboard')
        with self.store.connect() as db:  # waiting on others now
            db.execute("UPDATE suggestions SET status='prepared',outcome=? WHERE id=?",
                       (json.dumps({'state': 'waiting', 'until': asked_snooze_time('2026-12-09')}), sid))
        self.sync()
        self.assertEqual(self.writes_of('PATCH', tid)[1][1], {'due': '2026-12-09T00:00:00.000Z', 'notes': f'Due 2026-12-05\nWaiting on others\ntm:{key}'})
        self.assertEqual(self.lists[lid]['tasks'][tid]['status'], 'needsAction')
        with self.store.connect() as db:  # back in For you
            db.execute("UPDATE suggestions SET status='pending',outcome=NULL WHERE id=?", (sid,))
        self.sync()
        self.assertEqual(self.writes_of('PATCH', tid)[2][1], {'due': '2026-12-05T00:00:00.000Z', 'notes': f'tm:{key}'})
        self.sync()
        self.assertEqual(self.store.follow_tasks('google_tasks')['edited'], 0)
        self.assertEqual(self.card_by_id(sid)['due'], '2026-12-05')
        self.store.decide(sid, 'complete', '', 'c1', 'dashboard')  # only a real done closes it
        self.sync()
        self.assertEqual(self.writes_of('PATCH', tid)[3][1], {'status': 'completed'})

    def test_a_later_to_do_gets_a_dated_copy_and_one_that_looks_done_is_ticked_off_until_it_is_back(self):
        later = self.new_todo('Book the garage')
        self.store.decide(later, 'snooze', '', 'z1', 'dashboard', snooze_option='1w')
        self.sync()
        [key] = list(self.links())
        lid, tid = self.copy_there(key)
        self.sync()  # then dated for when it is back
        day = task_sync.landing(self.card_by_id(later)['snoozed_until'])[0]
        self.assertEqual(self.writes_of('PATCH', tid)[0][1]['due'], f'{day}T00:00:00.000Z')
        self.store.decide(later, 'accept', '', 'u1', 'dashboard')
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',outcome=? WHERE id=?", (json.dumps({'state': 'already_done'}), later))
        self.sync()
        self.assertEqual(self.writes_of('PATCH', tid)[-1][1], {'status': 'completed'})
        self.sync()
        self.assertEqual(self.store.follow_tasks('google_tasks')['closed'], 0)  # its own tick read back
        self.assertEqual(self.card_by_id(later)['status'], 'prepared')
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='pending',outcome=NULL WHERE id=?", (later,))
        self.sync()
        self.assertEqual(self.lists[lid]['tasks'][tid]['status'], 'needsAction')

    def test_a_new_title_here_goes_to_the_copy_unless_the_owner_changed_it_there_since(self):
        sid = self.new_todo('Call the plumber')
        self.sync()
        [key] = list(self.links())
        lid, tid = self.copy_there(key)
        self.sync()
        self.store.follow_tasks('google_tasks')
        self.store.rename_card(sid, 'Call the plumber about the leak', decision_id='r1')
        self.sync()
        self.assertEqual(self.writes_of('PATCH', tid), [(f'/lists/{lid}/tasks/{tid}', {'title': 'Call the plumber about the leak'})])
        self.sync()
        self.store.follow_tasks('google_tasks')
        self.sync()
        self.assertEqual(len(self.writes_of('PATCH', tid)), 1)  # read back: nothing goes again
        self.assertEqual(self.card_by_id(sid)['title'], 'Call the plumber about the leak')
        self.owner_moves(key, title='Call Mario about the leak')
        self.store.rename_card(sid, 'Fix the kitchen leak', decision_id='r2')
        self.sync()
        self.assertEqual(len(self.writes_of('PATCH', tid)), 1)  # the owner's edit there is newer: it wins
        self.store.follow_tasks('google_tasks')
        self.assertEqual(self.card_by_id(sid)['title'], 'Call Mario about the leak')

    def test_long_notes_are_read_whole_and_only_the_machines_lines_come_and_go(self):
        sid = self.new_todo(due='2026-12-05')
        self.sync()
        [key] = list(self.links())
        lid, tid = self.copy_there(key)
        notes = 'Waiting on others\n' + 'x' * (google_tasks.MAX_TEXT + 500) + f'\ntm:{key}\nmore after it  '
        self.owner_moves(key, notes=notes)  # the owner's, past what an event keeps, their own "Waiting" line on top
        self.sync()
        self.store.decide(sid, 'snooze', '', 'z1', 'dashboard', snooze_option='1w')
        self.sync()
        self.assertIn((f'/lists/{lid}/tasks/{tid}', {}), self.reads)  # read fresh, never from the clipped event
        self.assertEqual(self.lists[lid]['tasks'][tid]['notes'], 'Due 2026-12-05\n' + notes)
        self.store.decide(sid, 'accept', '', 'u1', 'dashboard')
        self.sync()
        self.assertEqual(self.lists[lid]['tasks'][tid]['notes'], notes)

    def test_a_copy_moved_to_a_later_day_in_google_tasks_snoozes_its_to_do(self):
        sid = self.new_todo(due='2026-12-05')
        self.sync()
        [key] = list(self.links())
        self.sync()
        self.store.follow_tasks('google_tasks')
        self.owner_moves(key, due='2026-12-10T00:00:00.000Z')
        self.sync()
        self.assertEqual(self.store.follow_tasks('google_tasks')['edited'], 1)
        card = self.card_by_id(sid)
        self.assertEqual((card['status'], card['snoozed_until'], card['due']), ('snoozed', asked_snooze_time('2026-12-10'), '2026-12-05'))
        self.sync()  # the due date goes in its notes; the day stays
        self.sync()
        self.assertEqual(self.store.follow_tasks('google_tasks')['edited'], 0)  # no loop
        self.owner_moves(key, due='2026-12-03T00:00:00.000Z')  # earlier: back
        self.sync()
        self.assertEqual(self.store.follow_tasks('google_tasks')['edited'], 1)
        self.store.wake_snoozed()
        self.assertEqual(self.card_by_id(sid)['status'], 'pending')

    def test_a_copy_completed_for_a_snooze_before_is_opened_once_with_its_new_date(self):
        sid = self.new_todo()
        self.sync()
        [key] = list(self.links())
        lid, tid = self.copy_there(key)
        self.owner_moves(key, status='completed', completed='2026-12-03T09:00:00.000Z')
        self.sync()
        with self.store.connect() as db:  # as an older version left it
            task_sync.mark(db, 'google_tasks', self.account['id'], key, 'away:2026-12-03T09:00:00+00:00', at='2026-12-03T09:00:00+00:00')
        self.store.decide(sid, 'snooze', '', 'z1', 'dashboard', snooze_option='3d')
        self.sync()
        self.assertEqual(self.lists[lid]['tasks'][tid]['status'], 'needsAction')
        self.sync()
        self.assertEqual(self.store.follow_tasks('google_tasks')['closed'], 0)
        self.assertEqual(len(self.writes_of('PATCH', tid)), 1)  # once
        self.assertEqual(self.card_by_id(sid)['status'], 'snoozed')

    # ------------------------------------------------------------------------------------------------- coming in

    def test_import_brings_in_every_open_task_once_with_its_own_signin_only(self):
        for i in range(task_sync.ADOPT_MAX + 2):
            self.put('A', task(f't-{i}'))
        self.put('B', task('old-done', status='completed', completed='2026-01-01T10:00:00.000Z'))
        self.put('B', task('recent-done', status='completed', completed='2026-12-01T10:00:00.000Z'))
        self.assertFalse(self.sync()['more'])
        self.assertEqual({p for p, _ in self.broker_calls}, {'google_tasks'})  # never Gmail's sign-in
        self.assertEqual({s for _, s in self.broker_calls}, {google_tasks.SCOPE})
        self.app.task_sync_step()
        self.app.task_sync_step()
        self.assertEqual(len([k for k, link in self.links().items() if link['origin'] == 'owner']), task_sync.ADOPT_MAX + 2)
        self.assertIsNone(self.card('recent-done'))  # context only
        with self.store.connect() as db:
            self.assertIsNone(db.execute("SELECT 1 FROM events WHERE source_id='task:old-done'").fetchone())
        self.sync()
        self.assertEqual(self.store.checkpoint(self.account['id'])['google_tasks_import']['count'], task_sync.ADOPT_MAX + 2)
        with self.store.connect() as db:
            lines = [line['what'] for line in activity_log.page(db, self.config, 'connections')['items']]
        self.assertIn(f'Brought in {task_sync.ADOPT_MAX + 2} to-dos from Google Tasks', lines)
        # the next read asks only for what changed since, deletions too
        path, query = self.reads[-1]
        self.assertEqual((query['showDeleted'], query['updatedMin'] > '2026-12-04T09:00'), ('true', True))

    def test_done_there_closes_here_and_a_deleted_owner_task_ends_its_tie(self):
        self.put('A', task('t1'))
        self.put('A', task('t2'))
        self.sync()
        self.app.task_sync_step()
        self.put('A', {**self.lists['A']['tasks']['t1'], 'status': 'completed', 'completed': '2026-12-04T08:59:00.000Z'})
        self.put('A', {**self.lists['A']['tasks']['t2'], 'deleted': True})
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(self.card('t1')['status'], 'completed')
        self.assertIsNotNone(self.links()['t2']['unlinked_at'])
        self.assertEqual(self.card('t2')['status'], 'pending')  # the owner's to-do stays

    def test_a_gmail_task_joins_an_open_todo_on_its_thread_and_only_on_the_same_address(self):
        self.config['accounts'].insert(0, GMAIL)
        self.store.commit_page('gmail-1', None, [{'account_id': 'gmail-1', 'kind': 'gmail.message', 'source_id': '18c2f0a1b2c3d4e5',
                                                  'title': 'Lease', 'body': 'Please sign the lease', 'occurred_at': NOW,
                                                  'metadata': {'thread_id': '18c2f0a1b2c3d4e5'}, 'deleted': False}])
        with self.store.connect() as db:
            eid = db.execute("SELECT id FROM events WHERE source_id='18c2f0a1b2c3d4e5'").fetchone()[0]
        sid = self.store.owner_card('Sign the lease', 'gmail-1', attach=[eid])['id']
        link = {'type': 'email', 'description': 'Lease', 'link': 'https://mail.google.com/mail/#all/18c2f0a1b2c3d4e5'}
        self.put('A', task('mail-task', title='Sign the lease', links=[link]))
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(self.card('mail-task')['id'], sid)  # joined, no second to-do
        self.assertEqual(self.meta('mail-task')['mail_thread'], {'account': 'gmail-1', 'thread': '18c2f0a1b2c3d4e5',
                                                                 'message': '18c2f0a1b2c3d4e5'})
        other = {**link, 'link': 'https://mail.google.com/mail/#all/18c2f0a1b2c3d4e6'}
        self.config['accounts'][0] = {**GMAIL, 'email': 'someone-else@example.test'}
        self.put('A', task('other-task', title='Another mail', links=[other]))
        self.sync()
        self.assertNotIn('mail_thread', self.meta('other-task'))  # another address's mailbox is never tied
        self.assertEqual(self.meta('other-task')['source_url'], other['link'])

    def test_a_personal_list_task_never_joins_a_work_todo_on_its_thread(self):
        work = {'id': 'work-mail', 'service': 'gmail', 'email': 'me@example.org', 'boundary': 'work:Example'}
        self.config['accounts'][:0] = [GMAIL, work]
        self.store.commit_page('gmail-1', None, [{'account_id': 'gmail-1', 'kind': 'gmail.message', 'source_id': '18c2f0a1b2c3d4e5',
                                                  'title': 'Lease', 'body': 'Please sign the lease', 'occurred_at': NOW,
                                                  'metadata': {'thread_id': '18c2f0a1b2c3d4e5'}, 'deleted': False}])
        with self.store.connect() as db:
            eid = db.execute("SELECT id FROM events WHERE source_id='18c2f0a1b2c3d4e5'").fetchone()[0]
        sid = self.store.owner_card('Sign the office lease', 'gmail-1', attach=[eid])['id']
        self.store.move_card(sid, 'work:Example', decision_id='move-1')  # the owner moved it to Work
        self.sync()
        self.lists['P'] = {'title': task_sync.PLACES['personal'], 'tasks': {}}
        self.store.commit_page(self.account['id'], {**self.store.checkpoint(self.account['id']), 'personal_list_id': 'P'}, [])
        link = {'type': 'email', 'description': 'Lease', 'link': 'https://mail.google.com/mail/#all/18c2f0a1b2c3d4e5'}
        self.put('P', task('mail-task', title='Sign the lease', links=[link]))  # in The Machine's Personal list
        self.sync()
        self.app.task_sync_step()
        mine = self.card('mail-task')
        self.assertNotEqual(mine['id'], sid)  # a to-do of its own
        self.assertEqual(facts.suggestion_scope(mine['account_ids'], self.config['accounts'], mine['area']), 'personal')
        self.assertEqual(self.card_by_id(sid)['account_ids'], json.dumps(['work-mail']))  # the Work one keeps its evidence

    # ------------------------------------------------------------------------------------------------- going out

    def test_a_new_todo_makes_the_machine_list_once_with_a_link_and_no_message_text(self):
        self.config['dashboard_host'] = 'machine.example.test'
        sid = self.new_todo(due='2026-12-05')
        self.sync()
        self.assertEqual(self.writes_of('POST', '/users/@me/lists'), [('/users/@me/lists', {'title': task_sync.PLACES['personal']})])
        [(path, body)] = self.writes_of('POST', '/tasks')
        [key] = list(self.links())
        self.assertEqual(path, '/lists/M-1/tasks')
        self.assertEqual(body, {'title': 'Call the plumber about the leak', 'due': '2026-12-05T00:00:00.000Z',
                                'notes': f'Open in The Machine: https://machine.example.test/#card={sid}'})
        self.assertEqual(key, self.meta(key)['remote_id'])
        self.assertTrue(self.meta(key)['machine'])
        self.sync()
        self.app.task_sync_step()  # never brought back in as the owner's
        self.assertEqual(len(self.writes_of('POST', '/users/@me/lists')), 1)
        self.assertEqual(len(self.writes_of('POST', '/tasks')), 1)
        self.assertEqual(len(self.links()), 1)
        del self.lists['M-1']  # the owner deleted the list: made again for the next copy
        self.new_todo('Second one')
        self.sync()
        self.assertEqual(len(self.writes_of('POST', '/users/@me/lists')), 2)

    def test_a_task_the_owner_puts_in_the_machines_list_takes_its_side_and_a_copy_stays_a_copy(self):
        work = {'id': 'work-mail', 'service': 'gmail', 'email': 'me@example.test', 'boundary': 'work:Example'}
        self.config['accounts'][:0] = [GMAIL, work]
        self.account['boundary'] = 'work:Example'  # set to Work before: it chooses nothing now
        sid = self.store.owner_card('Book the dentist', 'gmail-1')['id']  # a Personal one: its copy goes to the Personal list
        self.sync()
        [key] = list(self.links())
        self.put('M-1', task('mine', title='Pick up the kids at five'))  # the owner's own, in The Machine's Personal list
        self.lists['W'] = {'title': task_sync.PLACES['work'], 'tasks': {}}
        self.store.commit_page(self.account['id'], {**self.store.checkpoint(self.account['id']), 'machine_list_id': 'W'}, [])
        self.put('W', task('theirs', title='Pick up the kids at five'))  # the same words, in the Work list: Work
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(self.meta('mine')['side'], 'personal')
        self.assertEqual(json.loads(self.card('mine')['account_ids']), ['gmail-1'])
        self.assertEqual(json.loads(self.card('theirs')['account_ids']), ['work-mail'])
        self.assertTrue(self.meta(key)['machine'])  # its own copy, read back: never an owner task, and its to-do stays put
        self.assertEqual(self.card(key)['id'], sid)
        self.assertEqual(self.card_by_id(sid)['account_ids'], json.dumps(['gmail-1']))

    def test_the_personal_list_stays_personal_with_only_work_connections_and_the_review_never_reads_the_app_as_an_area(self):
        work = {'id': 'work-mail', 'service': 'gmail', 'email': 'me@example.test', 'boundary': 'work:Example'}
        self.config['accounts'][:0] = [work]
        self.account['boundary'] = 'work:Example'  # its old setting
        self.sync()
        self.lists['P'] = {'title': task_sync.PLACES['personal'], 'tasks': {}}
        self.store.commit_page(self.account['id'], {**self.store.checkpoint(self.account['id']), 'personal_list_id': 'P'}, [])
        self.put('P', task('mine', title='Renew the passport'))  # The Machine's Personal list
        self.sync()
        self.app.task_sync_step()
        mine = self.card('mine')
        self.assertEqual(mine['area'], todo_areas.PERSONAL)
        self.assertEqual(facts.suggestion_scope(mine['account_ids'], self.config['accounts'], mine['area']), 'personal')
        self.config['accounts'].insert(0, GMAIL)
        self.put('A', task('loose', title='Look into it'))  # nothing says where: waits to be placed
        self.sync()
        self.app.task_sync_step()
        loose = self.card('loose')
        self.assertIsNone(loose['area'])
        self.assertNotIn(self.account['id'], json.loads(loose['account_ids']))
        # the review links nothing else: the task's own event places nothing
        with self.store.connect() as db:
            card = dict(db.execute('SELECT * FROM suggestions WHERE id=?', (loose['id'],)).fetchone())
            ids = json.loads(card['event_ids'])
            evidence = [dict(r) for r in db.execute(f"SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE id IN ({','.join('?' * len(ids))})", ids)]
            self.store.fill_owner_card(db, card, 'Look into it', '', ids, [*json.loads(card['account_ids']), self.account['id']], evidence, None, False, None, ids)
        after = self.card('loose')
        self.assertIsNone(after['area'])
        self.assertNotIn(self.account['id'], json.loads(after['account_ids']))

    def test_a_renamed_machine_list_is_still_its_own_and_never_renamed_back(self):
        self.new_todo('First one')
        self.sync()
        self.lists['M-1']['title'] = 'Errands from the assistant'
        self.lists['X'] = {'title': task_sync.PLACES['personal'], 'tasks': {}}  # the owner's own list that has its name now
        self.new_todo('Second one')
        self.sync()
        self.assertEqual(len(self.writes_of('POST', '/users/@me/lists')), 1)  # no new list
        self.assertEqual([p for p, _ in self.writes_of('POST', '/tasks')], ['/lists/M-1/tasks', '/lists/M-1/tasks'])
        self.assertEqual([p for m, p, _ in self.writes if '/tasks/' not in p and m == 'PATCH'], [])  # never renamed back
        self.assertEqual(self.lists['M-1']['title'], 'Errands from the assistant')

    def test_a_lost_create_answer_settles_on_the_next_read_and_makes_one_task(self):
        self.new_todo()
        self.lose_create = True
        with self.assertRaises(sources.SourceError):
            self.sync()
        [pending_key] = list(self.links())
        self.assertTrue(pending_key.startswith(task_sync.NEW))
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(len(self.writes_of('POST', '/tasks')), 1)
        self.assertEqual(list(self.links()), [pending_key[len(task_sync.NEW):]])

    def test_a_lost_create_answer_with_only_the_link_settles_to_the_provider_id(self):
        self.config['dashboard_host'] = 'machine.example.test'
        sid = self.new_todo()
        self.lose_create = True
        with self.assertRaises(sources.SourceError):
            self.sync()
        self.sync()
        self.app.task_sync_step()
        [tid] = self.lists['M-1']['tasks']
        self.assertEqual(self.lists['M-1']['tasks'][tid]['notes'], f'Open in The Machine: https://machine.example.test/#card={sid}')
        self.assertEqual(list(self.links()), [tid])
        self.assertEqual(self.app.task_page('google_tasks', [tid]), {tid: {'card': sid}})
        self.assertEqual(len(self.writes_of('POST', '/tasks')), 1)

    def test_old_notes_are_cleaned_once_and_the_remainder_keeps_its_spacing(self):
        sid = self.new_todo()
        self.sync()  # a legacy copy with a marker and no dashboard link
        [key] = self.links()
        [tid] = self.lists['M-1']['tasks']
        other = 'tm:34028cdf-cf31-4ba5-8278-fdb9aa860510'
        owner = f'  Owner text  \r\n{other}\r\n\r\n Another line  '
        self.lists['M-1']['tasks'][tid]['notes'] = f'tm:{key}\r\n{owner}'
        self.config['dashboard_host'] = 'machine.example.test'
        self.sync()
        clean = f'Open in The Machine: https://machine.example.test/#card={sid}\r\n{owner}'
        self.assertEqual(self.lists['M-1']['tasks'][tid]['notes'], clean)
        self.sync()
        self.assertEqual(self.writes_of('PATCH', tid), [(f'/lists/M-1/tasks/{tid}', {'notes': clean})])
        self.assertEqual(self.app.task_page('google_tasks', [tid]), {tid: {'card': sid}})

    def test_done_not_needed_and_undo_sync_both_ways_without_deleting(self):
        sid = self.new_todo('Send the signed lease')
        self.sync()
        [key] = list(self.links())
        remote = self.meta(key)['remote_id']
        self.store.decide(sid, 'complete', '', 'c1', 'dashboard')
        self.sync()
        self.assertEqual(self.writes_of('PATCH'), [(f'/lists/M-1/tasks/{remote}', {'status': 'completed'})])
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(self.card_by_id(sid)['status'], 'completed')
        self.store.decide(sid, 'undo', '', 'u1', 'dashboard')
        self.sync()
        self.assertEqual(self.writes_of('PATCH')[-1], (f'/lists/M-1/tasks/{remote}', {'status': 'needsAction', 'completed': None}))
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(self.card_by_id(sid)['status'], 'pending')
        self.store.decide(sid, 'reject', '', 'r1', 'dashboard')
        self.sync()
        self.assertEqual(self.writes_of('PATCH')[-1][1], {'status': 'completed'})
        self.assertEqual([m for m, _, _ in self.writes if m == 'DELETE'], [])

    def test_a_copy_moved_to_another_list_keeps_its_tie_and_a_deleted_copy_closes_as_not_needed(self):
        sid = self.new_todo('Renew passport')
        self.sync()
        [key] = list(self.links())
        copied = self.lists['M-1']['tasks'][self.meta(key)['remote_id']]
        self.put('M-1', {**copied, 'deleted': True})  # moved: gone from its list, a new task with the same notes elsewhere
        self.put('B', {**copied, 'id': 'moved-1'})
        self.sync()
        self.app.task_sync_step()
        self.assertEqual((self.meta(key)['project_id'], self.meta(key)['remote_id']), ('B', 'moved-1'))
        self.assertEqual(self.card_by_id(sid)['status'], 'pending')
        self.put('B', {**self.lists['B']['tasks']['moved-1'], 'deleted': True})
        self.sync()
        self.app.task_sync_step()
        card = self.card_by_id(sid)
        self.assertEqual(card['status'], 'completed')
        self.assertIsNotNone(card['expired_at'])  # Not needed, with Undo
        self.assertIsNotNone(self.links()[key]['unlinked_at'])

    def test_a_copy_still_queued_goes_to_the_list_of_its_todos_area_now(self):
        sid = self.new_todo('Book the venue')
        self.fail_create = True
        with self.assertRaises(sources.SourceError):
            self.sync()
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET area=? WHERE id=?', ('work:example', sid))
        self.fail_create, self.writes = False, []
        self.sync()
        [(lid, info)] = [(lid, info) for lid, info in self.lists.items() if info['title'] == task_sync.PLACES['work']]
        self.assertEqual([p for p, _ in self.writes_of('POST', '/tasks')], [f'/lists/{lid}/tasks'])
        self.assertEqual(len(info['tasks']), 1)

    def test_copies_stand_in_the_dashboards_order_with_waiting_and_snoozed_ones_below(self):
        old, new, due = self.new_todo('Order printer ink'), self.new_todo('Call the plumber'), self.new_todo('Pay the invoice', due='2026-12-05')
        with self.store.connect() as db:
            for sid, at in ((old, '2026-12-01T09:00:00+00:00'), (new, '2026-12-03T09:00:00+00:00'), (due, '2026-11-20T09:00:00+00:00')):
                db.execute('UPDATE suggestions SET created_at=? WHERE id=?', (at, sid))
        self.sync()
        remote = {sid: self.meta(k)['remote_id'] for k, v in self.links().items() for sid in [v['suggestion_id']]}
        shown = lambda: [t for t in self.lists['M-1']['tasks'] if t in remote.values()]  # noqa: E731
        self.assertEqual(shown(), [remote[due], remote[new], remote[old]])  # due by tomorrow first, then newest first
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',outcome=? WHERE id=?", (json.dumps({'state': 'waiting', 'until': asked_snooze_time('2026-12-09')}), due))
        self.store.decide(new, 'snooze', '', 'z1', 'dashboard', snooze_option='3d')
        self.sync()
        self.assertEqual(shown(), [remote[old], remote[due], remote[new]])  # Needs you, then Waiting, then Later
        self.assertEqual(self.lists['M-1']['tasks'][remote[due]]['due'], '2026-12-09T00:00:00.000Z')  # dated for when it is back
        moves = len(self.order_moves())
        self.sync()
        self.sync()
        self.assertEqual(len(self.order_moves()), moves)  # nothing changed: nothing moves
        tasks = self.lists['M-1']['tasks']  # the owner drags one to the top: it stays until the order here changes
        self.lists['M-1']['tasks'] = {remote[new]: tasks[remote[new]], **{k: v for k, v in tasks.items() if k != remote[new]}}
        self.sync()
        self.assertEqual(len(self.order_moves()), moves)
        self.assertEqual(self.list_moves(), [])

    def test_a_copy_whose_todo_turns_out_to_be_work_moves_to_the_work_list_with_googles_move(self):
        sid = self.new_todo('Send the quarterly report')
        self.sync()
        [key] = list(self.links())
        remote = self.meta(key)['remote_id']
        self.lists['M-1']['tasks'][remote]['notes'] += '\nthe owner added this'
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET area=? WHERE id=?', ('work:example', sid))
        self.sync()
        [(lid, info)] = [(lid, info) for lid, info in self.lists.items() if info['title'] == task_sync.PLACES['work']]
        self.assertEqual(self.list_moves(), [(f'/lists/M-1/tasks/{remote}/move', {'destinationTasklist': lid})])
        self.assertEqual(self.lists['M-1']['tasks'], {})
        self.assertIn('the owner added this', info['tasks'][remote]['notes'])  # the same task, never made again
        self.assertEqual(self.meta(key)['project_id'], lid)
        self.sync()
        self.app.task_sync_step()
        self.assertEqual(len(self.list_moves()), 1)
        self.assertEqual(len(self.writes_of('POST', '/tasks')), 1)
        self.assertIsNone(self.links()[key]['unlinked_at'])
        self.assertEqual(self.card_by_id(sid)['status'], 'pending')

    def test_a_patch_that_misses_a_moved_copy_is_sent_again_after_the_next_read(self):
        sid = self.new_todo('Pay the invoice')
        self.sync()
        [key] = list(self.links())
        copied = self.lists['M-1']['tasks'].pop(self.meta(key)['remote_id'])  # moved after the read
        self.put('B', {**copied, 'id': 'moved-2'})
        self.store.decide(sid, 'complete', '', 'c1', 'dashboard')
        self.sync()
        self.assertEqual(self.writes_of('PATCH', '/lists/B/tasks/moved-2'), [('/lists/B/tasks/moved-2', {'status': 'completed'})])

    def test_a_list_deleted_during_a_round_ends_its_ties_and_the_round_goes_on(self):
        self.put('B', task('t1'))
        self.put('A', task('t2'))
        self.sync()
        self.app.task_sync_step()
        self.lists['B']['vanished'] = True
        self.put('A', task('t3'))
        self.assertFalse(self.sync()['more'])
        self.app.task_sync_step()
        self.assertIsNotNone(self.links()['t1']['unlinked_at'])
        self.assertIsNone(self.links()['t2']['unlinked_at'])
        self.assertIn('t3', self.links())

    def test_another_google_account_under_the_same_id_starts_over(self):
        self.put('A', task('t1'))
        self.new_todo('Old account copy')
        self.sync()
        self.app.task_sync_step()
        before = {k: self.card(k)['status'] for k in self.links()}
        self.account['email'] = 'other@example.test'
        self.lists = {'C': {'title': 'Other tasks', 'tasks': {}}}
        self.writes = []
        self.sync()
        self.app.task_sync_step()
        self.assertTrue(all(link['unlinked_at'] for link in self.links().values()))
        self.assertEqual({k: self.card(k)['status'] for k in before}, before)  # nothing closed here
        self.assertEqual(self.writes_of('PATCH'), [])

    def test_can_do_things_off_writes_nothing(self):
        self.put('A', task('t1'))
        self.account['actions'] = False
        self.new_todo('Stays here')
        self.sync()
        self.app.task_sync_step()
        self.store.decide(self.card('t1')['id'], 'complete', '', 'c1', 'dashboard')
        self.sync()
        self.assertEqual(self.writes, [])

    # ------------------------------------------------------------------------------------------- its own consent

    def test_the_tasks_scope_is_asked_only_by_google_tasks(self):
        root = Path(__file__).resolve().parent.parent
        found = sorted(str(p.relative_to(root)) for p in root.rglob('*.py') if 'tests' not in p.parts
                       and 'node_modules' not in p.parts and 'googleapis.com/auth/tasks' in p.read_text(encoding='utf-8', errors='ignore'))
        self.assertEqual(found, ['connectors/google_tasks.py'])

    def test_hosted_add_waits_for_its_own_broker(self):
        offered = {s['service'] for s in onboarding.catalog({'manage_url': 'https://cp.example/account'})}
        self.assertNotIn('google_tasks', offered)
        offered = {s['service'] for s in onboarding.catalog({'manage_url': 'https://cp.example/account',
                                                              'google_tasks_broker': {'url': 'https://cp.example/api/google-tasks/token'}})}
        self.assertIn('google_tasks', offered)

    def test_paired_setup_declined_keeps_nothing_and_removal_forgets_only_its_signin(self):
        config = {'accounts': [copy.deepcopy(GMAIL)], 'credentials': {'fleet': '/not-used'},
                  'google_broker': {'url': 'https://example.test/network/google-token'}}
        before = copy.deepcopy(config['accounts'])
        args = {'source': 'google_tasks', 'grant': {'provider': 'google_tasks', 'email': EMAIL, 'refresh_token': 'fixture-refresh',
                                                     'scopes': ['openid', 'email']}}
        declined = google_api.BrokerError('google_scope_not_granted', 403)
        with patch('onboarding.load', return_value=config), patch('machine.fleet.core.settings', return_value={'url': 'https://example.test/network'}), \
                patch('machine.sources.mail_grants.put') as put, patch('machine.sources.mail_grants.forget') as forget, patch('onboarding.save'), \
                patch('onboarding.check', side_effect=self.checked):
            with patch('machine.sources.google_api._broker', side_effect=declined), self.assertRaises(onboarding.SetupError):
                onboarding.connect_delivered('fixture.json', args)
            self.assertEqual(config['accounts'], before)  # Gmail untouched, nothing added
            forget.assert_called_once_with(config, 'google_tasks', EMAIL, revoke=False)
            self.assertEqual({c.args[1] for c in put.call_args_list}, {'google_tasks'})
            self.assertTrue(onboarding.connect_delivered('fixture.json', args)['ok'])
        self.assertEqual(config['google_tasks_broker'], {'url': 'https://example.test/network/google_tasks-token'})
        self.assertEqual(config['google_broker'], {'url': 'https://example.test/network/google-token'})
        added = next(a for a in config['accounts'] if a['service'] == 'google_tasks')
        self.assertEqual((added['email'], added['boundary']), (EMAIL, 'personal:me'))
        self.app.config, self.app.fleet = config, Mock()
        with patch('machine.sources.mail_grants.forget', return_value=True) as forget:
            self.app.forget_device_grant(added)
        forget.assert_called_once_with(config, 'google_tasks', EMAIL)
        self.app.fleet.relay.call.assert_called_once_with('POST', '/grant-forget', {'provider': 'google_tasks', 'email': EMAIL}, timeout=30)


if __name__ == '__main__':
    unittest.main()
