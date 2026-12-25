"""A to-do's run looks in the owner's own Google (Drive files, contacts): the app asks with the gog sign-in it has, only reading, only with
a scope that sign-in holds and only in the to-do's own area. The run never gets the keyring's password."""
import json
import os
import stat
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine.app.docs import DocsApp  # noqa: E402
from machine.engine.tools import lookups, owner_settings  # noqa: E402
from machine.sources import google_lookup  # noqa: E402
from machine.sources.live_lookup import Refused  # noqa: E402

BASE = google_lookup.BASE
SHEET, DOC, TEXT, PHOTO = ('sheet' + 'x' * 39), ('doc' + 'x' * 41), ('text' + 'x' * 40), ('photo' + 'x' * 39)
FILES = {SHEET: ('Budget', 'application/vnd.google-apps.spreadsheet'), DOC: ('Plan', google_lookup.DOC), TEXT: ('notes.txt', 'text/plain'), PHOTO: ('Cat', 'image/png')}
GOG = '''#!%s
import json, os, sys
from pathlib import Path
here, args = Path(__file__).parent, sys.argv[1:]
with open(here / 'asked', 'a') as f:
    f.write(json.dumps(args) + '\\n')
if os.environ.get('GOG_KEYRING_PASSWORD') != 'made-up-password':
    sys.exit(4)
known = json.loads((here / 'known.json').read_text())
if args[:2] == ['auth', 'list']:
    print(json.dumps({'accounts': known['accounts']}))
elif args[:2] == ['drive', 'download']:
    out = Path(args[args.index('--out') + 1])
    out.write_text(known['text'])
else:
    method, params = args[4], json.loads(args[args.index('--params') + 1])
    answer = known['answers'].get(method + ' ' + str(params.get('fileId') or params.get('query') or ''), known['answers'].get(method))
    if answer is None:
        print('Google API error 404', file=sys.stderr)
        sys.exit(1)
    print(json.dumps(answer))
''' % sys.executable


