"""Signal chats: the pinned signal-cli (pins/signal-pin.json),the link as a device of the phone, what arrives becoming events, the outbox
that sends only what the owner approved, and the catalog. A stand-in for signal-cli: nothing here talks to Signal or
downloads anything."""
import argparse
import contextlib
import datetime as dt
import gc
import hashlib
import importlib.util
import io
import itertools
import json
import re
import sys
import tarfile
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from machine import message_seal  # noqa: E402
import next_actions as n  # noqa: E402
import onboarding  # noqa: E402
import signal_mirror as sm  # noqa: E402
from machine.setup import signal_release as sr  # noqa: E402
from machine.sending import signal_send  # noqa: E402
from machine.chat_stores import signal_store as ss  # noqa: E402
from machine.sources import groups  # noqa: E402
from machine.app import action_runs  # noqa: E402

spec = importlib.util.spec_from_file_location('assistant_signal', ROOT / 'assistant.py')
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
spec = importlib.util.spec_from_file_location('signal_pin', ROOT / 'scripts/signal_pin.py')
signal_pin = importlib.util.module_from_spec(spec)
spec.loader.exec_module(signal_pin)

NUMBER = '+15555550100'  # a fictional number (555-01xx)
PAT = '11111111-1111-4111-8111-111111111111'
LEE = '22222222-2222-4222-8222-222222222222'
OWN = '33333333-3333-4333-8333-333333333333'
GROUP = 'Z3JvdXAtaWQtZm9yLXRlc3Rz'
NOW_MS = int(dt.datetime.now(dt.timezone.utc).timestamp() * 1000)


class Cli:
    """A stand-in for signal-cli's JSON-RPC: answers per method, and every call kept."""

    def __init__(self, **answers):
        self.answers, self.calls = answers, []

    def __call__(self, method, params=None, wait=None):
        self.calls.append((method, params))
        answer = self.answers.get(method)
        if isinstance(answer, list) and answer and isinstance(answer[0], (Exception, dict)) and method in ('finishLink', 'send'):
            answer = answer.pop(0)
        if isinstance(answer, Exception):
            raise answer
        return answer() if callable(answer) else answer

    call = __call__


def account(folder):
    return {'id': 'personal-signal', 'service': 'signal', 'transport': 'signal_mirror', 'store': str(folder),
            'identity_sha256': ss.identity(NUMBER), 'boundary': 'personal:signal'}


def mirror(folder, **answers):
    cli = Cli(listContacts=[{'uuid': PAT, 'name': 'Pat Example', 'number': '+15555550101'}, {'uuid': LEE, 'profile': {'givenName': 'Lee'}}],
              listGroups=[{'id': GROUP, 'name': 'Book club'}], **answers)
    m = sm.Mirror(cli, folder, ss.sealer(folder), NUMBER, sleep=lambda _: None, clock=lambda: 1000.0)
    ss.set_state(m.db, identity=ss.identity(NUMBER), account=NUMBER, uuid=OWN, linked_at=ss.now())
    m.refresh_names()
    return m, cli


def incoming(source, at, text=None, name='Pat Example', **data):
    return {'sourceUuid': source, 'sourceName': name, 'timestamp': at,
            'dataMessage': {'timestamp': at, **({'message': text} if text is not None else {}), **data}}


def rows(m):
    return {(r['chat_id'], r['author'], r['sent_at']): dict(r) for r in m.db.execute('SELECT * FROM signal_messages')}


# ---------------------------------------------------------------- the pinned signal-cli

