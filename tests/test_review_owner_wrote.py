"""Which way a message went, as the review sees it (machine/store/review.py review_view, the prompts' OWNER_WROTE).

A chat message's title is its chat's name: on a message the owner sent, that names the other side. A review read such
a message (the owner asking a friend a question) as the friend's and made a "Reply to <name>" to-do for it. A message
the owner sent now says owner_wrote, decided by own_message (the one place that tells the owner's own messages), the
earlier lines of its chat name the owner as the prompt does, and both review prompts say what owner_wrote means."""
import tempfile
import unittest
from pathlib import Path

import machine.app.review as machine_app_review
import machine.main as machine_main
import machine.prompts.batch_review as batch_prompts
import machine.prompts.review as review_prompts
from machine.store.review import OWNER_WROTE_KINDS, own_message, review_view

AT = '2026-10-06T12:{:02}:00+00:00'


def chat(n, text, mine, minute, chat_id='111@s.whatsapp.net'):
    # stored as the WhatsApp connector stores it: the chat's name as title, "You" as sender on the owner's own
    return {'account_id': 'wa', 'source_id': f'wa{n}', 'kind': 'whatsapp.message', 'occurred_at': AT.format(minute),
            'title': 'Robin Example', 'body': text, 'deleted': False,
            'metadata': {'chat_id': chat_id, 'chat_name': 'Robin Example', 'from': 'You' if mine else 'Robin Example',
                         'from_me': mine, 'sender_display': 'You' if mine else 'Robin Example'}}


def slack(n, text, user, minute, channel='D1'):
    return {'account_id': 'work', 'source_id': f'{channel}:{n}', 'kind': 'slack.message', 'occurred_at': AT.format(minute),
            'title': 't', 'body': text, 'deleted': False, 'metadata': {'channel_id': channel, 'user_id': user}}


def mail(n, labels, minute):
    return {'account_id': 'mail', 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': AT.format(minute),
            'title': 'Plans', 'body': 'Are you free on Friday?', 'deleted': False,
            'metadata': {'from': 'owner@example.com' if 'SENT' in labels else 'robin@example.org',
                         'to': 'robin@example.org' if 'SENT' in labels else 'owner@example.com', 'labels': labels}}


