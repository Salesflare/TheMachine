"""LinkedIn's session cookie ends with the browser while the sign-in stays: reading, a message, a reply, a reaction and an
invite each bring it back once, before anything is sent. The reader's own scripts run (in node) against a made-up
LinkedIn; nothing here reaches a browser or LinkedIn."""
import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from integrations import linkedin_inbox as reader

ME = 'urn:li:fsd_profile:ME'
CONV = f'urn:li:msg_conversation:({ME},2-ABC==)'
MSG = f'urn:li:msg_message:({ME},2-M1==)'
ADA = 'urn:li:fsd_profile:ADA'

# One script in one page: where the tab is and its cookie come in, the script's answer and what it asked come out.
PAGE = r"""
const [state, script] = process.argv.slice(-2), S = JSON.parse(state), asked = [];
globalThis.location = {host: S.host, origin: 'https://' + S.host, pathname: S.path};
globalThis.document = {readyState: 'complete', cookie: S.cookie ? 'lang=x; JSESSIONID="ajax:1"' : 'lang=x'};
globalThis.fetch = async (u, o = {}) => {
  asked.push((o.method || 'GET') + ' ' + u.split('?')[0]);
  const answer = (status, j) => ({ok: status < 400, status, redirected: false, url: u, headers: {get: () => 'application/json'},
                                  json: async () => j, text: async () => JSON.stringify(j)});
  if (S.refused) return answer(401, {});
  if (o.method === 'POST') return answer(S.post || 200, {entityUrn: 'urn:li:msg_message:sent'});
  if (u === '/voyager/api/me') return answer(200, {data: {'*miniProfile': 'urn:li:fs_miniProfile:ME'}});
  if (u.includes('/graphql')) return answer(200, {data: {data: {messengerConversationsByCategory: {metadata: {}}}}, included: [
    {$type: 'com.linkedin.messenger.Conversation', entityUrn: S.conversation, title: 'Ada Example', categories: ['INBOX']}]});
  if (u.includes('/dash/profiles')) return answer(200, {included: [{entityUrn: S.person, publicIdentifier: 'ada-example', firstName: 'Ada', lastName: 'Example'}]});
  return answer(200, {data: {memberRelationshipUnion: {noConnection: {}}}});
};
Promise.resolve(eval(script)()).then(r => console.log(JSON.stringify({r, asked})));
"""


