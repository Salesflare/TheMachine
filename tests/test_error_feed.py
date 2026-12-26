"""Error reports for The Machine team (machine/error_feed.py): each error becomes a signature (type, normalized message, place
in The Machine's own code, version, count), deduplicated and rate-limited here, sent in batches over the Network, and
nothing at all once the owner turns it off. The Network is a stand-in here: nothing is sent anywhere."""
import datetime as dt
import json
import logging
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from machine.agents import jobs as agent_jobs
from machine import error_feed as ef
import machine.faults as machine_faults
import machine.main as machine_main
import machine.store.events as machine_store_events
from machine.sources import reading as sources


JWT = '.'.join(['eyJ' + 'hbGciOiJIUzI1NiJ9', 'eyJ' + 'zdWIiOiIxMjM0NTY3ODkwIn0', 'c2lnbmF0dXJlLXNpZ25hdHVyZQ'])  # made up
NOW = dt.datetime(2026, 10, 27, 9, 0, tzinfo=dt.timezone.utc)
SECRETS = ('sam.lee@globex.example', 'ghp_abcdefghijklmnopqrstuvwxyz0123456789', 'sk-ant-api03-AbCdEfGhIjKlMnOpQrStUvWxYz',
           JWT, 'Hi Sam, the contract is attached',
           '/home/example-owner', 'example-owner', 'Globex', 'Sam', 'Lee', 'C:\\Users\\Marie', 'Marie', '+32 470 12 34 56', '4111111111111111',
           'https://globex.example/deal/42?token=abc', 'globex.example', 'hunter2', 'Müller', 'Zoë')
ATTEMPTS = (
    'Failed to send to sam.lee@globex.example: 550 rejected',
    'GitHub said 401 for token ghp_abcdefghijklmnopqrstuvwxyz0123456789',
    'Authorization: Bearer sk-ant-api03-AbCdEfGhIjKlMnOpQrStUvWxYz',
    f'bad jwt {JWT}',
    'could not parse reply "Hi Sam, the contract is attached" from the draft',
    "KeyError on 'Hi Sam, the contract is attached'",
    'No such file or directory: /home/example-owner/.openclaw/workspace/memory/2026-10-27.md',
    'cannot open C:\\Users\\Marie\\AppData\\Local\\x.db',
    'person Sam Lee at Globex has no email',
    'Müller and Zoë have no role',
    'call +32 470 12 34 56 failed, card 4111111111111111',
    'fetch https://globex.example/deal/42?token=abc timed out; see globex.example',
    'password=hunter2 rejected',
)


class Network:
    def __init__(self):
        self.sent, self.fail = [], False

    def call(self, method, path, body=None, timeout=40):
        assert (method, path) == ('POST', '/errors'), (method, path)
        if self.fail:
            raise OSError('away')
        self.sent.append(json.loads(json.dumps(body)))
        return {'ok': True, 'taken': len(body['signatures'])}


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / 'a.sqlite'
        self.net = Network()

    def tearDown(self):
        self.tmp.cleanup()

    def connect(self):
        db = sqlite3.connect(self.path)
        return _Tx(db)

    def rec(self, message='list index out of range', kind='IndexError', function='review_step', line=12, at=None, source='service'):
        with self.connect() as db:
            return ef.record(db, source, kind, message, 'assistant.py', function, line, 'abc123def456', at=(at or NOW).isoformat())

    def send(self, at=NOW, names=()):
        return ef.send(self.connect, self.net.call, names, current=at)


class _Tx:
    """sqlite3's connection as a context manager that commits and closes, like Store.connect."""
    def __init__(self, db):
        self.db = db

    def __enter__(self):
        return self.db

    def __exit__(self, kind, *_):
        with closing(self.db):
            if kind is None:
                self.db.commit()


