"""LinkedIn connection requests through the reader (integrations/linkedin_inbox.py invite, relationship, verify-invite):
the in-page script against a made-up LinkedIn, and the reader's log, idempotency and dry run. No live calls: nothing here
reaches LinkedIn."""
import importlib.util
import io
import json
import shutil
import subprocess
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

READER = Path(__file__).resolve().parent.parent / 'integrations' / 'linkedin_inbox.py'
spec = importlib.util.spec_from_file_location('linkedin_inbox_invite', READER)
reader = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reader)

ME = 'urn:li:fs_miniProfile:ME'
ADA = 'urn:li:fsd_profile:ADA'

FAKE = r"""
// LinkedIn as the invite script sees it: /me, the profile lookup, and the request itself, from a fixture.
const [fixture, script] = process.argv.slice(-2), F = JSON.parse(fixture), asked = [];
globalThis.location = {host: 'www.linkedin.com'};
globalThis.document = {readyState: 'complete', cookie: F.signedOut ? '' : 'JSESSIONID="ajax:1"'};
globalThis.fetch = async (u, o) => {
  asked.push({url: u, method: (o && o.method) || 'GET', body: o && o.body ? JSON.parse(o.body) : null});
  const json = (status, j) => ({ok: status < 400, status, redirected: false, url: u, json: async () => j, text: async () => JSON.stringify(j)});
  if (u === '/voyager/api/me') return json(200, {data: {'*miniProfile': F.me}});
  if (u.startsWith('/voyager/api/identity/dash/profiles')) return json(200, {included: F.included});
  if (u === '/voyager/api/voyagerRelationshipsDashMemberRelationships/urn%3Ali%3Afsd_memberRelationship%3AADA')
    return F.union ? json(200, {data: {memberRelationshipUnion: F.union}, included: []}) : json(500, {});
  if (o && o.method === 'POST') {
    if (F.post === 'throw') throw Error('network down');
    if (F.post === 'checkpoint') return {ok: true, status: 200, redirected: true, url: 'https://www.linkedin.com/checkpoint/challenge/x', text: async () => '<html>'};
    return {ok: F.post.status < 400, status: F.post.status, redirected: false, url: u, text: async () => F.post.body};
  }
  return json(404, {});
};
eval(script)().then(r => console.log(JSON.stringify({r, asked})));
"""


# As LinkedIn answers (12-16): connected and invited are references, and nobody yet is a NoInvitation
CONNECTED = {'*connection': 'urn:li:fsd_connection:ADA'}
INVITED = {'noConnection': {'memberDistance': 'DISTANCE_2', 'invitationUnion': {'*invitation': 'urn:li:fsd_invitation:77'}}}
NEITHER = {'noConnection': {'memberDistance': 'DISTANCE_2', 'invitationUnion': {'noInvitation': {'targetInvitee': ADA}}}}


def profile(**extra):
    return {'$type': 'com.linkedin.voyager.dash.identity.profile.Profile', 'entityUrn': ADA, 'publicIdentifier': 'ada-example',
            'firstName': 'Ada', 'lastName': 'Example', 'headline': 'Engineer', **extra}


