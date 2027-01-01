"""machine/app/cert_watch.py: a certificate for the address for AIs that this Machine did not ask for is told, once, and
its own never is."""
import datetime as dt
import json
import os
import stat
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

from machine.app import ai_access as ai_app
from machine.ai import reach as ai_reach
import test_ai_reach as reach_tests
from machine.app import cert_watch
from machine.config import STAYS_HERE

HOST = reach_tests.HOST
if os.environ.get('CI') and not ai_reach.AVAILABLE:  # CI installs cryptography (ci.yml): there these tests run, never skip
    raise ImportError('cryptography')


def listed(key='f' * 64, names=(HOST,), hours=1, **more):
    at = dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=hours)
    return {'pubkey_sha256': key, 'dns_names': list(names), 'not_before': at.strftime('%Y-%m-%dT%H:%M:%SZ'), 'revoked': False, **more}


@reach_tests.needs
class Watch(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dir = Path(temp.name)
        self.app = types.SimpleNamespace(config={'database': str(self.dir / 'events.sqlite')}, ai_mcp_host=lambda: HOST)
        self.told, self.went = [], ['push']

    def look(self, *found):
        def notice(app, tag, title, body, *, fragment):
            self.assertEqual(fragment, '#settings/apps')  # pressed, it opens where the dashboard says it
            self.told.append((tag, body))
            return self.went
        return cert_watch.look(self.app, HOST, lambda host: list(found), notice)

    def test_its_own_are_never_told_also_when_a_try_was_cut_off(self):
        challenges = {}
        ca = reach_tests.FakeCA(challenges)
        self.addCleanup(ca.close)
        ai_reach.obtain(self.app.config, HOST, challenges, ca.url, wait=lambda s: None)
        own = ai_reach.key_hash(ai_reach.load_cert(self.app.config)[0].public_key())
        self.assertEqual(self.look(listed(own)), [])
        with mock.patch.object(ai_reach, 'keep_cert', side_effect=OSError), self.assertRaises(ai_reach.AcmeError):  # issued, never kept
            ai_reach.obtain(self.app.config, HOST, challenges, ca.url, wait=lambda s: None)
        keys = ai_reach.asked_for(self.app.config, HOST)['keys']
        self.assertEqual((keys[0], len(keys)), (own, 2))
        self.assertEqual(self.look(*map(listed, keys)), [])
        self.assertEqual((self.told, self.app.ai_cert_strangers), ([], None))
        path = self.dir / 'ai-certificates.json'
        self.assertEqual(stat.S_IMODE(path.stat().st_mode), 0o600)
        self.assertIn(path.name, STAYS_HERE)
        ai_reach.drop(self.app.config)  # Unpair
        self.assertFalse(path.exists())

    def test_the_hash_is_the_logs_own(self):
        """Cert Spotter's pubkey_sha256 is the SHA-256 of the SubjectPublicKeyInfo, as openssl's `pkey -pubin -outform der`."""
        import hashlib
        from cryptography.hazmat.primitives import serialization
        public = ai_reach.new_key().public_key()
        pem = public.public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo).decode()
        import base64
        self.assertEqual(ai_reach.key_hash(public), hashlib.sha256(base64.b64decode(''.join(pem.split('\n')[1:-2]))).hexdigest())

    def test_a_strangers_is_told_once_and_stays_on_the_dashboard_while_it_lasts(self):
        ai_reach.asked_for(self.app.config, HOST)
        odd = listed()
        self.assertEqual(self.look(odd), ['f' * 64])
        self.assertEqual([tag for tag, _ in self.told], ['ai-certificate'])
        self.assertIn(HOST, self.told[0][1])
        self.assertEqual(self.app.ai_cert_strangers, {'host': HOST, 'at': odd['not_before']})
        self.assertEqual(self.look(odd), [])  # the next day
        self.assertEqual((len(self.told), self.app.ai_cert_strangers['at']), (1, odd['not_before']))
        self.look()  # it ended: the logs' answer has only ones that last
        self.assertIsNone(self.app.ai_cert_strangers)
        self.assertEqual(self.look(listed('e' * 64, ['*.mcp.themachine.computer'])), ['e' * 64])  # a wildcard over it
        self.assertEqual(len(self.told), 2)

    def test_a_damaged_list_starts_afresh_and_never_stops_a_renewal(self):
        path, challenges = self.dir / 'ai-certificates.json', {}
        ca = reach_tests.FakeCA(challenges)
        self.addCleanup(ca.close)
        ai_reach.obtain(self.app.config, HOST, challenges, ca.url, wait=lambda s: None)
        whole = json.loads(path.read_text())
        for wrong in ('{"host"', '[]', {'host': HOST}, {**whole, 'keys': None}, {**whole, 'told': {}}, {**whole, 'keys': [1]},
                      {**whole, 'since': 'soon'}, {**whole, 'since': '2026-12-15T10:00:00'}):
            path.write_text(wrong if isinstance(wrong, str) else json.dumps(wrong))
            before = ai_reach.key_hash(ai_reach.load_cert(self.app.config)[0].public_key())
            ai_reach.obtain(self.app.config, HOST, challenges, ca.url, wait=lambda s: None)
            own = ai_reach.key_hash(ai_reach.load_cert(self.app.config)[0].public_key())
            kept = json.loads(path.read_text())
            self.assertEqual((kept['keys'], kept['told']), ([before, own], []), wrong)
            self.assertEqual(self.look(listed(own), listed(before)), [])

    def test_one_that_reached_no_device_is_told_again(self):
        ai_reach.asked_for(self.app.config, HOST)
        self.went = []
        self.look(listed())
        self.went = ['telegram']
        self.look(listed())
        self.look(listed())
        self.assertEqual(len(self.told), 2)

    def test_it_counts_from_the_first_look_also_without_an_answer_and_stops_at_unpair(self):
        with self.assertRaises(OSError):
            cert_watch.look(self.app, HOST, mock.Mock(side_effect=OSError))
        self.assertTrue((self.dir / 'ai-certificates.json').exists())
        ai_reach.drop(self.app.config)

        def unpaired(host):
            ai_reach.drop(self.app.config)
            self.app.ai_mcp_host = lambda: None
            return [listed()]
        self.assertEqual(cert_watch.look(self.app, HOST, unpaired, self.fail), [])
        self.assertFalse((self.dir / 'ai-certificates.json').exists())

    def test_what_is_not_about_this_address_or_from_before_is_left_alone(self):
        self.assertEqual(self.look(listed(hours=-1)), [])  # the first look: what there was already
        self.assertEqual(self.look(listed(hours=-1), listed(names=['sam.mcp.themachine.computer']), listed(names=['*.themachine.computer', 'themachine.computer']),
                                   listed(revoked=True)), [])
        self.assertEqual(self.told, [])
        for wrong in ({}, {'pubkey_sha256': 'a', 'dns_names': None, 'not_before': 'x'}, listed(not_before='soon')):
            with self.assertRaises(ValueError):
                self.look(wrong)

    def test_the_loop_looks_daily_and_sooner_after_no_answer(self):
        waits, answers = [], [OSError('away'), [], RuntimeError('unforeseen')]

        class Stop:
            def wait(self, seconds):
                waits.append(seconds)

            def is_set(self):
                return not answers

        def look(app, host):
            found = answers.pop(0)
            if isinstance(found, Exception):
                raise found
        with mock.patch.object(cert_watch, 'look', look), mock.patch.object(cert_watch, 'loop_failed') as failed:
            cert_watch.run(self.app, Stop())
        self.assertTrue(cert_watch.FIRST[0] <= waits[0] <= cert_watch.FIRST[1])
        self.assertEqual(waits[1:], [cert_watch.AGAIN, cert_watch.DAY, cert_watch.AGAIN])
        self.assertEqual(failed.call_count, 1)

    def test_only_the_address_is_sent(self):
        asked = []

        class Answer:
            def __enter__(self):
                return self

            def __exit__(self, *_):
                return False

            def read(self, size):
                return json.dumps([listed()]).encode()
        with mock.patch.object(cert_watch.urllib.request, 'urlopen', lambda request, timeout: asked.append(request) or Answer()):
            self.assertEqual(len(cert_watch.issued(HOST)), 1)
        self.assertEqual(asked[0].full_url, f'https://api.certspotter.com/v1/issuances?domain={HOST}&match_wildcards=true&expand=dns_names')
        self.assertEqual(dict(asked[0].header_items()), {'Accept': 'application/json', 'User-agent': 'TheMachine'})

    def test_settings_says_it_for_this_address_only(self):
        app = object.__new__(ai_app.AiApp)
        app.config, app.fleet = self.app.config, types.SimpleNamespace()
        app.ai_reach_kept = (ai_app.time.monotonic(), {'name': HOST.split('.')[0]})
        app.ai_cert_strangers = {'host': HOST, 'at': '2026-12-15T10:00:00Z'}
        self.assertRegex(app.ai_reach()['stranger'], 'since 2026-12-15 someone else .* run assistant passkey reset, then tell us')
        app.ai_cert_strangers = {'host': 'sam.mcp.themachine.computer', 'at': '2026-12-15T10:00:00Z'}
        self.assertEqual(app.ai_reach()['stranger'], '')


if __name__ == '__main__':
    unittest.main()
