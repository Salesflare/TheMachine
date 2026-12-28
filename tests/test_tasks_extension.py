"""The Tasks browser extension (extension/tasks/) and its endpoint (POST /api/tasks/extension, machine/web/handler.py
task_companion): only an extension's request over the owner's sign-in gets the key, and only the key looks up or
hands over; a task tied to a to-do answers that to-do, an open task of the owner's own answers Hand to The Machine,
and nothing else answers at all; Hand to The Machine makes one to-do as a task that surfaces would, once. The
extension's own tests pass, its manifest asks for no more than extension/tasks/STORE.md says, and its zip holds only
what it runs. Made-up tasks, ids and Machines only; Todoist is faked as in test_connector_todoist."""
import base64
import email.message
import io
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import types
import unittest
import zipfile

import test_connector_todoist
from machine.owner_error import OwnerError
from machine.store import proposals
from machine.web.handler import make_handler
from machine.web.serving import tasks_key
from machine.todos import task_sync

ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / 'extension' / 'tasks'
OWNER = 'owner@example.com'
EXTENSION = 'chrome-extension://abcdefghijklmnopabcdefghijklmnop'


class Lookup(unittest.TestCase):
    setUp, sync, todos = test_connector_todoist.TodoistTests.setUp, test_connector_todoist.TodoistTests.sync, test_connector_todoist.TodoistTests.todos

    def look(self, *ids, service='todoist'):
        return self.app.task_page(service, list(ids))

    def test_a_tied_task_answers_its_to_do_and_an_own_open_one_hand_over_and_nothing_else_answers(self):
        self.sync()
        self.app.task_sync_step()
        made = self.todos()
        found = self.look('t1', 't3', 't4', 't5', 't6', 'nope')
        # t1 due today: its to-do; t3 backlog: the owner's own, no to-do yet. t4 (a shared project), t5 (someone else's),
        # t6 (The Machine's own) and an unknown id never came in as the owner's: no answer
        self.assertEqual(found, {'t1': {'card': made['t1']['id']}, 't3': {'hand': True}})
        self.assertEqual(self.look('t1', service='ms_todo'), {})  # another app's tasks: none of these
        self.api.change('t8', project_id='p-team')  # moved to a shared project: no longer the owner's to hand over
        self.sync()
        self.assertEqual(self.look('t8'), {})
        self.api.change('t3', checked=True)  # done there: no hand over
        self.sync()
        self.assertEqual(self.look('t3'), {})
        with self.store.connect() as db:  # a tie that ended (the to-do went): never a second to-do
            task_sync.unlink(db, 'todoist', 'todoist', 't1')
        self.assertEqual(self.look('t1'), {})

    def test_hand_to_the_machine_makes_one_to_do_as_a_task_that_surfaces_would(self):
        self.sync()
        first = self.app.task_page('todoist', ['t3'], hand=True)
        sid = first['t3']['card']
        made = self.todos()['t3']
        self.assertEqual((made['id'], made['title'], made['origin'], made['status']), (sid, 'Learn Italian', 'owner', 'pending'))
        self.assertEqual(self.app.task_page('todoist', ['t3'], hand=True), first)  # again: the same to-do
        self.assertEqual(self.app.task_sync_step(), 4)  # the sync's own pass: t1, t2, t7 and t9, and t3 stays the one to-do
        self.assertEqual(self.todos()['t3']['id'], sid)
        with self.assertRaises(OwnerError):
            self.app.task_page('todoist', ['t4'], hand=True)  # a shared project's task: not the owner's to hand over
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM deliveries WHERE suggestion_id=? AND status!='not_sent'", (sid,)).fetchone()[0], 0)

    def test_an_app_whose_page_shows_another_id_finds_the_task_by_it(self):
        account = {'id': 'ms-todo', 'service': 'ms_todo', 'boundary': 'personal'}
        self.config['accounts'].append(account)
        meta = {'provider': 'ms_todo', 'task_id': 'key-1', 'remote_id': 'AAMkMOVED==', 'project_id': 'l1', 'from_me': True, 'done': False,
                'source_url': 'https://to-do.office.com/tasks'}
        event = {'account_id': 'ms-todo', 'source_id': task_sync.SOURCE + 'key-1', 'kind': 'ms_todo.task', 'occurred_at': '2026-12-04T08:00:00+00:00',
                 'title': 'Order new business cards', 'body': '', 'metadata': meta, 'deleted': False, 'reviewed': True}
        self.store.commit_page('ms-todo', {}, [event])
        self.assertEqual(self.look('AAMkMOVED==', 'key-1', service='ms_todo'), {'AAMkMOVED==': {'hand': True}, 'key-1': {'hand': True}})
        # Google Tasks: its page shows the web id of the task's webViewLink (connectors/google_tasks.py source_url)
        self.config['accounts'].append({'id': 'g-tasks', 'service': 'google_tasks', 'boundary': 'personal'})
        meta = {'provider': 'google_tasks', 'task_id': 'MTIzNDU', 'remote_id': 'MTIzNDU', 'project_id': 'l1', 'from_me': True, 'done': False,
                'source_url': 'https://tasks.google.com/task/1aBcD2eFgH3iJkLn?sa=6'}
        self.store.commit_page('g-tasks', {}, [{**event, 'account_id': 'g-tasks', 'source_id': task_sync.SOURCE + 'MTIzNDU',
                                                'kind': 'google_tasks.task', 'metadata': meta}])
        self.assertEqual(self.look('1aBcD2eFgH3iJkLn', service='google_tasks'), {'1aBcD2eFgH3iJkLn': {'hand': True}})
        sid = self.app.task_page('google_tasks', ['1aBcD2eFgH3iJkLn'], hand=True)['1aBcD2eFgH3iJkLn']['card']
        self.assertEqual(self.look('1aBcD2eFgH3iJkLn', service='google_tasks'), {'1aBcD2eFgH3iJkLn': {'card': sid}})


