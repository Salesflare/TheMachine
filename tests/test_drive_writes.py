"""Changes in Google Drive (machine/sending/drive_writes.py) and on Google calendars that aren't connected (machine/sources/other_calendars.py):
shown as they will be, made once and only after the owner's press, and never by a run itself (machine/engine/tools/google_changes.py).
Made-up data and a made-up Drive: nothing reaches Google."""
import contextlib
import json
import os
import re
import subprocess
import tempfile
import types
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import next_actions
import test_calendar_writes as cal
import test_preparation as p
import timeutil
from machine.engine import gate
from machine.engine.kinds import rules
from machine.engine.tools import commands, google_changes
from machine.owner_error import OwnerError
from machine.sending import calendar_writes, drive_writes as dw
from machine.sources import connectors, other_calendars
from machine.sources.reading import SourceError

docs = connectors.load_connector('docs')
FOLDER, PDF = dw.FOLDER, 'application/pdf'
HOME, DOSSIER, INVOICE, TEAM = '0AAbCdEfGhIjKUk9PVA', 'folder-dossier-0000000001', 'file-invoice-000000000001', 'folder-team-000000000001'
WORK = {'id': 'work', 'email': 'owner@example.com', 'service': 'gmail', 'transport': 'gog', 'client': 'c', 'boundary': 'work:Example'}
HOSTED = {'id': 'docs', 'email': 'owner@example.com', 'service': 'docs', 'provider': 'google', 'own_grant': True, 'transport': 'broker', 'boundary': 'work:Example'}


class Drive:
    """A made-up Drive behind both ways to call it."""

    def __init__(self, scopes=(dw.FULL,)):
        self.scopes, self.writes, self.fail, self.after = set(scopes), [], {}, {}
        self.items = {HOME: self.one(HOME, 'My Drive', FOLDER, []), DOSSIER: self.one(DOSSIER, 'Dossier', FOLDER, [HOME]), TEAM: self.one(TEAM, 'Team', FOLDER, [HOME], shared=True),
                      INVOICE: self.one(INVOICE, 'invoice.pdf', PDF, [HOME])}
        self.comments = {'c1': {'id': 'c1', 'content': 'Is this the right amount?', 'author': {'displayName': 'Robin'}, 'replies': []}}

    @staticmethod
    def one(id, name, kind, parents, **more):
        return {'id': id, 'name': name, 'mimeType': kind, 'parents': parents, 'trashed': False, 'shared': False, 'size': '5', 'webViewLink': 'https://drive.google.com/open?id=' + id, **more}

    def call(self, method, params, scope=None, body=None, write=False, content_type=None, **_):
        if write:
            self.writes.append((method, params, body))
        if method in self.fail:
            raise SourceError('drive', self.fail[method])
        found = self.answer(method, params, body)
        if method in self.after:  # it went through, and the answer was lost
            raise SourceError('drive', self.after[method])
        return found

    def answer(self, method, params, body):
        id = {'root': HOME}.get(params.get('fileId'), params.get('fileId'))
        if method == 'drive.files.get':
            if id not in self.items or dw.FULL not in self.scopes and not self.items[id].get('ours'):
                raise SourceError('drive', 404)
            return dict(self.items[id])
        if method == 'drive.files.list':
            q = params['q']
            token = re.search(r"value='(\w+)'", q)
            names = [n.replace("\\'", "'") for n in re.findall(r"name = '((?:[^'\\]|\\.)*)'", q)]
            parent = re.search(r"'([^']+)' in parents", q)
            return {'files': [f for f in self.items.values() if not f['trashed'] and (not token or token[1] in (f.get('appProperties') or {}).values())
                              and (not names or f['name'] in names) and (not parent or parent[1] in f['parents']) and ('mimeType' not in q or f['mimeType'] == FOLDER)
                              and (dw.FULL in self.scopes or f.get('ours'))]}
        if method in ('drive.files.create', 'drive.files.upload'):
            size = '0'
            if isinstance(body, bytes):
                head, data = body.split(b'\r\n\r\n', 2)[1:]
                body, size = json.loads(head.split(b'\r\n--')[0]), str(len(data.rsplit(b'\r\n--', 1)[0]))
            made = self.one(f'made-{len(self.items):020d}', body['name'], body.get('mimeType'), body['parents'], ours=True, appProperties=body['appProperties'], size=size)
            self.items[made['id']] = made
            return made
        if method == 'drive.files.update':
            item = self.items[id]
            item.update(body or {})
            if params.get('addParents'):
                item['parents'] = [x for x in item['parents'] if x not in params['removeParents'].split(',')] + [params['addParents']]
            return item
        if method == 'drive.comments.get':
            if params['commentId'] not in self.comments:
                raise SourceError('drive', 404)
            return json.loads(json.dumps(self.comments[params['commentId']]))
        if method == 'drive.replies.create':
            self.comments[params['commentId']]['replies'].append({'id': 'r1', 'author': {'me': True}, 'content': body['content']})
            return {'id': 'r1'}
        raise AssertionError(method)

    def run(self, command, **_):
        """gog drive upload --replace: the bytes of a file that is there."""
        assert command[1:3] == ['drive', 'upload'], command
        self.writes.append(('fill', command, None))
        if 'fill' in self.fail:
            return SimpleNamespace(returncode=1, stdout='', stderr=f'Error {self.fail["fill"]}')
        self.items[command[command.index('--replace') + 1]]['size'] = str(Path(command[3]).stat().st_size)
        return SimpleNamespace(returncode=0, stdout='{}', stderr='')

    @contextlib.contextmanager
    def there(self):
        answers = lambda source, *a, **k: self.call(*a, **k)  # noqa: E731
        with patch.object(docs.GogGoogle, 'call', answers), patch.object(docs.Google, 'call', answers), patch.object(docs.GogGoogle, 'granted', lambda _: self.scopes), \
                patch.object(docs.Google, 'granted', lambda _: self.scopes), patch.object(dw, 'subprocess', SimpleNamespace(run=self.run, TimeoutExpired=subprocess.TimeoutExpired)), \
                patch('machine.sources.reading.gog_env', lambda config: {}):
            yield self


