"""read_around and filter_messages (machine/app/message_reads.py): the messages around one, and messages by fixed
parameters, for the bridge's assistant_signals and Talk; every row through connected AIs' gates, bounded."""
import json
import re
import tempfile
import unittest
from unittest import mock
from pathlib import Path

from machine.graph import core as graph
import machine.app.message_reads as reads
import machine.main as machine_main
from machine.shared_graph import core as shared_graph
import timeutil

OWNER = 'Sam Hale <sam@hale.example>'
KIM = 'Kim Vale <kim@initech.example>'


def mail(n, at, frm, body, thread='t-pilot', subject='Initech pilot', account='work', **meta):
    labels = ['SENT'] if frm == OWNER else ['INBOX']
    return {'account_id': account, 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': at, 'title': subject, 'body': body,
            'metadata': {'from': frm, 'to': KIM if frm == OWNER else OWNER, 'thread_id': thread, 'labels': labels, **meta}, 'deleted': False}


def chat(n, at, frm, body, chat_id='noor@s.whatsapp.net', account='home'):
    return {'account_id': account, 'source_id': f'w{n}', 'kind': 'whatsapp.message', 'occurred_at': at, 'title': 'Noor Lind', 'body': body,
            'metadata': {'from': frm, 'chat_id': chat_id, 'from_me': frm == 'me', 'sender_display': 'Sam' if frm == 'me' else 'Noor Lind'},
            'deleted': False}


def slack(n, at, user, body, ts, thread_ts=None):
    return {'account_id': 'work', 'source_id': f's{n}', 'kind': 'slack.message', 'occurred_at': at, 'title': '#ops', 'body': body,
            'metadata': {'from': user, 'user_id': user, 'channel_id': 'C1', 'message_ts': ts, 'thread_ts': thread_ts or ts}, 'deleted': False}


def at(day, hour=9):
    return f'2026-{day}T{hour:02d}:00:00+00:00'


