"""A to-do's run reads the owner's calendars live, and the code a site just mailed for the sign-in its browser is in the middle of: only in
the to-do's own area, only for that site, and the code goes nowhere but into the browser."""
import base64
import datetime as dt
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import journal_scrub  # noqa: E402
from machine.actions import DASHBOARD_ACTIONS  # noqa: E402
from machine.app import live_reads  # noqa: E402
from machine.app.docs import DocsApp  # noqa: E402
from machine.engine import codes, gate, runner  # noqa: E402
from machine.engine import tools as engine_tools  # noqa: E402
from machine.engine.kinds import KINDS, rules  # noqa: E402
from machine.engine.tools import browser, lookups, owner_settings  # noqa: E402
from machine.main import APP_MIXINS  # noqa: E402
from machine.sources.live_lookup import Refused  # noqa: E402
from machine.sources.reading import SourceError  # noqa: E402

NOW = dt.datetime(2026, 12, 24, 12, 0, tzinfo=dt.timezone.utc)


def mail(id, sender, subject, body, minutes=2):
    return {'id': id, 'threadId': id, 'labelIds': ['INBOX'], 'internalDate': str(int((NOW - dt.timedelta(minutes=minutes)).timestamp() * 1000)), 'payload': {
        'headers': [{'name': 'From', 'value': sender}, {'name': 'To', 'value': 'work@example.com'}, {'name': 'Subject', 'value': subject}],
        'mimeType': 'text/plain', 'body': {'data': base64.urlsafe_b64encode(body.encode()).decode()}}}


def meeting(title, day, attendees=(), **more):
    return {'id': title, 'summary': title, 'start': {'dateTime': f'2027-03-{day:02d}T09:00:00+01:00'}, 'end': {'dateTime': f'2027-03-{day:02d}T10:00:00+01:00'}, 'attendees': list(attendees), **more}


