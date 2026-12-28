"""The Inbox's Slack channel send uses the owner's exact approval and the Slack receipt. No live requests."""
import json
import unittest
from unittest.mock import patch

import next_actions
from machine.sending import slack_send
import test_message_reply as reply
from machine.owner_error import OwnerError
from machine.sources.slack import slack_event

ACCOUNT = {'id': 'slack-test', 'service': 'slack', 'team_id': 'T0WORK001', 'user_id': 'U0OWNER01',
           'transport': 'broker', 'boundary': 'work:Example', 'slack_host': 'example.slack.com'}
CHANNEL = {'id': 'C0PROJECT1', 'name': 'project-room', 'type': 'channel'}
PRIVATE = {'id': 'C0PRIVATE1', 'name': 'private-room', 'type': 'channel'}
MPIM = {'id': 'G0PROJECT1', 'name': 'mpdm-sam--casey-1', 'type': 'group'}
LEFT = {'id': 'C0ARCHIVE1', 'name': 'former-room', 'type': 'channel'}
DM = {'id': 'D0CASEY001', 'name': 'DM U0CASEY01', 'type': 'dm'}
ROOT, REPLY, LATER, SENT = '1796917800.000001', '1796917860.000001', '1796917920.000001', '1796917980.000001'


class SlackAPI:
    def __init__(self, name='Casey'):
        self.name = name
        self.calls = []
        self.channels = {
            CHANNEL['id']: {'is_member': True},
            PRIVATE['id']: {'is_member': True, 'is_private': True},
            MPIM['id']: {'is_mpim': True, 'is_private': True},
            LEFT['id']: {'is_member': False},
        }
        self.posts = []
        self.unknown = False
        self.kept = lambda text: text  # as Slack gives a posted text back

    def call(self, action, method, params):
        self.calls.append(method)
        if method == 'auth.test':
            return {'ok': True, 'user_id': ACCOUNT['user_id'], 'team_id': ACCOUNT['team_id']}
        if method == 'conversations.info':
            return {'ok': True, 'channel': {'id': params['channel'], **self.channels[params['channel']]}}
        if method == 'conversations.members':
            return {'ok': True, 'members': [ACCOUNT['user_id'], 'U0CASEY01']}
        if method == 'conversations.open':
            return {'ok': True, 'channel': {'id': DM['id'], 'user': params['users'], 'is_im': True}}
        if method == 'users.info':
            return {'ok': True, 'user': {'id': params['user'], 'real_name': self.name, 'profile': {'real_name': self.name}}}
        if method == 'chat.postMessage':
            self.posts.append(params)
            if self.unknown:
                raise TimeoutError()
            return {'ok': True, 'ts': SENT if len(self.posts) == 1 else f'{float(SENT) + len(self.posts):.6f}'}
        if method in ('conversations.replies', 'conversations.history'):
            post = self.posts[-1]
            assert params['channel'] == post['channel'] and params.get('ts') == post.get('thread_ts')
            return {'ok': True, 'messages': [{'ts': SENT, 'text': self.kept(post['text']), 'user': ACCOUNT['user_id']}]}
        raise AssertionError(method)