class Case(unittest.TestCase):
    account = WORK

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.config = {'accounts': [self.account], 'gog': 'gog', 'attachment_dir': str(self.folder / 'store'), 'attachment_sources': [str(self.folder / 'work')]}
        (self.folder / 'work').mkdir()
        self.drive = Drive()
        self.enterContext(self.drive.there())
        self.transport = connectors.drive_transport(self.config)

    def file(self, name='scan.pdf', data=b'%PDF-1.4\nhello\n%%EOF\n'):
        path = self.folder / 'work' / name
        path.write_bytes(data)
        return str(path)

    def offer(self, area=None, **value):
        value = {'kind': 'drive', **value}
        return next_actions.validate(value, self.config, [], drive_context=dw.context(self.config, docs, connectors.CONNECTOR_HELPERS, value, area))

    def press(self, action, job='job'):
        self.transport.preflight(action)
        return self.transport.send(action, {'id': job})


class WhatIsShown(Case):
    def test_each_says_what_where_and_with_which_account(self):
        path = self.file()
        for value, said, does in (
                ({'op': 'folder', 'name': 'Taxes 2026'}, 'New folder in Drive: Taxes 2026\nIn: My Drive\nGoogle account: owner@example.com', 'Made the folder “Taxes 2026” in “My Drive” in Drive'),
                ({'op': 'upload', 'files': [path], 'to': DOSSIER}, 'Add to Drive: scan.pdf\nIn: Dossier\nGoogle account: owner@example.com', 'Added “scan.pdf” to “Dossier” in Drive'),
                ({'op': 'move', 'file': INVOICE, 'to': 'Dossier'}, 'Move in Drive: invoice.pdf\nFrom: My Drive\nTo: Dossier\nGoogle account: owner@example.com', 'Moved “invoice.pdf” to “Dossier” in Drive'),
                ({'op': 'rename', 'file': f'https://drive.google.com/file/d/{INVOICE}/view', 'name': 'Invoice March.pdf'},
                 'Rename in Drive: invoice.pdf\nTo: Invoice March.pdf\nGoogle account: owner@example.com', 'Renamed “invoice.pdf” to “Invoice March.pdf” in Drive'),
                ({'op': 'reply', 'file': INVOICE, 'comment': 'c1', 'body': 'Yes, it is.'}, 'Reply to a comment on invoice.pdf\nRobin: Is this the right amount?\n\nYes, it is.\n\n'
                 'Google account: owner@example.com\nPosted as you. People on the file see it.', 'Replied to a comment on “invoice.pdf”')):
            with self.subTest(value['op']):
                action = self.offer(**value)
                self.assertEqual(next_actions.preview(action), said)
                self.assertEqual(dw.done(action), does)
        self.assertEqual(self.drive.writes, [], 'offering changes nothing')

    def test_who_else_gets_to_see_it_and_what_is_there_already(self):
        self.assertIn('The folder is shared', next_actions.preview(self.offer(op='move', file=INVOICE, to=TEAM)))
        self.drive.items[INVOICE]['parents'] = [TEAM]
        self.assertIn('It leaves a shared folder', next_actions.preview(self.offer(op='move', file=INVOICE, to=DOSSIER)))
        self.assertIn('There already, and stays: invoice.pdf.', next_actions.preview(self.offer(op='upload', files=[self.file('invoice.pdf')], to=TEAM)))
        with self.assertRaisesRegex(OwnerError, 'has a folder “Dossier” already'):
            self.offer(op='folder', name='Dossier')

    def test_what_is_not_there_or_not_allowed_is_refused_at_once(self):
        self.drive.items['view'] = Drive.one('view', 'Only to look at', FOLDER, [HOME], capabilities={'canAddChildren': False})
        for value, why in (({'op': 'share', 'file': INVOICE}, 'op is'), ({'op': 'move', 'file': INVOICE}, 'to is the folder'), ({'op': 'move', 'file': 'x', 'to': DOSSIER}, 'file is the id'),
                           ({'op': 'move', 'file': 'nowhere-0000000000000000', 'to': DOSSIER}, 'can open and change that'), ({'op': 'move', 'file': INVOICE, 'to': 'Nothing'}, 'is no folder'),
                           ({'op': 'move', 'file': INVOICE, 'to': 'My Drive'}, 'already'), ({'op': 'move', 'file': DOSSIER, 'to': INVOICE}, 'not a folder'),
                           ({'op': 'folder', 'name': 'A', 'to': 'Only to look at'}, 'view only'), ({'op': 'folder', 'name': 'A', 'delete': True}, 'not delete'),
                           ({'op': 'upload', 'files': ['/etc/hostname']}, 'Attach only files'), ({'op': 'reply', 'file': INVOICE, 'comment': 'c9', 'body': 'x'}, 'not on the file')):
            with self.subTest(value), self.assertRaisesRegex(ValueError, why):
                self.offer(**value)
        self.assertEqual(self.drive.writes, [])

    def test_only_a_sign_in_of_the_to_dos_area_that_may_do_things(self):
        personal = {'boundaries': ['personal'], 'emails': []}
        with self.assertRaisesRegex(OwnerError, 'No Google sign-in in this to-do’s area'):
            self.offer(personal, op='folder', name='A')
        for off in ({'actions': False}, {'shared': {'fleet_name': 'Team'}}, {'enabled': False}):
            self.config['accounts'] = [{**self.account, **off}]
            with self.subTest(off), self.assertRaisesRegex(OwnerError, 'No Google sign-in'):
                self.offer(op='folder', name='A')
        self.config['accounts'], self.drive.scopes = [self.account], {'https://www.googleapis.com/auth/drive.readonly'}
        with self.assertRaisesRegex(OwnerError, 'No Google sign-in'):
            self.offer(op='folder', name='A')
        self.assertEqual(connectors.google_changes_prompt(self.config), '')

    def test_a_long_name_without_spaces_is_no_id(self):
        self.drive.items['named'] = Drive.one('named', 'meeting-notes-december-2026', FOLDER, [HOME])
        self.assertEqual(self.offer(op='move', file=INVOICE, to='meeting-notes-december-2026')['to_id'], 'named')