@unittest.skipUnless(shutil.which('node'), 'node is not installed')
class InviteScript(unittest.TestCase):
    def run_js(self, send, post=None, included=None, profile_slug='Ada-Example', note='Hi Ada', **fixture):
        params = {'profile': profile_slug, 'note': note, 'send': send, 'url': reader.INVITE_URL}
        F = {'me': ME, 'included': [profile()] if included is None else included, 'post': post or {'status': 201, 'body': '{}'}, 'union': NEITHER, **fixture}
        out = subprocess.run(['node', '-e', FAKE, '--', json.dumps(F), reader.INVITE_JS.replace('__PARAMS__', json.dumps(params))],
                             capture_output=True, text=True, timeout=60)
        self.assertEqual(out.returncode, 0, out.stderr)
        got = json.loads(out.stdout)
        return got['r'], [a for a in got['asked'] if a['method'] == 'POST']

    def test_preview_resolves_the_profile_and_writes_nothing(self):
        res, posts = self.run_js(False)
        self.assertEqual(res['preview'], {'slug': 'ada-example', 'member': ADA, 'first': 'Ada', 'name': 'Ada Example', 'headline': 'Engineer', 'relationship': None})
        self.assertEqual(posts, [])

    def test_one_request_with_the_member_and_the_note(self):
        res, posts = self.run_js(True, post={'status': 201, 'body': '{"data":{"invitationUrn":"urn:li:fsd_invitation:77"}}'})
        self.assertEqual((res['sent'], res['invitation']), ('sent', 'urn:li:fsd_invitation:77'))
        self.assertEqual(len(posts), 1)
        self.assertEqual(posts[0]['url'], reader.INVITE_URL)
        self.assertEqual(posts[0]['body'], {'invitee': {'inviteeUnion': {'memberProfile': ADA}}, 'customMessage': 'Hi Ada'})
        _, posts = self.run_js(True, note='')
        self.assertNotIn('customMessage', posts[0]['body'])

    def test_already_connected_or_invited_is_skipped_without_a_request(self):
        for union, reason in ((CONNECTED, 'already-connected'), (INVITED, 'already-invited'), ({'connection': {'createdAt': 1}}, 'already-connected')):
            res, posts = self.run_js(True, union=union)
            self.assertEqual((res['sent'], res['reason'], posts), ('skipped', reason, []))

    def test_the_preview_says_connected_invited_or_neither(self):
        for union, expected in ((CONNECTED, 'connected'), (INVITED, 'invited'), (NEITHER, None)):
            self.assertEqual(self.run_js(False, union=union)[0]['preview']['relationship'], expected)

    def test_a_link_with_linkedins_own_id_is_that_member(self):
        self.assertEqual(self.run_js(False, profile_slug='ADA')[0]['preview']['slug'], 'ada-example')
        self.assertEqual(self.run_js(False, profile_slug='ada')[0], {'error': 'no-match'})  # its capitals count

    def test_an_answer_that_does_not_say_is_no_not_connected(self):
        # taken as "not connected", the message after an accept was left out and the person ended as done
        for union, error in ((None, 'query-failed'), ({}, 'odd-answer'), ({'other': {}}, 'odd-answer')):
            res, posts = self.run_js(True, union=union)
            self.assertEqual((res['error'], 'sent' in res, posts), (error, False, []))

    def test_linkedins_answers(self):
        cases = [({'status': 400, 'body': '{"code":"CANT_RESEND_YET"}'}, ('skipped', 'already-invited', None)),
                 ({'status': 400, 'body': '{"message":"You are already connected"}'}, ('skipped', 'already-connected', None)),
                 ({'status': 429, 'body': '{}'}, ('failed', None, 'limit')),
                 ({'status': 400, 'body': '{"code":"FUSE_LIMIT_EXCEEDED"}'}, ('failed', None, 'limit')),
                 ({'status': 401, 'body': '{}'}, ('failed', None, 'signed-out')),
                 ({'status': 422, 'body': '{}'}, ('failed', None, None)),
                 ({'status': 503, 'body': ''}, ('uncertain', None, None)),
                 ('throw', ('uncertain', None, None)),
                 ('checkpoint', ('uncertain', None, 'security-check'))]
        for post, expected in cases:
            res, posts = self.run_js(True, post=post)
            self.assertEqual((res['sent'], res.get('reason'), res.get('error')), expected, post)
            self.assertEqual(len(posts), 1)

    def test_no_profile_or_signed_out(self):
        self.assertEqual(self.run_js(True, included=[])[0]['error'], 'no-match')
        self.assertEqual(self.run_js(True, signedOut=True)[0]['error'], 'signed-out')
        res, posts = self.run_js(True, me='')
        self.assertEqual((res['error'], posts), ('signed-out', []))


def args(**kw):
    return type('Args', (), {'profile': 'ada-example', 'note': 'Hi Ada', 'token': 'seq:1:invite', 'yes': True, 'json': True, **kw})()