class Endpoint(unittest.TestCase):
    setUp, sync = test_connector_todoist.TodoistTests.setUp, test_connector_todoist.TodoistTests.sync

    def post(self, body, owner=True, origin=EXTENSION, key=None):
        raw = json.dumps(body).encode() if not isinstance(body, bytes) else body
        got = []
        headers = email.message.Message()
        for name, value in [('Content-Length', str(len(raw))), *([('Origin', origin)] if origin else []), *([('X-Tasks-Key', key)] if key else [])]:
            headers[name] = value
        request = types.SimpleNamespace(owner=lambda: owner, rfile=io.BytesIO(raw), close_connection=False, headers=headers,
                                        output=lambda status, data: got.append((status, data)))
        make_handler(self.app).task_companion(request)
        return got[0]

    def setUp(self):  # noqa: F811 - the Todoist fixture, then a signed-in owner
        test_connector_todoist.TodoistTests.setUp(self)
        self.app.token = 'machine-token-fixture'
        self.config['tailscale_owner'] = OWNER
        self.key = tasks_key(self.app.token, OWNER)
        self.sync()
        self.app.task_sync_step()

    def test_only_an_extension_over_the_owners_sign_in_gets_the_key(self):
        self.assertRegex(self.key, r'^tmtk1_[0-9a-f]{64}$')
        self.assertEqual(self.post({'op': 'pair'}), (200, {'key': self.key}))
        self.assertEqual(self.post({'op': 'pair'}, origin='moz-extension://0f1e2d3c-0000-4000-8000-000000000000'), (200, {'key': self.key}))
        for origin in ('https://app.todoist.com', 'https://evil.example', 'null', None):
            self.assertEqual(self.post({'op': 'pair'}, origin=origin)[0], 403, origin)
        self.assertEqual(self.post({'op': 'pair'}, owner=False)[0], 403)
        self.assertNotEqual(tasks_key(self.app.token, 'someone@example.com'), self.key)  # another owner, another key

    def test_look_and_hand_take_the_key_and_answer_only_ids(self):
        self.assertEqual(self.post({'op': 'look', 'service': 'todoist', 'ids': ['t1']}), (401, {'error': 'unknown_key'}))
        self.assertEqual(self.post({'op': 'look', 'service': 'todoist', 'ids': ['t1']}, key='tmtk1_' + '0' * 64)[0], 401)
        self.assertEqual(self.post({'op': 'look', 'service': 'todoist', 'ids': ['t1']}, key=self.key, owner=False)[0], 403)
        status, data = self.post({'op': 'look', 'service': 'todoist', 'ids': ['t1', 't3', 't4']}, key=self.key)
        self.assertEqual((status, sorted(data['tasks'])), (200, ['t1', 't3']))
        self.assertEqual(data['tasks']['t3'], {'hand': True})
        self.assertNotIn('Learn Italian', json.dumps(data))  # ids and to-do ids, never what a task says
        status, data = self.post({'op': 'hand', 'service': 'todoist', 'ids': ['t3']}, key=self.key)
        self.assertEqual((status, list(data['tasks'])), (200, ['t3']))
        self.assertEqual(self.post({'op': 'hand', 'service': 'todoist', 'ids': ['t4']}, key=self.key)[0], 409)
        self.assertEqual(self.post({'op': 'look', 'service': 'google_tasks', 'ids': ['g1']}, key=self.key), (200, {'tasks': {}}))  # none here

    def test_anything_else_is_refused_before_it_is_read(self):
        for body in ({'op': 'look', 'service': 'todoist', 'ids': []}, {'op': 'look', 'service': 'todoist', 'ids': ['a b']},
                     {'op': 'look', 'service': 'todoist', 'ids': ['x'] * 101}, {'op': 'look', 'service': 'todoist', 'ids': 't1'},
                     {'op': 'delete', 'service': 'todoist', 'ids': ['t1']}, ['op'], b'not json'):
            self.assertEqual(self.post(body, key=self.key)[0], 400, body)
        self.assertEqual(self.post(b'x' * 16385, key=self.key)[0], 400)

    def test_a_send_requires_this_surface_to_show_the_current_revision(self):
        scope = {'service': 'todoist', 'ids': ['t1'], 'card': self.app.task_page('todoist', ['t1'])['t1']['card']}
        sid = scope['card']
        self.store.decide(sid, 'accept', '', 'extension-test-accept', 'dashboard')
        draft = {'kind': 'email', 'from': 'owner@example.test', 'to': ['reader@example.test'], 'account_id': 'mail',
                 'body': 'First draft.', 'subject': 'Project notes', 'revision': '000000000001'}
        self.store.prepare(sid, 'Ready to review.', next_action=draft)
        def post(op, **extra):
            return self.post({**scope, 'op': op, **extra}, key=self.key)
        def approve(revision, shown):
            return post('confirm', revision=revision, shown=shown, nonce='024e5203-71f7-4ad4-8ee5-358468aee9cc')
        status, lookup = post('look', v=2)
        self.assertEqual((status, lookup['tasks']), (200, {'t1': {'card': sid, 'label': 'Draft ready'}}))
        self.assertEqual(lookup['strings']['send'], 'Send')
        self.assertNotIn(draft['body'], json.dumps(lookup))
        status, detail = post('detail')
        self.assertEqual((status, detail['title'], detail['label'], detail['draft']['body']),
                         (200, self.todos_title(sid), 'Draft ready', draft['body']))
        self.assertEqual(post('detail', ids=['t2'])[0], 409)
        self.assertEqual(approve(draft['revision'], detail['shown'])[0], 409)
        self.assertEqual(post('shown', revision=draft['revision'], shown='wrong')[0], 409)
        self.assertEqual(post('shown', revision=draft['revision'], shown=detail['shown']), (200, {'ok': True, 'revision': draft['revision']}))
        revision = '000000000002'
        self.store.prepare(sid, 'A newer draft.', next_action={**draft, 'revision': revision, 'body': 'Second draft.'})
        _, newer = post('detail')
        self.assertEqual(approve(draft['revision'], detail['shown'])[0], 409)
        self.assertEqual(approve(revision, newer['shown'])[0], 409)
        self.assertEqual(post('shown', revision=revision, shown=newer['shown'])[0], 200)
        self.assertEqual(approve(revision, newer['shown']), (200, {'ok': True}))
        self.assertEqual(approve(revision, newer['shown']), (200, {'ok': True}))
        with self.store.connect() as db:
            jobs = db.execute('SELECT revision,status,payload FROM action_jobs WHERE suggestion_id=?', (sid,)).fetchall()
            self.assertEqual([(r['revision'], r['status'], json.loads(r['payload'])['body']) for r in jobs],
                             [(revision, 'queued', 'Second draft.')])
            self.assertEqual(db.execute("SELECT surface FROM decisions WHERE suggestion_id=? AND choice='send'", (sid,)).fetchone()[0],
                             'tasks_extension')
            shown = [r for ver in proposals.history(db, sid) for r in ver['shown']]
            self.assertEqual({r['draft_revision'] for r in shown if r['surface'] == 'tasks_extension'}, {draft['revision'], revision})

    def todos_title(self, sid):
        with self.store.connect() as db:
            return db.execute('SELECT title FROM suggestions WHERE id=?', (sid,)).fetchone()[0]


