"""Microsoft Teams (connectors/teams.py), faked at the Graph boundary: no live Microsoft calls. Every call still goes
through ms_graph.url_for, so only allowlisted GET methods with their right parameters pass. It reads chats with Chat.Read
alone, leaves out bots and Teams' own notices, keeps a cursor per chat, falls back from Copilot's notes to the
transcript to the meeting chat, says what's missing and why, and refuses a personal Microsoft account. Its one write,
an owner-approved chat reply, goes only to POST /chats/{chat}/messages with ChatMessage.Send (to the fake)."""
import copy
import datetime as dt
import types
import unittest
from unittest import mock

from machine.graph import core as graph
from machine.sources import ms_graph
from connectors import teams
from machine.sources.connectors import CONNECTOR_HELPERS

OWNER = 'owner@acme.example'
ME, SAM, ROBIN = 'u-owner', 'u-sam', 'u-robin'
NOW = '2026-11-05T12:00:00+00:00'
CHAT_1 = '19:a1b2c3_d4e5@unq.gbl.spaces'
MEETING_CHAT = '19:meeting_abc123@thread.v2'
JOIN = 'https://teams.microsoft.com/l/meetup-join/19%3ameeting_abc123%40thread.v2/0'
ACCOUNT = {**teams.SETUP['account'], 'email': OWNER, 'boundary': 'work:Acme'}
OUTLOOK = {'id': 'acme-outlook', 'service': 'outlook', 'email': OWNER, 'transport': 'broker', 'boundary': 'work:Acme'}
CHAT_SCOPES = {'User.Read', 'Chat.Read', teams.SEND_SCOPE}
ALL_SCOPES = CHAT_SCOPES | set(teams.ADMIN_SCOPES)


def user(uid, name):
    return {'user': {'id': uid, 'displayName': name, 'userIdentityType': 'aadUser'}, 'application': None, 'device': None}


def message(mid, at, who=None, text='hi', kind='message', **more):
    return {'id': mid, 'messageType': kind, 'createdDateTime': at, 'lastModifiedDateTime': at, 'deletedDateTime': None,
            'from': who, 'body': {'contentType': 'html', 'content': text}, 'webUrl': f'https://teams.microsoft.com/l/message/{mid}', **more}