class Scrub(Base):
    def test_nothing_private_survives(self):
        for attempt in ATTEMPTS:
            with self.subTest(attempt=attempt):
                out = ef.normalize(attempt, names=['Sam', 'Lee', 'Globex', 'example-owner'])
                self.assertTrue(ef.allowed(out), out)
                for secret in SECRETS:
                    self.assertNotIn(secret.lower(), out.lower(), f'{secret!r} leaked from {attempt!r}: {out!r}')

    def test_a_capitalized_word_it_doesnt_know_goes_even_without_the_names(self):
        self.assertEqual(ef.normalize('person Sam Lee at Globex has no email'), 'person <word> at <word> has no email')
        self.assertEqual(ef.normalize('lookup of globex.com failed'), 'lookup of <url> failed')

    def test_what_tells_the_bug_stays(self):
        self.assertEqual(ef.normalize("'NoneType' object has no attribute 'get'"), '"NoneType" object has no attribute "…"')
        self.assertEqual(ef.normalize('list index out of range'), 'list index out of range')
        self.assertEqual(ef.normalize("Cannot read properties of undefined (reading 'title')"), 'Cannot read properties of undefined (reading "…")')
        self.assertEqual(ef.normalize('timeout after 30.5s on row 12345'), 'timeout after <n> s on row <n>')

    def test_a_plain_code_is_not_a_secret(self):
        # Seen in the feed: "android <secret>" for error=android_feed_unavailable. Codes of lowercase words stay;
        # anything with digits, capitals or one long run of letters still goes.
        self.assertEqual(ef.normalize('android error=android_feed_unavailable'), 'android error = android_feed_unavailable')
        self.assertEqual(ef.normalize('delivery status=delivery_outcome_unknown'), 'delivery status = delivery_outcome_unknown')
        for secret in ('xoxb_1234_abcdefghijklmnopqrstuvwx', 'ABCdefGHIjklMNOpqrSTUvwxYZ012345', 'abcdefghijklmnopqrstuvwxyzabcd',
                       'abc-defghijklmnopqrstuvwxyzabcdefg'):
            self.assertEqual(ef.normalize('sync failed ' + secret), 'sync failed <secret>', secret)
        self.assertEqual(ef.normalize('token=abc_def_ghi_jkl_mno_pqr'), 'token = <secret>')
        self.assertEqual(machine_faults.fault_message(RuntimeError('feed failed error=android_feed_unavailable')), 'feed failed error=android_feed_unavailable')
        self.assertEqual(machine_faults.fault_message(RuntimeError('bad ABCdefGHIjklMNOpqrSTUvwxYZ012345')), 'bad <secret>')

    def test_arbitrary_lowercase_content_and_custom_names_are_redacted(self):
        for text in ('contract for riverbrook laboratory project maple', 'private_customer_error', 'RiverbrookError'):
            self.assertFalse(ef.allowed(text))
            cleaned = ef.normalize(text)
            self.assertTrue(ef.allowed(cleaned))
            for word in ('riverbrook', 'laboratory', 'maple', 'private_customer', 'RiverbrookError'):
                self.assertNotIn(word, cleaned)

    def test_common_errors_keep_the_words_that_say_what_broke(self):
        # 2026-10-28: the finite vocabulary turned these into "<word> is not <word>" or nothing at all
        for message in ('database is locked', 'maximum recursion depth exceeded', 'too many values to unpack (expected 2)',
                        'NetworkError when attempting to fetch resource.', 'Failed to fetch.', 'QuotaExceededError'):
            with self.subTest(message=message):
                out = ef.normalize(message)
                self.assertTrue(out and ef.allowed(out), out)
                self.assertNotIn('<word>', out)

    def test_a_source_error_keeps_its_service_and_which_http_status(self):
        # 2026-10-28, right after release-20261028-2110: a CRM sync error arrived as "<word>: HTTP_ <n>", so a 401 (the
        # key turned down) couldn't be told from a 429 (slow down) or a 500 (their side)
        said = {code: ef.normalize(f'salesflare:HTTP_{code}') for code in (401, 403, 429, 500)}
        self.assertEqual(said[401], 'salesflare: HTTP unauthorized')
        self.assertEqual(said[429], 'salesflare: HTTP rate limited')
        self.assertEqual(len(set(said.values())), 4)
        for out in said.values():
            self.assertTrue(ef.allowed(out), out)
            self.assertNotRegex(out, r'\d{3}')  # the control plane takes no 3-digit numbers
        for code in ('trello_http:HTTP_404', 'google_meet_invalid_page', 'hubspot_query_failed:HTTP_502', 'x_rate_limited',
                     'linkedin_browser_stalled', 'whatsapp_unlinked', 'signal_unlinked', 'signal_outdated', 'telegram_logged_out'):
            self.assertNotIn('<word>', ef.normalize(code), code)
        # A code made of words that aren't ours, or free text after the service, is still taken out
        self.assertEqual(ef.normalize('riverbrook_maple_contract'), '<word>')
        self.assertEqual(ef.normalize('salesflare: deal for riverbrook maple', names=['riverbrook']), 'salesflare: <word> for <name> <word>')

    def test_every_connector_is_a_service_the_feed_keeps(self):
        root = Path(ef.__file__).resolve().parents[1] / 'connectors'
        stems = [p.stem for p in root.glob('*.py') if not p.stem.startswith('_')]
        self.assertGreater(len(stems), 5, 'the connectors')
        self.assertFalse(ef.safe_word('zanzibarquill'))
        for stem in stems:
            self.assertTrue(ef.safe_word(stem), f'{stem}: add it to error_words.SERVICES')

    def test_the_word_lists_import_only_re(self):
        """The control plane runs a byte-for-byte copy of error_words.py, without the rest of the app."""
        import ast
        tree = ast.parse((Path(ef.__file__).resolve().parents[1] / 'error_words.py').read_text(encoding='utf-8'))
        imported = {alias.name for node in ast.walk(tree) if isinstance(node, (ast.Import, ast.ImportFrom))
                    for alias in node.names} | {node.module for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)}
        self.assertEqual(imported, {'re'})

    def test_the_shape_check_refuses_anything_else(self):
        for bad in ('Sam’s card', 'naïve', 'a' * 200, 'x\ny', "it's"):
            self.assertFalse(ef.allowed(bad), bad)

    def test_only_a_place_in_our_code(self):
        self.assertIsNone(ef.where('/home/example-owner/app/assistant.py', 'f', 1))
        self.assertIsNone(ef.where('../etc/passwd', 'f', 1))
        self.assertIsNone(ef.where('C:\\Users\\Marie\\x.py', 'f', 1))
        self.assertEqual(ef.where('connectors/gmail.py', 'sync', 40), 'connectors/gmail.py:sync:40')
        with self.connect() as db:
            self.assertIsNone(ef.record(db, 'service', 'KeyError', 'x', '/home/example-owner/a.py', 'f', 1))


