"""What a Slack message says when its text is empty or only half of it (machine/sources/slack_text.py): a forward, an app
post and a shared file came in as "#deals: (message)" with no words, so no to-do could come from them."""
from pathlib import Path
import tempfile
import unittest

from machine.graph import core as graph
from machine.learning.history_notes import slack_unquoted
from machine.text import unquoted
import machine.app.sync as slack_sync
import machine.main as machine_main
from machine.sources.slack import slack_event

ACCOUNT = {'id': 'slack', 'service': 'slack', 'email': 'sam@acme.example', 'team_id': 'T0ACME0001', 'user_id': 'U0OWNER001',
           'slack_host': 'acme.slack.com'}
CHANNEL = {'id': 'C0DEALS001', 'name': 'deals', 'type': 'channel'}
NAMES = {'U0KIM00001': 'Kim Doe'}


def rich(*elements):
    return [{'type': 'rich_text', 'elements': [{'type': 'rich_text_section', 'elements': list(elements)}]}]


def forward(text='Can you send the contract today?', **more):
    """A forward's attachment, as Slack sends it."""
    return {'ts': '1.000050', 'author_id': 'U0KIM00001', 'channel_id': 'C0OTHER001', 'is_msg_unfurl': True, 'is_share': True,
            'message_blocks': [{'team': 'T0ACME0001', 'channel': 'C0OTHER001', 'ts': '1.000050',
                                'message': {'blocks': rich({'type': 'text', 'text': text})}}],
            'from_url': 'https://acme.slack.com/archives/C0OTHER001/p1000050', 'fallback': f'[June 1st, 2026 9:00 AM] kim: {text}',
            'text': text, 'author_name': 'Kim Doe', 'mrkdwn_in': ['text'], 'footer': 'Slack Conversation', **more}


def event(names=NAMES, **raw):
    return slack_event(ACCOUNT, CHANNEL, {'ts': '1.000100', 'user': 'U0ROBIN001', 'text': '', **raw}, names)


