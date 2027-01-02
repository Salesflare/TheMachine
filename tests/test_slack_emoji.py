"""A Slack workspace's own emojis as pictures (machine/sources/slack_emoji.py). Made-up workspaces; Slack and its emoji
host are faked. dump() is what the page test shows (tests/test_slack_emoji_dashboard.mjs)."""
import base64
import http.client
import json
import os
import stat
import struct
import tempfile
import threading
import unittest
import zlib
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
from machine import connection_data, work_removal
from machine.export import inventory
from machine.sources import enrichment, mail_grants, slack_api, slack_emoji
from machine.sources.reading import SourceError
import served

ONE = {'id': 'slack', 'service': 'slack', 'transport': 'broker', 'boundary': 'work:acme.example', 'team_id': 'T0ACME0001', 'user_id': 'U0OWNER001'}
TWO = {**ONE, 'id': 'slack-2', 'team_id': 'T0OTHER002'}
AT = 1_800_000_000
HOST = 'https://emoji.slack-edge.com/T0ACME0001/'
NAMES = {'sus': HOST + 'sus/a1.png', 'party-blob': HOST + 'party-blob/b2.gif', 'hmm': 'alias:sus', 'hmmm': 'alias:hmm', 'yes': 'alias:thumbsup',
         'round': 'alias:trip', 'trip': 'alias:round'}


def chunk(kind, data):
    return struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data))


def png(color, size=64, more=b''):
    """A face in this color, as a PNG."""
    rows = b''
    for y in range(size):
        rows += b'\0'
        for x in range(size):
            dx, dy = (x + .5) / size - .5, (y + .5) / size - .5
            eye = any((dx - e) ** 2 + (dy + .1) ** 2 < .005 for e in (-.17, .17)) or abs(dy - .2) < .035 and abs(dx) < .2
            rows += bytes((*((40, 30, 30) if eye else color), 255 if dx * dx + dy * dy < .24 else 0))
    return b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', size, size, 8, 6, 0, 0, 0)) + more + chunk(b'IDAT', zlib.compress(rows)) + chunk(b'IEND', b'')


def gif(*colors):
    """A frame of 2 by 2 in each color, 200 ms each, for ever."""
    out = b'GIF89a\x02\0\x02\0\x80\0\0' + bytes(6) + b'\x21\xff\x0bNETSCAPE2.0\x03\x01\0\0\0'
    for color in colors:
        out += b'\x21\xf9\x04\x04\x14\0\0\0' + b'\x2c\0\0\0\0\x02\0\x02\0\x80' + bytes(color) + bytes(3) + b'\x02\x03\x04\x80\x05\0'
    return out + b';'


PICTURES = {NAMES['sus']: png((240, 90, 70)), NAMES['party-blob']: gif((60, 180, 110), (250, 180, 40))}


class Lists:
    """Slack as the sync has it: what emoji.list answers, and how often it was asked."""
    def __init__(self, names):
        self.names, self.asked = names, 0

    def get(self, method):
        assert method == 'emoji.list', method
        self.asked += 1
        if isinstance(self.names, Exception):
            raise self.names
        return {'ok': True, 'emoji': self.names}


def allow(*accounts, scopes=('channels:read', slack_emoji.SCOPE), offers=()):
    for account in accounts:
        slack_api._tokens[slack_api.key(account)] = ('access', 1e12, frozenset(scopes))
        slack_api._about[slack_api.key(account)] = (frozenset(offers), b'')


def fetched(url, accept, limit, timeout):
    return (PICTURES[url], 'image/png', url) if url in PICTURES else None


