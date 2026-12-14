"""The Machine for Chrome (extension/): its own Node tests pass (what leaves the browser, the queue, pairing, browsing
for the Machine), and its manifests ask for no more than the store listing says (extension/STORE.md): storage and
alarms; in Chrome debugger, tabs, tabGroups and declarativeNetRequest for the tabs it opens for the Machine (control.js; Firefox has no
debugger); history only when the person turns on Share browser history (optional), the hosted Machines' addresses, any
other only when the owner pairs with it, never incognito, no web page that can message it, never code from elsewhere."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import unittest

EXTENSION = Path(__file__).resolve().parent.parent / 'extension'

ROOT = EXTENSION.parent


class Extension(unittest.TestCase):
    @unittest.skipUnless(shutil.which('node'), 'needs node')
    def test_its_own_tests_pass(self):
        files = sorted(str(p.relative_to(EXTENSION)) for p in (EXTENSION / 'tests').glob('*.test.js'))
        self.assertTrue(files)
        # Explicit files: node 24 (CI) takes a directory argument as a module to run, not a folder of tests
        run = subprocess.run(['node', '--test', *files], cwd=EXTENSION, capture_output=True, text=True, timeout=120)
        self.assertEqual(run.returncode, 0, run.stdout[-3000:] + run.stderr[-2000:])

    def test_the_manifests_ask_for_the_least(self):
        for name in ('manifest.json', 'manifest.firefox.json'):
            with self.subTest(name):
                manifest = json.loads((EXTENSION / name).read_text())
                self.assertEqual(manifest['manifest_version'], 3)
                # browsing's (control.js PERMISSIONS: the update asks once to accept them); Firefox: history only
                self.assertEqual(sorted(manifest['permissions']),
                                 ['alarms', 'debugger', 'declarativeNetRequest', 'storage', 'tabGroups', 'tabs', 'webNavigation'] if name == 'manifest.json' else ['alarms', 'storage'])
                self.assertEqual(manifest['optional_permissions'], ['history'])
                if name == 'manifest.json':
                    listed = re.search(r"const PERMISSIONS = \[([^\]]*)\]", (EXTENSION / 'control.js').read_text()).group(1)
                    self.assertEqual(sorted(re.findall(r"'([^']+)'", listed) + ['alarms', 'storage']), sorted(manifest['permissions']))
                self.assertNotIn('externally_connectable', manifest)
                # every site: only for the Machine's tabs' no-workers policy (modifyHeaders needs it); it adds no warning
                # to the debugger's, which already reads "all your data on all websites"
                self.assertEqual(manifest['host_permissions'], ['https://*.app.themachine.computer/*'] + (['<all_urls>'] if name == 'manifest.json' else []))
                self.assertEqual(manifest['optional_host_permissions'], ['https://*/*'])
                self.assertEqual(manifest['incognito'], 'not_allowed')
                self.assertEqual(manifest['content_security_policy']['extension_pages'], "script-src 'self'; object-src 'none'; base-uri 'none'")
                self.assertEqual(manifest['version'], json.loads((EXTENSION / 'manifest.json').read_text())['version'])

    def test_no_remote_code_and_no_eval(self):
        for path in EXTENSION.glob('*.html'):
            for src in re.findall(r'<script[^>]*src="([^"]+)"', path.read_text()):
                self.assertNotRegex(src, r'^(?:https?:)?//', path.name)
        for path in EXTENSION.glob('*.js'):
            text = path.read_text()
            self.assertNotRegex(text, r'\beval\(|new Function\(|innerHTML\s*=|import\(|onMessageExternal', path.name)
            if path.name != 'sync.js':  # only sync.js asks the network, through its api's fetch
                self.assertNotRegex(text, r'(?<![.\w])fetch\((?!url, init\))', path.name)
            # one WebSocket, control.js's to the paired Machine's own address (controlUrl), its token as the subprotocol
            self.assertEqual(text.count('WebSocket('), 1 if path.name == 'control.js' else 0, path.name)
        # browsing's own key, never the history token (a history token can't turn browsing on)
        self.assertIn('new env.WebSocket(url, [PROTOCOL, link.control])', (EXTENSION / 'control.js').read_text())
        sync = (EXTENSION / 'sync.js').read_text()
        self.assertEqual(sync.count('api.fetch('), 4)  # upload host, pairing, browsing's key, upload (also the revoke)
        self.assertEqual(sync.count("redirect: 'error'"), 4, 'every request refuses redirects')


@unittest.skipUnless(shutil.which('node') and shutil.which('openssl') and os.name == 'posix', 'needs Node, openssl and Chromium')
class Browsing(unittest.TestCase):
    """The extension unpacked in a fenced headless Chromium (tests/browser_extension_e2e.mjs), paired with a fake Machine
    on 127.0.0.1: what it asks Chrome for, the WebSocket it opens, the tabs the Machine may use, Stop."""

    maxDiff = None

    def test_the_machine_browses_only_in_its_own_tabs_until_stop(self):
        # In a network namespace of its own where the system allows one (two public test addresses: the frame probe)
        script = ['node', str(ROOT / 'tests/browser_extension_e2e.mjs')]
        spaced = subprocess.run(['unshare', '-rn', 'true'], capture_output=True).returncode == 0 if shutil.which('unshare') else False
        command = ['unshare', '-rn', 'sh', '-c', 'ip link set lo up && ip addr add 203.0.113.10/32 dev lo && '
                   'ip addr add 203.0.113.11/32 dev lo && exec "$@"', 'sh', *script] if spaced else script
        done = subprocess.run(command, capture_output=True, text=True, timeout=150)
        if done.returncode == 77:
            self.skipTest(done.stdout.strip())
        self.assertEqual(done.returncode, 0, done.stdout[-3000:] + done.stderr[-3000:])
        got = json.loads(done.stdout.strip().splitlines()[-1])
        self.assertEqual(got['permissions'], ['alarms', 'debugger', 'declarativeNetRequest', 'storage', 'tabGroups', 'tabs', 'webNavigation'])  # no history until turned on
        self.assertEqual(got['optional'], ['history'])
        self.assertTrue(got['consentOpened'])
        self.assertEqual((got['beforeAgreeing'], got['offered']), (0, True))  # an agreement from before covers history only
        self.assertEqual((got['beforeKey'], got['keyAsked']), (0, True))  # agreed, but its history token never browses
        self.assertEqual(got['protocol'], 'tm-browser-control.1, tmbr1_' + 'C' * 43)
        self.assertRegex(got['origin'], r'^chrome-extension://[a-p]{32}$')
        self.assertEqual(got['hello'], {'prefer': 'computer', 'stopped': False, 'label': 'Test',
                                        'version': json.loads((EXTENSION / 'manifest.json').read_text())['version']})
        self.assertEqual((got['groups'], got['badge']), (['Your Machine is using Chrome'], 'ON'))
        self.assertEqual(got['refused'], {'cookies': 'Not here', 'files': 'Not here', 'persons_tab': 'No such tab',
                                          'close_persons_tab': 'No such tab', 'file_page': 'Not here'})
        self.assertTrue(got['personsTabStill'])
        self.assertEqual((got['stopped'], got['attachedAfter'], got['badgeAfter'], got['afterStop']), (True, False, '', 'Stopped'))
        self.assertFalse(got['tabAfterStop'], 'Stop closes its tabs')
        self.assertEqual(got['retired'], {'present': False, 'savedOn': True, 'accepted': False})
        self.assertEqual(got['privateRefused'], 'Not here')
        self.assertEqual(got['fenceRule'], 'ok')  # Chrome takes the rule that blocks such addresses in its tabs
        # A page of the person's own network its site's service worker keeps: the Machine's tab asks
        # the network instead, its address shows, and the tab closes with nothing of the page sent
        self.assertEqual(got['cachedIntranet'], {'cachedByWorker': True, 'read': 'No such tab', 'leaked': False,
                                                 'askedTheNetwork': True, 'tabLeft': False})
        # No socket from the Machine's tabs, opened by the page, any of its workers (dedicated, shared,
        # service), a fresh frame's or an isolated world's script; each one goes without the rules
        ways = ('page', 'dedicated', 'shared', 'frame', 'isolated', 'service')
        self.assertEqual({w: got['sockets'][w] for w in ways}, {w: {'blocked': True, 'withoutTheRule': True} for w in ways})
        # WebTransport: Chrome has it, and it never opens under the rule (nothing here serves HTTP/3, so this can't show
        # the rule itself matching: the session rule names it, control.test.js)
        self.assertNotIn(got['sockets']['webtransport']['ruled'], ('none', 'open'))
        # Site access limited on Chrome's extensions page (on click): browsing off at once, connection and tabs closed
        self.assertEqual(got['access'], {'before': True, 'connected': True, 'limited': 'on click', 'after': False, 'closed': True, 'tabOpen': False})
        # The loopback checks above run even without a namespace for public-address fixtures.
        if not spaced:
            self.skipTest('public-address browsing requires a network namespace; loopback checks passed')
        self.assertEqual(got['typed'], 'Form:typed')
        # A tab its page opens is closed, its requests blocked: Chrome may let its first request out before the block
        # lands (no rule can name a tab before it exists). That one goes blind: unattached, nothing of it comes back
        self.assertEqual(got['popups']['made'], 4, 'three pages its page opened and a stray tab, each made and closed')
        self.assertEqual(got['popups']['left'], 0)
        self.assertLessEqual(got['popups']['hits'], 3)  # at most a first request each (opener, noopener, a popup window)
        # Its own answers never reach the cookie jar the person's other tabs share: refused, and the jar as it was
        self.assertEqual(got['cookieJar'], {'fetchEnabled': None, 'fulfill': 'Not here', 'continueResponse': 'Not here', 'continued': None,
                                            'unchanged': True, 'person': True})
        # Another site's frame shows an image from the person's network: its own session sees it, and closes the tab
        # before any screenshot can leave.
        self.assertEqual(got['lanFrame'], {'opened': True, 'imageAsked': True, 'screenshot': 'No such tab', 'leaked': False, 'tabLeft': False})
        # A task's key events never paste the clipboard (a made-up marker in headless Chrome's own): not Ctrl+V, not the
        # paste editor command, not Shift+Insert; the same command sent without the filter does read it
        self.assertEqual(got['clipboard'], {'marked': 'ok', 'shortcut': {'refused': True, 'value': ''}, 'command': {'refused': True, 'value': ''},
                                            'shiftInsert': {'refused': True, 'value': ''}, 'withoutTheFilter': 'CLIPBOARD-MARKER',
                                            # nor a script the Machine runs, on a site allowed to read it: the person's
                                            # own tab of it can
                                            'machineScript': 'refused: NotAllowedError', 'personsTab': 'CLIPBOARD-MARKER',
                                            # also where the public site's service worker keeps the page:
                                            # the Machine's tab asks the network, where the policy reaches it
                                            'cachedByWorker': {'keptByWorker': True, 'personFromWorker': True, 'askedTheNetwork': True,
                                                               'read': 'refused: NotAllowedError'},
                                            # a site's own policy in the older syntax: the extension's in its place
                                            # holds; appended instead, Chrome lets the clipboard through (the header
                                            # invalid) and the check in the page closes the tab first
                                            'oldSyntax': {'read': 'refused: NotAllowedError',
                                                          'appended': {'allows': True, 'read': 'No such tab', 'tabLeft': False}},
                                            # and a page whose policy can't be confirmed closes its tab (fails closed)
                                            'withoutTheRule': {'read': 'No such tab', 'tabLeft': False}})
