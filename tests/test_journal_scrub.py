"""journal_scrub: secrets, one-time codes and signed URLs never reach the kept run detail; ordinary text passes unchanged.

Every fixture here is made up. Keys and tokens are built from pieces at run time so the file itself holds none in a
provider's shape (a secret scanner reads the source)."""
import contextlib
import io
import json
import os
import sqlite3
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from machine import journal_scrub as js  # noqa: E402

A36 = 'aB3dE5gH7jK9mN1pQ3sT5vW7yZ9bC1dF3h'  # 34 made-up letters and digits, never a real key
X = A36 + '0Q'

SECRETS = [  # (text, the part that must not stay)
    ('Authorization: Bearer ' + 'ya29' + '.' + A36, A36),
    ('curl -H "Authorization: Bearer ' + 'abcDEF123456ghiJKL789mno' + '" https://api.example.com/v1/items', 'abcDEF123456ghiJKL789mno'),
    ('export OPENAI_API_KEY=' + 'sk' + '-proj-' + A36, A36),
    ('key in config: ' + 'sk' + '-ant-api03-' + A36 + 'xyz', A36),
    ('pushed with ' + 'gh' + 'p_' + X + ' yesterday', X),
    ('stripe key ' + 'sk' + '_live_' + A36, A36),
    ('aws ' + 'AK' + 'IA' + 'Q3EXAMPLE7KEY9AB' + ' in the env', 'Q3EXAMPLE7KEY9AB'),
    ('maps key ' + 'AI' + 'za' + 'Sy' + A36[:33], A36[:33]),
    ('slack ' + 'xo' + 'xb-' + '1234567890-0987654321-' + A36[:24], A36[:24]),
    ('bot token ' + '123456789' + ':AA' + A36[:33], A36[:33]),
    ('id_token ' + 'ey' + 'J' + 'hbGciOiJSUzI1NiJ9' + '.' + 'ey' + 'J' + 'zdWIiOiIxMjM0NTY3ODkwIn0' + '.' + A36, A36),
    ('db at postgres://app:' + 'S3cr3t-Pa55' + '@db.internal:5432/app', 'S3cr3t-Pa55'),
    ('{"username": "sam", "password": "' + 'Zomer2024!' + '"}', 'Zomer2024!'),
    ('Wachtwoord: ' + 'Tulp#2024x', 'Tulp#2024x'),
    ('Passwort = ' + 'Sonne!7781', 'Sonne!7781'),
    ('mot de passe : ' + 'Soleil-2024', 'Soleil-2024'),
    ('client_secret=' + 'GOCSPX-' + A36[:28], A36[:28]),
    ('-----BEGIN ' + 'PRIVATE KEY-----\nMIIEvQIBADANBgkqhkiG9w0BAQEFAASC\n' + A36 + '\n-----END ' + 'PRIVATE KEY-----', A36),
    ('Cookie: session=' + A36 + '; theme=dark', A36),
    ('{\\"access_token\\":\\"' + A36 + '\\",\\"expires_in\\":3599}', A36),  # JSON inside a JSON string
    # a shell's or a scheduled job's command line: an env assignment, a flag and its value, a header, a password said
    ('export DB_PASSWORD=' + 'Hunter2Hunter' + ' && ./backup.sh', 'Hunter2Hunter'),
    ('export X_TOKEN=' + 'ab12cd34ef56gh78ij90', 'ab12cd34ef56gh78ij90'),
    ('STRIPE_KEY="' + 'zzqq9911aabbccddee' + '" node sync.js', 'zzqq9911aabbccddee'),
    ('report --token ' + 'ab12cd34ef56gh78ij90' + ' --out /tmp/r.csv', 'ab12cd34ef56gh78ij90'),
    ('report --token=' + 'ab12cd34ef56gh78ij90', 'ab12cd34ef56gh78ij90'),
    ('mysql -u app --password ' + 'Tulp#2024x' + ' shop', 'Tulp#2024x'),
    ('fetch --api-key ' + 'abcd1234efgh5678' + ' --since 7d', 'abcd1234efgh5678'),
    ('curl -H "X-Api' + '-Key: ' + 'k3y9' + 'Wq2Lm8Zp4Rt6' + '" https://api.example.com', 'k3y9' + 'Wq2Lm8Zp4Rt6'),
    ('curl -H "Authorization: Basic ' + 'dXNlcjpwYXNz' + '" https://api.example.com', 'dXNlcjpwYXNz'),
    ('git clone https://deploy:' + 'gl4ss-H0use' + '@git.example.com/app.git', 'gl4ss-H0use'),
    ('log in to the router with password ' + 'hunter2x' + ' first', 'hunter2x'),
    ('sync with ' + 'AK' + 'IA' + 'Q3EXAMPLE7KEY9AB', 'Q3EXAMPLE7KEY9AB'),
    # any env or flag name holding a secret's word, any value length; a header named for a token, auth or key; a user
    # and password on curl or in an address, with or without the user; mysql's -p and sshpass -p
    ('curl -u admin:' + 'hunter22' + ' https://api.example.com', 'hunter22'),
    ('curl --user admin:' + 'hunter23' + ' https://api.example.com', 'hunter23'),
    ('redis-cli -u redis://:' + 's3cretpw' + '@cache:6379', 's3cretpw'),
    ('mysql -uroot -p' + 'hunter24' + ' app', 'hunter24'),
    ('PGPASSWORD=' + 'hunter25' + ' psql -h db app', 'hunter25'),
    ('export TOKEN=' + 'abc123def456' + ' && ./sync', 'abc123def456'),
    ('export GITHUB_TOKEN=' + 'abc123def456ghi', 'abc123def456ghi'),
    ('export DB_PASS=' + 'hun7er' + '; run', 'hun7er'),
    ('tool --token=' + 'abc987def654', 'abc987def654'),
    ('tool --secret ' + 'abc555def666' + ' --out x', 'abc555def666'),
    ('sshpass -p ' + 'hunter26' + ' ssh host', 'hunter26'),
    ('curl -H "X-Auth-Tok' + 'en: ' + 'hunter' + '2727' + '" https://api.example.com', 'hunter2727'),
    ('curl -H "PRIVATE' + '-TOKEN: ' + 'abcdef654321xyz' + '" https://gitlab.example.com', 'abcdef654321xyz'),
    ('curl -H "Authorization: token ' + 'ghx9Qw2' + '" https://api.example.com', 'ghx9Qw2'),
    ('curl -d "{\\"tok' + 'en\\": \\"' + 'hunter' + '3131' + '\\"}" https://x.example.com', 'hunter3131'),
    ("tool --password='" + 'hunter 22x' + "' --verbose", 'hunter 22x'),
    ('aws configure set aws_secret_access_key ' + 'zq81xk42' + 'mm77pp', 'zq81xk42mm77pp'),
    ('config set api-tok' + 'en ' + 'hunter' + '4242', 'hunter4242'),
]
CODES = [
    ('Your verification code is 482913. It expires in 10 minutes.', '482913'),
    ('G-482913 is your Google verification code.', '482913'),
    ('482913 is your Instagram code. Don\'t share it.', '482913'),
    ('Use 2FA code 551 204 to sign in', '551 204'),
    ('Your one-time password: 77310964', '77310964'),
    ('Je verificatiecode is 230917. Deel deze code met niemand.', '230917'),
    ('Uw inlogcode: 6620', '6620'),
    ('Ihr Bestätigungscode lautet 918273.', '918273'),
    ('Dein Sicherheitscode: 4410', '4410'),
    ('Votre code de vérification est 640218.', '640218'),
    ('Tu código de verificación es 773201', '773201'),
    ('Il tuo codice di verifica è 509112', '509112'),
    ('Your sign-in code: X7K2P9', 'X7K2P9'),
    ('your code is 3391', '3391'),
]
SIGNED = [
    ('https://bucket.s3.eu-west-1.amazonaws.com/invoice.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=' + 'AKEXAMPLE%2F20261129'
     '&X-Amz-Date=20261129T101500Z&X-Amz-Expires=900&X-Amz-SignedHeaders=host&X-Amz-Signature=' + '9f2c' * 16, '9f2c' * 16),
    ('https://storage.googleapis.com/b/o.png?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Signature=' + 'a1b2' * 20, 'a1b2' * 20),
    ('https://acct.blob.core.windows.net/c/f.docx?sv=2024-08-04&se=2026-12-01T10%3A00%3A00Z&sr=b&sp=r&sig=' + 'Zx9%2Bq' + A36, A36),
    ('Sign in with this link: https://app.example.com/auth/magic?token=' + A36 + '&next=%2Finbox', A36),
    ('https://app.example.com/oauth/callback?code=' + '4%2F0AfJohX' + A36[:20] + '&state=xyz123&scope=email', A36[:20]),
    ('https://d111.cloudfront.net/v.mp4?Expires=1764400000&Signature=' + A36 + '~Q__&Key-Pair-Id=K2JCJMDEHXQW5F', A36),
    ('<a href="https://files.example.com/d?id=7&amp;sig=' + A36 + '">download</a>', A36),
]

