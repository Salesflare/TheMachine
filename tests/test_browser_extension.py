"""The browser extension (extension/): its own Node tests pass (what leaves the browser, the queue, pairing), and its
manifests ask for no more than the store listing says (extension/STORE.md): storage and alarms, history only when the
person agrees (optional), the hosted Machines' addresses, any other only when the owner pairs with it, never incognito,
no web page that can message it, never code from elsewhere."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import unittest

EXTENSION = Path(__file__).resolve().parent.parent / 'extension'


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
                self.assertEqual(sorted(manifest['permissions']), ['alarms', 'storage'])
                self.assertEqual(manifest['optional_permissions'], ['history'])
                self.assertNotIn('externally_connectable', manifest)
                self.assertEqual(manifest['host_permissions'], ['https://*.app.themachine.computer/*'])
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
        sync = (EXTENSION / 'sync.js').read_text()
        self.assertEqual(sync.count('api.fetch('), 3)  # upload host, pairing, upload (also the revoke)
        self.assertEqual(sync.count("redirect: 'error'"), 3, 'every request refuses redirects')