class Release(unittest.TestCase):
    def test_the_pin_names_a_release_and_checksums_for_each_build(self):
        data = sr.pin()
        self.assertEqual(data['repository'], 'AsamK/signal-cli')
        self.assertEqual(data['license'], 'GPL-3.0-only')
        for build in data['builds'].values():
            self.assertRegex(build['sha256'], r'^[0-9a-f]{64}$')
            self.assertTrue(sr.download_url(data, next(k for k, b in data['builds'].items() if b is build))
                            .startswith('https://github.com/AsamK/signal-cli/releases/download/' + data['tag'] + '/'))

    def test_install_checks_the_checksum_before_unpacking_and_keeps_one_version(self):
        blob = io.BytesIO()
        with tarfile.open(fileobj=blob, mode='w:gz') as archive:
            for name, body in (('signal-cli', b'#!/bin/sh\n'), ('../escape', b'no')):
                info = tarfile.TarInfo(name)
                info.size, info.mode = len(body), 0o755
                archive.addfile(info, io.BytesIO(body))
        blob = blob.getvalue()
        data = {'repository': 'AsamK/signal-cli', 'tag': 'v0.0.1', 'license': 'GPL-3.0-only',
                'builds': {'linux_amd64': {'archive': 'x.tar.gz', 'sha256': hashlib.sha256(blob).hexdigest(), 'binary': 'signal-cli'},
                           'java': {'archive': 'y.tar.gz', 'sha256': '0' * 64, 'binary': 'bin/signal-cli', 'java': 25}}}
        with tempfile.TemporaryDirectory() as base:
            (Path(base) / '0.0.0').mkdir()
            with self.assertRaisesRegex(RuntimeError, 'checksum'):
                sr.install(base, data, 'linux_amd64', fetch=lambda url: blob + b'x')
            self.assertIsNone(sr.installed(base, data, 'linux_amd64'))
            program = sr.install(base, data, 'linux_amd64', fetch=lambda url: blob)
            self.assertEqual(program, Path(base) / '0.0.1' / 'signal-cli')
            self.assertFalse((Path(base) / 'escape').exists())
            self.assertFalse((Path(base) / '0.0.0').exists())
            self.assertIn('GPL-3.0-only', (Path(base) / '0.0.1' / 'NOTICE').read_text())
            with self.assertRaisesRegex(RuntimeError, 'Java 25'):
                sr.install(base, data, 'java', fetch=lambda url: blob, java=lambda: 21)

    def test_downloads_only_from_its_own_releases(self):
        with self.assertRaises(RuntimeError):
            sr._fetch('https://example.com/signal-cli.tar.gz')

    def test_the_monthly_bump_pins_the_newest_release_with_its_checksums(self):
        data = {'repository': 'AsamK/signal-cli', 'tag': 'v0.1.2', 'license': 'GPL-3.0-only',
                'builds': {'linux_amd64': {'archive': 'signal-cli-0.1.2-Linux-native.tar.gz', 'sha256': '0' * 64, 'binary': 'signal-cli'},
                           'java': {'archive': 'signal-cli-0.1.2.tar.gz', 'sha256': '0' * 64, 'binary': 'signal-cli-0.1.2/bin/signal-cli', 'java': 25}}}
        release = {'tag_name': 'v0.1.3', 'assets': [{'name': 'signal-cli-0.1.3-Linux-native.tar.gz', 'digest': 'sha256:' + 'a' * 64},
                                                    {'name': 'signal-cli-0.1.3.tar.gz', 'digest': 'sha256:' + 'b' * 64},
                                                    {'name': 'signal-cli-0.1.3.tar.gz.asc', 'digest': None}]}
        tag, sums = signal_pin.newest('AsamK/signal-cli', lambda url, accept: json.dumps(release).encode())
        new = signal_pin.updated_pin(data, tag, sums)
        self.assertEqual(new['tag'], 'v0.1.3')
        self.assertEqual(new['builds']['linux_amd64'], {'archive': 'signal-cli-0.1.3-Linux-native.tar.gz', 'sha256': 'a' * 64, 'binary': 'signal-cli'})
        self.assertEqual(new['builds']['java']['binary'], 'signal-cli-0.1.3/bin/signal-cli')
        self.assertEqual(new['builds']['java']['sha256'], 'b' * 64)
        with self.assertRaises(SystemExit):
            signal_pin.updated_pin(data, tag, {'signal-cli-0.1.3.tar.gz': 'b' * 64})  # a build without its archive
        for odd in ('nightly', 'v0.1.3-rc1'):
            with self.assertRaises(SystemExit):
                signal_pin.newest('AsamK/signal-cli', lambda url, accept, odd=odd: json.dumps({'tag_name': odd}).encode())
        blob = b'archive'
        good = {**new, 'builds': {'java': {**new['builds']['java'], 'sha256': hashlib.sha256(blob).hexdigest()}}}
        with contextlib.redirect_stdout(io.StringIO()):
            signal_pin.verify(good, fetch=lambda url: blob)
            with self.assertRaises(SystemExit):
                signal_pin.verify(good, fetch=lambda url: blob + b'x')
        line = '| [signal-cli](https://github.com/AsamK/signal-cli) 0.1.2, downloaded from its GitHub releases'
        self.assertIn('signal-cli) 0.1.3, downloaded', signal_pin.notices(line, new))
        self.assertIn(f"signal-cli) {sr.version()},", (ROOT / 'THIRD_PARTY_NOTICES.md').read_text())


# ---------------------------------------------------------------- linking