ORDINARY = [  # must pass unchanged, byte for byte
    # English
    'Hi Sam, the invoice INV-2026-0412 for EUR 1,250.00 is attached. Payment within 30 days, please.',
    'Your order #112-4482913-0098812 has shipped. Track it at https://track.example.com/pkg?id=1Z999AA10123456784&lang=en',
    'Your booking confirmation code is X7K2P9. Check-in opens 24 hours before departure.',
    'Use promo code SAVE2026 at checkout, valid until 31 December.',
    'My zip code is 10001 and the area code is 0212.',
    'Call me on +32 470 12 34 56 or 0470 12 34 56 after 14:30.',
    'Reset your password: https://accounts.example.com/reset (the link opens our help page).',
    'The password policy needs 12 characters minimum; please update yours before Friday.',
    'We used 48213 tokens on that run; token count is fine. Secret Santa is on 18 December.',
    'Meeting moved to 2026-12-03 09:30 CET, room 4.12. Agenda: Q4 numbers, hiring, pricing.',
    'commit 9f2c1e7a4b8d3f6e5a2c1b0d9e8f7a6b5c4d3e2f merged into main; see PR #2188.',
    'Message-ID: <CAFx3z+8kV2qP9wR7mN1@mail.gmail.com> In-Reply-To: <a1b2c3d4@example.org>',
    'event 8812, signal 77213, run 4f1c9b2e-7a3d-4e8f-9c1b-2d3e4f5a6b7c finished in 4213 ms',
    'https://www.youtube.com/watch?v=dQw4w9WgXcQ&t=42s and https://www.google.com/search?q=the+machine+pricing',
    'https://maps.example.com/?ll=50.8503,4.3517&z=14 near Grand-Place 1000 Brussels',
    'https://docs.example.com/share?key=quarterly-report-2026&page=2&utm_source=newsletter&utm_campaign=nov',
    'The security code on the back of the card has 3 digits; never send it by mail.',
    'The verification code expires in 10 minutes, so request a new one when it is late.',
    'Your account code is ACC-55102 and your customer number 99812.',
    'ISBN 978-3-16-148410-0, phone extension 4021, PO box 1234.',
    'Bearer bonds and Basic income were both on the agenda.',
    'token: 5 left this month; secret: santa; api_key: (see vault)',
    '{"action": "act", "request": {"kind": "click", "ref": "e12"}, "targetId": "7F3A9C2E1B"}',
    '{"type": "text", "text": "Order 4482913 confirmed for Friday", "status": 200, "id": 1234567}',
    # Dutch
    'Beste Jan, de factuur 2026-0412 van € 1.250,00 staat klaar. Bel me op 0470 12 34 56 of mail naar info@voorbeeld.be.',
    'Je pakket met trackingcode 3SABCD1234567 wordt morgen tussen 9u en 13u geleverd. Postcode 9000 Gent.',
    'Gebruik kortingscode WINTER25 in de webshop. Je kortings code is 2025.',
    # French
    'Bonjour Claire, votre numéro de réservation est 4482913. Arrivée le 12/12 à 15h, chambre 214.',
    'Le code postal est 75008 et le code de réduction NOEL2026 est valable jusqu\'au 31/12.',
    # German
    'Hallo Max, die Rechnung Nr. 2026-0412 über 1.250,00 € ist fällig am 15.12.2026. Kundennummer 99812.',
    'Ihre Buchungsnummer lautet 4482913. Ihr Gutschein code ist 2026.',
    # Spanish
    'Hola Ana, tu pedido 112-4482913 llegará el martes. El código postal es 28001.',
    'Tu código de descuento es 2026 y tu número de cliente 99812.',
    # Italian, Portuguese
    'Ciao Luca, il tuo ordine 4482913 è stato spedito. CAP 20121 Milano.',
    'Olá Rita, a fatura 2026-0412 vence em 15/12. Telefone 912 345 678.',
    'Snacks for Friday. Cookie: chocolate chip, two boxes. Authorization: ask the manager first.',
    # command lines and settings that name a secret without holding one
    'run --token-ttl 3600 --password-file ~/.pw --key-path /etc/app --author=Jane, then ssh -p 22 host and mkdir -p logs',
    'Author: Jane Doe. Keynote: Friday. Authorization: ask the manager first. Monkey: none.',
    'export GITHUB_TOKEN=$(cat ~/.gh) API_KEY=${API_KEY} DB_PASSWORD=$DB_PASSWORD',
    'The password reset link is below; the password policy changed. Pick a password manager you trust.',
    'Run fetch --token $TOKEN --since 7d, then --password-stdin for the registry.',
    'export LOG_LEVEL=debug PAGE_TOKEN_LIMIT=500 KEY_ROTATION_ENABLED=true, then run --token-budget=2000.',
    'Bind it as {"key": "Enter", "max_tokens": "500"}, and read the api_key rotation policy before the secret_santa list.',
]