class FakeGraph:
    """Answers the Teams calls the connector makes, after url_for checked each one."""

    def __init__(self, granted=CHAT_SCOPES):
        self.granted, self.calls, self.sent, self.tokens = set(granted), [], [], []
        self.chats = {
            CHAT_1: {'id': CHAT_1, 'chatType': 'oneOnOne', 'topic': None, 'webUrl': 'https://teams.microsoft.com/l/chat/' + CHAT_1,
                     'lastMessagePreview': {'createdDateTime': '2026-11-05T10:00:00Z'}},
            MEETING_CHAT: {'id': MEETING_CHAT, 'chatType': 'meeting', 'topic': 'Acme sync', 'webUrl': 'https://teams.microsoft.com/l/chat/m',
                           'onlineMeetingInfo': {'joinWebUrl': JOIN, 'organizer': {'id': ME}},
                           'lastMessagePreview': {'createdDateTime': '2026-11-05T09:30:00Z'}}}
        self.members = {CHAT_1: [(ME, 'Owner', OWNER), (SAM, 'Sam Sender', 'sam@partner.example')],
                        MEETING_CHAT: [(ME, 'Owner', OWNER), (SAM, 'Sam Sender', 'sam@partner.example'), (ROBIN, 'Robin Reviewer', 'robin@acme.example')]}
        self.messages = {
            CHAT_1: [message('m3', '2026-11-05T10:00:00Z', user(SAM, 'Sam Sender'), '<p>Can you send the <b>quote</b> today?</p>'),
                     message('m2', '2026-11-05T09:00:00Z', {'application': {'id': 'bot', 'displayName': 'Polly'}, 'user': None}, 'Vote now'),
                     message('m1', '2026-11-04T08:00:00Z', user(ME, 'Owner'), 'Morning Sam')],
            MEETING_CHAT: [message('e1', '2026-11-05T09:30:00Z', None, '<systemEventMessage/>', kind='systemEventMessage',
                                   eventDetail={'@odata.type': '#microsoft.graph.callEndedEventMessageDetail'}),
                           message('k1', '2026-11-05T09:10:00Z', user(ROBIN, 'Robin Reviewer'), 'Notes in the deck')]}
        self.fail = {}  # method -> status
        self.vtt = b'WEBVTT\n\n00:00:01.000 --> 00:00:04.000\n<v Robin Reviewer>We ship Friday.</v>\n\n00:00:05.000 --> 00:00:07.000\n<v Robin Reviewer>Sam sends the quote.</v>\n'
        self.insights = []
        self.joined, self.channels, self.channel_pages = [], {}, {}
        self.page_size = None  # a chat's messages in one answer

    def scopes(self, config, credential, signin):
        return sorted(self.granted)

    def token(self, config, credential, signin, scope):
        self.tokens.append(scope)
        if scope not in self.granted:
            raise ms_graph.GraphError('microsoft_scope_not_granted', 403)
        return 'fixture-token'

    def call(self, config, credential, signin, method, params=None, body=None, write=False, raw=False, **kw):
        verb, scope, url = ms_graph.url_for(method, params, write)  # the real allowlist: a wrong method or parameter fails here
        if write:  # the one write: a reply in a chat, never anything else
            self.test_send(method, verb, scope, url, body)
            if method in self.fail:
                raise ms_graph.GraphError('graph_http', self.fail[method])
            self.sent.append((params['chat'], body))
            return {'id': 'sent-%d' % len(self.sent)}
        assert body is None and verb == 'GET', method
        self.calls.append((method, dict(params or {})))
        one = (method, (params or {}).get('chat') or (params or {}).get('channel'))  # a failure on one chat or channel
        if method in self.fail or one in self.fail:
            raise ms_graph.GraphError('graph_http', self.fail.get(one) or self.fail[method])
        if scope and scope not in self.granted and scope != 'User.Read':
            raise ms_graph.GraphError('microsoft_scope_not_granted', 403)
        p = params or {}
        if method == 'me':
            return {'id': ME, 'mail': OWNER, 'userPrincipalName': OWNER}
        if method == 'teams.chats':
            return {'value': [copy.deepcopy(c) for c in sorted(self.chats.values(), key=lambda c: c['lastMessagePreview']['createdDateTime'], reverse=True)]}
        if method == 'teams.chat':
            return copy.deepcopy(self.chats[p['chat']])
        if method == 'teams.chat.members':
            return {'value': [{'userId': u, 'displayName': n, 'email': e} for u, n, e in self.members[p['chat']]]}
        if method == 'teams.chat.messages':
            rows = self.messages.get(p['chat'], [])
            flt = p.get('$filter', '')
            if flt.startswith('lastModifiedDateTime gt '):
                since, _, until = flt.removeprefix('lastModifiedDateTime gt ').partition(' and lastModifiedDateTime lt ')
                rows = [r for r in rows if r['lastModifiedDateTime'] > since.replace('.000Z', 'Z')]
                rows = [r for r in rows if not until or teams.stamp(r['lastModifiedDateTime']) < teams.stamp(until)]
            if flt.startswith('createdDateTime lt '):
                upper = flt.split(' lt ')[1]
                rows = [r for r in rows if r['createdDateTime'] < upper.replace('.000Z', 'Z')]
            if self.page_size and flt.startswith('lastModified'):  # as Graph pages: 50 at a time and a next link
                self.listed = rows
            if self.page_size and p.get('$link'):
                rows = self.listed
            if self.page_size:
                n = int(p['$link'].rsplit('=', 1)[1]) if p.get('$link') else 0
                out = {'value': copy.deepcopy(rows[n:n + self.page_size])}
                if n + self.page_size < len(rows):
                    out['@odata.nextLink'] = f"https://graph.microsoft.com/v1.0/chats/{p['chat']}/messages?$skiptoken={n + self.page_size}"
                return out
            return {'value': copy.deepcopy(rows)}
        if method == 'teams.meetings':
            assert p['$filter'] == f"JoinWebUrl eq '{JOIN}'"
            return {'value': [{'id': 'MSo-meeting-1', 'subject': 'Acme sync', 'startDateTime': '2026-11-05T09:00:00Z',
                               'endDateTime': '2026-11-05T09:30:00Z', 'participants': {'organizer': {'upn': OWNER, 'identity': {'user': {'id': ME}}}}}]}
        if method == 'teams.insights':
            assert p['user'] == ME
            return {'value': [{'id': i['id']} for i in self.insights]}
        if method == 'teams.insight':
            return copy.deepcopy(next(i for i in self.insights if i['id'] == p['insight']))
        if method == 'teams.transcripts':
            return {'value': [{'id': 't-1'}]}
        if method == 'teams.transcript.content':
            assert raw and p['$format'] == 'text/vtt'
            return self.vtt
        if method == 'teams.joined':
            return {'value': copy.deepcopy(self.joined)}
        if method == 'teams.channels':
            return {'value': copy.deepcopy(self.channels.get(p['team'], []))}
        if method == 'teams.channel.messages':
            pages = self.channel_pages.get(p['channel'], [])
            n = int(p['$link'].rsplit('=', 1)[1]) if p.get('$link') else 0
            out = {'value': copy.deepcopy(pages[n]) if n < len(pages) else []}
            if n + 1 < len(pages):
                out['@odata.nextLink'] = f"https://graph.microsoft.com/v1.0/teams/{p['team']}/channels/{p['channel']}/messages?$skiptoken={n + 1}"
            return out
        raise AssertionError('unexpected ' + method)

    def test_send(self, method, verb, scope, url, body):
        assert (method, verb, scope) == ('teams.chat.send', 'POST', 'ChatMessage.Send'), method
        assert url.startswith('https://graph.microsoft.com/v1.0/chats/') and url.endswith('/messages'), url
        assert set(body) == {'body'} and body['body']['contentType'] == 'html', body


class Store:
    def __init__(self):
        self.state, self.events = {}, []

    def checkpoint(self, account_id):
        return copy.deepcopy(self.state)

    def commit_page(self, account_id, state, events, **kw):
        if state is not None:
            self.state = copy.deepcopy(state)
        self.events += events
        return len(events)