class Pressed(Case):
    def test_each_is_made_once(self):
        for value, method in (({'op': 'folder', 'name': 'Taxes', 'to': DOSSIER}, 'drive.files.create'), ({'op': 'move', 'file': INVOICE, 'to': DOSSIER}, 'drive.files.update'),
                              ({'op': 'rename', 'file': INVOICE, 'name': 'b.pdf'}, 'drive.files.update'), ({'op': 'reply', 'file': INVOICE, 'comment': 'c1', 'body': 'Yes'}, 'drive.replies.create')):
            with self.subTest(value['op']):
                self.drive.writes.clear()
                action = self.offer(**value)
                self.assertTrue(self.press(action)['message_id'].startswith('drive:'))
                self.assertEqual([w[0] for w in self.drive.writes], [method])
                self.assertTrue(self.transport.reconcile(action, {'id': 'job'}).get('message_id'))
        self.assertEqual(self.drive.items[INVOICE]['parents'], [DOSSIER])

    def test_files_go_whole_and_a_second_try_adds_only_the_rest(self):
        action = self.offer(op='upload', files=[self.file('a.txt', b'one'), self.file('b.txt', b'four')], to=DOSSIER)
        self.drive.fail = {'fill': 403}
        self.assertEqual(self.press(action), {'rejected': 403})
        self.assertEqual([f['name'] for f in self.drive.items.values() if DOSSIER in f['parents'] and not f['trashed']], [], 'the empty file Google left is in the trash')
        self.drive.fail = {}
        fill, self.drive.run = self.drive.run, lambda command, **_: fill(command) if len([w for w in self.drive.writes if w[0] == 'fill']) < 2 else SimpleNamespace(returncode=1, stdout='', stderr='500')
        with patch.object(dw, 'subprocess', SimpleNamespace(run=self.drive.run, TimeoutExpired=subprocess.TimeoutExpired)):
            self.assertEqual(self.press(action), {}, 'the second one is unclear')
        self.assertIn('In Drive: “a.txt”. There but still empty: “b.txt”.', self.transport.reconcile(action, {'id': 'job'})['unclear'], 'said as it is, not as done')
        self.assertIn('message_id', self.press(action))
        self.assertEqual(sorted((f['name'], f['size']) for f in self.drive.items.values() if DOSSIER in f['parents'] and not f['trashed']), [('a.txt', '3'), ('b.txt', '4')])

    def test_part_of_the_files_is_said_as_it_is(self):
        action = self.offer(op='upload', files=[self.file('a.txt', b'one'), self.file('b.txt', b'four')], to=DOSSIER)
        real = self.drive.answer
        self.drive.answer = lambda method, params, body: real(method, params, body) if (body or {}).get('name') != 'b.txt' else (_ for _ in ()).throw(SourceError('drive', 403))
        result = self.press(action)
        self.assertEqual(result, {'rejected': 403, 'reason': 'part:1/2'})
        self.assertIn('Drive took 1 of the 2 files', dw.failed(action, 403, result['reason']))

    def test_a_lost_answer_is_looked_up_and_never_made_again(self):
        for value, method in (({'op': 'folder', 'name': 'Taxes'}, 'drive.files.create'), ({'op': 'move', 'file': INVOICE, 'to': DOSSIER}, 'drive.files.update'),
                              ({'op': 'reply', 'file': INVOICE, 'comment': 'c1', 'body': 'Yes'}, 'drive.replies.create')):
            with self.subTest(value['op']):
                self.drive.writes.clear()
                action = self.offer(**value)
                self.drive.after = {method: None}
                self.assertEqual(self.press(action), {})
                self.drive.after = {}
                self.assertIn('message_id', self.transport.reconcile(action, {'id': 'job'}))
                self.assertEqual(len(self.drive.writes), 1)
        self.assertEqual(self.transport.reconcile(self.offer(op='folder', name='Other'), {'id': 'never'}), {})

    def test_refused_and_too_busy(self):
        action = self.offer(op='rename', file=INVOICE, name='b.pdf')
        for status, result in ((403, {'rejected': 403}), (429, {'not_sent': True}), (503, {})):
            self.drive.fail = {'drive.files.update': status}
            self.assertEqual(self.press(action), result)

    def test_what_changed_since_they_saw_it_is_not_touched(self):
        for value, change in (({'op': 'move', 'file': INVOICE, 'to': DOSSIER}, lambda d: d.items[INVOICE].update(name='other.pdf')),
                              ({'op': 'move', 'file': INVOICE, 'to': DOSSIER}, lambda d: d.items[INVOICE].update(parents=[TEAM])),
                              ({'op': 'move', 'file': INVOICE, 'to': DOSSIER}, lambda d: d.items[DOSSIER].update(shared=True)),
                              ({'op': 'move', 'file': INVOICE, 'to': DOSSIER}, lambda d: d.items[INVOICE].update(trashed=True)),
                              ({'op': 'folder', 'name': 'A', 'to': DOSSIER}, lambda d: d.items[DOSSIER].update(name='Old')),
                              ({'op': 'rename', 'file': INVOICE, 'name': 'b.pdf'}, lambda d: d.items.pop(INVOICE)),
                              ({'op': 'reply', 'file': INVOICE, 'comment': 'c1', 'body': 'Yes'}, lambda d: d.comments['c1'].update(content='Something else')),
                              ({'op': 'reply', 'file': INVOICE, 'comment': 'c1', 'body': 'Yes'}, lambda d: d.comments.clear()),
                              ({'op': 'rename', 'file': INVOICE, 'name': 'b.pdf'}, lambda d: d.scopes.clear())):
            with self.subTest(value):
                fresh = Drive()
                self.drive.items, self.drive.comments, self.drive.scopes = fresh.items, fresh.comments, fresh.scopes
                action = self.offer(**value)
                change(self.drive)
                with self.assertRaisesRegex(OwnerError, 'Nothing was changed'):
                    self.transport.preflight(action)
        self.assertEqual(self.drive.writes, [])

    def test_who_can_open_the_folder_is_named_and_may_not_change(self):
        team = self.drive.items[TEAM]
        team['permissions'] = [{'type': 'user', 'emailAddress': 'owner@example.com'}, {'type': 'user', 'emailAddress': 'robin@example.org'}, {'type': 'domain', 'domain': 'example.com'}]
        action = self.offer(op='move', file=INVOICE, to=TEAM)
        self.assertIn('Who can open it there: everyone at example.com, robin@example.org.', next_actions.preview(action))
        team['permissions'].append({'type': 'anyone'})
        with self.assertRaisesRegex(OwnerError, 'changed in Drive'):
            self.transport.preflight(action)
        self.assertIn('anyone with the link', next_actions.preview(self.offer(op='move', file=INVOICE, to=TEAM)))
        team['permissions'], team['shared'], team['driveId'] = [], False, 'a-shared-drive'  # Drive lists nobody for a folder of a shared drive
        self.assertIn('The folder is shared', next_actions.preview(self.offer(op='move', file=INVOICE, to=TEAM)))

    def test_a_long_comment_changed_at_its_end(self):
        self.drive.comments['c1']['content'] = 'word ' * 200
        action = self.offer(op='reply', file=INVOICE, comment='c1', body='Yes')
        self.drive.comments['c1']['content'] += 'no'
        with self.assertRaisesRegex(OwnerError, 'changed in Drive'):
            self.transport.preflight(action)

    def test_a_file_they_edited_since_is_never_written_over(self):
        action = self.offer(op='upload', files=[self.file('a.txt', b'one'), self.file('b.txt', b'four')], to=DOSSIER)
        self.press(action)
        made = next(f for f in self.drive.items.values() if f['name'] == 'a.txt')
        made['size'] = '999'
        self.drive.writes.clear()
        self.assertIn('message_id', self.press(action))
        self.assertEqual((self.drive.writes, made['size']), ([], '999'))

    def test_no_answer_before_anything_is_written_is_tried_again_later(self):
        action = self.offer(op='folder', name='Taxes')
        self.drive.fail = {'drive.files.list': None}
        self.assertEqual(self.transport.send(action, {'id': 'job'}), {'not_sent': True})
        self.assertEqual(self.drive.writes, [])

    def test_an_empty_file_that_stays_behind_is_said(self):
        action = self.offer(op='upload', files=[self.file('a.txt', b'one')], to=DOSSIER)
        self.drive.fail = {'fill': 403, 'drive.files.update': 403}
        result = self.press(action)
        self.assertEqual(result, {'rejected': 403, 'reason': 'left'})
        self.assertIn('an empty one with its name stayed behind', dw.failed(action, 403, 'left'))

    def test_the_sign_in_that_can_change_it_is_the_one(self):
        self.config['accounts'] = [WORK, {**WORK, 'id': 'second', 'email': 'second@example.com'}]
        real = self.drive.answer

        def answer(source, method, params, scope=None, body=None, **_):
            return {**real(method, params, body), **({'capabilities': {'canRename': source.account['id'] == 'second'}} if method == 'drive.files.get' else {})}
        with patch.object(docs.GogGoogle, 'call', answer):
            self.assertEqual(self.offer(op='rename', file=INVOICE, name='b.pdf')['account'], 'second@example.com')

    def test_the_bytes_are_the_ones_they_approved(self):
        action = self.offer(op='upload', files=[self.file('a.txt', b'one')])
        self.file('a.txt', b'something else')
        self.press(action)
        self.assertEqual([f['size'] for f in self.drive.items.values() if f['name'] == 'a.txt'], ['3'])


