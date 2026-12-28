"""What a Slack conversation says about its threads (machine/store/conversation.py slack_threads), on the made-up channels
of tests/slack_thread_page.py: Slack's own number of replies, an older message answered again, a reply also sent to the
channel once, and what Slack sends in its own ways (a deleted first message, files, an app, a huddle, another company)."""
import json
import sys
import unittest
from pathlib import Path

sys.path[:0] = [str(Path(__file__).parent.parent), str(Path(__file__).parent)]
import slack_thread_page as page  # noqa: E402
import test_message_reply as reply  # noqa: E402
from machine.delivery import telegram_review  # noqa: E402
from machine.sources.slack import slack_event  # noqa: E402
from machine.store import conversation  # noqa: E402
from machine.web.handler import event_glance  # noqa: E402
from test_message_context import asked  # noqa: E402
from test_slack_channel_reply import ACCOUNT  # noqa: E402


class SlackThreads(unittest.TestCase):
    def setUp(self):
        self.t = reply.MessageReply()
        self.t.setUp()
        self.addCleanup(self.t.doCleanups)
        self.ids, _ = page.fixture(self.t)
        self.names = {i: name for name, i in self.ids.items()}

    def ask(self, query):
        status, found = asked(self.t.app, query)
        self.assertEqual(status, 200, found)
        return found

    def around(self, name, *also):
        ids = [*(self.ids[n] for n in also), self.ids[name]]
        return self.ask(f'events={",".join(map(str, ids))}&near={ids[-1]}' if also else f'event={ids[0]}')['around']

    def named(self, items):
        return [self.names.get(o['event_id']) for o in items]

    def threads(self, around):
        by = {page.at(minutes): name for name, (_, minutes, *_) in page.SAID.items()}
        return {by.get(t['ts'], t['ts']): t for t in around.get('threads', ())}

    def say(self, name, channel, minutes, who, text, thread=None, more=None):
        page.commit(self.t, channel, page.at(minutes), who, text, thread, more)
        with self.t.store.connect() as db:
            self.ids[name] = db.execute('SELECT id FROM events WHERE source_id=?', (f"{channel['id']}:{page.at(minutes)}",)).fetchone()[0]
        self.names[self.ids[name]] = name

    def test_a_channel_names_every_thread_with_slacks_own_number(self):
        around = self.around('desk2')
        threads = self.threads(around)
        self.assertEqual({k: t['n'] for k, t in threads.items()}, {'print': 3, 'van': 2, 'samples': 6})
        self.assertNotIn('van1', self.named(around['before']))
        self.assertTrue(threads['van']['at'].startswith('2026-12-10T09:29'))

    def test_an_older_message_answered_again_is_named_where_it_was_answered(self):
        self.say('late', page.DESK, 55, page.SAM, 'See you there.')
        for n in range(30):  # the message is far above what opens
            self.say(f'busy{n}', page.DESK, -200 + n, page.CASEY, f'Note {n}')
        old = self.threads(self.around('late'))['samples']
        self.assertEqual((old['n'], old['parent']['event_id']), (6, self.ids['samples']))
        self.assertTrue(old['at'].startswith('2026-12-10T09:47'))
        # pressed: the replies that are stored, in order
        self.assertEqual(self.named(self.ask(f"event={self.ids['late']}&thread={old['ts']}")['items']), ['sam1', 'sam2', 'sam3', 'sam4'])

    def test_the_number_never_says_fewer_than_there_are(self):
        # just sent from here, before Slack counted it
        self.say('mine', page.DESK, 58, page.ME, 'I sign for it.', page.SAMPLES)
        self.assertEqual(self.threads(self.around('sam4'))['samples']['n'], 7)
        # a first message whose number wasn't read again
        self.say('bare', page.DESK, 60, page.CASEY, 'Anything else?')
        for n in range(3):
            self.say(f'b{n}', page.DESK, 61 + n, page.SAM, f'Item {n}', page.at(60))
        self.assertEqual({t['ts']: t['n'] for t in self.around('bare')['threads']}[page.at(60)], 3)
        # one whose first message isn't stored has none
        self.assertEqual(self.threads(self.around('lost')), {})

    def test_a_reply_also_sent_to_the_channel_is_one_message_in_both_places(self):
        around = self.around('desk2')
        shown = self.named([*around['before'], *around['after']])
        self.assertEqual(shown.count('both'), 1)
        both = next(o for o in around['before'] if self.names[o['event_id']] == 'both')
        self.assertTrue(both['slack_both'])
        self.assertEqual(both['slack_thread'], page.PRINT)
        # opened itself, it reads in its thread, once
        around = self.around('both')
        self.assertEqual(self.named(around['before'])[-3:], ['print', 'pr1', 'pr2'])
        self.assertNotIn('both', self.named(around['after']))
        # the same message in the channel's history and in the thread's replies is one stored message
        channel, minutes, who, text, thread, more = page.SAID['both']
        page.commit(self.t, channel, page.at(minutes), who, text, thread, more)
        with self.t.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM events WHERE source_id=?', (f"{channel['id']}:{page.at(minutes)}",)).fetchone()[0], 1)

    def test_a_thread_says_what_the_channel_said_since_and_opens_it(self):
        around = self.around('sam4')
        self.assertEqual(self.named(around['before'])[-4:], ['samples', 'sam1', 'sam2', 'sam3'])
        self.assertEqual(around['later']['n'], 6)
        for n in range(30):
            self.say(f'more{n}', page.DESK, 60 + n, page.CASEY, f'Note {n}')
        first = self.ask(f"event={self.ids['sam4']}&later=0")
        self.assertEqual((self.named(first['items'])[0], self.named(first['items'])[-1], first['later']['n']), ('more10', 'more29', 16))
        rest = self.ask(f"event={self.ids['sam4']}&later={first['items'][0]['event_id']}")
        self.assertEqual((len(rest['items']), rest['later']), (16, None))
        self.assertEqual(self.named(rest['items'])[:3], ['desk1', 'print', 'van'])

    def test_two_threads_answered_at_the_same_time_stay_apart(self):
        self.assertEqual(self.named(self.ask(f"event={self.ids['desk2']}&thread={page.PRINT}")['items']), ['pr1', 'pr2', 'both'])
        self.assertEqual(self.named(self.ask(f"event={self.ids['desk2']}&thread={page.VAN}")['items']), ['van1', 'van2'])
        # new messages of both, opened together with one of the channel: each hangs in its own
        around = self.around('desk2', 'pr2', 'van2')
        self.assertEqual({self.names[o['event_id']]: o['slack_thread'] for o in around['opened']},
                         {'pr1': page.PRINT, 'pr2': page.PRINT, 'both': page.PRINT, 'van1': page.VAN, 'van2': page.VAN})
        self.assertNotIn('rest', around)

    def test_a_very_long_thread_keeps_its_first_message_and_its_number(self):
        around = self.around('long129')
        self.assertEqual(self.named(around['before'])[0], 'long')
        self.assertEqual(self.named(around['before'])[1:], [f'long{n}' for n in range(109, 129)])
        long = self.threads(around)['long']
        self.assertEqual((long['n'], long['kept']), (130, 130))
        self.assertEqual(len(self.ask(f"event={self.ids['long129']}&thread={long['ts']}")['items']), conversation.THREAD_OPEN)

    def test_a_threads_replies_weeks_apart_in_a_busy_channel_are_found(self):
        for n in range(450):  # more than one read of the channel's rows used to see
            page.commit(self.t, page.ROOM, page.at(100 + n), page.CASEY, f'Note {n}', None)
        self.say('r9', page.ROOM, 700, page.SAM, 'The talk is ready.', page.ROOM_ROOT)
        self.assertEqual(self.named(self.around('r9')['before'])[-4:], ['root', 'r1', 'r2', 'r3'])
        self.assertIn('r9', self.named(self.ask(f"event={self.ids['root']}&thread={page.ROOM_ROOT}")['items']))

    def test_slacks_own_ways(self):
        around = self.around('odd1')
        views = {self.names[o['event_id']]: o for o in around['before']}
        self.assertEqual({k: t['n'] for k, t in self.threads(around).items()}, {'gone': 2, 'files': 1, 'bot': 1, 'own': 2, 'huddle': 1, 'unread': 4})
        # deleted in Slack: only that it was there, where its thread was last answered
        parent = self.threads(around)['gone']['parent']
        self.assertEqual((parent['slack_gone'], parent['body'], 'gone' in views), (True, '', False))
        self.assertEqual(views['files']['from'], 'Robin Vale')  # another company's member, by name
        self.assertEqual(views['bot']['from'], 'Stand forms')
        self.assertIn('Table for six', views['bot']['body'])
        self.assertEqual(views['huddle']['body'], 'A huddle started')
        # deleted, its thread still opens under it; a reply that is only a file has its name
        self.assertEqual(self.named(self.around('go2')['before']), ['gone', 'go1'])
        self.assertIn('stand-front-marked.pdf', self.ask(f"event={self.ids['odd1']}&thread={page.FILES}")['items'][0]['body'])
        # only the owner's own replies
        self.assertEqual([o['from'] for o in self.ask(f"event={self.ids['odd1']}&thread={page.OWN}")['items']], ['You', 'You'])

    def test_a_first_message_edited_or_named_later_stays_one_message(self):
        self.say('own', page.ODD, 24, page.ME, 'The floor plan changed once more.', None, {'edited': {'ts': page.at(70)}, 'reply_count': 2, 'latest_reply': page.at(27)})
        before = self.around('ow1')['before']
        self.assertEqual([o['body'] for o in before if o.get('slack_ts') == page.OWN], ['The floor plan changed once more.'])
        # an app's name, kept since later, makes no new version of what is stored
        with self.t.store.connect() as db:
            was = db.execute('SELECT version FROM events WHERE id=?', (self.ids['bot'],)).fetchone()[0]
        channel, minutes, who, text, thread, more = page.SAID['bot']
        self.t.store.commit_page(ACCOUNT['id'], {}, [slack_event(ACCOUNT, channel, {'ts': page.at(minutes), 'user': who, 'text': text, **{**more, 'username': 'Renamed'}})])
        with self.t.store.connect() as db:
            self.assertEqual(db.execute('SELECT version FROM events WHERE id=?', (self.ids['bot'],)).fetchone()[0], was)

    def test_an_open_conversation_learns_of_a_new_reply_in_another_thread(self):
        self.say('van3', page.DESK, 59, page.CASEY, 'I am at the van.', page.VAN)
        news = self.ask(f"event={self.ids['desk2']}&after={self.ids['desk3']}")
        self.assertEqual(news['after'], [])
        self.assertEqual({k: (t['n'], t['parent']['event_id']) for k, t in self.threads(news).items()}, {'van': (3, self.ids['van'])})

    def test_only_this_conversations_threads_open(self):
        self.assertEqual(self.ask(f"event={self.ids['desk2']}&thread={page.ROOM_ROOT}")['items'], [])
        self.assertEqual(asked(self.t.app, f"event={self.ids['sam4']}&later={self.ids['root']}")[0], 404)
        self.assertEqual(asked(self.t.app, f"event={self.ids['desk2']}&later=0")[0], 404)  # not a thread's reply
        self.assertEqual(asked(self.t.app, f"event={self.ids['desk2']}&later=x")[0], 404)

    def test_the_inbox_the_timeline_and_telegram_say_it_is_in_a_thread(self):
        self.say('last', page.DESK, 58, page.CASEY, 'Thank you for signing.', page.SAMPLES)
        rows = {r['id']: r for r in self.t.app.inbox_page({})['items']}
        self.assertEqual(rows[self.ids['last']]['what'], 'Casey: In thread · Thank you for signing.')
        self.assertFalse(any('In thread' in r['what'] for i, r in rows.items() if self.names[i] in ('odd1', 'plain')))
        views = {n: event_glance({**dict(self.stored(n)), 'metadata': json.loads(self.stored(n)['metadata'])}, [ACCOUNT]) for n in ('last', 'desk3')}
        self.assertEqual((views['last']['place'], views['desk3']['place']), ('In thread in #fair-desk', '#fair-desk'))
        self.assertNotEqual(views['last']['thread'], views['desk3']['thread'])
        draft = {'kind': 'slack', 'revision': 'r1', 'to_name': 'Casey Bloom', 'body': 'On my way', 'thread': {'channel_name': 'fair-desk', 'dm': False}}
        self.assertIn('To: Casey Bloom\nIn thread in #fair-desk\n\nOn my way', telegram_review.review(draft)[0])

    def stored(self, name):
        with self.t.store.connect() as db:
            return db.execute('SELECT * FROM events WHERE id=?', (self.ids[name],)).fetchone()


if __name__ == '__main__':
    unittest.main()