class Reads(live_reads.LiveReadsApp, DocsApp, unittest.TestCase):
    def setUp(self):
        self.config = {'accounts': [{'id': n + s, 'service': service, 'transport': 'gog', 'email': n + '@example.com', 'client': 'c', 'boundary': b}
                                    for n, b in (('work', 'work'), ('home', 'personal')) for s, service in (('', 'gmail'), ('-cal', 'calendar'))]}
        self.area, self.mails, self.meetings, self.asked = 'work', {}, {}, []
        self.enterContext(mock.patch('timeutil.clock', lambda: NOW))
        for place in ('gmail', 'calendar'):
            self.enterContext(mock.patch(f'machine.sources.{place}.gog_read', self.read))

    def doc_run(self, args):
        return args['job_id'], {}, {}, {'boundaries': [self.area]}

    def read(self, config, account, api, version, method, params, scope):
        self.asked.append((account['id'], method, scope))
        name = account['id'].split('-')[0]
        found = (self.mails if api == 'gmail' else self.meetings).get(name, [])
        if isinstance(found, Exception):
            raise found
        if method == 'gmail.users.getProfile':
            return {'emailAddress': account['email'], 'historyId': '1'}
        if method == 'gmail.users.messages.list':
            return {'messages': [{'id': m['id']} for m in found]}
        if method == 'gmail.users.messages.get':
            return next(m for m in found if m['id'] == params['id'])
        if method == 'calendar.calendars.get':
            return {'id': account['email'], 'timeZone': 'Europe/Brussels'}
        return {'items': found}

    # --- the calendar

    def days(self, first='2027-03-01', last='2027-03-31', query=''):
        return self.calendar_look('calendar_look', {'job_id': 'j', 'from': first, 'to': last, 'query': query})

    def test_the_calendar_far_ahead(self):
        self.meetings = {'work': [meeting('Board', 9, location='Room 1'), meeting('Skipped', 10, [{'email': 'work@example.com', 'self': True, 'responseStatus': 'declined'}]),
                                  meeting('Gone', 11, status='cancelled')],
                         'home': [meeting('Dentist', 8), meeting('Maybe', 12, transparency='transparent')]}
        found = self.days()['found']
        self.assertEqual([(e['title'], e['calendar']) for e in found], [('Busy', 'one outside this to-do’s area'), ('Board', 'work-cal')])  # of another area only when
        self.assertNotIn('Dentist', json.dumps(found))
        self.assertIn('Room 1', found[1]['text'])
        self.assertEqual([e['title'] for e in self.days(query='board')['found']], ['Board'])
        self.assertEqual({scope.rpartition('/')[2] for _, _, scope in self.asked}, {'calendar.readonly'})

    def test_when_another_area_is_busy(self):
        day = {'start': {'date': '2027-03-20'}, 'end': {'date': '2027-03-21'}}
        self.meetings = {'work': [], 'home': [meeting('Focus', 5, eventType='focusTime'), meeting('At home', 6, eventType='workingLocation'),
                                              {'id': 'b', 'summary': 'Birthday', 'eventType': 'birthday', **day}, {'id': 'l', 'summary': 'Leave', 'transparency': 'opaque', **day}]}
        self.assertEqual([e['title'] for e in self.days()['found']], ['Busy', 'Busy'])
        self.config['accounts'][3]['calendar_id'] = 'partner@example.com'  # a partner's calendar, read with the owner's sign-in
        with mock.patch('machine.app.live_reads.calendar_event', lambda *a, **k: {'title': 'Theirs', 'body': '', 'occurred_at': '2027-03-05T08:00:00+00:00',
                                                                                 'metadata': {'access': 'shared_read_only', 'attendees': []}}):
            self.assertEqual(self.days()['found'], [])

    def test_what_cant_be_asked_of_the_calendar(self):
        for first, last in (('soon', ''), ('2027-03-09', '2027-03-01'), ('2027-01-01', '2027-12-31')):
            with self.subTest(first), self.assertRaises(Refused):
                self.days(first, last)
        self.meetings = {'work': SourceError('calendar', 500), 'home': []}
        self.assertEqual(self.days()['not_read'], ['work-cal'])
        self.meetings['home'] = SourceError('calendar', 500)
        with self.assertRaisesRegex(Refused, 'no answer'):
            self.days()

    # --- the code

    def test_the_code_of_the_site_it_is_on(self):
        self.mails = {'work': [mail('1', 'Acme <no-reply@mail.acme.com>', 'Your code', 'Your verification code is 482913.'),
                               mail('2', 'Acme <no-reply@acme.com>', 'Your code', 'Your verification code is 111222.', 5),
                               mail('3', 'Bank <no-reply@bank.example>', 'Your code', 'Your verification code is 999888.', 1)]}
        found = self.signin_code('j', 'login.acme.com')
        self.assertEqual((found['code'], found['site'], 'acme.com' in found['from']), ('482913', 'acme.com', True))  # the newest of that site, never the bank's
        with self.assertRaisesRegex(Refused, 'No mail with a code for evil.example'):
            self.signin_code('j', 'evil.example')
        for host in ('sites.google.com', 'someone.github.io', '10.0.0.1', 'localhost', ''):
            with self.subTest(host), self.assertRaisesRegex(Refused, 'not one'):
                self.signin_code('j', host)

    def test_a_sender_of_another_name_that_names_the_site(self):
        self.mails = {'work': [mail('1', 'no-reply@mailer.example', 'Sign in', 'Sign in to Acme with this code\n\n482 913\n\nhttps://acme.com/help')]}
        self.assertEqual(self.signin_code('j', 'acme.com')['code'], '482 913')
        for near in ('notacme.com', 'acme.com.evil.example', 'cme.com'):
            with self.subTest(near), self.assertRaises(Refused):
                self.signin_code('j', near)

    def test_a_code_in_what_a_mail_quotes_or_passes_on(self):
        old = 'Your verification code is 482913. https://acme.com'
        self.mails = {'work': [mail('1', 'ann@else.example', 'Fwd: Your code', old), mail('2', 'ann@acme.com', 'Re: Your code', 'Thanks!\n\n> ' + old),
                               mail('3', 'ann@acme.com', 'Your code', 'Did you see this?\n\nOn Thu, 24 Dec 2026 at 11:00, Bo <bo@acme.com> wrote:\n> ' + old)]}
        with self.assertRaisesRegex(Refused, 'No mail with a code'):
            self.signin_code('j', 'acme.com')

    def test_only_new_and_only_its_own_area(self):
        self.mails = {'work': [mail('1', 'a@acme.com', 'Code', 'Your verification code is 482913.', 40)], 'home': [mail('2', 'a@acme.com', 'Code', 'Your verification code is 555666.')]}
        with self.assertRaisesRegex(Refused, 'ask again'):
            self.signin_code('j', 'acme.com')
        self.assertEqual({id for id, _, _ in self.asked}, {'work'})
        self.config['accounts'][0]['signals'] = False
        with self.assertRaisesRegex(Refused, 'No mailbox'):
            self.signin_code('j', 'acme.com')

    def test_which_codes(self):
        for text, code in (('Your verification code is 482913.', ['482913']), ('482-913 is your Acme verification code', ['482-913']), ('Verify your account\nEnter the code:\n\nG7K2M9\n', ['G7K2M9']),
                           ('Your order code is 10001. Total 2026', []), ('Hello there', [])):
            with self.subTest(text):
                self.assertEqual(live_reads.codes_in(text), code)
        self.assertEqual(journal_scrub.codes('one-time code: 1234 and security code: 567890'), ['1234', '567890'])

    def test_nothing_outside_the_app_can_ask_for_a_code(self):
        actions = {name for cls in APP_MIXINS for name in getattr(cls, 'ACTIONS', ())}
        self.assertNotIn('signin_code', actions | set(DASHBOARD_ACTIONS))
        self.assertIn('calendar_look', actions)

    # --- the run

    def run_of(self, url='https://login.acme.com/code'):
        self.mails = {'work': [mail('1', 'no-reply@acme.com', 'Your code', 'Your verification code is 482-913.')]}
        run = SimpleNamespace(config=self.config, job='j', kind=KINDS['preparation'], codes=None, browser=SimpleNamespace(tab=SimpleNamespace(url=url), chrome=None))
        run.act = lambda name, args: runner.Runner.act(SimpleNamespace(app=self), name, args)
        return run

    def test_the_code_goes_into_the_browser_and_nowhere_else(self):
        run = self.run_of()
        said = lookups.do(run, 'service_lookup', {'service': 'mail', 'look': 'code', 'query': 'bank.example'})
        self.assertNotRegex(said, '482.?913')  # the model never has it
        self.assertIn(codes.PLACE, said)
        self.assertEqual(run.browser.code, ('acme.com', '482913'))
        for text in ('482913', '482-913', 'it is 482 913.'):
            self.assertNotIn('913', codes.clean(run, text))
        self.assertEqual(codes.clean(run, {'n': 482913, 'other': 14829135, 'x': 'A482913', 'G-482913': 1}), {'n': codes.GONE, 'other': 14829135, 'x': 'A482913', codes.GONE: 1})
        kept = [engine_tools.kept(run, item) for item in ({'type': 'result', 'call': '1', 'output': said}, {'type': 'text', 'text': 'I got 482913'},
                {'type': 'call', 'id': '2', 'name': 'exec', 'arguments': '{"command": "echo 482913", "n": 482913}'},
                {'type': 'call', 'id': '3', 'name': 'browser', 'arguments': '{"action": "type", "ref": "4", "text": "482913"}'})]
        self.assertNotRegex(json.dumps(kept), '482.?913')
        json.loads(kept[2]['arguments'])
        got, steps = [], []
        run.act = lambda name, args: steps.append(args) or {'active': True}
        run.config_path, run.seen = '', SimpleNamespace(result=lambda *_: None)
        tool = SimpleNamespace(do=lambda run, name, params: got.append(params) or 'done 482913')
        with mock.patch.object(gate.policy, 'load', lambda *_, **__: SimpleNamespace(decide=lambda *_: SimpleNamespace(refused='', marks={}, awaited=False))):
            for name in ('assistant_signals', 'browser'):
                gate.call(run, 'c', name, json.dumps({'action': 'x', 'body': 'code 482913'}), tool)
        self.assertEqual([p['body'] for p in got], ['code ' + codes.GONE, 'code ' + codes.PLACE])
        self.assertNotIn('482913', json.dumps(steps))

    def test_the_browser_puts_it_only_on_its_own_site(self):
        at = {}
        here = browser.Browser({}, SimpleNamespace(), lambda: False)
        here.chrome = SimpleNamespace(origin=lambda tab, ref: at['origin'])
        self.assertEqual(here.coded(None, 1, 'hello'), 'hello')
        with self.assertRaisesRegex(browser.Trouble, 'no sign-in code'):
            here.coded(None, 1, codes.PLACE)
        here.code = 'acme.com', '482913'
        at['origin'] = 'https://login.acme.com'
        self.assertEqual([here.coded(None, 1, t) for t in (codes.PLACE, codes.PLACE + '[1]', codes.PLACE + '[6]', codes.PLACE + '[7]')], ['482913', '4', '3', ''])
        for origin in ('https://evil.example', 'http://acme.com', 'https://acme.com.evil.example', 'null', ''):  # the frame the field is in, not the tab
            at['origin'] = origin
            with self.subTest(origin), self.assertRaisesRegex(browser.Trouble, 'another site'):
                here.coded(None, 1, codes.PLACE)

    def test_only_with_the_page_open(self):
        for url in ('', 'http://acme.com', 'about:blank'):
            with self.subTest(url), self.assertRaisesRegex(Refused, 'Open that page'):
                lookups.do(self.run_of(url), 'service_lookup', {'service': 'mail', 'look': 'code'})
        run = self.run_of()
        run.browser = None
        with self.assertRaises(Refused):
            lookups.do(run, 'service_lookup', {'service': 'mail', 'look': 'code'})

    def test_what_a_run_is_told(self):
        with tempfile.TemporaryDirectory() as folder:
            settings = owner_settings.of({**self.config, 'openclaw_config': os.path.join(folder, 'none.json')})
        self.assertEqual(settings.lookups, [('calendar', 'work-cal'), ('calendar', 'home-cal'), ('mail', 'work'), ('mail', 'home')])
        tool = lookups.tools('preparation', {'lookups': settings.lookups})[0]
        self.assertEqual(tool['parameters']['properties']['service']['enum'], ['calendar', 'mail'])
        self.assertNotIn('account_id', tool['parameters']['properties'])
        settings.lookups = [('mail', 'work')]
        settings.off = lambda name: name == 'browser'
        self.assertEqual(lookups.tools('preparation', settings), [])
        rules_file = (ROOT / 'PREPARATION.md').read_text(encoding='utf-8')
        self.assertNotIn('gog', rules.fitting(rules_file, {'exec', 'browser'}))
        self.assertIn('- When an attachment comes back incomplete, read the raw message', rules.fitting(rules_file, {'exec', 'browser'} | rules.lent(SimpleNamespace(lends=[SimpleNamespace(key='gog')]))))
        line = "\n- Files of any kind in the Google Drive of this to-do's area: gog -a <account email> --readonly drive search '<words>'. More."
        self.assertEqual(rules.start('A' + line + '\n- B', SimpleNamespace(lookups=[('google', 'work')])), 'A\n- B')
        self.assertIn('gog', rules.start('A' + line, SimpleNamespace(lookups=[('mail', 'work')])))


if __name__ == '__main__':
    unittest.main()