class Case(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.config = {'database': str(self.root / 'events.sqlite'), 'accounts': [dict(ONE)]}
        for kept in (slack_api._tokens, slack_api._about, slack_emoji._lists, slack_emoji._wanted, slack_emoji._failed):
            kept.clear()
            self.addCleanup(kept.clear)
        again = patch.object(slack_api, 'signed_in_again', return_value=False)
        again.start()
        self.addCleanup(again.stop)
        allow(ONE)

    def read(self, names=NAMES, at=AT, account=ONE):
        lists = names if isinstance(names, Lists) else Lists(names)
        slack_emoji.refresh(self.config, account, lists, at)
        return lists

    def used(self, *texts, team='T0ACME0001'):
        return slack_emoji.used(self.config, team, *texts)


class Names(Case):
    def test_own_ones_get_a_picture_here_and_an_alias_what_it_stands_for(self):
        self.read()
        found = self.used('so :sus: and :hmmm: :yes: :round: :smile: at 10:30:45')
        self.assertRegex(found['sus'], r'^api/slack-emoji\?p=[0-9a-f]{32}$')  # never an address at Slack
        self.assertEqual(found, {'sus': found['sus'], 'hmmm': found['sus'], 'yes': '👍'})
        self.assertEqual(self.used('nothing here'), {})

    def test_once_a_day_and_for_an_unknown_name_at_most_hourly(self):
        lists = Lists(dict(NAMES))
        self.read(lists)
        self.read(lists, AT + 7200)
        self.assertEqual(lists.asked, 1)
        self.used(':new-one: :smile: 10:30:45 :skin-tone-3:')
        self.read(lists, AT + 1800)
        self.assertEqual(lists.asked, 1)  # not within the hour
        lists.names['new-one'] = HOST + 'new-one/c3.png'
        self.read(lists, AT + 3700)
        self.assertEqual(lists.asked, 2)
        self.assertIn('new-one', self.used(':new-one:'))
        self.used(':smile:')  # Slack has none of that name: a standard one, known now
        self.read(lists, AT + 9000)
        self.assertEqual(lists.asked, 2)
        self.read(lists, AT + 3700 + slack_emoji.DAY)
        self.assertEqual(lists.asked, 3)

    def test_a_deleted_one_goes_with_its_picture(self):
        self.read()
        key = self.used(':sus:')['sus'][-32:]
        self.assertTrue(slack_emoji.picture(self.config, key, fetch=fetched))
        self.assertTrue((slack_emoji.folder(self.config) / key).is_file())
        self.read({'party-blob': NAMES['party-blob']}, AT + slack_emoji.DAY)
        self.assertEqual(self.used(':sus:'), {})
        self.assertFalse((slack_emoji.folder(self.config) / key).exists())
        self.assertIsNone(slack_emoji.picture(self.config, key, fetch=fetched))

    def test_two_workspaces_keep_their_own_picture_of_one_name(self):
        self.config['accounts'].append(dict(TWO))
        allow(TWO)
        self.read()
        self.read({'sus': 'https://emoji.slack-edge.com/T0OTHER002/sus/z9.png'}, account=TWO)
        self.assertNotEqual(self.used(':sus:'), self.used(':sus:', team='T0OTHER002'))
        self.assertEqual(slack_emoji.only_team(self.config), '')  # which one isn't guessed

    def test_slack_trouble_keeps_the_list_and_never_stops_the_sync(self):
        self.read()
        lists = self.read(Lists(SourceError('slack_ratelimited')), AT + slack_emoji.DAY)
        self.read(lists, AT + slack_emoji.DAY + 60)
        self.assertEqual(lists.asked, 1)
        self.assertIn('sus', self.used(':sus:'))

    def test_only_slacks_own_emoji_host_is_kept(self):
        kept = slack_emoji.listed({'a1': 'http://emoji.slack-edge.com/x.png', 'b1': 'https://evil.example/x.png', 'c1': 'https://emoji.slack-edge.com.evil.example/x',
                                   'd1': 'https://u:p@emoji.slack-edge.com/x', 'e1': 'data:image/png;base64,x', 'f 1': HOST + 'f', 'g1': 7, 'ok': HOST + 'ok.png'})
        self.assertEqual(list(kept), ['ok'])
        self.assertEqual(slack_emoji.listed(None), {})

    def test_files_are_the_owners_alone_and_stay_out_of_a_copy(self):
        self.read()
        folder = slack_emoji.folder(self.config)
        if os.name != 'nt':
            self.assertEqual([stat.S_IMODE(p.stat().st_mode) for p in (folder, folder / 'T0ACME0001.json')], [0o700, 0o600])
        self.assertIn(folder.name, inventory.DATA_STAYS)

    def test_what_a_disconnected_workspace_brought_goes(self):
        self.read()
        self.assertIs(connection_data.slack_emoji, work_removal.slack_emoji)
        slack_emoji.tidy(self.config)
        self.assertTrue(self.used(':sus:'))
        slack_emoji.tidy({**self.config, 'accounts': []})
        self.assertEqual((self.used(':sus:'), list(slack_emoji.folder(self.config).iterdir())), ({}, []))


class SignIn(Case):
    def test_without_the_permission_nothing_is_asked_and_the_card_offers_it_once_it_can_be(self):
        allow(ONE, scopes=['channels:read'])
        self.assertEqual(self.read().asked, 0)
        self.assertEqual((self.used(':sus:'), slack_emoji.ask(ONE)), ({}, False))
        allow(ONE, scopes=['channels:read'], offers=[slack_emoji.SCOPE])
        self.assertTrue(slack_emoji.ask(ONE))
        allow(ONE, offers=[slack_emoji.SCOPE])
        self.assertFalse(slack_emoji.ask(ONE))

    def test_other_connections_have_none(self):
        for other in ({**ONE, 'transport': 'maton'}, {**ONE, 'shared': True}, {**ONE, 'service': 'teams'}, {**ONE, 'team_id': '../x'}):
            self.assertEqual(self.read(account=other).asked, 0)
            self.assertFalse(slack_emoji.ask(other))

    def test_taken_back_it_is_text_again(self):
        self.read()
        allow(ONE, scopes=['channels:read'])
        self.read(at=AT + 60)
        self.assertEqual(self.used(':sus:'), {})

    def test_allowed_in_another_process_the_next_sync_has_it(self):
        allow(ONE, scopes=['channels:read'], offers=[slack_emoji.SCOPE])
        with patch.object(slack_api, 'signed_in_again', return_value=True), patch.object(slack_api, 'broker_token', side_effect=lambda *a, **k: allow(ONE)):
            self.assertEqual(self.read().asked, 1)
        self.assertIn('sus', self.used(':sus:'))

    def test_a_kept_sign_in_that_changed_is_seen(self):
        patch.stopall()
        with patch.object(mail_grants, 'get', return_value='first'):
            slack_api._about[slack_api.key(ONE)] = (frozenset(), slack_api._mark('first'))
            self.assertFalse(slack_api.signed_in_again(self.config, ONE))
        with patch.object(mail_grants, 'get', return_value='second'):
            self.assertTrue(slack_api.signed_in_again(self.config, ONE))


class Pictures(Case):
    def setUp(self):
        super().setUp()
        self.read()
        self.key = self.used(':sus:')['sus'][-32:]

    def test_fetched_once_and_kept(self):
        calls = []
        for _ in range(2):
            data, kind = slack_emoji.picture(self.config, self.key, fetch=lambda url, *a: (calls.append(url), fetched(url, *a))[1])
            self.assertEqual((data, kind), (PICTURES[NAMES['sus']], 'image/png'))
        self.assertEqual(calls, [NAMES['sus']])

    def test_only_a_picture_by_its_own_bytes(self):
        for data in (b'<svg xmlns="http://www.w3.org/2000/svg"><script>1</script></svg>', b'<html>', b''):
            slack_emoji._failed.clear()
            self.assertIsNone(slack_emoji.picture(self.config, self.key, fetch=lambda *a, data=data: (data, 'image/png', a[0])))
        self.assertIsNone(slack_emoji.picture(self.config, self.key, fetch=fetched))  # a failed one rests first
        slack_emoji._failed.clear()
        self.assertTrue(slack_emoji.picture(self.config, self.key, fetch=fetched))

    def test_a_key_nobody_listed_is_nothing(self):
        for key in ('0' * 32, '../T0ACME0001.json', 'T0ACME0001.json', '', None):
            self.assertIsNone(slack_emoji.picture(self.config, key, fetch=lambda *a: self.fail('asked for it')))

    def test_the_download_is_https_without_redirects_and_limited(self):
        with patch.object(enrichment, '_download', return_value=None) as download:
            slack_emoji.picture(self.config, self.key)
        (url, accept, limit, _), more = download.call_args
        self.assertEqual((url, limit, more), (NAMES['sus'], 1_000_000, {}))  # redirects: none unless asked for
        self.assertNotIn('svg', accept)

    def test_an_animated_one_stands_still(self):
        moving = gif((60, 180, 110), (250, 180, 40))
        self.assertEqual(slack_emoji.first_frame(moving), gif((60, 180, 110)))
        still = png((1, 2, 3), 4)
        apng = png((1, 2, 3), 4, chunk(b'acTL', struct.pack('>II', 1, 0)) + chunk(b'fcTL', bytes(26)))
        self.assertEqual(slack_emoji.first_frame(apng), still)
        frame = b'VP8L' + struct.pack('<I', 4) + b'abcd'
        webp = lambda body: b'RIFF' + struct.pack('<I', len(body) + 4) + b'WEBP' + body  # noqa: E731
        anmf = b'ANMF' + struct.pack('<I', 16 + len(frame)) + bytes(16) + frame
        self.assertEqual(slack_emoji.first_frame(webp(b'VP8X' + struct.pack('<I', 10) + bytes(10) + anmf + anmf)), webp(frame))
        for data in (still, moving[:20], b'\xff\xd8\xff' + bytes(9), webp(frame)):
            self.assertEqual(slack_emoji.first_frame(data), data)  # nothing to still, or cut off: as it is


class Served(Case):
    def test_to_the_owner_only_as_a_picture_that_runs_nothing(self):
        self.read()
        app = self.app = object.__new__(machine_main.App)
        app.store, app.token, app.stop, app.graph_dirty, app.owner_token = machine_main.Store(Path(self.config['database'])), 'test-token', threading.Event(), threading.Event(), 'owner-key'
        app.config = {**self.config, 'tailscale_owner': 'owner@example.com', 'dashboard_host': 'machine.example:8443', 'port': 0, 'http_timeout': 1}
        port = served.serve(self)

        def get(path, owner=True):
            conn = http.client.HTTPConnection('127.0.0.1', port, timeout=10)
            conn.request('GET', path, headers={'Host': 'machine.example:8443', **({'Tailscale-User-Login': 'owner@example.com'} if owner else {})})
            r = conn.getresponse()
            body = r.read()
            conn.close()
            return r, body
        with patch.object(enrichment, '_download', side_effect=fetched):
            path = '/' + self.used(':party-blob:')['party-blob']
            r, body = get(path)
            self.assertEqual((r.status, r.getheader('Content-Type'), r.getheader('X-Content-Type-Options'), body), (200, 'image/gif', 'nosniff', PICTURES[NAMES['party-blob']]))
            self.assertIn('sandbox', r.getheader('Content-Security-Policy'))
            self.assertEqual(get(path + '&still=1')[1], gif((60, 180, 110)))
            self.assertEqual(get(path, owner=False)[0].status, 403)
            self.assertEqual(get('/api/slack-emoji?p=' + '0' * 32)[0].status, 404)


class Shown(Case):
    def setUp(self):
        super().setUp()
        self.read()
        self.store = machine_main.Store(Path(self.config['database']))
        self.store.config, self.store.accounts = self.config, self.config['accounts']

    def message(self, body, account='slack', kind='slack.message', **meta):
        ident = f'C0TEAM:{len(body)}.{account}'
        self.store.commit_page(account, {}, [{'account_id': account, 'source_id': ident, 'kind': kind, 'occurred_at': '2026-11-05T08:00:00+00:00',
                                              'title': '#studio', 'body': body, 'metadata': {'channel': 'C0TEAM', 'user': 'U0MATE', **meta}, 'deleted': False}], None)
        with self.store.connect() as db:
            (ident,), = db.execute('SELECT id FROM events WHERE source_id=?', (ident,))
        return self.store.event_views([ident])[0]

    def test_a_message_keeps_its_words_and_has_the_pictures_beside_them(self):
        view = self.message('Looks :sus: to me', reaction_counts=[[':party-blob:', 2, False], ['\U0001f389', 1, True]])
        self.assertEqual(view['body'], 'Looks :sus: to me')
        self.assertEqual(sorted(view['emoji']), ['party-blob', 'sus'])
        self.assertNotIn('emoji', self.message('All good'))

    def test_a_standard_reaction_kept_by_its_name_is_its_emoji(self):
        view = self.message('See you there', reaction_counts=[[':wave::skin-tone-3:', 2, True], [':party-blob:', 1, False], ['🎉', 1, False]])
        self.assertEqual(view['rxCounts'], [['👋🏼', 2, True], [':party-blob:', 1, False], ['🎉', 1, False]])

    def test_another_channels_words_never_do(self):
        self.assertNotIn('emoji', self.message('a :sus: one', account='wa', kind='whatsapp.message'))

    def test_the_card_offers_it_quietly(self):
        allow(ONE, scopes=['channels:read', 'reactions:write'], offers=[slack_emoji.SCOPE])
        with self.store.connect() as db:
            card, = self.store.connector_views(db, [ONE])
            self.assertEqual((card['reconnect'], card['reconnect_label']), ('Your workspace’s own emojis show as text.', 'Allow emojis'))
            allow(ONE, scopes=['channels:read', 'reactions:write'])
            self.assertNotIn('reconnect', self.store.connector_views(db, [ONE])[0])
            allow(ONE, scopes=['channels:read'], offers=[slack_emoji.SCOPE])
            self.assertEqual(self.store.connector_views(db, [ONE])[0]['reconnect'], 'Reconnect to add reactions.')  # one line, and this sign-in asks for both


def dump():
    """The page test's: the pictures by name as the page gets them, and their bytes by address."""
    with tempfile.TemporaryDirectory() as folder:
        config = {'database': folder + '/events.sqlite', 'accounts': [ONE]}
        allow(ONE)
        slack_emoji.refresh(config, ONE, Lists({**NAMES, 'gone': HOST + 'gone.png'}), AT)
        emoji = slack_emoji.used(config, 'T0ACME0001', *(f':{n}:' for n in (*NAMES, 'gone')))
        pictures = {}
        for src in set(emoji.values()):
            for still in (False, True):
                if src[0] != ':' and (found := slack_emoji.picture(config, src[-32:], still, fetch=fetched)):
                    pictures['/' + src + ('&still=1' if still else '')] = [base64.b64encode(found[0]).decode(), found[1]]
        return json.dumps({'emoji': emoji, 'pictures': pictures})


if __name__ == '__main__':
    unittest.main()