class InviteCommand(unittest.TestCase):
    """The reader around the script: preview, one logged write per token, dry run."""
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.log = Path(tmp.name) / 'sends.jsonl'
        for p in (patch.object(reader, 'SENDS_LOG', self.log), patch.object(reader, 'with_tab', lambda url, fn: fn('T1'))):
            p.start()
            self.addCleanup(p.stop)
        self.preview = {'slug': 'ada-example', 'member': ADA, 'name': 'Ada Example', 'headline': None, 'relationship': None}
        self.calls = []

    def fake(self, outcome):
        def evaluate(label, js, *_, **__):
            sent = json.loads(js.split('const P = ', 1)[1].split(';\n', 1)[0])['send']
            self.calls.append(sent)
            return outcome if sent else {'preview': self.preview}
        return evaluate

    def invite(self, outcome, env=None, **kw):
        out = io.StringIO()
        with patch.object(reader, 'evaluate', self.fake(outcome)), patch.dict('os.environ', env or {}), redirect_stdout(out):
            reader.cmd_invite(args(**kw))
        return json.loads(out.getvalue())

    def entries(self):
        return [json.loads(line) for line in self.log.read_text().splitlines()] if self.log.exists() else []

    def test_preview_only_without_yes(self):
        self.assertEqual(self.invite(None, yes=False)['preview']['name'], 'Ada Example')
        self.assertEqual((self.calls, self.entries()), ([False], []))

    def test_sends_once_and_a_token_is_never_used_twice(self):
        res = self.invite({'sent': 'sent', 'status': 201, 'target': self.preview, 'invitation': 'urn:li:fsd_invitation:1'})
        self.assertEqual(res['sent'], 'sent')
        self.assertEqual([(e['result'], e['kind']) for e in self.entries()], [('intent', 'invite'), ('sent', 'invite')])
        with patch.object(reader, 'evaluate', self.fake({'sent': 'sent'})), self.assertRaises(reader.Fail):
            reader.cmd_invite(args())
        self.assertEqual(self.calls, [False, True])

    def test_an_uncertain_invite_is_never_retried(self):
        with self.assertRaises(SystemExit):
            self.invite({'sent': 'uncertain', 'target': self.preview})
        with patch.object(reader, 'evaluate', self.fake({'sent': 'sent'})), self.assertRaises(reader.Fail):
            reader.cmd_invite(args())

    def test_dry_run_resolves_and_logs_but_writes_nothing(self):
        res = self.invite({'sent': 'sent'}, env={'LINKEDIN_INBOX_DRY_RUN': '1'})
        self.assertEqual((res['sent'], self.calls), ('dry-run', [False]))
        self.assertEqual([e['result'] for e in self.entries()], ['dry-run'])

    def test_a_long_note_is_refused_before_the_browser(self):
        with self.assertRaises(reader.Fail):
            self.invite({'sent': 'sent'}, note='x' * (reader.NOTE_MAX + 1))
        self.assertEqual(self.calls, [])

    def test_send_has_the_same_dry_run(self):
        out = io.StringIO()
        evaluate = lambda label, js, *_: {'preview': {'recipientUrn': ADA, 'name': 'Ada Example'}}
        a = type('Args', (), {'text': 'Thanks', 'token': 'seq:1:dm1', 'yes': True, 'json': True, 'to': None, 'profile': 'ada-example', 'conversation': None})()
        with patch.object(reader, 'evaluate', evaluate), patch.dict('os.environ', {'LINKEDIN_INBOX_DRY_RUN': '1'}), redirect_stdout(out):
            reader.cmd_send(a)
        self.assertEqual(json.loads(out.getvalue())['sent'], 'dry-run')
        self.assertEqual([e['result'] for e in self.entries()], ['dry-run'])