class Scrubber(unittest.TestCase):
    def test_secrets_codes_and_signed_urls_never_stay(self):
        for kind, cases in ((js.SECRET, SECRETS), (js.CODE, CODES), (js.SIGNATURE, SIGNED)):
            for value, part in cases:
                with self.subTest(value=value[:60]):
                    out = js.text(value)
                    self.assertNotIn(part, out)
                    self.assertIn('[redacted:', out)
                    self.assertEqual(js.text(out), out)  # the same twice: a call id still matches its result

    def test_only_that_part_goes(self):
        self.assertEqual(js.text('Your verification code is 482913. It expires in 10 minutes.'),
                         'Your verification code is [redacted:code]. It expires in 10 minutes.')
        url = js.text('https://app.example.com/auth/magic?token=' + A36 + '&next=%2Finbox')
        self.assertEqual(url, 'https://app.example.com/auth/magic?token=[redacted:signature]&next=%2Finbox')
        self.assertEqual(js.text('Authorization: Bearer ' + A36), 'Authorization: Bearer [redacted:secret]')
        self.assertEqual(js.text('Cookie: chocolate chip, two boxes. Cookie: session=' + A36),
                         'Cookie: chocolate chip, two boxes. Cookie: [redacted:secret]')
        # A handle the Machine wrote itself and reads back to run stays; the rest is scrubbed as always
        self.assertEqual(json.loads(js.dumps(object(), {'token': A36, 'note': 'Authorization: Bearer ' + A36}, keep=('token',))),
                         {'token': A36, 'note': 'Authorization: Bearer [redacted:secret]'})

    def test_ordinary_text_passes_unchanged(self):
        for value in ORDINARY:
            with self.subTest(value=value[:60]):
                self.assertEqual(js.text(value), value)
                self.assertEqual(js.scrub({'text': value, 'n': 3}), {'text': value, 'n': 3})

    def test_our_own_dedupe_key_stays_and_every_other_key_goes(self):
        """`dedupe_key` says what a to-do is about ("thread:18c2f0a9b7"); blanked, a session's start is not the text that
        was sent, and the model's prompt cache misses from there on. Only that exact name, only in a JSON-shaped text."""
        for value in ('{"dedupe_key":"eval:d01"}', '{\\"dedupe_key\\": \\"thread:18c2f0a9b7d4e5f6\\"}', "{'dedupe_key': 'whatsapp:32470123456:2026-12-10'}"):
            self.assertEqual(js.text(value), value)
        kept = {'suggestions': [{'id': 's1', 'dedupe_key': 'review:18c2f0a9b7d4e5f6', 'title': 'Reply to Dana'}]}
        self.assertEqual(js.scrub(json.dumps(kept)), json.dumps(kept))
        for name in ('key', 'api_key', 'apiKey', 'private_key', 'dedupe_key_secret', 'my_dedupe_key', 'dedupe-key', 'dedupe_token', 'session_key', 'signing_key'):
            self.assertNotIn('q7Zk29Lm', js.text(json.dumps({name: 'q7Zk29LmPw48Xr'})), name)
        for value, part in SECRETS + CODES + SIGNED:  # a secret in it goes by its own shape or words, as anywhere else
            if '"' not in value and "'" not in value and '\n' not in value and '\\' not in value:
                self.assertNotIn(part, js.text('{"dedupe_key": "' + value + '", "password": "Zomer2024!"}'), value[:50])
        self.assertNotIn('Zomer2024', js.text('{"dedupe_key": "a:1", "password": "Zomer2024!"}'))

    def test_structures(self):
        value = {'url': 'https://example.com/p?id=7', 'headers': {'Authorization': 'Bearer ' + A36, 'Accept': 'text/html'},
                 'password': 'correct horse battery staple', 'token': 'CAEQAA', 'tokens': 4213, 'secret': True,
                 'fields': [{'ref': 'e3', 'type': 'password', 'value': 'Tulp 2024 lente'}, {'ref': 'e4', 'type': 'email', 'value': 'sam@example.com'}],
                 'result': json.dumps({'otp': '482913', 'status': 'sent'})}
        out = js.scrub(value)
        self.assertEqual(out['url'], value['url'])
        self.assertEqual(out['headers'], {'Authorization': '[redacted:secret]', 'Accept': 'text/html'})
        self.assertEqual(out['password'], '[redacted:secret]')
        self.assertEqual((out['token'], out['tokens'], out['secret']), ('CAEQAA', 4213, True))  # a page token, a count, a flag
        self.assertEqual(out['fields'][0]['value'], '[redacted:secret]')
        self.assertEqual(out['fields'][1], value['fields'][1])
        self.assertEqual(json.loads(out['result']), {'otp': '[redacted:secret]', 'status': 'sent'})
        untouched = {'result': json.dumps({'status': 'sent', 'id': 7})}
        self.assertIs(js.scrub(untouched)['result'], untouched['result'])  # JSON text with nothing in it is kept as written

    def test_clipped_record(self):
        """The plugin clips a large record to a preview of its JSON text (review-recovery.ts journalValue): a secret in
        it, also one the clip cut short, still goes."""
        params = {'clipped': True, 'preview': json.dumps({'action': 'act', 'headers': {'x-api-key': A36}, 'body': 'x' * 40})[:80],
                  'full': 'retained session transcript'}
        out = js.scrub(params)
        self.assertNotIn(A36[:12], json.dumps(out))
        self.assertEqual((out['clipped'], out['full']), (True, 'retained session transcript'))
        self.assertTrue(out['preview'].startswith('{"action": "act"'))

    def test_flag(self):
        class Off(sqlite3.Connection):
            journal_scrub = False
        off, plain = sqlite3.connect(':memory:', factory=Off), sqlite3.connect(':memory:')
        self.addCleanup(off.close)
        self.addCleanup(plain.close)
        self.assertEqual(js.dumps(off, {'password': 'Zomer2024!'}), '{"password": "Zomer2024!"}')
        self.assertEqual(js.dumps(plain, {'password': 'Zomer2024!'}), '{"password": "[redacted:secret]"}')

    def test_precision(self):
        """The numbers the PR reports: every fixture caught, no ordinary line changed, and the cost per call."""
        caught = sum(js.text(v) != v and p not in js.text(v) for cases in (SECRETS, CODES, SIGNED) for v, p in cases)
        changed = sum(js.text(v) != v for v in ORDINARY)
        self.assertEqual((caught, changed), (len(SECRETS) + len(CODES) + len(SIGNED), 0))
        # a tool result as big as the plugin sends (22 KB): a page of ordinary text with one signed link in it
        big = {'content': [{'type': 'text', 'text': ' '.join(ORDINARY * 7)[:21000] + ' ' + SIGNED[0][0]}]}
        started, rounds = time.perf_counter(), 50
        for _ in range(rounds):
            js.scrub(big)
        per_call = (time.perf_counter() - started) / rounds * 1000
        small = {'action': 'navigate', 'url': 'https://example.com/p?id=7'}
        started = time.perf_counter()
        for _ in range(1000):
            js.scrub(small)
        if os.environ.get('JOURNAL_SCRUB_NUMBERS'):
            print(f'\ncaught {caught}/{caught}, ordinary changed {changed}/{len(ORDINARY)}, '
                  f'22 KB result {per_call:.2f} ms, small params {(time.perf_counter() - started):.3f} ms per call')
        self.assertLess(per_call, 250)  # far above what it takes; only a runaway pattern fails here