class HostedDrive(Case):
    """A hosted Machine's Google Docs connection: only what The Machine made there (drive.file)."""
    account = HOSTED

    def setUp(self):
        super().setUp()
        self.drive.scopes = {dw.FILE}

    def test_a_folder_and_a_file_in_it(self):
        self.assertIn('message_id', self.press(self.offer(op='folder', name='Taxes')))
        self.assertIn('message_id', self.press(self.offer(op='upload', files=[self.file('a.txt', b'one')], to='Taxes'), 'second'))
        made = next(f for f in self.drive.items.values() if f['name'] == 'a.txt')
        self.assertEqual((made['size'], self.drive.items[made['parents'][0]]['name']), ('3', 'Taxes'))

    def test_what_it_cannot_reach_is_said_when_it_is_prepared(self):
        with self.assertRaisesRegex(OwnerError, 'only what The Machine made there'):
            self.offer(op='move', file=INVOICE, to='root')
        self.assertIn('reaches only what The Machine made', connectors.google_changes_prompt(self.config))


class OnlyAfterThePress(unittest.TestCase):
    """The whole way: a run offers it, nothing happens, the owner presses, it happens once."""
    setUp, job, accept = p.Preparation.setUp, p.Preparation.job, p.Preparation.accept

    def offered(self):
        self.drive = Drive()
        self.enterContext(self.drive.there())
        self.app.config = {**self.app.config, 'accounts': [{**WORK, 'boundary': 'personal'}, WORK], 'gog': 'gog'}
        self.accept()
        self.app.preparation_step(lambda r: {'status': 'admitted'})
        save = {'suggestion_id': self.sid, 'job_id': self.job()['job_id'], 'body': 'Ready to move it.', 'next_actions': [{'kind': 'drive', 'op': 'move', 'file': INVOICE, 'to': DOSSIER, 'account_id': 'work'}],
                'outcome': 'needs_you', 'needs': 'Move it'}
        for word in ('send_now', 'do_now'):  # the run can't press it, whatever it says the owner asked
            with self.subTest(word), self.assertRaises(ValueError):
                self.app.action('prepare', {**save, word: True})
        self.app.action('prepare', save)
        with self.app.store.connect() as db:
            db.execute("UPDATE preparation_runs SET status='ok',finished_at=?", (timeutil.now(),))
            return next_actions.actions(db.execute('SELECT next_action FROM suggestions').fetchone()[0])[0]

    def test_nothing_before_it_and_once_after_it(self):
        action, transport = self.offered(), next_actions.ActionTransport(None, None, drive=connectors.drive_transport(self.app.config))
        self.assertIsNone(self.app.action_step(transport))
        press = {'suggestion_id': self.sid, 'revision': action['revision'], 'approval_id': 'tap'}
        with self.assertRaises(ValueError):
            self.app.action('confirm_action', press)  # not from the dashboard
        for who in ('assistant', 'auto', 'ai:1'):
            with self.subTest(who), self.assertRaisesRegex(OwnerError, 'waits for the owner’s own press'):
                self.app.store.confirm_action(self.sid, action['revision'], 'x' + who, who)
        self.assertEqual(self.drive.writes, [])
        self.app.action('confirm_action', press, owner_dashboard=True)
        self.assertEqual(self.app.action_step(transport), 'sent')
        self.app.action('confirm_action', press, owner_dashboard=True)  # a second tap
        self.assertIsNone(self.app.action_step(transport))
        self.assertEqual([w[0] for w in self.drive.writes], ['drive.files.update'])
        with self.app.store.connect() as db:
            self.assertEqual(tuple(db.execute("SELECT s.status,d.feedback FROM suggestions s JOIN decisions d ON d.suggestion_id=s.id AND d.choice='complete'").fetchone()),
                             ('completed', 'Moved “invoice.pdf” to “Dossier” in Drive'))

    def test_a_change_after_the_press_stops_it_and_says_so(self):
        action, transport = self.offered(), next_actions.ActionTransport(None, None, drive=connectors.drive_transport(self.app.config))
        self.app.action('confirm_action', {'suggestion_id': self.sid, 'revision': action['revision'], 'approval_id': 'tap'}, owner_dashboard=True)
        self.drive.items[INVOICE]['name'] = 'another.pdf'
        self.assertEqual(self.app.action_step(transport), 'blocked')
        with self.app.store.connect() as db:
            self.assertEqual(db.execute('SELECT error FROM action_jobs').fetchone()[0], dw.CHANGED)
        self.assertEqual(self.drive.writes, [])

    def test_the_to_dos_own_area_decides(self):
        self.app.config = {**self.app.config, 'accounts': [WORK]}
        with self.assertRaisesRegex(OwnerError, 'No Google sign-in in this to-do’s area'):
            self.offered_in(None)

    def offered_in(self, pin):
        self.drive = Drive()
        self.enterContext(self.drive.there())
        self.app.config = {**self.app.config, 'accounts': [{**WORK, 'id': 'mine', 'service': 'gmail', 'boundary': 'personal'}, WORK], 'gog': 'gog'}
        with self.app.store.connect() as db:
            db.execute("UPDATE suggestions SET account_ids='[\"work\"]',area='personal'")
        self.accept()
        self.app.preparation_step(lambda r: {'status': 'admitted'})
        self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': self.job()['job_id'], 'body': 'Ready.', 'outcome': 'needs_you', 'needs': 'Move it',
                                    'next_actions': [{'kind': 'drive', 'op': 'move', 'file': INVOICE, 'to': DOSSIER, 'account_id': 'work'}]})

    def test_a_task_app_never_offers_an_upload_whose_files_it_cant_show(self):
        from machine.app import task_sync
        row = {'status': 'prepared', 'outcome': None, 'body': '', 'handled_hint': None}
        with patch.object(task_sync, 'ask_question', lambda *a: False):
            self.assertIsNone(task_sync.inline_step(row, [{'kind': 'drive', 'op': 'upload', 'attachments': [{'name': 'a'}]}]))
            self.assertTrue(task_sync.inline_step(row, [{'kind': 'drive', 'op': 'move'}]))

    def test_only_a_run_with_a_confirmed_last_step_may_do_it_itself(self):
        self.offered()
        job = self.job()['job_id']
        self.assertFalse(self.app.confirmed_step(job))
        with self.app.store.connect() as db:
            page = 'https://drive.google.com/drive/folders/' + DOSSIER
            for kind, status, who, url, may in (('prepare', 'local_preparation', 'dashboard', page, False), ('finish', 'local_preparation', 'dashboard', page, True), ('finish', 'cancelled', 'dashboard', page, False),
                                                ('finish', 'local_preparation', 'telegram', 'https://calendar.google.com/calendar/r', True), ('finish', 'local_preparation', 'assistant', page, False),
                                                ('finish', 'local_preparation', 'dashboard', 'https://shop.example/drive.google.com', False), ('finish', 'local_preparation', 'dashboard', None, False)):
                db.execute('INSERT OR REPLACE INTO action_jobs(id,suggestion_id,revision,approval_id,source,payload,status,rfc_message_id,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?)',
                           ('step', self.sid, 'r', 'a', who, json.dumps({'kind': kind, 'url': url}), status, '', timeutil.now(), timeutil.now()))
                db.execute("UPDATE preparations SET action_id='step'")
                db.commit()
                self.assertIs(self.app.confirmed_step(job), may)
        with self.assertRaises(ValueError):
            self.app.action('confirmed_step', {'job_id': job})  # no action anyone can call


