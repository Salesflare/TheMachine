"""A sign-in page comes back by itself, to an https address: the dashboard's own (machine/credentials/tool_sign_in.py) or the hosted
service's. Never to localhost or 127.0.0.1, also not when something else fails, and never by an address to copy and paste
(docs/submitting-a-connector.md, Signing in). What can't be so yet is listed here, with the reason. Don't add to it to get a new
sign-in through: it needs the maintainers' yes first."""
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Heard by a program on the device with the browser, so it comes back by itself; or the return address of someone else's app
BY_ITSELF = {
    'machine/credentials/tool_sign_in.py': 'only a browser on the Machine’s own computer, which hears it; any other gets the dashboard’s https address, or no sign-in',
    'machine/ai_access.py': 'the other way around: an AI app signs in to The Machine, and hears its own address',
    'machine/app/ai_access.py': 'the same',
    'claude-plugin/uploader/upload.py': 'runs on the computer with the browser and hears it',
    'desktop/src/chatgpt.rs': 'the desktop app hears ChatGPT’s and Google’s page on its own computer',
    'mobile/android/app/src/main/java/computer/themachine/app/SignInAnswer.java': 'the phone app hears them on the phone',
    'mobile/ios/App/Shared/SignInAnswer.swift': 'the same',
}
# Ends in a pasted address in a browser that is neither in The Machine's app nor on the Machine's own computer
PASTED = {
    'machine/credentials/own_chatgpt.py': 'OpenAI’s sign-in for apps like this one comes back only to 127.0.0.1',
    'machine/sources/google_step.py': 'the owner’s own Google app is of the type “Desktop app”, which Google sends only to 127.0.0.1',
    'onboarding.py': 'the same: Gmail and Google Calendar with it, also in a terminal',
    'machine/sources/search_console_setup.py': 'the same: Search Console',
    'dashboard/connections-google.js': 'its page in the dashboard',
    'dashboard/shell-ai-own.js': 'ChatGPT’s page in the dashboard',
}

CODE = re.compile(r'\.(py|js|mjs|ts|rs|java|kt|swift|sh|html)$')
NOT_THE_APP = re.compile(r'(^|/)(tests?|androidTest)/|^(evals|sandbox|site)/|^desktop/smoke/|^mobile/ios/walk/')
HERE = re.compile(r'127\.0\.0\.1|localhost|\[::1\]|loopback|_Listener\(', re.I)
SIGN_IN = re.compile(r'redirect_ur[il]|/callback\b|code_challenge|oauth2?/authorize', re.I)
REMOTE = re.compile(r"'--(?:remote|manual)'")  # gog's sign-in that prints a link and wants the address back
PASTES = re.compile(r'placeholder=\\?"https?://(?:127\.0\.0\.1|localhost)')


def comes_back_here(text):
    return bool(HERE.search(text) and SIGN_IN.search(text) or REMOTE.search(text) or PASTES.search(text))


def sources():
    listed = subprocess.run(['git', 'ls-files', '-z', '-co', '--exclude-standard'], cwd=ROOT, capture_output=True, check=True).stdout.decode()
    for name in listed.split('\0'):
        if CODE.search(name) and not NOT_THE_APP.search(name) and (ROOT / name).is_file():
            yield name, (ROOT / name).read_text(encoding='utf-8', errors='replace')


class SignInReturns(unittest.TestCase):
    def test_no_sign_in_comes_back_to_localhost(self):
        found = {name for name, text in sources() if comes_back_here(text)}
        known = {*BY_ITSELF, *PASTED}
        self.assertEqual(sorted(found - known), [], 'A sign-in here may come back to localhost. Give it an https return address: docs/submitting-a-connector.md, Signing in')
        self.assertEqual(sorted(known - found), [], 'No longer needed in the list above: remove it')

    def test_an_address_is_pasted_only_where_the_list_says_so(self):
        pages = {name for name, text in sources() if PASTES.search(text) or REMOTE.search(text)}
        self.assertEqual(sorted(pages - set(PASTED)), [])

    def test_the_check_sees_the_usual_ways(self):
        for text in ("params = {'redirect_uri': 'http://127.0.0.1:8080/'}", "server = Server(('localhost', 0))\nback = base + '/callback'",
                     "run([gog, 'auth', 'add', email, '--remote'])", '<input placeholder="http://localhost:8080/…">', "'code_challenge': c, 'at': 'http://[::1]:9/'"):
            with self.subTest(text):
                self.assertTrue(comes_back_here(text))
        for text in ("{'redirect_uri': home}", "base = 'http://127.0.0.1:9222'"):
            with self.subTest(text):
                self.assertFalse(comes_back_here(text))

    def test_every_reason_says_something(self):
        for name, why in {**BY_ITSELF, **PASTED}.items():
            self.assertGreater(len(why), 7, name)


if __name__ == '__main__':
    unittest.main()