class Linking(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.store = Path(self.tmp.name) / 'signal'

    def link(self, cli, clock):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            try:
                sm.link(cli, self.store, ss.sealer(self.store), wait=600, clock=clock)
            except RuntimeError as error:
                return [json.loads(line) for line in out.getvalue().splitlines()], str(error)
        return [json.loads(line) for line in out.getvalue().splitlines()], None

    def test_a_new_code_follows_until_it_is_scanned_and_only_a_hash_of_the_number_is_said(self):
        uri = 'sgnl://linkdevice?uuid=abc&pub_key=def'
        cli = Cli(startLink={'deviceLinkUri': uri}, finishLink=[sm.RpcError({'message': 'timeout'}), {'number': NUMBER}])
        events, error = self.link(cli, itertools.count(0, 100).__next__)
        self.assertIsNone(error)
        self.assertEqual([e['event'] for e in events], ['qr', 'qr', 'connected'])
        self.assertTrue(all(re.fullmatch('[01]+', row) for row in events[0]['matrix']))
        self.assertEqual(events[-1]['identity'], ss.identity(NUMBER))
        self.assertNotIn(NUMBER, json.dumps(events))
        self.assertIn(('finishLink', {'deviceLinkUri': uri, 'deviceName': 'The Machine'}), cli.calls)
        with ss.connect(self.store) as db:
            state = ss.get_state(db)
        self.assertEqual((state['identity'], state.get('error')), (ss.identity(NUMBER), None))

    def test_an_unscanned_code_stops_after_the_wait(self):
        def unscanned():
            raise sm.RpcError({'message': 'timeout'})
        cli = Cli(startLink={'deviceLinkUri': 'sgnl://linkdevice?uuid=a&pub_key=b'}, finishLink=unscanned)
        events, error = self.link(cli, itertools.count(0, 100).__next__)
        self.assertEqual(error, 'qr_expired')
        self.assertEqual({e['event'] for e in events}, {'qr'})  # a fresh code each round, never a link
    def test_unlinked_on_the_phone_stops_for_good_and_never_links_again_by_itself(self):
        m, _ = mirror(self.store)
        note = {'method': 'receive', 'params': {'exception': {'type': 'org.signal.AuthorizationFailedException'}}}
        self.assertEqual(m.on_notification(note), 'unlinked')
        self.assertEqual(m.on_notification({'method': 'receive', 'params': {'exception': {'type': 'x.DeprecatedVersionException'}}}), 'outdated')
        ss.set_state(m.db, error='unlinked')
        args = argparse.Namespace(cli='/nonexistent/signal-cli', base=None, store=str(self.store), database=None, command='follow')
        self.assertEqual(sm.run(args), 0)  # nothing started: the owner links it again from Connections
        with self.assertRaisesRegex(a.SourceError, 'signal_unlinked'):
            a.Signal({}, account(self.store)).profile()
        ss.set_state(m.db, error='outdated')
        with self.assertRaisesRegex(a.SourceError, 'signal_outdated'):
            a.Signal({}, account(self.store)).profile()
        with self.assertRaisesRegex(a.SourceError, 'account_identity_mismatch'):
            ss.set_state(m.db, error=None)
            a.Signal({}, {**account(self.store), 'identity_sha256': 'other'}).profile()

    def follow_cli(self, stderr, code):
        """follow() against a stand-in signal-cli that writes these stderr lines and exits with this code at its start."""
        m, _ = mirror(self.store)
        script = Path(self.tmp.name) / 'fake_signal_cli.py'
        script.write_text(f'import sys\nsys.stderr.write({stderr!r})\nsys.exit({code})\n')
        rpc = sm.Rpc([sys.executable, str(script)])
        err = io.StringIO()
        try:
            rpc.process.wait(timeout=5)  # exercise startup with the child already gone
            gc.collect()  # earlier tests' leftovers warn now, not into the journal captured below
            with contextlib.redirect_stderr(err), mock.patch.object(rpc, 'call') as call:
                m.call = call
                result = sm.follow(rpc, m, clock=itertools.count(0, 0.01).__next__)
                call.assert_not_called()
        finally:
            rpc.close()
        error = ss.get_state(m.db).get('error')
        m.db.close()
        return result, error, err.getvalue()

    def test_a_device_signal_cli_no_longer_runs_for_stops_for_good_instead_of_restarting(self):
        result, error, journal = self.follow_cli(f'User {NUMBER} is not registered.\n' + 'More diagnostics\n' * 25, 1)
        self.assertEqual((result, error), (0, 'unlinked'))  # the service stays down; Connections asks to link again
        self.assertEqual(journal, 'signal-cli stopped (exit code 1): account is not registered\n')

    def test_other_stops_are_retried_and_log_only_the_exit_code(self):
        cases = ((1, f'WARN Receive failed for {NUMBER}\n'), (3, f'User {NUMBER} is not registered.\n'), (2, ''))
        for code, stderr in cases:
            with self.subTest(code=code):
                result, error, journal = self.follow_cli(stderr, code)
                self.assertEqual((result, error), (sm.TEMPORARY, None))
                self.assertEqual(journal, f'signal-cli stopped (exit code {code})\n')


# ---------------------------------------------------------------- what arrives

class Arriving(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.store = Path(self.tmp.name) / 'signal'
        self.m, _ = mirror(self.store)

    def test_reaction_and_removal_are_distinct_structured_rows(self):
        from machine.sources.signal_chats import signal_event, Signal
        m, t = self.m, NOW_MS
        for offset, remove in ((1, False), (2, True)):
            self.assertTrue(m.on_envelope(incoming(PAT, t + offset, reaction={
                'emoji': '👍', 'targetAuthorUuid': OWN, 'targetSentTimestamp': t, 'isRemove': remove})))
        account = {'id': 'signal', 'store': str(self.store)}
        events = [signal_event(account, row) for row in Signal({}, account).messages('')]
        self.assertEqual([e['metadata']['reaction'] for e in events], [
            {'to': f'me:{t}', 'emoji': '👍'}, {'to': f'me:{t}', 'emoji': ''}])
        self.assertFalse(any(e['deleted'] for e in events))

    def test_mentions_read_as_names_never_account_ids_or_the_bare_mark(self):
        # Signal keeps a mention as U+FFFC in the text and says who by UTF-16 offset (an emoji before it counts twice)
        m, t = self.m, NOW_MS
        text = '👋 ￼ and ￼, and ￼?'
        self.assertTrue(m.on_envelope(incoming(PAT, t, text, groupInfo={'groupId': GROUP, 'type': 'DELIVER'}, mentions=[
            {'name': LEE, 'uuid': LEE, 'start': 3, 'length': 1},  # a contact: their chat's name
            {'name': '+15555550109', 'number': '+15555550109', 'uuid': '44444444-4444-4444-8444-444444444444', 'start': 9, 'length': 1},
            {'uuid': '55555555-5555-4555-8555-555555555555', 'start': 16, 'length': 1}])))  # nobody known: never the ID
        [row] = rows(m).values()
        said = m.seal.open(row['text'])
        self.assertEqual(said, '👋 @Lee and @+15555550109, and @someone?')
        self.assertNotIn('￼', said)
        self.assertEqual(m.mentions_named('￼ hi', None), '@someone hi', 'a mark without its mention')

    def test_messages_groups_attachments_edits_and_deletes(self):
        m, t = self.m, NOW_MS
        self.assertTrue(m.on_envelope(incoming(PAT, t, 'Lunch on Friday?')))
        self.assertTrue(m.on_envelope(incoming(LEE, t + 1, 'Chapter 3 tonight', name='Lee', groupInfo={'groupId': GROUP, 'type': 'DELIVER'})))
        self.assertTrue(m.on_envelope(incoming(PAT, t + 2, attachments=[{'contentType': 'image/jpeg', 'id': 'x'}])))
        self.assertTrue(m.on_envelope(incoming(PAT, t + 3, 'secret', viewOnce=True, attachments=[{'contentType': 'image/jpeg'}])))
        self.assertTrue(m.on_envelope({'sourceUuid': PAT, 'sourceName': 'Pat Example', 'timestamp': t + 9,
                                       'editMessage': {'targetSentTimestamp': t, 'dataMessage': {'message': 'Lunch on Saturday?'}}}))
        self.assertTrue(m.on_envelope({'sourceUuid': OWN, 'timestamp': t + 4, 'syncMessage': {'sentMessage': {
            'destinationUuid': PAT, 'timestamp': t + 4, 'message': 'Sure'}}}))
        self.assertTrue(m.on_envelope(incoming(PAT, t + 5, 'oops')))
        self.assertTrue(m.on_envelope(incoming(PAT, t + 6, remoteDelete={'timestamp': t + 5})))
        # skipped: Note to Self, reactions, a group change without text, someone without an account ID
        self.assertFalse(m.on_envelope({'sourceUuid': OWN, 'syncMessage': {'sentMessage': {'destinationUuid': OWN, 'timestamp': t + 7, 'message': 'note'}}}))
        self.assertFalse(m.on_envelope(incoming(PAT, t + 8, reaction={'emoji': '+1'})))
        self.assertFalse(m.on_envelope(incoming(LEE, t + 8, groupInfo={'groupId': GROUP, 'type': 'UPDATE'})))
        self.assertFalse(m.on_envelope(incoming('not-an-id', t + 8, 'hi')))

        kept = rows(m)
        self.assertEqual(len(kept), 6)
        seal = ss.sealer(self.store)
        first = kept[(PAT, PAT, t)]
        self.assertEqual((seal.open(first['text']), first['edited']), ('Lunch on Saturday?', 1))
        self.assertEqual(kept[(PAT, PAT, t + 2)]['media_type'], 'photo')
        self.assertEqual((seal.open(kept[(PAT, PAT, t + 3)]['text']), kept[(PAT, PAT, t + 3)]['media_type']), ('', 'view-once media'))
        self.assertEqual((kept[(PAT, PAT, t + 5)]['deleted'], kept[(PAT, PAT, t + 5)]['text']), (1, None))
        self.assertEqual(seal.open(kept[(PAT, 'me', t + 4)]['text']), 'Sure')
        self.assertIn(('g:' + GROUP, LEE, t + 1), kept)
        raw = (self.store / ss.DB_NAME).read_bytes()
        for plain in (b'Lunch', b'Chapter 3', b'Pat Example', b'Book club', b'secret'):
            self.assertNotIn(plain, raw)  # sealed, names too

    def test_a_message_edited_again_stays_one_message(self):
        # Signal names an edited message by its latest edit, also in a reply, a reaction and a deletion
        m, t = self.m, NOW_MS

        def edit(at, target, text):
            return {'sourceUuid': PAT, 'timestamp': at, 'editMessage': {'targetSentTimestamp': target, 'dataMessage': {'timestamp': at, 'message': text}}}
        m.on_envelope(incoming(PAT, t, 'Lunch at noon'))
        m.on_envelope(edit(t + 10, t, 'Lunch at one'))
        m.on_envelope(edit(t + 20, t + 10, 'Lunch at two'))
        self.assertEqual({k: m.seal.open(r['text']) for k, r in rows(m).items()}, {(PAT, PAT, t): 'Lunch at two'})
        m.on_envelope(incoming(PAT, t + 30, 'As I said', quote={'id': t + 20, 'authorUuid': PAT}))
        self.assertEqual(rows(m)[(PAT, PAT, t + 30)]['quote_sent_at'], t)
        m.on_envelope(incoming(PAT, t + 40, remoteDelete={'timestamp': t + 20}))
        self.assertEqual((rows(m)[(PAT, PAT, t)]['deleted'], rows(m)[(PAT, PAT, t)]['text']), (1, None))

    def test_the_owners_message_edited_again_on_the_phone_stays_one_message(self):
        m, t = self.m, NOW_MS

        def sent(at, **fields):
            return {'sourceUuid': OWN, 'timestamp': at, 'syncMessage': {'sentMessage': {'destinationUuid': PAT, 'timestamp': at, **fields}}}
        m.on_envelope(sent(t, message='Sure'))
        for n, text in ((1, 'Sure, at one'), (2, 'Sure, at two')):
            m.on_envelope(sent(t + n, editMessage={'targetSentTimestamp': t + n - 1, 'dataMessage': {'timestamp': t + n, 'message': text}}))
        self.assertEqual({k: m.seal.open(r['text']) for k, r in rows(m).items()}, {(PAT, 'me', t): 'Sure, at two'})

    def test_a_reply_to_the_owners_message_names_it_as_it_is_kept(self):
        from machine import quotes
        from machine.sources.signal_chats import signal_event, Signal
        m, t = self.m, NOW_MS
        m.on_envelope({'sourceUuid': OWN, 'timestamp': t, 'syncMessage': {'sentMessage': {'destinationUuid': PAT, 'timestamp': t, 'message': 'Friday?'}}})
        m.on_envelope(incoming(PAT, t + 1, 'Yes', quote={'id': t, 'authorUuid': OWN, 'text': 'Friday?'}))
        account = {'id': 'signal', 'store': str(self.store)}
        mine, answer = (signal_event(account, row)['metadata'] for row in Signal({}, account).messages(''))
        self.assertEqual(answer[quotes.KEY], quotes.mark(mine['message_id']))

    def test_someone_deleted_permanently_leaves_the_store_and_stays_out(self):
        m, t = self.m, NOW_MS
        m.on_envelope(incoming(PAT, t, 'Lunch on Friday?'))
        m.on_envelope(incoming(PAT, t + 1, 'Bring the book', name='Pat', groupInfo={'groupId': GROUP, 'type': 'DELIVER'}))
        m.on_envelope(incoming(LEE, t + 2, 'Chapter 3 tonight', name='Lee', groupInfo={'groupId': GROUP, 'type': 'DELIVER'}))
        m.db.execute("INSERT INTO signal_outbox(id, op, chat_id, text, approval, created_at) VALUES ('q1', 'send', ?, ?, 'job', ?)", (PAT, b'x', ss.now()))
        self.assertEqual(ss.people(m.db), {PAT, LEE})
        self.assertEqual(ss.forget_people(m.db, [PAT]), 2)
        self.assertEqual(set(rows(m)), {('g:' + GROUP, LEE, t + 2)})
        self.assertEqual({r[0] for r in m.db.execute('SELECT id FROM signal_chats')}, {LEE, 'g:' + GROUP})
        self.assertEqual(m.db.execute('SELECT count(*) FROM signal_outbox').fetchone()[0], 0)
        # Nothing new from them, in their chat or a group; the others still arrive
        m.on_envelope(incoming(PAT, t + 3, 'Hello again', name='Pat Example'))
        m.on_envelope(incoming(PAT, t + 4, 'Me again', name='Pat', groupInfo={'groupId': GROUP, 'type': 'DELIVER'}))
        m.on_envelope(incoming(LEE, t + 5, 'See you all', name='Lee', groupInfo={'groupId': GROUP, 'type': 'DELIVER'}))
        self.assertEqual(set(rows(m)), {('g:' + GROUP, LEE, t + 2), ('g:' + GROUP, LEE, t + 5)})
        self.assertNotIn(PAT, {r[0] for r in m.db.execute('SELECT id FROM signal_chats')})

    def test_disappearing_messages_lose_their_text_when_their_timer_is_up(self):
        self.m.on_envelope(incoming(PAT, NOW_MS, 'gone soon', expiresInSeconds=60))
        later = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=2)).isoformat()
        self.assertEqual(ss.purge_expired(self.m.db, later), 1)
        row = rows(self.m)[(PAT, PAT, NOW_MS)]
        self.assertEqual((row['deleted'], row['text']), (1, None))

    def test_outbox_sends_while_the_group_refresh_is_waiting(self):
        m = self.m
        refreshing, sent, unlinked = threading.Event(), threading.Event(), threading.Event()

        def groups():
            refreshing.set()
            if not sent.wait(3):
                raise sm.RpcError({'message': 'fixture timed out'})
            return [{'id': GROUP, 'name': 'Renamed fixture group'}]

        def send():
            self.assertTrue(refreshing.is_set(), 'the directory refresh is already blocked')
            sent.set()
            return {'timestamp': NOW_MS, 'results': [{'type': 'SUCCESS'}]}

        class Rpc(Cli):
            def alive(self):
                return not unlinked.is_set()

            def notification(self, wait):
                if refreshing.wait(min(wait, 0.01)) and not queued:
                    ss.queue_send(m.db, m.seal, 'during-refresh', PAT, 'Fixture reply')
                    queued.append(True)
                group = m.db.execute('SELECT name FROM signal_chats WHERE id=?', ('g:' + GROUP,)).fetchone()
                if m.seal.open(group['name']) == 'Renamed fixture group' or time.monotonic() >= deadline:
                    unlinked.set()
                    return {'method': 'receive', 'params': {'exception': {'type': 'NotRegisteredException'}}}
                return False

        queued = []
        deadline = time.monotonic() + 5
        rpc = Rpc(listGroups=groups, send=send)
        m.call = rpc.call
        self.assertEqual(sm.follow(rpc, m), 0)
        self.assertTrue(sent.is_set())
        self.assertEqual(m.db.execute("SELECT status FROM signal_outbox WHERE id='during-refresh'").fetchone()[0], 'sent')
        self.assertEqual(m.seal.open(m.db.execute('SELECT name FROM signal_chats WHERE id=?', ('g:' + GROUP,)).fetchone()[0]),
                         'Renamed fixture group')

    def test_the_collector_reads_the_store_as_events_like_whatsapp(self):
        m, t = self.m, NOW_MS
        m.on_envelope(incoming(PAT, t, 'Lunch on Friday?'))
        m.on_envelope(incoming(LEE, t + 1, 'Chapter 3 tonight', name='Lee', groupInfo={'groupId': GROUP}))
        m.on_envelope(incoming(PAT, t + 2, attachments=[{'contentType': 'audio/aac', 'voiceNote': True}]))
        m.on_envelope(incoming(PAT, t + 3, 'Your verification code is 123456'))
        store = a.Store(Path(self.tmp.name) / 'events.sqlite')
        result = a.sync_signal(store, {}, account(self.store))
        self.assertEqual(result['events'], 4)
        with store.connect() as db:
            events = {json.loads(r['metadata'])['message_id']: dict(r) for r in db.execute("SELECT * FROM events WHERE kind='signal.message'")}
        dm = events[f'{PAT}:{t}']
        meta = json.loads(dm['metadata'])
        self.assertEqual((dm['title'], meta['chat_kind'], meta['from'], meta['chat_id']), ('Pat Example', 'dm', 'Pat Example', PAT))
        self.assertIn('no older messages', meta['coverage'])
        group = json.loads(events[f'{LEE}:{t + 1}']['metadata'])
        self.assertEqual((group['chat_name'], group['chat_kind'], group['sender_id']), ('Book club', 'group', LEE))
        self.assertEqual(events[f'{PAT}:{t + 2}']['body'], 'Sent a voice message')
        self.assertEqual(events[f'{PAT}:{t + 3}']['body'], '[One-time security code omitted]')
        self.assertFalse({'chat_name', 'sender_display', 'media_type'} & message_seal.PLAIN_METADATA)

    def test_the_linked_accounts_own_name_names_its_card_never_its_number(self):
        self.assertNotIn('name', ss.get_state(self.m.db))  # its own entry wasn't in the list
        self.m.call.answers['listContacts'] = [{'uuid': OWN, 'number': NUMBER, 'profile': {'givenName': 'Sam', 'familyName': 'Example'}}]
        self.m.refresh_names()
        self.assertEqual(ss.get_state(self.m.db)['name'], 'Sam Example')
        store = a.Store(Path(self.tmp.name) / 'events.sqlite')
        a.sync_signal(store, {}, account(self.store))
        self.assertEqual(store.checkpoint('personal-signal')['account_name'], 'Sam Example')
        from machine import names
        card = names.account_card(account(self.store), [], store.checkpoint('personal-signal'))
        self.assertEqual(card, {'card_title': 'Sam’s Signal', 'card_subtitle': 'Personal'})
        self.m.call.answers['listContacts'] = [{'uuid': OWN, 'number': NUMBER}]  # no name: never the number instead
        self.m.refresh_names()
        self.assertEqual(ss.get_state(self.m.db)['name'], 'Sam Example')

    def test_its_own_name_is_asked_for_by_its_number(self):
        # signal-cli leaves the account itself out of its contact list, and getUserStatus can give its phone number
        # identity rather than the ID the list shows: the own entry comes from asking for its number
        cli, others = self.m.call, [{'uuid': PAT, 'name': 'Pat Example', 'number': '+15555550101'}]
        own = [{'uuid': '44444444-4444-4444-8444-444444444444', 'number': NUMBER, 'profile': {'givenName': 'Robin', 'familyName': 'Example'}}]
        cli.answers['listContacts'] = lambda: own if (cli.calls[-1][1] or {}).get('recipient') == [NUMBER] else others
        self.m.refresh_names()
        self.assertEqual(ss.get_state(self.m.db)['name'], 'Robin Example')
        self.assertIn(('listContacts', {'recipient': [NUMBER], 'allRecipients': True}), cli.calls)
        def refused():  # asking for its own entry fails: the chats' names still come
            if (cli.calls[-1][1] or {}).get('recipient'):
                raise sm.RpcError({'message': 'refused'})
            return others
        cli.answers['listContacts'] = refused
        self.m.refresh_names()
        self.assertEqual(ss.get_state(self.m.db)['name'], 'Robin Example')
        self.assertTrue(ss.known_chat(self.m.db, PAT))

    def test_work_or_personal_and_the_graph_like_whatsapp(self):
        event = a.signal_event(account(self.store), {'chat_id': PAT, 'author': PAT, 'sent_at': NOW_MS, 'from_me': 0, 'text': 'Hi',
                                                     'occurred_at': ss.now(), 'chat_name': 'Pat Example', 'sender_name': 'Pat Example'})
        self.assertEqual(event['kind'], 'signal.message')
        from machine.graph import core as graph
        self.assertEqual(graph.touches('signal.message', event['metadata'], None, None)[0][0], 'sig:' + PAT)
        group = {**event['metadata'], 'chat_id': 'g:' + GROUP, 'chat_kind': 'group', 'sender_id': LEE}
        self.assertEqual(graph.touches('signal.message', group, None, None), [('sig:' + LEE, 'Pat Example', 0.1, 'seen')])
        self.assertEqual(graph.thread_key('signal.message', event['metadata'])[0], 'sig:' + PAT)