def fixture(t):
    t.app.config['accounts'].append(dict(ACCOUNT))
    t.app.config['inbox'] = True
    t.store.owner_user_ids = {ACCOUNT['user_id']}
    records = [(CHANNEL, ROOT, 'The outline is ready to review.', 'U0CASEY01', None),
               (CHANNEL, REPLY, 'I added a note to the outline.', 'U0CASEY01', ROOT),
               (CHANNEL, LATER, 'I will review it this afternoon.', ACCOUNT['user_id'], ROOT),
               (LEFT, ROOT, 'Last week’s handoff notes.', ACCOUNT['user_id'], None),
               (PRIVATE, ROOT, 'The private draft is ready.', ACCOUNT['user_id'], None),
               (MPIM, ROOT, 'Could we meet after lunch?', 'U0CASEY01', None)]
    t.store.commit_page(ACCOUNT['id'], {}, [slack_event(ACCOUNT, c, {'ts': stamp, 'user': user, 'text': body,
                            **({'thread_ts': thread} if thread else {})}) for c, stamp, body, user, thread in records])
    with t.store.connect() as db:
        db.execute("INSERT INTO identity_names(identifier,name,checked_at) VALUES('slack:U0CASEY01','Casey','2026-12-10')")
        t.ids.update({r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')})
    return SlackAPI()


def key(channel=CHANNEL, ts=LATER):
    return f"{channel['id']}:{ts}"


class SlackChannelReply(unittest.TestCase):
    setUp = reply.MessageReply.setUp
    window, send, jobs = reply.MessageReply.window, reply.MessageReply.send, reply.MessageReply.jobs

    def prepare(self):
        api = fixture(self)
        patched = patch.object(next_actions.SlackTransport, 'call', lambda _, *args: api.call(*args))
        patched.start()
        self.addCleanup(patched.stop)
        return api, next_actions.SlackTransport(self.app.config, None)

    def confirm(self, draft, approval='approve'):
        return self.app.action('confirm_action', {**draft, 'approval_id': approval}, owner_dashboard=True)

    def test_channel_send_and_exact_echo(self):
        api, transport = self.prepare()
        row = next(r for r in self.app.inbox_page({})['items'] if r['id'] == self.ids[key()])
        self.assertEqual((row['reply'], row['who']), ('channel', '#project-room'))
        self.assertEqual(self.window(key(), inbox=True)['why'], '')
        draft = self.send(key(), inbox=True, body='Thanks for the outline.', channel_id=LEFT['id'], thread_ts=ROOT)
        self.app.action_step(transport)
        self.assertEqual((self.jobs(), api.posts), ([], []))
        self.confirm(draft)
        self.confirm(draft, 'second-tap')
        self.app.action_step(transport)
        self.app.action_step(transport)
        [post] = api.posts
        self.assertEqual(post['channel'], CHANNEL['id'])
        self.assertNotIn('thread_ts', post)
        sid = draft['suggestion_id']
        local = self.window(key(), inbox=True, echo=[sid])['echo'][sid]
        self.assertEqual(local['status'], 'sent')
        self.assertFalse(local['synced'])
        self.assertEqual(local['message']['body'], post['text'])
        self.assertEqual(self.window(key(LEFT, ROOT), inbox=True, echo=[sid]), {'echo': {}})
        raw = {'ts': SENT, 'user': ACCOUNT['user_id'], 'text': post['text']}
        self.store.commit_page(ACCOUNT['id'], {}, [
            slack_event(ACCOUNT, CHANNEL, {**raw, 'ts': str(float(SENT) + 1)}),
            slack_event(ACCOUNT, LEFT, raw)])
        self.assertEqual(self.window(key(), inbox=True, echo=[sid])['echo'][sid], local)
        self.store.commit_page(ACCOUNT['id'], {}, [slack_event(ACCOUNT, CHANNEL, raw)])
        echo = self.window(key(), inbox=True, echo=[sid])['echo'][sid]
        self.assertTrue(echo['synced'])
        self.assertEqual(echo['message']['event_id'], local['message']['event_id'])
        self.assertEqual((echo['message']['from'], echo['message']['body']), ('You', post['text']))

    def test_thread_uses_root_and_reconciles_without_another_post(self):
        api, transport = self.prepare()
        api.unknown = True
        draft = self.send(key(), inbox=True, body='Thread only.', thread_event=self.ids[key(CHANNEL, REPLY)])
        self.confirm(draft)
        self.app.action_step(transport)
        [post] = api.posts
        self.assertEqual((post['channel'], post['thread_ts']), (CHANNEL['id'], ROOT))
        with self.store.connect() as db:
            db.execute('UPDATE action_jobs SET retry_at=NULL')
        self.app.action_step(transport)
        self.assertEqual(self.jobs(), [(draft['suggestion_id'], 'sent')])
        self.assertEqual(len(api.posts), 1)
        self.assertIn('conversations.replies', api.calls)
        with self.assertRaises(OwnerError):
            self.send(key(), inbox=True, body='Wrong thread.', thread_event=self.ids[key(LEFT, ROOT)])

    def test_a_lost_answer_is_found_when_slack_marked_the_bare_link(self):
        api, transport = self.prepare()
        api.unknown = True
        body = 'The outline: https://docs.example/a?x=1&y=2 or docs.example, else mail pat@example.com.'
        api.kept = lambda text: (text.replace('https://docs.example/a?x=1&amp;y=2', '<https://docs.example/a?x=1&amp;y=2>')
                                 .replace('or docs.example', 'or <http://docs.example|docs.example>')
                                 .replace('pat@example.com', '<mailto:pat@example.com|pat@example.com>'))
        self.confirm(self.send(key(), inbox=True, body=body, channel_id=CHANNEL['id']))
        self.assertEqual(self.app.action_step(transport), 'uncertain')
        with self.store.connect() as db:
            db.execute('UPDATE action_jobs SET retry_at=NULL')
        self.app.action_step(transport)
        self.assertEqual([status for _, status in self.jobs()], ['sent'])
        self.assertEqual(len(api.posts), 1)
        # Other words on a link, or another address, are another message
        compared = slack_send.slack_compared
        self.assertNotEqual(compared('See <https://a.example/1|the plan>'), compared('See <https://a.example/2|the plan>'))
        self.assertNotEqual(compared('See https://a.example/1'), compared('See <https://a.example/2>'))

    def direct(self, *messages):
        """A direct message with Casey: (ts, text, theirs, thread)."""
        self.store.commit_page(ACCOUNT['id'], {}, [slack_event(ACCOUNT, DM, {
            'ts': ts, 'user': 'U0CASEY01' if theirs else ACCOUNT['user_id'], 'text': text, **({'thread_ts': thread} if thread else {})})
            for ts, text, theirs, thread in messages])
        with self.store.connect() as db:
            self.ids.update({r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')})

    def said(self, api, transport, ts, body, **args):
        """Send from the window on this message; where Slack was asked to post it, and the thread kept with the send."""
        draft = self.send(key(DM, ts), body=body, **args)
        self.confirm(draft, 'approve-' + str(len(api.posts)))
        self.app.action_step(transport)
        post = api.posts[-1]
        self.assertEqual((post['text'], post['channel']), (body, DM['id']))
        with self.store.connect() as db:
            kept = json.loads(db.execute('SELECT payload FROM action_jobs WHERE suggestion_id=?', (draft['suggestion_id'],)).fetchone()[0])
        self.assertEqual((kept.get('thread') or {}).get('ts'), post.get('thread_ts'))
        return post.get('thread_ts')

    def test_messages_in_a_row_stay_in_the_direct_message(self):
        api, transport = self.prepare()
        self.direct((ROOT, 'Are you there?', True, None))
        self.assertIsNone(self.said(api, transport, ROOT, 'Yes.'))
        self.assertIsNone(self.said(api, transport, ROOT, 'I am back.'))
        self.direct((f'{float(SENT) + 30:.6f}', 'Good to hear.', True, None))
        self.assertIsNone(self.said(api, transport, ROOT, 'What do you need?'))
        self.assertIsNone(self.said(api, transport, ROOT, 'Tell me.', thread_event=0, inbox=True))

    def test_direct_message_reply_goes_where_the_window_says(self):
        api, transport = self.prepare()
        self.direct((ROOT, 'Which one is it?', False, None), (REPLY, 'The second one.', True, ROOT), (LATER, 'Lunch?', True, None))
        self.assertEqual(self.said(api, transport, REPLY, 'Thanks.'), ROOT)  # a page that names no place
        self.assertEqual(self.said(api, transport, REPLY, 'Great.', thread_event=self.ids[key(DM, REPLY)]), ROOT)
        self.assertIsNone(self.said(api, transport, REPLY, 'Lunch at noon?', thread_event=0))
        self.assertIsNone(self.said(api, transport, ROOT, 'Any news?'))
        self.assertEqual(self.said(api, transport, LATER, 'Yes, lunch.', thread_event=self.ids[key(DM, LATER)]), LATER)
        for other in (self.ids[key(CHANNEL, REPLY)], 999999):  # never another conversation's thread, or one that isn't there
            with self.assertRaises(OwnerError):
                self.send(key(DM, REPLY), body='Wrong place.', thread_event=other)

    def test_read_only_before_draft_and_after_membership_changes(self):
        api, transport = self.prepare()
        self.assertEqual(self.window(key(LEFT, ROOT), inbox=True)['why'], slack_send.SLACK_NOT_MEMBER)
        with self.assertRaisesRegex(OwnerError, 'not a member'):
            self.send(key(LEFT, ROOT), inbox=True, body='Must stay here.')
        self.assertEqual(self.jobs(), [])
        draft = self.send(key(), inbox=True, body='Must stay here too.')
        self.confirm(draft)
        api.channels[CHANNEL['id']]['is_member'] = False
        self.assertEqual(self.app.action_step(transport), 'blocked')
        self.assertEqual(api.posts, [])
        api.channels[CHANNEL['id']] = {'is_member': True, 'properties': {'posting_restricted_to': {'user': ['U0CASEY01']}}}
        self.assertEqual(self.window(key(), inbox=True)['why'], slack_send.SLACK_CANNOT_POST)

    def test_private_channel_and_group_dm(self):
        api, transport = self.prepare()
        for channel in (PRIVATE, MPIM):
            k = key(channel, ROOT)
            self.assertFalse(self.window(k, inbox=True)['why'])
            self.confirm(self.send(k, inbox=True, body='Agreed.'), approval='approve-' + channel['id'])
            self.app.action_step(transport)
        self.assertEqual([p['channel'] for p in api.posts], [PRIVATE['id'], MPIM['id']])
        self.assertIn('conversations.members', api.calls)

    def test_only_literal_broadcasts_in_owner_inbox_posts(self):
        api, transport = self.prepare()
        body = '<!channel> <!here> <!everyone> &lt;!here&gt; <@U0CASEY01> @Casey @here @channel, @everyone. a@here.example'
        self.confirm(self.send(key(), inbox=True, body=body))
        self.app.action_step(transport)
        self.assertEqual(api.posts[0]['text'], '&lt;!channel&gt; &lt;!here&gt; &lt;!everyone&gt; &amp;lt;!here&amp;gt; '
                         '&lt;@U0CASEY01&gt; @Casey <!here> <!channel>, <!everyone>. a@here.example')
        self.assertIs(api.posts[0]['link_names'], False)
        with self.assertRaises(ValueError):
            next_actions.validate({'kind': 'slack', 'account_id': ACCOUNT['id'], 'channel_id': CHANNEL['id'],
                                   'to_name': '#project-room', 'body': 'Hi'}, self.app.config, [ACCOUNT['id']])
        with self.assertRaises(OwnerError):
            self.app.action('message_reply_send', {'event': self.ids[key()], 'inbox': True, 'body': 'Hi'})


def browser_data():
    from test_message_context import asked
    t = reply.MessageReply()
    t.setUp()
    try:
        api = fixture(t)
        rows = t.app.inbox_page({})['items']
        ids = [r['id'] for r in rows if r['who'] in ('#project-room', '#former-room')]
        with patch.object(next_actions.SlackTransport, 'call', lambda _, *args: api.call(*args)):
            return {'inbox': {'items': [r for r in rows if r['id'] in ids], 'next': None, 'channels': [['slack', 'Slack']]},
                    'originals': {i: asked(t.app, f'event={i}')[1] for i in ids},
                    'reply': {i: t.app.action('message_reply', {'event': i, 'inbox': True}, owner_dashboard=True) for i in ids},
                    'thread_event': t.ids[key(CHANNEL, REPLY)]}
    finally:
        t.doCleanups()


if __name__ == '__main__':
    unittest.main()