class TeamsTests(unittest.TestCase):
    def setUp(self):
        self.fake = FakeGraph()
        self.graph = api = types.SimpleNamespace(READ=ms_graph.READ, GraphError=ms_graph.GraphError, personal=ms_graph.personal,
                                    identity=ms_graph.identity, call=self.fake.call, scopes=self.fake.scopes, token=self.fake.token,
                                    budget=self.budget, ROUND_SECONDS=ms_graph.ROUND_SECONDS)
        self.rounds = []
        self.patch = mock.patch.multiple('machine.sources', ms_graph=api)
        self.patch.start()
        self.addCleanup(self.patch.stop)
        self.helpers = types.SimpleNamespace(**{**vars(CONNECTOR_HELPERS), 'now': lambda: self.now, 'credential': lambda config, name: 'x'})
        self.now = NOW
        self.config = {'accounts': [OUTLOOK, ACCOUNT], 'bootstrap_days': 7}
        self.store = Store()

    def sync(self):
        return teams.sync(self.store, self.config, ACCOUNT, self.helpers)

    def budget(self, seconds):
        self.rounds.append(seconds)
        return ms_graph.budget(seconds)

    def test_a_run_is_a_round_whose_graph_reads_are_tried_again(self):
        self.sync()
        self.assertEqual(self.rounds, [ms_graph.ROUND_SECONDS])  # ms_graph.call retries a read that fails now and then

    def test_allowlisted_reads_only(self):
        for method, (verb, template, scope) in ms_graph.READ.items():
            if method.startswith('teams.'):
                self.assertEqual(verb, 'GET')
                self.assertNotIn(method, ms_graph.WRITE)
        # its one write: a reply in a chat with ChatMessage.Send; no channel post (ChannelMessage.Send), no Chat.ReadWrite
        self.assertEqual({m: w for m, w in ms_graph.WRITE.items() if m.startswith('teams.')},
                         {'teams.chat.send': ('POST', '/chats/{chat}/messages', 'ChatMessage.Send'),
                          'teams.chat.react': ('POST', '/chats/{chat}/messages/{id}/setReaction', 'ChatMessage.Send'),
                          'teams.chat.unreact': ('POST', '/chats/{chat}/messages/{id}/unsetReaction', 'ChatMessage.Send')})
        self.assertFalse({'ChannelMessage.Send', 'Chat.ReadWrite'} & {w[2] for w in ms_graph.WRITE.values()})
        # Graph writes a chat id unquoted in its next links; this module quotes it: both are the same path
        link = f'https://graph.microsoft.com/v1.0/chats/{CHAT_1}/messages?$skiptoken=abc'
        self.assertEqual(ms_graph.url_for('teams.chat.messages', {'chat': CHAT_1, '$link': link})[2], link)
        with self.assertRaises(ms_graph.GraphError):
            ms_graph.url_for('teams.chat.messages', {'chat': CHAT_1, '$link': 'https://graph.microsoft.com/v1.0/chats/other/messages?x=1'})
        with self.assertRaises(ms_graph.GraphError):
            ms_graph.url_for('teams.chat.messages', {'chat': CHAT_1, '$link': 'https://evil.example/v1.0/chats/' + CHAT_1 + '/messages'})

    def test_first_sync_reads_people_only(self):
        result = self.sync()
        texts = sorted(e['body'] for e in self.store.events)
        self.assertEqual(texts, ['Can you send the quote today?', 'Morning Sam', 'Notes in the deck'])  # no bot, no system notice
        sam = next(e for e in self.store.events if e['body'].startswith('Can you'))
        m = sam['metadata']
        self.assertEqual((sam['kind'], m['chat_id'], m['chat_kind'], m['from_email'], m['from_me']),
                         ('teams.message', CHAT_1, 'oneOnOne', 'sam@partner.example', False))
        self.assertEqual(m['to'], ['sam@partner.example'])
        self.assertTrue(m['source_url'].startswith('https://teams.microsoft.com/'))
        self.assertFalse(result['more'])
        self.assertEqual(self.store.state['missing'], {'channels': 'admin', 'transcripts': 'admin', 'notes': 'admin'})
        self.assertNotIn('queue', self.store.state)
        self.assertEqual(self.store.state['since'], NOW)
        # nothing outside Chat.Read was asked for
        self.assertFalse({c[0] for c in self.fake.calls} & {'teams.meetings', 'teams.joined', 'teams.transcripts', 'teams.insights'})

    def test_next_sync_reads_only_changes(self):
        self.sync()
        first = len(self.store.events)
        self.fake.messages[CHAT_1].insert(0, message('m4', '2026-11-05T12:30:00Z', user(SAM, 'Sam Sender'), 'Any news?'))
        self.fake.chats[CHAT_1]['lastMessagePreview']['createdDateTime'] = '2026-11-05T12:30:00Z'
        self.now = '2026-11-05T12:35:00+00:00'
        self.fake.calls.clear()
        self.sync()
        filters = [p['$filter'] for m, p in self.fake.calls if m == 'teams.chat.messages']
        self.assertEqual(filters, ['lastModifiedDateTime gt 2026-11-05T10:00:00.000Z'])  # the last pass less the overlap
        new = {e['body'] for e in self.store.events[first:]}
        self.assertIn('Any news?', new)
        self.assertNotIn('Morning Sam', new)

    def test_meeting_transcript_without_copilot_license(self):
        self.fake.granted = set(ALL_SCOPES)
        self.fake.fail['teams.insights'] = 403  # no Copilot license
        self.sync()
        transcript = [e for e in self.store.events if e['kind'] == 'teams.transcript']
        self.assertEqual(len(transcript), 1)
        self.assertEqual(transcript[0]['body'], 'Robin Reviewer: We ship Friday. Sam sends the quote.')
        self.assertEqual(transcript[0]['metadata']['host_email'], OWNER)
        self.assertEqual(transcript[0]['metadata']['start_at'], '2026-11-05T09:00:00+00:00')
        self.assertEqual(self.store.state['missing'], {'notes': 'license'})
        self.assertEqual(self.store.state['meetings'], [])  # done with it

    def test_copilot_notes_then_transcript_blocked(self):
        self.fake.granted = set(ALL_SCOPES)
        self.fake.insights = [{'id': 'ai-1', 'meetingNotes': [{'title': 'Pricing', 'text': 'Agreed on the annual plan.',
                                                               'subpoints': [{'title': 'Discount', 'text': 'None this year.'}]}],
                               'actionItems': [{'title': 'Send the quote', 'ownerDisplayName': 'Sam Sender'}]}]
        self.fake.fail['teams.transcripts'] = 403  # the organization turned transcript access off
        self.sync()
        notes = next(e for e in self.store.events if e['kind'] == 'teams.notes')
        self.assertIn('Agreed on the annual plan.', notes['body'])
        self.assertIn('Action items\n- Send the quote (Sam Sender)', notes['body'])
        self.assertEqual(notes['metadata']['next_steps'], ['Send the quote'])
        self.assertEqual(self.store.state['missing'], {'transcripts': 'blocked'})

    def test_meeting_waits_for_its_record_then_gives_up(self):
        self.fake.granted = CHAT_SCOPES | {'OnlineMeetings.Read', 'OnlineMeetingAiInsight.Read.All'}
        self.sync()  # Copilot hasn't made them yet
        self.assertEqual(len(self.store.state['meetings']), 1)
        self.now = '2026-11-08T12:00:00+00:00'  # past MEETING_DAYS: the meeting chat is what there is
        self.sync()
        self.assertEqual(self.store.state['meetings'], [])

    def run_until_caught_up(self):
        for n in range(60):
            if not self.sync()['more']:
                return n + 1
        self.fail('never caught up')

    def test_a_chat_with_more_than_a_run_reads_is_read_to_its_end_newest_first(self):
        start = dt.datetime.fromisoformat(NOW)
        self.fake.page_size = 50
        self.fake.messages[CHAT_1] = [message(f'n{n}', teams.zulu(start - dt.timedelta(minutes=20 * n)), user(SAM, 'Sam Sender'), f'Line {n}')
                                      for n in range(1, 451)]
        self.fake.messages[CHAT_1][300]['lastModifiedDateTime'] = self.fake.messages[CHAT_1][299]['lastModifiedDateTime']  # two of one moment
        self.assertTrue(self.sync()['more'])
        lines = lambda: {e['metadata']['message_id'] for e in self.store.events if e['metadata'].get('chat_id') == CHAT_1}
        self.assertIn('n1', lines())
        self.assertNotIn('n450', lines())
        self.assertFalse(self.store.state['coverage_complete'])
        self.assertEqual(self.store.state['coverage'], 'Teams chats are still being read.')
        self.now = teams.zulu(start + dt.timedelta(minutes=6))
        self.fake.messages[CHAT_1].insert(0, message('new', teams.zulu(start + dt.timedelta(minutes=5)), user(SAM, 'Sam Sender'), 'Just now'))
        self.sync()
        self.assertIn('new', lines())  # what is new doesn't wait for the rest
        self.assertLessEqual(self.run_until_caught_up(), 3)
        self.assertEqual(lines(), {f'n{n}' for n in range(1, 451)} | {'new'})
        self.assertEqual(self.store.state['coverage'], 'Teams chats caught up.')
        self.assertNotIn('rest', self.store.state)

    def test_a_channel_with_more_than_a_run_reads_is_read_on_also_after_its_link_ran_out(self):
        self.fake.granted = ALL_SCOPES
        self.fake.joined = [{'id': 'team-1', 'displayName': 'Acme'}]
        self.fake.channels = {'team-1': [{'id': '19:general@thread.tacv2', 'displayName': 'General'}]}
        start = dt.datetime.fromisoformat(NOW)
        self.fake.channel_pages['19:general@thread.tacv2'] = [
            [{**message(f'p{n}', teams.zulu(start - dt.timedelta(hours=1 + n)), user(SAM, 'Sam Sender'), f'Post {n}'), 'replies': []}] for n in range(7)]
        posts = lambda: {e['body'] for e in self.store.events if e['metadata'].get('chat_kind') == 'channel'}
        self.assertTrue(self.sync()['more'])
        self.assertEqual(posts(), {'Post 0', 'Post 1'})
        self.fake.fail[('teams.channel.messages', '19:general@thread.tacv2')] = 410  # its next link ran out
        self.sync()
        self.fake.fail.clear()
        self.assertTrue(self.store.state['rest'])
        self.run_until_caught_up()
        self.assertEqual(posts(), {f'Post {n}' for n in range(7)})
        self.assertNotIn('rest', self.store.state)

    def test_weeks_without_a_read_come_in_and_the_oldest_as_history(self):
        self.sync()
        self.store.events = []
        self.now = '2027-01-10T12:00:00+00:00'  # 66 days later
        self.fake.messages[CHAT_1] = [message(mid, at, user(SAM, 'Sam Sender'), mid) for mid, at in
                                      (('near', '2027-01-09T10:00:00Z'), ('weeks', '2026-12-20T10:00:00Z'), ('months', '2026-11-20T10:00:00Z'))]
        self.fake.chats[CHAT_1]['lastMessagePreview'] = {'createdDateTime': '2027-01-09T10:00:00Z'}
        self.sync()
        self.assertEqual({e['body']: e.get('late') for e in self.store.events}, {'near': None, 'weeks': None, 'months': True})

    def test_one_refused_chat_is_set_aside_and_the_rest_read(self):
        self.fake.fail[('teams.chat.messages', CHAT_1)] = 403  # Graph refuses this one chat, not the sign-in
        result = self.sync()
        self.assertEqual([e['body'] for e in self.store.events], ['Notes in the deck'])  # the other chat is read
        self.assertFalse(result['more'])
        self.assertEqual(self.store.state['set_aside'], [CHAT_1])
        self.assertNotIn(CHAT_1, self.store.state['cursors'])  # its cursor stays where it was
        del self.fake.fail[('teams.chat.messages', CHAT_1)]
        self.fake.messages[CHAT_1].insert(0, message('m4', '2026-11-05T12:30:00Z', user(SAM, 'Sam Sender'), 'Any news?'))
        self.fake.chats[CHAT_1]['lastMessagePreview']['createdDateTime'] = '2026-11-05T12:30:00Z'
        self.now = '2026-11-05T12:35:00+00:00'
        self.sync()  # readable again: its next message is read, and it is no longer set aside
        self.assertIn('Any news?', [e['body'] for e in self.store.events])
        self.assertNotIn('set_aside', self.store.state)

    def test_one_refused_channel_or_meeting_keeps_the_connection(self):
        self.fake.granted = set(ALL_SCOPES)
        self.fake.joined = [{'id': 'team-1', 'displayName': 'Acme'}]
        self.fake.channels = {'team-1': [{'id': 'chan-1', 'displayName': 'Private', 'membershipType': 'private'},
                                         {'id': 'chan-2', 'displayName': 'Sales', 'membershipType': 'standard'}]}
        self.fake.channel_pages = {'chan-2': [[message('t1', '2026-11-05T08:00:00Z', user(SAM, 'Sam Sender'), 'Pipeline review')]]}
        self.fake.fail[('teams.channel.messages', 'chan-1')] = 403
        self.fake.fail['teams.meetings'] = 403  # a meeting another organization hosted
        self.sync()
        self.assertIn('Pipeline review', [e['body'] for e in self.store.events])
        self.assertEqual(self.store.state['set_aside'], ['chan-1'])
        self.assertNotIn('channels', self.store.state['missing'])  # one channel is not the admin's whole OK
        self.assertEqual(self.store.state['meetings'], [])  # the meeting chat is what there is
        self.assertFalse([e for e in self.store.events if e['kind'] != 'teams.message'])

    def test_a_deleted_chat_team_or_meeting_is_gone_not_a_failed_round(self):
        # Graph's 410 Gone on one deleted chat raised the round's SourceError, and the chat stayed first in the queue:
        # every round failed on it again.
        self.fake.granted = set(ALL_SCOPES)
        self.fake.joined = [{'id': 'team-gone', 'displayName': 'Old'}, {'id': 'team-1', 'displayName': 'Acme'}]
        self.fake.channels = {'team-1': [{'id': 'chan-2', 'displayName': 'Sales', 'membershipType': 'standard'}]}
        self.fake.channel_pages = {'chan-2': [[message('t1', '2026-11-05T08:00:00Z', user(SAM, 'Sam Sender'), 'Pipeline review')]]}
        self.fake.fail[('teams.chat.messages', CHAT_1)] = 410
        original = self.fake.call

        def call(config, credential, signin, method, params=None, **kw):
            if method == 'teams.channels' and params['team'] == 'team-gone':
                raise ms_graph.GraphError('graph_http', 410)  # an archived or deleted team
            return original(config, credential, signin, method, params, **kw)
        self.graph.call = call
        self.fake.fail['teams.transcripts'] = self.fake.fail['teams.insights'] = 410  # the meeting's records deleted
        result = self.sync()
        self.assertEqual(sorted(e['body'] for e in self.store.events if e['kind'] == 'teams.message'),
                         ['Notes in the deck', 'Pipeline review'])
        self.assertFalse(result['more'])
        self.assertEqual(self.store.state['set_aside'], [CHAT_1])
        self.assertNotIn('queue', self.store.state)
        self.assertNotIn('channels', self.store.state['missing'])
        self.assertEqual(self.store.state['meetings'], [])  # done with it: nothing left to look for
        self.now = '2026-11-05T12:05:00+00:00'
        self.sync()  # the next round is no failure either

    def test_an_expired_next_link_reads_the_list_again_once(self):
        self.fake.granted = set(ALL_SCOPES)
        self.fake.joined = [{'id': 'team-1', 'displayName': 'Acme'}]
        self.fake.channels = {'team-1': [{'id': 'chan-2', 'displayName': 'Sales', 'membershipType': 'standard'}]}
        self.fake.channel_pages = {'chan-2': [[message('t2', '2026-11-05T09:00:00Z', user(SAM, 'Sam Sender'), 'Newer')],
                                              [message('t1', '2026-11-05T08:00:00Z', user(SAM, 'Sam Sender'), 'Older')]]}
        original, expired = self.fake.call, []

        def call(config, credential, signin, method, params=None, **kw):
            if method == 'teams.channel.messages' and (params or {}).get('$link') and not expired:
                expired.append(params['$link'])
                raise ms_graph.GraphError('graph_http', 410)  # its page token expired
            return original(config, credential, signin, method, params, **kw)
        self.graph.call = call
        self.sync()
        self.assertEqual([e['body'] for e in self.store.events if e['body'] in ('Newer', 'Older')], ['Newer', 'Older'])  # each once
        self.assertEqual(len(expired), 1)
        # a second 410 after starting over is the connection's: no endless loop
        source = teams.Source(self.config, ACCOUNT, self.helpers)
        expired.clear()

        def always(config, credential, signin, method, params=None, **kw):
            if (params or {}).get('$link'):
                expired.append(params['$link'])
                raise ms_graph.GraphError('graph_http', 410)
            return original(config, credential, signin, method, params, **kw)
        self.graph.call = always
        with self.assertRaises(CONNECTOR_HELPERS.SourceError) as caught:
            list(source.pages('teams.channel.messages', {'team': 'team-1', 'channel': 'chan-2', '$top': 50, '$expand': 'replies'}, 5))
        self.assertEqual(caught.exception.status, 410)
        self.assertEqual(len(expired), 2)

    def test_many_channels_take_turns_without_rerunning_right_away(self):
        # More channels than a run reads: once each has been read, the rest wait for the next regular run. Before,
        # every run said there was more, so the account synced again within seconds, all day.
        self.fake.granted = set(ALL_SCOPES)
        self.fake.joined = [{'id': 'team-1', 'displayName': 'Acme'}]
        self.fake.channels = {'team-1': [{'id': f'chan-{n}', 'displayName': f'Room {n}', 'membershipType': 'standard'} for n in range(5)]}
        self.fake.fail[('teams.channel.messages', 'chan-4')] = 403  # one the owner can't read: never a reason to hurry
        with mock.patch.object(teams, 'MAX_CHANNELS', 2):
            runs = []
            for minute in range(0, 30, 5):
                self.now = f'2026-11-05T12:{minute:02d}:00+00:00'
                runs.append(self.sync()['more'])
        # first run: no hurry; second: channels never read wait; third reads the last readable one; then at rest
        self.assertEqual(runs, [False, True, False, False, False, False])
        self.assertEqual(sorted(self.store.state['channel_cursors']), ['chan-0', 'chan-1', 'chan-2', 'chan-3'])
        self.assertEqual(self.store.state['set_aside'], ['chan-4'])
        self.assertTrue(self.store.state['coverage_complete'])

    def test_rereading_a_group_chat_is_not_an_edit(self):
        # Graph lists a chat's members in no fixed order. A message read again (each run rereads the overlap) must come
        # out the same, or the store takes it for an edit: a new version, read again by the review, on every run.
        self.fake.chats[CHAT_1].update(chatType='group', lastMessagePreview={'createdDateTime': '2026-11-05T11:00:00Z'})
        self.fake.members[CHAT_1] = [(ME, 'Owner', OWNER), (SAM, 'Sam Sender', 'sam@partner.example'),
                                     (ROBIN, 'Robin Reviewer', 'robin@acme.example')]
        self.fake.messages[CHAT_1].insert(0, message('m5', '2026-11-05T11:00:00Z', user(SAM, 'Sam Sender'), 'Call at 3?'))
        self.sync()
        first = next(e for e in self.store.events if e['body'] == 'Call at 3?')
        self.fake.members[CHAT_1].reverse()
        self.now = '2026-11-05T12:05:00+00:00'
        self.sync()
        again = [e for e in self.store.events if e['body'] == 'Call at 3?']
        self.assertEqual(len(again), 2)  # read again within the overlap
        self.assertEqual((again[1]['title'], again[1]['metadata']), (first['title'], first['metadata']))
        self.assertEqual(first['metadata']['to'], ['robin@acme.example', 'sam@partner.example'])

    def test_sign_in_failures_still_ask_to_reconnect(self):
        self.fake.fail['teams.chat.messages'] = 401
        with self.assertRaises(CONNECTOR_HELPERS.SourceError) as caught:
            self.sync()
        self.assertEqual(caught.exception.status, 401)
        self.fake.fail = {'teams.chats': 403}  # the chat list itself: not one chat, so the connection's
        with self.assertRaises(CONNECTOR_HELPERS.SourceError) as caught:
            self.sync()
        self.assertEqual(caught.exception.status, 403)

    def test_history_steps_past_a_refused_chat(self):
        state = {'chats': [CHAT_1, MEETING_CHAT]}
        self.fake.fail[('teams.chat', CHAT_1)] = 403
        events, done = teams.history_page(self.config, ACCOUNT, self.helpers, state, '2026-11-05T09:30:00+00:00', '2026-10-01T00:00:00+00:00')
        self.assertEqual((events, done, state['chats']), ([], False, [MEETING_CHAT]))
        events, done = teams.history_page(self.config, ACCOUNT, self.helpers, state, '2026-11-05T09:30:00+00:00', '2026-10-01T00:00:00+00:00')
        self.assertEqual([e['body'] for e in events], ['Notes in the deck'])

    def test_personal_account_refused(self):
        account = {**ACCOUNT, 'email': 'someone@outlook.com'}
        self.config['accounts'] = [{**OUTLOOK, 'email': 'someone@outlook.com'}, account]
        with self.assertRaises(CONNECTOR_HELPERS.SourceError) as caught:
            teams.sync(self.store, self.config, account, self.helpers)
        self.assertEqual(caught.exception.category, 'teams_work_only')

    def test_without_chat_read_not_connected(self):
        self.fake.granted = {'User.Read', 'Mail.Read'}
        with self.assertRaises(CONNECTOR_HELPERS.SourceError) as caught:
            self.sync()
        self.assertEqual(caught.exception.category, 'teams_not_connected')

    def test_history_pages_back(self):
        state = {}
        events, done = teams.history_page(self.config, ACCOUNT, self.helpers, state, '2026-11-05T09:30:00+00:00', '2026-10-01T00:00:00+00:00')
        self.assertEqual((events, done), ([], False))
        self.assertEqual(state['chats'], [CHAT_1, MEETING_CHAT])
        events, done = teams.history_page(self.config, ACCOUNT, self.helpers, state, '2026-11-05T09:30:00+00:00', '2026-10-01T00:00:00+00:00')
        self.assertEqual([e['body'] for e in events], ['Morning Sam'])  # older than upper, no bot
        events, done = teams.history_page(self.config, ACCOUNT, self.helpers, state, '2026-11-05T09:30:00+00:00', '2026-10-01T00:00:00+00:00')
        self.assertEqual([e['body'] for e in events], ['Notes in the deck'])
        self.assertFalse(done)
        events, done = teams.history_page(self.config, ACCOUNT, self.helpers, state, '2026-11-05T09:30:00+00:00', '2026-10-01T00:00:00+00:00')
        self.assertEqual((events, done, state['channels']), ([], True, []))  # no admin OK: no channels, as the live sync
        self.assertNotIn('teams.joined', [m for m, _ in self.fake.calls])

    def test_history_reads_channel_threads_with_the_admins_ok_and_rests_on_throttling(self):
        self.fake.granted = set(ALL_SCOPES)
        self.fake.joined = [{'id': 'team-1', 'displayName': 'Acme'}]
        self.fake.channels = {'team-1': [{'id': 'chan-1', 'displayName': 'Sales', 'membershipType': 'standard'}]}
        reply = message('r1', '2026-09-02T10:00:00Z', user(ME, 'Owner'), 'On it')
        self.fake.channel_pages = {'chan-1': [
            [message('t1', '2026-11-05T08:00:00Z', user(SAM, 'Sam Sender'), 'Live week, not history'),
             {**message('t2', '2026-09-01T10:00:00Z', user(ROBIN, 'Robin Reviewer'), 'Q3 plan'), 'replies': [reply]}],
            [message('t3', '2026-08-01T10:00:00Z', user(SAM, 'Sam Sender'), 'Summer numbers')],
            [message('t4', '2025-01-01T10:00:00Z', user(SAM, 'Sam Sender'), 'Too old')]]}
        upper, target = '2026-10-29T09:00:00+00:00', '2025-11-05T09:00:00+00:00'
        state = {'chats': []}  # the chats are in (a Machine from before channel history goes on from here)
        events, done = teams.history_page(self.config, ACCOUNT, self.helpers, state, upper, target)
        self.assertEqual((events, done, state['channels']), ([], False, [['team-1', 'chan-1', 'Acme / Sales']]))
        events, done = teams.history_page(self.config, ACCOUNT, self.helpers, state, upper, target)
        self.assertEqual(([e['body'] for e in events], done), (['Q3 plan', 'On it'], False))
        self.assertEqual(events[0]['metadata']['chat_kind'], 'channel')
        self.fake.fail['teams.channel.messages'] = 429  # Graph throttles: the step raises, history rests, the link stays
        with self.assertRaises(CONNECTOR_HELPERS.SourceError) as caught:
            teams.history_page(self.config, ACCOUNT, self.helpers, state, upper, target)
        self.assertEqual(caught.exception.status, 429)
        self.assertTrue(state['link'].endswith('skiptoken=1'))
        del self.fake.fail['teams.channel.messages']
        events, done = teams.history_page(self.config, ACCOUNT, self.helpers, state, upper, target)
        self.assertEqual(([e['body'] for e in events], done), (['Summer numbers'], False))
        events, done = teams.history_page(self.config, ACCOUNT, self.helpers, state, upper, target)
        self.assertEqual((events, done), ([], True))  # a thread older than the target ends the channel

    def test_a_connection_from_before_send_says_reconnect(self):
        self.fake.granted = {'User.Read', 'Chat.Read'}  # consent from before ChatMessage.Send
        self.sync()
        self.assertEqual(self.store.state['missing'], {'replies': 'reconnect', 'channels': 'admin', 'transcripts': 'admin', 'notes': 'admin'})
        sender = teams.Sender(self.config, ACCOUNT, self.helpers)
        with self.assertRaises(CONNECTOR_HELPERS.SourceError) as caught:
            sender.ready(CHAT_1)
        self.assertEqual(caught.exception.category, 'teams_send_not_granted')
        with self.assertRaises(CONNECTOR_HELPERS.SourceError) as caught:
            sender.post(CHAT_1, 'Yes')  # the token is asked first, so nothing is posted
        self.assertEqual(caught.exception.category, 'teams_not_granted')
        self.assertEqual(self.fake.sent, [])
        self.fake.granted.add(teams.SEND_SCOPE)  # after the Reconnect
        self.sync()
        self.assertNotIn('replies', self.store.state['missing'])

    def test_a_reply_goes_into_its_chat_as_html(self):
        sender = teams.Sender(self.config, ACCOUNT, self.helpers)
        self.assertEqual(sender.ready(CHAT_1)['id'], CHAT_1)
        self.assertEqual(sender.post(CHAT_1, 'Sure <b>Sam</b> & co.\nSee [the quote](https://acme.example/q?a=1&b=2)'), {'id': 'sent-1'})
        self.assertEqual(self.fake.sent, [(CHAT_1, {'body': {'contentType': 'html', 'content':
            'Sure &lt;b&gt;Sam&lt;/b&gt; &amp; co.<br>See <a href="https://acme.example/q?a=1&amp;b=2">the quote</a>'}})])
        self.assertEqual(self.fake.tokens, [teams.SEND_SCOPE])
        with self.assertRaises(CONNECTOR_HELPERS.SourceError):  # a Fleet-shared sign-in only reads
            teams.Sender(self.config, {**ACCOUNT, 'shared': {'fleet': 'f1'}}, self.helpers)

    def test_an_unclear_reply_is_found_by_its_text(self):
        sender = teams.Sender(self.config, ACCOUNT, self.helpers)
        self.fake.messages[CHAT_1].insert(0, message('m9', '2026-11-05T12:01:00Z', user(ME, 'Owner'), '<p>Yes, see <a href="https://x.example">the  quote</a></p>'))
        self.fake.messages[CHAT_1].insert(0, message('m8', '2026-11-05T12:02:00Z', user(SAM, 'Sam Sender'), 'Yes, see the quote'))
        since = dt.datetime.fromisoformat('2026-11-05T11:59:00+00:00')
        self.assertEqual(sender.find(CHAT_1, 'Yes, see [the quote](https://x.example)', since), ['m9'])  # the owner's own only
        self.assertEqual(sender.find(CHAT_1, 'Something else', since), [])
        self.assertEqual(self.fake.sent, [])

    def test_text(self):
        self.assertEqual(teams.html_text({'contentType': 'html', 'content': '<p>One&nbsp;two</p><p>three</p>'}), 'One two\n\nthree')
        self.assertIsNone(teams.teams_link('https://evil.example/l/chat/1'))

    def test_people_in_the_graph(self):
        owner = types.SimpleNamespace(mine=lambda a: a == OWNER, emails={OWNER})
        one = {'chat_kind': 'oneOnOne', 'from_email': 'sam@partner.example', 'from_me': False, 'to': ['sam@partner.example'], 'sender_display': 'Sam Sender'}
        self.assertEqual(graph._touches('teams.message', one, owner, set())[0][:2], ('email:sam@partner.example', 'Sam Sender'))
        mine = {**one, 'from_me': True, 'from_email': OWNER}
        self.assertEqual(graph._touches('teams.message', mine, owner, set())[0][0], 'email:sam@partner.example')
        channel = {'chat_kind': 'channel', 'from_email': 'robin@acme.example', 'from_me': False}
        self.assertEqual(graph._touches('teams.message', channel, owner, set())[0][2:], (0.05, 'seen'))