class SlackText(unittest.TestCase):
    def says(self, found, title, body):
        self.assertEqual((found['title'], found['body']), ('#deals: ' + title, body))

    def test_a_forward_without_a_comment_says_what_it_forwards_and_who_wrote_it(self):
        self.says(event(attachments=[forward()]), 'Kim Doe: Can you send the contract today?', '> Kim Doe: Can you send the contract today?')
        only_blocks = forward()
        only_blocks.pop('text')
        self.assertEqual(event(attachments=[only_blocks])['body'], '> Kim Doe: Can you send the contract today?')
        with_file = event(attachments=[forward(text='', message_blocks=[], files=[{'id': 'F1', 'name': 'contract.pdf'}])])
        self.assertEqual(with_file['body'], '> Kim Doe: [file] contract.pdf')

    def test_a_forward_with_a_comment_keeps_both_and_the_forward_is_nobodys_own_words(self):
        found = event(text='Can you take this?', attachments=[forward('First line\nSecond line')])
        self.says(found, 'Can you take this?', 'Can you take this?\n> Kim Doe: First line\n> Second line')
        self.assertEqual(slack_unquoted(found['body']).strip(), 'Can you take this?')
        self.assertEqual(unquoted(found['body']), 'Can you take this?')

    def test_an_app_post_says_what_its_attachments_or_blocks_say(self):
        self.says(event(bot_id='B1', attachments=[{'fallback': 'Payment failed', 'title': 'Payment failed', 'text': 'Invoice 12 &amp; 13',
                                                   'fields': [{'title': 'Amount', 'value': '€40', 'short': True}]}]),
                  'Payment failed', 'Payment failed\nInvoice 12 & 13\nAmount: €40')
        self.assertEqual(event(attachments=[{'fallback': 'Build 7 failed'}])['body'], 'Build 7 failed')
        self.assertEqual(event(attachments=[{'fallback': '[no preview available]', 'blocks': [
            {'type': 'section', 'text': {'type': 'mrkdwn', 'text': '*Deploy* done'}}]}])['body'], '*Deploy* done')
        blocks = [{'type': 'header', 'text': {'type': 'plain_text', 'text': 'New lead'}}, {'type': 'divider'},
                  {'type': 'section', 'fields': [{'type': 'mrkdwn', 'text': 'Size: 20'}]},
                  {'type': 'context', 'elements': [{'type': 'image', 'alt_text': 'logo'}, {'type': 'mrkdwn', 'text': 'from the site'}]},
                  {'type': 'actions', 'elements': [{'type': 'button', 'text': {'type': 'plain_text', 'text': 'Open'}}]},
                  {'type': 'rich_text', 'elements': [{'type': 'rich_text_list', 'style': 'bullet', 'elements': [
                      {'type': 'rich_text_section', 'elements': [{'type': 'link', 'url': 'https://x.example', 'text': 'the site'}]}]}]}]
        self.says(event(blocks=blocks), 'New lead', 'New lead\nSize: 20\nfrom the site\n- <https://x.example|the site>')

    def test_a_shared_file_says_its_name(self):
        self.says(event(files=[{'id': 'F1', 'name': 'contract.pdf'}, {'id': 'F2', 'name': None, 'title': 'Notes'}]),
                  '[file] contract.pdf', '[file] contract.pdf\n[file] Notes')

    def test_a_message_with_text_stays_as_it_was(self):
        same = event(text='See https://x.example', blocks=rich({'type': 'text', 'text': 'See https://x.example'}),
                     attachments=[{'title': 'X', 'text': 'A link preview', 'from_url': 'https://x.example'}])
        self.says(same, 'See https://x.example', 'See https://x.example')
        self.says(event(), '(message)', '')  # nothing said at all
        self.says(event(text=None, attachments='odd', blocks=[None], files={}), '(message)', '')  # shapes it doesn't know

    def test_people_in_blocks_and_forwards_show_by_name_never_by_id(self):
        mention = rich({'type': 'user', 'user_id': 'U0KIM00001'}, {'type': 'text', 'text': ' can you look?'})
        self.assertEqual(event(blocks=mention)['title'], '#deals: @Kim Doe can you look?')
        unnamed = forward(author_name='U0KIM00001')
        for found in (event({}, blocks=mention), event({}, attachments=[unnamed]), event({}, attachments=[forward(author_name=None)])):
            self.assertIn('someone on Slack', found['title'])
            shown = graph.slack_text_named(found['body'], {})
            self.assertFalse(graph.SLACK_MEMBER.search(found['title'] + shown), (found['title'], shown))

    def test_an_empty_message_already_kept_is_filled_in_by_the_daily_reread(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        store.commit_page('slack', {}, [event()])  # as it was kept: no words
        with store.connect() as db:
            db.execute('UPDATE events SET analyzed_version=version')
        store.commit_page('slack', {}, [event(attachments=[forward()])])
        with store.connect() as db:
            row = dict(db.execute('SELECT title,body,version,analyzed_version FROM events').fetchone())
        self.assertEqual(row, {'title': '#deals: Kim Doe: Can you send the contract today?',
                               'body': '> Kim Doe: Can you send the contract today?', 'version': 2, 'analyzed_version': 1})

    def test_the_sync_names_who_a_block_mentions(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        store.remember_name('slack:U0KIM00001', 'Kim Doe', 'kim@acme.example')

        class Fake:
            def profile(self): pass

            def get(self, method, params):
                if method == 'users.conversations':
                    return {'channels': [{'id': 'C0DEALS001', 'name': 'deals'}]}
                if method == 'conversations.info':
                    return {'channel': {}}
                return {'messages': [{'ts': f'{float(params["latest"]) - 60:.6f}', 'user': 'U0ROBIN001', 'text': '',
                                      'blocks': rich({'type': 'user', 'user_id': 'U0KIM00001'}, {'type': 'text', 'text': ' please sign'})}]}
        source = Fake()
        for _ in range(10):
            slack_sync.sync_slack(store, {}, ACCOUNT, source)
        with store.connect() as db:
            self.assertEqual({r[0] for r in db.execute('SELECT title FROM events')}, {'#deals: @Kim Doe please sign'})


if __name__ == '__main__':
    unittest.main()