class Dedupe(Base):
    def test_a_repeat_counts_and_a_moved_line_is_the_same_error(self):
        first = self.rec(line=12)
        self.assertEqual(self.rec(line=12, at=NOW + dt.timedelta(minutes=1)), first)
        self.assertEqual(self.rec(line=14, at=NOW + dt.timedelta(minutes=2)), first)  # a release moved it
        other = self.rec(message='Sam broke it', kind='ValueError')
        self.assertNotEqual(other, first)
        self.assertEqual(self.rec(message='Lee broke it', kind='ValueError'), other)  # the name was never part of it
        with self.connect() as db:
            rows = dict(db.execute('SELECT id,count FROM error_feed').fetchall())
        self.assertEqual(rows, {first: 3, other: 2})

    def test_a_flood_of_different_errors_keeps_the_first_ones(self):
        for n in range(ef.MAX_SIGNATURES + 20):
            self.rec(function=f'f{n}')
        with self.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM error_feed').fetchone()[0], ef.MAX_SIGNATURES)

    def test_batches_are_rate_limited_and_resend_only_what_grew(self):
        sid = self.rec()
        self.rec(function='other')
        self.assertEqual(self.send(), 2)
        self.assertEqual(self.send(NOW + dt.timedelta(minutes=1)), 0)  # too soon, and nothing new anyway
        self.rec(at=NOW + dt.timedelta(minutes=2))
        self.rec(at=NOW + dt.timedelta(minutes=3))
        self.assertEqual(self.send(NOW + dt.timedelta(minutes=5)), 0)  # still too soon
        self.assertEqual(self.send(NOW + dt.timedelta(minutes=11)), 1)
        last = self.net.sent[-1]['signatures']
        self.assertEqual([(s['id'], s['count'], s['total']) for s in last], [(sid, 2, 3)])
        self.assertEqual(self.send(NOW + dt.timedelta(minutes=30)), 0)  # nothing grew

    def test_a_batch_is_capped_and_the_day_too(self):
        for n in range(ef.BATCH + 5):
            self.rec(function=f'f{n}')
        self.assertEqual(self.send(), ef.BATCH)
        self.assertEqual(self.send(NOW + dt.timedelta(minutes=11)), 5)
        with self.connect() as db:
            ef.set_pref(db, 'day_count', ef.DAY_CAP)
        self.rec(function='late')
        self.assertEqual(self.send(NOW + dt.timedelta(minutes=30)), 0)
        self.assertEqual(self.send(NOW + dt.timedelta(days=1)), 1)  # a new day

    def test_a_failed_send_goes_again_later(self):
        self.rec()
        self.net.fail = True
        with self.assertRaises(OSError):
            self.send()
        self.net.fail = False
        self.assertEqual(self.send(NOW + dt.timedelta(seconds=30)), 1)  # never marked sent, so not held back

    def test_names_this_machine_knows_go_before_sending(self):
        self.rec(message='lookup failed for globex')
        self.send(names=lambda: ['Globex'])
        self.assertEqual(self.net.sent[0]['signatures'][0]['message'], 'lookup failed for <word>')

    def test_a_repeat_sends_the_message_as_this_release_words_it(self):
        # 2026-11-09: a batch under the older word list rewrote whatsapp_source_unavailable to "<word>" in the kept row,
        # and each repeat (same signature) was sent as "<word>" ever after
        sid = self.rec(message='whatsapp_source_unavailable', kind='SourceError', source='sync')
        self.send()
        with self.connect() as db:
            db.execute("UPDATE error_feed SET message='<word>' WHERE id=?", (sid,))
        self.assertEqual(self.rec(message='whatsapp_source_unavailable', kind='SourceError', source='sync',
                                  at=NOW + dt.timedelta(minutes=20)), sid)
        self.send(NOW + dt.timedelta(minutes=30))
        self.assertEqual(self.net.sent[-1]['signatures'][0]['message'], 'whatsapp_source_unavailable')

    def test_what_is_sent_is_only_the_signature(self):
        self.rec(message=ATTEMPTS[0])
        self.send()
        sig = self.net.sent[0]['signatures'][0]
        self.assertEqual(sorted(sig), ['count', 'first_seen', 'id', 'kind', 'last_seen', 'message', 'source', 'total', 'version', 'where'])
        self.assertEqual((sig['kind'], sig['message'], sig['where'], sig['version']),
                         ('IndexError', 'Failed to send to <email>: <n> rejected', 'assistant.py:review_step:12', 'abc123def456'))

    def test_kept_30_days(self):
        self.rec(at=NOW - dt.timedelta(days=31))
        self.rec(function='fresh')
        with self.connect() as db:
            self.assertEqual(ef.prune(db, NOW), 1)