class GoogleLookup(unittest.TestCase):
    def setUp(self):
        self.folder = Path(self.enterContext(tempfile.TemporaryDirectory()))
        gog = self.folder / 'gog'
        gog.write_text(GOG)
        gog.chmod(gog.stat().st_mode | stat.S_IXUSR)
        (self.folder / 'password').write_text('made-up-password\n')
        self.enterContext(mock.patch.dict(os.environ))
        os.environ.pop('GOG_KEYRING_PASSWORD', None)
        google_lookup._scopes.clear()
        self.scopes = {'work': ['drive', 'spreadsheets', 'contacts', 'directory.readonly'], 'home': ['gmail.readonly', 'contacts']}
        self.answers = {
            'drive.files.list': {'files': [{'id': SHEET, 'name': 'Budget', 'mimeType': FILES[SHEET][1], 'owners': [{'displayName': 'Sam'}]}]},
            **{'drive.files.get ' + id: {'id': id, 'name': name, 'mimeType': kind, 'size': '40'} for id, (name, kind) in FILES.items()},
            'sheets.spreadsheets.get': {'properties': {'title': 'Budget'}, 'sheets': [{'properties': {'sheetId': 0, 'title': 'Q1', 'gridProperties': {'rowCount': 2, 'columnCount': 2}}}]},
            'sheets.spreadsheets.values.get': {'values': [['Rent', '900'], ['Power', '80']]},
            'people.people.searchContacts': {'results': [{'person': {'names': [{'displayName': 'Kim Doe'}], 'emailAddresses': [{'value': 'kim@example.com'}],
                                                                     'organizations': [{'name': 'Acme', 'title': 'Buyer'}]}}]},
            'people.people.searchDirectoryPeople': {'people': [{'names': [{'displayName': 'Kim Lee'}], 'phoneNumbers': [{'value': '+1 555 0100'}]}]}}
        self.text = 'First line\nSecond line'
        self.config = {'gog': str(gog), 'openclaw_config': str(self.folder / 'none.json'), 'credentials': {'gog-password': str(self.folder / 'password')},
                       'accounts': [{'id': n, 'service': 'gmail', 'transport': 'gog', 'email': n + '@example.com', 'client': 'c', 'boundary': b}
                                    for n, b in (('work', 'work'), ('home', 'personal'))]}
        self.area = 'work'
        self.app = DocsApp()
        self.app.config = self.config
        self.app.doc_run = lambda args: (args['job_id'], {}, {}, {'boundaries': [self.area]})

    def look(self, what, query='', id='', offset=0):
        (self.folder / 'known.json').write_text(json.dumps({'answers': self.answers, 'text': self.text, 'accounts': [
            {'email': n + '@example.com', 'client': 'c', 'scopes': [BASE + s for s in scopes]} for n, scopes in self.scopes.items()]}))
        return self.app.google_look('google_look', {'job_id': 'j', 'look': what, 'query': query, 'id': id, 'offset': offset})

    def asked(self):
        return [json.loads(line) for line in (self.folder / 'asked').read_text().splitlines()]

    def test_a_sheet_a_file_and_a_contact(self):
        found = self.look('files', "Sam's budget")['found'][0]
        self.assertEqual((found['id'], found['type'], found['owner'], found['account']), (SHEET, 'spreadsheet', 'Sam', 'work'))
        self.assertIn("Sam\\'s budget", json.loads(self.asked()[-1][self.asked()[-1].index('--params') + 1])['q'])
        for id in (SHEET, f'https://docs.google.com/spreadsheets/d/{SHEET}/edit#gid=0'):
            self.assertIn('Rent,900', self.look('file', id=id)['text'])
        self.assertIn('Rent,900', self.look('file', 'Q1!A1:B2', SHEET)['text'])
        with self.assertRaisesRegex(Refused, 'lists the tabs'):
            self.look('file', 'Q9!A1:B2', SHEET)
        self.assertEqual(self.look('file', id=DOC)['text'], self.text)
        self.assertEqual(self.look('file', id=TEXT)['text'], self.text)
        self.assertIn('no text', self.look('file', id=PHOTO)['note'])
        people = self.look('contacts', 'kim')['found']
        self.assertEqual([(p['name'], p['from']) for p in people], [('Kim Doe', 'contacts'), ('Kim Lee', 'directory')])
        self.assertEqual((people[0]['emails'], people[0]['company'], people[1]['phones']), (['kim@example.com'], 'Acme', ['+1 555 0100']))

    def test_the_open_comments_on_a_file(self):
        self.answers['drive.comments.list'] = {'comments': [
            {'id': 'c1', 'content': 'Is this right?', 'author': {'displayName': 'Robin'}, 'quotedFileContent': {'value': '900'}, 'replies': [{'content': 'Looking', 'author': {'displayName': 'Sam'}}, {'action': 'reopen'}]},
            {'id': 'c2', 'content': 'Old', 'resolved': True}]}
        self.assertEqual(self.look('comments', id=DOC)['found'], [{'id': 'c1', 'by': 'Robin', 'at': None, 'text': 'Is this right?', 'on': '900', 'replies': [{'by': 'Sam', 'text': 'Looking'}]}])
        self.assertIn('--readonly', self.asked()[-1])
        with self.assertRaisesRegex(Refused, 'Give the id'):
            self.look('comments')

    def test_it_only_reads_and_only_with_what_the_sign_in_holds(self):
        self.look('files', 'budget')
        self.look('file', id=SHEET)
        self.look('file', id=DOC)
        self.look('contacts', 'kim')
        held = {BASE + s for s in self.scopes['work']}
        for args in self.asked():
            if args[0] != 'auth':
                self.assertIn('--readonly', args)
                self.assertEqual(args[args.index('--account') + 1], 'work@example.com')
                self.assertNotIn('--allow-write', args)
            if '--scope' in args:
                self.assertIn(args[args.index('--scope') + 1], held)
            self.assertNotIn('made-up-password', ' '.join(args))

    def test_a_long_file_comes_in_parts(self):
        self.text = 'a' * google_lookup.PART + 'the end'
        found = self.look('file', id=DOC)
        self.assertIn(str(google_lookup.PART), found['more'])
        self.assertEqual(self.look('file', id=DOC, offset=google_lookup.PART)['text'], 'the end')

    def test_only_the_to_dos_own_area(self):
        self.area = 'personal'
        with self.assertRaisesRegex(Refused, 'nothing the owner has to sign in for'):
            self.look('files', 'budget')  # that sign-in reads no files; the work one isn't asked
        self.assertEqual({p['account'] for p in self.look('contacts', 'kim')['found']}, {'home'})
        for off in ({'signals': False}, {'actions': False}, {'enabled': False}, {'shared': True}):
            with self.subTest(off):
                self.config['accounts'][1] = {k: v for k, v in self.config['accounts'][1].items() if k not in ('signals', 'actions', 'enabled', 'shared')} | off
                with self.assertRaisesRegex(Refused, 'No Google sign-in'):
                    self.look('contacts', 'kim')

    def test_a_question_that_cant_be_asked(self):
        for args in (('files',), ('contacts',), ('file', '', '../me'), ('file', '', ''), ('delete', 'x')):
            with self.subTest(args), self.assertRaises(Refused):
                self.look(*args)
        with self.assertRaisesRegex(Refused, 'nothing by that id'):
            self.look('file', id='z' * 44)

    def test_what_a_run_is_told(self):
        self.look('contacts', 'kim')
        settings = owner_settings.of(self.config)
        self.assertEqual(settings.lookups[:2], [('google', 'work'), ('google', 'home')])
        tool = lookups.tools('preparation', {'lookups': settings.lookups[:2]})[0]
        self.assertEqual(tool['parameters']['properties']['look']['enum'], ['files', 'file', 'comments', 'contacts'])
        self.assertNotIn('account_id', tool['parameters']['properties'])
        self.assertIn('not the gog command', tool['description'])
        run = SimpleNamespace(config=self.config, job='j', act=lambda name, args: getattr(self.app, name)(name, args))
        said = lookups.do(run, lookups.NAME, {'service': 'google', 'look': 'file', 'id': DOC, 'job_id': 'another'})
        self.assertIn('First line', said)
        self.assertNotIn('made-up-password', said)
        google_lookup._scopes.clear()
        self.scopes = {'work': ['gmail.readonly'], 'home': []}
        with self.assertRaises(Refused):
            self.look('contacts', 'kim')
        self.assertNotIn('google', dict(owner_settings.of(self.config).lookups))  # a sign-in for mail only: the run isn't told of it


if __name__ == '__main__':
    unittest.main()