class Transcripts(unittest.TestCase):
    """What openclaw-plugin/keep/secret-redaction.ts takes out of OpenClaw's transcripts (its cases in
    tests/test_secret_redaction.mjs), this takes out of the kept journal too; what it leaves, this leaves."""

    def test_same_cases(self):
        fill = lambda n, c='a': c * n  # noqa: E731
        fakes = ['xox' + 'c-' + fill(12, '1') + '-' + fill(24), 'gh' + 'p_' + fill(36, 'B'), 's' + 'k-proj-' + fill(40, 'C'),
                 'ya' + '29.' + fill(40, 'd'), '1/' + '/0' + fill(40, 'e'),
                 'ey' + 'J' + fill(20, 'f') + '.ey' + 'J' + fill(20, 'g') + '.' + fill(20, 'h'),
                 '-----BEGIN ' + 'PRIVATE KEY-----\n' + fill(64, 'K') + '\n-----END ' + 'PRIVATE KEY-----', '123456789:AA' + fill(33, 'T')]
        for value in fakes:
            self.assertNotIn(value, js.text(f'found {value} here'), value[:8])
        for line in ('Authorization: Bearer ' + fill(30, 'z'), 'Cookie: session=' + fill(20, 'y') + '; other=1',
                     '"password": "' + fill(10, 'p') + '9"', '--client_secret=' + fill(20, 'q'), 'X-Api-Key: ' + fill(20, 'w')):
            self.assertNotRegex(js.text(line), 'zzzz|yyyy|pppp|qqqq|wwww', line)
        for line in ('The password is on the sticky note.', 'Ask for the api key tomorrow', 'commit 3f2a9c1b8e7d6f5a4b3c2d1e0f9a8b7c6d5e4f3a',
                     'session abc-123', 'run 9b1d3c3e-1c2b-4c55-9f0a-2c5d1e7f8a90', 'skills, sk-1, task-list', 'secret: always follow up'):
            self.assertEqual(js.text(line), line)