class Relationship(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.log = Path(tmp.name) / 'sends.jsonl'
        p = patch.object(reader, 'SENDS_LOG', self.log)
        p.start()
        self.addCleanup(p.stop)
        self.page = {'connections': [{'name': 'Ada Example', 'slug': 'ada-example', 'member': 'ADA', 'connected_at': 1794400000000},
                                     {'name': 'Grace Example', 'slug': 'grace-new-slug', 'member': 'GRACE', 'connected_at': 1794300000000}]}

    def log_lines(self, *entries):
        self.log.write_text(''.join(json.dumps(e) + '\n' for e in entries))

    def test_one_read_answers_every_pending_profile(self):
        # Grace changed her link since the invite: the member it recorded still matches.
        self.log_lines({'token': 't-g', 'kind': 'invite', 'result': 'sent', 'to': {'slug': 'grace-old', 'member': 'urn:li:fsd_profile:GRACE'}})
        with patch.object(reader, 'run', return_value=self.page) as run:
            got = reader.connected(['Ada-Example', 'grace-old', 'bob-example'])
        self.assertEqual(run.call_count, 1)
        self.assertEqual(run.call_args.args[0], 'connections')
        self.assertEqual(got, {'Ada-Example': {'connected': True, 'connected_at': 1794400000000},
                               'grace-old': {'connected': True, 'connected_at': 1794300000000}, 'bob-example': {'connected': False}})

    def test_more_connections_than_a_page_since_the_last_look(self):
        """After a long pause: back to when they were last looked for, never further, and at most a few pages."""
        page = lambda n: {'connections': [{'name': 'X', 'slug': f'x{n}-{i}', 'member': f'X{n}{i}', 'connected_at': 5000 - 1000 * n - i} for i in range(40)], 'more': True}  # noqa: E731
        third = page(2)
        third['connections'][3]['slug'] = 'ada-example'
        for since, pages, found in ((1500, 3, True), (3970, 2, False), (None, 1, False)):
            with patch.object(reader, 'run', side_effect=[page(0), page(1), third, page(3), page(4), page(5)]) as run:
                self.assertEqual(reader.connected(['ada-example'], since)['ada-example']['connected'], found)
            self.assertEqual([c.kwargs['start'] for c in run.call_args_list], [40 * n for n in range(pages)])
        with patch.object(reader, 'run', side_effect=[{**page(0), 'connections': page(0)['connections']} for _ in range(9)]) as run:
            reader.connected(['nobody'], 1)
        self.assertEqual(run.call_count, reader.CONNECTED_PAGES)

    def verify(self, token):
        out = io.StringIO()
        with patch.object(reader, 'run', return_value=self.page) as run, redirect_stdout(out):
            reader.cmd_verify_invite(type('Args', (), {'token': token})())
        return json.loads(out.getvalue()), run.call_count

    def test_verify_invite(self):
        self.log_lines({'token': 'a', 'kind': 'invite', 'result': 'intent', 'to': {'slug': 'x'}},
                       {'token': 'a', 'kind': 'invite', 'result': 'sent', 'to': {'slug': 'x'}},
                       {'token': 'b', 'kind': 'invite', 'result': 'intent', 'to': {'slug': 'ada-example'}},
                       {'token': 'b', 'kind': 'invite', 'result': 'uncertain', 'to': {'slug': 'ada-example'}},
                       {'token': 'c', 'kind': 'invite', 'result': 'intent', 'to': {'slug': 'bob-example'}},
                       {'token': 'd', 'kind': 'invite', 'result': 'skipped', 'reason': 'already-invited', 'to': {'slug': 'y'}})
        self.assertEqual(self.verify('a'), ({'found': True, 'result': 'sent', 'reason': None, 'via': 'log'}, 0))
        self.assertEqual(self.verify('b'), ({'found': True, 'result': 'connected', 'via': 'connections'}, 1))
        self.assertEqual(self.verify('c'), ({'found': False, 'attempted': True, 'checkable': False}, 1))
        self.assertEqual(self.verify('d')[0]['reason'], 'already-invited')
        self.assertEqual(self.verify('zz'), ({'found': False, 'attempted': None, 'history_damaged': False}, 0))



MESSAGE = r"""
const [answer, script] = process.argv.slice(-2), A = JSON.parse(answer);
globalThis.location = {host: 'www.linkedin.com', origin: 'https://www.linkedin.com', pathname: '/robots.txt'};
globalThis.document = {readyState: 'complete', cookie: 'JSESSIONID="ajax:1"'};
const json = (j) => ({ok: true, status: 200, redirected: false, url: '', headers: new Headers({'content-type': 'application/json'}), json: async () => j, text: async () => JSON.stringify(j)});
const page = {ok: true, status: 200, redirected: true, url: 'https://www.linkedin.com/checkpoint/challenge/x', headers: new Headers({'content-type': 'text/html'}),
  json: async () => JSON.parse('<html>'), text: async () => '<html>'};
globalThis.fetch = async (u, o) => {
  if (o && o.method === 'POST') return A.refused ? {...json({}), ok: false, status: A.refused} : A.post === 'checkpoint' ? page : A.post === 'page' ? {...page, redirected: false, url: u} : json(A.post);
  if (A.read === 'checkpoint') return page;
  if (u === '/voyager/api/me') return json({data: {'*miniProfile': 'urn:li:fs_miniProfile:ME'}});
  return json({included: [{entityUrn: 'urn:li:fsd_profile:ADA', publicIdentifier: 'ada-example', firstName: 'Ada', lastName: 'Example'}]});
};
eval(script)().then(r => console.log(JSON.stringify(r)));
"""


@unittest.skipUnless(shutil.which('node'), 'node is not installed')
class MessageScript(unittest.TestCase):
    """A message is sent only when LinkedIn's answer names the message."""

    def run_js(self, profile='ada-example', **answer):
        params = {'which': '', 'profile': profile, 'conversation': '', 'text': 'Hi', 'token': 't', 'send': True, 'ids': {}}
        out = subprocess.run(['node', '-e', MESSAGE, '--', json.dumps(answer), reader.SEND_JS.replace('__PARAMS__', json.dumps(params))],
                             capture_output=True, text=True, timeout=60)
        self.assertEqual(out.returncode, 0, out.stderr)
        return json.loads(out.stdout)

    def test_a_check_or_a_page_after_the_write_is_unclear(self):
        got = self.run_js(post='checkpoint')
        self.assertEqual((got['sent'], got['error']), ('uncertain', 'security-check'))
        self.assertEqual(self.run_js(post='page')['sent'], 'uncertain')
        self.assertEqual(self.run_js(post={'value': {}})['sent'], 'uncertain')
        self.assertEqual(self.run_js(post={'value': {'entityUrn': 'urn:li:msg_message:(urn:li:fsd_profile:ME,1)'}})['sent'], 'sent')

    def test_too_many_or_signed_out_is_about_the_account_not_the_person(self):
        said = {code: self.run_js(refused=code) for code in (429, 401, 403)}
        self.assertEqual([(s['sent'], s.get('error')) for s in said.values()], [('failed', 'limit'), ('failed', 'signed-out'), ('failed', None)])

    def test_a_profile_link_is_the_same_in_capitals_as_for_an_invite(self):
        self.assertEqual(self.run_js(profile='Ada-Example', post={'value': {'entityUrn': 'urn:li:msg_message:(urn:li:fsd_profile:ME,1)'}})['sent'], 'sent')

    def test_a_link_with_linkedins_own_id_finds_that_member(self):
        self.assertEqual(self.run_js(profile='ADA', post={'value': {'entityUrn': 'urn:li:msg_message:(urn:li:fsd_profile:ME,1)'}})['sent'], 'sent')
        self.assertEqual(self.run_js(profile='ADB'), {'error': 'no-match'})

    def test_a_check_before_the_write_is_named(self):
        self.assertEqual(self.run_js(read='checkpoint')['error'], 'security-check')


class Receipt(unittest.TestCase):
    """What the send log knows of a send id, without the browser."""

    def receipt(self, *results):
        with tempfile.TemporaryDirectory() as tmp, patch.object(reader, 'SENDS_LOG', Path(tmp, 'sends.jsonl')), \
                patch.object(reader, 'with_tab', side_effect=AssertionError('no browser')), redirect_stdout(io.StringIO()) as out:
            for result in results:
                reader.log_send({'token': 'a', 'result': result, 'text': 'Hi'})
            reader.cmd_receipt(type('A', (), {'token': 'a'}))
        return json.loads(out.getvalue())

    def test_sent_unclear_and_unknown(self):
        self.assertEqual(self.receipt()['sent'], None)
        self.assertEqual(self.receipt('intent')['sent'], 'uncertain')
        self.assertEqual(self.receipt('intent', 'uncertain')['sent'], 'uncertain')
        self.assertEqual(self.receipt('intent', 'failed')['sent'], None)
        got = self.receipt('intent', 'sent')
        self.assertEqual((got['sent'], got['text'], bool(got['at'])), ('sent', 'Hi', True))

    def test_the_owner_sends_an_unclear_one_again_but_never_one_that_went(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(reader, 'SENDS_LOG', Path(tmp, 'sends.jsonl')):
            for result in ('intent', 'uncertain', 'intent', 'reply-not-written'):
                reader.log_send({'token': 't', 'result': result})
            self.assertEqual(reader.prior_send('t')['result'], 'uncertain')
            self.assertIsNone(reader.prior_send('t', True))
            reader.log_send({'token': 't', 'result': 'sent'})
            self.assertEqual(reader.prior_send('t', True)['result'], 'sent')

    def test_a_check_after_the_write_is_printed_as_unclear_never_as_a_refused_read(self):
        answers = iter(({'preview': {'name': 'Ada'}}, {'sent': 'uncertain', 'error': 'security-check', 'target': {'name': 'Ada'}}))
        a = type('A', (), {'text': 'Hi', 'token': 'b', 'yes': True, 'to': None, 'profile': 'ada-example', 'conversation': None, 'json': True})
        with tempfile.TemporaryDirectory() as tmp, patch.object(reader, 'SENDS_LOG', Path(tmp, 'sends.jsonl')), patch.object(reader, 'load_ids', return_value={}), \
                patch.object(reader, 'dry_run', return_value=False), patch.object(reader, 'with_tab', side_effect=lambda url, go: go('tab')), \
                patch.object(reader, 'evaluate_when_ready', side_effect=lambda *_: next(answers)), patch.object(reader, 'evaluate', side_effect=lambda *_, **__: next(answers)), \
                redirect_stdout(io.StringIO()) as out:
            with self.assertRaises(SystemExit) as stopped:
                reader.send_locked(a)
            self.assertEqual(reader.prior_send('b')['result'], 'uncertain')
        self.assertEqual((stopped.exception.code, json.loads(out.getvalue())['error']), (4, 'security-check'))


if __name__ == '__main__':
    unittest.main()