class OwnWords(unittest.TestCase):
    """What the owner wrote in a Teams message, apart from the message a reply quotes, and whether all who heard it are known."""

    def event(self, html, members):
        raw = {'id': '1700000000001', 'messageType': 'message', 'createdDateTime': '2026-12-01T10:00:00Z', 'from': {'user': {'id': 'me', 'displayName': 'Sam'}},
               'body': {'contentType': 'html', 'content': html}, 'attachments': [], 'mentions': []}
        return teams.message_event({'id': 'teams'}, {'id': '19:c@thread.v2', 'kind': 'group', 'name': 'Ops'}, raw, {'me': ('Sam', 'sam@acme.example'), **members}, 'me')

    def test_a_reply_keeps_its_own_words_apart_from_the_quote(self):
        event = self.event('<blockquote itemscope="" itemtype="http://schema.skype.com/Reply" itemid="1699">'
                           '<strong itemprop="mri" itemid="8:orgid:u2">Casey</strong><span itemprop="time" itemid="1699"></span>'
                           '<p itemprop="preview">Can we get 30 percent off?</p></blockquote><p>We cap discounts at 15 percent.</p>',
                           {'u2': ('Pat', 'pat@acme.example')})
        self.assertIn('30 percent off', event['body'])  # the message reads as Teams shows it
        self.assertEqual((event['metadata']['quoted'], event['metadata']['own_text']), (True, 'We cap discounts at 15 percent.'))
        plain = self.event('<p>No quote here.</p>', {'u2': ('Pat', 'pat@acme.example')})['metadata']
        self.assertEqual((plain['quoted'], 'own_text' in plain, plain['to_complete']), (False, False, True))

    def test_a_member_without_an_address_leaves_who_heard_it_unknown(self):
        meta = self.event('<p>Hi</p>', {'u2': ('Pat', 'pat@acme.example'), 'u3': ('Guest', '')})['metadata']
        self.assertEqual((meta['to'], meta['to_complete']), (['pat@acme.example'], False))


if __name__ == '__main__':
    unittest.main()