class MessageReads(unittest.TestCase):
    def setUp(self):
        timeutil.set_timezone('UTC')
        self.addCleanup(timeutil.set_timezone, None)
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        self.store.commit_page('work', {}, [
            mail(1, at('07-14'), KIM, 'Start the pilot on September 8 with 20 seats.'),
            mail(2, at('07-15'), OWNER, 'September 8 works.'),
            mail(3, at('08-20'), KIM, 'Procurement needs more time. Can we push the start to October 6?'),
            mail(4, at('08-21'), OWNER, 'October 6 is fine.'),
            mail(5, at('09-25'), KIM, 'We can go with 35 seats instead of 20.'),
            mail(6, at('10-30'), KIM, 'Finance approved EUR 38 per seat for the rollout.'),
            mail(7, at('10-05'), KIM, 'The pilot budget, between us.', thread='t-private'),
            mail(8, at('10-06'), 'News <news@letters.example>', 'Webinar on pilot programs.', thread='t-news', subject='Weekly digest'),
            mail(9, at('10-07'), 'Robin <robin@spam.example>', 'Pilot seats on sale.', thread='t-pilot'),
            slack(1, at('09-01', 10), 'U2', 'Move the billing database on Sept 20.', '100.1'),
            slack(2, at('09-01', 11), 'U3', 'Rather wait until after quarter close.', '100.2'),
            slack(3, at('09-01', 12), 'U2', 'fair, October 4 then', '100.3', '100.1'),
            slack(4, at('10-03', 17), 'U2', 'tomorrow is postponed, vendor bug', '100.4'),
            slack(5, at('10-15', 11), 'U2', 'new date: Oct 25', '100.5')])
        self.store.commit_page('home', {}, [
            chat(1, at('09-10', 12), 'Noor Lind', 'my new address is Kerkstraat 14'),
            chat(2, at('09-10', 13), 'me', 'noted'),
            chat(3, at('11-03', 20), 'Noor Lind', 'we moved again. Veldstraat 3 now'),
            chat(4, at('11-03', 21), 'me', 'housewarming?'),
            chat(5, at('11-04', 8), 'Noor Lind', 'saturday the 22nd, 8pm'),
            {'account_id': 'home', 'source_id': 'b1', 'kind': 'browser.visit', 'occurred_at': at('11-04', 9), 'title': 'Veldstraat 3 map',
             'body': '', 'metadata': {'url': 'https://maps.example/veldstraat'}, 'deleted': False}])
        self.app = object.__new__(machine_main.App)
        self.app.store = self.store
        self.app.config = {'accounts': [{'id': 'work', 'scope': 'work', 'exclude': [{'senders': ['robin@spam.example']}]},
                                        {'id': 'home', 'scope': 'personal'}]}
        with self.store.connect() as db:
            shared_graph.ensure(db)
            row = db.execute("SELECT kind,metadata FROM events WHERE source_id='m7'").fetchone()
            db.execute("INSERT INTO share_threads(thread,verdict,at) VALUES(?,'sensitive',?)",
                       (shared_graph.thread_of(row['kind'], self.store_meta(row['metadata']), 0), timeutil.now()))

    @staticmethod
    def store_meta(text):
        import json
        return json.loads(text)

    def id(self, source):
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (source,)).fetchone()[0]

    def around(self, source, **args):
        return self.app.action('read_around', {'account_ids': 'all', 'event_id': self.id(source), **args})

    def texts(self, answer):
        return [re.sub(r'</?untrusted[^>]*>', '', m['text']) for m in answer['messages']]

    def test_around_reads_the_thread_both_ways_verbatim_and_oldest_first(self):
        got = self.around('m3', before=1, after=2)
        self.assertEqual([m['id'] for m in got['messages']], [self.id('m2'), self.id('m3'), self.id('m4'), self.id('m5')])
        self.assertIn('Procurement needs more time', got['messages'][1]['text'])
        self.assertTrue(got['messages'][1]['asked'])
        self.assertTrue(got['messages'][0]['from_owner'])
        self.assertNotIn('from_owner', got['messages'][1])
        self.assertTrue(got['earlier'])
        self.assertTrue(got['later'])
        whole = self.around('m3')
        self.assertEqual(len(whole['messages']), 6)  # the private one and the excluded sender's never
        self.assertFalse(whole['earlier'] or whole['later'])
        self.assertFalse(any('between us' in t or 'on sale' in t for t in self.texts(whole)))
        _, thread, _ = self.app.ai_thread({'area': 'both'}, self.id('m3'))  # connected AIs' read of the same thread
        self.assertEqual([m['id'] for m in whole['messages']], [r['id'] for r in thread],
                         'both readers exclude the blocked sender and include the reply past 60 days')

    def test_around_a_chat_and_a_slack_channel_and_its_thread(self):
        got = self.around('w4', before=1, after=1)
        self.assertEqual(len(got['messages']), 3)
        self.assertIn('saturday the 22nd', got['messages'][-1]['text'])
        self.assertFalse(any('Veldstraat 3 map' in str(m) for m in got['messages']))  # browser history never
        channel = self.around('s1')
        self.assertEqual([m['id'] for m in channel['messages']], [self.id(s) for s in ('s1', 's2', 's3', 's4', 's5')])
        thread = self.around('s3')  # a reply: its thread only
        self.assertEqual([m['id'] for m in thread['messages']], [self.id('s1'), self.id('s3')])

    def test_held_excluded_other_area_and_unknown_messages_are_not_there(self):
        for source in ('m7', 'm9', 'b1'):
            with self.subTest(source=source), self.assertRaisesRegex(ValueError, 'No such message here'):
                self.around(source)
        with self.assertRaisesRegex(ValueError, 'No such message here'):
            self.app.action('read_around', {'account_ids': 'all', 'area': 'work', 'event_id': self.id('w3')})
        with self.assertRaisesRegex(ValueError, 'No such message here'):
            self.app.action('read_around', {'account_ids': ['home'], 'event_id': self.id('m3')})
        with self.assertRaisesRegex(ValueError, 'account_ids'):
            self.app.action('read_around', {'event_id': self.id('m3')})
        with self.assertRaisesRegex(ValueError, 'account_ids'):
            self.app.action('read_around', {'account_ids': ['elsewhere'], 'event_id': self.id('m3')})
        with self.store.connect() as db:  # a thread the owner kept private: its other messages go too
            db.execute("INSERT INTO share_threads(thread,verdict,hand,at) VALUES(?,NULL,'private',?)",
                       (shared_graph.thread_of('whatsapp.message', {'chat_id': 'noor@s.whatsapp.net'}, 0), timeutil.now()))
        with self.assertRaisesRegex(ValueError, 'No such message here'):
            self.around('w3')

    def test_filter_by_days_channel_sender_conversation_words_and_order(self):
        f = lambda **a: self.app.action('filter_messages', {'account_ids': 'all', **a})
        self.assertEqual(self.texts(f(channel='whatsapp', sent_by='owner')), ['housewarming?', 'noted'])
        self.assertEqual(len(f(after='2026-10-01', before='2026-10-31', channel='email')['messages']), 2)  # m6, m8; never m7, m9
        firsts = f(same_conversation_as=self.id('m1'), order='oldest', limit=2)
        self.assertEqual([m['id'] for m in firsts['messages']], [self.id('m1'), self.id('m2')])
        self.assertIn('more', firsts)
        self.assertEqual([m['id'] for m in f(words='seats')['messages']], [self.id('m5'), self.id('m1')])
        self.assertEqual(f(kinds=['slack.message'], sent_by='others', after='2026-10-01')['messages'][0]['id'], self.id('s5'))
        self.assertEqual(f(area='personal', words='pilot')['messages'], [])
        for bad in ({'after': 'last week'}, {'channel': 'fax'}, {'kinds': ['browser.visit']}, {'sent_by': 'me'}, {'order': 'random'}):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                f(**bad)

    def test_filter_by_person_through_the_graph(self):
        with self.store.connect() as db:
            graph.build(db, {'accounts': self.app.config['accounts'], 'embeddings': {'enabled': False}}, timeutil.now())
        f = lambda **a: self.app.action('filter_messages', {'account_ids': 'all', **a})
        with mock.patch.object(reads, 'view_is') as said:  # the slow-request line has what it asked by, never whom or what
            f(person='kim@initech.example', sent_by='others', after='2026-01-01')
            f(person='nobody@nowhere.example', words='budget', channel='email', order='oldest')
            f()
        self.assertEqual([c.args[0] for c in said.call_args_list], ['person_known+days+sent_by', 'person_unknown+channel+words+oldest', 'all'])
        got = self.app.action('filter_messages', {'account_ids': 'all', 'person': 'kim@initech.example', 'sent_by': 'others'})
        self.assertTrue(got['messages'])
        self.assertTrue(all('kim@initech.example' in m['from'] for m in got['messages']))
        self.assertFalse(any('between us' in t for t in self.texts(got)))
        self.assertEqual(self.app.action('filter_messages', {'account_ids': 'all', 'person': 'nobody@nowhere.example'})['messages'], [])
        # someone from a chat is in the Graph by the name their messages have, and found as Kim is: what the two wrote each other
        with mock.patch.object(reads, 'view_is') as said:
            named = f(person='noor lind')
            theirs = f(person='noor lind', sent_by='others')
            unknown = f(person='u2')  # no one in the Graph: only the messages From them, as From has it
        self.assertEqual([c.args[0] for c in said.call_args_list], ['person_known', 'person_known+sent_by', 'person_unknown'])
        self.assertEqual(self.texts(named), ['saturday the 22nd, 8pm', 'housewarming?', 'we moved again. Veldstraat 3 now', 'noted', 'my new address is Kerkstraat 14'])
        self.assertEqual(self.texts(theirs), ['saturday the 22nd, 8pm', 'we moved again. Veldstraat 3 now', 'my new address is Kerkstraat 14'])
        self.assertEqual(self.texts(unknown), ['new date: Oct 25', 'tomorrow is postponed, vendor bug', 'fair, October 4 then', 'Move the billing database on Sept 20.'])
        with self.assertRaisesRegex(ValueError, 'Not in the Graph here'):  # someone on the other side
            self.app.action('filter_messages', {'account_ids': 'all', 'area': 'personal', 'person': 'kim@initech.example'})

    def test_a_todos_run_reads_only_its_accounts_and_the_conversations_it_came_from(self):
        with self.store.connect() as db:
            db.execute('CREATE TABLE IF NOT EXISTS preparation_runs(job_id TEXT PRIMARY KEY,suggestion_id TEXT NOT NULL,'
                       'session_job_id TEXT NOT NULL,status TEXT NOT NULL,started_at TEXT NOT NULL,finished_at TEXT,history_read INTEGER NOT NULL DEFAULT 0)')
            for sid, accounts, events in (('home-todo', ['home'], [self.id('w3'), self.id('s1')]), ('work-todo', ['work'], [self.id('m3')])):
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,'A to-do','',?,?,'open',?)",
                           (sid, sid, json.dumps(events), json.dumps(accounts), timeutil.now()))
                db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES(?,?,?,'running',?)",
                           ('run-' + sid, sid, 'run-' + sid, timeutil.now()))
        read = lambda action, run, **more: self.app.action(action, {'account_ids': 'all', '_prep_run': run, 'limit': 30, **more})
        work = read('filter_messages', 'run-work-todo')  # asked for every account: the Work to-do's own only
        self.assertTrue(work['messages'])
        self.assertEqual({m['area'] for m in work['messages']}, {'work'})
        with self.assertRaisesRegex(ValueError, 'No such message here'):
            read('read_around', 'run-work-todo', event_id=self.id('w3'))
        home = read('filter_messages', 'run-home-todo')  # a Personal to-do that came from a Slack channel message: that channel too, no other Work
        self.assertEqual(sorted(self.texts(home)), sorted(['my new address is Kerkstraat 14', 'noted', 'we moved again. Veldstraat 3 now',
                                                           'housewarming?', 'saturday the 22nd, 8pm', 'Move the billing database on Sept 20.',
                                                           'Rather wait until after quarter close.', 'fair, October 4 then',
                                                           'tomorrow is postponed, vendor bug', 'new date: Oct 25']))
        with self.assertRaisesRegex(ValueError, 'No such message here'):
            read('read_around', 'run-home-todo', event_id=self.id('m3'))
        with self.assertRaisesRegex(ValueError, 'Unknown execution'):
            read('filter_messages', 'run-of-nothing')
        plugin = (Path(__file__).resolve().parent.parent / 'openclaw-plugin/index.ts').read_text(encoding='utf-8')
        bound = plugin[plugin.index("['read_around', 'filter_messages'].includes(params.action)"):][:600]
        self.assertIn('args._prep_run=run;', bound)  # host-bound: the model's own _prep_run is deleted above it
        self.assertIn('delete args._prep_run', plugin)

    def test_answers_are_bounded(self):
        long = 'word ' * 4000
        self.store.commit_page('work', {}, [mail(100 + n, at('11-0%d' % (1 + n % 9), n % 20), KIM, long, thread='t-long') for n in range(40)])
        got = self.app.action('filter_messages', {'account_ids': 'all', 'same_conversation_as': self.id('m100'), 'limit': 99})
        self.assertEqual(len(got['messages']), reads.FILTER_MAX)
        self.assertLessEqual(len(reads.encoded(got)), reads.ANSWER_CHARS)
        wide = self.around('m120', before=50, after=50)
        self.assertLessEqual(len(wide['messages']), 2 * reads.AROUND_MAX + 1)
        self.assertLessEqual(len(reads.encoded(wide)), reads.ANSWER_CHARS)

    def test_talk_and_the_bridge_offer_both_reads(self):
        from machine import talk_live
        got = self.app.talk_machine_tool('read_around', {'id': 'event:%d' % self.id('w4'), 'before': 1, 'after': 1})
        self.assertEqual([m['id'] for m in got['found']], ['event:%d' % self.id(s) for s in ('w3', 'w4', 'w5')])
        self.assertTrue(got['found'][1]['asked'] and got['found'][1]['owner_sent'])
        self.assertIn('error', self.app.talk_machine_tool('read_around', {'id': 'event:%d' % self.id('m7')}))
        listed = self.app.talk_machine_tool('filter_messages', {'channel': 'email', 'same_conversation_as': 'event:%d' % self.id('m1')})
        self.assertEqual(len(listed['found']), 6)
        self.assertEqual(self.app.talk_machine_tool('filter_messages', {'words': 'nothing like this'})['found'], [])
        tools = {t['name']: t for t in talk_live.MAIN_TOOLS}
        channels = tools['filter_messages']['parameters']['properties']['channel']['description']
        for channel in set(reads.CHANNEL_KINDS.values()):  # the ones filter_messages takes: a connected AI's search has meeting notes too
            self.assertRegex(channels, r'\b' + channel + r'\b')
        self.assertLessEqual({'read_around', 'filter_messages'}, set(talk_live.MACHINE_TOOLS))
        plugin = (Path(__file__).resolve().parent.parent / 'openclaw-plugin/index.ts').read_text(encoding='utf-8')
        actions = plugin.split('const TOOL_ACTIONS', 1)[1].split('\n', 1)[0]
        self.assertIn("'read_around'", actions)
        self.assertIn("'filter_messages'", actions)
        self.assertEqual(set(reads.MessageReadsApp.ACTIONS), {'read_around', 'filter_messages'})


if __name__ == '__main__':
    unittest.main()