class ThroughTheService(unittest.TestCase):
    """The real path: the plugin's tool journal reaches the service (preparation_tool_intent, preparation_tool_result)
    and a run's start stores what it reads; the rows on disk, opened with the key, hold none of the fixtures."""

    def setUp(self):
        import test_preparation
        self.t = test_preparation.Preparation()
        self.t.setUp()
        self.addCleanup(self.t.temp.cleanup)

    def journal(self, call_id, params, result, error=None):
        sid = self.t.ahead()['id']
        self.t.app.preparation_step(lambda _: {'status': 'admitted'})
        job = self.t.q('SELECT job_id FROM preparations WHERE suggestion_id=?', sid)['job_id']
        self.assertTrue(self.t.app.action('preparation_tool_intent', {'job_id': job, 'call_id': call_id, 'tool': 'browser', 'params': params})['active'])
        self.t.app.action('preparation_tool_result', {'job_id': job, 'call_id': call_id, 'result': result, 'error': error})
        with self.t.store.connect() as db:
            return job, [dict(r) for r in db.execute('SELECT * FROM preparation_calls WHERE job_id=?', (job,))]

    def test_tool_calls_keep_no_fixture_and_ordinary_detail_stays(self):
        url = SIGNED[3][0].split(': ', 1)[1]
        clipped = {'clipped': True, 'preview': json.dumps({'action': 'act', 'request': {'kind': 'fill', 'fields': [
            {'ref': 'e3', 'type': 'password', 'value': 'Tulp 2024 lente'}]}})[:70], 'full': 'retained session transcript'}
        job, rows = self.journal('browser:' + json.dumps({'url': url}), {'action': 'navigate', 'url': url, 'note': ORDINARY[0]},
                                 {'content': [{'type': 'text', 'text': CODES[0][0] + '\n' + ORDINARY[24]}]}, error=SECRETS[0][0])
        self.assertEqual(len(rows), 1)
        stored = json.dumps(rows[0], ensure_ascii=False)
        for part in (A36, 'is 482913', 'Tulp'):
            self.assertNotIn(part, stored)
        self.assertIsNotNone(rows[0]['finished_at'])  # the result found its call: the call id scrubs the same both times
        self.assertIn(ORDINARY[0], stored)
        self.assertIn(ORDINARY[24], stored)
        self.assertIn('https://app.example.com/auth/magic?token=[redacted:signature]&next=%2Finbox', stored)
        _, rows = self.journal('c2', clipped, None)
        self.assertNotIn('Tulp', json.dumps(rows[0], ensure_ascii=False))

    def test_digits_a_browser_step_types_are_kept_as_a_code(self):
        """The call has only a reference beside them, so nothing says it is a code; stored, they went on into the next start."""
        steps = {'action': 'act', 'request': {'kind': 'batch', 'actions': [
            {'kind': 'type', 'ref': 'e1', 'text': '482913'}, {'kind': 'press', 'key': '7'}, {'kind': 'press', 'key': 'Enter'},
            {'kind': 'type', 'ref': 'e2', 'text': 'Room 4829 please'}, {'kind': 'wait', 'timeMs': 1500},
            {'kind': 'fill', 'fields': [{'ref': 'e3', 'value': '482 913'}, {'ref': 'e4', 'value': 482913}, {'ref': 'e5', 'value': 'Ghent'}]}]}}
        call = 'browser:' + json.dumps(steps)
        _, rows = self.journal(call, steps, 'Done.')
        self.assertIsNotNone(rows[0]['finished_at'])
        self.assertNotRegex(rows[0]['call_id'] + rows[0]['params'], r'482 ?913')
        kept = json.loads(rows[0]['params'])['request']['actions']
        self.assertEqual([kept[0], kept[1]['key'], kept[2]['key'], kept[3]['text'], kept[4]['timeMs'], [f['value'] for f in kept[5]['fields']]],
                         [{'kind': 'type', 'ref': 'e1', 'text': '[redacted:code]'}, '[redacted:code]', 'Enter', 'Room 4829 please', 1500, ['[redacted:code]'] * 2 + ['Ghent']])

    def test_off_keeps_them_as_before(self):
        self.t.store.config = {**getattr(self.t.store, 'config', {}), js.FLAG: False}
        _, rows = self.journal('c1', {'action': 'navigate', 'url': SIGNED[3][0]}, CODES[0][0])
        self.assertIn(A36, rows[0]['params'])
        self.assertIn('482913', rows[0]['result'])

    def test_run_evidence_keeps_no_fixture(self):
        with self.t.store.connect() as db:
            db.execute("INSERT INTO profile_runs(run_id,status,started_at,updated_at,evidence,kind) VALUES('r','starting','t','t',?,'import')",
                       (js.dumps(db, {'messages': [CODES[5][0], ORDINARY[26], SECRETS[13][0]]}),))
            evidence = db.execute("SELECT evidence FROM profile_runs WHERE run_id='r'").fetchone()[0]
        self.assertNotIn('230917', evidence)
        self.assertNotIn('Tulp#2024x', evidence)
        self.assertIn(ORDINARY[26], json.loads(evidence)['messages'])