class Extension(unittest.TestCase):
    @unittest.skipUnless(shutil.which('node'), 'needs node')
    def test_its_own_tests_pass(self):
        files = sorted(str(p.relative_to(HERE)) for p in (HERE / 'tests').glob('*.test.js'))
        self.assertTrue(files)
        run = subprocess.run(['node', '--test', *files], cwd=HERE, capture_output=True, text=True, timeout=120)
        self.assertEqual(run.returncode, 0, run.stdout[-3000:] + run.stderr[-2000:])

    def test_the_manifest_asks_for_the_least(self):
        manifest = json.loads((HERE / 'manifest.json').read_text())
        self.assertEqual((manifest['manifest_version'], manifest['name']), (3, 'The Machine: Tasks'))
        self.assertEqual(manifest['permissions'], ['storage'])
        self.assertEqual(manifest['host_permissions'], ['https://*.app.themachine.computer/*'])
        self.assertEqual(manifest['optional_host_permissions'], ['https://*/*'])
        self.assertEqual(manifest['content_scripts'], [{'matches': ['https://app.todoist.com/app/*', 'https://to-do.office.com/tasks/*',
                                                                    'https://to-do.live.com/tasks/*', 'https://tasks.google.com/*'],
                                                        'js': ['pages.js', 'popover.js', 'content.js'], 'run_at': 'document_idle'}])
        for absent in ('externally_connectable', 'web_accessible_resources', 'optional_permissions'):
            self.assertNotIn(absent, manifest)
        self.assertEqual(manifest['incognito'], 'not_allowed')
        self.assertEqual(manifest['content_security_policy']['extension_pages'], "script-src 'self'; object-src 'none'; base-uri 'none'")
        hosts = {re.match(r'https://([^/]+)/', m)[1] for m in manifest['content_scripts'][0]['matches']}
        pages = (HERE / 'pages.js').read_text()
        self.assertEqual(hosts, set(re.findall(r"'([a-z.-]+\.com)': '", pages)))  # the hosts pages.js knows, no other

    def test_no_remote_code_only_the_background_asks_the_network_and_the_page_gives_only_ids(self):
        for path in HERE.glob('*.js'):
            text = path.read_text()
            self.assertNotRegex(text, r'\beval\(|new Function\(|innerHTML|insertAdjacentHTML|import\(|onMessageExternal|XMLHttpRequest', path.name)
            if path.name != 'background.js':
                self.assertNotRegex(text, r'(?<![.\w])fetch\(', path.name)
        content = (HERE / 'content.js').read_text() + (HERE / 'pages.js').read_text()
        # IDs are the only provider information in requests. The notes cleaner works locally on its own lines.
        self.assertNotRegex(content, r'innerText|\.textContent(?!\s*=)|\.value\b|document\.title|document\.cookie|localStorage|outerHTML')
        self.assertNotRegex(content[content.index('function tidy()'):content.index('function make(')], r'\bsend\(')
        background = (HERE / 'background.js').read_text()
        self.assertEqual(background.count('fetch('), 2)  # ask, and where a hosted Machine went after its name changed
        moved = background[background.index('async function moved('):background.index('const signedOut')]
        self.assertEqual(moved.count('fetch('), 1)
        self.assertNotRegex(moved, r'(?i)\bkey\b(?! goes)|body:|headers:')
        self.assertIn("redirect: 'error'", background)
        for html in HERE.glob('*.html'):
            for src in re.findall(r'<script[^>]*src="([^"]+)"', html.read_text()):
                self.assertNotRegex(src, r'^(?:https?:)?//', html.name)

    def test_the_history_extension_loads_the_shared_address_before_it_is_used(self):
        # sync.js reads Address (address.js) when it loads: Chrome's worker imports it first, and Firefox's list too
        chrome = re.search(r"importScripts\(([^)]*)\)", (ROOT / 'extension' / 'background.js').read_text())[1]
        firefox = json.loads((ROOT / 'extension' / 'manifest.firefox.json').read_text())['background']['scripts']
        browsing = {'cdp-schema.js', 'control.js'}  # Chrome's only: Firefox has no chrome.debugger, so it never browses
        self.assertEqual(firefox, [*(s for s in re.findall(r"'([^']+)'", chrome) if s not in browsing), 'background.js'])
        self.assertLess(firefox.index('address.js'), firefox.index('sync.js'))

    def test_the_button_shows_the_extensions_own_icon(self):
        found = re.search(r"data:image/png;base64,([A-Za-z0-9+/=]+)'", (HERE / 'content.js').read_text())
        self.assertEqual(base64.b64decode(found[1]), (ROOT / 'extension' / 'icons' / '32.png').read_bytes())

    def test_the_zip_holds_what_it_runs_and_nothing_else(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location('tasks_package', HERE / 'package.py')
        package = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(package)
        with tempfile.TemporaryDirectory() as out:
            made = package.build(Path(out))
            self.assertEqual([p.name for p in made], ['the-machine-tasks-chrome-0.2.0.zip'])
            with zipfile.ZipFile(made[0]) as box:
                names = set(box.namelist())
                manifest = json.loads(box.read('manifest.json'))
        used = {*manifest['content_scripts'][0]['js'], manifest['background']['service_worker'], manifest['options_ui']['page'],
                *manifest['icons'].values(), *manifest['action']['default_icon'].values()}
        used |= set(re.findall(r"importScripts\(([^)]*)\)", (HERE / 'background.js').read_text())[0].replace("'", '').replace(' ', '').split(','))
        used |= set(re.findall(r'(?:src|href)="([^":]+)"', (HERE / 'options.html').read_text()))
        self.assertEqual(names, used | {'manifest.json'})
        workflow = (ROOT / '.github/workflows/desktop.yml').read_text()
        self.assertIn('python3 src/extension/tasks/package.py tasks', workflow)
        self.assertIn('tasks/the-machine-tasks-chrome-*.zip "out/the-machine-tasks-extension-', workflow)


if __name__ == '__main__':
    unittest.main()