@unittest.skipUnless(shutil.which('node'), 'node is not installed')
class CookieBack(unittest.TestCase):
    def setUp(self):
        folder = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.enterContext(patch.dict(os.environ, {'LINKEDIN_INBOX_DRY_RUN': ''}))
        for name, value in (('CDP', 'http://127.0.0.1:1'), ('OPEN_TABS', folder / 'tabs'), ('SENDS_LOG', folder / 'sends.jsonl'),
                            ('IDS_FILE', folder / 'ids.json'), ('FEED_SECONDS', .1), ('BACK_SECONDS', .1)):
            self.enterContext(patch.object(reader, name, value, create=True))
        self.enterContext(patch.object(reader, 'lease', return_value=subprocess.CompletedProcess([], 0, '', '')))
        cdp = reader.browser_cdp
        for name, fn in (('navigate', self.navigate), ('evaluate', self.evaluate), ('close_tab', self.close),
                         ('open_background_tab', lambda *_, **__: 'T1')):
            self.enterContext(patch.object(cdp, name, side_effect=fn))
        self.enterContext(patch.object(cdp, '_http', return_value=[]))
        self.site('back')

    def site(self, feed, **state):
        """What LinkedIn does when the feed opens: 'back' (signed in, the cookie comes), 'sign-in', 'checkpoint',
        'no-cookie' or 'down'."""
        self.feed, self.visits, self.asked, self.closed = feed, [], [], 0
        self.state = {'host': '', 'path': 'blank', 'cookie': False, 'conversation': CONV, 'person': ADA, **state}

    def navigate(self, base, target, url, timeout=60, *, wait_for_commit=False):
        path = url.removeprefix('https://www.linkedin.com')
        self.visits.append(path)
        self.state.update(host='www.linkedin.com', path=path)
        if path == '/feed/':
            to, cookie = {'back': ('/feed/', True), 'sign-in': ('/uas/login', True), 'checkpoint': ('/checkpoint/challenge/AB', True),
                          'no-cookie': ('/feed/', False), 'down': ('/', False)}[self.feed]
            self.state.update(path=to, cookie=cookie, **({'host': 'chromewebdata'} if self.feed == 'down' else {}))

    def evaluate(self, base, target, js, timeout_ms):
        out = subprocess.run(['node', '-e', PAGE, '--', json.dumps(self.state), js], capture_output=True, text=True, timeout=60)
        self.assertEqual(out.returncode, 0, out.stderr)
        got = json.loads(out.stdout)
        self.asked += got['asked']
        return got['r']

    def close(self, *_, **__):
        self.closed += 1

    def command(self, name, *args, stdin=''):
        """The reader's own command line: (exit code, JSON or None, stderr)."""
        out, err, code = io.StringIO(), io.StringIO(), 0
        with patch.object(sys, 'argv', ['linkedin-inbox', name, *args]), patch.object(sys, 'stdin', io.StringIO(stdin)), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                reader.main()
            except SystemExit as e:
                code = e.code
        return code, json.loads(out.getvalue()) if out.getvalue() else None, err.getvalue()

    def reply(self, token='r1'):
        return self.command('reply', '--conversation', CONV, '--send-id', token, '--yes', stdin='Fixture')[1]

    def react(self, token='e1'):
        return self.command('react', '--conversation', CONV, '--message', MSG, '--emoji', '👍', '--send-id', token, '--yes')[1]

    def send(self, token='s1'):
        return self.command('send', '--conversation', CONV, '--text', 'Fixture', '--send-id', token, '--yes', '--json')

    def invite(self, token='i1'):
        return self.command('invite', '--profile', 'ada-example', '--send-id', token, '--yes', '--json')

    def posts(self):
        return [a for a in self.asked if a.startswith('POST')]

    def results(self):
        return [json.loads(line)['result'] for line in reader.SENDS_LOG.read_text().splitlines()]

    def test_reading_opens_the_feed_once_and_reads(self):
        code, found, err = self.command('list', '--json')
        self.assertEqual((code, [c['with'] for c in found or []]), (0, ['Ada Example']), err)
        self.assertEqual(self.visits, ['/robots.txt', '/feed/', '/robots.txt'])
        self.assertEqual((self.posts(), self.closed), ([], 1))

    def test_with_the_cookie_the_feed_is_never_opened(self):
        self.site('back', cookie=True)
        self.assertEqual(self.command('list', '--json')[0], 0)
        self.assertEqual(self.reply()['sent'], 'sent')
        self.assertNotIn('/feed/', self.visits)

    def test_every_send_goes_out_exactly_once(self):
        for send in (self.reply, self.react, lambda: self.send()[1], lambda: self.invite()[1]):
            self.site('back')
            reader.SENDS_LOG.unlink(missing_ok=True)
            reader.reply_ledger().unlink(missing_ok=True)
            self.assertEqual((send() or {}).get('sent'), 'sent')
            self.assertEqual(len(self.posts()), 1)
            self.assertEqual(self.visits.count('/feed/'), 1)
            self.assertEqual(self.results(), ['intent', 'sent'])
            send()  # the same send id again: nothing goes
            self.assertEqual(len(self.posts()), 1)

    def test_an_unclear_send_after_the_cookie_came_back_is_not_tried_again(self):
        for send in (self.reply, self.react):
            self.site('back', post=503)
            reader.reply_ledger().unlink(missing_ok=True)
            self.assertEqual(send()['sent'], 'uncertain')
            self.assertEqual((len(self.posts()), self.visits.count('/feed/')), (1, 1))

    def test_a_page_that_changes_during_a_send_is_unclear_and_never_tried_again(self):
        """Straight in the browser as through OpenClaw's command: the write may have landed."""
        for name, send in (('reply', self.reply), ('react', self.react), ('send', lambda: self.send()[1]), ('invite', lambda: self.invite()[1])):
            with self.subTest(name):
                self.site('back', cookie=True)
                reader.SENDS_LOG.unlink(missing_ok=True)
                reader.reply_ledger().unlink(missing_ok=True)
                plain = self.evaluate

                def gone(base, target, js, timeout_ms):
                    got = plain(base, target, js, timeout_ms)
                    if self.posts():
                        raise reader.browser_cdp.CdpError('Runtime.evaluate failed: Execution context was destroyed.')
                    return got
                with patch.object(reader.browser_cdp, 'evaluate', side_effect=gone):
                    self.assertEqual((send() or {}).get('sent'), 'uncertain')
                    self.assertEqual((len(self.posts()), self.results()), (1, ['intent'] if name in ('reply', 'react') else ['intent', 'uncertain']))  # an intent alone counts as unclear too
                    send()  # the same send id again: nothing goes
                    self.assertEqual(len(self.posts()), 1)

    def every(self, feed):
        """Each of the five in a browser that just restarted, with that feed: what each says, in order."""
        said = []
        for run in (lambda: self.command('list', '--json')[2], lambda: self.send()[2], lambda: self.invite()[2],
                    lambda: self.reply()['code'], lambda: self.react()['code']):
            self.site(feed)
            said.append(run())
            self.assertEqual((self.visits.count('/feed/'), self.asked, self.closed), (1, [], 1))  # once, nothing asked, its tab gone
        return said

    def test_really_signed_out(self):
        for feed in ('sign-in', 'no-cookie'):  # its sign-in page sets the cookie too
            with self.subTest(feed):
                *errors, reply, react = self.every(feed)
                for err in errors:
                    self.assertIn('signed out', err)
                self.assertEqual((reply, react), ('signed-out', 'signed-out'))

    def test_a_security_check_stays_one(self):
        *errors, reply, react = self.every('checkpoint')
        for err in errors:
            self.assertIn('security check', err)
            self.assertNotIn('signed out', err)
        self.assertEqual((reply, react), ('security-check', 'security-check'))

    def test_a_401_is_signed_out_without_opening_the_feed(self):
        self.site('back', cookie=True, refused=True)
        self.assertIn('signed out', self.command('list', '--json')[2])
        self.assertEqual(self.reply()['code'], 'signed-out')
        self.assertNotIn('/feed/', self.visits)

    def test_a_401_after_the_cookie_came_back_ends_it(self):
        self.site('back', refused=True)
        self.assertIn('signed out', self.command('list', '--json')[2])
        self.assertEqual(self.visits.count('/feed/'), 1)

    def test_a_feed_that_does_not_load_is_not_called_signed_out(self):
        self.site('down')
        err = self.command('list', '--json')[2]
        self.assertIn('in time', err)
        self.assertNotIn('signed out', err)
        self.assertEqual(self.reply()['code'], 'browser')
        self.assertEqual(self.posts(), [])


if __name__ == '__main__':
    unittest.main()