class OwnerWrote(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')

    def claimed(self, accounts):
        """{source_id: view} of a new claim, and the same from its page read again (analysis_page builds them anew)."""
        sources = {r['id']: r['source_id'] for r in self.store.events(accounts, limit=50)}
        batch = self.store.begin_analysis(accounts, limit=20)
        page = self.store.analysis_page(batch['analysis_id'], 0)['events']
        return {sources[e['id']]: e for e in batch['events']}, {sources[e['id']]: e for e in page}

    def test_the_owners_chat_messages_say_so_and_theirs_do_not(self):
        self.store.commit_page('wa', {}, [chat(1, 'How are things over there?', True, 1),
                                          chat(2, 'My partner started a course today, do you still do that?', True, 2),
                                          chat(3, 'All good here, thanks!', False, 3, '222@s.whatsapp.net')])
        for views in self.claimed(['wa']):
            self.assertIs(views['wa2']['owner_wrote'], True)
            self.assertNotIn('owner_wrote', views['wa3'])
            self.assertIn('title_only', views['wa1'])  # shown in full on wa2's earlier lines
            # the owner's earlier line in that chat names them as the prompt does: "you" there is the reviewer
            self.assertEqual([line.split(' ', 2)[2] for line in views['wa2']['earlier_in_conversation']],
                             ['the owner: How are things over there?'])

    def test_sent_mail_and_the_owners_slack_user_count_as_the_owners(self):
        self.store.commit_page('mail', {}, [mail(1, ['SENT'], 1), mail(2, ['INBOX'], 2)])
        self.store.commit_page('work', {}, [slack(1, 'I sent the deck', 'U_ME', 3), slack(2, 'Thanks, got it', 'U_OTHER', 4, 'D2')])
        self.store.owner_user_ids = {'U_ME'}
        for views in self.claimed(['mail', 'work']):
            self.assertEqual({k: v.get('owner_wrote') for k, v in views.items()}, {'m1': True, 'm2': None, 'D1:1': True, 'D2:2': None})

    def test_the_events_tool_says_it_too(self):
        # each way the review reads more (a plain read, a search by meaning, the mailboxes' own search), as the tool is called;
        # a Slack message is the owner's only by their user id, so each path must pass it on
        self.store.commit_page('work', {}, [slack(1, 'I sent the deck', 'U_ME', 3), slack(2, 'Thanks, got it', 'U_OTHER', 4)])
        self.store.owner_user_ids = {'U_ME'}
        ids = {r['body']: r['id'] for r in self.store.events(['work'], limit=10)}
        app = object.__new__(machine_main.App)
        app.store, app.config = self.store, {'accounts': [{'id': 'work'}]}
        app.related = lambda *args, **kwargs: ([(ids['I sent the deck'], 0.9), (ids['Thanks, got it'], 0.8)], True)
        app.mailbox_lookup = lambda accounts, query, limit=5: (list(ids.values()), {})
        want = {'I sent the deck': True, 'Thanks, got it': None}
        for name, args in (('events', {'event_ids': list(ids.values())}), ('related', {'query': 'the deck'}),
                           ('events', {'mailbox': True, 'query': 'deck'})):
            found = app.action(name, {'account_ids': ['work'], **args})
            self.assertEqual({e['body']: e.get('owner_wrote') for e in found['events']}, want, (name, args))

    def test_a_meeting_record_or_a_notification_is_never_the_owners_words(self):
        # stored as the Granola and GitHub connectors store them: from_me says whose note it is or who opened the PR,
        # while the words in it are others' (a transcript, someone else's review on the owner's PR)
        transcript = {'account_id': 'g', 'source_id': 'transcript:1', 'kind': 'granola.transcript', 'occurred_at': AT.format(1),
                      'title': 'Print run', 'body': 'Dana: Could you send the revised quote by Wednesday?\nKim: Sure.', 'deleted': False,
                      'metadata': {'note_id': 'not_1', 'owner_email': 'kim@example.com', 'from_me': True,
                                   'attendees': [{'email': 'dana@example.org'}]}}
        review = {'account_id': 'gh', 'source_id': 'n:1', 'kind': 'github.notification', 'occurred_at': AT.format(2),
                  'title': '[repo] Fix the export', 'body': 'Changes requested on the pull request.', 'deleted': False,
                  'metadata': {'repo': 'org/repo', 'reason': 'author', 'type': 'PullRequest', 'author': 'owner', 'from': 'owner', 'from_me': True}}
        self.store.commit_page('g', {}, [transcript])
        self.store.commit_page('gh', {}, [review])
        for views in self.claimed(['g', 'gh']):
            self.assertEqual({k: v.get('owner_wrote') for k, v in views.items()}, {'transcript:1': None, 'n:1': None})

    def test_the_view_follows_own_message(self):
        # one decision, one place: on a mail or chat message, owner_wrote is own_message's answer
        self.assertTrue({'whatsapp.message', 'gmail.message', 'slack.message'} <= OWNER_WROTE_KINDS)
        self.assertFalse({'granola.transcript', 'github.notification', 'android.notification'} & OWNER_WROTE_KINDS)
        rows = [{**chat(1, 'x', True, 1), 'id': 1}, {**chat(2, 'x', False, 2), 'id': 2},
                {**mail(3, ['SENT'], 3), 'id': 3}, {**mail(4, ['INBOX'], 4), 'id': 4},
                {**slack(5, 'x', 'U_ME', 5), 'id': 5}, {**slack(6, 'x', 'U_OTHER', 6), 'id': 6}]
        for row in rows:
            self.assertEqual(bool(review_view(row, owner_ids={'U_ME'}).get('owner_wrote')), own_message(row, {'U_ME'}), row['source_id'])

    def test_both_review_prompts_say_what_it_means(self):
        rule = review_prompts.OWNER_WROTE
        for needed in ('owner_wrote', 'the owner sent', 'chat_name', 'Reply to <name>', 'earlier_in_conversation',
                       # only a to-do to answer it is out: the owner's own message still makes their promise or a wait
                       'no to-do to answer it.', 'It can hold a promise of theirs', 'a question that now waits on the other side'):
            self.assertIn(needed, rule)
        agent = review_prompts.instructions()
        self.assertIn(rule, agent)
        checkin = next(line for line in agent.splitlines() if line.startswith('Personal check-ins:'))
        self.assertIn('a message to the owner', checkin)
        self.assertIn(rule, batch_prompts.instructions())
        self.assertIn('check-in to the owner', batch_prompts.instructions())


if __name__ == '__main__':
    unittest.main()