# ---------------------------------------------------------------- what goes out

class Outbox(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.store = Path(self.tmp.name) / 'signal'

    def test_sends_only_approved_rows_into_chats_it_has_once_and_paced(self):
        sent = {'timestamp': NOW_MS + 50, 'results': [{'type': 'SUCCESS'}]}
        m, cli = mirror(self.store, send=[sent])
        m.on_envelope(incoming(PAT, NOW_MS, 'Lunch?'))
        seal = ss.sealer(self.store)
        ss.queue_send(m.db, seal, 'job-1', PAT, 'Yes, Saturday works.', {'author': PAT, 'sent_at': NOW_MS})
        ss.queue_send(m.db, seal, 'job-1', PAT, 'twice', None)  # one row per approved job
        m.db.execute("INSERT INTO signal_outbox(id, op, chat_id, text, approval, created_at) VALUES ('x', 'send', ?, ?, NULL, ?)",
                     (PAT, seal.seal('unapproved'), ss.now()))
        ss.queue_send(m.db, seal, 'job-2', LEE[:-1] + '9', 'new chat', None)
        self.assertEqual([m.outbox(), m.outbox(), m.outbox(), m.outbox()], ['sent', 'failed', 'failed', None])
        sends = [p for method, p in cli.calls if method == 'send']
        self.assertEqual(sends, [{'message': 'Yes, Saturday works.', 'recipient': [PAT], 'quoteTimestamp': NOW_MS, 'quoteAuthor': PAT}])
        status = {r['id']: (r['status'], r['error']) for r in m.db.execute('SELECT * FROM signal_outbox')}
        self.assertEqual(status, {'job-1': ('sent', None), 'x': ('failed', 'not_approved'), 'job-2': ('failed', 'chat_not_read')})
        self.assertIn((PAT, 'me', NOW_MS + 50), rows(m))

    def test_a_refused_send_is_said_and_never_retried(self):
        m, cli = mirror(self.store, send=[sm.RpcError({'message': 'rate limited', 'code': -5})])
        ss.queue_send(m.db, ss.sealer(self.store), 'job-1', 'g:' + GROUP, 'Running late', None)
        self.assertEqual(m.outbox(), 'failed')
        self.assertIsNone(m.outbox())
        self.assertEqual([p['groupId'] for method, p in cli.calls if method == 'send'], [GROUP])

    def test_an_unanswered_dispatch_can_only_be_checked_not_retried(self):
        m, cli = mirror(self.store, send=[sm.RpcError({'message': 'timeout', 'code': 'timeout'})])
        ss.queue_send(m.db, ss.sealer(self.store), 'job-1', 'g:' + GROUP, 'Running late', None)
        self.assertIsNone(m.outbox())
        self.assertIsNone(m.outbox())
        self.assertEqual(m.db.execute('SELECT status FROM signal_outbox').fetchone()['status'], 'sending')
        self.assertEqual([p['groupId'] for method, p in cli.calls if method == 'send'], [GROUP])


class Sending(unittest.TestCase):
    """The approve-before-send path, as for WhatsApp: a draft is checked, waits on the to-do, and only the owner's Send
    puts it in the outbox."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        folder = Path(self.tmp.name) / 'signal'
        m, _ = mirror(folder)
        m.on_envelope(incoming(PAT, NOW_MS, 'Are you in for Saturday?'))
        self.account = account(folder)
        self.store = a.Store(Path(self.tmp.name) / 'events.sqlite')
        a.sync_signal(self.store, {}, self.account)
        with self.store.connect() as db:
            ids = [r[0] for r in db.execute("SELECT id FROM events WHERE kind='signal.message'")]
        self.sid = self.store.suggest('signal-task', 'Answer Pat', 'Pat asks about Saturday.', ids)['id']
        self.config = {'accounts': [self.account, {'id': 'work', 'email': 'owner@example.com', 'service': 'gmail', 'transport': 'gog'}]}

    def app(self):
        app = object.__new__(a.App)
        app.store, app.config = self.store, self.config
        return app

    def row(self):
        return self.store.snapshot([])['suggestions'][0]

    def save(self, **draft):
        action = {k: v for k, v in {'kind': 'signal', 'label': 'Send reply', 'account_id': self.account['id'], 'chat_id': PAT,
                                    'body': 'Yes, I am in.', **draft}.items() if v is not None}
        return self.app().action('prepare', {'suggestion_id': self.sid, 'body': 'Reply ready.', 'next_action': action})

    def ready(self, **draft):
        self.store.decide(self.sid, 'accept', '', 'accept', 'dashboard')
        self.save(**draft)
        return self.row()['next_action']

    def outbox(self):
        with ss.connect(self.account['store']) as db:
            return [dict(r) for r in db.execute('SELECT * FROM signal_outbox')]

    def test_a_reply_only_into_an_existing_chat(self):
        action = self.ready()
        self.assertEqual((action['chat_id'], action['to_name'], action['max_length']), (PAT, 'Pat Example', 4000))
        self.assertTrue(n.preview(action).startswith('Signal message to Pat Example'))
        for bad in ({'chat_id': LEE[:-1] + '9'}, {'chat_id': 'g:' + GROUP + 'x'},{'account_id': 'work'}, {'body': 'a' * 4001}, {'body': ' '}, {'media': ['a.png']}):
            with self.assertRaises(ValueError, msg=bad):
                self.save(**bad)

    def test_nothing_reaches_the_outbox_without_the_owners_send(self):
        self.ready()
        transport = signal_send.SignalTransport(self.config, sleep=lambda _: None)
        self.assertIsNone(self.app().action_step(transport))
        self.assertEqual(self.outbox(), [])
        with self.assertRaises(ValueError):
            self.app().action('prepare', {'suggestion_id': self.sid, 'body': 'Reply ready.', 'send_now': True,
                                          'next_action': {'kind': 'signal', 'account_id': self.account['id'], 'chat_id': PAT, 'body': 'Yes'}})
        self.assertEqual(self.outbox(), [])

    def test_an_approved_reply_goes_to_the_outbox_once(self):
        self.ready()
        action = self.row()['next_action']
        self.app().action('confirm_action', {'suggestion_id': self.sid, 'revision': action['revision'], 'approval_id': 'owner-approval'},
                          owner_dashboard=True)
        clock = [0]

        def receipt(_):
            clock[0] += 0.25
            self.mirror_sends()

        transport = n.ActionTransport(None, None, signal=signal_send.SignalTransport(self.config, sleep=receipt, clock=lambda: clock[0]))
        with mock.patch.object(action_runs, 'time', mock.Mock(monotonic=lambda: clock[0])), \
                self.assertLogs(action_runs.LOG, level='INFO') as log:
            self.assertEqual(self.app().action_step(transport), 'sent')
        self.assertRegex(log.output[-1], r'kind=signal .* send_ms=0 mirror_wait_ms=250 .* outcome=sent$')
        self.assertIsNone(self.app().action_step(transport))
        rows_ = self.outbox()
        self.assertEqual(len(rows_), 1)
        self.assertEqual(ss.sealer(self.account['store']).open(rows_[0]['text']), 'Yes, I am in.')
        self.assertIn('Signal message sent', str(a.card(self.row())))

    def test_send_again_after_a_refusal_goes_with_the_new_approval_only(self):
        self.ready()
        confirm = lambda key: self.app().action('confirm_action', {'suggestion_id': self.sid, 'revision': self.row()['next_action']['revision'],
                                                                   'approval_id': key}, owner_dashboard=True)

        def mirror(sql):
            with ss.connect(self.account['store']) as db:
                db.execute(sql + " WHERE status='queued'")
        ticks = iter(range(0, 100000, 5))
        refuse = signal_send.SignalTransport(self.config, clock=lambda: next(ticks),
                                             sleep=lambda _: mirror("UPDATE signal_outbox SET status='failed', error='rpc:-1', done_at='x'"))
        accept = signal_send.SignalTransport(self.config, clock=lambda: next(ticks),
                                             sleep=lambda _: mirror(f"UPDATE signal_outbox SET status='sent', sent_at={NOW_MS + 100}"))
        confirm('first-tap')
        self.assertEqual(self.app().action_step(refuse), 'failed')
        with self.store.connect() as db:
            job = dict(db.execute('SELECT * FROM action_jobs').fetchone())
        action = json.loads(job['payload'])
        self.assertEqual(accept.send(action, job), {'rejected': 'rpc:-1'})  # the same approval never goes twice
        confirm('second-tap')
        self.assertEqual(self.app().action_step(accept), 'sent')
        self.assertEqual([(r['status'], r['error']) for r in self.outbox()], [('sent', None)])
        for status in ('sending', 'sent'):
            with ss.connect(self.account['store']) as db:
                db.execute('UPDATE signal_outbox SET status=?', (status,))
            accept.send(action, {**job, 'approval_id': 'third-tap'})
            self.assertEqual(self.outbox()[0]['status'], status)

    def claimed(self):
        with ss.connect(self.account['store']) as db:
            db.execute("UPDATE signal_outbox SET status='sending' WHERE status='queued'")

    def test_what_the_mirror_never_started_is_taken_back_and_an_unclear_one_goes_again_on_a_new_tap(self):
        self.ready()
        confirm = lambda key: self.app().action('confirm_action', {'suggestion_id': self.sid, 'revision': self.row()['next_action']['revision'],
                                                                   'approval_id': key}, owner_dashboard=True)
        confirm('first-tap')
        clock = iter(range(0, 10000, 60))
        away = signal_send.SignalTransport(self.config, sleep=lambda _: None, clock=lambda: next(clock))
        self.assertEqual((self.app().action_step(away), self.outbox()), ('waiting', []))
        with self.store.connect() as db:
            db.execute('UPDATE action_jobs SET retry_at=NULL')
        slow = iter(range(0, 10000, 20))
        unclear = signal_send.SignalTransport(self.config, sleep=lambda _: self.claimed(), clock=lambda: next(slow))
        self.assertEqual(self.app().action_step(unclear), 'uncertain')
        with self.store.connect() as db:
            db.execute("UPDATE action_jobs SET updated_at='2026-01-01T00:00:00+00:00'")
        confirm('second-tap')
        ticks = iter(range(0, 100000, 5))
        back = signal_send.SignalTransport(self.config, sleep=lambda _: self.mirror_sends(), clock=lambda: next(ticks))
        self.assertEqual(self.app().action_step(back), 'sent')
        self.assertEqual([r['status'] for r in self.outbox()], ['sent'])

    def test_a_restart_during_the_wait_takes_it_back_and_it_goes_after(self):
        self.ready()
        self.app().action('confirm_action', {'suggestion_id': self.sid, 'revision': self.row()['next_action']['revision'], 'approval_id': 'tap'}, owner_dashboard=True)
        def killed(_):
            raise KeyboardInterrupt
        with self.assertRaises(KeyboardInterrupt):
            self.app().action_step(signal_send.SignalTransport(self.config, sleep=killed))
        self.assertEqual([r['status'] for r in self.outbox()], ['queued'])  # it would go whenever the mirror is back
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM action_jobs').fetchone()[0], 'sending')
            db.execute('UPDATE action_jobs SET retry_at=NULL')
        self.assertEqual((self.app().action_step(signal_send.SignalTransport(self.config)), self.outbox()), ('waiting', []))
        with self.store.connect() as db:
            db.execute('UPDATE action_jobs SET retry_at=NULL')
        ticks = iter(range(0, 100000, 5))
        back = signal_send.SignalTransport(self.config, sleep=lambda _: self.mirror_sends(), clock=lambda: next(ticks))
        self.assertEqual(self.app().action_step(back), 'sent')
        self.assertEqual([r['status'] for r in self.outbox()], ['sent'])

    def mirror_sends(self):
        with ss.connect(self.account['store']) as db:
            db.execute("UPDATE signal_outbox SET status='sent', sent_at=? WHERE status='queued'", (NOW_MS + 100,))

    def test_a_todo_reply_quotes_an_earlier_message_if_the_other_person_wrote_since(self):
        m, _ = mirror(Path(self.account['store']))
        m.on_envelope(incoming(PAT, NOW_MS + 60000, 'Please bring the book too.'))
        a.sync_signal(self.store, {}, self.account)
        action = self.ready()
        self.assertEqual(action['quote'], {'author': PAT, 'sent_at': NOW_MS})
        self.assertIn('as a reply', n.preview(action))


# ---------------------------------------------------------------- the catalog

class Catalog(unittest.TestCase):
    def test_signal_sits_with_the_chats_with_its_logo_and_one_color_mark(self):
        self.assertEqual(groups.GROUP_OF['signal'], 'chat')
        self.assertEqual(onboarding.label('signal'), 'Signal chats')
        self.assertIn('signal', onboarding.STEPS)
        logo = (ROOT / 'dashboard/logos/signal.svg').read_text()
        self.assertIn('fill="#3B45FD"', logo)  # the brand color on its card and in + Add, like WhatsApp's and Telegram's
        self.assertIn('`signal.svg` | Signal | signal', (ROOT / 'dashboard/logos/NOTICE.md').read_text())
        self.assertNotIn("|signal)$/.test(n)?' mono'", (ROOT / 'dashboard/connections-cards.js').read_text())
        self.assertRegex((ROOT / 'dashboard/todos-logos.js').read_text(), r"const MONO=\[[^\]]*'signal'")  # the thin one-color mark in rows
        self.assertTrue((ROOT / 'dashboard/logos/mono/signal.svg').is_file())
        self.assertRegex((ROOT / 'dashboard/connections-cards.js').read_text(), r'const LOGOS=/\^\([a-z_|]*\|signal\|')

    def test_the_message_key_never_lets_content_or_identities_through(self):
        self.assertFalse({'text', 'body', 'sender_name', 'chat_name', 'sender_display', 'identity'} & message_seal.PLAIN_METADATA)


if __name__ == '__main__':
    unittest.main()
