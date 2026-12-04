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
import sources
import task_sync

NOW = '2026-12-04T09:00:00+00:00'
OWNER, OTHER = '2671355', '2671362'
SIGNIN = {'access_token': 'td_access_fixture', 'refresh_token': 'td_refresh_fixture', 'expires_at': 4102444800, 'scope': 'data:read_write'}
USER = {'id': OWNER, 'email': 'owner@example.com', 'full_name': 'Owner Example', 'inbox_project_id': 'p-inbox', 'tz_info': {'timezone': 'Europe/Brussels'}}
PROJECTS = [{'id': 'p-inbox', 'name': 'Inbox', 'inbox_project': True, 'shared': False, 'is_deleted': False, 'is_archived': False},
            {'id': 'p-home', 'name': 'Home', 'shared': False, 'is_deleted': False, 'is_archived': False},
            {'id': 'p-team', 'name': 'Offsite crew', 'shared': True, 'is_deleted': False, 'is_archived': False},
            {'id': 'p-machine', 'name': 'The Machine', 'shared': False, 'is_deleted': False, 'is_archived': False}]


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
    """The fake Sync API: what it holds, what changed since the last answer, and every request it got."""

    def __init__(self, test):
        self.test = test
        self.items, self.changed, self.calls, self.refreshes = tasks(), [], [], []
        self.token, self.fail, self.rotate, self.revoked, self.turn = 'Bearer td_access_fixture', None, True, False, 0

    def change(self, tid, **fields):
        self.items[tid] = {**self.items[tid], **fields}
        self.changed.append(tid)

    def respond(self, request, timeout):
        self.test.assertEqual(timeout, 30)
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
        if 'user' in wanted:
            answer['user'] = USER
        if 'projects' in wanted:
            answer['projects'] = PROJECTS if full else []
        if 'items' in wanted:
            answer['items'] = copy.deepcopy(found)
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
        self.assertEqual(self.api.calls[0], {'sync_token': '*', 'resource_types': json.dumps(['user', 'projects', 'items'])})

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

    def test_a_task_comes_in_in_its_connections_own_area(self):
        self.config['accounts'].insert(0, {'id': 'work-mail', 'service': 'gmail', 'boundary': 'work:example.test'})
        self.sync()
        self.app.task_sync_step()
        card = self.card(self.todos()['t2']['id'])
        self.assertEqual(json.loads(card['account_ids']), [self.account['id']])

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
        self.assertEqual(self.store.follow_tasks()['edited'], 2)
        card = self.card(sid)
        self.assertEqual((card['title'], card['due'], card['title_source']), ('Renew passport and ID card', '2026-12-08', 'user'))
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

    def test_task_links_are_in_the_export_and_deletion_inventory(self):
        self.assertEqual(inventory.part_of('task_links'), 'todos')
        self.assertEqual(inventory.LINKS['task_links'], ('todo:suggestion_id', 'account:account_id'))


if __name__ == '__main__':
    unittest.main()