class OptOut(Base):
    def test_off_records_nothing_sends_nothing_and_drops_what_waited(self):
        self.rec()
        with self.connect() as db:
            ef.set_on(db, False)
            self.assertEqual(db.execute('SELECT count(*) FROM error_feed').fetchone()[0], 0)
        self.assertIsNone(self.rec(function='after'))
        self.assertEqual(self.send(), 0)
        self.assertEqual(self.net.sent, [])
        with self.connect() as db:
            self.assertEqual(ef.view(db)['on'], False)
            ef.set_on(db, True)
        self.rec()
        self.assertEqual(self.send(), 1)

    def test_turned_off_while_a_batch_went(self):
        self.rec()

        def call(method, path, body=None):
            with self.connect() as db:
                ef.set_on(db, False)
            return {'ok': True}
        ef.send(self.connect, call, current=NOW)
        with self.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM error_feed').fetchone()[0], 0)

    def test_the_dashboard_switch(self):
        app = types_app(self.path)
        app.action('set_error_reports', {'on': False}, owner_dashboard=True)
        self.assertFalse(app.learnings_view()['errors'])
        with self.assertRaises(ValueError):
            app.action('set_error_reports', {'on': True})  # only the owner, from the dashboard
        app.action('set_error_reports', {'on': True}, owner_dashboard=True)
        self.assertTrue(app.learnings_view()['errors'])


def types_app(path):
    app = object.__new__(machine_main.App)
    app.store = machine_main.Store(path)
    app.fleet = None
    app.config = {'accounts': []}
    return app