class OldRows(unittest.TestCase):
    def test_scan_counts_and_writes_nothing(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'events.sqlite'
            db = sqlite3.connect(path)
            db.execute('CREATE TABLE preparation_calls(job_id TEXT,call_id TEXT,tool TEXT,params TEXT,result TEXT,error TEXT,started_at TEXT,finished_at TEXT)')
            db.execute('CREATE TABLE profile_runs(run_id TEXT,status TEXT,evidence TEXT)')
            rows = [('j', 'c1', 'browser', json.dumps({'url': SIGNED[0][0]}), json.dumps('ok'), None),
                    ('j', 'c2', 'exec', json.dumps({'command': SECRETS[2][0]}), json.dumps(CODES[0][0]), None),
                    ('j', 'c3', 'search', json.dumps({'q': ORDINARY[0]}), json.dumps(ORDINARY[1]), None)]
            db.executemany("INSERT INTO preparation_calls VALUES(?,?,?,?,?,?,'2026-11-01','2026-11-01')", rows)
            db.executemany('INSERT INTO profile_runs VALUES(?,?,?)', [('r1', 'ok', json.dumps({'messages': [CODES[5][0], ORDINARY[24]]})),
                                                                      ('r2', 'ok', json.dumps({'messages': ORDINARY[25:30]})), ('r3', 'ok', None)])
            db.commit()
            db.close()
            before = path.read_bytes()
            ro = sqlite3.connect(f'file:{path}?mode=ro', uri=True)
            counts = js.scan(ro)
            ro.close()
            self.assertEqual(path.read_bytes(), before)
            self.assertEqual(counts['preparation_calls'], {'rows': 3, 'with_any': 2, 'secret': 1, 'code': 1, 'signature': 1})
            self.assertEqual(counts['profile_runs.evidence'], {'rows': 2, 'with_any': 1, 'secret': 0, 'code': 1, 'signature': 0})
            self.assertIn('2 with any', js.scan_text(counts))
            import cli  # the command opens the database read-only, as `assistant experience` does
            out = io.StringIO()
            with mock.patch.object(cli, 'load_config', return_value={'database': str(path)}), contextlib.redirect_stdout(out):
                cli.main(['journal-scan', '--json'])
            self.assertEqual(json.loads(out.getvalue()), counts)
            self.assertEqual(path.read_bytes(), before)


if __name__ == '__main__':
    unittest.main()