class NeverByAnotherTool(unittest.TestCase):
    CHANGES = (
        'gog drive upload a.pdf --parent x', 'gog -a me@example.com --client c drive mkdir Taxes', 'gog drv move x --parent y', 'gog up a.pdf', '/usr/bin/gog drive rename x y', 'gog drive share x --to anyone',
        'gog drive delete x', 'gog drive comments reply f c "Yes"', 'gog drive sync push --parent x .', 'gog calendar create primary --summary A', 'gog cal add primary', 'gog calendar --account a@b.example update c e',
        'gog calendar delete c e', 'gog calendar respond c e --status accepted', "gog api call drive v3 drive.files.create --body '{}' --allow-write --force",
        'gog api call calendar v3 calendar.events.insert --allow-write', 'bash -lc "gog drive upload a.pdf"', "sh -c 'cd /tmp && gog drive mkdir A'", 'env A=1 gog drive mkdir A', 'sudo -u me gog drive move x',
        'timeout 10 gog calendar create c', 'echo a | xargs -n 1 gog drive upload', "g''og drive upload a.pdf", 'gog \\\n  drive \\\n upload a.pdf', 'x=$(gog drive mkdir A)', 'if true; then gog drive mkdir A; fi',
        "python3 -c \"import subprocess; subprocess.run(['gog', 'drive', 'upload', 'a.pdf'])\"", "node -e \"require('child_process').execFileSync('gog',['calendar','create','c'])\"",
        'cat <<E | bash\ngog drive mkdir A\nE', 'gog --disable-commands= drive ls', 'GOG_DISABLE_COMMANDS= gog drive ls', 'unset GOG_DISABLE_COMMANDS; gog drive ls')
    READS = (
        'gog drive ls', 'gog -a me@example.com --readonly drive search upload', 'gog drive search "calendar create"', 'gog drive get x', 'gog drive download x --out a.pdf', 'gog calendar events primary',
        'gog calendar search delete', 'gog drive comments list x', 'gog drive upload a.pdf --dry-run', 'gog gmail messages search calendar', 'gog docs create A', 'gog api call drive v3 drive.files.list --readonly',
        'ls drive', 'git commit -m "upload to drive"', 'gog drive permissions x')

    def test_the_commands_words(self):
        for command in self.CHANGES:
            with self.subTest(command):
                self.assertTrue(google_changes.what('exec', {'command': command}))
        for command in self.READS:
            with self.subTest(command):
                self.assertEqual(google_changes.what('exec', {'command': command}), '')
        self.assertTrue(google_changes.what('exec', {'command': ['gog', 'drive', 'mkdir', 'A']}))
        self.assertTrue(google_changes.what('exec', {'command': 'sh up.sh', 'env': {'GOG_ENABLE_COMMANDS': 'drive'}}))

    def test_a_tool_servers_own_tools(self):
        for name in ('maton__google-drive_upload_file', 'x__google_calendar_create_event', 'x__gdrive_move', 'zap__google_drive_add_folder', 'x__googlecalendar-quick-add-event'):
            self.assertTrue(google_changes.what(name, {}), name)
        for name in ('x__google-drive_search_files', 'x__google_calendar_list_events', 'x__crm_create_contact', 'x__google_drive_get_news', 'browser', 'assistant_signals'):
            self.assertEqual(google_changes.what(name, {}), '', name)

    def test_a_general_tool_by_what_it_is_given(self):
        for given in ({'method': 'PATCH', 'url': 'https://www.googleapis.com/drive/v3/files/x'}, {'path': 'drive.files.create', 'body': {}}, {'code': "fetch('https://www.googleapis.com/calendar/v3/calendars/c/events',{method:'POST'})"}):
            self.assertTrue(google_changes.what('gw__call_api', given), given)
        for given in ({'method': 'GET', 'url': 'https://www.googleapis.com/drive/v3/files'}, {'method': 'POST', 'url': 'https://api.example.com/items'}, {'q': 'how to POST to drive'}):
            self.assertEqual(google_changes.what('gw__call_api', given), '', given)

    def test_gogs_sign_in_only_goes_where_the_command_shows_what_it_does(self):
        run, _ = self.run_of()
        lent = {'GOG_KEYRING_PASSWORD': 'x', 'OTHER': 'y'}
        for command in ('gog drive ls --json | jq .', 'gog calendar events primary'):
            self.assertEqual(google_changes.without_signin(run, {'command': command}, lent), lent)
        for command in ('python3 up.py', './up', 'gog drive ls; bash up.sh', 'echo Z29n | base64 -d | sh', 'cat x | bash', 'printenv'):
            self.assertEqual(google_changes.without_signin(run, {'command': command}, lent), {'OTHER': 'y'}, command)
        self.assertIn('api.call', google_changes.environment(run, {'command': 'gog api call drive v3 drive.files.list; python3 up.py'})['GOG_DISABLE_COMMANDS'])
        self.assertEqual(google_changes.without_signin(self.run_of(confirmed=True)[0], {'command': 'python3 up.py'}, lent), lent)

    def run_of(self, confirmed=False):
        acts = []

        def act(name, args):
            acts.append(name)
            return confirmed if name == 'confirmed_step' else {'active': True}
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        config = {'openclaw_workspace': folder.name, 'openclaw_config': os.path.join(folder.name, 'none.json')}
        run = SimpleNamespace(job='j', session='s', kind=SimpleNamespace(name='preparation', tools=('exec',)), act=act, config=config, config_path=os.path.join(folder.name, 'config.json'), told=[], before=(),
                              resumed=False, stopped=False, done=None, times={}, seen=gate.addresses.Seen())
        return run, acts

    def test_the_gate_starts_none_and_says_what_to_do_instead(self):
        run, acts = self.run_of()
        tool = SimpleNamespace(do=lambda *a: self.fail('it ran'))
        for command in self.CHANGES[:4]:
            self.assertIn("kind:'drive'", json.loads(gate.call(run, 'c', 'exec', json.dumps({'command': command}), tool))['error'])
        self.assertIn('Nothing was changed', gate.call(run, 'c', 'maton__google-drive_upload_file', '{}', tool))
        self.assertEqual(set(acts), {'confirmed_step'}, 'not even written down as a step')
        run, _ = self.run_of(confirmed=True)
        self.assertEqual(gate.call(run, 'c', 'exec', json.dumps({'command': self.CHANGES[0]}), SimpleNamespace(do=lambda *a: 'done')), 'done')

    def test_a_script_that_hides_it_is_held_back_by_gog_itself(self):
        run, _ = self.run_of()
        held = google_changes.environment(run, {'command': 'python3 up.py'})['GOG_DISABLE_COMMANDS'].split(',')
        for name in ('drive.upload', 'drive.mkdir', 'drive.move', 'upload', 'calendar.create', 'calendar.update', 'calendar.delete', 'api.call'):
            self.assertIn(name, held)
        self.assertNotIn('api.call', google_changes.environment(run, {'command': 'gog api call drive v3 drive.files.list --readonly'})['GOG_DISABLE_COMMANDS'])
        self.assertEqual(google_changes.environment(self.run_of(confirmed=True)[0], {'command': 'python3 up.py'}), {})

    def test_the_command_really_gets_it(self):
        run, _ = self.run_of()
        self.addCleanup(commands.forget, 's')
        said = commands.do(run, 'exec', {'command': 'echo "[$GOG_DISABLE_COMMANDS]"', 'env': {'GOG_DISABLE_COMMANDS': ''}})
        self.assertIn('drive.upload', str(said))

    def test_the_start_of_a_run_says_how(self):
        there = SimpleNamespace(lookups=[], lends=[SimpleNamespace(key='gog')])
        said = rules.start('A\n- Attachments folder: /x\n- B', there, lambda: '\n- Google Drive: so')
        self.assertEqual(said, 'A\n- Attachments folder: /x\n- Google Drive: so\n- B')
        self.assertEqual(rules.start('Go on.', there, lambda: self.fail('asked for nothing')), 'Go on.')
        text = (Path(__file__).parent.parent / 'PREPARATION.md').read_text(encoding='utf-8')
        self.assertNotIn('- Drive changes use gog', rules.fitting(text, {'exec', 'browser'} | rules.lent(there)))