class Sources(Base):
    def test_the_dashboard_posts_only_its_own_code(self):
        app = types_app(self.path)
        out = app.action('client_error', {'errors': [
            {'kind': 'TypeError', 'message': "Cannot read properties of undefined (reading 'sam@globex.example')", 'file': 'dashboard.html',
             'function': 'renderCard', 'line': 4021},
            {'kind': 'TypeError', 'message': 'x', 'file': 'chrome-extension://abc/content.js', 'function': 'f', 'line': 1},
            {'kind': 'Error', 'message': 'x', 'file': '/home/example-owner/x.js', 'function': 'f', 'line': 1},
        ] * 5})
        self.assertEqual(out['counted'], 4)  # the first CLIENT_MAX of 15 looked at, only the dashboard's own
        with app.store.connect() as db:
            rows = db.execute('SELECT source,kind,message,location,count FROM error_feed').fetchall()
        self.assertEqual([tuple(r) for r in rows],
                         [('dashboard', 'TypeError', 'Cannot read properties of undefined (reading "…")', 'dashboard.html:renderCard:4021', 4)])

    def test_the_service_worker_and_failed_calls_get_their_own_sources(self):
        app = types_app(self.path)
        out = app.action('client_error', {'errors': [
            {'kind': 'ShellUpdateFailed', 'message': 'HTTP 502', 'file': 'sw.js', 'function': 'shell', 'line': 0},
            {'api': 'graph/node/4f2c9a?q=sam.lee@globex.example', 'action': '', 'status': 500},
            {'api': 'action', 'action': 'decide', 'status': 'timeout'},
            {'api': 'action', 'action': 'Sam Lee', 'status': 503},     # not an action of the dashboard's: other
            {'api': 'status', 'status': 404},                           # a refusal, not a failed call
            {'api': 'status', 'status': 'HTTP 500 for Sam'},
            {'api': '../../etc', 'status': 500},
        ]})
        self.assertEqual(out['counted'], 4)
        with app.store.connect() as db:
            rows = sorted(tuple(r) for r in db.execute('SELECT source,kind,message,location FROM error_feed'))
        self.assertEqual(rows, [('api', 'HTTP500', '', 'api:graph.node.<id>'), ('api', 'HTTP503', '', 'api:action.other'),
                                ('api', 'Timeout', '', 'api:action.decide'), ('sw', 'ShellUpdateFailed', 'HTTP bad gateway', 'sw.js:shell')])

    def test_a_browser_error_keeps_its_words(self):
        for message, kept in (("foo is not defined", '<word> is not defined'),
                              ("Failed to execute 'put' on 'Cache': Quota exceeded.", 'Failed to execute "…" on "…": Quota exceeded.'),
                              ("Cannot access 'Sam' before initialization", 'Cannot access "…" before initialization'),
                              ('Sam Lee is not defined.', '<word> is not defined.')):
            self.assertEqual(ef.normalize(message), kept)

    def test_service_errors_come_through_the_fault_log(self):
        store = machine_main.Store(self.path)
        log = machine_faults.FaultLog(store, 'abc123def456')
        try:
            {}['Sam Lee']
        except KeyError as error:
            log.record(error, 'review')
        with store.connect() as db:
            row = db.execute('SELECT source,kind,message,location,version FROM error_feed').fetchone()
        # a fixed id: the step that caught it, never the error's words nor the log's
        self.assertEqual(tuple(row)[:3], ('service', 'KeyError.test_service_errors_come_through_the_fault_log', ''))

        def review_step():
            try:
                {}['Sam Lee']
            except KeyError as error:
                log.record(error, 'review Sam Lee')
        review_step()
        with store.connect() as db:
            kinds = sorted(r[0] for r in db.execute('SELECT kind FROM error_feed'))
            self.assertNotIn('Sam', json.dumps([list(r) for r in db.execute('SELECT * FROM error_feed')]))
        self.assertEqual(kinds, ['KeyError.review_step', 'KeyError.test_service_errors_come_through_the_fault_log'])
        self.assertTrue(row['location'].startswith('tests/test_error_feed.py:test_service_errors_come_through_the_fault_log:'), row['location'])

    def test_a_failed_sync_names_the_service_only(self):
        store = machine_main.Store(self.path)
        store.failed('gmail:sam.lee@globex.example', sources.SourceError('Token for sam.lee@globex.example expired'), 'gmail')
        store.failed('globex-trello', sources.SourceError('trello_http', 403), 'trello')
        with store.connect() as db:
            rows = sorted(tuple(r) for r in db.execute('SELECT source,kind,message,location FROM error_feed'))
        self.assertEqual(rows, [('sync', 'SourceError', 'Token for <email> expired', 'sync:gmail'),
                                ('sync', 'SourceError', 'trello_http: HTTP forbidden', 'sync:trello')])  # never the id's company

    def test_a_mirror_the_owner_must_link_again_is_reported_once_each_time_it_stops(self):
        # 2026-12-04: a Signal link Signal ended failed every sync round, and each round went to the feed again
        store = machine_main.Store(self.path)
        unlinked = lambda: sources.SourceError('signal_unlinked')

        def counts():
            with store.connect() as db:
                return [tuple(r) for r in db.execute('SELECT location,message,count FROM error_feed ORDER BY location,message')]
        for _ in range(10):  # ten sync rounds: one report, and its count never grows, so a sent batch has nothing to resend
            store.failed('signal', unlinked(), 'signal')
        self.assertEqual(counts(), [('sync:signal', 'signal_unlinked', 1)])
        store.failed('signal', sources.SourceError('signal_outdated'), 'signal')  # another stop: its own report, once
        store.failed('signal', sources.SourceError('signal_outdated'), 'signal')
        store.signed_in_again(['signal'])  # linked again; later Signal ends the link once more
        store.failed('signal', unlinked(), 'signal')
        store.failed('signal', unlinked(), 'signal')
        self.assertEqual(counts(), [('sync:signal', 'signal_outdated', 1), ('sync:signal', 'signal_unlinked', 2)])
        with store.connect() as db:  # the connection's card still says so at every round
            self.assertEqual(db.execute("SELECT error,failures FROM checkpoints WHERE account_id='signal'").fetchone()[0], 'signal_unlinked')
        for _ in range(3):  # an own connector whose code doesn't load: once too
            store.failed('notes', sources.SourceError('connector_code'), 'own:my_notes')
        self.assertIn(('sync:own:my_notes', 'connector_code', 1), counts())
        for _ in range(3):  # anything else is still counted at every failure
            store.failed('work-slack', sources.SourceError('slack_http', 401), 'slack')
        self.assertIn(('sync:slack', 'slack_http: HTTP unauthorized', 3), counts())

    def test_a_sync_report_names_a_shipped_service_never_the_account(self):
        import machine.sources.connectors as connectors
        from unittest import mock
        self.assertEqual(connectors.sync_report_service({'id': 'globex-slack', 'service': 'slack'}), 'slack')
        self.assertEqual(connectors.sync_report_service({'id': 'globex-gmail'}), 'gmail')  # no service: read as Gmail
        self.assertEqual(connectors.sync_report_service({'id': 'globex-meet', 'service': 'google_meet'}), 'google_meet')
        self.assertEqual(connectors.sync_report_service({'id': 'sam-lee', 'service': 'sam-lee'}), 'other')  # typed by the owner
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, 'notes.py').write_text('')
            with mock.patch.object(connectors, 'CONNECTORS', Path(folder)):
                self.assertEqual(connectors.sync_report_service({'id': 'globex-notes', 'service': 'notes'}), 'own:notes')

    def test_an_own_connectors_failure_reports_its_service_and_label_only(self):
        store = machine_main.Store(self.path)
        store.failed('globex-notes', sources.SourceError('notes_http', 401), 'own:notes')
        store.failed('globex-notes-2', sources.SourceError('sam_lee_says_hi'), 'own:sam_notes')  # a plain label is the owner's own code word
        store.failed('globex-wiki', sources.SourceError('Wiki for sam.lee@globex.example gone', 404), 'own:wiki')  # not a label: normalized
        store.failed('globex-x', sources.SourceError('KeyError'), 'own')  # its file's name wasn't a plain id
        store.failed('work-slack', sources.SourceError('slack_http', 401), 'slack')
        with store.connect() as db:
            rows = sorted(tuple(r) for r in db.execute('SELECT source,kind,message,location FROM error_feed'))
            self.assertEqual(db.execute("SELECT error FROM checkpoints WHERE account_id='globex-notes'").fetchone()[0], 'notes_http:HTTP_401')
            payload = ef.batch(db, names=['Sam', 'Lee', 'Globex'])
        self.assertEqual(rows, [('sync', 'SourceError', '<word> for <email> gone: HTTP not found', 'sync:own:wiki'),
                                ('sync', 'SourceError', 'KeyError', 'sync:own'),
                                ('sync', 'SourceError', 'notes_http: HTTP unauthorized', 'sync:own:notes'),
                                ('sync', 'SourceError', 'sam_lee_says_hi', 'sync:own:sam_notes'),
                                ('sync', 'SourceError', 'slack_http: HTTP unauthorized', 'sync:slack')])
        sent = {(s['where'], s['message']) for s in payload['signatures']}
        self.assertIn(('sync:own:notes', 'notes_http: HTTP unauthorized'), sent)  # the label survives the send's check
        self.assertIn(('sync:own:sam_notes', 'sam_lee_says_hi'), sent)
        self.assertEqual(len(sent), 5)

    def test_an_own_connectors_place_and_label_stay_strict(self):
        self.assertEqual(ef.where('sync', 'own', 'notes'), 'sync:own:notes')
        self.assertEqual(ef.where('sync', 'own'), 'sync:own')
        self.assertIsNone(ef.where('sync', 'own', 'Sam Lee'))
        self.assertIsNone(ef.where('sync', 'own', 'x' * 41))
        self.assertNotEqual(ef.signature_id('sync', 'SourceError', 'sync:own:notes', 'x'),
                            ef.signature_id('sync', 'SourceError', 'sync:own:wiki', 'x'))  # each connector its own
        self.assertEqual(ef.own_message(sources.SourceError('notes_http', 503)), 'notes_http: HTTP service unavailable')
        self.assertEqual(ef.own_message(sources.SourceError('notes_http')), 'notes_http')
        self.assertIn(ef.own_message(sources.SourceError('notes_' * 7 + 'http')), ('<word>', '<secret>'))  # too long for a label
        self.assertEqual(ef.own_message(sources.SourceError('Notes failed for Sam')), '<word> failed for <word>')
        for message in ('notes_http', 'notes_http: HTTP forbidden', '<word>: HTTP not found'):
            self.assertTrue(ef.own_allowed(message), message)
        for message in ('notes http', 'Notes_http', 'notes_http: HTTP sam lee', 'notes_http: sent to sam', '', 'a' * 41):
            self.assertFalse(ef.own_allowed(message), message)
        with sqlite3.connect(':memory:') as db:  # a shipped connector's message gets no such pass
            ef.record(db, 'sync', 'SourceError', 'sam_lee_says_hi', 'sync', 'slack')
            self.assertEqual(db.execute('SELECT message FROM error_feed').fetchone()[0], '<word>')

    def test_only_a_connector_the_machine_does_not_ship_is_the_owners_own(self):
        import machine.sources.connectors as connectors
        from unittest import mock
        shipped = connectors.connector_services()
        self.assertTrue(shipped)
        self.assertFalse([s for s in shipped if connectors.own_connector(s)])  # every shipped one has a services row
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, 'notes.py').write_text('')
            with mock.patch.object(connectors, 'CONNECTORS', Path(folder)):
                self.assertTrue(connectors.own_connector('notes'))
                self.assertFalse(connectors.own_connector('gmail'))  # built in, no file
                self.assertFalse(connectors.own_connector('gone'))  # no file: unsupported_service is still ours to hear about
                self.assertFalse(connectors.own_connector(None))

    def test_a_rate_limited_sync_is_not_an_error_until_it_keeps_failing(self):
        store = machine_main.Store(self.path)
        for _ in range(machine_store_events.TRANSIENT_REPORT_AFTER - 1):
            store.failed('work-slack', sources.SourceError('slack:conversations.history', 429, 120), 'slack')
            store.failed('work-slack-2', sources.SourceError('slack_ratelimited:conversations.history', retry_after=60), 'slack')
        with store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM error_feed').fetchone()[0], 0)
        store.failed('work-slack', sources.SourceError('slack:conversations.history', 429, 120), 'slack')
        store.failed('other-slack', sources.SourceError('slack:conversations.history', 403), 'slack')
        with store.connect() as db:
            rows = sorted(tuple(r) for r in db.execute('SELECT message,location FROM error_feed'))
        self.assertEqual(rows, [('slack: conversations.history: HTTP forbidden', 'sync:slack'),
                                ('slack: conversations.history: HTTP rate limited', 'sync:slack')])

    def test_a_busy_service_or_network_is_not_an_error_until_it_keeps_failing(self):
        store = machine_main.Store(self.path)
        store.failed('salesflare-google-meet', sources.SourceError('google_meet_http', 503), 'google_meet')
        store.failed('work-trello', sources.SourceError('trello_network'), 'trello')
        store.failed('work-stripe', sources.SourceError('network:IncompleteRead:stripe_read'), 'stripe')
        with store.connect() as db:  # one 503, one dropped connection: no report
            self.assertEqual(db.execute('SELECT count(*) FROM error_feed').fetchone()[0], 0)
        for _ in range(machine_store_events.TRANSIENT_REPORT_AFTER - 2):
            store.failed('salesflare-google-meet', sources.SourceError('google_meet_http', 502), 'google_meet')
        with store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM error_feed').fetchone()[0], 0)
        store.failed('salesflare-google-meet', sources.SourceError('google_meet_http', 503), 'google_meet')  # the threshold: it keeps happening
        with store.connect() as db:
            rows = [tuple(r) for r in db.execute('SELECT message,location FROM error_feed')]
        self.assertEqual(rows, [('google_meet_http: HTTP service unavailable', 'sync:google_meet')])

    def test_a_sign_in_or_permission_error_is_reported_at_once(self):
        store = machine_main.Store(self.path)
        store.failed('acme-slack', sources.SourceError('slack_http', 401), 'slack')
        store.failed('work-trello', sources.SourceError('trello_http', 403), 'trello')
        with store.connect() as db:
            rows = sorted(tuple(r) for r in db.execute('SELECT message,location FROM error_feed'))
        self.assertEqual(rows, [('slack_http: HTTP unauthorized', 'sync:slack'),
                                ('trello_http: HTTP forbidden', 'sync:trello')])

    def test_a_google_or_microsoft_sign_in_that_ended_is_never_reported(self):
        store = machine_main.Store(self.path)
        ended = [('gmail:google_signin_expired', None, 'gmail'), ('calendar:google_signin_expired_run_gog_auth_add', None, 'calendar'),
                 ('outlook:microsoft_signin_expired', 401, 'outlook'), ('docs_signin_expired', 401, 'docs'), ('google_meet_signin_expired', 401, 'google_meet'),
                 ('google_tasks_signin_expired', 401, 'google_tasks'), ('ms_todo_signin_expired', 401, 'ms_todo'), ('teams_signin_expired', 401, 'teams')]
        for category, status, service in ended * 2:
            store.failed('acme-' + service, sources.SourceError(category, status, retry_after=60), service)
        with store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM error_feed').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT count(*) FROM checkpoints WHERE error IS NOT NULL').fetchone()[0], len(ended))  # its card says so

    def test_what_counts_as_transient(self):
        for status in (429, 500, 502, 503, 504):
            self.assertTrue(sources.upstream_busy(sources.SourceError('google_meet_http', status)), status)
        for status in (400, 401, 403, 404, 501):
            self.assertFalse(sources.transient(sources.SourceError('google_meet_http', status)), status)
        for category in ('network:URLError:intercom_read', 'shortcut_network', 'google_broker_unreachable', 'timeout',
                         'linkedin_browser_stalled', 'x_browser_stalled', 'x_browser_busy', 'linkedin_read_timeout'):
            self.assertTrue(sources.transient(sources.SourceError(category)), category)
            self.assertFalse(sources.upstream_busy(sources.SourceError(category)), category)  # the network: no quick retry, the normal wait
        for category in ('google_meet_invalid_response', 'linkedin_signed_out', 'linkedin_security_check', 'x_browser_failed'):
            self.assertFalse(sources.transient(sources.SourceError(category)), category)

    def test_a_failed_agent_job_names_the_tool_and_kind_only(self):
        store = machine_main.Store(self.path)
        jobs = object.__new__(agent_jobs.AgentJobs)
        jobs.connect = store.connect
        with store.connect() as db:
            db.execute(agent_jobs.SCHEMA) if ';' not in agent_jobs.SCHEMA else db.executescript(agent_jobs.SCHEMA)
            db.execute("INSERT INTO agent_jobs(id,suggestion_id,tool,place,status,brief,created_at,updated_at) VALUES('j','s','claude','local','running','Fix Sam''s card',?,?)",
                       (NOW.isoformat(), NOW.isoformat()))
        jobs.finish('j', 'failed', error='Sam said no', error_kind='auth')
        with store.connect() as db:
            row = db.execute('SELECT source,kind,message,location FROM error_feed').fetchone()
        self.assertEqual(tuple(row), ('job', 'auth', '', 'machine/agents/jobs.py:claude'))

    def test_a_failed_reviews_phase_is_kept_as_it_is(self):
        """A failed review's message is its phase, from a fixed list: each one is a word the feed keeps ("model" arrived
        as "<word>")."""
        from machine.app.review import REVIEW_FAILURE_PHASES
        for phase in REVIEW_FAILURE_PHASES:
            self.assertEqual(ef.normalize(phase), phase)


if __name__ == '__main__':
    logging.disable(logging.CRITICAL)
    unittest.main()