class CalendarsNotConnected(unittest.TestCase):
    CLUB, VIEW = 'club@group.calendar.google.com', 'school@group.calendar.google.com'
    NEW = {'kind': 'calendar', 'op': 'create', 'calendar': 'Tennis club', 'title': 'Match', 'start': '2026-12-30T10:00:00+01:00', 'end': '2026-12-30T11:00:00+01:00'}

    def setUp(self):
        self.google = cal.FakeGoogle(events={
            'e1': cal.raw('e1', 'Training', {'dateTime': '2026-12-29T10:00:00+01:00'}, {'dateTime': '2026-12-29T11:00:00+01:00'}),
            'series': cal.raw('series', 'Weekly', {'dateTime': '2026-12-29T10:00:00+01:00'}, {'dateTime': '2026-12-29T11:00:00+01:00'}, recurrence=['RRULE:FREQ=WEEKLY']),
            'guests': cal.raw('guests', 'Board', {'dateTime': '2026-12-29T10:00:00+01:00'}, {'dateTime': '2026-12-29T11:00:00+01:00'}, attendees=[{'email': 'other@example.org'}])})
        self.enterContext(cal.granted(self.google))

    def read(self, config, account, api, version, method, params, scope):
        if method == 'calendar.calendarList.list':
            return {'items': [{'id': 'owner@example.com', 'summary': 'Mine', 'accessRole': 'owner', 'primary': True}, {'id': self.CLUB, 'summary': 'Tennis club', 'accessRole': 'writer'},
                              {'id': self.VIEW, 'summary': 'School', 'accessRole': 'reader'}, {'id': cal.PARTNER['calendar_id'], 'summary': 'Partner', 'accessRole': 'owner'}]}
        return self.google.read(config, account, api, version, method, params, scope)

    def offer(self, value, area=None):
        return calendar_writes.validate(value, cal.CONFIG, other_calendars.for_writes(cal.CONFIG, value, area, {'owner@example.com'}, self.read))

    def test_shown_by_its_name_and_written_there_once(self):
        action = self.offer(self.NEW)
        self.assertEqual((action['account_id'], action['google_calendar'], action['calendar_name']), ('cal', self.CLUB, 'Tennis club'))
        self.assertEqual(calendar_writes.preview(action), 'Add to Tennis club\nMatch\nWed, Dec 30, 2026, 10:00 to 11:00\nGoogle account: owner@example.com')
        t = self.google.transport()
        t.preflight(action)
        self.assertEqual(self.google.writes, [])
        self.assertIn('message_id', t.send(action, {'id': 'tap'}))
        self.assertEqual([(m, params['calendarId'], params['sendUpdates']) for m, params, *_ in self.google.writes], [('calendar.events.insert', self.CLUB, 'none')])

    def test_an_event_that_changed_since_is_left_alone(self):
        action = self.offer({'kind': 'calendar', 'op': 'delete', 'calendar': self.CLUB, 'event': 'e1'})
        self.google.transport().preflight(action)
        for field, value in (('location', 'Hall 2'), ('description', 'Bring shoes'), ('start', {'dateTime': '2026-12-29T09:00:00+01:00'})):
            before = self.google.events['e1'].get(field)
            self.google.events['e1'][field] = value
            with self.subTest(field), self.assertRaisesRegex(OwnerError, 'changed since you were shown this'):
                self.google.transport().preflight(action)
            self.google.events['e1'][field] = before
        self.google.transport().preflight(action)

    def test_the_sign_in_that_may_change_it_and_one_that_is_gone(self):
        own = next(a for a in cal.CONFIG['accounts'] if a['id'] == 'cal')
        config = {**cal.CONFIG, 'accounts': [{**own, 'id': 'viewer'}, {**own, 'id': 'gone'}, *cal.CONFIG['accounts']]}

        def read(config, account, *rest):
            if account['id'] == 'gone':
                raise SourceError('calendar', 401)
            said = self.read(config, account, *rest)
            return {'items': [{**c, 'accessRole': 'reader'} for c in said['items']]} if account['id'] == 'viewer' else said
        self.assertEqual(other_calendars.for_writes(config, self.NEW, None, (), read)[('calendar', 'Tennis club')]['account_id'], 'cal')

    def test_never_around_a_connected_calendar_nor_a_whole_series_nor_guests(self):
        for value, why in (({**self.NEW, 'calendar': cal.PARTNER['calendar_id']}, 'no calendar'), ({**self.NEW, 'calendar': 'School'}, 'view only'), ({**self.NEW, 'calendar': 'Nothing'}, 'Tennis club'),
                           ({**self.NEW, 'calendar': 'primary'}, 'can’t be changed'), ({'kind': 'calendar', 'op': 'delete', 'calendar': self.CLUB, 'event': 'series'}, 'repeating series'),
                           ({'kind': 'calendar', 'op': 'delete', 'calendar': self.CLUB, 'event': 'guests'}, 'has guests'), ({'kind': 'calendar', 'op': 'delete', 'calendar': self.CLUB, 'event': 'gone'}, 'no event')):
            with self.subTest(why), self.assertRaisesRegex(OwnerError, why):
                self.offer(value)
        with self.assertRaisesRegex(OwnerError, 'isn’t connected here'):
            self.offer(self.NEW, {'boundaries': ['personal:Kid'], 'emails': []})  # the sign-in is of another area
        self.assertEqual(self.google.writes, [])

    def test_connected_to_read_only_since_the_offer(self):
        action = self.offer(self.NEW)
        t = self.google.transport()
        t.config = {**cal.CONFIG, 'accounts': [*cal.CONFIG['accounts'], {**cal.PARTNER, 'id': 'club', 'calendar_id': self.CLUB}]}
        for step in (t.preflight, lambda a: t.send(a, {'id': 'tap'})):
            with self.assertRaisesRegex(OwnerError, 'Ask for it again'):
                step(action)
        self.assertEqual(self.google.writes, [])


if __name__ == '__main__':
    unittest.main()
